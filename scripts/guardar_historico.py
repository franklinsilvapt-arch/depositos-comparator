#!/usr/bin/env python3
"""Guarda data/depositos.json no histórico do índice (data/historico/AAAA-MM-DD.json).

Cria uma cópia nova, com a data do dia em Lisboa, só quando muda algo que o índice usa:
entradas novas ou retiradas, taxas, mínimos, máximos e condições de acesso.
Se só mudaram notas, links ou textos, atualiza a cópia mais recente em vez de criar outra,
para uma correção de pormenor não aparecer no índice como uma verificação nova.
Usado pelos workflows aplicar-alteracoes.yml e gerar-indice.yml.
"""
import json, shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DADOS = ROOT / "data/depositos.json"
HIST = ROOT / "data/historico"
CAMPOS = ("banco", "produto", "prazos", "min", "max", "novos", "a_confirmar", "idade_max", "irs_retido")

def chave(path):
    d = json.loads(path.read_text(encoding="utf-8"))
    return sorted((x["id"], [x.get(c) for c in CAMPOS]) for x in d["depositos"])

def main():
    HIST.mkdir(parents=True, exist_ok=True)
    copias = sorted(HIST.glob("????-??-??.json"))
    hoje = HIST / (datetime.now(ZoneInfo("Europe/Lisbon")).strftime("%Y-%m-%d") + ".json")
    if copias and copias[-1].read_bytes() == DADOS.read_bytes():
        print("Dados iguais a", copias[-1].name, ": nada a guardar.")
    elif copias and chave(copias[-1]) == chave(DADOS):
        shutil.copyfile(DADOS, copias[-1])
        print("Só mudaram notas, links ou textos: atualizada a cópia", copias[-1].name)
    else:
        shutil.copyfile(DADOS, hoje)
        print("Mudaram taxas, montantes ou entradas: nova cópia", hoje.name)

if __name__ == "__main__":
    main()

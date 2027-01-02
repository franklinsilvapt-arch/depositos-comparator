# Banco Carregosa: verificação de 2027-01-02

O site do banco voltou da manutenção. Tudo lido hoje no browser, nas páginas do banco e nas FIN em PDF.

## O que li

Páginas: https://www.bancocarregosa.com/pt/solucoes-de-poupanca-e-investimento/depositos-a-prazo/ e https://www.bancocarregosa.com/nextgen/pt/depositos-a-prazo/

| Entrada | FIN lida hoje | Resultado |
|---|---|---|
| carregosa-bemvindo | Mod0244V01_BC_PT_09-26 (fin-dp-bem-vindo.pdf) | 3,00% a 3 meses e 2,80% a 6 meses, 5.000€ a 100.000€, novos clientes (conta há menos de 3 meses), penalização de 80% dos juros. Sem diferenças |
| carregosa-welcome-boost | Mod0739V01_BC_PT_09-26 (welcome-boost.pdf) | 3,00% a 3 meses e 2,80% a 6 meses, 1.000€ a 100.000€, até 30 anos, novos clientes, penalização de 80%. Sem diferenças |
| carregosa-dp | Mod0063V01_BC_PT_12-26 (fin-dp-3, 6, 12 e 24-meses.pdf) | 2,00%, 2,20%, 2,25% e 2,30%, 25.000€ a 1.000.000€ online, penalização de 100%, 75% e 50%. Sem diferenças |
| carregosa-poupanca-crescente | Mod0706_BC_PT_10-26 (deposito-a-prazo-poupanca-crescente.pdf) | 2,45% a 12 meses, 10.000€ a 500.000€, reforços de 1.000€, penalização total dos juros. Sem diferenças |
| carregosa-rendimento-mensal | Mod0581V01_BC_PT_12-26 (fin-dp-rendimento-mensal-12m.pdf e 24m.pdf) | 2,35% a 12 meses e 2,40% a 24 meses, 25.000€ a 1.000.000€ online, sem mobilização, juros mensais. Sem diferenças |
| carregosa-grow-on | Mod0743_BC_PT_10-26 (grow-on.pdf) | 2,45% a 12 meses, 1.000€ a 500.000€, reforços de 500€, até 30 anos, penalização total. Sem diferenças |
| carregosa-soma-e-segue | Mod0309V01_BC_PT_12-26 (fin-dp-soma-e-segue.pdf) | 2,50% a 3 meses, mínimo de 5.000€, máximo igual ao dobro do Bem-Vindo, penalização de 80%. Sem diferenças |
| carregosa-next-move | Mod0741V01_BC_PT_12-26 (next-move.pdf) | 2,50% a 3 meses, mínimo de 1.000€, máximo igual ao dobro do Welcome Boost, até 30 anos, penalização de 80%. Sem diferenças |
| carregosa-quick-win | Mod0745V01_BC_PT_12-26 (quick-win.pdf) | 2,50% a 3 meses e 2,80% a 6 meses, 1.000€ a 1.000.000€ online, até 30 anos, penalização de 100%, 75% e 50%. Sem diferenças |

Depósitos novos ou retirados: nenhum. A página do banco lista os mesmos produtos, mais o Win-Win (fora por regra) e os depósitos em USD. A página NextGen lista Welcome Boost, Next Move, Quick Win e Grow On.

Nota: as janelas de detalhe da página NextGen mostram valores diferentes das FIN (Next Move a 2,25%, Quick Win a 2,75% a 3 meses com penalização total, máximo de 150.000€ no Welcome Boost e no Quick Win). Os cartões da mesma página e as FIN dizem 2,50%. Ficou o que está nas FIN.

## O que apliquei

`alteracoes-carregosa.json`: o `url_fin` do Depósito Bem-Vindo e da Poupança Crescente era o nome do documento e passou a ser o link da FIN no site do banco.

Runs do workflow `aplicar-alteracoes.yml`:
- Dry run: https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53291602350 (success)
- A sério: https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53291727666 (success)

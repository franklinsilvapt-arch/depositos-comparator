# Complemento de 1 de dezembro de 2026 (rotina das 16:47 UTC)

Cobre as cerca de 60 entradas que o `relatorio.md` e a `adenda.md` deixaram por reverificar, mais o BPstat e o fórum. Só fontes primárias, lidas a 1 de dezembro de 2026. **Nada foi alterado no `data/depositos.json` nem no `ronda.json`.**

BCE: facilidade de depósito a 2,50% desde 16/09/2026, sem alteração (ecb.europa.eu). Próxima decisão a 17/12/2026.

## Antes de disparar a ronda

- **Novo Banco, DP Não Mobilizável 2 Anos.** O patch `alteracoes-novobanco.json` passa de 2,10% para 2,75% "pela FIN". Hoje à tarde a FIN `fin_dp_nao_mobilizavel_2_anos.pdf` (versão 8051/2 de 08/2026) ainda dizia 2,10% e mínimo de 100.000€. Os 2,75% só aparecem no cartão da listagem. Convém confirmar qual das FIN foi lida.
- **CGD, Depósito Caixa + Valor.** No relatório da manhã estava "confirmado a 2,50%". A página do produto (deposito-caixa-mais-valor12M.aspx) diz agora 3,00% TANB, máximo de 15.000€, exclusivo para novos clientes particulares com conta aberta a partir de 05/11/2026.
- **Action das 07:00.** Em 16/11 correu com quase 10 horas de atraso. Se correr hoje, o `verificar_depositos.py` reescreve `verificacao/2026-12-01/relatorio.md` sem verificar se já existe, e apaga o relatório manual. O histórico do git guarda-o, mas convém saber.

## Mudou

- ActivoBank, Depósito Novos Clientes AB. De 3,00% a 90 dias, máximo 50.000€, para 3,50% a 180 dias, máximo 100.000€ (activobank.pt/depositos-prazo-novos-clientes)
- Atlântico Europa, DP Global Living. 6 meses de 2,50% para 2,75%, com nova condição de aumento de património face a 01/09/2026 (FIN P0112V11 de 02/11/2026 e preçário em vigor a 30/11/2026)
- BNI Europa, DP Não Mobilizável. 6 meses de 2,70% para 3,00%, 12 meses de 2,75% para 3,15%, 24 meses igual a 3,00% (FIN_P_EUR_NMNR_2026_11_19)
- BNI Europa, DP Mobilizável. Taxas da página iguais às nossas, mas a FIN de 23/09/2026 dá 2,25%, 2,30%, 2,35% e 2,50%. A página e a FIN não batem certo (bnieuropa.pt)
- Banco CTT, DP Novos Montantes. 12 meses de 2,75% para 3,00% (página do produto, FIN bloqueada)
- Banco CTT, Super DP. 6 meses de 1,60% para 1,75%, 12 meses de 1,75% para 2,00%, 24 meses de 1,80% para 2,10% (página e FIN de 12 meses BCTTPOU09022)
- BAI Europa, DP Premium. 12 meses de 2,15% para 3,00% na página, 24 meses igual a 2,10%. A FIN passou para v11.2026, mas a grelha de taxas não saiu na leitura
- BPI, DP BPI+. 3 meses de 1,00% para 1,15%, 6 meses de 1,05% para 1,25%, 12 meses de 1,10% para 1,35%. Escalão a partir de 100.000€ de 1,35%, 1,40% e 1,45% para 1,50%, 1,60% e 1,70% (FIN dp-bpi-mais)
- BPI, Depósito Especial 2 Anos. De 1,90% para 2,00% (FIN deposito-especial-bpi-2-anos-fin)
- CGD, Depósito App 3 Meses. TANB igual a 2,00%, mas o máximo passa de 15.000€ para "não aplicável", e há um escalão novo de 2,10% acima de 100.000€ (FIN 401270_EUR_20261110_001)
- CGD, Depósito Caixa +Aforro. Taxas iguais. O canal é "Subscrição do produto em agência", e nós temos "Balcão e digital"
- ABANCA, DP JÁ Livre. 6 meses de 1,55% para 1,750% no corpo da página, mas a meta tag diz 1,800% e a FIN está bloqueada. A FIN mudou de URL (fin-dp-prazo-ja-6m-livre-fbfa9130.pdf)
- ABANCA, DP Poupança. TANB igual a 1,00%. Mínimo de 50€ para 500€ (página do produto)
- Millennium BCP, Depósito App. 1,50% confirmado no primeiro escalão. A FIN de 12/11/2026 dá taxas mais baixas do que a página nos escalões acima de 50.000€. As notas dos escalões precisam de revisão

## Novo (TANB igual ou superior a 1%, para qualquer adulto)

- Santander, Depósito Novo Cliente e Novo Cliente Plus. 6 meses a 2,00% (1.000€ a 100.000€) e 2,50% (100.000€ a 500.000€). Só para conta aberta entre 03/11 e 31/12/2026, sem outra conta à ordem desde 02/11/2024. Penalização total dos juros (FIN BST-IE-50009278 e BST-IE-50009277)
- Banco CTT, DP XL. 6 meses a 1,85%, 12 meses a 2,10%, 24 meses a 2,20%, de 100.000€ a 1.000.000€ (FIN fin_dp_xl_6meses, 12meses e 24meses)
- Banco CTT, Depósito a Prazo Banco CTT. 1,25% de 1 a 12 meses, a partir de 100€ (página, FIN não lida)
- Atlântico Europa, DP ATLANTICO. 3, 6 e 12 meses a 3,000%, 18 meses a 2,250%, de 500€ a 500.000€, penalização de 80% dos juros. Só no preçário de 30/11/2026, com colunas baralhadas e a FIN de 2023 desatualizada. Precisa de confirmação visual
- CA, Depósito Rende Já. 92 e 183 dias a 1,500%, mínimo 500€, não mobilizável (FIN do CA)
- CA, DP Normal. 365 dias a 1,100%, mínimo 250€ (FIN do CA)
- BPI, Depósito Prazo BPI EUR. 90 dias a 1,15%, 183 dias a 1,25%, 367 dias a 1,35%, mínimo 250€ (FIN fin-deposito-prazo-bpi-eur)
- Banco Best, Step Up VII. 18 meses, média de 2,10%, mínimo 10.000€. Fora da grelha de prazos (bancobest.pt/ptg/depositos, FIN bloqueada)
- Novo Banco, DP 12 Meses Online. Escalões de 0,90% a 1,40%, acima de 1% a partir de 2.500€ (FIN 3826/1)
- Fora da grelha e só para registo: Novo Banco DP Crescente 3 Anos, BPI Especial 3 Anos (2,00%) e 5 Anos (2,30%), e BBVA Crescente 9 Meses (média de 1,00%)

## Desapareceu

- BPG Save. A página do produto já não tem taxas e a listagem de bpg.pt/deposito-a-prazo só mostra o bpg valor (provável, não confirmado com certeza)

## Confirmado sem alteração

BiG Super, Novos Montantes, Standard, TOP e Renda Mensal. Foram confirmados pelo conjunto de taxas do preçário em vigor a 17/11/2026 e não linha a linha, porque a extração vem desordenada. O preçário só abre em big.pt/pdf/BIG018b_precario.pdf?Id=. Carregosa Bem-Vindo, Christmas Greetings, Depósito a Prazo, Poupança Crescente, Rendimento Mensal, Win-Win e Soma e Segue (preçário em vigor a 02/11/2026). Novo Banco DP Novos Clientes 6 Meses: a FIN 8088/2 diz 6 meses e o "12 meses" vem de um banner genérico. Novo Banco Novos Recursos 12M, 12M II e 6M: a escala de 1,30% a 1,55% é por montante, como nas notas. CGD 150 Anos, 24 Meses, 3 Meses e Especial 12M. Montepio TOP 3M, TOP 6M, Super 2 Anos, Poupança com Reforço e TOP Jovem. Santander Poupança Plus, Poupança e Aforrador. CA Net Super. ABANCA Grow e Especial. BBVA Crescente 1 Ano. Best Novos Clientes, Novos Recursos, Especial 6M e 12M, App e Poupança Crescente. Best Prazo Fixo e à Medida estão confirmados pelo intervalo de 1,00% a 1,25%. Banco Invest Choice, DP e Mais. BPG Valor. bunq. Bison Growth. BAI EUR.

## Não consegui confirmar

- Bankinter, Depósito Net Boas Vindas. Todo o domínio recusa leitura automática
- ActivoBank, Dinheiro Novo e Dinheiro Novo Plus. As páginas vêm em binário e as FIN estão bloqueadas pelo robots.txt. O simulador do banco, que parece desatualizado, mostra 2,25% com mínimo de 10.000€ e 2,60% com mínimo de 5.000€
- Montepio, Poupança Super. Não se percebe se ainda está à venda

## Referências

- BPstat. Há valor novo: setembro de 2026, Portugal 1,82%, publicado a 02/11/2026 (série 12519807). Zona euro 2,37% (BCE, MIR de 02/11/2026). O `data/referencias.json` ainda tem agosto (1,63% e 2,18%). Os dados de outubro saem a 02/12/2026
- Fórum, post do JRJordao. Última atualização a 24/11/2026. A tabela é imagem e não se lê

## Segunda tentativa nos "Não consegui confirmar" (pedida pelo Franklin)

- Bankinter, Net Boas Vindas. Abriu a FIN em bankinter.pt/documents/20182/502178/FIN+Deposito+NET+BV.pdf (sem www, caminho 502178). Confirma 6 meses a 3,00%, sem máximo, só para novos clientes com novos fundos. **O mínimo é 10.000€ e não 1.000€.** A FIN tem a referência 01.062024, por isso não prova que esteja em vigor hoje.
- ActivoBank, Dinheiro Novo. A homepage PT confirma 3% a 90 dias, mínimo 5.000€, máximo 125.000€ (que não está guardado), só novos montantes dos últimos 30 dias. **Mas a homepage EN diz "Campaign valid from 23/10 to 30/11/2026"**, ou seja, terminou ontem. A PT não mostra data de fim.
- ActivoBank, Dinheiro Novo Plus. Não aparece na homepage PT nem na EN, e o preçário de julho também não o tem. Provavelmente já não existe. A FIN SC0788 continua bloqueada.
- BiG, linha a linha. Corrige o complemento, onde estava "confirmado pelo conjunto":
  - Super 3 meses a 4,00%: confirmado na FIN PTDP2026040 (big.pt sem www), com condições válidas desde 01/12/2026, mínimo 5.000€, máximo 50.000€, só novos clientes com novos recursos.
  - Super 6 meses a 3,50%: a taxa bate certo, mas o preçário dá mínimo de 10.000€ e não 5.000€.
  - TOP 1,75%, 2,00% e 2,25%: confirmado, porque o nome está na mesma linha. O mínimo fica ambíguo.
  - Renda Mensal 1,85% e 2,10%: confirmado, com mínimo de 10.000€.
  - Novos Montantes 2,75% e Standard 1,50%, 1,75% e 2,00%: **continuam sem confirmação.** A FIN PTDP2026033 não abre, e no preçário não há nenhum 2,75% a 3 meses, só o GO a 6 meses.
- Montepio, Poupança Super. Continua à venda: a página EN dos depósitos lista-o com botão Subscribe, a 3 anos, de 1,750% a 2,250%, de 2.500€ a 500.000€. Está fora da grelha de prazos.
- Atlântico, DP ATLANTICO. Confirmado no preçário de 30/11/2026: 3, 6 e 12 meses a 3,000%, 18 meses a 2,250%, de 500€ a 500.000€, sem condição de novos clientes. Não encontrei FIN.

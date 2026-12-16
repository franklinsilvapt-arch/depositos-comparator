# Verificação automática de 16 de dezembro de 2026: depósitos a prazo

94 entradas. 4 alteradas, 1 confirmada em parte, 89 sem leitura completa. `data_verificacao` fica em 2026-12-01.

## Porque é que esta ronda ficou curta

- 79 páginas oficiais (todas as fontes guardadas nos dados) foram bloqueadas antes de o pedido chegar aos sites. O erro foi `PROVENANCE_REQUIRED`: "The user did not answer an earlier permission request in time". A ferramenta de leitura pediu uma autorização e não havia ninguém para a dar. Não foi falha dos sites.
- Só abriram páginas devolvidas pela pesquisa. Com isso esgotou-se o limite de 100 chamadas à web por execução: 91 leituras pedidas (79 bloqueadas) e 9 pesquisas.
- BCE: facilidade de depósito a 2,50% desde 16/09/2026 (https://www.ecb.europa.eu/mopo/implement/sf/html/index.en.html, cópia de 3/11/2026). Próxima decisão a 17/12/2026, amanhã. Se mexer, as taxas variáveis mudam antes da ronda de 1 de janeiro.

As Actions das 06:37 e 07:00 UTC ainda não tinham corrido às 08:53 UTC. Quando a das 07:00 correr reescreve este `relatorio.md`. Há uma cópia em `relatorio-rotina.md`.

## Aplicado

Patch `alteracoes-auto.json`. [Dry run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49757628145) e [aplicação](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49757709579), ambos com success.

- ActivoBank, Novos Clientes AB: 3,00% a 3 meses para 3,50% a 6 meses (180 dias), máximo de 50.000€ para 100.000€ (https://www.activobank.pt/depositos-prazo-novos-clientes, cópia de 16/12). O título da página ainda diz 3,00%, o corpo e a página do Dinheiro Novo dizem 3,50%.
- ActivoBank, Dinheiro Novo AB: 3,00% confirmado, máximo passa de "sem máximo" para 125.000€ (https://www.activobank.pt/depositos-prazo-dinheiro-novo, cópia de 15/12).
- Atlântico Europa, DP Global Living: 6 meses de 2,50% para 2,75% (https://www.atlantico.eu/DocsGenerator/Public/DownloadFile?fileName=PrecarioFTJ.pdf, em vigor a 05/12/2026).
- BPI, Depósito Especial 2 Anos: 1,90% para 2,00% (https://www.bancobpi.pt/contentservice/getContent?documentName=PP_WCS01_UCM01002196, em vigor a 14/12/2026).

Nos dois do ActivoBank o link da fonte passou a ser a página do produto. A 6 meses, o ActivoBank fica empatado com o Super Depósito do BiG em 3,50%.

Como a data não mudou, o workflow regravou `data/historico/2026-12-01.json` com os valores de hoje.

## Fontes em conflito, não aplicado

- CGD, Caixa + Valor. Página do produto: 3,00%, máximo de 15.000€, só em agência, para clientes novos desde 05/11/2026 (https://www.cgd.pt/Particulares/Poupanca-Investimento/Depositos-a-Prazo-e-Poupanca/Pages/deposito-caixa-mais-valor12M.aspx). Preçário: 2,500%, máximo de 50.000€ (https://www.cgd.pt/Precario/Documents/17.pdf, em vigor a 01/10/2026, cópia de 27/10). O preçário lido é anterior à campanha, por isso a página deve ser a atual. Temos 2,50% e 50.000€.

## Lido, mas sem ligação segura entre taxa e prazo ou produto

- BPI, DP BPI+. O preçário de 14/12 tem 1,150%, 1,250% e 1,350%, e 1,500%, 1,600% e 1,700% a partir de 100.000€. Só "184 a 367 dias 1,350%" vem ligado ao prazo. Bate com a FIN lida a 1/12. Temos 1,00%, 1,05% e 1,10%.
- Banco CTT, Super DP. O preçário tem "730 dias 2,100%", mas os nomes dos produtos saem fora de ordem. Temos 1,60%, 1,75% e 1,80%. A 1/12 a página dizia 1,75%, 2,00% e 2,10% (https://www.bancoctt.pt/application/themes/pdfs/precario.pdf).
- BPI Novos Clientes: 2,500% e máximo de 100.000€ batem certo. O mínimo não aparece no documento.

## Por decidir

- Atlântico Europa, DP ATLANTICO (novo). 3,000% a 3 meses (92 dias), 6 meses (183 dias) e 12 meses (360 dias), de 500€ a 500.000€, penalização de 80% dos juros, sem renovação automática. Preçário de 05/12/2026, acima. A leitura dos 6 e 12 meses é provável e bate com a de 1/12. Sem FIN encontrada.
- Banco CTT, DP XL (novo). 6 meses a 1,850%, 12 meses a 2,000% e 24 meses a 2,200% no preçário lido hoje. A 1/12 a FIN dizia 2,10% a 12 meses. O limite de 100.000€ a 1.000.000€ vem da FIN de 1/12.
- Os restantes candidatos de 1/12 (Santander Novo Cliente, Banco CTT Depósito a Prazo, CA Rende Já, CA DP Normal, Depósito Prazo BPI EUR, Novo Banco 12 Meses Online) continuam no `complemento.md` de 2026-12-01. Não foram relidos hoje.

## Continua pendente desde 1 e 2 de dezembro, sem releitura hoje

BNI Europa (6 meses 3,00%, 12 meses 3,15%), Banco CTT Novos Montantes (3,00%), BAI Premium (12 meses 3,00%), CGD App 3 Meses (sem máximo), ABANCA JÁ Livre e DP Poupança, Bankinter (mínimo de 10.000€), Dinheiro Novo Plus AB (2,80% no preçário de 01/12 lido pela Action), BPG Save (talvez retirado). O `alteracoes.json` de 2026-12-02 propõe 2,10% a 6 meses no BiG Renda Mensal, quando os 2,10% são a taxa dos 12 meses: não o apliques sem ver o preçário.

## Datas a acabar a 31/12/2026

Montepio Especial 6 Meses e Especial 6 Meses Novos Capitais (subscrição até 31/12/2026).

## Não consegui confirmar

Todas as outras entradas, pelo bloqueio descrito acima: BiG, BPG, Best, Carregosa, Haitong, BAI, Invest, Klarna, bunq, Finantia, Openbank, Bankinter, BNI, CTT, Bison, restantes da CGD, ABANCA, BBVA, Montepio, Santander, Millennium, CA, Novo Banco. Também ficaram por ver o fórum e o BPstat.

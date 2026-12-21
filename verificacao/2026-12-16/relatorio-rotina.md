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

---

# Segunda passagem, com o Franklin presente (10:00 a 10:25 UTC)

As páginas bloqueadas de manhã foram lidas. Esta secção substitui a primeira onde houver diferença.

## Aplicado

`alteracoes-auto-2.json`. [Dry run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49772387518) e [aplicação](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49772427485), ambos com success.

| entrada | de | para |
|---|---|---|
| Klarna a prazo fixo | 3,30% / 3,40% / 3,57% (3, 6, 12 meses) | 3,00% / 3,05% / 3,07% |
| BAI Não Mobilizável | 6 meses 3,15%, 12 meses 3,25% | 3,50% e 3,75% |
| BAI Novos Clientes | 6 meses 3,15% | 3,50% |
| BNI Não Mobilizável | 6 meses 2,70%, 12 meses 2,75% | 3,00% e 3,15% |
| bunq | 1,76% / 1,86% / 2,11% / 1,91% | 2,01% / 2,31% / 2,51% / 2,51% |
| Banco CTT Novos Montantes | 2,75% | 3,00% |
| Banco CTT Super DP | 1,60% / 1,75% / 1,80% | 1,75% / 2,00% / 2,10% |
| ActivoBank Dinheiro Novo Plus | 2,60% | 2,80% |
| CGD Caixa + Valor | 2,50%, máx. 50.000€ | 3,00%, máx. 15.000€ |
| CGD App 3 Meses | máx. 15.000€ | sem máximo |
| ABANCA Especial | 2,75% | 3,00% |
| ABANCA DP Poupança | mín. 50€ | mín. 500€ |
| Best Novos Recursos | 2,85%, mín. 500€ | 3,00%, mín. 2.500€ |
| Best Especial 6M | 1,55%, mín. 10.000€ | 1,65%, de 1.000€ a 1.000.000€ |
| Best Especial 12M | 1,65%, mín. 10.000€ | 1,85%, de 1.000€ a 1.000.000€ |
| BPI DP BPI+ | 1,00% / 1,05% / 1,10% | 1,15% / 1,25% / 1,35% |

Fonte de cada uma: a página do banco ou a FIN que está no campo `url` ou `url_fin`.

Dois casos tinham um documento antigo a dizer outra coisa. No BNI, a FIN que abriu era a versão de 23/09/2026, em cópia de 27/10, e a página foi atualizada a 15/12. Na CGD, o preçário era uma cópia de outubro e duas páginas atuais dizem 3,00%. Valeram as páginas atuais.

A 12 meses, a melhor taxa passa a ser 3,75% do BAI e a mediana das taxas publicadas passa de 2,450% para 2,475%.

## Não aplicado

- BAI Premium. A FIN nova existe (https://www.bancobaieuropa.pt/media/tbwmsrvo/fin_dp_particulares_premium_112026.pdf), mas a leitura foi recusada pelo controlo de segurança da sessão. Temos 2,15% a 12 meses, e a 1/12 a página dizia 3,00%.
- ABANCA JÁ Livre. O texto da página diz 1,750% e a descrição diz 1,800%, numa cópia de 27/10. Temos 1,55%.
- BPG Save. A página já não mostra o produto. É candidato a sair.
- Canal. O Banco CTT diz que os Novos Montantes se subscrevem numa Loja. A página da CGD diz que o Caixa + Valor é em agência e o preçário fala na Caixadirecta. Não mexi no canal.

## Sem confirmação, bloqueiam a data

Bankinter e Bison (páginas recusaram), BAI Premium e BAI EUR (cópias de outubro), ABANCA JÁ Livre, BPG Save, Santander (cópia de outubro), Banco Invest (a FIN e a página eram cópias antigas e o preçário não liga as taxas aos prazos), BiG Standard e Novos Montantes, e alguns NextGen e Bem-Vindo do Carregosa a 6 meses.

## Novos vistos hoje

- Best Step Up VIII: 18 meses, média de 2,20%. Fora da grelha.
- BNI PPR + DP: 12 meses a 3,40%, com produto associado. FIN não lida.
- Santander Depósito Jovem: 6 meses a 1,60%, até aos 25 anos, 20€ a 5.000€ (cópia de 27/10).
- ActivoBank Especial Flexível: 100, 180 ou 360 dias, de 1,80% a 2,35% conforme montante e prazo.
- Novo Banco DP Aniversário: já tinhas decidido ignorar.

---

# Terceira passagem, com o que o Franklin enviou e aprovou

`alteracoes-auto-3.json`. [Dry run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49776191050) e [aplicação](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49776228667), ambos com success.

- BAI Premium: 12 meses de 2,15% para 3,00%, 24 meses igual a 2,10%, máximo de 10.000.000€ (FIN v11.2026, PDF enviado pelo Franklin).
- BPG Save: retirado, com aprovação do Franklin.

## Problema no índice, por decidir

O `aplicar-alteracoes.yml` grava a cópia do histórico com a data de `meta.data_verificacao`. Como essa data não mudou, as três aplicações de hoje reescreveram `data/historico/2026-12-01.json`. A página /indice-depositos-a-prazo mostra por isso taxas de 16/12 com a data de 1/12, e 38 subidas sem nenhuma descida. Repondo a cópia de 1/12 (commit 28dda1e) e criando uma de 16/12 passam a ser 25 subidas e 3 descidas, as da Klarna. Não foi feito, porque o índice passaria a dizer "Última verificação 16 de dezembro".

## Correção do índice de depósitos

As três passagens de hoje gravaram as taxas novas na cópia `data/historico/2026-12-01.json`, porque os workflows usam a data de `meta.data_verificacao` e essa continua em 1 de dezembro. O índice mostrava por isso taxas de 16 de dezembro com a data de dia 1.

Com a aprovação do Franklin, a cópia de 1 de dezembro voltou ao conteúdo original (commit 28dda1e), foi criada `data/historico/2026-12-16.json` e o `data/indice.json` foi gerado de novo. A data do comparador continua em 1 de dezembro. A cópia de dia 16 junta taxas confirmadas hoje com taxas que não foi possível confirmar.

Por resolver: um novo ficheiro de alterações aplicado enquanto `meta.data_verificacao` estiver em 1 de dezembro volta a escrever por cima dessa cópia. O mesmo acontece ao mudar `data/referencias.json`.

---

# Quarta passagem, releitura das entradas que bloqueavam a data

`alteracoes-auto-4.json`. [Dry run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49786800403) e [aplicação](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/49786840313), ambos com success.

- ABANCA JÁ 6M Livre: de 1,55% para 2,75%, até 31/12/2026, máximo de 100.000€. O 12M Livre mantém 1,75%. Lido nas páginas dos dois produtos e na listagem do banco. A FIN e o preçário não abrem por robots.txt.

Confirmados sem mudanças: BAI EUR, BiG Standard e Novos Montantes, Carregosa Bem-Vindo, Christmas Greetings e Natal (preçário de 03/12/2026), os quatro NextGen com FIN, Santander Poupança e Poupança Plus, Bankinter Net Boas Vindas (cópia de 15/12).

Por confirmar, seis entradas: Bison Rendimento Premium e Growth (o site não abre para leitura automática), Santander Aforrador (cópia de 27/10), Banco Invest Choice Novos Montantes, Depósito a Prazo e Invest Mais (as FIN de setembro batem certo, mas a tabela da página não carrega).

Os dois workflows passaram a gravar a cópia do histórico com a data do dia. Esta aplicação confirmou-o: só mudou a cópia de 2026-12-16.

---

# Data de verificação passa a 16 de dezembro

`alteracoes-data.json`, aprovada pelo Franklin.

- Confirmados com capturas do Franklin, sem mudanças: Santander Aforrador (1,00%), Banco Invest Choice Novos Montantes (2,75%), Invest Mais (2,30%) e Invest Depósito a Prazo (1,90%, 2,10%, 2,25% e 2,25%).
- Exceção: Bison Rendimento Premium e Bison Growth ficam a 3,00% sem confirmação. O site do banco está em manutenção. Rever a 17 de dezembro.

## Publicações, aprovadas pelo Franklin

- literaciafinanceira.pt: página do índice, publicada às 12:13 UTC.
- literaciafinanceira.pt: artigo dos melhores depósitos a prazo, com 13 taxas atualizadas, tabelas reordenadas e data de 16 de dezembro de 2026.
- eupersonalfinance.eu: só os resumos de poupança e de corretoras por país. O resto do site não foi publicado.
- Bankinter Digital (3 meses, 2,75%) e TOP (6 meses, 3,00%), que estão no artigo e não no comparador: confirmados nas páginas do banco. São só para novos montantes e o artigo já o diz. As notas das quatro tabelas foram completadas e numeradas por ordem de aparição.

---

# Bison Bank, 21 de dezembro

`alteracoes-bison.json`. Rendimento Premium (3,00% a 3, 6, 12 e 24 meses, de 5.000€ a 250.000€) e Growth (3,00% a 12 meses, de 25.000€ a 500.000€, novos recursos) confirmados com capturas do Franklin. Sem mudanças de taxa. O link do Growth passa para a página do produto. As 93 entradas da ronda de 16 de dezembro ficam todas confirmadas.

Efeito não previsto: a mudança de nota e de link criou uma verificação de 21 de dezembro no índice, sem mudanças de taxa. Com aprovação do Franklin, a cópia de 21 saiu, as notas e o link passaram para a de 16 e o índice voltou a 16 de dezembro. Os workflows passam a usar `scripts/guardar_historico.py`: cópia nova só quando mudam taxas, montantes, condições de acesso ou entradas.

---

# Média do Banco de Portugal, 21 de dezembro

`data/referencias.json` passa para outubro de 2026: novos depósitos a prazo de particulares a 2,00% em Portugal e 2,53% na zona euro, lidos numa captura do Franklin da nota do BPstat (noticias/3229). Data de publicação 2 de dezembro de 2026, tirada do calendário do BPstat (linha "Taxas de juro - mensal", out. 2026).

---

# DP XL do Banco CTT, 21 de dezembro

`alteracoes-ctt-xl.json`, entrada nova aprovada pelo Franklin: 6 meses a 1,85% (só residentes), 12 meses a 2,10% e 24 meses a 2,20%, de 100.000€ a 1.000.000€. Taxas da página do produto, em capturas do Franklin. A FIN de 12 meses diz 1,85% e o preçário 2,000%.

DP ATLANTICO, por decidir: a captura do Franklin do preçário de 05/12/2026 (secção 17.2) mostra em euros 1,750% (92 dias), 1,850% (183), 2,000% (360) e 2,250% (540). Os 3,000% são da tabela em dólares. A leitura de 1/12 (complemento) e o relatório de dia 16 trocaram as moedas.

DP ATLANTICO: não entra, por decisão do Franklin a 2026-12-21. Faltam o canal de subscrição e a confirmação de que exige a conta à ordem (4,80€/mês + selo no folheto de comissões). Não marcar "a confirmar". Rever só com esses dois dados lidos numa fonte do banco.

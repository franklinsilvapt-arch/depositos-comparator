# Verificação automática de 1 de janeiro de 2027 (rotina)

BCE: facilidade de depósito a 2,75% desde 23/12/2026 (subida de 0,25 p.p. decidida a 17/12/2026). As taxas variáveis que dependem dela já foram revistas na ronda de 23/12.

## Aplicado

- ABANCA · Depósito a Prazo JÁ Livre, 6 meses: 2,75% (máximo de 100.000€) para 1,75% sem máximo. A campanha acabava a 31/12/2026 e a página do produto lida hoje dá TANB de 1,750%, mínimo de 500€ e "montante máximo: não aplicável" (https://abanca.pt/pt/poupancas/deposito-a-prazo-ja-6-meses). Patch `alteracoes-auto.json`: [dry run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53115835402) e [aplicação](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53115865697), ambos com success. Commit do lf-bot a625058 com data/depositos.json e comparador-depositos.js.

## Não aplicado, de propósito

- `big-renda-mensal` 6m 1,85% para 2,10%, proposto pelo `verificar_precarios.py`: é o mesmo falso positivo de 2 e 16 de dezembro. Os 2,10% são a taxa dos 12 meses, e a linha dos 12 meses desapareceu do parser. O preçário do BiG passou a estar em vigor a 31-12-2026, por isso vale a pena abrir a secção 17.2 à mão.

## Por decidir (não aplicado pela regra de 2/12)

- Campanhas que acabaram a 31/12/2026 e continuam na lista: `big-especial-natal` (3m 3,00%, constituição até 31/12/2026 às 15h), `montepio-especial-6m` (2,25%) e `montepio-especial-6m-novos-capitais` (2,50%), ambos "disponível para subscrição até 31/12/2026". O preçário do Montepio em vigor a 03-12-2026 não tem nenhum dos dois. Proposta: remover as três.
- Novo: Santander · Depósito Novo Cliente Santander, 6 meses, TANB 2,00% de 1.000€ a menos de 100.000€. Variante Plus: 2,50% de 100.000€ a 500.000€. Só para novos clientes (conta aberta entre 3/11/2026 e 25/02/2027, primeiro titular, sem conta à ordem aberta depois de 2/11/2024). Depósito feito até 30 dias depois da abertura, subscrição até 31 de março. Mobilização antecipada com perda total dos juros. Renova a 6 meses à taxa em vigor. Um contrato por cliente, sem reforços. FIN: https://www.santander.pt/pdfs/particulares/poupar-e-investir/depositos-a-prazo/dps2/BST-IE-50009278.pdf (Novo Cliente) e https://www.santander.pt/pdfs/particulares/poupar-e-investir/depositos-a-prazo/dps2/BST-IE-50009277.pdf (Plus). Página: https://www.santander.pt/poupancas/deposito-novo-cliente-santander
- BNI Europa: o catálogo tem "DP Natal 1 ano" e "DP Natal 6M", que não temos. Provavelmente campanhas de Natal já encerradas.

## Confirmado hoje em fonte primária

- Preçário BiG (em vigor a 31-12-2026): Super Depósito, Standard, TOP, Novos Montantes.
- Preçário Montepio (em vigor a 03-12-2026): 6 Meses Novos Capitais, Top 3, 6 e 12 meses.
- Preçário ActivoBank (em vigor a 07-12-2026): Novos Clientes, Dinheiro Novo, Dinheiro Novo Plus.
- Página da CGD: Caixa + Valor 3,00%, Novos Recursos 2,60%, 150 Anos 1,60%/1,85%, +Aforro 12 meses 2,25%.
- ABANCA: JÁ 12M Livre 1,750% e Depósito a Prazo Especial 3,00%.

## Data de verificação

`meta.data_verificacao` fica em 2026-12-16. A maior parte das 91 entradas não foi confirmada: os sites de Best, Carregosa, Invest, Bison e BBVA bloquearam a Action, os preçários de Carregosa e Invest deram 403, e a leitura web desta sessão só consegue abrir páginas devolvidas por pesquisa (as ligações guardadas nos dados dão PROVENANCE_REQUIRED).

## Falhou

- Workflow `verificar-depositos.yml` (dispatch manual, porque o agendamento das 07:00 ainda não tinha corrido): o passo "Guardar relatório no repo" falhou com push rejeitado (não fast-forward), porque o `verificar-precarios.yml` fez push antes. A repetição falhou da mesma forma, porque reusa o mesmo commit. O relatório acima foi recuperado do log. A issue não foi aberta.


---

# Segunda passagem, com o Franklin presente (11:00 a 11:25 UTC)

As páginas que de manhã davam PROVENANCE_REQUIRED abriram. Muitas são cópias guardadas: a data vai indicada quando conta.

## Aplicado, aprovado pelo Franklin

`alteracoes-aprovadas.json`: [dry run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53130459739) e [aplicação](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53130478646), ambos com success. A lista passa de 91 para 90 depósitos.

- Saíram `big-especial-natal`, `montepio-especial-6m` e `montepio-especial-6m-novos-capitais`. Nenhum aparece nas listagens atuais do BiG e do Montepio.
- Entraram `santander-novo-cliente` (6 meses, 2,00%) e `santander-novo-cliente-plus` (6 meses, 2,50%), com os dados das FIN de 31/12/2026.

Correção ao que escrevi de manhã: disse que o preçário do Montepio de 03-12-2026 não tinha os dois depósitos Especial 6 Meses. O verificador só não os procura, porque não estão declarados em `data/precarios.json`. A prova da saída é a listagem do site.

## O que tinha falhado

`verificar-depositos.yml` correu até ao fim ([run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53129856857)) depois da correção do PR #30. Relatório gravado e issue #32 aberta.

## Confirmado nesta passagem, sem diferenças

- BiG: todos, incluindo Renda Mensal (1,85% a 6 meses, 2,10% a 12 meses) e GO 2,75%. O 2,10% a 6 meses do `verificar_precarios.py` é mesmo falso positivo.
- Montepio, Finantia, Haitong, BPG, BPI, Atlântico, bunq, Klarna, CTT DP XL, ABANCA DP Grow, Crédito Agrícola DP Net Super, Bison Growth, BBVA a 1 ano.
- Best e Millennium App: iguais, mas lidos num resumo da página e não no texto integral.

## Continua por confirmar, bloqueia a data

- Banco Carregosa: site em manutenção.
- Banco Invest: a página é uma cópia sem data, com taxas antigas, e os PDF não se deixam ler.
- Bison Rendimento Premium: a página dá erro.

BNI Europa: DP Natal a 6 meses (3,00%) e 12 meses (3,15%) têm as mesmas taxas do Não Mobilizável que já está na lista. Não acrescentei.


---

# Terceira passagem, no browser do computador do Franklin (12:25 a 12:45 UTC)

Pedido do Franklin: confirmar o que bloqueava a data e juntar o Fórum do Investidor às fontes de pistas.

## Aplicado

`alteracoes-invest.json`, pela regra de 2/12 (mudanças a entradas que já existem, lidas em fonte primária): [dry run](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53139807759) e [aplicação](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53139932501), ambos com success.

- Banco Invest · Choice Novos Montantes: 2,75% para 3,10% a 3, 6 e 12 meses. Só novos montantes a partir de 18/12/2026.
- Banco Invest · Invest Depósito a Prazo: 3 meses 1,90% para 2,15%, 6 meses 2,10% para 2,40%, 12 e 24 meses 2,25% para 2,60%. A partir de 50.000€: 2,25%, 2,50%, 2,70% e 2,70%.
- Banco Invest · Invest Mais: 180 dias, 2,30% para 2,70%.
- Fonte: as três FIN de 18 de dezembro de 2026 ligadas em https://www.bancoinvest.pt/poupanca-e-investimento/depositos/aplicacoes-a-prazo, lidas em texto integral. Os `url_fin` passam para os ficheiros `_20261218.pdf`.

A pista veio da tabela do JRJordao (https://forumdoinvestidor.pt/topic/187-depositos-a-prazo#p4319, atualizada a 23/12/2026), que dava o Choice a 3,10%.

## Por decidir

- Remover `bison-premium`: a página https://bisonbank.com/pt-pt/servicos-de-private-banking/depositos-a-prazo-rendimento-premium-bison-bank/ dá 404 e a área de Private Banking do site deixou de listar depósitos. O Bison Growth continua com página própria.
- Novo, Bankinter · Depósito TOP: 3 meses 2,50%, 6 meses 3,00%, 12 meses 2,40%, 24 meses 2,50%. De 5.000€ a 250.000€, novos montantes vindos de outras instituições. Mobilização parcial ou total com perda dos juros do montante mobilizado. Renova a 0,50%. https://www.bankinter.pt/poupar-investir-no-bankinter/poupar/deposito-top
- Novo, Bankinter · Depósito Digital: 2,75%, de 5.000€ a 50.000€, novos montantes, só na app e no site, renova a 1,25%. A página do produto diz 3 meses e a listagem https://www.bankinter.pt/poupar-investir-no-bankinter/poupar diz 6 meses: confirmar o prazo na FIN antes de entrar.
- A listagem do Bankinter tem ainda o TOP Premier (2,30% a 2,50%, de 250.000€ a 500.000€) e o Depósito Net (0,15% a 2,30%, a partir de 500€), por ler.

## Confirmado nesta passagem, sem diferenças

- Bison Growth: 3,00% a 12 meses, de 25.000€ a 500.000€.
- Bankinter Net Boas Vindas: 3,00% a 6 meses, de 1.000€ a 100.000€.
- Openbank Novos Clientes Tri: 2,50% a 6 meses, a partir de 1€.
- Tabela do fórum contra o nosso JSON: BiG Super Depósito, ActivoBank, BAI, Best, BNI, Haitong, Finantia, Klarna, bunq, CTT, CGD +Valor, Novobanco e ABANCA Especial batem certo. É só pista, não conta como confirmação.

## Continua a bloquear a data

- Banco Carregosa: o site continua em "manutenção programada" (9 entradas). O preçário no Portal do Cliente Bancário (0235) tem o folheto de taxas de 15-out-2026, anterior às taxas de dezembro.
- Bison Rendimento Premium, até haver decisão sobre a remoção.

`meta.data_verificacao` fica em 2026-12-16.


---

# Quarta passagem: decisões do Franklin (15:25 UTC)

`alteracoes-decisoes.json`, aplicado pelo [workflow](https://github.com/franklinsilvapt-arch/depositos-comparator/actions/runs/53159150408):

- Bison Rendimento Premium fica. A página do produto mudou para https://bisonbank.com/pt-pt/dp-rendimento-premium-teste/ (indicada pelo Franklin), lida a 2027-01-01: 3,00% a 3, 6, 12 e 24 meses, de 5.000€ a 250.000€. O `url` e o `url_fin` foram atualizados. A página tem "teste" no endereço e está marcada como noindex, por isso pode voltar a mudar.
- Novo: Bankinter Depósito Top (`bankinter-top`), 2,50% a 3 meses, 3,00% a 6, 2,40% a 12 e 2,50% a 24, de 5.000€ a 250.000€, só novos montantes de outras instituições. FIN de 01.11.2026 e página do produto lidas a 2027-01-01. A lista passa a 91 depósitos.

Continua a bloquear a data: só o Banco Carregosa (9 entradas), com o site em manutenção. `meta.data_verificacao` fica em 2026-12-16.

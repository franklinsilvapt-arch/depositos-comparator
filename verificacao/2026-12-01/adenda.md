# Adenda de 1 de dezembro de 2026

Escrita depois do `relatorio.md`, com a segunda ronda de confirmações feita no mesmo dia.

## O que o patch faz

`verificacao/2026-12-01/ronda.json` junta três ficheiros, por esta ordem: `alteracoes-klarna.json`, `alteracoes-finantia.json` e `alteracoes-data.json`. São 19 alterações. Simulei a ronda inteira contra o `data/depositos.json` atual e **todas as guardas do `de` passam**.

Dispara o `aplicar-alteracoes.yml` com o caminho `verificacao/2026-12-01/ronda.json`. Corre primeiro com o `dry_run` ligado. O campo do dispatch é obrigatório, deixá-lo em branco faz o GitHub recusar sem erro nenhum nos logs.

Ficam de fora desta ronda, de propósito, as entradas novas do Montepio. O Depósito Especial 6 Meses Novos Capitais a 2,500% e o Depósito Especial 6 Meses a 2,250%, ambos com subscrição até 31/12/2026, estão confirmados na página do banco, mas uma entrada nova precisa de todos os campos obrigatórios e falta-me o `url_fin` de cada um. Diz qualquer coisa e escrevo o patch das duas.

## Efeito no ranking

| prazo | antes | agora |
|---|---|---|
| 3 meses | BiG Super Depósito 4,00% | BiG Super Depósito 4,00%, Klarna passa a segunda com 3,30% |
| 6 meses | BiG Super Depósito 3,50% | BiG Super Depósito 3,50%, Klarna passa a segunda com 3,40% |
| 12 meses | Haitong Premium Não Mobilizável 3,35% | **Klarna 3,57%** |
| 24 meses | Haitong Depósito Premium 3,35% | Haitong 3,35%, agora empatado com o DP Visão da Finantia a 3,35% |

Medianas: 3 meses 2,250% e 6 meses 2,500% sem alteração, 12 meses 2,450% sem alteração, 24 meses de 2,475% para 2,500%.

A primeira pergunta do glossário da página /indice-depositos-a-prazo passa a estar errada: tem a melhor taxa e a mediana a 12 meses em texto fixo, e a melhor taxa deixa de ser 3,35% do Haitong para passar a 3,57% da Klarna.

## Segunda ronda de confirmações

Confirmado, sem alteração:

- Banco Carregosa NextGen Welcome Boost. 3 meses 3,00% e 6 meses 2,80%, mínimo 1.000€, máximo 100.000€, mobilizável com penalização de 80% dos juros, exclusivo do canal NextGen com titulares até 30 anos e contas abertas nos últimos três meses, "Sem prazo de validade pré-definido" (PDF da FIN, welcome-boost.pdf).
- Banco Carregosa NextGen Grow On. 12 meses 2,45%, mínimo 1.000€, máximo 500.000€, mobilizável com penalização total dos juros, reforços permitidos a partir de 500€ (PDF da FIN, grow-on.pdf).

Continua por confirmar, e precisa de um clique teu:

- **Banco BiG.** Tentei quatro caminhos, incluindo o bigonline.pt e a página do preçário. O `big.pt/TaxasDepositos/DepositosPrazo` devolve a página de erro do próprio site, e os outros devolvem "Lamentamos mas a página que procura já não está disponível". Nenhuma taxa do BiG foi reverificada, e o Super Depósito é a melhor taxa do comparador a 3 e a 6 meses. Há páginas de detalhe por produto que não tentei, do género `big.pt/TaxasDepositos/TodosDepositos/Details/PTDP2026040` para o Super Depósito a 3 meses.
- **Banco Carregosa, o resto.** As páginas de depósitos a prazo, a NextGen e a do Bem-Vindo continuam a devolver erro de cliente, e o PDF do preçário de outubro também. Ficam por confirmar o Bem-Vindo, o Christmas Greetings, o Depósito a Prazo, a Poupança Crescente, o Rendimento Mensal, o Win-Win, o Soma e Segue, o Next Move e o Quick Win.
- **Openbank.** A página abriu desta vez, mas mostra outra coisa. O produto publicado é o "Depósito Open 6 Meses Novos Clientes Tri a 2,50% TANB", com código promocional DEPWELCOMEPT, só a 6 meses, juros pagos a cada 3 meses, a partir de 1€ e sem máximo, mobilizável com devolução a 0,20% TANB. A nossa entrada `openbank-tri` tem 3 meses a 2,30%, 6 meses a 2,50% e 12 meses a 2,30%. Os 6 meses batem certo, os 3 e os 12 meses não aparecem na página. Ou o produto encolheu para um prazo só, ou os outros prazos estão noutro sítio. Não mexi.
- **Novo Banco.** Três coisas por resolver. O banner do site diz "Prazo: 12 meses" com 3,25% TANB e 10.000€ a 500.000€, enquanto a página do produto e a listagem dizem 6 meses com os mesmos valores, e a nossa entrada diz 6 meses. O DP Não Mobilizável 2 Anos aparece a 2,75% com mínimo de 500€ e nós temos 2,10% com mínimo de 100.000€, o que é uma diferença grande. O DP Novos Recursos 6 Meses aparece como 1,30% a 1,55% e nós temos 1,30%. Nos três casos a informação veio do resumo da página e não do texto verbatim, porque a parte dos produtos fica para lá do corte de leitura, por isso não serve como confirmação. Nada entrou no patch.

## Pendentes da TAREFA que esta ronda não cobriu

- A Action das 07:00 não correu hoje, por isso não há Excel do Economia e Finanças nem leitura de preçários. Cerca de 60 das 90 entradas não foram reverificadas.
- O post do JRJordao no Fórum do Investidor não foi lido.
- O BPstat não foi consultado. É dia 1, é o dia de ver se o Banco de Portugal publicou média nova para o `data/referencias.json`.

# Verificação de 1 de dezembro de 2026: depósitos a prazo

Comparador: literaciafinanceira.pt/comparador-depositos-a-prazo
Ficheiro: `data/depositos.json`, 90 entradas, `meta.data_verificacao` = 2026-11-16
Taxa de facilidade de depósito do BCE: 2,50%, em vigor desde 16 de setembro de 2026, sem alteração desde a última ronda. Próxima decisão a 17 de dezembro de 2026.

**Nada foi alterado no `data/depositos.json`. Isto é só o relatório.**

## Aviso sobre a Action

Não existe `verificacao/2026-12-01/relatorio.md` gerado pela Action nem issue nova com a etiqueta `verificacao-mensal`. O último commit do repo é de 30 de novembro às 23:39 e a última ronda com pasta própria é a de 2026-11-16. A Action das 07:00 UTC de hoje não produziu nada.

Consequência prática: esta ronda não tem o Excel do Economia e Finanças, não tem a leitura dos preçários em PDF pelo `verificar_precarios.py` e não tem as páginas guardadas em `paginas/`. O que está abaixo foi feito por leitura direta das páginas dos bancos, uma a uma. Vale a pena ver porque é que a Action não correu, porque sem ela os passos 0 a 2 da `TAREFA.md` ficam de fora.

## Mudou

- Klarna, Conta poupança a prazo fixo. A tabela portuguesa subiu em quatro prazos. 3 meses de 2,29% para 3,30%, 6 meses de 2,42% para 3,40%, 12 meses de 2,95% para 3,57% e 18 meses de 3,11% para 3,70%. Os 9, 24, 36 e 48 meses não mudaram, respetivamente 2,54%, 3,15%, 3,19% e 3,24% (klarna.com/pt/conta-poupanca, lido a 1 de dezembro de 2026). Ver a ressalva abaixo, a página contradiz-se.
- Banco Finantia, DP Jump. 6 meses de 3,00% para 3,10% e 12 meses de 3,10% para 3,30% (finantia.com/pt/banca-privada/depositos-a-prazo, 1 de dezembro de 2026).
- Banco Finantia, DP Visão. 24 meses de 3,15% para 3,35%. A página mostra duas variantes, Mobilização Antecipada e Mobilização Semestral, ambas a 3,35% (mesma página, mesma data).
- Banco Finantia, Depósito Não Mobilizável. 6 meses de 2,80% para 2,90%, 12 meses de 2,90% para 3,10% e 24 meses de 2,95% para 3,15% (mesma página, mesma data).
- Banco Finantia, Depósito Mobilizável. 6 meses de 2,55% para 2,65%, 12 meses de 2,65% para 2,85% e 24 meses de 2,70% para 2,90% (mesma página, mesma data).

Efeito no ranking, se estas taxas entrarem:

- 3 meses, o melhor continua o Super Depósito do BiG a 4,00%. A Klarna passa a segunda com 3,30%.
- 6 meses, o melhor continua o Super Depósito do BiG a 3,50%. A Klarna passa a segunda com 3,40%.
- 12 meses, o melhor deixa de ser o Depósito Premium Não Mobilizável do Haitong com 3,35% e passa a ser a Klarna com 3,57%. Mediana a 12 meses sem alteração, 2,450%.
- 24 meses, o melhor continua o Depósito Premium do Haitong com 3,35%, agora empatado com o DP Visão da Finantia. Mediana de 2,475% para 2,500%.

Isto mexe com a primeira pergunta do glossário da página /indice-depositos-a-prazo, que tem a melhor taxa e a mediana a 12 meses em texto fixo.

## Novo

- Banco Montepio, Depósito Especial 6 Meses Novos Capitais. TANB padrão 2,500% e TANB preferencial 3,500% com subscrição de um PPR Garantia de Futuro de pelo menos 1.500€. Prazo 6 meses, mínimo 1.500€, máximo 150.000€, mobilizável, não renovável. A página diz "Depósito disponível para subscrição até 31/12/2026" (bancomontepio.pt/particulares/poupanca-e-reforma/depositos-prazo, 1 de dezembro de 2026). Entra pela regra do 1,00% e não exige domiciliação de ordenado. A taxa preferencial depende de um produto cruzado, por isso a sugestão é entrar com os 2,500% e pôr o resto na nota.
- Banco Montepio, Depósito Especial 6 Meses. TANB padrão 2,250% e preferencial 3,000%, mesma condição do PPR, mínimo 1.500€, máximo 150.000€, mobilizável, subscrição até 31/12/2026 (mesma página, mesma data).
- Caixa Geral de Depósitos, Conta Objetivo Jovem. De 1,000% a 1,500% conforme o saldo, 181 dias, mínimo 100€, titular até 30 anos, mobilização com penalização de juros (cgd.pt, listagem de depósitos a prazo, 1 de dezembro de 2026). Decisão tua. Está acima de 1,00% e não é exclusivo de menores, por isso entraria com `idade_max` 30, mas 181 dias não é um prazo da grelha de 3, 6, 12 e 24 meses.
- Klarna, Conta poupança flex. 2,20% TANB variável, juros diários pagos mensalmente, sem mínimo nem máximo, levantamentos a qualquer momento sem penalização (nota de rodapé de klarna.com/pt/conta-poupanca, 1 de dezembro de 2026). Não é depósito a prazo, por isso não entra neste comparador. Fica aqui como registo.

Estes quatro são propostas. Nada entrou.

## Desapareceu

Nada. Todas as entradas que consegui abrir continuam publicadas na fonte.

## Não consegui confirmar

- Banco BiG, todas as entradas. A página big.pt/TaxasDepositos/DepositosPrazo devolve uma página de erro do próprio site, com o texto "This page can't be displayed" e um incident ID. Isto inclui o Super Depósito, que é a melhor taxa a 3 e a 6 meses do comparador, 4,00% e 3,50%. Precisa de um clique teu.
- Banco Carregosa, tudo menos o Depósito Natal. As páginas de depósitos a prazo, a página NextGen e a página do Bem-Vindo devolvem erro de cliente. Só o PDF do Depósito Natal abriu, e confirma 3 meses 2,50%, 6 meses 2,75% e 12 meses 3,00%, mínimo 5.000€, máximo 150.000€, não mobilizável, só novos montantes e só por homebanking, com "Sem prazo de validade pré-definido". Ficam por confirmar o Bem-Vindo, o Welcome Boost, o Christmas Greetings, o Depósito a Prazo, a Poupança Crescente, o Rendimento Mensal, o Grow On, o Win-Win, o Soma e Segue, o Next Move e o Quick Win.
- Novo Banco, DP Novos Clientes. A nossa entrada diz 6 meses a 3,25%, mínimo 10.000€ e máximo 500.000€. O banner da página do banco diz "Prazo: 12 meses" com "Montante de 10.000€ a 500.000€" e "3,25% TANB". Ou o nosso prazo está errado, ou é um produto novo a 12 meses com os mesmos montantes. Se forem 12 meses a 3,25%, mexe no topo desse prazo. Precisa de um clique teu em novobanco.pt/particulares/poupancas/depositos-a-prazo/dp-novos-clientes-6-meses.
- Novo Banco, DP Não Mobilizável 2 Anos. A nossa entrada diz 2,10%. A página aparenta dizer 2,75%, mas essa parte da página não veio em texto verdadeiro, veio em resumo, e por isso não serve como confirmação. Mesmo problema para o DP Novos Recursos 6 Meses, que a página dá como 1,30% a 1,55% e nós temos 1,30%.
- Openbank, Depósito Trimestral Novos Clientes. As páginas openbank.pt/deposito-prazo e openbank.pt/poupanca-investimento devolvem erro de cliente. A entrada fica como está, 3 meses 2,30%, 6 meses 2,50% e 12 meses 2,30%.
- Klarna, contradição na própria página. A tabela dá 3,30% a 3 meses e até 3,70% a 18 meses, e o título diz "Até 3,70%". A nota de rodapé 2 da mesma página diz "taxas TANB garantidas entre 1,84% e 3.24% para prazos de 3 a 48 meses", e a caixa de resumo diz "3,30% - 3,24% (TANB) entre 3 e 48 meses". As três versões não batem certo. A tabela do produto é a fonte mais específica, mas como isto mexe na melhor taxa a 12 meses do comparador, convém confirmares à vista antes de aplicar. A página também se contradiz no levantamento antecipado, a caixa de resumo permite nos primeiros 14 dias e a nota de rodapé diz que não é permitido.
- As restantes 60 e tantas entradas (ActivoBank, Atlântico Europa, BBVA, BNI Europa, Banco Best, Banco CTT, Banco Invest, Banco Português de Gestão, Bankinter, ABANCA, Crédito Agrícola, Millennium BCP, Santander, bunq e os restantes produtos de CGD, BPI e Montepio) não foram reverificadas nesta ronda. Sem a Action não houve leitura de preçários nem Excel, e abrir todos os sites um a um não cabia na sessão. As que abri estão confirmadas acima.
- Fórum do Investidor, post do JRJordao. Não foi lido nesta ronda.
- BPstat, média dos novos depósitos do Banco de Portugal. Não foi verificada. É dia 1, por isso é o dia de ver se há valor novo para o `data/referencias.json`.

## Confirmado sem alteração

- Haitong Bank, Depósitos a Prazo Não Mobilizáveis. 3 meses 3,05%, 6 meses 3,20%, 12 meses 3,25% e 24 meses 3,30%, sem limite mínimo nem máximo, sem mobilização antecipada.
- Haitong Bank, Depósitos a Prazo Mobilizáveis. 3 meses 3,00%, 6 meses 3,15%, 12 meses 3,20% e 24 meses 3,25%.
- Haitong Bank, Depósito Premium Não Mobilizável. 3 meses 3,15%, 6 meses 3,30% e 12 meses 3,35%, mínimo 50.000€.
- Haitong Bank, Depósito Premium Mobilizável. 6 meses 3,25%, 12 meses 3,30% e 24 meses 3,35%.
- BAI Europa, Depósito a Prazo Não Mobilizável. 3 meses 2,60%, 6 meses 3,15% e 12 meses 3,25%, mínimo 1.000€.
- BAI Europa, Depósito a Prazo Novos Clientes. 3 meses 2,60% e 6 meses 3,15%, mínimo 2.500€, exclusivo para novos clientes com conta aberta há menos de 90 dias.
- Bison Bank, DP Bison Rendimento Premium. 3,00% a 3, 6, 12 e 24 meses, mínimo 5.000€, máximo 250.000€.
- Banco Carregosa, Depósito Natal. 3 meses 2,50%, 6 meses 2,75% e 12 meses 3,00%.
- Caixa Geral de Depósitos, DP Caixa Novos Recursos 6 meses 2,60% e Depósito Caixa + Valor 12 meses 2,50%.
- Banco Montepio, Depósito 6 Meses Novos Capitais 2,700% e Depósito TOP 12 Meses 2,500%.
- BPI, DP BPI Novos Clientes, 2,5% a 180 dias, mínimo 250€ e máximo 100.000€.

## Estado das regras

Nenhuma entrada tem `a_confirmar` a true e nenhuma nota diz "A CONFIRMAR". A regra de inclusão do `meta.regra_inclusao` continua alinhada com a `TAREFA.md`, TANB igual ou superior a 1,00%.

## Próximo passo

Aprovas ou corriges o que está em "Mudou" e em "Novo", e só depois é que se escrevem os patches em `verificacao/2026-12-01/` e se dispara o `aplicar-alteracoes.yml` com o caminho do `ronda.json`. Nada no `data/depositos.json` foi tocado.
## Acrescento das 17:00 UTC (execução de teste)

Leitura da API das GitHub Actions (GET /repos/franklinsilvapt-arch/REPO/actions/workflows): funcionou nos três repos, sem erro. O `aplicar-alteracoes.yml` aparece e está ativo em depositos-comparator, corretoras-comparator e savings-comparator. Não disparei nenhum workflow.

As rondas foram aplicadas às 16:51 e 16:52 UTC, antes de o `complemento.md` desta pasta ter sido publicado. O resultado da reverificação das entradas que faltavam está nesse ficheiro.
- O patch do Novo Banco DP Não Mobilizável 2 Anos já está em produção a 2,75%, com mínimo de 500€. A FIN fin_dp_nao_mobilizavel_2_anos.pdf (8051/2, 08/2026) lida às 16:50 ainda dizia 2,10%, com mínimo de 100.000€. Os 2,75% vêm do cartão da listagem. Convém confirmar à vista qual FIN está em vigor.
- As 14 mudanças e os 9 depósitos novos do complemento não entraram. Por exemplo, a entrada ActivoBank Novos Clientes continua a 3,00% a 3 meses, e a página diz 3,50% a 180 dias.

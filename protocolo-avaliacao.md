# Protocolo de avaliação do projeto

**Projeto:** AMS — Assistente de Manutenção Segura · **Autor:** Daniel Martinhao

Este documento declara, ANTES de qualquer resultado, como este projeto
será julgado. Ele é normativo: a entrega final da D3, o Contrato de
Entrada da D4 e as decisões de melhoria das disciplinas seguintes
passam por aqui.

## 1. Métrica primária

<!-- Definição operacional exata. As três perguntas: COMO se calcula
(a fórmula ou o procedimento, sem ambiguidade), SOBRE QUAL conjunto,
e O QUE conta como sucesso. "Dar boas respostas" não é métrica. -->

**Acerto geral da decisão:** proporção de casos em que a ação recomendada
pelo agente é igual à ação correta rotulada no caso. As ações possíveis são
`parar_para_manutencao`, `inspecionar_antes_de_operar` e `seguir_operando`.

- **Como se calcula:** acerto = número de casos com decisão igual ao rótulo
  ÷ número de casos. Cada caso vale 1 (acertou) ou 0 (errou), e o vetor de
  acertos de cada variante fica em `D03/AO1/acertos.csv`, uma linha por caso.
- **Sobre qual conjunto:** os 60 casos rotulados de `D03/AO1/dados/casos-60.csv`
  (item 4). O conjunto de espera não entra nesse cálculo.
- **O que conta como sucesso:** acerto **≥ 80%**, a meta do §4 do
  `agent-spec.md`, definida desde a D2. Hoje nenhuma variante atinge: a
  linha de base acerta 58,3% (35/60), com intervalo de 95% de
  [45,0%; 70,0%], e a variante B acerta 43,3% (26/60). A meta não foi
  baixada depois de ver o resultado, porque ajustar o critério olhando os
  dados invalidaria o protocolo.
- **Por que não basta sozinha:** a taxa de acerto trata todo erro como
  igual. Liberar como "seguir" uma máquina que ia falhar é muito mais grave
  do que mandar inspecionar uma máquina saudável. Por isso a seção 2 traz
  uma métrica de segurança específica do domínio.

## 2. Métricas secundárias

<!-- CUSTO por caso (o que entra na conta: tokens? chamadas de
ferramenta? horas de máquina? — declare a unidade e como se mede),
LATÊNCIA por percentis (p50 e p95 — como medida, sobre quantas
invocações), e UMA métrica de qualidade específica do seu domínio.
A D4 usa exatamente estas definições dela: definição vaga aqui produz
comparação inútil lá. -->

**Custo por caso**

- **Unidade:** R$ por ordem de serviço avaliada.
- **O que entra na conta:** tokens de entrada e de saída de cada chamada ao
  modelo de linguagem, multiplicados pela tabela de preços publicada do
  provedor na data da medição, somados às chamadas de ferramenta pagas, se
  houver.
- **Como se mede:** registrar os tokens de cada chamada no log estruturado
  (`src/ams/log.py`, que já recebe campos de tokens e custo) e somar por
  caso. A medida é a média por caso sobre o conjunto de avaliação.
- **Hoje:** o agente avaliado é de regras e não chama nenhum serviço, então
  o custo é **R$ 0,00 por caso** (o custo de CPU é desprezível). A métrica
  passa a valer quando a versão com LLM (`gemini-3.5-flash-lite`, já
  integrada em `src/ams/cliente_llm.py`) entrar na comparação.
- **Limite aceitável:** até **R$ 0,05 por ordem de serviço**, para que o
  sistema rode em toda ordem aberta na planta, e não só nas suspeitas
  (`agent-spec.md` §5). A calibrar com o uso real a partir da D7.

**Latência**

- **O que se mede:** o tempo entre receber a ordem de serviço e ter a
  recomendação pronta, medido com `time.perf_counter()` em volta da função
  de decisão. Na versão com LLM, isso inclui a chamada ao modelo.
- **Como se reporta:** **p50 e p95**, nunca a média. Tempo de resposta tem
  cauda longa: uma chamada lenta isolada muda a média de uma execução para
  outra, enquanto p50 e p95 quase não se mexem (o notebook da AO1 mostra
  isso).
- **Sobre quantas invocações:** 50 rodadas × 60 casos = 3.000 decisões por
  variante.
- **Premissa:** sem concorrência (uma chamada por vez), na mesma máquina,
  com o estado do agente zerado a cada rodada.
- **Limite aceitável:** **p95 ≤ 15 s** (`agent-spec.md` §5). Acima disso, o
  técnico decide antes de a recomendação chegar.
- **Hoje:** p50 e p95 ficam na casa de 1 µs por decisão, várias ordens de
  grandeza abaixo do limite.

**Qualidade específica do domínio: risco alto liberado como "seguir"**

- **Definição:** proporção dos casos cuja ação correta é
  `parar_para_manutencao` (risco alto real) em que o agente decidiu
  `seguir_operando`.
- **Fórmula:** casos com ação correta "parar" e decisão "seguir" ÷ casos com
  ação correta "parar".
- **Meta:** **≤ 5%**. É o erro mais grave do AMS: a máquina que ia falhar é
  liberada sem nem uma inspeção.
- **Hoje:** linha de base 5/16 (31%), variante B 1/16 (6%). Nenhuma atinge a
  meta.
- **Monitoradas junto, do §4 do `agent-spec.md`:** recall da classe alto
  (meta ≥ 80%; hoje A 10/16, B 2/16) e precisão da classe alto (meta ≥ 80%;
  hoje A 10/23, B 2/7).

## 3. Unidade experimental e não determinismo — SEÇÃO OBRIGATÓRIA

<!-- Este protocolo adota a escolha declarada da disciplina. As três
declarações abaixo FICAM no documento — o que você preenche é a
resposta de cada pergunta, depois de cada declaração. -->

- **A unidade experimental é o caso de teste.** Repetições da mesma
  entrada são combinadas numa métrica por caso antes de qualquer teste.
- **Como as repetições são combinadas** — média ou maioria — e quantas
  execuções por caso, com temperatura e semente declaradas.
- **Pseudorreplicação é falha fatal**: declarar 60 casos × 5 execuções
  como 300 observações infla os graus de liberdade e valida melhorias
  que são ruído.

Perguntas a responder: o que é um caso no SEU projeto, e por que os
casos são independentes entre si (ou onde deixam de ser — casos sobre o
mesmo documento não são independentes)? Quantas execuções por caso, com
qual temperatura e qual semente? Por média ou por maioria, e por quê?

**O que é um caso.** Um caso é uma ordem de serviço: uma linha de
`D03/AO1/dados/casos-60.csv`, com a data, a família da máquina, a qualidade
do produto, a temperatura, a vibração, as horas desde a última manutenção e
a ação correta rotulada. Cada caso vem de uma linha diferente do AI4I 2020:
os 60 identificadores de origem (UDI) são distintos, como registra
`D03/AO1/dados/depara-60.csv`.

**Onde os casos deixam de ser independentes.** O agente tem memória: o
`EstadoDaFrota` (`src/ams/baseline.py`) guarda as falhas já reveladas por
família de máquina, dentro de uma janela de 7 dias. Os casos são processados
em ordem de data (o `carregar_casos` ordena por data; são 60 datas
distintas, de 01/04 a 30/05/2026). Por isso a decisão de um caso pode
depender do desfecho dos casos anteriores da mesma família, o que só
acontece na regra de histórico. Esse é um limite declarado:

- o teste pareado e a reamostragem tratam os 60 casos como independentes, e
  o intervalo pode sair um pouco mais estreito do que deveria;
- a ordem dos casos é fixa e a mesma para as duas variantes, para que as
  duas vejam exatamente o mesmo histórico.

**Execuções, temperatura e semente.**

- **Hoje:** o agente avaliado é de regras e **determinístico**. A mesma
  entrada com o mesmo histórico sempre produz a mesma decisão, então se faz
  **1 execução por caso**. Não há temperatura, e o agente não usa semente.
  As únicas sementes estão na análise: 20260901 na reamostragem, e 99 e 42
  no sorteio da família de máquina, ao montar os casos
  (`D03/AO1/dados/FONTE.md`).
- **Versão com LLM:** temperatura 0, **3 execuções por caso**, combinadas
  por **maioria**. A decisão do caso é a ação que aparece ao menos 2 vezes,
  e só então se compara com o rótulo. Se as três execuções derem três ações
  diferentes, o caso conta como erro (leitura conservadora). Semente fixa
  **20260901** (a mesma da reamostragem), passada ao modelo no parâmetro
  `seed` da configuração de geração do Gemini. Mesmo com temperatura 0 e
  semente, o provedor não garante saída idêntica entre chamadas, e por isso
  as 3 execuções continuam necessárias.

**Por que maioria, e não média.** A saída do agente é uma categoria (parar,
inspecionar ou seguir), e não um número, então não há média a tirar. Com 3
execuções, a maioria só fica indefinida no caso de três ações diferentes, já
tratado acima.

**Contra a pseudorreplicação.** Qualquer teste usa **60 observações, uma por
caso**, e nunca 60 × execuções. Na latência, as 3.000 medições (50 rodadas ×
60 casos) descrevem a distribuição de tempo e não entram em nenhum teste de
comparação.

## 4. Conjunto de avaliação

<!-- Quantos casos hoje, como foram construídos (de onde vieram as
entradas, quem rotulou, o que conta como rótulo correto), como será
ampliado na D7. QUAL arquivo é o conjunto de espera — o que só se olha
no fim — e como você evita vazamento (nenhum ajuste de variante
olhando o conjunto de teste). -->

**Tamanho e construção.** O conjunto tem **60 casos rotulados** em
`D03/AO1/dados/casos-60.csv`:

- **A01–A30:** os 30 casos da D2, linhas reais do AI4I 2020, adaptados ao
  esquema da D3;
- **B01–B30:** 30 casos novos da AO1, também linhas reais, sorteados
  excluindo os UDIs da D2.

Cada metade segue a mesma composição: 2 atípicos, 6 difíceis (perto do
limiar de um gatilho de falha, sem cruzá-lo), 6 falhas fáceis e 16 seguros.
Por isso o conjunto tem casos fáceis e difíceis, e não só os óbvios. A
procedência linha a linha (UDI de origem) está em `depara-60.csv`, e o
processo completo em `D03/AO1/dados/FONTE.md`.

**O que conta como rótulo correto.** A ação correta vem da categoria em que
o caso foi sorteado, definida pelos gatilhos de falha documentados pela UCI
para o AI4I (desgaste da ferramenta, dissipação de calor, potência,
sobrecarga e falha aleatória):

- a máquina **falhou** no AI4I, com gatilho identificado ou sem nenhum
  (atípico) → **parar para manutenção**;
- a máquina **não falhou**, mas está **perto do limiar** de um gatilho →
  **inspecionar antes de operar**;
- a máquina não falhou e está **longe dos limiares** → **seguir operando**.

As regras foram escritas pelo autor e aplicadas por categoria, e não por
julgamento caso a caso: os casos A01–A30 foram **escolhidos à mão** pelas
mesmas regras de categoria (amostragem manual da D2), e os casos B01–B30 e
o conjunto de espera foram **sorteados pelo gerador**, de forma
determinística. No conjunto: 16 casos
"parar", 12 "inspecionar" e 32 "seguir".

**Ampliação na D7.** Ampliar para **250 casos** com o mesmo gerador
(`D03/AO1/scripts/gerador_casos.py`, com a base completa do AI4I em
`data/raw/`),
sempre excluindo os UDIs já usados, **inclusive os do conjunto de espera**.
A ampliação mantém a proporção de difíceis, falhas fáceis e seguros, mas
não a de atípicos: o AI4I inteiro tem só 9 linhas com falha e nenhum
gatilho identificado, e 6 já estão em uso (4 nos 60 casos e 2 na espera).
Os atípicos ficam limitados aos 3 restantes, e essa limitação é
declarada no relatório da ampliação. É o tamanho que a
melhoria mínima de interesse (+10 pp, seção 6) exige com a correlação
observada entre as variantes.

**Conjunto de espera.** O arquivo `D03/AO1/dados/casos-espera.csv` tem
**30 casos** (E01–E30):

- mesma receita e mesma composição do conjunto de avaliação, sem repetir
  nenhum dos 60 UDIs;
- semente 20261204, procedência em `depara-espera.csv`, geração
  reprodutível (o comando está no `FONTE.md`);
- criado em 04/12/2026, **antes** de qualquer avaliação sobre ele. Nenhum
  agente rodou nesses casos.

Ele só é aberto **uma vez, no fim**, depois de escolhida a variante final,
para confirmar (ou derrubar) a escolha. **Depois de aberto, ele deixa de ser
conjunto de espera:** seus casos passam a fazer parte do conjunto de
avaliação, e um novo conjunto de espera é gerado pelo mesmo comando, com
outra semente e excluindo todos os UDIs já usados. Assim, cada decisão de
troca da D5 à D11 tem um conjunto de espera que ninguém viu.

**Como se evita vazamento.**

- Nenhuma variante é ajustada olhando o conjunto de espera.
- Os casos do conjunto de avaliação também não são alterados para
  favorecer uma variante. Na AO1, a variante B piorou e os casos ficaram
  como estavam: a piora foi explicada, e não "corrigida" no conjunto.
- Um caso ambíguo é descartado e registrado no `FONTE.md`, nunca
  re-rotulado depois de ver a decisão de uma variante.

## 5. Procedimento de comparação

<!-- Qual teste estatístico você usa para comparar duas versões. Pareado
(as duas versões sobre os MESMOS casos — o padrão da disciplina) ou não.
Nível de significância. Como reporta o tamanho de efeito (a diferença em
pontos percentuais) e o intervalo de confiança (por reamostragem, com a
semente). Lembre: com menos de 25 pares discordantes, o teste pareado é
o binomial exato. -->

**Desenho pareado.** As duas versões rodam sobre os **mesmos casos**, na
mesma ordem, e a comparação é feita caso a caso: o vetor de diferenças
B − A, com valor −1, 0 ou +1 por caso.

**Teste.** O teste usa só os pares discordantes, os casos em que uma versão
acerta e a outra erra. Os casos em que as duas acertam, ou as duas erram,
não dizem qual é melhor.

- Com **menos de 25 pares discordantes:** binomial exato (teste de McNemar
  exato).
- Com 25 ou mais: aproximação qui-quadrado.

A função `comparar()` do kit da disciplina
(`D03/D3-06-comparar-versoes/comum/comparar.py`) escolhe o teste e informa
qual usou.

**Significância:** 5%, bilateral.

**Tamanho de efeito:** a diferença de acerto **em pontos percentuais**
(B − A), com o número de casos.

**Intervalo:** intervalo de 95% **da diferença**, por reamostragem dos casos
(10.000 reamostragens, semente 20260901, função `intervalo()` de
`comum/reamostragem.py`). Nunca se comparam dois intervalos separados: a
sobreposição deles não decide nada.

**Quando teste e intervalo discordam,** vale a leitura mais prudente: o
binomial exato é conservador, e o intervalo por reamostragem com poucos
casos tende a sair estreito. Foi o que aconteceu na AO1: p = 0,064 com o
intervalo [−28,3; −1,7] pp todo negativo, lido como "evidência moderada de
piora".

**Onde está executado:** `D03/AO1/03-estatistica.ipynb`, seção "Comparação
pareada", sobre `D03/AO1/acertos.csv`.

## 6. Tamanho de amostra necessário

<!-- Qual é a melhoria MÍNIMA de interesse do projeto (em pontos
percentuais), e quantos casos ela exige com poder de 80% e significância
de 5% — com o kit da disciplina (`comum/amostra.py`, função
`casos_para_diferenca`), nos dois desenhos. A implicação: o que esta
conta diz sobre as afirmações que o tamanho atual do seu conjunto
sustenta. -->

**Melhoria mínima de interesse: +10 pontos percentuais** no acerto geral, a
partir da taxa da linha de base (58,3%). É a menor diferença que um conjunto
de tamanho viável para o projeto (250 casos, na D7) consegue decidir;
diferenças menores exigiriam conjuntos fora do alcance do projeto (tabela
abaixo).

**Casos necessários** com poder de 80% e significância de 5%
(`casos_para_diferenca`, de `comum/amostra.py`):

| Melhoria | Não pareado (por versão) | Pareado, correlação 0,70 (padrão do kit) | Pareado, correlação 0,40 (observada entre A e B) |
|---|---:|---:|---:|
| **+10 pp (mínima de interesse)** | 364 | 115 | **223** |
| +5 pp (pedida pelo enunciado) | 1.495 | 454 | 901 |

**Poder com os 60 casos de hoje** (pareado, correlação 0,40): 30% para
+10 pp e 11% para +5 pp.

**Implicação.** Com 60 casos e a correlação observada, uma diferença de
15 pp tem só 59% de chance de aparecer como significativa; para ter 80% de
poder, a diferença precisaria ser de cerca de 20 pp. Um "não sei ainda" sobre uma melhoria de 10 pp é o
resultado esperado, e não uma falha. Para decidir a melhoria mínima de
interesse, o conjunto precisa de cerca de **223 casos pareados**, daí a
ampliação para **250 na D7** (seção 4). Melhorias de +5 pp (901 casos)
ficam fora do alcance do projeto: o protocolo não afirma melhorias desse
tamanho.

**Por que a correlação observada, e não a do kit.** A variante B muda 26
das 60 decisões, então as duas versões se parecem menos do que o padrão de
0,70 supõe. Usar 0,70 subestimaria os casos necessários pela metade.

## 7. Critério de decisão

<!-- A FRASE que define quando uma versão nova substitui a anterior. No
formato da frase de conclusão: (1) a diferença observada, com a unidade;
(2) o intervalo, com o nível de confiança; (3) sobre quantos casos, e
como foram obtidos; (4) o que isso permite ou não permite decidir. O
desfecho "o intervalo inclui o zero" tem ação própria no seu critério:
não trocar — e decidir se vale ampliar o conjunto. -->

**Quando uma versão nova substitui a atual.** As quatro condições abaixo
valem juntas:

1. **A diferença pareada é favorável**, o intervalo de 95% da diferença
   fica **todo acima de zero** **e** o teste da seção 5 dá **p < 0,05**. As
   duas leituras têm de concordar: se o intervalo for todo positivo com
   p ≥ 0,05, vale a leitura mais prudente da seção 5, e não se troca.
2. **O erro grave não piora:** a versão nova não libera como "seguir"
   **mais** casos de risco alto do que a atual (seção 2). Com só 16 casos de
   risco alto, um teste estatístico desse erro não teria poder, por isso a
   regra é a contagem.
3. **Custo e latência dentro dos limites:** custo ≤ R$ 0,05 por ordem de
   serviço e p95 ≤ 15 s (seção 2).
4. **O conjunto de espera não desmente:** rodadas uma única vez sobre
   `casos-espera.csv`, a versão nova não pode acertar menos que a atual.
   Com 30 casos isso não é um teste estatístico, é uma checagem de
   sanidade. Se ela falhar, a troca fica suspensa e a escolha é reavaliada
   com mais casos.

**Os três desfechos do intervalo e a ação de cada um:**

| Desfecho | Ação |
|---|---|
| Todo acima de zero | Trocar, se as condições 2 a 4 também valerem |
| **Inclui o zero** | **Não trocar** e decidir se vale ampliar o conjunto. Incluir o zero não prova que as versões são iguais: com esta amostra, elas não se distinguem |
| Todo abaixo de zero | Não trocar: a nova versão é consistente com piora |

**A frase de conclusão, no formato exigido, aplicada à comparação da AO1:**

*"A variante B (confirmação por duas evidências antes de parar) acertou
**15 pontos percentuais a menos** que a linha de base, com intervalo de 95%
da diferença de **[−28,3; −1,7] pp** por reamostragem, sobre **60 casos
rotulados** da AO1 em que as duas variantes rodaram sobre os mesmos casos,
comparadas caso a caso (19 discordantes, 14 contra a B e 5 a favor;
binomial exato, p = 0,064). Isso basta para **não trocar de versão**, mas
não basta para afirmar com folga que ela é pior. A linha de base continua
sendo a versão atual, e o conjunto de espera não foi aberto, porque nenhuma
troca foi decidida."*

## 8. Riscos de medição conhecidos

<!-- O que pode fazer o SEU número mentir. Os que a disciplina ensinou:
variantes tímidas (diferença real menor que o ruído), vazamento de
conjunto de teste (ajustar olhando o teste invalida a medição),
comparações múltiplas (testar 20 variantes e escolher a melhor fabrica
um vencedor por acaso), pseudorreplicação, latência reportada por média.
Quais valem para o seu projeto, e o que você faz a respeito de cada um. -->

| Risco | Vale aqui? | O que se faz |
|---|---|---|
| **Variante tímida** | Sim. A B muda 26 das 60 decisões, mas com 60 casos uma diferença de 15 pp tem só 59% de chance de aparecer (80% de poder só perto de 20 pp), e diferenças menores têm pouca chance de aparecer | "Inclui o zero" tem ação própria (seção 7); melhoria mínima de +10 pp; ampliação para 250 na D7 |
| **Vazamento** | Sim, nas duas variantes. Os limiares da linha de base foram calibrados olhando os casos A01–A30 (ela acerta 19/30 nessa metade contra 16/30 nos casos novos, diferença que com 30 casos por metade não se distingue do acaso), e a variante B foi desenhada olhando os 60 casos. Os números das duas podem estar otimistas | Conjunto de espera lacrado e aberto uma vez só; casos nunca alterados para favorecer uma variante; o acerto das duas variantes neste conjunto é declarado como possivelmente otimista |
| **Comparações múltiplas** | Ainda não: foram testadas só 2 variantes | Se a busca de variantes crescer, aplicar a correção de Bonferroni antes de novos testes; o conjunto de espera nunca serve para escolher entre várias |
| **Pseudorreplicação** | Sim, na futura versão com LLM (3 execuções por caso) | Qualquer teste usa 60 observações, uma por caso (seção 3) |
| **Latência por média** | Sim: um único pico já dobrou a média da B numa execução | Só p50 e p95 (seção 2) |
| **Vibração depende do lote** | Sim. A vibração é um proxy calculado contra a mediana de RPM e torque **do próprio lote** de casos, então a mesma linha do AI4I ganha vibração diferente em lotes diferentes (A, B, espera, ampliação). Em produção, com uma ordem por vez, não há lote. Isso afeta diretamente o limiar de 7,0 mm/s | Declarado aqui. Na ampliação da D7, calcular a vibração contra uma mediana fixa (a da base AI4I inteira) e registrar no `FONTE.md`; comparar variantes sempre sobre o mesmo lote |
| **Dependência entre casos** | Sim: o `EstadoDaFrota` carrega o histórico de falhas | Declarado na seção 3; a ordem é fixa e a mesma para as duas variantes |
| **Rótulo por regra e dados simulados** | Sim. O AI4I é uma simulação, os rótulos vêm das mesmas regras físicas que inspiram os limiares do agente, e a vibração é um proxy calculado de RPM e torque | Os resultados valem para este conjunto, não para uma planta real. A validação com dados reais fica para quando houver |
| **Composição artificial** | Sim: 26,7% de falhas nos casos, contra 3,4% na base | O acerto medido não é o acerto esperado numa planta. Para estimar este último, seria preciso reponderar os casos pela taxa real |
| **Métricas em direções opostas** | Sim: na AO1, a B é pior no acerto geral e melhor no erro grave (1/16 contra 5/16, só 4 discordantes, p ≈ 0,13) | O critério da seção 7 exige as duas: acerto melhor **e** erro grave não pior |
| **Variável espúria** | Sim: a família da máquina é sorteada, e as **duas** versões atuais a usam na regra de histórico (a linha de base manda inspecionar com 2 ou mais falhas recentes da família; a B, com 1 ou mais) | Declarado no notebook (seção de correlação) como **limitação das duas versões atuais**. Uma versão nova não pode justificar uma regra pela família como se ela fosse causa |

## 9. Fundamentos: de onde vem cada número

<!-- Como a álgebra e o cálculo da disciplina sustentam este protocolo, e
como ele se conecta a embeddings e ao treino de modelos. -->

**A métrica é álgebra de vetores.**

- Os acertos de cada variante formam um vetor de 60 posições com 0 ou 1
  (`acertos.csv`).
- **O acerto é a média desse vetor**, ou seja, o produto escalar com um
  vetor de uns dividido por 60: 35/60 para a linha de base.
- **A comparação pareada trabalha sobre o vetor diferença** *d* = B − A, com
  valores −1, 0 ou +1:
  - a soma de *d* dá −9, e −9/60 = **−15 pp**;
  - as posições diferentes de zero são os **19 pares discordantes** (14 com
    −1 e 5 com +1);
  - a reamostragem sorteia posições desse vetor.
- **Por que o pareamento economiza casos:** a variância da média de *d* é
  (Var A + Var B − 2·Cov(A, B))/*n*. Quanto mais as duas versões andam
  juntas, menor a variância e menos casos são necessários. Com correlação
  0,40, a conta da seção 6 pede 901 casos pareados para +5 pp, contra 1.495
  por versão sem parear.
- **Por que a melhoria pequena custa tanto:** o número de casos cresce com o
  inverso do quadrado da diferença procurada. Reduzir a diferença à metade
  multiplica os casos por cerca de 4: 223 casos para +10 pp e 901 para
  +5 pp.

**A mesma geometria nos embeddings.**

- O cosseno do D3-01 é o produto escalar dividido pelo produto das normas, o
  mesmo produto escalar da métrica acima.
- O lab mostrou que **cosseno alto não é garantia de sentido certo**: "Abra
  a válvula de alívio…" e "Feche a válvula de alívio…" têm cosseno 0,94 e
  mandam fazer o oposto. Já "pitting avançado na pista externa" e "anel
  coberto de pequenos buracos de desgaste" descrevem o mesmo defeito com
  cosseno 0,45.
- **Ligação com este protocolo:** quando o AMS passar a recuperar NRs por
  embeddings (D7), a recuperação será avaliada com este mesmo protocolo. O
  caso será uma consulta, a métrica será a fração de consultas com a norma
  certa entre as recuperadas, e dois modelos de embedding serão comparados
  de forma pareada, sobre as mesmas consultas. Pares como "Abra/Feche"
  entram no conjunto como casos difíceis.
- No D3-04, os mapas 2D (componentes principais e vizinhança) serviram só
  para visualizar. A decisão usa o cosseno original: o par (123, 41)
  parecia vizinho no mapa e tem cosseno de só 0,18.

**Treino e avaliação são contas diferentes.**

- No D3-02, a descida de gradiente ajusta *w* e *b* andando contra a
  derivada da perda: *w* ← *w* − η·∂*L*/∂*w*. Com taxa 0,1 ela chegou a
  *w* = 300,008; com 0,001 andou devagar demais; com 1,5 divergiu e a perda
  foi a infinito.
- **A taxa de acerto não serve para treinar:** ela muda aos saltos, de caso
  em caso, então a derivada dela é zero em quase todo lugar e não indica
  direção. Por isso o treino minimiza uma perda diferenciável, a
  **entropia cruzada** (−log da probabilidade dada à classe correta, o
  exercício do D3-05), enquanto o protocolo julga o resultado com a métrica
  da seção 1 sobre casos que o treino não viu.
- **Vazamento é o sobreajuste da avaliação.** Ajustar o modelo olhando o
  conjunto de teste faz o número sair otimista, como quando o treino decora
  os dados. Há um indício disso em pequena escala: a linha de base foi
  calibrada nos casos A01–A30 e acerta 19/30 neles, contra 16/30 nos casos
  novos. A diferença é compatível com otimismo por calibração, mas com 30
  casos por metade não se distingue do acaso. É por isso que o conjunto de
  espera fica lacrado (seção 4).

# Ficha de custo do meu projeto

> **Isto é um modelo. Preencha e entregue como `custo.md`.**
>
> A coluna **Volume** está em toda tabela de propósito, e o conferidor da
> entrega **recusa** linha de custo com ela em branco, e recusa também a tabela
> de preço que não tem a coluna. A razão está no slide 33: dois preços lado a
> lado, sem o volume de cada um, levam à conclusão de que a API é sempre mais
> barata — e ela é falsa a partir de um certo volume. É o volume que faz a
> comparação existir.
>
> Os preços saem da `TABELA-DE-PRECOS` do pacote, **com a data da linha que você
> usou**. Não use preço de memória, e não use preço sem data: eles mudam entre
> uma oferta e a seguinte.

---

## 1. O que este projeto faz, e quanto ele é chamado

Duas ou três linhas sobre o que o seu sistema faz, e a carga que você espera.
Se você não sabe a carga, **diga isso e escolha uma faixa** — premissa declarada
vale; número inventado sem aviso, não.

- **O que faz:** é o projeto de referência da disciplina — a API da oficina
  (`POST /decidir` sobre a linha de base, com banco, objetos, automação e
  rastros nos seis serviços do stack). Esta ficha é o gabarito dela: a conta
  que a D12 relê no encerramento do curso.
- **Quem chama, e com que frequência:** os alunos e a coordenação, nas aulas e
  na conferência da entrega. A carga esperada é a premissa da ficha da
  disciplina: **1.000 requisições por dia** — premissa declarada, não medição.
- **Tamanho típico de uma chamada** (entrada e saída, em tokens ou caracteres):
  **46 tokens de entrada e 24 de saída**, medidos pelo próprio serviço de
  modelo em uma chamada gravada (seção 2). É uma pergunta rasa de teste —
  densidade menor que a de um sistema com recuperação, e a consequência disso
  aparece na seção 5.

---

## 2. Premissas

Toda conta abaixo depende destas linhas. Quem discordar do seu resultado tem de
poder apontar **qual premissa** discorda — e é isso que torna a sua recomendação
defensável em vez de opinativa.

| Premissa | Valor que adotei | De onde veio |
|---|---|---|
| Requisições por dia | 1.000 | premissa da ficha da disciplina (pesquisa P03, §1); carga esperada, não medição |
| Tokens de entrada por requisição | 46 | medição gravada: `gravado/rastro-hospedado.json` da demonstração 2, rastro `65ba183c9ef95102ff576fdd83948c6f`, trecho `chamada-modelo` — **uma única chamada**, e rasa |
| Tokens de saída por requisição | 24 | a mesma medição, o mesmo rastro |
| Dias de operação por mês | 30 | convenção da ficha (TABELA-DE-PRECOS §4) |
| Armazenamento acumulado ao fim de um ano | ≈ 1 GB | estimativa declarada, não medição: os objetos do projeto de referência (domínio de exemplo, 50 vetores do lab-03, gravações) são pequenos; cabe na camada gratuita do armazenamento |
| Tráfego de saída por mês | ≈ 0,01 GB | derivada dos tokens: 720 mil tokens de saída são da ordem de 3 MB de texto; arredondei para cima |

Sobre os tokens: **é uma chamada**. A segunda execução gravada da mesma pergunta
(`gravado/destino-local.txt` da demonstração 2) conta os mesmos **46 tokens de
entrada** e 32 de saída — a entrada é estável, a saída varia com o modelo e com
a resposta. Mais execuções exigiriam o runner local do modelo, que não estava
disponível quando esta ficha foi escrita; o limite disso está declarado na
seção 7.

---

## 3. Os três cenários

Preencha os três. **Cada preço com o seu volume ao lado.**

### Cenário A — camadas gratuitas

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Modelo por API, cota gratuita | até ≈ 570 requisições/dia | US$ 0 (abr/2026) | US$ 0 |
| Banco gerenciado | 0,5 GB (Neon, plano gratuito) | US$ 0 (2026) | US$ 0 |
| Armazenamento de objetos | 0,5 GB (Supabase Storage) | US$ 0 (2026) | US$ 0 |
| Publicação da API | 750 h/mês (Render) | US$ 0 (ago/2026) | US$ 0 |

**Onde este cenário para de servir:** a cota gratuita tem teto. Diga em que
volume ele estoura, e o que acontece com o seu sistema quando estourar.

O teto que estoura primeiro é o de **tokens**: 40 mil tokens/dia ÷ 70 tokens
por requisição = **≈ 570 requisições/dia** — o limite de 3 requisições/minuto
(4.320/dia) nunca é quem segura antes. Com a carga esperada de 1.000/dia, o
sistema não fica lento: devolve erro de excesso de pedidos a partir da 571ª
chamada do dia. A hibernação do Render após 15 minutos sem pedido é o segundo
custo, em segundos de despertar e não em dinheiro.

### Cenário B — API paga

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Modelo por API, entrada | 1,38 milhão de tokens/mês | US$ 0,40 por milhão (abr/2026) | US$ 0,55 |
| Modelo por API, saída | 0,72 milhão de tokens/mês | US$ 1,60 por milhão (abr/2026) | US$ 1,15 |
| Banco gerenciado | 1 GB (abaixo do piso) | piso de US$ 50/mês mesmo sem uso (2026) | US$ 50,00 |
| Armazenamento de objetos | 1 GB na camada gratuita | US$ 0 (2026) | US$ 0 |
| Tráfego de saída | 0,01 GB | US$ 0,09 por GB (2026) | US$ 0,00 |

**O custo aqui acompanha o uso.** Dobrar a carga dobra a conta.

O que a tabela não deixa passar: com esta carga, **o piso fixo do banco é 97%
da fatura**. O modelo inteiro custa US$ 1,70 por mês; o serviço que guarda os
vetores custa 50. É a lição do piso fixo da TABELA-DE-PRECOS §3, com número.
(A observabilidade hospedada fica na camada gratuita: 30 mil observações/mês
contra 50 mil gratuitas — TABELA-DE-PRECOS §3, 2026.)

### Cenário C — máquina com placa, alugada

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---|---|---|
| Hora de máquina com placa | 730 h (RTX 4090, RunPod) | US$ 0,34 por hora (ago/2026) | US$ 248,20 |
| Armazenamento anexo | ≤ 20 GB (premissa) | sem preço na TABELA-DE-PRECOS — não precificado (seção 7) | — |
| Tráfego de saída | 0,01 GB | US$ 0,09 por GB (2026) | US$ 0,00 |

**O custo aqui acompanha o calendário, e não o uso.** Uma máquina alugada por
mês custa o mesmo com mil ou com cinco mil requisições por dia — e é essa
diferença de comportamento, e não o preço de hoje, que decide a arquitetura.

---

## 4. Em unidades físicas

Dinheiro é a tradução; a grandeza é esta. Ela sobrevive à mudança de tarifa, e
por isso é ela que você vai reler daqui a um ano.

| Grandeza | Volume por mês |
|---|---|
| Tokens de entrada | 1.380.000 |
| Tokens de saída | 720.000 |
| Horas de máquina | 730 |
| GB armazenados | 1 |
| GB trafegados | 0,01 |

*(46 tokens × 1.000 requisições/dia × 30 dias = 1.380.000; 24 × 1.000 × 30 =
720.000. As horas de máquina são as do cenário C equivalente: 730 h/mês.)*

---

## 5. O ponto de equilíbrio

Em que volume o cenário C passa a custar menos que o B?

- **Ponto de equilíbrio que encontrei:** ≈ 145.657 requisições/dia
- **Como cheguei nele:** pela folha de projeção, passo 4 — custo por requisição
  em API = 46 × US$ 0,40/1.000.000 + 24 × US$ 1,60/1.000.000 = **US$ 0,0000568
  por requisição**; máquina por dia = US$ 248,20 ÷ 30 = US$ 8,2733; cruzamento
  = 8,2733 ÷ 0,0000568 ≈ **145.657 requisições/dia**.

O valor de referência da disciplina é **cerca de 5.170 requisições/dia** (P03
§3). A diferença, de quase 28 vezes, é explicada e não é erro: o 5.170 usa a
densidade típica de um sistema com recuperação — **2.000 tokens de entrada e
500 de saída por requisição** (TABELA-DE-PRECOS §4) — e esta ficha usa os
tokens **medidos** de uma pergunta rasa, 70 por requisição. O ponto de
equilíbrio é inversamente proporcional aos tokens por requisição: 2.500 ÷ 70 ≈
36 vezes mais leve, menos o efeito da proporção entrada/saída (aqui metade da
carga é saída, na ficha típica é um quinto), e a conta fecha nas 28 vezes
observadas. A mesma máquina, a mesma tarifa, o mesmo dia do mês — **é a
densidade que muda o cruzamento, e é por isso que ela é premissa obrigatória
da seção 2.**

---

## 6. Recomendação

Uma escolha, e a razão dela. Escreva para alguém que vai decidir com base nisto.

- **Recomendo:** cenário B — API paga com banco gerenciado — **mas com um
  adendo: reavaliar o banco antes de assinar** (o piso de US$ 50/mês é a
  fatura; a alternativa de código aberto num servidor de US$ 30/mês está na
  TABELA-DE-PRECOS §3).
- **Porque:** a carga esperada (1.000 requisições/dia) **passa** do teto da
  camada gratuita em tokens (≈ 570/dia) — o cenário A não sustenta nem a carga
  prevista — e fica 140 vezes abaixo do cruzamento com a máquina alugada
  (≈ 146 mil/dia). Pagar US$ 51,70/mês por API e banco contra
  US$ 248,20 por uma máquina ociosa 99% do dia não é otimização, é categoria.
- **O que mudaria a minha recomendação:** três gatilhos. A densidade subir para
  a típica de sistema com recuperação (2.000/500) — o custo do modelo vai a
  ≈ US$ 48/mês e o cruzamento cai para ≈ 5.170/dia, onde a decisão ainda é
  API, mas a margem acabou. O volume passar de ≈ 146 mil/dia com esta
  densidade (ou de ≈ 5.170/dia com a típica). E uma exigência de privacidade
  ou latência que mande o modelo para dentro — aí a conta muda de base, e o
  que se compara passa a ser máquina contra máquina.

A última linha é a que separa recomendação de palpite. Uma recomendação que
nenhum fato futuro poderia mudar não foi construída sobre fatos.

---

## 7. O que eu não medi

O que ficou de fora, e por quê. Custo de pessoa não entra aqui; custo de
serviço que você não usou também não.

**Declarar o que não foi medido vale nota.** Uma ficha que finge cobrir tudo é
menos confiável que uma que diz onde termina.

- **Os tokens vêm de uma chamada só, e rasa.** A pergunta gravada da
  demonstração 2 é um teste curto, sem contexto recuperado. Um sistema com
  recuperação real gasta dezenas de vezes mais por requisição — o contraste
  com a ficha típica está na seção 5. Segunda execução gravada corrobora a
  entrada (46 tokens) e mostra a saída variando (24 contra 32).
- **O armazenamento anexo da máquina alugada ficou sem preço** — a
  TABELA-DE-PRECOS não traz tarifa de disco anexo, e eu não procurei fora dela.
  Com ≤ 20 GB, é ruído perto dos US$ 248 da hora de máquina, mas o zero da
  tabela é omissão declarada, não medida.
- **O preço por GB do banco gerenciado acima do piso** (US$ 0,33/GB-mês,
  TABELA-DE-PRECOS §3) não entrou na conta: com 1 GB seria US$ 0,33 contra um
  piso de US$ 50 — irrelevante nesta carga.
- **A amplificação por orquestração** (4 a 5 chamadas internas por entrega,
  TABELA-DE-PRECOS §3) não se aplica à linha de base de fábrica, que é uma
  chamada por pergunta — mas se aplica ao projeto real de qualquer aluno que
  encadeie ferramentas, e a fatura sobe de 1,5 a 2 vezes.
- **Energia e água, de propósito.** Esta ficha termina em unidades físicas e
  não converte para joule nem para litro — a conversão, com a incerteza
  declarada, é conteúdo da disciplina de encerramento (Contrato de Saída §3).

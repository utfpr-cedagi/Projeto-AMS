# Folha de observação — Laboratório 03

**As quatro perguntas do slide 42, cada uma com a saída da consulta que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

Perfil usado: **completo** — o banco `pgvector/pgvector:0.8.6-pg16` do
laboratório 02, com a porta publicada só para esta máquina
(`127.0.0.1:5432:5432` em `infra/docker-compose.completo.yml`). O SQL saiu
da máquina pelo `rodar-sql.py`, com `BANCO_URL=postgresql://postgres:****@localhost:5432/projeto`.
Executado em 05/12/2026 (Windows 11, Docker 29.9.3). As consultas de
exploração estão em `exploracao-lab03-1-sem-indice.sql` e
`exploracao-lab03-2-perguntas.sql`, com as saídas em `.txt` ao lado.

**1. Os cinco mais próximos fazem sentido para um humano?**

Leia as cinco frases que voltaram (a coluna "faz sentido?" da tabela abaixo
responde uma a uma).
O trecho que você esperava ver e não veio: `brutos/os-004.txt` — "Dificuldade de partida a frio; motor exige várias tentativas pela manhã antes de entrar em funcionamento."

Referência (`os-003`): *"O carro do cliente não pega de manhã, só depois que
esquenta. Já trocou bateria e continua."*

| # | caminho | distância | trecho | faz sentido? |
|---|---|---|---|---|
| 1 | os-003 | 0,000 | (o próprio registro de referência) | — não é vizinho: a consulta não exclui a referência |
| 2 | os-038 | 0,349 | Marcha lenta oscilando e carro morrendo no semáforo. Corpo de borboleta com sujeira acumulada. | **em parte** — é motor/funcionamento, mas não é partida a frio |
| 3 | os-025 | 0,382 | Amortecedores dianteiros com óleo vazando. Substituição em par recomendada… | **não** — suspensão |
| 4 | os-048 | 0,399 | Rodas dianteiras arrastam em manobra fechada. Achado: medidas de pneu fora da especificação… | **não** — rodas/pneus |
| 5 | os-010 | 0,400 | Suspensão traseira batendo em lombada com barulho oco… | **não** — suspensão |

Dos cinco, só quatro são vizinhos de fato, e desses só um (os-038) fica no
mesmo assunto. Os outros três não têm palavra relevante em comum com a
referência; o que partilham é o formato (queixa curta de oficina, sintoma +
achado), não o defeito.

&nbsp;

**2. Algum resultado óbvio ficou de fora? Por quê?**

Dica garantida: os registros 3 e 4 do pacote dizem a MESMA coisa com palavras
diferentes — um informal, um técnico. O 4 apareceu entre os vizinhos do 3?
Se não apareceu, por que você acha que o vetor os separou?

Não apareceu. O `os-004` ficou na **posição 41 de 50**, a distância 0,648 —
mais longe que os quatro vizinhos e que quase todo o resto do conjunto:

```
posicao | caminho           | distancia | trecho
1       | brutos/os-003.txt | 0.000     | O carro do cliente não pega de manhã, só depois que esquenta. ...
41      | brutos/os-004.txt | 0.648     | Dificuldade de partida a frio; motor exige várias tentativas pela manhã ...
```

Por quê: os dois dizem a mesma coisa com **vocabulário quase disjunto** —
"não pega / de manhã / esquenta / bateria" contra "dificuldade de partida /
a frio / várias tentativas / entrar em funcionamento". O modelo do pacote
(`all-MiniLM-L6-v2`) é pequeno e o vocabulário dele é inglês: o português
chega quebrado em pedaços de palavra, e o vetor provavelmente aproxima mais
pela superfície do texto do que pelo fato mecânico — ele não "sabe" que "não
pega de manhã" é o sintoma de "partida a frio". (É hipótese, não medida.) Um
humano faz essa ponte pelo conhecimento do domínio, o vetor não. Para o AMS isso pesa: ordens de
serviço escritas pelo técnico (informal) e pela norma/manual (técnico) podem
não se encontrar na busca — o mesmo risco que o enunciado chama de "a falha
mais cara, porque ela passa": nenhum erro, só vizinhos errados.

&nbsp;

&nbsp;

**3. O que muda na ordem quando você troca a medida de distância?**

Rode a consulta com `<->` (euclidiana) no lugar de `<=>` (cosseno) e compare
a ordem. Mudou muito? Por que a normalização dos vetores do pacote importa
aqui? (a resposta está no comentário do `gerar-vetores.py`)

**Não mudou nada** — a ordem é idêntica, só os números mudam:

```
caminho           | euclidiana | cosseno
brutos/os-003.txt | 0.0000     | 0.0000
brutos/os-038.txt | 0.8359     | 0.3494
brutos/os-025.txt | 0.8739     | 0.3819
brutos/os-048.txt | 0.8938     | 0.3994
brutos/os-010.txt | 0.8940     | 0.3997

norma_minima | norma_maxima
1.000000     | 1.000001
```

Os vetores do pacote têm **norma 1**. Para vetores de norma 1 vale
`euclidiana² = 2 × (1 − cos) = 2 × distância_cosseno`, ou seja,
`euclidiana = √(2 × cosseno)` — confere: √(2 × 0,3494) = 0,8359. Como a raiz
é crescente, quem está mais perto numa medida está mais perto na outra, e a
ordem não pode mudar. O comentário do `gerar-vetores.py` (função
`normalizar`) diz o resto: pela rota de API com dimensão reduzida o vetor
volta com norma ≈ 0,44, não 1; o cosseno não liga (só compara ângulos), mas a
euclidiana passa a misturar ângulo com comprimento, e a ordem ficaria "sem
sentido" sem erro nenhum. Por isso a receita normaliza antes de gravar — e
por isso a normalização é, com modelo e dimensão, uma das três colunas da
tabela de procedência que o enunciado diz que mais se esquecem.

&nbsp;

&nbsp;

**4. Quanto tempo a consulta leva com e sem índice?**

Sem índice: **≈ 0,08 ms** · Com índice: **≈ 0,06 ms**
(mediana de três execuções cada — a diferença entre os dois é ruído, não
ganho do índice: os dois planos são `Seq Scan`, ver abaixo)
(Sem ideia de como medir? `EXPLAIN ANALYZE` na frente da consulta.)
O número decepcionou? É o que o slide anterior afirmou que ia acontecer
nesta escala — e o enunciado avisou.

`EXPLAIN ANALYZE` da consulta do PREENCHER 4, três vezes cada (a 1ª sem
índice inclui custo de primeira execução na sessão — o nó `Limit` dela
terminou em 0,094 ms; o resto ficou fora da leitura dos dados):

| | 1ª | 2ª | 3ª | plano |
|---|---|---|---|---|
| sem índice (antes do `02-indexar-e-buscar.sql`) | 0,769 ms | 0,086 ms | 0,074 ms | `Seq Scan on documentos` |
| com índice `documentos_vetor_hnsw` | 0,073 ms | 0,064 ms | 0,059 ms | `Seq Scan on documentos` |

Decepcionou, como previsto: **com o índice criado, o planejador nem o usa** —
o plano continua `Seq Scan`. Com 50 linhas (uns 75 KB de vetores), ler tudo e
ordenar é mais barato do que percorrer o grafo HNSW; a diferença de tempo
entre as duas linhas é ruído. (Nota honesta: entre as duas medições a
estimativa do planejador mudou de `rows=754` para `rows=50` — criar o índice
atualizou as estatísticas da tabela; os dois planos seguem `Seq Scan`, então
a conclusão não muda.) Para confirmar que o índice existe e funciona,
proibi a varredura na sessão (`SET enable_seqscan = off`):

```
->  Index Scan using documentos_vetor_hnsw on documentos  (actual time=0.259..0.263 rows=5 loops=1)
      Order By: (vetor <=> $0)
JIT: ... Total 213.067 ms
Execution Time: 465.448 ms
```

O índice responde — e o próprio passo dele (0,26 ms) já é mais lento que a
varredura inteira (≈ 0,04 ms). O total de 465 ms é efeito colateral do
experimento: a busca principal virou `Index Scan`, mas a subconsulta que
busca o vetor de referência (`WHERE caminho = 'brutos/os-003.txt'`) continua
em `Seq Scan`, porque não há índice em `caminho` — e nela o
`enable_seqscan = off` põe um custo artificial de 10¹⁰, que dispara a
compilação JIT, que sozinha levou 213 ms. Ou seja, nesta
escala forçar o índice só piora; ele passa a compensar com milhares de
documentos, não com cinquenta.

&nbsp;

&nbsp;

---

**Filtro por data (seção 4 do enunciado).** Com `WHERE criado_em >= '2026-01-01'`
na mesma consulta, quem era de 2025 saiu e entrou quem vinha logo atrás:

| sem filtro | com filtro (2026+) |
|---|---|
| os-003 (2025-10-14) · 0,000 | — saiu (é de 2025) |
| os-038 (2026-06-07) · 0,349 | os-038 · 0,349 |
| os-025 (2026-03-11) · 0,382 | os-025 · 0,382 |
| os-048 (2026-08-13) · 0,399 | os-048 · 0,399 |
| os-010 (2025-11-30) · 0,400 | — saiu (é de 2025) |
| | **entrou** os-015 (2026-01-03) · 0,410 — "Bateria nova descarregando em dois dias parado…" |
| | **entrou** os-021 (2026-02-12) · 0,414 — "…falhas em marcha lenta há um mês." |

Efeito lateral útil: o filtro tirou da lista o próprio registro de
referência (os-003 é de 2025).

**Dois resultados que surpreenderam (seção 5 do enunciado), e por quê:**

1. **O os-004 na posição 41 de 50.** Esperava que a mesma queixa, dita de
   outro jeito, fosse o vizinho número um; ficou entre os dez mais
   distantes. O vetor mede semelhança de texto, não equivalência de defeito
   — e não avisa quando erra.
2. **Amortecedor e pneu como vizinhos de "carro não pega".** Três dos quatro
   vizinhos (os-025, os-048, os-010) são de suspensão e rodas, sem relação
   com partida. Já o os-015 ("bateria nova descarregando"), que conversa com
   o "já trocou bateria" da referência, estava logo fora do top-5 (6ª posição
   sem filtro, a 0,410) e entrou quando o filtro de data tirou os de 2025. As distâncias entre os vizinhos
   são muito próximas (0,349 a 0,414): nesta faixa, a ordem entre eles diz
   pouco.

&nbsp;

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Nenhuma. Executado na própria máquina, perfil completo; `psql` não foi
usado (o `rodar-sql.py` do pacote, com o `psycopg` instalado no ambiente do
projeto via `uv add`). A pasta `gravado-lab03/` só foi lida para comparar
o método de medição da pergunta 4.

&nbsp;

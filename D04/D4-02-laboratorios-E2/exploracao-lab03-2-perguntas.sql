-- exploracao-lab03-2-perguntas.sql — produção própria, fora do esqueleto.
-- Perguntas 2, 3 e 4 da folha. Roda DEPOIS do 02-indexar-e-buscar.sql.
--
--     python rodar-sql.py exploracao-lab03-2-perguntas.sql

-- ── Pergunta 2: onde foi parar o os-004 (a mesma queixa do os-003, em
-- linguagem técnica)? Posição de cada documento na fila de distância.
SELECT posicao, caminho, round(distancia::numeric, 3) AS distancia, trecho
FROM (
    SELECT caminho, trecho,
           vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia,
           rank() OVER (ORDER BY vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt')) AS posicao
    FROM documentos
) fila
WHERE caminho IN ('brutos/os-003.txt', 'brutos/os-004.txt');

-- ── Filtro por data: as datas dos dez mais próximos, para ver quem saiu e
-- quem entrou quando o filtro de 2026 morde.
SELECT caminho, criado_em::date AS criado_em,
       round((vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt'))::numeric, 3) AS distancia
FROM documentos
ORDER BY distancia
LIMIT 10;

-- ── Pergunta 3: a mesma busca com distância EUCLIDIANA (<->), lado a lado
-- com a de cosseno (<=>).
SELECT caminho,
       round((vetor <-> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt'))::numeric, 4) AS euclidiana,
       round((vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt'))::numeric, 4) AS cosseno
FROM documentos
ORDER BY euclidiana
LIMIT 5;

-- Os vetores do pacote têm norma 1? (é o que faz as duas ordens coincidirem)
SELECT round(min(vector_norms)::numeric, 6) AS norma_minima,
       round(max(vector_norms)::numeric, 6) AS norma_maxima
FROM (SELECT vector_norm(vetor) AS vector_norms FROM documentos) n;

-- ── Pergunta 4: a consulta COM o índice criado, três vezes.
EXPLAIN ANALYZE
SELECT caminho, vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM documentos ORDER BY distancia LIMIT 5;

EXPLAIN ANALYZE
SELECT caminho, vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM documentos ORDER BY distancia LIMIT 5;

EXPLAIN ANALYZE
SELECT caminho, vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM documentos ORDER BY distancia LIMIT 5;

-- E se o planejador for PROIBIDO de varrer a tabela? (só nesta sessão —
-- mostra que o índice existe e funciona; é a escala que o faz ser ignorado)
SET enable_seqscan = off;

EXPLAIN ANALYZE
SELECT caminho, vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM documentos ORDER BY distancia LIMIT 5;

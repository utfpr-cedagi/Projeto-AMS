-- exploracao-lab03-1-sem-indice.sql — produção própria, fora do esqueleto.
-- Pergunta 4 da folha, metade "SEM índice": roda DEPOIS da carga
-- (vetores/carregar.sql) e ANTES do 02-indexar-e-buscar.sql.
--
--     python rodar-sql.py exploracao-lab03-1-sem-indice.sql
--
-- A mesma consulta do PREENCHER 4, três vezes (tempos abaixo de 1 ms oscilam).

-- confere que o índice HNSW ainda NÃO existe (esperado: 0)
SELECT count(*) AS indices_hnsw FROM pg_indexes
WHERE tablename = 'documentos' AND indexdef LIKE '%hnsw%';

EXPLAIN ANALYZE
SELECT caminho, vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM documentos ORDER BY distancia LIMIT 5;

EXPLAIN ANALYZE
SELECT caminho, vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM documentos ORDER BY distancia LIMIT 5;

EXPLAIN ANALYZE
SELECT caminho, vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM documentos ORDER BY distancia LIMIT 5;

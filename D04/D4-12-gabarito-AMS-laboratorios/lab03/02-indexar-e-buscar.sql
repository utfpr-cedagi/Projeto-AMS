-- 02-indexar-e-buscar.sql — gabarito do AMS (D4-E2 slides 41 e 42), etapa 3 de 3.
--
--     python lab03/rodar-sql.py lab03/02-indexar-e-buscar.sql
--
-- Rode DEPOIS de `python lab03/rodar-sql.py lab03/carregar.sql`.
--
-- O registro de partida do AMS é o mesmo `brutos/os-003.txt` — no AMS ele é
-- "a superfície do anel giratório do ventilador está coberta de pequenos
-- buracos de desgaste", e o par informal × técnico dele é o registro 4
-- (folhas-AMS.pdf, laboratório 03).

-- O índice vem DEPOIS da carga. O HNSW constrói o grafo a partir dos dados
-- existentes: índice vazio antes da carga não dá erro nenhum, mas não índica
-- nada — e é o segundo erro mais comum do laboratório (nota do professor).
-- A medida de distância declarada aqui (cosseno) tem de ser a MESMA que a
-- consulta usa, senão o índice não é aproveitado.
-- Com nome declarado e IF NOT EXISTS: este arquivo se roda de novo sem
-- criar um segundo índice (sem nome, o Postgres inventa um e não reclama).
CREATE INDEX IF NOT EXISTS documentos_vetor_hnsw
    ON documentos USING hnsw (vetor vector_cosine_ops);

-- A busca. O vetor de consulta é o do próprio registro os-003 — a queixa
-- informal "o carro não pega de manhã". Olhe os vizinhos e julgue: o que o
-- vetor aproximou faz sentido? E o que ficou de fora? (a pergunta 2 do slide
-- 42 tem resposta garantida aqui: o par 3–4 do pacote foi construído para o
-- vetor NÃO aproximar — duas formas de dizer a mesma coisa com palavras
-- diferentes).
SELECT caminho,
       trecho,
       vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM   documentos
ORDER  BY distancia
LIMIT  5;

-- A MESMA consulta com filtro por data — na mesma consulta, antes do
-- ordenar: o filtro morda os dados (o pacote tem trechos desde 2025-10).
SELECT caminho,
       trecho,
       vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/os-003.txt') AS distancia
FROM   documentos
WHERE  criado_em >= '2026-01-01'
ORDER  BY distancia
LIMIT  5;

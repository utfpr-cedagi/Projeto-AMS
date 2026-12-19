---
gerado: true
hash: 1fccae8e5d9f2b2d6aaf77660e2867f75e0d635d
data: 2026-12-05
autor: Daniel Martinhao
branches:
  - feature/D04_E01
  - feature/D04_E03
tags:
  - commit
  - disciplina/D04
---

# 1fccae8 — D4 lab 03: o índice do meu domínio (pgvector, HNSW, busca com filtro)

**Data:** 2026-12-05 · **Autor:** Daniel Martinhao
**Branches:** [[feature-D04_E01]], [[feature-D04_E03]]
**Pais:** [[17ddd6b]]

- esqueleto-lab03: extensão vector, tabela documentos vector(384),
  índice HNSW vector_cosine_ops, busca top-5 por cosseno e com filtro de data
- folha-de-observacao-lab03 respondida, com as consultas de exploração
  (exploracao-lab03-*.sql) e as saídas (.txt) que sustentam cada resposta
- saida-lab03.txt: critério do slide 41 cumprido
- compose completo: porta 5432 publicada só em 127.0.0.1 (rodar-sql.py da máquina)
- psycopg[binary]==3.3.9 no pyproject/uv.lock e fixado no requirements.txt

Pendente: seção "vetores do SEU domínio" (gerar-vetores.py + tabela de procedência).

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## Relacionado

- [[D4-02-laboratorios-E2]]

## Arquivos (12)

- `D04/D4-02-laboratorios-E2/esqueleto-lab03/01-criar-a-tabela.sql`
- `D04/D4-02-laboratorios-E2/esqueleto-lab03/02-indexar-e-buscar.sql`
- `D04/D4-02-laboratorios-E2/exploracao-lab03-1-sem-indice.sql`
- `D04/D4-02-laboratorios-E2/exploracao-lab03-1-sem-indice.txt`
- `D04/D4-02-laboratorios-E2/exploracao-lab03-2-perguntas.sql`
- `D04/D4-02-laboratorios-E2/exploracao-lab03-2-perguntas.txt`
- `D04/D4-02-laboratorios-E2/folha-de-observacao-lab03.md`
- `D04/D4-02-laboratorios-E2/saida-lab03.txt`
- `infra/docker-compose.completo.yml`
- `pyproject.toml`
- `requirements.txt`
- `uv.lock`

<!-- manual -->

---
gerado: true
hash: ebb9e882b9e29bfebf623d995d702f41929e404b
data: 2026-12-05
autor: Daniel Martinhao
branches:
  - feature/D04_E01
  - feature/D04_E03
tags:
  - commit
  - disciplina/D04
---

# ebb9e88 — D4 demo 01: registro de execução (MinIO local, bucket, idempotência, down -v)

**Data:** 2026-12-05 · **Autor:** Daniel Martinhao
**Branches:** [[feature-D04_E01]], [[feature-D04_E03]]
**Pais:** [[3659017]]

Demonstração rodada só com o serviço `objetos`, portas restritas a
127.0.0.1 por complemento local (o compose do professor não mudou) e boto3
em ambiente descartável (uv run --no-project). Labs 1-3 conferidos intactos
(teste-lab03 passou). O console web na 9001 não sobe com esta imagem
(binário tem o console embutido; causa não identificada) — bucket conferido
pelo mc. Termina com down -v só do conjunto demo01.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## Relacionado

- [[D4-03-armazenamento-E2]]

## Arquivos (1)

- `D04/D4-03-armazenamento-E2/registro-execucao-demo01.txt`

<!-- manual -->

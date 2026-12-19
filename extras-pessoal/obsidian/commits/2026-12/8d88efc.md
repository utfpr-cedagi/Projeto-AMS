---
gerado: true
hash: 8d88efc817fde1acd0b3c784688228a7fcf72f51
data: 2026-12-04
autor: Daniel Martinhao
branches:
  - feature/D04_E01
  - feature/D04_E03
tags:
  - commit
---

# 8d88efc — Regra: requirements.txt vazio nunca vai para main

**Data:** 2026-12-04 · **Autor:** Daniel Martinhao
**Branches:** [[feature-D04_E01]], [[feature-D04_E03]]
**Pais:** [[dd0abe8]]

O requirements.txt das branches de trabalho é vazio (o projeto usa uv; o
arquivo só existe porque o Dockerfile da D4 o copia). A main tem o
original do professor (950 bytes), que não pode ser sobrescrito.

- CLAUDE.md: regra no passo 4 do fluxo de entrega.
- Skill /entrega: requirements.txt na lista do que não entra, no grep de
  segurança e na conferência final (950 bytes na main); o que fazer quando
  o git recusa a troca para main por causa do arquivo sem commit.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## Relacionado

- [[claude-config]]

## Arquivos (2)

- `.claude/skills/entrega/SKILL.md`
- `CLAUDE.md`

<!-- manual -->

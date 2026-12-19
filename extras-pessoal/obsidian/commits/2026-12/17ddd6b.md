---
gerado: true
hash: 17ddd6b048f9c67e9d912500fd127a2e1a34b2ea
data: 2026-12-05
autor: Daniel Martinhao
branches:
  - feature/D04_E01
  - feature/D04_E03
tags:
  - commit
  - disciplina/D04
---

# 17ddd6b — D4 lab 02: o stack mínimo (compose com banco, volume e healthcheck)

**Data:** 2026-12-05 · **Autor:** Daniel Martinhao
**Branches:** [[feature-D04_E01]], [[feature-D04_E03]]
**Pais:** [[d892a13]]

- infra/docker-compose.completo.yml: banco pgvector 0.8.6-pg16 + app (imagem
  do lab 01), volume nomeado dados-banco, healthcheck pg_isready -h localhost
  (testa pela rede, não pelo socket do servidor temporário do initdb) e
  depends_on com service_healthy; BANCO_URL pelo nome do serviço (banco).
- infra/docker-compose.leve.yml (ams-leve) e .env.example, para leitura.
- src/ams/demo_banco.py copiado do pacote; psycopg[binary] no
  requirements.txt (só da imagem; nunca vai para main).
- .dockerignore: **/.env, para o infra/.env não entrar no contexto do build.
- saida-lab02.txt (critério do slide 15 cumprido) e folha respondida.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## Relacionado

- [[D4-02-laboratorios-E2]]
- [[src-ams]]

## Arquivos (8)

- `.dockerignore`
- `D04/D4-02-laboratorios-E2/folha-de-observacao.md`
- `D04/D4-02-laboratorios-E2/saida-lab02.txt`
- `infra/.env.example`
- `infra/docker-compose.completo.yml`
- `infra/docker-compose.leve.yml`
- `requirements.txt`
- `src/ams/demo_banco.py`

<!-- manual -->

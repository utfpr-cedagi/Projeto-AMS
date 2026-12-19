---
gerado: true
hash: dd0abe871707df701d77ef9f279889c27efbe91b
data: 2026-12-04
autor: Daniel Martinhao
branches:
  - feature/D04_E01
  - feature/D04_E03
tags:
  - commit
  - disciplina/D04
---

# dd0abe8 — D4 lab 01: o projeto AMS em container

**Data:** 2026-12-04 · **Autor:** Daniel Martinhao
**Branches:** [[feature-D04_E01]], [[feature-D04_E03]]
**Pais:** [[2c5b5eb]]

- Dockerfile (raiz): construção em dois estágios a partir do esqueleto,
  com as dependências copiadas e instaladas antes do código.
- .dockerignore: .env, .venv/ e .env.example fora do contexto.
- requirements.txt vazio (a demonstração só usa a biblioteca padrão) e
  src/ams/exemplo.py, a demonstração que imprime a linha "resultado:".
- D04/D4-01-laboratorios-E1/: pacote do lab, saida-lab01.txt (critério
  cumprido) e folha de observação respondida (45,1 s e 3,4 s nas duas
  primeiras construções, 178 MB, 3,5 s ao mudar o código, 14,6 s ao
  mudar as dependências).

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## Relacionado

- [[D4-01-laboratorios-E1]]
- [[src-ams]]

## Arquivos (26)

- `.dockerignore`
- `D04/D4-01-laboratorios-E1/enunciado.pdf`
- `D04/D4-01-laboratorios-E1/esqueleto/.dockerignore`
- `D04/D4-01-laboratorios-E1/esqueleto/Dockerfile`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/pyproject.toml`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/requirements.txt`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/src/oficina/__init__.py`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/src/oficina/exemplo.py`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/src/oficina/orcamento.py`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/src/oficina/pecas.py`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/tests/test_orcamento.py`
- `D04/D4-01-laboratorios-E1/exemplo-dominio/tests/test_pecas.py`
- `D04/D4-01-laboratorios-E1/folha-de-observacao.md`
- `D04/D4-01-laboratorios-E1/gravado/COMO-LER.md`
- `D04/D4-01-laboratorios-E1/gravado/construcao-apos-mudar-codigo.txt`
- `D04/D4-01-laboratorios-E1/gravado/construcao-apos-mudar-dependencias.txt`
- `D04/D4-01-laboratorios-E1/gravado/construcao-primeira.txt`
- `D04/D4-01-laboratorios-E1/gravado/construcao-segunda.txt`
- `D04/D4-01-laboratorios-E1/para-o-projeto-padrao/LEIA-ME.md`
- `D04/D4-01-laboratorios-E1/para-o-projeto-padrao/src/ams/baseline.py`
- `D04/D4-01-laboratorios-E1/para-o-projeto-padrao/src/ams/exemplo.py`
- `D04/D4-01-laboratorios-E1/saida-lab01.txt`
- `D04/D4-01-laboratorios-E1/teste-lab01.py`
- `Dockerfile`
- `requirements.txt`
- `src/ams/exemplo.py`

<!-- manual -->

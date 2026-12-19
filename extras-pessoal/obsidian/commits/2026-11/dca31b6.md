---
gerado: true
hash: dca31b6ebbc340871558c5ce2cf6fa3fa19b4f34
data: 2026-11-07
autor: Daniel Martinhao
branches:
  - feature/D03_E01
  - feature/D03_E04
  - feature/D04_E01
  - feature/D04_E03
  - uv-setup
tags:
  - commit
  - disciplina/D03
---

# dca31b6 — Finaliza D3-02 (descida de gradiente, a mao)

**Data:** 2026-11-07 · **Autor:** Daniel Martinhao
**Branches:** [[feature-D03_E01]], [[feature-D03_E04]], [[feature-D04_E01]], [[feature-D04_E03]], [[uv-setup]]
**Pais:** [[11d5f0c]]

Implementa as derivadas dw/db em esqueleto.py (TAREFA 1 e 2, slide 9),
responde as quatro perguntas do slide 11 em anotacoes.md com os numeros
das tres taxas (0,001 / 0,1 / 1,5) e guarda as execucoes completas em
saida_01.md: taxa 0,1 converge e estabiliza em ~0,752 de perda; taxa
0,001 desce devagar demais pra chegar perto dos pesos reais em 200
passos; taxa 1,5 diverge a partir do passo 2 e estoura pra inf no
passo 161.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>

## Relacionado

- [[D3-02-descida-de-gradiente]]

## Arquivos (3)

- `D03/D3-02-descida-de-gradiente/anotacoes.md`
- `D03/D3-02-descida-de-gradiente/esqueleto.py`
- `D03/D3-02-descida-de-gradiente/saida_01.md`

<!-- manual -->

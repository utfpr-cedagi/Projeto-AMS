---
gerado: true
hash: bb43cb94260bcc8034e4cb801f490faacae76b93
data: 2026-12-18
autor: Daniel Martinhao
branches:
  - feature/D04_E03
tags:
  - commit
  - disciplina/D04
---

# bb43cb9 — D4 Lab 05: local contra remoto, medido — concluído

**Data:** 2026-12-18 · **Autor:** Daniel Martinhao
**Branches:** [[feature-D04_E03]]
**Pais:** [[d0435fa]]

- medicoes-api.csv: 20 perguntas no gemini-3.5-flash-lite (rodada pelo
  autor, chave só na janela dele): p50 898,0 ms, p95 3308,1 ms
- teste-lab05.py passou (saida-lab05.txt); folha respondida: diferença maior
  no p95; local ocupa ~2,1 GB no container e leva o Windows a 98% da RAM;
  P07 lado a lado (mesma decisão, texto local pior; 20 perguntas não
  decidem qualidade); uma chamada por vez
- explorações: memória da rota api, P07 lado a lado, e o medir espaçado
  (plano B para o 429, não usado)
- D04/CLAUDE.md: status e lições (porta 11435, Gemini ~15/min, protocolo)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## Relacionado

- [[D04]]
- [[D4-05-laboratorios-E3]]

## Arquivos (7)

- `D04/CLAUDE.md`
- `D04/D4-05-laboratorios-E3/exploracao-lab05-medir-espacado.py`
- `D04/D4-05-laboratorios-E3/exploracao-lab05-memoria-api.txt`
- `D04/D4-05-laboratorios-E3/exploracao-lab05-p07-lado-a-lado.txt`
- `D04/D4-05-laboratorios-E3/folha-de-observacao-lab05.md`
- `D04/D4-05-laboratorios-E3/medicoes-api.csv`
- `D04/D4-05-laboratorios-E3/saida-lab05.txt`

<!-- manual -->

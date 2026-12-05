# Guia da entrega da D3 (N2): o que vai, o que não vai, e como fazer

> **Apoio pessoal, fora da entrega.** Escrito em 2026-12-04 a partir do
> estado real das branches.

## Onde estamos

- **A entrega anterior da D3 já está na `main` do GitHub:** a
  `entrega/D03_E01` (PR #5) levou a AO1 (primeira versão) e os labs D3-01 a
  D3-04. A `main` **local** está 2 commits atrás da do GitHub: é preciso
  atualizar antes (passo 2).
- O `src/ams/baseline.py` e o `agent-spec.md` da `main` do GitHub são iguais
  aos da `feature/D03_E04`. Só vão de novo se forem alterados (pendência P2).
- Esta entrega é a **`entrega/D03_E04`**: leva o que mudou ou nasceu depois
  da E01 (labs 05, 06 e 07, a AO1 concluída e o protocolo da N2).

## O que VAI para a entrega

| Caminho | O que é | Por quê |
|---|---|---|
| `protocolo-avaliacao.md` (raiz) | O protocolo da N2 | É a entrega principal |
| `D03/AO1/03-estatistica.ipynb` | Notebook concluído e executado | É o anexo da N2 (a comparação executada) |
| `D03/AO1/anotacoes-aula.md` | Anotações, com a seção "Retomada para a N2" | Já estava na `main`; vai a versão atualizada |
| `D03/AO1/dados/` (a pasta) | `FONTE.md` atualizado + `casos-espera.csv` e `depara-espera.csv` novos | O protocolo cita o conjunto de espera |
| `D03/D3-05-intervalo-e-testes/` | Lab 05 (E3) | Lab da disciplina |
| `D03/D3-06-comparar-versoes/` | Lab 06 (E4), inclui `comum/` | Lab da disciplina; **o notebook importa o `comum/`** e quebra sem ele |
| `D03/D3-07-fechar-a-n2/` | Pacote do D3-07 (modelo e conferidor) | Lab da disciplina, na estrutura do pacote |
| `D03/N2/D3-N2-enunciado.pdf` | Enunciado da N2 | Mesmo padrão do `D3-AO1-enunciado.pdf` |
| `D03/AO1/scripts/gerador_casos.py` | Gerador de casos (P1) | O protocolo usa o mesmo gerador para o conjunto de espera e para a ampliação da D7 |
| `agent-spec.md` | §4 e §5 revisadas (P2) | Valores de hoje, conjunto, R$ 0,05 e p95 ≤ 15 s, apontando para o protocolo |

**Não vai:** `D03/D3-05-intervalo-e-testes/solucoes/` (decisão P5).

## O que NÃO vai

| Caminho | Por quê |
|---|---|
| `D03/N2/extras-pessoal/` | Apoio pessoal (plano, resumo, backups, este guia) |
| `D03/CLAUDE.md`, `CLAUDE.md`, `.claude/` | Regra do fluxo de entrega |
| `D03/AO1/apoio-professor/`, `D03/AO1/03-estatistica-completo.ipynb`, `D03/AO1/relatorio-60-completo.md`, `D03/AO1/excutar-atividade-orientada-1.md` | Decisão da E01: ficam só na feature |
| `extras-pessoal/` (raiz) | Produção pessoal, nunca vai para `main` |
| `D04/`, `Dockerfile`, `.dockerignore`, `requirements.txt`, `src/ams/exemplo.py` | São da D4 |
| `pyproject.toml`, `uv.lock` | Migração `uv`, nunca vai para `main` |

**Decisão pendente (P5):** `D03/D3-05-intervalo-e-testes/solucoes/` são as
soluções do professor que vieram no pacote. Pela regra da D03 (pacote na
estrutura exata), iriam junto; mas entregar soluções prontas pode confundir
quem corrige. Recomendação: **não levar**.

## Pendências antes de entregar

Resolvidas em 2026-12-04: P1 (a) gerador em `D03/AO1/scripts/`; P2
`agent-spec.md` §4 e §5 atualizados; P3 semente 20260901 no protocolo §3;
P5 `solucoes/` não vai. **Só a P4 continua aberta.**

- [x] **P1. Gerador de casos.** O protocolo promete "geração reprodutível" e
  "ampliar com o mesmo gerador", mas o script está em `extras-pessoal/`.
  (a) levar `gerador_casos.py` para `D03/AO1/scripts/` e ajustar o comando
  no `FONTE.md` (recomendado); (b) declarar "script do autor, fora da
  entrega; o resultado está versionado".
- [x] **P2. `agent-spec.md` §4 e §5** ainda dizem "não medido" e "poucos
  centavos". O enunciado diz que a métrica vem da §4 "revisada".
  Recomendação: atualizar as duas e levar o `agent-spec.md` na entrega.
- [x] **P3. Semente do LLM:** fixar no protocolo (ex.: 20260901).
- [ ] **P4. Custo e latência da versão com LLM** (para a D4): invocações
  (60 × 3 = 180), p95 por ordem ou por chamada, ponto de medida (função ou
  endpoint), R$ 0,05 com 1 ou 3 chamadas, câmbio.
- [x] **P5. `solucoes/` do D3-05:** levar ou não (recomendação: não).

## Como fazer (passo a passo)

**1. Fechar a feature.** Na `feature/D03_E04`:

```powershell
git add protocolo-avaliacao.md D03/AO1/dados/ D03/D3-07-fechar-a-n2/ D03/N2/
git status                                 # conferir: nada de D04/, Dockerfile, exemplo.py
git commit -m "N2 da D3: protocolo de avaliação e conjunto de espera"
git push -u origin feature/D03_E04         # backup no GitHub
```

(O commit é feito pelo Claude, com os arquivos listados um a um.)

**2. Atualizar a `main` local e criar a branch de entrega.**

```powershell
git checkout main
git pull                                   # traz o PR #5 (entrega/D03_E01)
git checkout -b entrega/D03_E04
```

As pastas sem commit (`D04/`, `Dockerfile` etc.) continuam no disco ao
trocar de branch; elas só não podem ser adicionadas.

**3. Trazer só o que vai** (a tabela "O que VAI"):

```powershell
git checkout feature/D03_E04 -- protocolo-avaliacao.md `
  D03/AO1/03-estatistica.ipynb D03/AO1/anotacoes-aula.md D03/AO1/dados `
  D03/D3-05-intervalo-e-testes D03/D3-06-comparar-versoes `
  D03/D3-07-fechar-a-n2 D03/N2/D3-N2-enunciado.pdf `
  D03/AO1/scripts agent-spec.md
git rm -r --cached D03/D3-05-intervalo-e-testes/solucoes   # P5: não levar
```

**4. Conferir antes do commit.**

```powershell
git status
git diff --cached --stat                   # só os caminhos da tabela "O que VAI"
.venv\Scripts\python.exe D03\D3-07-fechar-a-n2\conferir-entrega.py .
```

O conferidor tem de dar 5 ✅, e o item 2 tem de apontar para
`D03\AO1\03-estatistica.ipynb` (na `main` não existe `extras-pessoal/`).

**5. Commit, push e PR.**

```powershell
git commit -m "Entrega D03_E04: N2 (protocolo de avaliação), AO1 concluída e labs D3-05 a D3-07"
git push -u origin entrega/D03_E04
```

Abrir o PR de `entrega/D03_E04` para `main` no GitHub e revisar a lista de
arquivos antes de pedir o merge.

**6. Moodle.** Entregar na tarefa da N2 (o link do repositório ou do PR,
conforme a tarefa pedir) até a véspera da segunda sexta da D4, às 23h59.

**7. Encerrar a D3** (depois da entrega):

```powershell
git checkout uv-setup
git merge feature/D03_E04                  # nunca merge de main em uv-setup
git checkout -b feature/D04_E01            # a D4 nasce daqui
```

O lab 1 da D4 (que está sem commit no disco) é commitado na `feature/D04_E01`.

A skill `/entrega D03_E04` faz os passos 2 a 4 e para antes do commit.

# AMS — Projeto Integrador (CEDAGI/UTFPR)

Repositório do Projeto Integrador da pós-graduação **CEDAGI/UTFPR — Curso de
Especialização em Desenvolvimento de Agentes Inteligentes**. Curso de 15
meses; cada disciplina (D1, D2, D3...) entrega uma peça do mesmo agente.
Autor: Daniel Martinhao.

## Domínio do projeto

**AMS — Assistente de Manutenção Segura**: dada uma ordem de serviço
(máquina + leitura de sensores + descrição da intervenção), o sistema estima
o nível de risco de falha, indica as normas regulamentares aplicáveis
(NR-10/12/35) e recomenda bloqueio/etiquetagem (LOTO) antes da intervenção.
A decisão final é sempre do técnico — o sistema é apoio, não substituto.
Dataset: *AI4I 2020 Predictive Maintenance* (UCI #601), 10.000 registros.
Detalhes completos em [`dominio.md`](dominio.md).

## Estrutura

- [`src/ams/`](src/ams/) — pacote instalável (config, modelos Pydantic,
  dados, análise, vetores, log, cliente LLM, API FastAPI). Tabela de camadas
  no [`README.md`](README.md).
- [`notebooks/01-eda.ipynb`](notebooks/01-eda.ipynb) — exploração de dados (D1).
- [`extras-pessoal/`](extras-pessoal/) — produção própria de estudo (notebooks,
  scripts, dados), fora do fluxo de entrega: nunca é copiada pra uma branch
  `entrega/D0X_EY` (o fluxo abaixo só traz o que é copiado explicitamente).
  Mesma lógica de separação do `D02/D2-06-agente-baseline/adaptacao-ams/`,
  mas pro repo inteiro, não só um `D0N/`. Inclui `scripts/gerador_casos.py`
  (ferramenta pessoal pra gerar lotes de casos rotulados, não original do
  curso — por isso fora de `src/ams/`, com teste próprio rodado à parte,
  fora da suíte oficial) e `data/casos-gerados/` (lotes gerados por ele).
  Também tem o vault Obsidian em `obsidian/` (abra essa pasta no app),
  gerado por `scripts/gerar_vault.py` via skill `/obsidian-sync`.
- `data/` — `amostra/` (200 linhas versionadas) e `fixtures/` (respostas do
  modelo gravadas p/ modo offline) são versionados; `raw/` não é.
- `tests/` — pytest sobre `src/ams`, nunca toca rede (78 testes).
- [`agent-spec.md`](agent-spec.md) — **documento vivo**: cresce uma seção
  por laboratório/disciplina (PEAS, dimensões do ambiente, tipo de agente,
  formulação por busca, ...). É o principal artefato de entrega do curso —
  cada seção tem um comentário HTML com as perguntas que a guiam e uma linha
  "quando se preenche".
- `D0N/` (ex.: [`D02/`](D02/)) — uma pasta por disciplina, com uma subpasta
  por laboratório (`D2-01-...`, `D2-02-...`). Ver [`D02/CLAUDE.md`](D02/CLAUDE.md)
  para o padrão dos laboratórios de busca em andamento e
  [`D03/CLAUDE.md`](D03/CLAUDE.md) para a D3 e [`D04/CLAUDE.md`](D04/CLAUDE.md)
  para a D4.
- **Curso vs. produção própria:** não é uma convenção única do projeto —
  cada disciplina decide. `D02/D2-06-agente-baseline/` separa o que veio do
  pacote (raiz do lab) do que o autor produziu (subpasta `adaptacao-ams/`);
  os demais laboratórios de D02 e todos os de D03 ficam na estrutura exata
  que o pacote do professor entrega, sem subpasta — decisão deliberada do
  autor (tentada e revertida em D03). Arquivos soltos na raiz de `D0N/`,
  fora de qualquer `D0N-XX/`, são sempre produção própria (não há pacote de
  curso nesse nível). Detalhes e exceções no `CLAUDE.md` de cada
  disciplina.

## Como rodar

```powershell
.venv\Scripts\python.exe scripts\baixar-dados.py      # baixa o dataset (opcional — já tem amostra)
.venv\Scripts\python.exe -m ams.cliente_llm            # avalia 20 ordens de serviço
.venv\Scripts\python.exe -m pytest                     # 78 testes, sem rede
uvicorn ams.api:app --reload                            # API local, /docs
```

Gerenciador de pacotes é `uv` (`uv sync` sincroniza do `uv.lock`). Sem a
chave do Gemini no `.env`, o cliente roda em modo offline
(`AMS_MODO_OFFLINE=1`) lendo `data/fixtures/` — mesma validação, mesmo log.

## Convenção de branches

- `feature/D0X_EY` — uma branch por disciplina+encontro (ex.:
  `feature/D02_E04` = disciplina 2, encontro 4). É onde o trabalho de cada
  laboratório acontece.
- `uv-setup` — tronco de trabalho cumulativo (infraestrutura `uv` + todo o
  conteúdo de disciplina já fechado). Cada `feature/D0X_EY` nasce dela; ao
  fechar uma disciplina, a feature branch correspondente é mergeada de
  volta aqui antes de abrir a próxima — assim `uv-setup` carrega adiante
  tudo que as próximas disciplinas podem precisar (`agent-spec.md`,
  módulos em `src/ams/`, etc.).
- `main` — só recebe merge ao final do ciclo de trabalho; durante o dia as
  branches de feature ficam à frente dela.
- `CLAUDE.md` (este arquivo e os das subpastas) viaja junto nas branches de
  trabalho (`feature/D0X_EY`, `uv-setup`); levar para `main` é decisão
  separada do autor, feita junto com o resto do commit do dia.

## Fluxo de entrega para `main`

`main` guarda a estrutura inicial que o professor passou (sem `uv`, sem
`CLAUDE.md`) — o trabalho de cada disciplina acontece em
`feature/D0X_EY`, mas só uma branch de entrega, criada a partir de `main`,
abre PR pra lá.

1. Trabalhe normalmente em `feature/D0X_EY` (criada a partir de `uv-setup`).
2. Pra entregar, crie uma branch a partir de `main`:
   `git checkout main && git checkout -b entrega/D0X_EY`.
3. Traga só o código do laboratório/disciplina:
   `git checkout feature/D0X_EY -- D0X/` (mais qualquer arquivo relacionado
   fora de `D0X/`, como seções novas do `agent-spec.md` — caso a caso).
4. Remova explicitamente o que não deve ir (o `checkout -- path` não apaga
   sozinho o que falta no destino): `CLAUDE.md`/`D0X/CLAUDE.md`,
   `.claude/` (agentes e skills), anotações de trabalho já aplicadas e obsoletas, `pyproject.toml`/
   `uv.lock` e qualquer mudança em `scripts/`/`README.md` que só fale de
   `uv`.
   **`requirements.txt` nunca vai:** nas branches de trabalho ele é vazio
   (só existe porque o `Dockerfile` da D4 o copia; o projeto usa `uv`), e
   a `main` tem o original do professor (950 bytes), que não pode ser
   sobrescrito. Nunca traga a raiz inteira (`git checkout ... -- .`) nem
   use `git add .` numa branch de entrega.
5. Confira com `git status` / `git diff --cached --stat` antes de commitar.
6. Abra o PR de `entrega/D0X_EY` para `main`.

A skill `/entrega D0X_EY` executa os passos 1–5 e para antes do commit.

Nunca faça merge de `main` em `uv-setup` — são linhas de história
separadas de propósito (`uv-setup` carrega a migração; `main` não).

`entrega/D02` foi o caso retroativo: cobriu a disciplina inteira de uma vez
(D2-01 a D2-09), já que esse padrão por encontro só passou a valer a partir
da D3.

## Agentes e skills (`.claude/`)

Versionados como o `CLAUDE.md` (viajam em `feature/*` e `uv-setup`, saem
na entrega). Ficaram como **agente** os papéis que pedem conhecimento
especializado com contexto próprio, e como **skill** os procedimentos de
passos fixos.

| Nome | Tipo | Papel |
|---|---|---|
| `ams-dominio` | agente, leitura | Domínio (NRs, LOTO, risco) + o que já foi decidido no projeto |
| `ams-dataset` | agente, roda Python | AI4I 2020, amostra/raw, casos gerados, estatística |
| `ams-documentador` | agente, escreve | `agent-spec.md`, CLAUDE.md, README, FONTE.md, vault |
| `ams-critico` | agente, leitura + testes | Revisão antes de fechar lab / abrir entrega |
| `ams-tutor` | agente, leitura | Socrático: explica conceito sem resolver o lab |
| `/entrega D0X_EY` | skill | Fluxo de entrega para `main`, para antes do commit |
| `/obsidian-sync` | skill | Vault em `extras-pessoal/obsidian/` (commits, labs, spec, links) |

O "melhorador de prompt" não virou agente: é uma regra da memória do
Claude (reformular o pedido antes de executar), que já roda em toda conversa.

## Lições aprendidas e convenções por disciplina

Lições específicas de cada disciplina (ex.: os bugs comuns dos laboratórios
de busca do D02) ficam no `CLAUDE.md` daquela pasta — ver
[`D02/CLAUDE.md`](D02/CLAUDE.md) — para não carregar em sessões que não
mexem ali.

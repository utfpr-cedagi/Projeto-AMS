# D04 — Computação em Nuvem para IA

Branch de trabalho: `feature/D04_E01` (nasceu do `uv-setup`). Cada pasta
`D4-0N-...` fica na estrutura exata do pacote do professor, sem subpasta de
produção própria (mesma decisão da D03); o que é próprio está nomeado
(`exploracao-*`, `registro-execucao-*`) e dito no topo de cada arquivo.

## Laboratórios

| Pasta | Laboratório | Status |
|---|---|---|
| `D4-01-laboratorios-E1` | Lab 01 — o projeto AMS em container (`Dockerfile`, `.dockerignore`) | concluído (`dd0abe8`) |
| `D4-02-laboratorios-E2` | Lab 02 — stack mínimo (compose, volume, healthcheck) e Lab 03 — índice do meu domínio (pgvector, HNSW) | concluídos (`17ddd6b`, `1fccae8`); registros de execução em `registro-execucao-lab0X.txt` (`5f82abf`) |
| `D4-03-armazenamento-E2` | Demonstração 01 — armazenamento de objetos (MinIO/S3) | executada (`ebb9e88`); console web da 9001 não sobe com a imagem do pacote (causa não identificada) |
| `D4-04-comecar-a-ao1` | AO1 — o stack sobe em um comando | pacote extraído sem alterações (`015d268`); **entregue no repo separado `utfpr-cedagi/D4-AO1-stack`** (commit `de0777f`, projeto de referência, perfil completo) — ponteiro e decisões em `ENTREGA-AO1.md` |

## Fora de `D04/` (entram à mão na entrega)

`infra/` (`docker-compose.completo.yml`, `docker-compose.leve.yml`,
`.env.example` — o `.env` nunca), `src/ams/demo_banco.py`, `Dockerfile` e
`.dockerignore`. O fluxo `/entrega` só traz `D04/` sozinho.

## Lições

- **`requirements.txt` só serve à imagem Docker:** o `psycopg[binary]` foi
  escrito à mão nele (e via `uv add` no `pyproject.toml`). Nunca vai para
  `main`.
- **`uv sync` sem `--extra dev` remove JupyterLab/ruff da `.venv`**; `uv run`
  não remove nada. Para ferramenta avulsa (ex.: `boto3` da demonstração):
  `uv run --no-project --with pacote==versão`.
- **Healthcheck do banco com `-h localhost`:** sem o `-h`, o `pg_isready`
  testa o socket e pode dizer "pronto" enquanto o servidor temporário do
  initdb ainda não aceita conexão pela rede.
- **Labs 02 e 03 dividem o volume `ams-completo_dados-banco`:** o `down -v`
  do Lab 02 apaga a tabela `documentos` do Lab 03 — refazer com os passos
  1→2→3 do Lab 03 (os dados vêm todos do pacote).
- **Porta do banco publicada só em `127.0.0.1:5432`** (o `rodar-sql.py` do
  Lab 03 roda da máquina); a da demonstração também foi restrita, por um
  complemento local, sem editar o compose do professor.
- **Lab 03:** a seção "vetores do SEU domínio" (`gerar-vetores.py` + tabela
  de procedência) não é exigida — confirmado com o professor em 05/12/2026.
- `BANCO_URL` nunca impressa: os registros saem com a senha mascarada.
- **AO1 em repositório separado (`utfpr-cedagi/D4-AO1-stack`):** o
  `D4-04-comecar-a-ao1/` aqui nunca muda (pacote como veio); o repo novo é só
  de entrega (branch `main`, sem `uv`/`CLAUDE.md`); o elo entre os dois é o
  `ENTREGA-AO1.md`. Os dois stacks usam o nome de projeto `d4-stack` (o do
  repo) e `ams-completo` (lab 02), e o banco de ambos publica a 5432: derrube
  um antes de subir o outro.

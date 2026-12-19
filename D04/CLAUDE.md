# D04 — Computação em Nuvem para IA

Branches de trabalho: `feature/D04_E01` (nasceu do `uv-setup`; labs 01–03,
demonstração e AO1) e `feature/D04_E03` (labs 04 e 05) — esta nasceu da
`feature/D04_E01`, **não** do `uv-setup`, porque a D4 ainda não fechou e o
lab 04 estende o Dockerfile e o compose que só existem lá. Cada pasta
`D4-0N-...` fica na estrutura exata do pacote do professor, sem subpasta de
produção própria (mesma decisão da D03); o que é próprio está nomeado
(`exploracao-*`, `registro-execucao-*`) e dito no topo de cada arquivo.

## Laboratórios

| Pasta | Laboratório | Status |
|---|---|---|
| `D4-01-laboratorios-E1` | Lab 01 — o projeto AMS em container (`Dockerfile`, `.dockerignore`) | concluído (`dd0abe8`) |
| `D4-02-laboratorios-E2` | Lab 02 — stack mínimo (compose, volume, healthcheck) e Lab 03 — índice do meu domínio (pgvector, HNSW) | concluídos (`17ddd6b`, `1fccae8`); registros de execução em `registro-execucao-lab0X.txt` (`5f82abf`) |
| `D4-03-armazenamento-E2` | Demonstração 01 — armazenamento de objetos (MinIO/S3) | executada (`ebb9e88`); console web da 9001 não sobe com a imagem do pacote (causa não identificada) |
| `D4-05-laboratorios-E3` | Lab 04 — a minha linha de base como serviço (FastAPI `/decidir` + `/health` no stack) | concluído; `teste-lab04.py` passou (`saida-lab04.txt`), folha respondida; explorações em `exploracao-lab04-*.txt`. Lab 05 — local contra remoto, medido (Ollama `qwen2.5:3b` no stack × Gemini `gemini-3.5-flash-lite`): concluído; `teste-lab05.py` passou (`saida-lab05.txt`), `medicoes-{local,api}.csv`, folha respondida; protocolo em `PROTOCOLO.md` (raiz) |
| `D4-04-comecar-a-ao1` | AO1 — o stack sobe em um comando | pacote extraído sem alterações (`015d268`); **entregue no repo separado `utfpr-cedagi/D4-AO1-stack`** (commit `de0777f`, projeto de referência, perfil completo) — ponteiro e decisões em `ENTREGA-AO1.md` |
| `D4-07-publicar` | Lab 06 — a minha API no ar (Render, plano gratuito, Virginia) | concluído; `teste-lab06.py` passou (`saida-lab06.txt`), folha respondida; **URL `https://d4-ams-api.onrender.com`**, testada em aba anônima. Publicado do repo separado `utfpr-cedagi/D4-AMS-api` — ponteiro e medidas em `ENTREGA-LAB06.md`; roteiro de repetição em `roteiro-teste-manual-lab06.md` |

| `D4-08-custo` | Lab 07 — custo e ponto de equilíbrio (A gratuito, B API paga, C máquina alugada; sem híbrida, sem cache/lote, só preços da `TABELA-DE-PRECOS`) | concluído: `custo.md`, `folha-de-projecao-respondida.md`, `recomendacao.md` (modelos do pacote intactos). Carga 12.000 req/dia e utilização 33,3% são premissas do autor; equilíbrio ≈ 5.171 req/dia; API ≈ US$ 576/mês × máquina ≈ US$ 248/mês |

## Só na feature (não vão para a entrega)

- `D4-12-gabarito-AMS-laboratorios/` — material do professor com a solução dos
  labs do AMS (folhas e arquivos dos labs 01–05). Fica versionado na
  `feature/D04_E03` para consulta; o `/entrega` **não** o traz (remover da
  branch de entrega, como o `apoio-professor` da D03).
- `D4-07-publicar/solucao-lab-06/` e `D4-08-custo/solucao-lab-07/` — soluções
  do professor para os labs 06 e 07 (`Dockerfile`/`servidor.py` e `custo.md`).
  Mesmo tratamento: versionadas na feature, **fora** da entrega (a pasta
  `D4-07-publicar/` e a `D4-08-custo/` entram, sem a subpasta `solucao-lab-0N/`).

## Fora de `D04/` (entram à mão na entrega)

`infra/` (`docker-compose.completo.yml`, `docker-compose.completo.lab02.yml`,
`docker-compose.completo.lab04.yml`, `docker-compose.leve.yml`, `.env.example` — o `.env` nunca),
`src/ams/demo_banco.py`, `Dockerfile`, `Dockerfile.lab01`, `.dockerignore`,
`api/` (lab 04), `PROTOCOLO.md` (lab 05) e, do lab 06, `Dockerfile` (agora o de
publicação), `Dockerfile.lab04` (o do lab 04) e `servidor.py`. O fluxo `/entrega` só traz `D04/` sozinho.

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
- **Lab 04 substitui arquivos dos labs 01/02 — cópias guardadas:** o `CMD` do
  `Dockerfile` passou a subir o uvicorn (o do lab 01 está em
  `Dockerfile.lab01`; o `teste-lab01.py` só passa com ele) e o compose
  completo trocou o serviço `app` (`demo_banco`) pelo `api` (o do lab 02 está
  em `infra/docker-compose.completo.lab02.yml`, para o `teste-lab02.py`). Os
  dois composes usam o nome `ams-completo`, o mesmo volume e a 5432: suba um
  OU o outro.
- **`localhost` no Python deste Windows custa 10 s:** o `urllib` tenta `::1`
  primeiro e só cai no IPv4 depois do timeout. O "10 segundos" que o
  `teste-lab04.py` imprime é esse atraso do cliente; em `127.0.0.1` a rota
  acusa a queda do banco na primeira chamada (0,01 s). Para medir à mão, use
  `127.0.0.1`. O `curl` do Git Bash manda acento em outro encoding (corpo
  vira 400 "error parsing the body") — cliente Python para JSON com acento.
- **Lab 04, adaptador:** `api/adaptador_baseline.py` decide por
  `prioridade` + palavras-chave do `texto` (NR-10/12/35), com as três ações
  do `ams.baseline` (D02); a linha de base por sensores não roda com o
  contrato `texto`/`prioridade` — ligar quando a entrada trouxer leitura.
  A conexão do `principal.py` é recriada se `closed`/`broken` (é o que faz o
  `/health` voltar a `ok` sozinho).
- **Lab 05, porta do modelo é 11435, não 11434:** esta máquina tem um
  Ollama NATIVO do Windows (0.40.24, `llama3.1:8b`) em `127.0.0.1:11434`;
  com a porta do esqueleto, o `medir.py` falava com ele e recebia 404 (o
  `qwen2.5` não está lá). O compose publica `127.0.0.1:11435:11434` e o
  `medir.py` roda com `MODELO_URL=http://127.0.0.1:11435/v1` (bash) /
  `$env:MODELO_URL = "http://127.0.0.1:11435/v1"` (PowerShell). Dentro do
  stack nada muda (`modelo:11434`). O compose do lab 04 está em
  `infra/docker-compose.completo.lab04.yml`.
- **Lab 05, `PROTOCOLO.md` da raiz é derivado do `protocolo-avaliacao.md`
  da D3** (formato de caixas que o `medir.py` lê; escolhas e citações da
  D3). Se divergirem, vale o da D3.
- **Gemini gratuito, ~15 chamadas/min:** as 20 perguntas seguidas esbarram
  no 429; a primeira rodada da API parou na P15 (o `medir.py` só grava o CSV
  no fim). A segunda passou, mas com 3 chamadas inflando pelas esperas do
  cliente (p95 da API mede o limite de taxa). Plano B pronto:
  `exploracao-lab05-medir-espacado.py` (5 s entre perguntas, fora da
  latência, sem alterar o `medir.py`) — não foi usado.
- **Medição da API é do autor:** a `GEMINI_API_KEY` vai só na janela do
  PowerShell dele, nunca em arquivo nem passa pelo assistente. Amostrador
  de memória pelo `Tee-Object` do PowerShell 5.1 grava UTF-16 — converter.
- **Lab 06 em repositório separado (`utfpr-cedagi/D4-AMS-api`):** o
  `Projeto-AMS` é público e tem `extras-pessoal/` e a história inteira; o
  Render lê o repo todo. O repo de publicação leva só `Dockerfile`,
  `servidor.py`, `requirements.txt`, `src/`, `api/`, `scripts/`,
  `.dockerignore` e `.gitignore`. **Não copiar o `esqueleto/.gitignore` para o
  `Projeto-AMS`:** ele ignora `data/` e `D[0-9]*-*/` (esconderia amostra,
  fixtures e as pastas `D4-0N-...`). O enunciado manda `git init` — aqui não
  serve, o repo já existe.
- **Lab 06, `Dockerfile` da raiz agora é o de publicação:** o do lab 04 está em
  `Dockerfile.lab04`. Sem `PORT` o `servidor.py` sobe na 8000, então o
  compose do lab 04 continua valendo. O Render passa `PORT=10000`.
- **Lab 06, a API não precisa de segredo:** `/decidir` usa a linha de base;
  `BANCO_URL` é opcional e o Postgres do projeto é local (inalcançável do
  Render). Sem ela, `/health` devolve `banco: falhou` e `pronto: false` com o
  serviço no ar — é a resposta da pergunta 4, não defeito.
- **Lab 06, medidas (19/12/2026):** construção até `live` 44 s; despertar
  15 s (contra 0,27 s acordado); deploy com falha (CMD errado) não derruba a
  versão no ar. Detalhes em `ENTREGA-LAB06.md`.

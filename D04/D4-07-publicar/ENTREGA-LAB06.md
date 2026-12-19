# Entrega do Lab 06 — onde está e o que foi medido

> Produção própria (não faz parte do pacote do professor). Ponteiro de
> rastreabilidade: a API foi publicada a partir de um **repositório
> separado**, e este arquivo registra qual, em que commit e por quê.

| | |
|---|---|
| URL pública | https://d4-ams-api.onrender.com (`/health`, `/docs`, `POST /decidir`) |
| Repositório publicado | https://github.com/utfpr-cedagi/D4-AMS-api (público, branch `main`) |
| Commit em produção | `858f78a` (API pronta) · `7cbc01c` (falha proposital) · `1476702` (reverte a falha; o `CMD` volta ao certo) |
| Data | 19/12/2026 |
| Rota | roteiro 1 (Render), plano gratuito, região Virginia (US East); o cadastro não pediu cartão |
| Variáveis no provedor | nenhuma (a API não usa segredo; `BANCO_URL` não cadastrada) |

## Por que um repositório separado

- O `Projeto-AMS` é público e traz `extras-pessoal/`, `CLAUDE.md` e a
  história de todas as disciplinas; o Render lê o repositório inteiro.
- O `esqueleto/.gitignore` do pacote ignora `data/` e `D[0-9]*-*/`, o que
  esconderia a amostra, as fixtures e as pastas dos laboratórios no
  `Projeto-AMS`.
- Mesmo precedente da AO1 (`D4-AO1-stack`). O `Dockerfile` e o `servidor.py`
  também estão na raiz do `Projeto-AMS` (e o `Dockerfile` do lab 04 em
  `Dockerfile.lab04`), mas quem foi ao ar foi o repo separado.

## Resultados (folha em `folha-de-observacao.md`)

- Teste local: 5 verificações ✅, código 0, nos dois lugares
  (`saida-lab06.txt` e `saida-lab06-repo-separado.txt`).
- P1: 44,1 s do Deploy (09:49:00) a `live` (09:49:44).
- P2: despertar de 15,0 s contra 0,27 s acordado; o log mostra o serviço
  dormindo às 10:13:56, depois de >15 min sem acesso.
- P3: `python: can't open file '/app/servidor_errado.py'` + `Exited with status 2`;
  o deploy com falha não derrubou o que estava no ar.
- P4: `/health` acusa `banco: falhou` (`pronto: false`) — ajuste na variável
  `BANCO_URL` do painel, não no código.
- Aba anônima: `/health` e `/docs` respondem sem sessão.

## Pendências

- Nenhuma do lab. Para o futuro: se um dia houver banco gerenciado, cadastrar
  `BANCO_URL` em `Environment` (reiniciar em `Manual Deploy`, sem rebuild).

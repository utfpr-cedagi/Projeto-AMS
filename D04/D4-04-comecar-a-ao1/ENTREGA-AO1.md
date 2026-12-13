# Entrega da AO1 — onde está e o que foi entregue

> Produção própria (não faz parte do pacote do professor). Ponteiro de
> rastreabilidade: a AO1 foi entregue num **repositório separado**, e este
> arquivo registra qual, em que commit e por quê.

| | |
|---|---|
| Repositório entregue | https://github.com/utfpr-cedagi/D4-AO1-stack (público) |
| Commit entregue | `de0777f` — "Teste do clone limpo e conferir-ao1.py: tudo passa" |
| Data | 13/12/2026 (prazo: 16/12/2026 23h59) |
| Caminho | padrão, sobre o **projeto de referência** deste pacote (`projeto-referencia/`), sem alterar a aplicação |
| Perfil | completo (seis serviços em container local) |
| Item 5 | vetores pré-calculados da oficina (`vetores/` deste pacote), consulta própria: os-022 |
| Moodle | arquivo de texto com o link — **enviado pelo autor em ___/12/2026** (preencher) |

## Por que um repositório separado

- O professor liberou em aula (05/12/2026) usar o projeto de referência no
  lugar do projeto próprio, "sem diferença de nota".
- O `conferir-ao1.py` e o professor procuram `infra/docker-compose.yml`,
  `Dockerfile` e `scripts/verifica_stack.py` **na raiz do clone**; no
  Projeto-AMS esses nomes já são do AMS (lab 01 e lab 02).
- O pacote manda não embutir o `projeto-referencia/` no projeto, e a `main`
  do Projeto-AMS segue o fluxo `entrega/D0X_EY` com o `requirements.txt` do
  professor, que não serve à imagem da referência.
- Regra para não virar confusão: **esta pasta (`D4-04-comecar-a-ao1/`) fica
  como o pacote veio e não muda; o repo `D4-AO1-stack` é só de entrega (branch
  `main`, sem `uv`, sem `CLAUDE.md`); este arquivo é o ponteiro.**

## Histórico do repo entregue

| Commit | O quê |
|---|---|
| `f986e51` | o `projeto-referencia/` como veio (o `git diff` contra ele mostra tudo o que foi acrescentado) |
| `025219e` | `busca/` (item 5) e `evidencias/` (saídas reais dos passos 2 a 6) |
| `2204700` | `infra/README.md` com o guia e a explicação escrita; `README.md` da raiz |
| `de0777f` | teste do clone limpo e `conferir-ao1.py` |

## Resultados (detalhes no `infra/README.md` do repo entregue)

- Primeira subida 21 min 42 s (download; imagem do Ollama 8,45 GB); a quente
  60 s; clone limpo 111 s. Memória em repouso ~1,45 GiB dos 5,8 GB do WSL.
- Verificador: 8 ✅, 1 ➖ (modelo não baixado), código 0.
- Teste de honestidade (objetos parado): verificador acusa (código 1), mas com
  duas instruções enganosas — manda conferir o `.env` e "subir a API"; a rota
  `/health` leva 25,9 s (contra 0,27 s) e responde HTTP 200 com
  `pronto:false`, então o healthcheck da API não pega dependência caída.
- Item 5: os vizinhos que um humano esperaria para a os-022 (arrefecimento)
  ficaram em 12º, 22º e 43º de 49; quatro dos cinco vizinhos só compartilham a
  palavra "motor".
- `conferir-ao1.py` sobre clone limpo: "a forma da entrega está completa".

## Pendências

- Baixar o `qwen2.5:3b-instruct-q4_K_M` (1,9 GB) antes da segunda sexta —
  **depois** da entrega, decisão do autor. Do repo entregue:
  `docker compose -f infra/docker-compose.yml exec modelo ollama pull qwen2.5:3b-instruct-q4_K_M`.
- Integrar o stack ao AMS fica para a entrega final da D4 (os arquivos de
  `infra/` do repo entregue migram quase sem mudança).

## Texto do Moodle

```
Repositório: https://github.com/utfpr-cedagi/D4-AO1-stack
Caminho padrão, usando o projeto de referência do pacote D4-04 (liberado em
aula em 05/12), perfil completo. Item 5 com os vetores pré-calculados da
oficina e uma consulta própria (os-022). A explicação escrita está em
infra/README.md; as saídas da execução, em evidencias/.
```

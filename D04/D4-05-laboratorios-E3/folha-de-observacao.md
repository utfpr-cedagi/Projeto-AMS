# Folha de observação — Laboratório 04

**As quatro perguntas do slide 10, cada uma com a resposta da rota colada.**
Respondidas por escrito, fazem parte da entrega.

**1. A documentação automática mostra os seus dois modelos?**

(x) sim  ( ) não — os nomes dos dois modelos que o `/docs` mostra:
**`Caso`** (entrada: `texto: str`, `prioridade: int = 3`) e **`Decisao`**
(saída: `decisao: str`, `fonte: str` e o extra do AMS `normas: list[str]`).

Resposta do teste (passo 3/5, `saida-lab04.txt`):

```
✅ /docs responde e mostra os dois modelos: Caso, Decisao, HTTPValidationError, ValidationError
```

Os outros dois (`HTTPValidationError`, `ValidationError`) o FastAPI gera
sozinho — são o formato da resposta 422 (pergunta 4).

&nbsp;

**2. Derrube o banco: a rota de saúde acusa em quantos segundos?**

**10 s** — (é o número que o `teste-lab04.py` imprime com destaque no passo 4;
este é o número que o segundo sábado usa)

```
⏱  10 segundos entre o banco cair e a rota admitir que caiu — ESTE é o número da segunda pergunta da folha
✅ a rota acusa 'falhou' no banco e só nele; pronto=False
```

**Ressalva medida:** os 10 s são quase todos do CLIENTE, não da API. Nesta
máquina (Windows 11), o `urllib` do Python resolve `localhost` tentando
primeiro `::1` (IPv6), espera os 10 s de timeout do teste e só então cai no
IPv4 — com o banco de pé, um `/health` em `localhost` leva 10,1 s e em
`127.0.0.1` leva 0,02 s. Repetindo o passo 4 em `127.0.0.1`
(`exploracao-lab04-medicao-127.txt`), a rota acusa a queda **na primeira
chamada depois do `stop` (0,01 s)** e volta a `pronto` 1,1 s depois do
`start`. Com o banco fora, cada `/health` leva ~2,5 s (a tentativa de
conexão que falha, dentro do `connect_timeout=3`).

&nbsp;

**3. Envie uma entrada gigante. O que acontece?**

(Cole a resposta da rota — ou o que aconteceu com o serviço — e escreva uma
frase dizendo se isso é aceitável num serviço publicado.)

Campo `texto` com 1, 50 e 200 MB (`exploracao-lab04-perguntas-3-4.txt`):

```
1 MB (1,048,602 bytes): HTTP 200 em 0.11 s
50 MB (52,428,828 bytes): HTTP 200 em 1.88 s
200 MB (209,715,228 bytes): HTTP 200 em 8.39 s
  resposta: {"decisao":"parar_para_manutencao — bloquear e etiquetar (LOTO) antes de intervir","fonte":"linha de base AMS (regras por prioridade e texto)","normas":["NR-12"]}
  memória da api depois: 146.3MiB (antes: 44.97MiB)
```

A API aceita qualquer tamanho e responde 200: não há limite nenhum, nem no
modelo (`texto: str` sem `max_length`) nem no servidor. **Não é aceitável num
serviço publicado** — 200 MB já triplicam a memória do container e prendem o
processo por 8 s; algumas chamadas dessas em paralelo derrubam o serviço. O
conserto é limitar o campo (`Field(max_length=...)`, que vira 422 com
mensagem clara) e o tamanho do corpo antes da aplicação (proxy/servidor).

> **Depois da medição:** o limite entrou em `api/principal.py`
> (`texto: str = Field(max_length=10_000)`, o mesmo valor do gabarito do
> professor). A resposta acima fica como foi observada, sem o limite.
> Conferido com o `TestClient` do FastAPI: 10 000 caracteres → 200;
> 10 001 → `422 {"type":"string_too_long","loc":["body","texto"],"msg":"String should have at most 10000 characters", ...}`.
> O corpo inteiro ainda é lido antes da validação; o limite do corpo no
> servidor/proxy continua pendente para quando o serviço for publicado.

&nbsp;

**4. Envie um campo com o tipo errado. A mensagem ajuda?**

(Cole a resposta da rota e escreva: quem recebe essa mensagem consegue saber
O QUE corrigir sem ler o código?)

```
enviado {"texto": "Ruído metálico ao frear", "prioridade": "alta"}
HTTP 422: {"detail":[{"type":"int_parsing","loc":["body","prioridade"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"alta"}]}

enviado {"texto": 123, "prioridade": 2}
HTTP 422: {"detail":[{"type":"string_type","loc":["body","texto"],"msg":"Input should be a valid string","input":123}]}
```

**Sim, ajuda:** a resposta diz QUAL campo (`loc`), o tipo esperado (`msg`) e
o valor recebido (`input`), com 422 — sem ler o código dá para corrigir. Dois
senões: vem em inglês e técnico (`int_parsing`), e não diz a faixa válida da
prioridade (o modelo aceita qualquer inteiro, até -5 ou 999). E um caso em
que a mensagem NÃO ajuda: um corpo que não é JSON válido (aconteceu ao mandar
"Ruído" pelo `curl` do Git Bash, com o acento em outro encoding) volta
`400 {"detail":"There was an error parsing the body"}` — sem dizer onde nem
por quê.

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Nenhuma — rodado na máquina (Docker Engine 29.9.3, Windows 11), no projeto
AMS. O adaptador usa regras do AMS sobre `texto`/`prioridade` (as mesmas três
ações da linha de base do D02); a linha de base por sensores
(`ams.baseline`) não roda com esse contrato de entrada.

&nbsp;

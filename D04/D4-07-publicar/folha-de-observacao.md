# Folha de observação — Laboratório 06

**As quatro perguntas do slide 22, cada uma com a saída ou o tempo que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

> Rota usada: **roteiro 1 (Render)**, plano gratuito, região **Virginia
> (US East)**, serviço `D4-AMS-api`, repositório separado
> `utfpr-cedagi/D4-AMS-api` (commit `858f78a`), 19/12/2026. Sem camadas de
> apoio e sem variáveis de ambiente cadastradas.

**1. Quanto tempo levou do envio até a primeira resposta?**

**44,1 s** (0 min 44 s) — do `Deploy` (09:49:00, painel do Render) até
`Your service is live` (09:49:44, log do Render). O próprio Render já chamava
o serviço nesse momento (`HEAD /` e `GET /` → 404, 09:49:43 e 09:49:44; a
rota `/` não existe, o que é esperado). A primeira resposta externa que eu
medi foi **depois**, às 09:52:42: `/health` → 200 em 1,98 s (primeira chamada,
com TLS); `/docs` → 200 em 0,27 s; `POST /decidir` → 200 em 0,72 s. O tempo
até a primeira resposta _possível_ é, portanto, o da construção (44 s); o
número 1,98 s é a latência de uma chamada minha, não o tempo de publicação.

&nbsp;

**2. Deixe parado e volte: quanto demorou para acordar?**

**~15 s** (15,0 s na primeira chamada, contra 0,27 s na seguinte). Último
acesso antes do sono: por volta das **10:00** (aba anônima, hora exata não
anotada; a minha última chamada foi às 09:52:47), então o serviço ficou
parado **cerca de 17 min** (≥ 15 min, a hora de 10:00 é aproximada). Medido
às 10:17 com `curl`, em `/health`:

| Chamada | Hora | Resultado | Duração |
|---|---|---|---|
| 1ª (despertar) | 10:17:12 | HTTP 200 | **15,01 s** (conexão 1,11 s) |
| 2ª (acordado, referência) | 10:17:28 | HTTP 200 | **0,27 s** |

O log do Render confirma a sequência: `10:13:56 Waiting for application
shutdown / Finished server process` (o serviço dormiu, ~15 min depois do
último acesso, como o mapa diz) → `10:17:25 Started server process /
Application startup complete` (subida do processo, 13 s depois do meu
pedido das 10:17:12) → `10:17:27 GET /health 200 OK` (a minha 1ª chamada).
Ou seja, o serviço ficou dormindo cerca de 3 min até eu chamar; o tempo
parado até dormir foi ≥ 15 min.

A hibernação existe e custa ~55 vezes mais na primeira chamada. Foi menor que
os "30 a 60 s" do mapa e não deu erro de tempo esgotado (o timeout do `curl`
era 150 s). Este número entra na conta de custo como latência de despertar.

(Referência da gravação do professor, só para comparar: 17 e 25 min ainda
acordado, ~3 s; ~11 h de silêncio, 23,8 s contra 2,3 s.)

&nbsp;

**3. O que aparece no registro de saída quando algo falha?**

Falha provocada de propósito (commit `7cbc01c`, `CMD ["python",
"servidor_errado.py"]`, arquivo que não existe), às 10:18:52. O Render
disparou o deploy sozinho (`New commit via Auto-Deploy`, 10:18) e ele
**falhou em 15,8 s** (`Deploy failed for 7cbc01c … Exited with status 2 while
running your code`, 10:19). Trecho do log (aba `Logs`, Application logs):

```
10:19:04 AM   ==> Deploying...
10:19:04 AM   ==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
10:19:07 AM   python: can't open file '/app/servidor_errado.py': [Errno 2] No such file or directory
10:19:08 AM   python: can't open file '/app/servidor_errado.py': [Errno 2] No such file or directory
10:19:09 AM   ==> Exited with status 2
10:19:09 AM   ==> Common ways to troubleshoot your deploy: https://render.com/docs/troubleshooting-deploys
10:19:09 AM   ==> Instance srv-dcj7qeks728c73cn7tpg-xjswt restarted
10:19:20 AM   INFO: Started server process [1] … Uvicorn running on http://0.0.0.0:10000
```

O que o log ensina: (1) a causa aparece com todas as letras (`can't open
file '/app/servidor_errado.py'`), mas só aqui; a tela de eventos diz apenas
`Exited with status 2`. (2) O Render tentou subir duas vezes antes de desistir.
(3) **Deploy que falha não derruba o que está no ar:** o painel seguiu
mostrando `858f78a` como `Live`, e às 10:19:20 a versão anterior voltou a
atender na 10000. A falha foi revertida no commit `1476702` (10:22:47), que
restaurou o `CMD`.

Por que o registro é o único instrumento: quem publica não tem terminal no
container; o que o programa imprimiu (`PYTHONUNBUFFERED=1` faz aparecer na
hora) e o que o provedor registra são tudo o que existe. Exemplo do que o log
já mostra de bom: `Uvicorn running on http://0.0.0.0:10000` — confirma o
endereço `0.0.0.0` e a porta **10000**, que o Render passou em `PORT` (não a
8000 de reserva).

&nbsp;

**4. A rota de saúde acusa o banco, agora que ele está longe?**

(X) acusa  ( ) não — o que apareceu em `detalhe`:
`{"pronto": false, "detalhe": {"api": "ok", "banco": "falhou"}}` (curl às
09:52 e aba anônima) · e onde se ajusta? Na variável **`BANCO_URL`** do painel
do Render (`Environment`), não no código; trocar o segredo é reiniciar em
`Manual Deploy`, não reconstruir. Não cadastrei: o meu Postgres roda em
Docker local, inalcançável de dentro do Render (`localhost` lá é o próprio
container), e não tenho banco gerenciado. Publicar com a base vazia, só com
as rotas de saúde e de decisão, é escolha legítima (slide 24); o serviço ficou
no ar mesmo com o banco ausente, porque a subida não morre por dependência
ausente.

&nbsp;

**A URL registrada na entrega:** https://d4-ams-api.onrender.com
(testada em aba anônima: (X) responde  ( ) não responde)

Evidências em aba anônima: `/health` → `{"pronto":false,"detalhe":{"api":"ok","banco":"falhou"}}`;
`/docs` → Swagger "API do projeto" com `GET /health` e `POST /decidir`;
`GET /decidir` no navegador → `405 Method Not Allowed` (esperado: a rota só
aceita POST). `POST /decidir` testado por cliente Python: 200,
`parar_para_manutencao — bloquear e etiquetar (LOTO) antes de intervir`,
`NR-10`, `NR-12`.

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou o roteiro 2 (túnel),
registre aqui qual — sem penalidade nenhuma:

Nenhuma. Rota principal (Render), plano gratuito. **O cadastro não pediu
cartão:** o serviço ficou na conta `Free` (aparece como `Free` no painel).

&nbsp;

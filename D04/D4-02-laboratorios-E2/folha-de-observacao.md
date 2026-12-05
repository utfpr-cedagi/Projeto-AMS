# Folha de observação — Laboratório 02

**As quatro perguntas do slide 16, cada uma com a saída de comando que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

Perfil usado: **completo** (banco `pgvector/pgvector:0.8.6-pg16` em container
+ a imagem do laboratório 01), arquivo `infra/docker-compose.completo.yml`,
executado em 05/12/2026 (Windows 11, Docker 29.9.3).

**1. O banco responde pelo nome do serviço, ou só pelo endereço local?**

O que você usou na `BANCO_URL` dentro do container: `postgresql://postgres:****@banco:5432/projeto`
(Cuidado com a armadilha da nota do professor: testar de FORA do container
usa outra rota de acesso.)

Responde pelo **nome do serviço** (`banco`). A URL lida de dentro do
container (senha mascarada):

```
$ docker compose -f infra/docker-compose.completo.yml run --rm app sh -c 'echo "$BANCO_URL"'
postgresql://postgres:****@banco:5432/projeto
```

e a aplicação conectou e gravou com ela (`resultado: visita numero N
registrada no banco`). De FORA do conjunto essa rota não existe: o nome
`banco` só resolve na rede interna do Compose, e o arquivo não publica
porta nenhuma — por isso `localhost:5432` na minha máquina não alcança o
banco:

```
$ docker compose -f infra/docker-compose.completo.yml port banco 5432
:0
```

(`:0` = porta não publicada.)

&nbsp;

**2. Quantos segundos entre o container subir e aceitar conexão?**

**≈ 2,8 s** — (compare o horário do `Started` do banco com a primeira conexão
aceita; os registros do banco mostram quando ele ficou pronto)

Medido na subida do zero (logo depois do `down -v`, com o banco inicializando
um volume vazio):

```
$ docker inspect -f '{{.State.StartedAt}}' ams-completo-banco-1
2026-12-05T12:21:24.299987904Z

$ docker compose -f infra/docker-compose.completo.yml logs -t banco
2026-12-05T12:21:26.597Z ... LOG:  database system is ready to accept connections   <- servidor TEMPORÁRIO da inicialização
2026-12-05T12:21:27.059Z ... LOG:  database system is shut down
2026-12-05T12:21:27.070Z PostgreSQL init process complete; ready for start up.
2026-12-05T12:21:27.145Z ... LOG:  database system is ready to accept connections   <- servidor DEFINITIVO
```

12:21:27,145 − 12:21:24,300 = **2,85 s**. Observação: na primeira subida
de um volume vazio o PostgreSQL liga um servidor temporário (para criar a
base `projeto`), desliga e liga o definitivo — o primeiro "ready" não é o
que vale. É exatamente o intervalo que a verificação de saúde cobre: o
container está "de pé" desde 24,3 s, mas só está "pronto" em 27,1 s, e a
`app` só sobe depois do `healthy` (`condition: service_healthy`).

Consequência que levei para o compose: o servidor temporário abre só o
socket local, não a rede. Um `pg_isready` sem `-h` testa o socket e pode
dizer "pronto" entre 26,6 s e 27,1 s, quando a `app` (que entra pela rede,
em `banco:5432`) ainda seria recusada. Por isso a verificação de saúde ficou
`pg_isready -h localhost -U postgres -d projeto`: o `-h` força o teste pela
rede, a mesma entrada da `app`. O `localhost` ali está certo porque o
healthcheck roda dentro do próprio container do banco.

&nbsp;

**3. Derrube e suba de novo: o dado continua lá?**

(x) sim  ( ) não — a saída que prova: `resultado: visita numero 8`

```
$ docker compose -f infra/docker-compose.completo.yml run --rm app
resultado: visita numero 6 registrada no banco          <- antes de derrubar
$ docker compose -f infra/docker-compose.completo.yml down
$ docker compose -f infra/docker-compose.completo.yml up -d
app-1  | resultado: visita numero 7 registrada no banco  <- a app roda ao subir
$ docker compose -f infra/docker-compose.completo.yml run --rm app
resultado: visita numero 8 registrada no banco
$ docker volume ls --filter name=ams-completo
local     ams-completo_dados-banco
```

A contagem seguiu de onde parou: o `down` remove os containers e a rede, mas
preserva o volume nomeado `dados-banco`, onde o dado mora. (O
`teste-lab02.py`, rodado a partir de um volume vazio, conferiu o mesmo:
contagem 1 → 3 depois de derrubar e subir. A linha repetida "aguardando a
aplicação terminar" na `saida-lab02.txt` é do próprio teste — ele reescreve
a mesma linha no terminal, e no arquivo redirecionado as repetições ficam
emendadas; a saída foi mantida crua, como evidência.)

&nbsp;

**4. Agora derrube apagando volumes (`down -v`). E agora?**

( ) continua  (x) sumiu — a saída que prova: `resultado: visita numero 1`

```
$ docker compose -f infra/docker-compose.completo.yml down -v
 Volume ams-completo_dados-banco Removed
$ docker compose -f infra/docker-compose.completo.yml up -d
app-1  | resultado: visita numero 1 registrada no banco
$ docker compose -f infra/docker-compose.completo.yml run --rm app
resultado: visita numero 2 registrada no banco
```

A contagem recomeçou: o `-v` apaga o volume, e com ele a tabela `visitas`.
O banco que subiu é novo (inicializou do zero, como na pergunta 2). Mesmo
efeito vale para a senha: ela só é gravada na primeira subida do volume —
trocar o `POSTGRES_PASSWORD` no `.env` sem `down -v` daria
`password authentication failed`.

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Nenhuma. Executado na própria máquina, perfil completo; a pasta `gravado/`
não foi usada.

&nbsp;

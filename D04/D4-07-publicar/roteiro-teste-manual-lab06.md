# Roteiro — refazer o Lab 06 na mão (a minha API no ar, no Render)

> Produção própria (não é do pacote): anotação de trabalho para repetir e
> estudar o Lab 06. Não vai para `main`.

Comandos no PowerShell. Onde o roteiro diz **⏱ ANOTE A HORA**, anote de
verdade (relógio do Windows, com segundos): são os números das perguntas 1 e 2
da folha de observação.

## Antes de começar: o que já existe

- **Repositório de publicação:** `C:\temp\UTFPR\D4-AMS-api`, remoto
  `utfpr-cedagi/D4-AMS-api` (público), branch `main`, commit `858f78a`. É ele
  que o Render lê. Tem só `Dockerfile`, `servidor.py`, `requirements.txt`,
  `src/`, `api/`, `scripts/`, `.dockerignore` e `.gitignore`.
- **A API não precisa de segredo nenhum.** `/decidir` usa a linha de base por
  palavras-chave; não chama o Gemini. A única variável possível é `BANCO_URL`
  (opcional). A chave do Gemini **não** vai para o Render.
- **No `Projeto-AMS`:** o `Dockerfile` da raiz agora é o de publicação; o do
  Lab 04 está em `Dockerfile.lab04`. Sem `PORT`, o servidor sobe na 8000,
  então o compose do Lab 04 continua funcionando.

## 1. Teste local (antes de publicar)

Docker Desktop precisa estar aberto.

```powershell
cd C:\temp\UTFPR\Projeto-AMS
.venv\Scripts\python.exe D04\D4-07-publicar\teste-lab06.py . > D04\D4-07-publicar\saida-lab06.txt
```

Esperado: 5 verificações com ✅, código de saída 0 (`$LASTEXITCODE`). O
`pronto=False` impresso é normal: a imagem sobe sozinha, sem banco.
Para testar a pasta que o Render vai construir:

```powershell
.venv\Scripts\python.exe D04\D4-07-publicar\teste-lab06.py C:\temp\UTFPR\D4-AMS-api
```

## 2. Repositório separado (já feito; para repetir)

```powershell
cd C:\temp\UTFPR\D4-AMS-api
git status                 # leia a lista: nenhum .env pode aparecer
git push -u origin main
```

Conferir em https://github.com/utfpr-cedagi/D4-AMS-api que os arquivos estão
lá e que **não** há `.env`.

## 3. Publicar no Render

Os nomes dos botões vêm do enunciado e podem ter mudado: se a tela for
diferente, anote o que ela mostra (é assim que o mapa do gratuito se corrige).

1. Entrar em https://render.com e criar a conta (pode ser com o GitHub; isso
   já autoriza a leitura do repositório). **Se pedir cartão, pare**: anote o
   que a tela disse e vá para `roteiro-2-tunel.md`.
2. **New +** → **Web Service** → escolher `utfpr-cedagi/D4-AMS-api`. Se o
   repositório não aparecer, é a autorização do GitHub: libere o acesso ao
   repositório (ou à organização `utfpr-cedagi`).
3. **Language: Docker** (não `Python`). O Render constrói a partir do
   `Dockerfile` da raiz.
4. **Plano: Free** (512 MB).
5. **Environment:** nada a cadastrar. Porta: não configure; o Render informa
   `PORT` e o `servidor.py` já lê.
6. **⏱ ANOTE A HORA em que clicar em Create/Deploy** — é o início da
   pergunta 1.
7. Abra a aba **Logs** e acompanhe a construção. Se algo falhar, **copie o
   trecho do log**: é a resposta da pergunta 3.

## 4. Pergunta 1 — do envio à primeira resposta

Assim que o painel mostrar a URL (`https://<nome>.onrender.com`), rode este
laço; ele repete até a rota responder 200 e imprime a hora:

```powershell
$url = "https://<nome>.onrender.com/health"
while ($true) {
  try { $r = Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 20; if ($r.StatusCode -eq 200) { break } } catch {}
  Start-Sleep 3
}
"primeira resposta 200 às $(Get-Date -Format HH:mm:ss)"
$r.Content
```

**⏱ ANOTE A HORA da primeira resposta.** Pergunta 1 = essa hora menos a hora
do Deploy. Guarde também o corpo de `/health`.

## 5. O teste que vale: aba anônima

Janela anônima do navegador (Ctrl+Shift+N), sem sessão:

- `https://<nome>.onrender.com/health`
- `https://<nome>.onrender.com/docs`

Cole o resultado na folha. Se a aba anônima não vê, a entrega não conta.
Teste também a rota de decisão (cliente Python, por causa dos acentos):

```powershell
.venv\Scripts\python.exe -I -c "import json,urllib.request as u; r=u.Request('https://<nome>.onrender.com/decidir', json.dumps({'texto':'troca de motor, risco elétrico NR-10','prioridade':2}).encode(), {'Content-Type':'application/json'}); print(u.urlopen(r, timeout=120).read().decode())"
```

## 6. Pergunta 4 — a rota de saúde acusa o banco?

Sem `BANCO_URL` cadastrada, o esperado é `banco: falhou` e `pronto: false`,
com o serviço no ar. Copie o `detalhe` real. Onde se ajusta: na variável
`BANCO_URL` do painel do Render (**Environment**), não no código; trocar um
segredo é reiniciar em **Manual Deploy**, não reconstruir. Publicar com a
base vazia é legítimo (slide 24).

## 7. Pergunta 2 — quanto demorou para acordar

Não mexa no serviço por **mais de 15 minutos** (a gravação do professor viu o
serviço ainda acordado com 17 e 25 min; registre o que acontecer com o seu).
**⏱ ANOTE A HORA da última chamada.** Depois:

```powershell
$url = "https://<nome>.onrender.com/health"
"1ª chamada: " + (Measure-Command { try { Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 120 | Out-Null } catch { "erro: $($_.Exception.Message)" } }).TotalSeconds + " s"
"2ª chamada: " + (Measure-Command { Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 120 | Out-Null }).TotalSeconds + " s"
```

A 1ª é o despertar; a 2ª é a referência com o serviço acordado. Se a 1ª der
erro de tempo esgotado, é o serviço acordando, não defeito do código: repita.

## 8. Pergunta 3 — o que o registro mostra numa falha

Use um trecho real do log (uma construção quebrada serve). Se nada falhou
sozinho, provoque numa branch descartável do `D4-AMS-api` (por exemplo, um
`CMD` com nome de arquivo errado) e copie o trecho do log. Depois volte
o serviço para a `main`.

## 9. Fechamento

- Preencher `D04\D4-07-publicar\folha-de-observacao.md` (4 respostas + URL +
  "aba anônima: responde"), cada uma com a saída ou o tempo que a sustenta.
- Guardar `saida-lab06.txt` (saída do teste local).
- Registrar a rota usada: **roteiro 1 (Render)**.
- Atualizar a tabela do `D04\CLAUDE.md` e criar o ponteiro `ENTREGA-LAB06.md`
  para o repositório `D4-AMS-api` (como o `ENTREGA-AO1.md`).
- `Dockerfile`, `Dockerfile.lab04` e `servidor.py` ficam **fora de `D04/`**:
  entram à mão na entrega.

## Tabela de horas (preencher)

| Marco | Hora |
|---|---|
| Clique em Deploy | |
| Construção chegou a `live` | |
| Primeira resposta 200 de `/health` | |
| Última chamada antes de deixar parado | |
| Primeira chamada depois do sono (e duração) | |

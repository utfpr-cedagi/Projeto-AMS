# Roteiro — testar o Lab 05 na mão

> Produção própria (não é do pacote): anotação de trabalho para repetir e
> estudar o Lab 05 sem mexer em nada da entrega. Não vai para `main`.

Tudo da **raiz do projeto** (`c:\temp\UTFPR\Projeto-AMS`), no PowerShell.

## Antes de começar: três coisas que mudam neste projeto

1. **A porta do modelo é a 11435, não a 11434.** Esta máquina tem um Ollama
   nativo do Windows em `127.0.0.1:11434` (com `llama3.1:8b`). Na 11434, o
   `medir.py` fala com ele e recebe 404. Por isso todo comando abaixo define
   `$env:MODELO_URL` apontando para a 11435.
2. **Não sobrescreva os CSVs da entrega.** O `medir.py` grava por padrão em
   `D04\D4-05-laboratorios-E3\medicoes-<origem>.csv`, que são os arquivos
   commitados. Aqui, toda medição usa `--saida` para a pasta temporária do
   Windows.
3. **Nenhum outro stack de pé** nas portas 5432/8000 (AO1 `d4-stack`, ou os
   composes `.lab02.yml`/`.lab04.yml`). Confira com `docker ps`.

As variáveis `$env:` valem só para a janela onde foram definidas. Se abrir
outra janela, defina de novo.

## 1. Subir o stack e conferir o modelo

```powershell
docker compose -f infra\docker-compose.completo.yml --env-file infra\.env up -d --build --wait

# o modelo continua no volume (não precisa baixar de novo):
docker compose -f infra\docker-compose.completo.yml exec modelo ollama list
```

Uma linha com `qwen2.5:3b-instruct-q4_K_M` e `1.9 GB` quer dizer que o modelo
está lá. Se vierem só os títulos das colunas, baixe de novo:

```powershell
docker compose -f infra\docker-compose.completo.yml exec modelo ollama pull qwen2.5:3b-instruct-q4_K_M
```

Para ver os dois Ollama lado a lado (o nativo e o do container):

```powershell
Invoke-RestMethod http://127.0.0.1:11434/api/version   # nativo do Windows (0.40.x)
Invoke-RestMethod http://127.0.0.1:11435/api/version   # o do stack (0.33.2)
```

## 2. Uma chamada de conferência (não grava nada)

```powershell
$env:MODELO_URL = "http://127.0.0.1:11435/v1"
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\esqueleto-lab05\medir.py --uma-chamada --referencia D04\D4-04-comecar-a-ao1\projeto-referencia
```

A primeira chamada demora mais (~15–20 s), porque inclui carregar o modelo
na memória. Rode de novo e compare: a segunda já vem com o modelo carregado.

Para ver se o modelo está carregado, e até quando fica:

```powershell
docker compose -f infra\docker-compose.completo.yml exec modelo ollama ps
```

## 3. As vinte perguntas no local (grava fora da entrega)

```powershell
$env:MODELO_URL = "http://127.0.0.1:11435/v1"
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\esqueleto-lab05\medir.py --origem local --referencia D04\D4-04-comecar-a-ao1\projeto-referencia --saida $env:TEMP\medicoes-local-teste.csv
```

Leva uns 3 minutos. No fim aparecem o p50 e o p95, com a definição do
`PROTOCOLO.md` (interpolado). Compare com os da entrega (p50 7 631,5 ms,
p95 19 454,7 ms) e repare se as perguntas mais lentas continuam sendo as de
resposta mais longa.

**Para ver a memória ao mesmo tempo**, abra uma segunda janela antes:

```powershell
docker stats ams-completo-modelo-1
```

Na entrega, o container foi de ~42 MiB (modelo descarregado) para
~2,1 GB (carregado). Para começar do zero, descarregue antes:

```powershell
docker compose -f infra\docker-compose.completo.yml exec modelo ollama stop qwen2.5:3b-instruct-q4_K_M
```

## 4. As vinte perguntas na API (com a sua chave)

```powershell
$env:GEMINI_API_KEY = "<a sua chave>"
$env:GEMINI_MODEL = "gemini-3.5-flash-lite"
echo $env:GEMINI_MODEL
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\esqueleto-lab05\medir.py --origem api --referencia D04\D4-04-comecar-a-ao1\projeto-referencia --saida $env:TEMP\medicoes-api-teste.csv
```

A chave fica só nesta janela, nunca em arquivo. Se der **429/503**
("sobrecarga no serviço"), é o limite da camada gratuita (~15 chamadas por
minuto): espere um minuto e rode de novo, ou use a versão espaçada, que
espera 5 s antes de cada pergunta (a espera fica fora da latência):

```powershell
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\exploracao-lab05-medir-espacado.py --origem api --referencia D04\D4-04-comecar-a-ao1\projeto-referencia --saida $env:TEMP\medicoes-api-teste.csv
```

Repare nas chamadas que destoam (2–7 s contra ~0,8 s das outras): costumam
ser as esperas do cliente depois de um 429, e são elas que puxam o p95.

## 5. A rota gravada (sem rede, sem modelo)

Útil para estudar o fluxo sem gastar cota nem esperar o modelo:

```powershell
$env:RESPOSTAS_GRAVADAS = "D04\D4-05-laboratorios-E3\gravado-lab05\respostas-gravadas.json"
$env:GRAVACAO_USAR = "local"
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\esqueleto-lab05\medir.py --origem gravado --referencia D04\D4-04-comecar-a-ao1\projeto-referencia --saida $env:TEMP\medicoes-gravado-local.csv

$env:GRAVACAO_USAR = "api"
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\esqueleto-lab05\medir.py --origem gravado --referencia D04\D4-04-comecar-a-ao1\projeto-referencia --saida $env:TEMP\medicoes-gravado-api.csv
```

As latências são as da máquina que gravou (i7-12700KF, 64 GB), não as
desta. Compare com as nossas: é o mesmo modelo em outra máquina.

## 6. O teste do professor, só no terminal

```powershell
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\teste-lab05.py
```

- **Sem `>` no fim:** o `saida-lab05.txt` commitado não é sobrescrito.
- Ele só **lê** os `medicoes-local.csv` e `medicoes-api.csv` da entrega
  (não os de teste da pasta temporária) e o `PROTOCOLO.md`. Não chama o
  modelo e não precisa do stack de pé.
- Refaz o p50/p95 com a definição do protocolo e confere se batem com o
  que o `medir.py` gravou.

## 7. Estudar o protocolo

O `PROTOCOLO.md` da raiz é o que o `medir.py` lê. Cada caixa marcada aponta
para o trecho do `protocolo-avaliacao.md` (D3) de onde veio. Para ver o que
o programa entende dele:

```powershell
.venv\Scripts\python.exe -c "import sys; sys.argv=['x','--referencia','D04/D4-04-comecar-a-ao1/projeto-referencia']; sys.path.insert(0,'D04/D4-05-laboratorios-E3/esqueleto-lab05'); import medir; from pathlib import Path; print(medir._ler_protocolo(Path('PROTOCOLO.md')))"
```

Experimento: troque a seção 3 para "vizinho mais próximo por posto" numa
**cópia** do arquivo e meça com `--protocolo <cópia>`. Os percentis mudam
sobre a mesma amostra, que é o ponto do campo 3. Não altere o
`PROTOCOLO.md` da raiz: o `teste-lab05.py` confere os CSVs da entrega contra
ele.

## 8. No fim: derrubar, preservando os volumes

```powershell
docker compose -f infra\docker-compose.completo.yml down
```

**Nunca use `-v`:** ele apaga o volume do banco (labs 02/03) e o do modelo
(os 1,9 GB do `qwen2.5`).

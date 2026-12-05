# Folha de observação — Laboratório 01

**As quatro perguntas do slide 33, cada uma com o número que a sustenta.**
Respontidas por escrito, fazem parte da entrega.

**1. Quanto tempo levou a primeira construção? E a segunda?**

Primeira: **45,1 s** · Segunda: **3,4 s**

A diferença entre as duas é um conceito, não sorte. Qual?

R: **Cache de camadas.** Cada instrução do Dockerfile vira uma camada, e o
Docker só refaz uma camada quando o que ela usa mudou. Na segunda construção
nada mudou, então todas as etapas aparecem como `CACHED` na saída e só resta
o tempo de conferir o contexto e montar a imagem. Na primeira, cerca de 30 s
foram só para preparar a imagem base `python:3.12` (passo `FROM`, já
baixada antes com `docker pull`); o `pip install` levou 3,7 s, porque o
`requirements.txt` está vazio.

**2. Qual o tamanho final da imagem, em megabytes?**

(`docker images lab01`)

**178 MB** (a base `python:3.12-slim` sozinha tem 179 MB; a
`python:3.12` do primeiro estágio tem 1,62 GB e não entra na imagem final,
porque a construção em dois estágios só leva para o final o que o
`COPY --from=construcao` copia).

&nbsp;

**3. O que aconteceu quando você alterou uma linha do código?**

Altere uma linha em `src/`, construa de novo e anote o tempo: **3,5 s**.
O que NÃO foi refeito nessa construção?

R: Alterei a primeira linha de `src/ams/exemplo.py`. **Não foram refeitos** a
cópia do `requirements.txt` nem o `pip install`, que apareceram como `CACHED`.
Só a camada `COPY src/ ./src/` foi refeita (0,1 s). É o efeito da ordem do
Dockerfile: as dependências são copiadas e instaladas ANTES do código, então
mudar o código não invalida a instalação. Se o código fosse copiado antes,
qualquer mudança nele refaria também o `pip install`.

**4. E quando alterou o arquivo de dependências?**

Acrescente uma linha em `requirements.txt` (pode ser `rich`), construa de novo
e anote o tempo: **14,6 s**.
O que essa construção refez que a anterior não refez?

R: Acrescentei `rich` ao `requirements.txt`. Essa construção **refez a cópia do
`requirements.txt` e o `pip install`** (5,9 s, instalou `rich`,
`markdown-it-py`, `mdurl` e `pygments`), e com isso também todas as camadas
depois dele: a cópia de `/instalado` para o estágio final (1,5 s) e a cópia
do código. Mudar uma camada invalida ela e todas as seguintes. A imagem subiu
para 195 MB. Depois da medição, o `rich` foi retirado e o `exemplo.py`
voltou ao original.

---

**E, se você usou uma das camadas de apoio** (o esqueleto ou a solução), ou a
rota gravada da pasta `gravado/`, registre aqui qual — sem penalidade nenhuma;
é informação para o professor, não nota:

R: Usei o **esqueleto** do pacote (`esqueleto/Dockerfile` e
`esqueleto/.dockerignore`), completando as seis lacunas, e o `exemplo.py` de
`para-o-projeto-padrao/` (projeto padrão, AMS), mantendo o meu
`src/ams/baseline.py` da D2. Não usei a rota gravada. A terceira linha do
`.dockerignore` (`.env.example`) foi descomentada antes da primeira
construção.

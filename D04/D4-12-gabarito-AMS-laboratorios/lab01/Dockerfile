# A imagem do AMS — gabarito do laboratório 01 (D4-E1 slides 27, 32 e 33).
#
# É a solução do laboratório com o pacote JÁ RESOLVIDO para o projeto padrão:
# a última linha diz `ams.exemplo`, e não o pacote do módulo de exemplo. Copie
# este arquivo para a raiz do repositório do AMS como `Dockerfile` e construa —
# não há nada a editar.
#
#     docker build -t lab01-ams .
#     docker run --rm lab01-ams
#
# Esperado: uma linha começando com `resultado:` (a decisão da linha de base).
#
# ATENÇÃO À ORDEM DOS DOIS DOCKERFILE DESTE GABARITO:
#   * ESTE é o estado do projeto DEPOIS do laboratório 01 — só `src/`;
#   * `projeto-ams/Dockerfile` é o estado do FIM do módulo: ele copia também a
#     pasta `api/` e sobe o uvicorn, e por isso só constrói depois do
#     laboratório 04. Usado antes, falha com `"/api": not found`.
# Para conferir o laboratório 01, use este. Para conferir o módulo inteiro (e a
# Atividade Orientada 1), use o outro.
#
# E NÃO ESQUEÇA A VOLTA: depois do laboratório 01, copie o
# `projeto-ams/Dockerfile` por cima deste na raiz do repositório. Deixar este
# aqui faz o laboratório 04 falhar com `a rota /health não respondeu` — o CMD
# abaixo imprime uma linha e TERMINA, e container que termina não abre porta.

# Estágio de construção: a imagem completa do Python, que traz o pip e as
# ferramentas de compilação. O nome depois do AS é o que o segundo estágio cita.
FROM python:3.12 AS construcao

WORKDIR /app

# O arquivo de dependências entra sozinho, ANTES do código. Só ele mudar não
# joga fora o cache das camadas de cima; e o código mudar não refaz a instalação.
# É esta a ordem que a NOTA_PROFESSOR do slide 33 manda comparar.
COPY requirements.txt .

# --prefix=/instalado: o pip coloca tudo numa pasta separada, que o segundo
# estágio copia inteira. O mkdir antes é necessário para o caso do arquivo de
# dependências VAZIO: sem pacote nenhum para instalar, o pip não cria a pasta,
# e o COPY do segundo estágio falharia com "/instalado": not found.
#
# E copie a pasta /instalado INTEIRA: o pip instala as BIBLIOTECAS em
# /instalado/lib e os PROGRAMAS de linha de comando (o uvicorn, o pytest) em
# /instalado/bin. Copiar só a pasta de bibliotecas produz uma imagem que
# constrói sem aviso e morre na subida com
# "exec: uvicorn: executable file not found".
RUN mkdir -p /instalado && pip install --no-cache-dir --prefix=/instalado -r requirements.txt

# Estágio de execução: a imagem enxuta, sem ferramentas de compilação.
FROM python:3.12-slim

WORKDIR /app

# A pasta inteira — lib E bin — para o lugar padrão do Python na imagem final.
COPY --from=construcao /instalado /usr/local

# Agora sim, o código — por último, porque é o que mais muda.
COPY src/ ./src/

# O Python procura módulos no diretório corrente; o código está em /app/src,
# não em /app. Sem esta linha, `python -m ams.exemplo` morre com
# ModuleNotFoundError — um erro que parece "pacote não instalado" e manda
# caçar o problema no lugar errado.
ENV PYTHONPATH=/app/src

# A demonstração que imprime a linha "resultado: …" — no AMS, a decisão da
# linha de base da D2 sobre uma leitura de máquina.
CMD ["python", "-m", "ams.exemplo"]

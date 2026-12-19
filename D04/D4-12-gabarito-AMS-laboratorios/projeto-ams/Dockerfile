# A imagem do meu projeto — SOLUÇÃO comentada (D4-E1 slides 27, 32 e 33).
#
# Dois estágios: compilar/instalar em um, executar no outro. O conflito que os
# dois estágios resolvem: instalar dependências pode exigir ferramentas pesadas;
# executar, não. As ferramentas ficam para trás e não viajam na imagem final
# (slide 27) — o ganho típico num projeto Python deste curso é de várias
# centenas de megabytes.
#
# A ordem das instruções NÃO é estética (slide 33): o Docker reaproveita o
# resultado de cada instrução enquanto o que ela usa não mudar. O arquivo de
# dependências muda de semana em semana; o código muda de hora em hora. Por isso
# o requirements.txt entra ANTES do código: alterar uma linha do seu programa
# reaproveita a instalação inteira, e alterar o requirements refaz só o que
# depende dele.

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
# e o COPY do segundo estágio falharia com "/instalado": not found — um erro
# que não menciona a linha culpada. Módulos da primeira disciplina muitas vezes
# são só biblioteca padrão; este arquivo precisa funcionar para eles também.
#
# ATENÇÃO, e isto foi descoberto na pele pela conferência de execução deste
# material: o pip instala as BIBLIOTECAS em /instalado/lib e os PROGRAMAS de
# linha de comando (o uvicorn, o pytest, o próprio console do seu pacote) em
# /instalado/bin. Copiar da imagem só a pasta de bibliotecas produz uma imagem
# que constrói sem um aviso e morre na subida com
# "exec: uvicorn: executable file not found". Copie a pasta /instalado INTEIRA.
RUN mkdir -p /instalado && pip install --no-cache-dir --prefix=/instalado -r requirements.txt

# Estágio de execução: a imagem enxuta, sem ferramentas de compilação.
FROM python:3.12-slim

WORKDIR /app

# A pasta inteira — lib E bin — para o lugar padrão do Python na imagem final.
COPY --from=construcao /instalado /usr/local

# Agora sim, o código — por último, porque é o que mais muda.
COPY src/ ./src/
COPY api/ ./api/

# O verificador da AO1 viaja na imagem porque, no perfil completo, ele
# PRECISA rodar de DENTRO da rede: banco, objetos e modelo não publicam
# porta e só existem pelos nomes de serviço. Sem esta linha, o comando que
# o enunciado da AO1 manda dar morre com
# `can't open file '/app/scripts/verifica_stack.py'`.
COPY scripts/ ./scripts/

# O Python procura módulos no diretório corrente; o seu código está em /app/src,
# não em /app. Sem esta linha, `python -m <pacote>.exemplo` morre com
# ModuleNotFoundError — um erro que parece "pacote não instalado" e manda o
# aluno caçar o problema no lugar errado. O caminho resolve.
ENV PYTHONPATH=/app/src

# A demonstração que imprime a linha "resultado: …" (enunciado, seção 0).
# O pacote do AMS é ams.
CMD ["uvicorn", "api.principal:app", "--host", "0.0.0.0", "--port", "8000"]

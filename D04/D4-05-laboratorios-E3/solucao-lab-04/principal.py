# -*- coding: utf-8 -*-
"""A aplicação FastAPI do seu projeto — solução comentada.

Três peças (D4-E3 slides 5 a 7):
  POST /decidir  recebe o caso do domínio e devolve a decisão do adaptador;
  GET  /health   verifica as dependências e diz qual falhou;
  GET  /docs     documentação que nasce sozinha, a partir dos modelos.

Regra da rota: ela não é onde o agente pensa — recebe, valida, chama o
adaptador e traduz (slide 5). Nada de lógica aqui dentro.
"""

from __future__ import annotations

import os

import psycopg
from fastapi import FastAPI
from pydantic import BaseModel, Field

from .adaptador_baseline import decidir
from .ferramentas import roteador  # pronto, ligado e vazio — leia o comentário do arquivo

app = FastAPI(title="API do projeto")
app.include_router(roteador)


# ── os dois modelos — é deles que a documentação nasce sozinha ───────────────

class Caso(BaseModel):
    # O teto de tamanho de entrada (slide 8: "tamanho máximo de entrada, ou
    # alguém envia um livro"). O ESQUELETO deste laboratório NÃO o tem de
    # propósito: a terceira pergunta da folha é "envie uma entrada gigante,
    # o que acontece?", e a surpresa — a rota aceita o livro inteiro — é o
    # conteúdo. Esta solução traz o conserto: 10.000 caracteres comportam a
    # maior descrição do domínio com folga e recusam o resto com mensagem
    # clara (HTTP 422), sem colocar lógica de validação dentro da rota.
    texto: str = Field(max_length=10_000)
    prioridade: int = 3


class Decisao(BaseModel):
    # O modelo de SAÍDA. É por ele que a documentação automática mostra o
    # que a rota devolve — e é o segundo dos "dois modelos" que o slide 5
    # pede (um de entrada, um de saída, os dois validados). O tipo de
    # retorno declarado não é enfeite: é o que a documentação usa.
    decisao: str
    fonte: str


# ── a conexão com o banco ────────────────────────────────────────────────────

_conexao = None


def conexao():
    """A conexão com o banco, preguiçosa: cria na primeira necessidade.

    O ENDEREÇO vem da variável BANCO_URL, e dentro do conjunto o banco não é
    localhost: é o NOME DO SERVIÇO no arquivo de orquestração. Dentro do
    container da API, localhost é o próprio container — conectar em
    127.0.0.1:5432 ali dentro falha com "connection refused", e a mensagem
    crua do driver não diz qual dos dois endereços você confundiu. É o erro
    que a nota do professor do slide 9 manda nomear em voz alta.

    O connect_timeout=3 existe para a rota de saúde: sem ele, quando o banco
    estiver fora do ar a rota fica presa na espera padrão do driver (minutos)
    em vez de responder em segundos com o diagnóstico.
    """
    global _conexao
    if _conexao is None or _conexao.closed:
        _conexao = psycopg.connect(os.environ["BANCO_URL"], connect_timeout=3)
    return _conexao


# ── as rotas ─────────────────────────────────────────────────────────────────


@app.get("/health")
def saude() -> dict:
    """Verifica as dependências e diz qual falhou — nunca propaga exceção.

    Uma rota de saúde que só devolve a palavra certa não serve para nada: ela
    responde bem enquanto o banco está fora do ar, e é justamente aí que
    alguém precisaria dela (slide 7). A exceção é capturada e traduzida em
    estado — uma rota de saúde que devolve erro de servidor não é
    diagnóstico, é mais um sintoma. É esta rota que o provedor vai consultar
    no segundo sábado para decidir se o serviço subiu (slide 21).
    """
    estado = {"api": "ok"}
    try:
        conexao().execute("SELECT 1")
        estado["banco"] = "ok"
    except Exception:  # noqa: BLE001 — traduzir em estado é o trabalho da rota
        estado["banco"] = "falhou"
    pronto = all(v == "ok" for v in estado.values())
    return {"pronto": pronto, "detalhe": estado}


@app.post("/decidir")
def rota_decidir(caso: Caso) -> Decisao:
    # Uma linha, e é a única que é sua: a rota chama o adaptador e devolve o
    # resultado. Nada de lógica aqui — quem decide é o adaptador; a rota
    # atende (slide 5).
    return decidir(caso.texto, caso.prioridade)

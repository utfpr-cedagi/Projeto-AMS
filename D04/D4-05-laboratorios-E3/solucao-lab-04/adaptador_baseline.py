# -*- coding: utf-8 -*-
"""O adaptador da linha de base — a única função que é SUA nesta API.

A rota `/decidir` chama SEMPRE o adaptador, nunca o seu código diretamente
(D4-E3 slide 6). É esta assinatura que faz quarenta e quatro linhas de base
diferentes caberem no mesmo formato — **a assinatura não muda**; quem muda é
o corpo. É o pedido PC-1 da coordenação: uma assinatura única para todas as
entregas.

Abaixo, a regra trivial de fábrica. Substitua o corpo pelo raciocínio da SUA
linha de base da disciplina anterior; nada mais muda em lugar nenhum.
"""

from __future__ import annotations


def decidir(texto: str, prioridade: int = 3) -> dict:
    """Recebe o caso do domínio, devolve a decisão.

    O contrato de retorno é rígido: um dicionário com, no mínimo, `decisao`
    (o que o sistema diz a fazer) e `fonte` (quem decidiu — o que a auditoria
    da D12 vai pedir). Devolver a fonte junto à decisão é o que permite, mais
    tarde, dizer se uma resposta saiu da linha de base ou do modelo.
    """
    # Regra trivial de fábrica, para o stack subir funcional desde o primeiro
    # dia. Substitua por SUA linha de base; a regra abaixo só lê a
    # prioridade, que o modelo de entrada garante estar entre 1 e 5.
    if prioridade <= 2:
        decisao = "atender agora"
    elif prioridade == 3:
        decisao = "agendar na janela da semana"
    else:
        decisao = "aguardar próxima janela"
    return {"decisao": decisao, "fonte": "baseline (regra por prioridade)"}

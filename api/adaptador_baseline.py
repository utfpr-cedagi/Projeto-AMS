# -*- coding: utf-8 -*-
"""O adaptador da linha de base — a única função que é SUA nesta API.

A rota `/decidir` chama SEMPRE o adaptador, nunca o seu código diretamente
(D4-E3 slide 6). É esta assinatura que faz quarenta e quatro linhas de base
diferentes caberem no mesmo formato — **a assinatura não muda**; quem muda é
o corpo.

Quem não trouxe a linha de base da disciplina anterior usa a regra trivial
sugerida no comentário e migra a sua depois.
"""

from __future__ import annotations

import sys

# Emojis e acentos precisam sobreviver ao console do Windows mesmo quando a
# saída é redirecionada para arquivo (o PowerShell às vezes usa cp1252 aí).
for canal in (sys.stdout, sys.stderr):
    if hasattr(canal, "reconfigure"):
        canal.reconfigure(encoding="utf-8", errors="replace")


def decidir(texto: str, prioridade: int = 3) -> dict:
    """Recebe o caso do domínio, devolve a decisão.

    ┌ PREENCHER ┐ o corpo da função, com o raciocínio da SUA linha de base
    (a da disciplina anterior). O contrato de retorno é rígido:

      · devolva um dicionário com, no mínimo, as chaves
            `decisao` — o que o sistema diz a fazer
            `fonte`   — quem decidiu (a auditoria da D12 vai pedir)
    · enquanto não substituir, uma regra trivial já serve para o stack
      subir funcional, por exemplo:
            if prioridade <= 2:  decisao = "atender agora"
            elif prioridade == 3: decisao = "agendar na janela da semana"
            else:                 decisao = "aguardar próxima janela"
            return {"decisao": decisao, "fonte": "linha de base"}
    └───────────┘

    Corpo do AMS (Assistente de Manutenção Segura). A linha de base real do
    D02 (`ams.baseline.decidir`) decide por LEITURA DE SENSORES (vibração,
    desgaste) e pelo estado da frota — dados que este contrato (`texto`,
    `prioridade`) não traz. Por isso o corpo aqui é a versão por regras
    explícitas da mesma linha de base, sobre o que chega:

      · a prioridade escolhe a ação, com as MESMAS três ações do D02
        (`parar_para_manutencao`, `inspecionar_antes_de_operar`,
        `seguir_operando`) — e parar sempre vem com bloqueio/etiquetagem;
      · palavras-chave do texto indicam as normas aplicáveis (NR-10/12/35).

    A decisão final é sempre do técnico — o sistema é apoio. Ligar o
    `ams.baseline` dos sensores fica para quando a entrada trouxer leitura.
    """
    if prioridade <= 2:
        decisao = "parar_para_manutencao — bloquear e etiquetar (LOTO) antes de intervir"
    elif prioridade == 3:
        decisao = "inspecionar_antes_de_operar — agendar na janela da semana"
    else:
        decisao = "seguir_operando — aguardar a próxima janela de manutenção"

    minusculo = texto.lower()
    normas = [nr for nr, palavras in _NORMAS.items()
              if any(p in minusculo for p in palavras)]
    return {
        "decisao": decisao,
        "fonte": "linha de base AMS (regras por prioridade e texto)",
        "normas": normas,
    }


# Palavras-chave → norma regulamentadora (o mesmo recorte do dominio.md).
_NORMAS = {
    "NR-10": ("elétric", "eletric", "painel", "tensão", "tensao", "energia",
              "luz", "fiação", "fiacao", "quadro"),
    "NR-12": ("máquina", "maquina", "ferramenta", "motor", "freio", "eixo",
              "prensa", "esteira", "ruído", "ruido", "vibra", "torque"),
    "NR-35": ("altura", "andaime", "escada", "telhado", "plataforma"),
}

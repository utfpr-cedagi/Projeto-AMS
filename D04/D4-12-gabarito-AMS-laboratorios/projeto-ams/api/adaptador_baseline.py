# -*- coding: utf-8 -*-
"""O adaptador da linha de base do AMS — gabarito do caminho padrão da D4.

A assinatura é a da disciplina, e não muda: `decidir(texto, prioridade)`.
O caso do AMS é uma LEITURA de máquina, estruturada; ele viaja em `texto`
como JSON, com os campos da reserva da D2:

    {"data": "2026-03-02", "tipo_maquina": "PRENSA", "idade_meses": 48,
     "temperatura_c": 81.5, "vibracao_mm_s": 4.1,
     "horas_desde_manutencao": 96.0}

`prioridade` não é usada pelo AMS: a urgência sai da própria leitura. O campo
fica na assinatura porque é o contrato comum a todas as entregas.

O estado interno (as falhas por família dentro da janela) vive em memória,
no processo da API. Duas consequências, declaradas:
  - ele só cresce se alguém informar o desfecho: o campo opcional
    `falhou_depois` (0 ou 1) no JSON é registrado DEPOIS da decisão, como o
    ambiente revelando o que aconteceu;
  - reiniciar o container apaga o estado. Guardá-lo no banco é o passo
    seguinte (D7 e D10); aqui a escolha é a mais simples que funciona.
"""

from __future__ import annotations

import json

from ams.baseline import EstadoDaFrota
from ams.baseline import decidir as decidir_leitura

_ESTADO = EstadoDaFrota()
_CAMPOS = ("data", "tipo_maquina", "idade_meses", "temperatura_c",
           "vibracao_mm_s", "horas_desde_manutencao")


def decidir(texto: str, prioridade: int = 3) -> dict:
    """Recebe a leitura em JSON, devolve a decisão da linha de base da D2."""
    try:
        leitura = json.loads(texto)
        faltando = [c for c in _CAMPOS if c not in leitura]
        if faltando:
            raise ValueError(f"faltam os campos {faltando}")
        caso = {
            "data": str(leitura["data"]),
            "tipo_maquina": str(leitura["tipo_maquina"]),
            "idade_meses": int(leitura["idade_meses"]),
            "temperatura_c": float(leitura["temperatura_c"]),
            "vibracao_mm_s": float(leitura["vibracao_mm_s"]),
            "horas_desde_manutencao": float(leitura["horas_desde_manutencao"]),
            "falhou_depois": int(leitura.get("falhou_depois", 0)),
        }
    except (ValueError, TypeError) as erro:
        return {"decisao": "leitura_invalida",
                "fonte": f"baseline AMS — texto não é uma leitura válida: {erro}"}
    decisao = decidir_leitura(caso, _ESTADO)
    if "falhou_depois" in leitura:
        _ESTADO.registrar_desfecho(caso)
    return {"decisao": decisao, "fonte": "baseline AMS (regras da D2, estado da frota)"}

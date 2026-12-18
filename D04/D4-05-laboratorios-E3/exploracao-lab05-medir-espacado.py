# -*- coding: utf-8 -*-
r"""Produção própria (não é do pacote): roda o medir.py do pacote, SEM alterá-lo,
com uma espera entre as perguntas.

Por quê: na primeira medição da origem api (18/12/2026) o Gemini da camada
gratuita respondeu 429/503 na 15ª chamada — as vinte perguntas seguidas passam
do limite de ~15 chamadas por minuto, e o medir.py só grava o CSV no fim.

O que muda: só o RITMO. Antes de cada pergunta, espera ESPERA_S segundos.
A latência continua sendo a que o cliente_llm.py cronometra em volta da
chamada ao modelo — a espera fica FORA do número. A premissa continua "uma
chamada por vez". Argumentos são os mesmos do medir.py.

Uso, da raiz do projeto (PowerShell, com GEMINI_API_KEY e GEMINI_MODEL na janela):
    .venv\Scripts\python.exe D04\D4-05-laboratorios-E3\exploracao-lab05-medir-espacado.py --origem api --referencia D04\D4-04-comecar-a-ao1\projeto-referencia
"""

from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

ESPERA_S = 5.0

MEDIR = Path(__file__).resolve().parent / "esqueleto-lab05" / "medir.py"
spec = importlib.util.spec_from_file_location("medir", MEDIR)
medir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(medir)  # o medir.py lê --referencia do sys.argv, como sempre

_chamar_original = medir.chamar


def _chamar_espacado(prompt: str):
    time.sleep(ESPERA_S)  # fora do cronômetro: quem mede é o cliente_llm
    return _chamar_original(prompt)


medir.chamar = _chamar_espacado
print(f"(espaçado: {ESPERA_S:.0f} s de espera antes de cada pergunta, fora da latência)")
raise SystemExit(medir.main())

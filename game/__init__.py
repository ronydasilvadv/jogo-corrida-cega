# -*- coding: utf-8 -*-
"""Módulo do motor do jogo."""

from game.engine import iniciar_jogo
from game.dificuldade import DIFICULDADES, obter_configuracao

__all__ = [
    "iniciar_jogo",
    "DIFICULDADES",
    "obter_configuracao"
]
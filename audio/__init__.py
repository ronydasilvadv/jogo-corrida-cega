# -*- coding: utf-8 -*-
"""Módulo de áudio do jogo."""

from audio.manager import (
    carregar_sons,
    tocar_som,
    tocar_e_esperar,
    tocar_som_direcional,
    iniciar_musica_fundo,
    loaded_sounds
)
from audio.paths import SONS_PATHS

__all__ = [
    "carregar_sons",
    "tocar_som",
    "tocar_e_esperar",
    "tocar_som_direcional",
    "iniciar_musica_fundo",
    "loaded_sounds",
    "SONS_PATHS"
]
# -*- coding: utf-8 -*-
"""Configurações de níveis de dificuldade do jogo."""

DIFICULDADES = {
    1: {
        "nome": "Fácil",
        "tempo_base": 2.0,
        "aceleracao": 0.018,
        "min_tempo": 0.001,
        "caixa_probabilidade": 15
    },
    2: {
        "nome": "Médio",
        "tempo_base": 1.5,
        "aceleracao": 0.025,
        "min_tempo": 0.001,
        "caixa_probabilidade": 10
    },
    3: {
        "nome": "Difícil",
        "tempo_base": 1.0,
        "aceleracao": 0.040,
        "min_tempo": 0.001,
        "caixa_probabilidade": 5
    },
    4: {
        "nome": "Impossível",
        "tempo_base": 0.8,
        "aceleracao": 0.055,
        "min_tempo": 0.001,
        "caixa_probabilidade": 2
    }
}


def obter_configuracao(nivel):
    """Retorna a configuração de dificuldade para o nível especificado."""
    return DIFICULDADES.get(nivel, DIFICULDADES[4])
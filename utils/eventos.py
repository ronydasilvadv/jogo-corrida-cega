# -*- coding: utf-8 -*-
"""Funções auxiliares para gerenciamento de eventos Pygame."""

import pygame
import config


def get_all_pygame_events():
    """Coleta e retorna todos os eventos pendentes do Pygame."""
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            config.jogo_encerrar = True
    return events
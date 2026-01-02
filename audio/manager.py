# -*- coding: utf-8 -*-
"""Gerenciador de carregamento e reprodução de sons."""

import pygame
import random
import time
import os
import sys # Importação necessária para o PyInstaller
import numpy as np

from audio.paths import SONS_PATHS
import config

# Dicionário de sons carregados
loaded_sounds = {}

def get_resource_path(relative_path):
    """Retorna o caminho correto para o arquivo, seja em script ou .exe"""
    try:
        # Se estiver rodando como .exe, o PyInstaller define sys._MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        # Se estiver rodando como script, usa o caminho atual
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def carregar_sons():
    """Carrega todos os sons do jogo na memória."""
    global loaded_sounds
    
    for key, value in SONS_PATHS.items():
        if isinstance(value, list):
            loaded_sounds[key] = []
            for f_path in value:
                try:
                    # USANDO O get_resource_path aqui
                    full_path = get_resource_path(f_path)
                    loaded_sounds[key].append(pygame.mixer.Sound(full_path))
                except (pygame.error, FileNotFoundError):
                    loaded_sounds[key].append(None)
        elif key not in ["musica", "instrucoes", "inicio", "fim"]:
            try:
                # E AQUI TAMBÉM
                full_path = get_resource_path(value)
                loaded_sounds[key] = pygame.mixer.Sound(full_path)
            except (pygame.error, FileNotFoundError):
                loaded_sounds[key] = None

def tocar_som(nome_som):
    """Toca um som curto de forma não bloqueante."""
    try:
        if nome_som in loaded_sounds and loaded_sounds[nome_som] is not None:
            if isinstance(loaded_sounds[nome_som], list):
                playable_sounds = [s for s in loaded_sounds[nome_som] if s is not None]
                if playable_sounds:
                    random.choice(playable_sounds).play()
            else:
                loaded_sounds[nome_som].play()
    except Exception:
        pass

def tocar_e_esperar(som_nome):
    """Toca um som usando pygame.mixer.music e espera sua duração."""
    from utils.eventos import get_all_pygame_events
    
    try:
        if som_nome in SONS_PATHS:
            # AJUSTADO: usando get_resource_path
            full_path = get_resource_path(SONS_PATHS[som_nome])
            pygame.mixer.music.load(full_path)
            pygame.mixer.music.play()
            start_time = time.time()
            max_wait = 10
            
            while pygame.mixer.music.get_busy() and (time.time() - start_time < max_wait):
                for event in get_all_pygame_events():
                    if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                        config.jogo_encerrar = True
                        pygame.mixer.music.stop()
                        return
                pygame.time.Clock().tick(30)
            
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()
    except (pygame.error, FileNotFoundError, Exception):
        pass

def tocar_som_direcional(nome_evento, direcao, sound_obj=None):
    """Toca um som com efeito de pan direcional (estéreo)."""
    try:
        original_sound = sound_obj
        
        if original_sound is None:
            if nome_evento in loaded_sounds and loaded_sounds[nome_evento] is not None:
                original_sound = loaded_sounds[nome_evento]
            elif "obstaculos_varios" in loaded_sounds and loaded_sounds["obstaculos_varios"]:
                playable_sounds = [s for s in loaded_sounds["obstaculos_varios"] if s is not None]
                if playable_sounds:
                    original_sound = random.choice(playable_sounds)

        if original_sound is None:
            return

        # Converte o som para array para manipular o balanço (L/R)
        som_array = pygame.sndarray.array(original_sound).astype(np.float32)

        if som_array.ndim == 1:
            som_array = np.stack((som_array, som_array), axis=-1)

        pan_reduction_factor = 0.1
        if direcao == "esquerda":
            som_array[:, 1] *= pan_reduction_factor
        elif direcao == "direita":
            som_array[:, 0] *= pan_reduction_factor

        som_modificado = pygame.sndarray.make_sound(som_array.astype(np.int16))
        som_modificado.play()
    except Exception:
        pass

def iniciar_musica_fundo():
    """Inicia a música de fundo em loop."""
    try:
        full_path = get_resource_path(SONS_PATHS["musica"])
        pygame.mixer.music.load(full_path)
        pygame.mixer.music.set_volume(0.7)
        pygame.mixer.music.play(-1)
    except (pygame.error, FileNotFoundError, Exception):
        pass
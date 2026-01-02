# -*- coding: utf-8 -*-
"""Motor principal do jogo - loop de jogo e lógica."""

import pygame
import random
import time
import socket
import pyperclip
from datetime import datetime
import wx

import config
from audio.manager import (
    tocar_som,
    tocar_e_esperar,
    tocar_som_direcional,
    iniciar_musica_fundo
)
from game.dificuldade import obter_configuracao
from utils.eventos import get_all_pygame_events
from ui.dialog_jogar_novamente import DialogJogarNovamente


def iniciar_jogo(parent_window, nivel_dificuldade_escolhido):
    """Inicia e gerencia o loop principal do jogo."""
    
    # Loop de aquecimento do Pygame
    warmup_start_time = time.time()
    warmup_duration = 2
    while time.time() - warmup_start_time < warmup_duration:
        get_all_pygame_events()
        if config.jogo_encerrar:
            return 0

    tocar_e_esperar("inicio")
    iniciar_musica_fundo()

    colisoes = 0
    max_colisoes = 3
    vidas_extra = 0
    pontos = 0

    # Configurações de Dificuldade
    cfg = obter_configuracao(nivel_dificuldade_escolhido)
    tempo_base_entre_obstaculos = cfg["tempo_base"]
    aceleracao_por_ponto = cfg["aceleracao"]
    min_tempo_obstaculo = cfg["min_tempo"]
    caixa_probabilidade = cfg["caixa_probabilidade"]
    dificuldade_texto = cfg["nome"]

    ultimo_tempo_evento = time.time()
    tempo_entre_obstaculos_atual = tempo_base_entre_obstaculos

    rodando = True
    musica_pausada = False
    
    teclas_de_jogo_validas = {
        pygame.K_RIGHT, pygame.K_LEFT, pygame.K_UP, pygame.K_DOWN,
        pygame.K_RCTRL, pygame.K_LCTRL
    }

    while rodando and not config.jogo_encerrar:
        events = get_all_pygame_events()
        if config.jogo_encerrar:
            break

        for evento in events:
            if evento.type == pygame.KEYDOWN:
                current_time = time.time()

                if evento.key == pygame.K_HOME:
                    if current_time - config.last_home_press_time > config.debounce_interval:
                        if musica_pausada:
                            pygame.mixer.music.unpause()
                            musica_pausada = False
                        else:
                            pygame.mixer.music.pause()
                            musica_pausada = True
                        config.last_home_press_time = current_time
                elif evento.key == pygame.K_v:
                    if current_time - config.last_v_press_time > config.debounce_interval:
                        colisoes_restantes = (max_colisoes + vidas_extra) - colisoes
                        print(f"Vidas restantes: {colisoes_restantes}")
                        config.last_v_press_time = current_time

        if not rodando:
            break

        if time.time() - ultimo_tempo_evento >= tempo_entre_obstaculos_atual:
            evento_aleatorio = random.choices(
                ["esquerda", "direita", "centro", "cima", "caixa"],
                weights=[24, 24, 24, 24, caixa_probabilidade],
                k=1
            )[0]

            desviou = False
            acao_de_jogo_processada_neste_obstaculo = False 

            tecla_certa = {
                "esquerda": pygame.K_RIGHT,
                "direita": pygame.K_LEFT,
                "centro": pygame.K_UP,
                "cima": pygame.K_DOWN,
                "caixa": (pygame.K_RCTRL, pygame.K_LCTRL)
            }[evento_aleatorio]

            if evento_aleatorio != "caixa":
                tocar_som_direcional(evento_aleatorio, evento_aleatorio)
            else:
                tocar_som("caixa")
            
            inicio_tempo_reacao = time.time()

            while time.time() - inicio_tempo_reacao < 0.7 and not config.jogo_encerrar:
                reaction_events = get_all_pygame_events()
                if config.jogo_encerrar:
                    break

                for evento in reaction_events:
                    if evento.type == pygame.KEYDOWN:
                        current_key_time = time.time()

                        if evento.key == pygame.K_HOME:
                            if current_key_time - config.last_home_press_time > config.debounce_interval:
                                if musica_pausada:
                                    pygame.mixer.music.unpause()
                                    musica_pausada = False
                                else:
                                    pygame.mixer.music.pause()
                                    musica_pausada = True
                                config.last_home_press_time = current_key_time
                        elif evento.key == pygame.K_v:
                            if current_key_time - config.last_v_press_time > config.debounce_interval:
                                colisoes_restantes = (max_colisoes + vidas_extra) - colisoes
                                print(f"Vidas restantes: {colisoes_restantes}")
                                config.last_v_press_time = current_key_time
                        
                        if not acao_de_jogo_processada_neste_obstaculo:
                            if evento.key in teclas_de_jogo_validas:
                                if isinstance(tecla_certa, tuple):
                                    if evento.key in tecla_certa:
                                        if evento_aleatorio == "caixa":
                                            vidas_extra += 1
                                            tocar_som("vida")
                                        else:
                                            tocar_som("desviou")
                                        desviou = True
                                elif evento.key == tecla_certa:
                                    if evento_aleatorio == "caixa":
                                        vidas_extra += 1
                                        tocar_som("vida")
                                    else:
                                        tocar_som("desviou")
                                    desviou = True
                                
                                acao_de_jogo_processada_neste_obstaculo = True
                                break
                
                if acao_de_jogo_processada_neste_obstaculo or config.jogo_encerrar:
                    break

            if not desviou and not config.jogo_encerrar:
                colisoes += 1
                tocar_som("colisao")
            elif desviou and not config.jogo_encerrar:
                pontos += 1

            tempo_entre_obstaculos_atual = max(
                min_tempo_obstaculo,
                tempo_base_entre_obstaculos - (pontos * aceleracao_por_ponto)
            )
            ultimo_tempo_evento = time.time()

        if colisoes >= max_colisoes + vidas_extra:
            pygame.mixer.music.stop()
            tocar_e_esperar("fim")

            agora = datetime.now()
            nome_computador = socket.gethostname()

            dia = agora.day
            mes_extenso = agora.strftime('%B').capitalize()
            ano = agora.year
            hora = agora.hour
            minuto = agora.minute

            nivel_final = (pontos // 10) + 1

            resultado = (
                f"Você fez {pontos} pontos no nível {nivel_final}.\n"
                f"Resultado copiado para a área de transferência.\n\n"
                "Deseja jogar novamente?"
            )

            resultado_completo = (
                f"Dia {dia} de {mes_extenso} de {ano}, às {hora}:{minuto:02d}, "
                f"{nome_computador} concluiu o jogo na dificuldade '{dificuldade_texto}' "
                f"com {pontos} pontos, no nível {nivel_final}."
            )

            pyperclip.copy(resultado_completo)
            print("Fim de jogo!")
            print("Resultado copiado para a área de transferência:")
            print(resultado_completo)

            jogar_novamente_dialog = DialogJogarNovamente(parent_window, resultado)
            res = jogar_novamente_dialog.ShowModal()
            jogar_novamente_dialog.Destroy()

            if res == wx.ID_YES:
                return nivel_dificuldade_escolhido
            else:
                return 0

        pygame.display.flip()
        pygame.time.Clock().tick(60)
    
    return 0
# -*- coding: utf-8 -*-
"""Ponto de entrada principal do jogo Corrida Cega."""

import sys
import os
import pygame
import wx

import config
# Importamos carregar_sons; certifique-se de que dentro de audio.manager 
# os caminhos também usem uma lógica similar se não encontrar os arquivos.
from audio.manager import carregar_sons
from ui.menu_principal import MenuPrincipal
from game.engine import iniciar_jogo

def resource_path(relative_path):
    """ 
    Retorna o caminho absoluto para o recurso, compatível com dev e PyInstaller.
    Isso é vital para que o .exe encontre as pastas de áudio e UI.
    """
    try:
        # O PyInstaller cria uma pasta temporária e armazena o caminho em _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def inicializar_pygame():
    """Inicializa o Pygame e o mixer de áudio."""
    try:
        pygame.init()
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        # Definindo uma janela mínima para o Pygame (necessário para o mixer/eventos)
        pygame.display.set_mode((100, 100))
        pygame.display.set_caption("Corrida Cega")
    except Exception as e:
        print(f"Erro ao inicializar Pygame: {e}")
        sys.exit(1)

def finalizar_pygame():
    """Finaliza o Pygame e libera recursos."""
    if pygame.mixer.get_init():
        pygame.mixer.quit()
    if pygame.get_init():
        pygame.quit()

def main():
    """Função principal do jogo."""
    # Garante que o diretório de trabalho seja o do executável ou da pasta temporária
    try:
        os.chdir(sys._MEIPASS)
    except Exception:
        pass

    inicializar_pygame()
    
    # Carrega os sons. 
    # DICA: Se o erro de "som não encontrado" persistir, o arquivo 
    # audio/manager.py também precisará usar a função resource_path.
    carregar_sons()
    
    app = wx.App(False)
    frame = wx.Frame(None)
    
    try:
        while not config.jogo_encerrar:
            menu = MenuPrincipal(frame)
            resultado = menu.ShowModal()
            nivel = menu.nivel_dificuldade_escolhido
            menu.Destroy()
            
            if resultado == wx.ID_CANCEL or config.jogo_encerrar:
                break
            
            while True:
                nivel_retorno = iniciar_jogo(frame, nivel)
                if nivel_retorno == 0:
                    break
                nivel = nivel_retorno
    
    except Exception as e:
        # Em produção, pode ser útil mostrar o erro em uma mensagem wx
        print(f"Erro inesperado: {e}")
    finally:
        finalizar_pygame()

if __name__ == '__main__':
    main()
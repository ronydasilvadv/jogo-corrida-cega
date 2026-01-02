# -*- coding: utf-8 -*-
"""Função para teste de autofalantes estéreo."""

import time
import wx
from audio.manager import loaded_sounds, tocar_som_direcional


def exibir_teste_autofalantes():
    """Toca sons sequencialmente nos autofalantes esquerdo, centro e direito."""
    
    sound_for_test = None
    try:
        if "teste_autofalante_base" in loaded_sounds and loaded_sounds["teste_autofalante_base"] is not None:
            sound_for_test = loaded_sounds["teste_autofalante_base"]
        elif "obstaculos_varios" in loaded_sounds and loaded_sounds["obstaculos_varios"]:
            playable_sounds = [s for s in loaded_sounds["obstaculos_varios"] if s is not None]
            if playable_sounds:
                sound_for_test = playable_sounds[0]
    except IndexError:
        wx.MessageBox(
            "Não foi possível encontrar um som para testar os autofalantes.",
            "Erro",
            wx.OK | wx.ICON_ERROR
        )
        return

    if sound_for_test is None:
        wx.MessageBox(
            "Não foi possível encontrar um som para testar os autofalantes.",
            "Erro",
            wx.OK | wx.ICON_ERROR
        )
        return

    wx.MessageBox(
        "O teste de autofalantes será executado. Você ouvirá o som primeiro na esquerda, "
        "depois no centro e por último na direita. Pressione 'OK' para começar.",
        "Teste de Autofalantes",
        wx.OK | wx.ICON_INFORMATION
    )
    
    # Toca os sons sequencialmente
    tocar_som_direcional("teste_autofalante_base", "esquerda", sound_obj=sound_for_test)
    time.sleep(1.5)
    
    tocar_som_direcional("teste_autofalante_base", "centro", sound_obj=sound_for_test)
    time.sleep(1.5)
    
    tocar_som_direcional("teste_autofalante_base", "direita", sound_obj=sound_for_test)
    time.sleep(1.5)
    
    wx.MessageBox(
        "Teste de autofalantes concluído. Repita se necessário.",
        "Teste de Autofalantes",
        wx.OK | wx.ICON_INFORMATION
    )
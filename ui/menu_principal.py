# -*- coding: utf-8 -*-
"""Classe do Menu Principal usando wxPython."""

import wx
from audio.manager import tocar_som
from ui.submenu_sons import SubmenuSons
from ui.teste_autofalantes import exibir_teste_autofalantes
import config


class MenuPrincipal(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="Corrida Cega - Menu Principal", size=(400, 500))
        
        self.nivel_dificuldade_escolhido = 0
        self._criar_interface()
        self._configurar_eventos()
        self.Center()
    
    def _criar_interface(self):
        panel = wx.Panel(self)
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Título
        title = wx.StaticText(panel, label="Corrida Cega")
        title_font = wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(title_font)
        sizer.Add(title, 0, wx.ALL | wx.CENTER, 20)
        
        # Lista de opções
        self.opcoes = [
            "Modo Fácil", "Modo Médio", "Modo Difícil", "Modo Impossível",
            "Exibir Instruções", "Exibir Sons do Jogo", "Exibir Créditos",
            "Testar Autofalantes", "Sair do Jogo"
        ]
        
        self.list_box = wx.ListBox(panel, choices=self.opcoes, style=wx.LB_SINGLE)
        self.list_box.SetSelection(0)
        sizer.Add(self.list_box, 1, wx.ALL | wx.EXPAND, 10)
        
        panel.SetSizer(sizer)
    
    def _configurar_eventos(self):
        self.Bind(wx.EVT_CLOSE, self.on_close)
        self.Bind(wx.EVT_CHAR_HOOK, self.on_char_hook)
    
    def on_char_hook(self, event):
        key_code = event.GetKeyCode()
        old_selection = self.list_box.GetSelection()

        if key_code == wx.WXK_RETURN:
            self.on_confirmar(event)
        elif key_code == wx.WXK_ESCAPE:
            self.on_close(event)
        elif key_code in [wx.WXK_LEFT, wx.WXK_RIGHT]:
            return
        elif key_code == wx.WXK_UP:
            new_selection = max(0, old_selection - 1)
            self.list_box.SetSelection(new_selection)
            if old_selection != new_selection:
                tocar_som("menu_principal")
        elif key_code == wx.WXK_DOWN:
            new_selection = min(len(self.opcoes) - 1, old_selection + 1)
            self.list_box.SetSelection(new_selection)
            if old_selection != new_selection:
                tocar_som("menu_principal")
        elif key_code == wx.WXK_HOME:
            self.list_box.SetSelection(0)
            if old_selection != 0:
                tocar_som("menu_principal")
        elif key_code == wx.WXK_END:
            end_index = len(self.opcoes) - 1
            self.list_box.SetSelection(end_index)
            if old_selection != end_index:
                tocar_som("menu_principal")
        else:
            event.Skip()
    
    def on_confirmar(self, event):
        selection = self.list_box.GetSelection()
        
        if 0 <= selection <= 3:
            self.nivel_dificuldade_escolhido = selection + 1
            self.EndModal(wx.ID_OK)
        elif selection == 4:
            self._exibir_instrucoes()
        elif selection == 5:
            submenu_sons = SubmenuSons(self)
            submenu_sons.ShowModal()
            submenu_sons.Destroy()
        elif selection == 6:
            self._exibir_creditos()
        elif selection == 7:
            exibir_teste_autofalantes()
        elif selection == 8:
            config.jogo_encerrar = True
            self.EndModal(wx.ID_CANCEL)
    
    def _exibir_instrucoes(self):
        instrucoes = (
            "Você está passando por um local cheio de obstáculos...\n\n"
            "Controles:\n"
            "• Seta DIREITA: desvia dos obstáculos da esquerda\n"
            "• Seta ESQUERDA: desvia dos da direita\n"
            "• Seta CIMA: desvia dos do centro\n"
            "• Seta BAIXO: desvia dos de cima\n"
            "• CTRL: quebra as caixas bônus\n"
            "• V: informa vidas atuais\n"
            "• HOME: pausa/retoma música\n"
            "• ESCAPE: sai do jogo"
        )
        wx.MessageBox(instrucoes, "Instruções", wx.OK | wx.ICON_INFORMATION)
    
    def _exibir_creditos(self):
        creditos = (
            "Jogo desenvolvido por Rony da Silva, com pequenas alterações realizadas por Paulo Santesso. \n"
            "Agradecimentos especiais a:\n"
            "Deus pela capacitação; \n"
            " Comunidade Pygame;\n"
            " Numpy;\n"
            " Você!"
        )
        wx.MessageBox(creditos, "Créditos", wx.OK | wx.ICON_INFORMATION)
    
    def on_close(self, event):
        config.jogo_encerrar = True
        self.EndModal(wx.ID_CANCEL)
# -*- coding: utf-8 -*-
"""Submenu para exibição e teste dos sons do jogo."""

import wx
from audio.manager import tocar_som


class SubmenuSons(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="Sons do Jogo", size=(400, 300))
        
        self.parent = parent
        panel = wx.Panel(self)
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        self.opcoes_sons = {
            "Caixa com Vida Extra": "caixa",
            "Pegou vida extra": "vida",
            "Colidiu com obstáculo": "colisao",
            "Obstáculo acima": "cima",
            "Obstáculo no centro": "centro",
            "Esquivou com sucesso": "desviou",
            "Voltar ao menu principal": "voltar"
        }
        
        self.list_box = wx.ListBox(panel, choices=list(self.opcoes_sons.keys()), style=wx.LB_SINGLE)
        sizer.Add(self.list_box, 1, wx.ALL | wx.EXPAND, 10)
        
        panel.SetSizer(sizer)
        
        self.list_box.Bind(wx.EVT_LISTBOX, self.on_selecionar_som)
        self.list_box.Bind(wx.EVT_LISTBOX_DCLICK, self.on_selecionar_som)
        self.list_box.Bind(wx.EVT_CHAR_HOOK, self.on_char_hook)
        self.Bind(wx.EVT_CLOSE, self.on_fechar)
        
        self.CenterOnParent()
        self.list_box.SetSelection(0)
    
    def on_selecionar_som(self, event):
        selection = self.list_box.GetSelection()
        if selection != wx.NOT_FOUND:
            nome_display = self.list_box.GetString(selection)
            if nome_display == "Voltar ao menu principal":
                self.EndModal(wx.ID_CANCEL)
            else:
                nome_som = self.opcoes_sons[nome_display]
                tocar_som(nome_som)

    def on_char_hook(self, event):
        key_code = event.GetKeyCode()
        old_selection = self.list_box.GetSelection()

        if key_code == wx.WXK_RETURN:
            self.on_selecionar_som(event)
        elif key_code == wx.WXK_ESCAPE:
            self.EndModal(wx.ID_CANCEL)
        elif key_code in [wx.WXK_LEFT, wx.WXK_RIGHT]:
            return
        elif key_code == wx.WXK_UP:
            new_selection = max(0, old_selection - 1)
            self.list_box.SetSelection(new_selection)
            if old_selection != new_selection:
                tocar_som("menu_principal")
        elif key_code == wx.WXK_DOWN:
            new_selection = min(len(self.opcoes_sons) - 1, old_selection + 1)
            self.list_box.SetSelection(new_selection)
            if old_selection != new_selection:
                tocar_som("menu_principal")
        elif key_code == wx.WXK_HOME:
            self.list_box.SetSelection(0)
            if old_selection != 0:
                tocar_som("menu_principal")
        elif key_code == wx.WXK_END:
            end_index = len(self.opcoes_sons) - 1
            self.list_box.SetSelection(end_index)
            if old_selection != end_index:
                tocar_som("menu_principal")
        else:
            event.Skip()
            
    def on_fechar(self, event):
        self.EndModal(wx.ID_CANCEL)
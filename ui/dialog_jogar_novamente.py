# -*- coding: utf-8 -*-
"""Dialog para perguntar se o jogador deseja jogar novamente."""

import wx
from audio.manager import tocar_som


class DialogJogarNovamente(wx.Dialog):
    def __init__(self, parent, resultado):
        super().__init__(parent, title="Fim de Jogo", size=(400, 300))
        
        panel = wx.Panel(self)
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        msg_text = wx.StaticText(panel, label=resultado)
        sizer.Add(msg_text, 0, wx.ALL | wx.CENTER, 10)
        
        self.opcoes = ["Sim", "Não"]
        self.list_box = wx.ListBox(panel, choices=self.opcoes, style=wx.LB_SINGLE)
        self.list_box.SetSelection(0)
        sizer.Add(self.list_box, 1, wx.ALL | wx.EXPAND, 10)

        panel.SetSizer(sizer)
        
        self.list_box.Bind(wx.EVT_LISTBOX_DCLICK, self.on_confirmar)
        self.list_box.Bind(wx.EVT_CHAR_HOOK, self.on_char_hook)
        self.Bind(wx.EVT_CLOSE, self.on_fechar)
        
        self.CenterOnParent()
    
    def on_char_hook(self, event):
        key_code = event.GetKeyCode()
        old_selection = self.list_box.GetSelection()

        if key_code == wx.WXK_RETURN:
            self.on_confirmar(event)
        elif key_code == wx.WXK_ESCAPE:
            self.EndModal(wx.ID_NO)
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
        if selection == 0:  # Sim
            self.EndModal(wx.ID_YES)
        else:  # Não
            self.EndModal(wx.ID_NO)
            
    def on_fechar(self, event):
        self.EndModal(wx.ID_NO)
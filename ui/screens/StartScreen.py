"""Tela inicial do app."""

import pygame

from ..styles import ButtonAppearances as Appearances
from ..styles import Layout, Theme
from ..ui_elements import Button, Logo
from .ScreenState import ScreenState


class StartScreen(ScreenState):
    def __init__(self, manager):
        """Monta a logo e o botão "Começar".

        Args:
            manager: ScreenManager dono da tela.
        """
        super().__init__(manager, Theme.GRADIENT_START)

        self.elements = {
            "logo": Logo(
                "ui/ui_elements/logo.png",
                center_x=Layout.START_TITLE_X,
                top_y=60,
                max_width=340,
            ),
            "btn_start": Button(
                Layout.START_BUTTON,
                Appearances.START,
                lambda: self.manager.change_state("edit"),
            ),
        }

    def draw(self, surface: pygame.Surface):
        logo = self.elements.get("logo")
        if logo is not None:
            logo.set_center_x(surface.get_width() // 2)

        btn_start = self.elements.get("btn_start")
        if btn_start is not None and hasattr(btn_start, "rect"):
            bottom_margin = 100
            btn_start.rect.bottom = surface.get_height() - bottom_margin

        super().draw(surface)
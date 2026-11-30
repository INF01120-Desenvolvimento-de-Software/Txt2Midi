"""Tela inicial do app."""

import pygame

from ..styles import ButtonAppearances as Appearances
from ..styles import Layout, Theme
from ..ui_elements import Button, Text
from .ScreenState import ScreenState


class StartScreen(ScreenState):
    def __init__(self, manager):
        """Monta o título e o botão "Começar".

        Args:
            manager: ScreenManager dono da tela.
        """
        super().__init__(manager, Theme.GRADIENT_START)

        self.elements = {
            "btn_start": Button(
                Layout.START_BUTTON,
                Appearances.START,
                lambda: self.manager.change_state("edit"),
            ),
            "title": Text(
                Layout.START_TITLE_X,
                Layout.START_TITLE_Y,
                "Txt2Midi",
                Theme.FONT_SIZE_TITLE,
            ),
        }

    def draw(self, surface: pygame.Surface):
        super().draw(surface)

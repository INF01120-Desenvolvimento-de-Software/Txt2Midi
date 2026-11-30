"""Gerenciador das telas do app."""

import pygame

from .AppState import AppState
from .screens import StartScreen, EditScreen, PlayScreen


class ScreenManager:
    """Controla qual tela está ativa.

    Attributes:
        state: Estado compartilhado entre as telas.
        states: Telas disponíveis, indexadas por nome.
        current_state: Tela ativa no momento (None antes do primeiro change_state).
    """

    def __init__(self, state: AppState):
        """Cria as três telas.

        Args:
            state: Estado compartilhado entre as telas.
        """
        self.state = state
        self.states = {
            "start": StartScreen(self),
            "edit": EditScreen(self),
            "play": PlayScreen(self),
        }
        self.current_state = None

    def change_state(self, state_name: str):
        """Troca a tela ativa, chamando exit() na antiga e enter() na nova.

        Args:
            state_name: Nome da tela ("start", "edit" ou "play"). Nomes
                desconhecidos são ignorados.
        """
        if state_name not in self.states:
            return

        if self.current_state is not None:
            self.current_state.exit()

        self.current_state = self.states[state_name]

        self.current_state.enter()

    def handle_event(self, event: pygame.event.Event):
        if self.current_state is not None:
            self.current_state.handle_event(event)

    def draw(self, surface: pygame.Surface):
        if self.current_state is not None:
            self.current_state.draw(surface)

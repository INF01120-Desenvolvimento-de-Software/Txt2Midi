"""Classe mãe das telas do app."""

from abc import ABC

from ..styles import Theme
from ..ui_elements import GradientBackground


class ScreenState(ABC):
    """Base das telas: guarda os elementos e repassa eventos e desenho a eles.

    Attributes:
        elements: Elementos da tela, por nome (a ordem define a ordem de desenho).
        manager: ScreenManager dono da tela.
        background: Fundo com degradê da tela.
    """

    def __init__(self, manager, gradient_color=Theme.BACKGROUND_BASE):
        """Inicializa a tela.

        Args:
            manager: ScreenManager dono da tela.
            gradient_color: Cor do topo do degradê de fundo.
        """
        self.elements = {}
        self.manager = manager
        self.background = GradientBackground(gradient_color)

    def enter(self):
        """Chamado ao entrar na tela: torna todos os elementos visíveis."""
        for item in self.elements.values():
            item.visible = True

    def exit(self):
        """Chamado ao sair da tela: esconde todos os elementos."""
        for item in self.elements.values():
            item.visible = False

    def handle_event(self, event):
        """Repassa o evento aos elementos, do mais ao topo para o mais ao fundo.

        Se um elemento devolver True, o evento foi consumido e para por ali.

        Args:
            event: Evento do pygame.
        """
        for item in reversed(list(self.elements.values())):
            if hasattr(item, "handle_event") and item.handle_event(event):
                break

    def draw(self, surface):
        """Desenha o fundo e depois os elementos, na ordem do dicionário.

        Args:
            surface: Superfície pygame onde desenhar.
        """
        self.background.draw(surface)
        for item in self.elements.values():
            if hasattr(item, "draw"):
                item.draw(surface)

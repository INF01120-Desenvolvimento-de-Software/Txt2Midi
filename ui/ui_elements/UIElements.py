from abc import ABC, abstractmethod
import pygame

from ..styles import Theme


class UIElements(ABC):
    """Base abstrata dos elementos desenháveis, com posição, fonte e visibilidade.

    Attributes:
        visible: Se False, o elemento não desenha nem reage a eventos.
        x: Posição horizontal.
        y: Posição vertical.
        font: Fonte usada pelo elemento.
    """

    def __init__(self, x, y, size):
        """Inicializa o elemento (começa invisível).

        Args:
            x: Posição horizontal.
            y: Posição vertical.
            size: Tamanho da fonte.
        """
        self.visible = False
        self.x = x
        self.y = y
        self.font = pygame.font.SysFont(Theme.FONT_NAME, size)

    @abstractmethod
    def draw(self, surface):
        pass

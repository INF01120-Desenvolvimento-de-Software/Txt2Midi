import pygame

from ..styles import Theme


class GradientBackground:
    """Fundo com degradê vertical, guardado em cache enquanto o tamanho não muda."""

    def __init__(
        self,
        top_color,
        bottom_color=Theme.BACKGROUND_BASE,
        fade_ratio=Theme.GRADIENT_HEIGHT_RATIO,
    ):
        """Configura o degradê.

        Args:
            top_color: Cor RGB no topo.
            bottom_color: Cor RGB do restante da tela.
            fade_ratio: Fração da altura em que ocorre a transição.
        """
        self.top_color = top_color
        self.bottom_color = bottom_color
        self.fade_ratio = fade_ratio
        self._cached_surface = None

    def draw(self, surface):
        """Desenha o fundo, recriando o cache se o tamanho da superfície mudou.

        Args:
            surface: Superfície pygame onde desenhar.
        """
        size = surface.get_size()
        if self._cached_surface is None or self._cached_surface.get_size() != size:
            self._cached_surface = self._build(size)
        surface.blit(self._cached_surface, (0, 0))

    def _build(self, size):
        """Constrói a superfície do degradê.

        Args:
            size: Tupla (largura, altura).

        Returns:
            Superfície pronta, com o degradê no topo e a cor base abaixo.
        """
        width, height = size
        gradient = pygame.Surface(size)
        gradient.fill(self.bottom_color)

        fade_height = int(height * self.fade_ratio)
        for y in range(fade_height):
            progress = y / fade_height
            color = tuple(
                int(top + (bottom - top) * progress)
                for top, bottom in zip(self.top_color, self.bottom_color)
            )
            pygame.draw.line(gradient, color, (0, y), (width, y))

        return gradient

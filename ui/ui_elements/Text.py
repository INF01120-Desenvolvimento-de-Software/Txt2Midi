from ..styles import Theme
from .UIElements import UIElements


class Text(UIElements):
    """Texto de uma linha, centralizado horizontalmente em x."""

    def __init__(self, x, y, text, size, color=Theme.TEXT_PRIMARY):
        """Cria o texto.

        Args:
            x: Centro horizontal do texto.
            y: Topo do texto.
            text: Conteúdo exibido.
            size: Tamanho da fonte.
            color: Cor RGB do texto.
        """
        super().__init__(x, y, size)
        self.text = text
        self.color = color

    def draw(self, surface):
        if not self.visible:
            return

        text_surf = self.font.render(self.text, True, self.color)
        text_rect = text_surf.get_rect(midtop=(self.x, self.y))
        surface.blit(text_surf, text_rect)

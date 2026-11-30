from collections.abc import Callable
import pygame

from ..styles import Theme
from ..styles.UiConfigs import Bounds, ButtonAppearance
from .UIElements import UIElements


class Button(UIElements):
    """Botão em formato de pílula, com destaque ao passar o mouse."""

    def __init__(
        self,
        bounds: Bounds,
        appearance: ButtonAppearance,
        action_triggered: Callable[[], None],
    ):
        """Cria o botão.

        Args:
            bounds: Posição (x, y) e dimensões (width, height) do botão.
            appearance: Texto, tamanho da fonte e estilo visual do botão.
            action_triggered: Função chamada, sem argumentos, ao clicar.
        """
        super().__init__(bounds.x, bounds.y, appearance.size)
        self.rect = bounds.to_rect()
        self.text = appearance.text
        self.action_triggered = action_triggered
        self.style = appearance.style

    def handle_event(self, event):
        """Dispara a ação se houve clique esquerdo dentro do botão.

        Args:
            event: Evento do pygame.
        """
        if not self.visible:
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == pygame.BUTTON_LEFT:
            if self.rect.collidepoint(event.pos):
                self.action_triggered()

    def draw(self, surface):
        """Desenha o botão, usando a cor de hover se o mouse estiver sobre ele.

        Args:
            surface: Superfície pygame onde desenhar.
        """
        if not self.visible:
            return

        mouse_pos = pygame.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse_pos)
        color = self.style.background_hover if hovered else self.style.background

        radius = int(self.rect.height * Theme.PILL_RADIUS_RATIO)
        pygame.draw.rect(surface, color, self.rect, border_radius=radius)

        text_surf = self.font.render(self.text, True, self.style.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

from collections.abc import Callable
import pygame

from ..styles import Theme
from ..styles.UiConfigs import Bounds
from .UIElements import UIElements


class Dropdown(UIElements):
    """Caixa de seleção: mostra a opção atual e abre uma lista ao clicar."""

    def __init__(
        self,
        bounds: Bounds,
        size: int,
        options: list[str],
        selected_index: int,
        on_select: Callable[[int], None],
    ):
        """Cria a caixa de seleção.

        Args:
            bounds: Posição (x, y) e dimensões (width, height) da caixa.
            size: Tamanho da fonte.
            options: Textos das opções.
            selected_index: Índice da opção inicial.
            on_select: Função chamada com o índice escolhido.
        """
        super().__init__(bounds.x, bounds.y, size)
        self.rect = bounds.to_rect()
        self.options = options
        self.selected_index = selected_index
        self.on_select = on_select
        self.open = False

    def set_selected(self, index: int):
        """Atualiza o índice selecionado e fecha a lista, se estiver aberta.

        Args:
            index: Novo índice da opção selecionada.
        """
        self.selected_index = index
        self.open = False

    def _option_rect(self, index):
        return pygame.Rect(
            self.rect.x,
            self.rect.bottom + index * self.rect.height,
            self.rect.width,
            self.rect.height,
        )

    def handle_event(self, event):
        """Abre/fecha a lista e seleciona opções.

        Args:
            event: Evento do pygame.

        Returns:
            True se o clique foi consumido (não deve chegar aos elementos
            que estão por baixo da lista).
        """
        if not self.visible:
            self.open = False
            return False

        is_left_click = (
            event.type == pygame.MOUSEBUTTONDOWN and event.button == pygame.BUTTON_LEFT
        )
        if not is_left_click:
            return False

        if self.rect.collidepoint(event.pos):
            self.open = not self.open
            return True

        if self.open:
            self.open = False
            for index in range(len(self.options)):
                if self._option_rect(index).collidepoint(event.pos):
                    self.selected_index = index
                    self.on_select(index)
                    return True
        return False

    def draw(self, surface):
        """Desenha a caixa e, se aberta, a lista de opções por cima de tudo.

        Args:
            surface: Superfície pygame onde desenhar.
        """
        if not self.visible:
            return

        radius = Theme.TEXTBOX_BORDER_RADIUS
        hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        fill = Theme.SURFACE_ELEVATED_HOVER if hovered else Theme.SURFACE_ELEVATED
        border = Theme.WHITE if self.open else Theme.SURFACE_ELEVATED_HOVER

        pygame.draw.rect(surface, fill, self.rect, border_radius=radius)
        pygame.draw.rect(
            surface, border, self.rect, Theme.TEXTBOX_BORDER_WIDTH, border_radius=radius
        )

        label = self.font.render(
            self.options[self.selected_index], True, Theme.TEXT_PRIMARY
        )
        surface.blit(
            label, label.get_rect(midleft=(self.rect.x + 10, self.rect.centery))
        )
        self._draw_arrow(surface)

        if self.open:
            self._draw_options(surface)

    def _draw_arrow(self, surface):
        """Desenha a setinha (para baixo fechado, para cima aberto)."""
        direction = -1 if self.open else 1
        cx, cy = self.rect.right - 16, self.rect.centery
        pygame.draw.polygon(
            surface,
            Theme.TEXT_PRIMARY,
            [
                (cx - 5, cy - 3 * direction),
                (cx + 5, cy - 3 * direction),
                (cx, cy + 3 * direction),
            ],
        )

    def _draw_options(self, surface):
        """Desenha a lista de opções logo abaixo da caixa."""
        mouse_pos = pygame.mouse.get_pos()
        for index, option in enumerate(self.options):
            rect = self._option_rect(index)
            hovered = rect.collidepoint(mouse_pos)
            fill = Theme.SURFACE_ELEVATED_HOVER if hovered else Theme.SURFACE_ELEVATED
            pygame.draw.rect(surface, fill, rect)

            selected = index == self.selected_index
            color = Theme.GREEN if selected else Theme.TEXT_PRIMARY
            text_surf = self.font.render(option, True, color)
            surface.blit(
                text_surf, text_surf.get_rect(midleft=(rect.x + 10, rect.centery))
            )
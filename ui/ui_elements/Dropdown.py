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
        max_visible: int | None = None,
    ):
        """Cria a caixa de seleção.

        Args:
            bounds: Posição (x, y) e dimensões (width, height) da caixa.
            size: Tamanho da fonte.
            options: Textos das opções.
            selected_index: Índice da opção inicial.
            on_select: Função chamada com o índice escolhido.
            max_visible: Quantidade máxima de itens visíveis ao abrir a lista.
        """
        super().__init__(bounds.x, bounds.y, size)
        self.rect = bounds.to_rect()
        self.options = options
        self.selected_index = selected_index
        self.on_select = on_select
        self.max_visible = max_visible
        self.scroll_offset = 0
        self.open = False
        self._ensure_selected_visible()

    def set_selected(self, index: int):
        """Atualiza o índice selecionado e fecha a lista, se estiver aberta.

        Args:
            index: Novo índice da opção selecionada.
        """
        self.selected_index = index
        self.open = False
        self._ensure_selected_visible()

    def _visible_count(self) -> int:
        if self.max_visible is None:
            return len(self.options)
        return min(len(self.options), self.max_visible)

    def _max_scroll_offset(self) -> int:
        return max(0, len(self.options) - self._visible_count())

    def _scroll(self, delta: int):
        """Desloca a lista visível para cima (delta < 0) ou para baixo (delta > 0)."""
        self.scroll_offset = max(
            0, min(self._max_scroll_offset(), self.scroll_offset + delta)
        )

    def _ensure_selected_visible(self):
        """Ajusta o scroll para que a opção selecionada fique visível."""
        visible_count = self._visible_count()
        if visible_count <= 0:
            self.scroll_offset = 0
            return

        if self.selected_index < self.scroll_offset:
            self.scroll_offset = self.selected_index
        elif self.selected_index >= self.scroll_offset + visible_count:
            self.scroll_offset = self.selected_index - visible_count + 1

        self.scroll_offset = max(
            0, min(self._max_scroll_offset(), self.scroll_offset)
        )

    def _option_rect(self, slot_index: int) -> pygame.Rect:
        return pygame.Rect(
            self.rect.x,
            self.rect.bottom + slot_index * self.rect.height,
            self.rect.width,
            self.rect.height,
        )

    def _list_rect(self) -> pygame.Rect:
        return pygame.Rect(
            self.rect.x,
            self.rect.bottom,
            self.rect.width,
            self._visible_count() * self.rect.height,
        )

    def handle_event(self, event):
        """Abre/fecha a lista, rola com o scroll do mouse e seleciona opções.

        Args:
            event: Evento do pygame.

        Returns:
            True se o evento foi consumido (não deve chegar aos elementos
            que estão por baixo da lista).
        """
        if not self.visible:
            self.open = False
            return False

        if self.open and event.type == pygame.MOUSEWHEEL:
            mouse_pos = pygame.mouse.get_pos()
            if self.rect.collidepoint(mouse_pos) or self._list_rect().collidepoint(
                mouse_pos
            ):
                self._scroll(-event.y)
                return True

        if event.type != pygame.MOUSEBUTTONDOWN:
            return False

        if self.open and event.button in (4, 5):
            if self.rect.collidepoint(event.pos) or self._list_rect().collidepoint(
                event.pos
            ):
                self._scroll(-1 if event.button == 4 else 1)
                return True

        if event.button != pygame.BUTTON_LEFT:
            return False

        if self.rect.collidepoint(event.pos):
            self.open = not self.open
            if self.open:
                self._ensure_selected_visible()
            return True

        if self.open:
            self.open = False
            for slot in range(self._visible_count()):
                if self._option_rect(slot).collidepoint(event.pos):
                    option_index = self.scroll_offset + slot
                    self.selected_index = option_index
                    self.on_select(option_index)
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
        """Desenha a fatia visível da lista de opções logo abaixo da caixa."""
        mouse_pos = pygame.mouse.get_pos()
        visible_count = self._visible_count()

        for slot in range(visible_count):
            option_index = self.scroll_offset + slot
            option = self.options[option_index]
            rect = self._option_rect(slot)
            hovered = rect.collidepoint(mouse_pos)
            fill = Theme.SURFACE_ELEVATED_HOVER if hovered else Theme.SURFACE_ELEVATED
            pygame.draw.rect(surface, fill, rect)

            selected = option_index == self.selected_index
            color = Theme.GREEN if selected else Theme.TEXT_PRIMARY
            text_surf = self.font.render(option, True, color)
            surface.blit(
                text_surf, text_surf.get_rect(midleft=(rect.x + 10, rect.centery))
            )

        if len(self.options) > visible_count:
            self._draw_scrollbar(surface, visible_count)

    def _draw_scrollbar(self, surface, visible_count: int):
        """Desenha o indicador de rolagem na lateral direita da lista."""
        list_rect = self._list_rect()
        total = len(self.options)
        max_offset = self._max_scroll_offset()

        thumb_height = max(16, int(list_rect.height * (visible_count / total)))
        scroll_ratio = self.scroll_offset / max_offset if max_offset > 0 else 0
        thumb_y = list_rect.y + int((list_rect.height - thumb_height) * scroll_ratio)

        thumb_rect = pygame.Rect(
            list_rect.right - 7,
            thumb_y + 2,
            4,
            max(4, thumb_height - 4),
        )
        pygame.draw.rect(surface, Theme.TEXT_PRIMARY, thumb_rect, border_radius=2)
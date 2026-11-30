import pygame

from ..styles import Theme
from ..TextEditor import TextEditor
from ..styles.UiConfigs import Bounds, MarginConfig
from .UIElements import UIElements


class TextBoxUI(UIElements):
    """Caixa de texto multilinha com margem numerada por voz e cursor piscante."""

    def __init__(self, bounds: Bounds, size: int, margin: MarginConfig):
        """Cria a caixa de texto e o editor interno.

        Args:
            bounds: Posição (x, y) e dimensões (width, height) da caixa.
            size: Tamanho da fonte do texto.
            margin: Largura, ciclo de numeração e título da margem esquerda.
        """
        super().__init__(bounds.x, bounds.y, size)
        self.rect = bounds.to_rect()
        self.margin_rect = pygame.Rect(
            bounds.x - margin.width,
            bounds.y,
            margin.width - Theme.MARGIN_GAP,
            bounds.height,
        )
        self.index_cycle = margin.index_cycle
        self.index_title = margin.index_title
        self.index_font = pygame.font.SysFont(
            Theme.FONT_NAME, Theme.FONT_SIZE_BUTTON_SMALL
        )
        self.active = False

        max_lines = (
            bounds.height - Theme.GAPS_PER_AXIS * Theme.TEXTBOX_GAP
        ) // self.font.get_height()
        self.editor = TextEditor(
            measure_width=lambda line: self.font.size(line)[0],
            max_width=bounds.width - Theme.GAPS_PER_AXIS * Theme.TEXTBOX_GAP,
            max_lines=max_lines,
        )

        self._key_actions = {
            pygame.K_LEFT: lambda e: self.editor.move(-1),
            pygame.K_RIGHT: lambda e: self.editor.move(1),
            pygame.K_BACKSPACE: lambda e: self.editor.backspace(),
            pygame.K_RETURN: lambda e: self.editor.newline(),
            pygame.K_KP_ENTER: lambda e: self.editor.newline(),
        }

    @property
    def text(self):
        return self.editor.text

    def set_text(
        self, imported_text
    ):  # was_cut booleana indicando que o texto foi cortado
        """Substitui o texto da caixa (ex.: ao importar um arquivo).

        Args:
            imported_text: Novo conteúdo.

        Returns:
            True se o texto foi cortado por não caber na caixa.
        """
        return self.editor.set_text(imported_text)

    def handle_event(self, event):
        """Ativa a caixa ao clicar e trata o teclado enquanto ativa.

        Args:
            event: Evento do pygame.
        """
        if not self.visible:
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
        elif event.type == pygame.KEYDOWN and self.active:
            action = self._key_actions.get(
                event.key, lambda e: self.editor.insert(e.unicode)
            )
            action(event)

    def draw(self, surface):
        """Desenha fundo, margem, texto e (se ativa) o cursor.

        Args:
            surface: Superfície pygame onde desenhar.
        """
        if not self.visible:
            return

        self._draw_background(surface)
        self._draw_margin(surface)
        self._draw_text(surface)

        if self.active:
            self._draw_cursor(surface)

    def _draw_background(self, surface):
        """Desenha o fundo da caixa, com borda branca quando ativa."""
        radius = Theme.TEXTBOX_BORDER_RADIUS
        pygame.draw.rect(
            surface, Theme.SURFACE_ELEVATED, self.rect, border_radius=radius
        )

        border_color = Theme.WHITE if self.active else Theme.SURFACE_ELEVATED_HOVER
        pygame.draw.rect(
            surface,
            border_color,
            self.rect,
            Theme.TEXTBOX_BORDER_WIDTH,
            border_radius=radius,
        )

    def _draw_margin(self, surface):
        """Desenha a margem com o título e o número da voz de cada linha lógica."""
        radius = Theme.TEXTBOX_BORDER_RADIUS
        pygame.draw.rect(
            surface, Theme.SURFACE_ELEVATED, self.margin_rect, border_radius=radius
        )
        pygame.draw.rect(
            surface,
            Theme.SURFACE_ELEVATED_HOVER,
            self.margin_rect,
            Theme.TEXTBOX_BORDER_WIDTH,
            border_radius=radius,
        )

        title_surf = self.index_font.render(self.index_title, True, Theme.TEXT_PRIMARY)
        title_rect = title_surf.get_rect(
            midbottom=(self.margin_rect.centerx, self.margin_rect.top - Theme.MARGIN_GAP)
        )
        surface.blit(title_surf, title_rect)

        line_height = self.font.get_height()
        for line_number, row in enumerate(self.editor.line_start_rows()):
            top = self.rect.y + Theme.TEXTBOX_GAP + row * line_height
            if top + line_height > self.rect.bottom - Theme.TEXTBOX_GAP:
                break

            index_surf = self.index_font.render(
                str(line_number % self.index_cycle), True, Theme.TEXT_SECONDARY
            )
            index_rect = index_surf.get_rect(
                center=(self.margin_rect.centerx, top + line_height // 2)
            )
            surface.blit(index_surf, index_rect)

    def _draw_text(self, surface):
        """Desenha cada linha visual do texto que cabe dentro da caixa."""
        line_height = self.font.get_height()
        text = self.editor.text

        for row, (start, end) in enumerate(self.editor.rows):
            top = self.rect.y + Theme.TEXTBOX_GAP + row * line_height
            if top + line_height > self.rect.bottom - Theme.TEXTBOX_GAP:
                break

            text_surf = self.font.render(text[start:end], True, Theme.TEXT_PRIMARY)
            surface.blit(text_surf, (self.rect.x + Theme.TEXTBOX_GAP, top))

    def _draw_cursor(self, surface):
        """Desenha o cursor piscante na posição atual, se estiver visível na caixa."""
        line_height = self.font.get_height()
        row, text_before_cursor = self.editor.cursor_location()

        cursor_x = self.rect.x + Theme.TEXTBOX_GAP + self.font.size(text_before_cursor)[0]
        cursor_y = self.rect.y + Theme.TEXTBOX_GAP + row * line_height

        if cursor_y + line_height <= self.rect.bottom - Theme.TEXTBOX_GAP:
            blink_phase = pygame.time.get_ticks() % Theme.CURSOR_BLINK_PERIOD_MS
            if blink_phase < Theme.CURSOR_VISIBLE_MS:
                pygame.draw.line(
                    surface,
                    Theme.TEXT_PRIMARY,
                    (cursor_x, cursor_y),
                    (cursor_x, cursor_y + line_height),
                    Theme.CURSOR_WIDTH,
                )

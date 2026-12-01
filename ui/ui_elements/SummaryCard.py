import pygame

from ..styles import Theme
from ..styles.UiConfigs import Bounds
from .UIElements import UIElements

CARD_PADDING = 20
SECTION_GAP = 10
ROW_GAP = 28


class SummaryCard(UIElements):
    """Card informativo com título, subtítulo de métricas e lista de linhas."""

    def __init__(self, bounds: Bounds, title: str, title_size: int, body_size: int):
        super().__init__(bounds.x, bounds.y, title_size)
        self.rect = bounds.to_rect()
        self.title = title
        self.body_font = pygame.font.SysFont(Theme.FONT_NAME, body_size)
        self.subtitle = ""
        self.subtitle_color = Theme.TEXT_SECONDARY
        self.rows: list[str] = []

    def set_content(
        self,
        subtitle: str,
        rows: list[str],
        subtitle_color=Theme.TEXT_SECONDARY,
    ):
        self.subtitle = subtitle
        self.rows = rows
        self.subtitle_color = subtitle_color

    def draw(self, surface):
        if not self.visible:
            return

        radius = Theme.TEXTBOX_BORDER_RADIUS
        pygame.draw.rect(
            surface, Theme.SURFACE_ELEVATED, self.rect, border_radius=radius
        )
        pygame.draw.rect(
            surface,
            Theme.SURFACE_ELEVATED_HOVER,
            self.rect,
            Theme.TEXTBOX_BORDER_WIDTH,
            border_radius=radius,
        )

        x = self.rect.x + CARD_PADDING
        y = self.rect.y + CARD_PADDING

        title_surf = self.font.render(self.title, True, Theme.TEXT_PRIMARY)
        surface.blit(title_surf, (x, y))
        y += title_surf.get_height() + SECTION_GAP // 2

        if self.subtitle:
            sub_surf = self.body_font.render(self.subtitle, True, self.subtitle_color)
            surface.blit(sub_surf, (x, y))
            y += sub_surf.get_height() + SECTION_GAP

        pygame.draw.line(
            surface,
            Theme.SURFACE_ELEVATED_HOVER,
            (x, y),
            (self.rect.right - CARD_PADDING, y),
            Theme.TEXTBOX_BORDER_WIDTH,
        )
        y += SECTION_GAP + 4

        for row in self.rows:
            row_surf = self.body_font.render(row, True, Theme.TEXT_PRIMARY)
            surface.blit(row_surf, (x, y))
            y += ROW_GAP

from collections.abc import Callable
import pygame

from ..styles import Theme
from ..styles.UiConfigs import LabelConfig, SliderGeometry, ValueRange
from .UIElements import UIElements


class Slider(UIElements):
    """Controle deslizante horizontal para escolher um valor inteiro."""

    def __init__(
        self,
        geometry: SliderGeometry,
        label: LabelConfig,
        value_range: ValueRange,
        on_change: Callable[[int], None],
        format_value: Callable[[int], str] = str,
    ):
        """Cria o slider.

        Args:
            geometry: Posição (x, y) do rótulo e largura da barra.
            label: Texto do rótulo e tamanho da fonte.
            value_range: Valores mínimo, máximo e inicial (também usado no reset).
            on_change: Função chamada com o novo valor quando ele muda.
            format_value: Função que formata o valor exibido no rótulo.
        """
        super().__init__(geometry.x, geometry.y, label.size)
        self.text = label.text
        self.minimum = value_range.minimum
        self.maximum = value_range.maximum
        self.value = value_range.value
        self.default = value_range.value
        self.on_change = on_change
        self.format_value = format_value
        self.dragging = False

        self.track_rect = pygame.Rect(
            geometry.x,
            geometry.y + Theme.SLIDER_TEXT_SPACE,
            geometry.width,
            Theme.SLIDER_TRACK_HEIGHT,
        )
        margin = Theme.SLIDER_KNOB_RADIUS * 2
        self.hit_rect = self.track_rect.inflate(margin, margin)

    def set_value(self, new_value):
        """Define o valor (arredondado e limitado) e avisa se ele mudou.

        Args:
            new_value: Valor desejado, que será ajustado a [minimum, maximum].
        """
        new_value = max(self.minimum, min(self.maximum, round(new_value)))
        if new_value != self.value:
            self.value = new_value
            self.on_change(new_value)

    def reset(self):
        self.set_value(self.default)

    def handle_event(self, event):
        """Trata clique e arrasto do mouse sobre o slider.

        Args:
            event: Evento do pygame.
        """
        if not self.visible:
            self.dragging = False
            return

        is_left = getattr(event, "button", None) == pygame.BUTTON_LEFT

        if event.type == pygame.MOUSEBUTTONDOWN and is_left:
            self.dragging = self.hit_rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP and is_left:
            self.dragging = False

        if self.dragging and event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEMOTION):
            ratio = (event.pos[0] - self.track_rect.left) / self.track_rect.width
            self.set_value(self.minimum + ratio * (self.maximum - self.minimum))

    def draw(self, surface):
        """Desenha barra, bolinha, rótulo com o valor e os limites.

        Args:
            surface: Superfície pygame onde desenhar.
        """
        if not self.visible:
            return

        radius = Theme.SLIDER_TRACK_HEIGHT // 2
        center_y = self.track_rect.centery
        ratio = (self.value - self.minimum) / (self.maximum - self.minimum)
        knob_x = int(self.track_rect.left + ratio * self.track_rect.width)

        # barra de fundo e parte preenchida
        pygame.draw.rect(
            surface, Theme.SURFACE_ELEVATED_HOVER, self.track_rect, border_radius=radius
        )
        filled = pygame.Rect(
            self.track_rect.left,
            self.track_rect.top,
            knob_x - self.track_rect.left,
            self.track_rect.height,
        )
        pygame.draw.rect(surface, Theme.GREEN, filled, border_radius=radius)

        # bolinha
        knob_color = Theme.GREEN_HOVER if self.dragging else Theme.WHITE
        pygame.draw.circle(
            surface, knob_color, (knob_x, center_y), Theme.SLIDER_KNOB_RADIUS
        )

        # rótulo com o valor atual
        text_surf = self.font.render(
            f"{self.text}: {self.format_value(self.value)}", True, Theme.TEXT_PRIMARY
        )
        surface.blit(text_surf, (self.x, self.y))

        # limites nas extremidades
        below_y = center_y + Theme.SLIDER_KNOB_RADIUS + 4
        min_surf = self.font.render(str(self.minimum), True, Theme.TEXT_SECONDARY)
        max_surf = self.font.render(str(self.maximum), True, Theme.TEXT_SECONDARY)
        surface.blit(min_surf, (self.track_rect.left, below_y))
        surface.blit(
            max_surf, max_surf.get_rect(topright=(self.track_rect.right, below_y))
        )

    def sync(self, value, default):
        """Atualiza valor e padrão sem chamar on_change.

        Args:
            value: Novo valor (limitado a [minimum, maximum]).
            default: Novo valor usado pelo reset.
        """
        self.value = max(self.minimum, min(self.maximum, value))
        self.default = default

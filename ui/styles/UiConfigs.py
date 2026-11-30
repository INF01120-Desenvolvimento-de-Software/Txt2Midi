"""Objetos de configuração usados para montar os elementos da interface."""

from collections.abc import Callable
from dataclasses import dataclass

import pygame

from . import Theme


@dataclass(frozen=True)
class Bounds:
    """Geometria retangular (posição e dimensões) de um componente."""

    x: int
    y: int
    width: int
    height: int

    def to_rect(self) -> pygame.Rect:
        """Converte as dimensões em um pygame.Rect."""
        return pygame.Rect(self.x, self.y, self.width, self.height)


@dataclass(frozen=True)
class SliderGeometry:
    """Posição e largura da barra de um controle deslizante."""

    x: int
    y: int
    width: int


@dataclass(frozen=True)
class SliderColumnLayout:
    """Coluna vertical de sliders, cada um com um botão "Reset" à direita."""

    x: int
    y: int
    width: int
    gap: int
    reset_width: int
    reset_height: int
    reset_y_offset: int

    def geometry(self, index: int) -> SliderGeometry:
        """Geometria do slider de número `index` (0 em diante)."""
        return SliderGeometry(self.x, self.y + index * self.gap, self.width)

    def reset_bounds(self, index: int) -> Bounds:
        """Posição do botão "Reset" do slider `index`, alinhado à direita."""
        slider = self.geometry(index)
        return Bounds(
            slider.x + slider.width - self.reset_width,
            slider.y + self.reset_y_offset,
            self.reset_width,
            self.reset_height,
        )


@dataclass(frozen=True)
class LabelConfig:
    """Texto e tamanho de fonte de um rótulo."""

    text: str
    size: int


@dataclass(frozen=True)
class ButtonAppearance:
    """Configuração visual de um botão (texto, tamanho da fonte e estilo)."""

    text: str
    size: int
    style: Theme.ButtonStyle = Theme.PRIMARY_BUTTON


@dataclass(frozen=True)
class ValueRange:
    """Faixa numérica e valor inicial de um controle."""

    minimum: int
    maximum: int
    value: int


@dataclass(frozen=True)
class MarginConfig:
    """Configuração da margem numerada de uma caixa de texto."""

    width: int
    index_cycle: int
    index_title: str


@dataclass(frozen=True)
class SettingControl:
    """Descrição de um slider de configuração exibido na tela de edição."""

    label: LabelConfig
    value_range: ValueRange
    on_change: Callable[[int], None]

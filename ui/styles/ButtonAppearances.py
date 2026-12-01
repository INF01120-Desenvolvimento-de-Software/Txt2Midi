"""Aparência (texto, tamanho da fonte e estilo) de cada botão do app."""

from . import Theme
from .UiConfigs import ButtonAppearance

# Navegação
START = ButtonAppearance("Começar", Theme.FONT_SIZE_BUTTON, Theme.PRIMARY_BUTTON)
HOME = ButtonAppearance("Inicio", Theme.FONT_SIZE_BUTTON, Theme.SECONDARY_BUTTON)
EDIT = ButtonAppearance("Editar", Theme.FONT_SIZE_BUTTON, Theme.SECONDARY_BUTTON)
GENERATE = ButtonAppearance("Gerar", Theme.FONT_SIZE_BUTTON, Theme.PRIMARY_BUTTON)

# Tela de edição
SAVE_TXT = ButtonAppearance(
    "Salvar TXT", Theme.FONT_SIZE_BUTTON_SMALL, Theme.SECONDARY_BUTTON
)
IMPORT_TXT = ButtonAppearance(
    "Importar TXT", Theme.FONT_SIZE_BUTTON_SMALL, Theme.SECONDARY_BUTTON
)
SLIDER_RESET = ButtonAppearance(
    "Reset", Theme.FONT_SIZE_BUTTON_SMALL, Theme.SECONDARY_BUTTON
)

# Tela de reprodução
PLAYER_RESET = ButtonAppearance("Reset", Theme.FONT_SIZE_PLAYER, Theme.SECONDARY_BUTTON)
PLAYER_PLAY = ButtonAppearance("Play", Theme.FONT_SIZE_PLAYER, Theme.PRIMARY_BUTTON)
PLAYER_PAUSE = ButtonAppearance("Pause", Theme.FONT_SIZE_PLAYER, Theme.SECONDARY_BUTTON)
EXPORT_MIDI = ButtonAppearance(
    "Salvar Midi", Theme.FONT_SIZE_PLAYER, Theme.SECONDARY_BUTTON
)

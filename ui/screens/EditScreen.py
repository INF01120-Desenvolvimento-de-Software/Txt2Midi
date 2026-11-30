"""Tela de edição do texto."""

import pygame

from storage.OSInterface import OSInterface
from ..styles import ButtonAppearances as Appearances
from ..styles import Layout, Theme
from ..styles.UiConfigs import LabelConfig, MarginConfig, SettingControl, ValueRange
from ..ui_elements import Button, Slider, Text, TextBoxUI
from .ScreenState import ScreenState


class EditScreen(ScreenState):
    """Tela de edição do texto, com importação/salvamento de TXT e sliders."""

    def __init__(self, manager):
        """Monta a caixa de texto, os botões, o status e os sliders.

        Args:
            manager: ScreenManager dono da tela.
        """
        super().__init__(manager, Theme.GRADIENT_EDIT)

        self.elements = {
            "txt_input": TextBoxUI(
                Layout.TEXTBOX,
                Theme.FONT_SIZE_TEXTBOX,
                MarginConfig(
                    Layout.TEXTBOX_MARGIN_WIDTH,
                    self.manager.state.midi_settings.voice_count,
                    "Voz",
                ),
            ),
            "btn_home": Button(
                Layout.FOOTER_LEFT_BUTTON,
                Appearances.HOME,
                lambda: self.manager.change_state("start"),
            ),
            "btn_generate": Button(
                Layout.FOOTER_RIGHT_BUTTON,
                Appearances.GENERATE,
                lambda: self.go_to_play_screen(),
            ),
            "btn_save_txt": Button(
                Layout.SAVE_TXT_BUTTON,
                Appearances.SAVE_TXT,
                lambda: self.save_txt_action(),
            ),
            "btn_import_txt": Button(
                Layout.IMPORT_TXT_BUTTON,
                Appearances.IMPORT_TXT,
                lambda: self.import_txt_action(),
            ),
            "status_text": Text(
                Layout.EDIT_STATUS_TEXT_X,
                Layout.EDIT_STATUS_TEXT_Y,
                "",
                Theme.FONT_SIZE_BUTTON,
                color=Theme.RED,
            ),
        }

        self._add_setting_sliders()

    def enter(self):
        super().enter()

    def exit(self):
        """Esconde os elementos e limpa a mensagem de status."""
        super().exit()
        self.elements["status_text"].text = ""

    def draw(self, surface: pygame.Surface):
        super().draw(surface)

    def save_txt_action(self):
        """Abre o diálogo para salvar o texto atual em um arquivo TXT."""
        OSInterface.save_txt_content(self.elements["txt_input"].text)

    def import_txt_action(self):
        """Importa um TXT para a caixa de texto e avisa se ele foi cortado."""
        content = OSInterface.get_txt_content()
        if content is None:
            return

        was_cut = self.elements["txt_input"].set_text(content)
        if was_cut:
            self.elements["status_text"].text = "Texto Cortado"
        else:
            self.elements["status_text"].text = ""

    def go_to_play_screen(self):
        """Salva o texto no estado compartilhado e muda para a tela de reprodução."""
        self.manager.state.shared_text = self.elements["txt_input"].text
        self.manager.change_state("play")

    def _setting_controls(self) -> list[SettingControl]:
        """Descreve os sliders de configuração desta tela, na ordem de exibição."""
        settings = self.manager.state.midi_settings
        return [
            SettingControl(
                label=LabelConfig("BPM", Theme.FONT_SIZE_BUTTON_SMALL),
                value_range=ValueRange(
                    settings.min_bpm, settings.max_bpm, settings.initial_bpm
                ),
                on_change=self.manager.state.set_initial_bpm,
            ),
        ]

    def _add_setting_sliders(self):
        """Cria um slider e um botão "Reset" para cada controle de configuração."""
        for index, control in enumerate(self._setting_controls()):
            slider = Slider(
                Layout.SLIDER_COLUMN.geometry(index),
                control.label,
                control.value_range,
                control.on_change,
            )
            self.elements[f"slider_{index}"] = slider

            self.elements[f"btn_reset_{index}"] = Button(
                Layout.SLIDER_COLUMN.reset_bounds(index),
                Appearances.SLIDER_RESET,
                slider.reset,
            )

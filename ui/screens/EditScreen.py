"""Tela de edição do texto."""

from functools import partial
import pygame

from midi_engine.MidiConstants import (
    INSTRUMENT_NAMES,
    MAX_INSTRUMENTOS,
    MAX_MIDI_NOTE,
    MAX_VOICE_OCTAVE,
    MIN_VOICE_OCTAVE,
)
from storage.OSInterface import OSInterface
from ..styles import ButtonAppearances as Appearances
from ..styles import Layout, Theme
from ..styles.UiConfigs import LabelConfig, MarginConfig, SettingControl, ValueRange
from ..ui_elements import Button, Dropdown, Slider, Text, TextBoxUI
from .ScreenState import ScreenState

VOICE_FIELDS = (
    ("volume", "Volume", 1, MAX_MIDI_NOTE, str),
    ("octave", "Oitava", MIN_VOICE_OCTAVE, MAX_VOICE_OCTAVE, str),
)


class EditScreen(ScreenState):
    """Tela de edição do texto, com importação/salvamento de TXT e controles de voz."""

    def __init__(self, manager):
        """Monta a caixa de texto, os botões, o status e os controles.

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

        self.selected_voice = 0
        self._add_voice_controls()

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

    def _add_voice_controls(self):
        """Cria os títulos, os sliders e os dropdowns da voz selecionada.

        Os dropdowns são adicionados por último para serem desenhados por cima
        dos demais elementos quando alguma lista estiver aberta.
        """
        voices = self.manager.state.midi_settings.voices
        self.elements["voice_title"] = Text(
            Layout.VOICE_SECTION_CENTER_X,
            Layout.VOICE_TITLE_Y,
            "Configuração inicial da voz",
            Theme.FONT_SIZE_BUTTON_SMALL,
        )

        self.elements["instrument_title"] = Text(
            Layout.VOICE_SECTION_CENTER_X,
            Layout.INSTRUMENT_TITLE_Y,
            "Seleção inical de instrumento",
            Theme.FONT_SIZE_BUTTON_SMALL,
        )

        for index, (field, label, minimum, maximum, format_value) in enumerate(
            VOICE_FIELDS
        ):
            slider = Slider(
                Layout.VOICE_SLIDER_COLUMN.geometry(index),
                LabelConfig(label, Theme.FONT_SIZE_BUTTON_SMALL),
                ValueRange(
                    minimum, maximum, getattr(voices[self.selected_voice], field)
                ),
                on_change=partial(self._on_voice_field_change, field),
                format_value=format_value,
            )
            self.elements[f"slider_voice_{field}"] = slider
            self.elements[f"btn_reset_voice_{field}"] = Button(
                Layout.VOICE_SLIDER_COLUMN.reset_bounds(index),
                Appearances.SLIDER_RESET,
                slider.reset,
            )

        instrument_options = [
            INSTRUMENT_NAMES[i] for i in range(MAX_INSTRUMENTOS)
        ]
        self.elements["instrument_dropdown"] = Dropdown(
            Layout.INSTRUMENT_DROPDOWN_BOUNDS,
            Theme.FONT_SIZE_BUTTON_SMALL,
            instrument_options,
            voices[self.selected_voice].instrument,
            on_select=partial(self._on_voice_field_change, "instrument"),
        )

        self.elements["voice_dropdown"] = Dropdown(
            Layout.VOICE_DROPDOWN_BOUNDS,
            Theme.FONT_SIZE_BUTTON_SMALL,
            [f"Voz {i}" for i in range(len(voices))],
            self.selected_voice,
            on_select=self.select_voice,
        )

        instrument_options = [
            INSTRUMENT_NAMES[i] for i in range(MAX_INSTRUMENTOS)
        ]
        self.elements["instrument_dropdown"] = Dropdown(
            Layout.INSTRUMENT_DROPDOWN_BOUNDS,
            Theme.FONT_SIZE_BUTTON_SMALL,
            instrument_options,
            voices[self.selected_voice].instrument,
            on_select=partial(self._on_voice_field_change, "instrument"),
            max_visible=Layout.INSTRUMENT_DROPDOWN_MAX_VISIBLE,
        )
        
        self._sync_voice_controls()

    def select_voice(self, voice_index):
        """Troca a voz editada e atualiza os controles com os valores dela.

        Args:
            voice_index: Índice da voz escolhida no dropdown.
        """
        self.selected_voice = voice_index
        self._sync_voice_controls()

    def _on_voice_field_change(self, field, value):
        """Grava no estado compartilhado o novo valor de um campo da voz selecionada."""
        self.manager.state.set_voice_field(self.selected_voice, field, value)

    def _sync_voice_controls(self):
        """Sincroniza os sliders e o dropdown de instrumento com a voz selecionada."""
        voice = self.manager.state.midi_settings.voices[self.selected_voice]
        default = self.manager.state.default_settings.voices[self.selected_voice]
        for field, *_ in VOICE_FIELDS:
            self.elements[f"slider_voice_{field}"].sync(
                getattr(voice, field), getattr(default, field)
            )
        self.elements["instrument_dropdown"].set_selected(voice.instrument)
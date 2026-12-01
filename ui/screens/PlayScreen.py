"""Tela de reprodução do MIDI gerado."""

import pygame

from midi_engine.Exceptions import (
    InvalidDelayError,
    MidiError,
    MidiLoadError,
    MidiSaveError,
)
from midi_engine.MidiConstants import DEFAULT_OUTPUT_FILENAME, INSTRUMENT_NAMES
from midi_engine.MidiPlayer import MidiPlayer
from midi_engine.MidiWriter import MidiWriter
from storage.OSInterface import OSInterface
from ..styles import ButtonAppearances as Appearances
from ..styles import Layout, Theme
from ..ui_elements import Button, SummaryCard, Text
from .ScreenState import ScreenState

MIDI_ERROR_MESSAGES = {
    MidiSaveError: "Erro ao salvar!",
    MidiLoadError: "Erro ao carregar!",
    InvalidDelayError: "Atraso inválido!",
}
GENERIC_MIDI_ERROR_MESSAGE = "Erro na geração!"


def message_for_midi_error(error: MidiError) -> str:
    """Traduz uma exceção do motor MIDI em mensagem curta para a tela.

    Args:
        error: Exceção capturada.

    Returns:
        Mensagem do tipo de erro correspondente, ou a mensagem genérica.
    """
    for error_type, message in MIDI_ERROR_MESSAGES.items():
        if isinstance(error, error_type):
            return message
    return GENERIC_MIDI_ERROR_MESSAGE


class PlayScreen(ScreenState):
    """Tela de reprodução: gera o MIDI ao entrar e oferece controles de áudio.

    Attributes:
        writer: MidiWriter do último MIDI gerado com sucesso (ou None).
    """

    def __init__(self, manager):
        """Monta os botões de navegação, de player e de exportação.

        Args:
            manager: ScreenManager dono da tela.
        """
        super().__init__(manager, Theme.GRADIENT_PLAY)
        self.writer = None
        self.player = MidiPlayer()
        self.elements = {
            "title": Text(
                Layout.PLAY_TITLE_X,
                Layout.PLAY_TITLE_Y,
                "Reprodução",
                Theme.FONT_SIZE_TITLE,
            ),
            "summary_card": SummaryCard(
                Layout.PLAY_SUMMARY_CARD,
                "Configurações Iniciais do MIDI",
                Theme.FONT_SIZE_PLAYER,
                Theme.FONT_SIZE_BUTTON_SMALL,
            ),
            "btn_home": Button(
                Layout.FOOTER_LEFT_BUTTON,
                Appearances.HOME,
                lambda: self.manager.change_state("start"),
            ),
            "btn_edit": Button(
                Layout.FOOTER_RIGHT_BUTTON,
                Appearances.EDIT,
                lambda: self.manager.change_state("edit"),
            ),
            "btn_reset": Button(
                Layout.PLAYER_RESET_BUTTON,
                Appearances.PLAYER_RESET,
                lambda: self.player.reset_audio(),
            ),
            "btn_play": Button(
                Layout.PLAYER_PLAY_BUTTON,
                Appearances.PLAYER_PLAY,
                lambda: self.player.play_audio(),
            ),
            "btn_pause": Button(
                Layout.PLAYER_PAUSE_BUTTON,
                Appearances.PLAYER_PAUSE,
                lambda: self.player.pause_audio(),
            ),
            "btn_export_midi": Button(
                Layout.EXPORT_MIDI_BUTTON,
                Appearances.EXPORT_MIDI,
                lambda: self.export_midi_action(),
            ),
            "status_text": Text(
                Layout.STATUS_TEXT_X,
                Layout.STATUS_TEXT_Y,
                "",
                Theme.FONT_SIZE_STATUS,
                color=Theme.TEXT_SECONDARY,
            ),
        }

    def _show_status(self, message, color):
        """Exibe uma mensagem na tela.

        Args:
            message: Texto da mensagem.
            color: Cor RGB do texto.
        """
        self.elements["status_text"].text = message
        self.elements["status_text"].color = color

    def generate_midi_action(self):
        """Gera o MIDI a partir do texto compartilhado, salva e carrega no player.

        Mostra o resultado (sucesso, texto vazio ou erro) na mensagem de status.
        """
        self.writer = (
            None  # Garantindo que o MIDI anterior seja apagado antes de gerar o novo
        )
        text_to_convert = self.manager.state.shared_text
        if not text_to_convert.strip():
            self._show_status("Texto vazio!", Theme.RED)
            self._update_summary_card()
            return

        try:
            self.writer = MidiWriter(self.manager.state.midi_settings)
            self.writer.process_text(text_to_convert)
            self.writer.save_midi(DEFAULT_OUTPUT_FILENAME)
            self.player.load_midi(DEFAULT_OUTPUT_FILENAME)
        except MidiError as error:
            self._show_status(message_for_midi_error(error), Theme.RED)
            self._update_summary_card()
            return

        self._show_status("Arquivo Gerado!", Theme.GREEN)
        self._update_summary_card()

    def _update_summary_card(self):
        settings = self.manager.state.midi_settings
        if self.writer and self.writer.midi:
            total_seconds = max(0, int(round(self.writer.midi.length)))
            minutes, seconds = divmod(total_seconds, 60)
            duration_str = f"{minutes:02d}:{seconds:02d}"
            note_count = sum(
                1
                for track in self.writer.midi.tracks
                for msg in track
                if msg.type == "note_on" and msg.velocity > 0
            )
            subtitle_color = Theme.GREEN
        else:
            duration_str = "--:--"
            note_count = 0
            subtitle_color = Theme.TEXT_SECONDARY

        subtitle = (
            f"Duração: {duration_str}   |   BPM: {settings.initial_bpm}"
            f"   |   Notas: {note_count}"
        )
        rows = [
            f"Voz {i}: {INSTRUMENT_NAMES[voice.instrument]}   |   Vol: {voice.volume}   |   Oitava: {voice.octave}"
            for i, voice in enumerate(settings.voices)
        ]
        self.elements["summary_card"].set_content(subtitle, rows, subtitle_color)

    def export_midi_action(self):
        """Exporta o MIDI gerado por um diálogo de salvar e mostra o resultado."""
        if not self.writer or not self.writer.midi:
            self._show_status("Nenhum MIDI gerado!", Theme.RED)
            return

        if OSInterface.save_midi_content(self.writer.midi):
            self._show_status("MIDI exportado!", Theme.GREEN)
        else:
            self._show_status("Exportação cancelada", Theme.TEXT_SECONDARY)

    def enter(self):
        """Mostra os elementos e gera o MIDI automaticamente."""
        super().enter()
        self.generate_midi_action()

    def exit(self):
        """Esconde os elementos, limpa o status e para o áudio."""
        super().exit()
        self.elements["status_text"].text = ""
        self.player.stop_audio()
        self.player.unload_audio()

    def draw(self, surface: pygame.Surface):
        super().draw(surface)

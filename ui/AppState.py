from dataclasses import replace
from midi_engine.MidiSettings import MidiSettings


class AppState:
    """Dados que são compartilhados entre telas diferentes."""

    def __init__(self):
        self.shared_text = ""
        self.midi_settings = MidiSettings()
        self.default_settings = MidiSettings()

    def set_initial_bpm(self, bpm):
        self.midi_settings = replace(self.midi_settings, initial_bpm=bpm)

    def set_voice_field(self, voice_index: int, field: str, value: int):
        """Atualiza um campo de uma voz, criando novas cópias das configurações.

        Args:
            voice_index: Índice da voz.
            field: Campo do VoiceConfig ("instrument", "volume" ou "octave").
            value: Novo valor.
        """
        voices = list(self.midi_settings.voices)
        voices[voice_index] = replace(voices[voice_index], **{field: value})
        self.midi_settings = replace(self.midi_settings, voices=tuple(voices))

from dataclasses import replace
from midi_engine.MidiSettings import MidiSettings


class AppState:
    """Dados que são compartilhados entre telas diferentes."""

    def __init__(self):
        self.shared_text = ""
        self.midi_settings = MidiSettings()

    def set_initial_bpm(self, bpm):
        self.midi_settings = replace(self.midi_settings, initial_bpm=bpm)

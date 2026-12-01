"""Evento musical resolvido para geração MIDI."""

from dataclasses import dataclass
from midi_engine.MidiConstants import MAX_MIDI_NOTE, MIN_BASE_OCTAVE, SEMITONES_PER_OCTAVE


@dataclass(frozen=True)
class NoteEvent:
    """Representa uma pausa ou uma nota MIDI já calculada."""

    midi_note: int | None

    @property
    def is_rest(self):
        return self.midi_note is None

    @classmethod
    def rest(cls):
        return cls(midi_note=None)

    @classmethod
    def from_pitch(cls, base_note: int, base_octave: int, octave_offset: int):
        """Calcula a nota MIDI final limitada ao intervalo válido."""
        raw_note = (base_note + octave_offset + (base_octave - MIN_BASE_OCTAVE) * SEMITONES_PER_OCTAVE)
        clamped_note = max(0, min(MAX_MIDI_NOTE, raw_note))
        return cls(midi_note=clamped_note)
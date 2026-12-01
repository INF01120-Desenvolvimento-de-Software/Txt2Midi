"""Estado mutável de uma voz durante a montagem da trilha MIDI."""

from dataclasses import dataclass
from mido import MidiTrack
from midi_engine.MidiConstants import NOTE_C


@dataclass
class VoiceState:
    """Agrupa o estado de uma voz durante a montagem da trilha."""

    track: MidiTrack
    channel: int
    ticks_per_beat: int
    velocity: int
    instrument: int
    duration: int
    base_octave: int
    octave_offset: int = 0
    last_note: int = NOTE_C
    valid_note: bool = False
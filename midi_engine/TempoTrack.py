"""Construção da trilha de andamento a partir de marcadores no MIDI."""

from mido import MetaMessage, MidiFile, MidiTrack, bpm2tempo
from midi_engine.MidiConstants import TEMPO_UP, TEMPO_MARKERS
from midi_engine.MidiSettings import MidiSettings


class TempoTrack:
    """Gera e insere a trilha inicial de andamento em um MidiFile."""

    def __init__(self, settings: MidiSettings):
        self._settings = settings

    def build_and_attach(self, midi: MidiFile):
        changes = []

        for track in midi.tracks:
            tick = 0
            for msg in track:
                tick += msg.time
                if msg.type == "marker" and msg.text in TEMPO_MARKERS:
                    changes.append((tick, msg.text))

        changes.sort(key=lambda change: change[0])

        current_bpm = self._settings.initial_bpm
        tempo_track = MidiTrack()
        tempo_track.append(
            MetaMessage("set_tempo", tempo=bpm2tempo(current_bpm), time=0)
        )

        previous_tick = 0
        for tick, direction in changes:
            if direction == TEMPO_UP:
                current_bpm = self._settings.faster_bpm(current_bpm)
            else:
                current_bpm = self._settings.slower_bpm(current_bpm)

            tempo_track.append(
                MetaMessage(
                    "set_tempo", tempo=bpm2tempo(current_bpm), time=tick - previous_tick
                )
            )
            previous_tick = tick

        for track in midi.tracks:
            track[:] = [
                msg
                for msg in track
                if not (msg.type == "marker" and msg.text in TEMPO_MARKERS)
            ]

        midi.tracks.insert(0, tempo_track)

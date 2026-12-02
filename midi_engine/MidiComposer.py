"""Regras que transformam o texto do usuário em mensagens MIDI."""

from mido import MidiFile, MidiTrack, Message
from midi_engine.MidiSettings import MidiSettings
from midi_engine.MidiConstants import MAX_OCTAVE_OFFSET, NOTE_C, TEMPO_DOWN, TEMPO_UP
from midi_engine.Mappings import DURATION_MAP, INSTRUMENT_MAP, NOTE_MAP
from midi_engine.TempoTrack import TempoTrack
from midi_engine.Token import Token
from midi_engine.VoiceState import VoiceState
from midi_engine.VoiceRule import (
    DelayRule,
    DigitInstrumentRule,
    RepeatOrRestRule,
    NoteOrRestRule,
    OctaveRule,
    DoubleVolumeRule,
    SymbolInstrumentRule,
    TempoMarkerRule,
    VoiceRule,
)


class MidiComposer:
    """Converte o texto de entrada em trilhas MIDI aplicando as regras de voz"""

    def __init__(self, settings: MidiSettings = None):
        self.settings = settings if settings is not None else MidiSettings()
        self.notes = NOTE_MAP
        self.instruments = INSTRUMENT_MAP
        self.durations = DURATION_MAP

        self._tempo_builder = TempoTrack(self.settings)
        self._rules: list[VoiceRule] = [
            DelayRule(),
            DoubleVolumeRule(),
            OctaveRule(self),
            TempoMarkerRule(),
            DigitInstrumentRule(),
            NoteOrRestRule(self),
            SymbolInstrumentRule(self),
            RepeatOrRestRule(self),
        ]

    def _channel_for_voice(self, voice_number: int):
        return voice_number % self.settings.voice_count

    def _split_voice_lines(self, text: str):
        """Distribui as linhas em ciclo entre as vozes e guarda onde cada linha começa"""
        lines = text.splitlines()
        voice_count = self.settings.voice_count
        voice_lines = [""] * min(len(lines), voice_count)
        line_starts = [set() for _ in voice_lines]

        for line_number, line in enumerate(lines):
            voice_number = line_number % voice_count
            line_starts[voice_number].add(len(voice_lines[voice_number]))
            voice_lines[voice_number] += line

        return voice_lines, line_starts

    def _parse_note_token(self, line: str, index: int):
        """Lê nota, acidente (# ou b) e duração (:x) a partir de index"""
        char = line[index]
        note_key = char
        consumed = 1
        duration_override: int | None = None

        # Só depois de nota maiúscula há acidente musical
        if char.isupper() and index + 1 < len(line) and line[index + 1] in ("#", "b"):
            note_key += line[index + 1]
            consumed = 2

        if index + consumed + 1 < len(line) and line[index + consumed] == ":":
            duration_char = line[index + consumed + 1]
            if duration_char in self.durations:
                duration_override = self.durations[duration_char]
                consumed += 2

        return note_key, duration_override, consumed

    def _tokenize_line(self, line: str, line_start_indices: set[int]):
        tokens: list[Token] = []
        i = 0

        while i < len(line):
            if line[i] == "[" and i in line_start_indices:
                end_bracket = line.find("]", i)
                if end_bracket != -1:
                    delay_text = line[i + 1 : end_bracket]
                    tokens.append(Token(kind="delay", value=delay_text))
                    i = end_bracket + 1
                    continue

            char = line[i]

            if char == " ":
                tokens.append(Token(kind="space", value=char))
                i += 1
            elif char in ("?", "."):
                tokens.append(Token(kind="octave_up", value=char))
                i += 1
            elif char == "V":
                tokens.append(Token(kind="octave_down", value=char))
                i += 1
            elif char == TEMPO_UP:
                tokens.append(Token(kind="tempo_up", value=char))
                i += 1
            elif char == TEMPO_DOWN:
                tokens.append(Token(kind="tempo_down", value=char))
                i += 1
            elif char.isdigit():
                tokens.append(Token(kind="digit", value=char))
                i += 1
            elif char in self.notes:
                note_key, duration_override, consumed = self._parse_note_token(
                    line=line, index=i
                )
                tokens.append(
                    Token(
                        kind="note", value=note_key, duration_override=duration_override
                    )
                )
                i += consumed
            elif char in self.instruments:
                tokens.append(Token(kind="instrument", value=char))
                i += 1
            else:
                tokens.append(Token(kind="other", value=char))
                i += 1

        return tokens

    def _build_voice_track(
        self,
        voice_number: int,
        line: str,
        line_start_indices: set[int],
        ticks_per_beat: int,
    ) -> MidiTrack:
        track = MidiTrack()
        channel = self._channel_for_voice(voice_number)
        initial_instrument = self.settings.instrument_for_voice(voice_number)

        track.append(
            Message(
                "program_change", program=initial_instrument, time=0, channel=channel
            )
        )

        state = VoiceState(
            track=track,
            channel=channel,
            ticks_per_beat=ticks_per_beat,
            velocity=self.settings.volume_for_voice(voice_number),
            instrument=initial_instrument,
            duration=self.settings.default_duration,
            base_octave=self.settings.octave_for_voice(voice_number),
        )

        tokens = self._tokenize_line(line=line, line_start_indices=line_start_indices)
        for token in tokens:
            for rule in self._rules:
                if rule.matches(token):
                    rule.apply(token, state)
                    break

        return track

    def _shift_octave(self, octave_offset: int, delta_semitones: int):
        """Atualiza o deslocamento de oitava em semitons respeitando os limites."""
        updated = octave_offset + delta_semitones
        if delta_semitones > 0 and updated > MAX_OCTAVE_OFFSET:
            return 0
        if delta_semitones < 0 and updated < -MAX_OCTAVE_OFFSET:
            return -MAX_OCTAVE_OFFSET
        return updated

    def _emit_rest(self, track: MidiTrack, duration: int, channel: int):
        track.append(
            Message("note_on", note=NOTE_C, velocity=0, time=duration, channel=channel)
        )

    def _emit_note(
        self, track: MidiTrack, note: int, velocity: int, duration: int, channel: int
    ):
        track.append(
            Message("note_on", note=note, velocity=velocity, time=0, channel=channel)
        )
        track.append(
            Message(
                "note_off", note=note, velocity=velocity, time=duration, channel=channel
            )
        )

    def parse_text(self, text: str):
        """Converte o texto em um MidiFile, tratando cada linha como uma voz."""
        midi = MidiFile()
        voice_lines, line_starts = self._split_voice_lines(text)

        for voice_number, line in enumerate(voice_lines):
            track = self._build_voice_track(
                voice_number=voice_number,
                line=line,
                line_start_indices=line_starts[voice_number],
                ticks_per_beat=midi.ticks_per_beat,
            )
            midi.tracks.append(track)

        self._tempo_builder.build_and_attach(midi)

        return midi

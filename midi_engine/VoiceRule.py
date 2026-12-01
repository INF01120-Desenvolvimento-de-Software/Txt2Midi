"""Regras polimórficas aplicadas aos tokens de uma voz."""

from mido import Message, MetaMessage

from midi_engine.Exceptions import InvalidDelayError
from midi_engine.MidiConstants import (
    DOBRA_VOLUME,
    MAX_INSTRUMENTOS,
    MAX_MIDI_NOTE,
    NOTE_C,
    SEMITONES_PER_OCTAVE,
    TUBULAR_BELLS,
)
from midi_engine.NoteEvent import NoteEvent
from midi_engine.Token import Token
from midi_engine.VoiceState import VoiceState

TEMPO_UP = ">"
TEMPO_DOWN = "<"


class VoiceRule:
    """Classe base para regras polimórficas aplicadas a tokens de uma voz."""

    def matches(self, token: Token):
        raise NotImplementedError

    def apply(self, token: Token, state: VoiceState) -> None:
        raise NotImplementedError


class DelayRule(VoiceRule):
    def __init__(self, rules):
        self._rules = rules

    def matches(self, token: Token):
        return token.kind == "delay"

    def apply(self, token: Token, state: VoiceState):
        try:
            delay_beats = int(token.value)
        except ValueError as error:
            raise InvalidDelayError(token.value) from error

        if delay_beats < 0:
            raise InvalidDelayError(token.value)

        state.track.append(
            Message(
                "note_on",
                note=NOTE_C,
                velocity=0,
                time=delay_beats * state.ticks_per_beat,
                channel=state.channel,
            )
        )


class DoubleVolumeRule(VoiceRule):
    def matches(self, token: Token):
        return token.kind == "space"

    def apply(self, token: Token, state: VoiceState):
        state.velocity = min(MAX_MIDI_NOTE, state.velocity * DOBRA_VOLUME)


class OctaveRule(VoiceRule):
    def __init__(self, rules):
        self._rules = rules

    def matches(self, token: Token):
        return token.kind in ("octave_up", "octave_down")

    def apply(self, token: Token, state: VoiceState):
        delta = (
            SEMITONES_PER_OCTAVE if token.kind == "octave_up" else -SEMITONES_PER_OCTAVE
        )
        state.octave_offset = self._rules._shift_octave(state.octave_offset, delta)
        state.valid_note = False


class TempoMarkerRule(VoiceRule):
    def matches(self, token: Token):
        return token.kind in ("tempo_up", "tempo_down")

    def apply(self, token: Token, state: VoiceState):
        marker = TEMPO_UP if token.kind == "tempo_up" else TEMPO_DOWN
        state.track.append(MetaMessage("marker", text=marker, time=0))
        state.valid_note = False


class DigitInstrumentRule(VoiceRule):
    def matches(self, token: Token):
        return token.kind == "digit"

    def apply(self, token: Token, state: VoiceState):
        digit = int(token.value)
        if digit % 2 == 0:
            state.instrument = (state.instrument + digit) % MAX_INSTRUMENTOS
        else:
            state.instrument = TUBULAR_BELLS

        state.valid_note = False
        state.track.append(
            Message(
                "program_change",
                program=state.instrument,
                time=0,
                channel=state.channel,
            )
        )


class NoteOrRestRule(VoiceRule):
    def __init__(self, rules):
        self._rules = rules

    def matches(self, token: Token):
        return token.kind == "note"

    def apply(self, token: Token, state: VoiceState):
        duration = (
            token.duration_override
            if token.duration_override is not None
            else state.duration
        )

        musical_note = self._rules.notes[token.value]
        if musical_note is None:
            event = NoteEvent.rest()
        else:
            event = NoteEvent.from_pitch(
                base_note=musical_note,
                base_octave=state.base_octave,
                octave_offset=state.octave_offset,
            )

        if event.is_rest:
            state.valid_note = False
            self._rules._emit_rest(state.track, duration, state.channel)
        else:
            state.valid_note = True
            state.last_note = event.midi_note
            self._rules._emit_note(
                state.track, event.midi_note, state.velocity, duration, state.channel
            )


class SymbolInstrumentRule(VoiceRule):
    def __init__(self, rules):
        self._rules = rules

    def matches(self, token: Token):
        return token.kind == "instrument"

    def apply(self, token: Token, state: VoiceState):
        instrument = self._rules.instruments[token.value]
        state.instrument = instrument
        state.valid_note = False
        state.track.append(
            Message("program_change", program=instrument, time=0, channel=state.channel)
        )


class RepeatOrRestRule(VoiceRule):
    def __init__(self, rules):
        self._rules = rules

    def matches(self, token: Token):
        return True

    def apply(self, token: Token, state: VoiceState):
        if state.valid_note:
            self._rules._emit_note(
                state.track,
                state.last_note,
                state.velocity,
                state.duration,
                state.channel,
            )
        else:
            self._rules._emit_rest(state.track, state.duration, state.channel)

"""Exceções do midi_engine."""


class MidiError(Exception):
    """Base de todas as exceções do midi_engine."""


class MidiSaveError(MidiError):
    def __init__(self, path: str):
        self.path = path
        super().__init__(f"Não foi possível salvar o arquivo MIDI '{path}'.")


class MidiLoadError(MidiError):
    def __init__(self, path: str):
        self.path = path
        super().__init__(f"Não foi possível carregar o arquivo MIDI '{path}'.")


class MidiPlaybackError(MidiError):
    def __init__(self, action: str):
        self.action = action
        super().__init__(f"Não foi possível {action} o áudio MIDI.")


class InvalidDelayError(MidiError):
    def __init__(self, value: str):
        self.value = value
        super().__init__(
            f"Atraso inválido: '[{value}]'. Use um número inteiro não negativo."
        )
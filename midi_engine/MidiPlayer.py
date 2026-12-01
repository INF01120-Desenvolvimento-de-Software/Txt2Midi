import pygame

from midi_engine.Exceptions import MidiLoadError


class MidiPlayer:
    """Classe que controla a reprodução do arquivo MIDI.

    Attributes:
        paused: True se a reprodução está pausada.
    """

    def __init__(self):
        self.paused = False
        self.loaded = False

    def load_midi(self, file_path):
        """Carrega um arquivo MIDI para tocar.

        Args:
            file_path: Caminho do arquivo .mid.

        Raises:
            MidiLoadError: Se o pygame não conseguir carregar o arquivo.
        """
        try:
            pygame.mixer.music.load(file_path)
            self.paused = False
            self.loaded = True
        except pygame.error as error:
            raise MidiLoadError(file_path) from error

    def play_audio(self):
        """Inicia a reprodução, ou a retoma se estiver pausada."""
        if self.loaded:
            if self.paused:
                pygame.mixer.music.unpause()
            else:
                pygame.mixer.music.play()
            self.paused = False

    def pause_audio(self):
        """Pausa a reprodução do audio"""
        if self.loaded:
            pygame.mixer.music.pause()
            self.paused = True

    def reset_audio(self):
        """Recomeça a reprodução do audio"""
        if self.loaded:
            pygame.mixer.music.stop()
            pygame.mixer.music.play()
            self.paused = False

    def stop_audio(self):
        """Para a reprodução e descarrega o arquivo."""
        if self.loaded:
            pygame.mixer.music.stop()
            self.paused = False

    def unload_audio(self):
        if self.loaded:
            pygame.mixer.music.unload()
            self.loaded = False

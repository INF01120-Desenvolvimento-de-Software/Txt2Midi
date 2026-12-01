import unittest
from unittest.mock import patch
import pygame
from midi_engine.MidiPlayer import MidiPlayer


class TestMidiPlayer(unittest.TestCase):
    def setUp(self):
        self.player = MidiPlayer()

    @patch("pygame.mixer.music.load")
    def test_load_midi_success(self, mock_load):
        # Teste de carregamento do caminho do arquivo
        self.player.load_midi("teste.mid")
        mock_load.assert_called_once_with("teste.mid")
        self.assertTrue(self.player.loaded)
        self.assertFalse(self.player.paused)

    @patch("pygame.mixer.music.play")
    def test_play_from_start(self, mock_play):
        # Teste de reprodução inicial de áudio
        self.player.loaded = True
        self.player.play_audio()
        mock_play.assert_called_once()
        self.assertFalse(self.player.paused)

    @patch("pygame.mixer.music.unpause")
    @patch("pygame.mixer.music.play")
    def test_play_from_paused_state(self, mock_play, mock_unpause):
        # Teste de retomada de reprodução de áudio pausado
        self.player.loaded = True
        self.player.paused = True
        self.player.play_audio()
        mock_unpause.assert_called_once()
        mock_play.assert_not_called()
        self.assertFalse(self.player.paused)

    @patch("pygame.mixer.music.pause")
    def test_pause_audio(self, mock_pause):
        # Teste de pausa de áudio
        self.player.loaded = True
        self.player.pause_audio()
        mock_pause.assert_called_once()
        self.assertTrue(self.player.paused)

    @patch("pygame.mixer.music.stop")
    @patch("pygame.mixer.music.play")
    def test_reset_audio(self, mock_play, mock_stop):
        # Teste de reinicialização de áudio
        self.player.loaded = True
        self.player.reset_audio()
        mock_stop.assert_called_once()
        mock_play.assert_called_once()
        self.assertFalse(self.player.paused)

    @patch("pygame.mixer.music.stop")
    def test_stop_audio(self, mock_stop):
        self.player.loaded = True
        self.player.paused = True
        self.player.stop_audio()
        mock_stop.assert_called_once()
        self.assertFalse(self.player.paused)

    @patch("pygame.mixer.music.unload")
    def test_unload_audio(self, mock_unload):
        self.player.loaded = True
        self.player.unload_audio()
        mock_unload.assert_called_once()
        self.assertFalse(self.player.loaded)

    @patch("pygame.mixer.music.load")
    def test_load_missing_file_handled(self, mock_load):
        # Teste de caminho não reconhecido
        mock_load.side_effect = FileNotFoundError("Arquivo MIDI não encontrado")
        with self.assertRaises(FileNotFoundError):
            self.player.load_midi("inexistente.mid")

    @patch("pygame.mixer.music.play")
    def test_play_without_loaded_file_handled(self, mock_play):
        # Sem arquivo carregado, não deve chamar o mixer
        self.player.play_audio()
        mock_play.assert_not_called()

    @patch("pygame.mixer.music.pause")
    def test_pause_without_loaded_file_handled(self, mock_pause):
        # Sem arquivo carregado, não deve chamar o mixer
        self.player.pause_audio()
        mock_pause.assert_not_called()

    @patch("pygame.mixer.music.stop")
    def test_reset_without_loaded_file_handled(self, mock_stop):
        # Sem arquivo carregado, não deve chamar o mixer
        self.player.reset_audio()
        mock_stop.assert_not_called()


if __name__ == "__main__":
    unittest.main()

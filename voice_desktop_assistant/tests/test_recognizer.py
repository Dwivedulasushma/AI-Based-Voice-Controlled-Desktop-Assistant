"""
Tests for the SpeechRecognizer module.
Run: python -m pytest tests/ -v
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest
from unittest.mock import MagicMock, patch
import speech_recognition as sr


class TestSpeechRecognizer(unittest.TestCase):

    @patch("speech.recognizer.sr.Recognizer")
    def setUp(self, MockRecognizer):
        from speech.recognizer import SpeechRecognizer
        self.recognizer = SpeechRecognizer()
        self.mock_rec = MockRecognizer.return_value

    def test_transcribe_returns_lowercase(self):
        mock_audio = MagicMock()
        self.recognizer.recognizer.recognize_google = MagicMock(
            return_value="Hello World"
        )
        result = self.recognizer.transcribe(mock_audio)
        self.assertEqual(result, "hello world")

    def test_transcribe_unknown_value_returns_none(self):
        mock_audio = MagicMock()
        self.recognizer.recognizer.recognize_google = MagicMock(
            side_effect=sr.UnknownValueError()
        )
        result = self.recognizer.transcribe(mock_audio)
        self.assertIsNone(result)

    def test_transcribe_request_error_returns_none(self):
        mock_audio = MagicMock()
        self.recognizer.recognizer.recognize_google = MagicMock(
            side_effect=sr.RequestError("API unavailable")
        )
        result = self.recognizer.transcribe(mock_audio)
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()

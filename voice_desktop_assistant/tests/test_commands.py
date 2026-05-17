"""
Tests for the CommandHandler dispatcher.
Run: python -m pytest tests/ -v
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest
from unittest.mock import patch
from nlp.intent_classifier import ClassificationResult


class TestCommandHandler(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        from commands.command_handler import CommandHandler
        cls.handler = CommandHandler()

    def _result(self, tag: str, text: str = "", response: str = "ok") -> ClassificationResult:
        return ClassificationResult(tag=tag, confidence=0.9, response=response, raw_text=text)

    def test_greeting_response(self):
        r = self.handler.handle(self._result("greeting"))
        self.assertIn("Hello", r)

    def test_farewell_sentinel(self):
        r = self.handler.handle(self._result("farewell"))
        self.assertEqual(r, "FAREWELL")

    def test_time_response_contains_time(self):
        r = self.handler.handle(self._result("time"))
        self.assertIn("time", r.lower())

    def test_date_response_contains_date(self):
        r = self.handler.handle(self._result("date"))
        self.assertIn("today", r.lower())

    def test_joke_is_string(self):
        r = self.handler.handle(self._result("joke"))
        self.assertIsInstance(r, str)
        self.assertGreater(len(r), 5)

    @patch("commands.system_commands.psutil.cpu_percent", return_value=42.0)
    @patch("commands.system_commands.psutil.virtual_memory")
    @patch("commands.system_commands.psutil.disk_usage")
    def test_system_info_response(self, mock_disk, mock_ram, mock_cpu):
        mock_ram.return_value.percent = 60.0
        mock_ram.return_value.used = 4 * 1024 ** 3
        mock_ram.return_value.total = 8 * 1024 ** 3
        mock_disk.return_value.percent = 55.0
        mock_disk.return_value.used = 100 * 1024 ** 3
        mock_disk.return_value.total = 200 * 1024 ** 3

        r = self.handler.handle(self._result("system_info"))
        self.assertIn("CPU", r)

    def test_unknown_falls_through(self):
        r = self.handler.handle(self._result("unknown", response="I didn't get that."))
        self.assertEqual(r, "I didn't get that.")


if __name__ == "__main__":
    unittest.main()

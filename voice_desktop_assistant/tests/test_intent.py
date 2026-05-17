"""
Tests for the IntentClassifier module.
Run: python -m pytest tests/ -v
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest


class TestIntentClassifier(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        from nlp.intent_classifier import IntentClassifier
        cls.classifier = IntentClassifier()

    def _tag(self, text: str) -> str:
        return self.classifier.classify(text).tag

    def test_greeting_intent(self):
        self.assertEqual(self._tag("hello there"), "greeting")

    def test_farewell_intent(self):
        self.assertEqual(self._tag("goodbye"), "farewell")

    def test_time_intent(self):
        self.assertEqual(self._tag("what time is it"), "time")

    def test_date_intent(self):
        self.assertEqual(self._tag("what is today's date"), "date")

    def test_open_app_intent(self):
        self.assertEqual(self._tag("open notepad"), "open_app")

    def test_search_web_intent(self):
        self.assertEqual(self._tag("search for python tutorials"), "search_web")

    def test_joke_intent(self):
        self.assertEqual(self._tag("tell me a joke"), "joke")

    def test_system_info_intent(self):
        self.assertEqual(self._tag("show me cpu usage"), "system_info")

    def test_unknown_intent(self):
        result = self.classifier.classify("asdfghjkl qwerty")
        self.assertEqual(result.tag, "unknown")

    def test_confidence_is_float(self):
        result = self.classifier.classify("hello")
        self.assertIsInstance(result.confidence, float)

    def test_result_has_response(self):
        result = self.classifier.classify("what time is it")
        self.assertIsInstance(result.response, str)
        self.assertTrue(len(result.response) > 0)


if __name__ == "__main__":
    unittest.main()

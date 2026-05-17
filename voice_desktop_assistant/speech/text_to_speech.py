"""
Text-to-Speech Module
Converts text responses to spoken audio using pyttsx3 (offline TTS).
"""
import pyttsx3

from config.settings import TTS_RATE, TTS_VOICE_INDEX, TTS_VOLUME
from utils.logger import logger


class TextToSpeech:
    """
    Wrapper around pyttsx3 for offline, cross-platform text-to-speech.
    """

    def __init__(self):
        self.engine = pyttsx3.init()
        self._configure()
        logger.info("TextToSpeech engine initialized.")

    def _configure(self):
        """Apply settings from config."""
        self.engine.setProperty("rate", TTS_RATE)
        self.engine.setProperty("volume", TTS_VOLUME)

        voices = self.engine.getProperty("voices")
        if voices and TTS_VOICE_INDEX < len(voices):
            self.engine.setProperty("voice", voices[TTS_VOICE_INDEX].id)
            logger.debug(f"TTS voice set to: {voices[TTS_VOICE_INDEX].name}")
        else:
            logger.warning("Requested TTS voice index not available; using default.")

    def speak(self, text: str):
        """
        Speak the given text aloud.

        Args:
            text: String to be spoken.
        """
        if not text or not text.strip():
            logger.warning("speak() called with empty text; skipping.")
            return

        logger.info(f"Speaking: '{text}'")
        print(f"\n🔊  {text}\n")
        self.engine.say(text)
        self.engine.runAndWait()

    def change_rate(self, rate: int):
        """Dynamically change speech rate (words per minute)."""
        self.engine.setProperty("rate", rate)
        logger.debug(f"TTS rate changed to {rate} wpm.")

    def change_volume(self, volume: float):
        """Dynamically change volume (0.0 – 1.0)."""
        volume = max(0.0, min(1.0, volume))
        self.engine.setProperty("volume", volume)
        logger.debug(f"TTS volume changed to {volume}.")

    def list_voices(self) -> list[str]:
        """Return list of available voice names."""
        voices = self.engine.getProperty("voices")
        return [v.name for v in voices] if voices else []

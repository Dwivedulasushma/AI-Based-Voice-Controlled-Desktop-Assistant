"""
Speech Recognition Module
Captures microphone audio and converts it to text using Google Speech API.
"""
import speech_recognition as sr

from config.settings import (
    DYNAMIC_ENERGY,
    ENERGY_THRESHOLD,
    SPEECH_RECOGNITION_PHRASE_LIMIT,
    SPEECH_RECOGNITION_TIMEOUT,
)
from utils.logger import logger


class SpeechRecognizer:
    """
    Wrapper around the SpeechRecognition library.
    Provides clean listen() and transcribe() interfaces.
    """

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = ENERGY_THRESHOLD
        self.recognizer.dynamic_energy_threshold = DYNAMIC_ENERGY
        logger.info("SpeechRecognizer initialized.")

    def listen(self) -> sr.AudioData | None:
        """
        Listen to the microphone and return raw AudioData.

        Returns:
            AudioData on success, None on error or timeout.
        """
        with sr.Microphone() as source:
            logger.debug("Adjusting for ambient noise…")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            logger.info("Listening…")
            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=SPEECH_RECOGNITION_TIMEOUT,
                    phrase_time_limit=SPEECH_RECOGNITION_PHRASE_LIMIT,
                )
                return audio
            except sr.WaitTimeoutError:
                logger.warning("No speech detected within timeout window.")
                return None

    def transcribe(self, audio: sr.AudioData) -> str | None:
        """
        Transcribe AudioData to text via Google Web Speech API.

        Args:
            audio: AudioData captured from listen()

        Returns:
            Transcribed text string, or None on failure.
        """
        try:
            text = self.recognizer.recognize_google(audio)
            logger.info(f"Transcribed: '{text}'")
            return text.lower()
        except sr.UnknownValueError:
            logger.warning("Google Speech API could not understand the audio.")
            return None
        except sr.RequestError as e:
            logger.error(f"Google Speech API request failed: {e}")
            return None

    def listen_and_transcribe(self) -> str | None:
        """
        Convenience method: listen then immediately transcribe.

        Returns:
            Transcribed text string or None.
        """
        audio = self.listen()
        if audio is None:
            return None
        return self.transcribe(audio)

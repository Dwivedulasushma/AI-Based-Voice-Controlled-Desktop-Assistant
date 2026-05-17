"""
AI-Based Voice-Controlled Desktop Assistant
============================================
Entry point — runs the main listen → classify → respond loop.

Usage:
    python main.py              # Voice mode (default)
    python main.py --text       # Text mode (type commands, no mic needed)
"""
import argparse
import sys
import os

# Ensure project root is on the path regardless of working directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import ASSISTANT_NAME, WAKE_WORD
from nlp.intent_classifier import IntentClassifier
from commands.command_handler import CommandHandler
from speech.text_to_speech import TextToSpeech
from utils.logger import logger

# Speech recognizer is optional (may not have a microphone in CI)
try:
    from speech.recognizer import SpeechRecognizer
    SPEECH_AVAILABLE = True
except Exception:
    SPEECH_AVAILABLE = False


# ─────────────────────────────────────────────
BANNER = f"""
╔══════════════════════════════════════════╗
║   {ASSISTANT_NAME} — Voice Desktop Assistant       ║
║   Say '{WAKE_WORD.title()}' or just speak your command  ║
║   Say 'goodbye' to exit  |  Ctrl-C stops  ║
╚══════════════════════════════════════════╝
"""
# ─────────────────────────────────────────────


def run_voice_mode(classifier: IntentClassifier,
                   handler: CommandHandler,
                   tts: TextToSpeech):
    """Main voice loop — listens, classifies, responds."""
    if not SPEECH_AVAILABLE:
        print("⚠  SpeechRecognition / PyAudio not available. Use --text mode.")
        return

    recognizer = SpeechRecognizer()
    tts.speak(f"Hello! I'm {ASSISTANT_NAME}. How can I help you?")

    while True:
        try:
            print("\n🎙  Listening…  (Ctrl-C to quit)")
            text = recognizer.listen_and_transcribe()

            if text is None:
                continue

            print(f"You said: {text}")
            result = classifier.classify(text)
            response = handler.handle(result)

            if response == "FAREWELL":
                tts.speak("Goodbye! Have a wonderful day.")
                break

            tts.speak(response)

        except KeyboardInterrupt:
            print("\nInterrupted by user.")
            tts.speak("Shutting down. Goodbye!")
            break


def run_text_mode(classifier: IntentClassifier,
                  handler: CommandHandler,
                  tts: TextToSpeech):
    """Text input loop — useful for testing without a microphone."""
    print(f"\nText mode active. Type your commands (or 'exit' to quit).\n")

    while True:
        try:
            text = input("You: ").strip()
            if not text:
                continue
            if text.lower() in ("exit", "quit"):
                print(f"{ASSISTANT_NAME}: Goodbye!")
                break

            result = classifier.classify(text)
            response = handler.handle(result)

            if response == "FAREWELL":
                print(f"{ASSISTANT_NAME}: Goodbye! Have a wonderful day.")
                break

            print(f"{ASSISTANT_NAME}: {response}")
            # Optionally speak in text mode too (comment out if unwanted)
            # tts.speak(response)

        except KeyboardInterrupt:
            print("\nExiting.")
            break
        except EOFError:
            break


def main():
    parser = argparse.ArgumentParser(
        description=f"{ASSISTANT_NAME} — AI Voice Desktop Assistant"
    )
    parser.add_argument(
        "--text",
        action="store_true",
        help="Run in text-input mode (no microphone required)",
    )
    args = parser.parse_args()

    print(BANNER)
    logger.info(f"Starting {ASSISTANT_NAME} in {'text' if args.text else 'voice'} mode.")

    # Initialise components
    classifier = IntentClassifier()
    handler = CommandHandler()
    tts = TextToSpeech()

    if args.text:
        run_text_mode(classifier, handler, tts)
    else:
        run_voice_mode(classifier, handler, tts)


if __name__ == "__main__":
    main()

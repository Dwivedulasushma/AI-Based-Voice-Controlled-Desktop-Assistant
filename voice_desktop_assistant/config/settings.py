"""
Application Configuration Settings
"""
import os

# --- Assistant Identity ---
ASSISTANT_NAME = "Aria"
WAKE_WORD = "aria"

# --- Speech Recognition ---
SPEECH_RECOGNITION_TIMEOUT = 5          # seconds to wait for speech
SPEECH_RECOGNITION_PHRASE_LIMIT = 10    # max seconds per phrase
ENERGY_THRESHOLD = 300                  # microphone sensitivity
DYNAMIC_ENERGY = True

# --- Text-to-Speech ---
TTS_RATE = 175          # words per minute (default ~200)
TTS_VOLUME = 1.0        # 0.0 to 1.0
TTS_VOICE_INDEX = 0     # 0 = first available voice (usually male), 1 = second (usually female)

# --- NLP ---
CONFIDENCE_THRESHOLD = 0.35   # minimum confidence to match an intent
INTENTS_FILE = os.path.join(os.path.dirname(__file__), "intents.json")

# --- System Commands ---
SCREENSHOT_DIR = os.path.join(os.path.expanduser("~"), "Pictures", "Screenshots")
BROWSER = "default"   # 'default' uses system default browser

# Supported apps — extend as needed
APP_MAP = {
    "notepad":      "notepad.exe",
    "calculator":   "calc.exe",
    "paint":        "mspaint.exe",
    "word":         "winword.exe",
    "excel":        "excel.exe",
    "chrome":       "chrome",
    "firefox":      "firefox",
    "vlc":          "vlc",
    "vs code":      "code",
    "terminal":     "cmd.exe",
    "file explorer":"explorer.exe",
}

# --- Logging ---
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
LOG_FILE = os.path.join(LOG_DIR, "assistant.log")
LOG_LEVEL = "DEBUG"   # DEBUG | INFO | WARNING | ERROR

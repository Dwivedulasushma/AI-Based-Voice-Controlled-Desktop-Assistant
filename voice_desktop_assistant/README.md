# 🎙 Aria — AI-Based Voice-Controlled Desktop Assistant

A fully offline-capable, Python voice assistant for system automation and information queries.
Built with `SpeechRecognition`, `pyttsx3`, and a TF-IDF + keyword hybrid NLP engine.

---

## 📁 Project Structure

```
voice_desktop_assistant/
├── main.py                        # Entry point
├── requirements.txt
├── README.md
│
├── speech/
│   ├── recognizer.py              # Microphone capture + Google STT
│   └── text_to_speech.py         # pyttsx3 TTS engine
│
├── nlp/
│   ├── preprocessor.py            # Tokenise / lemmatise / clean
│   └── intent_classifier.py      # TF-IDF + cosine similarity classifier
│
├── commands/
│   ├── command_handler.py         # Intent → action dispatcher
│   ├── system_commands.py         # OS automation (apps, time, screenshot…)
│   └── query_handler.py          # Web search, Wikipedia, weather
│
├── config/
│   ├── settings.py                # All tunable parameters
│   └── intents.json              # Intent definitions & keywords
│
├── utils/
│   └── logger.py                  # Rotating file + console logger
│
└── tests/
    ├── test_recognizer.py
    ├── test_intent.py
    └── test_commands.py
```

---

## ⚙️ Installation

### 1. Clone / download the project

```bash
git clone <your-repo-url>
cd voice_desktop_assistant
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Windows note:** `pyaudio` may need a wheel:
> ```bash
> pip install pipwin && pipwin install pyaudio
> ```

---

## 🚀 Running the Assistant

### Voice mode (default — requires a microphone)

```bash
python main.py
```

### Text mode (no microphone needed — great for testing)

```bash
python main.py --text
```

---

## 🗣 Supported Commands

| Category        | Example phrases                                      |
|-----------------|------------------------------------------------------|
| Greeting        | "Hello", "Hey Aria", "Good morning"                  |
| Farewell        | "Goodbye", "Exit", "Shut down"                       |
| Open app        | "Open Chrome", "Launch Notepad", "Start VS Code"     |
| Web search      | "Search for Python tutorials", "Google machine learning" |
| Wikipedia       | "Who is Nikola Tesla?", "Tell me about black holes"  |
| Time            | "What time is it?", "Current time"                   |
| Date            | "What's today's date?", "What day is it?"            |
| Weather         | "What's the weather?", "Weather in London"           |
| System info     | "Show CPU usage", "How much RAM am I using?"         |
| Screenshot      | "Take a screenshot", "Capture the screen"            |
| Volume          | "Volume up", "Mute", "Louder"                        |
| Jokes           | "Tell me a joke", "Say something funny"              |

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

---

## ⚙️ Configuration

Edit `config/settings.py` to customise:

| Setting                 | Default   | Description                              |
|-------------------------|-----------|------------------------------------------|
| `ASSISTANT_NAME`        | `"Aria"`  | Assistant's name                         |
| `TTS_RATE`              | `175`     | Speech speed (words per minute)          |
| `TTS_VOICE_INDEX`       | `0`       | 0 = first voice, 1 = second voice        |
| `ENERGY_THRESHOLD`      | `300`     | Mic sensitivity                          |
| `CONFIDENCE_THRESHOLD`  | `0.35`    | Minimum NLP confidence to match intent   |
| `APP_MAP`               | dict      | Add custom app names + executables       |

Edit `config/intents.json` to add new intents — no code changes needed.

---

## 🛠 Adding a New Intent

1. Add an entry to `config/intents.json`:

```json
{
  "tag": "my_intent",
  "keywords": ["trigger word", "another phrase"],
  "responses": ["Response text here."]
}
```

2. Add a handler in `commands/command_handler.py`:

```python
"my_intent": lambda t: self._handle_my_intent(t),
```

3. Implement `_handle_my_intent` (or route to `SystemCommands` / `QueryHandler`).

---

## 📦 Dependencies

| Package           | Purpose                          |
|-------------------|----------------------------------|
| SpeechRecognition | Microphone capture + STT         |
| pyttsx3           | Offline text-to-speech           |
| pyaudio           | Audio I/O layer for SpeechRec    |
| nltk              | Tokenisation + lemmatisation     |
| scikit-learn      | TF-IDF vectoriser + cosine sim   |
| numpy             | Array ops for similarity scores  |
| psutil            | CPU / RAM / disk metrics         |
| requests          | Weather API calls                |
| wikipedia         | Wikipedia summaries              |

---

## 📝 License

MIT — free to use, modify, and distribute.

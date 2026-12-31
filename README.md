# 🤖 Friday AI Assistant

Friday AI Assistant is a Python-based desktop voice assistant that recognizes voice (or text) commands, replies using neural text-to-speech, opens websites, searches Google/YouTube, and launches Windows applications.

## ✨ Features
- 🎤 Voice command recognition (with a `--text` mode if you don't have a mic)
- 🔊 Neural text-to-speech responses via `edge-tts` + `pygame` (with `--mute` support)
- 🔍 One-shot or interactive Google and YouTube search (e.g., *"search google for python"*)
- 🌐 Opens 30+ popular websites (GitHub, YouTube, Gmail, Spotify, ChatGPT, LeetCode, etc.)
- 💻 Launches Windows desktop apps (Notepad, Calculator, Paint, Command Prompt, File Explorer)
- 🕒 Tells the current time and date
- 🛡️ Safe word-boundary matching so words like *"this"* don't accidentally trigger *"hi"*

## 🛠️ Tech Stack
- **Python 3.9+**
- **SpeechRecognition** + **PyAudio** (voice input via Google Speech Recognition)
- **edge-tts** (Microsoft Edge neural TTS)
- **pygame** (audio playback)

## ⚙️ Setup

```bash
git clone https://github.com/anshikabhatt955/FRIDAY-ai-assistance.git
cd FRIDAY-ai-assistance
pip install -r requirements.txt
```

> **Note:** On some systems, installing `PyAudio` may require PortAudio. If you just want to test without a microphone, run in text mode below.

## ▶️ Usage

**Voice mode (default):**
```bash
python main.py
```

**Text mode (no microphone needed):**
```bash
python main.py --text
```

**Text mode + muted output:**
```bash
python main.py --text --mute
```

### Optional Environment Variables
| Variable | Default | Description |
| --- | --- | --- |
| `FRIDAY_USER` | `Anshi` | Name Friday uses to greet you |
| `FRIDAY_VOICE` | `en-IN-NeerjaNeural` | `edge-tts` voice name |

## 🗣️ Example Commands
- *"Hello"* / *"How are you?"* / *"What is your name?"*
- *"What time is it?"* / *"What's the date?"*
- *"Search Google for Python tutorials"*
- *"Search YouTube for lo-fi music"*
- *"Open GitHub"* / *"Open Spotify"* / *"Open Gmail"*
- *"Open Notepad"* / *"Open Calculator"* / *"Open File Explorer"*
- *"Help"*
- *"Exit"* / *"Bye"*

## 📂 Project Structure
- `main.py` — command loop, input handling, and actions
- `voice.py` — neural text-to-speech playback with safe temp-file cleanup
- `requirements.txt` — Python dependencies
- `.gitignore` — ignores cache, virtualenvs, and temporary files

## 🚀 Future Improvements
- AI chatbot (LLM) integration for open-ended questions
- Weather & news updates
- Local file search
- Reminder system

## 👩‍💻 Author
**Anshika Bhatt**

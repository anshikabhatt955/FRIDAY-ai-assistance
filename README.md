# 🤖 Friday AI Assistant

Friday AI Assistant is a Python-based desktop voice assistant that recognizes voice (or text) commands, replies using neural text-to-speech, opens websites, searches Google/YouTube, and launches Windows applications.

## ✨ Features
- 🎤 Voice command recognition (with a `--text` mode if you don't have a mic)
- 🔊 Neural text-to-speech responses via `edge-tts` + `pygame` (with `--mute` support)
- 🔍 One-shot or interactive Google and YouTube search (e.g., *"search google for python"*)
- 🌐 Opens 30+ popular websites (GitHub, YouTube, Gmail, Spotify, ChatGPT, LeetCode, etc.)
- 💻 Launches Windows desktop apps (Notepad, Calculator, Paint, Command Prompt, File Explorer)
- 🕒 Tells the current time and date
- 🧠 Optional **LLM integration** (**Gemini**, **OpenAI / ChatGPT**, or **Groq / Llama**) for open-ended questions
- 🛡️ Safe word-boundary matching so words like *"this"* don't accidentally trigger *"hi"*

## 🛠️ Tech Stack
- **Python 3.9+**
- **SpeechRecognition** + **PyAudio** (voice input via Google Speech Recognition)
- **edge-tts** (Microsoft Edge neural TTS)
- **pygame** (audio playback)
- **google-genai** / **openai** (optional Gemini, OpenAI, or Groq AI responses)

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

### Optional Environment Variables (`.env`)
Copy `.env.example` to `.env` to enable AI replies or customize settings:

```bash
cp .env.example .env
```

| Variable | Default | Description |
| --- | --- | --- |
| `GEMINI_API_KEY` | *(unset)* | API key from Google AI Studio (Gemini) |
| `OPENAI_API_KEY` | *(unset)* | API key from OpenAI (ChatGPT) |
| `GROQ_API_KEY` | *(unset)* | API key from Groq (Llama models) |
| `LLM_PROVIDER` | *(auto-detect)* | Optional: `gemini`, `openai`, or `groq` |
| `FRIDAY_USER` | `Anshi` | Name Friday uses to greet you |
| `FRIDAY_VOICE` | `en-IN-NeerjaNeural` | `edge-tts` voice name |

You only need **one** API key—Friday automatically detects whichever key is set.

> **Security:** `.env` is already in `.gitignore`, so your API key will never be committed to GitHub.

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
- `ai_brain.py` — optional Gemini, OpenAI, and Groq LLM integration
- `.env.example` — template for API key and assistant settings
- `requirements.txt` — Python dependencies
- `.gitignore` — ignores cache, virtualenvs, `.env`, and temporary files

## 🚀 Future Improvements
- Weather & news updates
- Local file search
- Reminder system

## 👩‍💻 Author
**Anshika Bhatt**

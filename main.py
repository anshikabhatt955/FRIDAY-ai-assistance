import argparse
import os
import re
import subprocess
import sys
import urllib.parse
import webbrowser
from datetime import datetime

from ai_brain import ask_ai, is_configured as is_ai_configured
from voice import speak

# ---------------- Configuration ----------------

USER_NAME = os.getenv("FRIDAY_USER", "Anshi")

WEBSITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "chatgpt": "https://chatgpt.com",
    "github": "https://github.com",
    "gmail": "https://mail.google.com",
    "instagram": "https://www.instagram.com",
    "facebook": "https://www.facebook.com",
    "linkedin": "https://www.linkedin.com",
    "whatsapp": "https://web.whatsapp.com",
    "spotify": "https://open.spotify.com",
    "amazon": "https://www.amazon.in",
    "flipkart": "https://www.flipkart.com",
    "netflix": "https://www.netflix.com",
    "reddit": "https://www.reddit.com",
    "wikipedia": "https://www.wikipedia.org",
    "leetcode": "https://leetcode.com",
    "geeksforgeeks": "https://www.geeksforgeeks.org",
    "hackerrank": "https://www.hackerrank.com",
    "codechef": "https://www.codechef.com",
    "codeforces": "https://codeforces.com",
    "coursera": "https://www.coursera.org",
    "udemy": "https://www.udemy.com",
    "kaggle": "https://www.kaggle.com",
    "stackoverflow": "https://stackoverflow.com",
    "discord": "https://discord.com",
    "telegram": "https://web.telegram.org",
    "zoom": "https://zoom.us",
    "canva": "https://www.canva.com",
    "figma": "https://www.figma.com",
    "internshala": "https://internshala.com",
    "naukri": "https://www.naukri.com",
}

WINDOWS_APPS = {
    "notepad": ("Notepad", "notepad.exe"),
    "calculator": ("Calculator", "calc.exe"),
    "paint": ("Paint", "mspaint.exe"),
    "command prompt": ("Command Prompt", "cmd.exe"),
    "file explorer": ("File Explorer", "explorer.exe"),
}


# ---------------- Input Helpers ----------------


def has_phrase(query, phrase):
    """Match a word or phrase on word boundaries to avoid false matches like 'hi' in 'this'."""
    pattern = r"\b" + re.escape(phrase) + r"\b"
    return re.search(pattern, query) is not None


def take_command(recognizer, text_mode=False):
    if text_mode:
        try:
            return input("\nYou: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return "exit"

    import speech_recognition as sr

    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.pause_threshold = 1
            recognizer.adjust_for_ambient_noise(source, duration=0.8)
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=12)
    except sr.WaitTimeoutError:
        print("No speech detected. Listening again...")
        return ""
    except OSError as exc:
        print(f"Microphone error: {exc}")
        return ""

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-IN")
        print(f"You: {query}")
        return query.lower().strip()
    except sr.UnknownValueError:
        print("Sorry, I couldn't understand.")
        return ""
    except sr.RequestError as exc:
        print(f"Speech recognition service error: {exc}")
        return ""


def open_search(query_prefix, query, base_url, label, recognizer, text_mode, voice_enabled):
    """Handle both 'search google' (follow-up) and 'search google for ...' (one-shot)."""
    search_term = ""
    match = re.search(rf"\b{re.escape(query_prefix)}\b(?:\s+(?:for|about))?\s+(.+)", query)
    if match:
        search_term = match.group(1).strip()
    else:
        speak(f"What should I search on {label}?", voice_enabled=voice_enabled)
        search_term = take_command(recognizer, text_mode=text_mode)

    if search_term:
        encoded = urllib.parse.quote_plus(search_term)
        speak(f"Searching {label} for {search_term}.", voice_enabled=voice_enabled)
        webbrowser.open(f"{base_url}{encoded}")


def handle_query(query, recognizer=None, text_mode=False, voice_enabled=True):
    """Process one command. Returns False when the assistant should exit."""
    say = lambda msg: speak(msg, voice_enabled=voice_enabled)

    # Exit
    if any(has_phrase(query, word) for word in ("bye", "goodbye", "exit", "quit")):
        say(f"Goodbye {USER_NAME}. Have a wonderful day.")
        return False

    # Greetings & small talk
    if any(has_phrase(query, word) for word in ("hello", "hi", "hey")):
        say(f"Hello {USER_NAME}.")
    elif "how are you" in query or "how r u" in query:
        say("I am doing great. Thank you for asking.")
    elif "your name" in query:
        say("My name is Friday.")
    elif "who made you" in query:
        say("You created me while learning Python.")
    elif "thank you" in query or has_phrase(query, "thanks"):
        say("You are welcome.")
    elif has_phrase(query, "help") or "what can you do" in query:
        say(
            "You can ask for the time or date, say search google or search youtube, "
            "open popular websites like GitHub and Spotify, launch Windows apps like Notepad, "
            "or say exit to quit."
        )

    # Time & Date
    elif has_phrase(query, "time"):
        current = datetime.now().strftime("%I:%M %p")
        say(f"The time is {current}")
    elif has_phrase(query, "date") or has_phrase(query, "today"):
        today = datetime.now().strftime("%A, %d %B %Y")
        say(f"Today is {today}")

    # Search
    elif "search google" in query:
        open_search(
            "search google",
            query,
            "https://www.google.com/search?q=",
            "Google",
            recognizer,
            text_mode,
            voice_enabled,
        )
    elif "search youtube" in query:
        open_search(
            "search youtube",
            query,
            "https://www.youtube.com/results?search_query=",
            "YouTube",
            recognizer,
            text_mode,
            voice_enabled,
        )

    # Websites
    else:
        for site, url in WEBSITES.items():
            if has_phrase(query, site):
                say(f"Opening {site}")
                webbrowser.open(url)
                return True

        # Desktop apps (Windows)
        for keyword, (label, executable) in WINDOWS_APPS.items():
            if has_phrase(query, keyword):
                if sys.platform != "win32":
                    say(f"{label} launching is currently supported on Windows only.")
                else:
                    say(f"Opening {label}")
                    subprocess.Popen(executable)
                return True

        ai_reply = ask_ai(query, user_name=USER_NAME)
        if ai_reply:
            say(ai_reply)
        elif is_ai_configured():
            say("I couldn't get an AI reply right now. Please try again.")
        else:
            say("Sorry, I don't know that command yet. Add an AI API key in .env to enable smart answers.")

    return True


# ---------------- Main ----------------


def parse_args():
    parser = argparse.ArgumentParser(description="Friday AI Assistant")
    parser.add_argument(
        "--text",
        action="store_true",
        help="Run in keyboard text mode (no microphone required).",
    )
    parser.add_argument(
        "--mute",
        action="store_true",
        help="Disable spoken audio output (print responses only).",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    voice_enabled = not args.mute
    recognizer = None

    if not args.text:
        try:
            import speech_recognition as sr

            recognizer = sr.Recognizer()
        except ImportError:
            print("SpeechRecognition is not installed. Falling back to --text mode.")
            args.text = True

    speak(f"Hello {USER_NAME}. I am Friday. How can I help you?", voice_enabled=voice_enabled)
    if not is_ai_configured():
        print("[Tip: Set GEMINI_API_KEY, OPENAI_API_KEY, or GROQ_API_KEY in .env for AI answers.]")

    try:
        while True:
            query = take_command(recognizer, text_mode=args.text)
            if not query:
                continue
            if not handle_query(query, recognizer, text_mode=args.text, voice_enabled=voice_enabled):
                break
    except KeyboardInterrupt:
        print()
        speak(f"Goodbye {USER_NAME}.", voice_enabled=voice_enabled)


if __name__ == "__main__":
    main()

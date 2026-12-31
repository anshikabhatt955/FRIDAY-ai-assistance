import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
_chat = None
_client_unavailable = False


def is_configured():
    """Return True if a Gemini API key is available in the environment."""
    return bool(os.getenv("GEMINI_API_KEY"))


def _get_chat(user_name="Anshi"):
    global _chat, _client_unavailable
    if _chat is not None:
        return _chat
    if _client_unavailable or not is_configured():
        return None

    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        system_instruction = (
            f"You are Friday, a friendly, concise desktop voice assistant for {user_name}. "
            "Reply in 1 to 3 short, natural plain-text sentences suitable for speaking aloud. "
            "Do not use markdown formatting, bullet points, or emojis."
        )
        _chat = client.chats.create(
            model=DEFAULT_MODEL,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
            ),
        )
        return _chat
    except ImportError:
        print("[AI mode disabled: install 'google-genai' to enable Gemini replies.]")
        _client_unavailable = True
        return None
    except Exception as exc:
        print(f"[AI initialization error: {exc}]")
        _client_unavailable = True
        return None


def ask_ai(prompt, user_name="Anshi"):
    """Send a question to Gemini and return a short plain-text reply, or None if unavailable."""
    chat = _get_chat(user_name=user_name)
    if chat is None:
        return None

    try:
        response = chat.send_message(prompt)
        text = (response.text or "").strip()
        return text or None
    except Exception as exc:
        print(f"[AI error: {exc}]")
        return None

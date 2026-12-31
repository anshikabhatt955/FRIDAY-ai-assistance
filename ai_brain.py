import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

DEFAULT_MODELS = {
    "gemini": os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    "openai": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    "groq": os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
}

_PROVIDER_KEYS = {
    "gemini": "GEMINI_API_KEY",
    "openai": "OPENAI_API_KEY",
    "groq": "GROQ_API_KEY",
}

_state = {
    "provider": None,
    "client": None,
    "history": [],
    "unavailable": False,
}


def get_provider():
    """Return the active LLM provider name ('gemini', 'openai', or 'groq'), or None."""
    explicit = os.getenv("LLM_PROVIDER", "").strip().lower()
    if explicit in _PROVIDER_KEYS and os.getenv(_PROVIDER_KEYS[explicit]):
        return explicit

    for provider, env_var in _PROVIDER_KEYS.items():
        if os.getenv(env_var):
            return provider

    return None


def is_configured():
    """Return True if any supported LLM API key is available."""
    return get_provider() is not None


def _system_prompt(user_name):
    return (
        f"You are Friday, a friendly, concise desktop voice assistant for {user_name}. "
        "Reply in 1 to 3 short, natural plain-text sentences suitable for speaking aloud. "
        "Do not use markdown formatting, bullet points, or emojis."
    )


def _init_client(provider, user_name):
    if _state["client"] is not None and _state["provider"] == provider:
        return _state["client"]
    if _state["unavailable"] and _state["provider"] == provider:
        return None

    _state["provider"] = provider
    _state["unavailable"] = False

    try:
        if provider == "gemini":
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
            chat = client.chats.create(
                model=DEFAULT_MODELS["gemini"],
                config=types.GenerateContentConfig(
                    system_instruction=_system_prompt(user_name),
                    temperature=0.7,
                ),
            )
            _state["client"] = chat
            return chat

        from openai import OpenAI

        if provider == "groq":
            client = OpenAI(
                api_key=os.environ["GROQ_API_KEY"],
                base_url="https://api.groq.com/openai/v1",
            )
        else:
            client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

        _state["history"] = [{"role": "system", "content": _system_prompt(user_name)}]
        _state["client"] = client
        return client
    except ImportError as exc:
        pkg = "google-genai" if provider == "gemini" else "openai"
        print(f"[AI mode disabled: install '{pkg}' to enable {provider} replies. ({exc})]")
        _state["unavailable"] = True
        return None
    except Exception as exc:
        print(f"[AI initialization error ({provider}): {exc}]")
        _state["unavailable"] = True
        return None


def ask_ai(prompt, user_name="Anshi"):
    """Send a question to the configured LLM and return a short plain-text reply."""
    provider = get_provider()
    if provider is None:
        return None

    client = _init_client(provider, user_name)
    if client is None:
        return None

    try:
        if provider == "gemini":
            response = client.send_message(prompt)
            text = (response.text or "").strip()
            return text or None

        _state["history"].append({"role": "user", "content": prompt})
        response = client.chat.completions.create(
            model=DEFAULT_MODELS[provider],
            messages=_state["history"],
            temperature=0.7,
        )
        text = (response.choices[0].message.content or "").strip()
        if text:
            _state["history"].append({"role": "assistant", "content": text})
            # Keep system prompt + last 10 exchanges to avoid unbounded history
            if len(_state["history"]) > 21:
                _state["history"] = [_state["history"][0]] + _state["history"][-20:]
        return text or None
    except Exception as exc:
        print(f"[AI error ({provider}): {exc}]")
        return None

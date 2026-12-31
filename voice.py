import asyncio
import os
import tempfile

import edge_tts

DEFAULT_VOICE = os.getenv("FRIDAY_VOICE", "en-IN-NeerjaNeural")
_mixer_ready = None


def _init_mixer():
    """Lazily initialize pygame mixer so import never crashes without audio."""
    global _mixer_ready
    if _mixer_ready is not None:
        return _mixer_ready

    try:
        os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
        import pygame

        pygame.mixer.init()
        _mixer_ready = True
    except Exception as exc:
        print(f"[Audio unavailable, using text output only: {exc}]")
        _mixer_ready = False

    return _mixer_ready


async def _speak_async(text, voice=DEFAULT_VOICE):
    import pygame

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp_file:
            tmp_path = tmp_file.name

        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(tmp_path)

        pygame.mixer.music.load(tmp_path)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

        pygame.mixer.music.unload()
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass


def speak(text, voice_enabled=True):
    """Print Friday's reply and optionally speak it aloud."""
    print(f"Friday: {text}")
    if not voice_enabled or not _init_mixer():
        return

    try:
        asyncio.run(_speak_async(text))
    except Exception as exc:
        print(f"[TTS error: {exc}]")

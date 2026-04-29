"""Generate narration audio for the video.

Tries Microsoft Edge neural TTS first (best quality, free). If that path is
blocked on your network, falls back to gTTS (Google's free TTS).

    pip install edge-tts gTTS
    python scripts/tts_narration.py

Outputs:
    assets/audio/narration.mp3   (the audio file)
    assets/audio/narration.srt   (timing — only when edge-tts path succeeds)
"""
from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

OUT_DIR = Path("assets/audio")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Same wording as SCRIPT.md.  If you tweak SCRIPT.md, mirror the change here.
NARRATION = (
    "Watch the boat as it nears the harbor. "
    "A position is just where it is — "
    "a derivative is how fast that position changes. "
    "If you zoom in close enough, every curve looks like a straight line — "
    "and the slope of that line is the derivative. "
    "So calculus, in a single sentence, is the mathematics of "
    "the slope of a moment."
)

OUT_MP3 = OUT_DIR / "narration.mp3"
OUT_SRT = OUT_DIR / "narration.srt"


async def _try_edge_tts() -> bool:
    """Attempt edge-tts. Returns True on success, False on any failure."""
    try:
        import edge_tts
    except ImportError:
        print("[edge-tts] not installed -- pip install edge-tts to enable.")
        return False

    try:
        communicator = edge_tts.Communicate(
            text=NARRATION,
            voice="en-US-JennyMultilingualNeural",
            rate="-7%",
        )
        submaker = edge_tts.SubMaker()

        with open(OUT_MP3, "wb") as f:
            async for chunk in communicator.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    submaker.feed(chunk)

        with open(OUT_SRT, "w", encoding="utf-8") as f:
            f.write(submaker.get_srt())

        print(f"[edge-tts] wrote {OUT_MP3}")
        print(f"[edge-tts] wrote {OUT_SRT}")
        return True
    except Exception as exc:
        print(f"[edge-tts] failed ({type(exc).__name__}: {exc})")
        if OUT_MP3.exists() and OUT_MP3.stat().st_size == 0:
            OUT_MP3.unlink()
        return False


def _try_gtts() -> bool:
    """Fallback to gTTS. Returns True on success."""
    try:
        from gtts import gTTS
    except ImportError:
        print("[gTTS] not installed -- pip install gTTS to enable fallback.")
        return False

    try:
        tts = gTTS(text=NARRATION, lang="en", slow=False, tld="com")
        tts.save(str(OUT_MP3))
        print(f"[gTTS] wrote {OUT_MP3}")
        print(
            "[gTTS] note: gTTS does not produce timing data, so no .srt is "
            "written. Generate timing in your editor by listening through "
            "the WAV against the SCRIPT.md beat sheet."
        )
        return True
    except Exception as exc:
        print(f"[gTTS] failed ({type(exc).__name__}: {exc})")
        return False


def main() -> int:
    if asyncio.run(_try_edge_tts()):
        return 0
    print("\nFalling back to gTTS...\n")
    if _try_gtts():
        return 0
    print(
        "\nBoth TTS backends failed. Options:\n"
        "  1. Run on a different network (some networks block both services).\n"
        "  2. Use ElevenLabs / Eleven Multilingual via their web UI.\n"
        "  3. Record yourself reading SCRIPT.md and save as "
        "assets/audio/narration.mp3.\n"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())

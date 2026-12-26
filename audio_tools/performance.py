"""Phrase-level delivery for the project's built-in Edge narrator."""
import asyncio
import json
from pathlib import Path
import re
import subprocess
import wave

import numpy as np

# Relative rate, pitch offset (Hz), gain (dB), pause after (seconds).
TONES = {
    "hook": (1.02, 14, 0.5, .13),
    "story": (1.04, 4, 0, .10),
    "dry": (.93, -4, -.6, .20),
    "question": (.97, 16, .4, .15),
    "hushed": (.89, -6, -2, .30),
    "rush": (1.11, 12, .4, .07),
    "delighted": (1.02, 23, .8, .14),
    "alarm": (1.04, 26, 1, .16),
    "disbelief": (.92, 21, .9, .23),
    "relief": (.94, 2, -.5, .16),
}


def auto_rows(words):
    start = 0
    for i, word in enumerate(words, 1):
        last = i == len(words)
        if not last and not re.search(r'[.!?…]["”’]*$', word):
            continue
        phrase = " ".join(words[start:i])
        if "?" in word:
            tone = "disbelief" if last else "question"
        elif "!" in word:
            tone = "alarm"
        elif start == 0:
            tone = "hook"
        elif re.search(r"\b(whispered|froze|terrified|afraid|heart sank|heart dropped)\b", phrase, re.I):
            tone = "hushed"
        elif re.search(r"\b(ran|rushed|sprinted|faster|suddenly)\b", phrase, re.I):
            tone = "rush"
        elif last or i - start <= 3:
            tone = "dry"
        else:
            tone = "story"
        yield dict(end=i, tone=tone)
        start = i


def directions(text, clip):
    words = text.split()
    path = Path(clip) / "performance.json"
    rows = json.loads(path.read_text(encoding="utf8")) if path.exists() else list(auto_rows(words))
    result = []
    start = 0
    for row in rows:
        end = row["end"]
        if type(end) is not int or not start < end <= len(words):
            raise ValueError("performance.json needs increasing word counts within the script")
        rate, pitch, db, gap = TONES[row["tone"]]
        gap = float(row.get("pause", gap))
        if not 0 <= gap <= .60:
            raise ValueError("performance.json pause must be 0 to 0.60 seconds")
        phrase = words[start:end]
        accent = row.get("stress")
        if accent is not None:
            if type(accent) is not int or not 1 <= accent <= len(phrase):
                raise ValueError("stress must be a word number within the phrase, starting at 1")
            phrase[accent-1] = phrase[accent-1].upper()
        line = " ".join(phrase)
        result.append((line, rate, pitch, db, gap))
        start = end
    if not result or start != len(words):
        raise ValueError("performance.json must cover every word of script.txt")
    return result


def render(rows, voice, speed, out_dir):
    import edge_tts
    from narrate import tidy, SR

    async def record():
        parts = []
        for i, (line, rate, pitch, db, gap) in enumerate(rows):
            pace = round(100 * (speed * rate - 1))
            source = edge_tts.Communicate(line, voice, rate=f"{pace:+d}%", pitch=f"{pitch:+d}Hz")
            mp3 = bytearray()
            async for chunk in source.stream():
                if chunk["type"] == "audio":
                    mp3.extend(chunk["data"])
            pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-ar", str(SR),
                                  "-ac", "1", "-f", "f32le", "pipe:1"], input=mp3,
                                 stdout=subprocess.PIPE, check=True).stdout
            a = np.frombuffer(pcm, np.float32).copy()
            if len(a) < SR * .04 or np.max(np.abs(a)) < .001:
                raise RuntimeError(f"Empty speech for phrase {i+1}")
            a = tidy(a, SR, .35)
            fade = np.linspace(0, 1, min(len(a)//2, int(SR * .003)))
            a[:len(fade)] *= fade
            a[-len(fade):] *= fade[::-1]
            parts.append(a * 10 ** (db / 20))
            if i < len(rows) - 1:
                parts.append(np.zeros(round(SR * gap), dtype=np.float32))
        return np.concatenate(parts)

    samples = asyncio.run(record())
    samples *= .93 / np.max(np.abs(samples))
    path = Path(out_dir) / "vo_raw.wav"
    with wave.open(str(path), "wb") as out:
        out.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        out.writeframes((samples * 32767).astype("<i2").tobytes())
    return str(path)

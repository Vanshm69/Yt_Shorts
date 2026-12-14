"""Transcribe every refs/*.mp4 with word timings; report hook, pivot phrases, pace and dead air."""
import json
import re
import sys
from pathlib import Path

import subprocess

import numpy as np
from faster_whisper import WhisperModel


def load_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0

refs = Path(sys.argv[1] if len(sys.argv) > 1 else "refs")
out = Path("analysis/transcripts")
out.mkdir(parents=True, exist_ok=True)
model = WhisperModel("small.en", device="cpu", compute_type="int8")

rows = []
for mp4 in sorted(refs.glob("*.mp4")):
    done = out / (mp4.stem + ".json")
    if done.exists():
        d = json.loads(done.read_text())
        d.pop("words_timed", None)
        rows.append(d)
        continue
    segs, info = model.transcribe(load_audio(mp4), word_timestamps=True, vad_filter=False)
    words = [w for s in segs for w in s.words]
    text = "".join(w.word for w in words).strip()
    gaps = [b.start - a.end for a, b in zip(words, words[1:])]
    speech = (words[-1].end - words[0].start) if words else 0
    first = re.split(r"(?<=[.!?])\s", text, maxsplit=1)[0]
    r = {
        "video": mp4.name,
        "duration_s": round(float(info.duration), 1),
        "words": len(words),
        "words_per_s": round(len(words) / speech, 2) if speech else 0,
        "speech_starts_s": round(words[0].start, 2) if words else None,
        "longest_pause_s": round(max(gaps), 2) if gaps else 0,
        "pauses_over_0_5s": int(sum(g > 0.5 for g in gaps)),
        "hook": first,
        "you_see_count": len(re.findall(r"\byou see\b", text, re.I)),
        "text": text,
    }
    (out / (mp4.stem + ".json")).write_text(json.dumps(
        {**r, "words_timed": [[round(float(w.start), 2), round(float(w.end), 2), w.word] for w in words]}, indent=1))
    rows.append(r)
    print(json.dumps({k: v for k, v in r.items() if k != "text"}), flush=True)

(out / "all.json").write_text(json.dumps(rows, indent=1))

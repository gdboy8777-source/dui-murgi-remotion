#!/usr/bin/env python3
"""Transcribe narration with word-level timestamps (Bengali).

Runs on GitHub Actions. Outputs:
  script/narration.json  - segments + words, machine-readable timing source
  script/narration.srt   - subtitle view for human review
"""
import json
import sys
from pathlib import Path

from faster_whisper import WhisperModel


def ts_srt(t: float) -> str:
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> int:
    audio = sys.argv[1] if len(sys.argv) > 1 else "media/Narration.mp3"
    out_json = Path("script/narration.json")
    out_srt = Path("script/narration.srt")
    out_json.parent.mkdir(parents=True, exist_ok=True)

    model = WhisperModel(
        "large-v3", device="cpu", compute_type="int8", cpu_threads=4
    )
    # Orthography hint from the written script (semantic source of truth).
    # VAD off: Silero was dropping ~30s speech windows on this recording.
    hint = (
        "দুই বউয়ের জন্য দুইটা মুরগি। আমাদের বাড়িতে এক ঈদে দুই বউয়ের জন্য "
        "দুইটা মুরগি রান্না হয়েছিল। একটা বড়, একটা ছোট।"
    )
    segments, info = model.transcribe(
        audio,
        language="bn",
        word_timestamps=True,
        vad_filter=False,
        beam_size=5,
        condition_on_previous_text=True,
        initial_prompt=hint,
        hotwords=None,
    )

    seg_list = []
    for s in segments:
        words = []
        if s.words:
            for w in s.words:
                words.append(
                    {
                        "start": round(w.start, 3),
                        "end": round(w.end, 3),
                        "word": w.word,
                    }
                )
        item = {
            "id": len(seg_list),
            "start": round(s.start, 3),
            "end": round(s.end, 3),
            "text": s.text.strip(),
            "words": words,
        }
        seg_list.append(item)
        print(f"[{item['start']:8.2f} -> {item['end']:8.2f}] {item['text']}", flush=True)

    data = {
        "language": info.language,
        "language_probability": round(info.language_probability, 4),
        "duration": round(info.duration, 3),
        "audio": audio,
        "model": "large-v3",
        "segments": seg_list,
    }
    out_json.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    srt_lines = []
    for s in seg_list:
        srt_lines.append(
            f"{s['id'] + 1}\n{ts_srt(s['start'])} --> {ts_srt(s['end'])}\n{s['text']}\n"
        )
    out_srt.write_text("\n".join(srt_lines), encoding="utf-8")

    print(f"DONE language={info.language} segments={len(seg_list)} duration={info.duration}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

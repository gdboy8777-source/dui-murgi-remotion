#!/usr/bin/env python3
"""Transcribe narration with word-level timestamps (Bengali) — v3 chunked.

v1: Silero VAD dropped ~30s speech windows.
v2: vad off, but condition_on_previous_text drift still dropped 20-40s
    windows (whisper "gives up" mid-recording and never recovers).
v3: fixed 30s chunks with 5s overlap, each decoded independently
    (no cross-chunk conditioning, no-speech checks disabled), then
    merged by word midpoint ownership. Coverage is guaranteed.

Outputs:
  script/narration.json  - segments + words, machine-readable timing source
  script/narration.srt   - subtitle view for human review
"""
import json
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

SR = 16000
CHUNK_SEC = 30.0
STRIDE_SEC = 25.0  # overlap = 5s
SENTENCE_GAP = 1.0  # seconds → new segment


def ts_srt(t: float) -> str:
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _frames(result):
    """Normalize AudioResampler.resample() output across PyAV versions."""
    if result is None:
        return []
    if isinstance(result, tuple):  # very old API: (frames, _)
        result = result[0]
    return list(result)


def load_audio(path: str) -> np.ndarray:
    """Decode to 16 kHz mono float32 via PyAV (bundled with faster-whisper).

    The Actions runner has no ffmpeg binary; faster-whisper itself decodes
    with av, so this is guaranteed available.
    """
    import av

    with av.open(path) as container:
        resampler = av.AudioResampler(format="fltp", layout="mono", rate=SR)
        pieces = []
        for frame in container.decode(audio=0):
            for f in _frames(resampler.resample(frame)):
                pieces.append(f.to_ndarray().reshape(-1))
        # flush residual samples (best-effort; PyAV version dependent)
        try:
            for f in _frames(resampler.resample(None)):
                pieces.append(f.to_ndarray().reshape(-1))
        except Exception:
            pass
    if not pieces:
        raise RuntimeError(f"no audio decoded from {path}")
    return np.concatenate(pieces).astype(np.float32)


def main() -> int:
    audio_path = sys.argv[1] if len(sys.argv) > 1 else "public/media/Narration.mp3"
    out_json = Path("script/narration.json")
    out_srt = Path("script/narration.srt")
    out_json.parent.mkdir(parents=True, exist_ok=True)

    full = load_audio(audio_path)
    total = len(full) / SR
    print(f"loaded {total:.2f}s of audio", flush=True)

    model = WhisperModel(
        "large-v3", device="cpu", compute_type="int8", cpu_threads=4
    )
    hint = (
        "দুই বউয়ের জন্য দুইটা মুরগি। আমাদের বাড়িতে এক ঈদে দুই বউয়ের জন্য "
        "দুইটা মুরগি রান্না হয়েছিল। একটা বড়, একটা ছোট।"
    )

    # chunk plan: [start, end)
    starts = []
    k = 0
    while k * STRIDE_SEC < total:
        starts.append(k * STRIDE_SEC)
        k += 1

    all_words = []  # {start, end, word, chunk}
    for i, s0 in enumerate(starts):
        s1 = min(s0 + CHUNK_SEC, total)
        seg = full[int(s0 * SR):int(s1 * SR)]
        segments, info = model.transcribe(
            seg,  # float32 @ 16kHz — faster-whisper accepts ndarray directly
            language="bn",
            word_timestamps=True,
            vad_filter=False,
            beam_size=5,
            condition_on_previous_text=False,  # no cross-chunk drift
            initial_prompt=hint,
            no_speech_threshold=None,          # never skip a chunk
            compression_ratio_threshold=None,  # never discard for "loops"
            log_prob_threshold=None,
        )
        n = 0
        for s in segments:
            for w in (s.words or []):
                all_words.append({
                    "start": round(w.start + s0, 3),
                    "end": round(w.end + s0, 3),
                    "word": w.word,
                    "chunk": i,
                })
                n += 1
        print(f"chunk {i:03d} [{s0:7.2f}->{s1:7.2f}] {n} words", flush=True)

    # ownership: boundary between chunk k and k+1 is midpoint of their overlap
    def owned(w, i):
        lo = 0.0 if i == 0 else i * STRIDE_SEC + (CHUNK_SEC - STRIDE_SEC) / 2
        hi = total if i == len(starts) - 1 else (i + 1) * STRIDE_SEC + (CHUNK_SEC - STRIDE_SEC) / 2
        mid = (w["start"] + w["end"]) / 2
        return lo <= mid < hi

    kept = [w for i, w in enumerate(all_words) if owned(w, w["chunk"])]
    # safety: also drop exact duplicate midpoints (belt & braces)
    seen = set()
    merged_words = []
    for w in sorted(kept, key=lambda x: (x["start"], x["end"])):
        key = (round(w["start"], 2), w["word"])
        if key in seen:
            continue
        seen.add(key)
        merged_words.append(w)

    # regroup words into segments: gap > SENTENCE_GAP starts a new one
    seg_list = []
    cur = []
    for w in merged_words:
        if cur and w["start"] - cur[-1]["end"] > SENTENCE_GAP:
            seg_list.append(cur)
            cur = []
        cur.append(w)
    if cur:
        seg_list.append(cur)

    out_segments = []
    for words in seg_list:
        item = {
            "id": len(out_segments),
            "start": round(words[0]["start"], 3),
            "end": round(words[-1]["end"], 3),
            "text": "".join(w["word"] for w in words).strip(),
            "words": [
                {"start": w["start"], "end": w["end"], "word": w["word"]}
                for w in words
            ],
        }
        out_segments.append(item)
        print(f"[{item['start']:8.2f} -> {item['end']:8.2f}] {item['text']}", flush=True)

    # coverage report
    gaps = []
    prev = 0.0
    for s in out_segments:
        if s["start"] - prev > 2.0:
            gaps.append((prev, s["start"]))
        prev = max(prev, s["end"])
    if total - prev > 2.0:
        gaps.append((prev, total))
    print(f"COVERAGE gaps>2s: {gaps if gaps else 'none'}", flush=True)

    data = {
        "language": "bn",
        "language_probability": 1.0,
        "duration": round(total, 3),
        "audio": audio_path,
        "model": "large-v3",
        "method": "chunked-v3",
        "segments": out_segments,
    }
    out_json.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    srt_lines = []
    for s in out_segments:
        srt_lines.append(
            f"{s['id'] + 1}\n{ts_srt(s['start'])} --> {ts_srt(s['end'])}\n{s['text']}\n"
        )
    out_srt.write_text("\n".join(srt_lines), encoding="utf-8")

    print(f"DONE segments={len(out_segments)} words={len(merged_words)} duration={total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

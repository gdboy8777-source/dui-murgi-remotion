#!/usr/bin/env python3
"""Re-sync showreel BEATS to narration v2 word timestamps.

Reads script/narration.json (faster-whisper segments with word timings),
prints suggested beat boundaries for the first 60s, and (with --apply)
rewrites the absolute `from`/`until`/`enter`/`at` frames in src/timeline.ts.

Usage:
  python scripts/resync_beats.py            # dry run: print suggestions
  python scripts/resync_beats.py --apply    # rewrite src/timeline.ts
"""
import json
import re
import sys
from pathlib import Path

FPS = 24
ROOT = Path(__file__).resolve().parents[1]
NARRATION = ROOT / "script" / "narration.json"
TIMELINE = ROOT / "src" / "timeline.ts"

# Script beat anchors (Bangla phrase → beat id) in narrative order.
# First match after the previous anchor wins.
ANCHORS = [
    ("title", ["দুই বউয়ের জন্য দুইটা মুরগি", "দুই বউয়ের"]),
    ("kitchen-intro", ["আমাদের বাড়িতে", "এক ঈদে"]),
    ("two-chickens", ["একটা বড়", "একটা ছোট"]),
    ("trouble", ["ঝামেলা", "ভাই"]),
    ("age-six", ["বয়স ছয়", "ছয় বছর"]),
    ("roll-call", ["দাদী", "হাসনা"]),
]


def load_segments():
    data = json.loads(NARRATION.read_text(encoding="utf-8"))
    # faster-whisper dict form: {"segments": [{start,end,text,words?}]}
    if isinstance(data, dict):
        segs = data.get("segments", [])
    else:
        segs = data
    out = []
    for s in segs:
        text = (s.get("text") or "").strip()
        if not text:
            continue
        out.append(
            {
                "start": float(s["start"]),
                "end": float(s["end"]),
                "text": text,
                "words": s.get("words") or [],
            }
        )
    return out


def find_anchor(segs, phrases, after):
    """Earliest segment whose text contains any phrase, starting after `after` sec."""
    for s in segs:
        if s["start"] < after:
            continue
        for p in phrases:
            if p in s["text"]:
                return s["start"]
    # fallback: first word-level match
    for s in segs:
        if s["start"] < after:
            continue
        for w in s.get("words", []):
            wt = (w.get("word") or "").strip()
            for p in phrases:
                if p in wt:
                    return float(w.get("start", s["start"]))
    return None


def suggest(segs):
    """Return {beat_id: start_sec} for beats we could locate within 60s."""
    starts = {}
    cursor = 0.0
    for bid, phrases in ANCHORS:
        t = find_anchor(segs, phrases, cursor)
        if t is None:
            continue
        if t >= 60.0 and bid != "roll-call":
            continue
        starts[bid] = t
        cursor = t + 0.5
    return starts


def main():
    if not NARRATION.exists():
        sys.exit(f"missing {NARRATION}")
    segs = load_segments()
    if not segs:
        sys.exit("no segments in narration.json")

    starts = suggest(segs)
    print("=== suggested beat starts (sec) ===")
    for bid, _ in ANCHORS:
        if bid in starts:
            print(f"  {bid:16s} {starts[bid]:7.2f}")
        else:
            print(f"  {bid:16s}   (not found)")

    # continuity check against narration end within first 60s
    in60 = [s for s in segs if s["start"] < 60]
    print(f"\nsegments before 60s: {len(in60)}")
    print("first:", in60[0]["start"], repr(in60[0]["text"][:60]))
    print("last :", in60[-1]["start"], repr(in60[-1]["text"][:60]))

    if "--apply" not in sys.argv:
        print("\n(dry run — pass --apply to rewrite src/timeline.ts)")
        return

    # Apply: rebuild `from`/`until` from consecutive starts; keep stage/chars/cam.
    order = [bid for bid, _ in ANCHORS if bid in starts]
    if len(order) < 4:
        sys.exit("too few anchors found — not applying")

    # end of each beat = start of next; last beat ends at 60s
    bounds = [starts[b] for b in order] + [60.0]

    ts = TIMELINE.read_text(encoding="utf-8")

    # Replace each beat block's from/until (frames) by matching id then fields.
    for i, bid in enumerate(order):
        frm = round(bounds[i] * FPS)
        until = round(bounds[i + 1] * FPS)
        # match: id: "bid", ... from: <num>, ... until: <num>,
        pattern = re.compile(
            rf'(id:\s*"{re.escape(bid)}",\s*\n\s*from:\s*)\d+(\s*,\s*\n\s*until:\s*)\d+'
        )
        ts, n = pattern.subn(rf"\g<1>{frm}\g<2>{until}", ts, count=1)
        if n != 1:
            sys.exit(f"failed to patch from/until for beat {bid}")

    TIMELINE.write_text(ts, encoding="utf-8")
    print(f"\napplied {len(order)} beat boundaries → {TIMELINE}")
    print("NOTE: char.enter / sfx.at are still absolute seconds in the old")
    print("      scaffold — nudge them manually if a beat shifted >1s.")


if __name__ == "__main__":
    main()

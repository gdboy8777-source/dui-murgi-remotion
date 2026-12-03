# দুই বউয়ের জন্য দুইটা মুরগি — Remotion 2D Animation

Code-based 2D animation (Remotion) for the Bengali memoir narration
"দুই বউয়ের জন্য দুইটা মুরগি". All heavy compute (transcription, render)
runs on GitHub Actions — never on the local low-spec machine.

## Authority

- **Narration audio is the timing authority** (`media/Narration.mp3`, master WAV
  attached to release `narration-v1`). Never regenerate or stretch it.
- Written script (semantic source): `script/script.txt`
- Word/segment timestamps (ASR proposals, must be spot-checked):
  `script/narration.json`, `script/narration.srt`

## Pipeline (approval gates)

1. ✅ Study reference style (rules only — no assets copied from the reference library)
2. ⏳ Narration transcription with timestamps (GitHub Actions)
3. ⏳ NEW character designs + turnarounds + expressions → **user approval**
4. ⏳ Stages/backgrounds → **user approval**
5. ⏳ 1-minute showreel (first 60s, narration + SFX) → **user approval**
6. ⏳ Full video render on GitHub Actions → final delivery

## Conventions

- 1920×1080, 24 fps, half-open frame ranges `[from, until)`
- Flat SVG art, uniform outlines, no gradients/textures/boiling
- Audio-first shot plan; shots follow narration timestamps, not guessed equal blocks
- Restrained SFX; narration stays dominant
- Research references with specific quoted romanized-Bangla image searches

## Remote compute

- `Transcribe narration` workflow: faster-whisper large-v3, word timestamps
- `Render` workflow (added at showreel stage): Remotion render on ubuntu-latest

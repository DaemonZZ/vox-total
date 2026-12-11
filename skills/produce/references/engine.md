# Engine notes (paper cut-out renderer and shared tooling)

Run from the video folder with the venv python (`PY`).
```
cd render
PY tools.py words            # after a new words.json
PY tools.py collect          # the list of at() words not found must be empty
PY tools.py shoot 12.5 61 90 # still sheets in out/shots/sheet_*.jpg: LOOK at them
PY tools.py blank            # scenes below 14 = empty opening
PY tools.py chunks 920       # end second (voice + a few seconds of end card)
PY tools.py render 5         # parallel workers = CPU cores - 1
cd ..
PY audio/mix.py <voice.mp3> <music folder> 920
PY scripts/assemble.py final <name>   # master, 1080p (logo from profile), 720p preview
```
Lessons:
- Photos keep original color (`photo(src,pos)`); black and white only for archive/flashback (`photo(src,pos,1)`). Prefer real photos of people named in the script; paper-cut graphics only when no photo exists.
- Anchor every motion to `at('word', after_seconds)`; set `after_seconds` 0.3–0.5 s earlier than the real word. Common words ("a", "one", "no") match the wrong sentence: run `collect` and look at stills.
- `words.js` must cover the whole video (an old bug: only the first 320 s, 400+ words not found).
- Chunk boundaries sit at `s + 0.26` of the next scene, so the transition is in the earlier chunk. Editing the start of scene N re-renders chunk N−1. Adding a new batch re-renders the last chunk of the previous batch.
- Scene titles appear from `s - 0.15`. Labels do not wrap by default: set `white-space:normal` and a fixed width for long text.
- Moving paper grain makes 1080p files huge (~3 GB / 15 min at CRF 18). Published file: `-preset faster -crf 27`.
- Host/mascot rig on green screen: scale 1.44, place at `x=-121`, `colorkey=0x00FF00:0.30:0.06` + despill, fade out before the next scene slides in.
- Opening must not be empty: no scene should sit with nothing on screen for more than 2 s.
Templates: `examples/scenes*_mau.js`, `storyboard_mau.py`, `fix_srt_mau.py`.

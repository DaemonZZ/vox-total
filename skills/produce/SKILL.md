---
name: produce
description: Produce the video from a locked script: voice, word timings, storyboard, assets, scenes, render, preview, final with logo. Default style is "lemo-hon-hop". Use for "make the video", "render", "build video 003".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# Produce

Reply in the user's language. Work inside the video folder (`studio.py progress <id>` prints it); the engine was copied there by `new-video` (`render/ srt/ scripts/ audio/ rig/`). Python for the engine: `~/.vox-total/venv/bin/python` (`studio.py install-env` creates it; no system python for render).

## Before starting
1. `studio.py gate check <id> script_locked` must pass (exit 0), else go back to skill `script`.
2. `studio.py status` + `studio.py profile`: voice provider, image provider, animation provider, logo, style (default `lemo-hon-hop`), music provider. Read `styles/<style>/STYLE.md` **fully** before step 3; it replaces steps 3, 5, 8 below.
3. Read `references/rules.md` (hard rules) and the channel's `style/voice.md` for anything visual (host, mascot, colors).
4. Gates are saved per video (see the "Confirmation gates" section of skill `script`: types, `--by`, `--note`, `escalate_if`). Produce gates: **user**: `storyboard_approved` (approval + permission to build), `preview_approved`. **agent**: `voice_ready`, `assets_collected`, `music_ready`, `scenes_rendered`, `audio_mixed`, `final_rendered`. Check with `studio.py gate check <id> <gate>`; record with `gate approve <id> <gate> --by user|agent --note …`.
5. Auto mode: `studio.py auto <id>`. Gates and who decides: see `gates.json` and the rules in skill `script` (agent gates in auto mode are decided silently, with a `--note`; escalate when an `escalate_if` condition holds).

## Steps
| # | Step | Output | Gate |
|---|---|---|---|
| 1 | **Voice**: `studio.py voice <id> [--speed x]` (provider from the profile: ai33 creates it; `tu-gui` asks the user for MP3 + SRT). Report characters and credit before and after. | `data/voice.mp3`, `orig.srt`, `asr.json` | agent `voice_ready` (after step 2) |
| 2 | **Fix SRT + word timings**: `srt/fix_by_script.py` (text matches the script 100%, timestamps untouched), `srt/words_from_asr.py`, `render/tools.py words` | `data/fixed.srt`, `words.json` | (part of `voice_ready`) |
| 3 | **Storyboard / scene table**: every scene (5–20 s) with time, sentence, visual, asset ids. Style decides the format. Verify every figure shown on screen against `script/09_factcheck.md`. | `data/storyboard.json` (+ doc for the user) | **user** `storyboard_approved` (also the go-ahead to build) |
| 4 | **Assets**: find photos/clips (`references/assets.md`), generate drawings through the image provider, log sources. Look at the contact sheet yourself. | `render/img/*`, `data/credits.csv` | agent `assets_collected` |
| 5 | **Music** (if enabled in the profile): music provider, 3 tracks; report credit | `music/T1-3.mp3` | agent `music_ready` |
| 6 | **Scenes** in batches of ~5 min (`references/engine.md`): write scenes → `collect` (not-found list must be empty) → `shoot` (look at the sheets) → `blank` → `chunks` → `render` | `out/chunks/*.mp4` | agent `scenes_rendered` (after step 7) |
| 7 | **Host/mascot** scenes if the channel has a rig (`rig/`, `scripts/assemble.py cat`) | `out/chunks/*cat.mp4` | |
| 8 | **Audio mix** `audio/mix.py` (-14 LUFS, music ducks under voice) | `out/audio/mix.wav` | agent `audio_mixed` |
| 9 | **Preview 720p** → send the file in the reply (not a path) | `out/<name>_720p.mp4` | **user** `preview_approved` |
| 10 | **Fix round**: re-render only the scenes the user flagged (chunk boundary rules in `engine.md`) | | |
| 11 | **Final**: `scripts/assemble.py final <name>` (applies the profile logo), keep the SRT as `<name>.<lang>_<COUNTRY>.srt` next to it | `out/<name>_1080p.mp4` | |

After `preview_approved`: delete preview/test renders, then hand over to `thumbnail`, `seo`, `publish`.

## Rules that never bend
- Show every deliverable inside the reply (send the preview file); never ask the user to browse folders.
- Do not start a full render before `storyboard_approved` and an explicit "build it" in the same message or earlier.
- Do not invent footage of real victims or reconstruct real crimes; follow `references/rules.md`.
- Log progress and decisions into `<video>/NOTES.md` with the date after each step.

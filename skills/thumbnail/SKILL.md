---
name: thumbnail
description: Make the video's thumbnails by running the youtube-thumbnail:thumbnail process (3 reasoned options, wait for the user's pick, draw, 3 check gates), then deliver landscape 1280x720 and portrait 1080x1920, each with and without text. Also records the vox-total gates.
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

# Thumbnail (wrapper)

Reply in the user's language. **The design process, rules and checks are those of the `youtube-thumbnail:thumbnail` skill**: invoke it with the Skill tool and follow it as written (3 options A/B/C with reasons, stop for the user's pick, draw, gates 2 and 3). This skill keeps no rules of its own, so the two cannot disagree. If that skill is not installed, tell the user to install the `youtube-thumbnail` plugin and stop.

## Model
Run `studio.py model build` and switch with `set_session_model` if the session runs another model (as in skill `produce`).

## What this wrapper adds
- **Context to give the process:** `studio.py profile`, the channel's `style/voice.md` (host, mascot, official brand identity), the final script `script/08_final.txt`, `script/10_metadata.md` if it exists, assets in `assets/` and `render/img/`.
- **Image provider:** the channel's common provider (`image_provider` in the profile; `studio.py image <id> --prompt-file … --out thumb/bg`). With `tu-gui` the command returns the instruction: put the prompts in a doc, the user generates and drops the files in `thumb/`; or compose real photos in code (Pillow/OpenCV via `~/.vox-total/venv/bin/python`; helpers `scripts/cutout.py`, `scripts/kcheck.py` for the shrink/gray/grid tests).
- **Four files per video**, in `thumb/`: `thumbnail_landscape_text.png`, `thumbnail_landscape_notext.png` (1280×720), `thumbnail_portrait_text.png`, `thumbnail_portrait_notext.png` (1080×1920; rebuild the layout for vertical, not a stretched crop; bottom sixth clear of key text). `studio.py finish` delivers them as `<id>_thumbnail_*.png`.
- **Photo rights:** a real photo used in the thumbnail goes into `data/credits.csv` with source and licence.

## Gates (saved per video; types and auto-mode rules as in skill `script`)
| Gate | Type | Meaning |
|---|---|---|
| `thumb_concept` | **user** | The user picks A, B or C (or mixes). Never draw before this, even in auto mode. |
| `thumb_checks_passed` | **agent** | The process's background gate and finished-image gate both pass with no failing rule. Escalate if something still fails after 3 redraws. |
| `thumb_approved` | **user** | The user approves the final images. |
Record with `studio.py gate approve <id> <gate> --by user|agent --note "<choice / rule scores>"`. After each step: `studio.py note <id> "<what changed>"`.

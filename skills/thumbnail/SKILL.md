---
name: thumbnail
description: Make the video's thumbnails: exactly 3 reasoned options, wait for the user's pick, draw, check through 3 gates, deliver landscape 1280x720 and portrait 1080x1920, each with and without text. Also grades an existing thumbnail and drafts titles.
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# Thumbnail

Reply in the user's language. This skill **guides and checks**; drawing is done through the channel's image provider (`studio.py profile` → `image_provider`) or by compositing (Pillow). The rule catalogue, with codes (L/X/F/C/T/V), is in `references/`:
`rules.md` (**read all of it first**, every step uses its codes: L layout, X text, F font, C color, T title, V tests) · `layouts.md` · `color-text.md` · `fonts.md` · `titles.md` · `ai-drawing.md` (read when the image is generated).

## Context to read
- `studio.py profile`, the channel's `style/voice.md` (host, mascot, brand colors/fonts **only if marked as the official brand identity**; otherwise choose colors and fonts by topic and ask one question at the end), the final script and `script/10_metadata.md` if it exists.
- Channel assets: host/mascot images, logo. A mascot or host the channel uses is the default subject; do not substitute a fictional character from the video unless the user asks.
- The user's direct request in this call beats the catalogue; record the rule code you break at their request.

## Gates (saved per video; types and auto-mode rules as in skill `script`)
| Gate | Type | Meaning |
|---|---|---|
| `thumb_concept` | **user** | The user picks A, B or C (or mixes). Never draw before this. Even in auto mode this is asked. |
| `thumb_checks_passed` | **agent** | Gate 2 (background) and Gate 3 (finished image) both pass with no ❌. Escalate if something is still ❌ after 3 redraws. |
| `thumb_approved` | **user** | The user approves the final images. |
Record with `studio.py gate approve <id> <gate> --by user|agent --note "<choice / evidence: rule scores>"`.

## Flow
1. **Collect**: what the video is about (read the script), audience, assets, official brand identity, drawing tool. Ask only what is missing; label guesses "assumption".
2. **Design sheet: exactly 3 options (A, B, C)**, different in layout or main content (L2), not color variants. Each option fills every line of the sheet below and every decision cites a rule code. Each option has 3–5 "why this option" reasons, each with *applied to this video* and *evidence* `[file §section · code] "short quote"`; at least one for layout (layouts.md), one for color (color-text.md, palette table), one for text/title (color-text.md text rules or titles.md). Evidence must point to a real section.
```
### Option <X> — <short name>
Why this option: 1. <applied to this video> — [<file> §<section> · <code>] "<quote>" …
Weakness vs the other two: <1 sentence>
Main content (L2) · Layout (L3) · Eye path (L6)
| Zone (1280×720) | Content | Code |   (subject eye/focus at y ≈ 240: L4; lower-right x>1080,y>640 empty: L8)
Subject: who/what, height ≈ …% of frame, expression, facing (L5, L9, L10)
Text on image (X1–X3): "<line 1>" / "<line 2>" — n words; keyword highlighted; not a copy of the title; understood at one glance; funny or touching a real debate in the video
Font (F1–F5) · Color (C1–C5): main #hex / text #hex / accent #hex (≈ % area), colors to avoid · Title (T1–T3): "<title>" (n chars) pain + curiosity + specifics
Drawing risks: 2–3 likely mistakes
```
3. **Gate 1 (check the sheet before showing it)**: against every rule with stage **P**; fix ❌ first. Add a line `Gate 1: n/total — <codes still ⚠️ and why>` per option.
4. **Comparison table + recommendation** (layout, text, colors, Gate 1 score, strongest at, risk) → **stop** for `thumb_concept`.
5. **Draw** with the channel's **common image provider** (the one chosen at `/vox-total:setup`, `image_provider` in the profile; never a different tool): write the prompt per `ai-drawing.md` into `thumb/prompt_<option>.txt`, then `studio.py image <id> --prompt-file thumb/prompt_<option>.txt --out thumb/bg [--count 2]`. If the provider is `tu-gui`, the command returns the instruction: put the prompts in a doc for the user to generate and drop the files into `thumb/`.
6. **Gate 2 (background)**: rules with stage **N** (L4, L5, L7, L8, L9, L10, C3 counting *every* visible color, C4, C5, C6, V3). Fixable by crop/shift → note the fix and recheck in Gate 3; otherwise redraw (max ~3 times).
7. **Compose text, logo, finish** exactly as the sheet says. Deliver four files per video:
   `thumbnail_landscape_text.png` / `_notext.png` (1280×720) and `thumbnail_portrait_text.png` / `_notext.png` (1080×1920; rebuild the layout for vertical, not a stretched crop; keep the bottom sixth clear of key text).
8. **Gate 3 (finished image)**: `~/.vox-total/venv/bin/python ~/.vox-total/plugin/skills/thumbnail/scripts/kcheck.py" <image>` makes V1 (≈246 px), V2 (gray) and V3 (grid + fake duration); look at all three, then score every rule with stage **H** on the real file. Fix ❌ and recheck. Do not call it "passed" with any ❌.
9. **Report**: send the images in the reply with the score table:
```
Result: pass a/total · partial b · fail c
| Code | Rule | Result | Evidence (position, measurement) |
Fix first (by impact): 1) … 2) … 3) …
```
Every ❌/⚠️ left is listed with the reason and a proposed fix. → `thumb_approved`.

## Grading an existing thumbnail
Guess its main content (L2) and layout (L3); run V1–V3; score all H rules (and T if a title is given) with evidence by position or measurement; give the 3 highest-impact fixes with rule codes. Vague remarks ("a bit busy") do not count as evidence.

## Tools
Run with `~/.vox-total/venv/bin/python`: `scripts/cutout.py` (subject on a flat background → transparent PNG), `scripts/kcheck.py` (V1–V3). Older engine helpers for photo cut-outs, pencil effect and eye bars: `template/scripts/thumb/`. All drawing goes through `studio.py image`, so changing the provider in setup changes it here without touching this skill.

## Mistakes seen before
Checking only when the user asks; calling an old thumbnail rule "the channel's brand"; keeping old fonts/colors without a brand identity; not counting colors in an AI background (C3); the same palette in all three options without stating the source; accent color too large (C4); eye below the third line (L4) because the AI placed it low (leave top margin in the prompt, fix by shift/crop); sloppy cut-outs; one option instead of three; changing the background without re-scoring layout; picking a warm palette that is on the forbidden list (C5); skipping the sheet.

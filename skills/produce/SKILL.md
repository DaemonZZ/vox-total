---
name: produce
description: Produce the video from a locked script: voice, word timings, storyboard, assets, scenes, render, preview, final with logo. Default style is "lemo-hon-hop". Use for "make the video", "render", "build video 003". Cũng dùng khi người dùng nói "dựng video 001", "dựng đi", "render", "làm bản xem trước".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# Produce

Reply in the user's language. Work inside the video folder (`studio.py progress <id>` prints it); the engine was copied there by `new-video` (`render/ srt/ scripts/ audio/ rig/`). Python for the engine: `~/.vox-total/venv/bin/python` (`studio.py install-env` creates it; no system python for render).

## Before starting
0. **Model for this stage:** `studio.py model build` prints it (default Sonnet `claude-sonnet-5-5`, set per channel with `studio.py set model_build=…`). If the session runs another model, switch with `set_session_model` (session id `self`; the app asks the user to approve). If refused or it cannot switch, tell the user to type `/model <id>` and continue after that.
1. `studio.py gate check <id> script_locked` must pass (exit 0). If not: if `script/08_final.txt` exists: auto mode on → do not ask, calling this stage is the confirmation, run `gate approve <id> script_locked --by user --external --note "auto: 08_final.txt exists, user asked for this stage"` and continue; auto mode off → ask the user whether it is the final script and only on their yes `gate approve <id> script_locked --by user --external --note "user confirmed an existing script"`; no script at all → go back to skill `script` (`/vox-total:kich-ban <id>`) and stop.
2. `studio.py status` + `studio.py profile`: voice provider, image provider, animation provider, logo; style: run `studio.py style choose <id>` **before reading any STYLE.md**. It always lists the options with the channel default marked. Auto mode on: it picks the channel default by itself (say so in one line; the user can change it with `studio.py style use <code> --video <id>`). Auto mode off: show the list, recommend the default and ask (AskUserQuestion), then `style use <code> --video <id>`. Later reads: `studio.py style show --video <id>`. The channel default is set with `/vox-total:phong-cach` or in setup (built-in default `lemo-hon-hop`), music provider. Read `styles/<style>/STYLE.md` **fully** before step 3; it replaces steps 3, 5, 8 below.
3. Read `references/rules.md` (hard rules) and the channel's `style/voice.md` for anything visual (host, mascot, colors).
4. Gates are saved per video (see the "Confirmation gates" section of skill `script`: types, `--by`, `--note`, `escalate_if`). Produce gates: **user**: `storyboard_approved` (approval of the table), `build_go` (the user's own "dựng đi"), `preview_approved`. **agent**: `voice_ready`, `assets_collected`, `music_ready`, `scenes_rendered`, `audio_mixed`, `final_rendered`. Check with `studio.py gate check <id> <gate>`; record with `gate approve <id> <gate> --by user|agent --note …`.
5. Auto mode: `studio.py auto <id>`. When on, never ask whether to create images on Flow (or any step the style marks as automatic): do it, and stop only on the blockers named in the style or `assets.md`. Gates and who decides: see `gates.json` and the rules in skill `script` (agent gates in auto mode are decided silently, with a `--note`; escalate when an `escalate_if` condition holds).

## Library status (after gates)
Approving `cluster_chosen`, `script_locked`, `voice_ready`, `build_go` or `final_rendered` raises the video's status in the channel library (Chưa viết → Đang viết kịch bản → Đã tạo kịch bản → Đã có voice → Đang dựng → Đã dựng → Sẵn sàng đăng → Đã đăng; "Tạm dừng" only by hand: `studio.py library set <id> --status "Tạm dừng"`). A new video is added as "Chưa viết". With a CSV library the tool writes it. With a Google Sheet library (`library_sheet`) the command prints a line starting `THƯ VIỆN:` with JSON: **apply it with the Google Sheets connector right away** (read the header row, find columns by NAME not by letter, find the row whose `Mã` equals the video id, write only the cells in `ghi`, add the row if missing, never move the status backwards; when `ghi_them_neu_da_co_du_lieu` is listed, also fill those columns if the data already exists), then read it back. The status words are the sheet's own dropdown values; do not invent others.

## Steps
| # | Step | Output | Gate |
|---|---|---|---|
| 1 | **Voice**: `studio.py voice <id> [--speed x]` (provider from the profile: ai33 creates it; `tu-gui` asks the user for MP3 + SRT). Report characters and credit before and after. | `data/voice.mp3`, `orig.srt`, `asr.json` | agent `voice_ready` (after step 2) |
| 2 | **Fix SRT + word timings**: `srt/fix_by_script.py` (text matches the script 100%, timestamps untouched), `srt/words_from_asr.py`, `render/tools.py words` | `data/fixed.srt`, `words.json` | (part of `voice_ready`) |
| 3 | **Storyboard / scene table**: every scene (5–20 s) with time, sentence, visual, asset ids. Style decides the format. Verify every figure shown on screen against `script/09_factcheck.md`. | `data/storyboard.json` (+ doc for the user) — create the storyboard Doc in `studio.py docs-dir <id>` (not in `N.1`), asset table `data/assets.csv` (local, temporary) | **user** `storyboard_approved`, then **user** `build_go` (see below) |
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
- If the channel's `style.json` has `retention.enabled` and `retention.mobile_first` true: most viewers are on a phone, so on-screen words and numbers are few and large; check a frame shrunk to phone width before `scenes_rendered`.
- Show every deliverable inside the reply (send the preview file); never ask the user to browse folders.
- **Auto mode on: one confirmation only**, the storyboard (`storyboard_approved`); then approve `build_go --by agent --note "auto: storyboard approved"` yourself and render, never ask for "dựng đi". **Auto mode off: two separate confirmations before a full render.** First the user approves the storyboard (`storyboard_approved`). Then say the plan in one line and ask them to type "dựng đi"; only that phrase (or a clear equivalent such as "build it") records `build_go --by user`. "Ok" on the table, a silent auto mode, or an earlier message never counts. `scenes_rendered` refuses without `build_go`.
- The asset table is `data/assets.csv` in the working folder (id, source, license, used in scene). It is temporary: it is not packed and goes to the Trash with the working folder. Rights information goes to `data/credits.csv`, which is kept and delivered.
- Do not invent footage of real victims or reconstruct real crimes; follow `references/rules.md`.
- Log progress and decisions into `<video>/NOTES.md` with the date after each step.

## Auto mode: không dừng giữa các bước (chạy liền)
Khi `studio.py auto <id>` ra `on`: làm xong bước/giai đoạn này thì **tự làm bước kế tiếp ngay**, không dừng để báo "xong rồi, làm tiếp không?", không hỏi "tiếp theo làm gì". Chuỗi giai đoạn: kịch bản (`script`) → dựng (`produce`) → thumbnail → SEO → giao hàng (`publish`); `/vox-total:continue` cho biết bước kế tiếp. Chỉ dừng ở: cổng loại người dùng còn lại (`cluster_chosen`, `script_locked`, `storyboard_approved`, `preview_approved`, `thumb_concept`, `thumb_approved`, `seo_title`), điều kiện `escalate_if` của cổng agent, hoặc lỗi chặn thật (Chrome không kết nối, hết hạn mức, CAPTCHA). Báo các quyết định agent gộp một lần ở lần dừng kế tiếp. Auto tắt: dừng và hỏi như thường.

## Short
Video là Short độc lập (`VIDEO.json` có `short: true`): làm theo `references/short.md` (khung dọc 1080×1920, ≤ 59 giây, `studio.py short burn`).

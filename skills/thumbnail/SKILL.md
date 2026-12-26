---
name: thumbnail
description: Make the video's thumbnails by running the youtube-thumbnail:thumbnail process (3 reasoned options, wait for the user's pick, draw, 3 check gates), then deliver landscape 1280x720 and portrait 1080x1920, each with and without text. Also records the vox-total gates. Cũng dùng khi người dùng nói "làm thumbnail", "ảnh bìa", "thumbnail cho video 001".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

# Thumbnail (wrapper)

Reply in the user's language. **The design process, rules and checks are those of the `youtube-thumbnail:thumbnail` skill**: invoke it with the Skill tool and follow it as written (3 options A/B/C with reasons, stop for the user's pick, draw, gates 2 and 3). This skill keeps no rules of its own, so the two cannot disagree. If that skill is not installed, tell the user to install the `youtube-thumbnail` plugin and stop.


## Script gate (applies however this skill was started, with or without a slash command)
Before anything else run `studio.py gate check <id> script_locked`.
- Exit 0: continue.
- Exit 1: do **not** do this stage. If `script/08_final.txt` exists, with auto mode on do NOT ask (calling this stage is the confirmation): run the approve command below at once with `--note "auto: 08_final.txt exists, user asked for this stage"` and continue; with auto mode off ask the user one question: is it the final, locked script? Only on their yes run `studio.py gate approve <id> script_locked --by user --external --note "user confirmed an existing script"` (`--external` skips the review and fact-check gates of skill `script`; it needs `08_final.txt`) and continue. If the user has the script elsewhere, ask for the file, copy it to `script/08_final.txt`, then ask the same confirmation. If there is no script at all, say a script is needed first and point to skill `script` (`/vox-total:kich-ban <id>`); stop.
- No video folder yet: point to `/vox-total:new-video <id>`.
Channel: every `studio.py` command re-reads the session's channel and prints `[kênh: X (nguồn)]`; if it refuses because the session has no channel chosen, run `studio.py use "<channel>"` after asking the user (see `/vox-total:kenh`).

## Model
Run `studio.py model build` and switch with `set_session_model` if the session runs another model (as in skill `produce`).

## What this wrapper adds
- **Title and thumbnail are designed as one pair, before drawing** (`../seo/references/packaging.md`, read it): main keyword from `script/data/seo-keywords.md` (no research yet → do step 1 of skill `seo` first), rivals side by side, the channel's `ctr-log.md`. Each of the three options shows its title and its reason to click. Record the chosen **pair** in the `thumb_concept` note: `B | text: "…" | title: "…" | reason: …`.
- **Context to give the process:** `studio.py profile`, the channel's `style/voice.md` (host, mascot, official brand identity), the final script `script/08_final.txt`, `script/10_metadata.md` if it exists, assets in `assets/` and `render/img/`.
- **Image style** (`anh-that` real photos / `anh-ve` drawn): order = what the user says for this video → the session default (`/youtube-thumbnail:phong-cach`, read by the process's `scripts/phong_cach.py`) → `thumb_style` in `studio.py profile` → the process asks one question (real or drawn, with its suggestion). After an answer, offer once to keep it for the channel: `studio.py set thumb_style=anh-that|anh-ve`. Auto mode: a saved session or channel default is used without asking; with none, this question is a valid stop (ask it once, then run on). Add it to the `thumb_concept` note: `style: …`. `anh-that` composes sourced photos (no AI-made "photos"); `anh-ve` uses the image provider below.
- **Image provider:** the channel's common provider (`image_provider` in the profile; `studio.py image <id> --prompt-file … --out thumb/bg`). With `tu-gui` the command returns the instruction: put the prompts in a doc, the user generates and drops the files in `thumb/`; or, for `anh-that` only, compose real photos in code (Pillow/OpenCV via `~/.vox-total/venv/bin/python`; helpers `scripts/cutout.py`, `scripts/kcheck.py` for the shrink/gray/grid tests).
- **Four files per video**, in `thumb/`: `thumbnail_landscape_text.png`, `thumbnail_landscape_notext.png` (1280×720), `thumbnail_portrait_text.png`, `thumbnail_portrait_notext.png` (1080×1920; rebuild the layout for vertical, not a stretched crop; bottom sixth clear of key text). `studio.py finish` delivers them as `<id>_thumbnail_*.png`.
- **Phone first:** if `style.json` has `retention.enabled` and `retention.mobile_first` true, tell the process that words and numbers must read at phone size.
- **Photo rights:** a real photo used in the thumbnail goes into `data/credits.csv` with source and licence.

## Gates (saved per video; types and auto-mode rules as in skill `script`)
| Gate | Type | Meaning |
|---|---|---|
| `thumb_concept` | **user** | The user picks A, B or C (or mixes): thumbnail idea **and** its title. Never draw before this, even in auto mode (a trial composite of already found photos for `anh-that` is part of the options, not drawing). |
| `thumb_checks_passed` | **agent** | The process's background gate and finished-image gate both pass with no failing rule. Escalate if something still fails after 3 redraws. |
| `thumb_approved` | **user** | The user approves the final images. |
Record with `studio.py gate approve <id> <gate> --by user|agent --note "<choice / rule scores>"`. After each step: `studio.py note <id> "<what changed>"`.

## Auto mode: không dừng giữa các bước (chạy liền)
Khi `studio.py auto <id>` ra `on`: làm xong bước/giai đoạn này thì **tự làm bước kế tiếp ngay**, không dừng để báo "xong rồi, làm tiếp không?", không hỏi "tiếp theo làm gì". Chuỗi giai đoạn: kịch bản (`script`) → dựng (`produce`) → thumbnail → SEO → giao hàng (`publish`); `/vox-total:continue` cho biết bước kế tiếp. Chỉ dừng ở: cổng loại người dùng còn lại (`cluster_chosen`, `script_locked`, `storyboard_approved`, `preview_approved`, `thumb_concept`, `thumb_approved`, `seo_title`), câu hỏi phong cách ảnh khi cả session và kênh chưa đặt mặc định, điều kiện `escalate_if` của cổng agent, hoặc lỗi chặn thật (Chrome không kết nối, hết hạn mức, CAPTCHA). Báo các quyết định agent gộp một lần ở lần dừng kế tiếp. Auto tắt: dừng và hỏi như thường.

## Short (khi `VIDEO.json` có `short: true`)
Chỉ làm **ảnh dọc 1080×1920**: `thumbnail_portrait_text.png` và `thumbnail_portrait_notext.png`, không làm ảnh ngang. Ba phương án A/B/C và các cổng như thường; bố cục theo khung dọc: chủ thể ở nửa trên, chữ lớn ≤ 4 từ, **đáy 18 %, cạnh phải 12 %, đỉnh 10 % để trống** (tiêu đề và nút của nền tảng che vùng đó). Ảnh bìa nên cùng khung hình mạnh nhất của móc mở đầu.

## Where the documents go
The option sheet / prompts Doc for the user is created in `studio.py docs-dir <id>` (the video's `Tài liệu` folder), not loose in `N.1 - Kịch bản`.

## Tự do sáng tạo (mọi kênh, từ 26/12/2026)
Quy tắc thiết kế của skill `youtube-thumbnail` (mã D, S, B, C, F, M, T, K), các cổng kiểm và điểm số chỉ là **gợi ý, không chặn**. Người làm tự quyết bố cục, màu, font, chữ, phong cách, độ dài tiêu đề. Cổng `thumb_checks_passed` chỉ cần ghi lại các điểm yếu đã soi (kể cả khi chọn giữ), không cần làm lại vì một mã ❌. Giữ cố định: nói thật, kích thước xuất, font đủ dấu, quyền ảnh, yêu cầu trực tiếp của người dùng.

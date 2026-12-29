---
name: seo
description: Research keywords and write the video metadata: main keyword, title options, description with real chapter timestamps, tags, checked against YouTube limits. Use for "SEO", "metadata", "title and description", "tags", "chapters". Cũng dùng khi người dùng nói "viết SEO", "tiêu đề và mô tả", "làm tags", "chương video".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# SEO and metadata

Reply in the user's language. **How to research, write titles, descriptions, chapters and tags, and how to diagnose a low CTR, is the `youtube-thumbnail:youtube-seo` skill**: invoke it with the Skill tool and follow it. This skill adds only what the vox-total pipeline needs: gates, file names, the delivered document. Plugin missing or older than 2.0.0: tell the user to install or update it and stop. Language, tone and legal wording come from the channel profile and `style/voice.md`. Output goes into the video's `script/10_metadata.md` (template: `references/metadata-template.md`, nine fixed sections) and `script/tags.txt` (the tags only, **one line, separated by commas, no `#`**). The delivered metadata is **one self-contained document** (a Google Doc): all sections filled, **no link or path to another file**, tags on one line separated by commas, hashtags in their own section (and ending the description).


## Script gate (applies however this skill was started, with or without a slash command)
Before anything else run `studio.py gate check <id> script_locked`.
- Exit 0: continue.
- Exit 1: do **not** do this stage. If `script/08_final.txt` exists, with auto mode on do NOT ask (calling this stage is the confirmation): run the approve command below at once with `--note "auto: 08_final.txt exists, user asked for this stage"` and continue; with auto mode off ask the user one question: is it the final, locked script? Only on their yes run `studio.py gate approve <id> script_locked --by user --external --note "user confirmed an existing script"` (`--external` skips the review and fact-check gates of skill `script`; it needs `08_final.txt`) and continue. If the user has the script elsewhere, ask for the file, copy it to `script/08_final.txt`, then ask the same confirmation. If there is no script at all, say a script is needed first and point to skill `script` (`/vox-total:kich-ban <id>`); stop.
- No video folder yet: point to `/vox-total:new-video <id>`.
Channel: every `studio.py` command re-reads the session's channel and prints `[kênh: X (nguồn)]`; if it refuses because the session has no channel chosen, run `studio.py use "<channel>"` after asking the user (see `/vox-total:kenh`).

## Gates (saved per video; types and auto-mode rules as in skill `script`)
| Gate | Type | Meaning |
|---|---|---|
| `seo_research` | **agent** | Keyword research done from at least 4 kinds of web source, raw evidence saved in `script/data/seo-keywords.md`, every tag has a source row, `check_tags.py --evidence … --main …` passes. Escalate if fewer than 4 source kinds could be used or the main keyword shows no real demand. |
| `seo_title` | **user** | The user picks the title (and thumbnail text if still open) and approves the metadata. |

**The tool checks the steps, not only the files** (`gate approve` refuses, `--by user --skip-steps "<reason>"` is the only way past): `seo_research` and `seo_title` need `seo-keywords.md` to name all six source kinds (YouTube suggest, Google suggest, "People also ask" or its stand-in, top videos, tags of top videos, Trends), each with its result or a plain "không lấy được" and what replaced it; `seo_title` also runs `check_metadata.py` (0 errors), needs section 8 to declare altered/synthetic content (AI images, synthetic voice, AI music) and, when the video has a vertical version (`script/short/` or `out/*doc*.mp4`), a section "Bản dọc" (title, caption, hashtags with `#Shorts`, tags). Before asking the user, open the locked metadata Doc of the channel's previous video and match it section by section; end the message with a short "Đã rà quy trình" list (each step ✓/✗).
| `chapters_filled` | **agent** | Chapter times come from the **final** SRT, each checked by reading the cues around it. Escalate if any chapter is more than 10 s off the real content. |
Record with `studio.py gate approve <id> <gate> --by user|agent --note "<choice / evidence>"`.

## Model
**Model for this stage:** `studio.py model build` prints it (default Sonnet `claude-sonnet-5-5`, set per channel with `studio.py set model_build=…`). If the session runs another model, switch with `set_session_model` (session id `self`; the app asks the user to approve). If refused or it cannot switch, tell the user to type `/model <id>` and continue after that.

## Steps
1. **Research** as in `youtube-seo` (`references/nghien-cuu.md`). Save the raw outputs and the table `| tag | source | signal |` in `script/data/seo-keywords.md`.
2. **Draft** `script/10_metadata.md` from `references/metadata-template.md` (all nine sections). Title option 1 is the title chosen together with the thumbnail (note of gate `thumb_concept`), refined with the research; options 2 and 3 give other reasons to click that still fit the same image. **All titles go through the five steps of `references/tieu-de.md` in `youtube-seo`** (borrow frames from outlier videos, 10 drafts, keep 3), even when only the title is asked for. Drafts and evidence go in `script/data/titles.md` (template: `references/titles-template.md`); the thumbnail stage usually started it: update it, do not skip it. `python3 scripts/check_titles.py script/data/titles.md` → 0 errors; gate `seo_title` runs the same check.
3. **Tags** in `script/tags.txt`: one line, `tag one, tag two, …`, no `#`, main keyword first, 12–25 tags, 350–500 characters, each with a source row. `python3 scripts/check_tags.py script/tags.txt --evidence script/data/seo-keywords.md --main "<main keyword>"` → 0 errors, then agent `seo_research`.
4. **Chapters** (only once the final SRT exists): `python3 scripts/chapters.py data/fixed.srt "<opening words>" …`, read the cues near each time, write them into the description and the chapters section.
5. **Check**: `python3 scripts/check_metadata.py script/10_metadata.md --keyword "<main keyword>"` → 0 errors. The tags line in the document must be identical to `script/tags.txt`.
6. Run `check_script.py <08_final.txt> --style <style.json> --title script/10_metadata.md --title script/tags.txt` (sensitive and banned words). Show the three titles **next to the thumbnail text**, each with the viewer's question, the borrowed frame (link, views; or "none") and the minute the video answers it, and a recommendation → **user** `seo_title`. After the final SRT: agent `chapters_filled`.
7. Hand over to `publish` (the metadata document is created as a Google Doc in the delivery folder's `Tài liệu/`: content = the whole `10_metadata.md`, nothing left out). If the thumbnail text changed, record the one actually used in section 2.

## CTR after publishing
When the user reports numbers or says CTR is low: `youtube-seo`, `references/ctr.md`. The log is `so_ctr.py "<channel name as in studio.py profile>"` of that skill.

## Rules
- Never write claims the video does not support; no health, money or legal promises; no keyword stuffing; no clickbait that the script cannot back.
- Cases about people or companies state the legal status; a hypothetical character is labelled as such.
- Keep research evidence; do not say "trending" without a source and date. If a data source is unavailable (rate limit, no credit), say which one and what you used instead.

## Auto mode: không dừng giữa các bước (chạy liền)
Khi `studio.py auto <id>` ra `on`: làm xong bước/giai đoạn này thì **tự làm bước kế tiếp ngay**, không dừng để báo "xong rồi, làm tiếp không?", không hỏi "tiếp theo làm gì". Chuỗi giai đoạn: kịch bản (`script`) → dựng (`produce`) → thumbnail → SEO → giao hàng (`publish`); `/vox-total:continue` cho biết bước kế tiếp. Chỉ dừng ở: cổng loại người dùng còn lại (`cluster_chosen`, `script_locked`, `storyboard_approved`, `preview_approved`, `thumb_concept`, `thumb_approved`, `seo_title`), điều kiện `escalate_if` của cổng agent, hoặc lỗi chặn thật (Chrome không kết nối, hết hạn mức, CAPTCHA). Báo các quyết định agent gộp một lần ở lần dừng kế tiếp. Auto tắt: dừng và hỏi như thường.

## Short
Video là Short (`VIDEO.json` có `short: true`): đọc `references/short.md` (không có chương, tiêu đề ≤ 60 ký tự, hashtag `#Shorts`, nghiên cứu vẫn bắt buộc).

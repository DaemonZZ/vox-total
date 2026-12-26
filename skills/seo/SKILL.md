---
name: seo
description: Research keywords and write the video metadata: main keyword, title options, description with real chapter timestamps, tags, checked against YouTube limits. Use for "SEO", "metadata", "title and description", "tags", "chapters". Cũng dùng khi người dùng nói "viết SEO", "tiêu đề và mô tả", "làm tags", "chương video".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# SEO and metadata

Reply in the user's language. Language, tone and legal wording come from the channel profile and `style/voice.md`. Output goes into the video's `script/10_metadata.md` (template: `references/metadata-template.md`, nine fixed sections) and `script/tags.txt` (the tags only, **one line, separated by commas, no `#`**). The delivered metadata is **one self-contained document** (a Google Doc): all sections filled, **no link or path to another file**, tags on one line separated by commas, hashtags in their own section (and ending the description).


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
| `chapters_filled` | **agent** | Chapter times come from the **final** SRT, each checked by reading the cues around it. Escalate if any chapter is more than 10 s off the real content. |
Record with `studio.py gate approve <id> <gate> --by user|agent --note "<choice / evidence>"`.

## Model
**Model for this stage:** `studio.py model build` prints it (default Sonnet `claude-sonnet-5-5`, set per channel with `studio.py set model_build=…`). If the session runs another model, switch with `set_session_model` (session id `self`; the app asks the user to approve). If refused or it cannot switch, tell the user to type `/model <id>` and continue after that.

## Steps
1. **Research (mandatory, standard SEO)** (`references/research.md`): YouTube and Google autocomplete, "People also ask", top 10 results, tags of top videos, trend/demand data, from at least 4 kinds of source. Save the raw outputs and the table `| tag | source | signal |` in `script/data/seo-keywords.md`. Choose the main keyword by real demand the video fully serves; write down the gap. Never write tags or keywords from memory.
2. **Draft** the metadata from the template: main + secondary keywords, 3 title options, description, 12–25 tags. **Titles** (`references/packaging.md`, read it): option 1 is the title chosen together with the thumbnail (note of gate `thumb_concept`), refined with the research; options 2 and 3 give other reasons to click that still fit the same thumbnail. Pain + curiosity + specifics, main keyword in the first half, length is free (shorter reads better on phones), truthful, not repeating the thumbnail text. If no thumbnail exists yet, propose each title with its thumbnail text. Description: keyword and promise within the first 160 characters, bullet list of what the video covers, chapters, a note on what the video is not, fictional characters, legal status and data dates, sources (real publications, never local files), and **3–5 hashtags on the last line**. Fill all nine template sections (keywords, thumbnail text, title, description, chapters, hashtags, tags, upload settings, evidence table inline).
3. **Tags and hashtags**: tags are one line `tag one, tag two, …` (comma + space, no `#`), main keyword first, 12–25 tags, 350–500 characters; hashtags are separate: 3–5 words each starting with `#`, no spaces inside one, from the same research (prefer the video's topic and brand over generic ones); each tag comes from the research and has a source row. `scripts/check_tags.py script/tags.txt --evidence script/data/seo-keywords.md --main "<main keyword>"` → 0 errors, then agent `seo_research`. No competitor channel names, no misleading tags.
4. **Chapters** (only once the final SRT exists): list the chapter openers from the storyboard/script parts, then `python3 scripts/chapters.py data/fixed.srt "<opening words>" …` to get times; read the cues near each time; write them into the description and the chapters section.
5. **Check**: `python3 scripts/check_metadata.py script/10_metadata.md --keyword "<main keyword>"` → 0 errors (title length and keyword placement are only reviewed, never errors; it fails when a section is missing or empty, when the text points to a local file, when hashtags are missing or malformed, or when tags are not on one comma-separated line). The tags line in the document must be identical to `script/tags.txt`.
6. Run `check_script.py <08_final.txt> --style <style.json> --title script/10_metadata.md --title script/tags.txt` (sensitive and banned words in the metadata). Show the three titles **next to the thumbnail text**, each with its reason to click, and a recommendation → **user** `seo_title`. After the final SRT: agent `chapters_filled`.
7. Hand over to `publish` (the metadata document is created as a Google Doc in the delivery folder's `Tài liệu/`: content = the whole `10_metadata.md`, nothing left out). If the thumbnail text changed, record the one actually used in section 2.

## CTR after publishing
When the user reports numbers or says CTR is low: follow "After publishing" in `references/packaging.md`. Ask for impressions, CTR, average view duration and main traffic source before judging; log them in the channel's `ctr-log.md`.

## Rules
- Never write claims the video does not support; no health, money or legal promises; no keyword stuffing; no clickbait that the script cannot back.
- Cases about people or companies state the legal status; a hypothetical character is labelled as such.
- Keep research evidence; do not say "trending" without a source and date. If a data source is unavailable (rate limit, no credit), say which one and what you used instead.

## Auto mode: không dừng giữa các bước (chạy liền)
Khi `studio.py auto <id>` ra `on`: làm xong bước/giai đoạn này thì **tự làm bước kế tiếp ngay**, không dừng để báo "xong rồi, làm tiếp không?", không hỏi "tiếp theo làm gì". Chuỗi giai đoạn: kịch bản (`script`) → dựng (`produce`) → thumbnail → SEO → giao hàng (`publish`); `/vox-total:continue` cho biết bước kế tiếp. Chỉ dừng ở: cổng loại người dùng còn lại (`cluster_chosen`, `script_locked`, `storyboard_approved`, `preview_approved`, `thumb_concept`, `thumb_approved`, `seo_title`), điều kiện `escalate_if` của cổng agent, hoặc lỗi chặn thật (Chrome không kết nối, hết hạn mức, CAPTCHA). Báo các quyết định agent gộp một lần ở lần dừng kế tiếp. Auto tắt: dừng và hỏi như thường.

## Short
Video là Short (`VIDEO.json` có `short: true`): đọc `references/short.md` (không có chương, tiêu đề ≤ 60 ký tự, hashtag `#Shorts`, nghiên cứu vẫn bắt buộc).

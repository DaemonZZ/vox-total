---
name: script
description: Write a video script from an idea or a source video: keywords, clusters, outline, part-by-part drafting with an automatic style check, multi-round review, fact-check, final. Use for "write the script", "new video from this link", "script for topic X". Cũng dùng khi người dùng nói "viết kịch bản", "làm kịch bản", "clone video này", "kịch bản cho video 005".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# Script pipeline

Reply in the user's language. Everything channel-specific (voice, pronouns, banned words, sensitive-word table, sentence limits, past phrases) comes from the **channel style files**, never from this skill.

## Before any step
0. **Model for this stage:** `studio.py model script` prints it (default Opus `claude-opus-5-5`, set per channel with `studio.py set model_script=…`). If the session runs another model, switch with `set_session_model` (session id `self`; the app asks the user to approve). If refused or it cannot switch, tell the user to type `/model <id>` and continue after that. Reasoning effort for this stage: `studio.py model effort` (default `high`, per channel `studio.py set effort_script=…`); if the session runs at another level, switch with `set_session_effort` the same way.
1. `python3 ~/.vox-total/plugin/bin/studio.py status` → not set up: tell the user to run `/vox-total:setup`.
2. `python3 ~/.vox-total/plugin/bin/studio.py style-path` → prints the channel style folder, creating it from `profile-template/` if missing. It holds `style.json` (machine rules), `voice.md` (persona, tone, example moves) and `notebook.md` (log of phrases already used per video). Read `voice.md`, **every file listed by `studio.py style-ref list`** (the resolved paths of `style.json` → `style_refs`; skip when the handbook is switched off: `so_tay_van_phong` = tắt) (the channel's own handbooks: tone, sensitive-word table, past phrases, house rules; when they conflict with this skill, the channel files win), and the last 3 entries of `notebook.md` before drafting. If `style-path` prints a warning that `voice.md` is still the blank template and `style_refs` is empty, stop and ask the user where the channel's style lives (add the paths to `style_refs`) or fill `voice.md` together; never draft on a blank style.
3. Video folder from `studio.py progress <id>`; write artifacts into its `script/` folder using the names in `references/pipeline.md`.
4. Keep a short running log in `<video>/NOTES.md` (date, decision, what is pending).

## Library status (after gates)
Approving `cluster_chosen`, `script_locked`, `voice_ready`, `build_go` or `final_rendered` raises the video's status in the channel library (Chưa viết → Đang viết kịch bản → Đã tạo kịch bản → Đã có voice → Đang dựng → Đã dựng → Sẵn sàng đăng → Đã đăng; "Tạm dừng" only by hand: `studio.py library set <id> --status "Tạm dừng"`). A new video is added as "Chưa viết". With a CSV library the tool writes it. With a Google Sheet library (`library_sheet`) the command prints a line starting `THƯ VIỆN:` with JSON: **apply it with the Google Sheets connector right away** (read the header row, find columns by NAME not by letter, find the row whose `Mã` equals the video id, write only the cells in `ghi`, add the row if missing, never move the status backwards; when `ghi_them_neu_da_co_du_lieu` is listed, also fill those columns if the data already exists), then read it back. The status words are the sheet's own dropdown values; do not invent others.

## Confirmation gates (saved per video, two types)
`gates.json` lists every gate with a **type**:
- **user**: only the user decides (choose cluster, approve outline, lock script, …). Stop, ask, and after their explicit OK run `studio.py gate approve <id> <gate> --by user --note "<what they chose>"`.
- **agent**: the agent may decide alone when the gate's criteria are met (e.g. `part:N`: checker 0 errors, within ±15% of the syllable budget, follows the outline). Run `gate approve … --by agent --note "<evidence: counts, checker result>"`; a note is mandatory. If any `escalate_if` condition of the gate holds, treat it as a user gate: ask.
- **Auto mode is chosen per video**, asked once by `/vox-total:new-video` and saved in `VIDEO.json` (`studio.py auto <id>` shows it, `auto <id> on|off` changes it, e.g. when the user says "stop asking" or "ask me again"). **On**: do not ask the user about agent gates; decide, record with `--note`, keep going. Still ask at user gates, and at agent gates only when an `escalate_if` condition holds. **Off**: every gate needs the user; the tool refuses `--by agent`. If the choice was never made, the tool refuses `approve` until you ask.
- Before a step that depends on a gate: `studio.py gate check <id> <gate>` (exit 1 = not approved: decide or ask per type). `studio.py progress <id>` shows `cho_nguoi_dung_xac_nhan` and `agent_tu_quyet`. List: `gate list`; reopen: `gate reset`. A resumed session reads saved gates instead of asking again.
- Auto mode on: report the agent decisions in one short list when you reach the next user gate or the end of the stage (what, why), so the user can reopen any of them with `gate reset`.
- Gates in this skill: `auto_mode_choice`(user, answered at new-video), `cluster_chosen`(user), `outline_approved`(user; auto mode on: agent, escalates per `gates.json`), `part:N`(agent), `review_decision`(agent), `factcheck_passed`(agent), `script_locked`(user).

## Style check toggle (per channel)
`studio.py style-check` prints `on`/`off`; `style-check on|off` changes it (asked once in `/vox-total:setup`, gate `style_check_choice`). When off, skip the checker in step 5 and 8 and say so in the part report; voice rules in `voice.md` still apply.

## AI-signs check (dấu hiệu văn máy)
Catches sentence moulds that repeat too often, even sentence rhythm, and moulds carried over from the last 3 videos. **The main pass is in step 6**, on the merged text after the self-review fixes and before the independent round; step 5 only reads the list, step 8 re-scans. List and rules: `references/ai-signs.md`.
`python3 ~/.vox-total/plugin/skills/script/check_ai_signs.py <draft…> --style <style.json> [--video <id>]` prints REVIEW lines only and never blocks a gate, so it adds no question for the user: rewrite each one or write the reason it stays in the review file. The machine part follows the style-check toggle (or `style.json` → `ai_signs.enabled`); when it is off, the reviewer still does the reading part. Channel adjustments: `ai_signs.off`, `max`, `extra`. Never paste a script into an online AI detector.

## Retention check (per channel, off by default)
`studio.py retention-check` prints `on`/`off`; `retention-check on|off` changes it (asked once in `/vox-total:setup`). It is independent of the style check: a channel may have one without the other. When on:
- Thresholds and phrase lists live in `style.json` → `retention`; the channel edits them there.
- Step 4: the outline carries the beat block (`references/pipeline.md`, "Retention beats"). Check it with `check_retention.py --outline script/04_outline.md --style <style.json>`.
- Steps 5 and 8: run `python3 ~/.vox-total/plugin/skills/script/check_retention.py <draft…> --style <style.json> --outline script/04_outline.md [--planned-min N] [--srt data/fixed.srt]` together with `check_script.py`. Times are estimates (marked `~`) until there is a voice; say so when reporting them.
- `gate approve` runs the check itself and refuses `outline_approved`, `review_decision` (also when the independent review's `Giữ chân: X/10` is missing or below the threshold) and `script_locked` while an ERROR remains. Only the user can accept a failing script: `--by user --skip-retention "<reason>"`; never suggest it as the first way out.
- **Learning loop:** `style-path` prints the last 3 retention entries ("BÀI HỌC GIỮ CHÂN CẦN TRÁNH"); read them before step 3 and say in the outline how this video avoids each one. When the user gives Studio numbers of a published video: `studio.py retention <id> --avg-view-pct X --avg-view-sec Y --notes "…"`, and about 2 days after publishing, with the retention graph: `--drops 123,310,455` (the tool names the paragraph being read at each drop). Choose the channel first (`--channel`); video numbers repeat between channels.

## Entry paths
- **Idea** → `references/entry-idea.md`
- **Source video (URL)** → `references/entry-source.md`
- **Short độc lập** (`VIDEO.json` có `kieu_short: doc-lap`, tạo bằng `studio.py short new`) → `references/entry-short.md`
- **Clone nhanh** (video tạo bằng `new-video --clone`, bắt buộc có video gốc; bỏ bước 1–2) → `references/entry-clone.md`, with a **clone mode** asked there: `goc` (clone ý gốc) or `sua` (clone có sửa đổi hợp lý: kiểm chứng, bản địa hoá, gợi ý câu từ); stored by `studio.py clone <id> goc|sua`.

**Order is fixed: step 1 (keywords) comes before clusters, on both paths.** Both end at the same artifact: `02_clusters.md` (3–5 clusters, one recommended). **Stop: user picks a cluster and a length.**

## Steps (each [User] gate = stop and wait for an explicit OK)
| # | Step | Artifact | Gate |
|---|---|---|---|
| 0 | Source notes (source path only): chapters, claims that are wrong or exaggerated | `00_source_notes.md` | |
| 1 | Keywords (before clusters): 150–200 terms from autocomplete, top results, trend data | `01_keywords.md` | |
| 2 | Clusters | `02_clusters.md` | [User] choose |
| 3 | Style analysis: what to learn from the source or from top videos (structure, not sentences) | `03_style_analysis.md` | |
| 4 | Outline: lens, refrain, seeds planted/paid off, tone map, syllable budget, open questions | `04_outline.md` | [User; auto on: agent] approve outline + answer questions |
| 5 | Draft part by part (`p0.txt`…), run the checker after each | `pN.txt` | agent gate `part:N` (escalates per `gates.json`) |
| 6 | Merge + expert review rounds (score, concrete fixes), then the AI-signs pass, last round by an independent reviewer | `05_merged_v1.txt`, `06_review_vN.md`, `06_review_independent.md` | agent gate `review_decision` |
| 7 | Fact-check every number, case, law; record sources and legal status | `09_factcheck.md` | |
| 8 | Final | `08_final.txt` | [User] lock |

Detail for steps 4–8: `references/pipeline.md`. Review rubric: `references/review.md`. Fact-check rules: `references/factcheck.md`.

## Non-negotiable rules
- **Never copy source sentences.** Learn structure and ideas, write new sentences. The checker flags any 6-word overlap.
- **Localize** examples, people and numbers to the channel's audience from the first draft; mark invented characters as hypothetical ("suppose…").
- **Every number, case, date, law is verified** in step 7; cases state their legal status (convicted, settled without admission, ongoing, allegation).
- **No predictions, no investment/medical/legal advice** unless `style.json` explicitly allows it.
- **Sensitive words** use the replacement table in `style.json`; still say clearly what happened.
- **Calls to action** follow `style.json` → `cta`: `end_comment` (one comment question after the refrain is answered) and `soft_subscribe_after_opening` (`off`; `flexible` = one or two natural sentences inviting a subscribe, woven into the story near the end of the opening, wording free; `required`; with the retention check on it goes inside `retention.subscribe_window_sec` instead). Put both in the outline so the user approves them there.
- When the toggle is on, run the checker before showing any draft: `python3 ~/.vox-total/plugin/skills/script/check_script.py <draft> --style <style.json> [--source <source transcript>] [--notebook <notebook.md>] [--video <id>] [--title <title/description/tags file>]` (`--title` also checks those files against `sensitive` and `banned_words`; use it on `10_metadata.md` and `tags.txt`) (`--video` skips the notebook entry of the video being checked, so its own phrases are not flagged after lock; it is inferred from a `<id>/script/` path). Fix every ERROR; read every REVIEW line and decide.
- **Review document = a Google Doc** (never .txt/.md) when storage is Drive; local storage uses the backend's doc type. Create it after the outline, append each part right after it is approved, and send the link when asking the user to decide. Plain files are working copies only.
- **Where documents go: `studio.py docs-dir <id>`** prints (and creates) `<output folder of the video>/Tài liệu` (for a Short: `N.3 - Short <channel>/<id>/Tài liệu`). Every Google Doc/Sheet made for ONE video (cluster choice, outline, script for review, fact-check, storyboard/scene table, Flow prompts, thumbnail options, metadata) is created **inside that folder**, never loose in `N.1 - Kịch bản`, in `N.2`/`N.3` root or in the channel root. Name them `<id> - <loại>: <tiêu đề>` (e.g. `005 - Kịch bản: …`, `005 - Bảng cảnh`, `005 - Prompt Flow`); mark drafts in the title only with the status words `(chờ duyệt)` / `(ĐÃ CHỐT dd mm yyyy)`. `N.1 - Kịch bản` holds only channel-level documents (process, topic store, handbook, the library Sheet). If a document must be created before the video's output folder exists, `docs-dir` creates the folder first.
- **Gates are enforced by the tool.** `gate approve` refuses when the required files are missing or the previous gate is not approved (`cluster_chosen` needs 01 and 02; `outline_approved` needs 03 and 04; `part:N` needs `pN.txt` and part N-1 approved; `review_decision` needs `06_review_v1.md`, `06_review_v2.md` and `06_review_independent.md`; `factcheck_passed` needs `09_factcheck.md`; `script_locked` needs `08_final.txt`). Write the artifact first, approve each part right after writing it (never batch), and never approve a later gate to get around an earlier one.
- **Review needs at least 2 rounds**: score v1, apply fixes into v2, score v2 again; more rounds until the average rises by 0.1 or less. Rounds you score yourself are a self-review: the writer grading their own draft. So the last round is **independent**: a fresh subagent that gets only the merged text, the outline brief, the channel style files and `references/review.md`, never your earlier scores or fix lists (see `review.md`). Approve `review_decision` only after all agreed fixes are applied and the checker is re-run. When asking the user to lock, say which rounds were self-review and which was independent, with both averages.
- `studio.py progress` lists a step under `xong` only when its file exists and its lock gate is approved; `co_file_nhung_chua_chot` means the file exists but the user has not locked it yet.

## After lock
Append an entry to `notebook.md` (jokes invented, phrases used, user feedback, "avoid next time"), and update the channel handbooks in `style_refs` the way they ask (many channels keep their own post-lock checklist). If the video is a redo, replace the old notebook entry instead of adding a second one. Then hand over to skill `produce` (and `seo` for metadata).

## When a web or data provider fails
If a search/scrape provider runs out of credits or errors (e.g. Firecrawl), switch to the built-in web search/fetch and say so in the step's file; never skip the check or treat an unanswered lookup as verified.

## Auto mode: không dừng giữa các bước (chạy liền)
Khi `studio.py auto <id>` ra `on`: làm xong bước/giai đoạn này thì **tự làm bước kế tiếp ngay**, không dừng để báo "xong rồi, làm tiếp không?", không hỏi "tiếp theo làm gì". Chuỗi giai đoạn: kịch bản (`script`) → dựng (`produce`) → thumbnail → SEO → giao hàng (`publish`); `/vox-total:continue` cho biết bước kế tiếp. Chỉ dừng ở: cổng loại người dùng còn lại (`cluster_chosen`, `script_locked`, `storyboard_approved`, `preview_approved`, `thumb_concept`, `thumb_approved`, `seo_title`), điều kiện `escalate_if` của cổng agent, hoặc lỗi chặn thật (Chrome không kết nối, hết hạn mức, CAPTCHA). Báo các quyết định agent gộp một lần ở lần dừng kế tiếp. Auto tắt: dừng và hỏi như thường.

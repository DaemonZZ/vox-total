---
name: short
description: Make a Short (vertical 9:16, ≤ 59 s) for a channel's finished video. Default kind "độc lập": a separate video with its own new script (no quoting from the main video or its source), run through the same pipeline: script → produce → thumbnail → SEO → deliver. Optional kind "cắt đoạn": cut a small part of the finished main video. Logs in the separate Short library with a note about the main video; output goes to the channel's N.3 folder. Use for "làm short cho video 005", "dựng lại video ngắn độc lập". Cũng dùng khi người dùng nói "làm Short", "video dọc", "short từ video 005".
---

Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

# Short

Reply in the user's language. Two kinds, chosen with the command:
- **Độc lập (default): `studio.py short new <main>`** — a new, complete mini-video about one idea of the main video's topic. New script, new sentences, its own voice, pictures, thumbnail and SEO. **Nothing is quoted** from the main video's script or from its source video (the checker enforces it). Runs through the normal skills with the Short rules below.
- **Cắt đoạn: `studio.py short cut <main> --start --end`** — only when the user asks to cut a part out of the finished video (see the last section).

## Standard frame and where things live (both kinds)
- 1080×1920 (9:16), 30 fps, H.264 + AAC 48 kHz, -14 LUFS, **20–59 s** (about 200–230 syllables at the channel's voice speed; measure the real voice, cut the script if it passes 59 s).
- Safe zone for Shorts/Reels/TikTok: keep the bottom 18 %, the right 12 % and the top 10 % free of captions and key picture content. Captions burned in, large, ≤ 6 words at a time.
- Working folder `<work_dir>/<channel>/<main>-S<k>/` (`005-S1`; several Shorts per video). Delivery `<channel folder>/<N>.3 - Short <channel>/<main>-S<k>/` (`studio.py short plan <main>` prints the base): `<id>_<Channel>_short.mp4`, `<id>_<Channel>.<locale>.srt`, portrait thumbnails, `Tài liệu/` (metadata, tags).
- **Separate library** (not the main video library, same level as it): Google Sheet `00 Thư viện Short <channel>` in the channel folder (CSV `Thư viện Short <channel>.csv` when the channel has no Sheet). Columns: Thứ tự, Mã Short, **Kiểu** (Độc lập / Cắt đoạn), **Video chính, Tên video chính, Link video chính**, Tiêu đề Short, Đoạn lấy, Thời lượng (giây), Trạng thái (the same 9 statuses as the main library), Video output, Ngày đăng, Link Short, **Ghi chú video chính**, Ghi chú. The tool fills the main-video columns and the note when the Short is created and moves the status up at each gate; "Đã đăng" only with `--by user`.

## Pipeline for a Short độc lập (same gates as the main video; Short differences in bold)
1. **Create**: ask auto mode once, then `studio.py short new <main> --chinh-title "<main title>" [--chinh-link <link of the main video or its folder>] [--goc "<angle>"] --auto on|off`. The tool makes the video folder `<main>-S<k>`, copies the main video's reference material into `data/chinh/` (final script, fact-check, SEO keywords, source transcript; from the working folder or from the packed source when the main video was already delivered and cleaned), writes `script/02_goc.md` and the library row. Choose the visual style with `studio.py style use lemo-hon-hop --video <id>` (the only style that renders vertical today).
2. **Script** (skill `script`, `references/entry-short.md`): choose ONE angle → `cluster_chosen`; style analysis + outline → `outline_approved`; one part `p0.txt`; review ≥ 2 rounds; fact-check; final → `script_locked`. No keyword/cluster research step (SEO research comes later).
3. **Produce** (skill `produce`, `references/short.md`): voice → storyboard (vertical) → assets → scenes rendered 1080×1920 → audio mix → `studio.py short burn <id>` (captions, logo, loudness, 1080×1920 check) → preview → final. `build_go` rule as in the main video.
4. **Thumbnail** (skill `thumbnail`): **portrait only**, `thumbnail_portrait_text.png` and `_notext.png`; no landscape.
5. **SEO** (skill `seo`, `references/short.md`): research is still mandatory, with sources; **no chapters** (`chapters_filled` is not asked for a Short); title ≤ 60 characters; description links to the main video; hashtags with `#Shorts`.
6. **Deliver** (skill `publish`): `studio.py finish <id> --title "<Short title>"` or `export` as usual; files go to the `N.3` folder, the Short library row becomes "Sẵn sàng đăng". Clean-up and "Đã đăng" follow the same rules as the main video.
7. Gates, auto mode, run-through between stages: exactly as in skill `script` ("Auto mode: không dừng giữa các bước"); `studio.py progress <id>` shows the next step.

## Library with a Google Sheet
When the channel has `short_library_sheet`, the tool prints `THƯ VIỆN SHORT: {json}`; write that row with the Sheets tools (find the row by "Mã Short", columns by name in row 1, status never goes backwards). First Short of a channel with a Sheet library and no `short_library_sheet`: `studio.py short-library init` writes the CSV; upload it as a Google Sheet named `00 Thư viện Short <channel>` into the channel folder (Drive `create_file`, CSV converted to a spreadsheet), format the header row (bold, frozen), then `studio.py set short_library_sheet=<ID>`. Report the Sheet link.

## Rules
- Independent means independent: no sentence, joke or example copied from the main script or its source (`check_script.py --source data/chinh/khong_trich.txt` must show 0 overlap errors). Facts may be the same; the wording, structure and hook are new. Every figure is re-verified.
- Never mention the user's account, e-mail or private paths in anything that leaves the machine.
- Report: the angle, the length, the delivery folder, the library row, and what remains for the user (posting).

## Kind "cắt đoạn" (only on request)
`studio.py short cut <main> --start mm:ss --end mm:ss --chinh-title "<…>" --auto on|off` takes the part from the finished main video and its final SRT (both ends snapped to sentence boundaries), then: approve `short_doan` (user; agent with auto on) → write `metadata.md`/`tags.txt` → `studio.py short render <id> [--layout blur|crop --focus 0..1 --words 6 --size 68]` and look at three frames → `short_rendered` (agent) → send `out/short.mp4` → `short_preview` (user) → `studio.py short finish <id> --title "<…>"` (copies into `N.3`, byte-checks, library "Sẵn sàng đăng", working folder to the Trash; `--keep` to keep it). Layout `blur` = full-width picture over a blurred zoom; `crop` = real 9:16 crop around a focus point.

---
name: publish
description: Deliver the finished video: copy final files to the channel's storage (Drive or local) without overwriting, verify byte equality, update the channel library, pack the source and clean the working folder. Use for "export", "deliver", "upload to Drive", "clean up", "archive video 003". Cũng dùng khi người dùng nói "giao hàng", "xuất lên Drive", "dọn thư mục", "video 001 đã đăng".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# Publish (deliver and close out)

Reply in the user's language. Two folders exist per video: the **working folder** (`work_dir`, local, heavy) and the **delivery folder** (`<storage_dir>/<channel>/<id>/`, Drive-synced or local). Nothing in the working folder is the only copy of a deliverable once this skill finishes.


## Script gate (applies however this skill was started, with or without a slash command)
Before anything else run `studio.py gate check <id> script_locked`.
- Exit 0: continue.
- Exit 1: do **not** do this stage. If `script/08_final.txt` exists, with auto mode on do NOT ask (calling this stage is the confirmation): run the approve command below at once with `--note "auto: 08_final.txt exists, user asked for this stage"` and continue; with auto mode off ask the user one question: is it the final, locked script? Only on their yes run `studio.py gate approve <id> script_locked --by user --external --note "user confirmed an existing script"` (`--external` skips the review and fact-check gates of skill `script`; it needs `08_final.txt`) and continue. If the user has the script elsewhere, ask for the file, copy it to `script/08_final.txt`, then ask the same confirmation. If there is no script at all, say a script is needed first and point to skill `script` (`/vox-total:kich-ban <id>`); stop.
- No video folder yet: point to `/vox-total:new-video <id>`.
Channel: every `studio.py` command re-reads the session's channel and prints `[kênh: X (nguồn)]`; if it refuses because the session has no channel chosen, run `studio.py use "<channel>"` after asking the user (see `/vox-total:kenh`).

## Gates (saved per video; types and auto-mode rules as in skill `script`)
| Gate | Type | Meaning |
|---|---|---|
| `export_verified` | **agent** | Every deliverable is in the delivery folder and byte-identical to its source. Escalate if a file with the same name but different content already exists. |
| `publish_ok` | **user** (auto mode on: **agent**, `--by agent --note "<size, n files, export_verified approved>"`) | The user agrees to pack the source and move the working folder to the Trash. |
Record with `studio.py gate approve <id> <gate> --by user|agent --note "<evidence>"`.

## Model
**Model for this stage:** `studio.py model build` prints it (default Sonnet `claude-sonnet-5-5`, set per channel with `studio.py set model_build=…`). If the session runs another model, switch with `set_session_model` (session id `self`; the app asks the user to approve). If refused or it cannot switch, tell the user to type `/model <id>` and continue after that.

## Library status (after gates)
Approving `cluster_chosen`, `script_locked`, `voice_ready`, `build_go` or `final_rendered` raises the video's status in the channel library (Chưa viết → Đang viết kịch bản → Đã tạo kịch bản → Đã có voice → Đang dựng → Đã dựng → Sẵn sàng đăng → Đã đăng; "Tạm dừng" only by hand: `studio.py library set <id> --status "Tạm dừng"`). A new video is added as "Chưa viết". With a CSV library the tool writes it. With a Google Sheet library (`library_sheet`) the command prints a line starting `THƯ VIỆN:` with JSON: **apply it with the Google Sheets connector right away** (read the header row, find columns by NAME not by letter, find the row whose `Mã` equals the video id, write only the cells in `ghi`, add the row if missing, never move the status backwards; when `ghi_them_neu_da_co_du_lieu` is listed, also fill those columns if the data already exists), then read it back. The status words are the sheet's own dropdown values; do not invent others.

## Steps
1. **Precheck**: gates `thumb_approved`, `seo_title`, `chapters_filled`, `final_rendered` are approved (`studio.py gate check`). If one is missing, go back to its skill.
2. **Export in one command**: `studio.py finish <id> --title "<final title>" [--keyword …] [--minutes …]`. It copies into `<N>.1 - Video <channel>/<id>/`: `<id>_<Channel>_1080p.mp4`, `<id>_<Channel>.vi_VN.srt` (locale name platforms accept; `subtitle_locale` overrides), `<id>_thumbnail_*.png`, and under `Tài liệu/` the `credits.csv` (on local storage also the metadata `.md`; on Drive the metadata is the Doc from step 3) (also creates empty `Ảnh/` and `music/`). It refuses to overwrite a different file (exit 1; ask the user), approves `export_verified` itself when every file matches (note = n files), and writes the library row with status `ready`. `studio.py export <id>` alone only copies.
3. **Metadata as ONE document (required)**: create a Google Doc named `<id> - Metadata: <title>` in the delivery folder's `Tài liệu/` with the **entire** content of `script/10_metadata.md` (all nine sections: keywords, thumbnail text, titles, description with chapters and sources, chapters, hashtags, tags, upload settings, evidence table). The document must stand alone: **no link or path to another file**, tags on one line separated by commas, hashtags present. Re-run `check_metadata.py` before creating it. `export`/`finish` do not copy a separate tags file. Only a channel with local storage and no Docs connector keeps the `.md` copy instead. If the channel already has a library Google Sheet (`library_sheet` in the profile, e.g. Não Sầu Riêng), `finish` / `library set` do not write it: they print the row to update (`ghi`: column → value, matched on the Mã column). Apply it with the Google Sheets connector (read the row by Mã, update only those cells, add a row at the bottom if the video is not there), then read it back to check. Otherwise the library is the CSV named in `library_path` (default `<N> - <channel>/Thư viện <channel>.csv`, created by setup with a sample row); `finish` already updated it, and Google Drive for desktop makes it open as a Sheet. Other fields: `studio.py library set <id> --keyword … --minutes … --note …`.
4. **Show, don't point**: send the final preview/thumbnail files in the reply and list what is in the delivery folder.
5. **Clean-up (needs the user only when auto mode is off; auto mode on: run `archive` dry run, check `export_verified` is approved, approve `publish_ok --by agent`, then `archive --yes` without asking; the Trash keeps it recoverable)**: `studio.py archive <id>` (dry run: size, file count). Show it and ask → `publish_ok` (**user**). Then `studio.py archive <id> --yes`: packs the source (script, timings, scenes, assets, thumbnails, notes; not the rebuildable chunks, audio, shots, masters) to `<delivery>/Tài liệu/<id>_nguon-dung.tar.gz` and moves the working folder to the Trash (the temporary `data/assets.csv` is dropped, everything else of the working folder is cleared with it). The Trash is emptied by the user. It refuses without both gates. To work on the video again: `studio.py restore <id>`, then re-render.
6. **Notebook**: append the entry to the channel's `style/notebook.md` if skill `script` did not already; log the final state in the library.
7. **Published?** `studio.py library set <id> --status "Đã đăng" --url <link> --by user` **only when the user says it was posted**; the tool refuses `--by agent` for this status. After posting, the user may rename the delivery folder to `<id>-đã đăng`; the tool finds it under either name.

## Rules
- Never overwrite or delete a delivered file without asking; never trash anything other than the working folder through the tool.
- Do not mention the user's account, e-mail or private paths in anything that leaves the machine.
- Report: files delivered, sizes, freed space, what remains for the user (posting, rights clearance for assets listed in `credits.csv`, publishing the video).

## Auto mode: không dừng giữa các bước (chạy liền)
Khi `studio.py auto <id>` ra `on`: làm xong bước/giai đoạn này thì **tự làm bước kế tiếp ngay**, không dừng để báo "xong rồi, làm tiếp không?", không hỏi "tiếp theo làm gì". Chuỗi giai đoạn: kịch bản (`script`) → dựng (`produce`) → thumbnail → SEO → giao hàng (`publish`); `/vox-total:continue` cho biết bước kế tiếp. Chỉ dừng ở: cổng loại người dùng còn lại (`cluster_chosen`, `script_locked`, `storyboard_approved`, `preview_approved`, `thumb_concept`, `thumb_approved`, `seo_title`), điều kiện `escalate_if` của cổng agent, hoặc lỗi chặn thật (Chrome không kết nối, hết hạn mức, CAPTCHA). Báo các quyết định agent gộp một lần ở lần dừng kế tiếp. Auto tắt: dừng và hỏi như thường.

## Short
Video là Short (`VIDEO.json` có `short: true`): `export`/`finish` tự chép vào thư mục `N.3 - Short <kênh>/<mã>-S<k>` (file `<id>_<Kênh>_short.mp4`, chỉ ảnh bìa dọc) và ghi vào **thư viện Short** (không phải thư viện video chính); còn lại như trên.

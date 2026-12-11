---
name: publish
description: Deliver the finished video: copy final files to the channel's storage (Drive or local) without overwriting, verify byte equality, update the channel library, pack the source and clean the working folder. Use for "export", "deliver", "upload to Drive", "clean up", "archive video 003".
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).


# Publish (deliver and close out)

Reply in the user's language. Two folders exist per video: the **working folder** (`work_dir`, local, heavy) and the **delivery folder** (`<storage_dir>/<channel>/<id>/`, Drive-synced or local). Nothing in the working folder is the only copy of a deliverable once this skill finishes.

## Gates (saved per video; types and auto-mode rules as in skill `script`)
| Gate | Type | Meaning |
|---|---|---|
| `export_verified` | **agent** | Every deliverable is in the delivery folder and byte-identical to its source. Escalate if a file with the same name but different content already exists. |
| `publish_ok` | **user** | The user agrees to pack the source and move the working folder to the Trash. |
Record with `studio.py gate approve <id> <gate> --by user|agent --note "<evidence>"`.

## Steps
1. **Precheck**: gates `thumb_approved`, `seo_title`, `chapters_filled`, `final_rendered` are approved (`studio.py gate check`). If one is missing, go back to its skill.
2. **Export**: `studio.py export <id>`. It copies, with standard names, `<id>_<channel>.mp4` (the 1080p final), the SRT as `<id>_<channel>.<lang>_<COUNTRY>.srt` (the locale name platforms accept; `subtitle_locale` in the profile overrides the default, e.g. `vi_VN`), every `thumbnail_*.png`, the metadata and tags. It refuses to overwrite a different file (exit 1; ask the user) and prints `all_match`. Only when `all_match` is true: `gate approve … export_verified --by agent --note "<n files, all match>"`.
3. **Metadata as a document**: if the user has a Google Docs/Sheets connector, create the metadata document in the delivery folder and update the channel's tracking sheet; otherwise the `.md` copy is the deliverable. Update the library: `studio.py library set <id> --status ready --title "<final title>"`.
4. **Show, don't point**: send the final preview/thumbnail files in the reply and list what is in the delivery folder.
5. **Clean-up (needs the user)**: `studio.py archive <id>` (dry run: size, file count). Show it and ask → `publish_ok` (**user**). Then `studio.py archive <id> --yes`: packs the source (script, timings, scenes, assets, thumbnails, notes; not the rebuildable chunks, audio, shots, masters) to `<delivery>/source/<id>_source.tar.gz` and moves the working folder to the Trash. The Trash is emptied by the user. It refuses without both gates. To work on the video again: `studio.py restore <id>`, then re-render.
6. **Notebook**: append the entry to the channel's `style/notebook.md` if skill `script` did not already; log the final state in the library.
7. **Published?** `studio.py library set <id> --status published --url <link> --by user` **only when the user says it was posted**; the tool refuses `--by agent` for this status.

## Rules
- Never overwrite or delete a delivered file without asking; never trash anything other than the working folder through the tool.
- Do not mention the user's account, e-mail or private paths in anything that leaves the machine.
- Report: files delivered, sizes, freed space, what remains for the user (posting, rights clearance for assets listed in `credits.csv`, publishing the video).

# Entry: source video

1. **Get the transcript.** Prefer the video's own subtitles (any language, auto captions are fine); fall back to downloading the audio and running ASR. Save raw text as `data/source_transcript.txt` (per-minute lines). Auto captions mangle proper names: fix them in notes, not in the raw file.
2. **Source notes** (`00_source_notes.md`): source, channel, length, views, date, language; a chapter table (time range, chapter, main idea); a list of **claims that are wrong, exaggerated or need checking** (with the correct figure and where to verify); what to leave out (long interviews, local detail the audience does not know, unsourced accusations); what to keep in tone and what not.
3. **Clone mode (auto mode on: do NOT ask, use `goc` and record it with `studio.py clone <id> goc`, unless the user's request asked for corrections (`sua`); auto mode off: ask the user, AskUserQuestion; record it with `studio.py clone <id> goc|sua`).** Asked right after the source notes, before clusters:
   - **`goc` — clone ý gốc.** Keep the source's idea, order of beats, examples and figures. Only the sentences are new (checker overlap rules still apply) and the voice follows the channel. Nothing is silently "improved": a claim in the source that fails verification in step 7 is **not changed on my own**; list it for the user (keep with "theo video gốc", fix, or drop) and apply their choice. Credit the source in the description.
   - **`sua` — clone có sửa đổi hợp lý.** Same main idea and skeleton, but three upgrades, all visible to the user:
     a. **Kiểm chứng trước khi viết:** verify every claim of the source notes list before drafting; the table in `00_source_notes.md` gets the correct figure, the source and a verdict (giữ / sửa / bỏ). Wrong or unverifiable claims never enter the outline.
     b. **Bản địa hoá:** replace foreign examples, currencies, institutions and people with ones the channel's audience knows; keep the logic of the example. Invented people are labelled hypothetical.
     c. **Gợi ý câu từ:** in the outline offer 2–3 options for the opening line, the refrain, and each transition between parts; the user picks at `outline_approved`.
     The outline must contain the section **"Thay đổi so với bản gốc"**: table of item · bản gốc · bản sửa · lý do (every a/b/c change).
   - Default recommendation when the user is unsure: `sua`.
4. Then keywords and clusters as in `entry-idea.md`, but clusters keep the source's strongest idea and re-frame it for the channel's audience.
5. **Never reuse source sentences.** Learn the structure (what opens, what order, where the turn is). The checker compares the draft against `data/source_transcript.txt`.
6. Credit: put the source link in the video description when the structure follows it closely.

# Entry: source video

1. **Get the transcript.** Prefer the video's own subtitles (any language, auto captions are fine); fall back to downloading the audio and running ASR. Save raw text as `data/source_transcript.txt` (per-minute lines). Auto captions mangle proper names: fix them in notes, not in the raw file.
2. **Source notes** (`00_source_notes.md`): source, channel, length, views, date, language; a chapter table (time range, chapter, main idea); a list of **claims that are wrong, exaggerated or need checking** (with the correct figure and where to verify); what to leave out (long interviews, local detail the audience does not know, unsourced accusations); what to keep in tone and what not.
3. Then keywords and clusters as in `entry-idea.md`, but clusters keep the source's strongest idea and re-frame it for the channel's audience.
4. **Never reuse source sentences.** Learn the structure (what opens, what order, where the turn is). The checker compares the draft against `data/source_transcript.txt`.
5. Credit: put the source link in the video description when the structure follows it closely.

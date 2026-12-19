# Keyword research (mandatory, evidence-based)

Tags, title, description and keywords are never written from memory. Research first on the web, save the raw evidence, then derive everything from it. Evidence file: `script/data/seo-keywords.md` (raw lists per source + the table "Tag → source"). If a source cannot be reached (rate limit, no credit, blocked), say which one and what replaced it; never mark a lookup as done when it was not.

## Sources (use at least 4 different kinds; the checker counts them)
1. **YouTube autocomplete**: each seed, plus seed + a, b, c… (alphabet) and the question forms (what is / why / how / vs). Record rank in brackets and the date.
2. **Google autocomplete + "Related searches"** for the same seeds.
3. **"People also ask" / "Mọi người cũng hỏi"** on Google for the main keyword: questions the video should answer (use them in description and chapters).
4. **Top 10 YouTube results** for the main keyword: title, channel, views, age, length, what they miss, **and their thumbnails** (`so_canh.py` of the youtube-thumbnail skill makes the table and the picture): which images and title patterns repeat, which angle nobody uses. Views also reflect channel size, so a small channel with many views tells more than a big one. A gap = a question people type that none answers well.
5. **Tags of top videos**: read the tags of 10–45 relevant videos (page source `keywords` meta, a tag tool); count recurring ones.
6. **Demand and trend**: Google Trends filtered to YouTube Search (or a keyword tool such as vidIQ, TubeBuddy, Ahrefs, Semrush, Keyword Planner when available): relative interest and rising queries. Never call a topic "trending" without source and date.
7. Optional: viewer comments of the top videos, forum and social questions (Reddit, Facebook groups, Quora) for the real wording viewers use; the channel's own analytics when the user can share them.

## Procedure
1. **Seeds**: 3–5 terms a viewer would type (core phrase, "what is / why / how" forms, local-market form, news hook), in the channel's language and the viewer's spelling (with and without diacritics when people type both).
2. Run sources 1–7, saving raw output under its own heading in the evidence file (date, query, platform).
3. **Score** every candidate in a table: demand signal (autocomplete rank, trend, volume), competition (strength of the top 10), fit (does this video fully answer it). Drop what the video will not serve (advice-seeking, other senses of the word, competitor channel names).
4. **Decide**: main keyword (highest real demand that the video fully serves), 3–6 secondary keywords, the gap statement, and what was unavailable.
5. **Tags** (12–25, 350–500 characters used): main keyword first, then secondary keywords, long-tail questions, closely related topics, the names/entities that really appear in the video, a few broad category tags, common spelling variants. Tags are written as **one comma-separated line, no `#`**; hashtags (3–5, from the same research) are a separate field. Every tag gets a row `| tag | source | signal |` in the evidence file (`source` = where you saw it: "YouTube autocomplete #3 (13/12)", "tags of top video X", "PAA"…).
6. Run `scripts/check_tags.py script/tags.txt --evidence script/data/seo-keywords.md --main "<main keyword>"` until 0 errors; then record gate `seo_research`.
7. Copy the evidence table and the conclusion into the metadata document too (it must not point to this file). Save a one-page conclusion at the top of the evidence file: main, secondary, tags, gap, sources used and not available.

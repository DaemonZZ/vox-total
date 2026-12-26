# Packaging: title and thumbnail as one pair (CTR)

Viewers decide from the thumbnail and the title together. Both are designed **before drawing**, in the thumbnail stage, and the SEO stage only refines them. The design rules themselves are in the `youtube-thumbnail` skill (group D in `quy-tac.md`, `tieu-de.md` §5); this file says what vox-total adds.

## Before the options
1. Main keyword: from `script/data/seo-keywords.md`; if research has not been done, do step 1 of skill `seo` now (it only needs the locked script). Do not choose options with a guessed keyword.
2. Rivals: `so_canh.py` of the youtube-thumbnail skill (command in its SKILL.md, step 1), output in `thumb/doi-thu/`. Look at the picture.
3. The channel's CTR log: `<studio.py style-path>/ctr-log.md`. Missing: create it from the table below. The channel's YouTube URL is on its first line; ask the user once if it is unknown.

## Title ideas for CTR (suggestions only, nothing here blocks a title; free creativity since 26/12/2026)
- Length is free; shorter titles read better on phones, but a longer one is fine when the idea needs it. The first ~45 characters must carry the keyword **and** a reason to click.
- **Clear before clever:** from the title alone a stranger can say what the whole video is about (not one detail of it). Full, plain sentence; the striking fact goes on the thumbnail. The thumbnail text must also make sense on its own: who or what, and what happened.
- The three title options use three **different reasons to click** (e.g. money lost, a paradox, what it means for the viewer), not three wordings of one.
- Not more than half of the meaningful words on the thumbnail may repeat in the title.
- No table-of-contents titles ("History of X", "X: the journey from A to B") and no little-known term in first place when autocomplete shows nobody searches it.
- Compare with the titles in `doi_thu.md`: if ours could be swapped with one of them unnoticed, find another angle.
- **Still fixed:** true first: the video must answer what the pair promises. YouTube names high CTR with low average view duration as a sign of clickbait and shows such videos less.

## After publishing: the CTR log
When the user gives numbers (or the YouTube connector works), append a row. Never fill a number nobody gave.

```
Channel: <URL>
| date read | id | days since publish | impressions | CTR % | avg view duration | main traffic source | reason to click (D1) | thumbnail / title used | lesson |
|---|---|---|---|---|---|---|---|---|---|
```
Reading it (YouTube Help, "Impressions & click-through-rate FAQs"):
- Half of all channels and videos have a CTR between 2 % and 10 %; new videos and those under 100 views swing much wider. With few impressions say "not enough data", not "the thumbnail failed".
- Compare a video with the same channel's other videos from the **same traffic source**; CTR drops naturally when Home shows the video to more people.
- Low impressions with a normal CTR is not a thumbnail problem: look at topic demand, retention and the channel's size.
- Low CTR with enough impressions: change the pair (idea first, not colours), one change at a time, and log the date.

## Testing two pairs (optional)
YouTube Studio on desktop can A/B test up to 3 titles and/or thumbnails on one long video (not Shorts), needs advanced features enabled, takes up to two weeks, and picks the winner by **watch time**, not CTR. Offer it when the video gets steady impressions; variants must differ clearly in idea. On request draw the second chosen option as `thumb/thumbnail_landscape_text_B.png` (delivered with the others). YouTube suggests starting with older videos.

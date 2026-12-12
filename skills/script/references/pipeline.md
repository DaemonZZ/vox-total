# Pipeline detail

Artifact names (inside `<video>/script/`):
`00_source_notes.md` · `01_keywords.md` · `02_clusters.md` · `03_style_analysis.md` · `04_outline.md` · `p0.txt…pN.txt` · `05_merged_v1.txt` · `06_review_v1.md` · `07_merged_v2.txt` … · `06_review_independent.md` · `09_factcheck.md` · `08_final.txt`. Keep every merged version (`v1/`, `v2/` folders) so a round can be diffed.

## Step 4: outline (the plan the user approves)
Write, in this order:
1. **Brief**: working title, central question, the promise made in the opening, audience (age, what they already know), target length.
2. **Lens**: one everyday metaphor carried through the whole video, with a fixed vocabulary list so wording stays consistent.
3. **Refrain**: one question returned to 3 times (end of opening, mid-point stop, before the end); the ending answers it.
4. **Seeds**: items planted early and paid off later (a hook fact, a hypothetical character, a current news item). Table: seed, planted in, paid in.
5. **Tone map**: per part, funny / calming / serious. Parts about real victims are serious, no jokes, with one explicit sentence that changes the tone.
6. **Parts**: for each, the goal, 3–6 beats, the facts needed, and a **syllable budget**. Speaking rate: ~4,000 syllables ≈ 16 min at the channel's voice speed (calibrate on the first finished video).
7. **Calls to action** from `style.json` → `cta`: the closing comment question, and, when `soft_subscribe_after_opening` is `flexible` or `required`, where the soft subscribe line sits (end of the opening, before the refrain) and its idea in a few words.
8. **Open questions** for the user, numbered Q1…Qn, each with a recommended answer.
9. **Do not overlap**: topics other videos of the channel cover; call back in one sentence, never re-teach.
10. **Clone only (`studio.py clone <id>` prints `goc` or `sua`):** `goc` → a short table "điểm giữ nguyên từ bản gốc" and the list of source claims still to verify; `sua` → the section "Thay đổi so với bản gốc" (item · bản gốc · bản sửa · lý do) and the wording options for the opening, refrain and transitions.

## Step 5: drafting
- One part at a time. After each: syllable count vs budget (running total), checker output, list of facts "to verify in step 7", the jokes used.
- Opening: highest-stakes concrete scene first, then the promise and the refrain. Ending: answer the refrain, retell the video in a few sentences, one comment question as the call to action. A soft subscribe line belongs only at the end of the opening and only when `style.json` → `cta` asks for it; keep it to one or two sentences in the story's own voice, never a stock "like and subscribe".
- Every paragraph has at least one conversational sentence. No two consecutive paragraphs open the same way.
- Read-aloud test: if a sentence needs a breath in the middle of a clause, split or rejoin it.

## Step 6: review
See `review.md`. Each round produces a numbered list of changes with paragraph numbers; apply, re-run the checker, keep the old version, log the score. The last round is independent (`06_review_independent.md`), run by a fresh subagent.

## Step 8: lock
Copy the last merged version to `08_final.txt`, run the checker once more on the whole text (0 errors), append the notebook entry, tell the user the syllable count and estimated runtime.

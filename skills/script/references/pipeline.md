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
7. **Calls to action** from `style.json` → `cta`: the closing comment question, and, when `soft_subscribe_after_opening` is `flexible` or `required`, where the soft subscribe line sits (end of the opening, before the refrain; with retention on, inside `subscribe_window_sec`) and its idea in a few words.
8. **Open questions** for the user, numbered Q1…Qn, each with a recommended answer.
9. **Do not overlap**: topics other videos of the channel cover; call back in one sentence, never re-teach.
10. **Clone only (`studio.py clone <id>` prints `goc` or `sua`):** `goc` → a short table "điểm giữ nguyên từ bản gốc" and the list of source claims still to verify; `sua` → the section "Thay đổi so với bản gốc" (item · bản gốc · bản sửa · lý do) and the wording options for the opening, refrain and transitions.

### Retention beats (only when `studio.py retention-check` prints `on`; skip for Shorts)
The outline also carries the block in `templates/nhip-giu-chan.md`. All of it is required; `outline_approved` is refused while something is missing.
- **Beat table ("Bảng nhịp")**: print the frame for the planned length with `check_retention.py --plan <minutes> --style <style.json>` and fill it. 12–14 minutes is the default length; outside that the minute marks stretch or shrink with the length (the hook and the 2–3 minute number rhythm do not).
- **"Từng đoạn"**: one line per paragraph: one scene, one number, one question that leads into the next paragraph.
- **Telling order**: one concrete family or character first, statistics second to compare.
- **One metaphor for the whole video** (`[VÍ VON]`, it replaces the Lens of item 2), always with the sentence that says the amount plainly (`[NÓI THẲNG]`). "Không dùng" is a valid choice.
- **Labels** `[CÂU HỎI CHÍNH]`, `[TRẢ LỜI MỘT PHẦN]`, `[CHỪA LẠI]`, `[MỜI ĐĂNG KÝ]` (unless `cta.soft_subscribe_after_opening` is `off`), `[ĐÁP ÁN]`, with the planned time `@m:ss` and the words the checker will look for after `::`. Choose words specific to that one sentence; a common word matches too early and hides a late answer. Read the matched sentence in the `MỐC` lines.
- The main answer comes early; the rest of the video holds what was kept back: why, the exception, the most surprising result. An opening riddle or scene must be the main question itself, not a side puzzle.

## Step 5: drafting
- One part at a time. After each: syllable count vs budget (running total), checker output, list of facts "to verify in step 7", the jokes used.
- Opening: highest-stakes concrete scene first, then the promise and the refrain. Ending: answer the refrain, retell the video in a few sentences, one comment question as the call to action. A soft subscribe line belongs only at the end of the opening (with retention on: inside `subscribe_window_sec` instead) and only when `style.json` → `cta` asks for it; keep it to one or two sentences in the story's own voice, never a stock "like and subscribe".
- Retention on: after each part run `check_retention.py p0.txt … pN.txt --style <style.json> --outline 04_outline.md --planned-min <minutes>` (parts in order; a beat whose deadline is not reached yet is not an error). Fix every ERROR before the next part.
- Read `ai-signs.md` once before the first part and use those moulds sparingly. Do not run its checker or polish for it here: density only shows on the whole text (step 6).
- Every paragraph has at least one conversational sentence. No two consecutive paragraphs open the same way.
- Read-aloud test: if a sentence needs a breath in the middle of a clause, split or rejoin it.

## Step 6: review
See `review.md`. Each round produces a numbered list of changes with paragraph numbers; apply, re-run the checker, keep the old version, log the score. **AI-signs pass** (`ai-signs.md`): after the self-review fixes are merged and before the independent round, run `check_ai_signs.py <latest merged text> --style <style.json> --video <id>`, read the text once for the items only a reviewer can see, rewrite or keep each with a reason, and log the table in the latest `06_review_vN.md`. Then re-run the checkers. The last round is independent (`06_review_independent.md`), run by a fresh subagent.

## Step 8: lock
Copy the last merged version to `08_final.txt`, run the checker once more on the whole text (0 errors; `check_ai_signs.py` too, because step 7 may have added sentences: handle only what is new, and have any rewritten sentence re-checked against `09_factcheck.md`; retention on: `check_retention.py 08_final.txt` too, its minute marks are estimates until the SRT exists), append the notebook entry, tell the user the syllable count and estimated runtime.

# Review rounds

Score each dimension 1–10 and give the average; then a numbered change list.
Dimensions: hook and promise · clarity for the stated audience · structure and pacing · lens and refrain consistency · humor quality (new, not stock) · tone control on serious parts · accuracy and wording of claims · sounds natural read aloud · ending payoff · originality vs source.

## Dấu hiệu văn máy (every channel, every script)
Part of "sounds natural read aloud"; no separate score and not blocking. Follow `ai-signs.md`: quote each sentence, give the rewrite or the reason it stays, in the section `## Dấu hiệu văn máy`. The self-review does it after its last fixes; the independent reviewer does it again from the text alone and also says where a fix made a sentence stiffer than it probably was.

## Giữ chân (only when `studio.py retention-check` prints `on`)
A separate group worth **25 %** of the total; the dimensions above share the other 75 %. **Blocking: below `retention.min_review_score` (default 7/10) the script does not pass `review_decision`, whatever the average.** The tool reads the score from a line of its own in the review file, exactly `Giữ chân: X/10`.
Answer every question with paragraph numbers and the sentence, then score:
1. A viewer on a phone, standing on a train, has listened to minute 3. What do they already know, and what do they still want to know?
2. Where is the main answer? Does the average viewer, who leaves at about 30–40 % of the length, hear it?
3. Is there something new every 2–3 minutes? Point to each place. Is the first number really surprising, or just a number?
4. Does any metaphor make the listener convert it into money themselves? Is there more than one image, including ones the checker cannot see?
5. Where is the most emotional passage? Is it later than `peak_emotion_before_pct` (default 70 %)?
6. Does each paragraph carry one scene, one number, and a pull into the next one?
7. Does the sentence the checker matched for `[ĐÁP ÁN]` really answer the title's question?
The checker measures positions only; questions 1, 3 (surprise), 4, 5, 6 and 7 are the reviewer's alone.

Each change: paragraph number, what is wrong, the exact replacement or direction, and a category (accuracy, tone, listening ease, repetition, optional).
Rounds: at least 2 (score v1, fix into v2, score v2). Then stop when the average stops rising by more than 0.1 or only optional items remain. The user decides "fix all" or picks items. After applying, save the old version and re-run the checker.
**Independent round (required, last):** start a fresh subagent and give it only: the latest merged text, the outline brief (central question, promise, lens, refrain, tone map, CTA; with retention on, the whole `04_outline.md`), the channel style files (`voice.md`, `style_refs`) this rubric and `ai-signs.md`. Do not pass your scores, fix lists or drafting notes. It writes `06_review_independent.md` with the same table and change list. Treat its items like any round: apply agreed fixes, re-run the checker; if it finds an accuracy or tone problem the self-review missed, note that in `NOTES.md`. Report both averages to the user, labelled self-review and independent.
Typical catches: unit mistakes in statistics, a joke on a victim, an unspoken-aloud-friendly number, a sentence that repeats the previous part's idea, two parts opening the same way.

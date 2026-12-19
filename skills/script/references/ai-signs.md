# Dấu hiệu văn máy (AI signs)

Read this before drafting (step 5, as things to use sparingly) and when reviewing (step 6, the real check). Idea taken from Wikipedia's "Signs of AI writing", adapted by us to **spoken** scripts; the Vietnamese and Japanese items are our own adaptation and the channel may overrule them.

**Goal: it sounds like one person telling a story, not passing a detector.** No percentage, no online "AI checker": their error rates are not trivial, and pasting a script there sends it out before publishing. Every pattern below is natural once or twice; the problem is density and habit. The channel's handbook (`voice.md`, `style_refs`) and the user's feedback always win over this list.

## What the machine counts (`check_ai_signs.py`, REVIEW only)
Sentence moulds per 10 minutes of speech, sentences of nearly equal length, and a mould that was also used at least twice in each of the last 3 locked videos of the channel (`khuon_cau.json` in the style folder, written by the tool at `script_locked`). Not a verdict: read each sentence it prints.

## What only the reviewer can see
Quote the sentence for each one found; "sounds a bit AI" without a quote does not count.
1. **Announcing instead of telling**: the sentence says something is surprising, important or worth noting, and the thing itself comes later or not at all. Delete it and tell the thing.
2. **Praise of meaning**: a comment that the event "shows", "marks", "reminds us" with no new fact. Cut, or replace with what happened to whom.
3. **Correcting a belief nobody holds**: "không phải X, mà là Y" where no listener thought X. Say Y.
4. **Three of everything**: lists of three where one exact detail is stronger, or the third item only fills the rhythm.
5. **Every paragraph built the same way**: setup, fact, punchline, again and again. Look at the last sentence of five paragraphs in a row: if all are quips or all are morals, change some.
6. **Vague where a person would be exact**: "nhiều chuyên gia", "một nghiên cứu", "ở nhiều nơi". Name it or drop it.
7. **Synonym chasing**: the same thing gets a new name each time. In speech, repeat the plain word.
8. **Moral at the end**: a closing lesson that fits any video. End on this video's own image, person or answer.
9. **Even tone**: nothing is odd, annoying or funny to the narrator. A channel with a persona reacts to the concrete thing.

## Vietnamese
- "nghĩa là / tức là" is fine when it explains a hard term. It is a tic when the sentence before was already clear, or when it only turns a number into another number.
- Translated-sounding frames: "điều này khiến…", "một trong những…", "được xem là…", "mang đến…", "đóng vai trò…". Use a plain verb.
- "Nghe thì…, nhưng…", "hóa ra", "thật ra": one per stretch of the story, not one per paragraph.

## Japanese
- 「〜ではなく〜」「つまり」「実は」 repeated; closings like 「〜と言えるでしょう」「〜のではないでしょうか」 in several paragraphs.
- 「物語っています」「欠かせない」「重要な役割」: say the concrete thing instead.
- Same sentence ending three times in a row (〜ました。〜ました。〜ました。), unless the rhythm is meant.
- Translated subjects and pronouns (彼は、それは) where a speaker would drop them.

## How to fix
- Change the idea of the sentence, not just the word: swapping "không phải… mà là" for "chẳng phải… mà chính là" fixes nothing.
- Keep facts, numbers, names and legal wording exactly as they were. Step 7 verifies after this pass.
- Do not chop sentences to vary the rhythm: channel limits (`min_sentence_words`, rules against stubby lines) stay. Let one sentence run longer instead.
- Do not add mistakes, slang or fake personal experience to seem human.
- A sentence that is good stays. Write why in the table.

## What to write in the review file
A section `## Dấu hiệu văn máy`: what the machine printed (or that it is off), then one row per item, from the machine and from your own reading:

| # | Đoạn | Câu hiện tại | Dấu hiệu | Câu viết lại, hoặc lý do giữ |
|---|---|---|---|---|

Nothing found: say so in one line. Do not invent items to fill the table.

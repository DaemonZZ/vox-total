# Hard rules for visuals and audio (channel rules in `voice.md` may add, never remove)

- Real people shown only when the script names them or they are public figures tied to the story; no victims' photos or names; no reenactment of real crimes or suffering.
- Drugs appear only as text labels. Violence is shown through abstraction (silhouettes, icons), not graphic imagery.
- State the legal status of every case on screen (investigation / charged / trial / appeal / settled without admission). Unsure → "proceedings are ongoing".
- Fictional interfaces use invented names and the word "illustration". Re-created newspaper headlines name the paper and date and say "recreated from the article".
- Maps follow the audience country's legal boundaries (for Vietnam: always include the Hoàng Sa and Trường Sa archipelagos).
- Credits: log every photo/clip (id, page link, file link, source) in `data/credits.csv`; the user clears rights. Clips from news or video platforms: short excerpts only unless the source states free use.
- Loudness -14 LUFS; music ducks under voice.
- Fonts must cover the language's diacritics (bundled: Anton, Lora, Fira Sans). Do not use fonts that lack Vietnamese glyphs.
- Separate certain fixes from doubtful ones; investigate everything you can yourself, ask only what the user must decide.
- Whatever Claude writes into shared channel folders carries the prefix `[Claude]`.

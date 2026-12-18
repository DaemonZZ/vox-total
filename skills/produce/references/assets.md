# Finding assets

Rules: any source is allowed (search engines, news, video platforms, stock, archives); log every item with source links in `data/credits.csv`; the user clears rights. Prefer: right content, sharp (≥1600 px for full-frame, ≥600 px for framed photos), no watermark. Never use paid-stock previews (Unsplash+, iStock, Freepik AI).

Workflow (`scripts/broll.py`):
1. `broll.py context <from> <to>` prints narration + storyboard of those scenes.
2. Write `data/broll_plan.json`: `{id, scene, query (specific, English works best), note, sources?}`.
3. `broll.py fetch` downloads the best candidates to `render/img/<ID>.jpg`, writes `data/credits.csv` and `out/broll/sheet.jpg`. Look at the sheet; replace weak ones with `pick <ID> <n>` or a new query with `fetch <ID> --force`.
4. Interactive search through the browser tool: open an image search, run `scripts/bing_list.js` to list candidates, then `broll.py add <ID> "<image url>" "<page url>" --title "..."` (upgrades Pexels/Unsplash/Wikimedia links to large versions, rejects < 1000 px).
- API keys (env, optional): `PEXELS_API_KEY`, `PIXABAY_API_KEY`, `UNSPLASH_ACCESS_KEY`. Without them only Wikimedia and Openverse are used.
- Face blur is optional (`--blur`); the default is to show and let the user review.
- Cookie banners: choose reject. CAPTCHAs are the user's to solve, never bypass them.
- Clips that are not clearly free: short excerpts (≤6 s) only.

Drawings and stickers: through the channel's common image provider (`studio.py image <id> --prompt-file <f> --out <dir> --count N`, the provider chosen at setup), one block prompt for up to 20 images, plain grey background `#D9D9D9`, full color, no text; cut out the background to transparent PNG. Flow in the user's Chrome: with auto mode on, generate it yourself without asking (ask or hand over a doc only when Chrome is not connected, sign-in/CAPTCHA/quota blocks it, or the batch exceeds the limit); with auto mode off, do not generate: write the prompts (one block prompt per ≤20 images) into a doc and send it to the user to generate (create the Doc in `studio.py docs-dir <id>`). Provider `tu-gui`: write the prompts into a doc for the user to generate and drop into the folder.

# Drawing the background with an image provider

Use the channel's image provider through `studio.py image` (see SKILL.md step 5). The prompt frame:
1. **Subject**: who or what, expression, facing direction (into the frame), height ≈ share of frame.
2. **Position**: left/right/center and the eye height (y ≈ 240 of 720; leave top margin so the generator does not put eyes low).
3. **Empty zones**: lower-right corner and the area reserved for text.
4. **Background**: topic setting with only the allowed colors; list forbidden colors explicitly (lamps and props sneak in extra colors).
5. **No text, no logos, no watermark** in the image.
6. Style and lighting: strong contrast between subject and background.

Subject cut-outs: draw on a flat grey `#D9D9D9` background, then cut out with `scripts/cutout.py`; inspect the edge on white and on dark. Background art is drawn separately. Real photos need a careful cut-out; a sloppy edge reads as cheap.
Redraw at most ~3 times; fix small issues by shifting or cropping when compositing and re-score the layout afterwards.

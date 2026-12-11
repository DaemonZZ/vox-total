# Thumbnail rules (coded)

Every design decision, gate and score cites a code. **Stage** = where it is checked: **P** the design sheet (Gate 1), **N** the text-free background image (Gate 2), **H** the finished image (Gate 3). Canvas 1280×720 unless noted; scale proportionally for other sizes.

## L: layout and eye path
| Code | Rule | Check | Stage |
|---|---|---|---|
| L1 | 16:9 canvas, delivered at 1280×720 (portrait variant 1080×1920) | file size | N, H |
| L2 | Name the **main content** first: emotion, idea, a person, a relationship, or three roles | sheet states one | P |
| L3 | Layout follows the main content (see `layouts.md`): emotion → subject left; idea → subject right; a person → center; relationship → two subjects, key one on the right; three roles → triangle, key one in the middle | compare with the table | P, H |
| L4 | The subject's eyes (or the focal point of an object) sit on the upper third line: y ≈ 240, tolerance 200–280 | measure on the grid image | P, N, H |
| L5 | The subject looks or points **into** the frame, never off the edge | look | P, N, H |
| L6 | The eye path runs left→right, top→bottom and **ends on what must be remembered**; "before" left, "after" right | describe path | P, H |
| L7 | Each third has one job (subject / text / context); text never covers a face or the subject | grid image | P, N, H |
| L8 | Keep the lower-right corner (x>1080, y>640) free of faces, text and key details (duration badge) | grid image | P, N, H |
| L9 | Two subjects: key one on the right and visually stronger (bigger, closer, brighter). Three: triangle, key head highest and different (color vs gray, expression) | look | P, N, H |
| L10 | The key subject is big: face or object at least ~⅓ of frame height; in left layouts the expression must be strong | measure | P, N, H |

## X: text on the image
| Code | Rule | Check | Stage |
|---|---|---|---|
| X1 | 3–5 words, at most 2 lines (a number counts as one word; ? ! → do not count). No text is fine when the picture tells the story | count | P, H |
| X2 | Instantly understood, no puzzle; related to the video, not a summary. Prefer a humorous angle or one that touches a real debate or controversy actually in the video. Never copy the title; never claim what the video does not say | read once | P, H |
| X3 | Exactly one keyword is highlighted (accent color or a block behind it) | look | P, H |
| X4 | Text contrasts with its background in brightness; bright or busy background → thick outline or solid block | grayscale image | P, H |
| X5 | Text sits inside one row or one column of the grid; a line ≤ ~850 px wide | grid image | P, H |

## F: fonts
| Code | Rule | Check | Stage |
|---|---|---|---|
| F1 | The font has every diacritic the language needs; test with the real phrase | rendered text | P, H |
| F2 | Heavy weight (Bold–Black), sans-serif unless the topic calls for serif (history, horror) | name + weight | P |
| F3 | At most 2 font families | count | P, H |
| F4 | Main line 110–170 px, secondary 70–110 px, nothing below 48 px at 720 height | measure | P, H |
| F5 | Choose by the topic table in `fonts.md`, or use the channel's official brand font | note source | P |

## C: color
| Code | Rule | Check | Stage |
|---|---|---|---|
| C1 | Classify the video's topic and take that topic's palette from `color-text.md` | sheet names both | P |
| C2 | An official brand color goes into the dominant or accent role; the rest comes from the topic palette. No brand → use the topic palette as is | note source | P |
| C3 | At most 3 main colors (dominant, text, accent), **counting every visible color in the background** (lights, props, clothes); neutral black/gray/white barely count | list the colors seen | P, N, H |
| C4 | Accent color covers about 10% of the area (max ~15%) | estimate | P, N, H |
| C5 | Avoid the topic's listed bad pairings | check the list | P, N, H |
| C6 | The subject separates from the background in light/dark value | grayscale image | N, H |

## T: title
| Code | Rule | Check | Stage |
|---|---|---|---|
| T1 | Pain + curiosity + specifics; label which words carry each | split into 3 | P |
| T2 | ≤ ~60 characters, main keyword in the first half | count | P |
| T3 | The video really answers what title and image promise; health and money never state anything false | compare with the video | P |

## V: tests on the real file
| Code | Rule | Check | Stage |
|---|---|---|---|
| V1 | Shrunk to ~246 px wide: text still readable, subject still recognisable | look at the shrunk image | H |
| V2 | Grayscale: text and subject still separate from the background | look at the gray image | H |
| V3 | 3×3 grid + fake duration badge: confirms L4, L7, L8, X5 | look at the grid image | N, H |
Run V1–V3 on the actual image with the tools in `scripts/`; write "estimated" only when you truly could not view or process it, and say why.

## Quick fixes
| Problem | Fix |
|---|---|
| White text, no outline, bright background | thick dark outline or a solid color block behind |
| Text reads like a second title | cut to 3–5 curiosity words, let the title do the rest |
| Left subject looks off the edge | flip the image or move the subject to the other side |
| Face or text in the lower-right | move up a row or to another column |
| Tiny face, weak emotion in a left layout | crop tight, pick a stronger expression, or switch to a right layout |
| 4–5 colors fighting | one dominant + one text + one accent, rest neutral |
| Two equal subjects | enlarge, brighten or move the key one to the right |
| Three in a flat row | raise the middle head, give it color, push the sides back or desaturate |

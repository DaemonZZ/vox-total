#!/usr/bin/env python3
"""Generic script checker driven by a channel style.json.

python3 check_script.py <draft.txt> --style style.json [--source transcript.txt] [--notebook notebook.md] [--video ID] [--title file ...]
--video skips the notebook entries of that video (its own phrases); default: inferred from a .../<ID>/script/ path.
Exit 1 when there are ERRORs. REVIEW lines need a human decision.
"""
import argparse, json, pathlib, re, sys

ap = argparse.ArgumentParser()
ap.add_argument('draft'); ap.add_argument('--style', required=True)
ap.add_argument('--source'); ap.add_argument('--notebook'); ap.add_argument('--video')
ap.add_argument('--title', action='append', default=[], help='title/description/tags file: sensitive and banned words are checked too (repeatable)')
a = ap.parse_args()
cfg = json.load(open(a.style, encoding='utf-8'))
if cfg.get('style_check', True) is False:
    print('style check is OFF for this channel (studio.py style-check on to enable)'); sys.exit(0)
text = pathlib.Path(a.draft).read_text(encoding='utf-8').strip()
paras = [p.strip() for p in text.split('\n\n') if p.strip()]
sents = [s for p in paras for s in re.split(r'(?<=[.?!])\s+', p)]
low = text.lower()
err, rev = [], []
words = lambda s: re.sub(r'[^\w\s]', ' ', s.lower()).split()
has = lambda w: re.search(rf'(?<!\w){re.escape(w)}(?!\w)', low)

for w, repl in cfg.get('sensitive', {}).items():
    if has(w): err.append(f'sensitive word "{w}" -> use: {repl}')
for w in cfg.get('formal_words', []):
    if has(w): err.append(f'written-style word: "{w}"')
for w in cfg.get('regional_words', []):
    if has(w): err.append(f'off-dialect word: "{w}"')
for w in cfg.get('banned_words', []):
    if has(w): err.append(f'banned word: "{w}"')
for w in cfg.get('relative_time_words', []):
    if has(w): err.append(f'relative time "{w}": give the year')
mx, mn = cfg.get('max_sentence_words', 32), cfg.get('min_sentence_words', 0)
for s in sents:
    n = len(s.split())
    if n > mx: err.append(f'sentence over {mx} words ({n}): {s}')
    if mn and n < mn and s.endswith('.'): err.append(f'too-short standalone sentence ({n}): {s}')
opener = cfg.get('ordinal_openers')
for p, q in zip(paras, paras[1:]):
    if words(p)[:1] == words(q)[:1] or (opener and re.match(opener, p.lower()) and re.match(opener, q.lower())):
        err.append(f'consecutive paragraphs open alike: "{p[:35]}..." / "{q[:35]}..."')
conv = cfg.get('conversational_regex')
if conv:
    for i, p in enumerate(paras, 1):
        if not re.search(conv, p.lower()) and '?' not in p:
            rev.append(f'paragraph {i} has no conversational sentence: "{p[:50]}..."')
if a.source and pathlib.Path(a.source).exists():
    src = ' '.join(words(re.sub(r'\[.*?\]', ' ', pathlib.Path(a.source).read_text(encoding='utf-8'))))
    k = cfg.get('source_overlap_words', 6)
    for s in sents:
        w = words(s)
        hit = next((' '.join(w[i:i+k]) for i in range(len(w)-k+1) if f' {" ".join(w[i:i+k])} ' in f' {src} '), None)
        if hit: err.append(f'{k}-word overlap with source: "{hit}"')
elif a.source:
    rev.append('source file not found; not compared')
if cfg.get('numbers') == 'spell' and re.search(r'\d', text):
    rev.append(f'digits found (style wants numbers spelled out): {re.findall(r"[0-9][0-9.,]*", text)[:12]}')
if a.notebook and pathlib.Path(a.notebook).exists():
    nb = pathlib.Path(a.notebook).read_text(encoding='utf-8')
    blocks = re.split(r'(?m)^(?=### )', nb)
    parts = pathlib.Path(a.draft).resolve().parts
    vid = a.video or (parts[-3] if len(parts) >= 3 and parts[-2] == 'script' else None)
    def own(b):  # entry of the video being checked, or the template sample
        head = b.splitlines()[0]
        if 'Title (date)' in head or re.search(r'Avoid after 001$', head) and 'phrase one' in b: return True
        return bool(vid) and re.match(r'### (Avoid after )?%s\b' % re.escape(vid), head) is not None
    blocks = [b for b in blocks if not own(b)]
    vids = [b for b in blocks if re.match(r'### \S', b) and not b.startswith('### Avoid')]
    avoid = [b for b in blocks if b.startswith('### Avoid')]
    ls = [l for b in vids[-3:] for l in b.splitlines() if re.match(r'- (Used|Đã dùng)', l)]
    ls += [l for b in avoid[-3:] for l in b.splitlines()[1:] if l.startswith('- ')]
    seen = set()
    for l in ls:
        for q in re.findall(r'"([^"]+)"', l):
            for part in re.split(r'…|\.\.\.|/', q):
                part = part.strip(' ,.?!').lower()
                if len(part) >= 5 and part not in seen and has(part):
                    seen.add(part); rev.append(f'phrase used recently: "{part}"')
for tf in a.title:
    tp = pathlib.Path(tf)
    if not tp.exists(): rev.append(f'title file not found: {tf}'); continue
    tl = tp.read_text(encoding='utf-8').lower()
    for w, repl in cfg.get('sensitive', {}).items():
        if re.search(rf'(?<!\w){re.escape(w)}(?!\w)', tl): err.append(f'{tp.name}: sensitive word "{w}" -> use: {repl}')
    for w in cfg.get('banned_words', []):
        if re.search(rf'(?<!\w){re.escape(w)}(?!\w)', tl): err.append(f'{tp.name}: banned word: "{w}"')
print(f'{pathlib.Path(a.draft).name}: {len(text)} chars, {len(text.split())} words, {len(paras)} paragraphs, {len(sents)} sentences')
for x in err: print('ERROR  ', x)
for x in rev: print('REVIEW ', x)
print(f'Total: {len(err)} errors, {len(rev)} to review')
sys.exit(1 if err else 0)

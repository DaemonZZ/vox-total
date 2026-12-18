#!/usr/bin/env python3
"""Check a tag list against YouTube limits.
python3 check_tags.py tags.txt      (ONE line, tags separated by ", ", no #; the tags.txt working file is pasted as-is into the metadata document)
Counts the way the upload form does: tags joined by commas, multi-word tags wrapped in quotes. Limit 500 total; tags over 30 chars are flagged for review only."""
import argparse, re, sys
ap = argparse.ArgumentParser(); ap.add_argument('tags'); ap.add_argument('--evidence', help='script/data/seo-keywords.md: every tag needs a row "| tag | source | signal |" in it, and at least 4 kinds of source must appear'); ap.add_argument('--main', help='main keyword: must be the first tag')
a = ap.parse_args()
raw = open(a.tags, encoding='utf-8').read().strip()
tags = [t.strip() for t in (raw.split('\n') if '\n' in raw else raw.split(',')) if t.strip()]
err, rev = [], []
if '\n' in raw: err.append('tags must be on ONE line separated by commas ("tag one, tag two"), not one per line')
seen = {}
for t in tags:
    k = t.lower()
    if '#' in t: err.append(f'tag must not contain #: "{t}" (hashtags are a separate field)')
    if k in seen: err.append(f'duplicate: "{t}"')
    seen[k] = 1
    if len(t) > 30: rev.append(f'over 30 chars ({len(t)}), may be ignored by YouTube: "{t}"')
total = sum(len(t) + (2 if ' ' in t else 0) for t in tags) + max(0, len(tags) - 1)
if total > 500: err.append(f'total {total} > 500')
if len(tags) < 8: rev.append(f'only {len(tags)} tags (aim 12-25)')
if total < 350: rev.append(f'only {total}/500 characters used')
if a.main and (not tags or tags[0].lower() != a.main.lower()): err.append(f'first tag must be the main keyword "{a.main}"')
if a.evidence:
    import os
    if not os.path.exists(a.evidence): err.append('evidence file not found: ' + a.evidence)
    else:
        ev = open(a.evidence, encoding='utf-8').read(); el = ev.lower()
        rows = {}
        for l in ev.splitlines():
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if l.strip().startswith('|') and len(c) >= 2 and c[0] and not set(c[0]) <= set('-: '): rows[c[0].lower()] = c[1]
        for t in tags:
            src = rows.get(t.lower())
            if src is None: err.append(f'no evidence row for tag "{t}" (add | tag | source | signal | to the evidence file)')
            elif len(src) < 3 or src in ('…', '...', 'tbd', '?'): err.append(f'empty source for tag "{t}"')
        kinds = {'YouTube autocomplete': r'youtube.{0,20}(autocomplete|gợi ý)|(autocomplete|gợi ý).{0,20}youtube',
                 'Google autocomplete / related': r'google.{0,25}(autocomplete|gợi ý|tìm kiếm liên quan|related)|(autocomplete|gợi ý).{0,20}google',
                 "People also ask": r'people also ask|mọi người cũng hỏi',
                 'Top videos / competitors': r'top (video|10|kết quả)|đối thủ|competitor',
                 'Tags of top videos': r'tags? (của|of) (top|video)|top.{0,20}tags?',
                 'Trends / volume tool': r'trends|search volume|lượng tìm kiếm|keyword planner|vidiq|tubebuddy|ahrefs|semrush'}
        found = [k for k, rx in kinds.items() if re.search(rx, el)]
        if len(found) < 4: err.append(f'evidence covers only {len(found)} source kinds ({", ".join(found) or "none"}); need at least 4 of: ' + '; '.join(kinds))
print(f'{len(tags)} tags, {total}/500 characters')
for e in err: print('ERROR  ', e)
for r in rev: print('REVIEW ', r)
sys.exit(1 if err else 0)

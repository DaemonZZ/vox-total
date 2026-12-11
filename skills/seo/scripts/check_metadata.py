#!/usr/bin/env python3
"""Check a metadata markdown file produced by the seo skill (see references/metadata-template.md).
python3 check_metadata.py <metadata.md> --keyword "<main keyword>" [--srt-end-seconds N]"""
import argparse, re, sys
ap = argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('--keyword', required=True); ap.add_argument('--srt-end-seconds', type=float)
a = ap.parse_args(); t = open(a.file, encoding='utf-8').read(); k = a.keyword.lower()
err, rev = [], []
m = re.search(r'(?m)^## .*(?:[Tt]itle|[Tt]iêu đề).*\n+(?:.*\n)*?\s*(?:1\.|-)\s*\*{0,2}(.+?)\*{0,2}(?: ←.*)?$', t)
title = m.group(1).strip() if m else None
if not title: err.append('no recommended title found under a Title (or Tiêu đề) heading')
else:
    n = len(title)
    if n > 70: err.append(f'title {n} chars (>70): {title}')
    if k not in title.lower(): err.append('main keyword missing from title')
    elif title.lower().index(k) > n / 2: rev.append('keyword is in the second half of the title')
d = re.search(r'(?ms)^## [^\n]*(?:[Dd]escription|[Mm]ô tả)[^\n]*\n(.*?)(?=^## |\Z)', t)
if not d: err.append('no Description (or Mô tả) section')
else:
    desc = d.group(1).strip()
    if k not in desc[:160].lower(): rev.append('exact main keyword not in the first 160 characters of the description')
    ch = re.findall(r'(?m)^\s*(\d+:\d{2}(?::\d{2})?)\s+\S', desc)
    if len(ch) < 3: err.append(f'{len(ch)} chapter lines (need >= 3)')
    else:
        sec = [sum(int(x) * 60 ** i for i, x in enumerate(reversed(c.split(':')))) for c in ch]
        if sec[0] != 0: err.append('first chapter must be 0:00')
        if sec != sorted(sec) or len(set(sec)) != len(sec): err.append('chapters not strictly ascending')
        for x, y in zip(sec, sec[1:]):
            if y - x < 10: err.append(f'chapter shorter than 10 s at {x}s')
        if a.srt_end_seconds and sec[-1] > a.srt_end_seconds: err.append('last chapter is after the end of the video')
print('title:', title)
for e in err: print('ERROR  ', e)
for r in rev: print('REVIEW ', r)
print(f'Total: {len(err)} errors, {len(rev)} to review'); sys.exit(1 if err else 0)

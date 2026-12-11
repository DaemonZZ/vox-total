#!/usr/bin/env python3
"""Check a tag list against YouTube limits.
python3 check_tags.py tags.txt      (one tag per line, or a single comma-separated line)
Counts the way the upload form does: tags joined by commas, multi-word tags wrapped in quotes. Limit 500 total; tags over 30 chars are flagged for review only."""
import re, sys
raw = open(sys.argv[1], encoding='utf-8').read().strip()
tags = [t.strip() for t in (raw.split('\n') if '\n' in raw else raw.split(',')) if t.strip()]
err, rev = [], []
seen = {}
for t in tags:
    k = t.lower()
    if k in seen: err.append(f'duplicate: "{t}"')
    seen[k] = 1
    if len(t) > 30: rev.append(f'over 30 chars ({len(t)}), may be ignored by YouTube: "{t}"')
total = sum(len(t) + (2 if ' ' in t else 0) for t in tags) + max(0, len(tags) - 1)
if total > 500: err.append(f'total {total} > 500')
if len(tags) < 8: rev.append(f'only {len(tags)} tags (aim 12-25)')
if total < 350: rev.append(f'only {total}/500 characters used')
print(f'{len(tags)} tags, {total}/500 characters')
for e in err: print('ERROR  ', e)
for r in rev: print('REVIEW ', r)
sys.exit(1 if err else 0)

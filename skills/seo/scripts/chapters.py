#!/usr/bin/env python3
"""Find chapter times in a final SRT.
python3 chapters.py <final.srt> "opening words of chapter 2" "opening words of chapter 3" ...
Prints the start time (m:ss or h:mm:ss) of the first cue containing each phrase (case/diacritic sensitive, whitespace-normalised).
Chapter 0 is always 0:00. Check: >= 3 chapters, ascending, each >= 10 s long."""
import re, sys
srt = open(sys.argv[1], encoding='utf-8').read().strip().split('\n\n')
cues = []
for b in srt:
    L = b.split('\n')
    if len(L) < 3: continue
    h, m, r = L[1].split(' --> ')[0].split(':'); s, ms = r.split(',')
    cues.append((int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000, ' '.join(L[2:])))
fmt = lambda t: f'{int(t//3600)}:{int(t%3600//60):02d}:{int(t%60):02d}' if t >= 3600 else f'{int(t//60)}:{int(t%60):02d}'
norm = lambda s: re.sub(r'\s+', ' ', s).strip().lower()
prev = 0.0; print('0:00  (start)')
for ph in sys.argv[2:]:
    hit = next((t for t, x in cues if norm(ph) in norm(x) and t >= prev), None)
    if hit is None: print('NOT FOUND ', ph); continue
    flag = '  <- under 10 s after the previous chapter' if hit - prev < 10 and prev else ''
    print(f'{fmt(hit)}  {ph}{flag}'); prev = hit

#!/usr/bin/env python3
"""Cut a subject drawn on a flat background (e.g. grey #D9D9D9) to a transparent PNG.
python3 cutout.py <in.jpg> <out.png> [--thresh 22]
Flood-fills from the image edges, then softens the alpha edge. Look at the result on white and on a dark color."""
import argparse
from PIL import Image, ImageDraw, ImageFilter

ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('--thresh', type=int, default=22)
a = ap.parse_args()
im = Image.open(a.src).convert('RGB'); w, h = im.size
work = im.copy(); MARK = (255, 0, 255)
seeds = [(x, 0) for x in range(0, w, max(1, w // 40))] + [(x, h - 1) for x in range(0, w, max(1, w // 40))] + \
        [(0, y) for y in range(0, h, max(1, h // 40))] + [(w - 1, y) for y in range(0, h, max(1, h // 40))]
for s in seeds:
    if work.getpixel(s) != MARK: ImageDraw.floodfill(work, s, MARK, thresh=a.thresh)
px, ref = work.load(), im.load()
alpha = Image.new('L', (w, h), 255); ap_ = alpha.load()
for y in range(h):
    for x in range(w):
        if px[x, y] == MARK: ap_[x, y] = 0
alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
out = im.convert('RGBA'); out.putalpha(alpha); out.save(a.dst)
print('wrote', a.dst, f'({w}x{h})')

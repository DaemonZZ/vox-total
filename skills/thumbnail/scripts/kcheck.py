#!/usr/bin/env python3
"""V1-V3 tests for a finished thumbnail: shrink (246 px wide), grayscale, 3x3 grid with a fake duration label.
python3 kcheck.py <image> [--out DIR]   -> v1_small.png (upscaled x3 for viewing), v2_gray.png, v3_grid.png
Needs Pillow. LOOK at the three images; the script cannot judge them."""
import argparse, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

ap = argparse.ArgumentParser(); ap.add_argument('image'); ap.add_argument('--out')
a = ap.parse_args()
src = pathlib.Path(a.image); out = pathlib.Path(a.out or src.parent); out.mkdir(parents=True, exist_ok=True)
im = Image.open(src).convert('RGB'); w, h = im.size
small = im.resize((246, round(246 * h / w)), Image.LANCZOS)
small.resize((small.width * 3, small.height * 3), Image.NEAREST).save(out / 'v1_small.png')
ImageOps.grayscale(im).save(out / 'v2_gray.png')
g = im.copy(); d = ImageDraw.Draw(g)
for i in (1, 2):
    d.line([(w * i / 3, 0), (w * i / 3, h)], fill=(255, 255, 0), width=3)
    d.line([(0, h * i / 3), (w, h * i / 3)], fill=(255, 255, 0), width=3)
bw, bh = round(w * 0.09), round(h * 0.09)
d.rectangle([w - bw - 12, h - bh - 12, w - 12, h - 12], fill=(0, 0, 0))
d.text((w - bw - 4, h - bh - 4), '12:34', fill=(255, 255, 255), font=ImageFont.load_default(size=max(14, bh // 2)) if hasattr(ImageFont, 'load_default') else None)
g.save(out / 'v3_grid.png')
print('wrote', out / 'v1_small.png', out / 'v2_gray.png', out / 'v3_grid.png')

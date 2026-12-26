#!/usr/bin/env python3
"""Check a metadata markdown file produced by the seo skill (see references/metadata-template.md).
python3 check_metadata.py <metadata.md> --keyword "<main keyword>" [--srt-end-seconds N]"""
import argparse, re, sys
ap = argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('--keyword', required=True); ap.add_argument('--srt-end-seconds', type=float); ap.add_argument('--short', action='store_true', help='Short: no chapters needed, 5-10 tags, #Shorts')
a = ap.parse_args(); t = open(a.file, encoding='utf-8').read(); k = a.keyword.lower()
err, rev = [], []
m = re.search(r'(?m)^## .*(?:[Tt]itle|[Tt]iêu đề).*\n+(?:.*\n)*?\s*(?:1\.|-)\s*\*{0,2}(.+?)\*{0,2}(?: ←.*)?$', t)
title = m.group(1).strip() if m else None
if not title: err.append('no recommended title found under a Title (or Tiêu đề) heading')
else:
    n = len(title)
    if n > 100: rev.append(f'title {n} chars: YouTube shows about 100 at most; long titles are cut on phones (not an error)')
    if k not in title.lower(): rev.append('main keyword not in the title (allowed; make sure it is in the thumbnail/description/tags)')
    elif title.lower().index(k) > n / 2: rev.append('keyword is in the second half of the title (allowed)')
d = re.search(r'(?ms)^## [^\n]*(?:[Dd]escription|[Mm]ô tả)[^\n]*\n(.*?)(?=^## |\Z)', t)
if not d: err.append('no Description (or Mô tả) section')
else:
    desc = d.group(1).strip()
    if k not in desc[:160].lower(): rev.append('exact main keyword not in the first 160 characters of the description')
    ch = re.findall(r'(?m)^\s*(\d+:\d{2}(?::\d{2})?)\s+\S', desc)
    if a.short: pass
    elif len(ch) < 3: err.append(f'{len(ch)} chapter lines (need >= 3)')
    else:
        sec = [sum(int(x) * 60 ** i for i, x in enumerate(reversed(c.split(':')))) for c in ch]
        if sec[0] != 0: err.append('first chapter must be 0:00')
        if sec != sorted(sec) or len(set(sec)) != len(sec): err.append('chapters not strictly ascending')
        for x, y in zip(sec, sec[1:]):
            if y - x < 10: err.append(f'chapter shorter than 10 s at {x}s')
        if a.srt_end_seconds and sec[-1] > a.srt_end_seconds: err.append('last chapter is after the end of the video')
# ---- full-document rules: every section present, standalone, hashtags, comma-separated tags ----
def sec(*names):
    m = re.search(r'(?ims)^## (?:\d+\.\s*)?(?:%s)\b[^\n]*\n(.*?)(?=^## |\Z)' % '|'.join(names), t)
    return m.group(1).strip() if m else None
need = {'Keywords': ('Keywords', 'Từ khóa'), 'Thumbnail text': ('Thumbnail',), 'Title': ('Title', 'Tiêu đề'),
        'Description': ('Description', 'Mô tả'), 'Chapters': ('Chapters', 'Chương'), 'Hashtags': ('Hashtags?',),
        'Tags': ('Tags',), 'Evidence': ('Evidence', 'Bằng chứng')}
body = {}
for k, v in need.items():
    body[k] = sec(*v)
    if body[k] is None: err.append(f'missing section: {k}')
    elif not body[k].strip('-–… .') and not (a.short and k == 'Chapters'): err.append(f'empty section: {k}')
if re.search(r'(?i)(script/|data/|thumb/|\.md\b|\.txt\b|\.csv\b|\.srt\b|~/|/Users/)', re.sub(r'https?://\S+', ' ', t)):
    err.append('the document points to a local file or path (script/, data/, .md, .txt…): it must stand alone, write the content inline')
# title and thumbnail text should complement, not repeat, each other (packaging.md)
if title and body.get('Thumbnail text'):
    stop = set('và là của có cho với ở trong từ thì mà các những một bị được đã đang sẽ này kia ra vào gì sao vì không hay the a of to in is'.split())
    th = re.sub(r'(?m)^\s*(?:\d+\.|[-•*])\s*', '', re.sub(r'\([^)]*\)', ' ', body['Thumbnail text'])).strip().splitlines()
    th = (th or [''])[0].lower()
    if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', th):
        c = re.sub(r'\W', '', th); w = [c[i:i + 2] for i in range(len(c) - 1)]; tt = re.sub(r'\W', '', title.lower()); hit = [x for x in w if x in tt]
    else:
        w = list(dict.fromkeys(x for x in re.findall(r'\w+', th) if x not in stop)); tw = set(re.findall(r'\w+', title.lower())); hit = [x for x in w if x in tw]
    if w and len(hit) / len(w) > .5: rev.append(f'thumbnail text repeats the title ({len(hit)}/{len(w)} words): make them complement each other')
hs = body.get('Hashtags')
if hs:
    tokens = re.findall(r'\S+', re.sub(r'\([^)]*\)', ' ', hs))
    bad = [x for x in tokens if not re.fullmatch(r'#[^\s#]+', x)]
    good = [x for x in tokens if re.fullmatch(r'#[^\s#]+', x)]
    if bad: err.append('hashtags must be "#word" separated by spaces: ' + ' '.join(bad[:5]))
    if not a.short and not 3 <= len(good) <= 5: err.append(f'{len(good)} hashtags (need 3-5)')
    if a.short and '#shorts' not in [x.lower() for x in good]: err.append('a Short needs the hashtag #Shorts')
    if d and not re.search(r'#\S+', d.group(1)): err.append('the description has no hashtags (put them on its last line)')
tg = body.get('Tags')
if tg:
    lines = [l for l in re.sub(r'\([^)]*\)', ' ', tg, flags=re.S).splitlines() if l.strip()]
    if len(lines) != 1: err.append(f'tags must be ONE line separated by commas (found {len(lines)} lines)')
    elif '#' in lines[0]: err.append('tags must not contain # (hashtags go in their own section)')
    elif lines[0].count(',') < 4: err.append('tags must be separated by commas: "tag one, tag two, …"')
print('title:', title)
for e in err: print('ERROR  ', e)
for r in rev: print('REVIEW ', r)
print(f'Total: {len(err)} errors, {len(rev)} to review'); sys.exit(1 if err else 0)

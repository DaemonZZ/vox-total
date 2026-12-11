"""Tìm và tải B-roll theo kế hoạch từ khóa (bước 6 – gom tư liệu).

Kế hoạch nằm ở data/broll_plan.json (Claude viết từ storyboard + lời thoại, người dùng sửa tay được):
  {
    "exclude_people": ["Chi Dân", "Prince"],          # chỉ dùng khi chạy với --block-people
    "sources": ["pexels", "unsplash", "pixabay", "wikimedia", "openverse"],   # thứ tự ưu tiên ("web" thêm tay, đang thử nghiệm)
    "items": [
      {"id": "B20", "scene": 24, "query": "friends party night", "note": "polaroid buổi tiệc"},
      {"id": "B21", "scene": 23, "query": "Cat Ba island", "sources": ["wikimedia", "openverse"]}
    ]
  }

Cách dùng (chạy ở thư mục gốc dự án):
  python scripts/broll.py context 22 24          # in lời thoại + storyboard của cảnh 22–24 để viết từ khóa
  python scripts/broll.py fetch                  # tải ảnh cho mọi mục chưa có file
  python scripts/broll.py fetch B20 B21 --force  # chỉ các ID này, tải lại kể cả đã có
  python scripts/broll.py pick B20 3             # đổi B20 sang ứng viên số 3 (xem out/broll/B20_candidates.jpg)
  python scripts/broll.py add B20 <link ảnh> <link trang> --title "..."  # tải ảnh chọn trên trình duyệt
  python scripts/broll.py sheet                  # bảng xem nhanh mọi ảnh đã tải -> out/broll/sheet.jpg
Tùy chọn: --plan FILE  --out THƯ_MỤC (mặc định render/img)  --srt FILE (cho context)
          --blur  (làm mờ mặt người, YuNet)   --block-people  (chặn người nổi tiếng/chính khách)
          Mặc định: không làm mờ, không chặn – lấy mọi ảnh liên quan, người dùng tự duyệt.
          --verify  (nguồn web: chỉ giữ ảnh có giấy phép CC/stock ghi rõ ở trang gốc)

Nguồn "web" (THỬ NGHIỆM, không bật mặc định – Bing hay trả kết quả của từ khóa khác): mở Bing Images bằng Chromium (Playwright), lấy mọi ảnh liên quan trên toàn mạng.
  Mặc định KHÔNG xác minh giấy phép; credits ghi trang gốc + "Chưa xác minh giấy phép".
  Gặp CAPTCHA thì dừng nguồn này, không vượt. Google/DuckDuckGo chặn trình duyệt tự động nên không dùng.

Khóa API (biến môi trường; nguồn nào thiếu khóa thì tự bỏ qua):
  PEXELS_API_KEY, PIXABAY_API_KEY, UNSPLASH_ACCESS_KEY. Wikimedia Commons và Openverse không cần khóa.
Kết quả: ảnh JPG <ID>.jpg (rộng tối đa 2400px),
  data/broll_credits.json + .csv (nguồn, tác giả, giấy phép, link – dán vào sheet asset),
  data/broll_candidates.json và out/broll/<ID>_candidates.jpg (các ứng viên để đổi bằng pick).
"""
import sys, os, re, io, csv, json, time, html, argparse, unicodedata, urllib.error, urllib.parse, urllib.request
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / 'data', ROOT / 'out' / 'broll'
FONT = ROOT / 'render' / 'fonts' / 'FiraSans-Bold.ttf'
UA = 'VoxVideoBroll/1.0 (personal video production tool' + ('; ' + os.environ['BROLL_CONTACT'] if os.environ.get('BROLL_CONTACT') else '') + ') python-urllib/3'  # Wikimedia muốn UA có liên hệ: đặt BROLL_CONTACT=email/URL
MAX_W, MIN_W, PER_SRC = 2400, 1600, 12
DEFAULT_SOURCES = ['pexels', 'unsplash', 'pixabay', 'wikimedia', 'openverse']  # 'web' tạm tắt: Bing trả kết quả rác cho trình duyệt tự động


# ---------- tiện ích ----------
def get(url, params=None, headers=None, raw=False, timeout=40):
    if params:
        url += ('&' if '?' in url else '?') + urllib.parse.urlencode(params)
    url = urllib.parse.quote(url, safe=":/?&=%#+,;@~!$'()*[]")  # URL có ký tự Unicode
    req = urllib.request.Request(url, headers={'User-Agent': UA, **(headers or {})})
    for wait in (3, 8, 20, None):  # 429 = bị giới hạn tốc độ: chờ rồi thử lại
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or wait is None: raise
            time.sleep(wait)
    return data if raw else json.loads(data)


def fold(s):
    """Bỏ dấu, chữ thường – để so tên người."""
    s = unicodedata.normalize('NFD', s or '').replace('đ', 'd').replace('Đ', 'D')
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()


def strip_html(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()


def load(path, default):
    return json.load(open(path, encoding='utf-8')) if path.exists() else default


def save(path, obj):
    json.dump(obj, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ---------- các nguồn: trả về danh sách ứng viên cùng một dạng ----------
def c(source, title, author, lic, page, url, thumb, w, h, **kw):
    return dict(source=source, title=title or '', author=author or '', license=lic, page=page,
                url=url, thumb=thumb, w=int(w or 0), h=int(h or 0), **kw)


def src_pexels(q):
    key = os.environ.get('PEXELS_API_KEY')
    if not key: return None
    r = get('https://api.pexels.com/v1/search', dict(query=q, per_page=PER_SRC, orientation='landscape'),
            {'Authorization': key})
    return [c('Pexels', p.get('alt'), p['photographer'], 'Pexels License', p['url'],
              p['src']['original'] + f'?auto=compress&cs=tinysrgb&w={MAX_W}', p['src']['medium'],
              min(p['width'], MAX_W), p['height'] * min(p['width'], MAX_W) / p['width']) for p in r['photos']]


def src_unsplash(q):
    key = os.environ.get('UNSPLASH_ACCESS_KEY')
    if not key: return None
    r = get('https://api.unsplash.com/search/photos',
            dict(query=q, per_page=PER_SRC, orientation='landscape', content_filter='high'),
            {'Authorization': f'Client-ID {key}'})
    out = []
    for p in r['results']:
        w = min(p['width'], MAX_W)
        out.append(c('Unsplash', p.get('alt_description'), p['user']['name'], 'Unsplash License',
                     p['links']['html'] + '?utm_source=vox_video&utm_medium=referral',
                     p['urls']['raw'] + f'&w={MAX_W}&fm=jpg&q=85', p['urls']['small'], w, p['height'] * w / p['width'],
                     ping=p['links']['download_location']))
    return out


def src_pixabay(q):
    key = os.environ.get('PIXABAY_API_KEY')
    if not key: return None
    r = get('https://pixabay.com/api/', dict(key=key, q=q, image_type='photo', orientation='horizontal',
                                             per_page=max(PER_SRC, 3), safesearch='true'))
    out = []
    for p in r['hits']:
        k = 1280 / max(p['imageWidth'], p['imageHeight'])  # largeImageURL tối đa 1280px
        out.append(c('Pixabay', p.get('tags'), p['user'], 'Pixabay Content License', p['pageURL'],
                     p['largeImageURL'], p['webformatURL'], p['imageWidth'] * k, p['imageHeight'] * k))
    return out


def _lic_ok(lic):
    l = lic.lower()
    return not any(x in l for x in ('nc', 'nd', 'fair use', 'non-free')) and \
        any(x in l for x in ('cc0', 'public domain', 'pd', 'cc by', 'cc-by'))


def src_wikimedia(q):
    r = get('https://commons.wikimedia.org/w/api.php', dict(
        action='query', format='json', generator='search', gsrsearch=f'{q} filetype:bitmap', gsrnamespace=6,
        gsrlimit=PER_SRC * 2, prop='imageinfo', iiprop='url|size|extmetadata|mime', iiurlwidth=1920))  # cỡ chuẩn của Wikimedia
    out = []
    for p in sorted(r.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 0)):
        ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
        val = lambda k: strip_html(m.get(k, {}).get('value', ''))
        lic = val('LicenseShortName')
        if ii.get('mime') not in ('image/jpeg', 'image/png') or not _lic_ok(lic): continue
        if 'personality' in val('Restrictions').lower(): continue   # ảnh có người được nhận diện
        out.append(c('Wikimedia Commons', p['title'].removeprefix('File:'), val('Artist')[:120], lic,
                     ii['descriptionurl'], ii.get('thumburl') or ii['url'],
                     ii.get('thumburl', ii['url']).replace('1920px', '500px'),
                     ii.get('thumbwidth') or ii['width'], ii.get('thumbheight') or ii['height']))
    return out[:PER_SRC]


def src_openverse(q):
    r = get('https://api.openverse.org/v1/images/', dict(q=q, license_type='commercial,modification',
                                                        page_size=20, mature='false'))  # không khóa: tối đa 20
    out = []
    for p in r['results']:
        if 'wikimedia' in (p.get('source') or ''): continue  # đã có nguồn Wikimedia riêng
        l, v = p['license'], p.get('license_version') or ''
        lic = 'CC0' if l == 'cc0' else 'Public Domain Mark' if l == 'pdm' else f'CC {l.upper()} {v}'.strip()
        out.append(c(f"Openverse/{p.get('source')}", p.get('title'), p.get('creator'), lic,
                     p.get('foreign_landing_url'), p['url'], p.get('thumbnail') or p['url'],
                     p.get('width'), p.get('height')))
    return out[:PER_SRC]


# ---------- nguồn "web": tìm toàn mạng qua Bing Images (Playwright), rồi tự xác minh giấy phép ở trang gốc ----------
WEB_VERIFY = 30          # số kết quả đầu được mở trang gốc để xác minh
BLOCK_PEOPLE = False     # bật bằng --block-people: chặn tên trong exclude_people + ảnh nghi chính khách/nghệ sĩ
VERIFY = False           # bật bằng --verify: chỉ giữ ảnh web xác minh được giấy phép ở trang gốc
STOCK_DOMAINS = {'pexels.com': 'Pexels License', 'unsplash.com': 'Unsplash License', 'pixabay.com': 'Pixabay Content License',
                 'pxhere.com': 'CC0 (PxHere)', 'stockcake.com': 'CC0 (StockCake)'}
CC_RE = re.compile(r'creativecommons\.org/(licenses/(by|by-sa|by-nc|by-nd|by-nc-sa|by-nc-nd)/(\d\.\d)|publicdomain/(zero|mark))', re.I)


def verify_license(page_url):
    """Mở trang gốc, tìm giấy phép. Trả về (giấy_phép|None, ghi_chú)."""
    host = urllib.parse.urlparse(page_url).netloc.lower()
    for d, lic in STOCK_DOMAINS.items():
        if host == d or host.endswith('.' + d): return lic, 'trang stock'
    try:
        txt = get(page_url, raw=True, timeout=15)[:600_000].decode('utf-8', 'ignore')
    except Exception as e:
        return None, f'không mở được trang ({e.__class__.__name__})'
    found = {m.group(0).lower() for m in CC_RE.finditer(txt)}
    if not found: return None, 'trang không ghi giấy phép CC'
    if any('-nc' in f or '-nd' in f for f in found):  # trang có NC/ND -> không chắc ảnh nào theo giấy phép nào
        return None, 'trang có giấy phép NC/ND'
    f = sorted(found)[0]
    m = CC_RE.search(f)
    if m.group(4): return ('CC0' if m.group(4) == 'zero' else 'Public Domain Mark'), 'ghi trên trang'
    return f'CC {m.group(2).upper()} {m.group(3)}', 'ghi trên trang'


def _bing(pg, q, tries=3):
    """Bing Images đôi khi trả trang chỉ có 0–1 ảnh: thử lại tối đa 3 lần."""
    best = []
    for t in range(tries):
        # Không dùng bộ lọc qft của Bing: hay làm kết quả rơi còn 1 ảnh. Ảnh < 1000px bị loại lúc tải.
        pg.goto('https://www.bing.com/images/search?' + urllib.parse.urlencode(dict(q=q)))
        try: pg.wait_for_selector('a.iusc', timeout=10000)
        except Exception: pass
        pg.wait_for_timeout(1500)
        if any(k in pg.url for k in ('captcha', 'challenge')) or pg.query_selector('#captcha, iframe[src*="captcha"]'):
            raise RuntimeError('Bing đòi xác minh (CAPTCHA) – dừng nguồn web, không vượt')
        out = []
        for m in pg.eval_on_selector_all('a.iusc', 'els => els.map(e => e.getAttribute("m"))'):
            try: d = json.loads(m)
            except Exception: continue
            if d.get('murl') and d.get('purl'): out.append(d)
        if len(out) > len(best): best = out
        if len(best) >= 5: break
        pg.wait_for_timeout(2000 * (t + 1))
    return best


def src_web(q):
    """Tìm toàn mạng qua Bing Images. Mặc định KHÔNG xác minh giấy phép:
    lấy mọi ảnh liên quan, credits ghi trang gốc + "chưa xác minh". Bật --verify để chỉ giữ ảnh có giấy phép rõ."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1400, 'height': 900}, locale='en-US')
        try: found = _bing(pg, q)
        finally: b.close()
    res, seen = [], set()
    for d in found:
        if d['murl'] in seen: continue
        seen.add(d['murl'])
        host = urllib.parse.urlparse(d['purl']).netloc.lower()
        x = c(f'Web/{host}', d.get('t'), '', '', d['purl'], d['murl'], d.get('turl') or d['murl'], 1600, 1000)
        if VERIFY:
            lic, why = verify_license(x['page'])
            if not lic: continue
            x['license'] = lic
        else:
            x['license'] = next((l for dm, l in STOCK_DOMAINS.items() if host == dm or host.endswith('.' + dm)),
                                'Chưa xác minh giấy phép – xem trang gốc')
        res.append(x)
    return res


SOURCES = dict(pexels=src_pexels, unsplash=src_unsplash, pixabay=src_pixabay,
               wikimedia=src_wikimedia, openverse=src_openverse, web=src_web)


# ---------- chọn, tải, xử lý ----------
PUBLIC_WORDS = ['governor', 'president', 'minister', 'senator', 'congress', 'mayor', 'politician', 'official visit',
                'celebrity', 'singer', 'actor', 'actress', 'rapper', 'red carpet', 'premiere', 'press conference',
                'portrait of', 'chủ tịch', 'bộ trưởng', 'ca sĩ', 'diễn viên']


def blocked(text, people):
    t = fold(text)
    return next((p for p in people if fold(p) and fold(p) in t), None)


def public_figure(x, people):
    """Ảnh có dấu hiệu chụp người nổi tiếng/chính khách (tiêu đề hoặc tác giả)."""
    return blocked(x['title'] + ' ' + x['author'], people) or \
        next((w for w in PUBLIC_WORDS if re.search(r'\b' + re.escape(fold(w)) + r'\b', fold(x['title'] + ' ' + x['author']))), None)


def search(item, plan):
    # Mặc định không lọc người nổi tiếng(tự duyệt ảnh sau). Bật bằng --block-people.
    people = plan.get('exclude_people', []) if BLOCK_PEOPLE else []
    hit = blocked(item['query'], people)
    if hit:
        print(f"  ! {item['id']}: từ khóa chứa tên người nổi tiếng '{hit}' – bỏ qua (người dùng tự tải ảnh này)")
        return []
    srcs = item.get('sources') or plan.get('sources') or DEFAULT_SOURCES
    cands = []
    for si, name in enumerate(srcs):
        try:
            res = SOURCES[name](item['query'])
        except Exception as e:
            print(f'  ! {name}: lỗi {e}'); continue
        if res is None:
            continue  # thiếu khóa API
        n0 = len(res)
        res = [x for x in res if x['w'] and x['h'] and not (BLOCK_PEOPLE and public_figure(x, people))]
        if n0 - len(res): print(f'  {name}: loại {n0 - len(res)} ảnh nghi người nổi tiếng/chính khách')
        for rank, x in enumerate(res):
            x['_key'] = (x['w'] >= item.get('min_w', MIN_W), 1.25 <= x['w'] / x['h'] <= 2.2, -(rank + 3 * si))
        cands += res
        print(f'  {name}: {len(res)} ảnh')
    cands.sort(key=lambda x: x['_key'], reverse=True)
    for x in cands: x.pop('_key')
    return cands


YUNET = ROOT / 'models' / 'face_detection_yunet_2023mar.onnx'
_det = {}


def detect_faces(a):
    """Trả về [(x, y, w, h)]. Có models/face_detection_yunet_2023mar.onnx thì dùng YuNet (chính xác),
    không thì dùng Haar mặt thẳng + mặt nghiêng hai chiều (dễ sót, nên soi lại ảnh có người)."""
    import cv2
    H, W = a.shape[:2]
    if YUNET.exists():
        if 'yunet' not in _det:
            _det['yunet'] = cv2.FaceDetectorYN.create(str(YUNET), '', (320, 320), 0.7)
        d = _det['yunet']; d.setInputSize((W, H))
        _, f = d.detect(cv2.cvtColor(a, cv2.COLOR_RGB2BGR))
        return [tuple(int(v) for v in r[:4]) for r in (f if f is not None else [])], 'yunet'
    if not _det:
        _det.update({k: cv2.CascadeClassifier(cv2.data.haarcascades + f) for k, f in
                     (('front', 'haarcascade_frontalface_default.xml'), ('profile', 'haarcascade_profileface.xml'))})
    g = cv2.equalizeHist(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY))
    m = max(36, W // 50)
    kw = dict(scaleFactor=1.08, minNeighbors=8, minSize=(m, m))
    out = list(_det['front'].detectMultiScale(g, **kw)) + list(_det['profile'].detectMultiScale(g, **kw))
    out += [(W - x - w, y, w, h) for (x, y, w, h) in _det['profile'].detectMultiScale(cv2.flip(g, 1), **kw)]
    return [tuple(int(v) for v in r) for r in out], 'haar'


def blur_faces(im):
    import numpy as np, cv2
    a = np.array(im)
    faces, how = detect_faces(a)
    if how == 'haar' and 'warned' not in _det:
        _det['warned'] = 1
        print(f'  (chưa có {YUNET.name} trong models/ → dùng Haar, dễ sót mặt nghiêng; soi lại ảnh có người)')
    for (x, y, w, h) in faces:
        p = int(0.25 * w)
        x0, y0, x1, y1 = max(0, x - p), max(0, y - p), min(a.shape[1], x + w + p), min(a.shape[0], y + h + p)
        k = max(31, w | 1)  # mờ mạnh: nhân bằng cả bề rộng mặt, làm 2 lượt
        for _ in range(2):
            a[y0:y1, x0:x1] = cv2.GaussianBlur(a[y0:y1, x0:x1], (k, k), 0)
    from PIL import Image
    return Image.fromarray(a), len(faces)


def download(cand, dest, blur=True, min_w=1000):
    from PIL import Image
    im = Image.open(io.BytesIO(get(cand['url'], raw=True, timeout=90))).convert('RGB')
    if im.width < min_w:
        raise ValueError(f'ảnh quá nhỏ {im.width}px (--min-w {min_w})')
    if im.width > MAX_W:
        im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
    nf = 0
    if blur:
        im, nf = blur_faces(im)
    im.save(dest, quality=88)
    if cand.get('ping'):  # Unsplash yêu cầu báo lượt tải
        try: get(cand['ping'], headers={'Authorization': f"Client-ID {os.environ['UNSPLASH_ACCESS_KEY']}"})
        except Exception: pass
    return im.size, nf


def record(credits, item, cand, size, nf, dest):
    credits[item['id']] = dict(id=item['id'], scene=item.get('scene'), query=item['query'], note=item.get('note', ''),
                               file=str(dest.relative_to(ROOT)) if dest.is_relative_to(ROOT) else str(dest),
                               size=f'{size[0]}x{size[1]}', faces_blurred=nf, source=cand['source'],
                               title=cand['title'], author=cand['author'], license=cand['license'], page=cand['page'])


def write_csv(credits):
    cols = ['id', 'scene', 'query', 'note', 'file', 'size', 'faces_blurred', 'source', 'title', 'author', 'license', 'page']
    with open(DATA / 'broll_credits.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, cols); w.writeheader()
        for k in sorted(credits): w.writerow({c: credits[k].get(c, '') for c in cols})


def contact(tiles, path, cols=4, tw=480, th=270):
    """tiles: [(nhãn, PIL.Image)] -> bảng ảnh có nhãn."""
    from PIL import Image, ImageDraw, ImageFont
    if not tiles: return
    rows = (len(tiles) + cols - 1) // cols
    s = Image.new('RGB', (cols * tw, rows * (th + 34)), 'white'); d = ImageDraw.Draw(s)
    try: f = ImageFont.truetype(str(FONT), 20)
    except Exception: f = ImageFont.load_default()
    for i, (lab, im) in enumerate(tiles):
        im = im.copy(); im.thumbnail((tw - 8, th - 8))
        x, y = (i % cols) * tw, (i // cols) * (th + 34)
        s.paste(im, (x + (tw - im.width) // 2, y + 4))
        d.text((x + 6, y + th + 4), lab[:46], fill='black', font=f)
    s.save(path, quality=85)


def thumbs_sheet(iid, cands):
    from PIL import Image
    tiles = []
    for i, x in enumerate(cands[:12], 1):
        try: tiles.append((f"{i}. {x['source']} {x['w']}x{x['h']}", Image.open(io.BytesIO(get(x['thumb'], raw=True)))))
        except Exception: pass
    contact(tiles, OUT / f'{iid}_candidates.jpg')


# ---------- lệnh ----------
def cmd_fetch(a, plan):
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    keys = [k for k in ('PEXELS_API_KEY', 'PIXABAY_API_KEY', 'UNSPLASH_ACCESS_KEY') if not os.environ.get(k)]
    if keys: print('Chưa có khóa:', ', '.join(keys), '→ bỏ qua các nguồn đó')
    cand_db, credits = load(DATA / 'broll_candidates.json', {}), load(DATA / 'broll_credits.json', {})
    items = [i for i in plan['items'] if not a.ids or i['id'] in a.ids]
    for item in items:
        dest = out / f"{item['id']}.jpg"
        if dest.exists() and not a.force:
            print(item['id'], 'đã có, bỏ qua'); continue
        print(f"{item['id']} (cảnh {item.get('scene')}): \"{item['query']}\"")
        cands = search(item, plan)
        cand_db[item['id']] = cands
        if not cands:
            print('  -> không tìm được ảnh'); continue
        for cand in cands[:5]:  # ảnh đầu lỗi tải thì thử ảnh kế
            try:
                size, nf = download(cand, dest, a.blur); break
            except Exception as e:
                print(f"  ! tải lỗi {cand['source']}: {e}")
        else:
            continue
        record(credits, item, cand, size, nf, dest)
        print(f"  -> {dest.name} {size[0]}x{size[1]} | {cand['source']} | {cand['license']} | mờ {nf} mặt")
        thumbs_sheet(item['id'], cands)
        save(DATA / 'broll_candidates.json', cand_db); save(DATA / 'broll_credits.json', credits); write_csv(credits)
    cmd_sheet(a, plan)


def cmd_pick(a, plan):
    iid, n = a.ids[0], int(a.ids[1])
    cand = load(DATA / 'broll_candidates.json', {})[iid][n - 1]
    item = next(i for i in plan['items'] if i['id'] == iid)
    dest = pathlib.Path(a.out) / f'{iid}.jpg'
    size, nf = download(cand, dest, a.blur)
    credits = load(DATA / 'broll_credits.json', {}); record(credits, item, cand, size, nf, dest)
    save(DATA / 'broll_credits.json', credits); write_csv(credits)
    print(f"{iid} <- ứng viên {n}: {cand['source']} | {cand['license']} | {size[0]}x{size[1]} | mờ {nf} mặt")


def upsize(url):
    """Đổi link ảnh thu nhỏ của CDN stock sang bản lớn (2400px)."""
    u = urllib.parse.urlparse(url)
    if u.netloc == 'images.pexels.com':
        return f'https://images.pexels.com{u.path}?auto=compress&cs=tinysrgb&w={MAX_W}'
    if u.netloc in ('images.unsplash.com', 'plus.unsplash.com'):
        q = dict(urllib.parse.parse_qsl(u.query)); q.update(w=str(MAX_W), q='85', fm='jpg'); q.pop('h', None)
        return f'https://{u.netloc}{u.path}?' + urllib.parse.urlencode(q)
    if u.netloc == 'upload.wikimedia.org' and '/thumb/' in u.path:  # cỡ chuẩn 1920 (cỡ lạ bị 429)
        return re.sub(r'/\d+px-', '/1920px-', url)
    if u.netloc == 'cdn.pixabay.com':
        return re.sub(r'_(\d{3,4})\.(jpg|png)$', r'_1280.\2', url)
    return url


def cmd_add(a, plan):
    """Tải ảnh theo link Claude/người dùng chọn trên trình duyệt: add <ID> <link ảnh> [link trang gốc] --title ..."""
    iid, url = a.ids[0], a.ids[1]
    page = a.ids[2] if len(a.ids) > 2 else url
    item = next((i for i in plan.get('items', []) if i['id'] == iid), {'id': iid, 'query': a.title or ''})
    host = urllib.parse.urlparse(page).netloc.lower()
    lic = next((l for dm, l in STOCK_DOMAINS.items() if host == dm or host.endswith('.' + dm)), 'Chưa xác minh giấy phép – xem trang gốc')
    url = upsize(url)
    cand = c(f'Trình duyệt/{host}', a.title or '', '', lic, page, url, url, 0, 0)
    dest = pathlib.Path(a.out) / f'{iid}.jpg'; dest.parent.mkdir(parents=True, exist_ok=True)
    size, nf = download(cand, dest, a.blur, a.min_w)
    credits = load(DATA / 'broll_credits.json', {}); record(credits, item, cand, size, nf, dest)
    save(DATA / 'broll_credits.json', credits); write_csv(credits)
    print(f"{iid} <- {host} | {size[0]}x{size[1]} | {lic}")


def cmd_sheet(a, plan):
    from PIL import Image
    credits = load(DATA / 'broll_credits.json', {})
    tiles = [(f"{k} c{v.get('scene')} {v['source']}", Image.open(ROOT / v['file'])) for k, v in sorted(credits.items())
             if (ROOT / v['file']).exists()]
    contact(tiles, OUT / 'sheet.jpg')
    print('bảng ảnh:', OUT / 'sheet.jpg', f'({len(tiles)} ảnh) | credits:', DATA / 'broll_credits.csv')


def cmd_context(a, plan):
    sb = load(DATA / 'storyboard.json', {'rows': []})['rows']
    cues = {}
    if a.srt and pathlib.Path(a.srt).exists():
        for b in open(a.srt, encoding='utf-8').read().strip().split('\n\n'):
            L = b.split('\n'); cues[int(L[0])] = ' '.join(L[2:])
    lo, hi = (int(a.ids[0]), int(a.ids[-1])) if a.ids else (1, 10 ** 6)
    for r in sb:
        if lo <= r['n'] <= hi:
            print(f"\n## Cảnh {r['n']} ({r['s']:.1f}–{r['e']:.1f}s) {r['v']}\nHình: {r['vis']}\nAsset: {r['asset']}")
            if cues: print('Lời:', ' '.join(cues.get(i, '') for i in range(r['a'], r['b'] + 1)))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['fetch', 'pick', 'add', 'sheet', 'context'])
    ap.add_argument('--title', default='')
    ap.add_argument('ids', nargs='*')
    ap.add_argument('--plan', default=str(DATA / 'broll_plan.json'))
    ap.add_argument('--out', default=str(ROOT / 'render' / 'img'))
    ap.add_argument('--srt', default=str(DATA / 'fixed.srt'))
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--min-w', type=int, default=1000, help='add: chiều rộng tối thiểu (ảnh nhỏ cho khung polaroid: 600)')
    ap.add_argument('--blur', action='store_true')
    ap.add_argument('--block-people', action='store_true')
    ap.add_argument('--verify', action='store_true')
    a = ap.parse_args()
    VERIFY, BLOCK_PEOPLE = a.verify, a.block_people
    plan = load(pathlib.Path(a.plan), {'items': []}) if a.cmd != 'context' else {}
    dict(fetch=cmd_fetch, pick=cmd_pick, add=cmd_add, sheet=cmd_sheet, context=cmd_context)[a.cmd](a, plan)

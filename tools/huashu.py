#!/usr/bin/env python3
"""Huashu Art Motion (MIT, github.com/alchaincyf/huashu-art-motion) cho phong cách lemo-hon-hop.

Không chép mã của Huashu vào plugin: cài bản đã ghim vào ~/.vox-total/vendor/, vá phông tiếng Việt, render đoạn theo spec,
rồi ghép các đoạn vào video Lemo bằng ffmpeg. studio.py gọi các hàm ở đây (studio.py huashu ...).
"""
import json, os, pathlib, re, shutil, subprocess, sys

REPO = 'https://github.com/alchaincyf/huashu-art-motion.git'
PIN = 'c781d1ab5357ff3e9031151f000c1cf9099262e1'          # bản đã thử với vox-total (22/12/2026); đổi bản: sửa ở đây rồi chạy lại install
PLUGIN = pathlib.Path(__file__).resolve().parents[1]
HOME = pathlib.Path(os.path.expanduser(os.environ.get('VOX_TOTAL_HOME') or '~/.vox-total'))
DIR = HOME / 'vendor' / 'huashu-art-motion'
ENGINE = DIR / 'scripts' / 'engine'
MARK = '<!-- vox-total: phông tiếng Việt -->'
GRAMMARS = ['t1_3b1b', 't2_keynote_ui', 't3_finance_chart', 'y1_kurzgesagt', 'y2_vox', 'y3_whiteboard', 'y4_storytime', 'y5_kinetic_type']
# Chữ Latin và tiếng Việt của các họ phông Huashu vẽ bằng Fira Sans (có sẵn trong engine của plugin, OFL).
# Chữ Hán vẫn dùng phông gốc nhờ unicode-range.
LATIN_VI = 'U+0000-024F, U+0300-036F, U+1E00-1EFF, U+2000-206F, U+20AB, U+20AC, U+2190-2193'
FIRA = {500: 'FiraSans-Medium.ttf', 700: 'FiraSans-Bold.ttf', 800: 'FiraSans-ExtraBold.ttf'}
FAMILIES = {'PuHui-Medium': [500], 'PuHui-Bold': [700], 'PuHui-Heavy': [800], 'PuHui-Black': [800], 'LXGWWenKai-500': [500],
            'NotoSansSC': [500, 700, 800], 'RobotoCondensed': [500, 700, 800], 'Inter': [500, 700, 800]}

def run(cmd, **k):
    return subprocess.run(cmd, check=True, **k)

def fonts_js():
    out = ['// vox-total: chữ Latin/tiếng Việt vẽ bằng Fira Sans, nạp sau fonts.js nên được ưu tiên trong vùng unicode này.', 'window.FONT_FACES = (window.FONT_FACES || []).concat([']
    for fam, ws in FAMILIES.items():
        for w in ws:
            desc = {'unicodeRange': LATIN_VI}
            if len(ws) > 1: desc['weight'] = str(w)
            out.append('  {family:%s, url:%s, desc:%s},' % (json.dumps(fam), json.dumps('lib/fonts/vi/' + FIRA[w]), json.dumps(desc)))
    return '\n'.join(out + [']);', ''])

def patch(d=DIR):
    """Vá bản cài: chép Fira Sans, thêm lib/fonts_vi.js và nạp nó trong clip.html ngay sau fonts.js. Chạy lại không sao."""
    e = d / 'scripts' / 'engine'; fd = e / 'lib' / 'fonts' / 'vi'; fd.mkdir(parents=True, exist_ok=True)
    src = PLUGIN / 'template' / 'render' / 'fonts'
    for f in list(FIRA.values()) + ['OFL-FiraSans.txt']: shutil.copy(src / f, fd / f)
    (e / 'lib' / 'fonts_vi.js').write_text(fonts_js(), encoding='utf-8')
    # Xuống dòng: bản gốc chỉ coi A–Z là chữ Latin nên tách "Một" giữa chữ có dấu; coi mọi chữ Latin có dấu là một từ.
    ty = e / 'lib' / 'typo.js'; t = ty.read_text(encoding='utf-8')
    old, new = "/[A-Za-z0-9.,%+\\-'’]+\\s*|", "/[\\p{Script=Latin}\\p{M}0-9.,%+\\-'’]+\\s*|"
    if old in t: ty.write_text(t.replace(old, new, 1), encoding='utf-8')
    elif new not in t: raise SystemExit('lib/typo.js đổi cấu trúc: chưa vá được cách xuống dòng tiếng Việt')
    for page in ('clip.html', 'index.html'):
        p = e / page; h = p.read_text(encoding='utf-8')
        if MARK in h: continue
        tag = '<script src="lib/fonts.js"></script>'
        if tag not in h: raise SystemExit('%s đổi cấu trúc (không thấy %s): chưa vá được phông tiếng Việt' % (page, tag))
        p.write_text(h.replace(tag, tag + '\n' + MARK + '\n<script src="lib/fonts_vi.js"></script>', 1), encoding='utf-8')

def status():
    if not (DIR / '.git').exists(): return {'cai': False, 'thu_muc': str(DIR), 'lenh': 'studio.py huashu install'}
    head = subprocess.run(['git', '-C', str(DIR), 'rev-parse', 'HEAD'], stdout=subprocess.PIPE, encoding='utf-8').stdout.strip()
    vi = MARK in (ENGINE / 'clip.html').read_text(encoding='utf-8')
    return {'cai': True, 'thu_muc': str(DIR), 'ban': head[:7], 'dung_ban_ghim': head == PIN, 'phong_viet': vi, 'ngu_phap': GRAMMARS}

def install():
    """Tải đúng bản đã ghim (không theo nhánh main), rồi vá phông. Đã có thì chỉ đưa về đúng bản và vá lại."""
    if not (DIR / '.git').exists():
        DIR.mkdir(parents=True, exist_ok=True)
        run(['git', '-C', str(DIR), 'init', '-q']); run(['git', '-C', str(DIR), 'remote', 'add', 'origin', REPO])
    head = subprocess.run(['git', '-C', str(DIR), 'rev-parse', 'HEAD'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding='utf-8').stdout.strip()
    if head != PIN:
        run(['git', '-C', str(DIR), 'fetch', '-q', '--depth', '1', 'origin', PIN])
        run(['git', '-C', str(DIR), 'checkout', '-q', '--force', 'FETCH_HEAD'])
    patch(); return status()

def python():
    """Python có playwright: venv của vox-total (studio.py install-env)."""
    p = HOME / 'venv' / 'bin' / 'python'
    if not p.exists(): raise SystemExit('chưa có môi trường dựng: chạy studio.py install-env')
    return str(p)

def check_spec(spec):
    s = json.loads(pathlib.Path(spec).read_text(encoding='utf-8')); bad = []
    if s.get('grammar') not in GRAMMARS: bad.append('grammar phải là một trong: ' + ', '.join(GRAMMARS))
    if not isinstance(s.get('duration'), (int, float)) or s['duration'] <= 0: bad.append('thiếu duration (giây)')
    if not s.get('cues'): bad.append('thiếu cues')
    if bad: raise SystemExit('%s: %s' % (spec, '; '.join(bad)))
    return s

def render(spec, out, alpha=False, stills=None):
    """Render một đoạn theo spec (hợp đồng ở references/09 của Huashu). alpha: ProRes 4444 nền trong suốt (.mov)."""
    st = status()
    if not st['cai'] or not st['phong_viet']: raise SystemExit('Huashu chưa cài hoặc chưa vá phông: chạy studio.py huashu install')
    s = check_spec(spec); out = pathlib.Path(out).resolve(); out.parent.mkdir(parents=True, exist_ok=True)
    if alpha and out.suffix != '.mov' and not stills: out = out.with_suffix('.mov')
    cmd = [python(), 'render.py', '--spec', str(pathlib.Path(spec).resolve()), '--out', str(out)] + (['--alpha'] if alpha else []) + (['--stills', stills] if stills else [])
    run(cmd, cwd=str(ENGINE), env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
    if not stills:
        d = probe(out)['duration']
        if abs(d - s['duration']) > 1.5 / s.get('fps', 30): raise SystemExit('độ dài đoạn %.2fs lệch spec %.2fs' % (d, s['duration']))
    return out

def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate:format=duration', '-of', 'json', str(f)], stdout=subprocess.PIPE, check=True, encoding='utf-8')
    j = json.loads(r.stdout); v = j['streams'][0]; n, dd = v['r_frame_rate'].split('/')
    return {'width': v['width'], 'height': v['height'], 'fps': float(n) / float(dd), 'duration': float(j['format']['duration'])}

def read_list(tsv):
    """Danh sách ghép: mỗi dòng `giây_bắt_đầu<TAB>file đoạn` (đường dẫn tương đối với file danh sách). Dòng # là ghi chú."""
    rows, base = [], pathlib.Path(tsv).resolve().parent
    for i, l in enumerate(pathlib.Path(tsv).read_text(encoding='utf-8').splitlines(), 1):
        l = l.strip()
        if not l or l.startswith('#'): continue
        p = re.split(r'\t+|\s{2,}', l)
        try: at = float(p[0])
        except (ValueError, IndexError): raise SystemExit('%s dòng %d: cần "giây<TAB>file"' % (tsv, i))
        f = pathlib.Path(p[1]) if len(p) > 1 else None
        if not f: raise SystemExit('%s dòng %d: thiếu file' % (tsv, i))
        f = f if f.is_absolute() else base / f
        if not f.exists(): raise SystemExit('%s dòng %d: không có file %s' % (tsv, i, f))
        rows.append((at, f))
    return sorted(rows)

def plan(base_info, rows):
    """Kiểm chỗ đặt và dựng bộ lọc ffmpeg: đoạn phủ lên video Lemo đúng [giây, giây+độ dài]. Trả (bộ lọc, các cảnh báo)."""
    W, H, dur = base_info['width'], base_info['height'], base_info['duration']; warn, spans = [], []
    for at, f in rows:
        d = probe(f)['duration']; spans.append((at, at + d, f))
        if at + d > dur + 0.05: raise SystemExit('%s: đặt ở %.2fs dài %.2fs, vượt độ dài video %.2fs' % (f.name, at, d, dur))
    for (a0, a1, fa), (b0, b1, fb) in zip(spans, spans[1:]):
        if b0 < a1 - 0.01: raise SystemExit('%s và %s chồng nhau (%.2f–%.2f và %.2f–%.2f)' % (fa.name, fb.name, a0, a1, b0, b1))
    total = sum(b - a for a, b, _ in spans)
    if dur and total / dur > 0.4: warn.append('đoạn Huashu chiếm %.0f%% thời lượng; Lemo vẫn phải là phần chính' % (100 * total / dur))
    chain, last = [], '0:v'
    for k, (a, b, f) in enumerate(spans, 1):
        chain.append('[%d:v]scale=%d:%d:force_original_aspect_ratio=decrease,pad=%d:%d:(ow-iw)/2:(oh-ih)/2:color=black@0,format=yuva420p,setpts=PTS-STARTPTS+%.3f/TB[h%d]' % (k, W, H, W, H, a, k))
        chain.append("[%s][h%d]overlay=eof_action=pass:enable='between(t,%.3f,%.3f)'[o%d]" % (last, k, a, b - 0.001, k)); last = 'o%d' % k
    return ';'.join(chain), last, spans, warn

def splice(base, tsv, out):
    """Ghép các đoạn trong danh sách lên video Lemo. Giữ âm thanh của video Lemo (nếu có), mã hóa lại yuv420p."""
    info = probe(base); rows = read_list(tsv)
    if not rows: raise SystemExit('danh sách ghép trống')
    fc, last, spans, warn = plan(info, rows)
    cmd = ['ffmpeg', '-y', '-v', 'error', '-i', str(base)] + sum((['-i', str(f)] for _, _, f in spans), []) + \
          ['-filter_complex', fc, '-map', '[%s]' % last, '-map', '0:a?', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '%g' % info['fps'], '-c:a', 'copy', str(out)]
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True); run(cmd)
    got = probe(out)['duration']
    if abs(got - info['duration']) > 0.1: raise SystemExit('video ghép dài %.2fs, khác video Lemo %.2fs' % (got, info['duration']))
    return spans, warn

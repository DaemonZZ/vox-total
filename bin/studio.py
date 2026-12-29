#!/usr/bin/env python3
"""vox-total: cấu hình kênh, khóa API, thư mục video. Chỉ dùng thư viện chuẩn."""
import argparse, json, os, sys, shutil, subprocess
ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
H = os.path.expanduser(os.environ.get('VOX_TOTAL_HOME') or '~/.vox-total')
CFG, SEC = os.path.join(H, 'config.json'), os.path.join(H, 'secrets.env')
KEYS = {'work_dir','subtitle_locale','channel','host','language','voice_style','logo','logo_corner','logo_opacity','storage','storage_dir',
        'voice_provider','voice_id','voice_speed','image_provider','animation_provider','music_provider','style',
        'channel_dir','video_dir','script_dir','short_dir','library_path','library_sheet','channel_no','model_script','model_build','model_review','model_design','model_qa','model_hard','model_mech','effort_script','kieu_video','thumb_style','short_library_sheet','short_library_path','short_font'}
DEFAULT = {'logo_corner':'top-right','logo_opacity':0.35,'storage':'local','voice_speed':1.0,'style':'lemo-hon-hop',
           'animation_provider':'khong','model_script':'claude-opus-5-5','model_build':'claude-sonnet-5-5',
           # phân việc theo model (người dùng chốt 18/12/2026): chấm độc lập, thiết kế (bảng cảnh, ý thumbnail), soi video, cảnh khó, việc cơ học
           'model_review':'claude-fable-5-2','model_design':'claude-opus-5-5','model_qa':'claude-opus-5-5','model_hard':'claude-opus-5-5','model_mech':'claude-haiku-5-5','effort_script':'high'}

# Nhiều kênh: config.json = {version, active, channels:{tên: cấu hình phẳng}} + bản sao phẳng của kênh đang dùng ở gốc (để bản plugin cũ vẫn đọc được).
FORCE = [None]   # kênh chọn cho lần chạy này (--channel, hoặc suy từ số video)

def _raw():
    try: return json.load(open(CFG, encoding='utf-8'))
    except FileNotFoundError: return {}

def _migrate(r):
    if 'channels' in r: return r
    if r.get('channel'): return {'version': 2, 'active': r['channel'], 'channels': {r['channel']: r}}
    return {'version': 2, 'active': '', 'channels': {}}

# Kênh của từng session: đọc lại MỖI LẦN chạy lệnh theo thứ tự --channel > VOX_CHANNEL > gắn kênh của session (khóa theo CLAUDE_CODE_SESSION_ID) > kênh chung của máy.
import re

def _sid(): return re.sub(r'[^A-Za-z0-9_-]', '', os.environ.get('CLAUDE_CODE_SESSION_ID', ''))

def _pin_file(): return os.path.join(H, 'sessions', _sid() + '.json')

def _pin_get(r):
    if not _sid(): return None
    try: n = json.load(open(_pin_file(), encoding='utf-8')).get('channel')
    except Exception: return None
    return n if n in r.get('channels', {}) else None

def _pin_set(name):
    if not _sid(): return False
    d = os.path.join(H, 'sessions'); os.makedirs(d, exist_ok=True)
    json.dump({'channel': name, 'at': datetime.datetime.now().isoformat(timespec='seconds')}, open(_pin_file(), 'w', encoding='utf-8'), ensure_ascii=False)
    import time   # dọn file gắn kênh của session cũ (>30 ngày)
    for f in os.listdir(d):
        fp = os.path.join(d, f)
        if time.time() - os.path.getmtime(fp) > 30 * 86400:
            try: os.remove(fp)
            except OSError: pass
    return True

def _session_channel(r):
    """(tên kênh, nguồn): env | session | chung."""
    e = os.environ.get('VOX_CHANNEL')
    if e: return e, 'env'
    p = _pin_get(r)
    if p: return p, 'session'
    return r.get('active'), 'chung'

def _cur(r): return FORCE[0] or _session_channel(r)[0]

def load():
    r = _migrate(_raw()); n = _cur(r)
    if FORCE[0] and FORCE[0] not in r['channels']: sys.exit('không có kênh "%s" (xem: studio.py channels)' % FORCE[0])
    return dict(r['channels'].get(n, {}))

def save(c, make_active=False):
    r = _migrate(_raw()); n = c.get('channel') or _cur(r)
    if not n: sys.exit('chưa có tên kênh')
    r['channels'][n] = c
    if make_active or not r.get('active'): r['active'] = n
    mirror = dict(r['channels'].get(r['active'], {}))
    out = dict(mirror, version=2, active=r['active'], channels=r['channels'])
    os.makedirs(H, exist_ok=True); json.dump(out, open(CFG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

def _channel_of_video(so):
    r = _migrate(_raw()); act = _session_channel(r)[0]
    cands = [n for n, cfg in r['channels'].items() if os.path.isdir(os.path.join(work_root(cfg), n, so))]
    if not cands: return None
    if act in cands or len(cands) == 1: return act if act in cands else cands[0]
    sys.exit('video %s có ở nhiều kênh (%s): thêm --channel "<kênh>"' % (so, ', '.join(cands)))

def cmd_channels(a):
    r = _migrate(_raw())
    print(json.dumps({'dang_dung': r.get('active'), 'kenh': [{'ten': n, 'thu_muc_kenh': cfg.get('channel_dir', ''), 'thu_vien': cfg.get('library_sheet') or cfg.get('library_path') or '',
                      'phong_cach': cfg.get('style', '')} for n, cfg in r['channels'].items()]}, ensure_ascii=False, indent=2))

def cmd_use(a):
    r = _migrate(_raw())
    if a.name not in r['channels']: sys.exit('không có kênh "%s" (xem: studio.py channels)' % a.name)
    FORCE[0] = a.name
    if getattr(a, 'glob', False) or not _sid():
        save(r['channels'][a.name], make_active=True); print('đang dùng kênh %s (chung cho cả máy)' % a.name)
    else:
        _pin_set(a.name); print('session này dùng kênh %s (các session khác không đổi; thêm --global nếu muốn đổi kênh chung của máy)' % a.name)

def cmd_add_channel(a):
    r = _migrate(_raw())
    if a.name in r['channels']: sys.exit('kênh "%s" đã có: dùng studio.py use' % a.name)
    base = {}
    if a.copy_from:
        if a.copy_from not in r['channels']: sys.exit('không có kênh "%s"' % a.copy_from)
        # chỉ chép lựa chọn kỹ thuật (nhà cung cấp, thư mục làm việc, ngôn ngữ), không chép thư mục, thư viện, logo, văn phong của kênh kia
        for k in ('work_dir', 'language', 'subtitle_locale', 'voice_provider', 'voice_speed', 'image_provider', 'animation_provider', 'music_provider', 'style', 'model_script', 'model_build', 'model_review', 'model_design', 'model_qa', 'model_hard', 'model_mech', 'effort_script', 'storage'):
            if k in r['channels'][a.copy_from]: base[k] = r['channels'][a.copy_from][k]
    base['channel'] = a.name
    for k, v in DEFAULT.items(): base.setdefault(k, v)
    FORCE[0] = a.name; save(base, make_active=not r.get('active')); _pin_set(a.name)
    print('đã thêm kênh', a.name, '(session này đang dùng kênh đó); chạy tiếp setup cho kênh này')

def work_root(c):
    return os.path.expanduser(c.get('work_dir') or '~/vox-total-work')

def missing(c):
    need = ['channel','host','language','storage_dir','voice_provider','image_provider']
    return [k for k in need if not c.get(k)]

def _link():
    """Stable path ~/.vox-total/plugin -> plugin root, so skills can call bin/studio.py by a fixed path."""
    try:
        os.makedirs(H, exist_ok=True); l = os.path.join(H, 'plugin')
        if os.path.realpath(l) != ROOT:
            if os.path.islink(l) or os.path.exists(l): os.remove(l)
            os.symlink(ROOT, l)
    except OSError: pass

def cmd_status(a):
    _link()
    c = load(); m = missing(c); r = _migrate(_raw()); others = [n for n in r['channels'] if n != c.get('channel')]
    keys = sorted(k.split('=')[0] for k in open(SEC).read().split() ) if os.path.exists(SEC) else []
    if a.brief:
        print('vox-total: ' + ('chưa setup, chạy /vox-total:setup' if m else f'kênh "{c["channel"]}" sẵn sàng') + (' (kênh khác: %s)' % ', '.join(others) if others else '')
              + (' | session này chưa chọn kênh: chạy /vox-total:kenh' if others and _session_channel(r)[1] == 'chung' else '')); return
    print(json.dumps({'config': c, 'kenh_khac': others, 'thieu': m, 'khoa_da_luu': keys,
                      'ffmpeg': bool(shutil.which('ffmpeg'))}, ensure_ascii=False, indent=2))

KIEU = ('day-du', 'clone-nhanh')   # kiểu làm video mặc định của kênh

def cmd_kieu(a):
    c = load()
    if a.value:
        c['kieu_video'] = a.value; save(c)
    print(c.get('kieu_video') or 'chưa chọn')

THUMB_STYLE = ('anh-that', 'anh-ve')   # phong cách thumbnail mặc định của kênh; khớp references/phong-cach.md của youtube-thumbnail

def cmd_set(a):
    c = load()
    for kv in a.pairs:
        k, _, v = kv.partition('=')
        if k not in KEYS: sys.exit(f'khóa cấu hình lạ: {k}')
        if k == 'channel' and c.get('channel') and c['channel'] != v: sys.exit('đang ở kênh "%s": thêm kênh khác bằng studio.py add-channel "%s", không đổi tên bằng set' % (c['channel'], v))
        if k == 'kieu_video' and v not in KIEU: sys.exit('kieu_video chỉ nhận: ' + ', '.join(KIEU))
        if k == 'thumb_style' and v and v not in THUMB_STYLE: sys.exit('thumb_style chỉ nhận: ' + ', '.join(THUMB_STYLE))
        c[k] = float(v) if k in ('voice_speed','logo_opacity') else v
    for k, v in DEFAULT.items(): c.setdefault(k, v)
    save(c); print('đã lưu', ', '.join(p.split('=')[0] for p in a.pairs))

def cmd_set_key(a):
    v = sys.stdin.read().strip()
    if not v: sys.exit('khóa rỗng (đưa qua stdin)')
    os.makedirs(H, exist_ok=True)
    lines = [l for l in (open(SEC).read().splitlines() if os.path.exists(SEC) else []) if not l.startswith(a.name+'=')]
    lines.append(f'{a.name}={v}'); open(SEC,'w').write('\n'.join(lines)+'\n'); os.chmod(SEC, 0o600)
    print('đã lưu khóa', a.name)

def _resolve_ref(c, r):
    """Đường dẫn tài liệu văn phong: {kênh} = thư mục kênh, {workspace} = thư mục chứa các kênh; nhờ vậy đổi máy không hỏng."""
    ch = os.path.expanduser(c.get('channel_dir') or ''); ws = os.path.dirname(ch) if ch else ''
    return os.path.expanduser(r.replace('{kênh}', ch).replace('{workspace}', ws))

def _portable_ref(c, path):
    ch = os.path.expanduser(c.get('channel_dir') or ''); ws = os.path.dirname(ch) if ch else ''
    p = os.path.realpath(os.path.expanduser(path)); chr_, wsr = os.path.realpath(ch) if ch else '', os.path.realpath(ws) if ws else ''
    if chr_ and p.startswith(chr_ + os.sep): return '{kênh}' + p[len(chr_):]
    if wsr and p.startswith(wsr + os.sep): return '{workspace}' + p[len(wsr):]
    return path

def _style_json(c):
    f = os.path.join(_style_dir(c), 'style.json')
    if not os.path.exists(f): cmd_style_path(argparse.Namespace())
    return f, json.load(open(f, encoding='utf-8'))

def cmd_style_ref(a):
    c = load(); f, s = _style_json(c); refs = s.setdefault('style_refs', [])
    if a.action == 'add':
        if not a.path: sys.exit('thiếu đường dẫn')
        p = os.path.expanduser(a.path)
        if not os.path.exists(p): sys.exit('không có file/thư mục: %s' % p)
        r = _portable_ref(c, p)
        if r not in refs: refs.append(r)
        s['style_handbook'] = True
    elif a.action == 'new':
        d = _style_dir(c); t = os.path.join(d, 'so_tay_van_phong.md')
        if not os.path.exists(t): shutil.copy(os.path.join(ROOT, 'profile-template', 'so_tay_van_phong.md'), t)
        r = _portable_ref(c, t)
        if r not in refs: refs.append(r)
        s['style_handbook'] = True
    elif a.action == 'shared':
        # thư mục văn phong dùng chung của cả Workspace: mọi file .md trong đó được nối vào kênh; a.path (nếu có) là file chép vào (không ghi đè)
        ch = os.path.expanduser(c.get('channel_dir') or '')
        if not ch: sys.exit('kênh chưa có channel_dir: chạy init-tree trước')
        d = os.path.join(os.path.dirname(ch), 'Văn phong chung'); os.makedirs(d, exist_ok=True)
        if a.path:
            src = os.path.expanduser(a.path); dst = os.path.join(d, os.path.basename(src))
            if os.path.exists(src) and not os.path.exists(dst): shutil.copy(src, dst)
        for x in sorted(os.listdir(d)):
            if x.endswith('.md'):
                r = _portable_ref(c, os.path.join(d, x))
                if r not in refs: refs.append(r)
        s['style_handbook'] = True
    elif a.action == 'off': s['style_handbook'] = False
    elif a.action == 'on': s['style_handbook'] = True
    elif a.action == 'portable':
        s['style_refs'] = [_portable_ref(c, _resolve_ref(c, r)) if os.path.exists(_resolve_ref(c, r)) else r for r in refs]
    json.dump(s, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    on = s.get('style_handbook', True)
    print(json.dumps({'so_tay_van_phong': 'bật' if on else 'tắt', 'tai_lieu': [{'ghi': r, 'duong_dan': _resolve_ref(c, r), 'co': os.path.exists(_resolve_ref(c, r))} for r in s['style_refs']]}, ensure_ascii=False, indent=2))

def _style_dir(c):
    """Thư mục văn phong của kênh: nơi cũ (storage_dir/<kênh>/style) nếu đã có, không thì <thư mục kênh>/style."""
    legacy = os.path.join(os.path.expanduser(c['storage_dir']), c['channel'], 'style')
    if os.path.exists(os.path.join(legacy, 'style.json')) or not c.get('channel_dir'): return legacy
    return os.path.join(os.path.expanduser(c['channel_dir']), 'style')

def cmd_style_path(a):
    c = load(); m = missing(c)
    if m: sys.exit('not set up, missing: ' + ', '.join(m))
    d = _style_dir(c)
    os.makedirs(d, exist_ok=True)
    tpl = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'profile-template')
    for f in ('style.json', 'voice.md', 'notebook.md'):
        if not os.path.exists(os.path.join(d, f)): shutil.copy(os.path.join(tpl, f), os.path.join(d, f))
    # bổ sung khóa mới của mẫu vào style.json cũ, không đổi khóa đã có
    sf = os.path.join(d, 'style.json'); s = json.load(open(sf, encoding='utf-8'))
    t = json.load(open(os.path.join(tpl, 'style.json'), encoding='utf-8'))
    add = [k for k in t if k not in s]
    if add:
        for k in add: s[k] = t[k]
        json.dump(s, open(sf, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print('style.json: thêm khóa mới ' + ', '.join(add), file=sys.stderr)
    # cảnh báo khi văn phong kênh chưa có ở đâu cả
    blank = open(os.path.join(d, 'voice.md'), encoding='utf-8').read().strip() == open(os.path.join(tpl, 'voice.md'), encoding='utf-8').read().strip()
    refs = [_resolve_ref(c, r) for r in s.get('style_refs', [])] if s.get('style_handbook', True) else []
    gone = [r for r in refs if not os.path.exists(r)]
    if gone and s.get('style_handbook', True): print('CẢNH BÁO: style_refs trỏ tới file không có: ' + ', '.join(gone), file=sys.stderr)
    if s.get('style_handbook', True) and blank and not [r for r in refs if os.path.exists(r)]:
        print('CẢNH BÁO: voice.md vẫn là mẫu trống và style_refs rỗng: kênh chưa có văn phong. Hỏi người dùng văn phong nằm ở đâu (ghi vào style_refs) hoặc điền voice.md trước khi viết.', file=sys.stderr)
    les = _ret_lessons(d)
    if les: print('BÀI HỌC GIỮ CHÂN CẦN TRÁNH (%d video gần nhất):\n%s' % (len(les), '\n'.join(les)), file=sys.stderr)
    print(d)

def _gates():
    return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gates.json'), encoding='utf-8'))['gates']

def _vdir(so):
    c = load(); d = os.path.join(work_root(c), c.get('channel',''), so)
    if not os.path.isdir(d): sys.exit('no video folder')
    return d

def _is_quick(d):
    try: return bool(json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8')).get('nhanh'))
    except Exception: return False

def _auto(d):
    try: return json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8')).get('auto')
    except Exception: return None

def _gate(gid):
    return next(g for g in _gates() if g['id'] == gid or (g['id'].endswith('*') and gid.startswith(g['id'][:-1])))

def _etype(g, auto):
    """Loại cổng thực tế: khi auto bật, cổng có auto_type thì agent tự quyết (có điều kiện escalate_if)."""
    return g.get('auto_type') if auto and g.get('auto_type') else g['type']

def _known(gid):
    return any(g['id'] == gid or (g['id'].endswith('*') and gid.startswith(g['id'][:-1])) for g in _gates())

def _ret():
    """Module máy kiểm nhịp giữ chân (skills/script/check_retention.py)."""
    import importlib.util
    sp = importlib.util.spec_from_file_location('check_retention', os.path.join(ROOT, 'skills', 'script', 'check_retention.py'))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def _log_signs(d, so):
    """Chốt kịch bản xong: ghi số lần dùng từng khuôn câu vào <văn phong kênh>/khuon_cau.json để video sau so. Lỗi ở đây không được làm hỏng việc chốt."""
    import importlib.util, datetime
    try:
        sf = os.path.join(_style_dir(load()), 'style.json'); f = os.path.join(d, 'script', '08_final.txt')
        if _vmeta(d).get('short') or not os.path.exists(sf) or not os.path.exists(f): return
        sp = importlib.util.spec_from_file_location('check_ai_signs', os.path.join(ROOT, 'skills', 'script', 'check_ai_signs.py'))
        m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); c = m.config(sf)
        if c['on']: m.record(m.read(f), c, os.path.join(os.path.dirname(sf), 'khuon_cau.json'), os.path.basename(os.path.normpath(d)), datetime.datetime.now().isoformat(timespec='seconds'))
    except Exception as e: print('CẢNH BÁO: chưa ghi được nhật ký khuôn câu (%s); cổng vẫn đã duyệt' % e, file=sys.stderr)

def _latest(d, pat):
    """File mới nhất theo số _vN trong tên (không có số = 1)."""
    fs = glob.glob(os.path.join(d, 'script', pat))
    return max(fs, key=lambda f: int((re.findall(r'_v(\d+)\.', os.path.basename(f)) or ['1'])[0])) if fs else None

def _retention_gate(d, gid):
    """Kênh bật retention: cổng dàn ý, đánh giá, chốt kịch bản chỉ qua khi máy kiểm nhịp không còn lỗi. Tắt, hoặc Short: không làm gì."""
    if gid not in ('outline_approved', 'review_decision', 'script_locked') or _vmeta(d).get('short'): return
    sf = os.path.join(_style_dir(load()), 'style.json')
    if not os.path.exists(sf): return
    m = _ret()
    if not m.enabled(sf): return
    st, r = m.config(sf); of = os.path.join(d, 'script', '04_outline.md'); outline = m.read(of) if os.path.exists(of) else ''; err = []
    if gid == 'outline_approved': err = m.check_outline(outline, st, r)[0]
    else:
        f = _latest(d, '05_merged_v*.txt') if gid == 'review_decision' else os.path.join(d, 'script', '08_final.txt')
        err = m.check_draft(m.read(f), st, r, outline)['err']
        if gid == 'review_decision':
            rv = _latest(d, '06_review_independent*.md')
            pts = re.findall(r'(?im)^\W*giữ chân\W*?\s*:\W*(\d+(?:[.,]\d+)?)\W*/\s*10\b', m.read(rv))
            if not pts: err.append('%s chưa có dòng "Giữ chân: X/10"' % os.path.basename(rv))
            elif float(pts[-1].replace(',', '.')) < r['min_review_score']: err.append('điểm nhóm Giữ chân %s/10, dưới ngưỡng %s (điểm trung bình đạt cũng không qua)' % (pts[-1], r['min_review_score']))
    if err: sys.exit('chưa thể duyệt %s, nhịp giữ chân chưa đạt:\n- %s\nSửa rồi duyệt lại. Chỉ khi người dùng chủ động chấp nhận: --by user --skip-retention "<lý do>"' % (gid, '\n- '.join(err)))

def _titles_gate(d, gid):
    """Cổng chọn tiêu đề chỉ qua khi script/data/titles.md cho thấy đã đi đủ quy trình (skills/seo/scripts/check_titles.py)."""
    if gid not in ('thumb_concept', 'seo_title'): return
    import importlib.util
    sp = importlib.util.spec_from_file_location('check_titles', os.path.join(ROOT, 'skills', 'seo', 'scripts', 'check_titles.py'))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    err = m.check(open(os.path.join(d, 'script', 'data', 'titles.md'), encoding='utf-8').read())
    if err: sys.exit('chưa thể duyệt %s, tiêu đề chưa đi đủ quy trình:\n- %s\nMẫu: skills/seo/references/titles-template.md. Người dùng tự viết tiêu đề thì ghi dòng "Người dùng tự đặt: <tiêu đề>"' % (gid, '\n- '.join(err)))

def _steps_gate(d, gid, st, so):
    """Cổng thumbnail và SEO chỉ qua khi các bước hay bị sót đã có dấu vết thật (không chỉ có file kết quả).
    Chỉ người dùng mới bỏ qua được: --by user --skip-steps "<lý do>"."""
    if gid not in ('thumb_checks_passed', 'thumb_approved', 'seo_research', 'seo_title'): return
    c = load(); err = []; sh = bool(_vmeta(d).get('short'))
    tdir = os.path.join(d, 'thumb')
    want = ['thumbnail_portrait_text.png', 'thumbnail_portrait_notext.png'] if sh else \
           ['thumbnail_landscape_text.png', 'thumbnail_landscape_notext.png', 'thumbnail_portrait_text.png', 'thumbnail_portrait_notext.png']
    thumbs = [os.path.join(tdir, f) for f in want]
    newest = max([os.path.getmtime(f) for f in thumbs if os.path.exists(f)] or [0])
    if gid in ('thumb_checks_passed', 'thumb_approved'):
        miss = [f for f in want if not os.path.exists(os.path.join(tdir, f))]
        if miss: err.append('thiếu ảnh cuối trong thumb/: ' + ', '.join(miss))
        for f in ('so_canh.png', 'tv.png'):
            p = os.path.join(tdir, f)
            if not os.path.exists(p): err.append('chưa soi bản cuối cạnh đối thủ: thiếu thumb/%s (chạy so_canh.py --anh <ảnh ngang có chữ> rồi chép so_canh.png, tv.png, doi_thu.md vào thumb/)' % f)
            elif os.path.getmtime(p) + 1 < newest: err.append('thumb/%s cũ hơn ảnh cuối: ảnh đã đổi sau lần soi, soi lại bản đang dùng' % f)
    if gid == 'thumb_approved':
        ck = st.get('thumb_checks_passed')
        if ck:
            import datetime
            if datetime.datetime.fromisoformat(ck['at']).timestamp() + 1 < newest:
                err.append('thumb_checks_passed được ghi trước khi ảnh cuối đổi: reset rồi soi và ghi lại cho đúng bản')
        if c.get('storage') == 'drive':
            docs = os.path.join(_dest(c, so), DOCS)
            if not glob.glob(os.path.join(glob.escape(docs), '%s - Thumbnail*' % so)):
                err.append('chưa có Doc "%s - Thumbnail + tiêu đề: …" trong Tài liệu (phương án, lượt chọn, bản cuối, kết quả soi)' % so)
        ctr = os.path.expanduser('~/.youtube-thumbnail/ctr')
        if os.path.isdir(ctr):
            f = os.path.join(ctr, c.get('channel', '').lower().replace(' ', '-') + '.csv')
            rows = open(f, encoding='utf-8').read() if os.path.exists(f) else ''
            if not re.search(r'(?m)^[^\n]*\b%s\b' % re.escape(so), rows):
                err.append('chưa ghi video %s vào sổ CTR (so_ctr.py "<kênh>" ghi --video %s --tieu-de … --chu … --anh …)' % (so, so))
    if gid in ('seo_research', 'seo_title'):
        ev = os.path.join(d, 'script', 'data', 'seo-keywords.md')
        t = open(ev, encoding='utf-8').read().lower() if os.path.exists(ev) else ''
        kinds = {'gợi ý YouTube': r'youtube', 'gợi ý Google': r'google', 'câu hỏi người tìm ("Mọi người cũng hỏi" hoặc nguồn thay thế)': r'mọi người cũng hỏi|people also ask|paa',
                 'top video': r'top video|so_canh|ytsearch', 'tags của video top': r'tags?\b.*(video top|yt-dlp)|yt-dlp', 'xu hướng (Trends)': r'trends|xu hướng'}
        lack = [k for k, rx in kinds.items() if not re.search(rx, t)]
        if lack: err.append('seo-keywords.md không nhắc tới nguồn: %s (đã dùng thì ghi kết quả, không lấy được thì ghi rõ "không lấy được" và thay bằng gì)' % '; '.join(lack))
    if gid == 'seo_title':
        mf = os.path.join(d, 'script', '10_metadata.md')
        md = open(mf, encoding='utf-8').read()
        kw = re.search(r'(?im)^\s*-\s*\*\*main:\*\*\s*(.+)$', md)
        if kw:
            import subprocess
            r = subprocess.run([sys.executable, os.path.join(ROOT, 'skills', 'seo', 'scripts', 'check_metadata.py'), mf, '--keyword', kw.group(1).strip()] + (['--short'] if sh else []), capture_output=True, text=True)
            if r.returncode != 0 or re.search(r'(?m)^ERROR', r.stdout): err.append('check_metadata.py còn lỗi:\n  ' + '\n  '.join(l for l in r.stdout.splitlines() if l.startswith('ERROR')))
        else: err.append('10_metadata.md thiếu dòng "- **Main:** <từ khóa chính>"')
        s8 = re.search(r'(?ims)^##\s*8\..*?(?=^##\s)', md)
        if not s8 or not re.search(r'(?i)\bAI\b|tổng hợp|altered|synthetic', s8.group(0)):
            err.append('mục 8 (cài đặt đăng) chưa khai báo nội dung thay đổi hoặc tổng hợp (hình AI, giọng tổng hợp, nhạc AI)')
        doc = (not sh) and (os.path.isdir(os.path.join(d, 'script', 'short')) or glob.glob(os.path.join(glob.escape(d), 'out', '*doc*.mp4')))
        if doc and not re.search(r'(?im)^##\s*\d+\.\s*.*(bản dọc|short)', md):
            err.append('video có bản dọc mà 10_metadata.md chưa có mục "Bản dọc" (tiêu đề, caption, hashtag #Shorts, tags)')
    if err: sys.exit('chưa thể duyệt %s, còn thiếu bước:\n- %s\nLàm bù rồi duyệt lại. Chỉ khi người dùng chủ động chấp nhận: --by user --skip-steps "<lý do>"' % (gid, '\n- '.join(err)))

def _prereq(d, g, gid, st):
    """Chặn duyệt cổng khi thiếu file bắt buộc hoặc cổng trước chưa duyệt."""
    n = gid.split(':', 1)[1] if ':' in gid else ''
    if gid == 'cluster_chosen' and _is_quick(d):   # clone nhanh: không có bước từ khóa/cụm, ý gốc là video người dùng đưa
        g = dict(g, requires=['data/source_transcript.txt', 'script/00_source_notes.md'])
    if gid == 'cluster_chosen' and _is_sdl(d):   # Short độc lập: không có bước từ khóa/cụm, chỉ cần chốt góc kể và có tài liệu của video chính
        g = dict(g, requires=['script/02_goc.md', 'data/chinh/final.txt'])
    miss = [r.replace('{N}', n) for r in g.get('requires', []) if not os.path.exists(os.path.join(d, r.replace('{N}', n)))]
    if miss: sys.exit('chưa thể duyệt %s, thiếu file: %s' % (gid, ', '.join(miss)))
    need = [x for x in g.get('after', []) if x not in st]
    if gid.startswith('part:') and n.isdigit() and int(n) > 0 and 'part:%d' % (int(n) - 1) not in st:
        need.append('part:%d' % (int(n) - 1))
    if need: sys.exit('chưa thể duyệt %s, cần duyệt trước: %s' % (gid, ', '.join(need)))

def cmd_gate(a):
    import datetime
    d = _vdir(a.so); f = os.path.join(d, 'gates.json')
    st = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    if a.action == 'list':
        out = [{'id': g['id'], 'type': g['type'], 'skill': g['skill'], 'label': g['label'],
                'approved': (g['id'] in st) if '*' not in g['id'] else sorted(k for k in st if k.startswith(g['id'][:-1]))}
               for g in _gates()]
        print(json.dumps(out, ensure_ascii=False, indent=2)); return
    if not a.gate or not _known(a.gate): sys.exit('unknown gate: %s' % a.gate)
    if a.action == 'check':
        sys.exit(0 if a.gate in st else 1)
    if a.action == 'approve':
        g = _gate(a.gate)
        if not a.by: sys.exit('--by user|agent is required')
        auto = _auto(d)
        if auto is None: sys.exit('auto mode not chosen for this video: ask the user, then run: studio.py auto <id> on|off')
        strict = not auto
        if a.by == 'agent' and (_etype(g, auto) == 'user' or strict):
            sys.exit('this gate needs the user (type=%s, auto mode %s): ask them, then approve --by user' % (_etype(g, auto), 'off' if strict else 'on'))
        if a.by == 'agent' and not a.note: sys.exit('agent decisions need --note with the reason')
        if a.external:
            if a.gate != 'script_locked': sys.exit('--external chỉ dùng cho script_locked (kịch bản có sẵn, không đi qua quy trình kịch bản)')
            if a.by != 'user': sys.exit('--external cần người dùng xác nhận: --by user')
            if not os.path.exists(os.path.join(d, 'script', '08_final.txt')): sys.exit('thiếu script/08_final.txt')
        else:
            _prereq(d, g, a.gate, st)
            _titles_gate(d, a.gate)
            ss = getattr(a, 'skip_steps', None)
            if ss and a.by != 'user': sys.exit('--skip-steps cần người dùng quyết: --by user')
            if not ss: _steps_gate(d, a.gate, st, a.so)
            skip = getattr(a, 'skip_retention', None)
            if skip and a.by != 'user': sys.exit('--skip-retention cần người dùng quyết: --by user')
            if not skip: _retention_gate(d, a.gate)
        st[a.gate] = {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': a.by, 'note': a.note or ''}
        if getattr(a, 'skip_retention', None): st[a.gate]['bo_qua_nhip'] = a.skip_retention
        if getattr(a, 'skip_steps', None): st[a.gate]['bo_qua_buoc'] = a.skip_steps
        hook = GATE_STATUS.get(a.gate)
    elif a.action == 'reset':
        st.pop(a.gate, None)
    json.dump(st, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); print(a.action, a.gate)
    if a.action == 'approve' and a.gate == 'script_locked': _log_signs(d, a.so)
    if a.action == 'approve' and hook: _lib_hook(a.so, hook)

def cmd_style_check(a):
    c = load(); m = missing(c)
    if m: sys.exit('not set up, missing: ' + ', '.join(m))
    f = os.path.join(_style_dir(c), 'style.json')
    if not os.path.exists(f): cmd_style_path(a)
    s = json.load(open(f, encoding='utf-8'))
    if a.value in ('on', 'off'):
        s['style_check'] = (a.value == 'on')
        json.dump(s, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('on' if s.get('style_check', True) else 'off')

def cmd_retention_check(a):
    """Bật/tắt kiểm nhịp giữ chân của kênh. Bật: chép mẫu câu theo ngôn ngữ kênh vào style.json, không đè giá trị kênh đã có."""
    c = load(); m = missing(c)
    if m: sys.exit('not set up, missing: ' + ', '.join(m))
    f, s = _style_json(c)
    if a.value:
        r = s.get('retention') or {}
        if a.value == 'on':
            full = _ret().config(dict(s, retention={}))[1]
            for k in full: r.setdefault(k, full[k])
        r['enabled'] = a.value == 'on'; s['retention'] = r
        json.dump(s, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        if a.value == 'on' and (s.get('cta') or {}).get('soft_subscribe_after_opening', 'off') == 'off':
            print('lưu ý: cta.soft_subscribe_after_opening đang là off nên vị trí lời mời đăng ký chỉ được nhắc (REVIEW), không chặn', file=sys.stderr)
    print('on' if (s.get('retention') or {}).get('enabled') else 'off')

def _video_text(c, so):
    """(kịch bản chốt, đường dẫn SRT) của video: thư mục làm việc, hoặc thư mục giao hàng + gói nguồn nếu đã dọn."""
    import tarfile
    d = os.path.join(work_root(c), c.get('channel', ''), so); f = os.path.join(d, 'script', '08_final.txt')
    text = open(f, encoding='utf-8').read() if os.path.exists(f) else None
    srt = os.path.join(d, 'data', 'fixed.srt')
    if not os.path.exists(srt): srt = next(iter(sorted(glob.glob(os.path.join(glob.escape(_dest(c, so)), so + '_*.srt')))), None)
    if text is None and os.path.exists(_pack_path(c, so)):
        with tarfile.open(_pack_path(c, so)) as t:
            n = next((x for x in t.getmembers() if x.isfile() and x.name.endswith('script/08_final.txt')), None)
            if n: text = t.extractfile(n).read().decode('utf-8')
    return text, srt

RET_HEAD = '## Giữ chân '

def _ret_lessons(d):
    """3 mục số liệu giữ chân gần nhất trong notebook.md của kênh."""
    f = os.path.join(d, 'notebook.md')
    if not os.path.exists(f): return []
    b = [x.strip() for x in re.split(r'(?m)^(?=#{1,3} )', open(f, encoding='utf-8').read()) if x.startswith(RET_HEAD)]
    return b[-3:]

def cmd_retention(a):
    """Ghi số liệu YouTube Studio của video đã đăng và ánh xạ các mốc rơi về đoạn kịch bản."""
    import datetime
    c = load()
    old = os.path.join(work_root(c), c.get('channel', ''), a.so)
    out = os.path.join(old, 'retention.json') if os.path.isdir(old) else os.path.join(_dest(c, a.so), DOCS, '%s_retention.json' % a.so)
    if not os.path.isdir(_dest(c, a.so)) and not os.path.isdir(old): sys.exit('không có video %s ở kênh này' % a.so)
    if a.avg_view_pct is None and a.avg_view_sec is None and not a.drops and not a.notes:
        if not os.path.exists(out): sys.exit('chưa có số liệu của %s. Ghi: retention %s --avg-view-pct X --avg-view-sec Y [--drops 123,310] [--notes "..."]' % (a.so, a.so))
        print(open(out, encoding='utf-8').read()); return
    if a.avg_view_pct is not None and not 0 < a.avg_view_pct <= 100: sys.exit('--avg-view-pct phải trong khoảng 0–100')
    try: drops = sorted({int(x) for x in a.drops.split(',') if x.strip()}) if a.drops else None
    except ValueError: sys.exit('--drops là danh sách giây cách nhau dấu phẩy, vd 123,310,455')
    rec = json.load(open(out, encoding='utf-8')) if os.path.exists(out) else {'so': a.so}
    for k, v in (('avg_view_pct', a.avg_view_pct), ('avg_view_sec', a.avg_view_sec), ('notes', a.notes)):
        if v is not None: rec[k] = v
    text, srt = _video_text(c, a.so); m = _ret(); S = None
    if text:
        st, r = m.config(_style_json(c)[1]); S, dur, est, why = m.timeline(text, r, srt)
        if est: print('CẢNH BÁO: không có SRT khớp kịch bản, vị trí là ước tính', file=sys.stderr)
        rec['duration_sec'] = round(dur); rec['uoc_tinh'] = est
    else: print('CẢNH BÁO: không tìm thấy kịch bản chốt nên không ánh xạ được về đoạn', file=sys.stderr)
    def place(sec):
        if not S: return {'giay': sec}
        if sec > dur: sys.exit('mốc %d giây vượt thời lượng %s' % (sec, m.mmss(dur)))
        s = m.locate(S, sec); return {'giay': sec, 'doan': s['para'], 'cau': s['text'], 'cau_truoc': S[max(0, S.index(s) - 1)]['text']}
    if rec.get('avg_view_sec') is not None: rec['nguoi_xem_trung_binh_roi_di'] = place(rec['avg_view_sec'])
    if drops: rec['drops'] = [place(x) for x in drops]
    rec['cap_nhat'] = datetime.date.today().isoformat()
    os.makedirs(os.path.dirname(out), exist_ok=True); json.dump(rec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    # nối vào notebook: gạch đầu dòng bằng "*" và không dùng ngoặc kép thẳng, để check_script.py không hiểu nhầm là câu cần tránh
    clean = lambda t: re.sub(r'\s+', ' ', str(t)).replace('"', "'")
    pl = lambda p: '%s%s' % (m.mmss(p['giay']), ', đoạn %s%d: %s' % ('~' if rec.get('uoc_tinh') else '', p['doan'], clean(p['cau'])[:70]) if 'doan' in p else '')
    L = ['%s%s (%s)' % (RET_HEAD, a.so, rec['cap_nhat'])]
    if rec.get('avg_view_pct') is not None or rec.get('avg_view_sec') is not None:
        L.append('* Xem trung bình: %s%s' % ('%g%%' % rec['avg_view_pct'] if rec.get('avg_view_pct') is not None else '', ' (%s)' % m.mmss(rec['avg_view_sec']) if rec.get('avg_view_sec') is not None else ''))
    if 'nguoi_xem_trung_binh_roi_di' in rec: L.append('* Người xem trung bình rời đi ở ' + pl(rec['nguoi_xem_trung_binh_roi_di']))
    for p in rec.get('drops', []): L.append('* Điểm rơi ' + pl(p))
    if rec.get('notes'): L.append('* Bài học: ' + clean(rec['notes']))
    d = os.path.dirname(_style_json(c)[0]); nf = os.path.join(d, 'notebook.md')
    nb = open(nf, encoding='utf-8').read() if os.path.exists(nf) else ''
    nb = re.sub(r'(?ms)^%s%s \(.*?(?=^#{1,3} |\Z)' % (re.escape(RET_HEAD), re.escape(a.so)), '', nb)
    open(nf, 'w', encoding='utf-8').write(nb.rstrip() + '\n\n' + '\n'.join(L) + '\n')
    print('đã ghi %s và notebook.md' % out); print('\n'.join(L[1:]))
    if rec.get('drops') and S:
        print('\nĐoạn làm người xem bỏ đi (câu ngay trước và câu đang đọc lúc rơi):')
        for p in rec['drops']: print('- %s, đoạn %d%s\n    trước: %s\n    đang đọc: %s' % (m.mmss(p['giay']), p['doan'], ' (đoạn ước tính)' if rec['uoc_tinh'] else '', p['cau_truoc'], p['cau']))

def _huashu():
    import importlib.util
    sp = importlib.util.spec_from_file_location('huashu', os.path.join(ROOT, 'tools', 'huashu.py'))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def cmd_huashu(a):
    """Đoạn hoạt hình Huashu Art Motion cho phong cách lemo-hon-hop: install | status | render | ghep."""
    m = _huashu()
    if a.action in ('install', 'status'):
        print(json.dumps(m.install() if a.action == 'install' else m.status(), ensure_ascii=False, indent=2)); return
    if not a.so: sys.exit('cần mã video: studio.py huashu %s <số> ...' % a.action)
    d = _vdir(a.so)
    if a.action == 'render':
        if not a.spec: sys.exit('cần --spec <file spec.json> (đặt trong <video>/huashu/spec/)')
        name = os.path.splitext(os.path.basename(a.spec))[0]
        out = a.out or os.path.join(d, 'huashu', 'out', name + ('_soi' if a.stills else ('.mov' if a.alpha else '.mp4')))
        print('đã render ->', m.render(a.spec, out, alpha=a.alpha, stills=a.stills))
    else:
        base = a.base or os.path.join(d, 'lemo', 'out', 'video.mp4'); lst = a.list or os.path.join(d, 'huashu', 'ghep.tsv')
        out = a.out or os.path.join(d, 'lemo', 'out', 'video_huashu.mp4')
        for x in (base, lst):
            if not os.path.exists(x): sys.exit('không có %s' % x)
        spans, warn = m.splice(base, lst, out)
        for s0, s1, f in spans: print('  %6.2f–%6.2f  %s' % (s0, s1, os.path.basename(str(f))))
        for w in warn: print('CẢNH BÁO:', w, file=sys.stderr)
        print('đã ghép %d đoạn -> %s' % (len(spans), out))

def cmd_auto(a):
    d = _vdir(a.so); f = os.path.join(d, 'VIDEO.json'); v = json.load(open(f, encoding='utf-8'))
    if a.value: v['auto'] = (a.value == 'on'); json.dump(v, open(f, 'w', encoding='utf-8'), indent=2)
    print({True: 'on', False: 'off', None: 'not chosen'}[v.get('auto')])

def cmd_voice(a):
    import importlib.util, subprocess
    c = load(); d = _vdir(a.so); prov = c.get('voice_provider')
    f = os.path.join(ROOT, 'providers', 'voice', prov + '.py')
    if not os.path.exists(f): sys.exit('no voice provider: %s' % prov)
    sp = importlib.util.spec_from_file_location('vp', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    src = os.path.join(d, 'script', '08_final.txt')
    if not os.path.exists(src): sys.exit('script not locked yet (script/08_final.txt missing)')
    shutil.copy(src, os.path.join(d, 'data', 'script.txt'))
    if os.path.exists(SEC):
        for l in open(SEC).read().splitlines():
            if '=' in l: os.environ.setdefault(*l.split('=', 1))
    print(json.dumps(m.generate({'text_file': os.path.join(d, 'data', 'script.txt'), 'out_dir': os.path.join(d, 'data'), 'speed': a.speed}, c), ensure_ascii=False))

def _provider(kind, name):
    import importlib.util
    f = os.path.join(ROOT, 'providers', kind, name + '.py')
    if not os.path.exists(f): sys.exit('no %s provider: %s' % (kind, name))
    sp = importlib.util.spec_from_file_location('p_' + kind, f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m

def cmd_image(a):
    c = load(); d = _vdir(a.so); prov = c.get('image_provider')
    if not prov: sys.exit('no image provider chosen: run /vox-total:setup')
    if os.path.exists(SEC):
        for l in open(SEC).read().splitlines():
            if '=' in l: os.environ.setdefault(*l.split('=', 1))
    pf = a.prompt_file if os.path.isabs(a.prompt_file) else os.path.join(d, a.prompt_file)
    out = a.out if os.path.isabs(a.out) else os.path.join(d, a.out)
    os.makedirs(out, exist_ok=True)
    req = {'prompt': open(pf, encoding='utf-8').read(), 'out_dir': out, 'count': a.count, 'size': a.size, 'auto': bool(_auto(d))}
    print(json.dumps(_provider('image', prov).generate(req, c), ensure_ascii=False))

def cmd_install_env(a):
    import subprocess
    if not shutil.which('ffmpeg'): print('MISSING ffmpeg: install it (macOS: brew install ffmpeg)')
    v = os.path.join(H, 'venv'); py = os.path.join(v, 'bin', 'python')
    if not os.path.exists(py): subprocess.run([sys.executable, '-m', 'venv', v], check=True)
    subprocess.run([py, '-m', 'pip', 'install', '-q', '-r', os.path.join(ROOT, 'template', 'requirements.txt')], check=True)
    subprocess.run([py, '-m', 'playwright', 'install', 'chromium'], check=True)
    print('env ready:', py)

import glob, hashlib, tarfile, datetime

def _sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def _slug(s):
    import unicodedata, re
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-') or 'channel'

CLONE_MARK = ' - Clone'

def _video_meta(c, so):
    try: return json.load(open(os.path.join(work_root(c), c.get('channel', ''), so, 'VIDEO.json'), encoding='utf-8'))
    except Exception: return {}

def _folder_name(c, so):
    """Tên thư mục giao hàng: <số>, hoặc <số> - Clone nếu là video clone nhanh (đã có thư mục nào thì dùng đúng thư mục đó)."""
    if c.get('video_dir'): base = os.path.expanduser(c['video_dir'])
    else: base = os.path.join(os.path.expanduser(c['storage_dir']), c['channel'])
    names = [so + CLONE_MARK, so + CLONE_MARK + '-đã đăng', so, so + '-đã đăng']
    if c.get('short_dir'):   # video đánh dấu "dang": "short" trong VIDEO.json giao vào <N>.3; đã dọn thư mục làm việc thì nhận theo thư mục có sẵn
        sb = os.path.expanduser(c['short_dir'])
        ex = next((n for n in names if os.path.isdir(os.path.join(sb, n))), None)
        dang = _video_meta(c, so).get('dang')
        if dang == 'short' or (ex and not dang and not any(os.path.isdir(os.path.join(base, n)) for n in names)): return sb, ex or so
    for n in names:   # thư mục "-đã đăng" là thư mục đã đổi tên sau khi đăng
        if os.path.isdir(os.path.join(base, n)): return base, n
    return base, (so + CLONE_MARK if _video_meta(c, so).get('clone_nguon') and c.get('kieu_video') != 'clone-nhanh' else so)   # kênh chuyên clone: không cần đánh dấu

def _is_short_id(so): return bool(re.fullmatch(r'\d+-S\d+', so or ''))

def _vmeta(d):
    try: return json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8'))
    except Exception: return {}

def _is_sdl(d):
    """Short độc lập: video riêng có kịch bản mới, chạy đủ kịch bản → dựng → thumbnail → SEO → giao hàng (khung dọc)."""
    v = _vmeta(d); return bool(v.get('short')) and v.get('kieu_short') == 'doc-lap'

def _dest(c, so):
    if _is_short_id(so): return _short_dest(c, so)
    """Thư mục giao hàng của một video. Đã chạy init-tree: <N>.1 - Video <kênh>/<số>; chưa thì kiểu cũ storage_dir/<kênh>/<số>.
    Video clone nhanh: <số> - Clone."""
    base, n = _folder_name(c, so)
    return os.path.join(base, n)

DOCS = 'Tài liệu'

def _pack_path(c, so):
    if c.get('video_dir'): return os.path.join(_dest(c, so), DOCS, '%s_nguon-dung.tar.gz' % so)
    return os.path.join(_dest(c, so), 'source', '%s_source.tar.gz' % so)

def _deliverables(c, d, so):
    name = '%s_%s' % (so, _slug(c['channel']))
    loc = c.get('subtitle_locale') or {'vi': 'vi_VN', 'en': 'en_US'}.get(c.get('language', ''), (c.get('language', 'xx') + '_XX'))
    items = []
    sh = _is_sdl(d)
    v = sorted(glob.glob(os.path.join(d, 'out', '*_short.mp4' if sh else '*_1080p.mp4')))
    if not v: sys.exit('no final video: out/%s missing (run skill produce first)' % ('*_short.mp4' if sh else '*_1080p.mp4'))
    items.append((v[-1], name + ('_short.mp4' if sh else '_1080p.mp4')))
    srt = os.path.join(d, 'data', 'fixed.srt')
    if os.path.exists(srt): items.append((srt, '%s.%s.srt' % (name, loc)))
    for f in sorted(glob.glob(os.path.join(d, 'thumb', 'thumbnail_portrait_*.png' if sh else 'thumbnail_*.png'))): items.append((f, '%s_%s' % (so, os.path.basename(f))))
    # Metadata là MỘT tài liệu Google Doc đủ mục (tạo bằng connector, tags cách nhau dấu phẩy, có hashtag); không chép tags.txt riêng.
    # Kênh lưu local không có Doc: chép bản .md thay thế.
    docs = [('data/credits.csv', '%s_credits.csv' % so)]
    if c.get('storage') != 'drive': docs.insert(0, ('script/10_metadata.md', '%s_metadata.md' % so))
    for rel, nm in docs:
        if os.path.exists(os.path.join(d, rel)): items.append((os.path.join(d, rel), os.path.join(DOCS, nm)))
    return items

def cmd_docs_dir(a):
    """Thư mục tài liệu của video (kịch bản, chọn cụm, bảng cảnh, prompt Flow, phương án thumbnail): <thư mục xuất của video>/Tài liệu. Tạo nếu chưa có."""
    c = load(); d = os.path.join(_dest(c, a.so), DOCS); os.makedirs(d, exist_ok=True)
    print(d)

def cmd_export(a):
    c = load(); d = _vdir(a.so); dest = _dest(c, a.so); os.makedirs(dest, exist_ok=True)
    rows = []
    for src, nm in _deliverables(c, d, a.so):
        out = os.path.join(dest, nm); os.makedirs(os.path.dirname(out), exist_ok=True)
        if os.path.exists(out):
            same = _sha(src) == _sha(out)
            if not same: sys.exit('refusing to overwrite a different file: %s (ask the user)' % out)
            rows.append({'file': nm, 'status': 'already there, identical'}); continue
        shutil.copy2(src, out)
        rows.append({'file': nm, 'status': 'copied', 'match': _sha(src) == _sha(out)})
    for sub in ('Ảnh', 'music'): os.makedirs(os.path.join(dest, sub), exist_ok=True)
    ok = all(r.get('match', True) for r in rows)
    out = {'dest': dest, 'files': rows, 'all_match': ok}
    if c.get('storage') == 'drive': out['can_lam'] = 'tạo Google Doc "%s - Metadata: <tiêu đề>" trong %s (đủ mục, không link tệp khác, tags cách nhau dấu phẩy, có hashtag)' % (a.so, os.path.join(dest, DOCS))
    print(json.dumps(out, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)

REBUILDABLE = ('out/chunks', 'out/audio', 'out/shots', 'out/lemo', 'out/broll', 'huashu/out')

def cmd_archive(a):
    c = load(); d = _vdir(a.so); dest = _dest(c, a.so)
    for g in ('export_verified', 'publish_ok'):
        gf = os.path.join(d, 'gates.json'); st = json.load(open(gf, encoding='utf-8')) if os.path.exists(gf) else {}
        if g not in st and a.yes: sys.exit('gate %s not approved: finish export and ask the user first' % g)
    final = sorted(glob.glob(os.path.join(dest, '*_1080p.mp4')) or glob.glob(os.path.join(dest, '*.mp4')))
    if not final: sys.exit('final video is not in the delivery folder yet: run `studio.py export` first')
    files = []
    for root, dirs, fs in os.walk(d):
        rel = os.path.relpath(root, d)
        if any(rel == r or rel.startswith(r + os.sep) for r in REBUILDABLE): dirs[:] = []; continue
        for f in fs:
            if f.endswith(('.wav', '_master.mp4', '_720p.mp4', '.pyc', '.DS_Store')) or '_1080p' in f: continue
            if rel == 'data' and f == 'assets.csv': continue  # bảng asset tạm: xóa cùng thư mục làm việc
            files.append(os.path.join(root, f))
    size = sum(os.path.getsize(f) for f in files); total = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs)
    info = {'work_dir': d, 'files_packed': len(files), 'pack_mb': round(size / 1e6), 'work_mb': round(total / 1e6),
            'pack_to': _pack_path(c, a.so)}
    if not a.yes:
        info['dry_run'] = 'add --yes to pack the source and move the working folder to the Trash'; print(json.dumps(info, indent=2)); return
    os.makedirs(os.path.dirname(info['pack_to']), exist_ok=True)
    with tarfile.open(info['pack_to'], 'w:gz') as tf:
        for f in files: tf.add(f, arcname=os.path.join(a.so, os.path.relpath(f, d)))
    trash = os.path.expanduser('~/.Trash') if sys.platform == 'darwin' else os.path.expanduser('~/.local/share/Trash/files')
    os.makedirs(trash, exist_ok=True)
    tgt = os.path.join(trash, '%s-%s-%s' % (a.so, _slug(c['channel']), datetime.datetime.now().strftime('%Y%m%d-%H%M%S')))
    shutil.move(d, tgt); info['trash'] = tgt; print(json.dumps(info, indent=2))

def cmd_restore(a):
    c = load(); tar = _pack_path(c, a.so)
    if not os.path.exists(tar): tar = os.path.join(_dest(c, a.so), 'source', '%s_source.tar.gz' % a.so)
    if not os.path.exists(tar): sys.exit('no source package: ' + tar)
    root = os.path.join(work_root(c), c['channel'])
    if os.path.exists(os.path.join(root, a.so)): sys.exit('working folder already exists')
    os.makedirs(root, exist_ok=True)
    with tarfile.open(tar) as tf: tf.extractall(root, filter='data') if sys.version_info >= (3, 12) else tf.extractall(root)
    print('restored to', os.path.join(root, a.so), '(re-render chunks and audio to rebuild)')

# Trạng thái đúng danh sách thả xuống (strict) của Sheet thư viện Não Sầu Riêng; "Tạm dừng" đặt tay, không nằm trong thứ tự tiến độ.
STATUSES = ['Chưa viết', 'Đang viết kịch bản', 'Đã tạo kịch bản', 'Đã có voice', 'Đang dựng', 'Đã dựng', 'Sẵn sàng đăng', 'Đã đăng', 'Tạm dừng']
ALIAS = {'idea': 'Chưa viết', 'script': 'Đã tạo kịch bản', 'produced': 'Đã dựng', 'ready': 'Sẵn sàng đăng', 'published': 'Đã đăng'}
# cổng đã duyệt -> trạng thái thư viện (export_verified do lệnh finish lo; "Đã đăng" chỉ khi người dùng báo)
GATE_STATUS = {'cluster_chosen': 'Đang viết kịch bản', 'script_locked': 'Đã tạo kịch bản', 'voice_ready': 'Đã có voice',
               'build_go': 'Đang dựng', 'final_rendered': 'Đã dựng'}

PRIORITIES = ['Cao', 'Vừa']   # giống trường prio của kho chủ đề (cao | vua)
def _norm_priority(x):
    if not x: return None
    k = {'cao': 'Cao', 'vua': 'Vừa', 'vừa': 'Vừa'}.get(str(x).strip().lower())
    if not k: sys.exit('ưu tiên phải là một trong: %s' % PRIORITIES)
    return k

def cmd_library_template(a):
    c = load(); t = json.load(open(os.path.join(ROOT, 'library-template', 'thu_vien.json'), encoding='utf-8'))
    vd = os.path.basename(c.get('video_dir', '')).split(' - ')[0] if c.get('video_dir') else (c.get('channel_no', '') + '.2' if c.get('channel_no') else 'thư mục video')
    t = json.loads(json.dumps(t, ensure_ascii=False).replace('{thu_muc_video}', vd or 'thư mục video'))
    print(json.dumps(t, ensure_ascii=False, indent=2))

def _norm_status(x):
    x = ALIAS.get(x, x)
    if x not in STATUSES: sys.exit('trạng thái phải là một trong: %s' % STATUSES)
    return x
LIB_COLS = ['Số', 'Tiêu đề', 'Trạng thái', 'Ưu tiên', 'Loại', 'Từ khóa chính', 'Độ dài (phút)', 'Phong cách', 'Cập nhật', 'Link YouTube', 'Ghi chú']
LIB_SAMPLE = ['000', '(mẫu) Tiêu đề video', 'Chưa viết', '', 'Gốc', 'từ khóa chính', '15', 'lemo-hon-hop', '', '', 'Dòng mẫu, xóa hoặc ghi đè khi có video thật']

def _lib_path(c):
    if c.get('library_path'): return os.path.expanduser(c['library_path'])
    base = os.path.expanduser(c.get('channel_dir') or os.path.join(c.get('storage_dir', '.'), c.get('channel', '')))
    return os.path.join(base, 'Thư viện %s.csv' % c.get('channel', 'kênh'))

def _lib_read(f):
    import csv
    if not os.path.exists(f): return []
    with open(f, encoding='utf-8-sig', newline='') as fh: return [r for r in csv.DictReader(fh)]

def _lib_write(f, rows):
    import csv
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, 'w', encoding='utf-8-sig', newline='') as fh:   # utf-8-sig để Excel/Sheets đọc đúng tiếng Việt
        w = csv.DictWriter(fh, fieldnames=LIB_COLS); w.writeheader()
        for r in rows: w.writerow({k: r.get(k, '') for k in LIB_COLS})

def _lib_init(c):
    f = _lib_path(c)
    if not os.path.exists(f):
        _lib_write(f, [dict(zip(LIB_COLS, LIB_SAMPLE))])
    return f

# Thư viện là Google Sheet có sẵn (library_sheet = ID): lệnh không ghi được Sheet, chỉ nói rõ dòng cần ghi để Claude ghi bằng công cụ Sheets.

def _sheet_update(c, a):
    pr = _norm_priority(getattr(a, 'priority', None))
    cols = {'Tên video': a.title, 'Trạng thái': a.status, 'Link video': a.url,
            'Ghi chú': a.note, 'Chủ đề / ý tưởng': a.keyword, 'Ưu tiên': pr,
            'Loại': getattr(a, 'loai', None), 'Nguồn tham khảo': getattr(a, 'nguon', None)}
    if a.minutes: cols['Thời lượng'] = '%s phút' % a.minutes
    if a.status == 'Đã đăng': cols['Ngày đăng'] = datetime.datetime.now().strftime('%d/%m/%Y')
    cols = {k: v for k, v in cols.items() if v}
    d = _dest(c, a.so); tag = lambda n: any(os.path.exists(os.path.join(d, x)) for x in n)
    if a.status == 'Sẵn sàng đăng':
        cols['Video output (%s)' % (c.get('channel_no', '') + '.2' if c.get('channel_no') else 'thư mục video')] = 'Đã có: %s_%s_1080p.mp4 + phụ đề + thumbnail + metadata (giao hàng %s)' % (a.so, _slug(c['channel']), datetime.datetime.now().strftime('%d/%m/%Y'))
    return {'sheet': c['library_sheet'], 'tab': 'Thư viện', 'header_row': 4, 'ma_video': a.so,
            'cach_lam': 'đọc hàng tiêu đề (hàng 4) rồi tìm cột THEO TÊN, không theo chữ cái; tìm dòng có cột "Mã" = ma_video (chữ 3 số), không có thì thêm dòng cuối; '
                        'chỉ ghi các cột trong "ghi" (tên cột "Video output (…)" khớp theo tiền tố); không đụng cột khác. Mẫu cột: studio.py library-template',
            'ghi': cols}

def _lib_hook(so, status, create=False):
    if _is_short_id(so): _slib_set(load(), so, **{'Trạng thái': status}); return
    """Cổng vừa duyệt kéo trạng thái thư viện lên (không bao giờ lùi). Sheet: in dòng cần ghi để Claude ghi; CSV: tự ghi."""
    c = load()
    rank = lambda x: STATUSES.index(x) if x in STATUSES[:-1] else -1
    gn = _video_meta(c, so).get('clone_nguon')
    first = status == 'Chưa viết'   # lần đầu có dòng: đánh dấu Loại (Gốc/Clone), video clone ghi luôn link video gốc
    ns = argparse.Namespace(action='set', so=so, status=status, title=None, url=None, by='agent', keyword=None, minutes=None, style=None, note=None,
                            loai=(('Clone' if gn else 'Gốc') if first else None), nguon=(gn if gn and first else None))
    if c.get('library_sheet'):
        u = _sheet_update(c, ns); u['chi_nang_cap'] = 'đọc ô Trạng thái hiện tại; chỉ ghi nếu trạng thái mới đứng SAU trong thu_tu (không lùi, không đè "Tạm dừng" khi người dùng chưa bảo)'
        extra = {'Đang viết kịch bản': ['Chủ đề / ý tưởng (cụm đã chọn)', 'Ưu tiên (Cao | Vừa, lấy từ kho chủ đề; bỏ qua nếu chủ đề không đến từ kho)'],
                 'Đã tạo kịch bản': ['Kịch bản (link Doc kịch bản)', 'Tài liệu nghiên cứu (link kiểm chứng)', 'Nguồn tham khảo (danh sách nguồn chính)'],
                 'Đã có voice': ['Thời lượng (độ dài voice, dạng mm:ss)'], 'Đã dựng': ['Thời lượng (độ dài video cuối)']}.get(status)
        if extra: u['ghi_them_neu_da_co_du_lieu'] = extra
        u['thu_tu'] = STATUSES[:-1]; u['neu_chua_co_dong'] = 'thêm dòng cuối: Thứ tự = số lớn nhất + 1, Mã = ma_video'
        print('THƯ VIỆN: ' + json.dumps(u, ensure_ascii=False)); return
    f = _lib_path(c)
    if not (os.path.exists(f) or create): return
    if gn and first: ns.note = 'Clone từ ' + gn   # CSV không có cột nguồn riêng
    cur = next((r.get('Trạng thái', '') for r in _lib_read(f) if r['Số'] == so), '')
    if rank(status) > rank(cur) and cur != 'Tạm dừng':
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()): cmd_library(argparse.Namespace(**dict(vars(ns), status=status)))
        print('THƯ VIỆN: %s -> %s' % (so, status))

def cmd_library(a):
    c = load()
    if _is_short_id(a.so):   # Short: thư viện riêng
        if a.action == 'set':
            if a.status:
                a.status = _norm_status(a.status)
                if a.status == 'Đã đăng' and a.by != 'user': sys.exit('"Đã đăng" chỉ ghi khi người dùng nói đã đăng: dùng --by user')
            _slib_set(c, a.so, **{'Trạng thái': a.status, 'Tiêu đề Short': a.title, 'Link Short': a.url, 'Ghi chú': a.note, '_by_user': a.by == 'user'})
        else: cmd_short_library(argparse.Namespace(action='list'))
        return
    if a.action == 'set' and a.status:
        a.status = _norm_status(a.status)
        if a.status == 'Đã đăng' and a.by != 'user': sys.exit('"Đã đăng" chỉ ghi khi người dùng nói đã đăng: dùng --by user')
    if c.get('library_sheet') and a.action != 'init':
        if a.action == 'set':
            print(json.dumps(_sheet_update(c, a), ensure_ascii=False, indent=2))
        else: print(json.dumps({'sheet': c['library_sheet'], 'tab': 'Thư viện', 'ghi_chu': 'đọc bằng công cụ Google Sheets'}, ensure_ascii=False))
        return
    f = _lib_path(c)
    if a.action == 'init':
        existed = os.path.exists(f); _lib_init(c); print(json.dumps({'file': f, 'created': not existed}, ensure_ascii=False)); return
    rows = _lib_read(f)
    if a.action == 'set':
        if not a.so: sys.exit('thiếu số video')
        rows = [r for r in rows if r['Số'] != '000']
        r = next((r for r in rows if r['Số'] == a.so), None)
        if r is None: r = {'Số': a.so, 'Phong cách': c.get('style', '')}; rows.append(r)
        for col, v in (('Trạng thái', a.status), ('Tiêu đề', a.title), ('Link YouTube', a.url), ('Từ khóa chính', a.keyword),
                       ('Độ dài (phút)', a.minutes), ('Phong cách', a.style), ('Ghi chú', a.note), ('Ưu tiên', _norm_priority(getattr(a, 'priority', None))), ('Loại', getattr(a, 'loai', None))):
            if v: r[col] = v
        r['Cập nhật'] = datetime.datetime.now().strftime('%Y-%m-%d')
        rows.sort(key=lambda r: r['Số']); _lib_write(f, rows)
    show = rows if a.action == 'list' or not a.so else [r for r in rows if r['Số'] == a.so]
    print(json.dumps({'file': f, 'rows': show}, ensure_ascii=False, indent=2))

# ---- cây thư mục kênh + thư viện mẫu
TREE = ['{n}.1 - Kịch bản', '{n}.2 - Video {k}', '{n}.3 - Short {k}']   # mẫu chung; thư mục riêng của kênh (vd Test Clone, Video dự phòng của Não Sầu Riêng) người dùng tự thêm

def cmd_find_drive(a):
    import glob as g
    roots = sorted(g.glob(os.path.expanduser('~/Library/CloudStorage/GoogleDrive-*/My Drive')) + g.glob(os.path.expanduser('~/Google Drive/My Drive')))
    out = []
    for r in roots:
        ws = [os.path.join(r, x) for x in sorted(os.listdir(r)) if 'workspace' in x.lower() and os.path.isdir(os.path.join(r, x))]
        out.append({'my_drive': r, 'workspace_goi_y': ws})
    print(json.dumps({'drive': out, 'ghi_chu': 'rỗng = chưa cài Google Drive cho máy tính; chọn lưu local'}, ensure_ascii=False, indent=2))

def cmd_init_tree(a):
    c = load()
    if not c.get('channel'): sys.exit('chưa có tên kênh: chạy setup trước')
    root = os.path.expanduser(a.root)
    if not os.path.isdir(root):
        if not a.create: sys.exit('không có thư mục %s (thêm --create để tạo)' % root)
        os.makedirs(root)
    nums = [int(x.split(' - ')[0]) for x in os.listdir(root) if ' - ' in x and x.split(' - ')[0].isdigit()]
    import unicodedata; nfc = lambda t: unicodedata.normalize('NFC', t)   # Drive đồng bộ có thể lưu tên dạng NFD
    mine = next((x for x in os.listdir(root) if nfc(x).endswith(' - ' + nfc(c['channel'])) and x.split(' - ')[0].isdigit()), None)
    n = int(mine.split(' - ')[0]) if mine else (a.number or (max(nums) + 1 if nums else 1))
    chdir = os.path.join(root, mine or '%d - %s' % (n, c['channel']))
    made = []
    if not any(x.startswith('%d.0 ' % n) for x in os.listdir(chdir) if os.path.isdir(os.path.join(chdir, x))) if os.path.isdir(chdir) else True:
        os.makedirs(os.path.join(chdir, '%d.0 - Thông tin kênh' % n)); made.append('%d.0 - Thông tin kênh' % n)   # logo, mô tả kênh, ảnh bìa; bỏ qua nếu kênh đã có thư mục N.0
    for t in TREE:
        d = os.path.join(chdir, t.format(n=n, k=c['channel']))
        if not os.path.isdir(d): os.makedirs(d); made.append(os.path.basename(d))
    c.update({'storage': a.storage, 'storage_dir': root, 'channel_dir': chdir, 'channel_no': str(n),
              'script_dir': os.path.join(chdir, TREE[0].format(n=n, k=c['channel'])),
              'video_dir': os.path.join(chdir, TREE[1].format(n=n, k=c['channel'])),
              'short_dir': os.path.join(chdir, TREE[2].format(n=n, k=c['channel']))})
    kf = os.path.join(chdir, 'CLAUDE-kenh.md')   # quy tắc riêng của kênh, đọc ở đầu mỗi video
    if not os.path.exists(kf):
        open(kf, 'w', encoding='utf-8').write('# %s: quy tắc riêng của kênh\n\nGhi ở đây các quy tắc đã chốt cho cả kênh (giọng, từ cấm, quy ước tên file). Claude đọc file này đầu mỗi video.\n' % c['channel']); made.append('CLAUDE-kenh.md')
    c.pop('library_path', None) if not a.library else c.__setitem__('library_path', os.path.expanduser(a.library))
    for k, v in DEFAULT.items(): c.setdefault(k, v)
    save(c); lib = None if c.get('library_sheet') else _lib_init(c)
    print(json.dumps({'kenh': chdir, 'tao_moi': made, 'thu_vien': lib, 'storage': a.storage}, ensure_ascii=False, indent=2))

# ---- model theo giai đoạn, ghi chú, hoàn tất
def cmd_model(a):
    c = load(); k = {'script': 'model_script', 'build': 'model_build', 'review': 'model_review', 'design': 'model_design', 'qa': 'model_qa', 'hard': 'model_hard', 'mech': 'model_mech', 'effort': 'effort_script'}[a.stage]
    print(c.get(k) or DEFAULT[k])

def cmd_note(a):
    d = _vdir(a.so)
    with open(os.path.join(d, 'NOTES.md'), 'a', encoding='utf-8') as f: f.write('- %s: %s\n' % (datetime.date.today().isoformat(), a.text))
    print('đã ghi NOTES.md')

def cmd_finish(a):
    """Một lệnh cho bước giao hàng: export + duyệt export_verified (agent, có bằng chứng) + thư viện = ready."""
    c = load(); d = _vdir(a.so)
    import io, contextlib
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): cmd_export(a)
    except SystemExit as e:
        if e.code not in (0, None): print(buf.getvalue()); sys.exit(e.code)
    res = json.loads(buf.getvalue()); print(buf.getvalue())
    n = len(res['files'])
    cmd_gate(argparse.Namespace(action='approve', so=a.so, gate='export_verified', by='agent', note='%d file khớp byte (all_match true)' % n, external=False))
    cmd_library(argparse.Namespace(action='set', so=a.so, status='Sẵn sàng đăng', title=a.title, url=None, by='agent', keyword=None,
                                   minutes=a.minutes, style=None, note=None))

USER_STYLES = os.path.join(H, 'styles')  # phong cách do người dùng thêm: nằm ngoài plugin nên không mất khi cập nhật

STYLE_TEMPLATE = """# Style: {name} (`{id}`)

{fits}

**Fits:** {fits}

## Hình ảnh
- Nền, chất liệu, bảng màu, font:
- Loại cảnh (5-20 s), cách chuyển cảnh, chuyển động camera:
- Nhân vật / linh vật (nếu có):

## Công cụ dựng
- Engine render (mặc định: engine kèm theo `template/render`; ghi rõ nếu khác):
- Mẫu cảnh / tài nguyên dùng lại (đường dẫn):

## Quy trình (thay bước 3, 5, 8 của skill `produce`)
3. Storyboard: định dạng bảng cảnh, mỗi cảnh cần những trường nào:
5. Tài nguyên: tìm / vẽ gì, nguồn nào, ghi `credits.csv` ra sao:
8. Trộn âm thanh: nhạc nền, mức ducking:

## Không làm
-
"""

def _style_index():
    idx = json.load(open(os.path.join(ROOT, 'styles', 'index.json'), encoding='utf-8'))
    for x in idx: x['nguon'] = 'có sẵn'
    f = os.path.join(USER_STYLES, 'index.json')
    if os.path.exists(f):
        try:
            mine = [dict(x, nguon='tự thêm') for x in json.load(open(f, encoding='utf-8')) if x.get('id') not in [y['id'] for y in idx]]
            idx += mine
        except Exception: pass
    return idx

def _style_file(sid):
    u = os.path.join(USER_STYLES, sid, 'STYLE.md')
    return u if os.path.exists(u) else os.path.join(ROOT, 'styles', sid, 'STYLE.md')

def _style_add(a):
    import re, shutil
    sid = (a.id or '').strip()
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', sid): sys.exit('mã phong cách chỉ gồm chữ thường không dấu, số, dấu gạch ngang (ví dụ: bang-den-2d)')
    if sid in [x['id'] for x in _style_index()]: sys.exit('mã đã có: %s (xem: studio.py style list)' % sid)
    name = a.name or sid; fits = a.fits or 'điền vào: loại video hợp với phong cách này'
    d = os.path.join(USER_STYLES, sid); os.makedirs(d)
    if a.src:
        src = a.src if os.path.isfile(a.src) else _style_file(a.src)
        if not os.path.isfile(src): shutil.rmtree(d); sys.exit('không thấy file / phong cách nguồn: %s' % a.src)
        shutil.copyfile(src, os.path.join(d, 'STYLE.md')); how = 'sao từ %s' % a.src
    else:
        open(os.path.join(d, 'STYLE.md'), 'w', encoding='utf-8').write(STYLE_TEMPLATE.format(id=sid, name=name, fits=fits)); how = 'từ mẫu trống'
    f = os.path.join(USER_STYLES, 'index.json')
    mine = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else []
    mine.append({'id': sid, 'name': name, 'fits': fits})
    json.dump(mine, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(json.dumps({'da_them': sid, 'cach_tao': how, 'file_huong_dan': os.path.join(d, 'STYLE.md'),
                      'viec_tiep': 'mở STYLE.md điền cách dựng (skill produce đọc file này đầy đủ), rồi chọn bằng: studio.py style use %s [--video <số>]' % sid},
                     ensure_ascii=False, indent=2))

def _style_remove(a):
    import shutil
    f = os.path.join(USER_STYLES, 'index.json')
    mine = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else []
    if a.id not in [x['id'] for x in mine]: sys.exit('chỉ xóa được phong cách tự thêm; %s không phải' % a.id)
    if (load().get('style') or DEFAULT['style']) == a.id: sys.exit('đang là phong cách mặc định của kênh; đổi sang cái khác trước (style use <mã>)')
    shutil.rmtree(os.path.join(USER_STYLES, a.id), ignore_errors=True)
    json.dump([x for x in mine if x['id'] != a.id], open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('đã xóa phong cách %s (video nào đang ghi mã này sẽ phải chọn lại)' % a.id)

def cmd_style(a):
    if a.action == 'add': return _style_add(a)
    if a.action == 'remove': return _style_remove(a)
    idx = _style_index(); c = load()
    d = _vdir(a.video) if a.video else None
    vs = None
    if d:
        try: vs = json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8')).get('style')
        except Exception: pass
    cur = vs or c.get('style') or DEFAULT['style']
    if a.action == 'choose':
        # Bắt đầu dựng: luôn liệt kê lựa chọn; auto mode bật thì tự chọn mặc định của kênh (trừ khi video đã có phong cách riêng)
        if not d: sys.exit('style choose cần --video <số>')
        auto = _auto(d); default = c.get('style') or DEFAULT['style']
        out = {'danh_sach': [dict(x, mac_dinh=(x['id'] == default)) for x in idx], 'mac_dinh_cua_kenh': default, 'auto_mode': auto}
        if vs: out.update(trang_thai='đã chọn trước cho video này', dang_dung=vs)
        elif auto:
            f = os.path.join(d, 'VIDEO.json'); v = json.load(open(f, encoding='utf-8')); v['style'] = default
            json.dump(v, open(f, 'w', encoding='utf-8'), indent=2)
            out.update(trang_thai='auto mode: đã tự chọn phong cách mặc định, báo người dùng một dòng (đổi bằng style use <mã> --video)', dang_dung=default)
        else: out.update(trang_thai='auto mode tắt: hiển thị danh sách và hỏi người dùng chọn (gợi ý mặc định), rồi style use <mã> --video', dang_dung=None)
        print(json.dumps(out, ensure_ascii=False, indent=2)); return
    if a.action == 'use':
        if a.id not in [x['id'] for x in idx]: sys.exit('phong cách lạ: %s (xem: studio.py style list)' % a.id)
        if d:
            f = os.path.join(d, 'VIDEO.json'); v = json.load(open(f, encoding='utf-8')); v['style'] = a.id
            json.dump(v, open(f, 'w', encoding='utf-8'), indent=2)
        else: c['style'] = a.id; save(c)
        cur = a.id
    out = {'dang_dung': cur, 'pham_vi': 'video %s' % a.video if d else 'mặc định của kênh',
           'huong_dan': _style_file(cur)}
    if a.action == 'list': out['danh_sach'] = [dict(x, dang_dung=(x['id'] == cur)) for x in idx]
    print(json.dumps(out, ensure_ascii=False, indent=2))

def cmd_clone(a):
    d = _vdir(a.so); f = os.path.join(d, 'VIDEO.json'); v = json.load(open(f, encoding='utf-8'))
    if a.mode:
        v['clone'] = a.mode; json.dump(v, open(f, 'w', encoding='utf-8'), indent=2)
    print(v.get('clone') or 'chưa chọn')

def _run(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: sys.exit('lỗi %s:\n%s' % (cmd[0], (r.stderr or r.stdout)[-1500:]))
    return r

def cmd_source(a):
    """Clone nhanh: lấy video gốc về máy (720p), tách âm thanh, tùy chọn OCR chữ cứng và chép lời."""
    c = load(); d = _vdir(a.so); v = json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8'))
    src = v.get('clone_nguon')
    if not src: sys.exit('video %s không phải clone nhanh (tạo bằng: studio.py new-video %s --clone <video gốc> --auto on|off)' % (a.so, a.so))
    n = os.path.join(d, 'nguon'); os.makedirs(n, exist_ok=True); mp4 = os.path.join(n, 'goc.mp4'); out = {}
    if not os.path.exists(mp4):
        if re.match(r'https?://', src):
            if not shutil.which('yt-dlp'): sys.exit('thiếu yt-dlp (brew install yt-dlp)')
            _run(['yt-dlp', '-f', 'bv*[height<=720]+ba/b[height<=720]/b', '--merge-output-format', 'mp4', '--write-info-json',
                  '-o', os.path.join(n, 'goc.%(ext)s'), src])
        else: shutil.copy2(src, mp4)
    if not os.path.exists(mp4): sys.exit('không tải được video gốc')
    pr = json.loads(_run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height,duration', '-of', 'json', mp4]).stdout)['streams']
    vs = next(x for x in pr if x.get('height')); out.update(video=mp4, rong=vs['width'], cao=vs['height'], giay=round(float(vs.get('duration') or 0), 1))
    wav = os.path.join(n, 'goc16k.wav')
    if not os.path.exists(wav): _run(['ffmpeg', '-y', '-i', mp4, '-vn', '-ac', '1', '-ar', '16000', wav])
    out['audio'] = wav
    if a.asr:
        t = os.path.join(n, 'asr.txt')
        _run([os.path.expanduser('~/.vox-total/venv/bin/python'), os.path.join(ROOT, 'tools', 'asr_nguon.py'), wav, t]); out['asr'] = t
    if a.ocr:
        if sys.platform != 'darwin' or not shutil.which('swiftc'): sys.exit('OCR chữ cứng cần macOS có swiftc')
        tool = os.path.join(H, 'bin', 'ocr')
        if not os.path.exists(tool):
            os.makedirs(os.path.dirname(tool), exist_ok=True); _run(['swiftc', '-O', os.path.join(ROOT, 'tools', 'ocr.swift'), '-o', tool])
        fr = os.path.join(n, 'ocr_frames'); shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
        crop = a.crop or 'iw:ih*0.2:0:ih*0.57'   # dải phụ đề thường nằm ở khoảng 57%–77% chiều cao; chỉnh bằng --crop
        _run(['ffmpeg', '-y', '-i', mp4, '-vf', 'fps=5,crop=%s,scale=1080:-1' % crop, os.path.join(fr, 'f%05d.png')])
        raw = _run([tool, fr]).stdout; open(os.path.join(n, 'ocr_raw.tsv'), 'w', encoding='utf-8').write(raw)
        last, lines = '', []
        for ln in raw.splitlines():
            f, _, t = ln.partition('\t'); t = t.strip()
            if t and t != last: lines.append('%02d:%02d\t%s' % (int(re.sub(r'\D', '', f)) / 5 // 60, int(re.sub(r'\D', '', f)) / 5 % 60, t))
            last = t or last
        fo = os.path.join(n, 'ocr_dedupe.txt'); open(fo, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
        shutil.rmtree(fr, ignore_errors=True); out['ocr'] = fo; out['ocr_dong'] = len(lines)
    print(json.dumps(out, ensure_ascii=False, indent=2))

def cmd_profile(a): print(json.dumps(load(), ensure_ascii=False, indent=2))

def cmd_new_video(a):
    c = load(); m = missing(c)
    if m: sys.exit('chưa setup, thiếu: ' + ', '.join(m))
    import datetime
    if a.clone is None and c.get('kieu_video') == 'clone-nhanh' and not a.day_du and not a.short:
        sys.exit('kênh này mặc định CLONE NHANH: cần video gốc, chạy lại với --clone "<link hoặc file video gốc>" (hoặc thêm --day-du nếu video này làm đầy đủ từ ý tưởng).')
    if a.clone is not None:
        a.clone = a.clone.strip()
        if not a.clone: sys.exit('clone nhanh bắt buộc có video gốc: đưa link (http…) hoặc đường dẫn file video')
        if not re.match(r'https?://', a.clone):
            a.clone = os.path.abspath(os.path.expanduser(a.clone))
            if not os.path.isfile(a.clone): sys.exit('không thấy file video gốc: ' + a.clone)
        if a.short: sys.exit('clone nhanh chưa hỗ trợ Short')
    if a.short: sys.exit('Short làm bằng: studio.py short new <mã video chính> (video độc lập, kịch bản mới) hoặc studio.py short cut <mã> --start --end (cắt đoạn); dùng /vox-total:lam-short')
    d = os.path.join(work_root(c), c['channel'], a.so)
    old = [f for f in ('VIDEO.json', 'gates.json') if os.path.exists(os.path.join(d, f))]
    if old and not a.redo:
        sys.exit('video %s đã có (%s). Đây là làm lại? Hỏi người dùng rồi chạy lại với --redo: thư mục cũ được đổi tên giữ lại, '
                 'không ghi đè cổng đã duyệt.' % (a.so, ', '.join(old)))
    if old and a.redo:
        bak = d + '.cu-' + datetime.datetime.now().strftime('%Y%m%d-%H%M')
        os.rename(d, bak)
        print('đã chuyển thư mục cũ sang: ' + bak, file=sys.stderr)
        dest = _dest(c, a.so)
        if os.path.isdir(dest) and os.listdir(dest):
            print('CÒN FILE CŨ ở nơi lưu (%s): %s. Hỏi người dùng giữ, đổi tên hay xóa; cũng hỏi về tài liệu cũ ở nơi khác của kênh '
                  '(Doc duyệt, bản chốt, kiểm chứng) và mục sổ tay của lần làm trước.' % (dest, ', '.join(sorted(os.listdir(dest)))), file=sys.stderr)
        else:
            print('Nhắc: hỏi người dùng về tài liệu cũ của lần làm trước (Doc duyệt, bản chốt, kiểm chứng, mục sổ tay).', file=sys.stderr)
    for sub in ('script','data','assets','out','thumb') + (('nguon',) if a.clone else ()): os.makedirs(os.path.join(d, sub), exist_ok=True)
    eng = os.path.join(ROOT, 'template')
    for sub in ('render', 'srt', 'scripts', 'audio', 'rig'):
        if os.path.isdir(os.path.join(eng, sub)): shutil.copytree(os.path.join(eng, sub), os.path.join(d, sub), dirs_exist_ok=True)
    shutil.copy(os.path.join(eng, 'requirements.txt'), d)
    if not a.auto: sys.exit('ask the user: turn AUTO mode on for this video? (on = agent decides agent-type gates itself; off = asks at every gate). Then rerun with --auto on|off')
    vj = {'so':a.so,'short':a.short,'kenh':c['channel'],'auto':a.auto == 'on'}
    if a.clone: vj.update({'clone': 'goc', 'nhanh': True, 'clone_nguon': a.clone})
    json.dump(vj, open(os.path.join(d,'VIDEO.json'),'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    json.dump({'auto_mode_choice': {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': 'user', 'note': 'auto ' + a.auto}},
              open(os.path.join(d, 'gates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(d)
    if a.clone: print('thư mục giao hàng sẽ là: ' + _dest(c, a.so) + '  |  video gốc: ' + a.clone, file=sys.stderr)
    _lib_hook(a.so, 'Chưa viết', create=False)

def _repeat_ids(d, g, st):
    """Cổng lặp (vd part:*): từng phần đã có file mà chưa duyệt; chưa có phần nào thì trả lại mẫu part:*."""
    import glob, re
    pre = g['id'][:-1]
    req = next((r for r in g.get('requires', []) if '{N}' in r), None)
    ns = []
    if req:
        pat = re.compile(re.escape(req).replace(re.escape('{N}'), r'(\d+)') + '$')
        for p in glob.glob(os.path.join(d, req.replace('{N}', '*'))):
            m = pat.match(os.path.relpath(p, d).replace(os.sep, '/'))
            if m: ns.append(int(m.group(1)))
    ids = [pre + str(n) for n in sorted(ns) if pre + str(n) not in st]
    if not ids and not any(k.startswith(pre) for k in st): ids = [g['id']]
    return ids

def cmd_progress(a):
    import glob
    c = load(); d = os.path.join(work_root(c), c.get('channel',''), a.so)
    if not os.path.isdir(d): sys.exit('no video folder')
    has = lambda p: os.path.exists(os.path.join(d, p))
    gf = os.path.join(d, 'gates.json'); st = json.load(open(gf, encoding='utf-8')) if os.path.exists(gf) else {}
    try: vm = json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8'))
    except Exception: vm = {}
    if vm.get('short') and vm.get('kieu_short') == 'cat':   # Short cắt đoạn: chỉ các cổng của skill short
        au = vm.get('auto'); todo = [g for g in _gates() if g['skill'] == 'short' and g['id'] not in st]
        print(json.dumps({'thu_muc': d, 'short': True, 'video_chinh': vm.get('chinh'), 'doan': vm.get('doan'), 'buoc_tiep': todo[0]['id'] if todo else 'xong',
                          'auto_mode': au, 'cho_nguoi_dung_xac_nhan': [g['id'] for g in todo if _etype(g, au) == 'user' or au is not True],
                          'agent_tu_quyet': [g['id'] for g in todo if _etype(g, au) == 'agent' and au is True],
                          'xong': [g['id'] for g in _gates() if g['skill'] == 'short' and g['id'] in st]}, ensure_ascii=False)); return
    # xong = có file VÀ cổng chốt của bước đã duyệt
    gm = lambda *gs: all(x in st for x in gs)
    sdl = _is_sdl(d)   # Short độc lập: video dọc, không có chương
    steps = [('script', has('script/08_final.txt'), ('script_locked',)),
             ('produce', bool(glob.glob(os.path.join(d, 'out', '*_short.mp4' if sdl else '*_1080p.mp4'))), ('final_rendered',)),
             ('thumbnail', bool(glob.glob(os.path.join(d, 'thumb', 'thumbnail_portrait_*.png' if sdl else 'thumbnail_*.png'))), ('thumb_approved',)),
             ('seo', has('script/10_metadata.md'), ('seo_title',) if sdl else ('seo_title', 'chapters_filled')),
             ('publish', 'export_verified' in st, ('publish_ok',))]
    done = [n for n, ok, g in steps if ok and gm(*g)]
    wait = [{'buoc': n, 'cho_chot': [x for x in g if x not in st]} for n, ok, g in steps if ok and not gm(*g)]
    nxt = next((n for n, ok, g in steps if not (ok and gm(*g))), 'xong')
    strict = _auto(d) is not True
    todo = []
    for g in _gates():
        if g['skill'] != nxt or (sdl and g['id'] == 'chapters_filled'): continue
        if '*' not in g['id']:
            if g['id'] not in st: todo.append((g['id'], g))
            continue
        todo += [(i, g) for i in _repeat_ids(d, g, st)]
    pend = [i for i, g in todo if _etype(g, _auto(d)) == 'user' or strict]
    auto = [i for i, g in todo if _etype(g, _auto(d)) == 'agent' and not strict]
    print(json.dumps({'thu_muc': d, 'buoc_tiep': nxt, 'auto_mode': _auto(d), 'cho_nguoi_dung_xac_nhan': pend, 'agent_tu_quyet': auto, 'xong': done, 'co_file_nhung_chua_chot': wait}, ensure_ascii=False))

# ---- Short: lấy một đoạn nhỏ từ video chính, khung dọc 1080x1920, thư viện riêng, giao hàng ở N.3
SHORT_STATUSES = STATUSES   # Short dùng đủ 9 trạng thái như video chính
SLIB_COLS = ['Thứ tự', 'Mã Short', 'Kiểu', 'Video chính', 'Tên video chính', 'Link video chính', 'Tiêu đề Short', 'Đoạn lấy', 'Thời lượng (giây)',
             'Trạng thái', 'Video output', 'Ngày đăng', 'Link Short', 'Ghi chú video chính', 'Ghi chú']

def _short_mod():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import short as m
    return m

def _short_base(c):
    """Thư mục N.3 - Short <kênh> (nếu kênh chưa có thì dùng <storage_dir>/<kênh>/Short)."""
    if c.get('short_dir'): return os.path.expanduser(c['short_dir'])
    ch = os.path.expanduser(c.get('channel_dir') or '')
    if ch and os.path.isdir(ch):
        import unicodedata; nfc = lambda t: unicodedata.normalize('NFC', t)
        m = next((x for x in sorted(os.listdir(ch)) if re.match(r'\d+\.3 - ', nfc(x)) and os.path.isdir(os.path.join(ch, x))), None)
        if m: return os.path.join(ch, m)
        if c.get('channel_no'): return os.path.join(ch, TREE[2].format(n=c['channel_no'], k=c['channel']))
    return os.path.join(os.path.expanduser(c['storage_dir']), c['channel'], 'Short')

def _short_dest(c, sid): return os.path.join(_short_base(c), sid)

def _main_files(c, chinh):
    """Video chính (1080p) và SRT cuối: ưu tiên thư mục giao hàng, rồi thư mục làm việc."""
    wd = os.path.join(work_root(c), c.get('channel', ''), chinh); dd = _dest(c, chinh)
    mp4 = (sorted(glob.glob(os.path.join(dd, '*_1080p.mp4'))) + sorted(glob.glob(os.path.join(wd, 'out', '*_1080p.mp4'))))
    srt = (sorted(glob.glob(os.path.join(dd, '*.srt'))) + sorted(glob.glob(os.path.join(wd, 'data', 'fixed.srt'))))
    return (mp4[0] if mp4 else None), (srt[0] if srt else None)

def _main_materials(c, chinh, outdir, script_override=None):
    """Chép tài liệu của video chính để Short tham khảo (không để trích): kịch bản chốt, kiểm chứng, từ khóa SEO, lời video gốc.
    Lấy từ thư mục làm việc; đã giao hàng và dọn thì lấy từ gói nguồn."""
    rels = {'final.txt': 'script/08_final.txt', 'factcheck.md': 'script/09_factcheck.md', 'seo-keywords.md': 'script/data/seo-keywords.md',
            'metadata.md': 'script/10_metadata.md', 'tags.txt': 'script/tags.txt', 'source_transcript.txt': 'data/source_transcript.txt'}
    os.makedirs(outdir, exist_ok=True); got = {}
    wd = os.path.join(work_root(c), c.get('channel', ''), chinh)
    for k, rel in rels.items():
        f = os.path.join(wd, rel)
        if os.path.exists(f): shutil.copy(f, os.path.join(outdir, k)); got[k] = f
    if len(got) < len(rels):
        tars = [t for t in (_pack_path(c, chinh), os.path.join(_dest(c, chinh), 'source', '%s_source.tar.gz' % chinh)) if os.path.exists(t)]
        if tars:
            with tarfile.open(tars[0], 'r:gz') as tf:
                names = {m.name: m for m in tf.getmembers() if m.isfile()}
                for k, rel in rels.items():
                    mem = names.get('%s/%s' % (chinh, rel))
                    if k not in got and mem is not None:
                        with tf.extractfile(mem) as src, open(os.path.join(outdir, k), 'wb') as dst: shutil.copyfileobj(src, dst)
                        got[k] = tars[0] + '::' + mem.name
    if script_override and os.path.exists(os.path.expanduser(script_override)):
        shutil.copy(os.path.expanduser(script_override), os.path.join(outdir, 'final.txt')); got['final.txt'] = script_override
    return got

def _short_next_id(c, chinh):
    used = set()
    pat = re.compile(r'^%s-S(\d+)' % re.escape(chinh))
    for base in (os.path.join(work_root(c), c.get('channel', '')), _short_base(c)):
        if os.path.isdir(base):
            for x in os.listdir(base):
                m = pat.match(x)
                if m: used.add(int(m.group(1)))
    f = _slib_path(c)
    for r in _slib_read(f):
        m = pat.match(r.get('Mã Short', ''))
        if m: used.add(int(m.group(1)))
    return '%s-S%d' % (chinh, max(used) + 1 if used else 1)

def _slib_path(c):
    if c.get('short_library_path'): return os.path.expanduser(c['short_library_path'])
    base = os.path.expanduser(c.get('channel_dir') or os.path.join(c.get('storage_dir', '.'), c.get('channel', '')))
    return os.path.join(base, 'Thư viện Short %s.csv' % c.get('channel', 'kênh'))

def _slib_read(f):
    import csv
    if not os.path.exists(f): return []
    with open(f, encoding='utf-8-sig', newline='') as fh: return [r for r in csv.DictReader(fh)]

def _slib_write(f, rows):
    import csv
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=SLIB_COLS); w.writeheader()
        for r in rows: w.writerow({k: r.get(k, '') for k in SLIB_COLS})

def _slib_set(c, sid, **cols):
    """Ghi/ cập nhật một dòng thư viện Short. CSV: tự ghi. Google Sheet (short_library_sheet): in dòng cần ghi để Claude ghi bằng công cụ Sheets."""
    cols = {k: v for k, v in cols.items() if v not in (None, '')}
    if cols.get('Trạng thái') == 'Đã đăng' and not cols.pop('_by_user', False): sys.exit('"Đã đăng" chỉ ghi khi người dùng nói đã đăng: dùng --by user')
    cols.pop('_by_user', None)
    if c.get('short_library_sheet'):
        print('THƯ VIỆN SHORT: ' + json.dumps({'sheet': c['short_library_sheet'], 'tab': 'Thư viện Short', 'header_row': 1, 'ma_short': sid, 'ghi': cols,
              'cach_lam': 'đọc hàng 1 (tiêu đề), tìm cột THEO TÊN; tìm dòng có "Mã Short" = ma_short, chưa có thì thêm dòng cuối (Thứ tự = số lớn nhất + 1); chỉ ghi các cột trong "ghi"; trạng thái không lùi (thu_tu)',
              'thu_tu': SHORT_STATUSES[:-1]}, ensure_ascii=False)); return
    f = _slib_path(c); rows = _slib_read(f)
    r = next((x for x in rows if x['Mã Short'] == sid), None)
    if r is None:
        r = {'Thứ tự': str(len(rows) + 1), 'Mã Short': sid}; rows.append(r)
    cur, new = r.get('Trạng thái', ''), cols.get('Trạng thái')
    rk = lambda x: SHORT_STATUSES.index(x) if x in SHORT_STATUSES[:-1] else -1
    if new and cur and cur != 'Tạm dừng' and rk(new) < rk(cur) and new != 'Tạm dừng': cols.pop('Trạng thái')   # trạng thái không lùi
    r.update(cols); _slib_write(f, rows)
    print('THƯ VIỆN SHORT: %s -> %s (%s)' % (sid, r.get('Trạng thái', ''), os.path.basename(f)))

def _svid(sid):
    d = _vdir(sid); v = json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8'))
    if not v.get('short'): sys.exit('%s không phải Short' % sid)
    return d, v

def cmd_short(a):
    m = _short_mod(); c = load(); mm = missing(c)
    if mm: sys.exit('chưa setup, thiếu: ' + ', '.join(mm))
    act = a.action
    if act == 'new':   # Short độc lập: video riêng, kịch bản mới, chạy đủ quy trình như video chính
        if not a.auto: sys.exit('ask the user: turn AUTO mode on for this Short? Then rerun with --auto on|off')
        chinh = a.so; sid = _short_next_id(c, chinh); d = os.path.join(work_root(c), c['channel'], sid)
        for sub in ('script', 'data/chinh', 'assets', 'out', 'thumb'): os.makedirs(os.path.join(d, sub), exist_ok=True)
        eng = os.path.join(ROOT, 'template')
        for sub in ('render', 'srt', 'scripts', 'audio', 'rig'):
            if os.path.isdir(os.path.join(eng, sub)): shutil.copytree(os.path.join(eng, sub), os.path.join(d, sub), dirs_exist_ok=True)
        shutil.copy(os.path.join(eng, 'requirements.txt'), d)
        got = _main_materials(c, chinh, os.path.join(d, 'data', 'chinh'), a.chinh_script)
        if 'final.txt' not in got:
            shutil.rmtree(d, ignore_errors=True)
            sys.exit('không tìm thấy kịch bản chốt của video chính %s (script/08_final.txt trong thư mục làm việc hoặc gói nguồn đã đóng); chỉ định file bằng --chinh-script' % chinh)
        # file dùng cho bộ kiểm tra trùng câu (--source): kịch bản video chính + lời video gốc nếu có
        with open(os.path.join(d, 'data', 'chinh', 'khong_trich.txt'), 'w', encoding='utf-8') as out:
            for k in ('final.txt', 'source_transcript.txt'):
                if k in got: out.write(open(os.path.join(d, 'data', 'chinh', k), encoding='utf-8').read() + '\n')
        goc = (a.goc or '').strip()
        open(os.path.join(d, 'script', '02_goc.md'), 'w', encoding='utf-8').write(
            '# Góc kể của Short %s (từ video chính %s)\n\nÝ chính (một ý duy nhất): %s\n\nMóc mở đầu (3 giây đầu):\nĐiểm trả lời / cú chốt:\nCâu dẫn về video chính (cuối Short):\nĐộ dài mục tiêu: 20-59 giây (khoảng 200-230 âm tiết)\n\n'
            'Ghi chú: Short này là video ĐỘC LẬP, kịch bản viết mới, không trích câu nào của video chính hay video gốc.\n' % (sid, chinh, goc or '(điền khi chốt góc)'))
        json.dump({'so': sid, 'short': True, 'kieu_short': 'doc-lap', 'chinh': chinh, 'kenh': c['channel'], 'auto': a.auto == 'on', 'goc': goc,
                   'chinh_tieu_de': a.chinh_title or '', 'khung': '1080x1920'}, open(os.path.join(d, 'VIDEO.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
        json.dump({'auto_mode_choice': {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': 'user', 'note': 'auto ' + a.auto}},
                  open(os.path.join(d, 'gates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print(d)
        print(json.dumps({'ma_short': sid, 'tai_lieu_video_chinh': sorted(got), 'giao_hang': _short_dest(c, sid), 'khung': '1080x1920',
                          'kiem_tra_trich': 'check_script.py --source data/chinh/khong_trich.txt'}, ensure_ascii=False), file=sys.stderr)
        _slib_set(c, sid, **{'Kiểu': 'Độc lập', 'Video chính': chinh, 'Tên video chính': a.chinh_title, 'Link video chính': a.chinh_link, 'Trạng thái': 'Chưa viết',
                             'Ghi chú video chính': 'Viết lại độc lập từ chủ đề của video %s%s, không trích đoạn' % (chinh, (' "%s"' % a.chinh_title) if a.chinh_title else '')})
        return
    if act == 'cut':
        if not a.start or not a.end: sys.exit('cần --start và --end (mm:ss) của đoạn lấy từ video chính')
        mp4, srt = (a.video, a.srt) if a.video else _main_files(c, a.so)
        srt = a.srt or srt
        if not mp4 or not os.path.exists(mp4): sys.exit('không thấy video chính %s (cần *_1080p.mp4 trong thư mục giao hàng hoặc out/ của thư mục làm việc); chỉ định bằng --video' % a.so)
        if not srt or not os.path.exists(srt): sys.exit('không thấy SRT cuối của video chính; chỉ định bằng --srt')
        try: t0, t1 = m.parse_time(a.start), m.parse_time(a.end)
        except ValueError as e: sys.exit(str(e))
        info = m.probe(mp4)
        if t1 <= t0 or t1 > info['dur'] + 0.5: sys.exit('đoạn không hợp lệ (video chính dài %s)' % m.fmt_mmss(info['dur']))
        cues = m.read_srt(srt)
        if not a.no_snap: t0, t1 = m.snap(cues, t0, t1)
        lim = m.MAX_LONG if a.long else m.MAX_STD
        if t1 - t0 > lim: sys.exit('đoạn dài %.0fs, Short chuẩn ≤ %ds (thêm --long nếu muốn tới 179s, lúc đó không còn là Short chuẩn 59s)' % (t1 - t0, m.MAX_STD))
        if t1 - t0 < 8: sys.exit('đoạn quá ngắn (%.0fs), nên 20–59 giây' % (t1 - t0))
        if not a.auto: sys.exit('ask the user: turn AUTO mode on for this Short? Then rerun with --auto on|off')
        sid = _short_next_id(c, a.so); d = os.path.join(work_root(c), c['channel'], sid)
        for sub in ('data', 'out'): os.makedirs(os.path.join(d, sub), exist_ok=True)
        sl = m.slice_cues(cues, t0, t1); m.write_srt(sl, os.path.join(d, 'data', 'doan.srt'))
        vj = {'so': sid, 'short': True, 'chinh': a.so, 'kenh': c['channel'], 'auto': a.auto == 'on', 'layout': a.layout or 'blur', 'focus': 0.5 if a.focus is None else a.focus,
              'kieu_short': 'cat', 'nguon_mp4': mp4, 'nguon_srt': srt, 'doan': {'start': round(t0, 3), 'end': round(t1, 3)}, 'chinh_tieu_de': a.chinh_title or ''}
        json.dump(vj, open(os.path.join(d, 'VIDEO.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
        json.dump({'auto_mode_choice': {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': 'user', 'note': 'auto ' + a.auto}},
                  open(os.path.join(d, 'gates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        ev = os.path.join(work_root(c), c['channel'], a.so, 'script', 'data', 'seo-keywords.md')
        if os.path.exists(ev): shutil.copy(ev, os.path.join(d, 'data', 'seo-keywords-video-chinh.md'))
        print(d)
        print(json.dumps({'ma_short': sid, 'doan': '%s - %s' % (m.fmt_mmss(t0), m.fmt_mmss(t1)), 'giay': round(t1 - t0, 1), 'so_cau': len(sl),
                          'giao_hang': _short_dest(c, sid), 'khung': '1080x1920', 'layout': a.layout or 'blur'}, ensure_ascii=False), file=sys.stderr)
        _slib_set(c, sid, **{'Video chính': a.so, 'Tên video chính': a.chinh_title, 'Link video chính': a.chinh_link, 'Đoạn lấy': '%s - %s' % (m.fmt_mmss(t0), m.fmt_mmss(t1)),
                             'Thời lượng (giây)': str(round(t1 - t0)), 'Trạng thái': 'Đã tạo kịch bản', 'Kiểu': 'Cắt đoạn',
                             'Ghi chú video chính': 'Lấy đoạn %s - %s của video %s%s' % (m.fmt_mmss(t0), m.fmt_mmss(t1), a.so, (' "%s"' % a.chinh_title) if a.chinh_title else '')})
        return
    if act == 'plan':
        mp4, srt = _main_files(c, a.so); info = m.probe(mp4) if mp4 else {}
        print(json.dumps({'video_chinh': mp4, 'srt': srt, 'dai': m.fmt_mmss(info.get('dur', 0)) if info else None,
                          'khung_goc': '%sx%s' % (info.get('w'), info.get('h')) if info else None,
                          'giao_hang_short': _short_base(c), 'chuan': 'dọc 1080x1920, 30fps, 20–59 giây, bắt đầu và kết thúc ở ranh giới câu, chữ trong vùng an toàn'}, ensure_ascii=False, indent=2)); return
    if act == 'list':
        base = os.path.join(work_root(c), c['channel']); out = []
        for x in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            vf = os.path.join(base, x, 'VIDEO.json')
            if re.match(r'^%s-S\d+$' % re.escape(a.so), x) and os.path.exists(vf):
                v = json.load(open(vf, encoding='utf-8')); out.append({'ma': x, 'doan': v.get('doan'), 'layout': v.get('layout')})
        print(json.dumps({'dang_lam': out, 'thu_vien': _slib_path(c) if not c.get('short_library_sheet') else c['short_library_sheet']}, ensure_ascii=False, indent=2)); return
    if act == 'burn':   # Short độc lập: video dọc đã dựng + trộn tiếng → đốt phụ đề, logo, chuẩn 1080x1920, -14 LUFS
        d = _vdir(a.so); v = _vmeta(d)
        if not v.get('short'): sys.exit('%s không phải Short' % a.so)
        try: import PIL  # noqa
        except ImportError:
            vpy = next((x for x in (os.path.join(H, 'venv', 'bin', 'python'), os.path.expanduser('~/.vox-total/venv/bin/python')) if os.path.exists(x)), None)
            if vpy and os.path.abspath(sys.executable) != os.path.abspath(vpy): os.execv(vpy, [vpy] + sys.argv)
            sys.exit('cần Pillow: chạy studio.py install-env')
        vid = a.video if a.video else next(iter(sorted(glob.glob(os.path.join(d, 'out', '*_master.mp4')) + glob.glob(os.path.join(d, 'lemo', 'out', '*.mp4')))), None)
        srt = a.srt or os.path.join(d, 'data', 'fixed.srt')
        if not vid or not os.path.exists(vid): sys.exit('thiếu video dọc đã dựng: dùng --video <file>')
        if not os.path.exists(srt): sys.exit('thiếu SRT cuối: dùng --srt <file> (mặc định data/fixed.srt)')
        caps = m.chunks(m.read_srt(srt), a.words); out = os.path.join(d, 'out', '%s_%s_short.mp4' % (a.so, _slug(c['channel'])))
        m.burn(vid, caps, out, logo=None if a.no_logo else (os.path.expanduser(c['logo']) if c.get('logo') else None), logo_opacity=float(c.get('logo_opacity', 0.35)),
               font=c.get('short_font'), work=os.path.join(d, 'data'), size=a.size, cap_y=a.cap_y)
        p, errs = m.check(out)
        print(json.dumps({'file': out, 'khung': '%sx%s' % (p['w'], p['h']), 'giay': round(p['dur'], 1), 'cau_phu_de': len(caps), 'loi': errs}, ensure_ascii=False))
        if errs: sys.exit(1)
        return
    d, v = _svid(a.so); sid = a.so
    if act == 'render':
        try: import PIL  # noqa
        except ImportError:
            vpy = next((x for x in (os.path.join(H, 'venv', 'bin', 'python'), os.path.expanduser('~/.vox-total/venv/bin/python')) if os.path.exists(x)), None)
            if vpy and os.path.abspath(sys.executable) != os.path.abspath(vpy): os.execv(vpy, [vpy] + sys.argv)
            sys.exit('cần Pillow: chạy studio.py install-env')
        st = json.load(open(os.path.join(d, 'gates.json'), encoding='utf-8'))
        if 'short_doan' not in st: sys.exit('chưa duyệt đoạn lấy (gate short_doan)')
        if a.layout: v['layout'] = a.layout
        if a.focus is not None: v['focus'] = a.focus
        json.dump(v, open(os.path.join(d, 'VIDEO.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
        cues = m.read_srt(os.path.join(d, 'data', 'doan.srt')); caps = m.chunks(cues, a.words)
        out = os.path.join(d, 'out', 'short.mp4')
        m.render(v['nguon_mp4'], v['doan']['start'], v['doan']['end'], caps, out, layout=v.get('layout', 'blur'), focus=v.get('focus', 0.5),
                 logo=None if a.no_logo else (os.path.expanduser(c['logo']) if c.get('logo') else None), logo_opacity=float(c.get('logo_opacity', 0.35)),
                 font=c.get('short_font'), work=os.path.join(d, 'data'), size=a.size)
        p, errs = m.check(out)
        print(json.dumps({'file': out, 'khung': '%sx%s' % (p['w'], p['h']), 'giay': round(p['dur'], 1), 'cau_phu_de': len(caps), 'loi': errs}, ensure_ascii=False))
        if errs: sys.exit(1)
        _slib_set(c, sid, **{'Trạng thái': 'Đã dựng'}); return
    if act == 'finish':
        st = json.load(open(os.path.join(d, 'gates.json'), encoding='utf-8'))
        for g in ('short_doan', 'short_rendered', 'short_preview'):
            if g not in st: sys.exit('chưa duyệt cổng %s' % g)
        out = os.path.join(d, 'out', 'short.mp4'); p, errs = m.check(out)
        if errs: sys.exit('Short chưa đạt chuẩn: ' + '; '.join(errs))
        dest = _short_dest(c, sid); os.makedirs(dest, exist_ok=True); name = '%s_%s' % (sid, _slug(c['channel']))
        loc = c.get('subtitle_locale') or {'vi': 'vi_VN', 'en': 'en_US'}.get(c.get('language', ''), (c.get('language', 'xx') + '_XX'))
        items = [(out, name + '_short.mp4'), (os.path.join(d, 'data', 'doan.srt'), '%s.%s.srt' % (name, loc))]
        if c.get('storage') != 'drive' and os.path.exists(os.path.join(d, 'metadata.md')): items.append((os.path.join(d, 'metadata.md'), sid + '_metadata.md'))
        for f in sorted(glob.glob(os.path.join(d, 'thumb', '*.png'))): items.append((f, '%s_%s' % (sid, os.path.basename(f))))
        res = []
        for src, nm in items:
            tgt = os.path.join(dest, nm)
            if os.path.exists(tgt) and _sha(tgt) != _sha(src): sys.exit('%s đã có và khác nội dung: hỏi người dùng trước khi ghi đè' % tgt)
            shutil.copy2(src, tgt); res.append({'file': nm, 'khop': _sha(tgt) == _sha(src)})
        ok = all(r['khop'] for r in res); print(json.dumps({'giao_hang': dest, 'files': res, 'all_match': ok}, ensure_ascii=False, indent=2))
        if not ok: sys.exit(1)
        st['short_exported'] = {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': 'agent', 'note': '%d file khớp byte' % len(res)}
        json.dump(st, open(os.path.join(d, 'gates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        _slib_set(c, sid, **{'Trạng thái': 'Sẵn sàng đăng', 'Tiêu đề Short': a.title, 'Video output': os.path.basename(_short_base(c)) + '/' + sid})
        if not a.keep:
            trash = os.path.expanduser('~/.Trash') if sys.platform == 'darwin' else os.path.expanduser('~/.local/share/Trash/files'); os.makedirs(trash, exist_ok=True)
            tgt = os.path.join(trash, '%s-%s-%s' % (sid, _slug(c['channel']), datetime.datetime.now().strftime('%Y%m%d-%H%M%S')))
            shutil.move(d, tgt); print('đã chuyển thư mục làm việc vào Thùng rác: ' + tgt)
        return
    if act == 'library':
        _slib_set(c, sid, **{'Trạng thái': a.status, 'Tiêu đề Short': a.title, 'Link Short': a.url, 'Ghi chú': a.note, '_by_user': a.by == 'user'}); return

def cmd_short_library(a):
    c = load()
    if a.action == 'template':
        print(json.dumps({'tab': 'Thư viện Short', 'hang_tieu_de': 1, 'cot': SLIB_COLS, 'trang_thai': SHORT_STATUSES,
                          'chi_nguoi_dung_ghi': ['Đã đăng'],
                          'quy_tac': ['Tìm cột theo TÊN ở hàng 1; "Mã Short" dạng <mã video chính>-S<k> (vd 005-S1)',
                                      'Cột "Video chính" + "Ghi chú video chính" cho biết Short lấy từ video nào, đoạn nào',
                                      'Cột "Video output" trỏ tới thư mục N.3 - Short <kênh>/<mã Short>']}, ensure_ascii=False, indent=2)); return
    if a.action == 'init':
        if c.get('short_library_sheet'): print(json.dumps({'sheet': c['short_library_sheet'], 'ghi_chu': 'đã có Sheet Short'}, ensure_ascii=False)); return
        f = _slib_path(c); existed = os.path.exists(f)
        if not existed: _slib_write(f, [])
        print(json.dumps({'file': f, 'created': not existed, 'goi_y': 'kênh dùng Google Sheet: tải file CSV này lên thư mục kênh dạng Google Sheet tên "00 Thư viện Short %s" rồi studio.py set short_library_sheet=<ID>' % c.get('channel', '')}, ensure_ascii=False)); return
    f = _slib_path(c)
    print(json.dumps({'file': c.get('short_library_sheet') or f, 'rows': _slib_read(f) if not c.get('short_library_sheet') else 'đọc bằng công cụ Google Sheets'}, ensure_ascii=False, indent=2))

def main():
    p = argparse.ArgumentParser(); p.add_argument('--channel', help='chạy cho kênh này thay vì kênh đang dùng'); sp = p.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('status'); s.add_argument('--brief', action='store_true'); s.set_defaults(f=cmd_status)
    s = sp.add_parser('set'); s.add_argument('pairs', nargs='+'); s.set_defaults(f=cmd_set)
    s = sp.add_parser('set-key'); s.add_argument('name'); s.set_defaults(f=cmd_set_key)
    sp.add_parser('profile').set_defaults(f=cmd_profile)
    s = sp.add_parser('auto'); s.add_argument('so'); s.add_argument('value', nargs='?', choices=['on','off']); s.set_defaults(f=cmd_auto)
    s = sp.add_parser('voice'); s.add_argument('so'); s.add_argument('--speed', type=float); s.set_defaults(f=cmd_voice)
    s = sp.add_parser('image'); s.add_argument('so'); s.add_argument('--prompt-file', required=True); s.add_argument('--out', required=True); s.add_argument('--count', type=int, default=1); s.add_argument('--size', default='1280x720'); s.set_defaults(f=cmd_image)
    s = sp.add_parser('export'); s.add_argument('so'); s.set_defaults(f=cmd_export)
    s = sp.add_parser('archive'); s.add_argument('so'); s.add_argument('--yes', action='store_true'); s.set_defaults(f=cmd_archive)
    s = sp.add_parser('restore'); s.add_argument('so'); s.set_defaults(f=cmd_restore)
    s = sp.add_parser('library'); s.add_argument('action', choices=['list', 'set', 'init']); s.add_argument('so', nargs='?'); s.add_argument('--status'); s.add_argument('--title'); s.add_argument('--url'); s.add_argument('--keyword'); s.add_argument('--minutes'); s.add_argument('--priority'); s.add_argument('--style'); s.add_argument('--note'); s.add_argument('--by', choices=['user', 'agent'], default='agent'); s.set_defaults(f=cmd_library)
    sp.add_parser('library-template').set_defaults(f=cmd_library_template)
    s = sp.add_parser('style'); s.add_argument('action', choices=['list', 'use', 'show', 'choose', 'add', 'remove']); s.add_argument('id', nargs='?'); s.add_argument('--video'); s.add_argument('--name'); s.add_argument('--fits'); s.add_argument('--from', dest='src'); s.set_defaults(f=cmd_style)
    s = sp.add_parser('kieu'); s.add_argument('value', nargs='?', choices=KIEU); s.set_defaults(f=cmd_kieu)
    s = sp.add_parser('source'); s.add_argument('so'); s.add_argument('--asr', action='store_true'); s.add_argument('--ocr', action='store_true'); s.add_argument('--crop', help='vùng phụ đề cho OCR, dạng ffmpeg crop=W:H:X:Y (mặc định dải 57%%-77%% chiều cao)'); s.set_defaults(f=cmd_source)
    s = sp.add_parser('clone'); s.add_argument('so'); s.add_argument('mode', nargs='?', choices=['goc', 'sua']); s.set_defaults(f=cmd_clone)
    sp.add_parser('channels').set_defaults(f=cmd_channels)
    s = sp.add_parser('use'); s.add_argument('name'); s.add_argument('--global', dest='glob', action='store_true'); s.set_defaults(f=cmd_use)
    s = sp.add_parser('add-channel'); s.add_argument('name'); s.add_argument('--from', dest='copy_from'); s.set_defaults(f=cmd_add_channel)
    s = sp.add_parser('style-ref'); s.add_argument('action', choices=['list', 'add', 'new', 'shared', 'off', 'on', 'portable']); s.add_argument('path', nargs='?'); s.set_defaults(f=cmd_style_ref)
    sp.add_parser('find-drive').set_defaults(f=cmd_find_drive)
    s = sp.add_parser('init-tree'); s.add_argument('--root', required=True); s.add_argument('--storage', choices=['drive', 'local'], required=True); s.add_argument('--number', type=int); s.add_argument('--create', action='store_true'); s.add_argument('--library'); s.set_defaults(f=cmd_init_tree)
    s = sp.add_parser('model'); s.add_argument('stage', choices=['script', 'build', 'review', 'design', 'qa', 'hard', 'mech', 'effort']); s.set_defaults(f=cmd_model)
    s = sp.add_parser('note'); s.add_argument('so'); s.add_argument('text'); s.set_defaults(f=cmd_note)
    s = sp.add_parser('finish'); s.add_argument('so'); s.add_argument('--title', required=True); s.add_argument('--keyword'); s.add_argument('--minutes'); s.set_defaults(f=cmd_finish)
    sp.add_parser('install-env').set_defaults(f=cmd_install_env)
    sp.add_parser('style-path').set_defaults(f=cmd_style_path)
    s = sp.add_parser('gate'); s.add_argument('action', choices=['list','approve','check','reset']); s.add_argument('so'); s.add_argument('gate', nargs='?'); s.add_argument('--note'); s.add_argument('--by', choices=['user','agent']); s.add_argument('--external', action='store_true'); s.add_argument('--skip-retention', metavar='LÝ_DO', help='người dùng chấp nhận duyệt dù nhịp giữ chân chưa đạt'); s.add_argument('--skip-steps', metavar='LÝ_DO', help='người dùng chấp nhận duyệt cổng thumbnail/SEO dù còn thiếu bước'); s.set_defaults(f=cmd_gate)
    s = sp.add_parser('short'); s.add_argument('action', choices=['new', 'cut', 'plan', 'list', 'render', 'finish', 'library', 'burn']); s.add_argument('so', help='new/cut/plan/list: mã video chính; còn lại: mã Short (vd 005-S1)')
    s.add_argument('--start'); s.add_argument('--end'); s.add_argument('--goc', help='new: góc kể / ý chính của Short'); s.add_argument('--chinh-script', help='new: kịch bản chốt của video chính nếu không tự tìm được'); s.add_argument('--cap-y', type=int, default=1250); s.add_argument('--video', help='video chính (mặc định tự tìm)'); s.add_argument('--srt'); s.add_argument('--auto', choices=['on', 'off'])
    s.add_argument('--layout', choices=['blur', 'crop']); s.add_argument('--focus', type=float, help='crop: tiêu điểm ngang 0..1'); s.add_argument('--long', action='store_true'); s.add_argument('--no-snap', action='store_true')
    s.add_argument('--chinh-title'); s.add_argument('--chinh-link'); s.add_argument('--title'); s.add_argument('--url'); s.add_argument('--status'); s.add_argument('--note'); s.add_argument('--by', choices=['user', 'agent'], default='agent')
    s.add_argument('--words', type=int, default=6, help='số từ tối đa mỗi mảnh phụ đề'); s.add_argument('--size', type=int, default=68); s.add_argument('--no-logo', action='store_true'); s.add_argument('--keep', action='store_true'); s.set_defaults(f=cmd_short)
    s = sp.add_parser('docs-dir'); s.add_argument('so'); s.set_defaults(f=cmd_docs_dir)
    s = sp.add_parser('short-library'); s.add_argument('action', choices=['template', 'init', 'list']); s.set_defaults(f=cmd_short_library)
    s = sp.add_parser('style-check'); s.add_argument('value', nargs='?', choices=['on','off']); s.set_defaults(f=cmd_style_check)
    s = sp.add_parser('retention-check'); s.add_argument('value', nargs='?', choices=['on','off']); s.set_defaults(f=cmd_retention_check)
    s = sp.add_parser('retention'); s.add_argument('so'); s.add_argument('--avg-view-pct', type=float); s.add_argument('--avg-view-sec', type=int); s.add_argument('--drops', help='các giây có điểm rơi, vd 123,310,455'); s.add_argument('--notes'); s.set_defaults(f=cmd_retention)
    s = sp.add_parser('new-video'); s.add_argument('--day-du', action='store_true', help='kênh mặc định clone nhanh nhưng video này làm đầy đủ'); s.add_argument('--clone', metavar='VIDEO_GOC', help='clone nhanh: link hoặc file video gốc (bắt buộc khi clone)'); s.add_argument('--auto', choices=['on','off']); s.add_argument('--redo', action='store_true'); s.add_argument('so'); s.add_argument('--short', action='store_true'); s.set_defaults(f=cmd_new_video)
    s = sp.add_parser('huashu', help='đoạn hoạt hình Huashu Art Motion cho lemo-hon-hop'); s.add_argument('action', choices=['install', 'status', 'render', 'ghep']); s.add_argument('so', nargs='?')
    s.add_argument('--spec'); s.add_argument('--alpha', action='store_true'); s.add_argument('--stills', help='render: chỉ xuất ảnh ở các giây này, vd 0.5,2,4'); s.add_argument('--out'); s.add_argument('--base', help='ghep: video Lemo (mặc định lemo/out/video.mp4)'); s.add_argument('--list', help='ghep: danh sách (mặc định huashu/ghep.tsv)'); s.set_defaults(f=cmd_huashu)
    s = sp.add_parser('progress'); s.add_argument('so'); s.set_defaults(f=cmd_progress)
    a = p.parse_args()
    if a.cmd not in ('use', 'add-channel', 'channels'):
        r = _migrate(_raw()); name, src = _session_channel(r)
        if a.channel: FORCE[0] = a.channel; src = 'tham số --channel'
        elif getattr(a, 'so', None) and a.cmd not in ('new-video', 'restore', 'retention'):   # retention: video thường đã dọn, số video trùng giữa các kênh
            v = _channel_of_video(a.so)
            if v: FORCE[0] = v; src = 'thư mục video'
        if len(r['channels']) > 1:
            # chọn lại ở MỖI lệnh; nhiều kênh mà session chưa gắn kênh thì việc ghi vào kênh chung rất dễ nhầm
            guarded = a.cmd in ('new-video', 'set', 'init-tree', 'style-check', 'retention-check', 'retention') or (a.cmd == 'style' and a.action == 'use' and not a.video)
            if guarded and src == 'chung': sys.exit('Có %d kênh (%s) mà session này chưa chọn kênh. Chạy: studio.py use "<kênh>" (chỉ đổi cho session này), hoặc thêm --channel "<kênh>".' % (len(r['channels']), ', '.join(r['channels'])))
            print('[kênh: %s (%s)]' % (FORCE[0] or name, src), file=sys.stderr)
    a.f(a)
main()

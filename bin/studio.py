#!/usr/bin/env python3
"""vox-total: cấu hình kênh, khóa API, thư mục video. Chỉ dùng thư viện chuẩn."""
import argparse, json, os, sys, shutil, subprocess
ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
H = os.path.expanduser(os.environ.get('VOX_TOTAL_HOME') or '~/.vox-total')
CFG, SEC = os.path.join(H, 'config.json'), os.path.join(H, 'secrets.env')
KEYS = {'work_dir','subtitle_locale','channel','host','language','voice_style','logo','logo_corner','logo_opacity','storage','storage_dir',
        'voice_provider','voice_id','voice_speed','image_provider','animation_provider','music_provider','style',
        'channel_dir','video_dir','script_dir','short_dir','library_path','library_sheet','channel_no','model_script','model_build','kieu_video'}
DEFAULT = {'logo_corner':'top-right','logo_opacity':0.35,'storage':'local','voice_speed':1.0,'style':'lemo-hon-hop',
           'animation_provider':'khong','model_script':'claude-opus-5-5','model_build':'claude-sonnet-5-5'}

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
        for k in ('work_dir', 'language', 'subtitle_locale', 'voice_provider', 'voice_speed', 'image_provider', 'animation_provider', 'music_provider', 'style', 'model_script', 'model_build', 'storage'):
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

def cmd_set(a):
    c = load()
    for kv in a.pairs:
        k, _, v = kv.partition('=')
        if k not in KEYS: sys.exit(f'khóa cấu hình lạ: {k}')
        if k == 'channel' and c.get('channel') and c['channel'] != v: sys.exit('đang ở kênh "%s": thêm kênh khác bằng studio.py add-channel "%s", không đổi tên bằng set' % (c['channel'], v))
        if k == 'kieu_video' and v not in KIEU: sys.exit('kieu_video chỉ nhận: ' + ', '.join(KIEU))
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

def _prereq(d, g, gid, st):
    """Chặn duyệt cổng khi thiếu file bắt buộc hoặc cổng trước chưa duyệt."""
    n = gid.split(':', 1)[1] if ':' in gid else ''
    if gid == 'cluster_chosen' and _is_quick(d):   # clone nhanh: không có bước từ khóa/cụm, ý gốc là video người dùng đưa
        g = dict(g, requires=['data/source_transcript.txt', 'script/00_source_notes.md'])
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
        else: _prereq(d, g, a.gate, st)
        st[a.gate] = {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': a.by, 'note': a.note or ''}
        hook = GATE_STATUS.get(a.gate)
    elif a.action == 'reset':
        st.pop(a.gate, None)
    json.dump(st, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); print(a.action, a.gate)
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
    for n in names:   # thư mục "-đã đăng" là thư mục đã đổi tên sau khi đăng
        if os.path.isdir(os.path.join(base, n)): return base, n
    return base, (so + CLONE_MARK if _video_meta(c, so).get('clone_nguon') and c.get('kieu_video') != 'clone-nhanh' else so)   # kênh chuyên clone: không cần đánh dấu

def _dest(c, so):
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
    v = sorted(glob.glob(os.path.join(d, 'out', '*_1080p.mp4')))
    if not v: sys.exit('no final video: out/*_1080p.mp4 missing (run skill produce first)')
    items.append((v[-1], name + '_1080p.mp4'))
    srt = os.path.join(d, 'data', 'fixed.srt')
    if os.path.exists(srt): items.append((srt, '%s.%s.srt' % (name, loc)))
    for f in sorted(glob.glob(os.path.join(d, 'thumb', 'thumbnail_*.png'))): items.append((f, '%s_%s' % (so, os.path.basename(f))))
    for rel, nm in (('script/10_metadata.md', '%s_metadata.md' % so), ('script/tags.txt', '%s_tags.txt' % so),
                    ('data/credits.csv', '%s_credits.csv' % so)):
        if os.path.exists(os.path.join(d, rel)): items.append((os.path.join(d, rel), os.path.join(DOCS, nm)))
    return items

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
    print(json.dumps({'dest': dest, 'files': rows, 'all_match': ok}, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)

REBUILDABLE = ('out/chunks', 'out/audio', 'out/shots', 'out/lemo', 'out/broll')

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
    c = load(); k = 'model_script' if a.stage == 'script' else 'model_build'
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
    d = os.path.join(work_root(c), c['channel'], ('short-' if a.short else '') + a.so)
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
    # xong = có file VÀ cổng chốt của bước đã duyệt
    gm = lambda *gs: all(x in st for x in gs)
    steps = [('script', has('script/08_final.txt'), ('script_locked',)),
             ('produce', bool(glob.glob(os.path.join(d, 'out', '*_1080p.mp4'))), ('final_rendered',)),
             ('thumbnail', bool(glob.glob(os.path.join(d, 'thumb', 'thumbnail_*.png'))), ('thumb_approved',)),
             ('seo', has('script/10_metadata.md'), ('seo_title', 'chapters_filled')),
             ('publish', 'export_verified' in st, ('publish_ok',))]
    done = [n for n, ok, g in steps if ok and gm(*g)]
    wait = [{'buoc': n, 'cho_chot': [x for x in g if x not in st]} for n, ok, g in steps if ok and not gm(*g)]
    nxt = next((n for n, ok, g in steps if not (ok and gm(*g))), 'xong')
    strict = _auto(d) is not True
    todo = []
    for g in _gates():
        if g['skill'] != nxt: continue
        if '*' not in g['id']:
            if g['id'] not in st: todo.append((g['id'], g))
            continue
        todo += [(i, g) for i in _repeat_ids(d, g, st)]
    pend = [i for i, g in todo if _etype(g, _auto(d)) == 'user' or strict]
    auto = [i for i, g in todo if _etype(g, _auto(d)) == 'agent' and not strict]
    print(json.dumps({'thu_muc': d, 'buoc_tiep': nxt, 'auto_mode': _auto(d), 'cho_nguoi_dung_xac_nhan': pend, 'agent_tu_quyet': auto, 'xong': done, 'co_file_nhung_chua_chot': wait}, ensure_ascii=False))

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
    s = sp.add_parser('model'); s.add_argument('stage', choices=['script', 'build']); s.set_defaults(f=cmd_model)
    s = sp.add_parser('note'); s.add_argument('so'); s.add_argument('text'); s.set_defaults(f=cmd_note)
    s = sp.add_parser('finish'); s.add_argument('so'); s.add_argument('--title', required=True); s.add_argument('--keyword'); s.add_argument('--minutes'); s.set_defaults(f=cmd_finish)
    sp.add_parser('install-env').set_defaults(f=cmd_install_env)
    sp.add_parser('style-path').set_defaults(f=cmd_style_path)
    s = sp.add_parser('gate'); s.add_argument('action', choices=['list','approve','check','reset']); s.add_argument('so'); s.add_argument('gate', nargs='?'); s.add_argument('--note'); s.add_argument('--by', choices=['user','agent']); s.add_argument('--external', action='store_true'); s.set_defaults(f=cmd_gate)
    s = sp.add_parser('style-check'); s.add_argument('value', nargs='?', choices=['on','off']); s.set_defaults(f=cmd_style_check)
    s = sp.add_parser('new-video'); s.add_argument('--day-du', action='store_true', help='kênh mặc định clone nhanh nhưng video này làm đầy đủ'); s.add_argument('--clone', metavar='VIDEO_GOC', help='clone nhanh: link hoặc file video gốc (bắt buộc khi clone)'); s.add_argument('--auto', choices=['on','off']); s.add_argument('--redo', action='store_true'); s.add_argument('so'); s.add_argument('--short', action='store_true'); s.set_defaults(f=cmd_new_video)
    s = sp.add_parser('progress'); s.add_argument('so'); s.set_defaults(f=cmd_progress)
    a = p.parse_args()
    if a.cmd not in ('use', 'add-channel', 'channels'):
        r = _migrate(_raw()); name, src = _session_channel(r)
        if a.channel: FORCE[0] = a.channel; src = 'tham số --channel'
        elif getattr(a, 'so', None) and a.cmd not in ('new-video', 'restore'):
            v = _channel_of_video(a.so)
            if v: FORCE[0] = v; src = 'thư mục video'
        if len(r['channels']) > 1:
            # chọn lại ở MỖI lệnh; nhiều kênh mà session chưa gắn kênh thì việc ghi vào kênh chung rất dễ nhầm
            guarded = a.cmd in ('new-video', 'set', 'init-tree', 'style-check') or (a.cmd == 'style' and a.action == 'use' and not a.video)
            if guarded and src == 'chung': sys.exit('Có %d kênh (%s) mà session này chưa chọn kênh. Chạy: studio.py use "<kênh>" (chỉ đổi cho session này), hoặc thêm --channel "<kênh>".' % (len(r['channels']), ', '.join(r['channels'])))
            print('[kênh: %s (%s)]' % (FORCE[0] or name, src), file=sys.stderr)
    a.f(a)
main()

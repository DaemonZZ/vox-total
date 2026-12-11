#!/usr/bin/env python3
"""vox-total: cấu hình kênh, khóa API, thư mục video. Chỉ dùng thư viện chuẩn."""
import argparse, json, os, sys, shutil
ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
H = os.path.expanduser('~/.vox-total')
CFG, SEC = os.path.join(H, 'config.json'), os.path.join(H, 'secrets.env')
KEYS = {'work_dir','subtitle_locale','channel','host','language','voice_style','logo','logo_corner','logo_opacity','storage','storage_dir',
        'voice_provider','voice_id','voice_speed','image_provider','animation_provider','music_provider','style'}
DEFAULT = {'logo_corner':'top-right','logo_opacity':0.35,'storage':'local','voice_speed':1.0,'style':'lemo-hon-hop',
           'animation_provider':'khong'}

def load():
    try: return json.load(open(CFG, encoding='utf-8'))
    except FileNotFoundError: return {}
def save(c):
    os.makedirs(H, exist_ok=True); json.dump(c, open(CFG,'w',encoding='utf-8'), ensure_ascii=False, indent=2)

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
    c = load(); m = missing(c)
    keys = sorted(k.split('=')[0] for k in open(SEC).read().split() ) if os.path.exists(SEC) else []
    if a.brief:
        print('vox-total: ' + ('chưa setup, chạy /vox-total:setup' if m else f'kênh "{c["channel"]}" sẵn sàng')); return
    print(json.dumps({'config': c, 'thieu': m, 'khoa_da_luu': keys,
                      'ffmpeg': bool(shutil.which('ffmpeg'))}, ensure_ascii=False, indent=2))

def cmd_set(a):
    c = load()
    for kv in a.pairs:
        k, _, v = kv.partition('=')
        if k not in KEYS: sys.exit(f'khóa cấu hình lạ: {k}')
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

def cmd_style_path(a):
    c = load(); m = missing(c)
    if m: sys.exit('not set up, missing: ' + ', '.join(m))
    d = os.path.join(c['storage_dir'], c['channel'], 'style')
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
    refs = [os.path.expanduser(r) for r in s.get('style_refs', [])]
    gone = [r for r in refs if not os.path.exists(r)]
    if gone: print('CẢNH BÁO: style_refs trỏ tới file không có: ' + ', '.join(gone), file=sys.stderr)
    if blank and not [r for r in refs if os.path.exists(r)]:
        print('CẢNH BÁO: voice.md vẫn là mẫu trống và style_refs rỗng: kênh chưa có văn phong. Hỏi người dùng văn phong nằm ở đâu (ghi vào style_refs) hoặc điền voice.md trước khi viết.', file=sys.stderr)
    print(d)

def _gates():
    return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gates.json'), encoding='utf-8'))['gates']

def _vdir(so):
    c = load(); d = os.path.join(work_root(c), c.get('channel',''), so)
    if not os.path.isdir(d): sys.exit('no video folder')
    return d

def _auto(d):
    try: return json.load(open(os.path.join(d, 'VIDEO.json'), encoding='utf-8')).get('auto')
    except Exception: return None

def _gate(gid):
    return next(g for g in _gates() if g['id'] == gid or (g['id'].endswith('*') and gid.startswith(g['id'][:-1])))

def _known(gid):
    return any(g['id'] == gid or (g['id'].endswith('*') and gid.startswith(g['id'][:-1])) for g in _gates())

def _prereq(d, g, gid, st):
    """Chặn duyệt cổng khi thiếu file bắt buộc hoặc cổng trước chưa duyệt."""
    n = gid.split(':', 1)[1] if ':' in gid else ''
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
        if a.by == 'agent' and (g['type'] == 'user' or strict):
            sys.exit('this gate needs the user (type=%s, auto mode %s): ask them, then approve --by user' % (g['type'], 'off' if strict else 'on'))
        if a.by == 'agent' and not a.note: sys.exit('agent decisions need --note with the reason')
        _prereq(d, g, a.gate, st)
        st[a.gate] = {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': a.by, 'note': a.note or ''}
    elif a.action == 'reset':
        st.pop(a.gate, None)
    json.dump(st, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); print(a.action, a.gate)

def cmd_style_check(a):
    c = load(); m = missing(c)
    if m: sys.exit('not set up, missing: ' + ', '.join(m))
    f = os.path.join(c['storage_dir'], c['channel'], 'style', 'style.json')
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
    req = {'prompt': open(pf, encoding='utf-8').read(), 'out_dir': out, 'count': a.count, 'size': a.size}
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

def _dest(c, so):
    return os.path.join(os.path.expanduser(c['storage_dir']), c['channel'], so)

def _deliverables(c, d, so):
    name = '%s_%s' % (so, _slug(c['channel']))
    loc = c.get('subtitle_locale') or {'vi': 'vi_VN', 'en': 'en_US'}.get(c.get('language', ''), (c.get('language', 'xx') + '_XX'))
    items = []
    v = sorted(glob.glob(os.path.join(d, 'out', '*_1080p.mp4')))
    if not v: sys.exit('no final video: out/*_1080p.mp4 missing (run skill produce first)')
    items.append((v[-1], name + '.mp4'))
    srt = os.path.join(d, 'data', 'fixed.srt')
    if os.path.exists(srt): items.append((srt, '%s.%s.srt' % (name, loc)))
    for f in sorted(glob.glob(os.path.join(d, 'thumb', 'thumbnail_*.png'))): items.append((f, '%s_%s' % (name, os.path.basename(f))))
    for rel, nm in (('script/10_metadata.md', name + '_metadata.md'), ('script/tags.txt', name + '_tags.txt')):
        if os.path.exists(os.path.join(d, rel)): items.append((os.path.join(d, rel), nm))
    return items

def cmd_export(a):
    c = load(); d = _vdir(a.so); dest = _dest(c, a.so); os.makedirs(dest, exist_ok=True)
    rows = []
    for src, nm in _deliverables(c, d, a.so):
        out = os.path.join(dest, nm)
        if os.path.exists(out):
            same = _sha(src) == _sha(out)
            if not same: sys.exit('refusing to overwrite a different file: %s (ask the user)' % out)
            rows.append({'file': nm, 'status': 'already there, identical'}); continue
        shutil.copy2(src, out)
        rows.append({'file': nm, 'status': 'copied', 'match': _sha(src) == _sha(out)})
    ok = all(r.get('match', True) for r in rows)
    print(json.dumps({'dest': dest, 'files': rows, 'all_match': ok}, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)

REBUILDABLE = ('out/chunks', 'out/audio', 'out/shots', 'out/lemo', 'out/broll')

def cmd_archive(a):
    c = load(); d = _vdir(a.so); dest = _dest(c, a.so)
    for g in ('export_verified', 'publish_ok'):
        gf = os.path.join(d, 'gates.json'); st = json.load(open(gf, encoding='utf-8')) if os.path.exists(gf) else {}
        if g not in st and a.yes: sys.exit('gate %s not approved: finish export and ask the user first' % g)
    final = sorted(glob.glob(os.path.join(dest, '*.mp4')))
    if not final: sys.exit('final video is not in the delivery folder yet: run `studio.py export` first')
    files = []
    for root, dirs, fs in os.walk(d):
        rel = os.path.relpath(root, d)
        if any(rel == r or rel.startswith(r + os.sep) for r in REBUILDABLE): dirs[:] = []; continue
        for f in fs:
            if f.endswith(('.wav', '_master.mp4', '_720p.mp4', '.pyc', '.DS_Store')) or '_1080p' in f: continue
            files.append(os.path.join(root, f))
    size = sum(os.path.getsize(f) for f in files); total = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs)
    info = {'work_dir': d, 'files_packed': len(files), 'pack_mb': round(size / 1e6), 'work_mb': round(total / 1e6),
            'pack_to': os.path.join(dest, 'source', '%s_source.tar.gz' % a.so)}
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
    c = load(); tar = os.path.join(_dest(c, a.so), 'source', '%s_source.tar.gz' % a.so)
    if not os.path.exists(tar): sys.exit('no source package: ' + tar)
    root = os.path.join(work_root(c), c['channel'])
    if os.path.exists(os.path.join(root, a.so)): sys.exit('working folder already exists')
    os.makedirs(root, exist_ok=True)
    with tarfile.open(tar) as tf: tf.extractall(root, filter='data') if sys.version_info >= (3, 12) else tf.extractall(root)
    print('restored to', os.path.join(root, a.so), '(re-render chunks and audio to rebuild)')

STATUSES = ['idea', 'script', 'produced', 'ready', 'published']

def cmd_library(a):
    c = load(); f = os.path.join(os.path.expanduser(c['storage_dir']), c['channel'], 'library.json')
    lib = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    if a.action == 'set':
        e = lib.setdefault(a.so, {})
        if a.status:
            if a.status not in STATUSES: sys.exit('status must be one of %s' % STATUSES)
            if a.status == 'published' and a.by != 'user': sys.exit('"published" is set only when the user says it was posted: use --by user')
            e['status'] = a.status
        if a.title: e['title'] = a.title
        if a.url: e['url'] = a.url
        e['updated'] = datetime.datetime.now().isoformat(timespec='seconds')
        os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(lib, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(json.dumps(lib if not a.so or a.action == 'list' else {a.so: lib.get(a.so)}, ensure_ascii=False, indent=2))

def cmd_profile(a): print(json.dumps(load(), ensure_ascii=False, indent=2))

def cmd_new_video(a):
    c = load(); m = missing(c)
    if m: sys.exit('chưa setup, thiếu: ' + ', '.join(m))
    import datetime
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
    for sub in ('script','data','assets','out','thumb'): os.makedirs(os.path.join(d, sub), exist_ok=True)
    eng = os.path.join(ROOT, 'template')
    for sub in ('render', 'srt', 'scripts', 'audio', 'rig'):
        if os.path.isdir(os.path.join(eng, sub)): shutil.copytree(os.path.join(eng, sub), os.path.join(d, sub), dirs_exist_ok=True)
    shutil.copy(os.path.join(eng, 'requirements.txt'), d)
    if not a.auto: sys.exit('ask the user: turn AUTO mode on for this video? (on = agent decides agent-type gates itself; off = asks at every gate). Then rerun with --auto on|off')
    json.dump({'so':a.so,'short':a.short,'kenh':c['channel'],'auto':a.auto == 'on'}, open(os.path.join(d,'VIDEO.json'),'w'), indent=2)
    json.dump({'auto_mode_choice': {'at': datetime.datetime.now().isoformat(timespec='seconds'), 'by': 'user', 'note': 'auto ' + a.auto}},
              open(os.path.join(d, 'gates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(d)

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
    steps = [('script', has('script/08_final.txt'), 'script_locked'),
             ('produce', bool(glob.glob(os.path.join(d, 'out', '*_1080p.mp4'))), 'final_rendered'),
             ('thumbnail', has('thumb/ngang_co_chu.png'), 'thumb_approved'),
             ('seo', has('script/10_metadata.md'), 'chapters_filled')]
    done = [n for n, ok, g in steps if ok and g in st]
    wait = [{'buoc': n, 'cho_chot': g} for n, ok, g in steps if ok and g not in st]
    nxt = next((n for n, ok, g in steps if not (ok and g in st)), 'publish')
    strict = _auto(d) is not True
    todo = []
    for g in _gates():
        if g['skill'] != nxt: continue
        if '*' not in g['id']:
            if g['id'] not in st: todo.append((g['id'], g))
            continue
        todo += [(i, g) for i in _repeat_ids(d, g, st)]
    pend = [i for i, g in todo if g['type'] == 'user' or strict]
    auto = [i for i, g in todo if g['type'] == 'agent' and not strict]
    print(json.dumps({'thu_muc': d, 'buoc_tiep': nxt, 'auto_mode': _auto(d), 'cho_nguoi_dung_xac_nhan': pend, 'agent_tu_quyet': auto, 'xong': done, 'co_file_nhung_chua_chot': wait}, ensure_ascii=False))

def main():
    p = argparse.ArgumentParser(); sp = p.add_subparsers(dest='cmd', required=True)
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
    s = sp.add_parser('library'); s.add_argument('action', choices=['list', 'set']); s.add_argument('so', nargs='?'); s.add_argument('--status'); s.add_argument('--title'); s.add_argument('--url'); s.add_argument('--by', choices=['user', 'agent'], default='agent'); s.set_defaults(f=cmd_library)
    sp.add_parser('install-env').set_defaults(f=cmd_install_env)
    sp.add_parser('style-path').set_defaults(f=cmd_style_path)
    s = sp.add_parser('gate'); s.add_argument('action', choices=['list','approve','check','reset']); s.add_argument('so'); s.add_argument('gate', nargs='?'); s.add_argument('--note'); s.add_argument('--by', choices=['user','agent']); s.set_defaults(f=cmd_gate)
    s = sp.add_parser('style-check'); s.add_argument('value', nargs='?', choices=['on','off']); s.set_defaults(f=cmd_style_check)
    s = sp.add_parser('new-video'); s.add_argument('--auto', choices=['on','off']); s.add_argument('--redo', action='store_true'); s.add_argument('so'); s.add_argument('--short', action='store_true'); s.set_defaults(f=cmd_new_video)
    s = sp.add_parser('progress'); s.add_argument('so'); s.set_defaults(f=cmd_progress)
    a = p.parse_args(); a.f(a)
main()

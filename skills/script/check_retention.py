#!/usr/bin/env python3
"""Kiểm nhịp giữ chân của kịch bản theo khối `retention` trong style.json của kênh.

  check_retention.py <bản nháp...> --style style.json --outline 04_outline.md [--srt fixed.srt] [--planned-min 13]
  check_retention.py --outline 04_outline.md --style style.json      chỉ kiểm dàn ý có đủ mục
  check_retention.py --plan 13 --style style.json                    in khung bảng nhịp cho video 13 phút

Nhiều file nháp (p0.txt p1.txt ...) được nối theo thứ tự. --planned-min dùng khi đang viết dở: mục chưa tới hạn thì chưa tính lỗi.
Không có SRT thì mọi mốc là ƯỚC TÍNH theo tốc độ đọc, in kèm dấu ~.
Thoát 1 khi có ERROR. REVIEW cần người quyết. Retention tắt: thoát 0, không kiểm gì.
"""
import argparse, json, pathlib, re, sys

TPL = pathlib.Path(__file__).resolve().parents[2] / 'profile-template'
LABELS = {'question': 'CÂU HỎI CHÍNH', 'answer': 'ĐÁP ÁN', 'partial': 'TRẢ LỜI MỘT PHẦN', 'hold': 'CHỪA LẠI',
          'subscribe': 'MỜI ĐĂNG KÝ', 'metaphor': 'VÍ VON', 'plain': 'NÓI THẲNG', 'character': 'NHÂN VẬT'}
SHORT_SEC = 180          # dưới 3 phút (Short): nhịp theo phút không áp dụng
NORMAL_MIN = (12, 14)    # trong khoảng này mốc giữ nguyên; ngoài ra co giãn

read = lambda p: pathlib.Path(p).read_text(encoding='utf-8-sig').replace('\r', '')
mmss = lambda s: '%d:%02d' % (int(s) // 60, int(s) % 60)

# ---------- cấu hình
def config(style):
    """Giá trị của kênh > mẫu theo ngôn ngữ > mặc định trong profile-template. Trả (style, khối retention đủ khóa)."""
    st = json.loads(read(style)) if not isinstance(style, dict) else style
    base = json.loads(read(TPL / 'style.json'))['retention']
    langs = json.loads(read(TPL / 'retention-lang.json'))
    r = dict(base); r.update(langs.get(str(st.get('language', 'vi'))[:2], langs['en'])); r.update(st.get('retention') or {})
    return st, r

def enabled(style):
    st = json.loads(read(style)) if not isinstance(style, dict) else style
    return bool((st.get('retention') or {}).get('enabled'))

def scaled(r, dur):
    """Mốc theo phút co giãn theo độ dài thật khi video ngắn hơn 12 hoặc dài hơn 14 phút. Hook và nhịp con số không co giãn."""
    k, m = 1.0, dur / 60
    if r.get('scale_with_length', True):
        if m < NORMAL_MIN[0]: k = m / NORMAL_MIN[0]
        elif m > NORMAL_MIN[1]: k = m / NORMAL_MIN[1]
    return k, r['first_answer_by_sec'] * k, [x * k for x in r['subscribe_window_sec']]

# ---------- chữ và thời gian
norm = lambda s: re.sub(r'[\W_]', '', s.lower())

def split_sentences(paras):
    out = []
    for i, p in enumerate(paras, 1):
        for s in re.findall(r'.+?(?:[。？！?!]+[」』"”）)]*|\.(?=\s|$)|…(?=\s|$)|$)', p.replace('\n', ' ')):
            if norm(s): out.append({'para': i, 'text': s.strip()})
    return out

def cues(srt):
    out = []
    for b in re.split(r'\n\s*\n', read(srt).strip()):
        m = re.search(r'(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)', b)
        if not m: continue
        g = [int(x) for x in m.groups()]
        out.append((g[0]*3600+g[1]*60+g[2]+g[3]/1000, g[4]*3600+g[5]*60+g[6]+g[7]/1000, b[m.end():].strip().replace('\n', ' ')))
    return out

def timeline(text, r, srt=None):
    """Tách đoạn, câu và gán giây đầu/cuối cho từng câu. Trả (câu, thời lượng, có phải ước tính, ghi chú)."""
    blocks = [b for b in re.split(r'\n\s*\n', text.strip()) if b.strip()]
    paras = [l.strip() for b in blocks for l in b.split('\n') if l.strip()]
    S = split_sentences(paras); note = []
    size = (lambda s: len(norm(s))) if r['units'] == 'chars' else (lambda s: len(s.split()))
    if srt:
        C = cues(srt); flat, at = '', []
        for a, b, t in C:
            t = norm(t)
            for i in range(len(t)): at.append(a + (b - a) * i / len(t))
            flat += t
        pos, hit, n = 0, 0, 0
        for s in S:                       # neo từng câu vào phụ đề; câu không khớp thì nội suy
            w = norm(s['text']); s['_p'] = n; n += len(w)
            j = flat.find(w[:14], pos, pos + len(w) + 600)
            if j >= 0: s['t'] = at[j]; pos = j + 1; hit += 1
        if S and hit >= len(S) * .6:
            dur = C[-1][1]; known = [(s['_p'], s['t']) for s in S if 't' in s]
            known = [(0, 0.0)] * (known[0][0] > 0) + known + [(n, dur)]
            for s in S:
                if 't' not in s:
                    a = max(k for k in known if k[0] <= s['_p']); b = min(k for k in known if k[0] > s['_p'])
                    s['t'] = a[1] + (b[1] - a[1]) * (s['_p'] - a[0]) / max(1, b[0] - a[0])
            for s, q in zip(S, S[1:] + [{'t': dur}]): s['end'] = q['t']
            return S, dur, False, ['tốc độ đọc thật của giọng này: %.0f đơn vị/phút (đặt vào retention.units_per_min để ước tính sát hơn)' % (sum(size(s['text']) for s in S) / dur * 60)]
        note.append('SRT không khớp kịch bản (%d/%d câu tìm thấy): bỏ SRT, dùng ước tính' % (hit, len(S)))
        for s in S: s.pop('t', None)
    t = 0.0
    for s in S: s['t'] = t; t += size(s['text']) / r['units_per_min'] * 60; s['end'] = t
    return S, t, True, note

# ---------- dàn ý
def labels(outline):
    """Dòng '[NHÃN] mô tả @m:ss :: từ khóa' -> {loại: [{desc, at, alts}]}. Phương án cách nhau '|', '+' là phải có đủ trong cùng một câu."""
    out = {k: [] for k in LABELS}
    for line in outline.split('\n'):
        m = re.match(r'^[\s>*\-|`]*\*{0,2}\[([^\]]+)\]\*{0,2}(.*)$', line)
        key = next((k for k, v in LABELS.items() if m and m.group(1).strip().upper() == v), None)
        if not key:
            m2 = re.match(r'^[\s>*\-]*`?answer_markers`?\s*:\s*(.+)$', line)
            if m2: out['answer'].append({'desc': 'answer_markers', 'at': None, 'alts': alts(m2.group(1))})
            continue
        desc, _, kw = m.group(2).strip().strip('|').partition('::')
        at = re.search(r'@\s*(\d+):(\d\d)', desc)
        desc = re.sub(r'@\s*\d+:\d\d', '', desc).strip(' :*')
        if re.search(r'<[^>]+>', desc + kw) or not (desc or kw.strip()): continue      # còn chỗ trống của mẫu: coi như chưa điền
        out[key].append({'desc': desc, 'at': int(at.group(1))*60 + int(at.group(2)) if at else None, 'alts': alts(kw)})
    return out

def alts(kw): return [[norm(w) for w in a.split('+') if norm(w)] for a in kw.split('|') if norm(a)]

def find(S, items, after=0):
    """Câu đầu tiên (từ giây `after`) chứa đủ từ khóa của một phương án."""
    A = [a for it in items for a in it['alts']]
    return next((s for s in S if s['t'] >= after and any(all(w in norm(s['text']) for w in a) for a in A)), None) if A else None

def table_rows(outline, head):
    """Các hàng dữ liệu của bảng đầu tiên nằm dưới tiêu đề có chữ `head`."""
    m = re.search(r'(?im)^#{1,6}[^\n]*%s[^\n]*\n(.*?)(?=^#{1,6}\s|\Z)' % head, outline, re.S)
    if not m: return None
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in m.group(1).split('\n') if l.strip().startswith('|')]
    return [x for x in rows[1:] if not all(re.fullmatch(r':?-{2,}:?', c) for c in x)]

def subscribe_mode(st): return (st.get('cta') or {}).get('soft_subscribe_after_opening', 'off')

def check_outline(text, st, r):
    err, rev = [], []; L = labels(text)
    need = ['question', 'answer', 'partial', 'hold', 'character', 'metaphor']
    if subscribe_mode(st) != 'off': need.append('subscribe')
    for k in need:
        if not L[k]: err.append('dàn ý thiếu dòng [%s] (hoặc còn chỗ trống <...> chưa điền)' % LABELS[k])
    for k in ('question', 'answer', 'partial'):
        if L[k] and not any(i['alts'] for i in L[k]): err.append('[%s] chưa có từ khóa sau "::" nên máy không tìm được trong bản nháp' % LABELS[k])
    none = L['metaphor'] and re.match(r'(?i)không', L['metaphor'][0]['desc'])
    if L['metaphor'] and not none:
        if len(L['metaphor']) > r['max_metaphors']: err.append('dàn ý có %d hình ảnh ví von, tối đa %d' % (len(L['metaphor']), r['max_metaphors']))
        if not any(i['alts'] for i in L['metaphor']): err.append('[VÍ VON] chưa có từ khóa sau "::" (các từ của hình ảnh đó)')
        if not L['plain']: err.append('dàn ý thiếu dòng [NÓI THẲNG]: câu nói thẳng số tiền/con số đi kèm ví von')
    beats = table_rows(text, 'bảng nhịp')
    if not beats or len([b for b in beats if re.search(r'\d+:\d\d', ' '.join(b))]) < 4: err.append('dàn ý thiếu "Bảng nhịp" có ít nhất 4 hàng mang mốc phút (m:ss)')
    elif any(re.search(r'<[^>]+>', c) for b in beats for c in b): err.append('Bảng nhịp còn chỗ trống <...> chưa điền')
    rows = table_rows(text, 'từng đoạn')
    if not rows or len(rows) < 3: err.append('dàn ý thiếu bảng "Từng đoạn" (mỗi đoạn một dòng: cảnh, con số, câu hỏi dẫn sang đoạn sau)')
    else:
        for x in rows:
            if len(x) < 4 or any(not c or re.search(r'<[^>]+>', c) for c in x[:4]): err.append('bảng Từng đoạn, dòng "%s": phải đủ đoạn, cảnh, con số, câu hỏi dẫn (không có thì ghi "không" kèm lý do)' % ' | '.join(x)[:60])
    # mốc dự kiến @m:ss so với ngưỡng
    times = [int(a)*60+int(b) for row in (beats or []) for a, b in re.findall(r'(\d+):(\d\d)', ' '.join(row))]
    if times and max(times) >= SHORT_SEC:
        dur = max(times); k, first, win = scaled(r, dur); at = lambda key: next((i['at'] for i in L[key] if i['at'] is not None), None)
        for key in ('answer', 'partial') + (('subscribe',) if 'subscribe' in need else ()):
            if L[key] and at(key) is None: rev.append('[%s] chưa ghi mốc dự kiến @m:ss nên chưa đối chiếu được với ngưỡng' % LABELS[key])
        if at('answer') and at('answer') > dur * r['main_answer_by_pct'] / 100: err.append('đáp án chính dự kiến ở %s, sau %d%% của %s' % (mmss(at('answer')), r['main_answer_by_pct'], mmss(dur)))
        if at('partial') and at('partial') > first: err.append('trả lời một phần dự kiến ở %s, phải trước %s' % (mmss(at('partial')), mmss(first)))
        if 'subscribe' in need and at('subscribe') and not win[0] <= at('subscribe') <= win[1]: err.append('mời đăng ký dự kiến ở %s, phải trong %s–%s' % (mmss(at('subscribe')), mmss(win[0]), mmss(win[1])))
    return err, rev

# ---------- bản nháp
def check_draft(text, st, r, outline='', srt=None, planned=None):
    """Trả dict: err, rev, info, sentences, dur, est."""
    S, real, est, notes = timeline(text, r, srt)
    dur = max(real, (planned or 0) * 60); part = planned is not None and real < dur * .97
    err, rev, info = [], [], list(notes); L = labels(outline); q = '~' if est else ''
    rx = {k: [re.compile(p, re.I) for p in r.get(k + '_patterns', [])] for k in ('metaphor', 'question', 'riddle_answer', 'number', 'money', 'turn', 'subscribe')}
    has = lambda k, s: any(p.search(s['text']) for p in rx[k])
    at = lambda s: 'đoạn %d, %s%s' % (s['para'], q, mmss(s['t']))
    cut = lambda s: '"%s"' % (s['text'][:60] + ('…' if len(s['text']) > 60 else ''))
    res = {'err': err, 'rev': rev, 'info': info, 'sentences': S, 'dur': dur, 'real': real, 'est': est}
    if not S: err.append('bản nháp rỗng'); return res
    if dur < SHORT_SEC: info.append('video dưới 3 phút: nhịp theo phút không áp dụng, bỏ qua'); return res
    k, first, win = scaled(r, dur)
    due = lambda sec: not part or real >= sec      # đang viết dở: chưa viết tới mốc thì chưa kết luận
    if abs(k - 1) > .01: info.append('video %s ngoài khoảng 12–14 phút: mốc trả lời một phần và cửa sổ mời đăng ký co giãn ×%.2f' % (mmss(dur), k))

    # 1. câu hỏi chính và mở đầu
    hook = r['hook_seconds']; main_q = find(S, L['question']); firstq = next((s for s in S if has('question', s)), None)
    if not L['question']: rev.append('dàn ý chưa có [CÂU HỎI CHÍNH]: tạm lấy câu hỏi đầu tiên trong bài, có thể không phải câu hỏi của tiêu đề'); main_q = firstq
    elif not main_q and due(hook * 2): rev.append('không tìm thấy [CÂU HỎI CHÍNH] trong bản nháp theo từ khóa đã ghi: tạm lấy câu hỏi đầu tiên'); main_q = firstq
    if main_q:
        info.append('câu hỏi chính: %s %s' % (at(main_q), cut(main_q)))
        m = 'câu hỏi chính tới %s mới xuất hiện (%s)' % (q + mmss(main_q['t']), cut(main_q))
        if main_q['t'] > hook * 2: err.append('mở đầu quá dài: %s, quá %d giây' % (m, hook * 2))
        elif main_q['t'] > hook: rev.append('mở đầu dài: %s, mục tiêu %d giây' % (m, hook))
    elif due(hook * 2): err.append('không có câu hỏi nào trong bài: mở đầu chưa nêu câu hỏi chính')
    if not any(has('number', s) for s in S if s['t'] < hook): rev.append('%d giây đầu không có con số nào (cần một con số bất ngờ)' % hook)

    # 2. câu đố lạc đề ở mở đầu: có lời giải riêng, khác câu hỏi chính và khác đáp án chính
    ans = find(S, L['answer'])
    early = [s for s in S if s['t'] < max(hook * 4, 120)]
    rid = next((s for s in early if has('riddle_answer', s)), None)
    rq = next((s for s in S if rid and s['t'] < rid['t'] and has('question', s) and s is not main_q), None)
    if rid and rq and rid is not ans:
        m = 'mở đầu lệch chủ đề: câu đố (%s %s) khác câu hỏi chính, tới %s mới giải xong %s' % (at(rq), cut(rq), q + mmss(rid['end']), cut(rid))
        if rid['end'] > r['max_intro_offtopic_sec']: err.append(m + '; tối đa %d giây' % r['max_intro_offtopic_sec'])

    # 3. đáp án chính, trả lời một phần, chừa lại
    lim = dur * r['main_answer_by_pct'] / 100
    if not L['answer']: err.append('chưa khai báo đáp án chính: thêm dòng [ĐÁP ÁN] ... :: từ khóa vào dàn ý')
    elif not ans:
        if due(lim): err.append('không thấy đáp án chính trong %s: sửa bài, hoặc sửa từ khóa của [ĐÁP ÁN] cho khớp câu đã viết' % ('phần đã viết (đã quá hạn %s)' % mmss(lim) if part else 'bài'))
    else:
        pct = ans['t'] / dur * 100; m = 'đáp án chính: %s, %.0f%% thời lượng %s' % (at(ans), pct, cut(ans)); info.append(m)
        if ans['t'] > lim: err.append('đáp án chính quá muộn: %s (%.0f%%), phải trước %s (%d%%) %s' % (at(ans), pct, mmss(lim), r['main_answer_by_pct'], cut(ans)))
        if main_q and ans['t'] < main_q['t']: rev.append('từ khóa [ĐÁP ÁN] khớp ngay trước câu hỏi chính (%s): có thể từ khóa quá chung, xem lại' % at(ans))
    par = find(S, L['partial'])
    if not L['partial']: rev.append('dàn ý chưa có nhãn [TRẢ LỜI MỘT PHẦN]: không kiểm được mốc trước %s' % mmss(first))
    elif not par:
        if due(first): rev.append('không thấy [TRẢ LỜI MỘT PHẦN] trong bài theo từ khóa đã ghi')
    else:
        info.append('trả lời một phần: %s %s' % (at(par), cut(par)))
        if par['t'] > first: err.append('trả lời một phần quá muộn: %s, phải trước %s' % (at(par), mmss(first)))
    if not L['hold']: rev.append('dàn ý chưa có nhãn [CHỪA LẠI]: chưa rõ điều gì được để dành cho phần sau')

    # 4. nhịp con số hoặc ngã rẽ mới trong thân bài (từ hết mở đầu tới 85%)
    seen, last, gap = set(), hook, r['new_number_every_sec'][1]; stop = min(real, dur * .85); lastp = None
    for s in S:
        nums = {norm(m.group(0)) for p in rx['number'] for m in p.finditer(s['text'])}; new = nums - seen; seen |= nums
        if s['t'] < hook or s['t'] > stop: continue
        if new or has('turn', s):
            if s['t'] - last > gap: rev.append('%d giây không có con số hay ngã rẽ mới: %s%s → %s%s (tới đoạn %d), mục tiêu %d–%d giây' % (s['t'] - last, q, mmss(last), q, mmss(s['t']), s['para'], *r['new_number_every_sec']))
            last = s['t']
    if stop - last > gap: rev.append('%d giây không có con số hay ngã rẽ mới: %s%s → %s%s' % (stop - last, q, mmss(last), q, mmss(stop)))

    # 5. ví von
    decl = [i for i in L['metaphor'] if i['alts'] and not re.match(r'(?i)không', i['desc'])]
    inany = lambda i, s: any(all(w in norm(s['text']) for w in a) for a in i['alts'])
    images = []
    for i in decl:
        u = [s for s in S if inany(i, s)]
        if u: images.append((i['desc'] or 'đã khai báo', u))
    for n, s in enumerate(S):
        for p in rx['metaphor']:
            m = p.search(s['text'])
            if not m: continue
            if any(inany(i, s) for i in decl): break
            noun = [w for w in re.split(r'の|\s', next((g for g in m.groups() if g), '')) if len(w) >= 2][:1]
            same = any(im[0].lower() in s['text'].lower() for im in images)      # cùng danh từ ẩn dụ đã tính
            if same: break
            images.append((noun[0] if noun else cut(s), [x for x in S if noun and noun[0].lower() in x['text'].lower()] or [s])); break
    mx = r['max_metaphors']
    for name, u in images:
        info.append('ví von: %s, %d câu, đầu tiên ở %s' % (name, len(u), at(u[0])))
    if len(images) > mx: err.append('%d hình ảnh ví von, tối đa %d: %s' % (len(images), mx, '; '.join('%s (%s)' % (n, at(u[0])) for n, u in images)))
    for name, u in images:
        i0 = S.index(u[0]); near = S[max(0, i0 - 1):i0 + 3]
        if not any(has('money', s) for s in near): rev.append('ví von %s: quanh chỗ đầu tiên (%s) không có số tiền nói thẳng, người nghe phải tự quy đổi' % (name, at(u[0])))
        if len(u) >= 3:
            bare = [s for s in u if not has('money', s)]
            rev.append('ví von xuyên suốt %s: %d câu dùng, %d câu không kèm số tiền nói thẳng (vd %s); người chấm xác nhận nghe vẫn hiểu' % (name, len(u), len(bare), at(bare[0]) if bare else 'không có'))

    # 6. mời đăng ký
    mode = subscribe_mode(st); subs = [s for s in S if has('subscribe', s)]; w = '%s–%s' % (mmss(win[0]), mmss(win[1]))
    for s in subs: info.append('mời đăng ký: %s, %.0f%% %s' % (at(s), s['t'] / dur * 100, cut(s)))
    ok = [s for s in subs if win[0] <= s['t'] <= win[1]]
    if mode == 'off':
        if subs and not ok: rev.append('kênh để cta.soft_subscribe_after_opening = off nhưng bài vẫn mời đăng ký ở %s, ngoài cửa sổ %s' % (at(subs[0]), w))
    elif not subs:
        if due(win[1]): (err if mode == 'required' else rev).append('không có lời mời đăng ký (cửa sổ %s)' % w)
    elif not ok:
        late = mode == 'required' and subs[0]['t'] > dur * .8
        err.append('lời mời đăng ký ở %s, ngoài cửa sổ %s%s' % (at(subs[0]), w, ' và nằm trong 20% cuối' if late else ''))
    else:
        extra = [s for s in subs if s not in ok]
        if len(ok) > 2: rev.append('lời mời đăng ký dài %d câu, chỉ nên một hai câu' % len(ok))
        if extra: rev.append('còn lời mời đăng ký khác ngoài cửa sổ: %s' % ', '.join(at(s) for s in extra))
    return res

def locate(sentences, sec):
    """Câu đang đọc ở giây `sec`."""
    return next((s for s in reversed(sentences) if s['t'] <= sec), sentences[0])

def plan(r, st, minutes):
    d = minutes * 60; k, first, win = scaled(r, d); t = lambda s: mmss(round(s / 5) * 5)
    h, body, late = r['hook_seconds'], first, 600 * d / 780
    out = ['## Bảng nhịp (video %s)' % mmss(d), '', '| Mốc | Vai trò | Nội dung của video này |', '|---|---|---|',
           '| 0:00–%s | Con số bất ngờ + câu hỏi chính | <...> |' % t(h),
           '| %s–%s | Nhân vật và tình huống cụ thể | <...> |' % (t(h), t(150 * k)),
           '| trước %s | Trả lời một phần, chừa lại ít nhất một điều | <...> |' % t(first)]
    if subscribe_mode(st) != 'off': out.append('| %s–%s | Mời đăng ký, một hai câu | <...> |' % (t(win[0]), t(win[1])))
    out += ['| %s–%s | Cứ %d–%d giây một con số hoặc ngã rẽ mới | <...> |' % (t(body), t(late), *r['new_number_every_sec']),
            '| trước %s | Đáp án đầy đủ của câu hỏi ở tiêu đề | <...> |' % t(d * r['main_answer_by_pct'] / 100),
            '| trước %s | Đoạn cảm xúc mạnh nhất | <...> |' % t(d * r['peak_emotion_before_pct'] / 100),
            '| %s–%s | Kết quả bất ngờ nhất, bài học, dẫn sang video sau | <...> |' % (t(late), t(d))]
    return '\n'.join(out)

def show(title, err, rev, info=()):
    print(title)
    for x in info: print('MỐC     ', x)
    for x in err: print('ERROR   ', x)
    for x in rev: print('REVIEW  ', x)
    print('Tổng: %d lỗi, %d mục cần xem' % (len(err), len(rev)))
    return 1 if err else 0

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('draft', nargs='*'); ap.add_argument('--style', required=True); ap.add_argument('--outline'); ap.add_argument('--srt')
    ap.add_argument('--planned-min', type=float); ap.add_argument('--plan', type=float)
    a = ap.parse_args(); st, r = config(a.style)
    if a.plan: print(plan(r, st, a.plan)); return 0
    if not r['enabled']: print('kiểm nhịp giữ chân đang TẮT cho kênh này (bật: studio.py retention-check on)'); return 0
    outline = read(a.outline) if a.outline else ''
    if not a.draft:
        if not a.outline: ap.error('cần bản nháp hoặc --outline')
        return show('Dàn ý: %s' % pathlib.Path(a.outline).name, *check_outline(outline, st, r))
    x = check_draft('\n\n'.join(read(d).strip() for d in a.draft), st, r, outline, a.srt, a.planned_min)
    how = 'ƯỚC TÍNH theo %s %s/phút, chưa có giọng thật' % (r['units_per_min'], 'ký tự' if r['units'] == 'chars' else 'tiếng') if x['est'] else 'mốc thật theo SRT'
    code = show('Nhịp giữ chân: %s, %s%s (%s)' % (', '.join(pathlib.Path(d).name for d in a.draft), '~' if x['est'] else '', mmss(x['real']), how), x['err'], x['rev'], x['info'])
    print('Máy không đo được: đoạn cảm xúc mạnh nhất (mục tiêu trước %d%%), con số có thật sự bất ngờ, mỗi đoạn có kéo sang đoạn sau. Người chấm độc lập trả lời (references/review.md).' % r['peak_emotion_before_pct'])
    if r.get('mobile_first'): print('Điện thoại trước: nhắc khâu dựng và thumbnail dùng chữ và số to.')
    return code

if __name__ == '__main__': sys.exit(main())

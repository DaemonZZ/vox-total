#!/usr/bin/env python3
"""Đếm khuôn câu hay lộ văn máy trong kịch bản: khuôn lặp quá dày, nhịp câu đều, khuôn lặp qua nhiều video của kênh.

  check_ai_signs.py <bản nháp...> --style style.json [--video 131] [--log khuon_cau.json]

Nhiều file (p0.txt p1.txt ...) được nối theo thứ tự. Nhật ký khuon_cau.json nằm cạnh style.json, do studio.py ghi khi chốt kịch bản.
Chỉ in REVIEW, không bao giờ in ERROR: mọi khuôn dùng một hai lần đều tự nhiên. Từng dòng: viết lại, hoặc ghi lý do giữ vào file đánh giá.
Đây không phải máy phát hiện AI và không cho điểm phần trăm. Luôn thoát 0 (2 khi gọi sai).
"""
import argparse, json, pathlib, re, statistics, sys

TPL = pathlib.Path(__file__).resolve().parents[2] / 'profile-template'
read = lambda p: pathlib.Path(p).read_text(encoding='utf-8-sig').replace('\r', '')

def config(style):
    """Cấu hình đang có hiệu lực: giá trị của kênh đè mặc định. Kênh tắt soát văn phong thì phần máy này cũng tắt."""
    st = json.loads(read(style)) if not isinstance(style, dict) else style
    c = dict(json.loads(read(TPL / 'style.json'))['ai_signs']); c.update(st.get('ai_signs') or {})
    langs = json.loads(read(TPL / 'ai-signs-lang.json'))
    L = langs.get(str(st.get('language', 'vi'))[:2], langs['en'])
    c['units'], c['units_per_min'] = L['units'], (st.get('retention') or {}).get('units_per_min') or L['units_per_min']
    c['signs'] = {k: dict(v) for k, v in dict(L['signs'], **c['extra']).items() if k not in c['off']}
    for k, v in c['max'].items():
        if k in c['signs']: c['signs'][k]['max'] = v
    c['on'] = st.get('style_check', True) is not False and bool(c['enabled'])
    return c

def sentences(text):
    out = []
    for p in text.split('\n'):
        out += [s.strip() for s in re.findall(r'.+?(?:[。？！?!]+[」』"”）)]*|\.(?=\s|$)|…(?=\s|$)|$)', p) if re.search(r'\w', s)]
    return out

def size(s, units): return len(re.sub(r'[\W_]', '', s)) if units == 'chars' else len(s.split())

def measure(text, c):
    """{'minutes', 'hits': {mã: [câu chứa khuôn]}, 'rhythm': độ lệch/trung bình độ dài câu, 'n': số câu}"""
    S = sentences(text); flat, at = '', []
    for s in S: at.append(len(flat)); flat += s + ' '
    where = lambda i: S[max(k for k, a in enumerate(at) if a <= i)]
    hits = {}
    for k, v in c['signs'].items():
        spans = []
        for m in sorted((m.span() for r in v['re'] for m in re.finditer(r, flat, re.I)), key=lambda x: x[0]):
            if not spans or m[0] >= spans[-1][1]: spans.append(m)     # hai mẫu trúng cùng một chỗ chỉ tính một lần
        if spans: hits[k] = [where(a) for a, b in spans]
    n = [size(s, c['units']) for s in S]
    return {'minutes': sum(n) / c['units_per_min'], 'hits': hits, 'n': len(S),
            'rhythm': statistics.pstdev(n) / statistics.mean(n) if len(n) > 1 else None}

def allowed(v, minutes):
    """Số lần cho phép theo độ dài bài. Bài ngắn vẫn được 1 lần, khuôn thông dụng (max từ 2) được 2 lần."""
    return max(min(2, v['max']), v['max'] * minutes / 10)

def check(text, c, log=None, video=None):
    """(số đo, danh sách cần xem lại)"""
    m = measure(text, c); rev = []
    old = sorted(((k, v) for k, v in (log or {}).items() if k != video), key=lambda x: x[1].get('at', ''))[-c['recent_videos']:]
    for k, v in c['signs'].items():
        h = m['hits'].get(k, [])
        if len(h) > allowed(v, m['minutes']):
            rev.append('khuôn dày: %s, %d lần trong ~%.0f phút\n' % (v['name'], len(h), max(1, m['minutes'])) + '\n'.join('          - ' + s for s in h))
        elif len(h) >= 2 and len(old) == c['recent_videos'] and all(o['hits'].get(k, 0) >= 2 for _, o in old):
            rev.append('khuôn thành thói quen của kênh: %s, %d lần ở đây và từ 2 lần trở lên ở mỗi video %s\n' % (v['name'], len(h), ', '.join(i for i, _ in old)) + '\n'.join('          - ' + s for s in h))
    if m['n'] >= c['rhythm_min_sentences'] and m['rhythm'] < c['rhythm_min']:
        rev.append('nhịp câu đều: độ dài câu chỉ lệch %.0f%% quanh mức trung bình (ngưỡng %.0f%%). Xen vài câu dài hơn và câu chốt gọn, vẫn giữ giới hạn câu của kênh' % (m['rhythm'] * 100, c['rhythm_min'] * 100))
    return m, rev

def record(text, c, log_file, video, at):
    """Ghi số lần dùng từng khuôn của một video đã chốt (ghi đè mục cũ của chính video đó)."""
    f = pathlib.Path(log_file); log = json.loads(read(f)) if f.exists() else {}
    m = measure(text, c)
    log[video] = {'at': at, 'minutes': round(m['minutes'], 1), 'rhythm': round(m['rhythm'] or 0, 2), 'hits': {k: len(h) for k, h in m['hits'].items()}}
    f.write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding='utf-8')

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('draft', nargs='+'); ap.add_argument('--style', required=True); ap.add_argument('--video'); ap.add_argument('--log')
    a = ap.parse_args(); c = config(a.style)
    if not c['on']:
        print('máy đếm khuôn câu đang TẮT cho kênh này (style_check hoặc ai_signs.enabled). Người chấm vẫn soát theo references/ai-signs.md'); return 0
    lf = pathlib.Path(a.log) if a.log else pathlib.Path(a.style).resolve().parent / 'khuon_cau.json'
    log = json.loads(read(lf)) if lf.exists() else {}
    P = pathlib.Path(a.draft[0]).resolve().parts
    video = a.video or (P[-3] if len(P) >= 3 and P[-2] == 'script' else None)
    m, rev = check('\n\n'.join(read(f) for f in a.draft), c, log, video)
    print('%d câu, ~%.1f phút đọc, %d video trong nhật ký khuôn câu' % (m['n'], m['minutes'], len([k for k in log if k != video])))
    for x in rev: print('REVIEW  ' + x)
    print('Tổng: %d chỗ xem lại' % len(rev)); return 0

if __name__ == '__main__': sys.exit(main())

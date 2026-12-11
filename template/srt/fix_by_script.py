"""Sửa chữ SRT theo kịch bản gốc (data/script.txt), GIỮ NGUYÊN timestamp và số cue.
Ghép từng từ SRT với từ kịch bản (difflib trên dạng chuẩn hóa), rồi thay chữ mỗi cue bằng đoạn kịch bản tương ứng.
Ra: data/fixed.srt + data/fix_report.txt"""
import re, difflib, unicodedata
def norm(w): return re.sub(r'[^\w]', '', unicodedata.normalize('NFC', w).lower())
blocks = open('data/orig.srt', encoding='utf-8').read().strip().split('\n\n')
cues = []
for b in blocks:
    L = b.split('\n'); cues.append([L[0], L[1], ' '.join(L[2:]).split()])
sw, owner = [], []
for i, c in enumerate(cues):
    for w in c[2]: sw.append(w); owner.append(i)
script = open('data/script.txt', encoding='utf-8').read().split()
sm = difflib.SequenceMatcher(None, [norm(w) for w in sw], [norm(w) for w in script], autojunk=False)
assign = [[] for _ in cues]; rep = []
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(a2 - a1): assign[owner[a1 + k]].append(script[b1 + k])
    else:
        tgt = owner[a1] if a1 < len(owner) else owner[-1]
        if op != 'insert' and a2 > a1:  # chia từ kịch bản theo cue của các từ SRT bị thay
            n = a2 - a1; m = b2 - b1
            for k in range(m): assign[owner[a1 + min(n - 1, k * n // max(m, 1))]].append(script[b1 + k])
        else:
            assign[owner[a1 - 1] if a1 > 0 else 0].extend(script[b1:b2])
        rep.append(f"cue {cues[tgt][0]}: «{' '.join(sw[a1:a2])}» → «{' '.join(script[b1:b2])}»")
def lines(ws):
    t = ' '.join(ws)
    if len(t) <= 42: return t
    best = min(range(1, len(ws)), key=lambda k: abs(len(' '.join(ws[:k])) - len(' '.join(ws[k:]))) - (8 if re.search(r'[,.;:?!]$', ws[k-1]) else 0))
    return ' '.join(ws[:best]) + '\n' + ' '.join(ws[best:])
with open('data/fixed.srt', 'w', encoding='utf-8') as f:
    for c, ws in zip(cues, assign): f.write(f"{c[0]}\n{c[1]}\n{lines(ws)}\n\n")
open('data/fix_report.txt', 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
print(len(cues), 'cue,', len(rep), 'chỗ khác')

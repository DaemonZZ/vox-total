"""Gán mốc thời gian cho từng từ của data/fixed.srt (chữ đã đúng kịch bản) bằng token ASR (data/asr.json).
Từ khớp ASR → lấy thời gian ASR; từ không khớp → nội suy giữa 2 từ khớp gần nhất (hoặc biên cue).
Ra: data/words.json ({words:[{w,t,cue}], stats}) cho `render/tools.py words`."""
import json, re, difflib, unicodedata
def norm(w): return re.sub(r'[^\w]', '', unicodedata.normalize('NFC', w).lower())
asr = json.load(open('data/asr.json'))
blocks = [b for b in open('data/fixed.srt', encoding='utf-8').read().strip().split('\n\n')]
words, hit, tot, bad = [], 0, 0, []
for c, b in zip(asr, blocks):
    L = b.split('\n'); assert int(L[0]) == c['i']
    sw = ' '.join(L[2:]).split()
    aw = [(norm(t), x) for t, x in c['tok']]
    tm = [None] * len(sw)
    sm = difflib.SequenceMatcher(None, [norm(w) for w in sw], [a for a, _ in aw], autojunk=False)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'equal':
            for k in range(a2 - a1): tm[a1 + k] = aw[b1 + k][1]
        elif op == 'replace' and a2 - a1 == b2 - b1:   # cùng số từ, khác chữ (vd cao/cau)
            for k in range(a2 - a1): tm[a1 + k] = aw[b1 + k][1]
    n = sum(t is not None for t in tm); hit += n; tot += len(sw)
    if len(sw) and n / len(sw) < .6: bad.append((c['i'], n, len(sw)))
    # nội suy
    idx = [-1] + [k for k, t in enumerate(tm) if t is not None] + [len(sw)]
    tv = lambda k: c['s'] if k < 0 else (c['e'] - 0.15 if k >= len(sw) else tm[k])
    for i in range(len(idx) - 1):
        a, b2 = idx[i], idx[i + 1]
        for k in range(a + 1, b2):
            tm[k] = tv(a) + (tv(b2) - tv(a)) * (k - a) / (b2 - a)
    for k in range(1, len(tm)): tm[k] = max(tm[k], tm[k - 1])  # không lùi
    words += [dict(w=w, t=round(t, 3), cue=c['i']) for w, t in zip(sw, tm)]
json.dump(dict(words=words, stats=dict(khop=hit, tong=tot, cue_kem=bad)), open('data/words.json', 'w'), ensure_ascii=False)
print(f'{tot} từ, khớp ASR {hit} ({hit/tot:.1%}), cue khớp kém (<60%): {bad}')

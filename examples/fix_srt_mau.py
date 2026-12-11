"""Fix text errors in SRT and re-segment cues at sentence boundaries using ASR word times."""
import json, re, difflib

d = json.load(open('asr.json'))

FIX = [  # (cue index, old, new)
    (5, 'Milê', 'Miu Lê'),
    (19, 'Ten Kenh sai', 'Tên Kênh đúng'),
    (75, 'Miêu Lê', 'Miu Lê'),
    (122, 'Miêu Lê', 'Miu Lê'),
    (239, 'Long Nhật Khai', 'Long Nhật khai'),
    (263, 'Milay', 'Miu Lê'),
]
changes = []
for i, a, b in FIX:
    c = d[i - 1]
    assert a in c['text'], (i, a)
    c['text'] = c['text'].replace(a, b)
    changes.append((i, a, b))

def norm(w):
    return re.sub(r'[^\w]', '', w.lower())

# ---- word-level times for every SRT word
words = []  # dict(w, t)
for c in d:
    sw = c['text'].split()
    aw = [(norm(t), x) for t, x in c['tok']]
    sm = difflib.SequenceMatcher(None, [norm(w) for w in sw], [a for a, _ in aw])
    tm = [None] * len(sw)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            tm[blk.a + k] = aw[blk.b + k][1]
    # char offsets; anchors = cue start, matched words (monotonic, inside cue), cue end
    off=[];acc=0
    for w in sw: off.append(acc); acc+=len(w)+1
    anc=[(-1.0, c['s'])]
    for k,t in enumerate(tm):
        if t is not None and c['s']-.1<=t<=c['e'] and t>anc[-1][1]: anc.append((off[k],t))
    anc.append((acc,c['e']))
    for k in range(len(sw)):
        if tm[k] is not None and (off[k],tm[k]) in anc: continue
        for (x0,t0),(x1,t1) in zip(anc,anc[1:]):
            if x0<=off[k]<=x1: tm[k]=t0+(t1-t0)*(off[k]-x0)/max(1e-6,x1-x0); break
    for k, w in enumerate(sw):
        words.append(dict(w=w, t=round(max(c['s'], min(tm[k], c['e'])), 3), cue=c['i']))

# ---- regroup: build sentences-aware cues
ENDS = re.compile(r'[.?!]["”]?$')
orig = {c['i']: c for c in d}

segs = []  # list of lists of word idx
cur = []
for idx, w in enumerate(words):
    if cur and words[cur[-1]]['cue'] != w['cue']:
        segs.append(cur); cur = []
    cur.append(idx)
    if ENDS.search(w['w']) and idx + 1 < len(words) and words[idx + 1]['cue'] == w['cue']:
        segs.append(cur); cur = []
segs.append(cur)

# merge tiny fragments (<=2 words) into neighbour of same sentence
merged = []
for s in segs:
    txt_last = words[s[-1]]['w']
    if merged and len(s) <= 2 and not ENDS.search(words[merged[-1][-1]]['w']):
        merged[-1] += s  # tail of previous sentence
    else:
        merged.append(s)
segs2 = []
for k, s in enumerate(merged):
    if len(s) <= 2 and not ENDS.search(words[s[-1]]['w']) and k + 1 < len(merged):
        merged[k + 1] = s + merged[k + 1]
    else:
        segs2.append(s)

MAXL = 43
PROT = [p.split() for p in """Hồ Chí Minh|Đà Nẵng|Quảng Ngãi|Chi Dân|An Tây|Miu Lê|Long Nhật|Kiều Thanh|Hữu Tín|Trần Thị Hồng Thu|Nguyễn Đỗ Trúc Phương|Châu Việt Cường|Liam Payne|Amy Winehouse|Jimi Hendrix|Janis Joplin|Kurt Cobain|One Direction|Tiền Phong|Sài Gòn Giải Phóng|Mai Hương|Mèo Phê Pha|Cát Bà|nghệ sĩ|ca sĩ|bình thường|ma túy|chất kích thích|chất gây nghiện|tổ chức|sử dụng|trái phép|câu chuyện|phạt tù|hành chính|xét nghiệm|chứng minh|trong sạch|áp lực|quản lý|hào quang|lâm sàng|tâm lý|nổi tiếng|cai nghiện|sự nghiệp|thanh xuân|song sắt|điều tra|lĩnh án|sơ thẩm|thế kỷ|giảm đau|cái gì|trò chuyện|công an|thành phố|bệnh viện|giám đốc|ma túy đá|nước vui|thuốc lắc|bảng xếp hạng|nghiên cứu|tử vong|người bình thường|lằn ranh|tội danh|chủ quán|cao điểm|bậc thang|ánh đèn|sân khấu|ban nhạc|tuổi trẻ|bạo hành|ly hôn|phân tích|tổng hợp|hiểu lầm|hối hận|điện thoại|tưởng thưởng|dung nạp|hoang tưởng|ảo giác|bi kịch|giết người|phúc thẩm|bồi thường|giảm nhẹ|kết luận|chức năng|bình luận|cơ quan|kỳ thị|kinh phí|tự nguyện|cộng đồng|trạm y tế|cơ sở|tư vấn|thuốc giảm đau|hàng giả|tỉnh lại|đăng ký|thăng hoa|chất cấm|lan truyền|đồn đoán|xướng ca vô loài|giới nghệ sĩ|độ tuổi|người làm nhạc|lạm dụng|chạy show|rã rời|hưng phấn|kích thích|môi trường|giải trí|dễ dãi|quán bar|mời mọc|lặn lội|tận tay|vui vẻ|cáo trạng|góp tiền|dân chơi|pha sẵn|nước ngọt|tạm giam|thu giữ|đường dây|khách du lịch|tối tăm|bạn thân|kỳ nghỉ|ngụy trang|trải nghiệm|kịch bản|ban công|khách sạn|công tố viên|chống trầm cảm|tiệc tùng|đạp ga|đạp phanh|cánh cửa|rủ rê|lĩnh án tù|homestay|dụng cụ|khung hình phạt|xử lý|khởi tố|mở rộng|chứa chấp|truy tố|nhân viên|phục vụ|cáo buộc|truy cứu|địa phương|xác định|bắt buộc|hình sự|nói cách khác|cô đơn|vỗ tay|rực rỡ|hoàn hảo|căng thẳng|tụt lại|chuyên gia|thực tế|cảm xúc|tự ti|lời khai|từ thiện|tò mò|tình cảm|nỗi buồn|chết sớm|chỗ dựa|ăn lương|nói thật|toàn cầu|trại cai nghiện|câu lạc bộ|định mệnh|vết thương|thơ ấu|nghiện rượu|cơ chế|học tập|não bộ|hệ thống|dopamine|danh dự|thích nghi|tiếng ồn|thức trắng|thiếu ngủ|dân gian|ngáo đá|tâm trí|hậu quả|thanh niên|vui chơi|loạn thần|kiểm soát|công ty|nền tảng|phát sóng|bật khóc|hủy hoại|tương lai|làm lại|gia đình|sĩ diện|tâm thần|la rầy|khuyên suông|tỉnh táo|tra khảo|bác sĩ|xa lánh|quay lại|pháp luật|vào cuộc|chê trách|trượt chân|con cái|phần bình luận|khó khăn|người thân|phát hiện|nghịch lý|quá trình|cuộc vui|nghề nghiệp|tham gia|nhà nước|duy nhất|người ta|thành viên|đầu óc|cho thấy|con đường|suy nghĩ|lầm tưởng|người dùng|thời gian|thế giới|lúc nào|giàu nhất|hai mươi|ba mươi|mươi bảy|mươi lăm|mươi tám|nghìn năm trăm|bức tranh|vụ việc|livestream|showbiz|nghe nhạc|xem phim|bài báo|nửa thế kỷ|nước Mỹ|bỗng dưng|tâm sự|hình ảnh|nạn nhân|cô gái|làm nhạc|thống kê|album|tiếp cận|dày đặc|lịch diễn|phần lớn|cuối cùng|đầu tiên|thứ hai|ông bà|cái nghề|cái bẫy|bước vào""".split('|')]
FUNC = set("và thì mà là rằng nhưng của với để khi vì nên hay những các một tới trong ở từ cho theo không đã đang cũng rồi chỉ lại sau trước còn nếu bởi tức như cả ngay đó ấy này lúc vẫn có bị được phải sẽ mới chứ hoặc".split())
def cut_pen(ws, k):
    """penalty for breaking between ws[k-1] and ws[k]"""
    p = 0
    lw = [norm(w) for w in ws]
    for ph in PROT:
        n = len(ph); ph_n = [norm(x) for x in ph]
        for st in range(max(0, k - n + 1), k):
            if lw[st:st + n] == ph_n: p += 100
    if re.search(r'[,;.?!:]$', ws[k - 1]): p -= 16
    elif lw[k] in FUNC: p -= 9
    return p

def text(s):
    return ' '.join(words[i]['w'] for i in s)

def split_long(s):
    if len(text(s)) <= 2 * MAXL:
        return [s]
    # best split: prefer after punctuation, near middle
    best, bs = None, 1e9
    tot = len(text(s))
    for k in range(2, len(s) - 2):
        left = len(text(s[:k]))
        score = abs(left - tot / 2) + cut_pen([words[i]['w'] for i in s], k) * 1.5
        if score < bs:
            bs, best = score, k
    return split_long(s[:best]) + split_long(s[best:])

final = []
for s in segs2:
    final += split_long(s)

def lines(t):
    if len(t) <= MAXL:
        return t
    ws = t.split(); best, bs = None, 1e9
    for k in range(1, len(ws)):
        a, b = ' '.join(ws[:k]), ' '.join(ws[k:])
        score = 0.6 * abs(len(a) - len(b)) + (0 if max(len(a), len(b)) <= MAXL else 100) + cut_pen(ws, k)
        if score < bs:
            bs, best = score, k
    return ' '.join(ws[:best]) + '\n' + ' '.join(ws[best:])

def fmt(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02}:{m:02}:{int(s):02},{int(round((s - int(s)) * 1000)):03}'

allw = [w['w'] for w in words]
for k in range(len(final) - 1):
    a, b = final[k], final[k + 1]
    if ENDS.search(words[a[-1]]['w']):
        continue
    best, bs = 0, cut_pen(allw, b[0])
    for sh in (-2, -1, 1, 2):
        if sh < 0 and len(a) + sh < 2: continue
        if sh > 0 and len(b) - sh < 2: continue
        na, nb = (a[:sh], a[sh:] + b) if sh < 0 else (a + b[:sh], b[sh:])
        if len(text(na)) > 2 * MAXL or len(text(nb)) > 2 * MAXL: continue
        if any(ENDS.search(words[i]['w']) for i in (b[:sh] if sh > 0 else [])): continue
        sc = cut_pen(allw, nb[0]) + abs(sh) * 3
        if sc < bs - 20: best, bs = sh, sc
    if best:
        final[k], final[k + 1] = (a[:best], a[best:] + b) if best < 0 else (a + b[:best], b[best:])

cues = []
for k, s in enumerate(final):
    first, last = words[s[0]], words[s[-1]]
    oc_first, oc_last = orig[first['cue']], orig[last['cue']]
    # start: original cue start if segment starts a cue, else word time - 0.05
    start = oc_first['s'] if (s[0] == 0 or words[s[0] - 1]['cue'] != first['cue']) else first['t'] - 0.05
    end = oc_last['e'] if (s[-1] == len(words) - 1 or words[s[-1] + 1]['cue'] != last['cue']) else None
    cues.append([start, end, text(s)])
for k, c in enumerate(cues):
    if c[1] is None:
        c[1] = cues[k + 1][0] - 0.04
    c[1] = min(c[1], cues[k + 1][0] - 0.02) if k + 1 < len(cues) else c[1]

with open('016_fixed.srt', 'w', encoding='utf-8') as f:
    for k, (a, b, t) in enumerate(cues, 1):
        f.write(f'{k}\n{fmt(a)} --> {fmt(b)}\n{lines(t)}\n\n')
json.dump(dict(words=words, changes=changes), open('words.json', 'w'), ensure_ascii=False)
print('cues', len(d), '->', len(cues))
for i, a, b in changes:
    print(i, a, '->', b)

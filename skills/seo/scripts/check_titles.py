"""Kiểm script/data/titles.md: tiêu đề có đi đủ quy trình không (nháp nhiều câu, khung mượn có nguồn, video trả lời ở đâu).
Không chấm câu chữ hay hay dở, việc đó của người dùng.  python3 check_titles.py script/data/titles.md"""
import re, sys
MIN_DRAFTS, MIN_PICKS = 10, 3

def _section(t, name):
    m = re.search(r'(?ims)^##\s*%s\b[^\n]*\n(.*?)(?=^##\s|\Z)' % name, t)
    return m.group(1) if m else ''

def check(t):
    """Trả về danh sách lỗi; rỗng là đạt."""
    if re.search(r'(?im)^\s*Người dùng tự đặt:\s*\S', t): return []
    err = []
    drafts = {re.sub(r'\W+', ' ', x).strip().lower() for x in re.findall(r'(?m)^\s*\d+[.)]\s+(.+)$', _section(t, 'Nháp'))} - {''}
    if len(drafts) < MIN_DRAFTS: err.append('mục "## Nháp" có %d câu khác nhau, cần ít nhất %d' % (len(drafts), MIN_DRAFTS))
    rows = [[c.strip() for c in re.split(r'(?<!\\)\|', l.strip().strip('|'))] for l in _section(t, 'Chọn').splitlines() if l.strip().startswith('|')]
    rows = [r for r in rows if re.match(r'^(?:\d+|[A-Z])$', r[0])]
    if len(rows) < MIN_PICKS: err.append('bảng "## Chọn" có %d câu, cần ít nhất %d' % (len(rows), MIN_PICKS))
    asks, links = set(), 0
    for r in rows:
        if len(r) != 5: err.append('câu %s: cần đủ 5 cột: số | tiêu đề | người xem hỏi | khung mượn | video trả lời ở' % r[0]); continue
        n, title, ask, frame, at = r
        if not title: err.append('câu %s: chưa có tiêu đề' % n)
        if len(title) > 100: err.append('câu %s: tiêu đề %d ký tự, YouTube cho tối đa 100' % (n, len(title)))
        if len(ask) < 5: err.append('câu %s: chưa ghi người xem hỏi gì' % n)
        elif ask.lower() in asks: err.append('câu %s: câu hỏi trùng với câu khác' % n)
        asks.add(ask.lower())
        if re.search(r'https?://\S+', frame):
            links += 1
            if not re.search(r'\d', re.sub(r'https?://\S+', '', frame)): err.append('câu %s: khung mượn có link nhưng thiếu lượt xem' % n)
        elif not re.match(r'(?i)không có', frame): err.append('câu %s: khung mượn cần link video và lượt xem, hoặc ghi "không có: <lý do>"' % n)
        if not re.search(r'\d+:\d\d', at): err.append('câu %s: chưa ghi phút:giây video trả lời' % n)
    if len(rows) >= MIN_PICKS and not links and not re.search(r'(?im)^\s*Không lấy được video vượt trội:\s*\S', t):
        err.append('không câu nào mượn khung từ video có thật; nếu không tra được thì thêm dòng "Không lấy được video vượt trội: <lý do>"')
    return err

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    e = check(open(sys.argv[1], encoding='utf-8').read())
    for x in e: print('ERROR', x)
    print('%d lỗi' % len(e)); sys.exit(1 if e else 0)

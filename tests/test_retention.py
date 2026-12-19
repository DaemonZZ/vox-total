"""Kiểm thử nhịp giữ chân: python3 -m unittest discover tests (chỉ dùng thư viện chuẩn, dữ liệu tạm)."""
import importlib.util, json, os, pathlib, subprocess, sys, tempfile, unittest
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location('cr', ROOT / 'skills/script/check_retention.py'); cr = importlib.util.module_from_spec(sp); sp.loader.exec_module(cr)
STYLE = {'language': 'vi', 'retention': {'enabled': True}, 'cta': {'soft_subscribe_after_opening': 'flexible'}}
OUT = '''[CÂU HỎI CHÍNH] lương hưu chênh bao nhiêu @0:10 :: chênh nhau bao nhiêu
[NHÂN VẬT] gia đình ông Tư
[TRẢ LỜI MỘT PHẦN] chênh hai triệu @2:30 :: chênh hai triệu
[CHỪA LẠI] vì sao chênh
[MỜI ĐĂNG KÝ] mời nhẹ @4:20
[ĐÁP ÁN] do số năm đóng @5:20 :: số năm đóng + quyết định
[VÍ VON] không dùng

## Bảng nhịp
| Mốc | Vai trò | Nội dung |
|---|---|---|
| 0:00–0:30 | hook | a |
| 0:30–2:30 | nhân vật | b |
| trước 3:00 | một phần | c |
| 10:00–13:00 | kết | d |

## Từng đoạn
| Đoạn | Cảnh | Con số | Câu hỏi dẫn |
|---|---|---|---|
| 1 | bếp | 2 triệu | vì sao? |
| 2 | chợ | 3 năm | rồi sao? |
| 3 | nhà | không, đoạn chuyển | ai nữa? |
'''
Q = 'Ông Tư nhận mười triệu đồng, vậy hai ông chênh nhau bao nhiêu?'
P = 'Hai ông chênh hai triệu đồng mỗi tháng.'
A = 'Chính số năm đóng quyết định khoảng cách ấy.'
SUB = 'Bạn đăng ký kênh để nghe tiếp nhé.'

def script(marks, minutes=13, numbers=True):
    """Dựng lời đọc 250 tiếng/phút: {giây: câu}; chỗ trống lấp câu trơn, cứ ~120 giây một con số mới."""
    marks = dict(marks); out, n, k = [], 0, 11; nxt = 120
    while n < minutes * 250:
        sec = n / 250 * 60; due = [t for t in sorted(marks) if t <= sec]
        if due: s = marks.pop(due[0])
        elif numbers and sec >= nxt: s = 'Con số ấy là %d phần trăm.' % k; k += 1; nxt += 120
        else: s = 'Ông ngồi lặng yên bên hiên nhà nhìn mưa.'
        out.append(s); n += len(s.split())
    return '\n\n'.join(' '.join(out[i:i+6]) for i in range(0, len(out), 6))
GOOD = {0: Q, 150: P, 260: SUB, 320: A}
def run(marks=GOOD, outline=OUT, style=STYLE, minutes=13, numbers=True, **k):
    st, r = cr.config(dict(style)); return cr.check_draft(script(marks, minutes, numbers), st, r, outline, **k)
def but(**k):
    m = dict(GOOD)
    for s, t in k.values(): m = {a: b for a, b in m.items() if b != s}; m.update({t: s} if t is not None else {})
    return m

class Draft(unittest.TestCase):
    def one(self, lst, word): self.assertTrue(any(word in x for x in lst), (word, lst))
    def test_good_is_clean(self):
        x = run(); self.assertEqual((x['err'], x['rev']), ([], [])); self.assertTrue(x['est'])
    def test_late_answer(self): self.one(run(but(a=(A, 420)))['err'], 'đáp án chính quá muộn')
    def test_answer_not_found(self): self.one(run(but(a=(A, None)))['err'], 'không thấy đáp án chính')
    def test_answer_undeclared(self): self.one(run(outline=OUT.replace('[ĐÁP ÁN]', '[khác]'))['err'], 'chưa khai báo đáp án chính')
    def test_answer_matches_before_question(self): self.one(run(but(a=(A, 0), q=(Q, 5)))['rev'], 'khớp ngay trước câu hỏi chính')
    def test_opening_review_then_error(self):
        x = run(but(q=(Q, 45))); self.one(x['rev'], 'mở đầu dài'); self.assertEqual(x['err'], [])
        self.one(run(but(q=(Q, 80)))['err'], 'mở đầu quá dài')
    def test_riddle(self):
        m = but(q=(Q, 12)); m.update({0: 'Đố bạn cái túi nào của ông Tư?', 40: 'Đáp án là cái túi cũ.'})
        self.one(run(m)['err'], 'lệch chủ đề')
    def test_no_number_in_hook(self): self.one(run({**but(q=(Q, None)), 0: 'Vậy hai ông chênh nhau bao nhiêu?'})['rev'], 'giây đầu không có con số')
    def test_partial_late_and_unlabelled(self):
        self.one(run(but(p=(P, 220)))['err'], 'trả lời một phần quá muộn')
        self.one(run(outline=OUT.replace('[TRẢ LỜI MỘT PHẦN]', '[khác]'))['rev'], 'chưa có nhãn [TRẢ LỜI MỘT PHẦN]')
    def test_hold_unlabelled(self): self.one(run(outline=OUT.replace('[CHỪA LẠI]', '[khác]'))['rev'], '[CHỪA LẠI]')
    def test_number_gap(self): self.one(run(numbers=False)['rev'], 'không có con số hay ngã rẽ mới')
    def test_metaphors(self):
        m = dict(GOOD); m[330] = 'Lương hưu giống như cái bể nước.'
        x = run(m); self.assertEqual(x['err'], []); self.one(x['rev'], 'không có số tiền nói thẳng')
        m[400] = 'Tiền lãi ví như cơn mưa rào.'; self.one(run(m)['err'], '2 hình ảnh ví von')
    def test_declared_metaphor_runs_through(self):
        o = OUT.replace('[VÍ VON] không dùng', '[VÍ VON] bể nước :: bể nước\n[NÓI THẲNG] mười triệu')
        m = dict(GOOD); m.update({330: 'Lương hưu giống như bể nước.', 360: 'Bể nước vơi dần.', 390: 'Bể nước cạn.'})
        x = run(m, o); self.assertEqual(x['err'], []); self.one(x['rev'], 'ví von xuyên suốt')
    def test_subscribe(self):
        late = but(s=(SUB, 740)); self.one(run(late)['err'], 'ngoài cửa sổ')
        on = lambda v: {**STYLE, 'cta': {'soft_subscribe_after_opening': v}}
        self.one(run(late, style=on('required'))['err'], '20% cuối')
        off = run(late, style=on('off')); self.assertEqual(off['err'], []); self.one(off['rev'], 'off')
        none = but(s=(SUB, None)); self.one(run(none)['rev'], 'không có lời mời'); self.one(run(none, style=on('required'))['err'], 'không có lời mời')
        self.one(run({**GOOD, 740: SUB})['rev'], 'khác ngoài cửa sổ')
        self.one(run({**GOOD, 265: SUB, 270: SUB})['rev'], 'chỉ nên một hai câu')
    def test_scaling(self):
        st, r = cr.config(dict(STYLE)); self.assertEqual(cr.scaled(r, 13*60)[1], 180); self.assertEqual(cr.scaled(r, 6*60)[1], 90); self.assertEqual(cr.scaled(r, 28*60)[2], [480, 600])
    def test_short_skipped(self): self.assertEqual(run({0: Q}, minutes=1)['err'], [])
    def test_unfinished_draft(self):
        x = run({0: Q}, minutes=1, planned=13); self.assertEqual(x['err'], [])
        self.one(run({0: Q}, minutes=7, planned=13)['err'], 'đã quá hạn')
    def test_channel_override(self):
        s = {**STYLE, 'retention': {'enabled': True, 'main_answer_by_pct': 30}}; self.one(run(style=s)['err'], 'đáp án chính quá muộn')
    def test_srt_times_and_mismatch(self):
        text = script(GOOD); st, r = cr.config(dict(STYLE)); S = cr.timeline(text, r)[0]
        f = lambda t: '%02d:%02d:%02d,%03d' % (t//3600, t//60 % 60, t % 60, t*1000 % 1000)
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d, 'a.srt'); p.write_text('\n\n'.join('%d\n%s --> %s\n%s' % (i, f(s['t']*2), f(s['end']*2), s['text']) for i, s in enumerate(S, 1)), encoding='utf-8')
            T, dur, est, _ = cr.timeline(text, r, p); self.assertFalse(est); self.assertAlmostEqual(dur, S[-1]['end']*2, delta=1)
            self.assertTrue(all(abs(a['t'] - b['t']*2) < 1 for a, b in zip(T, S)))
            p.write_text('1\n00:00:01,000 --> 00:00:02,000\nkhông liên quan', encoding='utf-8')
            self.assertTrue(cr.timeline(text, r, p)[2])

class Outline(unittest.TestCase):
    def chk(self, t): st, r = cr.config(dict(STYLE)); return cr.check_outline(t, st, r)
    def test_ok(self): self.assertEqual(self.chk(OUT), ([], []))
    def test_missing(self):
        for l in ('CÂU HỎI CHÍNH', 'ĐÁP ÁN', 'TRẢ LỜI MỘT PHẦN', 'CHỪA LẠI', 'MỜI ĐĂNG KÝ', 'NHÂN VẬT', 'VÍ VON'):
            self.assertTrue(any('[%s]' % l in x for x in self.chk(OUT.replace('[%s]' % l, '[khác]'))[0]), l)
        self.assertTrue(self.chk(OUT.replace('Bảng nhịp', 'X'))[0]); self.assertTrue(self.chk(OUT.replace('Từng đoạn', 'X'))[0])
        self.assertTrue(self.chk(OUT.replace('| vì sao? |', '| |'))[0])
    def test_planned_times(self):
        for a, b in (('@5:20', '@8:00'), ('@2:30', '@3:30'), ('@4:20', '@12:00')): self.assertTrue(self.chk(OUT.replace(a, b))[0], a)
    def test_empty_template_fails(self): self.assertGreater(len(self.chk((ROOT / 'skills/script/templates/nhip-giu-chan.md').read_text(encoding='utf-8'))[0]), 6)

class Studio(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); d = self.d = pathlib.Path(self.t.name); self.v = d/'work/K/009'; (self.v/'script').mkdir(parents=True)
        (d/'out/K/009').mkdir(parents=True); (d/'home').mkdir()
        c = dict(channel='K', host='h', language='vi', storage='local', storage_dir=str(d/'out'), work_dir=str(d/'work'), voice_provider='tu-gui', image_provider='tu-gui')
        (d/'home/config.json').write_text(json.dumps({'version': 2, 'active': 'K', 'channels': {'K': c}}))
        (self.v/'VIDEO.json').write_text('{"so":"009","auto":true}'); self.w('03_style_analysis.md', 'x'); self.s('style-path')
    def tearDown(self): self.t.cleanup()
    def w(self, n, t): (self.v/'script'/n).write_text(t, encoding='utf-8')
    def s(self, *a):
        e = dict(os.environ, VOX_TOTAL_HOME=str(self.d/'home'), PYTHONDONTWRITEBYTECODE='1'); e.pop('CLAUDE_CODE_SESSION_ID', None); e.pop('VOX_CHANNEL', None)
        p = subprocess.run([sys.executable, str(ROOT/'bin/studio.py'), *a], env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding='utf-8'); return p.returncode, p.stdout + p.stderr
    def gates(self, *g): (self.v/'gates.json').write_text(json.dumps({x: {} for x in g}))
    def ap(self, g, *x): return self.s('gate', 'approve', '009', g, '--by', 'user', *x)
    def test_off_changes_nothing(self):
        self.assertEqual(self.s('retention-check')[1].strip(), 'off'); self.gates('cluster_chosen'); self.w('04_outline.md', 'trống')
        self.assertEqual(self.ap('outline_approved')[0], 0)
        self.w('05_merged_v1.txt', 'x'); [self.w(n, 'x') for n in ('06_review_v1.md', '06_review_v2.md', '06_review_independent.md')]; self.assertEqual(self.ap('review_decision')[0], 0)
        st = self.d/'s.json'; st.write_text('{"language":"vi"}'); p = subprocess.run([sys.executable, '-B', str(ROOT/'skills/script/check_retention.py'), str(self.v/'script/05_merged_v1.txt'), '--style', str(st)], stdout=subprocess.PIPE); self.assertEqual(p.returncode, 0)
    def test_gates_block(self):
        self.s('retention-check', 'on'); self.gates('cluster_chosen'); self.w('04_outline.md', 'trống')
        c, o = self.ap('outline_approved'); self.assertEqual(c, 1); self.assertIn('[ĐÁP ÁN]', o)
        self.w('04_outline.md', OUT); self.assertEqual(self.ap('outline_approved')[0], 0)
        self.w('05_merged_v1.txt', script(but(a=(A, 420)))); [self.w(n, 'x') for n in ('06_review_v1.md', '06_review_v2.md')]; self.w('06_review_independent.md', 'Trung bình 9')
        c, o = self.ap('review_decision'); self.assertEqual(c, 1); self.assertIn('quá muộn', o); self.assertIn('Giữ chân: X/10', o)
        self.w('05_merged_v2.txt', script(GOOD)); self.w('06_review_independent.md', 'Trung bình: 9/10\n**Giữ chân: 6,5/10**'); self.assertIn('dưới ngưỡng', self.ap('review_decision')[1])
        self.w('06_review_independent.md', '**Giữ chân:** 7/10'); self.assertEqual(self.ap('review_decision')[0], 0)
        self.gates('cluster_chosen', 'factcheck_passed'); self.w('08_final.txt', script(but(a=(A, 420)))); self.assertEqual(self.ap('script_locked')[0], 1)
        self.assertEqual(self.s('gate', 'approve', '009', 'script_locked', '--by', 'agent', '--note', 'n', '--skip-retention', 'x')[0], 1)
        self.assertEqual(self.ap('script_locked', '--skip-retention', 'chấp nhận')[0], 0); self.assertIn('bo_qua_nhip', (self.v/'gates.json').read_text())
    def test_record_and_lessons(self):
        self.w('08_final.txt', script(GOOD)); nb = self.d/'out/K/style/notebook.md'; before = nb.read_text(encoding='utf-8')
        c, o = self.s('retention', '009', '--avg-view-pct', '30', '--avg-view-sec', '298', '--notes', 'đáp án "muộn"'); self.assertEqual(c, 0, o)
        c, o = self.s('retention', '009', '--drops', '152,322'); self.assertEqual(c, 0, o); self.assertIn('số năm đóng', o)
        t = nb.read_text(encoding='utf-8'); self.assertTrue(t.startswith(before.rstrip())); self.assertEqual(t.count('## Giữ chân 009'), 1); self.assertIn('30%', t); self.assertNotIn('"muộn"', t)
        r = json.loads((self.v/'retention.json').read_text(encoding='utf-8')); self.assertEqual((r['avg_view_pct'], len(r['drops'])), (30, 2))
        self.assertIn('BÀI HỌC GIỮ CHÂN', self.s('style-path')[1])
        for bad in (['--avg-view-pct', '130'], ['--drops', 'a,b'], ['--drops', '99999']): self.assertNotEqual(self.s('retention', '009', *bad)[0], 0)

if __name__ == '__main__': unittest.main()

"""Kiểm thử máy kiểm quy trình tiêu đề và hai cổng dùng nó: python3 -m unittest discover tests."""
import importlib.util, json, os, pathlib, subprocess, sys, tempfile, unittest
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location('ct', ROOT / 'skills/seo/scripts/check_titles.py'); ct = importlib.util.module_from_spec(sp); sp.loader.exec_module(ct)
DRAFTS = '## Nháp\n' + ''.join('%d. câu nháp số %d\n' % (i, i) for i in range(1, 11))
ROWS = ['| A | Tiêu đề một | vì sao lại thế? | càng, càng · https://youtu.be/x · 179.000 lượt | 2:50 |',
        '| B | Tiêu đề hai \\| tập 2 | mình có bị không? | không có: chưa thấy video nào | 10:43 (ước tính) |',
        '| C | Tiêu đề ba | bao nhiêu tiền? | con số · https://youtu.be/y · 2 triệu lượt | 1:02:03 |']
def doc(rows=ROWS, drafts=DRAFTS, extra=''): return drafts + extra + '\n## Chọn\n| # | Tiêu đề | Người xem hỏi | Khung mượn | Video trả lời ở |\n|---|---|---|---|---|\n' + '\n'.join(rows) + '\n'

class Titles(unittest.TestCase):
    def bad(self, t, word): self.assertIn(word, '\n'.join(ct.check(t)))
    def test_good(self): self.assertEqual(ct.check(doc()), [])
    def test_user_title(self): self.assertEqual(ct.check('Người dùng tự đặt: Tiêu đề của tôi'), [])
    def test_missing(self):
        self.bad('', 'Nháp'); self.bad(doc(rows=ROWS[:2]), 'có 2 câu')
        self.bad(doc(drafts='## Nháp\n' + '1. giống nhau\n' * 10), 'có 1 câu')
    def test_columns(self):
        r = lambda a, b: doc(rows=[ROWS[0].replace(a, b)] + ROWS[1:])
        self.bad(r('2:50', 'đoạn giữa'), 'phút:giây'); self.bad(r(' · 179.000 lượt', ''), 'thiếu lượt xem')
        self.bad(r('càng, càng · https://youtu.be/x · 179.000 lượt', 'khung càng càng'), 'khung mượn cần link')
        self.bad(r('Tiêu đề một', 'x' * 101), '101 ký tự'); self.bad(r('vì sao lại thế?', 'mình có bị không?'), 'trùng')
    def test_no_links(self):
        none = [ROWS[1].replace('| B |', '| %s |' % c).replace('mình có bị không?', 'câu hỏi ' + c) for c in 'ABC']
        self.bad(doc(rows=none), 'không câu nào mượn khung'); self.assertEqual(ct.check(doc(rows=none, extra='Không lấy được video vượt trội: mất mạng\n')), [])

class Gates(unittest.TestCase):
    def test_gates(self):
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t); v = d/'work/K/009'; (v/'script/data').mkdir(parents=True); (d/'out/K/009').mkdir(parents=True); (d/'home').mkdir()
            c = dict(channel='K', host='h', language='vi', storage='local', storage_dir=str(d/'out'), work_dir=str(d/'work'), voice_provider='tu-gui', image_provider='tu-gui')
            (d/'home/config.json').write_text(json.dumps({'version': 2, 'active': 'K', 'channels': {'K': c}})); (v/'VIDEO.json').write_text('{"so":"009","auto":true}')
            (v/'gates.json').write_text('{"seo_research": {}}'); [(v/'script'/n).write_text('x') for n in ('tags.txt', '10_metadata.md', 'data/seo-keywords.md')]
            e = dict(os.environ, VOX_TOTAL_HOME=str(d/'home'), PYTHONDONTWRITEBYTECODE='1'); e.pop('CLAUDE_CODE_SESSION_ID', None); e.pop('VOX_CHANNEL', None)
            def ap(g, *x):
                p = subprocess.run([sys.executable, str(ROOT/'bin/studio.py'), 'gate', 'approve', '009', g, '--by', 'user', *x], env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding='utf-8'); return p.returncode, p.stdout + p.stderr
            for g in ('thumb_concept', 'seo_title'):
                f = v/'script/data/titles.md'; f.unlink() if f.exists() else None
                c, o = ap(g); self.assertEqual(c, 1); self.assertIn('titles.md', o)
                f.write_text('## Nháp\n1. một câu\n', encoding='utf-8'); c, o = ap(g); self.assertEqual(c, 1); self.assertIn('chưa đi đủ quy trình', o)
                f.write_text(doc(), encoding='utf-8')
                if g == 'seo_title':   # metadata giả không đủ bước: cổng bước chặn, chỉ người dùng bỏ qua được
                    c, o = ap(g); self.assertEqual(c, 1); self.assertIn('còn thiếu bước', o)
                    c, o = ap(g, '--skip-steps', 'thử'); self.assertEqual(c, 0, o)
                else: c, o = ap(g); self.assertEqual(c, 0, o)
            # cổng bước: thumbnail cần soi bản cuối; SEO cần đủ sáu loại nguồn
            (v/'gates.json').write_text('{"seo_research": {}, "thumb_concept": {}}'); (v/'thumb').mkdir()
            c, o = ap('thumb_approved'); self.assertEqual(c, 1); self.assertIn('so_canh.png', o)
            ev = v/'script/data/seo-keywords.md'; ev.write_text('gợi ý YouTube, gợi ý Google, top video', encoding='utf-8')
            (v/'gates.json').write_text('{"script_locked": {}}'); c, o = ap('seo_research'); self.assertEqual(c, 1); self.assertIn('Trends', o)
            ev.write_text('gợi ý YouTube; gợi ý Google; Mọi người cũng hỏi: không lấy được; top video (so_canh); tags video top (yt-dlp); Google Trends: không lấy được', encoding='utf-8')
            c, o = ap('seo_research'); self.assertEqual(c, 0, o)

if __name__ == '__main__': unittest.main()

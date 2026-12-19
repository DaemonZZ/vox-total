"""Kiểm thử máy đếm khuôn câu: python3 -m unittest discover tests."""
import importlib.util, json, os, pathlib, re, subprocess, sys, tempfile, unittest
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location('ca', ROOT / 'skills/script/check_ai_signs.py'); ca = importlib.util.module_from_spec(sp); sp.loader.exec_module(ca)
VI = {'language': 'vi'}
X = 'Đó không phải là tiền thưởng, mà là tiền nợ của cả nhà.'
PLAIN = ['Ông Tư ra chợ từ sớm.', 'Hôm ấy trời mưa to nên cả dãy hàng cá chỉ còn đúng ba người ngồi co ro dưới tấm bạt rách.', 'Bà Năm bán rau đưa cho ông một bó hành rồi không chịu lấy tiền.']
def body(n=30): return ' '.join(PLAIN[i % 3] for i in range(n))
def rev(t, st=VI, **k): return ca.check(t, ca.config(dict(st)), **k)[1]

class Signs(unittest.TestCase):
    def test_natural_text_is_quiet(self): self.assertEqual(rev(body()), [])
    def test_once_is_fine_many_is_not(self):
        self.assertEqual(rev(body() + ' ' + X), [])
        r = rev(body() + (' ' + X) * 5); self.assertEqual(len(r), 1); self.assertIn('không phải X mà là Y, 5 lần', r[0]); self.assertIn('tiền nợ', r[0])
    def test_limit_grows_with_length(self):
        self.assertTrue(rev(body(30) + (' ' + X) * 3)); self.assertFalse(rev(body(300) + (' ' + X) * 3))
    def test_lookalikes_do_not_count(self):
        c = ca.config(VI)
        for s in ('Họ chẳng phải thám tử gì cả, họ chỉ làm đúng việc của mình, vậy mà lại tìm ra.', 'Đất trống không có nghĩa là đất miễn phí.'):
            self.assertEqual(ca.measure(s, c)['hits'], {}, s)
    def test_vague_source_zero(self): self.assertTrue(any('nguồn mơ hồ' in x for x in rev(body() + ' Nhiều chuyên gia cho rằng giá sẽ đứng yên.')))
    def test_even_rhythm(self):
        self.assertTrue(any('nhịp câu đều' in x for x in rev('Ông ngồi lặng yên bên hiên nhà nhìn mưa. ' * 30)))
        self.assertFalse(rev('Ông ngồi lặng yên bên hiên nhà nhìn mưa. ' * 10))    # quá ngắn để kết luận
    def test_habit_across_videos(self):
        t = body(120) + (' Thật ra ông biết hết.') * 2; old = {str(i): {'at': str(i), 'hits': {'hoa_ra': 2}} for i in (1, 2, 3)}
        self.assertEqual(rev(t), []); self.assertIn('thói quen của kênh', rev(t, log=old, video='4')[0])
        self.assertEqual(rev(t, log=old, video='3'), [])                            # mục của chính video không tính
        self.assertEqual(rev(t, log=dict(old, **{'3': {'at': '3', 'hits': {}}}), video='4'), [])
    def test_channel_override(self):
        t = body() + (' ' + X) * 5
        self.assertEqual(rev(t, dict(VI, ai_signs={'off': ['khong_phai_ma_la']})), [])
        self.assertEqual(rev(t, dict(VI, ai_signs={'max': {'khong_phai_ma_la': 99}})), [])
        self.assertTrue(rev(body(), dict(VI, ai_signs={'extra': {'cho': {'name': 'ra chợ', 'max': 1, 're': ['ra chợ']}}})))
    def test_switch(self):
        self.assertTrue(ca.config(VI)['on']); self.assertFalse(ca.config(dict(VI, style_check=False))['on']); self.assertFalse(ca.config(dict(VI, ai_signs={'enabled': False}))['on'])
    def test_languages(self):
        for l, v in json.loads((ROOT / 'profile-template/ai-signs-lang.json').read_text(encoding='utf-8')).items():
            if l[0] != '_': [re.compile(r) for s in v['signs'].values() for r in s['re']]
        ja = '朝、店をあけました。雨でした。' * 10 + '専門家によると、これは十分です。'
        self.assertTrue(any('専門家' in x for x in rev(ja, {'language': 'ja'})))
    def test_cli_never_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d); (d/'s.json').write_text('{"language":"vi"}'); (d/'a.txt').write_text(body() + (' ' + X) * 5, encoding='utf-8')
            p = subprocess.run([sys.executable, '-B', str(ROOT/'skills/script/check_ai_signs.py'), str(d/'a.txt'), '--style', str(d/'s.json')], stdout=subprocess.PIPE, encoding='utf-8', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
            self.assertEqual(p.returncode, 0); self.assertIn('REVIEW', p.stdout); self.assertNotIn('ERROR', p.stdout)

class Lock(unittest.TestCase):
    def run_lock(self, spoil=None, off=False):
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t); v = d/'work/K/009'; (v/'script').mkdir(parents=True); (d/'out/K/009').mkdir(parents=True); (d/'home').mkdir()
            c = dict(channel='K', host='h', language='vi', storage='local', storage_dir=str(d/'out'), work_dir=str(d/'work'), voice_provider='tu-gui', image_provider='tu-gui')
            (d/'home/config.json').write_text(json.dumps({'version': 2, 'active': 'K', 'channels': {'K': c}}))
            (v/'VIDEO.json').write_text('{"so":"009","auto":true}'); (v/'gates.json').write_text('{"factcheck_passed":{}}'); (v/'script/08_final.txt').write_text(body() + (' ' + X) * 2, encoding='utf-8')
            e = dict(os.environ, VOX_TOTAL_HOME=str(d/'home'), PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8'); e.pop('CLAUDE_CODE_SESSION_ID', None); e.pop('VOX_CHANNEL', None)
            s = lambda *a: subprocess.run([sys.executable, str(ROOT/'bin/studio.py'), *a], env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf-8')
            s('style-path'); log = d/'out/K/style/khuon_cau.json'
            if off: s('style-check', 'off')
            if spoil: log.write_text(spoil)
            p = s('gate', 'approve', '009', 'script_locked', '--by', 'user')
            return p, 'script_locked' in json.loads((v/'gates.json').read_text()), log.read_text(encoding='utf-8') if log.exists() else None
    def test_recorded(self):
        p, ok, log = self.run_lock(); self.assertEqual((p.returncode, ok), (0, True), p.stdout); self.assertEqual(json.loads(log)['009']['hits'], {'khong_phai_ma_la': 2})
    def test_bad_log_does_not_break_lock(self):
        p, ok, log = self.run_lock(spoil='{hỏng'); self.assertEqual((p.returncode, ok), (0, True)); self.assertIn('CẢNH BÁO', p.stdout); self.assertEqual(log, '{hỏng')
    def test_off_writes_nothing(self): self.assertIsNone(self.run_lock(off=True)[2])

if __name__ == '__main__': unittest.main()

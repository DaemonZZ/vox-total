"""Kiểm thử phần Huashu không cần mạng: vá phông/xuống dòng trên bản giả, kiểm danh sách ghép. python3 -m unittest discover tests"""
import importlib.util, json, pathlib, shutil, subprocess, sys, tempfile, unittest
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location('hs', ROOT / 'tools/huashu.py'); hs = importlib.util.module_from_spec(sp); sp.loader.exec_module(hs)
FF = shutil.which('ffmpeg') is not None

def fake_repo(d):
    e = d / 'scripts/engine'; (e / 'lib/fonts').mkdir(parents=True)
    page = '<script src="lib/fonts.js"></script>\n<script src="lib/util.js"></script>'
    (e / 'clip.html').write_text(page); (e / 'index.html').write_text(page)
    (e / 'lib/typo.js').write_text("const toks = String(text).match(/[A-Za-z0-9.,%+\\-'’]+\\s*|\\s+|./gu) || [];")
    return e

class Patch(unittest.TestCase):
    def test_patch_idempotent(self):
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t); e = fake_repo(d); hs.patch(d); once = (e / 'clip.html').read_text(); hs.patch(d)
            self.assertEqual((e / 'clip.html').read_text(), once); self.assertEqual(once.count('fonts_vi.js'), 1)
            self.assertLess(once.index('lib/fonts.js'), once.index('fonts_vi.js')); self.assertLess(once.index('fonts_vi.js'), once.index('util.js'))
            self.assertIn('p{Script=Latin}', (e / 'lib/typo.js').read_text())
            for f in hs.FIRA.values(): self.assertTrue((e / 'lib/fonts/vi' / f).exists())
            js = (e / 'lib/fonts_vi.js').read_text(); self.assertIn('PuHui-Black', js); self.assertIn('U+1E00-1EFF', js)
    def test_patch_refuses_unknown_layout(self):
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t); e = fake_repo(d); (e / 'lib/typo.js').write_text('khác'); self.assertRaises(SystemExit, hs.patch, d)
    @unittest.skipUnless(shutil.which('node'), 'cần node để chạy mẫu xuống dòng như trình duyệt')
    def test_wrap_regex_keeps_vietnamese_words(self):
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t); e = fake_repo(d); hs.patch(d)
            js = (e / 'lib/typo.js').read_text().replace('const toks = String(text)', 'const text = "Một giọt nước biển"; const toks = String(text)') + ' console.log(JSON.stringify(toks.map(x => x.trim()).filter(Boolean)));'
            out = subprocess.run(['node', '-e', js], stdout=subprocess.PIPE, encoding='utf-8', check=True).stdout
            self.assertEqual(json.loads(out), ['Một', 'giọt', 'nước', 'biển'])
    def test_spec_check(self):
        with tempfile.TemporaryDirectory() as t:
            f = pathlib.Path(t) / 's.json'
            f.write_text(json.dumps({'grammar': 'y5_kinetic_type', 'duration': 4, 'cues': [{'at': 0, 'kind': 'point'}]})); hs.check_spec(f)
            for bad in ({'grammar': 'x', 'duration': 4, 'cues': [1]}, {'grammar': 'y2_vox', 'cues': [1]}, {'grammar': 'y2_vox', 'duration': 3, 'cues': []}):
                f.write_text(json.dumps(bad)); self.assertRaises(SystemExit, hs.check_spec, f)

@unittest.skipUnless(FF, 'cần ffmpeg')
class Splice(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); d = self.d = pathlib.Path(self.t.name)
        mk = lambda n, dur, extra=[]: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=red:s=320x180:r=30:d=%g' % dur] + extra + ['-pix_fmt', 'yuv420p', str(d / n)], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=blue:s=640x360:r=30:d=10', '-f', 'lavfi', '-i', 'sine=d=10', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', str(d / 'base.mp4')], check=True)
        mk('a.mp4', 2); mk('b.mp4', 3)
    def tearDown(self): self.t.cleanup()
    def lst(self, txt): (self.d / 'g.tsv').write_text(txt); return self.d / 'g.tsv'
    def color(self, f, t):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', str(f), '-frames:v', '1', '-vf', 'scale=1:1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, check=True).stdout
        return 'red' if r[0] > 150 and r[2] < 100 else 'blue' if r[2] > 150 and r[0] < 100 else 'other'
    def test_places_clips_and_keeps_length_and_audio(self):
        out = self.d / 'o.mp4'; spans, warn = hs.splice(self.d / 'base.mp4', self.lst('# ghi chú\n1\ta.mp4\n6\tb.mp4\n'), out)
        self.assertEqual([(a, b) for a, b, _ in spans], [(1.0, 3.0), (6.0, 9.0)]); self.assertTrue(warn)   # 50% > 40%
        self.assertAlmostEqual(hs.probe(out)['duration'], 10, delta=0.1); self.assertEqual(hs.probe(out)['width'], 640)
        self.assertEqual([self.color(out, t) for t in (0.5, 2, 4.5, 7, 9.5)], ['blue', 'red', 'blue', 'red', 'blue'])
        a = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', str(out)], stdout=subprocess.PIPE, encoding='utf-8').stdout
        self.assertIn('audio', a)
    def test_refuses_overlap_overflow_missing(self):
        for txt in ('1\ta.mp4\n2\tb.mp4\n', '9\tb.mp4\n', '1\tkhong_co.mp4\n', 'x\ta.mp4\n'):
            self.assertRaises(SystemExit, hs.splice, self.d / 'base.mp4', self.lst(txt), self.d / 'o.mp4')

if __name__ == '__main__': unittest.main()

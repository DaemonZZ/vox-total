"""Render cảnh bản đồ màu nước: python render.py <thư mục demo> <out.mp4> [--scene scene.js] [--size 1920x1080] [--workers 4] [--stills 1,2.5]
Chạy bằng Python có playwright (vd ~/.vox-total/venv/bin/python -I). --stills: <out> là thư mục, xuất t<giây>.jpg."""
import argparse, asyncio, base64, pathlib, subprocess, sys, tempfile
ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('out'); ap.add_argument('--scene', default='scene.js')
ap.add_argument('--size', default='1920x1080'); ap.add_argument('--workers', type=int, default=4); ap.add_argument('--stills'); a = ap.parse_args()
D = pathlib.Path(a.dir).resolve(); w, h = map(int, a.size.split('x'))
GRAB = "(t)=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',.93)}"
async def page(b):
    ctx = await b.new_context(viewport={'width': w, 'height': h}); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    html = (D / 'index.html').read_text(encoding='utf-8')
    if a.scene != 'scene.js': html = html.replace('src="scene.js"', 'src="%s"' % a.scene)
    tmp = D / '.render.html'; tmp.write_text(html, encoding='utf-8')
    await pg.goto(tmp.as_uri() + '?w=%d&h=%d' % (w, h)); dur = await pg.evaluate('window.ready'); fps = await pg.evaluate('window.SCENE.fps||30')
    if errs: sys.exit('lỗi trang: ' + errs[0])
    return pg, dur, fps, errs
async def seg(b, i0, i1, fps, out):
    pg, _, _, errs = await page(b)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        u = await pg.evaluate(GRAB, i / fps); ff.stdin.write(base64.b64decode(u.split(',')[1]))
    ff.stdin.close(); ff.wait()
    if errs: sys.exit('lỗi trang: ' + errs[0])
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg, dur, fps, errs = await page(b)
        if a.stills:
            o = pathlib.Path(a.out); o.mkdir(parents=True, exist_ok=True)
            for s in a.stills.split(','):
                u = await pg.evaluate(GRAB, float(s)); (o / ('t%s.jpg' % s)).write_bytes(base64.b64decode(u.split(',')[1]))
            if errs: sys.exit('lỗi trang: ' + errs[0])
            return print('ảnh ->', o)
        n = round(dur * fps); k = max(1, min(a.workers, n)); cuts = [n * j // k for j in range(k + 1)]
        with tempfile.TemporaryDirectory() as td:
            parts = [pathlib.Path(td) / ('p%02d.mp4' % j) for j in range(k)]
            await asyncio.gather(*[seg(b, cuts[j], cuts[j + 1], fps, parts[j]) for j in range(k)])
            (pathlib.Path(td) / 'l.txt').write_text(''.join("file '%s'\n" % x for x in parts))
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(pathlib.Path(td) / 'l.txt'), '-c', 'copy', a.out], check=True)
        await b.close(); print('video ->', a.out, '(%d khung, %g fps)' % (n, fps))
asyncio.run(main())

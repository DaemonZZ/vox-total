"""Công cụ dựng hình cho video Vox giấy cắt dán.

Cách dùng (chạy trong thư mục render/):
  python tools.py words                 # data/words.json -> render/words.js (BẮT BUỘC chạy lại khi có video mới)
  python tools.py collect               # kiểm tra từ at() bị thiếu + ghi data/collect.json (SFX, mốc cảnh)
  python tools.py shoot 12.5 30 61.2    # chụp ảnh tĩnh vào out/shots/ để soi lỗi bố cục
  python tools.py blank                 # dò cảnh mở đầu bằng trang trống (độ lệch chuẩn < 14)
  python tools.py chunks 920            # chia đoạn render theo cảnh -> data/chunks.json (tham số = giây kết thúc)
  python tools.py render 6              # render các đoạn còn thiếu, 6 luồng song song -> out/chunks/
Biến môi trường: CHROME=đường dẫn chrome (mặc định dùng Chromium của Playwright).
"""
import sys, os, json, asyncio, subprocess, pathlib
from multiprocessing import Process

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
DATA, OUT = ROOT / 'data', ROOT / 'out'
URL = (HERE / 'index.html').as_uri()
FPS = 30


async def _page(p):
    kw = {'args': ['--allow-file-access-from-files']}
    if os.environ.get('CHROME'):
        kw['executable_path'] = os.environ['CHROME']
    b = await p.chromium.launch(**kw)
    pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL)
    await pg.wait_for_timeout(800)
    return b, pg, errs


async def _collect():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b, pg, errs = await _page(p)
        r = await pg.evaluate('collect()')
        json.dump(r, open(DATA / 'collect.json', 'w'), ensure_ascii=False)
        print('SFX:', len(r['sfx']), '| từ không tìm thấy:', r['miss'] or 'không có', '| lỗi JS:', errs[:5])
        await b.close()


async def _shoot(ts, sub='shots'):
    from playwright.async_api import async_playwright
    d = OUT / sub; d.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b, pg, errs = await _page(p)
        for t in ts:
            await pg.evaluate(f'render({t})'); await pg.wait_for_timeout(60)
            await pg.screenshot(path=str(d / f's_{t:07.2f}.jpg'), type='jpeg', quality=80)
        print('lỗi JS:', errs[:5]); await b.close()
    # bảng ảnh 3x3
    from PIL import Image
    for k in range(0, len(ts), 9):
        W, H = 640, 360; s = Image.new('RGB', (W * 3, H * 3), 'white')
        for i, t in enumerate(ts[k:k + 9]):
            s.paste(Image.open(d / f's_{t:07.2f}.jpg').resize((W, H)), ((i % 3) * W, (i // 3) * H))
        s.save(d / f'sheet_{k // 9}.jpg', quality=85)
    print('đã lưu', d)


def _blank():
    sc = json.load(open(DATA / 'collect.json'))['scenes']
    ts = [round(x['s'] + 0.45, 2) for x in sc]
    asyncio.run(_shoot(ts, 'blank'))
    from PIL import Image, ImageStat
    for t in ts:
        im = Image.open(OUT / 'blank' / f's_{t:07.2f}.jpg').convert('L').resize((192, 108))
        s = ImageStat.Stat(im).stddev[0]
        print(t, round(s, 1), '<-- TRỐNG?' if s < 14 else '')


def _chunks(end):
    sc = json.load(open(DATA / 'collect.json'))['scenes']
    b = [0] + [round((x['s'] + 0.26) * FPS) for x in sc[1:]] + [round(end * FPS)]
    ch = [[f"c{sc[i]['n']:02d}", b[i], b[i + 1]] for i in range(len(sc))]
    json.dump(ch, open(DATA / 'chunks.json', 'w'))
    print(len(ch), 'đoạn, đoạn cuối', ch[-1])


async def _render_worker(items):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b, pg, errs = await _page(p)
        for name, f0, f1 in items:
            out = OUT / 'chunks' / f'{name}.mp4'
            if out.exists(): continue
            tmp = OUT / 'chunks' / f'{name}.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), str(tmp)], stdin=subprocess.PIPE)
            for f in range(f0, f1):
                await pg.evaluate(f'render({f / FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); ff.wait()
            if ff.returncode == 0: os.replace(tmp, out)
            print(name, f1 - f0, 'khung', flush=True)
        await b.close()


def _worker_entry(items):
    asyncio.run(_render_worker(items))


def _render(n):
    (OUT / 'chunks').mkdir(parents=True, exist_ok=True)
    ch = json.load(open(DATA / 'chunks.json'))
    ps = [Process(target=_worker_entry, args=([c for i, c in enumerate(ch) if i % n == w],)) for w in range(n)]
    [p.start() for p in ps]; [p.join() for p in ps]


def _words():
    w = json.load(open(DATA / 'words.json'))['words']
    open(HERE / 'words.js', 'w', encoding='utf-8').write('window.WD=' + json.dumps([[x['w'], x['t']] for x in w], ensure_ascii=False) + ';')
    print(len(w), 'từ ->', HERE / 'words.js')


if __name__ == '__main__':
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'words': _words()
    elif cmd == 'collect': asyncio.run(_collect())
    elif cmd == 'shoot': asyncio.run(_shoot([float(x) for x in args]))
    elif cmd == 'blank': _blank()
    elif cmd == 'chunks': _chunks(float(args[0]))
    elif cmd == 'render': _render(int(args[0]) if args else 2)
    else: print(__doc__)

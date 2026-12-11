"""Chụp trang HTML thumbnail ra JPG.
Dùng: python scripts/thumb/shot.py <trang.html> <ra.jpg> [guide=0|1] [loại=dai|short]
loại: dai (mặc định) = 1280×720 (16:9, video dài) · short = 1080×1920 (9:16, Shorts).
Trang HTML phải đặt html,body đúng kích thước đó.
guide=1: tô viền đỏ #titleArea để soi vùng chừa tiêu đề."""
import sys, asyncio, pathlib
from playwright.async_api import async_playwright
SIZES = {'dai': (1280, 720), 'short': (1080, 1920)}
async def main(src, out, guide='0', kind='dai'):
    w, h = SIZES[kind]
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': w, 'height': h})
        await pg.goto(pathlib.Path(src).resolve().as_uri()); await pg.wait_for_timeout(800)
        if guide == '1':
            await pg.evaluate("document.getElementById('titleArea').style.borderColor='rgba(201,48,42,.8)'")
        await pg.screenshot(path=out, type='jpeg', quality=95); await b.close()
asyncio.run(main(*sys.argv[1:5]))

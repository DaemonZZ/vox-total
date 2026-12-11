"""Ghép mèo vào cảnh, nối các đoạn, gắn âm thanh và xuất bản giao.

Cách dùng (thư mục gốc dự án):
  python scripts/assemble.py cat <tên đoạn> <file mèo.mp4> <giây bắt đầu của file mèo> [giây mèo mờ đi tính từ đầu đoạn]
      ví dụ: python scripts/assemble.py cat c09 rig/out/cat_s9.mp4 52.3 7.1
  python scripts/assemble.py final <tên file đầu ra không đuôi>
      -> out/<tên>_master.mp4 (CRF 18), out/<tên>_1080p.mp4 (đăng YouTube), out/<tên>_720p.mp4 (xem trước)
"""
import sys, json, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CH = ROOT / 'out' / 'chunks'
FPS = 30


def logo_args():
    """Trả (input_args, filter) để gắn logo mờ từ ~/.vox-total/config.json; không có logo thì ([], None)."""
    try: c = json.load(open(pathlib.Path.home() / '.vox-total' / 'config.json', encoding='utf-8'))
    except Exception: return [], None
    lg = c.get('logo')
    if not lg or not pathlib.Path(lg).exists(): return [], None
    pos = {'top-right': 'W-w-36:36', 'top-left': '36:36', 'bottom-right': 'W-w-36:H-h-36', 'bottom-left': '36:H-h-36'}[c.get('logo_corner', 'top-right')]
    f = f"[1:v]scale=-1:120,format=rgba,colorchannelmixer=aa={c.get('logo_opacity', 0.35)}[lg];[0:v][lg]overlay={pos}"
    return ['-i', lg], f


def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def cat(name, catfile, cat_start, fade_out=None):
    ch = {n: (a, b) for n, a, b in json.load(open(ROOT / 'data' / 'chunks.json'))}
    a, b = ch[name]; off = a / FPS - float(cat_start); dur = (b - a) / FPS
    fo = float(fade_out) if fade_out else dur - 0.75
    ff('-i', str(CH / f'{name}.mp4'), '-ss', f'{off:.4f}', '-i', catfile, '-filter_complex',
       f'[1:v]fps={FPS},scale=1843:1037,colorkey=0x00FF00:0.30:0.06,despill=type=green,format=yuva420p,'
       f'fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st={fo}:d=0.25:alpha=1[c];[0:v][c]overlay=x=-121:y=-2:eof_action=pass,format=yuv420p[o]',
       '-map', '[o]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-r', str(FPS), str(CH / f'{name}cat.mp4'))
    print('xong', CH / f'{name}cat.mp4')


def final(out):
    lst = ROOT / 'out' / 'concat.txt'
    rows = []
    for n, a, b in json.load(open(ROOT / 'data' / 'chunks.json')):
        f = CH / f'{n}cat.mp4' if (CH / f'{n}cat.mp4').exists() else CH / f'{n}.mp4'
        if not f.exists(): sys.exit(f'thiếu đoạn {n}')
        rows.append(f"file '{f.as_posix()}'")
    lst.write_text('\n'.join(rows) + '\n')
    o = ROOT / 'out'
    ff('-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(o / 'video_noaudio.mp4'))
    ff('-i', str(o / 'video_noaudio.mp4'), '-i', str(o / 'audio' / 'mix.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
       '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(o / f'{out}_master.mp4'))
    li, lf = logo_args()
    vf = ['-filter_complex', lf + ',format=yuv420p[v]', '-map', '[v]', '-map', '0:a'] if lf else ['-pix_fmt', 'yuv420p']
    ff('-i', str(o / f'{out}_master.mp4'), *li, *vf, '-c:v', 'libx264', '-preset', 'faster', '-crf', '27', '-c:a', 'copy',
       '-movflags', '+faststart', str(o / f'{out}_1080p.mp4'))
    ff('-i', str(o / f'{out}_1080p.mp4'), '-vf', 'scale=1280:720', '-c:v', 'libx264', '-preset', 'medium', '-crf', '28',
       '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(o / f'{out}_720p.mp4'))
    print('xong:', out)


if __name__ == '__main__':
    if sys.argv[1] == 'cat': cat(*sys.argv[2:])
    elif sys.argv[1] == 'final': final(sys.argv[2])
    else: print(__doc__)

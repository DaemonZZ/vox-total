"""Lõi làm Short: cắt một đoạn nhỏ từ video chính, dựng khung dọc 1080x1920, phụ đề đốt vào hình.
Không phụ thuộc studio.py. Chạy bằng Python của venv (có Pillow). ffmpeg không có libass/drawtext nên phụ đề vẽ bằng Pillow rồi overlay."""
import os, re, json, subprocess, shutil

W, H, FPS = 1080, 1920, 30
MAX_STD, MAX_LONG = 59.0, 179.0
FONTS = ['/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/System/Library/Fonts/Supplemental/Tahoma Bold.ttf',
         '/Library/Fonts/Arial Bold.ttf']
# vùng an toàn của Shorts/Reels/TikTok: đáy ~ 18% (tiêu đề, nút), cạnh phải ~ 12% (nút tương tác), đỉnh ~ 10%
SAFE = {'top': 190, 'bottom': 1560, 'right': 950, 'left': 60}


def ts(t):
    t = max(0.0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return '%02d:%02d:%06.3f' % (h, m, s)


def parse_time(x):
    """'1:23', '01:02:03', '83', '83.5' -> giây"""
    x = str(x).strip().replace(',', '.')
    if re.fullmatch(r'\d+(\.\d+)?', x): return float(x)
    p = x.split(':')
    if len(p) in (2, 3) and all(re.fullmatch(r'\d+(\.\d+)?', i) for i in p):
        v = 0.0
        for i in p: v = v * 60 + float(i)
        return v
    raise ValueError('thời gian không hợp lệ: ' + x)


def fmt_mmss(t):
    t = int(round(t)); return '%d:%02d' % (t // 60, t % 60)


def read_srt(path):
    txt = open(path, encoding='utf-8-sig').read().replace('\r', '')
    out = []
    for blk in re.split(r'\n\s*\n', txt.strip()):
        ln = [l for l in blk.split('\n') if l.strip()]
        for i, l in enumerate(ln):
            m = re.match(r'(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)', l)
            if m:
                g = list(map(int, m.groups()))
                a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 10 ** len(m.group(4))
                b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 10 ** len(m.group(8))
                out.append((a, b, ' '.join(x.strip() for x in ln[i + 1:])))
                break
    return out


def snap(cues, start, end):
    """Kéo mốc về ranh giới câu: bắt đầu ở đầu cue chứa 'start', kết thúc ở cuối cue chứa 'end' (không cắt giữa câu)."""
    if not cues: return start, end
    s = next((c[0] for c in cues if c[0] <= start < c[1]), None)
    if s is None: s = min((c[0] for c in cues if c[0] >= start), default=start)
    e = next((c[1] for c in cues if c[0] < end <= c[1]), None)
    if e is None: e = max((c[1] for c in cues if c[1] <= end), default=end)
    return s, e


def slice_cues(cues, a, b):
    return [(max(c[0], a) - a, min(c[1], b) - a, c[2]) for c in cues if c[1] > a and c[0] < b]


def write_srt(cues, path):
    with open(path, 'w', encoding='utf-8') as f:
        for i, (a, b, t) in enumerate(cues, 1):
            f.write('%d\n%s --> %s\n%s\n\n' % (i, ts(a).replace('.', ','), ts(b).replace('.', ','), t))


def chunks(cues, max_words=6):
    """Chia mỗi cue dài thành nhiều mảnh ngắn (≤ max_words từ), chia thời gian theo số từ, để chữ to đọc kịp."""
    out = []
    for a, b, t in cues:
        w = t.split()
        if not w: continue
        n = max(1, -(-len(w) // max_words)); per = -(-len(w) // n)
        parts = [w[i:i + per] for i in range(0, len(w), per)]
        tot = sum(len(p) for p in parts); cur = a
        for p in parts:
            d = (b - a) * len(p) / tot
            out.append((cur, cur + d, ' '.join(p))); cur += d
    return out


def font_path(custom=None):
    for f in ([custom] if custom else []) + FONTS:
        if f and os.path.exists(os.path.expanduser(f)): return os.path.expanduser(f)
    raise SystemExit('không tìm thấy font có tiếng Việt: đặt short_font=<đường dẫn .ttf> bằng studio.py set short_font=…')


def caption_png(text, out, font, size=68, maxw=SAFE['right'] - SAFE['left']):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(font, size)
    dr = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if dr.textlength(t, font=f) <= maxw - 40: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    lh = int(size * 1.25); h = lh * len(lines) + 30
    im = Image.new('RGBA', (maxw, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (maxw - d.textlength(l, font=f)) / 2; y = 15 + i * lh
        d.text((x, y), l, font=f, fill=(255, 255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
    im.save(out); return im.size


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration',
                        '-of', 'json', path], capture_output=True, text=True)
    j = json.loads(r.stdout or '{}'); v = next((s for s in j.get('streams', []) if s.get('codec_type') == 'video'), {})
    return {'w': v.get('width'), 'h': v.get('height'), 'dur': float(j.get('format', {}).get('duration') or 0),
            'audio': any(s.get('codec_type') == 'audio' for s in j.get('streams', []))}


def render(src, a, b, caps, out, layout='blur', focus=0.5, logo=None, logo_opacity=0.35, font=None, work=None, size=68, title_png=None):
    """src: video chính; a,b: giây trong video chính; caps: [(t0,t1,text)] tính từ 0 của đoạn. Trả về lệnh ffmpeg đã chạy."""
    work = work or os.path.dirname(out); capdir = os.path.join(work, 'caps'); shutil.rmtree(capdir, ignore_errors=True); os.makedirs(capdir)
    info = probe(src); dur = b - a
    if layout == 'crop':
        # cắt dọc 9:16 từ khung ngang quanh tiêu điểm (focus 0..1), phóng đại lấp đầy khung
        cw = info['h'] * 9 / 16
        x = max(0, min(info['w'] - cw, focus * info['w'] - cw / 2))
        base = '[0:v]crop=%d:%d:%d:0,scale=%d:%d,setsar=1[bg]' % (round(cw) // 2 * 2, info['h'], round(x), W, H)
        cap_y = 1250
    else:
        # nền: chính khung đó phóng lấp đầy rồi làm mờ; trước: khung gốc đủ chiều ngang đặt giữa
        fgh = round(W * info['h'] / info['w']) // 2 * 2; fgy = (H - fgh) // 2 - 90
        base = ('[0:v]split[a][b];[a]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,gblur=sigma=40,eq=brightness=-0.12[bgb];'
                '[b]scale=%d:%d,setsar=1[fg];[bgb][fg]overlay=0:%d[bg]' % (W, H, W, H, W, fgh, fgy))
        cap_y = fgy + fgh + 60
    ins = ['-ss', '%.3f' % a, '-t', '%.3f' % dur, '-i', src]
    flt = [base]
    last, n = _chain(ins, flt, 'bg', 1, caps, capdir, font, size, cap_y, title_png, logo, logo_opacity)
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error'] + ins + ['-filter_complex', ';'.join(flt), '-map', '[%s]' % last]
    if info['audio']: cmd += ['-map', '0:a:0', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11']
    cmd += ['-r', str(FPS), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-t', '%.3f' % dur, out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise SystemExit('ffmpeg lỗi:\n' + (r.stderr or '')[-1500:])
    return cmd


def _chain(ins, flt, last, n, caps, capdir, font, size, cap_y, title_png=None, logo=None, logo_opacity=0.35):
    """Nối các lớp phủ: phụ đề (PNG theo từng mảnh), tiêu đề tùy chọn, logo kênh. Trả về (nhãn cuối, số input tiếp theo)."""
    for i, (t0, t1, tx) in enumerate(caps):
        p = os.path.join(capdir, 'c%03d.png' % i); w, h = caption_png(tx, p, font_path(font), size)
        ins += ['-i', p]
        y = min(cap_y, SAFE['bottom'] - h)
        flt.append("[%s][%d:v]overlay=%d:%d:enable='between(t,%.3f,%.3f)'[v%d]" % (last, n, SAFE['left'], y, t0, t1, i)); last = 'v%d' % i; n += 1
    if title_png:
        ins += ['-i', title_png]; flt.append('[%s][%d:v]overlay=(W-w)/2:%d[vt]' % (last, n, SAFE['top'])); last = 'vt'; n += 1
    if logo and os.path.exists(logo):
        ins += ['-i', logo]
        flt.append('[%d:v]scale=150:-1,format=rgba,colorchannelmixer=aa=%.2f[lg];[%s][lg]overlay=%d:%d[vl]' % (n, logo_opacity, last, W - 150 - 60, SAFE['top'] + 140)); last = 'vl'; n += 1
    return last, n


def burn(src, caps, out, logo=None, logo_opacity=0.35, font=None, work=None, size=68, cap_y=1250):
    """Video dọc đã dựng xong (có tiếng): đưa về 1080x1920, đốt phụ đề trong vùng an toàn, gắn logo, chuẩn hóa âm lượng."""
    work = work or os.path.dirname(out); capdir = os.path.join(work, 'caps'); shutil.rmtree(capdir, ignore_errors=True); os.makedirs(capdir)
    info = probe(src)
    base = '[0:v]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,setsar=1[bg]' % (W, H, W, H)
    ins = ['-i', src]; flt = [base]
    last, n = _chain(ins, flt, 'bg', 1, caps, capdir, font, size, cap_y, None, logo, logo_opacity)
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error'] + ins + ['-filter_complex', ';'.join(flt), '-map', '[%s]' % last]
    if info['audio']: cmd += ['-map', '0:a:0', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11']
    cmd += ['-r', str(FPS), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise SystemExit('ffmpeg lỗi:\n' + (r.stderr or '')[-1500:])
    return cmd


def check(path):
    """Kiểm Short thành phẩm: 1080x1920, ≤ 59 s, có âm thanh, 30 fps."""
    p = probe(path); errs = []
    if (p['w'], p['h']) != (W, H): errs.append('khung %sx%s, cần %dx%d' % (p['w'], p['h'], W, H))
    if p['dur'] > MAX_STD + 0.5: errs.append('dài %.1fs, chuẩn Shorts ≤ %ds' % (p['dur'], MAX_STD))
    if not p['audio']: errs.append('thiếu âm thanh')
    return p, errs

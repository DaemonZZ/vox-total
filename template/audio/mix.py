"""Trộn âm thanh: voice + nhạc (tự hạ dưới giọng) + SFX theo data/collect.json, chuẩn hóa -14 LUFS.

Cách dùng (chạy ở thư mục gốc dự án):
  python audio/mix.py <voice.mp3> <thư mục music/> <giây kết thúc>
Kế hoạch nhạc sửa trong MUSIC_PLAN bên dưới (mỗi dòng: file, cắt từ giây, tới giây, đặt vào giây, fade vào, fade ra).
Kết quả: out/audio/mix.wav
"""
import sys, os, json, subprocess, pathlib
import numpy as np, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
SR = 48000
# VÍ DỤ (video mẫu, sửa cho video mới): T1 lặp 3 lần (0–458), T2 (453–618), T3 (614–778), T2 đoạn giữa (773–857), T3 phần cuối (851–920)
MUSIC_PLAN = [
    # file, src_from, src_to, at, fade_in, fade_out  (T1 lặp được xử lý riêng ở loop_t1)
    ('T2.mp3', 0, 165, 453, 3, 4),
    ('T3.mp3', 0, 164, 614, 4, 5),
    ('T2.mp3', 30, 114, 773, 4, 5),
    ('T3.mp3', 130, 199.9, 851, 4, 6.9),
]
T1_UNTIL = 458  # T1 lặp có crossfade 5 giây cho tới mốc này
GAIN = {'pop': .35, 'stamp': .6, 'marker_stroke': .25, 'paper_slide': .35, 'whoosh': .3, 'paper_rustle': .35,
        'paper_tear': .3, 'typewriter': .25, 'impact_low': .55}


def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def main(voice, mdir, end):
    o = ROOT / 'out' / 'audio'; o.mkdir(parents=True, exist_ok=True)
    # SFX
    c = json.load(open(ROOT / 'data' / 'collect.json'))
    buf = np.zeros(int(SR * (end + 2))); cache, last = {}, {}
    for e in c['sfx']:
        ty, t, v = e['type'], e['t'], e['vol']
        if t < 0 or t > end or (ty in last and t - last[ty] < 0.09): continue
        last[ty] = t
        if ty not in cache:
            x, _ = sf.read(ROOT / 'audio' / 'sfx' / f'{ty}.wav'); cache[ty] = x if x.ndim == 1 else x.mean(1)
        x = cache[ty][:int(SR * .9)] if ty == 'typewriter' else cache[ty]
        i = int(t * SR); buf[i:i + len(x)] += x[:len(buf) - i] * v * GAIN.get(ty, .3)
    sf.write(o / 'sfx.wav', (np.tanh(buf * 1.2) / 1.2)[:int(SR * end)], SR, subtype='PCM_16')
    # Nhạc
    t1 = os.path.join(mdir, 'T1.mp3')
    ff('-i', t1, '-ss', '6', '-i', t1, '-ss', '6', '-i', t1, '-filter_complex',
       f'[0:a][1:a]acrossfade=d=5:c1=tri:c2=tri[a];[a][2:a]acrossfade=d=5:c1=tri:c2=tri,atrim=0:{T1_UNTIL},afade=t=in:d=1.5,afade=t=out:st={T1_UNTIL - 6}:d=6,aresample={SR}[m]',
       '-map', '[m]', str(o / 'm0.wav'))
    parts = [o / 'm0.wav']
    for k, (f, a, b, at, fi, fo) in enumerate(MUSIC_PLAN, 1):
        d = b - a; ms = int(at * 1000)
        ff('-i', os.path.join(mdir, f), '-af', f'atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d={fi},afade=t=out:st={d - fo}:d={fo},adelay={ms}|{ms},aresample={SR}', str(o / f'm{k}.wav'))
        parts.append(o / f'm{k}.wav')
    args = sum([['-i', str(p)] for p in parts], [])
    ff(*args, '-filter_complex', f'amix=inputs={len(parts)}:normalize=0:duration=longest,apad,atrim=0:{end}[m]', '-map', '[m]', str(o / 'music.wav'))
    ff('-i', voice, '-af', f'apad,atrim=0:{end}', '-ar', str(SR), '-ac', '2', str(o / 'voice.wav'))
    ff('-i', str(o / 'music.wav'), '-i', str(o / 'voice.wav'), '-i', str(o / 'sfx.wav'), '-filter_complex',
       '[0:a]volume=-6dB[m];[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=500:makeup=1[md];'
       '[2:a]aformat=channel_layouts=stereo[s];[v1][md][s]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9[o]',
       '-map', '[o]', '-ar', str(SR), str(o / 'mix.wav'))
    print('xong:', o / 'mix.wav')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]))

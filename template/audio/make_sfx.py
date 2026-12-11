"""Tạo lại bộ 12 SFX bằng code (không vướng bản quyền). Kết quả ghi vào audio/sfx/.
Chạy: python audio/make_sfx.py
"""
import numpy as np, soundfile as sf, pathlib
SR = 48000; rng = np.random.default_rng(7); OUT = pathlib.Path(__file__).resolve().parent / 'sfx'; OUT.mkdir(exist_ok=True)
def env(n, a=0.003, d=0.1):
    t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def hp(x, k): return x - lp(x, k)
def norm(x, p=0.8): return x / (np.abs(x).max() + 1e-9) * p
def fade(x, ms=8):
    n = int(SR * ms / 1000); x[-n:] *= np.linspace(1, 0, n); return x
o = {}
n = int(SR * .6); x = np.zeros(n)
for i in range(60):
    p = rng.integers(0, n - 2000); L = rng.integers(200, 1500)
    x[p:p + L] += hp(rng.normal(0, 1, L), 6) * env(L, .001, L / SR / 3) * rng.uniform(.3, 1)
o['paper_rustle'] = x * np.sin(np.linspace(0, np.pi, n)) ** .7
n = int(SR * .45); o['paper_slide'] = lp(hp(rng.normal(0, 1, n), 4), 3) * np.sin(np.linspace(0, np.pi, n)) ** 2
n = int(SR * .5); x = hp(rng.normal(0, 1, n), 3) * (.5 + .5 * (rng.random(n) > .7)); o['paper_tear'] = x * np.linspace(1, .2, n) * np.minimum(np.arange(n) / 400, 1)
n = int(SR * .5); t = np.arange(n) / SR; o['marker_stroke'] = (hp(rng.normal(0, 1, n), 8) * .6 + .15 * np.sin(2 * np.pi * (1800 + 300 * np.sin(2 * np.pi * 6 * t)) * t)) * np.sin(np.linspace(0, np.pi, n)) ** .5
n = int(SR * .35); t = np.arange(n) / SR; o['stamp'] = np.sin(2 * np.pi * (120 * np.exp(-t * 20) + 60) * t) * env(n, .001, .06) + .4 * lp(rng.normal(0, 1, n), 4) * env(n, .0005, .015)
def key():
    n = int(SR * .06); return hp(rng.normal(0, 1, n), 3) * env(n, .0003, .008) + .3 * np.sin(2 * np.pi * 900 * np.arange(n) / SR) * env(n, .0003, .01)
n = int(SR * 1.2); x = np.zeros(n)
for i in range(9):
    p = int(SR * (.05 + i * .11 + rng.uniform(-.02, .02))); k = key(); x[p:p + len(k)] += k * rng.uniform(.6, 1)
o['typewriter'] = x; o['type_key'] = key()
n = int(SR); t = np.arange(n) / SR; o['typewriter_bell'] = (np.sin(2 * np.pi * 2400 * t) + .5 * np.sin(2 * np.pi * 3610 * t)) * env(n, .001, .3)
n = int(SR * .15); t = np.arange(n) / SR; o['pop'] = np.sin(2 * np.pi * (900 * np.exp(-t * 40) + 250) * t) * env(n, .001, .03)
n = int(SR * .7); x = rng.normal(0, 1, n); cs = np.cumsum(x); k = np.linspace(40, 4, n).astype(int); y = np.zeros(n)
for i in range(n):
    a = max(0, i - k[i]); y[i] = (cs[i] - cs[a]) / (i - a + 1)
o['whoosh'] = y * np.sin(np.linspace(0, np.pi, n)) ** 2
n = int(SR * 1.2); t = np.arange(n) / SR; o['impact_low'] = np.sin(2 * np.pi * (55 * np.exp(-t * 3) + 35) * t) * env(n, .002, .35) + .2 * lp(rng.normal(0, 1, n), 40) * env(n, .001, .08)
n = int(SR * .18); x = np.zeros(n); a = hp(rng.normal(0, 1, 1500), 3) * env(1500, .0002, .006); x[:1500] += a; x[int(SR * .07):int(SR * .07) + 1500] += a * .8; o['shutter'] = x
for k, v in o.items(): sf.write(OUT / f'{k}.wav', fade(norm(v.astype(float))), SR, subtype='PCM_16')
print(sorted(o))

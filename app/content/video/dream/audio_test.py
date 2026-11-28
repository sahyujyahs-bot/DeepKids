# python3 audio_test.py out.wav : 5 s sound for the sleep -> DNA test shot (original, generated)
import sys, numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 44100; T = 5.0; n = int(sr * T); t = np.arange(n) / sr
rng = np.random.default_rng(4)
def lp(x, f, o=2): b, a = butter(o, f / (sr / 2), 'low'); return lfilter(b, a, x)
def bp(x, lo, hi, o=2): b, a = butter(o, [lo / (sr / 2), hi / (sr / 2)], 'band'); return lfilter(b, a, x)
sm = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
room = lp(rng.standard_normal(n), 400) * 0.02 * (1 - 0.7 * sm(2.4, 3.6, t))
tick = np.zeros(n)
for k in range(0, 5):
    i = int(sr * (0.4 + k)); L = int(sr * 0.03)
    if i + L < n: tick[i:i + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (sr * 0.004)) * 0.05 * (1 - sm(2.4, 3.8, k + 0.4))
snore = np.zeros(n)
for c in (-0.17, 2.23, 4.63):          # exhale peaks match the mouth opening
    env = np.exp(-((t - c) / 0.38) ** 2) * (1 - sm(3.0, 4.0, t))
    saw = ((t * 95) % 1) * 2 - 1       # rough low buzz, like a soft snore
    snore += (bp(rng.standard_normal(n), 120, 900) * 0.5 + lp(saw, 600) * 0.5) * env * (0.75 + 0.25 * np.sin(t * 2 * np.pi * 26))
snore *= 0.16
def bell(t0, f, a=0.18, d=1.6):
    x = np.zeros(n); i = int(sr * t0); tt = np.arange(n - i) / sr
    for m, w in ((1, 1), (2.76, .5), (5.4, .25)): x[i:] += w * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / (d / m))
    return x * a
chime = bell(2.45, 880) + bell(3.2, 1318, .12) + bell(3.9, 1760, .09)
pad = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((220, 0), (261.6, 1), (329.6, 2), (392, 3))) * 0.045 * sm(2.4, 4.4, t)
whoosh = bp(rng.standard_normal(n), 300, 3500) * 0.12 * np.exp(-((t - 3.6) / 0.7) ** 2)
x = room + tick + snore + chime + pad + whoosh
x *= sm(0, 0.15, t) * (1 - sm(4.85, 5.0, t))
x = x / np.max(np.abs(x)) * 0.78
wavfile.write(sys.argv[1], sr, (x * 32767).astype(np.int16))

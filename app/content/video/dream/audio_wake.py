# python3 audio_wake.py out.wav : sound for the wake-up scene (10.4 s)
import sys, numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 44100; T = 10.4; n = int(sr * T); t = np.arange(n) / sr; rng = np.random.default_rng(3)
def bp(x, lo, hi): b, a = butter(2, [lo / (sr / 2), hi / (sr / 2)], 'band'); return lfilter(b, a, x)
def lp(x, f): b, a = butter(2, f / (sr / 2), 'low'); return lfilter(b, a, x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def put(x, t0, y, g=1.0):
    i = int(sr * t0); m = min(len(y), n - i)
    if 0 <= i < n and m > 0: x[i:i + m] += y[:m] * g
def bell(f, d=2.2): tt = np.arange(int(sr * d)) / sr; return sum(w * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / (d / (2 * m))) for m, w in ((1, 1), (2.76, .5), (5.4, .25)))
x = lp(rng.standard_normal(n), 400) * 0.02
for e in (0.5, 2.9):                                              # last snore, then a breath in as she wakes
    x += bp(rng.standard_normal(n), 120, 900) * np.exp(-((t - e) / 0.35) ** 2) * (0.12 if e < 1 else 0.05)
x += bp(rng.standard_normal(n), 300, 2500) * 0.05 * np.exp(-((t - 1.6) / 0.35) ** 2)   # chair creak / sitting up
x += bp(rng.standard_normal(n), 200, 1500) * 0.06 * sm(1.7, 2.2, t) * (1 - sm(3.0, 3.3, t))   # laptop sliding on the table
for k, tb in enumerate((2.2, 2.7, 3.0)):                           # birds at the window
    for j in range(3): put(x, tb + j * 0.09, np.sin(2 * np.pi * (2800 + 600 * ((j + k) % 3)) * np.arange(int(sr * 0.08)) / sr) * np.hanning(int(sr * 0.08)), 0.05)
x += bp(rng.standard_normal(n), 400, 5000) * np.exp(-((t - 3.7) / 0.35) ** 2) * 0.2    # the swish to behind her
for k in range(15):                                                 # one click per letter, soft keyboard thock
    tk = 5.2 + k * 0.22
    put(x, tk, bp(rng.standard_normal(int(sr * 0.03)), 1500, 6000) * np.exp(-np.arange(int(sr * 0.03)) / (sr * 0.006)), 0.22)
    put(x, tk, np.sin(2 * np.pi * 220 * np.arange(int(sr * 0.04)) / sr) * np.exp(-np.arange(int(sr * 0.04)) / (sr * 0.01)), 0.18)
put(x, 8.7, bell(1760), 0.2)
pad = sum(np.sin(2 * np.pi * f * t) for f in (220, 277.2, 329.6, 440)) * 0.03 * sm(1.0, 3.0, t) * (1 - sm(9.6, 10.4, t))
x += pad
x *= sm(0, 0.1, t) * (1 - sm(T - 0.4, T, t)); x = x / np.max(np.abs(x)) * 0.8
wavfile.write(sys.argv[1], sr, (x * 32767).astype(np.int16))

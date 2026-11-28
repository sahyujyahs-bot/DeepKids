# python3 audio_art.py out.wav [seconds] : original generated sound for the picture-based reel (70 s)
import sys, numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 44100; T = float(sys.argv[2]) if len(sys.argv) > 2 else 70.4; n = int(sr * T); t = np.arange(n) / sr
rng = np.random.default_rng(11)
def lp(x, f): b, a = butter(2, f / (sr / 2), 'low'); return lfilter(b, a, x)
def bp(x, lo, hi): b, a = butter(2, [lo / (sr / 2), hi / (sr / 2)], 'band'); return lfilter(b, a, x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def put(x, t0, y, g=1.0):
    i = int(sr * t0)
    if 0 <= i < n:
        m = min(len(y), n - i); x[i:i + m] += y[:m] * g
def tone(f, d, att=0.01, dec=None): tt = np.arange(int(sr * d)) / sr; return np.sin(2 * np.pi * f * tt) * np.minimum(tt / att, 1) * np.exp(-tt / (dec or d / 3))
def bell(f, d=1.8): tt = np.arange(int(sr * d)) / sr; return sum(w * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / (d / (2 * m))) for m, w in ((1, 1), (2.76, .5), (5.4, .25)))
def noise(d): return rng.standard_normal(int(sr * d))
PENT = [523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.7, 1318.5]
x = lp(rng.standard_normal(n), 400) * 0.02 * (1 - 0.75 * sm(9.4, 11.5, t)) * (1 - sm(57.5, 58.5, t) * 0.0)
for k in range(0, 10): put(x, 0.4 + k, noise(0.03) * np.exp(-np.arange(int(sr * 0.03)) / (sr * 0.004)), 0.05 * (1 - sm(9.0, 10.5, 0.4 + k)))
for c in (-0.17, 2.23, 4.63, 7.03, 9.0):
    env = np.exp(-((t - c) / 0.38) ** 2) * (1 - sm(9.4, 10.6, t)); saw = ((t * 95) % 1) * 2 - 1
    x += (bp(rng.standard_normal(n), 120, 900) * 0.5 + lp(saw, 600) * 0.5) * env * (0.75 + 0.25 * np.sin(t * 2 * np.pi * 26)) * 0.16
chords = [(220, 261.6, 329.6, 392), (196, 246.9, 293.7, 392), (220, 277.2, 329.6, 440), (174.6, 220, 261.6, 349.2)]
pad = np.zeros(n); i = 0; a0 = 9.5
while a0 < 58:
    a1 = a0 + 5; w = sm(a0 - 0.8, a0 + 0.8, t) * (1 - sm(a1 - 0.8, a1 + 0.8, t)); pad += sum(np.sin(2 * np.pi * f * t + p) for p, f in enumerate(chords[i % 4])) * w; i += 1; a0 = a1
x += pad * 0.04 * sm(9.4, 11.5, t)
for tc, f in ((9.6, 880), (10.5, 1318.5), (11.2, 1760), (15.2, 1318.5), (18.7, 1760), (22.2, 1318.5), (26.4, 1760), (34.2, 1318.5), (44.2, 1760), (51.2, 1318.5), (58.3, 1760)): put(x, tc, bell(f), 0.12)
tz = 11.6
while tz < 14.0: put(x, tz, bp(noise(0.02), 2500, 6000) * np.exp(-np.arange(int(sr * 0.02)) / (sr * 0.004)), 0.5); tz += 0.15 - 0.09 * (tz - 11.6) / 2.4
for i, tp in enumerate((15.8, 16.4, 17.0, 17.6, 18.1)): put(x, tp, tone(PENT[(i * 3) % 8], 0.5, 0.005, 0.12), 0.18)
for tp in np.arange(19.0, 22.0, 0.33): put(x, tp, tone(300, 0.05, 0.002, 0.02) + 0.6 * bp(noise(0.05), 800, 3000) * np.exp(-np.arange(int(sr * 0.05)) / (sr * 0.01)), 0.22)
for i in range(14): put(x, 22.6 + i * 0.17, tone(PENT[i % 8] * (1 if i < 8 else 0.5), 0.5, 0.005, 0.2), 0.14)
x += bp(rng.standard_normal(n), 300, 4000) * np.exp(-((t - 25.2) / 0.6) ** 2) * 0.15
x += sum(np.sin(2 * np.pi * f * t) for f in (261.6, 329.6, 392, 523.25)) * 0.05 * sm(25.0, 25.8, t) * (1 - sm(26.5, 27.2, t))
x += bp(rng.standard_normal(n), 200, 1800) * 0.05 * sm(26, 27.5, t) * (1 - sm(33.5, 34.5, t)) * (0.7 + 0.3 * np.sin(t * 1.9))
for k in range(5): put(x, 28.0 + k * 1.5, tone(180 + 40 * (k % 3), 0.35, 0.05, 0.2), 0.05); put(x, 28.0 + k * 1.5, bp(noise(0.25), 500, 3000) * np.hanning(int(sr * 0.25)), 0.05)
for tp in (35.4, 37.9, 41.9): put(x, tp, tone(110, 0.15, 0.003, 0.05), 0.35)
for tp in (36.6, 40.2):
    x += bp(rng.standard_normal(n), 400, 4000) * np.exp(-((t - (tp + 0.1)) / 0.18) ** 2) * 0.16
    put(x, tp + 0.4, np.sin(2 * np.pi * (700 - 500 * np.arange(int(sr * 0.25)) / (sr * 0.25)) * np.arange(int(sr * 0.25)) / sr) * np.exp(-np.arange(int(sr * 0.25)) / (sr * 0.1)), 0.18)
for k in range(8): put(x, 42.6 + k * 0.19, bp(noise(0.04), 1000, 5000) * np.exp(-np.arange(int(sr * 0.04)) / (sr * 0.008)), 0.3)
x += lp(rng.standard_normal(n), 150) * 0.25 * np.exp(-((t - 46.2) / 1.2) ** 2) + bp(rng.standard_normal(n), 300, 3500) * 0.2 * np.exp(-((t - 46.0) / 0.4) ** 2)
x += bp(rng.standard_normal(n), 3000, 9000) * 0.05 * sm(46, 47, t) * (1 - sm(49.5, 51, t))
for k in range(10): put(x, 46.5 + k * 0.3, tone(900 + 90 * (k % 4), 0.06, 0.003, 0.02), 0.1)
x += sum(np.sin(2 * np.pi * f * t) for f in (196, 293.7, 392, 493.9)) * 0.045 * sm(51, 52.5, t) * (1 - sm(57.5, 58.8, t))
for tc, f in ((52.0, 1568), (52.5, 2093), (53.0, 2637)): put(x, tc, bell(f, 1.5), 0.07)
for k, tb in enumerate((58.4, 59.0, 59.6, 60.3)):
    for j in range(3): put(x, tb + j * 0.09, np.sin(2 * np.pi * (2800 + 600 * ((j + k) % 3)) * np.arange(int(sr * 0.08)) / sr) * np.hanning(int(sr * 0.08)), 0.05)
for k in range(15): put(x, 64.7 + k * 0.213, bp(noise(0.03), 1500, 6000) * np.exp(-np.arange(int(sr * 0.03)) / (sr * 0.006)), 0.25); put(x, 64.7 + k * 0.213, tone(1800, 0.03, 0.001, 0.008), 0.15)
put(x, 68.4, bell(1760, 2.2), 0.2)
x *= sm(0, 0.15, t) * (1 - sm(T - 0.5, T, t)); x = x / np.max(np.abs(x)) * 0.8
wavfile.write(sys.argv[1], sr, (x * 32767).astype(np.int16))

# python3 audio_reel.py out.wav [seconds] : original generated sound for the dream reel (stage 1: 0 to 27 s)
import sys, numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 44100; T = float(sys.argv[2]) if len(sys.argv) > 2 else 27.0; n = int(sr * T); t = np.arange(n) / sr
rng = np.random.default_rng(7)
def lp(x, f, o=2): b, a = butter(o, f / (sr / 2), 'low'); return lfilter(b, a, x)
def bp(x, lo, hi, o=2): b, a = butter(o, [lo / (sr / 2), hi / (sr / 2)], 'band'); return lfilter(b, a, x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def put(x, t0, y, g=1.0):
    i = int(sr * t0)
    if i < 0 or i >= n: return
    m = min(len(y), n - i); x[i:i + m] += y[:m] * g
def tone(f, d, att=0.01, dec=None):
    tt = np.arange(int(sr * d)) / sr; dec = dec or d / 3
    return np.sin(2 * np.pi * f * tt) * np.minimum(tt / att, 1) * np.exp(-tt / dec)
def bell(f, d=1.8): tt = np.arange(int(sr * d)) / sr; return sum(w * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / (d / (2 * m))) for m, w in ((1, 1), (2.76, .5), (5.4, .25)))
PENT = [523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.7, 1318.5]
x = np.zeros(n)
# real life: room tone, clock ticks, snores that fade as the dream arrives
x += lp(rng.standard_normal(n), 400) * 0.02 * (1 - 0.75 * sm(9.4, 11.5, t))
for k in range(0, 10):
    tk = np.zeros(int(sr * 0.03)); tk += rng.standard_normal(len(tk)) * np.exp(-np.arange(len(tk)) / (sr * 0.004)); put(x, 0.4 + k, tk, 0.05 * (1 - sm(9.0, 10.5, 0.4 + k)))
for c in (-0.17, 2.23, 4.63, 7.03, 9.43):
    env = np.exp(-((t - c) / 0.38) ** 2) * (1 - sm(9.4, 10.6, t)); saw = ((t * 95) % 1) * 2 - 1
    x += (bp(rng.standard_normal(n), 120, 900) * 0.5 + lp(saw, 600) * 0.5) * env * (0.75 + 0.25 * np.sin(t * 2 * np.pi * 26)) * 0.16
# dream pad (chord changes every 6 s) and bell chimes at each bleed
chords = [(220, 261.6, 329.6, 392), (196, 246.9, 293.7, 392), (220, 277.2, 329.6, 440), (174.6, 220, 261.6, 349.2)]
pad = np.zeros(n)
for i, ch in enumerate(chords):
    w = sm(9.5 + 5 * i - 0.8, 9.5 + 5 * i + 0.8, t) * (1 - sm(9.5 + 5 * (i + 1) - 0.8, 9.5 + 5 * (i + 1) + 0.8, t)) if i < 3 else sm(9.5 + 15 - 0.8, 9.5 + 15 + 0.8, t)
    pad += sum(np.sin(2 * np.pi * f * t + p) for p, f in enumerate(ch)) * w
x += pad * 0.04 * sm(9.4, 11.5, t)
for tc, f in ((9.6, 880), (10.5, 1318.5), (11.4, 1760), (17.6, 1318.5), (20.6, 1760), (23.8, 1318.5)): put(x, tc, bell(f), 0.12)
# 12-15 unzip: little zipper ticks speeding up and a soft shimmer
tz = 12.4
while tz < 14.4:
    put(x, tz, bp(rng.standard_normal(int(sr * 0.02)), 2500, 6000) * np.exp(-np.arange(int(sr * 0.02)) / (sr * 0.004)), 0.5); tz += 0.16 - 0.1 * (tz - 12.4) / 2.0
put(x, 12.6, tone(1200, 1.8, 0.4) * 0.0 + np.sin(2 * np.pi * (600 + 500 * np.arange(int(sr * 1.8)) / (sr * 1.8)) * np.arange(int(sr * 1.8)) / sr) * np.hanning(int(sr * 1.8)), 0.06)
# 15-17.5 RNA: one soft plip per letter
for i, tp in enumerate((15.3, 15.8, 16.3, 16.8, 17.2)): put(x, tp, tone(PENT[(i * 3) % 8], 0.5, 0.005, 0.12), 0.18)
# 18-20.6 ribosome: wooden clicks as codons are read, a pop when the bead goes in
for tp in np.arange(18.2, 20.5, 0.33): put(x, tp, tone(300, 0.05, 0.002, 0.02) + 0.6 * bp(rng.standard_normal(int(sr * 0.05)), 800, 3000) * np.exp(-np.arange(int(sr * 0.05)) / (sr * 0.01)), 0.22)
put(x, 19.0, tone(700, 0.2, 0.002, 0.05) * 1.0, 0.3)
# 20.6-23.5 chain: a rising note per bead
for i in range(14): put(x, 20.9 + i * 0.19, tone(PENT[i % 8] * (1 if i < 8 else 0.5), 0.5, 0.005, 0.2), 0.16)
# 24-27 fold: whoosh, then a warm chord and sparkle chimes
env = np.exp(-((t - 24.6) / 0.6) ** 2); x += bp(rng.standard_normal(n), 300, 4000) * env * 0.15
x += sum(np.sin(2 * np.pi * f * t) for f in (261.6, 329.6, 392, 523.25)) * 0.05 * sm(24.4, 25.4, t) * (1 - sm(26.6, 27.0, t))
for tc, f in ((25.6, 2093), (26.0, 2637), (26.4, 3136)): put(x, tc, bell(f, 1.2), 0.07)
x *= sm(0, 0.15, t) * (1 - sm(T - 0.2, T, t))
x = x / np.max(np.abs(x)) * 0.8
wavfile.write(sys.argv[1], sr, (x * 32767).astype(np.int16))

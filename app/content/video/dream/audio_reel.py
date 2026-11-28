# python3 audio_reel.py out.wav [seconds] : original generated sound for the dream reel (stage 1: 0 to 27 s)
import sys, numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 44100; T = float(sys.argv[2]) if len(sys.argv) > 2 else 73.0; n = int(sr * T); t = np.arange(n) / sr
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
nch = int((T - 9.5) // 5) + 1
for i in range(nch):
    ch = chords[i % 4]; a0, a1 = 9.5 + 5 * i, 9.5 + 5 * (i + 1)
    w = (sm(a0 - 0.8, a0 + 0.8, t) if i else sm(a0 - 0.8, a0 + 0.8, t)) * (1 - (sm(a1 - 0.8, a1 + 0.8, t) if i < nch - 1 else 0))
    pad += sum(np.sin(2 * np.pi * f * t + p) for p, f in enumerate(ch)) * w
x += pad * 0.04 * sm(9.4, 11.5, t)
for tc, f in ((9.6, 880), (10.5, 1318.5), (11.4, 1760), (17.6, 1318.5), (20.6, 1760), (23.8, 1318.5), (27.4, 1318.5), (38.4, 1760), (48.4, 1318.5), (56.2, 1760)): put(x, tc, bell(f), 0.12)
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
if T > 28:
    # 28-38 boat: water wash, oar creaks, a gasp when she points at the tree
    wash = bp(rng.standard_normal(n), 200, 1800) * 0.05 * sm(27.5, 29, t) * (1 - sm(38, 39.5, t)) * (0.7 + 0.3 * np.sin(t * 1.7))
    x += wash
    for k in range(5): put(x, 30.0 + k * 1.96, tone(180 + 40 * (k % 3), 0.35, 0.05, 0.2), 0.05); put(x, 30.0 + k * 1.96, tone(260, 0.2, 0.02, 0.1), 0.03)
    put(x, 35.1, np.sin(2 * np.pi * (500 + 400 * np.arange(int(sr * 0.4)) / (sr * 0.4)) * np.arange(int(sr * 0.4)) / sr) * np.hanning(int(sr * 0.4)), 0.12)
    # 40-48 numbers: a soft thump when picked up, a whoosh at each throw, boings, then clapping
    for tp in (40.5, 42.9, 45.3, 45.5): put(x, tp, tone(110, 0.15, 0.003, 0.05), 0.35)
    for tp in (41.9, 44.15, 46.45, 46.55):
        e = np.exp(-((t - (tp + 0.15)) / 0.18) ** 2); x += bp(rng.standard_normal(n), 400, 4000) * e * 0.16
    for tp in (42.2, 44.6): put(x, tp, np.sin(2 * np.pi * (700 - 500 * np.arange(int(sr * 0.25)) / (sr * 0.25)) * np.arange(int(sr * 0.25)) / sr) * np.exp(-np.arange(int(sr * 0.25)) / (sr * 0.1)), 0.18)
    for k in range(7): put(x, 47.35 + k * 0.2, bp(rng.standard_normal(int(sr * 0.04)), 1000, 5000) * np.exp(-np.arange(int(sr * 0.04)) / (sr * 0.008)), 0.3)
    # 50-57 chemistry: rumble, fizz, a big whoosh as it erupts
    x += lp(rng.standard_normal(n), 150) * 0.25 * np.exp(-((t - 51.8) / 1.2) ** 2)
    x += bp(rng.standard_normal(n), 3000, 9000) * 0.05 * sm(51.2, 52.0, t) * (1 - sm(55.5, 57, t))
    x += bp(rng.standard_normal(n), 300, 3500) * 0.2 * np.exp(-((t - 51.7) / 0.35) ** 2)
    for k in range(10): put(x, 52.2 + k * 0.3, tone(900 + 90 * (k % 4), 0.06, 0.003, 0.02), 0.1)
    # 56-63 IAm: a warm swell and a shimmer, quiet room for her voice
    x += sum(np.sin(2 * np.pi * f * t) for f in (196, 293.7, 392, 493.9)) * 0.045 * sm(56, 57.5, t) * (1 - sm(62, 63.2, t))
    for tc, f in ((57.0, 1568), (57.5, 2093), (58.0, 2637)): put(x, tc, bell(f, 1.5), 0.07)
    # 63-73 she wakes: birds, a typing click per letter, a final ping
    for k, tb0 in enumerate((63.3, 63.9, 64.4)):
        for j in range(3): put(x, tb0 + j * 0.09, np.sin(2 * np.pi * (2800 + 600 * ((j + k) % 3)) * np.arange(int(sr * 0.08)) / sr) * np.hanning(int(sr * 0.08)), 0.05)
    for k in range(15): put(x, 67.9 + k * 0.213, bp(rng.standard_normal(int(sr * 0.03)), 1500, 6000) * np.exp(-np.arange(int(sr * 0.03)) / (sr * 0.006)), 0.25); put(x, 67.9 + k * 0.213, tone(1800, 0.03, 0.001, 0.008), 0.15)
    put(x, 71.3, bell(1760, 2.2), 0.2)
x *= sm(0, 0.15, t) * (1 - sm(T - 0.4, T, t))
x = x / np.max(np.abs(x)) * 0.8
wavfile.write(sys.argv[1], sr, (x * 32767).astype(np.int16))

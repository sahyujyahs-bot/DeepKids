# python3 audio_final.py <clips_dir> out.wav : mix for the 59.6 s reel.
# clips_dir holds sleep.wav dna.wav rna.wav boat.wav num.wav wake.wav (the audio of the Gemini clips, 44.1 kHz mono).
import sys, numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
sr = 44100; T = 63.0; n = int(sr * T); t = np.arange(n) / sr; rng = np.random.default_rng(21); C = sys.argv[1]
def lp(x, f): b, a = butter(2, f / (sr / 2), 'low'); return lfilter(b, a, x)
def bp(x, lo, hi): b, a = butter(2, [lo / (sr / 2), hi / (sr / 2)], 'band'); return lfilter(b, a, x)
def sm(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def put(x, t0, y, g=1.0):
    i = int(sr * t0)
    if 0 <= i < n: m = min(len(y), n - i); x[i:i + m] += y[:m] * g
def tone(f, d, att=0.01, dec=None): tt = np.arange(int(sr * d)) / sr; return np.sin(2 * np.pi * f * tt) * np.minimum(tt / att, 1) * np.exp(-tt / (dec or d / 3))
def bell(f, d=1.8): tt = np.arange(int(sr * d)) / sr; return sum(w * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / (d / (2 * m))) for m, w in ((1, 1), (2.76, .5), (5.4, .25)))
def clip(name, a, b, dst, target=-19, fade=0.4):
    sr0, y = wavfile.read(f'{C}/{name}.wav'); y = y.astype(np.float32) / 32768; y = y[int(sr0 * a):int(sr0 * b)]
    rms = np.sqrt(np.mean(y ** 2) + 1e-9); y = y * (10 ** (target / 20) / rms); f = int(sr * fade); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); put(x, dst, y)
x = np.zeros(n, np.float32)
# real life: room tone, clock, snores
x += lp(rng.standard_normal(n), 400) * 0.02 * (1 - 0.8 * sm(5.0, 7.0, t))
for k in range(7): put(x, 0.4 + k, rng.standard_normal(int(sr * 0.03)) * np.exp(-np.arange(int(sr * 0.03)) / (sr * 0.004)), 0.05 * (1 - sm(5.0, 6.5, 0.4 + k)))
for c in (-0.17, 2.4, 4.9):
    env = np.exp(-((t - c) / 0.45) ** 2) * (1 - sm(5.6, 6.6, t)); saw = ((t * 95) % 1) * 2 - 1
    x += (bp(rng.standard_normal(n), 120, 900) * 0.5 + lp(saw, 600) * 0.5) * env * (0.75 + 0.25 * np.sin(t * 2 * np.pi * 26)) * 0.16
# the Gemini clips' own sound, evened out, under our music
for nm, a, b, d in (('dna', 0, 10.2, 6.0), ('rna', 0, 10.2, 16.0), ('boat', 0, 10.2, 26.0), ('num', 0, 9.3, 36.0), ('wake', 4.4, 10.0, 49.4)): clip(nm, a, b, d, target=-21)
# dreamy pad across the dream, chimes at each melt
chords = [(220, 261.6, 329.6, 392), (196, 246.9, 293.7, 392), (220, 277.2, 329.6, 440), (174.6, 220, 261.6, 349.2)]
pad = np.zeros(n); i = 0; a0 = 5.2
while a0 < 50:
    a1 = a0 + 5; w = sm(a0 - 0.8, a0 + 0.8, t) * (1 - sm(a1 - 0.8, a1 + 0.8, t)); pad += sum(np.sin(2 * np.pi * f * t + p) for p, f in enumerate(chords[i % 4])) * w; i += 1; a0 = a1
x += pad * 0.035 * sm(5.2, 7.0, t) * (1 - sm(48.5, 50.0, t))
for tc, f in ((5.6, 880), (6.4, 1318.5), (16.0, 1760), (26.0, 1318.5), (36.0, 1760), (49.4, 1318.5)): put(x, tc, bell(f), 0.12)
# waking: birds, then the swish, the typing clicks and the ping
for k, tb in enumerate((50.0, 50.7, 51.4, 52.1)):
    for j in range(3): put(x, tb + j * 0.09, np.sin(2 * np.pi * (2800 + 600 * ((j + k) % 3)) * np.arange(int(sr * 0.08)) / sr) * np.hanning(int(sr * 0.08)), 0.04)
x += bp(rng.standard_normal(n), 400, 5000) * np.exp(-((t - 55.3) / 0.35) ** 2) * 0.2
for k in range(15): put(x, 57.3 + k * 0.213, rng.standard_normal(int(sr * 0.03)) * np.exp(-np.arange(int(sr * 0.03)) / (sr * 0.006)), 0.25)
put(x, 61.8, bell(1760, 1.2), 0.2)
sr1, v = wavfile.read(f'{C}/iam_line.wav'); v = v.astype(np.float32) / 32768; v = v * (10 ** (-17 / 20) / (np.sqrt(np.mean(v ** 2)) + 1e-9)); put(x, 45.35, v)
x[int(sr * 45.35):int(sr * 49.9)] *= 1.0
x *= sm(0, 0.15, t) * (1 - sm(T - 0.5, T, t)); x = x / np.max(np.abs(x)) * 0.8
wavfile.write(sys.argv[2], sr, (x * 32767).astype(np.int16))

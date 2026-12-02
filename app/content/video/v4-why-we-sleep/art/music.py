# Soundtrack: a soft tanpura drone (Pa Sa Sa Sa), ocean wash under the sea scene, airy swells at the flame transitions. All synthesised here.
import numpy as np, wave
SR, D = 44100, 94.5
N = int(SR * D); t = np.arange(N) / SR; out = np.zeros(N)
rng = np.random.default_rng(3)
def pluck(f, t0, amp):
    L = int(SR * 5.5); s = int(t0 * SR)
    if s >= N: return
    tt = np.arange(min(L, N - s)) / SR; y = np.zeros(len(tt))
    form = 3 + 14 * (1 - np.exp(-tt / 1.6))  # jawari: the bright buzz sweeps up the harmonics
    for n in range(1, 24):
        a = n ** -0.85 * (1 + 1.2 * np.exp(-((n - form) ** 2) / 6)) * np.exp(-tt / (3.2 / (1 + n * .05)))
        y += a * np.sin(2 * np.pi * f * n * tt * (1 + .0007 * n) + rng.random() * 6)
    y *= np.minimum(1, tt / .01)
    out[s:s + len(tt)] += amp * y
Sa = 130.81
for k, t0 in enumerate(np.arange(0.2, D, 1.25)):
    f = [Sa * 1.5 / 2 * 2, Sa * 2, Sa * 2, Sa][k % 4] if True else 0
    pluck([196.0, 261.63, 261.63, 130.81][k % 4], t0, [.5, .42, .42, .6][k % 4])
out /= np.abs(out).max(); out *= .5
def env(a, b, fa=1.5, fb=1.5):
    return np.clip((t - a) / fa, 0, 1) * np.clip((b - t) / fb, 0, 1)
# ocean: brown noise, low-passed, slow swells
w = np.cumsum(rng.standard_normal(N)); w -= np.convolve(w, np.ones(4410) / 4410, 'same'); w /= np.abs(w).max()
ocean = w * (.6 + .4 * np.sin(2 * np.pi * t / 6.5)) * env(5.8, 20.4, 1.2, 1.0)
# lab: a cold high hum, very quiet
lab = (np.sin(2 * np.pi * 880 * t) * .3 + np.sin(2 * np.pi * 1320 * t) * .15) * env(34.0, 44.4, .8, .8) * .25
# swells into and out of the flame
sw = rng.standard_normal(N); sw = np.convolve(sw, np.ones(30) / 30, 'same'); sw /= np.abs(sw).max()
swell = sw * (env(45.4, 49.2, 3.0, .3) + env(69.4, 71.0, 1.2, .6) + env(49.2, 50.8, .05, 1.6) * .6)
tan_env = np.clip(t / 2.5, 0, 1) * np.clip((D - t) / 3, 0, 1) * (1 - .55 * env(6.0, 20.2, .8, .8)) * (1 - .6 * env(34.0, 44.4, .5, .5))
# dolphin whistles (rising and falling sweeps), soft click trains, and her breath at the surface
dol = np.zeros(N)
for t0, f0, f1, dur in [(6.2, 2600, 5200, .45), (6.75, 4800, 2900, .5), (17.2, 3000, 6200, .55), (18.0, 5600, 3400, .6), (19.1, 2800, 4600, .4)]:
    s0 = int(t0 * SR); n = int(dur * SR); tt = np.arange(n) / SR; f = f0 + (f1 - f0) * (tt / dur) + 300 * np.sin(2 * np.pi * 9 * tt)
    dol[s0:s0 + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / dur) ** 2 * .5
for t0 in np.arange(7.0, 16.5, 2.3):
    for k in range(14):
        s0 = int((t0 + k * .022) * SR); dol[s0:s0 + 60] += rng.standard_normal(60) * np.exp(-np.arange(60) / 12) * .25
br = rng.standard_normal(int(.7 * SR)); br = np.diff(br, prepend=0) * np.sin(np.pi * np.arange(len(br)) / len(br)) ** .7 * .5
s0 = int(16.7 * SR); dol[s0:s0 + len(br)] += br
# the shaker's rattle in the lab
rat = rng.standard_normal(N) * (np.sin(2 * np.pi * 30 * t) > .4) * env(34.0, 37.4, .2, .4) * .12
mix = dol * .6 + rat + out * tan_env * .55 + ocean * .5 + lab + swell * .25
mix /= np.abs(mix).max(); mix *= .5
with wave.open('music.wav', 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok')

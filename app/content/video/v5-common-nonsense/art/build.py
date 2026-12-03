# python3 art/build.py 1|2 : voices (Piper), timeline from real line lengths, sound effects, music. -> voice/tlN.json, out/mixN.wav
import json, subprocess, numpy as np, wave, sys
WHICH = sys.argv[1]; SR = 44100; V = '/tmp/tts/v/%s.onnx'; NAR = ('en_GB-alba-medium', 1.4, 1.0)
END_L = ["Common sense?", "Only until someone checks.", "What will you test?"]
S1 = [
 ('cover', None, None, ["Common sense?", "More like common nonsense.", "Five things you heard at home.", "All wrong."]),
 ('rain', ('en_GB-cori-high', 1.3, .94), "You'll catch a cold!", ["Colds come from viruses,", "passed from one person to another.", "Not from curd, ice cream or rain."]),
 ('snake', ('en_GB-alan-medium', 1.3, .95), "She loves the music.", ["She barely hears the tune.", "She is watching the pipe move,", "and guarding herself."]),
 ('shave', ('en_GB-northern_english_male-medium', 1.3, 1.0), "It grows back thicker.", ["In a test, men shaved one leg for months.", "The hair grew back no thicker.", "Stubble only feels rough,", "because its tip is cut flat."]),
 ('sugar', ('en_US-kristin-medium', 1.3, 1.0), "It's all that sugar.", ["In tests, nobody knew which children got sugar.", "Nobody could tell them apart."]),
 ('robe', ('en_GB-alan-medium', 1.25, 1.08), "Black? You'll roast!", ["A loose black robe was tested in the desert.", "Moving air carried the extra heat away.", "No hotter than white."]),
 ('end', None, None, END_L)]
S2 = [
 ('cover', None, None, ["Common sense?", "More like common nonsense.", "Seven things you learned at school.", "All wrong."]),
 ('fall', ('en_GB-cori-high', 1.3, 1.0), "Heavy things fall faster.", ["Air slows the feather.", "On the Moon, with no air,", "an astronaut dropped a hammer and a feather.", "They landed together."]),
 ('pot', ('en_GB-northern_english_male-medium', 1.3, 1.0), "It's empty.", ["It is full of air.", "Hold it under water and tip it.", "The air bubbles out."]),
 ('camel', ('en_GB-alan-medium', 1.3, .95), "Her hump is a water tank.", ["Her hump is fat, her food store.", "Her real skill is losing almost no water."]),
 ('tongue', ('en_US-kristin-medium', 1.3, .94), "Sweet here, bitter there.", ["Every part of your tongue tastes every taste.", "The map was a mistake,", "copied for years."]),
 ('brain', ('en_GB-alan-medium', 1.25, 1.08), "We use only ten percent of our brains.", ["Brain scans show every part at work,", "even in sleep."], (('en_GB-alba-medium', 1.4, 1.14), "Then why are we still stupid, teacher?")),
 ('seasons', ('en_GB-northern_english_male-medium', 1.3, .92), "Summer is when we are closer to the Sun.", ["Earth is closest to the Sun in January.", "That is winter in India!", "Earth leans.", "In June, our half leans toward the Sun.", "The tilt makes the seasons."]),
 ('senses', ('en_GB-jenny_dioco-medium', 1.3, 1.0), "We have five senses.", ["Your body has millions of tiny sensors.", "They sense gravity, heat, pain, stretch,", "even the chemicals in your blood.", "Far more than five."]),
 ('end', None, None, END_L)]
SCENES = S1 if WHICH == '1' else S2
def say(voice, txt):
    m, ls, p = voice
    subprocess.run(['python3', '-m', 'piper', '-m', V % m, '--length-scale', str(ls), '-f', '/tmp/tts/p.wav'], input=txt.encode(), check=True, capture_output=True)
    af = ('aresample=44100' if p == 1 else 'asetrate=22050*%s,aresample=44100,atempo=%.4f' % (p, 1 / p)) + ',silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-1.5,aresample=44100'
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '/tmp/tts/p.wav', '-af', af, '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
clips = []; TL = []; T = 0.0
for sc in SCENES:
    name, cv, ctxt, nar = sc[:4]; s = {'s': name, 'a': T}; t = T + (1.3 if name != 'cover' else 1.0)
    if ctxt:
        a = say(cv, ctxt); clips.append((t, a)); s['say'] = [t - .1, t + len(a) / SR + .5]; t += len(a) / SR + .25; s['mk'] = t; t += 3.2; s['calm'] = t
    else: s['mk'] = T + (2.6 if name == 'cover' else 0)
    s['nar'] = []; first = t
    for ph in nar:
        a = say(NAR, ph); clips.append((t, a)); s['nar'].append([round(t, 2), round(t + len(a) / SR, 2), ph]); t += len(a) / SR + .4
    if len(sc) > 4: a = say(*sc[4]); t += .3; clips.append((t, a)); s['kid'] = [t, t + len(a) / SR]; t += len(a) / SR + 2.0
    s['tr'] = first + .5; T = t + (1.6 if name == 'end' else .5); s['b'] = T; TL.append(s)
END = T; N = int(END * SR) + SR; voice = np.zeros(N); fx = np.zeros(N); rng = np.random.default_rng(4); tt = np.arange(N) / SR
for t0, a in clips: i = int(t0 * SR); voice[i:i + len(a)] += a[:N - i]
def put(t0, y, g=1.0):
    i = int(t0 * SR); y = y[:max(0, N - i)]; fx[i:i + len(y)] += y * g
def tone(f0, f1, d, harm=(1,), vib=0):
    x = np.arange(int(d * SR)) / SR; f = f0 + (f1 - f0) * x / d; ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * 7 * x))) / SR
    return sum(np.sin(ph * (k + 1)) * h for k, h in enumerate(harm)) * np.sin(np.pi * x / d) ** .6
def noise(d, smooth=1):
    w = rng.standard_normal(int(d * SR)); return np.convolve(w, np.ones(smooth) / smooth, 'same') if smooth > 1 else w
def swoosh(t0, d=.45, g=.35): x = np.arange(int(d * SR)) / SR; put(t0, noise(d, 14) * np.sin(np.pi * x / d) ** 2 * 3, g)
def thud(t0): x = np.arange(int(.4 * SR)) / SR; put(t0, np.sin(2 * np.pi * (90 - 60 * x) * x) * np.exp(-x * 12) * 1.2 + noise(.4, 30) * np.exp(-x * 30) * 3, .9)
def clap(t0): x = np.arange(int(.05 * SR)) / SR; put(t0, noise(.05, 3) * np.exp(-x * 90), .35)
def laugh(t0, base):  # hoo-hoo-ha-ha-ha
    for k in range(6): put(t0 + k * .15, tone(base * (1.5 if k > 1 else 1), base * (1.1 if k > 1 else 1.3), .11, (1, .6, .5, .3)), .16)
def cry(t0, base=520):  # waah, waah
    for k in range(3): put(t0 + k * .62, tone(base * (1 + .06 * k), base * .7, .5, (1, .7, .5, .35, .2), .03), .13)
def splat(t0): x = np.arange(int(.3 * SR)) / SR; put(t0, noise(.3, 40) * np.exp(-x * 14) * 6 + tone(500, 120, .3, (1, .5)) * .6, .5)
for s in TL:
    swoosh(s['a'] + .05, .5, .3); swoosh(s['tr'] - .1, .35, .2)
    if 'calm' in s:
        m = s['mk']
        for k in range(4): laugh(m + .05 + k * .7 + rng.random() * .1, 520 + 140 * (k % 3))
        for k in range(3): laugh(m + .4 + k * .8, 880 + 90 * k)
        for k in range(14): clap(m + .2 + k * .2)
        cry(m + 1.1, 380 if s['s'] in ('snake', 'shave', 'robe', 'pot', 'camel', 'brain', 'seasons') else 560)
        if s['s'] == 'fall': put(m + .6, tone(1900, 500, .55), .22); thud(m + 1.15)
        if s['s'] == 'brain': put(m + .7, tone(300, 900, .12, (1, .5)), .4); put(m + .9, tone(1500, 400, .7), .15); splat(m + 1.65)
        if s['s'] == 'camel': put(m + .9, noise(.12, 4) * np.exp(-np.arange(int(.12 * SR)) / (SR * .03)), .5)
    if 'kid' in s:
        for k in range(3): laugh(s['kid'][1] + .1 + k * .45, 560 + 150 * k)
pun = np.zeros(N); p0 = p1 = -10.0
if WHICH == '1':  # the charmer's pungi: a nasal reed tune over a drone, to the end of the scene
    sn = [s for s in TL if s['s'] == 'snake'][0]; p0 = sn['a'] + .9; p1 = sn['b'] - .3; Sa = 311.13
    seq = [0, 1, 4, 5, 7, 5, 4, 1, 0, 1, 4, 1, 0, -1, 0, 0, 7, 8, 7, 5, 4, 5, 7, 5, 4, 1, 0, 1, 0, -1, 0, 0]
    def reed(f, n):
        x = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .008 * np.sin(2 * np.pi * 6 * x))) / SR; return sum(np.sin(ph * h) * (1 / h) * (1.6 if h in (3, 4, 5) else 1) for h in range(1, 12))
    k = 0; t = p0
    while t < p1:
        n = int(.21 * SR); i = int(t * SR); pun[i:i + n] += reed(Sa * 2 ** (seq[k % len(seq)] / 12), n) * np.minimum(1, np.arange(n) / 300) * np.minimum(1, (n - np.arange(n)) / 600) * .3; t += .21; k += 1
    i0 = int(p0 * SR); i1 = int(p1 * SR); pun[i0:i1] += reed(Sa / 2, i1 - i0) * .12; pun *= np.clip((tt - p0) / .3, 0, 1) * np.clip((p1 - tt) / .8, 0, 1)
mus = np.zeros(N); scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 587.33]; mel = [0, 2, 4, 3, 5, 4, 2, 3, 0, 2, 3, 5, 6, 5, 3, 2]
for k in range(int(END / .42)):
    if k % 8 == 7: continue
    f = scale[mel[(k + (k // 16) * 3) % 16]] * (2 if k % 4 == 0 else 1); i = int(k * .42 * SR); n = int(1.2 * SR); x = np.arange(n) / SR
    mus[i:i + n] += ((np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 3 * x) * np.exp(-x * 9) + .25 * np.sin(2 * np.pi * f / 2 * x)) * np.exp(-x * 4.5) * .3)[:N - i]
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same'); dk = np.clip(env * 12, 0, 1)
mus *= 1 - np.clip((tt - p0) / .3, 0, 1) * np.clip((p1 + .5 - tt) / .5, 0, 1)
mix = voice + fx * .55 * (1 - .5 * dk) + pun * .16 * (1 - .55 * dk) + mus * .22 * (1 - .7 * dk) * np.clip(tt / 1.5, 0, 1) * np.clip((END - tt) / 2, 0, 1)
mix = mix[:int(END * SR)]; mix = mix / np.abs(mix).max() * .9
with wave.open('out/mix%s.wav' % WHICH, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix * 32767).astype(np.int16).tobytes())
json.dump({'END': round(END, 3), 'S': TL}, open('voice/tl%s.json' % WHICH, 'w'), indent=0); print('END', round(END, 1), [(s['s'], round(s['mk'], 1)) for s in TL])

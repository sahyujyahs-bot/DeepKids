# Video 1: makes every voice line (Piper), lays out the timeline from the real line lengths, mixes sound. Output: voice/tl2.json, out/mix2.wav
import json, subprocess, numpy as np, wave
SR = 44100; V = '/tmp/tts/v/%s.onnx'
NAR = ('en_GB-alba-medium', 1.4, 1.0)
SCENES = [
 ('cover', None, None, ["Common sense?", "More like common nonsense.", "Seven things you learned at school.", "All wrong."]),
 ('fall', ('en_GB-cori-high', 1.3, 1.0), "Heavy things fall faster.", ["Air slows the feather.", "On the Moon, with no air,", "an astronaut dropped a hammer and a feather.", "They landed together."]),
 ('pot', ('en_GB-northern_english_male-medium', 1.3, 1.0), "It's empty.", ["It is full of air.", "Push a glass upside down into water.", "The inside stays dry."]),
 ('camel', ('en_GB-alan-medium', 1.3, .95), "Her hump is a water tank.", ["Her hump is fat, her food store.", "Her real skill is losing almost no water."]),
 ('tongue', ('en_US-kristin-medium', 1.3, .94), "Sweet here, bitter there.", ["Every part of your tongue tastes every taste.", "The map was a mistake,", "copied for years."]),
 ('brain', ('en_GB-alan-medium', 1.25, 1.08), "We use only ten percent of our brains.", ["Brain scans show every part at work,", "even in sleep."]),
 ('seasons', ('en_GB-northern_english_male-medium', 1.3, .92), "Summer is when we are closer to the Sun.", ["Earth is closest to the Sun in January.", "That is winter in India!", "Earth leans.", "In June, our half leans toward the Sun.", "The tilt makes the seasons."]),
 ('senses', ('en_GB-jenny_dioco-medium', 1.3, 1.0), "We have five senses.", ["Stand on one leg with your eyes shut.", "That is balance.", "You also sense heat, cold and pain,", "and where your own limbs are.", "Scientists count at least nine senses."]),
 ('end', None, None, ["Common nonsense.", "Until somebody checks.", "What will you test?"]),
]
def say(voice, txt):
    m, ls, p = voice
    subprocess.run(['python3', '-m', 'piper', '-m', V % m, '--length-scale', str(ls), '-f', '/tmp/tts/p.wav'], input=txt.encode(), check=True, capture_output=True)
    af = ('aresample=44100' if p == 1 else 'asetrate=22050*%s,aresample=44100,atempo=%.4f' % (p, 1 / p)) + ',silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-1.5,aresample=44100'
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '/tmp/tts/p.wav', '-af', af, '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    return a
clips = []; TL = []; T = 0.0
for name, cv, ctxt, nar in SCENES:
    s = {'s': name, 'a': T}; t = T + (1.3 if name != 'cover' else 1.0)
    if ctxt:
        a = say(cv, ctxt); clips.append((t, a, 1.0)); s['say'] = [t - .1, t + len(a) / SR + .5]; t += len(a) / SR + .25
        s['mk'] = t; t += 2.9; s['calm'] = t
    else: s['mk'] = T + (2.6 if name == 'cover' else 0)
    s['nar'] = []; first = t
    for ph in nar:
        a = say(NAR, ph); clips.append((t, a, 1.0)); s['nar'].append([round(t, 2), round(t + len(a) / SR, 2), ph]); t += len(a) / SR + .4
    s['tr'] = first + .5; T = t + (1.6 if name == 'end' else .5); s['b'] = T; TL.append(s)
END = T; N = int(END * SR) + SR; voice = np.zeros(N); fx = np.zeros(N); rng = np.random.default_rng(4); tt = np.arange(N) / SR
for t0, a, g in clips: i = int(t0 * SR); voice[i:i + len(a)] += a[:N - i] * g
def chirp(t0, f0, f1, d, g=.3):
    i = int(t0 * SR); n = int(d * SR); x = np.arange(n) / SR; f = f0 + (f1 - f0) * x / d; fx[i:i + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * x / d) ** 2 * g * (1 + .5 * np.sin(2 * np.pi * 30 * x))
for s in TL:
    i = int((s['a'] + .15) * SR); n = int(.5 * SR); w = rng.standard_normal(n); w = np.convolve(w, np.ones(8) / 8, 'same'); fx[i:i + n] += w * np.exp(-np.arange(n) / (SR * .12)) * .5  # paper unfolding
    if 'calm' in s:  # the troop: quick ooh-ooh-aah chatter
        for k in range(19): chirp(s['mk'] + k * .14 + rng.random() * .03, 500 + rng.random() * 500, 900 + rng.random() * 900, .11, .22)
        for k in range(7): chirp(s['mk'] + .15 + k * .36, 1400, 700, .2, .14)
        for k in range(3): chirp(s['mk'] + .5 + k * .55, 330 - k * 40, 250 - k * 40, .5, .25)  # a sad wah-wah for the human
# music: a light kalimba-like tune, pentatonic, quiet
mus = np.zeros(N); scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 587.33]; mel = [0, 2, 4, 3, 5, 4, 2, 3, 0, 2, 3, 5, 6, 5, 3, 2]
for k in range(int(END / .42)):
    if k % 8 == 7: continue
    f = scale[mel[(k + (k // 16) * 3) % 16]] * (2 if k % 4 == 0 else 1); i = int(k * .42 * SR); n = int(1.2 * SR); x = np.arange(n) / SR
    mus[i:i + n] += (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 3 * x) * np.exp(-x * 9) + .25 * np.sin(2 * np.pi * f / 2 * x)) [:N - i] * np.exp(-x * 4.5)[:N - i] * .3
pun = np.zeros(N); p0 = p1 = -10.0
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same'); duck = 1 - .7 * np.clip(env * 12, 0, 1)
mus *= 1 - np.clip((tt - p0) / .3, 0, 1) * np.clip((p1 + .5 - tt) / .5, 0, 1)
mix = voice + fx * .5 + pun * .16 * (1 - .55 * np.clip(env * 12, 0, 1)) + mus * .22 * duck * np.clip(tt / 1.5, 0, 1) * np.clip((END - tt) / 2, 0, 1)
mix = mix[:int(END * SR)]; mix = mix / np.abs(mix).max() * .9
with wave.open('out/mix2.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix * 32767).astype(np.int16).tobytes())
json.dump({'END': round(END, 3), 'S': TL}, open('voice/tl2.json', 'w'), indent=0); print('END', END); [print(s['s'], round(s['a'], 1), round(s['b'], 1)) for s in TL]

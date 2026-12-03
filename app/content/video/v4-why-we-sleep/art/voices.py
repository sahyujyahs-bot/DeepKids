# Each phrase is spoken separately, then joined with short pauses: exact phrase times for the speech bubbles.
import json, subprocess, numpy as np, wave, sys
P = json.load(open('phrases.json')); GAP = 0.45; SR = 44100; out = {}
def run(*a): subprocess.run(a, check=True, capture_output=True)
for k, v in P.items():
    pcs, t = [], 0.0; spans = []
    for i, (show, say) in enumerate(v['p']):
        subprocess.run(['python3', '-m', 'piper', '-m', '/tmp/tts/v/%s.onnx' % v['voice'], '--length-scale', str(v['ls']), '-f', '/tmp/tts/p.wav'], input=say.encode(), check=True, capture_output=True)
        p = v['pitch']; af = 'aresample=44100' if p == 1 else 'asetrate=22050*%s,aresample=44100,atempo=%.4f' % (p, 1 / p)
        run('ffmpeg', '-y', '-i', '/tmp/tts/p.wav', '-af', af + ',silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ac', '1', '-ar', '44100', '-f', 's16le', '/tmp/tts/p.raw')
        a = np.fromfile('/tmp/tts/p.raw', dtype=np.int16).astype(np.float32)
        spans.append([round(t, 2), round(t + len(a) / SR, 2), show]); pcs += [a, np.zeros(int(GAP * SR), np.float32)]; t += len(a) / SR + GAP
    a = np.concatenate(pcs[:-1]); a = a / np.abs(a).max() * 0.9 * 32767
    with wave.open('raw_%s.wav' % k, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(a.astype(np.int16).tobytes())
    run('ffmpeg', '-y', '-i', 'raw_%s.wav' % k, '-af', 'highpass=f=80,loudnorm=I=-16:TP=-1.5', '-ar', '44100', '%s.wav' % k)
    out[k] = spans; print(k, round(t - GAP, 2))
json.dump(out, open('spans.json', 'w'), indent=0)

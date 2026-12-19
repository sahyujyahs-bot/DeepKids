"""Writes assets/chime.wav (a rising bell arpeggio, for celebrations) and assets/pop.wav (a confetti pop). Made from sine waves, so they are ours."""
import math, random, struct, wave, os
R = 44100
def save(name, samples):
    m = max(abs(s) for s in samples) or 1
    with wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", name), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
        w.writeframes(b"".join(struct.pack("<h", int(32000 * s / m)) for s in samples))
def bell(f, t0, dur, buf, amp=1.0):
    for i in range(int(dur * R)):
        t = i / R; env = math.exp(-t * 4.2) * min(1, t * 400)
        v = math.sin(2*math.pi*f*t) + 0.35*math.sin(2*math.pi*2*f*t) + 0.18*math.sin(2*math.pi*3.01*f*t)
        j = int(t0 * R) + i
        if j < len(buf): buf[j] += amp * env * v
buf = [0.0] * int(1.9 * R)
for k, (f, t) in enumerate([(523.25, 0), (659.25, .09), (783.99, .18), (1046.5, .27), (1318.5, .38)]): bell(f, t, 1.4, buf, 1.0 if k < 4 else 0.7)
save("chime.wav", buf)
random.seed(4); buf = [0.0] * int(0.28 * R); lp = 0
for i in range(len(buf)):
    t = i / R; lp += 0.35 * (random.uniform(-1, 1) - lp)
    buf[i] = math.exp(-t * 22) * (lp * 0.9 + 0.7 * math.sin(2*math.pi*(700 - 1800*t) * t))
save("pop.wav", buf)

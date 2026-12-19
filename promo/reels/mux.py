"""Puts the spoken lines and the sound effects on the recorded video at the times make_streams.js noted.
   python3 mux.py <recording folder> <voice folder> <output .mp4>"""
import json, subprocess, glob, sys, os
rec, voice, out = sys.argv[1:4]
here = os.path.dirname(os.path.abspath(__file__))
tl = json.load(open(rec + "/timeline.json")); start = float(open(rec + "/streams.start").read())
VOL = {"swoosh": 0.45, "click": 0.5, "flip": 0.25, "chime": 0.4, "pop": 0.5}
ins, fl, lab = [], [], []
def add(path, t, vol):
    i = len(lab); ms = int(max(t, 0) * 1000)
    ins.extend(["-i", path]); fl.append(f"[{i+1}:a]volume={vol},adelay={ms}|{ms}[a{i}]"); lab.append(f"[a{i}]")
for k, t in tl["voice"].items(): add(f"{voice}/{k}.wav", t, 1.0)
for name, t in tl["sfx"]: add(f"{here}/assets/{name}.wav", t, VOL[name])
f = ";".join(fl) + ";" + "".join(lab) + f"amix=inputs={len(lab)}:normalize=0,alimiter=limit=0.95[a]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(start), "-i", glob.glob(rec + "/page@*.webm")[0]] + ins +
    ["-filter_complex", f, "-map", "0:v", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "23", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)

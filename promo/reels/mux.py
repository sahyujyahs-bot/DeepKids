"""Puts the spoken lines on the recorded video at the times make_streams.js noted.
   python3 mux.py <recording folder> <voice folder> <output .mp4>"""
import json, subprocess, glob, sys
rec, voice, out = sys.argv[1:4]
m = json.load(open(rec + "/timeline.json")); start = float(open(rec + "/streams.start").read())
ins, fl, lab = [], [], []
for i, (k, t) in enumerate(m.items()):
    ins += ["-i", f"{voice}/{k}.wav"]; fl.append(f"[{i+1}:a]adelay={int(t*1000)}|{int(t*1000)}[a{i}]"); lab.append(f"[a{i}]")
f = ";".join(fl) + ";" + "".join(lab) + f"amix=inputs={len(lab)}:normalize=0[a]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(start), "-i", glob.glob(rec + "/page@*.webm")[0]] + ins +
    ["-filter_complex", f, "-map", "0:v", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)

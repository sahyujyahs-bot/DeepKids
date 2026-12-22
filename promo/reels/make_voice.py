"""Speaks each line of voice.json with Piper (voice en_GB-cori-high) into <out>/<key>.wav and writes <out>/durations.json.
   python3 make_voice.py <folder holding en_GB-cori-high.onnx> <out folder> [lines .json, default voice.json]"""
import json, subprocess, sys, os
model, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
lines, durs = json.load(open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice.json"))), {}
for k, text in lines.items():
    w = os.path.join(out, k + ".wav")
    subprocess.run([sys.executable, "-m", "piper", "-m", os.path.join(model, "en_GB-cori-high.onnx"), "-f", w], input=text.encode(), check=True, capture_output=True)
    durs[k] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", w]))
json.dump(durs, open(os.path.join(out, "durations.json"), "w"), indent=1)
print(durs)

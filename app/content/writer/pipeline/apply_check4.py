"""Fourth fact check of the science units (11 Dec 2026): apply the edits.
Save as app/content/writer/pipeline/apply_check4.py and the bundle as app/content/writer/pipeline/patch/check4_all.json, then:
    python3 app/content/writer/pipeline/apply_check4.py app/content/writer/pipeline/patch/check4_all.json [--decisions]
The bundle is {unit-id: {"unit": id, "ops": [...], "decisions": [...]}}; a single-unit patch file also works.
Ops:  replace {"path","old","new"}: old must occur exactly once in the current value, else that unit is left unchanged
      set {"path","value"}            append_text {"path","text"}
"decisions" ops (founder's choice) run only with --decisions.
Each unit is checked with app/build/validate_unit.py and restored if the check fails; its .md is rewritten with unit_to_md.py."""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
data = json.load(open(sys.argv[1])); DEC = "--decisions" in sys.argv
patches = [data] if "unit" in data else list(data.values())
def apply(p):
    f = ROOT / "app/content/units/sci" / (p["unit"] + ".json")
    raw = f.read_text(); u = json.loads(raw)
    def parent(path):
        *head, last = path.split("."); x = u
        for k in head: x = x[int(k)] if isinstance(x, list) else x[k]
        return x, (int(last) if isinstance(x, list) else last)
    try:
        for op in list(p["ops"]) + (list(p.get("decisions", [])) if DEC else []):
            par, k = parent(op["path"])
            if op["op"] == "replace":
                n = par[k].count(op["old"])
                if n != 1: raise ValueError(f"{op['path']}: expected text found {n} times (unit changed since the check?): {op['old'][:80]}")
                par[k] = par[k].replace(op["old"], op["new"])
            elif op["op"] == "set": par[k] = op["value"]
            elif op["op"] == "append_text": par[k] = par[k].rstrip() + op["text"]
            else: raise ValueError("unknown op " + op["op"])
    except Exception as e:
        return f"{p['unit']}: PATCH FAILED, unit not changed: {e}"
    f.write_text(json.dumps(u, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
    r = subprocess.run([sys.executable, str(ROOT / "app/build/validate_unit.py"), str(f)], capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if ": OK" not in out:
        f.write_text(raw); return f"{p['unit']}: CHECKER FAILED, unit restored:\n{out[:1500]}"
    subprocess.run([sys.executable, str(ROOT / "app/build/unit_to_md.py"), str(f), str(f)[:-5] + ".md"])
    return None
fails = [m for m in (apply(p) for p in patches) if m]
print(f"{len(patches) - len(fails)} of {len(patches)} units applied")
for m in fails: print(m)
sys.exit(1 if fails else 0)
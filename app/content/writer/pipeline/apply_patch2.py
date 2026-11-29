"""python3 apply_patch2.py <patch.json> : applies a unit patch, runs the unit checker, restores the unit if it fails.
Patch: {"unit": id, "ops": [ {"op":"insert","list":"explanations","after":3,"item":{...}},   (after = index to insert after, -1 = at start, "end" = at the end; list can be a path like worksheets.0.items)
        {"op":"append_text","path":"explanations.3.description","text":" More words."},
        {"op":"set","path":"explanations.3.status","value":"defined"} ],
 "dropped":[{"point":"...","why":"already in explanations.4"}], "leftover":[{"point":"...","why":"..."}] }"""
import json, subprocess, sys, shutil
U = "/home/user/DeepKids/app/content/units/sci/"
FLOW = ("experiments", "activities", "projects", "challenges", "games")
p = json.load(open(sys.argv[1])); f = U + p["unit"] + ".json"; raw = open(f).read(); u = json.loads(raw)
def walk(x, path):
    if path == "": return x
    for k in path.split("."): x = x[int(k)] if isinstance(x, list) else x[k]
    return x
try:
    for op in p["ops"]:
        if op["op"] == "insert":
            lst = walk(u, op["list"]); a = op["after"]; at = len(lst) if a == "end" else a + 1
            lst.insert(at, op["item"])
            if op["list"] in FLOW and op["item"].get("id") not in u["plan"]["default_order"]:
                order = u["plan"]["default_order"]; last = max((i for i, o in enumerate(order) if any(o == x["id"] for k in FLOW for x in u.get(k, []))), default=len(order) - 1)
                order.insert(last + 1, op["item"]["id"])
        elif op["op"] == "append_text":
            *head, last = op["path"].split("."); par = walk(u, ".".join(head)); k = int(last) if isinstance(par, list) else last
            par[k] = par[k].rstrip() + op["text"]
        elif op["op"] == "set":
            *head, last = op["path"].split("."); par = walk(u, ".".join(head)); k = int(last) if isinstance(par, list) else last
            par[k] = op["value"]
        else: raise ValueError("unknown op " + op["op"])
except Exception as e:
    print("PATCH FAILED (unit not changed):", repr(e)); sys.exit(1)
open(f, "w").write(json.dumps(u, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
r = subprocess.run(["python3", "/home/user/DeepKids/app/build/validate_unit.py", f], capture_output=True, text=True)
out = (r.stdout + r.stderr).strip()
if ": OK" not in out:
    open(f, "w").write(raw); print("CHECKER FAILED, unit restored. Fix the patch and run again:\n" + out[:2500]); sys.exit(2)
subprocess.run(["python3", "/home/user/DeepKids/app/build/unit_to_md.py", f, f[:-5] + ".md"])
print(out[:1500]); print("APPLIED")

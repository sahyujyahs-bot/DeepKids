"""Prints a compact working packet for one board chapter: its parts, what each part holds, and the depth in the DeepKids
units linked to it. Used to convert a chapter to the one-page format (content/writer/CHAPTER_BRIEF.md).
Usage: python3 chapter_packet.py <path to chapter json>"""
import json, os, sys, glob

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def unit_ids(key):
    d = json.load(open(os.path.join(ROOT, "build", "data.json")))
    for i in d["items"]:
        if i["k"] == key:
            return [u["id"] for u in (i.get("c") or {}).get("units", [])]
    return []


def unit_depth(uid):
    f = glob.glob(os.path.join(ROOT, "content", "units", "*", uid + ".json"))
    if not f:
        return ""
    u = json.load(open(f[0]))
    out = [f"## UNIT {uid}: {u.get('title')}"]
    r = (u.get("roots") or {}).get("deep_truth") or {}
    if r.get("truth"):
        out.append("TRUTH: " + r["truth"])
    for c in u.get("challenging", []):
        out.append(f"VIEW [{c.get('status')}] {c.get('claim')} ({c.get('who')}) FOR: {c.get('for')} AGAINST: {c.get('against')}")
    for b in u.get("big_questions", []):
        out.append(f"QUESTION [{b.get('kind')}] {b.get('q')} HINT: {b.get('hint')}")
    for o in u.get("open_questions", []):
        out.append(f"OPEN {o.get('q')} WHY OPEN: {o.get('why_open')}")
    for q in u.get("ask_kids", []):
        out.append("ASK " + q)
    for e in u.get("experiments", [])[:4]:
        out.append(f"UNIT EXPERIMENT {e.get('title')}: {e.get('question')}")
    return "\n".join(out)


def main(path):
    p = json.load(open(path))
    print(f"# {p['key']} · {p['title']} · {p['source']}")
    print("SUMMARY:", p["summary"])
    print("GOALS:", " | ".join(p["goals"]))
    for d in p["days"]:
        print(f"\n## PART {d['n']}: {d['title']} — {d['goal']}")
        for s in d["steps"]:
            print(f"- [{s['kind']}, {s['mins']} min{', ref ' + s['ref'] if s.get('ref') else ''}] {s['title']}: {s['do']}")
    for g, lab in (("worksheets", "WORKSHEET"), ("experiments", "EXPERIMENT"), ("activities", "ACTIVITY")):
        for x in p[g]:
            print(f"\n{lab} {x['id']} (part {x.get('day')}): {x['title']}" + (f" — why: {x['why']}" if x.get("why") else ""))
    for v in p["voices"]:
        print(f"\nVOICE {v['id']} (part {v.get('day')}): {v['who']} — {v['idea']} STATUS {v['status']} ASK: {v['ask']}")
    for uid in unit_ids(p["key"]):
        print("\n" + unit_depth(uid))


if __name__ == "__main__":
    main(sys.argv[1])

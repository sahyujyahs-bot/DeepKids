"""What a child meets on a unit's main flow, and nothing else: python3 app/build/question_packet.py <unit id>...
For writing and checking the big question (intro.again) and the idea a true answer holds (intro.answer). See REVIEW_BRIEF.md test I."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
parts = json.load(open(f"{ROOT}/app/build/data.json"))["units"]
SKIP = {"art", "img", "src", "credit", "url", "id", "tier", "mins", "days", "qty", "buy", "materials", "safety", "schedule", "record", "results_table", "setup", "printables", "crop", "ar", "a", "t", "parent", "status", "say", "links", "adult", "sims", "more"}
def text(x, k=""):
    if isinstance(x, dict): return " ".join(filter(None, (text(v, q) for q, v in x.items() if q not in SKIP)))
    if isinstance(x, list): return " ".join(filter(None, (text(v, k) for v in x)))
    return x if isinstance(x, str) else ""
for uid in sys.argv[1:]:
    u = json.load(open(f"{ROOT}/app/content/units/{uid.split('.')[0]}/{uid}.json"))
    print(f"\n\n# {uid} | {u['title']} | level {uid[-1]}, about age {int(uid[-1]) + 5}\nSUMMARY: {u['summary']['text']}\nOPENING NOW, hook: {u['intro']['hook']}\nOPENING NOW, text: {u['intro']['text']}\nBY THE END: {' | '.join(u['outcomes'])}\n\nTHE MAIN FLOW:")
    for p in parts[uid]["parts"]:
        pid, title, kind, tier = p[0], p[1], p[2], p[10]
        if tier == "opt" or kind in ("intro", "quiz", "worksheets", "videos", "sims", "terms", "song", "buy", "links", "jokes"): continue
        if kind == "explanations":
            for e in u["explanations"]:
                if e.get("tier") == "opt": continue
                print(f"[core idea, {e['status']}] {e['concept']}: {e.get('definition') or ''} {e.get('description') or ''}" + "".join(f" ({v['who']}: {v.get('explanation', '')})" for v in e.get("perspectives", [])))
        else:
            src = next((x for x in u.get(kind, []) if isinstance(x, dict) and x.get("id") == pid), None) or u.get(kind)
            print(f"[{kind}] {title}: {text(src)[:2600]}")
    print("QUIZ (for the level): " + " | ".join(str(q.get("p") or q.get("q") or "") for q in u["quiz"][:6]))
    print("CLAIMS THE UNIT WEIGHS: " + " | ".join(f"{c['claim']} [{c.get('status')}]" for c in u.get("challenging", [])))

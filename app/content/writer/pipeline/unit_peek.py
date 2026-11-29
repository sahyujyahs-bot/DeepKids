"""python3 unit_peek.py digest <unit id>   -> compact map of the unit
   python3 unit_peek.py show <unit id> <path> -> print one part in full, e.g. explanations.3 or worksheets.0.items.2 or quiz or story"""
import json, sys
U = "/home/user/DeepKids/app/content/units/sci/"
def load(i): return json.load(open(U + i + ".json"))
def get(x, p):
    for k in p.split("."):
        x = x[int(k)] if isinstance(x, list) else x[k]
    return x
if sys.argv[1] == "digest":
    u = load(sys.argv[2]); o = [f"{u['id']} | {u['title']} | level {u['level']}", "SUMMARY: " + u["summary"]["text"][:260], "EXPLANATIONS (list 'explanations', shown in this order):"]
    for i, e in enumerate(u["explanations"]): o.append(f"  {i}. {e['concept']} [{e.get('status','')}] {e.get('definition','')[:110]}")
    o.append("TERMS (list 'terms'): " + "; ".join(t["term"] for t in u["terms"]))
    o.append("QUIZ (list 'quiz'):")
    for i, q in enumerate(u["quiz"]): o.append(f"  {i}. {q['t']} o{q.get('outcome')}: {q['p'][:90]}")
    o.append("OUTCOMES: " + " | ".join(f"{i}:{x if isinstance(x,str) else x.get('text','')[:60]}" for i, x in enumerate(u.get("outcomes", []))))
    for wi, w in enumerate(u.get("worksheets", [])):
        o.append(f"WORKSHEET worksheets.{wi} {w['id']} '{w['title']}' tier={w.get('tier')} items={len(w['items'])}")
        for ii, it in enumerate(w["items"]): o.append(f"   {ii}. {it['t']}: {it['p'][:80]}")
    for k in ("experiments", "activities", "projects", "challenges", "games"):
        for xi, x in enumerate(u.get(k, [])): o.append(f"{k}.{xi} {x['id']}: {x.get('title','')}")
    o.append(f"OTHER LISTS: spotted {len(u.get('spotted',[]))}, big_questions {len(u.get('big_questions',[]))}, jokes {len(u.get('jokes',[]))}, applications {len(u.get('applications',[]))}, challenging {len(u.get('challenging',[]))}, more_stories {len(u.get('more_stories',[]))}")
    print("\n".join(o))
else:
    print(json.dumps(get(load(sys.argv[2]), sys.argv[3]), ensure_ascii=False, indent=1))

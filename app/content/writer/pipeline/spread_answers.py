"""Spreads the correct answer of every multiple-choice question (quiz, worksheet items, in-step checks) over all positions.
The correct option moves to a position fixed by a hash of the question, the other options keep their order, so rerunning changes nothing.
Skips questions whose options or explanation depend on order ('all of the above', 'the first meal') or whose options are all numbers.
python3 spread_answers.py [--apply] [unit ids to leave alone...]"""
import glob, hashlib, json, re, sys, collections
U = "/home/user/DeepKids/app/content/units/sci/"
ORD = re.compile(r"\b(all of the|none of the|both of|both are|above|below|the first (one|option|answer|choice)|the (second|third|fourth|last) (one|option|answer|choice)|option [a-d])\b|^[a-d]\)", re.I)
WHY = re.compile(r"\b(the )?(first|second|third|fourth|last|1st|2nd|3rd|4th) (one|option|answer|choice|meal|plate|picture|drawing|set|box|item|card|pair|group|line|sentence|story|plan|pile|jar|glass|cup|bottle|boy|girl|child|person|way|method|food|drink|bowl|bag|tray|path|route|side|set-up|setup|test|try|row|column|shelf|cart|bus|car|train|animal|plant|tree|seed|toy|game|trick|kind|type|thing)\b", re.I)
NUM = re.compile(r"^[\s\d.,/:%+\-–×x°a-zA-Z]{0,14}$")
def numeric(opts): return all(re.fullmatch(r"[\s\d.,/:%+\-–]+\s*[A-Za-zµ°%²³ ]{0,10}", o) for o in opts)
def spread(q, optkey, stats):
    opts = q.get(optkey)
    if not opts or not isinstance(q.get("a"), int) or q["a"] >= len(opts): return False
    n = len(opts)
    if any(ORD.search(o) for o in opts) or WHY.search(q.get("why", "") or "") or numeric(opts): stats["skip"] += 1; return False
    t = int(hashlib.md5(q["p"].encode() if "p" in q else q["q"].encode()).hexdigest(), 16) % n
    if t == q["a"]: stats["same"] += 1; return False
    right = opts[q["a"]]; rest = [o for i, o in enumerate(opts) if i != q["a"]]; rest.insert(t, right)
    q[optkey] = rest; q["a"] = t; stats["moved"] += 1; return True
apply = "--apply" in sys.argv; leave = {a for a in sys.argv[1:] if not a.startswith("--")}
stats = collections.Counter(); dist = collections.Counter(); changed = []
for f in sorted(glob.glob(U + "sci.*.json")):
    if f.endswith((".art.json", ".photos.json", ".models.json")): continue
    raw = open(f).read()
    try: u = json.loads(raw)
    except Exception: continue
    if not isinstance(u, dict) or "quiz" not in u or u["id"] in leave: continue
    ch = False
    for q in u["quiz"]:
        if q.get("t") == "mcq": ch |= spread(q, "opts", stats)
    for w in u.get("worksheets", []):
        for i in w["items"]:
            if i.get("t") == "mcq": ch |= spread(i, "opts", stats)
    for k in ("experiments", "activities", "projects", "challenges", "games"):
        for x in u.get(k, []):
            for st in x.get("flow", []):
                c = st.get("check")
                if c and "options" in c: ch |= spread(c, "options", stats)
    for q in u["quiz"]:
        if q.get("t") == "mcq": dist[q["a"]] += 1
    if ch:
        changed.append(u["id"])
        if apply: open(f, "w").write(json.dumps(u, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
print(dict(stats), "units changed", len(changed), "quiz answer positions after:", sorted(dist.items()))
if apply: open("/home/user/DeepKids/app/content/writer/pipeline/spread-changed.txt", "w").write("\n".join(changed))

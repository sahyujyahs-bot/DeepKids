"""Picks, for each unit, the curated library resources (app/resources) that are strictly about the unit's topic,
and writes app/content/curated/from-library.json, which build.py adds to the unit's "Try these and go see" card.
A resource is picked only when (1) its concept is the one hand-checked for the unit's subtopic
(content/curated/_unit_concepts.json), (2) it names at least two of the subtopic's own words in its title or
description, (3) it is free, and (4) its ages reach the unit's level. At most 6 per unit.
Run after make_data.py: python3 app/build/curate_unit_resources.py"""
import glob, json, os, re
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP = set("a an and of the in on is are for to with how why what our us we from at by it its around about part my your very can do does did be this that things thing kids child children learn make use using".split())
KIND = {"worksheet": "worksheet to print", "experiment": "experiment", "activity": "activity", "video": "video", "sim": "simulation",
        "lesson": "lesson", "reading": "reading", "game": "game", "citizen-science": "real science project"}
ORDER = list(KIND)
def stem(w):
    w = w.lower()
    if w.endswith("ies") and len(w) > 4: return w[:-3] + "y"
    if w.endswith("es") and len(w) > 4: return w[:-2]
    if w.endswith("s") and len(w) > 3: return w[:-1]
    return w
toks = lambda s: {stem(w) for w in re.findall(r"[A-Za-z]+", s) if w.lower() not in STOP and len(w) > 2}
subs = {s["id"][4:-3]: s for s in json.load(open(os.path.join(APP, "content", "curriculum", "sci.json")))["subtopic_levels"]}
concept_of = json.load(open(os.path.join(APP, "content", "curated", "_unit_concepts.json")))["subtopics"]
library = []
for f in sorted(glob.glob(os.path.join(APP, "resources", "*.json"))):
    if os.path.basename(f) not in ("concepts.json", "gaps.json"): library += [r for r in json.load(open(f)) if isinstance(r, dict) and r.get("concepts")]
units = {}
for f in sorted(glob.glob(os.path.join(APP, "content", "units", "sci", "*.json"))):
    if f.endswith((".art.json", ".photos.json", ".models.json")): continue
    uid = os.path.basename(f)[:-5]; sub, level = uid[4:-3], int(uid[-1])
    if sub not in concept_of: continue
    N = toks(subs[sub]["name"]); seen = set(); L = []
    for r in library:
        if concept_of[sub] not in r["concepts"] or r["access"] == "paid" or r["url"] in seen: continue
        if not (r["ages"][0] <= level + 6 and r["ages"][1] >= level + 5): continue
        hit = len(N & toks(r["title"] + " " + r["desc"]))
        if hit >= 2: L.append((ORDER.index(r["type"]) if r["type"] in ORDER else 99, -hit, r)); seen.add(r["url"])
    L = [x for x in sorted(L, key=lambda x: x[:2]) if x[2]["type"] in KIND][:6]
    if L: units[uid] = [{"title": r["title"], "url": r["url"], "kind": KIND[r["type"]], "why": r["desc"] + (" " + r["how"] if r.get("how") else "") + " From " + r["source"] + "."} for _, _, r in L]
json.dump({"units": units}, open(os.path.join(APP, "content", "curated", "from-library.json"), "w"), ensure_ascii=False, indent=1)
print(len(units), "units,", sum(map(len, units.values())), "resources")

"""Picks, for each unit, resources we already hold that are strictly about the unit's topic, and writes
app/content/curated/from-library.json and from-chapters.json. build.py adds them to the unit: videos with a known length
join its "More to watch" players, everything else its "Try these and go see" card.
From the library (app/resources): the resource's concept is the one hand-checked for the unit's subtopic
(content/curated/_unit_concepts.json), it names at least two of the subtopic's own words in its title or description, it is
free, and its ages reach the unit's level. At most 6 per unit.
From board chapters (videos, free worksheets and links already attached to the chapters the unit's subtopic covers): the
chapter's class is within one of the unit's level, and the resource names the subtopic's own words (all of them when the
subtopic name has one or two, otherwise two). At most 5 per unit.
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
json.dump({"units": {k: {"links": v} for k, v in units.items()}}, open(os.path.join(APP, "content", "curated", "from-library.json"), "w"), ensure_ascii=False, indent=1)
print("library:", len(units), "units,", sum(map(len, units.values())), "resources")

# from the chapters a unit's subtopic covers
items = {i["k"]: i for i in json.load(open(os.path.join(APP, "build", "data.json")))["items"]}
def chapter_key(b):
    m = re.match(r"([NCO])(\d)-(\d+)", b)
    return f"{ {'N': 'ncert', 'C': 'cam', 'O': 'nios'}[m[1]]}|sci|{m[2]}|{m[3]}" if m else None
WORDS = STOP | set("video worksheet worksheets activity activities lesson science students class grade".split())
ctoks = lambda s: {stem(w) for w in re.findall(r"[A-Za-z]+", s) if w.lower() not in WORDS and len(w) > 2}
chap = {}
for f in sorted(glob.glob(os.path.join(APP, "content", "units", "sci", "*.json"))):
    if f.endswith((".art.json", ".photos.json", ".models.json")): continue
    uid = os.path.basename(f)[:-5]; level = int(uid[-1])
    if uid[4:-3] not in subs: continue
    N = ctoks(subs[uid[4:-3]]["name"]); need = len(N) if len(N) <= 2 else 2
    have = {l.get("url") for l in json.load(open(f)).get("links", [])}; G = []
    for c in subs[uid[4:-3]].get("chapters", []):
        k = chapter_key(c); it = items.get(k)
        if not it or abs(int(k.split("|")[2]) - level) > 1: continue
        cc = it.get("c") or {}
        for v in cc.get("vids", []) + cc.get("tvids", []):
            hit = len(N & ctoks(v["title"] + " " + v.get("why", "")))
            if hit >= need and v.get("mins"): G.append((hit, "videos", {"title": v["title"], "channel": v["channel"], "youtube": v["id"], "mins": v["mins"], "pitch": "on level", "matches": v.get("why", "")}))
        for w in cc.get("more", []):
            hit = len(N & ctoks(w["title"] + " " + w.get("what", "")))
            if hit >= need and w["url"] not in have: G.append((hit, "links", {"title": w["title"], "url": w["url"], "kind": w.get("kind") or "worksheet to print", "why": w.get("what", "") + (" From " + w["publisher"] + "." if w.get("publisher") else "")}))
    seen = set(); out = {"videos": [], "links": []}
    for hit, kind, x in sorted(G, key=lambda g: -g[0]):
        ident = x.get("youtube") or x["url"]
        if ident in seen or sum(map(len, out.values())) >= 5: continue
        seen.add(ident); out[kind].append(x)
    if out["videos"] or out["links"]: chap[uid] = out
json.dump({"units": chap}, open(os.path.join(APP, "content", "curated", "from-chapters.json"), "w"), ensure_ascii=False, indent=1)
print("chapters:", len(chap), "units,", sum(len(v["videos"]) + len(v["links"]) for v in chap.values()), "resources")

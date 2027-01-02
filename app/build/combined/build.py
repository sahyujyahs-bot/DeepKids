"""Adds the Combined syllabus to data.json.
- items: one 'combined' chapter per topic rung that has a written lesson (app/content/combined/*.json)
- data['combined'][subj][class]: the plan order. Each entry is a topic rung, with either its Combined lesson
  ('k') or, until that is written, the board chapters at that class that teach the topic ('use').
Run after make_data.py: python3 app/build/combined/build.py
"""
import json, os, glob, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.dirname(HERE); APP = os.path.dirname(BUILD)
sys.path.insert(0, BUILD)
from validate_pack import check
DATA = os.path.join(BUILD, 'data.json'); data = json.load(open(DATA))
data['items'] = [i for i in data['items'] if i['board'] not in ('combined', 'unit')]
for i in data['items']: (i.get('c') or {}).pop('units', None)   # rebuilt below, so reruns never stack
have = {i['k'] for i in data['items']}
def cdict(it):   # an item's content dict; board chapters of some subjects have none until a unit links to them
    it['c'] = it.get('c') or {}
    return it['c']
PACKS = {}
for f in sorted(glob.glob(os.path.join(APP, 'content', 'combined', '*.json'))):
    e = check(f)
    DEPTH = ("subconcepts", "combined worksheets need", "written-reasoning")
    hard = [x for x in e if not any(d in x for d in DEPTH)]
    if hard: print('skipping', os.path.basename(f), hard[:3]); continue
    if e: print('below the new depth bar (kept for now):', os.path.basename(f))
    p = json.load(open(f)); PACKS[p['key']] = p
BN = {'ncert': 'NCERT', 'cambridge': 'Cambridge', 'nios': 'NIOS'}
# alternate strands through the year instead of doing all of biology, then all of physics
U = json.load(open(os.path.join(HERE, 'sci_universe.json')))
plan, written = {}, 0
for subj, uni in (('sci', U),):
    plan[subj] = {}
    for t in uni:
        for r in t['rungs']:
            cls = r['cls']; key = f"combined|{subj}|{cls}|{t['id']}"; p = PACKS.get(key)
            boards = [{"b": x['b'], "ref": x['ref'], "title": x['title']} for x in r['covers']]
            use = [k for k in r['chapters'] if k in have]
            if p:
                written += 1
                data['items'].append({"k": key, "board": "combined", "subj": subj, "level": cls, "book": f"DeepKids track · Class {cls}",
                    "n": t['id'], "title": p['title'], "dk": t['dk'] if isinstance(t['dk'], list) else [t['dk']] if t['dk'] else [],
                    "c": {"covers": "; ".join(f"{BN[x['b']]} {x['ref']} {x['title']}" for x in boards), "boards": boards, "topic": t['title'],
                          "p": {k: v for k, v in p.items() if k not in ('key', 'board', 'subj', 'level', 'n')}}})
            plan[subj].setdefault(str(cls), []).append({"topic": t['id'], "title": t['title'], "dk": t['dk'], "boards": boards, "ch": r['chapters'],
                                                        **({"k": key} if p else {"use": use})})
# spread topics: take one rung from each part of the topic list in turn (life, matter, earth and space, forces, body...)
for subj in plan:
    for cls, L in plan[subj].items():
        n = 4; parts = [L[i * len(L) // n:(i + 1) * len(L) // n] for i in range(n)]; out = []
        while any(parts):
            for q in parts:
                if q: out.append(q.pop(0))
        plan[subj][cls] = out
# subtopic-level units (app/content/units/<subj>/*.json): attach each to its topic rung by the curriculum's topic-level name
import re
slug = lambda x: re.sub(r'[^a-z0-9]+', '-', x.lower()).strip('-')
UNIT_SUBJECTS = ('sci', 'math')   # subjects with units (app/content/units/<subj>/): each has its map in content/curriculum/<subj>.json; sci first, so its units keep their order
CURS = {s: json.load(open(os.path.join(APP, 'content', 'curriculum', s + '.json'))) for s in UNIT_SUBJECTS}
TL = {s: t for c in CURS.values() for t in c['topic_levels'] for s in t['subtopic_levels']}
_wl = os.path.join(APP, 'content', 'curriculum', 'waldorf_links.json')
WLINKS = json.load(open(_wl)) if os.path.exists(_wl) else {}
_tg = os.path.join(APP, 'content', 'curriculum', 'unit_chapter_tags.json')   # extra unit tags per board chapter, by topic, at any class
TAGS = json.load(open(_tg)) if os.path.exists(_tg) else {}
# free worksheets on other sites, found per board chapter (content/curriculum/free_worksheets.json): shown as links
_fw = os.path.join(APP, 'content', 'curriculum', 'free_worksheets.json')
for it in data['items']:
    (it.get('c') or {}).pop('more', None)
    for w in (json.load(open(_fw)) if os.path.exists(_fw) else {}).get(it.get('k'), []):
        cdict(it).setdefault('more', []).append({k: w.get(k, '') for k in ('title', 'url', 'publisher', 'age', 'what', 'nature')})
# worksheets, games and activities from other sites for a chapter's topic (content/curriculum/resources_*.json), after the free sheets
import glob as _glob
_RES = {}
for _rf in sorted(_glob.glob(os.path.join(APP, 'content', 'curriculum', 'resources_*.json'))): _RES.update(json.load(open(_rf)))
for it in data['items']:
    for w in (_RES.get(it.get('k', '').replace('cam|', 'cambridge|', 1)) or {}).get('links', []):
        cdict(it).setdefault('more', []).append({k: w.get(k, '') for k in ('title', 'url', 'publisher', 'kind', 'age', 'what')})
SUBL = [x for c in CURS.values() for x in c['subtopic_levels']]
SUB = {x['id']: x for x in SUBL}
SUBI = {x['id']: i for i, x in enumerate(SUBL)}   # curriculum order
data['units'] = {}
import re, importlib.util as _iu
_sp = _iu.spec_from_file_location('c3d', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'c3_daily.py')); _m = _iu.module_from_spec(_sp); _sp.loader.exec_module(_m); C3D = _m.X   # NCERT Class 3 chapter extras (jokes and more)
FXORDER = ("intro", "activities", "experiments", "terms", "explanations", "sims", "videos", "how_we_found_out", "story", "games", "worksheets", "again", "teach", "quiz", "applications", "maths", "projects", "challenges", "big_questions", "open_questions", "challenging", "roots", "spotted", "did_you_know", "ask_kids", "photos", "models", "jokes", "song", "links", "buy")
FLOWK = ("games", "experiments", "activities", "projects", "challenges")
PLAB = {"explanations_more": "More core ideas", "sims": "Try it in 3D", "intro": "Before we begin", "story": "The story", "terms": "Flashcards", "explanations": "The core ideas", "how_we_found_out": "How we found out",
        "challenging": "Is this true?", "big_questions": "Big questions", "roots": "Roots", "videos": "Watch", "quiz": "Quiz", "open_questions": "Nobody knows yet",
        "jokes": "Jokes", "maths": "Maths", "applications": "Where people use it", "photos": "Real pictures", "spotted": "Spot it around you", "did_you_know": "Did you know?",
        "ask_kids": "Questions for the day", "song": "Song", "links": "Try these and go see", "buy": "What to buy or find", "again": "The same question again", "teach": "You're the teacher"}


CHECK_T = ("mcq", "truefalse", "fill")   # the item types the app checks and records


SONG_UNITS = {uid for f in glob.glob(os.path.join(APP, 'content', 'songs', '*.json')) for uid in json.load(open(f)).get('units', [])}
# the Main flow's order in every unit (mirrors FXMAIN in the app): do, think, learn, do, learn, think, play, think, test. Today and the
# Plan take a unit's parts in this order, so the parts come first that the unit's Main flow shows: the Required and Recommended
# ones, the story, and an Optional experiment, activity and game when the unit has no other of that kind
FXMAIN = ("intro", "activities", "story", "explanations", "sims", "experiments", "how_we_found_out", "ask_kids", "games", "roots", "big_questions", "again", "teach", "quiz")
def late_at(order): return order.index('explanations') + .5   # an activity marked `late` needs the core ideas first (mirrors FXLATE in the app)
def late_ids(u): return [x['id'] for k in ('activities', 'experiments') for x in u.get(k, []) if x.get('late')]
def main_first(u, out):
    late = late_ids(u)
    pick = [p for p in out if p[10] != 'opt' or p[2] in ('story', 'again', 'teach')]
    for k in ('activities', 'experiments', 'games'):
        if not any(p[2] == k for p in pick) and any(p[2] == k for p in out): pick.append(next(p for p in out if p[2] == k))
    pick.sort(key=lambda p: late_at(FXMAIN) if p[0] in late else FXMAIN.index(p[2]) if p[2] in FXMAIN else FXMAIN.index('games') + .5)
    return pick + [p for p in out if p not in pick]
def unit_parts(u):
    """The unit's parts in the order the app's feed shows them (mirrors fxCards/fxSecMeta in the app), each as
    [id, title, kind, minutes, questions the app checks, days it runs, key prefix of those questions, links, schedule, materials, tier]."""
    order = [o for o in u['plan']['default_order'] if o != 'agreed']   # what we know for sure is folded into how it really works
    tg = [x.get('tier') for x in u.get('explanations', [])]   # a unit that tags its core-ideas cards keeps the optional ones in a part of their own
    if 'opt' in tg and any(t not in (None, 'opt') for t in tg) and 'explanations' in order and 'explanations_more' not in order: order.insert(order.index('explanations') + 1, 'explanations_more')
    if u.get('roots') and 'roots' not in order: order.append('roots')
    if u.get('how_we_found_out') and 'how_we_found_out' not in order: order.append('how_we_found_out')
    if u['intro'].get('again'): order += ['again', 'teach']   # the opening question asked again, then the child teaches it
    for k in ("videos", "jokes", "maths", "applications", "photos", "sims", "spotted", "did_you_know", "ask_kids", "song", "links", "buy"):
        if k not in order: order.append(k)
    ents = {x['id']: (k, x) for k in FLOWK for x in u.get(k, [])}
    ents.update({w['id']: ('worksheets', w) for w in u.get('worksheets', [])})
    # the same teaching order in every unit (mirrors FXORDER in the app): notice, try, explain, practise, apply, go deeper
    order.sort(key=lambda o: late_at(FXORDER) if o in ents and ents[o][1].get('late') else FXORDER.index(k) if (k := ents[o][0] if o in ents else o.replace('_more', '')) in FXORDER else len(FXORDER))
    out = []
    for o in order:
        if o in ents:
            k, x = ents[o]
            if k == 'worksheets': req, pre = sum(1 for i in x['items'] if i.get('t') in CHECK_T), f"ws.{o}."
            else: req, pre = sum(1 for st in x.get('flow', []) if st.get('check')), f"chk.{o}."
            links = list(x.get('units', [])) + ([x['math_unit']] if x.get('math_unit') else [])
            sched = [[d.get('day'), d.get('mins', 5), d.get('what', '')] for d in x.get('schedule', [])]
            bl = {b.get('id'): b.get('url', '') for b in u.get('buy', []) if b.get('id')}
            mats = [[m, '', ''] if isinstance(m, str) else [m.get('item', ''), str(m.get('qty', '')), bl.get(m.get('buy'), '')] for m in x.get('materials', [])]
            out.append([o, x['title'], k, x.get('mins') or 10, req, x.get('days') or 1, pre, links, sched, mats]); continue
        if o not in PLAB or not (o in ('again', 'teach') or u.get(o.replace('_more', ''))): continue
        if o == 'song' and u['id'] not in SONG_UNITS: continue   # a song part only when its song is written (the app draws no card otherwise, and its button would open nothing)
        m = {"story": u['story'].get('mins', 10), "terms": round(u.get('cards_mins', 20) / 2), "explanations": 15 if u.get('agreed') else 12, "explanations_more": 8, "quiz": len(u['quiz']), "big_questions": 10, "again": 3,
             "challenging": 8, "videos": sum(v.get('mins', 0) for v in u['videos']), "roots": (u['roots'].get('practice', {}).get('mins') or 3) + 8}.get(o, 5)
        req, pre = (sum(1 for i in u['quiz'] if i.get('t') in CHECK_T), "quiz.") if o == 'quiz' else (0, "")
        links = [mm['math_unit'] for mm in u.get('maths', []) if mm.get('math_unit')] if o == 'maths' else []
        out.append([o, PLAB[o], 'explanations' if o == 'explanations_more' else o, m, req, 1, pre, links, [], []])
    # how much of a unit to do (the app shows it as Required, Recommended or Optional): Required is the way in, the core ideas,
    # the quiz, the first experiment and first activity, and any part a quiz question needs; Recommended is Roots, big
    # questions, the questions for the day and how we found out; everything else, flashcards too, is Optional. A unit is done when both are done.
    need = {q['how'] for q in u.get('quiz', []) if q.get('how')}
    for kind in ('experiments', 'activities'):
        first = next((p[0] for p in out if p[2] == kind), None)
        if first: need.add(first)
    for p in out:
        p.append(('opt' if p[0] == 'explanations_more' else 'req' if p[0] in need or p[2] in ('intro', 'explanations', 'quiz') else 'rec' if p[2] in ('roots', 'big_questions', 'how_we_found_out', 'ask_kids', 'sims') else 'opt'))
    return main_first(u, out)
# the unit's games for the Library: quick ones (12 cards or fewer, or nothing to print) carry their rules and the
# words to write on paper slips, so they can be played without printing
def unit_games(u):
    out = []
    for g in u.get('games', []):
        pr = g.get('printables', []); n = sum(len(p.get('items', [])) for p in pr)
        q = n <= 12 or {p.get('kind') for p in pr} <= {'score sheet'}
        x = {'id': g['id'], 't': g['title'], 'mins': g.get('mins'), 'pl': g.get('players', ''), 'n': n, 'quick': q}
        if q: x.update(rules=g.get('rules', []), slips=[it if isinstance(it, str) else it.get('f', '') for p in pr if p.get('kind') != 'score sheet' for it in p.get('items', [])])
        out.append(x)
    return out
# the picture on the unit's card: its summary picture, else its first intro, term, explanation or setup picture, with its credit line,
# as {"pic", "cr"}; a picture with no credit of its own has no "cr"
def card_pic(uid, img):
    kinds = ['summary', 'intro', 'term', 'expl', 'setup']
    def order(k):
        p = k.split('.')
        return (kinds.index(p[0]), [int(x) if x.isdigit() else x for x in p[1:]])
    for k in sorted((k for k in img if k.split('.')[0] in kinds), key=order):
        src, cr = (img[k].get('src'), img[k].get('credit')) if isinstance(img[k], dict) else (img[k], '')
        if src and os.path.exists(os.path.join(APP, 'content', src)):
            pic = trimmed_thumb(uid, src, img[k].get('crop') if isinstance(img[k], dict) else None)
            return {"pic": pic, **({"cr": cr} if cr else {})}
    return {"pic": ''}
# a small copy of the picture with its plain margins cut off, so a card's picture fills its tile (app/build/trim_art.py
# measures the margins)
def trimmed_thumb(uid, src, crop):
    if not crop or src.endswith('.svg'): return src
    from PIL import Image
    out = os.path.join('media', 'thumb', uid + '.webp'); path = os.path.join(APP, 'content', out)
    if not os.path.exists(path) or os.path.getmtime(path) < os.path.getmtime(os.path.join(APP, 'content', src)):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        im = Image.open(os.path.join(APP, 'content', src)).convert('RGB'); w, h = im.size
        l, t, cw, ch = crop
        im = im.crop((round(l * w), round(t * h), round((l + cw) * w), round((t + ch) * h)))
        im.thumbnail((480, 480)); im.save(path, 'WEBP', quality=82)
    return out
# Trivia (the Streams tab): the units' own quiz questions that make sense with nothing else on the page. A question is
# left out when it has a picture or a passage with it, or points at the unit's own experiment, story or game.
import re as _re
TRIVIA_NOT = _re.compile(r"\b(in the story|in this unit|the activity|the experiment|your (test|chart|table|drawing|model|list|notes|notebook|map|graph|tally)|you (tested|made|did|drew|built|measured|counted|played)|the game|worksheet|the song|the video|the picture|the diagram|shown|above|below)\b", _re.I)
TRIVIA_NAMED = _re.compile(r"\b[A-Z][a-z]+ (Test|Game|Hunt|Race|Challenge|Walk|Lab|Trial)\b")
TRIVIA_Q = {}
def trivia_questions(u):
    out = []
    for q in u.get('quiz', []):
        text = q.get('p', '') + ' ' + (q.get('why') or '')
        if q.get('t') not in ('mcq', 'truefalse') or any(k in q for k in ('how', 'chart', 'context', 'show', 'art')) or TRIVIA_NOT.search(text) or TRIVIA_NAMED.search(text): continue
        if q['t'] == 'mcq': out.append([u['id'], q['p'], q['opts'], q['a'], q.get('why', '')])
        else: out.append([u['id'], q['p'].replace('True or false: ', ''), ['True', 'False'], 0 if q['a'] else 1, q.get('why', '')])
    return out
import shutil; shutil.rmtree(os.path.join(APP, 'units'), ignore_errors=True)
KHAN = {}
for _f in sorted(glob.glob(os.path.join(APP, 'content', 'khan', '*.json'))): KHAN.update(json.load(open(_f))['units'])
# explainer videos from other science channels for units Khan has none for (app/content/explainers)
for _f in sorted(glob.glob(os.path.join(APP, 'content', 'explainers', '*.json'))):
    for _id, _e in json.load(open(_f))['units'].items():
        if _e.get('videos') and not KHAN.get(_id, {}).get('videos'): KHAN[_id] = _e
# TicTacLearn English videos, added only where the video's title names the unit's topic (app/content/tictaclearn)
# curated worksheets, experiments, activities and videos from other sites, strictly about the unit's topic (app/content/curated/*.json)
CURATED = {}
for _f in sorted(glob.glob(os.path.join(APP, 'content', 'curated', '[!_]*.json'))):
    for _id, _x in json.load(open(_f))['units'].items():
        for _k in ('videos', 'links'): CURATED.setdefault(_id, {}).setdefault(_k, []).extend(_x.get(_k, []))
SIMS = {}   # topic id -> its 3D scenes that are built, from app/content/sims/map*.json (one file per group of scenes)
for _f in sorted(glob.glob(os.path.join(APP, 'content', 'sims', 'map*.json'))):
    for _t, _l in json.load(open(_f)).items(): SIMS.setdefault(_t, []).extend(_l)
TICTAC = {}
for _f in sorted(glob.glob(os.path.join(APP, 'content', 'tictaclearn', '*.json'))): TICTAC.update(json.load(open(_f))['units'])
# A learning point is written "I can say why I …" for the writers. Families read it as said to the child: "say why you …"
SAID = [(r"\bI am\b", "you are"), (r"\bam I\b", "are you"), (r"\bI was\b", "you were"), (r"\bI'm\b", "you're"), (r"\bI(?=\b)", "you"), (r"\bmyself\b", "yourself"),
        (r"\bmine\b", "yours"), (r"\bme\b", "you"), (r"\bmy\b", "your"), (r"\bMy\b", "Your")]
def said_to_child(x):
    x = re.sub(r"^(?:By the end,? )?(?:I can|I(?= know)|(?:You will|You'll)(?: be able to)?) ", "", x)
    parts = re.split(r"((?:(?<=\s)|(?<=^))'[^']+'(?!\w))", x)   # what somebody says, in quotes, stays as it is
    for i in range(0, len(parts), 2):
        for a, b in SAID: parts[i] = re.sub(a, b, parts[i])
        parts[i] = re.sub(r"(?<=[.!?] )you", "You", parts[i])
    return "".join(parts)
for f in sorted(glob.glob(os.path.join(APP, 'content', 'units', '*', '*.json'))):
    if f.endswith(('.art.json', '.photos.json', '.models.json')): continue
    u = json.load(open(f)); t = TL.get(u['id']); CUR = CURS.get(u['id'].split('.')[0], {})
    if not u.get('playtest') and not u['id'].endswith('.L3'): continue   # units at a new level go live once play-tested
    if not t: print('unit not in the curriculum:', u['id']); continue
    art = f[:-5] + '.art.json'
    if os.path.exists(art): u['img'] = json.load(open(art))
    ph = f[:-5] + '.photos.json'   # real, credited pictures from free-licence books (app/build/book_images.py)
    if os.path.exists(ph): u['photos'] = json.load(open(ph))
    md = f[:-5] + '.models.json'   # free 3D models to turn around (app/build/free_models.py)
    if os.path.exists(md): u['models'] = json.load(open(md))
    if u['id'].rsplit('.L', 1)[0] in SIMS: u['sims'] = SIMS[u['id'].rsplit('.L', 1)[0]]   # our own 3D scenes (app/content/sims/map.json, app/src/js/12-sims-*.js)
    # jokes in one place: the unit's own, plus those written for the board chapters it covers, each tagged with its source
    for j in u.get('jokes', []): j.setdefault('src', 'unit')
    sub_ = SUB.get(u['id'], {}); chap_ = CUR.get('chapters', {})
    for ck in (sub_.get('chapters') or t.get('chapters') or []):
        ik = chap_.get(ck, {}).get('item') or ''
        m = re.match(r'ncert\|sci\|3\|(\d+)$', ik)
        for jk in (C3D.get(int(m.group(1)), {}).get('jokes', []) if m else []):
            q, _, ans = jk.partition('? ')
            if not any(x['j'].startswith(q[:30]) for x in u['jokes']):
                u['jokes'].append({"j": q + ('?' if ans else ''), "a": ans, "src": ik})
    # free Khan Academy videos that teach the same concept (app/content/khan), shown after the unit's own three
    u['links'] = u.get('links', []) + [l for l in CURATED.get(u['id'], {}).get('links', []) if l['url'] not in {x.get('url') for x in u.get('links', [])}]
    kv = KHAN.get(u['id'], {}).get('videos', [])
    for x in TICTAC.get(u['id'], {}).get('videos', []) + CURATED.get(u['id'], {}).get('videos', []):   # none twice, nor one the unit already has
        if x['youtube'] not in {y.get('youtube') for y in kv + u['videos']}: kv.append(x)
    if kv: u['khan'] = [{"title": x['title'], "channel": x['channel'], "youtube": x['youtube'], "mins": x['mins'], "why": x['matches'] + (" Pitched older: best watched together." if x['pitch'].startswith('older') else "")} for x in kv]
    # the full unit is its own file (app/units/<id>.json, loaded when opened); data.json keeps a small index entry
    # our own working records never go to families
    u.pop('playtest', None)
    for x in u.get('explanations', []): x.pop('one_view', None)
    u['outcomes'] = [said_to_child(x) for x in u.get('outcomes', [])]
    os.makedirs(os.path.join(APP, 'units'), exist_ok=True)
    json.dump(u, open(os.path.join(APP, 'units', u['id'] + '.json'), 'w'), ensure_ascii=False, separators=(",", ":"))
    TRIVIA_Q[u['id']] = trivia_questions(u)
    sub0 = SUB.get(u['id'], {})
    data['units'][u['id']] = {"id": u['id'], "title": u['title'], "topic": t['name'], "subtopic": sub0.get('name', ''), "parts": unit_parts(u), **({"late": late_ids(u)} if late_ids(u) else {}), "req": bool(sub0.get("chapters")), "jokes": [[j.get("j", ""), j.get("a", ""), j.get("src", "unit")] for j in u.get("jokes", [])], "order": SUBI.get(u["id"], 9999), "games": unit_games(u), "summary": {"text": u['summary']['text']}, **({"warm": u["warm"]} if u.get("warm") else {}), "song": u.get('song', {}),
                              **card_pic(u['id'], u.get('img') or {}), "v": hashlib.md5(json.dumps(u, sort_keys=True).encode()).hexdigest()[:10]}
    ref = {"id": u['id'], "title": u['title']}
    # 1. the unit is a lesson like any other: search, browse and related links find it through data['items']
    sub = SUB.get(u['id'], {})
    data['items'].append({"k": "unit|" + u['id'], "board": "unit", "subj": t['subject'], "level": t['level'],
        "book": f"DeepKids track · Class {t['level']}", "n": sub.get('subtopic', u['id'].split('.')[2]), "title": u['title'], "dk": [],
        "c": {"covers": " · ".join([t['name'], sub.get('name', ''), sub.get('covers', ''), u['summary']['text'], ", ".join(x['term'] for x in u['terms'])]), "unit": u['id']}})
    # 2. every board chapter that teaches this subtopic (or its topic, at this class) links to it
    chap = CUR.get('chapters', {})
    # a unit is written at one level (L3) but belongs with every board chapter that teaches its subtopic, at any class
    base = u['id'].rsplit('.', 1)[0] + '.'
    same = [ck for ck, cv in CUR.get('chapters', {}).items() if any(x.startswith(base) for x in cv.get('subtopic_levels', []))]
    for ck in set(sub.get('chapters', []) + t.get('chapters', []) + same):
        ik = chap.get(ck, {}).get('item')
        for it in data['items']:
            if it.get('k') == ik:
                if ref not in cdict(it).setdefault('units', []): it['c']['units'].append(ref)
    for ik, ids in TAGS.items():
        if u['id'] in ids:
            for it in data['items']:
                if it.get('k') == ik and ref not in cdict(it).setdefault('units', []): it['c']['units'].append(ref)
    # 3. every Waldorf block that teaches it links to it (content/curriculum/waldorf_links.json)
    for wk, ids in WLINKS.items():
        if u['id'] in ids:
            for it in data['items']:
                if it.get('k') == wk and ref not in cdict(it).setdefault('units', []): it['c']['units'].append(ref)
    for e in plan.get(t['subject'], {}).get(str(t['level']), []):
        if e['topic'] == slug(t['name']) or slug(e['title']) == slug(t['name']):
            e.setdefault('units', []).append({"id": u['id'], "title": u['title']})
            for it in data['items']:
                if it.get('k') == e.get('k') and ref not in cdict(it).setdefault('units', []): it['c']['units'].append(ref)
            break
    else:
        if t['subject'] in plan: print('no rung for unit', u['id'])   # a subject with no class plan (maths) is found by its topic ladder
# a unit at a new level with no pictures yet borrows the card picture of the same subtopic at another level
for i, x in data['units'].items():
    if not x.get('pic'):
        x.update(next(({f: y[f] for f in ('pic', 'cr') if f in y} for j, y in data['units'].items() if y.get('pic') and j.rsplit('.', 1)[0] == i.rsplit('.', 1)[0]), {}))
# the curriculum's own links for each unit (what it builds on, where it goes deeper, what it connects to), only to units that exist
for i, x in data['units'].items():
    L = {k: [j for j in SUB.get(i, {}).get(src, []) if j in data['units'] and j != i] for k, src in (('pre', 'prerequisites'), ('deep', 'go_deep'), ('wide', 'go_wide'))}
    if any(L.values()): x['links'] = {k: v for k, v in L.items() if v}
# a class-plan topic with no unit at its own class links to the units its board chapters link to (so it gets their picture)
CU = {i['k']: (i.get('c') or {}).get('units', []) for i in data['items']}
STOP = {'where', 'from', 'came', 'what', 'with', 'their', 'that', 'this', 'world', 'stories'}
for subj in plan:
    for L in plan[subj].values():
        for e in L:
            ch = e.pop('ch', [])
            if e.get('units'): continue
            refs = [r for k in ch for r in CU.get(k, [])]
            ws = set(re.findall(r'[a-z]{4,}', e['title'].lower())) - STOP
            if not refs:   # a DeepKids-only topic (no board chapters): the units of the same topic, by name
                pre = slug(e['title'].split(':')[0])
                refs = [{"id": i, "title": x['title']} for i, x in data['units'].items()
                        if pre in (slug(x['topic'].split(':')[0]), slug(x['subtopic'])) or len(ws & (set(re.findall(r'[a-z]{4,}', (x['topic'] + ' ' + x['title']).lower())) - STOP)) >= 2]
            refs = [r for i, r in enumerate(refs) if r not in refs[:i]]
            # the closest unit first, so the topic gets its picture
            refs.sort(key=lambda r: -len(ws & (set(re.findall(r'[a-z]{4,}', (data['units'][r['id']]['topic'] + ' ' + r['title']).lower())) - STOP)) if r['id'] in data['units'] else 0)
            if refs:
                e['units'] = refs
                for it in data['items']:
                    if it.get('k') == e.get('k'):
                        cdict(it)['units'] = refs
# a topic is "full" when every unit planned for it is written and live: its older topic lesson is then not shown to families,
# who see only the units (the app reads c.full)
for it in data['items']: (it.get('c') or {}).pop('full', None)
LIVE = set(data['units'])
ITEM = {it.get('k'): it for it in data['items']}
for subj, byl in plan.items():
    for lvl, rungs in byl.items():
        for e in rungs:
            it = ITEM.get(e.get('k'))
            if not it: continue
            # the curriculum topics this rung stands for at its own class: by name, and through the units already linked to it
            ts = {t['id']: t for c in CURS.values() for t in c['topic_levels'] if t['subject'] == subj and str(t['level']) == str(lvl) and (e['topic'] == slug(t['name']) or slug(e['title']) == slug(t['name']))}
            for x in (it.get('c') or {}).get('units', []):
                t = TL.get(x['id'])
                if t and str(t['level']) == str(lvl): ts[t['id']] = t
            if ts and all(s in LIVE for t in ts.values() for s in t['subtopic_levels']): cdict(it)['full'] = True
_NEW = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'new_units.json')))
for _id in _NEW['ids']:   # the units added lately, listed on the 'New units' page
    if _id in data['units']: data['units'][_id]['new'] = 1
for _id in _NEW.get('not_fable', []):   # of those, the ones Fable did not write: the page lists them under their own heading
    if _id in data['units']: data['units'][_id]['nf'] = 1
print('units:', len(data['units']))
# the welcome slides before log-in: one list (app/content/welcome.json), also copied next to the website's sign-in page
data['welcome'] = json.load(open(os.path.join(APP, 'content', 'welcome.json')))
# songs: lyrics, chords and sheet music (ABC) go in data.json; the backing track is a file (media/songs/<id>.mp3) the player fetches when it is played
data['songs'] = {}
for f in sorted(glob.glob(os.path.join(APP, 'content', 'songs', '*.json'))):
    sg = json.load(open(f)); abcf = f[:-5] + '.abc'
    if os.path.exists(os.path.join(APP, 'content', 'media', 'songs', sg['id'] + '.mp3')): sg['audio'] = f"media/songs/{sg['id']}.mp3"
    if os.path.exists(abcf): sg['abc'] = open(abcf).read()
    data['songs'][sg['id']] = sg
print('songs:', len(data['songs']))
# research retold for kids (app/content/research/SPEC.md): each paper checked, then all of them go in data.json
RKINDS = ["q", "who", "how", "found", "sure", "why", "try", "think", "words"]
def research_errors(r):
    e = [k for k in ("id", "title", "blurb", "topics", "tags", "cover", "source", "cards") if not r.get(k)]
    if [c.get("k") for c in r.get("cards", [])] != RKINDS: e.append("cards must be " + ",".join(RKINDS))
    imgs = [r.get("cover")] + [c["img"] for c in r.get("cards", []) if c.get("img")]
    for i in imgs:
        if not i or not i.get("credit") or not os.path.exists(os.path.join(APP, "content", i.get("src", "-"))): e.append("image missing or uncredited: " + str((i or {}).get("src")))
    if not (r.get("source") or {}).get("url"): e.append("source url")
    return e
data['research'] = []
for f in sorted(glob.glob(os.path.join(APP, 'content', 'research', '*.json'))):
    r = json.load(open(f)); e = research_errors(r)
    if e: print('research skipped', os.path.basename(f), e[:3]); continue
    data['research'].append(r)
print('research:', len(data['research']))
# learning from life (app/content/life): everyday activities, each linked to science units and to maths, English,
# Hindi and social topic tags; a link to anything that doesn't exist is dropped
LIFE = os.path.join(APP, 'content', 'life')
if os.path.exists(os.path.join(LIFE, 'tags.json')):
    tags = json.load(open(os.path.join(LIFE, 'tags.json')))['tags']
    ok = {t['id'] for t in tags} | {'unit|' + k for k in data['units']}
    acts = [a for f in sorted(glob.glob(os.path.join(LIFE, 'acts-*.json'))) for a in json.load(open(f))['acts']]
    for a in acts: a['links'] = [l for l in a['links'] if l['k'] in ok]
    data['life'] = {'tags': tags, 'acts': [a for a in acts if a['links']]}
    print('life:', len(data['life']['acts']), 'activities,', len(tags), 'tags')
# Stream (app/content/stream): things to make by hand, apart from the lessons. Origami: each build is its folds
data['stream'] = {k: json.load(open(os.path.join(APP, 'content', 'stream', k + '.json'))) for k in ('origami', 'coding', 'codes', 'kolam', 'paper', 'systems', 'nature', 'kitchen', 'solarpunk', 'hardware', 'arduino', 'maths', 'shadow', 'sound', 'stars', 'research', 'words', 'books', 'clay', 'cloth', 'boardgames', 'maps', 'kinetic', 'dance', 'magic', 'quiz', 'debate', 'fossils', 'heredity', 'quantum', 'mindlab', 'past', 'civics', 'scifi', 'chessplay')}

# IAm's teaching rules (app/content/IAM_TUTOR.md): each "## name" section is one piece of his prompt
_iam = open(os.path.join(APP, 'content', 'IAM_TUTOR.md')).read().split('\n## ')[1:]
data['iam'] = {t.split('\n', 1)[0].strip(): t.split('\n', 1)[1].strip() for t in _iam}
assert set(data['iam']) == {'method', 'loop', 'format'}, 'IAM_TUTOR.md needs a method, a loop and a format section'

# multi-day things to make: how many days they take, and what to check on each day (stream/checkins.json), so the app can send a check-in each day
CHK = json.load(open(os.path.join(APP, 'content', 'stream', 'checkins.json')))
for L in data['stream'].values():
    for B in L:
        if B['id'] in CHK: B['days'], B['checks'], B['every'] = CHK[B['id']]['days'], CHK[B['id']]['checks'], CHK[B['id']].get('every', 1)
assert all(any(B['id'] == k for L in data['stream'].values() for B in L) for k in CHK), 'checkins.json names a thing that does not exist'
# Trivia packs (app/content/trivia.json): each pack's topics, and for each level up to 40 questions, taken in turn from
# the pack's units so that no one unit fills a round
def trivia_pack(P):
    levels = {}
    for lv in range(1, 6):
        own = [TRIVIA_Q[i] for i in sorted(TRIVIA_Q) if int(i[-1]) == lv and (i.split('.')[0] == P['subj'] if P.get('subj') else i.split('.')[0] == 'sci' and i.split('.')[1] in P['topics'])]
        qs = [q for n in range(max([len(x) for x in own] or [0])) for x in own if n < len(x) for q in [x[n]]][:40]
        if len(qs) >= 10: levels[str(lv)] = qs
    return {"k": P['k'], "name": P['name'], "about": P['about'], "topics": P.get('topics', []), "levels": levels}
data['trivia'] = [trivia_pack(P) for P in json.load(open(os.path.join(APP, 'content', 'trivia.json')))]
# Unschooling interests (app/content/interests.json): each interest's topics and words, to find units and papers for it
data['interests'] = json.load(open(os.path.join(APP, 'content', 'interests.json')))
# which science units each interest is served (app/content/interest_units.json): a tag is a topic, a subtopic or one unit, the most
# fitting first. It goes to the app as u, the ids of the units; a unit written later under a tagged subtopic joins by itself
SCI = sorted(k for k in data['units'] if k.startswith('sci.'))
for name, tags in json.load(open(os.path.join(APP, 'content', 'interest_units.json'))).items():
    hits = [[k for k in SCI if (k + '.').startswith(f'sci.{t}.')] for t in tags]
    for t, h in zip(tags, hits):
        if not h: print(f'interest_units.json: "{t}" under {name} matches no unit')
    data['interests'][name]['u'] = list(dict.fromkeys(k for h in hits for k in h))
untagged = set(SCI) - {k for m in data['interests'].values() for k in m.get('u', [])}
if untagged: print('NO INTEREST: add these to app/content/interest_units.json:', ', '.join(sorted(untagged)))
# the things to make each interest is served: st in interests.json names whole streams ("origami") or single activities
# ("nature.sitspot"), and goes to the app as the ids of the activities
MAKES = {f'{k}.{b["id"]}': b['id'] for k, B in data['stream'].items() for b in B}
for name, m in data['interests'].items():
    for t in m['st']: assert any((k + '.').startswith(t + '.') for k in MAKES), f'interests.json: "{t}" under {name} matches no activity'
    m['st'] = [b for k, b in MAKES.items() if any((k + '.').startswith(t + '.') for t in m['st'])]
untagged = set(MAKES.values()) - {b for m in data['interests'].values() for b in m['st']}
if untagged: print('NO INTEREST: add these to st in app/content/interests.json:', ', '.join(sorted(untagged)))
# Journeys (app/content/journeys/*.json): the deep, many-session version of a lens, in the app only (format: content/JOURNEYS.md)
data['journeys'] = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(APP, 'content', 'journeys', '*.json')))]
for J in data['journeys']:
    for s in J['sessions']:
        for b in s['blocks']:
            assert not b.get('unit') or any(i.startswith(b['unit'] + '.L') for i in data['units']), f"journey {J['id']}: no unit {b['unit']}"
# Interest lenses (app/content/lenses.json): things a child notices in badminton, cooking, music…, each with the unit that explains it
data['lenses'] = json.load(open(os.path.join(APP, 'content', 'lenses.json')))
# a journey with no lens of its own (football, chess…) becomes a lens for the app: its sessions are the moments, each with the first unit it links to
for J in data['journeys']:
    if any(L['k'] == J['id'] for L in data['lenses']): continue
    seen, moments = set(), []
    for ses in J['sessions']:
        u = next((b['unit'] for b in ses['blocks'] if b.get('unit')), None)
        if u and u not in seen: seen.add(u); moments.append({'t': ses['title'], 'see': ses['question'], 'why': '', 'try': '', 'unit': u})
    assert moments, f"journey {J['id']} links to no unit"
    data['lenses'].append({'k': J['id'], 'name': J['name'], 'about': J['about'], 'for': J['for'], 'match': J['match'], 'moments': moments})
# the "How and why" questions of the public pages (app/content/seo/howandwhy.json): each is answered by one explanation of one unit
# and "for" names the interests it suits
data['why'] = [{'n': x['n'], 'q': x['q'], 'u': x['unit'], 'c': x['concept'], 'for': x['for']} for x in json.load(open(os.path.join(APP, 'content', 'seo', 'howandwhy.json')))]
for x in data['why']: assert x['for'] and all(i in data['interests'] for i in x['for']), f"why question {x['n']}: 'for' must name interests from interests.json"
# good pages on other websites (app/content/web_picks.json), matched to lesson lines; a pick with no lesson in the app is dropped
lines = {k.rsplit('.L', 1)[0] for k in data['units']}
cfg = json.load(open(os.path.join(APP, 'content', 'web_picks.json')))
web = cfg['picks']
for w in web:
    assert w['url'].startswith('https://') and w['title'] and w['blurb'], 'web pick ' + w['id']
    w['topics'] = [t for t in w['topics'] if t in lines]
data['web'] = [w for w in web if w['topics']] if cfg.get('on') else []  # parked until the founder turns it on
data['books'] = json.load(open(os.path.join(APP, 'content', 'books.json')))  # the bookshelf: the same list as the website's
print('web picks:', len(data['web']), 'of', len(web))
data['combined'] = plan
# the topic ladder for the Library's "By topic and level" view: strand > topic > level > its subtopic lessons
# [id, name, on a board's syllabus], whether or not the unit is written yet
STRANDS = {'sci': ["Life", "Body and health", "Matter", "Physics", "Earth and space", "People and society", "Nature of science", "The Deep End"],
           'math': ["Number", "Patterns and algebra", "Measurement", "Geometry", "Data and chance", "Thinking mathematically"]}
data['ladder'] = {}
for subj in UNIT_SUBJECTS:
    lad = {}
    for t in sorted(CURS[subj]['topic_levels'], key=lambda t: (STRANDS[subj].index(t['strand']), t['name'], t['level'])):
        lad.setdefault(t['topic'], {"strand": t['strand'], "name": t['name'], "levels": []})['levels'].append(
            [t['level'], [[s, SUB[s]['name'], bool(SUB[s]['chapters'])] for s in t['subtopic_levels']]])
    data['ladder'][subj] = list(lad.values())
data.pop('notebook', None)
json.dump(data, open(DATA, 'w'), ensure_ascii=False, separators=(",", ":"))
tot = sum(len(L) for s in plan.values() for L in s.values())
print(f"combined: {tot} topic rungs, {written} with Combined lessons, the rest use board chapters for now")
for s in plan:
    for c in sorted(plan[s], key=int): print(f"  {s} class {c}: {len(plan[s][c])} topics, {sum('k' in x for x in plan[s][c])} written")

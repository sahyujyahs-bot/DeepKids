"""Count every picture still missing, for every science unit, every level and every kind of slot.
python3 app/build/count_pending.py [--unit <id>]   (run from the repo root)

Kinds: unit pictures (cover, summary, roots, flashcards, explanation cards, stories, experiment/activity/project/challenge
kits), experiment step pictures, printable cards, videos. Each missing picture is put in one bucket by its brief:
  people  - shows people, faces or hands (waits for OpenArt)
  animals - shows animals or plants in life-like scenes (hard to draw in code)
  maps    - a map (needs a real outline)
  other   - code-drawable diagrams and objects
  nobrief - nothing written about what to draw
"""
import collections, glob, json, os, re, sys

PEOPLE = re.compile(r'\b(child|children|boy|girl|man|woman|women|men|people|person|kids?|family|farmer|teacher|student|'
                    r'scientist|hands?|fingers?|faces?|baby|mother|father|crowd|doctor|worker|player|she|he)\b', re.I)
MAPS = re.compile(r'\b(map|maps|globe|atlas)\b', re.I)
ANIMALS = re.compile(r'\b(tiger|elephant|peacock|crow|cow|dog|cat|bird|birds|fish|frog|snake|monkey|deer|horse|buffalo|'
                     r'camel|owl|bee|butterfly|spider|crab|shark|whale|dolphin|vulture|crane|heron|lizard|gecko|'
                     r'cheetah|lion|bat|mouse|rat|squirrel|insect|insects|animal|animals)\b', re.I)
KINDS = ('pictures', 'step pictures', 'printable cards', 'videos')


def bucket(brief):
    if not brief: return 'nobrief'
    if PEOPLE.search(brief): return 'people'
    if MAPS.search(brief): return 'maps'
    if ANIMALS.search(brief): return 'animals'
    return 'other'


def has(art, key):
    a = art.get(key)
    return bool(a) and os.path.exists('app/content/' + (a['src'] if isinstance(a, dict) else a))


def unit_pictures(u):
    """[(key, brief)] for every picture slot of a unit, with or without a brief"""
    out = []
    for k in ('intro', 'summary'):
        d = u.get(k)
        out.append((k, d.get('art', '') if isinstance(d, dict) else ''))
    r = u.get('roots')
    if isinstance(r, dict) and r.get('art'): out.append(('roots.0', r['art']))
    for name, key in (('terms', 'term'), ('explanations', 'expl')):
        for i, x in enumerate(u.get(name, [])): out.append((f'{key}.{i}', x.get('art', '') if isinstance(x, dict) else ''))
    for n, s in enumerate([u.get('story')] + list(u.get('more_stories', []))):
        if isinstance(s, dict) and isinstance(s.get('art'), list):
            k = 'story' + (str(n + 1) if n else '')
            out += [(f'{k}.{0 if j == 0 else j + 1}', b) for j, b in enumerate(s['art']) if b]
    for kind in ('experiments', 'activities', 'projects', 'challenges'):
        for x in u.get(kind, []): out.append((f'flow.{x["id"]}', x.get('art', '') if isinstance(x.get('art', ''), str) else ''))
    for i, x in enumerate(u.get('spotted', [])): out.append((f'spot.{i}', x.get('art', '')))   # "Spot it around you"
    return out


def count(only=None):
    """{(level, kind): Counter of buckets, plus 'have' and 'all'}"""
    T = collections.defaultdict(collections.Counter)
    for f in sorted(glob.glob('app/content/units/sci/*.json')):
        if f.endswith(('.art.json', 'steps.json', 'models.json', 'photos.json')): continue
        u = json.load(open(f))
        if not isinstance(u, dict) or 'id' not in u or (only and u['id'] != only): continue
        L = 'L' + u['id'].rsplit('.L', 1)[-1][:1]
        a = f[:-5] + '.art.json'
        art = json.load(open(a)) if os.path.exists(a) else {}
        for k, b in unit_pictures(u):
            T[(L, 'pictures')]['all'] += 1
            if has(art, k): T[(L, 'pictures')]['have'] += 1
            else: T[(L, 'pictures')][bucket(b)] += 1
        for kind in ('experiments', 'activities', 'projects', 'challenges', 'games'):   # every kind shows its steps
            for x in u.get(kind, []):
                for j, s in enumerate(x.get('setup', [])):
                    T[(L, 'step pictures')]['all'] += 1
                    if s.get('scene') or has(art, f'setup.{x["id"]}.{j}'): T[(L, 'step pictures')]['have'] += 1
                    else: T[(L, 'step pictures')][bucket(json.dumps(s))] += 1
        for g in u.get('games', []):
            for p in g.get('printables', []):
                for it in p.get('items', []):
                    if not isinstance(it, (dict, str)): continue
                    T[(L, 'printable cards')]['all'] += 1
                    if isinstance(it, dict) and it.get('img'): T[(L, 'printable cards')]['have'] += 1
                    else: T[(L, 'printable cards')][bucket(json.dumps(it))] += 1
        for v in u.get('videos', []):
            T[(L, 'videos')]['all'] += 1
            if re.match(r'^[\w-]{11}$', v.get('youtube', '')): T[(L, 'videos')]['have'] += 1
            else: T[(L, 'videos')]['other'] += 1
    return T


BUCKETS = ('other', 'animals', 'maps', 'people', 'nobrief')

if __name__ == '__main__':
    only = sys.argv[sys.argv.index('--unit') + 1] if '--unit' in sys.argv else None
    T = count(only)
    print(f'{"":18}{"pending":>9}{"of":>8}  ' + ''.join(f'{b:>9}' for b in BUCKETS))
    tot = collections.Counter()
    for kind in KINDS:
        print(kind)
        for L in sorted({l for l, _ in T}):
            c = T[(L, kind)]
            pend = sum(c[b] for b in BUCKETS)
            tot.update({'pend': pend, 'all': c['all'], **{b: c[b] for b in BUCKETS}})
            print(f'  {L:16}{pend:9d}{c["all"]:8d}  ' + ''.join(f'{c[b]:9d}' for b in BUCKETS))
    print(f'{"TOTAL":18}{tot["pend"]:9d}{tot["all"]:8d}  ' + ''.join(f'{tot[b]:9d}' for b in BUCKETS))

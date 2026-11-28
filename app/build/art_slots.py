"""Count empty picture slots (cover, opening, roots, cards, flashcards, story) per unit.
python3 app/build/art_slots.py [-v] [--top N] [--unit <id>]   (run from the repo root; -v lists the empty slots of --unit)"""
import json, glob, os, sys, collections

def slots(u):
    """[(key, brief)] for every slot that has a brief"""
    out = []
    for k, d in (('summary', u.get('summary')), ('intro', u.get('intro')), ('roots.0', u.get('roots'))):
        if isinstance(d, dict) and d.get('art'): out.append((k, d['art']))
    for i, t in enumerate(u.get('terms', [])):
        if isinstance(t, dict) and t.get('art'): out.append((f'term.{i}', t['art']))
    for i, x in enumerate(u.get('explanations', [])):
        if isinstance(x, dict) and x.get('art'): out.append((f'expl.{i}', x['art']))
    for n, sx in enumerate([u.get('story')] + list(u.get('more_stories', []))):
        if not isinstance(sx, dict) or not isinstance(sx.get('art'), list): continue
        k = 'story' + (str(n + 1) if n else '')
        for j, b in enumerate(sx['art']):
            if b: out.append((f'{k}.{0 if j == 0 else j + 1}', b))
    return out

def have(art, key):
    a = art.get(key)
    return bool(a) and os.path.exists('app/content/' + (a['src'] if isinstance(a, dict) else a))

def count():
    rows = []
    for f in sorted(glob.glob('app/content/units/*/*.json')):
        if f.endswith(('.art.json', 'steps.json', 'models.json', 'photos.json')): continue
        u = json.load(open(f))
        if not isinstance(u, dict) or 'id' not in u: continue
        a = f[:-5] + '.art.json'
        art = json.load(open(a)) if os.path.exists(a) else {}
        s = slots(u)
        rows.append((u['id'], [(k, b) for k, b in s if not have(art, k)], len(s)))
    return rows

if __name__ == '__main__':
    rows = count()
    if '--unit' in sys.argv:
        uid = sys.argv[sys.argv.index('--unit') + 1]
        for r in rows:
            if r[0] == uid:
                for k, b in r[1]: print(k, '|', b if '-v' in sys.argv else b[:90])
        sys.exit()
    byc = collections.defaultdict(lambda: [0, 0])
    for uid, e, n in rows:
        c = uid.rsplit('.L', 1)[-1][:1]; byc[c][0] += len(e); byc[c][1] += n
    for c in sorted(byc): print(f'L{c}: {byc[c][0]} empty of {byc[c][1]}')
    print('total', sum(v[0] for v in byc.values()), 'of', sum(v[1] for v in byc.values()))
    top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 40
    for uid, e, n in sorted(rows, key=lambda r: -len(r[1]))[:top]: print(f'{len(e):3d}/{n:3d}  {uid}')

"""Give every experiment, activity, project and challenge a picture brief (`art`) for its opening card: the things it
needs, laid out on a table, no people. Made from the item's own materials list, so nothing is invented.
python3 app/build/write_flow_briefs.py [--dry]   (run from the repo root; an item that already has an `art` is left alone)"""
import glob, json, re, sys

KINDS = ('experiments', 'activities', 'projects', 'challenges')
MAX_ITEMS = 7


def short(m):
    """one material as a short phrase: the words before the first comma, bracket or ' to '/' for '"""
    t = m.get('item', '') if isinstance(m, dict) else str(m)
    t = re.split(r'[,(;]| to | for | so that | with a grown-up', t)[0].strip().rstrip('.')
    return re.sub(r'^(a|an|the|some)\s+', '', t, flags=re.I)


def brief(x):
    items = []
    for m in x.get('materials') or []:
        s = short(m)
        if s and s.lower() not in (i.lower() for i in items): items.append(s)
    if not items: return ''
    shown = items[:MAX_ITEMS]
    return (f'A tidy flat-lay on a plain table of everything for "{x["title"]}": ' + ', '.join(shown)
            + '. Bright, simple, clear notebook style; each thing easy to tell apart. Objects only, laid out neatly.')


if __name__ == '__main__':
    n = skipped = 0
    odd = []
    for f in sorted(glob.glob('app/content/units/sci/*.json')):
        if f.endswith(('.art.json', 'steps.json', 'models.json', 'photos.json')): continue
        s = open(f).read(); u = json.loads(s)
        if not isinstance(u, dict) or 'id' not in u: continue
        if json.dumps(u, indent=1, ensure_ascii=False) != s: odd.append(f); continue  # saved another way: don't reformat it
        changed = False
        for k in KINDS:
            for x in u.get(k, []):
                if x.get('art'): continue
                b = brief(x)
                if not b: skipped += 1; continue
                x['art'] = b; n += 1; changed = True
        if changed and '--dry' not in sys.argv: open(f, 'w').write(json.dumps(u, indent=1, ensure_ascii=False))
    print(f'wrote {n} briefs; {skipped} items have no materials, so no brief; {len(odd)} files left alone (formatted another way)')

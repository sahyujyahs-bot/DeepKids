"""Pick the best printables per class: 20 worksheets and 10 games. Writes app/build/printables_picks.json and prints the games without pictures.

    python3 app/build/pick_printables.py
At most 2 worksheets and 1 game per unit, best score first. Worksheets score on size, variety and complete answers;
games score on pictured cards, two-sided cards and a clear 'need' and rules list.
"""
import glob, json, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(ROOT, 'app/content/media/img')
N_WS, N_GAMES = 20, 10


def ws_score(w):
    its = w['items']
    kinds = {i['t'] for i in its}
    s = min(len(its), 12) + 3 * min(len(kinds), 5)
    s += 4 * (w.get('tier') == 'core')
    s += 2 * all(i.get('why') for i in its)
    s -= 6 * (len(its) < 8) + 3 * (len(its) > 20)
    s -= 4 * (sum(i['t'] == 'draw' for i in its) > 3)
    return s


def pictured(it):
    img = it.get('img') if isinstance(it, dict) else None
    return bool(img and img.get('src'))


def game_score(g):
    its = [x for p in g['printables'] for x in p['items']]
    n = len(its)
    s = min(n, 20) + 4 * any(isinstance(x, dict) and x.get('b') is not None for x in its)
    s += 20 * (sum(map(pictured, its)) / max(n, 1))
    s += 3 * bool(g.get('rules')) + 2 * bool(g.get('need'))
    return s


def spread(cands, n, per_unit):
    """best first, at most per_unit from one unit"""
    cands.sort(key=lambda c: -c['score'])
    out, used = [], collections.Counter()
    for c in cands:
        if used[c['unit']] >= per_unit: continue
        out.append(c); used[c['unit']] += 1
        if len(out) == n: break
    return out


picks = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'app/units/*.json'))):
    d = json.load(open(f))
    L, uid, subj = d['level'], d['id'], d['id'].split('.')[0]
    P = picks.setdefault(L, {'worksheets': [], 'games': []})
    for w in d.get('worksheets') or []:
        P['worksheets'].append({'unit': uid, 'id': w['id'], 'title': w['title'], 'subject': subj, 'score': ws_score(w)})
    for g in d.get('games') or []:
        if g.get('printables'):
            its = [x for p in g['printables'] for x in p['items']]
            P['games'].append({'unit': uid, 'id': g['id'], 'title': g['title'], 'subject': subj, 'score': game_score(g),
                               'pictured': sum(map(pictured, its)), 'pieces': len(its)})
out = {str(L): {'worksheets': spread(P['worksheets'], N_WS, 2), 'games': spread(P['games'], N_GAMES, 1)} for L, P in sorted(picks.items())}
json.dump(out, open(os.path.join(ROOT, 'app/build/printables_picks.json'), 'w'), indent=1, ensure_ascii=False)
for L, P in out.items():
    print(f"Class {L}: {len(P['worksheets'])} worksheets, {len(P['games'])} games")
    for g in P['games']:
        print(f"   {'pictured' if g['pictured'] else 'NO PICTURES'}  {g['pictured']}/{g['pieces']}  {g['unit']}  {g['title']}")

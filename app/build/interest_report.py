"""Where each Unschooling interest finds DeepKids content, and where it does not.
Reads content/interests.json and data.json; prints one line per interest and writes content/INTEREST_GAPS.md.
  python3 app/build/interest_report.py"""
import json, os, re
APP = os.path.join(os.path.dirname(__file__), '..')
D = json.load(open(os.path.join(APP, 'build', 'data.json')))
M = json.load(open(os.path.join(APP, 'content', 'interests.json')))
K = list(M)
A, B = K.index('Art'), K.index('Why Questions')
SETS = {'Topics they are curious about': K[:A], 'Activities they like to do': K[A:B], 'What tickles their brain': K[B:]}

def has(text, words):
    t = text.lower()
    return any(re.search(r'\b' + re.escape(w), t) for w in words)

def units_for(m):
    direct, loose = [], []
    for uid, u in D['units'].items():
        p = uid.split('.')
        if (p[0] == 'sci' and p[1] in m.get('t', [])) or p[0] in m.get('s', []):
            direct.append(uid)
        elif has(u['title'] + ' ' + u.get('subtopic', ''), m.get('w', [])):
            loose.append(uid)
    return direct, loose

def papers_for(m):
    out = []
    for r in D['research']:
        slugs = {t.split('.')[1] for t in r['topics']}
        if slugs & set(m.get('t', [])) or has(r['title'] + ' ' + ' '.join(r['tags']), m.get('w', [])):
            out.append(r['id'])
    return out

def acts_for(m):
    keys = m.get('a', [])
    return [a['id'] for a in D['life']['acts'] if has(a['name'] + ' ' + ' '.join(a['words']), keys)] if keys else []

rows = []
for name, m in M.items():
    direct, loose = units_for(m)
    levels = sorted({int(u.rsplit('.L', 1)[1]) for u in direct + loose})
    pa, ac = papers_for(m), acts_for(m)
    n = len(direct) + len(loose)
    solid = len(direct) >= 8 and len(levels) >= 3
    if m.get('via') == 'science':  # an activity or a way of thinking: DeepKids has the science behind it, and library activities
        grade = 'science + activities' if solid and len(ac) >= 5 else 'science behind it' if solid else 'partial' if n or pa or ac else 'none'
    elif m.get('s'): grade = 'partial'  # a whole subject that is mostly still to be written
    else: grade = 'perfect' if solid else 'partial' if n or pa or ac else 'none'
    rows.append((name, grade, len(direct), len(loose), levels, len(pa), len(ac)))
out = ['# Interests: where DeepKids content matches\n', 'Made by `python3 app/build/interest_report.py`. perfect = 8+ units about the interest itself across 3+ levels; science + activities / science behind it = for an activity or a way of thinking, DeepKids has the science behind it (and library activities); partial = something, but thin or only loosely related; none = nothing yet.\n']
for s, names in SETS.items():
    out.append(f'\n## {s}\n\n| Interest | Match | Units (own topics) | Units (by title) | Levels | Papers | Activities |\n|---|---|---|---|---|---|---|')
    for r in rows:
        if r[0] in names: out.append(f'| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {",".join(map(str, r[4])) or "-"} | {r[5]} | {r[6]} |')
open(os.path.join(APP, 'content', 'INTEREST_GAPS.md'), 'w').write('\n'.join(out) + '\n')
for r in rows: print(f'{r[1]:20} {r[0]:26} own {r[2]:3} title {r[3]:3} L{r[4]} papers {r[5]} acts {r[6]}')

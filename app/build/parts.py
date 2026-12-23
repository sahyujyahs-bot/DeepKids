"""Splits the content (data.json) for the website, so the app opens after a small download: `split(data)` gives the core, which has
everything a list or a plan shows, and the parts, which hold what is only read once a lesson, a stream or a journey is opened.
A lesson in the core keeps its days (empty) and the names of its work, and says {part: 1} until its part is put in.
app/src/js/02-parts.js loads the parts and puts them back."""
import copy

LIGHT = ('title', 'big', 'book', 'summary', 'day_mins', 'project', 'check')  # check: the level quiz of set-up asks from it
WORK = ('worksheets', 'experiments', 'activities')
MAKE = ('steps', 'behind', 'after', 'plan', 'print')


def light_lesson(p):
    out = {k: p[k] for k in LIGHT if k in p}
    out['days'] = [{'n': d['n'], 'title': d.get('title', ''), 'steps': [], 'items': []} for d in p['days']]
    for g in WORK:
        if g in p:
            out[g] = [{**{k: x[k] for k in ('id', 'title', 'tier', 'day', 'question', 'mins') if k in x}, 'sections': [], 'steps': []} for x in p[g]]
    return {**out, 'part': 1}


def split(data):
    core, parts = {**data}, {}
    core['items'] = []
    for i in data['items']:
        p = (i.get('c') or {}).get('p')
        if p:
            parts.setdefault(f"{i['board']}-{i['level']}", {})[i['k']] = p
            i = {**i, 'c': {**i['c'], 'p': light_lesson(p)}}
        core['items'].append(i)
    parts['stream'], core['stream'] = {}, {}
    for k, builds in data['stream'].items():
        core['stream'][k] = [{**{f: v for f, v in b.items() if f not in MAKE}, 'steps': [{}] * len(b['steps'])} for b in builds]
        for b in builds:
            parts['stream'][b['id']] = {f: b[f] for f in MAKE if f in b}
    parts['journeys'], core['journeys'] = {}, []
    for j in data['journeys']:
        parts['journeys'][j['id']] = {'sessions': j['sessions']}
        core['journeys'].append({**j, 'sessions': [{**s, 'blocks': [{'need': b['need']} if b.get('need') else {} for b in s['blocks']]} for s in j['sessions']]})
    return core, parts

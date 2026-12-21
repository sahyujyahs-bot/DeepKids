"""Rewrite picture briefs of one unit: python3 app/build/set_art_brief.py <unit id> <briefs.json>
briefs.json is {"term.3": "new brief", "story.2": "...", "flow.e1": "..."}: the slot keys of count_pending.unit_pictures.
Only the unit's `art` fields change (what the picture should show); nothing a child reads is touched."""
import json, os, sys

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
uid, src = sys.argv[1], sys.argv[2]
f = os.path.join(APP, 'content', 'units', uid.split('.')[0], uid + '.json')
u = json.load(open(f))
done = []
for key, text in json.load(open(src)).items():
    head, _, tail = key.partition('.')
    if key in ('intro', 'summary'): u[key]['art'] = text
    elif key == 'roots.0': u['roots']['art'] = text
    elif head in ('term', 'expl'): u['terms' if head == 'term' else 'explanations'][int(tail)]['art'] = text
    elif head.startswith('story'):
        n = int(head[5:] or 0); s = u['story'] if n == 0 else u['more_stories'][n - 1]
        s['art'][0 if int(tail) == 0 else int(tail) - 1] = text
    elif head == 'flow':
        x = next(x for k in ('experiments', 'activities', 'projects', 'challenges') for x in u.get(k, []) if x['id'] == tail)
        x['art'] = text
    else: continue
    done.append(key)
json.dump(u, open(f, 'w'), indent=1, ensure_ascii=False)
print('ok', len(done), 'briefs')

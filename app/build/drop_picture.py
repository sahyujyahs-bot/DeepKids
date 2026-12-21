"""Take a weak picture out of a unit so the slot is empty again: python3 app/build/drop_picture.py <unit id> <slot key>...
Removes the slot's entry from the unit's .art.json and deletes its webp."""
import json, os, sys

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
uid, keys = sys.argv[1], sys.argv[2:]
f = os.path.join(APP, 'content', 'units', uid.split('.')[0], uid + '.art.json')
art = json.load(open(f))
for k in keys:
    e = art.pop(k, None)
    if e and e.get('src'):
        p = os.path.join(APP, 'content', e['src'])
        if os.path.exists(p): os.remove(p)
    print('dropped' if e else 'not found', uid, k)
json.dump(dict(sorted(art.items())), open(f, 'w'), indent=1, ensure_ascii=False)

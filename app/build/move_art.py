"""Move a unit's pictures when its cards are split or put in another order, all in one go:
python3 app/build/move_art.py <unit id> expl.7=expl.10 expl.3=-      (- drops the picture)
Dropping takes away that one picture only; moving a card takes its own
pictures (expl.7.0, expl.7.1…) along. A place that is taken and not moved away itself is overwritten."""
import json, os, sys
APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
uid, moves = sys.argv[1], dict(m.split('=') for m in sys.argv[2:])
f = os.path.join(APP, 'content', 'units', uid.split('.')[0], uid + '.art.json')
art, media = json.load(open(f)), os.path.join(APP, 'content')
taken = {}
for key in list(art):
    old = next((m for m in moves if key == m or (moves[m] != '-' and key.startswith(m + '.'))), None)
    if old is None: continue
    entry = art.pop(key); pic = entry if isinstance(entry, str) else entry['src']; p = os.path.join(media, pic)
    data = open(p, 'rb').read(); os.remove(p)
    if moves[old] != '-': taken[moves[old] + key[len(old):]] = (entry, pic, data)
for key, (entry, pic, data) in taken.items():
    src = f'{os.path.dirname(pic)}/{key}{os.path.splitext(pic)[1]}'
    open(os.path.join(media, src), 'wb').write(data)
    art[key] = src if isinstance(entry, str) else {**entry, 'src': src}
json.dump(dict(sorted(art.items())), open(f, 'w'), indent=1, ensure_ascii=False)
print('moved', len(taken), 'pictures')

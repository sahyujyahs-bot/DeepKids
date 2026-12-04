"""Cards in the picked printable games that have no picture.
    python3 app/build/needs_images.py            rewrites app/content/printables/NEEDS_IMAGES.md
    python3 app/build/needs_images.py <unit id>  prints that unit's picked games, card by card (game id, printable no, item no, text)"""
import json, os, sys

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
picks = json.load(open(os.path.join(APP, 'build', 'printables_picks.json')))


def missing():
    for cls, v in picks.items():
        for c in v['games']:
            u = json.load(open(os.path.join(APP, 'content', 'units', c['unit'].split('.')[0], c['unit'] + '.json')))
            g = next(x for x in u['games'] if x['id'] == c['id'])
            cards = [(pn, i, it) for pn, p in enumerate(g['printables']) for i, it in enumerate(p['items'])]
            no = [(pn, i, it if isinstance(it, str) else it.get('f', '')) for pn, i, it in cards
                  if not (isinstance(it, dict) and (it.get('img') or {}).get('src'))]
            if no: yield cls, c['unit'], g, no, len(cards)


if len(sys.argv) > 1:
    for cls, unit, g, no, n in missing():
        if unit == sys.argv[1]:
            print(f"{unit} game {g['id']} {g['title']}")
            for pn, i, t in no: print(f'  p{pn} i{i}: {t}')
    sys.exit()
out = ['# Printable games: cards that still need a picture',
       'Picked games only. A card listed here prints with its word only. Add `img: {src, credit}` to the card in the unit file, '
       'then run `python3 app/build/pick_printables.py` and `node app/build/make_printables.js <app url> app/content/printables`.']
last = None
for cls, unit, g, no, n in missing():
    if cls != last: out += ['', f'## Class {cls}']; last = cls
    out.append(f"- **{g['title']}** (`{unit}`, game {g['id']}): {len(no)} of {n} cards: " + '; '.join(t[:40] for _, _, t in no))
open(os.path.join(APP, 'content', 'printables', 'NEEDS_IMAGES.md'), 'w').write('\n'.join(out) + '\n')
print('wrote', sum(len(m[3]) for m in missing()), 'cards still without a picture')

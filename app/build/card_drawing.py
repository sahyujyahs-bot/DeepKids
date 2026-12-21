"""Put a drawn picture on a printed card: python3 app/build/card_drawing.py <unit id> <game id> <printable no> <item no> <file.png> [--credit "..."]
The drawing is saved (at most 800 px wide, JPEG; make the PNG from an SVG with node app/build/drawings_py/render_svg.js <folder>) in app/content/media/cards/ and set as the card's img with the credit
"drawn for DeepKids" (the same file names and shape free_images.py card uses). Card text and backs are not changed."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picture

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
uid, gid, pn, it, src = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
credit = sys.argv[sys.argv.index('--credit') + 1] if '--credit' in sys.argv else 'drawn for DeepKids'
f = os.path.join(APP, 'content', 'units', uid.split('.')[0], uid + '.json'); u = json.load(open(f))
p = next(g for g in u['games'] if g['id'] == gid)['printables'][pn]
name = f"{uid.split('.')[-2]}-{uid.split('.')[-1]}-{gid}-{pn}-{it:02d}.jpg"   # the level is in the name: two levels of one topic must never share a file
picture.save(src, os.path.join(APP, 'content', 'media', 'cards', name))
item = p['items'][it]
item = item if isinstance(item, dict) else {'f': item}
item['img'] = {'src': 'media/cards/' + name, 'credit': credit}
p['items'][it] = item
json.dump(u, open(f, 'w'), indent=1, ensure_ascii=False)
print('ok', name)

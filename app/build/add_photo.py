"""Add a real, credited free-licence photo to a unit's "Real pictures" section.
  python3 app/build/add_photo.py <unit id> <id from free_images.py search> "<one plain sentence about what it shows>"
The picture is fetched and saved by free_images.py, then listed in <unit id>.photos.json with its credit."""
import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(os.path.dirname(here))
unit, pid, caption = sys.argv[1:4]
pf = f'{root}/app/content/units/sci/{unit}.photos.json'; af = f'{root}/app/content/units/sci/{unit}.art.json'
photos = json.load(open(pf)) if os.path.exists(pf) else []
key = f'photo.{len(photos)}'
r = subprocess.run([sys.executable, f'{here}/free_images.py', 'slot', unit, key, pid], cwd=root, capture_output=True, text=True)
print(r.stdout.strip()[-300:], r.stderr.strip()[-300:])
art = json.load(open(af)); e = art.pop(key, None)
if not e: sys.exit('not saved')
photos.append({'src': e['src'], 'caption': caption, 'credit': e['credit']})
json.dump(art, open(af, 'w'), indent=1, ensure_ascii=False); open(af, 'a').write('\n')
json.dump(photos, open(pf, 'w'), indent=1, ensure_ascii=False); open(pf, 'a').write('\n')
print('added', key, e['credit'])

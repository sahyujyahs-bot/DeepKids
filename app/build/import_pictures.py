"""Add pictures a person found and saved into a folder: <unit id>__<slot>.jpg (png, webp, jpeg work too).
python3 app/build/import_pictures.py <folder>   (run from the repo root)
An optional <folder>/credits.csv (columns: file, credit) names where each came from, for example
"Photo: Jane Doe, Pexels". A picture with no row there is credited "Free photo, found for DeepKids". A slot that already
has a picture is left alone. Pictures are saved at most 800 px wide as WebP, the same as every other picture."""
import csv, glob, os, subprocess, sys

folder = sys.argv[1]
credit = {}
cf = os.path.join(folder, 'credits.csv')
if os.path.exists(cf):
    for r in csv.DictReader(open(cf, encoding='utf-8-sig')): credit[r['file'].strip()] = r['credit'].strip()
here = os.path.dirname(os.path.abspath(__file__)); n = bad = 0
for f in sorted(glob.glob(os.path.join(folder, '*'))):
    name = os.path.basename(f); stem, ext = os.path.splitext(name)
    if ext.lower() not in ('.jpg', '.jpeg', '.png', '.webp') or '__' not in stem: continue
    uid, key = stem.split('__', 1)
    r = subprocess.run([sys.executable, os.path.join(here, 'add_drawing.py'), uid, key, f, '--credit', credit.get(name, 'Free photo, found for DeepKids')],
                       capture_output=True, text=True)
    if r.returncode: bad += 1; print('skipped', name, (r.stderr or r.stdout).strip()[-80:])
    else: n += 1
print(f'added {n}, skipped {bad}')

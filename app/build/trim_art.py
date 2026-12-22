"""Measure every unit picture and every picture on a printable card, so the app can show it without empty margins and without cropping it.
python3 app/build/trim_art.py   (run from the repo root; only measures pictures not measured yet)

For each entry of app/content/units/<subj>/<unit id>.art.json it adds
  "ar":   width / height of the part of the picture worth showing,
  "crop": [left, top, width, height] as fractions of the file, only when plain light margins can be cut off.
(a card's picture is {src, credit} inside the unit's games; it gets the same two fields).
The picture files are never changed: the app shows the cropped part (see fxImg in app/src/js/11-units.js)."""
import glob, json, os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image

MEDIA = 'app/content/'
TOL = 28  # how far from the margin colour a pixel must be to count as picture
KEEP = 0.015  # margin left round the picture, as a fraction of its size
SMALL = 0.03  # a margin smaller than this on every side is not worth cutting


def measure(src):
    p = MEDIA + src
    if not os.path.exists(p): return src, None
    try: a = np.asarray(Image.open(p).convert('RGB')).astype(int)
    except Exception: return src, None  # an svg or a damaged file: left as it is
    h, w = a.shape[:2]
    edge = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    c = np.median(edge, axis=0)
    box = (0, 0, w, h)
    if c.mean() >= 200:
        d = np.abs(a - c).max(axis=2) > TOL
        ys, xs = np.where(d.any(1))[0], np.where(d.any(0))[0]
        if len(ys) and len(xs):
            pad = round(KEEP * max(w, h))
            box = (max(xs[0] - pad, 0), max(ys[0] - pad, 0), min(xs[-1] + 1 + pad, w), min(ys[-1] + 1 + pad, h))
    l, t, r, b = box
    if min(l / w, t / h, (w - r) / w, (h - b) / h) < SMALL and (r - l) * (b - t) > 0.9 * w * h: box = (0, 0, w, h)
    l, t, r, b = box
    return src, {'ar': round((r - l) / (b - t), 3),
                 'crop': None if box == (0, 0, w, h) else [round(l / w, 4), round(t / h, 4), round((r - l) / w, 4), round((b - t) / h, 4)]}


def card_pictures(u):
    """every {src, credit} picture on a printable card of a unit"""
    return [it['img'] for g in u.get('games', []) for p in g.get('printables', []) for it in p.get('items', [])
            if isinstance(it, dict) and isinstance(it.get('img'), dict)]


def save_json(f, d, text):
    indent = 2 if text.startswith('{\n  "') else 1
    with open(f, 'w') as o: o.write(json.dumps(d, indent=indent, ensure_ascii=False) + ('\n' if text.endswith('\n') else ''))


def fit(v, m):
    v['ar'] = m['ar']
    v.pop('crop', None)
    if m['crop']: v['crop'] = m['crop']
    return 1, 1 if m['crop'] else 0


if __name__ == '__main__':
    files = sorted(glob.glob(MEDIA + 'units/*/*.art.json'))
    arts = {f: json.load(open(f)) for f in files}
    ufiles = [f for f in sorted(glob.glob(MEDIA + 'units/*/*.json')) if not f.endswith(('.art.json', '.photos.json', '.models.json', 'steps.json'))]
    units = {}
    for f in ufiles:
        t = open(f).read(); d = json.loads(t)
        if isinstance(d, dict) and any('ar' not in i for i in card_pictures(d)): units[f] = (d, t)
    todo = sorted({v['src'] for a in arts.values() for v in a.values() if isinstance(v, dict) and 'ar' not in v}
                  | {i['src'] for d, _ in units.values() for i in card_pictures(d) if 'ar' not in i})
    with Pool() as pool: got = dict(pool.imap_unordered(measure, todo, chunksize=200))
    n = c = 0
    for f, a in arts.items():
        for k, v in a.items():
            if not isinstance(v, dict) or 'ar' in v or not got.get(v['src']): continue
            dn, dc = fit(v, got[v['src']]); n += dn; c += dc
        with open(f, 'w') as o: o.write(json.dumps(a, indent=1, ensure_ascii=False) + '\n')
    for f, (d, t) in units.items():
        for i in card_pictures(d):
            if 'ar' in i or not got.get(i['src']): continue
            dn, dc = fit(i, got[i['src']]); n += dn; c += dc
        save_json(f, d, t)
    print(f'{n} pictures measured, {c} with margins to cut')

"""Code-drawn India MAPS (batch h469) from Natural Earth (public domain), India's own point of view.
python3 app/build/drawings_py/map_h469.py <out dir>   writes <unit id>__<slot key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h443 as M
from map_h443 import (CN, IND_RINGS, india, fin, Fmap, centred, clock, rings_of, pathd, T, pin, arrowl, thickline, pts, wrap,
                      INK, OCEAN, RED, YEL, BLUE, NIGHT, GREEN, BROWN, W, parrow, path_ll, smooth)
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

# coast runs: India's ring points that are not shared with a neighbour's border
_nb = set()
for c in CN:
    if c['properties']['ADM0_A3'] != 'IND':
        for r in rings_of(c['geometry']):
            for x, y in r: _nb.add((round(x * 20), round(y * 20)))
def _border(p):
    a, b = round(p[0] * 20), round(p[1] * 20)
    return any((a + i, b + j) in _nb for i in (-1, 0, 1) for j in (-1, 0, 1))
def coast_runs():
    runs = []
    for r in IND_RINGS:
        cur = []
        for p in r:
            if _border(p):
                if len(cur) > 1: runs.append(cur)
                cur = []
            else: cur.append(p)
        if len(cur) > 1: runs.append(cur)
    return runs
def coast(f, col, w):
    return ''.join(f'<path d="{f.path(r, False)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>' for r in coast_runs())

def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#f4f7fb" stroke="{INK}" stroke-width="3.5"><ellipse cx="0" cy="0" rx="30" ry="14"/>'
            f'<circle cx="-12" cy="-12" r="14"/><circle cx="8" cy="-16" r="17"/></g>')
def drops(x, y):
    return ''.join(f'<path d="M{x+dx},{y+dy} q-4,8 0,10 q4,-2 0,-10z" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/>' for dx, dy in ((-14, 0), (0, 10), (14, 0), (-6, 22), (8, 24)))

# ---- time zones: one clock time, sunrise in the east, dark in the west
f = centred(480, 67, 99, 6, 37.5, 90)
x0, y0 = f.P(67, 37.5)
night = (f'<rect x="{f.x}" y="{f.y}" width="{f.P(83,0)[0]-f.x:.0f}" height="{f.h}" fill="{NIGHT}" fill-opacity=".45"/>')
mid = f.P(89.5, 0)[0]
line = thickline([(mid, f.y), (mid, f.y + f.h)], RED, 4, '4 9')
stars = ''.join(f'<circle cx="{sx}" cy="{sy}" r="3" fill="#fff6c0"/>' for sx, sy in ((f.x + 20, f.y + 30), (f.x + 60, f.y + 80), (f.x + 40, f.y + 150), (f.x + 90, f.y + 60)))
sun = f'<g transform="translate({f.x+f.w-30} {f.y+290}) scale(.8)">{M.L.sun_at(0, 0)}</g>'
body = india(f, {'_all': '#d7ebb8'}) + fin(f, night + line + stars) + sun
body += clock(f.x - 90, 480, 56, 6, 0) + clock(f.x + f.w + 90, 480, 56, 6, 0)
body += T(f.x - 90, 565, 'West: still dark') + T(f.x + f.w + 90, 565, 'East: sunrise')
body += T(mid - 8, f.y + 24, 'Second zone?', 's', 'end')
put('sci.day-night-seasons.time-zones.L5', 'expl.14', body + T(400, 44, 'Same clock time, two skies', 't'))

# ---- national parks
f = centred(500, 67, 99, 6, 37.5, 66)
parks = [('Gir: lion', 70.8, 21.1, 'start', -14, 'end'), ('Ranthambore: tiger', 76.4, 26.0, 'end', -16, 'end'),
         ('Kaziranga: rhino', 93.4, 26.6, 'end', -16, 'end'), ('Chilika: birds', 85.3, 19.7, 'start', 6, 'start')]
lab = ''
for n, lo, la, _, dx, a in parks:
    x, y = f.P(lo, la); lab += T(x + (14 if a == 'start' else -14), y + 5, n, 's', a)
body = india(f, {'_all': '#d7ebb8'}) + fin(f, ''.join(pin(*f.P(lo, la), RED, 9) for _, lo, la, *_ in parks)) + lab
put('sci.habitats.lands-and-lives.L5', 'expl.11', body + T(400, 40, 'Four parks, four lives', 't'))

# ---- coastline length
f = centred(500, 67, 99, 5.5, 37.5, 66)
body = india(f, {'_all': '#d7ebb8'}) + fin(f, coast(f, BLUE, 6))
cx, cy = f.x + f.w + 20, 330
ruler = (f'<g transform="translate({cx} {cy}) rotate(-90)"><rect x="-60" y="-14" width="120" height="28" fill="#f6c744" stroke="{INK}" stroke-width="3.5"/>'
         + ''.join(f'<line x1="{k}" y1="-14" x2="{k}" y2="{-4 if k % 20 else 2}" stroke="{INK}" stroke-width="2.5"/>' for k in range(-50, 60, 10)) + '</g>')
put('sci.planet-earth.landforms.L5', 'term.10', body + ruler + T(400, 40, 'India\'s whole coast: about 11,100 km', 't'))

# ---- monsoon arrow
def monsoon(uid, key, title, labels, dry=False):
    f = centred(480, 58, 99, 5.5, 37.5, 80)
    sw = parrow(f, [(60, 7), (66, 9.5), (71, 13), (75.2, 16.5), (79, 20.5)], BLUE, 14)
    body = india(f, {'_all': '#d7ebb8'}) + fin(f, sw)
    if dry:
        ne = parrow(f, [(98.5, 31), (92, 28.5), (86.5, 26)], '#8fa9bd', 5)
        body = india(f, {'_all': '#cdb48a'}) + fin(f, coast(f, GREEN, 11) + sw + ne)
    else:
        for lo, la in ((74.6, 14.3), (76.6, 18.6), (73.4, 18.9)):
            x, y = f.P(lo, la); body += cloud(x, y - 22, .9) + drops(x, y)
    for x, y, s, a in labels(f): body += T(x, y, s, 's', a)
    put(uid, key, body + T(400, 44, title, 't'))
monsoon('sci.weather.monsoon-and-oceans.L5', 'term.0', 'The rain-bringing wind',
        lambda f: [(*f.P(59.5, 12.5), 'south-west wind', 'start'), (*f.P(59.5, 35), 'June to September', 'start'), (*f.P(80.5, 8), "most of India's rain", 'start')])
monsoon('sci.weather.wind-and-air.L5', 'term.23', 'Wet wind and dry wind',
        lambda f: [(*f.P(59.5, 12.5), 'wet wind June to September', 'start'), (*f.P(92, 32.5), 'dry wind', 'middle')], True)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

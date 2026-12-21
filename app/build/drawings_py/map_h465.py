"""Code-drawn MAPS (batch h465) from Natural Earth and Bird's plate model (public domain). India and its neighbours use
India's own point of view (ne_10m_admin_0_countries_ind); world maps take their land from the same file.
python3 app/build/drawings_py/map_h465.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE
from map_h443 import Fmap, centred, region, india, fin, ell, parrow, path_ll, smooth, CN, GEO, W, GREEN, SAND, BROWN
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def sm(x, y, s, a='middle'): return f'<text class="s" x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" style="font-size:17px">{s}</text>'

WORLD = [r for c in CN for r in rings_of(c['geometry'])]          # all land, India's own view
PLATES = json.load(open(GEO + 'PB2002_plates.json'))['features']
RIVERS = json.load(open(GEO + 'ne_10m_rivers.geojson'))['features']
def plate_rings(code): return [r for p in PLATES if p['properties']['Code'] == code for r in rings_of(p['geometry'])]
def river_lines(*names):
    return [l for r in RIVERS if r['properties']['name'] in names
            for l in ([r['geometry']['coordinates']] if r['geometry']['type'] == 'LineString' else r['geometry']['coordinates'])]
def world(f, land=LAND): return f.base(WORLD, land)

# ---------- time zones: one line through India ----------
f = centred(500, 67, 99, 5.5, 37.5, 60)
x = f.P(82.5, 0)[0]
put('sci.day-night-seasons.time-zones.L5', 'term.36', india(f) + fin(f, thickline([(x, f.y), (x, f.y + f.h)], RED, 5, '10 8'))
    + sm(x + 10, f.y + 50, '82.5°E', 'start') + T(400, 40, 'The line for India time', 't'))

# ---------- electricity: a line of pylons from Chhattisgarh to Tamil Nadu ----------
def pylon(x, y, s=1):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-9,16 L0,-16 L9,16 M-6,6 H6 M-12,-10 H12" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>')
f = centred(500, 66, 99, 5.5, 37.5, 60)
a, b = f.P(83.4, 21.9), f.P(78.0, 11.1)
route = [(a[0] + (b[0] - a[0]) * k / 4, a[1] + (b[1] - a[1]) * k / 4) for k in range(5)]
house = (f'<g transform="translate({b[0]+4:.0f} {b[1]+6:.0f})"><polygon points="-14,0 0,-14 14,0" fill="{RED}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
         f'<rect x="-11" y="0" width="22" height="16" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/></g>')
put('sci.electricity.current-and-resistance.L5', 'expl.12', india(f) + fin(f, thickline(route, INK, 2.5) + ''.join(pylon(*p, 1.6) for p in route[1:-1]) + house
    + pin(*a, RED, 8))
    + sm(a[0] + 18, a[1] - 14, '800,000 V', 'start') + sm(b[0] + 26, b[1] + 22, '230 V', 'start') + sm(route[2][0] + 34, route[2][1] + 6, '400,000 V', 'start')
    + T(400, 40, 'Power travels along high-voltage lines', 't'))

# ---------- how diseases spread: marks on every continent ----------
f = Flat(20, 110, 760, 420, -180, 180, -90, 90)
f = Flat(20, 120, 760, 380, -180, 180, -90, 90)
dots = [(95, 38), (15, 50), (20, 5), (-100, 42), (-60, -12), (135, -25), (20, -78)]
put('sci.health.how-diseases-spread.L5', 'term.7', world(f) + f.end(''.join(pin(*f.P(*p), RED, 9) for p in dots)) + T(400, 70, 'Marks on every continent', 't'))

# ---------- plates ----------
PCOL = '#e9dfbf'
def plates_fill(f, indian=True):
    s = ''
    for p in PLATES:
        c = p['properties']['Code']
        fill = '#f2a516' if c == 'IN' and indian else 'none'
        s += f'<g fill="{fill}" fill-opacity=".75" stroke="#b5391c" stroke-width="2" fill-rule="evenodd">' + ''.join(f'<path d="{f.path(r)}"/>' for r in rings_of(p['geometry'])) + '</g>'
    return s
f = Flat(20, 110, 760, 400, -180, 180, -70, 85)
arrows = {'PA': [(-140, 10), (-168, 28)], 'NA': [(-95, 50), (-120, 42)], 'SA': [(-52, -12), (-68, -12)], 'NZ': [(-104, -18), (-84, -18)],
          'EU': [(55, 60), (85, 55)], 'AF': [(12, 2), (28, 15)], 'AR': [(40, 20), (45, 33)], 'IN': [(76, 8), (84, 26)], 'AU': [(128, -28), (140, -10)]}
ar = ''.join(arrowl([f.P(*p) for p in ps], RED if k == 'IN' else INK, 6) for k, ps in arrows.items())
lab = [('Pacific', -145, -10), ('N America', -100, 64), ('S America', -55, -30), ('Africa', 15, -14), ('Eurasia', 90, 68), ('India', 86, 5), ('Australia', 135, -40)]
put('sci.planet-earth.volcanoes-and-earthquakes.L4', 'expl.1', world(f) + plates_fill(f)
    + f.end(ar + ''.join(sm(*f.P(lo, la), n) for n, lo, la in lab)) + T(400, 70, 'The Earth’s plates, and which way they move', 't'))

# structure of the Earth: plate edges above, a slice of the top 300 km below
f = Flat(180, 80, 440, 215, -180, 180, -70, 85)
cx0, cx1, y0 = 120, 680, 335
tail = [(-180, 0)]
slab = (f'<rect x="{cx0}" y="{y0}" width="{cx1-cx0}" height="70" fill="#e9b872" stroke="{INK}" stroke-width="4"/>'
        f'<rect x="{cx0}" y="{y0}" width="{cx1-cx0}" height="10" fill="#8a5a3a" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="{cx0}" y="{y0+70}" width="{cx1-cx0}" height="140" fill="#f28c28" fill-opacity=".55" stroke="{INK}" stroke-width="4"/>')
put('sci.planet-earth.structure-of-earth.L4', 'expl.15', f.base(WORLD) + f.end(''.join(
    f'<g fill="none" stroke="{RED}" stroke-width="2">' + ''.join(f'<path d="{f.path(r)}"/>' for r in rings_of(p['geometry'])) + '</g>' for p in PLATES))
    + slab + sm(400, y0 + 44, 'Stiff slab: crust and upper mantle') + sm(400, y0 + 148, 'Soft layer, flows slowly')
    + sm(cx0 - 8, y0 + 6, '0 km', 'end') + sm(cx0 - 8, y0 + 214, '300 km', 'end') + sm(cx1 + 8, y0 + 8, 'crust', 'start')
    + T(400, 56, 'The top 300 km, with plate edges above', 't'))

# ---------- rivers: the Ganga and her helpers ----------
f = Fmap(120, 100, 450, 73, 92, 21, 33)
names = [('Ganges', BLUE, 7), ('Yamuna', BLUE, 4.5), ('Chambal', BLUE, 3.5), ('Gandak', BLUE, 3.5), ('Ghäghara', BLUE, 3.5), ('Son', BLUE, 3.5), ('Brahmaputra', BLUE, 5)]
rv = ''
for n, c, w in names:
    for l in river_lines(n):
        rv += thickline([f.P(*p) for p in l], c, w)
def at(n, lo):
    best = min((p for l in river_lines(n) for p in l), key=lambda p: abs(p[0] - lo)); return best
lb = [('Ganga', 'Ganges', 82.0, 28, -22, 'end'), ('Yamuna', 'Yamuna', 78.0, 14, -30, 'end'), ('Chambal', 'Chambal', 77.2, 0, 22, 'middle'),
      ('Gandak', 'Gandak', 84.5, 16, -26, 'start'), ('Son', 'Son', 83.2, 0, 24, 'middle')]
txt = ''
for t, n, lo, dx, dy, an in lb:
    p = at(n, lo); q = f.P(*p); txt += sm(q[0] + dx, q[1] + dy, t, an)
put('sci.water.rivers.L5', 'expl.3', india(f, {'_all': '#e9f3d5'}) + fin(f, rv) + txt + T(400, 60, 'A river like a tree', 't'))

# ---------- Indian Ocean Dipole ----------
f = Fmap(20, 80, 500, 35, 112, -25, 35)
put('sci.weather.monsoon-and-oceans.L5', 'term.24', region(f) + f.end(ell(f, 63, -2, 12, 8, RED, .5) + ell(f, 92, -5, 8, 6, BLUE, .5)
    + parrow(f, [(60, 6), (66, 12), (72, 17)], ORG, 8)) + sm(*f.P(63, -2), 'west warm') .replace('<text', '<text dy="34"') + sm(*f.P(92, -5), 'east cool').replace('<text', '<text dy="34"')
    + sm(*f.P(78, 22), 'India').replace('<text', '<text dx="30" dy="-14"') + T(400, 50, 'Indian Ocean Dipole', 't'))

# ---------- human origins: jars of beads along the route out of Africa ----------
f = Flat(20, 110, 760, 380, -180, 180, -60, 80)
def jar(x, y, n):
    cols = ['#e8593b', '#f6c744', '#4aa3df', '#5fae4a', '#8a4fb3', '#f28c28'][:n]
    beads = ''.join(f'<circle cx="{x-14+(k%3)*14}" cy="{y-8+(k//3)*16 if False else y-6+(k//3)*14}" r="6" fill="{cols[k%n]}"/>' for k in range(6))
    return (f'<path d="M{x-24},{y-24} L{x-24},{y+16} Q{x-24},{y+26} {x-14},{y+26} L{x+14},{y+26} Q{x+24},{y+26} {x+24},{y+16} L{x+24},{y-24}" fill="#fff6e0" fill-opacity=".85" stroke="{INK}" stroke-width="3.5"/>'
            f'<rect x="{x-27}" y="{y-30}" width="54" height="8" fill="{BROWN}" stroke="{INK}" stroke-width="3"/>' + beads)
r1 = [(25, 8), (45, 24), (78, 20), (104, 10), (120, -2), (135, -25)]
r2 = [(100, 45), (150, 60), (180, 66)]
r3 = [(-180, 66), (-125, 52), (-100, 30), (-75, -12)]
rt = ''.join(arrowl(path_ll(f, smooth(r)), RED, 5) for r in (r1, r2, r3)) if False else ''
rt = arrowl(path_ll(f, smooth(r1)), RED, 5) + thickline(path_ll(f, smooth([(95, 40), (135, 53), (180, 62)])), RED, 5) + arrowl(path_ll(f, smooth([(-180, 62), (-130, 50), (-100, 28), (-75, -12)])), RED, 5)
jars = [(20, 5, 6, (-60, 60)), (62, 24, 5, (0, 0)), (135, -25, 3, (-30, 0)), (-75, -12, 2, (30, 0))]
jr = ''
js = [((300, 400), (20, 2), 6), ((470, 440), (78, 20), 5), ((700, 420), (135, -25), 3), ((90, 400), (-78, -8), 2)]
for (jx, jy), (lo, la), n in js:
    px, py = f.P(lo, la); jr += thickline([(jx, jy), (px, py)], INK, 2.5, '4 6') + pin(px, py, RED, 7)
for (jx, jy), _, n in js: jr += jar(jx, jy, n)
put('sci.evolution.human-origins.L4', 'expl.12', world(f) + f.end(rt + jr) + T(400, 56, 'Fewer colours the further from Africa', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

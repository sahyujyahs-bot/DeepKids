"""Code-drawn MAPS (batch h464) from Natural Earth and Bird 2003 plate data (public domain). India and its neighbours
use India's own point of view (ne_10m_admin_0_countries_ind). Reuses the helpers of map_h443 and l45_h320.
python3 app/build/drawings_py/map_h464.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
from l45_h320 import Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE
import map_h443 as M
from map_h443 import Fmap, india, region, pathd, CN, GEO, SAND, GREEN, W
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

# every globe and world map here uses India's own outline
ALL = [r for c in CN for r in rings_of(c['geometry'])]
L.LAND_RINGS = ALL

def npin(x, y, n, col=RED, r=13):
    return pin(x, y, col, r) + f'<text x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle" style="font:700 17px sans-serif;fill:#fff">{n}</text>'
def cloud(x, y, s=1, col='#ffffff'):
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s})" fill="{col}" stroke="{INK}" stroke-width="3"><circle cx="-22" cy="4" r="16"/>'
            f'<circle cx="0" cy="-8" r="21"/><circle cx="22" cy="4" r="16"/><rect x="-22" y="4" width="44" height="16" stroke="none"/>'
            f'<path d="M-38,20 L38,20" stroke="{INK}"/></g>')
def drops(x, y, n, s=1):
    return ''.join(f'<line x1="{x+k*14*s-(n-1)*7*s:.0f}" y1="{y+4:.0f}" x2="{x+k*14*s-(n-1)*7*s-4:.0f}" y2="{y+18*s:.0f}" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for k in range(n))
def bird(x, y, s=1, col=INK):
    return f'<path d="M{x-9*s:.0f},{y-5*s:.0f} Q{x-4*s:.0f},{y+1*s:.0f} {x:.0f},{y+2*s:.0f} Q{x+4*s:.0f},{y+1*s:.0f} {x+9*s:.0f},{y-5*s:.0f}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>'

# ================= midday comes first in the east =================
f = Fmap(250, 70, 480, 67, 99, 5.5, 37.5)
cities = [('Dibrugarh', 94.9, 27.5), ('Kolkata', 88.36, 22.57), ('Chennai', 80.27, 13.08), ('Delhi', 77.2, 28.6), ('Bhuj', 69.67, 23.25)]
cities[3], cities[2] = cities[3], cities[2]
order = [cities[0], cities[1], cities[3], cities[2], cities[4]]
order = sorted(cities, key=lambda c: -c[1])
ar = ''.join(arrowl([f.P(a[1], a[2]), f.P(b[1], b[2])], INK, 4, '2 9') for a, b in zip(order, order[1:]))
lab = {'Dibrugarh': (-22, 6, 'end'), 'Kolkata': (-22, 6, 'end'), 'Chennai': (22, 6, 'start'), 'Delhi': (22, 6, 'start'), 'Bhuj': (-22, 6, 'end')}
pins = ''.join(npin(*f.P(lo, la), i + 1) for i, (n, lo, la) in enumerate(order))
tx = ''.join(T(f.P(lo, la)[0] + lab[n][0], f.P(lo, la)[1] + lab[n][1], n, 's', lab[n][2]) for n, lo, la in order)
put('sci.day-night-seasons.time-zones.L5', 'setup.e1.2', india(f, {'_all': '#d7ebb8'}) + f.end(ar + pins) + tx
    + T(400, 40, 'Midday reaches the east first', 't') + T(120, 300, '1 = first,', 's', 'middle') + T(120, 328, '5 = last', 's', 'middle'))

# ================= conservation: where the animals live =================
f = Fmap(250, 70, 480, 67, 99, 5.5, 37.5)
sp = [('Snow leopard', 77.6, 34.0, 'end', -16, -10), ('Tiger', 80.6, 22.3, 'end', -16, 5), ('Purple frog', 77.1, 10.1, 'end', -16, 30),
      ('River dolphin', 85.3, 19.7, 'start', 18, 6), ('Coral reef', 92.7, 11.7, 'start', 18, 6)]
cols = [BLUE, ORG, PURPLE, '#3b8fd4', '#e0508a']
put('sci.environment.conservation.L5', 'expl.0', india(f, {'_all': '#d7ebb8'}) + f.end(''.join(pin(*f.P(lo, la), c, 11) for (_, lo, la, *_), c in zip(sp, cols)))
    + ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's', a) for n, lo, la, a, dx, dy in sp) + T(400, 40, 'Where they live in India', 't'))

# ================= Amur falcons =================
f = Flat(20, 80, 760, 440, 5, 135, -40, 60)
route = M.smooth([(127, 50), (112, 40), (96, 27.5), (82, 19), (66, 13), (48, 6), (38, -6), (30, -20), (27, -28)], 8)
rp = [f.P(*p) for p in route]
birds = ''.join(bird(*f.P(*p), 1.3) for p in [(120, 46), (104, 34), (88, 22), (74, 15), (57, 10), (42, 0), (34, -13)])
put('sci.habitats.habitats.L4', 'term.29', f.base(ALL, '#cfe5b0', False, OCEAN) + f.end(arrowl(rp, RED, 6) + birds + pin(*f.P(94.5, 26.2), RED, 8))
    + T(660, 130, 'East Asia', 't') + T(185, 470, 'southern Africa', 't') + T(f.P(94.5, 26.2)[0] - 14, f.P(94.5, 26.2)[1] + 34, 'Nagaland') + T(430, 330, 'Amur falcons', 't', 'middle')
    .replace('class="t"', 'class="t" fill="#b8321a"'))

# ================= Sri Lanka joined to India =================
f = Fmap(120, 70, 480, 75.5, 84, 5.5, 13)
cx0, cy0 = f.P(79.25, 9.25); cx1, cy1 = f.P(80.05, 9.05)
strip = thickline([(cx0, cy0), (cx1, cy1)], '#d9c27a', 16, None) + thickline([(cx0, cy0), (cx1, cy1)], INK, 3, '2 7')
put('sci.habitats.where-life-lives.L5', 'term.8', region(f, LAND) + f.end(strip) + T(f.P(79.65, 9.15)[0], f.P(79.65, 9.15)[1] - 28, 'dry land in the ice age', 's')
    + T(f.P(77.6, 10.9)[0], f.P(77.6, 10.9)[1], 'India', 't') + T(f.P(80.9, 7.4)[0] + 8, f.P(80.9, 7.4)[1], 'Sri Lanka', 't', 'middle') + T(400, 40, 'India and Sri Lanka were joined', 't'))

# ================= Central Highlands and Deccan =================
f = Fmap(250, 70, 480, 67, 99, 5.5, 37.5)
nar = [r for ft in json.load(open(GEO + 'ne_10m_rivers.geojson'))['features'] if ft['properties'].get('name') == 'Narmada' for r in
       ([ft['geometry']['coordinates']] if ft['geometry']['type'] == 'LineString' else ft['geometry']['coordinates'])]
rv = ''.join(thickline([f.P(*p) for p in r], BLUE, 6) for r in nar)
alv = [(77.2, 28.6), (76.6, 27.55), (75.2, 26.5), (74.6, 25.6), (73.7, 24.6), (72.7, 24.6), (72.4, 24.2)]
mt = thickline([f.P(*p) for p in alv], '#a0693a', 8, '1 11')
put('sci.planet-earth.landforms.L5', 'expl.12', india(f, {'_all': '#e6efc9'}) + f.end(rv + mt)
    + T(f.P(81.5, 25.8)[0], f.P(81.5, 25.8)[1], 'Central Highlands', 't') + T(f.P(78.2, 15.5)[0], f.P(78.2, 15.5)[1], 'Deccan', 't')
    + T(f.P(72.4, 24.9)[0] - 14, f.P(72.4, 24.9)[1] - 14, 'Aravalli', 's', 'end') + T(f.P(76.5, 22.6)[0], f.P(76.5, 22.6)[1] + 26, 'Narmada', 's')
    + T(400, 40, 'North and south of the Narmada', 't'))

# ================= Indian plate on a cracked globe =================
PL = {ft['properties']['Code']: ft['geometry'] for ft in json.load(open(GEO + 'PB2002_plates.json'))['features']}
major = ('AF', 'AN', 'SO', 'IN', 'AU', 'EU', 'NA', 'SA', 'NZ', 'PA', 'AR', 'CO', 'CA', 'SU', 'PS')
g = Globe(400, 320, 235, 8, 85)
cr = ''
for c in major:
    for r in rings_of(PL[c]):
        if c == 'IN' and g.ring(r): cr += f'<path d="{g.ring(r)}" fill="#3f9a3a" fill-opacity=".75" stroke="none"/>'
        seg = [r[0]]
        for a, b in zip(r, r[1:]):
            if abs(b[0] - a[0]) > 180: cr += g.curve([tuple(q) for q in seg], '#7a2a1a', 4.5); seg = []
            seg.append(b)
        cr += g.curve([tuple(q) for q in seg], '#7a2a1a', 4.5)
put('sci.planet-earth.volcanoes-and-earthquakes.L4', 'term.3', g.full(cr) + T(400, 46, 'Earth’s shell is cracked into plates', 't')
    + T(*(lambda p: (p[0], p[1] + 6))(g.at(78, 14) or (400, 330)), 'Indian plate', 't').replace('class="t"', 'class="t" fill="#1d4d1b"'))

# ================= warm Pacific, India's rain =================
f = Flat(20, 130, 760, 330, 55, 265, -35, 50, shift=True)
rings = [r for r in ALL]
patch = f'<ellipse cx="{f.P(-150, 0)[0]:.0f}" cy="{f.P(-150, 0)[1]:.0f}" rx="95" ry="26" fill="{RED}" fill-opacity=".6" stroke="{RED}" stroke-width="3"/>'
air = M.smooth([(210, 12), (185, 22), (160, 25), (125, 21), (100, 18), (86, 19)], 8)
ic = f.P(80, 17)
cl = cloud(ic[0] - 20, ic[1] - 60, .9) + drops(ic[0] - 20, ic[1] - 34, 2, .9)
put('sci.weather.monsoon-and-oceans.L5', 'term.23', f.base(rings, '#cfe5b0', False, OCEAN) + f.end(patch + arrowl([f.P(*p) for p in air], INK, 6) + cl)
    + T(f.P(-150, 0)[0], f.P(-150, 0)[1] + 58, 'warm patch in Pacific', 's') + T(ic[0] + 20, ic[1] + 62, 'India’s rain changes', 's')
    + T(400, 70, 'A warm sea far away changes the rain', 't'))

# ================= same, on a globe =================
g = Globe(400, 330, 235, 12, 145)
patch = g.shade(-175, -125, -6, 6, RED, .7)
air = [g.P(*p) for p in M.smooth([(210, 12), (188, 20), (165, 25), (130, 22), (100, 18), (86, 19)], 8)]
ic = g.at(80, 17)
put('sci.weather.natural-events.L4', 'expl.11', g.full(patch) + arrowl([(x, y) for x, y, _ in air], INK, 6) + cloud(ic[0] - 10, ic[1] - 56, .8) + drops(ic[0] - 10, ic[1] - 34, 2, .8)
    + T(*(lambda p: (p[0] + 20, p[1] + 50))(g.at(-150, 0)), 'warm patch', 's') + T(ic[0] + 6, ic[1] + 60, 'less rain', 's') + T(400, 46, 'A warm Pacific, air shifted, thinner rain', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn MAPS (batch h463) from Natural Earth (public domain), India's own point of view.
python3 app/build/drawings_py/map_h463.py <out dir>; render with render_svg.js, add with add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h443 as M
from map_h443 import (india, region, fin, centred, Fmap, path_ll, smooth, parrow, put as _unused, T, pin, arrowl, thickline, pts, INK, OCEAN, LAND, RED, ORG, YEL, BLUE, GEO, SAND, W)
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
RIV = json.load(open(GEO + 'ne_10m_rivers.geojson'))['features']
def river(name):
    ls = []
    for f in RIV:
        if f['properties'].get('name') == name:
            g = f['geometry']
            ls += [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
    return ls
def rpath(f, lines): return ''.join(f'<polyline points="{pts([f.P(*p[:2]) for p in l])}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for l in lines)

# ---- time zones: India with the 82.5 E line
f = centred(500, 67, 99, 5.5, 37.5, 80)
x0, y0 = f.P(82.5, 35.5); x1, y1 = f.P(82.5, 7.5)
put('sci.day-night-seasons.time-zones.L5', 'term.11', india(f, {'_all': '#d7ebb8'}) + fin(f, thickline([(x0, y0), (x1, y1)], RED, 5, '12 8') + pin(*f.P(82.58, 25.15), RED, 8))
    + T(x1 + 12, y1 - 10, '82.5° E', 's', 'start') + T(400, 44, 'One line through the middle of India', 't'))

# ---- shadows: sundials along 82.5 E
f = centred(500, 67, 99, 5.5, 37.5, 80)
towns = [('Dibrugarh', 94.9, 27.5, 'end'), ('Mirzapur', 82.58, 25.15, 'middle'), ('Kochi', 76.27, 9.93, 'end'), ('Dwarka', 69.0, 22.24, 'start')]
def dial(x, y, ang):
    a = math.radians(ang)
    return (f'<g><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="17" ry="9" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x:.0f}" y2="{y-22:.0f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x+math.sin(a)*16:.0f}" y2="{y+math.cos(a)*7:.0f}" stroke="#6b4a2a" stroke-width="4" stroke-linecap="round"/></g>')
ang = {'Dibrugarh': -60, 'Mirzapur': -20, 'Kochi': 20, 'Dwarka': 60}
ds = ''.join(dial(*f.P(lo, la), ang[n]) for n, lo, la, _ in towns)
labs = ''.join(T(f.P(lo, la)[0] + (-22 if a == 'end' else 22 if a == 'start' else 0), f.P(lo, la)[1] + (-30 if a == 'middle' else 22), n, 's', a if a != 'middle' else 'middle') for n, lo, la, a in towns)
put('sci.light.shadows.L5', 'expl.10', india(f, {'_all': '#d7ebb8'}) + fin(f, thickline([f.P(82.5, 35.5), f.P(82.5, 7.5)], RED, 4, '12 8') + ds) + labs
    + T(400, 44, 'The same clock time, four shadows', 't'))

# ---- rivers from the Himalaya
f = centred(430, 66, 98, 20, 38, 70)
rv = [river(n) for n in ('Ganges', 'Yamuna', 'Indus', 'Yarlung', 'Brahmaputra')]
allr = [l for r in rv for l in r]
src = [('Gangotri', 79.08, 30.99), ('Indus', 81.4, 31.0), ('Angsi', 82.0, 30.3)]
glac = ''.join(f'<polygon points="{pts([(f.P(lo, la)[0], f.P(lo, la)[1] - 12), (f.P(lo, la)[0] - 10, f.P(lo, la)[1] + 7), (f.P(lo, la)[0] + 10, f.P(lo, la)[1] + 7)])}" fill="#fff" stroke="{INK}" stroke-width="3"/>' for _, lo, la in src)
rg = f'<g stroke="#9cc9ee" stroke-width="10" opacity=".85">{rpath(f, allr)}</g><g stroke="#1f5fa8" stroke-width="2.6">{rpath(f, allr)}</g>'
sl = [('Ganga', 82.5, 25.8, 28), ('Indus', 71.5, 27.0, -34), ('Brahmaputra', 91.5, 25.7, 30)]
put('sci.planet-earth.landforms.L5', 'expl.9', india(f) + fin(f, rg + glac) + T(f.P(79.08, 30.99)[0] - 14, f.P(79.08, 30.99)[1] - 16, 'Gangotri', 's', 'end')
    + T(f.P(81.4, 31)[0] + 8, f.P(81.4, 31)[1] - 20, 'Kailash side', 's', 'start')
    + ''.join(T(f.P(lo, la)[0], f.P(lo, la)[1] + dy, n, 's') for n, lo, la, dy in [('Ganga', 82.8, 25.4, 24), ('Indus', 69.5, 27.5, -10), ('Brahmaputra', 91.0, 26.9, 28)])
    + f'<rect x="40" y="530" width="14" height="14" fill="#9cc9ee"/>' + T(62, 543, 'wet season: wide', 's', 'start')
    + f'<rect x="40" y="560" width="14" height="4" fill="#1f5fa8"/>' + T(62, 568, 'dry season: thin', 's', 'start')
    + T(400, 44, 'Rivers of the north, glacier to sea', 't'))

# ---- cyclone pressure map (Bay of Bengal)
f = centred(480, 74, 100, 2, 28, 80)
cx, cy = f.P(87.5, 15)
arrs = ''
for k in range(8):
    a0 = k * math.pi / 4
    ps = []
    for t in range(0, 11):
        r = 115 - 80 * t / 10; a = a0 + 0.9 * t / 10 * (-1)  # inward, turning anticlockwise as seen from above
        ps.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    arrs += arrowl(ps, '#e8f4ff', 6)
hs = ''.join(T(*f.P(lo, la), 'H', 't') for lo, la in [(78, 5), (96, 4.5), (97, 24)])
put('sci.weather.natural-events.L4', 'term.29', india(f, {'_all': '#d7ebb8'}) + fin(f, arrs) + f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="26" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
    + T(cx, cy + 14, 'L', 't').replace('fill', 'fill') + hs + T(400, 44, 'Air flows in towards low pressure', 't'))

# ---- Amur falcon route
f = centred(470, 20, 100, -36, 40, 85)
route = [(94.5, 26.0), (86, 22.5), (76, 18), (66, 14), (56, 9), (48, 3), (43, -2), (41, -8), (38, -15), (32, -24)]
body = region(f, '#d7ebb8') + fin(f, parrow(f, route, RED, 6, '2 12') + pin(*f.P(94.5, 26.0), RED, 9) + pin(*f.P(32, -24), YEL, 9))
body += T(f.P(94.5, 26)[0], f.P(94.5, 26)[1] - 20, 'Nagaland') + T(*(f.P(64, 18)), 'Arabian Sea') + T(*f.P(22, 2), 'Africa', 't')
put('sci.weather.wind-and-air.L5', 'term.36', body + T(400, 44, 'Amur falcons fly from Nagaland to Africa', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

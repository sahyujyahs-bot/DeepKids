"""Code-drawn MAPS (batch h462) from Natural Earth and PB2002 plates (public domain). India uses India's own point of
view (ne_10m_admin_0_countries_ind). python3 app/build/drawings_py/map_h462.py <out dir>; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
from l45_h320 import Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, mark, INK, OCEAN, RED, ORG, YEL, BLUE
from insects_l3 import wrap

GEO = L.GEO
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
W, SAND = '#ffffff', '#ece3c8'

CN = json.load(open(GEO + 'ne_10m_admin_0_countries_ind.geojson'))['features']
IND_RINGS = [r for f in CN if f['properties']['ADM0_A3'] == 'IND' for r in rings_of(f['geometry'])]
def inbox(r, b):
    xs = [p[0] for p in r]; ys = [p[1] for p in r]
    return max(xs) >= b[0] and min(xs) <= b[1] and max(ys) >= b[2] and min(ys) <= b[3]
def pathd(f, rings): return ''.join(f'<path d="{f.path(r)}"/>' for r in rings)
def Fmap(x, y, h, lon0, lon1, lat0, lat1):
    w = h * (lon1 - lon0) * math.cos(math.radians((lat0 + lat1) / 2)) / (lat1 - lat0)
    return Flat(x, y, round(w), h, lon0, lon1, lat0, lat1)
def centred(h, lon0, lon1, lat0, lat1, y=70):
    w = h * (lon1 - lon0) * math.cos(math.radians((lat0 + lat1) / 2)) / (lat1 - lat0)
    return Fmap(round(400 - w / 2), y, h, lon0, lon1, lat0, lat1)
def india(f, land='#d7ebb8'):
    b = (f.lon0, f.lon1, f.lat0, f.lat1)
    nb = [r for c in CN if c['properties']['ADM0_A3'] != 'IND' for r in rings_of(c['geometry']) if inbox(r, b)]
    return (f'<defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs>'
            f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{OCEAN}"/><g clip-path="url(#{f.id})">'
            f'<g fill="{SAND}" stroke="#b9ad86" stroke-width="1" fill-rule="evenodd">{pathd(f, nb)}</g>'
            f'<g fill="{land}" stroke="{L.COAST}" stroke-width="2" fill-rule="evenodd">{pathd(f, IND_RINGS)}</g>')

# ---- plates on a world map
U = 'sci.planet-earth.structure-of-earth.L4'
PL = json.load(open(GEO + 'PB2002_plates.json'))['features']
col = {'AF': '#f6c744', 'EU': '#9ad07a', 'NA': '#f28c28', 'SA': '#e8a2c0', 'PA': '#4aa3df', 'AN': '#dfe9f0', 'AU': '#c49be0',
       'IN': '#e8593b', 'AR': '#e8c27a', 'NZ': '#7fc56a', 'SO': '#d9b36a', 'CO': '#b6d9ef', 'PS': '#a8c9f0', 'CA': '#f2b6a0'}
f = Flat(20, 110, 760, 380, -180, 180, -90, 90)
pl = ''
for ft in PL:
    c = ft['properties']['Code']
    if True:
        for r in rings_of(ft['geometry']): pl += f'<path d="{f.path(r)}" fill="{col.get(c, "#d6dccb")}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
cl = ''.join(f'<path d="{f.path(r, False)}" fill="none" stroke="#3d4a3a" stroke-width=".9" stroke-opacity=".6"/>' for r in L.COAST_LINES)
nm = [('Pacific', -150, 10), ('North America', -100, 45), ('South America', -60, -15), ('Africa', 20, 5), ('Eurasia', 85, 55),
      ('Australia', 135, -25), ('Antarctica', 0, -80), ('India', 79, 14)]
nt = ''.join(T(*f.P(lo, la), n, 's') for n, lo, la in nm)
put(U, 'term.45', f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="#fff"/>' + pl + cl + f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="none" stroke="{INK}" stroke-width="4"/>'
    + nt + T(400, 66, "Earth's plates, like pieces of a puzzle", 't'))

# ---- globe: equator through Indonesia and the Pacific
g = Globe(400, 330, 235, 5, 135)
put('sci.weather.monsoon-and-oceans.L5', 'term.8', g.full(g.lat(0, col=RED, w=7)) + T(400, 46, 'The Equator', 't')
    + T(*g.P(113, -1)[:2], 'Indonesia').replace('<text', '<text dy="-60"') + T(*g.P(165, 0)[:2], 'Pacific').replace('<text', '<text dy="-40"') + T(*g.P(75, 0)[:2], 'Equator').replace('<text', '<text dy="-14"'))

# ---- Delhi to Tokyo: flight and jet stream
def gc(a, b, n=40):
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    v1 = (math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1)); v2 = (math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2))
    d = math.acos(sum(p * q for p, q in zip(v1, v2))); o = []
    for k in range(n + 1):
        t = k / n; A, B = math.sin((1 - t) * d) / math.sin(d), math.sin(t * d) / math.sin(d)
        x, y, z = [A * p + B * q for p, q in zip(v1, v2)]
        o.append((math.degrees(math.atan2(y, x)), math.degrees(math.asin(z))))
    return o
g = Globe(400, 340, 235, 35, 108)
D, K = (77.2, 28.6), (139.7, 35.7)
route = gc(D, K); jet = [(lo, la + 7 + 3 * math.sin((lo - 77) / 62 * math.pi)) for lo, la in route]
rs = [g.P(*p)[:2] for p in route]; js = [(x, y - 10) for x, y in (g.P(*p)[:2] for p in jet)]
ribbon = ''.join(arrowl(js[i:i + 6], BLUE, 6) for i in range(0, 36, 12))
mid = rs[22]; plane = f'<g transform="translate({mid[0]:.0f} {mid[1]-18:.0f}) rotate(-8)"><path d="M-22,0 L12,-4 L24,0 L12,4Z M-4,0 L-14,-16 L-8,-16 L6,-2Z M-4,0 L-14,16 L-8,16 L6,2Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>'
put('sci.weather.wind-and-air.L5', 'term.28', g.full(thickline(rs, INK, 4, '3 9') + ribbon) + mark(g, *D, RED, 9) + mark(g, *K, RED, 9) + plane
    + T(rs[0][0] - 8, rs[0][1] + 34, 'Delhi') + T(rs[-1][0] + 4, rs[-1][1] + 34, 'Tokyo') + T(js[8][0], js[8][1] - 34, 'jet stream') + T(400, 46, 'A fast river of air above the plane', 't'))

# ---- warm belt and a storm patch
g = Globe(400, 330, 235, 14, 80)
def spiral(cx, cy, r0, turns=2.2):
    return [(cx + r0 * (1 - .9 * k / 59) * math.cos(turns * 2 * math.pi * k / 59), cy + r0 * (1 - .9 * k / 59) * math.sin(turns * 2 * math.pi * k / 59) * .8) for k in range(60)]
sx, sy = g.P(95, 14)[:2]
storm = thickline(spiral(sx, sy, 34), W, 5) + f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="4" fill="{INK}"/>'
put('sci.weather.forecasting.L5', 'term.32', g.full(g.shade(-180, 180, -25, 25, ORG, .45) + g.lat(0, col=W, w=3) + g.lat(23.4, col=RED, w=3, dash='4 6') + g.lat(-23.4, col=RED, w=3, dash='4 6') + storm)
    + T(400, 46, 'The warm tropical belt', 't') + T(*g.P(40, 0)[:2], 'Equator').replace('<text', '<text dy="-12"') + T(*g.P(40, 23.4)[:2], 'tropics').replace('<text', '<text dy="-12"')
    + T(sx, sy + 70, 'storm grows from a small patch'))

# ---- India: four old water ideas
f = centred(500, 67, 99, 5.5, 37.5, 60)
pins = [('Rajasthan: kund', 71.0, 26.9, 'start', 4, -16), ('Meghalaya: bamboo pipes', 91.3, 25.4, 'end', 30, 44), ('Kerala: tunnel', 76.4, 10.6, 'middle', -6, 30), ('Ladakh: ice cone', 77.6, 34.2, 'start', 16, 5)]
put('sci.water.saving-water.L5', 'expl.12', india(f) + f.end(''.join(pin(*f.P(lo, la), BLUE, 10) for _, lo, la, *_ in pins))
    + ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's', a) for n, lo, la, a, dx, dy in pins) + T(400, 40, 'Old water ideas across India', 't'))

# ---- Great Arc: chain of triangles
f = Fmap(100, 55, 520, 67, 99, 5.5, 37.5)
nodes = [(80.27, 13.08), (77.4, 14.9), (81.0, 16.4), (77.2, 18.3), (81.2, 20.0), (77.0, 21.7), (81.2, 23.4), (76.8, 25.1), (80.6, 26.8), (76.6, 28.4), (78.03, 30.32)]
tr = ''.join(f'<polygon points="{pts([f.P(*nodes[i]), f.P(*nodes[i+1]), f.P(*nodes[i+2])])}" fill="{YEL}" fill-opacity=".45" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>' for i in range(len(nodes) - 2))
put('sci.space-time.space.L4', 'expl.5', india(f) + f.end(tr + pin(*f.P(*nodes[0]), RED, 8) + pin(*f.P(*nodes[-1]), RED, 8))
    + T(f.P(80.3, 13)[0] + 66, f.P(80.3, 13)[1] + 24, 'Chennai') + T(f.P(78, 30.3)[0] + 100, f.P(78, 30.3)[1] + 28, 'Himalaya foothills') + T(400, 40, 'A chain of triangles up India', 't'))

# ---- scale: a ruler where one centimetre is 300 km
f = centred(430, 67, 99, 5.5, 37.5, 50)
kmx = f.w / (f.lon1 - f.lon0) / (111.32 * math.cos(math.radians(21.5)))  # px per km (map is scaled by cos of the middle latitude)
cm = 300 * kmx; x0 = 400 - cm * 5
ruler = f'<rect x="{x0:.0f}" y="510" width="{cm*10:.0f}" height="52" fill="#f6e3a1" stroke="{INK}" stroke-width="4"/>'
ruler += ''.join(f'<line x1="{x0+cm*k:.1f}" y1="510" x2="{x0+cm*k:.1f}" y2="{530 if k % 5 else 542}" stroke="{INK}" stroke-width="3"/>' for k in range(11))
ruler += ''.join(T(x0 + cm * k, 556, str(k), 's') for k in (0, 5, 10))
put('sci.planet-earth.landforms.L4', 'term.53', india(f) + f.end() + ruler + T(400, 40, '1 cm on the map = 300 km', 't'))

# ---- godwit line across the Pacific
fp = Flat(20, 110, 760, 400, 120, 290, -55, 70, shift=True)
route = [(-165, 61), (-175, 45), (-179, 25), (-178, 5), (-176, -12), (-178, -25), (170, -33), (147, -42)]
rp = [fp.P(*p) for p in route]
bird = f'<path d="M-16,0 Q-8,-14 0,0 Q8,-14 16,0 Q8,-6 0,6 Q-8,-6 -16,0Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
bx, by = rp[3]
put('sci.energy.vehicles-and-fuels.L2', 'expl.20', fp.base() + fp.end(thickline(rp, INK, 5, '3 11') + pin(*rp[0], RED, 10) + pin(*rp[-1], RED, 10) + f'<g transform="translate({bx:.0f} {by:.0f})">{bird}</g>')
    + T(rp[0][0] + 14, rp[0][1] + 28, 'Alaska', 's', 'start') + T(rp[-1][0] - 14, rp[-1][1] + 26, 'Tasmania', 's', 'end') + T(400, 66, 'One bird, one long flight over the sea', 't'))

# ---- cheetah: faded in India, bright in Africa
def spot(x, y, a):
    d = ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="3.2" fill="{INK}"/>' for dx, dy in [(-9, -6), (3, -9), (10, 0), (-4, 2), (6, 9), (-12, 8)])
    return f'<g opacity="{a}"><ellipse cx="{x}" cy="{y}" rx="22" ry="17" fill="#e8b84a" stroke="{INK}" stroke-width="3"/>{d}</g>'
fi = Fmap(40, 130, 360, 66, 99, 5, 38)
AFR = [r for ft in L.FEATS if ft['properties']['CONTINENT'] == 'Africa' for r in rings_of(ft['geometry'])]
fa = Fmap(430, 130, 360, -20, 52, -36, 38)
a_land = ''.join(f'<path d="{fa.path(r)}"/>' for r in AFR)
afr = (f'<defs><clipPath id="{fa.id}"><rect x="{fa.x}" y="{fa.y}" width="{fa.w}" height="{fa.h}"/></clipPath></defs><rect x="{fa.x}" y="{fa.y}" width="{fa.w}" height="{fa.h}" fill="{OCEAN}"/>'
       f'<g clip-path="url(#{fa.id})"><g fill="#cfe5b0" stroke="{L.COAST}" stroke-width="1.5" fill-rule="evenodd">{a_land}</g>{spot(*fa.P(30, -2), 1)}</g><rect x="{fa.x}" y="{fa.y}" width="{fa.w}" height="{fa.h}" fill="none" stroke="{INK}" stroke-width="4"/>')
ind = india(fi, '#e4eed6') + fi.end(spot(*fi.P(78, 23), .35))
put('sci.ecology.biodiversity.L5', 'term.8', ind + afr + T(fi.x + fi.w / 2, 100, 'India: gone') + T(fa.x + fa.w / 2, 100, 'Africa: still here') + T(400, 50, 'Where the cheetah lives', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

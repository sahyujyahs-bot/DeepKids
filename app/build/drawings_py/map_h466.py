"""Code-drawn MAPS (batch h466) from Natural Earth rivers and Bird-2002 plate polygons (public domain). India uses India's own
outline (ne_10m_admin_0_countries_ind). python3 app/build/drawings_py/map_h466.py <out dir>; render with render_svg.js."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h443 as M
import l45_h320 as L
from l45_h320 import Flat, T, pin, arrowl, thickline, rings_of, INK, OCEAN, RED, ORG, YEL, BLUE, W
from insects_l3 import wrap
GEO = M.GEO
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
BR, GR = '#a0693a', '#2e6fb0'
RV = json.load(open(GEO + 'ne_10m_rivers.geojson'))['features']
def river(f, names, col=GR, w=4):
    s = ''
    for r in RV:
        if r['properties']['name'] in names:
            g = r['geometry']; ls = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
            s += ''.join(thickline([f.P(*p) for p in l], col, w) for l in ls)
    return s
def lab(f, lo, la, s, dx=0, dy=0, a='middle'):
    x, y = f.P(lo, la); return T(x + dx, y + dy, s, 's', a)
def halo(s): return s.replace('<text', '<text stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
def dot(f, lo, la, r=7): return pin(*f.P(lo, la), RED, r)
GH = [(73.2, 20.5), (73.4, 18.5), (73.7, 16.5), (74.3, 14.5), (75.3, 12.5), (76.2, 11), (76.9, 10), (77.2, 8.6)]

# ---- landforms: peninsular rivers
f = M.centred(500, 68, 90, 6, 27, 70)
N = ['Godävari', 'Krishna', 'Cauvery', 'Narmada', 'Tapi']
body = M.india(f) + M.fin(f, thickline([f.P(*p) for p in GH], BR, 12) + river(f, N, GR, 5))
body += halo(lab(f, 83.5, 17.9, 'Godavari', 0, 24) + lab(f, 80.9, 15.2, 'Krishna', 10, 24, 'start') + lab(f, 79.6, 11.0, 'Kaveri', 10, 22, 'start')
             + lab(f, 77.5, 22.7, 'Narmada', 0, -12) + lab(f, 72.6, 20.5, 'Tapi', -8, 4, 'end') + lab(f, 73.9, 14.2, 'Western Ghats', -20, 4, 'end'))
put('sci.planet-earth.landforms.L5', 'expl.17', body + T(400, 40, 'Rivers of the peninsula', 't'))

# ---- Godavari
f = M.centred(470, 72, 85, 14, 23.5, 85)
body = M.india(f) + M.fin(f, river(f, ['Godävari'], GR, 8) + river(f, ['Wainganga', 'Indravati'], '#5aa0d8', 5))
cities = [('Trimbak', 73.53, 19.93, -14, -6, 'end'), ('Nashik', 73.79, 20.0, 12, -8, 'start'), ('Nanded', 77.32, 19.15, 0, -14, 'middle'),
          ('Bhadrachalam', 80.89, 17.67, -14, 4, 'end'), ('Rajamahendravaram', 81.78, 17.0, 0, 32, 'middle')]
body += ''.join(dot(f, lo, la) for _, lo, la, *_ in cities)
body += halo(''.join(lab(f, lo, la, n, dx, dy, a) for n, lo, la, dx, dy, a in cities) + lab(f, 79.6, 20.4, 'Wainganga', 0, -8) + lab(f, 82.3, 19.0, 'Indravati', 0, -8))
put('sci.water.rivers.L5', 'expl.4', body + T(400, 40, 'The Godavari, west to east', 't'))

# ---- plates and three places off the belts
P = json.load(open(GEO + 'PB2002_plates.json'))['features']
f = Flat(20, 110, 760, 380, -180, 180, -80, 80)
edges = ''
for p in P:
    for ring in rings_of(p['geometry']):
        run = []
        for a, b in zip(ring, ring[1:]):
            if abs(a[0] - b[0]) > 180 or (abs(a[0]) > 179.9 and abs(b[0]) > 179.9):
                if len(run) > 1: edges += thickline([f.P(*q) for q in run], RED, 3)
                run = []; continue
            run = run or [a]; run.append(b)
        if len(run) > 1: edges += thickline([f.P(*q) for q in run], RED, 3)
ring = lambda lo, la: f'<circle cx="{f.P(lo, la)[0]:.0f}" cy="{f.P(lo, la)[1]:.0f}" r="9" fill="none" stroke="{INK}" stroke-width="4"/>'
pl = [('Hawaii', -155.5, 19.7, 0, -24), ('Bhuj', 69.7, 23.3, -34, -16), ('Latur', 76.6, 18.4, 36, 28)]
body = f.base() + f.end(edges + ''.join(ring(lo, la) for _, lo, la, *_ in pl)) + ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's') for n, lo, la, dx, dy in pl)
put('sci.planet-earth.volcanoes-and-earthquakes.L4', 'expl.6', body + T(400, 60, 'Red lines: edges of the Earth\'s plates', 't') + T(400, 540, 'Circled places lie inside plates, not on their edges', 's'))

# ---- Great Arc
f = M.centred(470, 68, 90, 6, 33, 70)
chain = [(77.5, 8.3), (79.0, 8.9), (77.8, 10.2), (79.3, 11.5), (78.0, 12.8), (79.4, 14.2), (77.9, 15.6), (79.3, 17.2), (77.8, 18.8), (79.2, 20.4),
         (77.7, 22.0), (79.2, 23.8), (77.7, 25.4), (79.2, 27.0), (77.8, 28.6), (78.9, 30.2)]
tri = ''.join(f'<polygon points="{L.pts([f.P(*chain[i]), f.P(*chain[i+1]), f.P(*chain[i+2])])}" fill="{YEL}" fill-opacity=".45" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>' for i in range(len(chain) - 2))
body = M.india(f) + M.fin(f, tri + thickline([f.P(*chain[0]), f.P(*chain[1])], RED, 7) + ''.join(pin(*f.P(*c), INK, 4) for c in chain))
body += halo(lab(f, 79.1, 8.9, 'baseline', 24, 14, 'start') + lab(f, 78.9, 30.2, 'mountains', 22, -2, 'start') + lab(f, 77.5, 8.3, 'southern tip', -18, 18, 'end'))
put('sci.planet-earth.maps-and-directions.L5', 'expl.8', body + T(400, 40, 'A chain of triangles up the country', 't') + T(400, 575, 'A sketch: the real chain has more triangles', 's'))

# ---- walk map (plan, not a geographic map)
o = (200, 460); e = (200 + 400 * .8, 460); n = (e[0], 460 - 300 * .8)
grid = ''.join(f'<line x1="{x}" y1="120" x2="{x}" y2="500" stroke="#e5d9b8" stroke-width="2"/>' for x in range(120, 721, 80)) + ''.join(f'<line x1="120" y1="{y}" x2="720" y2="{y}" stroke="#e5d9b8" stroke-width="2"/>' for y in range(140, 501, 80))
tower = f'<polygon points="{e[0]-26},{e[1]+8} {e[0]+26},{e[1]+8} {e[0]+20},{e[1]-14} {e[0]+13},{e[1]-30} {e[0]+6},{e[1]-44} {e[0]-6},{e[1]-44} {e[0]-13},{e[1]-30} {e[0]-20},{e[1]-14}" fill="#f2d2a0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
stall = f'<rect x="{n[0]-30}" y="{n[1]-12}" width="60" height="30" fill="#f6c744" stroke="{INK}" stroke-width="4"/><polygon points="{n[0]-36},{n[1]-12} {n[0]+36},{n[1]-12} {n[0]+28},{n[1]-34} {n[0]-28},{n[1]-34}" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body = grid + arrowl([o, (e[0] - 34, e[1])], BLUE, 7) + arrowl([(e[0], e[1] - 14), (n[0], n[1] + 30)], BLUE, 7) + arrowl([(o[0] + 10, o[1] - 8), (n[0] - 22, n[1] + 30)], RED, 7, '14 10') + tower + stall + pin(*o, INK, 9)
body += T(400, o[1] + 40, '400 m east') + T(e[0] + 22, 330, '300 m north', 's', 'start') + T(380, 270, '500 m straight', 's', 'end') + T(o[0], o[1] + 40, 'Start', 's', 'end').replace('x="200"', 'x="190"') + T(e[0], e[1] + 40, 'Temple tower').replace(f'x="{e[0]}"', f'x="{e[0]+10}"') + T(n[0], n[1] - 46, 'Market')
put('sci.forces.direction-and-size.L5', 'expl.3', body + T(400, 60, 'A walk, and the straight line to its end', 't'))

# ---- monsoon panels
def trio(titles, bodies, uid, key, head):
    s = ''
    for i, (t, fn) in enumerate(zip(titles, bodies)):
        f = M.Fmap(24 + i * 262, 150, 250, 67, 99, 5.5, 37.5)
        s += M.india(f) + M.fin(f, fn(f)) + T(f.x + f.w / 2, 132, t, 's')
    put(uid, key, s + T(400, 52, head, 't'))
pa = lambda f, ll, c: M.parrow(f, ll, c, 6)
cloudy = lambda f, lo, la: f'<g fill="{W}" stroke="{INK}" stroke-width="2.5"><circle cx="{f.P(lo,la)[0]:.0f}" cy="{f.P(lo,la)[1]:.0f}" r="11"/><circle cx="{f.P(lo,la)[0]+11:.0f}" cy="{f.P(lo,la)[1]+3:.0f}" r="9"/><circle cx="{f.P(lo,la)[0]-11:.0f}" cy="{f.P(lo,la)[1]+4:.0f}" r="8"/></g>'
def wall(f): return thickline([f.P(*p) for p in [(74, 34.5), (79, 32), (84, 28.6), (89, 27.6), (95, 28.2)]], BR, 12)
def cl(f, la): return ''.join(cloudy(f, lo, la + (lo - 70) * .12) for lo in (72, 77, 82, 87))
hot = lambda f: M.ell(f, 76, 26, 6, 4, RED, .25) + T(*f.P(76, 26), 'L', 't').replace('t"', 't" style="font-size:36px;fill:#e8593b"')
panels = [lambda f: hot(f) + pa(f, [(66, 9), (71, 14), (75, 22)], BLUE) + pa(f, [(88, 8), (86, 14), (80, 22)], BLUE),
          lambda f: cl(f, 11) + pa(f, [(80, 7), (80, 12)], BLUE) + cl(f, 19).replace('white', 'white') + pa(f, [(92, 12), (92, 19)], BLUE),
          lambda f: wall(f) + pa(f, [(84, 37), (84, 31.5)], BLUE) + pa(f, [(76, 37), (76, 34)], BLUE) + pa(f, [(92, 37), (92, 30)], BLUE)]
trio(['Land pulls sea air', 'Clouds move north', 'Himalaya wall'], panels, 'sci.weather.monsoon-and-oceans.L4', 'expl.9', 'The monsoon in three steps')

# ---- wind-and-air panels (sea breeze loop, rain band north, wall)
def loop(f):
    ps = [(70.5, 18), (73, 18.4), (76, 18.4), (76, 22), (72.5, 22), (70, 21)]
    return thickline([f.P(*p) for p in ps], BLUE, 5, '10 8') + pa(f, [(69, 17.5), (73, 17.8), (77, 18)], BLUE) + pa(f, [(77.5, 23), (73, 23.5), (69, 23)], BLUE) \
        + f'<polygon points="{L.pts([f.P(78, 20), f.P(78, 22.5), f.P(80, 21.2)])}" fill="{BLUE}"/>'
band = lambda f: f'<g fill="#8fb4de" fill-opacity=".55" stroke="#2e6fb0" stroke-width="2"><polygon points="{L.pts([f.P(70, 17), f.P(88, 17), f.P(88, 21), f.P(70, 21)])}"/></g>' + cl(f, 12) + pa(f, [(82, 8), (82, 15)], BLUE)
trio(['Sea breeze loop', 'Rain moves north', 'Himalaya wall'], [loop, band, panels[2]], 'sci.weather.wind-and-air.L5', 'expl.13', 'Three maps of India')

# ---- swell over the Indian Ocean
f = M.Fmap(210, 80, 440, 40, 110, -62, 30)
cx, cy = f.P(78, -52)
rs = [50, 90, 130, 170, 215, 265, 320, 380, 450, 530]
arcs = ''.join(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r * 0.58 + 0}" fill="none" stroke="#2e6fb0" stroke-width="3.5" stroke-opacity="{.9 if r > 200 else .6}"/>' for r in rs[:0])
rr = [40, 56, 72, 88, 112, 142, 178, 220, 268, 322, 382]
arcs = ''.join(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r*.92:.0f}" fill="none" stroke="#2e6fb0" stroke-width="3.5"/>' for r in rr)
storm = f'<g transform="translate({cx:.0f} {cy-30:.0f})"><circle r="26" fill="#9aa5b5" stroke="{INK}" stroke-width="4"/><path d="M-10,-4 Q0,-16 10,-4 M-14,8 Q0,-2 14,8" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>'
k = f.P(76.3, 9.5)
body = M.region(f) + f.end(arcs + storm + pin(*k, RED, 9)) + halo(T(k[0] + 14, k[1] + 24, 'Kerala', 's', 'start') + T(cx, cy + 34, 'Storm', 's'))
put('sci.sound.waves.L5', 'expl.17', body + T(400, 52, 'Swell leaves a southern storm and reaches Kerala', 't') + T(400, 585, 'A sketch of how swell spreads', 's'))

# ---- Amur falcon route
f = M.Fmap(80, 90, 460, 20, 135, -30, 55)
route = [(106, 48), (100, 38), (94.3, 26), (86, 21), (76, 15), (64, 10), (52, 7), (42, 2), (38, -2)]
body = M.region(f) + f.end(M.parrow(f, route, RED, 7) + pin(*f.P(94.3, 26), INK, 8) + pin(*f.P(106, 48), BLUE, 8))
body += halo(lab(f, 94.3, 26, 'Nagaland', 14, 22, 'start') + lab(f, 106, 48, 'Mongolia', 14, 6, 'start') + lab(f, 64, 10, 'Arabian Sea', -4, -14) + lab(f, 38, -2, 'East Africa', 4, 26, 'middle'))
put('sci.day-night-seasons.rhythms-of-nature.L5', 'term.29', body + T(400, 52, 'The Amur falcon\'s long flight', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k_, v in out.items(): open(os.path.join(sys.argv[1], k_ + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

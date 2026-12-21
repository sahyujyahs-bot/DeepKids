"""Code-drawn MAPS and globes for Science L5 units (shadows, spinning, pendulums, landforms, maps, quantum, climate).
India is drawn from Natural Earth's India-view outline (all of Jammu and Kashmir and Ladakh), states over it.
python3 app/build/drawings_py/map_h441.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import (Globe, rings_of, T, pts, thickline, pin, arrowl, wrap, INK, OCEAN, LAND, COAST,
                      RED, ORG, YEL, PURPLE, BLUE, NIGHT)
from insects_l3 import text

GEO = '/tmp/claude-0/s/794424003747/scratchpad/geo/'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

CTRY = {f['properties']['ADM0_A3']: f for f in json.load(open(GEO + 'ne_10m_admin_0_countries_ind.geojson'))['features']}
STATES = [f for f in json.load(open(GEO + 'ne_10m_admin_1_states_provinces.geojson'))['features'] if f['properties']['adm0_a3'] == 'IND']
PAL = ['#f6d68a', '#b9dfa0', '#f4b9a5', '#b8d4ee', '#e3c4ea', '#f7e49c', '#a9dcd0', '#f2c7d9', '#d6d6a0']
NEIGH = '#ece6cf'
CITY = {'Delhi': (77.2, 28.6), 'Mumbai': (72.88, 19.08), 'Kolkata': (88.36, 22.57), 'Chennai': (80.27, 13.08),
        'Bengaluru': (77.59, 12.97), 'Hyderabad': (78.47, 17.38), 'Ahmedabad': (72.57, 23.03), 'Jaipur': (75.79, 26.91),
        'Lucknow': (80.95, 26.85), 'Guwahati': (91.74, 26.14), 'Srinagar': (74.8, 34.08), 'Kochi': (76.27, 9.93),
        'Bhopal': (77.41, 23.26), 'Patna': (85.14, 25.59), 'Dibrugarh': (94.91, 27.48), 'Dwarka': (68.97, 22.24)}

class Ind:
    """India-view flat map (equirectangular scaled by cos of the middle latitude) inside an 800x600 page"""
    def __init__(s, lon0, lon1, lat0, lat1, top=20, bot=580):
        s.lon0, s.lon1, s.lat0, s.lat1 = lon0, lon1, lat0, lat1
        k = math.cos(math.radians((lat0 + lat1) / 2)); s.sy = (bot - top) / (lat1 - lat0); s.sx = s.sy * k
        s.w = (lon1 - lon0) * s.sx; s.x0 = (800 - s.w) / 2; s.top, s.bot = top, bot
    def P(s, lon, lat): return s.x0 + (lon - s.lon0) * s.sx, s.top + (s.lat1 - lat) * s.sy
    def d(s, ring): return 'M' + 'L'.join('%.1f,%.1f' % s.P(*p) for p in ring) + 'Z'
    def poly(s, geom, **a):
        at = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
        return f'<path d="{" ".join(s.d(r) for r in rings_of(geom))}" fill-rule="evenodd" {at}/>'
    def base(s, states=True, neighbours=True, ncolours=None):
        b = (f'<defs><clipPath id="ic"><rect x="{s.x0:.1f}" y="{s.top}" width="{s.w:.1f}" height="{s.bot-s.top}"/></clipPath></defs>'
             f'<rect x="{s.x0:.1f}" y="{s.top}" width="{s.w:.1f}" height="{s.bot-s.top}" fill="{OCEAN}"/><g clip-path="url(#ic)">')
        if neighbours:
            for a3, f in CTRY.items():
                if a3 != 'IND': b += s.poly(f['geometry'], fill=(ncolours or {}).get(a3, NEIGH), stroke=COAST, stroke_width=1)
        # whole India first (J&K and Ladakh colour), so the outer edge is India's own outline
        b += s.poly(CTRY['IND']['geometry'], fill=PAL[0], stroke=INK, stroke_width=2.5)
        if states:
            for i, f in enumerate(STATES):
                if f['properties']['name'] in ('Jammu and Kashmir', 'Ladakh'): continue
                b += s.poly(f['geometry'], fill=PAL[(f['properties'].get('mapcolor9') or i) % len(PAL)], stroke='#ffffff', stroke_width=1)
            b += s.poly(CTRY['IND']['geometry'], fill='none', stroke=INK, stroke_width=2.5)
        return b
    def end(s, extra=''):
        return f'{extra}</g><rect x="{s.x0:.1f}" y="{s.top}" width="{s.w:.1f}" height="{s.bot-s.top}" fill="none" stroke="{INK}" stroke-width="4"/>'
    def line(s, ps, col=INK, w=3, dash=None): return thickline([s.P(*p) for p in ps], col, w, dash)

def star(x, y, r=11, col=RED):
    p = [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return f'<polygon points="{pts(p)}" fill="{col}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'

def clock(x, y, r=34, h=10, m=10):
    b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for k in range(12):
        a = k * math.pi / 6; b += f'<line x1="{x+math.sin(a)*(r-9):.1f}" y1="{y-math.cos(a)*(r-9):.1f}" x2="{x+math.sin(a)*(r-4):.1f}" y2="{y-math.cos(a)*(r-4):.1f}" stroke="{INK}" stroke-width="2.5"/>'
    ah, am = (h % 12 + m / 60) * math.pi / 6, m * math.pi / 30
    b += f'<line x1="{x}" y1="{y}" x2="{x+math.sin(ah)*r*.5:.1f}" y2="{y-math.cos(ah)*r*.5:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<line x1="{x}" y1="{y}" x2="{x+math.sin(am)*r*.75:.1f}" y2="{y-math.cos(am)*r*.75:.1f}" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
    return b + f'<circle cx="{x}" cy="{y}" r="3" fill="{INK}"/>'

def lab(m, name, dx=14, dy=5, a='start', col=None):
    x, y = m.P(*CITY[name]); return T(x + dx, y + dy, name, 's', a)
def cities(m, names, offs=None):
    b = ''
    for n in names:
        x, y = m.P(*CITY[n]); dx, dy, a = (offs or {}).get(n, (14, 6, 'start'))
        b += pin(x, y, RED, 7) + T(x + dx, y + dy, n, 's', a)
    return b

# ===== SHADOWS: latitude globe, longitude India maps =====
U = 'sci.light.shadows.L5'
g = Globe(400, 320, 240, 22, 78)
body = g.full(''.join(g.lon(lo, col='#ffffff', w=1.5) for lo in range(-180, 180, 30)) + g.lat(0, col=INK, w=3)
              + g.lat(13.08, col=ORG, w=5) + g.lat(34.08, col=PURPLE, w=5))
cp, sp = g.at(80.27, 13.08), g.at(74.8, 34.08)
body += pin(*cp, ORG, 9) + pin(*sp, PURPLE, 9)
body += T(cp[0] + 90, cp[1] + 40, 'Chennai 13°N') + T(sp[0] - 100, sp[1] - 14, 'Srinagar 34°N') + T(400, 46, 'Two places, two lines of latitude', 't')
put(U, 'term.8', body)

def lon_india(key, title, watches=False):
    m = Ind(66, 99, 5, 38, 62, 572)
    b = m.base(states=False)
    for lo in range(70, 100, 5):
        if lo == 85: continue
        b += m.line([(lo, 5), (lo, 38)], '#ffffff', 2)
    b += m.line([(82.5, 5), (82.5, 38)], RED, 7)
    b = b.replace('<g clip-path', '<g clip-path', 1)
    t = ''
    for lo in (70, 75, 80, 90, 95):
        t += T(m.P(lo, 0)[0], 590, f'{lo}°E', 's')
    t += T(m.P(82.5, 0)[0] + 8, 590, '82.5°E', 's') if False else ''
    top = T(m.P(82.5, 0)[0], 56, '82.5°E', 's')
    extra = ''
    if watches:
        xw, yw = m.P(68.97, 22.24); xe, ye = m.P(94.91, 27.48)
        extra = (thickline([(xw, yw), (170, 480)], INK, 2.5, '5 5') + thickline([(xe, ye), (640, 150)], INK, 2.5, '5 5') + pin(xw, yw, ORG, 8) + pin(xe, ye, PURPLE, 8))
        b2 = m.end(extra) + clock(170, 500, 40, 12, 0) + clock(640, 120, 40, 12, 0) + T(170, 575, 'Dwarka') + T(640, 188, 'Dibrugarh')
        put(U, key, b + b2 + T(400, 36, title, 't') + top)
        return
    put(U, key, b + m.end() + T(400, 36, title, 't') + top + t)
lon_india('term.9', 'Lines of longitude over India')
lon_india('term.22', 'Same time on both watches', True)

# ===== GLOBES: spinning, pendulums, climate =====
def globe(uid, key, title, lat0=20, lon0=78, layers=lambda g: '', extra=lambda g: '', roll=0, R=235):
    g = Globe(400, 325, R, lat0, lon0, roll)
    put(uid, key, g.full(layers(g)) + T(400, 46, title, 't') + extra(g))
U = 'sci.motion.swings-and-pendulums.L5'
globe(U, 'term.16', 'A line round the middle', 12, 60, lambda g: g.lat(0, col=RED, w=7))
globe(U, 'term.17', 'The top of the Earth', 40, 60, lambda g: g.lat(0, col='#ffffff', w=2.5), lambda g: (lambda p: pin(*p, RED, 11) + T(p[0] + 80, p[1] + 6, 'North Pole', 's'))(g.at(0, 90)))
globe(U, 'term.40', 'The latitude of Chennai', 12, 80, lambda g: g.lat(0, col='#ffffff', w=2.5) + g.lat(13.08, col=ORG, w=6) + (lambda p: pin(*p, RED, 9))(g.at(80.27, 13.08)),
      lambda g: (lambda p: T(p[0] + 20, p[1] + 52, 'Chennai, 13°N'))(g.at(80.27, 13.08)))
U = 'sci.motion.spinning.L5'
globe(U, 'term.32', 'A line round the middle', 12, 60, lambda g: g.lat(0, col=RED, w=7))
def axis(g, ln=262):
    s, c = math.sin(g.roll), math.cos(g.roll)
    return thickline([(g.cx + ln * s, g.cy - ln * c), (g.cx - ln * s, g.cy + ln * c)], INK, 5)
globe(U, 'term.22', 'The Earth spins on a tilted line', 20, 78, lambda g: g.lat(0, col='#ffffff', w=2.5), lambda g: axis(g), roll=23.44, R=215)
def spin_arrow(g):
    ps = [g.P(lo, 38) for lo in range(-40, 71, 5)]
    return arrowl([(x, y) for x, y, _ in ps], RED, 7)
globe(U, 'term.30', 'The Earth turns eastward', 15, 20, lambda g: g.lat(0, col='#ffffff', w=2.5) + spin_arrow(g), lambda g: T(400, 585, 'West to east'))
U = 'sci.weather.climate-science.L5'
globe(U, 'term.13', 'Ice reaching far south', 55, 20, lambda g: g.shade(-180, 180, 48, 90, '#ffffff', .95, 3) + g.lat(0, col='#ffffff', w=1) + g.lat(48, col=BLUE, w=4, dash='8 6'))
globe(U, 'term.15', 'A tilted Earth and its axis', 20, 78, lambda g: g.lat(0, col='#ffffff', w=2.5), lambda g: axis(g) + T(400, 585, 'Tilt: 23.4°'), roll=23.44, R=215)

# ===== LANDFORMS =====
U = 'sci.planet-earth.landforms.L5'
g = Globe(400, 320, 235, 18, 40)
box = [(68, 8), (97, 8), (97, 37), (68, 37), (68, 8)]
bp = [(lo + (box[i + 1][0] - lo) * k / 8, la + (box[i + 1][1] - la) * k / 8) for i, (lo, la) in enumerate(box[:-1]) for k in range(8)] + [box[-1]]
ind = ''.join(f'<path d="{g.ring(r)}" fill="{PAL[0]}" stroke="{COAST}" stroke-width="1"/>' for r in rings_of(CTRY['IND']['geometry']))
body = g.full(g.lat(0, col=INK, w=4) + g.lat(23.44, col=RED, w=4, dash='10 8') + g.lon(0, col=PURPLE, w=5) + ind + g.curve(bp, ORG, 5))
body += T(400, 46, 'Where India sits on the globe', 't')
for s, lo, la, dx, dy in (('Equator', -45, 0, 0, 24), ('Tropic of Cancer', -30, 23.44, 0, -10), ('Greenwich line', 0, -25, -80, 0)):
    p = g.at(lo, la); body += T(p[0] + dx, p[1] + dy, s) if p else ''
p = g.at(82, 37); body += T(p[0], p[1] - 14, '8-37°N, 68-97°E')
put(U, 'expl.3', body)

m = Ind(58, 104, 2, 40, 20, 580)
NC = {'PAK': '#f1d9b0', 'CHN': '#e9d6e8', 'NPL': '#cfe8c6', 'BTN': '#f6e3a1', 'BGD': '#c9e0f2', 'MMR': '#f4c9c0', 'AFG': NEIGH, 'LKA': '#f1d9b0', 'MDV': '#cfe8c6'}
b = m.base(states=False, ncolours=NC)
b += m.end(''.join(thickline([m.P(*q) for q in seg], RED, 3, '2 7') for seg in ([(74.5, 37), (78, 35.7), (80.2, 30.8), (81, 30.2)], [(88.9, 27.3), (92, 28), (95, 29.4), (97.2, 28.2)])))
for n, lo, la in (('Pakistan', 68, 28), ('China', 85, 35.5), ('Nepal', 83.8, 28.9), ('Bhutan', 90.4, 27.4), ('Bangladesh', 89.6, 24.4), ('Myanmar', 96.5, 22), ('Sri Lanka', 80.8, 7.7), ('Maldives', 73, 4)):
    x, y = m.P(lo, la); b += T(x, y, n, 's')
x, y = m.P(79, 21); b += T(x, y, 'India', 't')
put(U, 'expl.4', b)

m = Ind(66, 99, 5, 38, 20, 580)
b = m.base()
ax, ay = m.P(94.5, 27.8); gx, gy = m.P(70.2, 23)
b += m.end() + thickline([(ax, ay), (690, 130)], INK, 2.5, '5 5') + thickline([(gx, gy), (125, 300)], INK, 2.5, '5 5') + pin(ax, ay, ORG, 8) + pin(gx, gy, PURPLE, 8)
def sky(x, y, night):
    s = f'<rect x="{x-62}" y="{y-62}" width="124" height="124" rx="14" fill="{NIGHT if night else "#ffc58a"}" stroke="{INK}" stroke-width="4"/>'
    if night:
        s += f'<circle cx="{x+20}" cy="{y-24}" r="20" fill="#fff3b0"/><circle cx="{x+30}" cy="{y-30}" r="17" fill="{NIGHT}"/>' + ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="3" fill="#fff"/>' for dx, dy in ((-35, -30), (-12, -45), (-38, 5), (0, -5)))
    else:
        s += f'<path d="M{x-62},{y+30} L{x+62},{y+30} L{x+62},{y+48} Q{x+62},{y+62} {x+48},{y+62} L{x-48},{y+62} Q{x-62},{y+62} {x-62},{y+48}Z" fill="#7fbf5a"/><path d="M{x-34},{y+30} A34,34 0 0 1 {x+34},{y+30}Z" fill="#ffd84a" stroke="{INK}" stroke-width="3"/>'
    return s
put(U, 'expl.5', b + sky(690, 90, False) + clock(690, 215, 36, 5, 0) + T(690, 275, 'Arunachal Pradesh') + sky(125, 380, True) + clock(125, 505, 36, 5, 0) + T(125, 565, 'Gujarat') + T(400, 598, 'Same moment, two skies', 's'))

m = Ind(66, 99, 5, 38, 20, 580)
b = m.base() + m.end()
UT = [('Delhi', 77.2, 28.6, 150, 215), ('Chandigarh', 76.8, 30.7, 120, 168), ('Jammu and Kashmir', 75.0, 33.5, 90, 120), ('Ladakh', 77.8, 34.4, 480, 60),
      ('Puducherry', 79.8, 11.9, 560, 520), ('Lakshadweep', 72.6, 10.6, 110, 505), ('Andaman and Nicobar', 92.7, 11.7, 640, 440), ('Dadra, Daman and Diu', 73.0, 20.2, 90, 410)]
for n, lo, la, tx, ty in UT:
    x, y = m.P(lo, la); b += thickline([(x, y), (tx + (30 if tx < 400 else -30), ty - 5)], INK, 1.8)
for n, lo, la, tx, ty in UT:
    x, y = m.P(lo, la); b += star(x, y, 11)
for n, lo, la, tx, ty in UT:
    b += T(8, ty, n, 's', 'start') if tx < 400 else T(tx, ty, n, 's', 'middle')
put(U, 'expl.6', b + star(60, 590, 9) + T(78, 596, 'Union Territory', 's', 'start'))

# ===== MAPS AND DIRECTIONS =====
m = Ind(66, 99, 5, 38, 20, 580)
body = m.base() + m.end()
offs = {'Delhi': (-14, -12, 'end'), 'Mumbai': (-14, 6, 'end'), 'Kolkata': (14, 6, 'start'), 'Chennai': (14, 16, 'start'), 'Bengaluru': (-14, 18, 'end'), 'Hyderabad': (14, 6, 'start'),
        'Ahmedabad': (-14, -6, 'end'), 'Jaipur': (-14, 0, 'end'), 'Guwahati': (0, -14, 'middle'), 'Srinagar': (14, -4, 'start')}
body += cities(m, list(offs), offs)
put('sci.planet-earth.maps-and-directions.L5', 'term.4', body)

# ===== FATE OF UNIVERSE: five marks =====
m = Ind(66, 99, 5, 38, 20, 580)
offs = {'Pune': (-14, 4, 'end'), 'Bengaluru': (14, 2, 'start'), 'Ooty': (-14, -2, 'end'), 'Kodaikanal': (-14, 22, 'end'), 'Kolkata': (14, 6, 'start')}
put('sci.story-of-universe.fate-of-universe.L5', 'expl.24', m.base() + m.end() + '' + ''.join(
    pin(*m.P(*(CITY.get(n) or {'Pune': (73.86, 18.52), 'Ooty': (76.69, 11.41), 'Kodaikanal': (77.49, 10.24)}[n])), RED, 7) + T(m.P(*(CITY.get(n) or {'Pune': (73.86, 18.52), 'Ooty': (76.69, 11.41), 'Kodaikanal': (77.49, 10.24)}[n]))[0] + offs[n][0], m.P(*(CITY.get(n) or {'Pune': (73.86, 18.52), 'Ooty': (76.69, 11.41), 'Kodaikanal': (77.49, 10.24)}[n]))[1] + offs[n][1], n, 's', offs[n][2]) for n in offs))

# ===== QUANTUM: two boxes =====
m = Ind(66, 99, 5, 38, 20, 580)
def box_icon(x, y, txt):
    return (f'<rect x="{x-34}" y="{y-34}" width="68" height="60" rx="6" fill="#c98b4a" stroke="{INK}" stroke-width="4"/><rect x="{x-34}" y="{y-34}" width="68" height="16" fill="#e0a868" stroke="{INK}" stroke-width="4"/>'
            + T(x, y + 12, txt, 't'))
kx, ky = m.P(*CITY['Kochi']); gx, gy = m.P(*CITY['Guwahati']); tx, ty = m.P(80, 22)
b = m.base() + m.end(thickline([(kx, ky), (tx, ty)], INK, 3, '6 6') + thickline([(gx, gy), (tx, ty)], INK, 3, '6 6') + pin(kx, ky, RED, 7) + pin(gx, gy, RED, 7))
b += box_icon(kx - 90, ky + 10, 'L') + box_icon(gx - 40, gy - 70, 'R')
b += f'<rect x="{tx-42}" y="{ty-14}" width="84" height="14" rx="3" fill="#b9793a" stroke="{INK}" stroke-width="4"/><line x1="{tx-30}" y1="{ty}" x2="{tx-30}" y2="{ty+26}" stroke="{INK}" stroke-width="4"/><line x1="{tx+30}" y1="{ty}" x2="{tx+30}" y2="{ty+26}" stroke="{INK}" stroke-width="4"/>'
b += T(tx, ty - 24, 'Packing table') + T(kx - 90, ky + 56, 'Kochi: left') + T(gx - 40, gy - 90, 'Guwahati: right')
put('sci.the-very-small.quantum.L5', 'expl.8', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

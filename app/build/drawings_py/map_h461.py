"""Code-drawn MAPS (batch h461) from Natural Earth and Bird-et-al plate data (public domain). India and its neighbours
use India's own point of view (via map_h443). Only places and data that can be placed truly are drawn.
python3 app/build/drawings_py/map_h461.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from map_h443 import Fmap, centred, india, region, fin, smooth, path_ll, GEO, GREEN, TAN, SAND, BROWN, W, ST, pathd
from l45_h320 import Globe, Flat, T, pin, arrowl, thickline, pts, mark, label, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def title(s): return T(400, 40, s, 't')

def cloud(x, y, s=1, drops=True):
    c = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-34,10 C-48,10 -48,-10 -30,-10 C-30,-30 0,-34 6,-16 C22,-26 40,-10 32,4 C42,12 36,10 30,10Z" '
         f'fill="#aab4c2" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>')
    if drops: c += ''.join(f'<line x1="{dx}" y1="18" x2="{dx-5}" y2="32" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for dx in (-20, -4, 12, 26))
    return c + '</g>'
def building(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><polygon points="-22,-14 0,-30 22,-14" fill="#e3d3a0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<rect x="-20" y="-14" width="40" height="30" fill="#f4ead0" stroke="{INK}" stroke-width="3.5"/>'
            + ''.join(f'<rect x="{dx-3}" y="-9" width="6" height="20" fill="{INK}"/>' for dx in (-11, 0, 11)) + '</g>')
def computer(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-24" y="-18" width="48" height="32" rx="3" fill="#2a4a9a" stroke="{INK}" stroke-width="3.5"/>'
            f'<polyline points="-16,6 -8,-6 0,2 8,-10 16,-2" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="-8" y="14" width="16" height="6" fill="{INK}"/><rect x="-16" y="20" width="32" height="5" rx="2" fill="{INK}"/></g>')
def tag(f, lo, la, s, dx=14, dy=6, a='start', col=RED):
    x, y = f.P(lo, la); return pin(x, y, col, 8) + T(x + dx, y + dy, s, 's', a)

# ---------- India: nine animals ----------
f = centred(500, 67, 98, 6, 37.5, 70)
an = [('tiger', 80.6, 22.3, -14, 6, 'end'), ('lion', 70.8, 21.1, -14, 6, 'end'), ('bustard', 70.9, 26.9, -14, 6, 'end'),
      ('gharial', 78.5, 26.3, 12, 10, 'start'), ('macaque', 76.45, 11.1, -14, 6, 'end'), ('tahr', 77.05, 10.2, 14, 14, 'start'),
      ('snow leopard', 77.6, 34.1, -14, 6, 'end'), ('red panda', 88.5, 27.4, 14, 6, 'start'), ('river dolphin', 85.1, 25.6, 14, 24, 'start')]
put('sci.ecology.biodiversity.L4', 'expl.12', india(f, {'_all': '#d7ebb8'}) + fin(f) + ''.join(tag(f, lo, la, n, dx, dy, a) for n, lo, la, dx, dy, a in an) + title('Where nine animals live'))

# ---------- Delhi and Puducherry ----------
f = centred(500, 67, 98, 6, 37.5, 70)
body = india(f, {'_all': '#d7ebb8'}) + fin(f)
for n, lo, la, dx in (('Delhi', 77.2, 28.6, 40), ('Puducherry', 79.83, 11.93, 40)):
    x, y = f.P(lo, la); body += building(x + dx + 20, y - 4, 1) + pin(x, y, RED, 8) + T(x + dx + 20, y + 40, n, 's')
put('sci.planet-earth.landforms.L5', 'term.12', body + title('Two assembly buildings'))

# ---------- Pune and Noida ----------
f = centred(500, 67, 98, 6, 37.5, 70)
body = india(f, {'_all': '#d7ebb8'}) + fin(f)
for n, lo, la, dxl in (('Pune', 73.86, 18.52, -70), ('Noida', 77.39, 28.54, -70)):
    x, y = f.P(lo, la)
    sw = [(x + 12, y), (x + 55, y - 26), (x + 100, y + 10), (x + 140, y - 18), (x + 185, y + 14)]
    body += arrowl([(px, py) for px, py in [(a, b) for a, b in M.smooth(sw, 6)]], BLUE, 6) if False else ''
    ps = [(a, b) for a, b in smooth(sw, 6)]
    body += arrowl(ps, BLUE, 6) + pin(x, y, RED, 8) + computer(x + dxl, y - 6, 1) + T(x + dxl, y + 44, n, 's')
put('sci.weather.forecasting.L5', 'term.24', body + T(400, 592, 'weather model', 's') + title('Two weather computers'))

# ---------- Tamil Nadu north-east monsoon ----------
f = Fmap(150, 70, 450, 75.5, 83, 7.5, 14.5)
body = india(f, {'_all': '#d7ebb8', 'Tamil Nadu': '#8fcf6a'}) + fin(f)
ch, th = f.P(80.27, 13.08), f.P(79.14, 10.78)
body += arrowl([(f.P(83, 13.9)[0] - 6, f.P(83, 13.9)[1] - 6), (ch[0] + 14, ch[1] - 8)], BLUE, 7)
body += arrowl([(f.P(83, 11.4)[0] - 6, f.P(83, 11.4)[1]), (th[0] + 20, th[1] + 2)], BLUE, 7)
body += pin(*ch, RED, 8) + T(ch[0] - 14, ch[1] + 6, 'Chennai', 's', 'end') + pin(*th, RED, 8) + T(th[0] - 14, th[1] + 6, 'Thanjavur', 's', 'end')
body += cloud(ch[0] + 4, ch[1] - 44, 1.1) + cloud(th[0] + 24, th[1] - 44, 1.1)
body += T(f.P(81.9, 10.3)[0], f.P(81.9, 10.3)[1] - 14, 'north-east wind', 's')
for i, m in enumerate(('Oct', 'Nov', 'Dec')):
    body += f'<rect x="{250+i*100}" y="552" width="96" height="36" rx="6" fill="#bfe3f5" stroke="{INK}" stroke-width="3.5"/>' + T(298 + i * 100, 577, m, 's')
put('sci.weather.monsoon-and-oceans.L5', 'term.2', body + T(400, 542, 'heaviest rain', 's') + title('Chennai and Thanjavur'))

# ---------- south-east India wind ----------
f = Fmap(60, 70, 500, 75.5, 90, 6, 19)
body = india(f, {'_all': '#d7ebb8', 'Tamil Nadu': '#8fcf6a'}) + fin(f)
tn = f.P(79.8, 11.8)
body += arrowl([f.P(89, 17.8), f.P(85.5, 15.4), f.P(82, 13.0), (tn[0] + 6, tn[1] - 4)], BLUE, 8)
body += T(*f.P(86.5, 17.9), 'north-east wind', 's').replace('<text', '<text dy="-14"')
body += T(*f.P(86, 8.8), 'Bay of Bengal', 's') + pin(*tn, RED, 8) + T(tn[0] - 14, tn[1] + 28, 'Tamil Nadu', 's', 'end')
body += cloud(tn[0] + 6, tn[1] - 56, 1.2)
px, py = f.P(78.4, 9.0)
body += (f'<path d="M{px},{py+40} C{px-6},{py+10} {px-16},{py-8} {px-34},{py-24}" fill="none" stroke="#a0693a" stroke-width="7" stroke-linecap="round"/>'
         + ''.join(f'<path d="M{px-34},{py-24} q{dx},{dy} {ex},{ey}" fill="none" stroke="#3d8a3a" stroke-width="6" stroke-linecap="round"/>'
                   for dx, dy, ex, ey in ((-16, -22, -40, -6), (-6, -2, -30, 20), (8, -22, 24, -8), (2, 4, 22, 20))))
put('sci.weather.wind-and-air.L5', 'term.25', body + title('The north-east wind'))

# ---------- LIGO detectors ----------
f = Flat(20, 130, 760, 295, -180, 180, -58, 82)
det = [('Hanford', -119.4, 46.5, 0, -16), ('Livingston', -90.8, 30.6, 0, 30), ('Virgo', 10.5, 43.6, -10, -16), ('KAGRA', 137.3, 36.4, 0, -16), ('India', 77.0, 19.6, 0, 34)]
def Lmark(x, y, col, s=1):
    return f'<polyline points="{x},{y-18*s} {x},{y} {x+18*s},{y}" fill="none" stroke="{col}" stroke-width="{8*s}" stroke-linejoin="miter"/><polyline points="{x},{y-18*s} {x},{y} {x+18*s},{y}" fill="none" stroke="{INK}" stroke-width="{2.5}" stroke-linejoin="miter"/>'
body = f.base() + f.end(''.join(Lmark(*f.P(lo, la), ORG if n != 'India' else RED, 1 if n != 'India' else 1.5) for n, lo, la, *_ in det))
body += ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's') for n, lo, la, dx, dy in det)
put('sci.gravity.spacetime.L5', 'expl.16', body + title('Gravitational-wave detectors') + T(400, 470, 'India: Hingoli, Maharashtra', 's'))

# ---------- Réunion hotspot trail ----------
f = centred(480, 67, 40, 90, -35, 30, 70) if False else Fmap(210, 70, 480, 50, 90, -26, 28)
body = region(f) + fin(f)
tr = [(55.5, -21.1), (57.5, -20.3), (72, -6), (73.5, 3), (72.6, 10.5), (74, 19)]
body += thickline([f.P(*p) for p in tr], BROWN, 4, '3 9')
body += ''.join(pin(*f.P(lo, la), RED if i in (0, 5) else ORG, 8) for i, (lo, la) in enumerate(tr))
lab = [('Réunion: now', 55.5, -21.1, 0, 30), ('Mauritius: 8 million years', 57.5, -20.3, 0, -16), ('Chagos', 72, -6, 16, 6), ('Maldives', 73.5, 3, 16, 6), ('Lakshadweep', 72.6, 10.5, 16, 6), ('Deccan: 66 million years', 74, 19, 0, -16)]
body += ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's', 'start' if dx > 10 else 'middle') for n, lo, la, dx, dy in lab)
put('sci.planet-earth.structure-of-earth.L5', 'expl.16', body + title('A trail of islands from one hot spot'))

# ---------- freedom struggle ----------
f = centred(500, 72.5, 82.5, 7.5, 18.8, 70)
body = india(f, {'_all': '#d7ebb8'}) + fin(f)
pl = [('Kittur 1824', 74.78, 15.6, -14, 6, 'end'), ('Srirangapatna 1799', 76.69, 12.42, -14, -10, 'end'), ('Wayanad 1805', 76.1, 11.7, -14, 22, 'end'),
      ('Vellore 1806', 79.13, 12.92, 14, -4, 'start'), ('Panchalankurichi 1799', 77.9, 8.97, -14, 30, 'end'), ('Sivaganga 1780', 78.48, 9.85, 14, 8, 'start')]
body += ''.join(tag(f, lo, la, n, dx, dy, a) for n, lo, la, dx, dy, a in pl)
put('sci.india.freedom-struggle.L5', 'expl.3', body + title('Places that rose against the Company'))

# ---------- tectonic plates ----------
PL = json.load(open(GEO + 'PB2002_plates.json'))['features']
COL = {'PA': '#f6c744', 'NA': '#9ad07a', 'SA': '#f28c28', 'EU': '#4aa3df', 'AF': '#e8593b', 'AN': '#d9e6f2', 'AU': '#c78fd8', 'IN': '#f08aa5', 'NZ': '#8fd3c4', 'AR': '#d9a066', 'SO': '#b8d96a'}
def unwrapped(r):
    o = [r[0]]
    for lo, la in r[1:]:
        while lo - o[-1][0] > 180: lo -= 360
        while lo - o[-1][0] < -180: lo += 360
        o.append((lo, la))
    return o
f = Flat(20, 110, 760, 380, -180, 180, -90, 90)
pp = ''
for ft in PL:
    c = ft['properties']['Code']
    for r in L.rings_of(ft['geometry']):
        u = unwrapped(r)
        for sh in (-360, 0, 360):
            pp += f'<path d="{f.path([(x + sh, y) for x, y in u])}" fill="{COL.get(c, "#e8dcc0")}" stroke="{INK}" stroke-width="2" stroke-linejoin="round" fill-rule="evenodd"/>'
coast = ''
nm = [('Pacific', -150, 10), ('N. American', -100, 45), ('S. American', -58, -15), ('African', 20, 5), ('Eurasian', 70, 55), ('Indian', 78, 8), ('Australian', 135, -25), ('Antarctic', 0, -78), ('Nazca', -95, -22)]
ar = [((78, 10), (82, 30)), ((-100, -15), (-80, -15)), ((-170, 5), (-185 + 10, 25)), ]
arrows = ''.join(arrowl([f.P(*a), f.P(*b)], INK, 5) for a, b in ar[:2]) + arrowl([f.P(-160, 0), f.P(-172, 12)], INK, 5)
body = f.base(rings=[]) .replace('fill="{OCEAN}"', '') + pp + coast
body = f'<defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs><g clip-path="url(#{f.id})">{pp}{coast}{arrows}' + ''.join(T(*f.P(lo, la), n, 's') for n, lo, la in nm) + f'</g><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="none" stroke="{INK}" stroke-width="4"/>'
put('sci.planet-earth.landforms.L4', 'term.49', body + title('The Earth\'s plates'))

# ---------- Out of Africa ----------
f = Fmap(60, 80, 440, -20, 150, -42, 62) if False else Flat(20, 130, 760, 330, -20, 150, -45, 55)
rt = [(38, 9), (43, 14), (50, 24), (62, 25), (72, 21), (80, 14), (92, 12), (104, 4), (116, -6), (130, -14)]
body = f.base() + f.end(arrowl(path_ll(f, smooth(rt)), RED, 6, '2 12')) + T(*f.P(20, 5), 'Africa', 's') + T(*f.P(75, 40), 'Asia', 's') + T(*f.P(134, -26), 'Australia', 's') + T(*f.P(78, 12), 'India', 's').replace('<text', '<text dy="34"')
put('sci.evolution.human-origins.L4', 'term.29', body + title('A long walk out of Africa'))

# ---------- animals of the world ----------
f = Flat(20, 110, 760, 380, -180, 180, -90, 90)
wa = [('tiger', 80, 23, 0, -16), ('kangaroo', 134, -25, 0, 30), ('lemur', 47, -19, -14, 36)]
body = f.base() + f.end(''.join(pin(*f.P(lo, la), RED, 8) for _, lo, la, *_ in wa)) + ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's') for n, lo, la, dx, dy in wa)
put('sci.habitats.where-life-lives.L5', 'term.0', body + title('Three animals, three lands'))

# ---------- globe in boxes on a screen ----------
g = Globe(400, 285, 170, 18, 78)
grid = ''.join(g.lat(la, col=INK, w=2.5) for la in range(-75, 76, 15)) + ''.join(g.lon(lo, col=INK, w=2.5) for lo in range(-180, 180, 15))
body = (f'<rect x="110" y="90" width="580" height="400" rx="16" fill="#d9dce6" stroke="{INK}" stroke-width="5"/><rect x="132" y="112" width="536" height="356" rx="6" fill="{NIGHT}" stroke="{INK}" stroke-width="4"/>'
        f'<rect x="370" y="490" width="60" height="30" fill="#b8bcc8" stroke="{INK}" stroke-width="4"/><rect x="310" y="520" width="180" height="22" rx="8" fill="#b8bcc8" stroke="{INK}" stroke-width="4"/>')
body += g.full(grid) + T(400, 72, 'Weather model: the world in boxes', 't')
put('sci.weather.climate-science.L5', 'term.35', body)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

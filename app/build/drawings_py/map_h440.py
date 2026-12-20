"""Code-drawn MAPS of India (and Panama) from Natural Earth (public domain) outlines, for Science L5 units.
India is drawn from India's own point of view: the whole country outline comes from the _ind countries file, and the
states are drawn over it (Jammu and Kashmir and Ladakh stay as the base colour). Places are placed from known lon/lat.
python3 app/build/drawings_py/map_h440.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

GEO = '/tmp/claude-0/s/794424003747/scratchpad/geo/'
SEA, LAND, NEIGH, EDGE, INDIA = '#cfe9f7', '#f3ecd2', '#e4dfcc', '#8a7f5c', '#f6d98a'
RED, BLUE, GREEN, ORG, PURPLE = '#e8593b', '#2f7fc4', '#3f9a4a', '#f28c28', '#8a4fb3'
STATEFILL = ['#f6d98a', '#f3c4a0', '#cfe3a8', '#b9d8ea', '#e6c6e0']
out = {}
_n = [0]

def rings_of(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    return [r for p in polys for r in p]
def load(f): return json.load(open(GEO + f))['features']
CTRY = load('ne_10m_admin_0_countries_ind.geojson')
STATES = [f for f in load('ne_10m_admin_1_states_provinces.geojson') if f['properties'].get('adm0_a3') == 'IND']
INDIA_RINGS = [r for f in CTRY if f['properties']['ADMIN'] == 'India' for r in rings_of(f['geometry'])]

def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def line(ps, col, w=3, dash=None):
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def arrow(ps, col, w=6):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); L = 12 + w * 1.6
    head = [(x1, y1), (x1 - L * math.cos(a - .5), y1 - L * math.sin(a - .5)), (x1 - L * math.cos(a + .5), y1 - L * math.sin(a + .5))]
    return line(ps[:-1] + [(x1 - L * .5 * math.cos(a), y1 - L * .5 * math.sin(a))], col, w) + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def dot(x, y, col=RED, r=7): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2.5"/>'

class Map:
    """equirectangular map in a box, scaled by cos(middle latitude), centred in the box"""
    def __init__(s, x, y, w, h, lon0, lon1, lat0, lat1):
        k = math.cos(math.radians((lat0 + lat1) / 2))
        s.sc = min(w / ((lon1 - lon0) * k), h / (lat1 - lat0)); s.k = k
        s.w, s.h = (lon1 - lon0) * k * s.sc, (lat1 - lat0) * s.sc
        s.x, s.y = x + (w - s.w) / 2, y + (h - s.h) / 2
        s.lon0, s.lat1 = lon0, lat1
        _n[0] += 1; s.id = f'm{_n[0]}'
    def P(s, lon, lat): return s.x + (lon - s.lon0) * s.k * s.sc, s.y + (s.lat1 - lat) * s.sc
    def d(s, r): return 'M' + 'L'.join('%.1f,%.1f' % s.P(*p[:2]) for p in r) + 'Z'
    def pl(s, ps): return [s.P(*p) for p in ps]
    def start(s):
        return (f'<defs><clipPath id="{s.id}"><rect x="{s.x:.1f}" y="{s.y:.1f}" width="{s.w:.1f}" height="{s.h:.1f}"/></clipPath>'
                f'<clipPath id="{s.id}i"><path d="{" ".join(s.d(r) for r in INDIA_RINGS)}"/></clipPath></defs>'
                f'<rect x="{s.x:.1f}" y="{s.y:.1f}" width="{s.w:.1f}" height="{s.h:.1f}" fill="{SEA}"/><g clip-path="url(#{s.id})">')
    def neighbours(s, fill=NEIGH):
        return ''.join(f'<path d="{s.d(r)}" fill="{fill}" stroke="{EDGE}" stroke-width="1.2" stroke-linejoin="round"/>'
                       for f in CTRY if f['properties']['ADMIN'] != 'India' for r in rings_of(f['geometry']))
    def india(s, fill=INDIA, stroke=INK, w=3):
        return ''.join(f'<path d="{s.d(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>' for r in INDIA_RINGS)
    def outline(s, w=3): return ''.join(f'<path d="{s.d(r)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>' for r in INDIA_RINGS)
    def states(s, fills=None, edge='#ffffff', w=1.4, names=None):
        o = ''
        for f in STATES:
            n = f['properties']['name']
            if n in ('Jammu and Kashmir', 'Ladakh'): continue
            fl = (fills or {}).get(n)
            for r in rings_of(f['geometry']):
                o += f'<path d="{s.d(r)}" fill="{fl or "none"}" stroke="{(names or {}).get(n, edge)}" stroke-width="{w}" stroke-linejoin="round"/>'
        return o
    def clipped(s, body): return f'<g clip-path="url(#{s.id}i)">{body}</g>'
    def end(s, extra=''): return f'{extra}</g><rect x="{s.x:.1f}" y="{s.y:.1f}" width="{s.w:.1f}" height="{s.h:.1f}" fill="none" stroke="{INK}" stroke-width="4"/>'
    def lab(s, lon, lat, t, dx=0, dy=0, c='s', a='middle'): x, y = s.P(lon, lat); return T(x + dx, y + dy, t, c, a)

def base(m, **k): return m.start() + m.neighbours() + m.india(**k)
def seas(m, small=False):
    f = (lambda t, x, y: m.lab(x, y, t, c='s'))
    return f('Arabian Sea', 68.2, 15).replace('middle','start') + f('Bay of Bengal', 87.5, 14.5) + f('Indian Ocean', 80, 4.8)
IND = dict(lon0=67.5, lon1=98, lat0=4, lat1=37.5)
def indiamap(x=0, y=60, w=800, h=530): return Map(x, y, w, h, 67.5, 98, 4, 37.5)
TROP = 23.44
def tropic_line(m, col=RED):
    return line([m.P(67.5, TROP), m.P(98, TROP)], col, 4, '12 9')

# ---------------- Tropic of Cancer ----------------
U = 'sci.day-night-seasons.seasons.L5'
m = indiamap(60, 70, 520, 520)
states3 = {'Gujarat', 'Madhya Pradesh', 'West Bengal'}
fl = {n: '#f3b9a3' for n in states3}
put(U, 'term.11', base(m) + m.states(fl) + m.outline() + tropic_line(m) + m.end() + T(400, 44, 'Tropic of Cancer: 23.5° N', 't')
    + m.lab(69.9, 22.9, 'Gujarat', -2, -24, 's', 'end') + m.lab(78.3, 22.3, 'Madhya Pradesh', 0, 8) + m.lab(89.3, 22.9, 'West Bengal', 0, 28, 's', 'start'))
m2 = indiamap(40, 70, 500, 520)
eight = ['Gujarat', 'Rajasthan', 'Madhya Pradesh', 'Chhattisgarh', 'Jharkhand', 'West Bengal', 'Tripura', 'Mizoram']
fl = {n: '#f3b9a3' for n in eight}
put('sci.day-night-seasons.time-zones.L5', 'expl.3', base(m2) + m2.states(fl) + m2.outline() + tropic_line(m2) + m2.end()
    + T(400, 44, 'The Tropic of Cancer crosses eight states', 't')
    + dot(*m2.P(80.27, 13.08), BLUE, 7) + m2.lab(80.27, 13.08, 'Chennai', 12, 6, 's', 'start')
    + f'<rect x="590" y="200" width="24" height="24" fill="#f3b9a3" stroke="{INK}" stroke-width="2"/>' + T(626, 220, 'crossed', 's', 'start')
    + f'<line x1="590" y1="262" x2="614" y2="262" stroke="{RED}" stroke-width="4" stroke-dasharray="6 5"/>' + T(626, 270, 'Tropic', 's', 'start'))

# ---------------- 82.5 E ----------------
m = indiamap(30, 70, 500, 520)
put('sci.day-night-seasons.time-zones.L5', 'expl.13', base(m) + m.states() + m.outline() + line([m.P(82.5, 6.5), m.P(82.5, 35.5)], RED, 6) + m.end(dot(*m.P(82.58, 25.15), BLUE, 9))
    + T(400, 44, 'India’s time line', 't') + m.lab(82.5, 35.5, '82.5° E', 6, 2, 's', 'start') + m.lab(82.58, 25.15, 'Mirzapur', 14, 6, 's', 'start')
    + T(670, 200, '82.5 × 4', 't') + T(670, 245, '= 330 minutes', 't') + T(670, 290, '= 5½ hours', 's'))

# ---------------- Monsoon arrows ----------------
def sw_arrows(m, col=BLUE, w=7):
    P = m.P
    return ''.join(arrow([P(*a), P(*b), P(*c)], col, w) for a, b, c in [((68.5, 9), (71, 11.5), (74.8, 13)), ((68, 14), (70.8, 16.5), (72.8, 18.2)), ((69, 19), (70, 20.5), (71.8, 21.4)),
                                                               ((86, 9.5), (88, 13), (89, 17.5)), ((84, 14), (86.3, 18), (87.5, 21.2))])
def ne_arrows(m, col=ORG, w=7):
    P = m.P
    return ''.join(arrow([P(*a), P(*b)], col, w) for a, b in [((90.5, 19), (83.6, 15.2)), ((89.5, 14.5), (82.4, 12.6)), ((88.5, 10), (81.9, 9.2)), ((88, 23), (83.8, 19.8))])
m = indiamap(20, 70, 480, 520)
put(U, 'term.17', base(m) + m.states() + m.outline() + sw_arrows(m) + ne_arrows(m) + m.end() + T(400, 44, 'Two monsoons', 't')
    + f'<line x1="520" y1="300" x2="560" y2="300" stroke="{BLUE}" stroke-width="7"/>' + T(572, 308, 'from the south-west', 's', 'start')
    + T(572, 338, 'June to September', 's', 'start')
    + f'<line x1="520" y1="410" x2="560" y2="410" stroke="{ORG}" stroke-width="7"/>' + T(572, 418, 'from the north-east', 's', 'start')
    + T(572, 448, 'October to December', 's', 'start'))
put('sci.india.states-and-features.L5', 'expl.16', base(m) + m.states() + m.outline() + sw_arrows(m) + ne_arrows(m) + m.end(seas(m)) + T(400, 44, 'Winds that bring the rains', 't')
    + f'<line x1="520" y1="300" x2="560" y2="300" stroke="{BLUE}" stroke-width="7"/>' + T(572, 308, 'south-west winds', 's', 'start')
    + f'<line x1="520" y1="410" x2="560" y2="410" stroke="{ORG}" stroke-width="7"/>' + T(572, 418, 'north-east winds', 's', 'start'))
ma, mb = Map(10, 90, 385, 480, 67.5, 98, 4, 37.5), Map(405, 90, 385, 480, 67.5, 98, 4, 37.5)
put(U, 'expl.8', base(ma) + ma.states() + ma.outline() + sw_arrows(ma, BLUE, 6) + ma.end() + base(mb) + mb.states() + mb.outline() + ne_arrows(mb, ORG, 6) + mb.end()
    + T(200, 52, 'June', 't') + T(595, 52, 'November', 't') + T(200, 585, 'winds from the south-west', 's') + T(595, 585, 'winds from the north-east', 's'))

# ---------------- Western Ghats strips ----------------
def ghats(lat0, lat1):
    west = [(73.1, 21.0), (73.3, 19), (73.6, 17), (74.1, 15.5), (74.5, 14), (74.9, 12.5), (75.5, 11.5), (76.2, 10), (76.8, 8.8), (77.3, 8.0)]
    east = [(74.1, 21.0), (74.3, 19), (74.6, 17), (75.1, 15.5), (75.7, 14), (76.1, 12.5), (76.8, 11.5), (77.4, 10), (77.7, 9), (77.7, 8.1)]
    west = [p for p in west if lat0 - 1.5 <= p[1] <= lat1 + 1.5]; east = [p for p in east if lat0 - 1.5 <= p[1] <= lat1 + 1.5]
    return west + east[::-1]
def strip_poly(m, lat0, lat1, col):
    # strip along the west side (the Ghats and the wet coast), clipped to India and to the latitude range
    wide = [(71.0, lat1), (74.0, lat1)] + [(lo + 0.7, la) for lo, la in [(74.1, 15.5), (74.5, 14), (74.9, 12.5), (75.5, 11.5), (76.2, 10), (76.8, 8.8), (77.3, 8.0)] if lat0 <= la <= lat1]
    return ''
ma, mb = Map(10, 100, 385, 470, 67.5, 98, 4, 37.5), Map(405, 100, 385, 470, 67.5, 98, 4, 37.5)
def ghat_shape(m, lat0, lat1, col):
    w = [(73.0, 21), (73.4, 19), (73.7, 17), (74.2, 15.5), (74.6, 14), (75.0, 12.5), (75.7, 11.5), (76.3, 10), (76.9, 8.8), (77.3, 8.0)]
    e = [(74.3, 21), (74.6, 19), (74.9, 17), (75.4, 15.5), (75.9, 14), (76.3, 12.5), (77.0, 11.5), (77.5, 10), (77.8, 9), (77.8, 8.0)]
    ring = [p for p in w if lat0 <= p[1] <= lat1] + [p for p in e[::-1] if lat0 <= p[1] <= lat1]
    return m.clipped(f'<polygon points="{pts(m.pl(ring))}" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>')
put('sci.ecology.biodiversity.L5', 'term.3',
    base(ma, fill=GREEN) + ma.states(edge=GREEN, w=.1) + ma.outline() + ma.end() + base(mb) + mb.states() + ghat_shape(mb, 8, 12.8, PURPLE) + mb.outline() + mb.end()
    + T(200, 62, 'House crow', 't') + T(595, 62, 'Purple frog', 't') + T(200, 592, 'almost everywhere', 's') + T(595, 592, 'southern Western Ghats', 's'))
m = indiamap(60, 80, 480, 500)
put('sci.habitats.lands-and-lives.L5', 'term.6', base(m) + m.states() + ghat_shape(m, 8, 15.5, GREEN) + m.outline() + m.end()
    + T(400, 48, 'Home of the lion-tailed macaque', 't') + f'<rect x="560" y="300" width="26" height="26" fill="{GREEN}" stroke="{INK}" stroke-width="2"/>' + T(598, 322, 'rainforest', 's', 'start')
    + T(598, 350, 'Western Ghats', 's', 'start'))

# ---------------- Tiger reserves ----------------
TR = [(78.77, 29.53), (76.50, 26.02), (80.63, 22.33), (81.03, 23.72), (79.3, 21.7), (79.4, 20.2), (88.9, 21.9), (93.17, 26.58), (91.0, 26.7), (78.8, 16.2), (76.63, 11.67),
      (77.2, 9.46), (86.3, 21.8), (78.2, 22.5), (80.7, 28.5), (76.53, 11.57), (77.0, 10.4), (76.1, 12.0), (76.4, 27.4), (77.2, 21.4), (80.0, 24.7), (84.0, 27.4), (96.4, 27.5),
      (92.4, 23.5), (84.2, 23.9)]
m = indiamap(60, 70, 500, 520)
put('sci.environment.conservation.L5', 'expl.5', base(m) + m.states() + m.outline() + ''.join(dot(*m.P(*p), GREEN, 8) for p in TR) + m.end()
    + T(400, 44, 'Tiger reserves of India', 't') + dot(580, 300, GREEN, 9) + T(572, 308, 'tiger reserve', 's', 'start'))

# ---------------- Rice ----------------
m = indiamap(60, 70, 500, 520)
A, H, D = m.P(81.7, 16.6), m.P(78.47, 17.39), m.P(77.21, 28.61)
put('sci.frontiers.gene-editing.L5', 'expl.4', base(m) + m.states() + m.outline() + line([D, A], RED, 3.5, '3 9') + line([H, A], RED, 3.5, '3 9')
    + m.end(dot(*A, GREEN, 9) + dot(*H, ORG, 9) + dot(*D, ORG, 9)) + T(400, 44, 'Rice that began on the Andhra coast', 't')
    + m.lab(81.7, 16.6, 'Andhra coast', 14, 22, 's', 'start') + m.lab(78.47, 17.39, 'Hyderabad', -14, 4, 's', 'end') + m.lab(77.21, 28.61, 'New Delhi', -14, 4, 's', 'end'))

# ---------------- Delhi ----------------
m = indiamap(120, 70, 560, 520)
x, y = m.P(77.21, 28.61)
bld = (f'<g transform="translate({x:.1f} {y:.1f})"><rect x="-17" y="-10" width="34" height="20" fill="#f3ecd2" stroke="{INK}" stroke-width="3"/>'
       f'<path d="M-11,-10 A11,11 0 0 1 11,-10Z" fill="#e8593b" stroke="{INK}" stroke-width="3"/><rect x="-4" y="1" width="8" height="9" fill="{INK}"/></g>')
put('sci.india.national-identity.L5', 'term.1', base(m) + m.outline() + m.end(bld) + T(400, 44, 'India and its capital', 't') + T(x - 30, y - 22, 'New Delhi', 's', 'end'))

# ---------------- Puducherry ----------------
m = Map(60, 70, 680, 520, 73.5, 84, 7, 19.5)
SN = {'Kerala': 'Kerala', 'Tamil Nadu': 'Tamil Nadu', 'Karnataka': 'Karnataka', 'Andhra Pradesh': 'Andhra Pradesh', 'Telangana': 'Telangana'}
fl = {n: STATEFILL[i % 5] for i, n in enumerate(['Kerala', 'Tamil Nadu', 'Karnataka', 'Andhra Pradesh', 'Telangana', 'Maharashtra', 'Goa', 'Odisha', 'Chhattisgarh'])}
PD = [(79.83, 11.93), (79.84, 10.92), (75.54, 11.70), (82.22, 16.73)]
body = (base(m, w=2) + m.states(fl, edge='#ffffff', w=1.6) + m.outline(3)
        + line(m.pl([PD[2], (77.5, 11.9), PD[0]]), RED, 3.5, '3 8') + line(m.pl([PD[0], PD[1]]), RED, 3.5, '3 8') + line(m.pl([PD[0], (81.0, 14.3), PD[3]]), RED, 3.5, '3 8')
        + ''.join(dot(*m.P(*p), RED, 9) for p in PD) + m.end())
labs = (m.lab(*PD[0], 'Puducherry', 16, -12, 's', 'start') + m.lab(*PD[1], 'Karaikal', 16, 20, 's', 'start') + m.lab(*PD[2], 'Mahé', -16, 6, 's', 'end') + m.lab(*PD[3], 'Yanam', -16, -12, 's', 'end')
        + m.lab(76.4, 14.8, 'Karnataka', 0, 0) + m.lab(78.4, 10.4, 'Tamil Nadu', -5, 0) + m.lab(76.4, 9.5, 'Kerala', -26, 40) + m.lab(79.0, 15.4, 'Andhra Pradesh', 0, 0))
put('sci.india.states-and-features.L5', 'expl.5', body + labs + T(400, 44, 'Puducherry: four small pieces', 't'))

# ---------------- Capitals and coastal states ----------------
CAP = [(72.65, 23.22), (72.88, 19.08), (73.83, 15.50), (77.59, 12.97), (76.94, 8.52), (80.27, 13.08), (80.52, 16.51), (85.82, 20.30), (88.36, 22.57), (75.79, 26.91), (76.78, 30.73),
       (78.03, 30.32), (77.17, 31.10), (80.95, 26.85), (85.14, 25.59), (85.31, 23.34), (77.41, 23.26), (81.63, 21.25), (78.47, 17.39), (88.61, 27.33), (93.61, 27.08), (91.79, 26.14),
       (94.11, 25.67), (93.94, 24.82), (92.72, 23.73), (91.88, 25.57), (91.28, 23.83)]
coastal = ['Gujarat', 'Maharashtra', 'Goa', 'Karnataka', 'Kerala', 'Tamil Nadu', 'Andhra Pradesh', 'Odisha', 'West Bengal']
m = indiamap(20, 70, 500, 520)
put('sci.india.states-and-features.L5', 'expl.7', base(m) + m.states({n: '#a9dcc4' for n in coastal}) + m.outline() + ''.join(dot(*m.P(*p), RED, 6) for p in CAP) + dot(*m.P(77.21, 28.61), INK, 7) + m.end()
    + T(400, 44, 'Capitals and coastal states', 't')
    + dot(560, 280, RED, 8) + T(580, 288, 'state capital', 's', 'start') + dot(560, 330, INK, 8) + T(580, 338, 'Delhi', 's', 'start')
    + f'<rect x="548" y="370" width="24" height="24" fill="#a9dcc4" stroke="{INK}" stroke-width="2"/>' + T(580, 390, 'coastal state', 's', 'start'))

# ---------------- Panama ----------------
m = Map(10, 80, 780, 500, -84, -76, 5.5, 11.5)
pan = ''.join(f'<path d="{m.d(r)}" fill="{INDIA if f["properties"]["ADMIN"] == "Panama" else NEIGH}" stroke="{INK if f["properties"]["ADMIN"] == "Panama" else EDGE}" stroke-width="{3 if f["properties"]["ADMIN"] == "Panama" else 1.2}" stroke-linejoin="round"/>'
              for f in CTRY if f['properties']['ADMIN'] in ('Panama', 'Costa Rica', 'Colombia') for r in rings_of(f['geometry']))
put('sci.evolution.population-change.L5', 'expl.10', m.start() + pan + m.end(dot(*m.P(-79.9, 9.75), ORG, 12) + dot(*m.P(-79.6, 8.55), PURPLE, 12))
    + T(400, 48, 'Panama: one sea on each side', 't') + m.lab(-80.6, 10.7, 'Caribbean Sea', 0, 0, 't') + m.lab(-80.8, 7.0, 'Pacific Ocean', 0, 0, 't')
    + m.lab(-79.9, 9.75, 'Caribbean shrimp', 20, 8, 's', 'start') + m.lab(-79.6, 8.55, 'Pacific shrimp', 20, 8, 's', 'start') + m.lab(-80.5, 8.65, 'Panama', -10, 36, 's', 'end'))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'written')

"""Code-drawn MAPS for Science L4/L5 units (India, the Indian Ocean, Africa, the world, a few globes). Outlines are Natural Earth
(public domain). Every country outline comes from the file drawn from India's own point of view, so India's official border (all of
Jammu and Kashmir and Ladakh) is always India's outer edge; states are drawn over a full India polygon and never over Jammu and
Kashmir or Ladakh. Rivers, cities and sites are placed from known coordinates.
python3 app/build/drawings_py/map_h442.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK
import l45_h320 as L

GEO = '/tmp/claude-0/s/794424003747/scratchpad/geo/'
OCEAN, LAND, NEIGH, COAST = '#bfe3f5', '#cfe8b0', '#efe6cf', '#3d6b3a'
RED, ORG, YEL, PURPLE, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#8a4fb3', '#4aa3df', '#5fae4a'
out = {}

def rings_of(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    return [p[0] for p in polys]            # outer rings only
CF = json.load(open(GEO + 'ne_10m_admin_0_countries_ind.geojson'))['features']
COUNTRY = {f['properties']['ADM0_A3']: rings_of(f['geometry']) for f in CF}
IND = COUNTRY['IND']
STATES = {}
for f in json.load(open(GEO + 'ne_10m_admin_1_states_provinces.geojson'))['features']:
    if f['properties']['adm0_a3'] == 'IND': STATES[f['properties']['name']] = rings_of(f['geometry'])
# globes and the world map use the same India-point-of-view land (every 4th point of the 10 m outlines)
L.LAND_RINGS[:] = [r[::4] + r[-1:] if len(r) > 200 else r for rr in COUNTRY.values() for r in rr]

def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
T = text
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def line(ps, col=INK, w=4, dash=None):
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
arrow = L.arrowl
def pin(x, y, col=RED, r=8): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
def cloud(x, y, s=1, col='#ffffff', rain=True):
    d = (f'<g transform="translate({x:.0f} {y:.0f}) scale({s})"><path d="M-30,10 a16,16 0 0 1 4,-31 a22,22 0 0 1 42,-6 a17,17 0 0 1 14,37 z" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>')
    if rain: d += ''.join(f'<line x1="{a}" y1="18" x2="{a-5}" y2="32" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for a in (-18, -3, 12, 27))
    return d + '</g>'
def swatch(x, y, col, s, a='start'): return f'<rect x="{x}" y="{y-15}" width="24" height="20" rx="3" fill="{col}" stroke="{INK}" stroke-width="2.5"/>' + T(x + 34, y + 2, s, 's', 'start')

class Map:
    """equirectangular, true to latitude: x scaled by cos(centre latitude); k = pixels per degree of latitude"""
    def __init__(s, x, y, w, h, lon_c, lat_c, k):
        s.x, s.y, s.w, s.h, s.lc, s.pc, s.k, s.c = x, y, w, h, lon_c, lat_c, k, math.cos(math.radians(lat_c))
        L._id[0] += 1; s.id = f'mp{L._id[0]}'
    def P(s, lon, lat): return s.x + s.w / 2 + (lon - s.lc) * s.k * s.c, s.y + s.h / 2 - (lat - s.pc) * s.k
    def path(s, r, close=True):
        d, last = [], None
        for lo, la in r:
            p = s.P(lo, la)
            if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) > .8: d.append(p); last = p
        if len(d) < 3 and close: return ''
        return 'M' + 'L'.join(f'{a:.1f},{b:.1f}' for a, b in d) + ('Z' if close else '')
    def visible(s, r):
        xs = [s.P(*p) for p in r[::max(1, len(r) // 40)]]
        return not (max(p[0] for p in xs) < s.x or min(p[0] for p in xs) > s.x + s.w or max(p[1] for p in xs) < s.y or min(p[1] for p in xs) > s.y + s.h)
    def shape(s, rings, fill, stroke=COAST, sw=1.4, extra=''):
        d = ''.join(s.path(r) for r in rings if s.visible(r))
        return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>' if d else ''
    def open(s): return (f'<defs><clipPath id="{s.id}"><rect x="{s.x}" y="{s.y}" width="{s.w}" height="{s.h}"/></clipPath></defs>'
                         f'<rect x="{s.x}" y="{s.y}" width="{s.w}" height="{s.h}" fill="{OCEAN}"/><g clip-path="url(#{s.id})">')
    def close(s, extra=''): return f'{extra}</g><rect x="{s.x}" y="{s.y}" width="{s.w}" height="{s.h}" fill="none" stroke="{INK}" stroke-width="4"/>'
    def land(s, names=None, india=LAND, neigh=NEIGH):
        b = ''
        for k, rr in COUNTRY.items():
            if k != 'IND' and (names is None or k in names): b += s.shape(rr, neigh)
        return b + s.shape(IND, india)
    def india_clip(s):
        L._id[0] += 1; cid = f'ic{L._id[0]}'
        return cid, f'<clipPath id="{cid}"><path d="{"".join(s.path(r) for r in IND if s.visible(r))}"/></clipPath>'
    def states(s, fills=None, borders=True):
        """states over the India polygon: Jammu and Kashmir and Ladakh are never drawn (they stay the plain India fill)"""
        cid, clip = s.india_clip(); b = f'<defs>{clip}</defs><g clip-path="url(#{cid})">'
        for n, rr in STATES.items():
            if n in ('Jammu and Kashmir', 'Ladakh'): continue
            b += s.shape(rr, (fills or {}).get(n, 'none'), '#ffffff' if borders else 'none', 1.3)
        return b + '</g>' + s.shape(IND, 'none', COAST, 1.6)
    def label(s, lon, lat, t, dx=0, dy=0, c='s', a='middle'): x, y = s.P(lon, lat); return T(f'{x+dx:.0f}', f'{y+dy:.0f}', t, c, a)
    def pin(s, lon, lat, col=RED, r=8): return pin(*s.P(lon, lat), col, r)
    def line(s, ps, col=INK, w=4, dash=None): return line([s.P(*p) for p in ps], col, w, dash)
    def arrow(s, ps, col=INK, w=4, dash=None): return arrow([s.P(*p) for p in ps], col, w, dash)

def curve(ps, n=24):
    """smooth path through control points (lon, lat) by Catmull-Rom"""
    o = []
    P = [ps[0]] + list(ps) + [ps[-1]]
    for i in range(1, len(P) - 2):
        for j in range(n):
            t = j / n; a, b, c, d = P[i - 1], P[i], P[i + 1], P[i + 2]
            o.append(tuple(.5 * ((2 * b[k]) + (-a[k] + c[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (-a[k] + 3 * b[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return o + [ps[-1]]

def india_map(title, **kw):
    m = Map(20, 70, 760, 520, 82.5, 21.5, 14.5)
    return m

CITY = dict(Chennai=(80.27, 13.08), Mumbai=(72.88, 19.07), Delhi=(77.2, 28.6), Kolkata=(88.36, 22.57), Guwahati=(91.74, 26.14),
            Jaipur=(75.8, 26.9), Jaisalmer=(70.9, 26.9), Kochi=(76.27, 9.93), Kanyakumari=(77.54, 8.08), Ujjain=(75.78, 23.18))
TITLE = lambda s: T(400, 44, s, 't')

# ===================== six divisions of India =====================
MOUNT, PLAIN, DESERT, PLATEAU, COASTC, ISLE = '#b9a3d6', '#bfe08a', '#f7d774', '#e7a15e', '#4cb5a8', '#e8593b'
HIMA = [(60, 40), (60, 36), (73, 32.5), (75.5, 32.2), (77, 30.5), (79, 29.3), (81, 28.7), (83.5, 27.6), (86, 26.9), (88.3, 26.6), (89.5, 26.8),
        (92, 27.0), (94.5, 27.2), (96, 27.4), (100, 28), (100, 40)]
THAR = [(69, 30.5), (69, 22), (71.5, 22.2), (72.2, 24), (73.6, 24.6), (74.6, 26.5), (75, 28.2), (74.4, 29.8), (73, 30.5)]
def coast_strip(m, w_west, w_east):
    """coastal plains: thick lines along the peninsular coast, clipped to India (west coast narrow, east coast wide)"""
    main = max(IND, key=len)
    west = [(x, y) for x, y in main if y < 22.8 and x < 76.5 and y > 8.0 and not (y > 21.5 and x > 73.6)]
    ring = main
    seg_w, seg_e, cur, wl = [], [], [], None
    # walk the main ring, keep coastal runs south of 22.5N (west of 78E => west coast; east of 77.6 => east coast)
    runs = []
    for x, y in ring:
        coastal = (y < 22.0 and not (x > 87.0 and y > 21.0)) and (x < 73.3 and y > 20.0 or y < 20.0 and (x < 76.5 or x > 77.6) or y < 22.0 and x > 77.6) and not (x > 86.5 and y > 21.4)
        if coastal: cur.append((x, y))
        elif cur: runs.append(cur); cur = []
    if cur: runs.append(cur)
    cid, clip = m.india_clip(); b = f'<defs>{clip}</defs><g clip-path="url(#{cid})">'
    for r in runs:
        if len(r) < 3: continue
        east = sum(p[0] for p in r) / len(r) > 77
        b += f'<path d="{m.path(r, False)}" fill="none" stroke="{COASTC}" stroke-width="{w_east if east else w_west}" stroke-linejoin="round"/>'
    return b + '</g>'
def six_regions(m, names=True):
    cid, clip = m.india_clip()
    fills = {n: PLATEAU for n in STATES}
    for n in ('Punjab', 'Haryana', 'Delhi', 'Uttar Pradesh', 'Bihar', 'West Bengal', 'Assam', 'Tripura', 'Chandigarh'): fills[n] = PLAIN
    for n in ('Nagaland', 'Manipur', 'Mizoram', 'Arunachal Pradesh', 'Sikkim', 'Himachal Pradesh', 'Uttarakhand'): fills[n] = MOUNT
    b = m.land(india=MOUNT) + m.states(fills, borders=False)
    b += f'<defs>{clip}</defs><g clip-path="url(#{cid})">' + f'<path d="{m.path(HIMA)}" fill="{MOUNT}"/>' + f'<path d="{m.path(THAR)}" fill="{DESERT}"/></g>'
    b += coast_strip(m, 9, 16)
    b += m.shape(IND, 'none', COAST, 1.6)
    mainland = max(IND, key=len)
    for r in IND:
        if r is not mainland and m.visible(r) and max(p[1] for p in r) < 14 and (min(p[0] for p in r) > 90 or max(p[0] for p in r) < 75):
            b += f'<path d="{m.path(r)}" fill="{ISLE}" stroke="{ISLE}" stroke-width="4" stroke-linejoin="round"/>'
    return b
def six_key(rows): return ''.join(swatch(40, 140 + 36 * i, c, t) for i, (c, t) in enumerate(rows))

m = Map(20, 70, 760, 520, 82.5, 21.5, 14.5)
U = 'sci.planet-earth.landforms.L4'
put(U, 'term.27', m.open() + six_regions(m) + m.close() + TITLE('Six divisions of India'))
KEY6 = [(MOUNT, 'Northern mountains'), (PLAIN, 'Northern plains'), (DESERT, 'Indian desert'), (PLATEAU, 'Peninsular plateau'), (COASTC, 'Coastal plains'), (ISLE, 'Islands')]
put(U, 'expl.10', m.open() + six_regions(m) + m.close() + TITLE('India in six shades') + f'<rect x="28" y="88" width="258" height="256" rx="10" fill="#fff6e0" fill-opacity=".92" stroke="{INK}" stroke-width="3"/>'
    + ''.join(swatch(40, 122 + 36 * i, c, t) for i, (c, t) in enumerate(KEY6)))
put('sci.habitats.lands-and-lives.L4', 'expl.0', m.open() + six_regions(m) + m.close() + TITLE('Lands of India')
    + m.label(80, 33.5, 'Himalaya', 0, 0) + m.label(80, 26.5, 'Northern plains', 0, 0) + m.label(70.8, 27.9, 'Thar', -34, 0) + m.label(78, 17, 'Deccan plateau', 0, 0)
    + m.label(70.5, 14.5, 'West coast', 0, 0) + m.label(86.5, 13.5, 'East coast', 28, 0))

# sea on three sides
put(U, 'term.18', m.open() + m.land() + m.states(None, False) + m.close(m.label(70, 13.5, 'Arabian', 0, 0) + m.label(70, 13.5, 'Sea', 0, 26) + m.label(87.5, 14.5, 'Bay of', 0, 0) + m.label(87.5, 14.5, 'Bengal', 0, 26)
    + m.label(78.5, 4.8, 'Indian Ocean', 0, 0)) + TITLE('Sea on three sides'))

# peninsular coasts
mp = Map(20, 70, 760, 520, 78.5, 15.5, 23)
b = mp.open() + mp.land(('IND', 'LKA'), neigh=NEIGH) + mp.states({n: PLATEAU for n in STATES}, True) + coast_strip(mp, 12, 24)
rivers = [('Mahanadi', 86.7, 20.3), ('Godavari', 82.3, 16.7), ('Krishna', 81.0, 15.7), ('Kaveri', 79.8, 11.1)]
b += ''.join(mp.pin(lo, la, BLUE, 7) + mp.label(lo, la, n, 14, 6, 's', 'start') for n, lo, la in rivers)
b += mp.close(mp.label(70.8, 15, 'Arabian', 0, 0) + mp.label(70.8, 15, 'Sea', 0, 26) + mp.label(87.5, 14.5, 'Bay of', 0, 0) + mp.label(87.5, 14.5, 'Bengal', 0, 26))
put(U, 'expl.6', b + TITLE('Two coasts, two kinds of plain') + swatch(36, 560, COASTC, 'West: thin strip. East: wide, with river mouths.'))

# islands
b = m.open() + m.land() + m.states(None, False)
mainland = max(IND, key=len)
for r in IND:
    if r is not mainland and m.visible(r) and max(p[1] for p in r) < 14 and (min(p[0] for p in r) > 90 or max(p[0] for p in r) < 75):
        b += f'<path d="{m.path(r)}" fill="{ISLE}" stroke="{ISLE}" stroke-width="3" stroke-linejoin="round"/>'
for lon, lat, rx, ry in [(93.3, 11.0, 42, 100), (72.9, 10.6, 40, 62)]:
    cx, cy = m.P(lon, lat)
    b += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx}" ry="{ry}" fill="none" stroke="{RED}" stroke-width="3.5" stroke-dasharray="9 7"/>'
b += m.label(93.3, 11.0, 'Andaman and', 60, -6, 's', 'start') + m.label(93.3, 11.0, 'Nicobar Islands', 60, 20, 's', 'start') + m.label(72.9, 10.6, 'Lakshadweep', 0, -76)
b += m.label(86.5, 15.5, 'Bay of Bengal') + m.label(66.8, 17, 'Arabian Sea', 0, 0, 's', 'start')
prof = (f'<g transform="translate(535 78)"><rect x="-8" y="-8" width="240" height="152" rx="10" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="0" y="34" width="224" height="90" fill="{OCEAN}"/><path d="M0,124 L0,96 L28,70 L46,92 L70,30 L84,60 L105,44 L130,86 L150,58 L170,94 L224,98 L224,124 Z" fill="#8a7f6a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="M70,30 L62,44 L78,44Z M105,44 L98,54 L112,54Z M150,58 L144,68 L156,68Z" fill="{GREEN}"/>'
        + T(112, 18, 'Undersea peaks', 's') + '</g>')
put(U, 'expl.8', b + m.close() + prof + TITLE('Island groups of India'))

# ===================== India and Sri Lanka joined =====================
def bridge_map(extra=''):
    mb = Map(20, 70, 760, 520, 79.3, 9.6, 52)
    b = mb.open() + mb.land(('IND', 'LKA')) + mb.states(None, False)
    # ice-age strip of dry land across the Palk Strait and Adam's Bridge, and the coast of today dotted
    strip = [(79.25, 8.95), (79.15, 9.35), (79.3, 10.0), (79.45, 10.28), (79.85, 10.3), (80.2, 9.95), (80.3, 9.35), (80.15, 8.95), (79.9, 8.8)]
    b += f'<path d="{mb.path(strip)}" fill="#d8c27a" stroke="none"/>'
    for r in IND + COUNTRY['LKA']:
        if mb.visible(r): b += f'<path d="{mb.path(r)}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="3 7" stroke-linecap="round"/>'
    return mb, b, mb.label(79.7, 9.65, 'dry land', 0, -2, 's') + mb.label(77.2, 12.4, 'India') + mb.label(81.2, 7.3, 'Sri Lanka', 0, 0)
mb, b, lab = bridge_map()
tumbler = (f'<g transform="translate(640 410)"><path d="M0,0 L100,0 L88,120 L12,120Z" fill="#c9ced6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
           f'<path d="M6,8 L94,8 L90,44 L10,44Z" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/><path d="M10,44 L90,44 L88,64 L12,64Z" fill="#a9d6f2"/>'
           f'<path d="M12,64 L88,64 L86,84 L14,84Z" fill="#ffffff"/><path d="M14,84 L86,84 L84,104 L16,104Z" fill="#a9d6f2"/></g>')
put('sci.weather.ice-ages.L5', 'summary', b + mb.close(lab + T(36, 556, 'Dotted line: the coast today', 's', 'start')) + tumbler + TITLE('When the sea was lower'))
put('sci.habitats.where-life-lives.L4', 'term.30', b + mb.close(lab + T(36, 556, 'Dotted line: the coast today', 's', 'start')) + TITLE('India and Sri Lanka, once joined'))

# ===================== the 82.5 degree line =====================
m = Map(20, 70, 760, 520, 82.5, 21.5, 14.5)
def ist_line(): return m.line([(82.5, 5), (82.5, 38)], RED, 4, '12 8')
def city(n, dx=14, dy=-12, a='start'): lo, la = CITY[n]; return m.pin(lo, la, BLUE, 8) + m.label(lo, la, n, dx, dy, 's', a)
base = m.open() + m.land() + m.states(None, False)
put('sci.day-night-seasons.day-and-night.L4', 'expl.2', base + m.close(ist_line() + city('Guwahati', 0, -62, 'middle') + city('Mumbai', 0, -62, 'middle')
    + m.label(91.74, 26.14, 'Sun at noon: about 11:25', 0, -38, 's') + m.label(72.88, 19.07, 'Sun at noon: about 12:40', 0, -38, 's')
    + m.label(82.5, 36.5, '82.5° E: clocks say 12 noon', 0, 0)) + TITLE('Noon is not the same everywhere'))
put('sci.sky.history-of-astronomy.L4', 'term.12', base + m.close(ist_line() + city('Jaipur', 0, -62, 'middle') + city('Kolkata', 0, -62, 'middle')
    + m.label(75.8, 26.9, 'Sun at noon: about 12:27', 0, -38) + m.label(88.36, 22.57, 'Sun at noon: about 11:37', 0, -38) + m.label(82.5, 36.5, '82.5° E: clocks say 12 noon')) + TITLE('One clock, two suns'))
put('sci.light.shadows.L4', 'term.38', base + m.close(ist_line() + m.pin(82.57, 25.15, RED, 9) + m.label(82.57, 25.15, 'Uttar Pradesh: Sun due south', 18, 6, 's', 'start') + m.label(82.57, 25.15, 'at 12 noon', 18, 30, 's', 'start') + m.label(82.5, 36.5, '82.5° E: the clock line of India')) + TITLE('The line of India\'s clock'))
put('sci.light.shadows.L4', 'term.12', base + m.close(m.line([(60, 23.44), (105, 23.44)], RED, 5, '3 11') + m.label(66.5, 23.44, 'Tropic of Cancer', 0, -12, 's', 'start')) + TITLE('A dotted line across the middle'))

# arrow of India moving north-east
mi = Map(20, 70, 760, 520, 80, 20, 12)
put('sci.motion.speed.L4', 'term.40', mi.open() + mi.shape(IND, LAND) + mi.states(None, False) + mi.close(mi.arrow([(78, 6), (86, 12), (95, 22)], RED, 9) + mi.label(95, 26, 'north-east,', 40, 0) + mi.label(95, 26, 'about 5 cm a year', 40, 30)) + TITLE('India is moving'))

# safe practical work / weather map
put('sci.how-we-know.safe-practical-work.L4', 'term.48', base + m.close(cloud(*m.P(75.2, 11.6), 1.9) + cloud(*m.P(77.0, 8.6), 1.1) + m.label(66.5, 20, 'Arabian Sea', 0, 0, 's', 'start')) + TITLE('Rain cloud on the south-west coast'))

# ===================== the Indian Ocean: monsoon winds =====================
mo = Map(20, 70, 760, 520, 72, 12, 10.5)
def ocean_base(): return mo.open() + mo.land() + mo.states(None, False)
SW = [curve([(52, -6), (60, 0), (66, 6), (72, 11)]), curve([(55, -9), (64, -1), (70, 5), (74.5, 9.5)]), curve([(62, -10), (70, -3), (77, 3), (80, 6.2)])]
SW2 = [curve([(50, -4), (58, 2), (63, 10), (69, 15.5)])]
NE = [curve([(96, 20), (89, 15), (83, 12), (80.4, 11)]), curve([(95, 14), (89, 10.5), (84, 9.2), (80.8, 8.8)]), curve([(92.5, 25), (87, 19), (83, 14.5)])]
def june(w=7, col=BLUE): return ''.join(mo.arrow(a, col, w) for a in SW + SW2)
def nov(w=4, col=ORG): return ''.join(mo.arrow(a, col, w) for a in NE)
EQ = mo.line([(40, 0), (105, 0)], INK, 2.5, '4 8') + mo.label(41, 0, 'Equator', 0, -8, 's', 'start')
sea = mo.label(62, 18.5, 'Arabian Sea', 0, 0) + mo.label(89.5, 7.5, 'Bay of Bengal', 0, 0)
put('sci.weather.monsoon-and-oceans.L5', 'expl.0', ocean_base() + mo.close(EQ + june() + nov() + cloud(*mo.P(75.3, 14.6), 1.0) + cloud(*mo.P(79.6, 11.6), .8)
    + sea + mo.label(53, -12, 'June: from the south-west', 0, 0, 's', 'start') + mo.label(86, 29.5, 'October: from the north-east', 0, 0, 's')) + TITLE('The two monsoons of India'))
put('sci.weather.wind-and-air.L5', 'expl.11', ocean_base() + mo.close(EQ + june() + cloud(*mo.P(75.3, 15.2), 1.2) + cloud(*mo.P(76.4, 11.0), .9) + sea + mo.label(53, -12, 'June: winds from the south-west', 0, 0, 's', 'start')) + TITLE('The summer monsoon wind'))
put('sci.weather.wind-and-air.L5', 'expl.12', ocean_base() + mo.close(EQ + nov(6) + cloud(*mo.P(79.4, 11.4), 1.0) + sea + mo.label(78, 23, 'dry', 0, 0, 't') + mo.label(53, -12, 'November: winds from the north-east', 0, 0, 's', 'start')) + TITLE('The winter monsoon wind'))

# Kerala alone
pk = Map(20, 70, 760, 520, 82.5, 21.5, 14.5)
put('sci.weather.monsoon-and-oceans.L5', 'expl.16', pk.open() + pk.land() + pk.states({n: '#e8efc8' for n in STATES} | {'Kerala': '#1f5fb0'}, True) + pk.close(pk.label(76.3, 10.3, 'Kerala', -26, 6, 's', 'end')
    + f'<g transform="translate(600 440)"><rect x="0" y="0" width="150" height="130" rx="8" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="0" y="0" width="150" height="30" rx="8" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
    + T(75, 22, 'August', 's') + ''.join(f'<rect x="{10+i*20}" y="{44+j*24}" width="16" height="16" fill="{"#1f5fb0" if j == 1 else "#e8e0c8"}"/>' for i in range(7) for j in range(4)) + '</g>') + TITLE('One week, one state'))

# ===================== cyclone and forecast =====================
mc = Map(20, 70, 760, 520, 84, 16, 17)
def spiral(x, y, s=1):
    pts_ = [(x + s * (4 + 3.2 * t) * math.cos(t * .9), y + s * (4 + 3.2 * t) * math.sin(t * .9)) for t in range(0, 24)]
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{34*s:.0f}" fill="#ffffff" fill-opacity=".75" stroke="{INK}" stroke-width="3"/>' + line(pts_, RED, 5 * s) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{5*s:.0f}" fill="{INK}"/>')
bay = mc.open() + mc.land(('IND', 'BGD', 'MMR', 'LKA', 'THA', 'NPL', 'BTN', 'CHN')) + mc.states(None, True)
track = [(87.8, 11.5), (86.7, 13.6), (85.7, 15.8), (84.6, 18.2)]
cx, cy = mc.P(*track[0]); tx, ty = mc.P(*track[-1])
ang = math.atan2(ty - cy, tx - cx); ln = math.hypot(tx - cx, ty - cy)
w0, w1 = 14, 150
def cone_pts():
    a = [(cx - math.sin(ang) * w0, cy + math.cos(ang) * w0), (tx - math.sin(ang) * w1, ty + math.cos(ang) * w1),
         (tx + math.sin(ang) * w1, ty - math.cos(ang) * w1), (cx + math.sin(ang) * w0, cy - math.cos(ang) * w0)]
    return a
cone = f'<polygon points="{pts(cone_pts())}" fill="{RED}" fill-opacity=".22" stroke="{RED}" stroke-width="3" stroke-dasharray="10 7"/>'
cyc = mc.close(cone + mc.line(track, INK, 4, '2 10') + ''.join(pin(*mc.P(*p), INK, 5) for p in track[1:]) + spiral(cx, cy, 1.1)
               + mc.label(92.5, 16.0, 'Bay of Bengal', 0, 0) + mc.label(84.2, 21.8, 'Odisha', 0, 0) + mc.label(78.4, 18.2, 'Andhra', 0, 0) + mc.label(78.4, 18.2, 'Pradesh', 0, 24))
put('sci.order-chaos.order-and-chaos.L4', 'expl.6', bay + cyc + TITLE('A cyclone and its cone of doubt') + T(400, 586, 'Red swirl: the cyclone now. Dashed cone: where it may go.', 's'))
put('sci.order-chaos.order-and-chaos.L4', 'term.13', bay + mc.close(mc.line(track, INK, 5, '2 10') + mc.arrow([track[-2], track[-1]], INK, 5) + spiral(cx, cy, 1.1) + mc.label(92.5, 16.0, 'Bay of Bengal', 0, 0)) + TITLE('A cyclone and its dotted path'))

# ===================== India with things on it =====================
def small(uid, key, title, extra, states=None, fills=None, neigh=True):
    mm = Map(20, 70, 760, 520, 82.5, 21.5, 14.5)
    b = mm.open() + (mm.land() if neigh else mm.shape(IND, LAND)) + mm.states(fills, True)
    put(uid, key, b + mm.close(extra(mm)) + TITLE(title))
small('sci.community.festivals.L4', 'expl.12', 'Harvest thanks, many months', lambda mm: ''.join(
    mm.pin(lo, la, GOLD := '#f2a516', 10) + mm.label(lo, la, t1, dx, dy - 22, 't', a) + mm.label(lo, la, t2, dx, dy + 2, 's', a)
    for lo, la, t1, t2, dx, dy, a in [(78.3, 10.8, 'Pongal', 'January', 22, 8, 'start'), (76.5, 10.0, 'Onam', 'August', -22, 20, 'end'), (75.3, 31.0, 'Baisakhi', 'April', -20, -14, 'end'),
                                      (90.5, 25.5, 'Wangala', 'November', 22, 56, 'start')]))
small('sci.microorganisms.helpful-microbes.L4', 'expl.7', 'Fermented foods of India', lambda mm: ''.join(
    mm.pin(lo, la, '#c78a3a', 8) + mm.label(lo, la, t, dx, dy, 's', a)
    for lo, la, t, dx, dy, a in [(78.0, 11.0, 'Idli', 16, 6, 'start'), (76.5, 10.2, 'Appam', -14, 6, 'end'), (71.5, 22.5, 'Dhokla', -14, 6, 'end'), (75.4, 31.0, 'Kanji', -14, 6, 'end'),
                                 (88.5, 27.5, 'Kinema', 14, -10, 'start'), (93.9, 24.8, 'Hawaijar', 14, 20, 'start'), (94.4, 26.0, 'Akhuni', 18, -8, 'start')]))
small('sci.evolution.fossils-and-extinction.L4', 'expl.9', 'Fossil sites of India', lambda mm: ''.join(
    mm.pin(lo, la, '#8a6d3b', 8) + mm.label(lo, la, t, dx, dy, 's', a)
    for lo, la, t, dx, dy, a in [(79.95, 23.2, 'Jabalpur: bones', 16, 6, 'start'), (79.3, 19.0, 'Telangana: long-necked dinosaur', 16, 6, 'start'), (73.3, 22.5, 'Balasinor: eggs', -14, 6, 'end'),
                                 (79.1, 11.15, 'Ariyalur: ammonite', 16, 6, 'start'), (79.6, 12.0, 'Thiruvakkarai: stone log', 16, -6, 'start'), (77.8, 30.4, 'Siwalik: giant tortoise', -14, -6, 'end')]))
mz = Map(20, 70, 760, 520, 77.2, 11.2, 36)
bz = mz.open() + mz.land(('IND', 'LKA')) + mz.states(None, True)
def tri(x, y): return f'<polygon points="{pts([(x, y - 13), (x + 12, y + 9), (x - 12, y + 9)])}" fill="#2e9a46" stroke="{INK}" stroke-width="3"/>'
cons = ''
for lo, la, t, dx, dy, a_ in [(76.6, 11.7, 'Bandipur', 18, -6, 'start'), (77.2, 9.5, 'Periyar', 18, 8, 'start')]:
    x, y = mz.P(lo, la); cons += tri(x, y) + T(f'{x+dx:.0f}', f'{y+dy:.0f}', t, 's', a_)
x, y = mz.P(75.75, 12.4); cons += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#7ac143" stroke="{INK}" stroke-width="3"/>' + T(f'{x-16:.0f}', f'{y+6:.0f}', 'Sacred groves, Kodagu', 's', 'end')
x, y = mz.P(80.3, 13.0); cons += f'<rect x="{x-10:.0f}" y="{y-10:.0f}" width="20" height="20" rx="4" fill="#2aa7a0" stroke="{INK}" stroke-width="3"/>' + T(f'{x+18:.0f}', f'{y+6:.0f}', 'Turtle beach, Chennai', 's', 'start')
put('sci.environment.conservation.L4', 'expl.6', bz + mz.close(cons) + TITLE('Places kept for nature') + swatch(36, 566, '#2e9a46', 'Tiger reserve') + swatch(250, 566, '#7ac143', 'Sacred grove') + swatch(450, 566, '#2aa7a0', 'Turtle nesting beach'))
small('sci.health.how-diseases-spread.L4', 'expl.19', 'Two flu seasons in India?', lambda mm: (
    cloud(*mm.P(78.0, 12.5), 1.7) + mm.label(78.0, 12.5, 'flu peak', 0, 78, 't') + mm.label(78.0, 12.5, '(monsoon)', 0, 102, 's')
    + f'<g transform="translate({mm.P(78,29.5)[0]:.0f} {mm.P(78,29.5)[1]:.0f})">' + ''.join(f'<line x1="0" y1="0" x2="{34*math.cos(a):.0f}" y2="{34*math.sin(a):.0f}" stroke="#4a9fd8" stroke-width="6" stroke-linecap="round"/><line x1="0" y1="0" x2="{-34*math.cos(a):.0f}" y2="{-34*math.sin(a):.0f}" stroke="#4a9fd8" stroke-width="6" stroke-linecap="round"/>' for a in (0, math.pi / 3, 2 * math.pi / 3)) + '</g>'
    + mm.label(78, 29.5, 'second peak', 0, 60, 't') + mm.label(78, 29.5, '(winter)', 0, 84, 's') + T(*mm.P(78.2, 21.0), '?', 't')))

# ===================== sea and desert =====================
def temp_graph(x, y, w, h, flat, title, col):
    """a day-and-night temperature curve; flat = small swing, else a big swing"""
    amp = 12 if flat else 52
    ps = [(x + w * t / 24, y + h / 2 - amp * math.sin((t - 9) / 24 * 2 * math.pi)) for t in range(0, 25)]
    return (f'<rect x="{x-8}" y="{y-36}" width="{w+16}" height="{h+66}" rx="8" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>' + T(x + w / 2, y - 12, title, 's')
            + f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+h}" stroke="{INK}" stroke-width="3"/><line x1="{x}" y1="{y+h}" x2="{x+w}" y2="{y+h}" stroke="{INK}" stroke-width="3"/>'
            + line(ps, col, 6) + T(x + w * .5, y + h + 24, 'day and night, one day', 's'))
mh = Map(20, 70, 400, 520, 80, 21, 10.5)
hb = mh.open() + mh.land() + mh.states(None, True)
hx = lambda mm: (mm.pin(*CITY['Chennai'], '#2a8fd0', 9) + mm.label(*CITY['Chennai'], 'Chennai', 14, 24, 's', 'start') + mm.pin(*CITY['Jaisalmer'], RED, 9) + mm.label(*CITY['Jaisalmer'], 'Jaisalmer', -4, -16, 's', 'start'))
put('sci.energy.heat.L4', 'expl.4', hb + mh.close(hx(mh)) + temp_graph(470, 150, 270, 130, True, 'Chennai, by the sea', '#2a8fd0') + temp_graph(470, 400, 270, 130, False, 'Jaisalmer, in the desert', RED) + TITLE('Sea cools slowly, sand fast'))
mh1 = Map(20, 70, 370, 520, 80, 21, 10.5); mh2 = Map(410, 70, 370, 520, 80, 21, 10.5)
def one(mm, cname, col, sym):
    return mm.open() + mm.land() + mm.states(None, True) + mm.close(mm.pin(*CITY[cname], col, 10) + mm.label(*CITY[cname], cname, 0, 36, 't') + sym(*mm.P(*CITY[cname])))
def sun_small(x, y): return L.sun_at(int(x) - 56, int(y) - 58).replace('r="40"', 'r="22"') if False else f'<circle cx="{x-50:.0f}" cy="{y-56:.0f}" r="22" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>' + ''.join(f'<line x1="{x-50+math.cos(a)*30:.0f}" y1="{y-56+math.sin(a)*30:.0f}" x2="{x-50+math.cos(a)*42:.0f}" y2="{y-56+math.sin(a)*42:.0f}" stroke="#f2a516" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
def sun_wave(x, y): return sun_small(x, y) + line([(x + 28 + i * 10, y + 4 + (6 if i % 2 else -6)) for i in range(5)], BLUE, 5)
put('sci.energy.heat.L4', 'term.14', one(mh1, 'Chennai', '#2a8fd0', sun_wave) + one(mh2, 'Jaisalmer', RED, sun_small) + TITLE('A coast city and a desert city'))

# ===================== cables under the sea =====================
mcb = Map(20, 70, 760, 520, 74, 14, 10)
cables = [('Mumbai', [(72.8, 19.0), (66, 20), (60, 22.5), (56.6, 25.1)], 'Fujairah'), ('Mumbai', [(72.8, 19.0), (64, 17), (55, 14.5), (48, 12.5), (43.4, 11.7)], 'Djibouti'),
          ('Chennai', [(80.3, 13.1), (86, 10), (93, 7), (97, 6.5), (99.3, 5.7), (101.2, 3.0), (103.7, 1.4)], 'Singapore'), ('Chennai', [(80.3, 13.1), (86, 12.4), (92.7, 11.6)], 'Port Blair'),
          ('Kochi', [(76.2, 9.9), (74.5, 10.4), (72.8, 10.6)], 'Lakshadweep'), ('Kochi', [(76.2, 9.9), (74.2, 7.5), (73.5, 4.2)], 'Maldives'), ('Thoothukudi', [(78.1, 8.7), (79.0, 7.9), (79.85, 6.9)], 'Colombo')]
cb = mcb.open() + mcb.land() + mcb.states(None, False)
cols = [BLUE, '#2a8fd0', '#8a4fb3', '#e8593b', '#2aa7a0', '#f28c28', '#5fae4a']
ends = {}
for (c, ps, e), col in zip(cables, cols):
    cb += mcb.line(curve(ps, 12), col, 5)
    ends[e] = ps[-1]
for e, p in ends.items():
    x, y = mcb.P(*p); cb += f'<rect x="{x-6:.0f}" y="{y-6:.0f}" width="12" height="12" fill="#fff" stroke="{INK}" stroke-width="3"/>'
lab = {'Fujairah': (0, -14, 'middle'), 'Djibouti': (-4, 28, 'start'), 'Singapore': (0, 30, 'middle'), 'Port Blair': (0, -16, 'middle'), 'Lakshadweep': (-12, 4, 'end'), 'Maldives': (-12, 8, 'end'), 'Colombo': (14, 26, 'start')}
for e, (dx, dy, a) in lab.items(): cb += mcb.label(*ends[e], e, dx, dy, 's', a)
cb += ''.join(mcb.pin(*CITY[n], INK, 7) for n in ('Mumbai', 'Chennai', 'Kochi')) + mcb.pin(78.1, 8.7, INK, 7)
cb += mcb.label(*CITY['Mumbai'], 'Mumbai', -14, -12, 's', 'end') + mcb.label(*CITY['Chennai'], 'Chennai', 16, -8, 's', 'start') + mcb.label(*CITY['Kochi'], 'Kochi', -12, -8, 's', 'end') + mcb.label(78.1, 8.7, 'Thoothukudi', 14, 6, 's', 'start')
cut = (f'<g transform="translate(150 470)"><circle r="68" fill="#2f3646" stroke="{INK}" stroke-width="4"/><circle r="52" fill="#9aa3b0" stroke="{INK}" stroke-width="3"/><circle r="36" fill="#d98c4a" stroke="{INK}" stroke-width="3"/>'
       f'<circle r="20" fill="#fff6e0" stroke="{INK}" stroke-width="3"/><circle r="4" fill="{RED}"/><circle cx="9" cy="6" r="3" fill="{RED}"/><circle cx="-8" cy="7" r="3" fill="{RED}"/></g>'
       + T(150, 566, 'plastic, steel, copper, fibres', 's') + T(150, 384, 'A cable cut across', 's'))
put('sci.light.light-carries-messages.L4', 'expl.14', cb + mcb.close() + cut + TITLE('Cables on the sea floor, from India'))

# ===================== birds of winter =====================
mb2 = Map(20, 70, 760, 520, 88, 36, 7.8)
bb = mb2.open() + mb2.land() + mb2.states(None, False)
routes = [('Bar-headed goose', 'Mongolia and Tibet', [(100, 47), (92, 39), (85, 33), (79, 28), (76, 24)], BLUE, (0, -14)),
          ('Black-tailed godwit', 'Siberia and Central Asia', [(78, 57), (79, 49), (82, 40), (82, 31), (84, 24)], '#8a4fb3', (0, -14)),
          ('Demoiselle crane', 'Central Asia', [(62, 46), (66, 38), (69, 31), (72.2, 27)], '#2aa7a0', (0, -14)),
          ('Amur falcon', 'East Asia', [(125, 50), (112, 38), (100, 30), (94.6, 26.0)], ORG, (0, -14))]
for name, frm, ps, col, (dx, dy) in routes:
    cv = curve(ps, 14); bb += mb2.arrow(cv, col, 6)
    x, y = mb2.P(*ps[0]); bb += pin(x, y, col, 8) + T(f'{x:.0f}', f'{y-34:.0f}', name, 's') + T(f'{x:.0f}', f'{y-12:.0f}', frm, 's')
put('sci.animals.birds.L4', 'expl.6', bb + mb2.close() + TITLE('Four winter travellers to India') + T(400, 584, 'Amur falcon: rests in Nagaland, then flies on to Africa', 's'))

# ===================== Africa: three oldest hints =====================
ma = Map(20, 70, 760, 520, 18, 3, 7.4)
ab = ma.open() + ma.land(None) + ma.close()
sites = [(17.5, 16.2, 'Chad', 'Toumaï skull', 'about 7 million years', -30, -16, 'end'), (35.8, 0.8, 'Kenya', 'Leg bones', 'about 6 million years', 30, 36, 'start'), (40.5, 10.5, 'Ethiopia', 'Ardi, a skeleton', 'about 4.4 million years', 18, -8, 'start')]
ex = ''
for lo, la, c, t1, t2, dx, dy, a in sites:
    ex += ma.pin(lo, la, RED, 10) + ma.label(lo, la, c, dx, dy - 28, 't', a) + ma.label(lo, la, t1, dx, dy - 4, 's', a) + ma.label(lo, la, t2, dx, dy + 20, 's', a)
put('sci.evolution.human-origins.L4', 'expl.2', ma.open() + ma.land(None) + ma.close(ex) + TITLE('Our oldest known relatives: all in Africa'))

# ===================== world: 17 countries with the most kinds of life =====================
MEGA = ['AUS', 'BRA', 'CHN', 'COL', 'COD', 'ECU', 'IND', 'IDN', 'MDG', 'MYS', 'MEX', 'PNG', 'PER', 'PHL', 'ZAF', 'USA', 'VEN']
mw = Map(20, 90, 760, 400, 10, 12, 2.4)
wb = mw.open()
for k, rr in COUNTRY.items():
    if k != 'ATA' and k != 'IND': wb += mw.shape(rr, '#5fae4a' if k in MEGA else NEIGH, '#7d8b6a', .8)
wb += mw.shape(IND, '#e8593b', INK, 1.4)
ix, iy = mw.P(79, 22)
wb += mw.close(f'<path d="M{ix:.0f},{iy-20:.0f} L{ix+70:.0f},{iy-80:.0f}" stroke="{INK}" stroke-width="3"/>' + T(f'{ix+74:.0f}', f'{iy-84:.0f}', 'India', 't', 'start'))
put('sci.ecology.biodiversity.L4', 'expl.4', wb + TITLE('17 countries hold most kinds of life') + swatch(40, 540, '#5fae4a', 'Most kinds of life') + swatch(290, 540, '#e8593b', 'India') + swatch(450, 540, NEIGH, 'Other countries'))

# ===================== globes =====================
g = L.Globe(400, 330, 225, 22, 78)
lat_rows = [('Kanyakumari', 77.54, 8.08), ('Chennai', 80.27, 13.08), ('Mumbai', 72.88, 19.07), ('Delhi', 77.2, 28.6)]
lay = g.lat(0, col='#ffffff', w=3) + ''.join(g.lat(la, col=c, w=3.5) for (n, lo, la), c in zip(lat_rows, (PURPLE, ORG, BLUE, RED)))
lay += ''.join(L.mark(g, lo, la, c, 7) for (n, lo, la), c in zip(lat_rows, (PURPLE, ORG, BLUE, RED)))
lab_ = ''.join(L.label(g, lo, la, f'{n} {la:.0f}°N' if la != 8.08 else 'Kanyakumari 8°N', dx, dy) for (n, lo, la), dx, dy in zip(lat_rows, (4, 30, -64, -64), (24, 22, 24, -12)))
put('sci.sky.stargazing.L4', 'term.3', g.full(lay) + lab_ + TITLE('Lines of latitude through four cities'))
g = L.Globe(400, 330, 225, 15, 40)
lay = g.lat(0, col=RED, w=5) + g.lon(0, col=BLUE, w=5) + L.mark(g, 80.27, 13.08, INK, 8) + g.lon(75.78, col=INK, w=2.5, dash='6 8') + L.mark(g, 75.78, 23.18, INK, 6)
put('sci.motion.describing-motion.L4', 'expl.2', g.full(lay) + L.label(g, 0, 0, 'Equator 0°', 70, -10) + L.label(g, 0, 45, 'Greenwich 0°', 6, -12) + L.label(g, 80.27, 13.08, 'Chennai', 8, 28) + L.label(g, 80.27, 13.08, '13° N, 80° E', 8, 52) + L.label(g, 75.78, 23.18, 'Ujjain', -44, -12) + TITLE('Where is Chennai?'))
g = L.Globe(400, 330, 225, 10, 125)
a_pts = [(176, 1), (150, 12), (122, 19), (100, 21), (84, 19)]
ps_ = [g.at(*p) for p in a_pts]
cv = g.curve(curve(a_pts, 12), RED if False else INK, 5)
x2, y2 = g.at(84, 19); x1, y1 = g.at(96, 20.5)
ang_ = math.atan2(y2 - y1, x2 - x1)
head = f'<polygon points="{pts([(x2, y2), (x2 - 22 * math.cos(ang_ - .45), y2 - 22 * math.sin(ang_ - .45)), (x2 - 22 * math.cos(ang_ + .45), y2 - 22 * math.sin(ang_ + .45))])}" fill="{INK}"/>'
fx, fy = g.at(79, 21.5)
field = f'<g transform="translate({fx:.0f} {fy:.0f})"><rect x="-28" y="-14" width="56" height="36" rx="4" fill="#5fae4a" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<line x1="-24" y1="{y}" x2="24" y2="{y}" stroke="#2e7d32" stroke-width="3"/>' for y in (-6, 3, 12)) + '</g>'
put('sci.weather.monsoon-and-oceans.L5', 'summary', g.full(g.shade(150, 200, -9, 9, RED, .75)) + g.curve(curve(a_pts, 12), INK, 5) + head + field + L.label(g, 176, 1, 'warm Pacific', 0, -44) + L.label(g, 79, 21.5, 'India', 0, 52) + TITLE('A warm patch, far away, and India\'s fields'))

# ===================== Indian Ocean see-saw =====================
mi2 = Map(20, 70, 760, 520, 72, 3, 9.8)
ib = mi2.open() + mi2.land() + mi2.states(None, False)
def blob(lon, lat, rx, ry, col): x, y = mi2.P(lon, lat); return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity=".65" stroke="{col}" stroke-width="3"/>'
bx, by = mi2.P(74, -13)
beam = (f'<g transform="translate({bx:.0f} {by:.0f})"><polygon points="-28,34 28,34 0,0" fill="#8a6d3b" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
        f'<line x1="-230" y1="-36" x2="230" y2="22" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><line x1="-230" y1="-36" x2="230" y2="22" stroke="#d9a066" stroke-width="4" stroke-linecap="round"/></g>')
put('sci.weather.monsoon-and-oceans.L5', 'expl.12', ib + blob(55, -2, 70, 55, RED) + blob(97, -5, 55, 45, BLUE) + mi2.close(beam + cloud(*mi2.P(74.5, 14.5), 1.3) + mi2.label(55, -2, 'warm', 0, 6, 't') + mi2.label(97, -5, 'cool', 0, 6, 't')
    + mi2.label(55, 10, 'near Africa', 0, 0) + mi2.label(97, 5.5, 'near Sumatra', 0, 0) + mi2.label(74, 22, 'Arabian Sea', 0, 0) + mi2.label(86, 15, 'Bay of Bengal', 0, 0)) + TITLE('The Indian Ocean see-saw'))

# ===================== two kinds of El Nino =====================
def pacific(x, y, patch, title, w_arrow, note):
    f = L.Flat(x, y, 740, 220, 60, 290, -32, 40, shift=True)
    ps = [f.P(*p) for p in patch]; px = sum(p[0] for p in ps) / len(ps); py = sum(p[1] for p in ps) / len(ps)
    d = ''.join(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{r}" ry="{r*.4:.0f}" fill="{RED}" fill-opacity=".45"/>' for r in (68, 46, 26))
    x0, y0 = f.P(81, 20)
    arr = arrow([(px - 60, py - 30), ((px + x0) / 2, py - 120), (x0 + 24, y0)], INK, w_arrow)
    return f.base() + f.end(d + arr) + T(x + 370, y - 10, title, 't') + T(px, py + 56, note, 's')
put('sci.weather.monsoon-and-oceans.L5', 'expl.13', pacific(30, 76, [(-95, -3), (-80, 3)], 'Eastern: warm water near Peru', 4, 'warmest water here') + pacific(30, 340, [(-160, 0), (-150, 3)], 'Central: warm water mid-ocean', 11, 'warmest water here')
    + T(400, 580, 'Thin arrow: India\'s monsoon was normal (1997). Thick arrow: it failed (2002).', 's'))

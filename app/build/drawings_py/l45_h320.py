"""Code-drawn MAPS and globes from Natural Earth (public domain) outlines, for Science L5 units (migration, seasons,
time zones, ozone, immunity, mosquitoes, chimpanzees, life on Earth, disease). Land is drawn without country borders
on globes and world maps, so no border of any country is shown there.
python3 app/build/drawings_py/l45_h320.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

GEO = '/tmp/claude-0/s/794424003747/scratchpad/geo/'
OCEAN, LAND, COAST, NIGHT = '#bfe3f5', '#9ad07a', '#3d6b3a', '#1f2a5c'
RED, ORG, YEL, PURPLE, BLUE = '#e8593b', '#f28c28', '#f6c744', '#8a4fb3', '#4aa3df'
out = {}
_id = [0]

def rings_of(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    return [r for p in polys for r in p]
FEATS = json.load(open(GEO + 'ne_50m_admin_0_countries.geojson'))['features']
LAND_RINGS = [r for f in FEATS for r in rings_of(f['geometry'])]
AFRICA_RINGS = [r for f in FEATS if f['properties']['CONTINENT'] == 'Africa' for r in rings_of(f['geometry'])]
COAST_LINES = []
for f in json.load(open(GEO + 'ne_50m_coastline.geojson'))['features']:
    g = f['geometry']; COAST_LINES += g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]

def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def thickline(ps, col, w=4, dash=None, extra=''):
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + f' {extra}/>')
def pin(x, y, col=RED, r=9): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
def arrowl(ps, col=INK, w=4, dash=None):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); L = 11 + w * 2
    head = [(x1, y1), (x1 - L * math.cos(a - .45), y1 - L * math.sin(a - .45)), (x1 - L * math.cos(a + .45), y1 - L * math.sin(a + .45))]
    return thickline(ps[:-1] + [(x1 - L * .6 * math.cos(a), y1 - L * .6 * math.sin(a))], col, w, dash) + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def sun_at(x, y):
    rays = ''.join(f'<line x1="{x+math.cos(a)*50:.0f}" y1="{y+math.sin(a)*50:.0f}" x2="{x+math.cos(a)*68:.0f}" y2="{y+math.sin(a)*68:.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return rays + f'<circle cx="{x}" cy="{y}" r="40" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>'

class Globe:
    """orthographic globe centred at (cx, cy), radius R, looking at (lat0, lon0); roll turns the picture clockwise (degrees)"""
    def __init__(s, cx, cy, R, lat0=0, lon0=0, roll=0):
        s.cx, s.cy, s.R, s.p0, s.l0, s.roll = cx, cy, R, math.radians(lat0), lon0, math.radians(roll)
        _id[0] += 1; s.id = f'gl{_id[0]}'
    def P(s, lon, lat):
        f, l = math.radians(lat), math.radians(lon - s.l0)
        cosc = math.sin(s.p0) * math.sin(f) + math.cos(s.p0) * math.cos(f) * math.cos(l)
        x = math.cos(f) * math.sin(l); y = math.cos(s.p0) * math.sin(f) - math.sin(s.p0) * math.cos(f) * math.cos(l)
        sx, sy = x, -y
        if cosc < 0:
            L = math.hypot(sx, sy) or 1; sx, sy = sx / L, sy / L
        c, n = math.cos(s.roll), math.sin(s.roll)
        sx, sy = sx * c - sy * n, sx * n + sy * c
        return s.cx + s.R * sx, s.cy + s.R * sy, cosc
    def ring(s, r):
        ps = [s.P(x, y) for x, y in r]
        if all(p[2] < -0.05 for p in ps): return ''
        return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y, _ in ps) + 'Z'
    def shade(s, lo0, lo1, la0, la1, col, op=.5, step=3):
        """a block of the sphere (lon lo0..lo1, lat la0..la1) as one translucent shape: rows of small cells, visible ones only"""
        d = ''
        la = la0
        while la < la1 - 1e-9:
            lb = min(la + step, la1); run = []
            n = max(1, int(round((lo1 - lo0) / step)))
            for k in range(n):
                a, b = lo0 + (lo1 - lo0) * k / n, lo0 + (lo1 - lo0) * (k + 1) / n
                if s.P((a + b) / 2, (la + lb) / 2)[2] > 0: run.append((a, b))
                elif run: d += s.strip(run, la, lb); run = []
            if run: d += s.strip(run, la, lb)
            la = lb
        return f'<path d="{d}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-opacity="{op}" stroke-width="1" stroke-linejoin="round"/>' if False else f'<g opacity="{op}"><path d="{d}" fill="{col}" stroke="{col}" stroke-width="1.2" stroke-linejoin="round"/></g>'
    def strip(s, run, la, lb):
        top = [s.P(run[0][0], lb)] + [s.P(b, lb) for a, b in run]; bot = [s.P(b, la) for a, b in run][::-1] + [s.P(run[0][0], la)]
        return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y, _ in top + bot) + 'Z'
    def curve(s, lonlat, col=INK, w=3, dash=None):
        segs, cur = [], []
        for lo, la in lonlat:
            x, y, c = s.P(lo, la)
            if c > 0.02: cur.append((x, y))
            elif cur: segs.append(cur); cur = []
        if cur: segs.append(cur)
        return ''.join(thickline(sg, col, w, dash) for sg in segs if len(sg) > 1)
    def lat(s, la, **k): return s.curve([(lo, la) for lo in range(-180, 181, 3)], **k)
    def lon(s, lo, **k): return s.curve([(lo, la) for la in range(-90, 91, 3)], **k)
    def at(s, lon, lat):
        x, y, c = s.P(lon, lat); return (x, y) if c > 0.02 else None
    def coast(s, r):
        d, prev = '', False
        for x, y, c in (s.P(*p) for p in r):
            d += ('L' if prev and c > 0 else 'M') + f'{x:.1f},{y:.1f}' if c > 0 else ''
            prev = c > 0
        return d
    def base(s):
        land = ''.join(f'<path d="{d}"/>' for d in (s.ring(r) for r in LAND_RINGS) if d)
        coast = ''.join(f'<path d="{d}" fill="none" stroke="{COAST}" stroke-width="1.2"/>' for d in (s.coast(r) for r in COAST_LINES) if d)
        return (f'<defs><clipPath id="{s.id}"><circle cx="{s.cx}" cy="{s.cy}" r="{s.R}"/></clipPath></defs>'
                f'<circle cx="{s.cx}" cy="{s.cy}" r="{s.R}" fill="{OCEAN}"/><g clip-path="url(#{s.id})">'
                f'<g fill="{LAND}" stroke="{LAND}" stroke-width=".8" fill-rule="evenodd">{land}</g>{coast}')
    def end(s, extra=''): return f'{extra}</g><circle cx="{s.cx}" cy="{s.cy}" r="{s.R}" fill="none" stroke="{INK}" stroke-width="4"/>'
    def full(s, layers=''): return s.base() + layers + s.end()

def mark(g, lon, lat, col=RED, r=9):
    p = g.at(lon, lat); return pin(*p, col, r) if p else ''
def label(g, lon, lat, s, dx=0, dy=-16):
    p = g.at(lon, lat); return T(p[0] + dx, p[1] + dy, s) if p else ''

class Flat:
    """flat (equirectangular) map in a rectangle; shift wraps longitudes below lon0 round by 360 (Pacific maps)"""
    def __init__(s, x, y, w, h, lon0, lon1, lat0, lat1, shift=False):
        s.x, s.y, s.w, s.h, s.lon0, s.lon1, s.lat0, s.lat1, s.shift = x, y, w, h, lon0, lon1, lat0, lat1, shift
        _id[0] += 1; s.id = f'fm{_id[0]}'
    def P(s, lon, lat):
        if s.shift and lon < -30: lon += 360
        return s.x + (lon - s.lon0) / (s.lon1 - s.lon0) * s.w, s.y + (s.lat1 - lat) / (s.lat1 - s.lat0) * s.h
    def path(s, r, close=True): return 'M' + 'L'.join('%.1f,%.1f' % s.P(x, y) for x, y in r) + ('Z' if close else '')
    def lines(s, ps, col=INK, w=3, dash=None): return thickline([s.P(*p) for p in ps], col, w, dash)
    def base(s, rings=None, land=LAND, borders=False, sea=OCEAN):
        L = ''.join(f'<path d="{s.path(r)}"/>' for r in (rings or LAND_RINGS) if not (s.shift and min(p[1] for p in r) < -60))
        C = '' if borders else ''.join(f'<path d="{s.path(r, False)}" fill="none" stroke="{COAST}" stroke-width="1.2"/>' for r in COAST_LINES)
        st = f'stroke="{COAST}" stroke-width="1.5"' if borders else f'stroke="{land}" stroke-width=".8"'
        return (f'<defs><clipPath id="{s.id}"><rect x="{s.x}" y="{s.y}" width="{s.w}" height="{s.h}"/></clipPath></defs>'
                f'<rect x="{s.x}" y="{s.y}" width="{s.w}" height="{s.h}" fill="{sea}"/><g clip-path="url(#{s.id})">'
                f'<g fill="{land}" {st} fill-rule="evenodd">{L}</g>{C}')
    def end(s, extra=''): return f'{extra}</g><rect x="{s.x}" y="{s.y}" width="{s.w}" height="{s.h}" fill="none" stroke="{INK}" stroke-width="4"/>'

def world_land(): return Flat(20, 100, 760, 400, -180, 180, -80, 80)

# ===================== MIGRATION =====================
U = 'sci.animal-behaviour.migration.L5'
g = Globe(400, 310, 235, 20, -30)
put(U, 'term.9', g.full(''.join(g.lat(la, col='#ffffff', w=2.2) for la in (-60, -30, 30, 60)) + g.lat(0, col=RED, w=5)) + T(400, 46, 'Lines of latitude', 't')
    + label(g, -30, 30, '30°N', 0, -8) + label(g, -30, 60, '60°N', 0, -8) + label(g, -30, -30, '30°S', 0, -8))
g = Globe(400, 310, 235, 15, -30)
put(U, 'term.10', g.full(g.shade(-180, 180, -4, 4, RED, .85) + g.lat(0, col=INK, w=2)) + T(400, 46, 'The Equator: a belt round the middle', 't'))

F = Flat(40, 70, 720, 470, -14, 24, 34, 60)
body = F.base(rings=[r for f in FEATS for r in rings_of(f['geometry'])], land='#e6efc9', borders=True)
NL, CH, ES, FR = F.P(5.3, 52.2), F.P(8.2, 46.8), F.P(-3.7, 40.4), F.P(2.3, 49.0)
body += F.end(arrowl([NL, CH], RED, 5, '3 9') + arrowl([(CH[0] - 14, CH[1] + 12), ES], BLUE, 6) + arrowl([(CH[0] - 14, CH[1] - 12), FR], ORG, 6))
body += pin(*NL, RED) + pin(*CH, RED)
body += T(NL[0] + 16, NL[1] - 14, 'Netherlands', 's', 'start') + T(CH[0] + 18, CH[1] + 8, 'Switzerland', 's', 'start')
body += T(ES[0] + 16, ES[1] + 30, 'Spain: young', 's', 'start') + T(FR[0] - 150, FR[1] - 4, 'N. France: old', 's', 'start')
put(U, 'expl.13', body)

# ===================== SEASONS =====================
U = 'sci.day-night-seasons.seasons.L5'
g = Globe(400, 310, 240, 10, 110)
put(U, 'term.8', g.full(g.shade(-180, 180, 0, 90, YEL, .35) + g.shade(-180, 180, -90, 0, PURPLE, .30) + g.lat(0, col=INK, w=4) + mark(g, 78, 22, RED, 8) + mark(g, 134, -25, RED, 8))
    + T(400, 46, 'Two halves of the Earth', 't') + T(130, 135, 'Northern half') + T(130, 530, 'Southern half')
    + label(g, 78, 22, 'India', -48, 4) + label(g, 134, -25, 'Australia', 10, 34))
f = world_land()
put(U, 'term.12', f.base() + f.end(f.lines([(-180, 0), (180, 0)], INK, 3) + f.lines([(-180, 23.44), (180, 23.44)], RED, 4, '10 8') + f.lines([(-180, -23.44), (180, -23.44)], RED, 4, '10 8'))
    + T(400, 52, 'Tropic of Cancer and Tropic of Capricorn', 't') + T(110, f.P(0, 23.44)[1] - 10, 'Cancer') + T(110, f.P(0, -23.44)[1] + 28, 'Capricorn') + T(700, f.P(0, 0)[1] - 8, 'Equator'))
g = Globe(430, 320, 235, 90, 0)
night = f'<path d="M{g.cx},{g.cy-g.R} L{g.cx+g.R},{g.cy-g.R} L{g.cx+g.R},{g.cy+g.R} L{g.cx},{g.cy+g.R}Z" fill="{NIGHT}" fill-opacity=".55"/>'
rays = ''.join(f'<line x1="130" y1="{y}" x2="{g.cx-math.sqrt(235**2-(y-320)**2)-10:.0f}" y2="{y}" stroke="#f2a516" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>' for y in (230, 275, 320, 365, 410))
put(U, 'term.13', sun_at(60, 320) + rays + g.full(night + g.lat(66.56, col=RED, w=5, dash='10 8')) + pin(g.cx, g.cy, INK, 7)
    + T(400, 46, 'Looking down on the North Pole', 't') + T(g.cx, 352, 'North Pole') + T(g.cx, 584, 'Arctic Circle (dashed)') + T(300, 150, 'day') + T(570, 150, 'night'))
g = Globe(380, 320, 215, 25, 0, roll=23.44)
def ring5(g, la):
    s = ''
    for lo in range(-180, 180, 2):
        a, b = g.P(lo, la), g.P(lo + 2, la)
        if a[2] > .02 and b[2] > .02:
            lit = (a[0] + b[0]) / 2 > g.cx
            s += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{"#ffb800" if lit else NIGHT}" stroke-width="7" stroke-linecap="round"/>'
    return s
night = f'<path d="M{g.cx-g.R},{g.cy-g.R} L{g.cx},{g.cy-g.R} L{g.cx},{g.cy+g.R} L{g.cx-g.R},{g.cy+g.R}Z" fill="{NIGHT}" fill-opacity=".5"/>'
sr = ''.join(f'<line x1="655" y1="{y}" x2="605" y2="{y}" stroke="#f2a516" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>' for y in (240, 280, 360, 400))
axis = thickline([(g.cx + 250 * math.sin(g.roll), g.cy - 250 * math.cos(g.roll)), (g.cx - 250 * math.sin(g.roll), g.cy + 250 * math.cos(g.roll))], INK, 3, '8 6')
put(U, 'expl.5', sun_at(715, 320) + sr + g.full(night + ring5(g, 66) + ring5(g, 23.44) + ring5(g, 0)) + axis
    + T(400, 46, 'A leaning Earth: how much of each ring is lit?', 't') + T(400, 585, 'Yellow: in the light. Dark blue: in the night.'))

# ===================== TIME ZONES =====================
U = 'sci.day-night-seasons.time-zones.L5'
def GL(key, title, lat0=15, lon0=0, R=240, layers=None, extra='', roll=0, cy=320):
    g = Globe(400, cy, R, lat0, lon0, roll)
    put(U, key, g.full(layers(g) if layers else '') + T(400, 46, title, 't') + (extra(g) if callable(extra) else extra))
    return g
W = '#ffffff'
g = Globe(400, 285, 190, 18, 78, roll=23.44)
stand = f'<path d="M300,545 Q400,500 500,545 L500,565 L300,565Z" fill="#b9793a" stroke="{INK}" stroke-width="4"/><rect x="385" y="470" width="30" height="62" fill="#c98b4a" stroke="{INK}" stroke-width="4"/>'
arc = f'<path d="M185,325 A215,215 0 0 0 520,465" fill="none" stroke="#c9a227" stroke-width="12" stroke-linecap="round"/><path d="M185,325 A215,215 0 0 0 520,465" fill="none" stroke="{INK}" stroke-width="3"/>'
put(U, 'term.0', stand + g.full(g.lat(0, col=W, w=2.5)) + arc + T(400, 46, 'A classroom globe leans on its stand', 't'))
GL('term.4', 'A red band round the middle', 12, layers=lambda g: g.shade(-180, 180, -5, 5, RED, .95))
GL('term.6', 'The top half', 0, layers=lambda g: g.shade(-180, 180, 0, 90, ORG, .55) + g.lat(0, col=INK, w=4))
GL('term.7', 'The bottom half', 0, layers=lambda g: g.shade(-180, 180, -90, 0, PURPLE, .5) + g.lat(0, col=INK, w=4))
GL('term.10', 'Circles of latitude, stacked', 12, layers=lambda g: ''.join(g.lat(la, col=W if la else RED, w=3 if la else 5) for la in range(-75, 76, 15)))
GL('term.12', 'A line below the Equator', 8, layers=lambda g: g.lat(0, col=W, w=3) + g.lat(-23.44, col=RED, w=6), extra=lambda g: label(g, 0, -23.44, 'Tropic of Capricorn', 0, 28))
GL('term.13', 'A circle round the top', 40, layers=lambda g: g.lat(66.56, col=RED, w=6) + g.lat(0, col=W, w=2))
GL('term.18', 'Lines from pole to pole', 18, 20, layers=lambda g: ''.join(g.lon(lo, col=W, w=2.5) for lo in range(-180, 180, 15)))
GL('term.20', 'The line through England', 22, 10, layers=lambda g: ''.join(g.lon(lo, col=W, w=2) for lo in range(-180, 180, 30) if lo) + g.lon(0, col=RED, w=7) + g.lat(0, col=W, w=2),
   extra=lambda g: label(g, 0, 53, '0°', 12, -38) + label(g, 0, 53, 'England', -70, -10))
GL('term.22', 'The right half', 18, 0, layers=lambda g: g.shade(0, 180, -90, 90, ORG, .55) + g.lon(0, col=RED, w=6))
GL('term.23', 'The left half', 18, 0, layers=lambda g: g.shade(-180, 0, -90, 90, BLUE, .55) + g.lon(0, col=RED, w=6))
GL('term.26', 'A net of lines', 20, 30, layers=lambda g: ''.join(g.lat(la, col=W, w=2) for la in range(-75, 76, 15)) + ''.join(g.lon(lo, col=W, w=2) for lo in range(-180, 180, 15)))
f = Flat(20, 130, 760, 380, -180, 180, -90, 90)
bands = ''
for k in range(-12, 13):
    x0, y0 = f.P(max(-180, 15 * k - 7.5), 90); x1, y1 = f.P(min(180, 15 * k + 7.5), -90)
    bands += f'<rect x="{x0:.1f}" y="{y0}" width="{x1-x0:.1f}" height="{y1-y0}" fill="{["#ffd9a8", "#cfe8ff"][k % 2]}" fill-opacity=".55"/>'
base34 = f.base() + bands + f.end()
put(U, 'term.34', base34 + T(400, 60, '24 bands, one for each hour', 't'))
hours = ''.join(f'<text x="{f.P(15 * k, 0)[0]:.1f}" y="122" text-anchor="middle" style="font:700 17px sans-serif;fill:{INK}">{(12 + k) % 24}</text>' for k in range(-12, 13))
put(U, 'expl.12', base34 + T(400, 52, 'Noon in Greenwich: what is the hour elsewhere?', 't') + hours + T(400, 545, '0°') + T(400, 572, '24-hour clock; each band is 15° wide'))
g = Globe(400, 330, 215, 0, 0)
put(U, 'expl.1', g.full(g.shade(-180, 180, 0, 90, ORG, .5) + g.shade(-180, 180, -90, 0, PURPLE, .45) + g.lat(0, col=INK, w=7)) + pin(400, 115, RED) + pin(400, 545, RED)
    + T(400, 46, 'Two hemispheres', 't') + T(150, 200, 'Northern') + T(150, 228, 'Hemisphere') + T(150, 440, 'Southern') + T(150, 468, 'Hemisphere')
    + T(400, 98, 'North Pole') + T(400, 580, 'South Pole') + T(660, 322, 'Equator'))
g1, g2 = Globe(215, 330, 165, 90, 0), Globe(590, 330, 165, -50, 20)
put(U, 'expl.5', g1.full(''.join(g1.lon(lo, col=W, w=3) for lo in range(0, 360, 30)) + g1.lat(0, col=RED, w=3)) + pin(215, 330, INK, 7)
    + g2.full(''.join(g2.lon(lo, col=W, w=3) for lo in range(-180, 180, 30))) + T(400, 46, 'Lines of longitude meet at the poles', 't')
    + T(215, 540, 'Looking down at the North Pole') + T(590, 540, 'Side view, near the South Pole'))
g = Globe(400, 330, 225, 12, 25)
put(U, 'expl.6', g.full(g.shade(0, 180, -90, 90, ORG, .45) + g.shade(-180, 0, -90, 90, BLUE, .4) + g.lon(0, col=RED, w=8) + mark(g, 78, 22, RED, 8))
    + T(400, 46, 'Zero degrees: east and west', 't') + T(110, 330, 'Western') + T(110, 358, 'Hemisphere') + T(690, 330, 'Eastern') + T(690, 358, 'Hemisphere')
    + label(g, 78, 22, 'India', 0, 30))
g = Globe(400, 320, 235, 28, 40)
put(U, 'expl.7', g.full(g.lon(0, col=RED, w=6) + g.lon(2.35, col=PURPLE, w=6) + g.lon(75.77, col=ORG, w=6) + g.lat(0, col=W, w=2)
                         + mark(g, 75.77, 23.2, ORG, 9) + mark(g, 2.35, 48.85, PURPLE, 8) + mark(g, 0, 51.5, RED, 8))
    + T(400, 46, 'Which line is zero?', 't') + T(110, 540, 'Greenwich', 's', 'start') + T(110, 570, 'Paris', 's', 'start') + T(610, 540, 'Ujjain', 's', 'start')
    + pin(90, 534, RED, 7) + pin(90, 564, PURPLE, 7) + pin(590, 534, ORG, 7))
f = Flat(20, 110, 760, 400, 120, 250, -60, 70, shift=True)
IDL = [(180, 90), (180, 68), (-170, 66), (-170, 53), (180, 51), (180, 5), (-150, 5), (-150, -10), (-172, -15), (-175, -17), (-172, -22), (-172, -45), (180, -51), (180, -90)]
put(U, 'expl.16', f.base() + f.end(f.lines(IDL, RED, 6)) + T(400, 56, 'The International Date Line', 't') + T(250, 160, 'Monday', 't') + T(640, 160, 'Sunday', 't')
    + T(f.P(-155, 2)[0], f.P(-155, 2)[1] - 14, 'Kiribati'))

# ===================== OZONE =====================
U = 'sci.environment.pollution.L5'
body = T(400, 46, 'The ozone hole over Antarctica', 't')
for i, (cx, fr, lab) in enumerate(((140, .62, 'Today'), (400, .42, 'About 2040'), (660, 0, 'About 2066'))):
    g = Globe(cx, 300, 108, -90, 0)
    hole = f'<circle cx="{cx}" cy="300" r="{108*fr:.0f}" fill="#fff6e0" fill-opacity=".92" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>' if fr else ''
    body += f'<circle cx="{cx}" cy="300" r="124" fill="{BLUE}" fill-opacity=".45" stroke="{INK}" stroke-width="3"/>' + g.full(hole) + T(cx, 470, lab)
    pass
put(U, 'expl.16', body + T(400, 540, 'Blue ring: the ozone layer. Seen from below the South Pole.'))

# ===================== IMMUNITY =====================
U = 'sci.body.immune-system.L5'
f = world_land()
A, B, C, D = (-5, 10), (89, 23.5), (-71, 42.4), (-2.2, 51.8)
put(U, 'expl.12', f.base() + f.end(f.lines([A, D, C], INK, 3, '3 10') + f.lines([A, B], INK, 3, '3 10') + ''.join(pin(*f.P(*p), RED, 10) for p in (A, B, C, D)))
    + T(f.P(*A)[0], f.P(*A)[1] + 38, 'West Africa') + T(f.P(*B)[0] + 10, f.P(*B)[1] - 18, 'Bengal') + T(f.P(*C)[0] + 10, f.P(*C)[1] + 38, 'Boston')
    + T(f.P(*D)[0] + 100, f.P(*D)[1] - 30, 'Gloucestershire') + T(400, 52, 'Four places, one idea', 't'))

# ===================== AFRICA =====================
f = Flat(160, 80, 480, 480, -20, 55, -37, 38)
U = 'sci.how-we-know.science-and-right-wrong.L5'
bx, by = f.P(-3.5, 12.0)
bugs = ''.join(f'<ellipse cx="{bx+dx:.0f}" cy="{by+dy:.0f}" rx="9" ry="4" fill="{INK}" transform="rotate({r} {bx+dx:.0f} {by+dy:.0f})"/>'
               f'<line x1="{bx+dx-5:.0f}" y1="{by+dy-3:.0f}" x2="{bx+dx-12:.0f}" y2="{by+dy-12:.0f}" stroke="{INK}" stroke-width="2.5"/>'
               f'<line x1="{bx+dx+5:.0f}" y1="{by+dy-3:.0f}" x2="{bx+dx+12:.0f}" y2="{by+dy-12:.0f}" stroke="{INK}" stroke-width="2.5"/>' for dx, dy, r in ((0, 0, 20), (22, -16, -30), (-20, -14, 40), (14, 18, 10)))
defs = (f'<defs><radialGradient id="rg"><stop offset="0" stop-color="{RED}" stop-opacity=".75"/><stop offset=".6" stop-color="{RED}" stop-opacity=".3"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>'
        '<clipPath id="afc">' + ''.join(f'<path d="{f.path(r)}"/>' for r in AFRICA_RINGS) + '</clipPath></defs>')
put(U, 'expl.14', f.base(AFRICA_RINGS, '#f0ead2', True, '#d7ecf7') + defs + f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="330" fill="url(#rg)" clip-path="url(#afc)"/>'
    + f.end(bugs + pin(bx, by, RED, 6)) + T(400, 46, 'Where could released mosquitoes spread?', 't') + T(bx + 8, by + 40, 'released here', 's', 'start') + T(400, 584, 'Borders are only lines on a map'))
U = 'sci.evolution.closest-cousins.L5'
tai, gom = f.P(-7.1, 5.8), f.P(29.6, -4.7)
put(U, 'term.11', f.base(AFRICA_RINGS, '#cfe5b0', False, '#d7ecf7') + f.end(pin(*tai, RED, 10) + pin(*gom, PURPLE, 10))
    + T(tai[0] + 18, tai[1] - 16, 'Taï forest: cracking nuts', 's', 'start') + T(gom[0] - 16, gom[1] + 44, 'Gombe: fishing for termites', 's', 'end')
    + T(400, 46, 'Chimpanzee habits differ from forest to forest', 't'))

# ===================== WORLD PINS =====================
f = world_land()
spots = [('Tiger', 100, 22, RED, 0, -22), ('Kangaroo', 134, -25, ORG, 0, 36), ('Lemur', 47, -19, PURPLE, -16, 38)]
put('sci.habitats.where-life-lives.L5', 'term.0', f.base() + f.end() + ''.join(pin(*f.P(lo, la), col, 11) for _, lo, la, col, _, _ in spots)
    + ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n) for n, lo, la, _, dx, dy in spots) + T(400, 56, 'Different animals, different lands', 't'))
dots = [(-100, 40), (-60, -10), (10, 50), (20, 5), (80, 40), (135, -25), (-70, 45), (30, 30), (105, 15), (-48, -20), (120, 30), (25, -28)]
put('sci.health.how-diseases-spread.L5', 'term.7', f.base() + f.end() + ''.join(pin(*f.P(*p), RED, 8) for p in dots) + T(400, 56, 'Marks on every continent', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

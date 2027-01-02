"""Map drawings (from Natural Earth outlines, public domain) for several L4/L5 science units:
python3 app/build/drawings_py/l45_h322.py <out dir>   (set GEO to the folder holding ne_50m_admin_0_countries.geojson)"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, text, INK

GEO = os.environ.get('GEO', '/tmp/claude-0/s/794424003747/scratchpad/geo')
SEA, LAND, ICE = '#bfe3f2', '#a9d68b', '#fdfdfd'
CONT = {'Africa': '#f2c36b', 'Asia': '#e98f8f', 'Europe': '#b9a2e0', 'North America': '#8fc4ec', 'South America': '#9ad48a',
        'Oceania': '#f0a8c8', 'Antarctica': '#e8eef4'}
FEATS = json.load(open(os.path.join(GEO, 'ne_50m_admin_0_countries.geojson')))['features']


def rings(f):
    g = f['geometry']
    polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    return [p[0] for p in polys]


def country(name): return [f for f in FEATS if f['properties']['NAME'] == name]


class Flat:
    """Equirectangular window: lon/lat box fitted into an 800 x 600 page (xs squeezes longitude for high latitudes)."""
    def __init__(self, lon0, lon1, lat0, lat1, x=20, y=70, w=760, h=470, xs=1):
        k = min(w / ((lon1 - lon0) * xs), h / (lat1 - lat0))
        self.k, self.xs, self.l0, self.t = k, xs, lon0, lat1
        self.w, self.h = k * xs * (lon1 - lon0), k * (lat1 - lat0)
        self.x, self.y = x + (w - self.w) / 2, y + (h - self.h) / 2

    def p(self, lon, lat): return self.x + (lon - self.l0) * self.k * self.xs, self.y + (self.t - lat) * self.k

    def sea(self): return f'<rect x="{self.x:.1f}" y="{self.y:.1f}" width="{self.w:.1f}" height="{self.h:.1f}" rx="10" fill="{SEA}" stroke="{INK}" stroke-width="3"/><clipPath id="c"><rect x="{self.x:.1f}" y="{self.y:.1f}" width="{self.w:.1f}" height="{self.h:.1f}" rx="10"/></clipPath>'

    def path(self, ring): return 'M' + 'L'.join('%.1f,%.1f' % self.p(*q[:2]) for q in ring) + 'Z'

    def land(self, fill=LAND, by_continent=False, only=None, stroke=None):
        out = '<g clip-path="url(#c)">'
        for f in FEATS:
            n = f['properties']['NAME']
            if only is not None and n not in only: continue
            if f['properties']['CONTINENT'].startswith('Seven'): continue
            c = CONT.get(f['properties']['CONTINENT'], fill) if by_continent else fill
            if callable(fill) and not by_continent: c = fill(n)
            st = f'stroke="{stroke}" stroke-width="1"' if stroke else f'stroke="{c}" stroke-width="1.2"'
            out += f'<path d="{" ".join(self.path(r) for r in rings(f))}" fill="{c}" {st}/>'
        return out + '</g>'

    def poly(self, pts, fill, op=1, dash=False, stroke=INK):
        d = ' stroke-dasharray="10 7"' if dash else ''
        return f'<g clip-path="url(#c)"><path d="{self.path(pts)}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="3"{d}/></g>'

    def arc(self, a, b, bend=.25, w=6, col=INK, head=True):
        (x1, y1), (x2, y2) = self.p(*a), self.p(*b)
        mx, my = (x1 + x2) / 2 - (y2 - y1) * bend, (y1 + y2) / 2 + (x2 - x1) * bend
        return f'<path d="M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (' marker-end="url(#b)"' if head else '') + '/>'

    def pt(self, lon, lat, r=9, col='#d6403a'): return circ(*self.p(lon, lat), r, col)

    def lab(self, lon, lat, s, dy=0, dx=0, anchor='middle'):
        x, y = self.p(lon, lat)
        return text(round(x + dx), round(y + dy), s, 's', anchor)


WORLD = lambda: Flat(-180, 180, -58, 84)

# ---- globe -----------------------------------------------------------------------------------------------------


def inpoly(x, y, pts):
    c = False
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i - 1], pts[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c


class Globe:
    def __init__(self, lon0=80, lat0=20, cx=400, cy=300, R=235):
        self.l0, self.f0, self.cx, self.cy, self.R = math.radians(lon0), math.radians(lat0), cx, cy, R

    def p(self, lon, lat):
        l, f = math.radians(lon) - self.l0, math.radians(lat)
        x = math.cos(f) * math.sin(l)
        y = math.cos(self.f0) * math.sin(f) - math.sin(self.f0) * math.cos(f) * math.cos(l)
        vis = math.sin(self.f0) * math.sin(f) + math.cos(self.f0) * math.cos(f) * math.cos(l) > 0
        if not vis:
            n = math.hypot(x, y) or 1
            x, y = x / n, y / n
        return self.cx + self.R * x, self.cy - self.R * y, vis

    def path(self, ring, step=1):
        pts, any_vis = [], False
        for q in ring[::step]:
            x, y, v = self.p(q[0], q[1]); any_vis |= v; pts.append((x, y))
        return ('M' + 'L'.join('%.1f,%.1f' % t for t in pts) + 'Z') if any_vis else ''

    def disc(self, fill=SEA): return f'<circle cx="{self.cx}" cy="{self.cy}" r="{self.R}" fill="{fill}"/><clipPath id="g"><circle cx="{self.cx}" cy="{self.cy}" r="{self.R}"/></clipPath>'

    def rim(self): return f'<circle cx="{self.cx}" cy="{self.cy}" r="{self.R}" fill="none" stroke="{INK}" stroke-width="5"/>'

    def land(self, fill=LAND, names=None, by_continent=False):
        o = '<g clip-path="url(#g)">'
        for f in FEATS:
            n = f['properties']['NAME']
            if names is not None and n not in names: continue
            if f['properties']['CONTINENT'].startswith('Seven'): continue
            c = CONT.get(f['properties']['CONTINENT'], fill) if by_continent else fill
            d = ' '.join(self.path(r) for r in rings(f))
            if d.strip(): o += f'<path d="{d}" fill="{c}" stroke="{c}" stroke-width="1.2"/>'
        return o + '</g>'

    def poly(self, pts, fill, op=1, dash=False):
        dd = ' stroke-dasharray="10 7"' if dash else ''
        return f'<g clip-path="url(#g)"><path d="{self.path(pts)}" fill="{fill}" fill-opacity="{op}" stroke="{INK}" stroke-width="{3 if dash else 0}"{dd}/></g>'

    def region(self, inside, fill=ICE, step=2):
        """Fill every lon/lat cell whose centre is inside(lon, lat): works at any angle of view."""
        d = ''
        for la in range(-90, 90, step):
            for lo in range(-180, 180, step):
                if not inside(lo + step / 2, la + step / 2): continue
                c = [self.p(lo, la), self.p(lo + step, la), self.p(lo + step, la + step), self.p(lo, la + step)]
                if sum(v for _, _, v in c) >= 2: d += 'M' + 'L'.join('%.1f,%.1f' % (x, y) for x, y, _ in c) + 'Z'
        return f'<path d="{d}" fill="{fill}" stroke="{fill}" stroke-width="1"/>'

    def cap(self, lat, fill=ICE):
        return self.region((lambda lo, la: la > lat) if lat > 0 else (lambda lo, la: la < lat), fill)

    def sheet(self, pts, fill=ICE): return self.region(lambda lo, la: inpoly(lo, la, pts), fill)

    def latline(self, lat, col=INK, w=2, dash=False):
        d = ' stroke-dasharray="6 6"' if dash else ''
        segs, cur = [], []
        for l in range(-180, 181, 3):
            x, y, v = self.p(l, lat)
            if v: cur.append((x, y))
            elif cur: segs.append(cur); cur = []
        if cur: segs.append(cur)
        return '<g clip-path="url(#g)">' + ''.join(f'<path d="M{"L".join("%.1f,%.1f" % t for t in s)}" fill="none" stroke="{col}" stroke-width="{w}"{d}/>' for s in segs if len(s) > 1) + '</g>'

    def lonline(self, lon, col=INK, w=2):
        pts = [self.p(lon, la) for la in range(-90, 91, 3)]
        segs, cur = [], []
        for x, y, v in pts:
            if v: cur.append((x, y))
            elif cur: segs.append(cur); cur = []
        if cur: segs.append(cur)
        return ''.join(f'<path d="M{"L".join("%.1f,%.1f" % t for t in s)}" fill="none" stroke="{col}" stroke-width="{w}"/>' for s in segs if len(s) > 1)


def shade(g): return f'<circle cx="{g.cx}" cy="{g.cy}" r="{g.R}" fill="url(#sh)"/>'


SH = '<defs><radialGradient id="sh" cx=".35" cy=".3" r=".8"><stop offset=".55" stop-color="#1f2440" stop-opacity="0"/><stop offset="1" stop-color="#1f2440" stop-opacity=".22"/></radialGradient></defs>'

# ice-age sheets, rough outlines (lon, lat) about 20,000 years ago
LAUR = [(-165, 66), (-150, 62), (-141, 59), (-130, 54), (-125, 49), (-112, 48), (-100, 41), (-90, 39), (-80, 40), (-72, 41), (-65, 44),
        (-60, 47), (-58, 52), (-62, 58), (-68, 62), (-76, 65), (-82, 70), (-95, 74), (-115, 74), (-135, 70), (-155, 70)]
FENNO = [(-10, 54), (-6, 51.5), (2, 52), (8, 53), (14, 52), (22, 53), (30, 56), (40, 62), (52, 66), (62, 69), (85, 75), (100, 77), (70, 80),
         (30, 81), (10, 78), (-8, 70), (-12, 62)]
ICE_SHEETS = lambda: [LAUR, FENNO]


def globe_page(g, body, cap=None, title=None):
    return wrap(SH + g.disc() + body + shade(g) + g.rim() + (text(400, 50, title, 't') if title else '') + (text(400, 580, cap, 's') if cap else ''))


def g_land(g, ice=(), caps=(), by=False, fill=LAND, extra=''):
    b = g.land(fill, by_continent=by)
    for lat in caps: b += g.cap(lat)
    for pts in ice: b += g.poly(pts, ICE, .95)
    return b + extra


MK = '<defs><marker id="b" markerUnits="userSpaceOnUse" markerWidth="26" markerHeight="26" refX="18" refY="13" orient="auto"><path d="M2,2 L24,13 L2,24 L8,13z" fill="#1f2440"/></marker></defs>'


def flat_page(m, body, title=None, cap=None): return wrap(MK + m.sea() + body + (text(400, 42, title, 't') if title else '') + (text(400, round(m.y + m.h + 42), cap, 's') if cap else ''))


o = {}
ICE_U = 'sci.weather.ice-ages.L5'

# ---------------- ice ages ----------------
g = Globe(30, 10)
o[f'{ICE_U}__term.2'] = globe_page(g, g_land(g, caps=(58, -58)), 'white ice caps at both poles')
g = Globe(-60, 38)
b = g.land() + g.sheet(LAUR) + g.sheet(FENNO) + g.cap(78) + g.region(lambda lo, la: any(inpoly(lo, la, r) for f in country('Greenland') for r in rings(f)))
o[f'{ICE_U}__term.3'] = globe_page(g, b, 'ice sheets over the north')
g = Globe(70, 25)
o[f'{ICE_U}__term.4'] = globe_page(g, g_land(g, caps=(78, -72), fill='#6fbf55'), 'a green Earth with small ice caps today')
g = Globe(70, 20)
o[f'{ICE_U}__term.35'] = wrap(SH + g.disc('#ffffff') + g.land('#f1f4f8') + shade(g) + g.rim() + text(400, 580, 'a white Earth: ice everywhere', 's'))
g = Globe(75, 15)
lines = ''.join(g.latline(la, '#c2417a' if la == 0 else INK, 4 if la == 0 else 2) for la in (-60, -30, 0, 30, 60))
o[f'{ICE_U}__term.18'] = globe_page(g, g_land(g, caps=()) + lines, 'lines of latitude')
# tilted axis
g = Globe(70, 12, 400, 320, 200)
ax = 23.4
axis = f'<line x1="{400 - 255 * math.sin(math.radians(ax))}" y1="{320 + 255 * math.cos(math.radians(ax))}" x2="{400 + 255 * math.sin(math.radians(ax))}" y2="{320 - 255 * math.cos(math.radians(ax))}" stroke="#d6403a" stroke-width="7" stroke-linecap="round"/>'
vert = f'<line x1="400" y1="40" x2="400" y2="600" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>'
o[f'{ICE_U}__term.12'] = wrap(SH + vert + g.disc() + g.land() + shade(g) + g.rim() + axis + text(400, 34, 'tilt: about 23 degrees', 's'))
o[f'{ICE_U}__term.13'] = wrap(SH + vert + g.disc() + g.land() + shade(g) + g.rim() + axis + text(400, 34, 'the Earth leans to one side', 's'))
# 20,000-years ago ice on world map
m = WORLD()
b = m.land(LAND) + ''.join(m.poly(r, ICE, 1, stroke=INK) for n in ('Greenland', 'Antarctica') for f in country(n) for r in rings(f)) \
    + m.poly(LAUR, ICE, .95) + m.poly(FENNO, ICE, .95) + m.lab(-100, 58, 'ice', 0) + m.lab(40, 66, 'ice')
o[f'{ICE_U}__term.6'] = flat_page(m, b, 'Ice sheets at their widest', 'about 20,000 years ago (rough outlines)')
m = WORLD()
o[f'{ICE_U}__term.34'] = flat_page(m, m.land(by_continent=True) + m.lab(20, 5, 'Africa') + m.lab(-100, 45, 'North America') + m.lab(-60, -15, 'South America') + m.lab(90, 50, 'Asia') + m.lab(18, 54, 'Europe', -14) + m.lab(134, -26, 'Australia'), 'The continents')
# north pole view
g = Globe(0, 90, 400, 310, 230)
b = g.land()
b += ''.join(g.poly(pts, '#ffffff', .55, dash=True) for pts in ICE_SHEETS()) + g.cap(82, ICE) + g.region(lambda lo, la: any(inpoly(lo, la, r) for f in country('Greenland') for r in rings(f)))
b += text(190, 350, 'ice then', 's') + text(400, 306, 'ice today', 's')
o[f'{ICE_U}__expl.0'] = globe_page(g, b, 'dashed: ice 20,000 years ago (rough)', 'Seen from above the North Pole')

# ---------------- monsoon ----------------
MON = 'sci.weather.monsoon-and-oceans.L5'


def patch(m, lon, lat, rx, ry, col='#e8483a'):
    x, y = m.p(lon, lat)
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity=".55" stroke="{col}" stroke-width="3"/>'


m = WORLD()
b = m.land() + patch(m, 160, -3, 62, 26) + m.arc((150, 8), (84, 20), -.35, 6) + m.pt(79, 22, 10, '#2f9e44')
b += m.lab(160, -3, 'warm sea', 6) + m.lab(79, 22, 'India', 36, -10)
o[f'{MON}__expl.11'] = flat_page(m, b, 'A warm Pacific changes the rain', 'red: warm sea · arrow to India')

# ---------------- evolution: out of Africa ----------------
HO = 'sci.evolution.human-origins.L4'
m = Flat(-25, 160, -42, 62)
b = m.land(by_continent=False)
trail = [(38, 6), (36, 30), (44, 41.7), (70, 38), (100, 25), (113, 3), (112, -7.5)]
tr = 'M' + 'L'.join('%.1f,%.1f' % m.p(*q) for q in trail)
b += f'<path d="{tr}" fill="none" stroke="#d6403a" stroke-width="6" stroke-dasharray="3 12" stroke-linecap="round" marker-end="url(#b)"/>'
b += m.pt(38, 6, 11, '#2f9e44') + m.lab(38, 6, 'East Africa', 28, 0)
b += m.pt(44.3, 41.7, 9) + m.lab(44.3, 41.7, 'Georgia', -14)
b += m.pt(111, 25.5, 9) + m.lab(111, 25.5, 'China', -14)
b += m.pt(112.5, -7.5, 9) + m.lab(112.5, -7.5, 'Java', 30)
o[f'{HO}__expl.8'] = flat_page(m, b, 'The first walk out of Africa', 'Georgia: about 1.8 million years ago')

m = WORLD()
routes = [((20, 8), (80, 25), '', -.2), ((20, 8), (140, -25), '', .3), ((20, 12), (10, 48), '', -.25), ((20, 8), (-100, 55), '', .6)]
b = m.land()
for a, c, _, bend in [((22, 6), (78, 22), '', -.2), ((22, 6), (45, 55), '', .3), ((22, 6), (133, -25), '', .35), ((22, 6), (-100, 42), '', -.5)]:
    b += m.arc(a, c, bend, 5)
b += m.pt(37, 8, 11, '#2f9e44') + m.lab(37, 8, 'Africa', 44, -70)
b += m.lab(60, 40, 'about 45,000 years', -66, 0)[:0]
b += m.lab(75, 18, 'about 55,000', 26, 0) + m.lab(130, -26, 'about 60,000', 30, 0) + m.lab(25, 50, 'about 45,000', -32, 0) + m.lab(-100, 38, 'about 16,000', 30, 0)
o[f'{HO}__expl.15'] = flat_page(m, b, 'People spread from Africa', 'rough dates, years ago')

# ---------------- frontiers: vaccines from India ----------------
FR = 'sci.frontiers.medicine-of-tomorrow.L4'
m = WORLD()
b = m.land() + m.arc((78, 20), (25, 2), .25, 8) + m.arc((78, 20), (105, 22), -.5, 8) + m.arc((78, 20), (-60, -12), -.12, 8)
vx, vy = m.p(78, 20)
vial = f'<rect class="o" x="{vx - 16:.0f}" y="{vy - 34:.0f}" width="32" height="56" rx="6" fill="#f4f9ff"/><rect class="o" x="{vx - 18:.0f}" y="{vy - 44:.0f}" width="36" height="14" rx="4" fill="#d6403a"/><rect x="{vx - 10:.0f}" y="{vy - 6:.0f}" width="20" height="22" fill="#4aa3df"/>'
b += vial + m.lab(25, 2, 'Africa', 40) + m.lab(110, 24, 'Asia', -24) + m.lab(-60, -12, 'South America', 44)
o[f'{FR}__expl.18'] = flat_page(m, b, 'Vaccines made in India travel the world')
m = WORLD()
tx, ty = 400, 300
tick = f'<path d="M{tx - 90},{ty + 10} L{tx - 30},{ty + 70} L{tx + 100},{ty - 80}" fill="none" stroke="#2f9e44" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
o[f'{FR}__term.12'] = flat_page(m, m.land() + tick, None, 'a tick on the whole world')

# ---------------- where life lives ----------------
WL = 'sci.habitats.where-life-lives.L4'
m = WORLD()
o[f'{WL}__term.7'] = flat_page(m, m.land(by_continent=True), 'Continents in different colours')
m = Flat(100, 185, -53, 12)
b = m.land('#d9e8c4', stroke=None) + m.land(lambda n: '#f0a24a' if n in ('Australia', 'Papua New Guinea') else '#d9e8c4')
b += m.arc((147, -30), (173, -41), -.3, 6) + m.lab(135, -25, 'Australia', 0) + m.lab(144, -5, 'New Guinea', -12) + m.lab(173, -46, 'New Zealand', 30)
b += text(round(m.p(158, -26)[0]), round(m.p(158, -26)[1]), 'a wallaby, by ship', 's')
o[f'{WL}__expl.2'] = flat_page(m, b, 'Same lands, one new home')
m = WORLD()
b = m.land()
b += m.arc((78, 18), (-77, 18), -.38, 5) + m.arc((78, 18), (140, -25), .3, 5)
b += m.pt(78, 18, 10, '#2f9e44') + m.lab(78, 18, 'India', 30, 22)
b += m.arc((150, -5), (144, 13.4), -.2, 5, '#d6403a')
b += m.lab(-77, 18, 'mongoose', -34, 0) + m.lab(140, -25, 'myna', 36, 0) + m.lab(144, 13.4, 'snake', -26, -30)
o[f'{WL}__expl.15'] = flat_page(m, b, 'Animals that travelled with people')

# ---------------- more world and region maps ----------------
FOS = 'sci.evolution.fossils-and-extinction.L4'
m = Flat(-180, 180, -86, 84)
o[f'{FOS}__term.33'] = flat_page(m, m.land(by_continent=True) + m.lab(20, 5, 'Africa') + m.lab(-100, 45, 'N. America') + m.lab(-60, -15, 'S. America') + m.lab(90, 52, 'Asia') + m.lab(18, 54, 'Europe', -14) + m.lab(134, -26, 'Australia') + m.lab(0, -78, 'Antarctica', 0), 'The seven continents')

LF = 'sci.planet-earth.landforms.L4'
parts = ''
for cx, cy, lo, la in ((210, 175, 20, 25), (590, 175, -90, 20), (210, 440, 135, -20), (590, 440, 30, -45)):
    g = Globe(lo, la, cx, cy, 115)
    parts += g.disc().replace('id="g"', f'id="g{cx}{cy}"') + g.land(by_continent=True).replace('url(#g)', f'url(#g{cx}{cy})') + shade(g) + g.rim()
o[f'{LF}__term.45'] = wrap(SH + parts + text(400, 330, '', 's') + text(400, 40, 'Seven continents on the globe', 't'))

ST = 'sci.planet-earth.structure-of-earth.L4'
g = Globe(150, 48, 400, 310, 230)
px, py, _ = g.p(0, 90)
mx, my, _ = g.p(160, 86)
flag = f'<line x1="{mx:.0f}" y1="{my:.0f}" x2="{mx:.0f}" y2="{my - 52:.0f}" stroke="{INK}" stroke-width="5"/><path d="M{mx:.0f},{my - 52:.0f} L{mx + 48:.0f},{my - 40:.0f} L{mx:.0f},{my - 28:.0f}Z" fill="#d6403a" stroke="{INK}" stroke-width="3"/>'
pole = f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{px:.0f}" y2="{py - 70:.0f}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + dot(round(px), round(py), 7, INK)
o[f'{ST}__term.41'] = globe_page(g, g.land() + pole + flag, 'flag: magnetic pole · dot: the spin pole') 

MG = 'sci.magnets.compass-and-earth.L4'
m = WORLD()
x, y = m.p(-40, -26)
b = m.land() + f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{40 * m.k:.0f}" ry="{19 * m.k:.0f}" fill="#4a7fd8" fill-opacity=".45" stroke="#4a7fd8" stroke-width="4" stroke-dasharray="10 7"/>' + m.lab(-40, -26, 'weak field', 8) + m.lab(-40, -43, 'South Atlantic', 12)
o[f'{MG}__term.29'] = flat_page(m, b, 'A weak patch of Earth\'s magnetic field')

MN = 'sci.microorganisms.germs.L4'
m = WORLD()
b = m.land()
for ln, lt in ((-100, 40), (-75, -10), (-60, -30), (-3, 50), (20, 50), (15, 0), (30, -20), (38, 8), (45, 25), (78, 22), (105, 30), (120, 35), (135, -25), (100, 60), (60, 55), (-120, 50), (-95, 20), (150, 62), (24, 62), (26, -30)):
    b += m.pt(ln, lt, 8)
o[f'{MN}__term.19'] = flat_page(m, b, 'Germs are on every continent', 'each red dot: a place germs live')

HN = 'sci.me-and-others.human-nature.L4'
m = WORLD()
def sheets(lon, lat, n):
    x, y = m.p(lon, lat); o_ = ''
    for i in range(n):
        o_ += f'<rect x="{x - 24 + (i % 2) * 3:.0f}" y="{y - i * 7:.0f}" width="48" height="34" rx="3" fill="#fffdf5" stroke="{INK}" stroke-width="2.5"/><line x1="{x - 14:.0f}" y1="{y - i * 7 + 12:.0f}" x2="{x + 14:.0f}" y2="{y - i * 7 + 12:.0f}" stroke="{INK}" stroke-width="2"/>'
    return o_
b = m.land() + sheets(-100, 36, 9) + sheets(12, 50, 9) + sheets(20, 2, 1) + sheets(90, 45, 2) + sheets(-60, -12, 1) + sheets(135, -25, 1)
b += m.lab(-100, 36, 'test papers', 54) + m.lab(12, 50, 'test papers', 54)
o[f'{HN}__expl.18'] = flat_page(m, b, 'Whose minds were tested?', 'tall stacks: North America and Europe · few elsewhere')

CERN = 'sci.motion.speed.L4'
m = Flat(5.45, 6.85, 45.95, 46.55, xs=math.cos(math.radians(46.25)))
cx_, cy_ = m.p(6.05, 46.24); r = 4.3 * m.k / 111
b = m.land(lambda n: '#cfe6b8' if n in ('France', 'Switzerland') else '#e8e0cc', stroke=INK)
b += f'<circle cx="{cx_:.0f}" cy="{cy_:.0f}" r="{r:.0f}" fill="none" stroke="#d6403a" stroke-width="7"/>' + dot(round(cx_ + r), round(cy_), 4, INK)
b += m.lab(5.75, 46.45, 'France', 0) + m.lab(6.5, 46.45, 'Switzerland', 0) + text(round(cx_), round(cy_ + r + 36), 'ring: 27 km round', 's') + text(round(cx_ + r + 14), round(cy_ + 6), 'proton', 's', 'start')
o[f'{CERN}__term.29'] = flat_page(m, b, 'The big ring under France and Switzerland')

STO = 'sci.how-we-know.stories-of-discovery.L4'
STX, STY, STA = 38, 15, 40
m = Flat(-70, 50, -58, 40)
def move(ring, d=(0, 0), a=0, pivot=(-35, -6)):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); out = []
    for lo, la, *_ in ring:
        dx, dy = lo - pivot[0], la - pivot[1]
        out.append((pivot[0] + dx * ca - dy * sa + d[0], pivot[1] + dx * sa + dy * ca + d[1]))
    return out
b = ''
for n, col, mv in (('Brazil', '#9ad48a', 1), ('Argentina', '#9ad48a', 1), ('Chile', '#9ad48a', 1), ('Peru', '#9ad48a', 1), ('Colombia', '#9ad48a', 1), ('Venezuela', '#9ad48a', 1), ('Bolivia', '#9ad48a', 1), ('Paraguay', '#9ad48a', 1), ('Uruguay', '#9ad48a', 1), ('Ecuador', '#9ad48a', 1), ('Guyana', '#9ad48a', 1), ('Suriname', '#9ad48a', 1)):
    for f in country(n):
        for r in rings(f):
            if max(q[1] for q in r) > 15: continue
            b += f'<path d="{m.path(move(r, (STX, STY), STA))}" fill="{col}" stroke="{col}" stroke-width="1.2"/>'
for f in FEATS:
    if f['properties']['CONTINENT'] == 'Africa':
        for r in rings(f): b += f'<path d="{m.path(r)}" fill="#f2c36b" stroke="#f2c36b" stroke-width="1.2"/>'
b += m.lab(-12, -25, 'South America', 0, 0) + m.lab(20, 5, 'Africa', 0)
o[f'{STO}__term.12'] = flat_page(m, b, 'Do the coasts fit?', 'South America slid next to Africa')

SD = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
m = Flat(-8.5, 2.2, 49.8, 59, x=20, y=70, w=420, h=490, xs=math.cos(math.radians(54)))
uk = [r for f in country('United Kingdom') for r in rings(f)]
b = m.land(lambda n: '#dcebc6' if n == 'United Kingdom' else '#e8e0cc', stroke=INK)
import random
rn = random.Random(5); oaks = []
while len(oaks) < 60:  # many oaks in the south
    lo, la = rn.uniform(-5.6, 1.6), rn.uniform(50.2, 52.9)
    if any(inpoly(lo, la, r) for r in uk) and all(math.hypot((lo - a) * .6, la - c) > .2 for a, c in oaks): oaks.append((lo, la))
LONE = ((-3.6, 56.6), (-3.1, 56.75), (-3.3, 56.35))  # one patch far to the north
b += ''.join(f'<circle cx="{m.p(*q)[0]:.0f}" cy="{m.p(*q)[1]:.0f}" r="6" fill="#2f7a2a"/>' for q in oaks + list(LONE)) + m.arc((-1.2, 53.1), (-2.75, 56.2), .22, 6)
jx, jy = m.p(.9, 55)
JAY = '<path d="M-50,6 L-104,20 L-100,38 L-44,24Z" fill="#26242c" stroke="#1f2440" stroke-width="3.5"/><ellipse cx="0" cy="8" rx="58" ry="32" fill="#cf9c86" stroke="#1f2440" stroke-width="4"/><path d="M28,-8 C0,-70 -50,-100 -104,-104 L-96,-82 L-112,-74 L-96,-58 L-104,-44 C-70,-10 -40,8 -6,12Z" fill="#26242c" stroke="#1f2440" stroke-width="4"/><path d="M22,-10 C0,-54 -30,-76 -62,-86 L-66,-60 C-40,-44 -24,-20 -10,2Z" fill="#3f8fe0" stroke="#1f2440" stroke-width="3"/><path d="M12,-22 L-6,-10 M0,-40 L-24,-28 M-18,-58 L-42,-44 M-38,-72 L-58,-62" stroke="#1f2440" stroke-width="3"/><circle cx="60" cy="-16" r="26" fill="#cf9c86" stroke="#1f2440" stroke-width="4"/><path d="M70,2 L90,10 L76,20 L56,10Z" fill="#26242c"/><path d="M84,-20 L112,-10 L84,-4Z" fill="#33323c" stroke="#1f2440" stroke-width="3"/><circle cx="68" cy="-22" r="5" fill="#1f2440"/><ellipse cx="120" cy="-6" rx="13" ry="10" fill="#b5772f" stroke="#1f2440" stroke-width="3"/><path d="M110,-14 Q108,-6 110,2 L118,3 L118,-15Z" fill="#7a5426" stroke="#1f2440" stroke-width="2.5"/>'
ln = lambda x1, y1, x2, y2: f'<path d="M{x1},{y1} L{x2:.0f},{y2:.0f}" stroke="{INK}" stroke-width="3"/>'
cap = lambda x, y, s, a='middle': f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins, Arial, sans-serif" font-weight="600" font-size="25" fill="{INK}">{s}</text>'
lx, ly = m.p(-3.0, 56.72); sx, sy = m.p(1.2, 52.3)
b += ln(455, 150, lx, ly) + cap(465, 148, 'a few lone oaks,', 'start') + cap(465, 182, 'far to the north', 'start') + f'<g transform="translate(590 335) scale(1.15)">{JAY}</g>' + cap(590, 410, 'a jay flies off') + cap(590, 443, 'with an acorn') + ln(455, 500, sx, sy) + cap(465, 506, 'many oaks', 'start') + cap(465, 540, 'in the south', 'start')
o[f'{SD}__expl.18'] = wrap(MK + m.sea() + b + text(400, 42, 'How oaks spread north in Britain', 't') + cap(230, 590, 'each dot stands for some oaks'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items():
        if v: open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len([v for v in o.values() if v]), 'drawn')

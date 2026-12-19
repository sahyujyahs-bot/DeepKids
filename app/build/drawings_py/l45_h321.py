"""Real-outline maps (Natural Earth, public domain) for L5 slots: python3 app/build/drawings_py/l45_h321.py <out dir>"""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, dot, INK
GEO = '/tmp/claude-0/s/794424003747/scratchpad/geo/ne_50m_admin_0_countries.geojson'
LAND, SEA, LINE, RED, BLU = '#e9dcae', '#dff0f7', '#a89968', '#d6403a', '#2f6fb0'
_C = json.load(open(GEO))['features']

def rings(names=None):
    for f in _C:
        if names and f['properties']['NAME'] not in names: continue
        g = f['geometry']
        for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
            yield p

def path(proj, polys, clip=None):
    d = []
    for p in polys:
        for r in p:
            if clip and not clip(r): continue
            d.append('M' + 'L'.join('%.1f,%.1f' % proj(x, y) for x, y in r) + 'Z')
    return f'<path d="{"".join(d)}" fill="{LAND}" fill-rule="evenodd" stroke="{LINE}" stroke-width="1" stroke-linejoin="round"/>'

def eq(x0, y0, w, lon0, lat1):
    k = w / 360.0
    return lambda lo, la: (x0 + (lo - lon0) * k, y0 + (lat1 - la) * k)

def polar(cx, cy, scale, south=False):
    def f(lo, la):
        c = (90 - la) if not south else (90 + la)
        a = math.radians(lo)
        return cx + scale * c * math.sin(a), cy + (scale * c * math.cos(a) if not south else -scale * c * math.cos(a)) * (1 if not south else 1)
    return f

def clock(x, y, h, m, r=34):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf5" stroke="{INK}" stroke-width="3"/>'
    for k in range(12):
        a = math.radians(k * 30)
        s += f'<line x1="{x + (r - 7) * math.sin(a):.1f}" y1="{y - (r - 7) * math.cos(a):.1f}" x2="{x + (r - 3) * math.sin(a):.1f}" y2="{y - (r - 3) * math.cos(a):.1f}" stroke="{INK}" stroke-width="2"/>'
    for ang, ln, w in ((((h % 12) + m / 60) * 30, r * .5, 4), (m * 6, r * .75, 3)):
        a = math.radians(ang)
        s += f'<line x1="{x}" y1="{y}" x2="{x + ln * math.sin(a):.1f}" y2="{y - ln * math.cos(a):.1f}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
    return s + dot(x, y, 3)

def lab(x, y, s, a='middle', c='s'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" style="font-size:17px">{s}</text>'

o = {}

# --- time zones: world in 15-degree bands, each with its own clock
def timezones():
    P = eq(0, 150, 800, -180, 80)
    b = ''
    for k in range(25):
        lo = -187.5 + 15 * k
        l0, l1 = max(lo, -180), min(lo + 15, 180)
        x0, y0 = P(l0, 80); x1, y1 = P(l1, -58)
        b += f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="{("#ffe39a", "#bfe3f2")[k % 2]}"/>'
    land = path(P, rings(), lambda r: min(y for x, y in r) > -58)
    b += land.replace(f'fill="{LAND}"', 'fill="#7fae6a" fill-opacity=".85"')
    out = text(400, 52, 'One clock in each band of the Earth', 't')
    for lon, h, m, lab_, nm in ((-75, 7, 0, '-5', 'New York'), (0, 12, 0, '0', 'London'), (60, 17, 0, '+5', 'Dubai'), (135, 21, 0, '+9', 'Tokyo')):
        x = P(lon, 0)[0]
        cxk = round(x) + (-30 if nm == 'Dubai' else 0)
        b += f'<line x1="{x:.1f}" y1="{P(lon, 40)[1]:.1f}" x2="{cxk}" y2="{512 - 36}" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>' + clock(cxk, 512, h, m) + lab(cxk, 568, nm)
    xi = P(82.5, 0)[0]
    b += f'<line x1="{xi:.1f}" y1="{P(82.5, 25)[1]:.1f}" x2="{xi + 32:.1f}" y2="476" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>' + clock(round(xi) + 32, 512, 17, 30) + lab(round(xi) + 32, 568, 'India') + dot(xi, P(82.5, 22)[1], 5, RED)
    return wrap(out + b + lab(400, 100, 'Each band is 15 degrees wide: one hour apart'))
o['sci.light.shadows.L5__term.23'] = timezones

# --- last case: world map, one red dot crossed out (smallpox, Merca, Somalia 1977)
def lastdot():
    P = eq(0, 110, 800, -180, 85)
    b = path(P, rings(), lambda r: min(y for x, y in r) > -58)
    x, y = P(45.3, 1.7)
    b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{RED}" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<line x1="{x - 24:.1f}" y1="{y - 24:.1f}" x2="{x + 24:.1f}" y2="{y + 24:.1f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><line x1="{x - 24:.1f}" y1="{y + 24:.1f}" x2="{x + 24:.1f}" y2="{y - 24:.1f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    b += f'<line x1="{x:.1f}" y1="{y + 30:.1f}" x2="{x - 60:.1f}" y2="{y + 120:.1f}" stroke="{INK}" stroke-width="2"/>'
    return wrap(text(400, 52, 'The last case of smallpox', 't') + b + lab(x - 150, y + 150, 'Somalia, 1977: the last natural case') + lab(400, 565, 'Declared gone from the world in 1980'))
o['sci.microorganisms.viruses.L5__term.20'] = lastdot

# --- north magnetic pole path
def arctic():
    K = 8.0
    P = polar(400, 335, K)
    r = 31 * K
    land = path(P, rings(), lambda ring: min(y for x, y in ring) > -10 and max(y for x, y in ring) > 55)
    b = f'<defs><clipPath id="c"><circle cx="400" cy="335" r="{r}"/></clipPath></defs><circle cx="400" cy="335" r="{r}" fill="{SEA}"/><g clip-path="url(#c)">{land}</g><circle cx="400" cy="335" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>'
    for la in (80, 70, 60):
        b += f'<circle cx="400" cy="335" r="{(90 - la) * K:.0f}" fill="none" stroke="#7aa3b5" stroke-width="1" stroke-dasharray="3 5"/>'
    pts = [(-97, 70.1, '1831', (-14, 28, 'end')), (-100, 73.9, '1950', (-14, 28, 'end')), (-104, 77.5, '1980', (-14, 28, 'end')), (-111, 81.3, '2001', (-14, 28, 'end')), (-146, 85.9, '2015', (-14, 28, 'end'))]
    xy = [P(lo, la) for lo, la, _, _ in pts]
    b += '<polyline fill="none" stroke="%s" stroke-width="4" points="%s"/>' % (RED, ' '.join('%.0f,%.0f' % p for p in xy))
    offs = [(0, 32, 'middle'), (0, -16, 'middle'), (0, 32, 'middle'), (0, -38, 'middle'), (0, -16, 'middle')]
    for (lo, la, t, _), (x, y), (dx, dy, an) in zip(pts, xy, offs):
        b += dot(round(x), round(y), 7, RED) + lab(round(x) + dx, round(y) + dy, t, an)
    x, y = P(0, 90)
    b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#fff" stroke="{INK}" stroke-width="3"/>' + lab(x + 12, y + 22, 'North Pole', 'start')
    b += lab(215, 230, 'Canada') + lab(650, 270, 'Siberia') + lab(375, 470, 'Greenland')
    return wrap(text(400, 36, 'The north magnetic pole drifts toward Siberia', 't') + b)
o['sci.magnets.compass-and-earth.L5__expl.15'] = arctic

# --- Antarctica with stations, no borders
def antarctica():
    P = polar(400, 325, 6.6, True)
    r = 38 * 6.6
    land = path(P, rings(['Antarctica']))
    b = f'<defs><clipPath id="c"><circle cx="400" cy="320" r="{r + 90}"/></clipPath></defs><circle cx="400" cy="325" r="{r + 10}" fill="{SEA}"/><g>{land.replace(LAND, '#ffffff').replace(f'stroke="{LINE}"', 'stroke="none"')}</g>'
    # P gives south polar view where lon increases clockwise; mirror handled below
    st = ((-74.0, 11.7, 'Maitri'), (-69.4, 76.2, 'Bharati'), (-77.85, 166.7, 'McMurdo'), (-90, 0, 'South Pole'), (-78.5, 106.8, 'Vostok'), (-67.6, 62.9, 'Mawson'), (-75.6, -26.6, 'Halley'), (-67.6, -68.1, 'Rothera'))
    for la, lo, n in st:
        x, y = P(lo, la)
        col = '#e8892b' if n in ('Maitri', 'Bharati') else BLU
        b += dot(x, y, 8, col) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="none" stroke="{INK}" stroke-width="2"/>'
        dx = 14 if x >= 400 else -14
        b += lab(x + dx, y + 5, n, 'start' if x >= 400 else 'end')
    return wrap(text(400, 40, 'Antarctica: no country, no border lines', 't') + b + lab(400, 580, 'Orange: India\'s two stations. Blue: other countries.'))
o['sci.planet-earth.earth-shared-home.L5__expl.8'] = antarctica

# --- Chicxulub
def yucatan():
    k = 105.0  # px per degree of latitude
    lon0, lat0 = -92.4, 22.9
    xs = lambda lo: 800 / 2 + (lo - (-89.5)) * k * math.cos(math.radians(21)) 
    P = lambda lo, la: (xs(lo) + 20, 270 + (21.3 - la) * k)
    land = path(P, rings(['Mexico', 'Belize', 'Guatemala', 'Cuba', 'Honduras']), None)
    b = f'<defs><clipPath id="c"><rect x="20" y="70" width="760" height="500"/></clipPath></defs><rect x="20" y="70" width="760" height="500" fill="{SEA}"/><g clip-path="url(#c)">{land}'
    cx, cy = P(-89.6, 21.3)
    rr = 90 / 111.0 * k
    b += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rr:.0f}" fill="#8a6bb5" fill-opacity=".18" stroke="#6a4a9a" stroke-width="4" stroke-dasharray="10 7"/></g>'
    b += dot(cx, cy, 7, RED) + lab(cx + 14, cy + 22, 'Chicxulub village', 'start')
    sx, sy = cx - rr * .5, cy - rr - 55
    b += f'<path d="M{sx - 40:.0f},{sy:.0f} L{sx + 40:.0f},{sy:.0f} L{sx + 28:.0f},{sy + 18:.0f} L{sx - 28:.0f},{sy + 18:.0f}Z" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="{sx - 12:.0f}" y="{sy - 20:.0f}" width="24" height="20" fill="#fff" stroke="{INK}" stroke-width="3"/><line x1="{sx + 22:.0f}" y1="{sy:.0f}" x2="{sx + 22:.0f}" y2="{sy - 36:.0f}" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="{sx:.0f}" y1="{sy + 20:.0f}" x2="{sx:.0f}" y2="{sy + 62:.0f}" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4"/>' + lab(sx - 50, sy + 5, 'Drilling ship', 'end')
    b += lab(cx, cy + rr + 24, 'Buried ring, about 180 km wide') + lab(520, 470, 'Mexico') + lab(660, 140, 'Gulf of Mexico', 'middle') + lab(660, 535, 'Caribbean Sea')
    ex = 60; ey = 520
    b += f'<line x1="{ex}" y1="{ey}" x2="{ex + k * math.cos(math.radians(21)) * 100 / 111:.0f}" y2="{ey}" stroke="{INK}" stroke-width="4"/>' + lab(ex, ey + 22, '100 km', 'start')
    return wrap(text(400, 52, 'Where the crater lies', 't') + b)
o['sci.sky.moons-asteroids-comets.L5__expl.16'] = yucatan

# --- weather readings around the world
def inside(pt, polys):
    x, y = pt
    for p in polys:
        r = p[0]; c = False
        for (x1, y1), (x2, y2) in zip(r, r[1:]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        if c: return True
    return False

def readings():
    P = eq(0, 130, 800, -180, 85)
    polys = list(rings())
    b = path(P, polys, lambda r: min(y for x, y in r) > -58)
    rnd = random.Random(7)
    boxes = ((-125, -70, 25, 50, 80), (-10, 40, 36, 60, 100), (60, 140, 10, 55, 80), (-80, -40, -40, 5, 25), (-15, 40, -30, 25, 20), (110, 155, -38, -15, 16), (68, 90, 8, 30, 40))
    for lo0, lo1, la0, la1, n in boxes:
        k = 0
        while k < n:
            pt = (rnd.uniform(lo0, lo1), rnd.uniform(la0, la1))
            if not inside(pt, polys): continue
            x, y = P(*pt); k += 1
            b += dot(round(x, 1), round(y, 1), 3.3, RED)
    routes = (((-5, 48), (-30, 45), (-70, 40)), ((140, 35), (179, 40)), ((-179, 40), (-150, 42), (-125, 37)), ((45, 12), (60, 12), (78, 6), (95, 5)), ((-35, -8), (-20, -25), (5, -35), (18, -35)), ((-35, -8), (-30, 10), (-20, 30), (-10, 36)))
    for rt in routes:
        pts = ' '.join('%.0f,%.0f' % P(*p) for p in rt)
        b += f'<polyline points="{pts}" fill="none" stroke="{BLU}" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/>'
    b += lab(135, 400, 'Few readings out at sea')
    return wrap(text(400, 52, 'Where we measure the weather', 't') + b + lab(400, 545, 'Red: stations on land. Blue dots: ships.'))
o['sci.weather.forecasting.L5__expl.5'] = readings

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, fn in o.items():
        open(os.path.join(out, name + '.svg'), 'w').write(fn())

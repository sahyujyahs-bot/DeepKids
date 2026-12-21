"""Code-drawn MAPS (batch h460) from Natural Earth (public domain); India's own point of view for outlines.
python3 app/build/drawings_py/map_h460.py <out dir>   writes <unit id>__<slot key>.svg"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from map_h443 import (Fmap, centred, india, region, fin, clock, smooth, path_ll, parrow, pathd, GEO, IND_RINGS, ST, SAND, W, GREEN, BROWN, TAN)
from l45_h320 import T, pin, arrowl, thickline, pts, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def title(s): return T(400, 40, s, 't')
def dotlab(f, lo, la, s, dx=14, dy=6, a='start', col=RED):
    x, y = f.P(lo, la); return pin(x, y, col, 8) + T(x + dx, y + dy, s, 's', a)

# ---- seasons: four places from south to north
f = Fmap(250, 70, 500, 67, 99, 5.5, 37.5)
pl = [('Kanyakumari', 77.55, 8.08, 14, 8, 'start'), ('Chennai', 80.27, 13.08, 14, 8, 'start'), ('Delhi', 77.21, 28.61, -14, 8, 'end'), ('Srinagar', 74.80, 34.08, -14, 8, 'end')]
body = india(f, {'_all': '#d7ebb8'}) + fin(f) + ''.join(dotlab(f, lo, la, n, dx, dy, a) for n, lo, la, dx, dy, a in pl)
put('sci.day-night-seasons.seasons.L5', 'setup.e3.0', body + title('Four places, south to north'))

# ---- Ganga-Yamuna doab
d = json.load(open(GEO + 'ne_10m_rivers.geojson'))['features']
def line(name, minlen):
    ls = [l for x in d if x['properties'].get('name') == name for l in (x['geometry']['coordinates'] if x['geometry']['type'] == 'MultiLineString' else [x['geometry']['coordinates']])]
    return max(ls, key=len)
GAN, YAM = line('Ganges', 0), line('Yamuna', 0)
gseg = [p for p in GAN if p[1] <= 29.95 and p[0] <= 82.0]
yseg = [p for p in YAM if p[1] <= 29.95]
f = centred(500, 76.2, 84.5, 24.3, 31.2, 70)
doab = gseg + yseg[::-1]
nb = region(f, '#e4efc9')
sty = lambda ll, c, w: thickline([f.P(*p) for p in ll], c, w)
body = nb + f'<polygon points="{pts([f.P(*p) for p in doab])}" fill="#7cc46a" fill-opacity=".75" stroke="none"/>' + sty(GAN, '#2f7fd0', 6) + sty(YAM, '#2f7fd0', 6) + f.end()
gx, gy = f.P(79.4, 27.4)
body += T(*f.P(77.2, 28.9), 'Yamuna', 's', 'end').replace('<text', '<text dx="-10"') + T(*f.P(80.7, 26.5), 'Ganga', 's', 'start') + T(gx - 10, gy, 'doab', 't')
put('sci.planet-earth.landforms.L4', 'term.13', body + title('Land between two rivers'))

# ---- IST meridian
f = Fmap(180, 70, 500, 67, 99, 5.5, 37.5)
x0, y0 = f.P(82.5, 37.2); x1, y1 = f.P(82.5, 6.5); px, py = f.P(81.85, 25.43)
body = india(f, {'_all': '#d7ebb8'}) + fin(f, thickline([(x0, y0), (x1, y1)], RED, 5, '10 8')) + pin(px, py, RED, 10) + T(px - 16, py - 14, 'Prayagraj', 's', 'end')
cx, cy = 650, 300
body += clock(cx, cy, 80, 12, 0) + T(cx, cy + 120, 'IST', 't') + T(x0 + 8, y0 + 30, '82.5°E', 's', 'start')
body += arrowl([(px + 20, py + 10), (cx - 120, cy - 20)], INK, 4)
put('sci.planet-earth.landforms.L5', 'term.11', body + title('One line sets the time for India'))

# ---- India resources
f = Fmap(250, 70, 500, 67, 99, 5.5, 37.5)
res = [('wheat', 78.0, 27.2, -12, -6, 'end'), ('coal', 86.0, 23.6, 12, 18, 'start'), ('cotton', 76.5, 18.0, -12, 4, 'end'), ('tea', 93.5, 26.4, -10, -14, 'middle'), ('salt', 69.8, 22.8, 0, 30, 'middle')]
body = india(f, {'_all': '#d7ebb8'}) + fin(f) + ''.join(pin(*f.P(lo, la), c, 9) for (n, lo, la, *_), c in zip(res, [YEL, '#555555', W, GREEN, '#9ad0e8']))
body += ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's', a) for n, lo, la, dx, dy, a in res)
put('sci.planet-earth.landforms.L5', 'expl.24', body + title('What each region gives'))

# ---- cloth
res = [('cotton', 76.0, 18.5, -14, 4, 'end', W), ('jute', 88.6, 24.2, 14, 14, 'start', GREEN), ('coconut', 76.4, 10.0, -14, 14, 'end', BROWN), ('sheep', 76.9, 15.3, -14, 4, 'end', '#f4f0e4'), ('goat', 77.6, 34.0, -14, 4, 'end', '#c9b79c')]
res[3] = ('sheep', 77.6, 15.3, 14, 4, 'start', '#f4f0e4')
body = india(f, {'_all': '#d7ebb8'}) + fin(f) + ''.join(pin(*f.P(lo, la), c, 9) for n, lo, la, dx, dy, a, c in res)
body += ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's', a) for n, lo, la, dx, dy, a, c in res)
put('sci.making-things.cloth.L5', 'expl.5', body + title('Where our cloth fibres come from'))

# ---- weather model grid over India
f = Fmap(250, 70, 500, 67, 99, 5.5, 37.5)
grid = ''
for lo in range(68, 98, 4):
    for la in range(8, 36, 4):
        x, y = f.P(lo, la); x2, y2 = f.P(lo + 4, la - 4)
        grid += f'<rect x="{x:.1f}" y="{y2:.1f}" width="{x2-x:.1f}" height="{y-y2:.1f}" fill="none" stroke="#2a3a8a" stroke-width="2" stroke-opacity=".9"/>'
        cx_, cy_ = (x + x2) / 2, (y + y2) / 2; a = math.radians(200 + 8 * ((lo * 3 + la * 5) % 7))
        ax, ay = cx_ + 9 * math.cos(a), cy_ + 9 * math.sin(a)
        grid += thickline([(cx_ - 9 * math.cos(a), cy_ - 9 * math.sin(a)), (ax, ay)], INK, 2.5) + f'<polygon points="{ax+5*math.cos(a):.1f},{ay+5*math.sin(a):.1f} {ax-3*math.cos(a)-4*math.sin(a):.1f},{ay-3*math.sin(a)+4*math.cos(a):.1f} {ax-3*math.cos(a)+4*math.sin(a):.1f},{ay-3*math.sin(a)-4*math.cos(a):.1f}" fill="{INK}"/>'
sw = f.P(89, 15)
cloud = ''.join(f'<ellipse cx="{sw[0]+dx}" cy="{sw[1]+dy}" rx="{rx}" ry="{ry}" fill="#ffffff" fill-opacity=".85" stroke="#8aa0b8" stroke-width="3"/>' for dx, dy, rx, ry in [(0, 0, 44, 24), (-24, 8, 30, 18), (26, 10, 32, 18), (6, -16, 26, 16)])
put('sci.how-we-know.models-and-diagrams.L3', 'expl.6', india(f, {'_all': '#d7ebb8'}) + fin(f, grid + cloud) + title('A forecast map made of boxes'))

# ---- monsoon and Kerala
f = centred(480, 71, 80, 7, 14.5, 90)
body = region(f, '#d7ebb8') + f'<g fill="#9fd37a" stroke="{INK}" stroke-width="2" fill-rule="evenodd">{pathd(f, ST["Kerala"])}</g>'
sx, sy = f.P(71.6, 8.0); ex, ey = f.P(75.6, 10.3)
body += arrowl([(sx, sy), ((sx + ex) / 2 + 10, (sy + ey) / 2 + 20), (ex, ey)], BLUE, 10)
kx, ky = f.P(76.3, 10.3)
def cloudsvg(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="{rx}" ry="{ry}" fill="#8e9bb0" stroke="{INK}" stroke-width="3"/>' for dx, dy, rx, ry in [(0, 0, 42, 22), (-26, 8, 28, 16), (26, 8, 30, 16), (4, -14, 24, 15)]) + ''.join(f'<line x1="{k}" y1="26" x2="{k-6}" y2="48" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for k in (-24, 0, 24)) + '</g>'
body += cloudsvg(kx + 40, ky - 56, 1)
cal = f'<rect x="590" y="110" width="150" height="120" rx="10" fill="#fff6e0" stroke="{INK}" stroke-width="4"/><rect x="590" y="110" width="150" height="38" rx="10" fill="{RED}" stroke="{INK}" stroke-width="4"/>' + T(665, 138, 'June', 's').replace('class="s"', 'class="s" fill="#fff"') + T(665, 200, '1', 't')
put('sci.weather.monsoon-and-oceans.L5', 'term.1', body + f.end() + cal + T(*f.P(76.4, 9.0), 'Kerala', 's') .replace('<text', '<text dx="38"') + T(kx + 30, ky - 100, 'first rain', 's') + T(665, 256, 'early June', 's') + title('The monsoon arrives'))

# ---- out of Africa to Java
fw = Fmap(40, 110, 310, -20, 125, -15, 45)
route = [(38, 7), (36, 15), (34, 27), (37, 33), (50, 33), (62, 27), (75, 22), (88, 21), (98, 14), (102, 5), (106, -4), (110, -7.3)]
body = region(fw, '#d7ebb8') + fw.end(arrowl(path_ll(fw, smooth(route)), RED, 6))
body += T(*fw.P(20, 2), 'Africa', 's') + T(*fw.P(100, 30), 'Asia', 's') + T(*fw.P(111, -11), 'Java', 's', 'middle')
put('sci.evolution.human-origins.L4', 'term.15', body + title('From Africa to Java'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

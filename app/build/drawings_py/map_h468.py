"""Code-drawn MAPS and globes (batch h468) from Natural Earth (public domain); India uses India's own point of view.
python3 app/build/drawings_py/map_h468.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import Globe, Flat, T, pin, arrowl, thickline, pts, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE
from insects_l3 import wrap

GREY, DARK, BROWN, GREEN = '#8a97b0', '#4a5878', '#a0693a', '#5fae4a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

def inring(lo, la, r):
    c = False; j = len(r) - 1
    for i in range(len(r)):
        xi, yi = r[i][:2]; xj, yj = r[j][:2]
        if (yi > la) != (yj > la) and lo < (xj - xi) * (la - yi) / (yj - yi) + xi: c = not c
        j = i
    return c
def on_land(lo, la):
    return any(inring(lo, la, r) for r in L.LAND_RINGS if min(p[0] for p in r) <= lo <= max(p[0] for p in r))
def wavy(f, la, lo0, lo1, amp=2.0, k=0.25, ph=0, step=2):
    return [(lo, la + amp * math.sin(lo * k + ph)) for lo in range(lo0, lo1 + 1, step)]
def ribbon(f, ll, col, w, op=.6):
    ps = [f.P(*p) for p in ll]
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{op}"/>')

# ===== astronomy: Maragha and Damascus to Krakow =====
U = 'sci.sky.history-of-astronomy.L4'
f = M.centred(430, 8, 62, 28, 56, 90)
pl = {'Maragha': (46.2, 37.4), 'Damascus': (36.3, 33.5), 'Krakow': (19.9, 50.06)}
ar = (M.parrow(f, [pl['Maragha'], (36, 44), pl['Krakow']], RED, 6, '10 8') + M.parrow(f, [pl['Damascus'], (26, 41), pl['Krakow']], ORG, 6, '10 8'))
mid = f.P(31, 44.2)
lab = ''.join(pin(*f.P(*p), INK, 8) for p in pl.values())
body = M.region(f, '#d7ebb8') + f.end(ar + lab) \
    + T(f.P(46.2, 37.4)[0] + 14, f.P(46.2, 37.4)[1] + 30, 'Maragha', 's', 'start') \
    + T(f.P(36.3, 33.5)[0] - 12, f.P(36.3, 33.5)[1] + 32, 'Damascus', 's', 'end') \
    + T(f.P(19.9, 50.06)[0], f.P(19.9, 50.06)[1] - 18, 'Krakow') \
    + f'<text x="{mid[0]-4:.0f}" y="{mid[1]+10:.0f}" text-anchor="middle" style="font:800 64px sans-serif;fill:{PURPLE};paint-order:stroke;stroke:#fff6e0;stroke-width:8px">?</text>' \
    + T(400, 44, 'Ideas on the road to Krakow', 't')
put(U, 'expl.11', body)

# ===== coconuts across two oceans =====
U = 'sci.seeds-and-life-cycles.seed-dispersal.L3'
f = Flat(20, 150, 760, 276, 30, 250, -40, 40, shift=True)
rings = [r for r in L.LAND_RINGS if max(p[0] for p in r) - min(p[0] for p in r) < 180]
sail = (lambda x, y: f'<g transform="translate({x:.0f} {y:.0f})"><path d="M-26,0 L26,0 L16,14 L-16,14Z" fill="{BROWN}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
        f'<line x1="0" y1="0" x2="0" y2="-44" stroke="{INK}" stroke-width="4"/><path d="M3,-42 L3,-6 L26,-6Z" fill="#fff" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>')
route = [(122, 2), (100, -4), (75, -8), (55, -15), (48, -19)]
bx, by = f.P(78, -7)
cx, cy = f.P(100, -27)
nut = f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="11" fill="#7a4a24" stroke="{INK}" stroke-width="3.5"/>'
body = f.base(rings) + f.end(M.ell(f, 68, 10, 28, 15, BLUE, .5) + M.ell(f, 155, 0, 58, 20, ORG, .5)
    + M.parrow(f, route, INK, 4, '3 9') + sail(bx, by - 8) + nut) \
    + T(*f.P(68, 26), 'Indian group') + T(*f.P(160, 22), 'Pacific group') + T(*f.P(150, -30), 'Pacific Ocean') \
    + T(*f.P(70, -32), 'Indian Ocean') + T(400, 70, 'Two coconut families', 't')
put(U, 'expl.7', body)

# ===== rain belt moves north (climate change) =====
U = 'sci.weather.climate-change.L4'
f = M.centred(440, 40, 110, -22, 38, 85)
eq = f.lines([(40, 0), (110, 0)], INK, 2.5, '8 8')
jan = ribbon(f, wavy(f, -6, 42, 108, 2.5, .2), DARK, 34)
jul = ribbon(f, wavy(f, 22, 42, 108, 2.0, .22, 1), GREY, 34)
arr = arrowl([f.P(58, -2), f.P(54, 8), f.P(58, 19)], RED, 8)
body = M.india(f, {'_all': '#d7ebb8'}) + f.end(eq + jan + jul + arr) \
    + T(*f.P(52, -12), 'January') + T(*f.P(52, 28.5), 'July') + T(*f.P(104, 1.6), 'Equator', 's', 'end') \
    + T(400, 44, 'The rain belt moves north', 't')
put(U, 'expl.7', body)

# ===== globe: water rises mostly from the sea =====
U = 'sci.weather.clouds-and-rain.L3'
g = Globe(400, 330, 235, 18, 80)
ay = ''
k = 0
for la in range(-10, 36, 5):
    for lo in range(55, 111, 5):
        p = g.at(lo, la)
        if not p: continue
        if on_land(lo, la):
            k += 1
            if k % 3: continue
            ay += arrowl([(p[0], p[1] + 10), (p[0], p[1] - 14)], GREEN, 3)
        else:
            ay += arrowl([(p[0], p[1] + 14), (p[0], p[1] - 22)], BLUE, 5)
body = g.full(ay) + T(400, 46, 'Water rises from sea and land', 't') + T(630, 560, 'sea: many', 's', 'start') + T(60, 560, 'land: few', 's', 'start')
put(U, 'expl.3', body)

# ===== tropics belt =====
U = 'sci.weather.monsoon-and-oceans.L5'
f = Flat(20, 120, 760, 380, -180, 180, -60, 80)
band = f'<rect x="{f.x}" y="{f.P(0,23.44)[1]:.1f}" width="{f.w}" height="{f.P(0,-23.44)[1]-f.P(0,23.44)[1]:.1f}" fill="{ORG}" fill-opacity=".5"/>'
edges = f.lines([(-180, 23.44), (180, 23.44)], RED, 3, '10 6') + f.lines([(-180, -23.44), (180, -23.44)], RED, 3, '10 6')
ind, pac = f.P(77.5, 8.1), f.P(-160, 0)
body = f.base() + f.end(band + edges + pin(*ind, INK, 10) + pin(*pac, INK, 10)) \
    + T(*f.P(-60, 11), 'tropics') + T(ind[0] + 30, ind[1] + 62, 'south India') + T(pac[0] - 10, pac[1] + 40, 'centre of the Pacific', 's', 'start') \
    + T(400, 62, 'The warm belt round the Earth', 't')
put(U, 'term.34', body)

# ===== two seasons, two rain belts =====
U = 'sci.weather.wind-and-air.L5'
panels = []
for x0, la, w, name in ((40, -5, 22, 'Winter'), (420, 21, 40, 'Summer')):
    f = M.Fmap(x0, 130, 330, 62, 122, -14, 42); f.w = min(f.w, 340)
    f = M.Fmap(x0, 130, 330, 62, 122, -14, 42)
    band = ribbon(f, wavy(f, la, 62, 122, 2.2, .3, la), DARK, w, .65)
    panels.append(M.region(f, '#d7ebb8') + f.end(band + pin(*f.P(79, 22), RED, 9))
                  + T(f.x + f.w / 2, 112, name, 't') + T(*f.P(79, 22 + (-8 if la < 10 else 12)), 'India', 's')
                  + T(*f.P(108, la - 7), 'rain belt', 's'))
put(U, 'term.22', ''.join(panels))

# ===== globe: air spirals into a low =====
U = 'sci.patterns-symmetry.fractals-and-spirals.L4'
g = Globe(400, 335, 225, 38, 80)
def sp(a0):
    ll = []
    for i in range(41):
        t = i / 40; r = 20 * (1 - t) + 4; a = a0 + t * 2.4 * math.pi
        ll.append((80 + r * math.cos(a) / math.cos(math.radians(40 + r * math.sin(a) * .5)), 40 + r * math.sin(a)))
    return [g.P(*p)[:2] for p in ll]
sa = ''.join(arrowl(sp(a), RED, 7) for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2))
lx, ly = g.P(80, 40)[:2]
body = g.full(g.lat(0, col='#fff', w=3) + sa) \
    + f'<text x="{lx:.0f}" y="{ly+20:.0f}" text-anchor="middle" style="font:800 56px sans-serif;fill:{PURPLE};paint-order:stroke;stroke:#fff6e0;stroke-width:8px">L</text>' \
    + T(400, 46, 'Air curves to the right as it rushes in', 't') + T(400, 590, 'low pressure, Coriolis effect')
put(U, 'term.15', body)

# ===== tilted globe on a stand =====
U = 'sci.day-night-seasons.seasons.L3'
cx, cy, R, tilt = 400, 300, 190, math.radians(23.5)
ux, uy = math.sin(tilt), -math.cos(tilt)
R2 = R + 22
t1, t0 = (cx + ux * R2, cy + uy * R2), (cx - ux * R2, cy - uy * R2)
stand = (f'<path d="M{t1[0]:.1f},{t1[1]:.1f} A{R2},{R2} 0 0 0 {t0[0]:.1f},{t0[1]:.1f}" fill="none" stroke="{BROWN}" stroke-width="12" stroke-linecap="round"/>'
         f'<line x1="{t0[0]:.1f}" y1="{t0[1]:.1f}" x2="{t0[0]:.1f}" y2="540" stroke="{BROWN}" stroke-width="12" stroke-linecap="round"/>'
         f'<rect x="{t0[0]-110:.0f}" y="534" width="220" height="30" rx="10" fill="{BROWN}" stroke="{INK}" stroke-width="4"/>')
g = Globe(cx, cy, R, 12, 78, 23.5)
axis = thickline([(cx - ux * (R + 40), cy - uy * (R + 40)), (cx + ux * (R + 40), cy + uy * (R + 40))], INK, 4, '2 10')
body = stand + g.full(g.lat(0, col=RED, w=5)) + axis + T(400, 40, 'The Earth leans on its axis', 't')
put(U, 'term.16', body)

# ===== four small maps of how a disease spreads =====
U = 'sci.health.how-diseases-spread.L5'
kr = M.ST['Kerala']
random.seed(7)
def inkerala(lo, la): return any(inring(lo, la, r) for r in kr if len(r) > 50)
pts_in = []
while len(pts_in) < 40:
    lo, la = random.uniform(74.8, 77.5), random.uniform(8.2, 12.8)
    if inkerala(lo, la): pts_in.append((lo, la))
def panel(i):
    return M.Fmap(20 + i * 195, 160, 270, 74.5, 77.8, 8, 12.9)
body = ''
titles = ['One town', 'A district', 'A region', 'The world']
for i in range(3):
    f = panel(i)
    fill = '#f6b8a8' if i == 2 else LAND
    inner = ''
    if i == 0: inner = pin(*f.P(76.3, 9.9), RED, 11)
    if i == 1: inner = ''.join(pin(*f.P(lo, la), RED, 5) for lo, la in pts_in if 9.2 < la < 11.6)
    s = M.region(f, fill) + f.end(inner)
    body += s
    body += T(f.x + f.w / 2, 140, titles[i], 's')
g = Globe(700, 295, 85, 20, 60)
dots = ''
random.seed(3)
n = 0
while n < 70:
    lo, la = random.uniform(-170, 170), random.uniform(-50, 70)
    if on_land(lo, la):
        p = g.at(lo, la)
        if p: dots += pin(*p, RED, 4); n += 1
body += g.full(dots) + T(g.cx, 140, titles[3], 's') + T(400, 50, 'One dot, many dots, a whole region, the world', 't')
put(U, 'expl.0', body)

# ===== a simple neighbourhood map =====
U = 'sci.community.neighbourhood-and-help.L2'
road = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="30" stroke-linecap="round"/>'
roads = road(60, 330, 740, 330) + road(250, 100, 250, 540) + road(560, 150, 560, 540)
star = f'<polygon points="' + pts([(150 + 34 * math.sin(k * math.pi / 5) * (1 if k % 2 == 0 else .45), 215 - 34 * math.cos(k * math.pi / 5) * (1 if k % 2 == 0 else .45)) for k in range(10)]) + f'" fill="{YEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
home = f'<rect x="118" y="228" width="64" height="48" fill="#f2c9a0" stroke="{INK}" stroke-width="4"/>'
tree = f'<circle cx="360" cy="440" r="42" fill="{GREEN}" stroke="{INK}" stroke-width="4"/><circle cx="345" cy="428" r="12" fill="#8fcf74"/><circle cx="360" cy="440" r="5" fill="{BROWN}"/>'
shop = f'<rect x="440" y="170" width="90" height="60" fill="#f6c744" stroke="{INK}" stroke-width="4"/><rect x="440" y="170" width="90" height="16" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
school = f'<rect x="620" y="400" width="120" height="70" fill="#7fb7e6" stroke="{INK}" stroke-width="4"/><polygon points="610,400 680,360 750,400" fill="{ORG}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
arrows = arrowl([(190, 250), (300, 380), (320, 410)], RED, 5) + arrowl([(190, 235), (320, 210), (430, 200)], RED, 5) + arrowl([(190, 270), (400, 345), (600, 380)], RED, 5)
body = f'<rect x="40" y="80" width="720" height="480" rx="14" fill="#d7ebb8" stroke="{INK}" stroke-width="4"/>' + roads + home + star + tree + shop + school + arrows \
    + T(150, 310, 'Home') + T(360, 510, 'Neem tree') + T(485, 258, 'Ration shop') + T(680, 520, 'School') + T(400, 50, 'Our neighbourhood from above', 't')
put(U, 'expl.1', body)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

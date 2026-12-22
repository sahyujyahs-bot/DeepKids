"""Code-drawn maps, globes and plans (batch h473): India maps from Natural Earth (India's own point of view), clean
diagrams for globes and sky, schematic plans for towns.
python3 app/build/drawings_py/map_h473.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h443 as M
import l45_h320 as L
from map_h443 import (CN, IND_RINGS, ST, india, region, fin, Fmap, centred, clock, rings_of, pathd, T, pin, arrowl, thickline, pts,
                      wrap, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT, GREEN, BROWN, TAN, SAND, W, parrow, path_ll, smooth, ell, Globe, Flat, sat)
from map_h442 import cloud
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def title(s, y=40): return T(400, y, s, 't')
def O(tag, a, extra=''): return f'<{tag} class="o" {a} {extra}/>'
def poly(ps, fill, extra=''): return f'<polygon class="o" points="{pts(ps)}" fill="{fill}" {extra}/>'
def rect(x, y, w, h, fill, r=0, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'
def circ(x, y, r, fill, extra=''): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'
def ellp(x, y, rx, ry, fill, rot=0, extra=''): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" transform="rotate({rot} {x} {y})" {extra}/>'
def line(x1, y1, x2, y2, col=INK, w=4, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def sunsym(x, y, r=22):
    rays = ''.join(line(x + math.cos(a) * (r + 6), y + math.sin(a) * (r + 6), x + math.cos(a) * (r + 17), y + math.sin(a) * (r + 17), '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')
def mapf(h=470, y=62): return centred(h, 67, 99, 5.5, 37.5, y)
def over(f, pairs, cls='s', dx=0):
    return ''.join(T(f.P(lo, la)[0] + ddx, f.P(lo, la)[1] + ddy, n, cls, a) for n, lo, la, ddx, ddy, a in pairs)
def state_rings(names): return [r for n in names for r in ST.get(n, [])]
def shade_states(f, names, col, op=.55):
    return f'<g fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="1.5" fill-rule="evenodd">{pathd(f, state_rings(names))}</g>'
def nbbox(rs):
    xs = [p[0] for r in rs for p in r]; ys = [p[1] for r in rs for p in r]; return min(xs), max(xs), min(ys), max(ys)
def tree(x, y, kind):
    crown = ''.join(circ(x + dx, y + dy, r, c) for dx, dy, r, c in ([(-38, -70, 36, '#6fb552'), (36, -72, 38, '#6fb552'), (0, -105, 42, '#7cc25e'), (0, -60, 40, '#6fb552')] if kind == 'neem'
                    else [(-40, -78, 34, '#4f9a45'), (38, -78, 34, '#4f9a45'), (0, -112, 40, '#5fae4a'), (0, -66, 42, '#4f9a45')]))
    trunk = poly([(x - 14, y), (x + 14, y), (x + 9, y - 70), (x - 9, y - 70)], '#a0693a')
    if kind == 'peepal': trunk += line(x - 4, y - 40, x - 34, y - 62, INK, 4) + line(x + 4, y - 44, x + 32, y - 62, INK, 4)
    return trunk + crown
def leafsvg(x, y, kind):
    if kind == 'neem':
        s = line(x - 40, y, x + 40, y, '#3d6b3a', 4)
        for i in range(-3, 4):
            if i == 0: continue
            s += ellp(x + i * 11, y - 9, 4, 11, '#7cc25e', 25 if i > 0 else -25) + ellp(x + i * 11, y + 9, 4, 11, '#7cc25e', -25 if i > 0 else 25)
        return s
    return f'<path class="o" d="M{x},{y-30} C{x+34},{y-34} {x+36},{y+12} {x+4},{y+20} L{x+4},{y+46} L{x-2},{y+46} L{x-2},{y+20} C{x-36},{y+12} {x-34},{y-34} {x},{y-30}Z" fill="#5fae4a"/>'
def hdot(x, y, s=1): return ''

# ===== 1. monarch (migration expl.4)
def butterfly(cx, cy, s=1):
    wing = lambda dx, dy, rx, ry, rot: ellp(cx + dx * s, cy + dy * s, rx * s, ry * s, ORG, rot)
    ws = wing(-62, -52, 78, 52, -28) + wing(62, -52, 78, 52, 28) + wing(-46, 34, 52, 38, 28) + wing(46, 34, 52, 38, -28)
    veins = ''.join(line(cx + sx * 12 * s, cy - 6 * s, cx + sx * ex * s, cy + ey * s, INK, 3) for sx in (-1, 1) for ex, ey in ((100, -92), (120, -40), (70, 52), (60, 20)))
    dots = ''.join(circ(cx + sx * ex * s, cy + ey * s, 4 * s, W, 'stroke-width="0"') for sx in (-1, 1) for ex, ey in ((118, -78), (130, -50), (88, -100), (78, 66), (62, 70)))
    body = ellp(cx, cy - 10 * s, 11 * s, 52 * s, '#2b2b3a') + circ(cx, cy - 66 * s, 11 * s, '#2b2b3a')
    ant = ''.join(thickline([(cx + sx * 4 * s, cy - 74 * s), (cx + sx * 40 * s, cy - 140 * s)], INK, 4) for sx in (-1, 1))
    clk = ''.join(clock(cx + sx * 40 * s, cy - 146 * s, 18, h, m) for sx, h, m in ((-1, 10, 10), (1, 10, 10)))
    return ws + veins + dots + body + ant + clk
f = Fmap(500, 300, 200, -125, -62, 12, 52)
body = butterfly(215, 400, 1.0) + sunsym(130, 120, 32)
body += thickline([(165, 150), (205, 215)], '#f2a516', 4, '2 10')
body += region(f, '#cfe5b0') + f.end(parrow(f, [(-76, 44), (-88, 32), (-100.5, 20)], RED, 9) + pin(*f.P(-100.3, 19.6), RED, 8)) + T(f.x + f.w / 2, f.y - 14, 'North America', 's')
body += T(f.P(-100, 19.6)[0] + 10, f.P(-100, 19.6)[1] + 38, 'Mexico', 's') + title('A Sun clock on each antenna')
put('sci.animal-behaviour.migration.L5', 'expl.4', body)

# ===== 2. climate map: sun and cloud (festivals term.33)
f = mapf(480, 60)
sc = sunsym(*f.P(72.0, 26.2), 24) + sunsym(*f.P(77.5, 17.5), 20)
rain = cloud(*f.P(76.6, 10.6), 1.1) + cloud(*f.P(91.6, 25.6), 1.0) + cloud(*f.P(73.6, 16.0), .8)
put('sci.community.festivals.L4', 'term.33', india(f, {'_all': '#d7ebb8'}) + fin(f, sc + rain) + title('Sunny places, rainy places'))

# ===== 3. Amur falcons (rhythms-of-nature expl.12)
rnd = random.Random(7)
def falcon(x, y, s, a):
    return f'<path d="M{x-9*s:.1f},{y-4*s*a:.1f} Q{x-4*s:.1f},{y-7*s*a:.1f} {x:.1f},{y:.1f} Q{x+4*s:.1f},{y-7*s*a:.1f} {x+9*s:.1f},{y-4*s*a:.1f}" fill="none" stroke="#1d1b33" stroke-width="{1.8+s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
sky = ('<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2f6b"/><stop offset=".55" stop-color="#9a5a8c"/><stop offset="1" stop-color="#f6a65a"/></linearGradient></defs>'
       '<rect x="0" y="0" width="800" height="440" fill="url(#dusk)"/>' + circ(120, 400, 34, '#ffd84a', 'stroke-width="0"'))
sky += ''.join(circ(rnd.randint(20, 780), rnd.randint(10, 150), 1.8, '#fff6e0', 'stroke-width="0"') for _ in range(18))
hill = '<path class="o" d="M0,430 L0,360 C90,330 170,350 230,380 C300,410 400,420 800,416 L800,430Z" fill="#3b4a3a"/><path class="o" d="M0,600 L0,430 L800,416 L800,600Z" fill="#6aaed0"/>'
hill += ''.join(line(rnd.randint(260, 760), y, 0, 0, '#fff', 0).replace('x2="0" y2="0"', '') for y in ()) + ''.join(f'<path d="M{x},{y} h46" stroke="#e8f4fa" stroke-width="3" stroke-linecap="round" fill="none"/>' for x, y in [(300, 470), (520, 500), (180, 520), (620, 460), (420, 545), (700, 540)])
birds = ''
for i in range(160):
    a = rnd.random() * 6.283; r = (rnd.random() ** .6) * 1
    x = 420 + math.cos(a) * 330 * r; y = 230 + math.sin(a) * 140 * r
    s = .7 + rnd.random() * .8
    if y < 190 and x > 560: continue
    birds += falcon(x, y, s, 1 if rnd.random() > .3 else -.5)
fi = Fmap(552, 22, 176, 20, 135, -36, 58)
route = [(122, 47), (108, 34), (94.5, 26), (82, 18), (68, 9), (50, 4), (38, -3), (28, -24)]
inset = (f'<rect x="{fi.x-8}" y="{fi.y-8}" width="{fi.w+16}" height="{fi.h+16}" rx="8" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>' + region(fi, '#cfe5b0') +
         fi.end(parrow(fi, route, RED, 5) + pin(*fi.P(94.5, 26), YEL, 6)))
inset += T(fi.P(94.5, 26)[0] - 8, fi.P(94.5, 26)[1] - 12, 'Nagaland', 's', 'end').replace('class="s"', 'class="s" style="font-size:15px"')
put('sci.day-night-seasons.rhythms-of-nature.L5', 'expl.12', sky + hill + birds + inset)

# ===== 4. biodiversity regions (ecology expl.6)
def leopard(x, y, s=1):
    sp = ''.join(circ(x + dx * s, y + dy * s, 4 * s, '#555', 'stroke-width="0"') for dx, dy in ((-18, -6), (-4, -10), (10, -4), (22, -8), (-8, 4), (6, 6)))
    return (thickline([(x + 34 * s, y), (x + 70 * s, y - 10 * s), (x + 78 * s, y + 18 * s), (x + 56 * s, y + 24 * s)], '#d9dde3', 12 * s) + rect(x - 36 * s, y - 20 * s, 76 * s, 34 * s, '#d9dde3', 14 * s) + sp
            + ''.join(rect(x + dx * s, y + 10 * s, 11 * s, 22 * s, '#d9dde3', 4 * s) for dx in (-32, -14, 16, 30)) + circ(x - 46 * s, y - 14 * s, 17 * s, '#d9dde3') + poly([(x - 56 * s, y - 28 * s), (x - 52 * s, y - 40 * s), (x - 44 * s, y - 30 * s)], '#d9dde3') + circ(x - 52 * s, y - 16 * s, 2.5 * s, INK, 'stroke-width="0"'))
def rhino(x, y, s=1):
    return (rect(x - 44 * s, y - 24 * s, 90 * s, 46 * s, '#9aa0a8', 18 * s) + ''.join(rect(x + dx * s, y + 8 * s, 16 * s, 28 * s, '#9aa0a8', 4 * s) for dx in (-38, -16, 14, 30))
            + ellp(x - 52 * s, y - 6 * s, 28 * s, 20 * s, '#9aa0a8', -8) + poly([(x - 70 * s, y - 14 * s), (x - 64 * s, y - 44 * s), (x - 52 * s, y - 20 * s)], '#6e7480') + circ(x - 56 * s, y - 12 * s, 2.5 * s, INK, 'stroke-width="0"') + poly([(x - 30 * s, y - 24 * s), (x - 24 * s, y - 38 * s), (x - 18 * s, y - 24 * s)], '#9aa0a8'))
def macaque(x, y, s=1):
    return (circ(x, y, 46 * s, '#b9b9c4') + circ(x, y + 4 * s, 29 * s, '#3b3030') + circ(x - 10 * s, y - 2 * s, 3.5 * s, W, 'stroke-width="0"') + circ(x + 10 * s, y - 2 * s, 3.5 * s, W, 'stroke-width="0"')
            + ellp(x, y + 14 * s, 13 * s, 8 * s, '#6b5a50') + circ(x - 4 * s, y + 14 * s, 1.8 * s, INK, 'stroke-width="0"') + circ(x + 4 * s, y + 14 * s, 1.8 * s, INK, 'stroke-width="0"'))
def pigeon(x, y, s=1):
    return (poly([(x + 30 * s, y), (x + 70 * s, y - 8 * s), (x + 70 * s, y + 14 * s)], W) + ellp(x, y, 40 * s, 24 * s, '#3f8f8a') + circ(x - 36 * s, y - 20 * s, 15 * s, '#6f9fb8') + poly([(x - 50 * s, y - 22 * s), (x - 66 * s, y - 18 * s), (x - 50 * s, y - 14 * s)], YEL)
            + ellp(x + 2 * s, y - 2 * s, 24 * s, 12 * s, '#2b6f6a', -12) + circ(x - 38 * s, y - 22 * s, 2.5 * s, INK, 'stroke-width="0"') + line(x - 6 * s, y + 22 * s, x - 6 * s, y + 38 * s, INK, 4) + line(x + 8 * s, y + 22 * s, x + 8 * s, y + 38 * s, INK, 4))
f = centred(470, 67, 99, 5.5, 37.5, 76)
RG = '#e8593b'
wg = [(73.5, 20.5), (73.4, 18.0), (73.8, 16.0), (74.4, 14.5), (75.3, 12.5), (76.1, 11.2), (76.9, 10.0), (77.2, 9.0), (77.4, 8.2)]  # Western Ghats crest, lon/lat
ne = ['Arunachal Pradesh', 'Assam', 'Nagaland', 'Manipur', 'Mizoram', 'Tripura', 'Meghalaya']
him = ['Jammu and Kashmir', 'Ladakh', 'Himachal Pradesh', 'Uttarakhand', 'Sikkim']
reg = shade_states(f, him, '#4aa3df', .6) + shade_states(f, ne, '#8a4fb3', .5)
reg += f'<polyline points="{pts([f.P(*p) for p in wg])}" fill="none" stroke="#e8593b" stroke-opacity=".6" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
reg += ell(f, 93.6, 8.0, 1.0, 1.7, '#f28c28', .55)
conn = lambda a, b, c: thickline([a, b], c, 3, '3 7')
body = india(f) + fin(f, reg)
lx = f.P(76, 33)
body += conn(f.P(76, 33), (150, 150), '#4aa3df') + conn(f.P(90.5, 26), (690, 200), '#8a4fb3') + conn(f.P(75.5, 12.5), (150, 380), '#e8593b') + conn(f.P(93.8, 8.3), (690, 470), '#f28c28')
body += leopard(110, 140, .9) + T(110, 98, 'Himalaya') + macaque(100, 390, .9) + T(100, 335, 'Western Ghats') + rhino(700, 190, .9) + T(700, 140, 'North-east') + pigeon(680, 470, .9) + T(690, 535, 'Nicobar Islands')
put('sci.ecology.biodiversity.L4', 'expl.6', body)

# ===== 5. neem and peepal (how-ecosystems-change term.28)
f = centred(380, 67, 99, 5.5, 37.5, 120)
body = india(f, {'_all': '#bfe3a0'}) + fin(f) + tree(110, 470, 'neem') + tree(690, 470, 'peepal') + leafsvg(110, 520, 'neem') + leafsvg(690, 530, 'peepal')
body += T(110, 580, 'Neem') + T(690, 585, 'Peepal') + title('Two trees native to India')
put('sci.ecology.how-ecosystems-change.L4', 'term.28', body)

# ===== 6. power stations to cities (energy L5 term.18)
f = mapf(480, 70)
stations = [('Singrauli', 82.67, 24.2, 'coal'), ('Korba', 82.7, 22.35, 'coal'), ('Talcher', 85.2, 20.95, 'coal'), ('Tarapur', 72.65, 19.83, 'atom'), ('Kudankulam', 77.7, 8.17, 'atom'), ('Bhadla', 72.4, 27.5, 'sun')]
cities = {'Delhi': (77.2, 28.6), 'Mumbai': (72.88, 19.07), 'Kolkata': (88.36, 22.57), 'Chennai': (80.27, 13.08), 'Bengaluru': (77.6, 12.97)}
links = [('Singrauli', 'Delhi'), ('Korba', 'Mumbai'), ('Talcher', 'Kolkata'), ('Tarapur', 'Mumbai'), ('Kudankulam', 'Chennai'), ('Bhadla', 'Delhi'), ('Korba', 'Bengaluru')]
sd = {n: (lo, la) for n, lo, la, _ in stations}
ln = ''.join(f.lines([sd[a], cities[b]], '#f2a516', 5) for a, b in links)
def stn(x, y, kind):
    col = {'coal': '#555b66', 'atom': '#8a4fb3', 'sun': '#2a4a9a'}[kind]
    return rect(x - 11, y - 11, 22, 22, col, 3)
cts = ''.join(circ(*f.P(*c), 9, W) for c in cities.values()) + ''.join(stn(*f.P(lo, la), k) for _, lo, la, k in stations)
tx = [('Delhi', 0, -16, 'middle'), ('Mumbai', -16, -8, 'end'), ('Kolkata', 6, -18, 'middle'), ('Chennai', 18, 14, 'start'), ('Bengaluru', -16, 18, 'end')]
body = india(f, {'_all': '#d7ebb8'}) + fin(f, ln + cts) + ''.join(T(f.P(*cities[n])[0] + dx, f.P(*cities[n])[1] + dy, n, 's', a) for n, dx, dy, a in tx)
body += rect(60, 500, 22, 22, '#555b66', 3) + T(92, 518, 'coal', 's', 'start') + rect(60, 534, 22, 22, '#8a4fb3', 3) + T(92, 552, 'atom', 's', 'start') + rect(60, 568, 22, 22, '#2a4a9a', 3) + T(92, 586, 'sun', 's', 'start')
body += circ(71, 472, 9, W) + T(92, 480, 'city', 's', 'start')
put('sci.energy.sources-and-saving.L5', 'term.18', body + title('Power travels along wires to cities'))

# ===== 7. three panels (evolution population-change expl.16)
PB = [f['geometry']['coordinates'] for f in json.load(open(M.GEO + 'PB2002_boundaries.json'))['features']]
def panel(y, h=176): return f'<rect x="20" y="{y}" width="760" height="{h}" rx="12" fill="#fffaf0" stroke="{INK}" stroke-width="4"/>'
def letter(x, y, ch, col): return rect(x - 34, y - 34, 68, 68, col, 10) + T(x, y + 10, ch, 't')
p1 = panel(16) + letter(300, 104, 'A', '#f6c744') + letter(500, 104, 'T', '#7fb7e6')
p1 += f'<circle class="o" cx="400" cy="46" r="9" fill="{RED}"/>' + f'<path d="M318,60 Q400,10 482,60" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' + T(150, 110, 'DNA letters', 's') + T(670, 110, 'a tiny hop', 's')
g = Globe(400, 292, 72, 22, 120)
bd = ''.join(g.curve([tuple(p) for p in seg], '#8a4fb3', 2) for seg in PB)
ga = lambda a, b, c: arrowl([g.P(*a)[:2], g.P(*b)[:2]], c, 7)
p2 = panel(204) + g.full(bd + ga((77, 14), (82, 30), RED) + ga((165, 0), (152, 16), RED) + ga((132, -24), (134, -9), RED)) + T(190, 300, 'Moving plates', 's') + T(610, 300, 'Arrows show where', 's') + T(610, 330, 'they go', 's')
def scene(x0, sea_y, name):
    prof = [(0, 570), (0, 548), (40, 500), (80, 470), (120, 500), (160, 522), (200, 500), (240, 470), (280, 500), (320, 548), (320, 570)]
    ground = f'<polygon class="o" points="{pts([(x0 + a, b) for a, b in prof])}" fill="#9ad07a"/>'
    water = f'<rect x="{x0}" y="{sea_y}" width="320" height="{570-sea_y}" fill="#4aa3df" fill-opacity=".55"/>' + line(x0, sea_y, x0 + 320, sea_y, '#2a6fa8', 4)
    return ground + water + T(x0 + 160, 446, name, 's')
p3 = panel(392, 192) + scene(60, 506, 'High sea: two islands') + scene(420, 540, 'Low sea: land bridge')
put('sci.evolution.population-change.L5', 'expl.16', p1 + p2 + p3)

# ===== 8. Earth's fields (forces.fields expl.16)
f = Fmap(30, 54, 500, 67, 99, 3.5, 37.5)
meq = [(66, 3.0), (70, 5.0), (74, 7.0), (77, 7.8), (80, 8.4), (84, 8.0), (88, 6.5), (92, 6.2), (97, 7.5)]  # dip equator, drawn near India's tip
mpts = smooth(meq)
band = thickline([f.P(*p) for p in mpts], '#ffe27a', 22, extra='stroke-opacity=".55"')
wave = thickline([f.P(*p) for p in mpts], RED, 5)
g = Globe(660, 450, 100, 14, 60)
cl = ''.join(cloud(*g.P(lo, la)[:2], .45, '#aab4c2', False) for lo, la in [(20, 0), (30, 6), (-60, -3), (-70, 4), (110, 2), (100, -4), (12, -8), (125, 6)] if g.at(lo, la))
globe = g.full(g.lat(0, col=W, w=2) + cl) 
body = india(f) + fin(f, band + wave) + T(*f.P(81, 11.6), 'magnetic equator', 's').replace('class="s"', 'class="s" style="font-size:18px"') + T(*f.P(81, 5), 'electric band high above', 's').replace('class="s"', 'class="s" style="font-size:17px"')
body += globe + T(660, 580, 'Thunderstorms near the Equator', 's').replace('class="s"', 'class="s" style="font-size:17px"') + title("The Earth's fields have a map")
put('sci.forces.fields.L5', 'expl.16', body)

# ===== 9. biodiversity hotspots (habitats term.17)
fw = Flat(20, 110, 760, 380, -180, 180, -65, 75)
spots = [('Tropical Andes', -72, -8, 14, 22), ('Atlantic Forest', -45, -20, 8, 10), ('Mediterranean', 15, 38, 16, 7), ('Madagascar', 47, -19, 6, 9), ('Western Ghats', 76.5, 12, 4, 7), ('Sundaland', 108, 1, 10, 8), ('Cape of Africa', 19, -33, 7, 4)]
body = fw.base() + fw.end(''.join(ell(fw, lo, la, rx, ry, RED, .7) for _, lo, la, rx, ry in spots)) + title('Hotspots of life, in red')
body += T(*fw.P(76.5, 12), 'India', 's').replace('<text', '<text dy="34" dx="4"') + thickline([fw.P(76.5, 12), (fw.P(76.5, 12)[0] + 2, fw.P(76.5, 12)[1] + 22)], INK, 3)
put('sci.habitats.lands-and-lives.L5', 'term.17', body)

# ===== 10. eradication (health term.29)
g = Globe(330, 320, 210, 18, 80)
def virus(x, y, r):
    sp = ''.join(line(x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 22), y + math.sin(a) * (r + 22), INK, 4) + circ(x + math.cos(a) * (r + 26), y + math.sin(a) * (r + 26), 8, RED) for a in [k * math.pi / 8 for k in range(16)])
    return sp + circ(x, y, r, '#f4a8a0')
body = g.full() + virus(630, 320, 56) + circ(630, 320, 100, 'none', f'stroke="{RED}" stroke-width="12"') + line(560, 250, 700, 390, RED, 12) + title('A world without the virus')
put('sci.health.diseases-and-medicines.L4', 'term.29', body)

# ===== 12. clothes line (national identity expl.17)
f = centred(400, 67, 99, 5.5, 37.5, 168)
def g_pheran(x, y): return poly([(x - 26, y), (x + 26, y), (x + 26, y + 60), (x - 26, y + 60)], '#c0562f') + poly([(x - 26, y + 4), (x - 50, y + 36), (x - 38, y + 40), (x - 26, y + 26)], '#c0562f')
def g_lungi(x, y): return rect(x - 24, y, 48, 62, '#4a7fc0') + ''.join(line(x - 24, y + k, x + 24, y + k, W, 3) for k in (14, 30, 46)) + ''.join(line(x + k, y, x + k, y + 62, W, 3) for k in (-8, 8))
def g_veshti(x, y): return rect(x - 24, y, 48, 62, W) + rect(x - 24, y + 50, 48, 12, '#e0a82e')
def g_sari(x, y): return poly([(x - 26, y), (x + 26, y), (x + 20, y + 62), (x - 26, y + 62)], '#d6336c') + poly([(x - 26, y + 40), (x + 22, y + 22), (x + 20, y + 32), (x - 26, y + 54)], '#f6c744', 'stroke-width="2.5"')
def g_mekhela(x, y): return rect(x - 22, y + 22, 44, 40, W) + rect(x - 22, y + 50, 44, 12, RED) + rect(x - 22, y, 44, 24, '#f6c744') 
gar = [('Pheran', 74.8, 34.0, g_pheran), ('Lungi', 76.3, 10.0, g_lungi), ('Veshti', 78.4, 10.8, g_veshti), ('Sari', 83.0, 25.3, g_sari), ('Mekhela', 92.2, 26.2, g_mekhela)]
xs = [150, 280, 410, 540, 670]
body = india(f, {'_all': '#d7ebb8'}) + fin(f) + line(60, 74, 740, 80, INK, 4)
for (n, lo, la, fn), x in zip(gar, xs):
    px, py = f.P(lo, la)
    body += thickline([(x, 150), (px, py)], INK, 2.5, '3 6') + pin(px, py, RED, 7) + line(x - 6, 74, x - 6, 98, YEL, 7) + fn(x, 96) + T(x, 64, n, 's')
put('sci.india.national-identity.L5', 'expl.17', body)

# ===== 13. states, each with a flag (unity-in-diversity term.35)
f = mapf(500, 54)
pal = ['#e8593b', '#4aa3df', '#f6c744', '#8a4fb3', '#5fae4a', '#f28c28']
soft = ['#e6f2cf', '#f7e6b8', '#d9ecf5', '#f2d6e4', '#dff0d4', '#f6dcc4']
fills = {n: soft[i % 6] for i, n in enumerate(ST)}
outline = f'<g fill="none" stroke="{INK}" stroke-width="1.6" fill-rule="evenodd" stroke-linejoin="round">{pathd(f, [r for rs in ST.values() for r in rs])}</g>'
flags = ''
for i, (n, rs) in enumerate(ST.items()):
    big = max(rs, key=lambda r: len(r)); b = nbbox([big]) 
    if n in ('Andaman and Nicobar', 'Lakshadweep', 'Chandigarh', 'Delhi', 'Puducherry', 'Dadra and Nagar Haveli and Daman and Diu'): continue
    x, y = f.P((b[0] + b[1]) / 2, (b[2] + b[3]) / 2)
    flags += line(x, y + 10, x, y - 18, INK, 2.5) + poly([(x, y - 18), (x + 17, y - 13), (x, y - 7)], pal[i % 6], 'stroke-width="2.2"')
put('sci.india.unity-in-diversity.L5', 'term.35', india(f, fills) + fin(f, outline + flags) + title('Many states, one country'))

# ===== 14. undersea cables (light-carries-messages expl.14)
f = Fmap(100, 58, 380, 45, 110, -8, 32)
cab = [('Mumbai', (72.88, 19.07), (56.4, 25.1), [(72.8, 19.1), (65, 22.5), (56.4, 25.1)]),
       ('Kochi', (76.27, 9.93), (100.3, 5.4), [(76.2, 9.9), (79.5, 5.6), (88, 4.6), (96, 4.8), (100.3, 5.4)]),
       ('Chennai', (80.27, 13.08), (103.8, 1.3), [(80.3, 13.1), (86, 9.8), (93, 8), (98.5, 4.8), (103.8, 1.3)]),
       ('Thoothukudi', (78.2, 8.8), (79.85, 6.9), [(78.2, 8.8), (79.2, 7.4), (79.85, 6.9)])]
cl = ''.join(thickline([f.P(*p) for p in smooth(r)], YEL if i % 2 == 0 else RED, 5) for i, (_, _, _, r) in enumerate(cab))
pins = ''.join(pin(*f.P(*a), RED, 7) + pin(*f.P(*b), W, 6) for _, a, b, _ in cab)
sm = lambda t: t.replace('class="s"', 'class="s" style="font-size:17px"')
labs = ''.join(sm(T(*f.P(lo, la), n, 's', a)).replace(f'x="{f.P(lo, la)[0]}"', f'x="{f.P(lo, la)[0] + dx}"').replace(f'y="{f.P(lo, la)[1]}"', f'y="{f.P(lo, la)[1] + dy}"') for n, lo, la, dx, dy, a in [('Mumbai', 72.8, 19.1, -12, -10, 'end'), ('Kochi', 76.2, 9.9, -14, 14, 'end'), ('Chennai', 80.3, 13.1, 12, -8, 'start'), ('Thoothukudi', 78.2, 8.8, -12, 30, 'end')])
body = region(f, '#cfe5b0') + f.end(cl + pins) + labs
cx, cy = 130, 520
body += circ(cx, cy, 62, '#3a3f4f') + circ(cx, cy, 48, '#aab4c2') + circ(cx, cy, 32, '#e08a3c') + circ(cx, cy, 14, '#bfeaf5')
for k, (txt, r) in enumerate([('plastic', 56), ('steel wires', 41), ('copper', 24), ('glass fibre', 6)]):
    yy = 478 + k * 34; body += line(cx + r * .7, cy - r * .7 if r > 10 else cy, 250, yy - 6, INK, 2.5) + T(256, yy, txt, 's', 'start')
put('sci.light.light-carries-messages.L4', 'expl.14', body + title('Light under the sea', 36) + T(560, 540, 'yellow and red lines: cables', 's').replace('class="s"', 'class="s" style="font-size:16px"') + T(560, 566, '(drawn roughly)', 's').replace('class="s"', 'class="s" style="font-size:16px"'))

# ===== 17. speeds (motion term.4)
def card(x, y=100, w=230, h=400): return rect(x, y, w, h, '#fffaf0', 14)
def car(x, y, s=1): return rect(x - 50 * s, y - 24 * s, 100 * s, 28 * s, RED, 8) + rect(x - 28 * s, y - 46 * s, 56 * s, 26 * s, RED, 8) + rect(x - 20 * s, y - 42 * s, 18 * s, 18 * s, '#bfeaf5') + rect(x + 2 * s, y - 42 * s, 18 * s, 18 * s, '#bfeaf5') + circ(x - 30 * s, y + 4 * s, 12 * s, '#444') + circ(x + 30 * s, y + 4 * s, 12 * s, '#444')
def bus(x, y, s=1): return rect(x - 100 * s, y - 60 * s, 200 * s, 70 * s, YEL, 12) + ''.join(rect(x + dx * s, y - 50 * s, 26 * s, 22 * s, '#bfeaf5') for dx in (-86, -52, -18, 16, 50)) + circ(x - 60 * s, y + 12 * s, 14 * s, '#444') + circ(x + 60 * s, y + 12 * s, 14 * s, '#444')
f = Fmap(560, 150, 230, 67, 99, 5.5, 37.5)
f = Fmap(round(655 - 230 * 32 * math.cos(math.radians(21.5)) / 32 / 2), 138, 230, 67, 99, 5.5, 37.5)
body = card(30) + car(145, 270, 1.15) + T(145, 440, 'cm per second', 's') + card(285) + bus(400, 280, .95) + T(400, 440, 'km per hour', 's') + card(540)
body += india(f) + fin(f, parrow(f, [(79, 8), (80.5, 18), (80.5, 27)], RED, 8)) + T(655, 440, 'cm per year', 's') + title('Three speeds')
put('sci.motion.speed.L4', 'term.4', body)

# ===== 18. landforms of the world and of India (planet-earth.landforms.L4 expl.16)
fw = Flat(20, 50, 760, 236, -180, 180, -40, 72)
fi = Fmap(265, 306, 284, 67, 99, 5.5, 37.5)
pairs = [('Andes', (-70, -15), 'Himalaya', (80, 31.5), '#8a4fb3', 'mt'), ('Tibet', (88, 32), 'Deccan', (77, 16.5), '#e8593b', 'pl'), ('Great Plains', (-100, 42), 'Ganga plain', (81, 26.3), '#5fae4a', 'gr'),
         ('Sahara', (12, 24), 'Thar', (71, 27), '#f28c28', 'du'), ('Norway', (8, 62), 'Sundarbans', (89, 21.8), '#2a6fa8', 'co'), ('Indonesia', (115, -2), 'Andaman', (92.8, 12), '#1f8f8a', 'is')]
def ico(k, x, y, col):
    if k == 'mt': return poly([(x - 12, y + 8), (x, y - 10), (x + 12, y + 8)], col)
    if k == 'pl': return poly([(x - 14, y + 8), (x - 8, y - 6), (x + 8, y - 6), (x + 14, y + 8)], col)
    if k == 'gr': return ''.join(line(x + d, y + 8, x + d + e, y - 8, col, 3) for d, e in ((-8, -3), (0, 0), (8, 3)))
    if k == 'du': return f'<path d="M{x-14},{y+8} Q{x-6},{y-10} {x},{y+8} Q{x+6},{y-4} {x+14},{y+8}" fill="{col}" class="o"/>'
    if k == 'co': return f'<path d="M{x-14},{y-8} L{x-4},{y-8} L{x},{y+4} L{x+4},{y-8} L{x+14},{y-8}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>'
    return ''.join(circ(x + d, y + e, 4.5, col) for d, e in ((-9, 2), (0, -4), (9, 4)))
body = fw.base() + fw.end() + india(fi) + fin(fi)
wl = ic = tl = ''
left = ('Deccan', 'Thar')
for n, wp, m, ip, col, k in pairs:
    wx, wy = fw.P(*wp); ix, iy = fi.P(*ip)
    wl += thickline([(wx, wy), (ix, iy)], col, 3.5, '8 6')
    ex = 258 if m in left else 542
    ic += circ(wx, wy, 19, W, f'stroke="{col}"') + ico(k, wx, wy, col) + circ(ix, iy, 8, col) + line(ix, iy, ex, iy, col, 2.5)
    tl += T(ex + (-6 if m in left else 6), iy + 6, m, 's', 'end' if m in left else 'start')
tw = ''.join(sm(T(fw.P(*wp)[0], fw.P(*wp)[1] + 38, n, 's')) for n, wp, m, ip, col, k in pairs)
put('sci.planet-earth.landforms.L4', 'expl.16', body + wl + ic + tl + tw)

# ===== 19. Western Ghats, two outlines (planet-earth.landforms.L5 expl.25)
def ghats(x, half, who):
    f = Fmap(x, 100, 440, 69, 81, 7.5, 22.5)
    crest = f'<polyline points="{pts([f.P(*p) for p in wg])}" fill="none" stroke="#e8593b" stroke-opacity=".38" stroke-width="{half * 2 * 440 / 15:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    crest += f'<polyline points="{pts([f.P(*p) for p in wg])}" fill="none" stroke="#e8593b" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
    return india(f) + fin(f, crest), f
def trees(f, lo, la): 
    x, y = f.P(lo, la); return circ(x, y - 12, 12, '#3d8f3d') + rect(x - 3, y, 6, 12, '#a0693a')
def dam(f, lo, la):
    x, y = f.P(lo, la); return poly([(x - 14, y - 10), (x + 14, y - 10), (x + 10, y + 8), (x - 10, y + 8)], '#aab4c2') + line(x - 8, y - 2, x + 8, y - 2, '#4aa3df', 4)
def house(f, lo, la):
    x, y = f.P(lo, la); return rect(x - 11, y - 4, 22, 16, '#f6c744') + poly([(x - 15, y - 4), (x, y - 17), (x + 15, y - 4)], RED)
bl, fl = ghats(60, 1.4, 'wide'); br, fr = ghats(430, .55, 'narrow')
ic = ''
for f, ff in ((fl, 1), (fr, 2)):
    ic += trees(f, 74.0, 17.2) + trees(f, 76.4, 11.0) + dam(f, 77.0, 9.7) + house(f, 74.5, 13.6)
put("sci.planet-earth.landforms.L5", "expl.25", bl + br + ic + T(fl.x + fl.w / 2, 82, "Wide outline", "t") + T(fr.x + fr.w / 2, 82, "Narrower outline", "t"))

# ===== 21. olive ridley, a magnetic map (senses.more-senses expl.9)
def turtle(x, y, s=1, rot=0):
    fl = ''.join(ellp(x + dx * s, y + dy * s, 26 * s, 9 * s, '#6b8f4a', r) for dx, dy, r in ((-30, -30, -40), (30, -30, 40), (-30, 30, 40), (30, 30, -40)))
    return f'<g transform="rotate({rot} {x} {y})">' + fl + ellp(x, y - 52 * s, 14 * s, 17 * s, '#6b8f4a') + ellp(x, y, 36 * s, 44 * s, '#8a9a4a') + ''.join(line(x - 24 * s, y + k * s, x + 24 * s, y + k * s, INK, 2.5) for k in (-14, 0, 14)) + line(x, y - 40 * s, x, y + 40 * s, INK, 2.5) + '</g>'
f = Fmap(40, 70, 480, 76, 96, 4, 24)
fld = ''.join(f'<path d="M{f.P(lo, 6)[0]:.0f},{f.P(lo, 6)[1]:.0f} Q{f.P(lo + 6 + k, 14)[0]:.0f},{f.P(lo + 6 + k, 14)[1]:.0f} {f.P(lo + 1, 23.5)[0]:.0f},{f.P(lo + 1, 23.5)[1]:.0f}" fill="none" stroke="#8a4fb3" stroke-opacity=".35" stroke-width="3" stroke-dasharray="8 8"/>' for lo, k in ((78, 0), (84, 2), (90, 4), (96, 6)))
beach = (85.1, 19.4)
rt = [(82.2, 5.5), (83, 9.5), (84, 14), (84.9, 18.2)]
body = region(f) + f.end(fld + parrow(f, rt, RED, 7) + pin(*f.P(*beach), YEL, 10)) + T(f.P(85.1, 19.4)[0] - 16, f.P(85.1, 19.4)[1] - 14, 'beach', 's', 'end')
tx, ty = 560, 260
body += turtle(*f.P(83, 10.6), .55, 8)
body += rect(tx, ty, 200, 150, '#7fc4e8', 8) + turtle(tx + 100, ty + 78, .6, 70)
body += rect(tx - 14, ty - 14, 228, 178, 'none', 12, f'stroke="#c8782a" stroke-width="9"') + rect(tx - 4, ty - 4, 208, 158, 'none', 8, f'stroke="#e8a455" stroke-width="3" stroke-dasharray="5 5"')
body += T(tx + 100, ty + 205, 'tank with coils', 's') + title('A turtle and the Earth\'s field') 
put('sci.senses.more-senses.L5', 'expl.9', body)

# ===== 22. Gaia (sky other-worlds term.40)
g = Globe(400, 320, 140, 20, 78)
def arcpts(a0, a1, r=215, n=14): return [(400 + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 320 + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
ar = ''.join(arrowl(arcpts(a, a + 62), '#f2a516', 8) for a in (-76, 14, 104, 194))
body = ar + g.full() + T(400, 96, 'Air') + T(655, 328, 'Plants', 's', 'start').replace('x="655"', 'x="645"') + T(400, 580, 'Land') + T(150, 328, 'Sea', 's', 'end')
put('sci.sky.other-worlds.L5', 'term.40', body + title('One system, working together'))

# ===== 23. neutron star over a city (stars-and-galaxies term.19)
def cityplan(x, y, w, h, seed=3):
    r = random.Random(seed); s = rect(x, y, w, h, '#efe6cf', 14)
    s += f'<clipPath id="cp{seed}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath><g clip-path="url(#cp{seed})">'
    cols = ['#c9ccd6', '#e6c9a8', '#d6e3c0', '#cbdde6']
    bx = x + 14
    while bx < x + w - 20:
        bw = r.randint(50, 90); by = y + 14
        while by < y + h - 20:
            bh = r.randint(36, 64); s += f'<rect x="{bx}" y="{by}" width="{bw-10}" height="{bh-10}" fill="{r.choice(cols)}" stroke="{INK}" stroke-width="2"/>'; by += bh
        bx += bw
    s += f'<path d="M{x},{y+h*.7} C{x+w*.3},{y+h*.5} {x+w*.6},{y+h*.9} {x+w},{y+h*.6}" fill="none" stroke="#6aaed0" stroke-width="22" stroke-linecap="round"/></g>'
    return s + rect(x, y, w, h, 'none', 14)
body = cityplan(60, 100, 680, 420) + circ(400, 310, 90, '#1f2440', 'stroke-width="5"') + circ(372, 282, 22, '#4a5080', 'stroke-width="0" fill-opacity=".6"')
body += T(400, 316, 'neutron star', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(170, 560, 'a city plan', 's') + thickline([(215, 545), (260, 510)], INK, 3)
put('sci.sky.stars-and-galaxies.L4', 'term.19', body + title('A star as wide as a city'))

# ===== 24. town noise zones (sound.noise-and-ears expl.13)
def zone(x, y, w, h, col, name, nums, extra=''): return rect(x, y, w, h, col, 12) + extra + sm(T(x + w / 2, y + h - 46, name, 's')) + sm(T(x + w / 2, y + h - 20, nums, 's'))
fac = lambda x, y: rect(x, y, 80, 40, '#8a8f99', 3) + rect(x + 10, y - 26, 14, 28, '#6e7480', 2) + rect(x + 40, y - 18, 14, 20, '#6e7480', 2)
mk = lambda x, y: ''.join(rect(x + k * 56, y, 44, 26, c, 3) + poly([(x + k * 56 - 4, y), (x + k * 56 + 48, y), (x + k * 56 + 40, y - 16), (x + k * 56 + 4, y - 16)], c2) for k, (c, c2) in enumerate((('#fff', RED), ('#fff', '#4aa3df'), ('#fff', YEL))))
hs = lambda x, y: rect(x, y, 22, 22, W, 2) + rect(x + 9, y + 3, 4, 16, RED, 0, 'stroke-width="0"') + rect(x + 3, y + 9, 16, 4, RED, 0, 'stroke-width="0"')
home = lambda x, y: rect(x, y, 34, 24, '#f6c744', 2) + poly([(x - 5, y), (x + 17, y - 18), (x + 39, y)], RED)
body = rect(30, 60, 740, 520, '#efe6cf', 16)
body += zone(48, 76, 250, 210, '#c9ccd6', 'Factory', 'day 75 · night 70', fac(90, 140))
body += zone(318, 76, 434, 210, '#f3d9b0', 'Market', 'day 65 · night 55', mk(404, 140))
body += zone(48, 306, 704, 256, '#cfe6b8', 'Homes', 'day 55 · night 45', ''.join(home(70 + k * 54, 360 + (k % 2) * 50) for k in range(6)))
body += circ(600, 428, 98, 'none', f'stroke="{RED}" stroke-width="6" stroke-dasharray="12 8"') + circ(600, 428, 92, '#fffaf0', 'stroke-width="0" fill-opacity=".9"') + hs(589, 366) + sm(T(600, 428, 'Hospital', 's')) + sm(T(600, 452, 'day 50', 's')) + sm(T(600, 474, 'night 40', 's'))
body += title('Noise limits in dB, by area')
body = body.replace('y="40"', 'y="42"')
put('sci.sound.noise-and-ears.L5', 'expl.13', body)

# ===== 25. cosmic microwave background (dark matter term.16)
rn = random.Random(11)
blobs = ''
for k in range(520):
    a, b = rn.random() * 6.283, rn.random() ** .5
    x, y = 400 + math.cos(a) * 340 * b, 310 + math.sin(a) * 170 * b
    t = rn.random(); r = rn.choice((7, 9, 12, 16, 20))
    col = ['#3f6bd1', '#6f9bdc', '#a8c6e8', '#f5d29a', '#f28c28', '#e8593b'][int(t * 6)]
    blobs += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}" fill-opacity=".55"/>'
body = '<defs><clipPath id="ov"><ellipse cx="400" cy="310" rx="350" ry="180"/></clipPath></defs><ellipse cx="400" cy="310" rx="350" ry="180" fill="#f1e3c0"/><g clip-path="url(#ov)">' + blobs + '</g><ellipse class="o" cx="400" cy="310" rx="350" ry="180" fill="none"/>'
body += rect(250, 520, 22, 22, '#3f6bd1', 3) + T(282, 538, 'cooler', 's', 'start') + rect(470, 520, 22, 22, '#e8593b', 3) + T(502, 538, 'warmer', 's', 'start') + title('Light from the baby universe')
put('sci.story-of-universe.dark-matter-and-energy.L5', 'term.16', body)

# ===== 26. water sources to a city (saving-water term.43)
body = cityplan(250, 190, 300, 230, 5) + f'<path d="M550,120 C520,190 600,280 560,470" fill="none" stroke="#4aa3df" stroke-width="26" stroke-linecap="round" opacity=".9"/>'
body = cityplan(250, 200, 300, 220, 5) + f'<path d="M700,90 C640,200 700,300 640,520" fill="none" stroke="#6aaed0" stroke-width="30" stroke-linecap="round"/>'
body += ellp(110, 150, 80, 46, '#6aaed0') + sm(T(110, 156, 'Lake', 's')) + sm(T(700, 570, 'River', 's')) + cloud(400, 104, 1.4) + sm(T(470, 150, 'Rain', 's', 'start'))
body += rect(60, 480, 180, 90, '#b08a62', 8) + rect(60, 480, 180, 24, '#7a5a3a', 0, 'stroke-width="0"') + ellp(150, 540, 60, 12, '#4aa3df') + sm(T(150, 596, 'Groundwater', 's')) + line(150, 478, 150, 456, INK, 6)
body += rect(560, 450, 110, 70, '#cbdde6', 8) + circ(615, 485, 18, '#4aa3df') + sm(T(615, 546, 'Reuse', 's'))
body += arrowl([(185, 170), (255, 250)], BLUE, 9) + arrowl([(400, 160), (400, 205)], BLUE, 9) + arrowl([(660, 150), (545, 250)], BLUE, 9) + arrowl([(150, 450), (260, 400)], BLUE, 9) + arrowl([(560, 470), (545, 400)], BLUE, 9)
put('sci.water.saving-water.L5', 'term.43', body + title('Where a city\'s water can come from'))

# ===== 28. haze, sunlight and warnings (climate-science expl.21)
g = Globe(210, 330, 130, 20, 78)
haze = circ(210, 330, 156, 'none', 'stroke="#c9dcec" stroke-width="14" fill-opacity="0" stroke-opacity=".9"')
inc = ''.join(arrowl([(x0, y0), (x1, y1)], '#f2a516', 7) for x0, y0, x1, y1 in ((60, 80, 110, 190), (150, 60, 170, 180)))
back = ''.join(arrowl([(x0, y0), (x1, y1)], '#f2a516', 5, '3 9') for x0, y0, x1, y1 in ((110, 190, 20, 150), (170, 180, 240, 70)))
body = sunsym(60, 70, 26) + g.full() + haze + inc + back + sm(T(300, 200, 'haze bounces', 's', 'start')) + sm(T(300, 224, 'some sunlight', 's', 'start'))
def warn(y, icon, txt): return poly([(450, y + 96), (510, y), (570, y + 96)], YEL, 'stroke-linejoin="round"') + T(510, y + 82, '!', 't') + icon + sm(T(670, y + 100, txt, 's'))
wsh = lambda x, y: f'<g transform="translate({x} {y})"><path class="o" d="M-26,14 C-34,-20 8,-34 26,-8 C34,6 22,18 -26,14Z" fill="#f2d2a0"/>' + line(-14, 12, -8, -14, INK, 2.5) + line(0, 12, 6, -18, INK, 2.5) + line(14, 12, 18, -10, INK, 2.5) + ''.join(circ(dx, dy, 3, '#fff6e0', 'stroke-width="0"') for dx, dy in ((34, 20), (42, 8), (-34, 24))) + '</g>'
sw = lambda x, y: rect(x - 34, y - 14, 68, 28, '#cfd6e0', 6) + line(x - 8, y, x + 14, y - 24, RED, 7) + circ(x - 8, y, 5, INK)
fewer = lambda x, y: cloud(x, y, .8, '#fff', False) + ''.join(line(x + dx, y + 18, x + dx - 5, y + 32, BLUE, 4) for dx in (-6, 14))
body += warn(60, fewer(670, 80), 'less rain') + warn(222, wsh(670, 262), 'shells dissolve') + warn(384, sw(670, 430), 'slow to stop')
put('sci.weather.climate-science.L5', 'expl.21', body + title('Haze helps a little, and warns us'))

# ===== 29. Earth turns faster at the Equator (monsoon-and-oceans L4 expl.4)
g = Globe(330, 320, 240, 10, 78)
dots = [('Equator', 78, 0, 1670), ('Mumbai', 72.9, 19.1, 1578), ('Delhi', 77.2, 28.6, 1466)]
ar = ''
for n, lo, la, v in dots:
    x, y, _ = g.P(lo, la); L = 120 * v / 1670
    ar += arrowl([(x, y), (x + L, y)], RED, 7) + pin(x, y, YEL, 9) + sm(T(x + L + 14, y + 6, f'{n} {v} km/h', 's', 'start'))
wind = arrowl([g.P(*p)[:2] for p in smooth([(60, 2), (57, 12), (59, 22), (66, 31), (76, 37)])], BLUE, 9)
body = g.full(g.lat(0, col=W, w=3)) + ar + wind + sm(T(g.P(57, 14)[0] - 14, g.P(57, 14)[1] + 6, 'wind turns right', 's', 'end')) + title('Faster at the Equator, slower toward the pole')
put('sci.weather.monsoon-and-oceans.L4', 'expl.4', body)

# ===== 30. El Nino and India (monsoon-and-oceans L5 expl.15)
f = Fmap(110, 70, 480, 67, 99, 5.5, 37.5)
dry = ['Gujarat', 'Rajasthan', 'Madhya Pradesh', 'Maharashtra']
wet = ['Tamil Nadu', 'Puducherry', 'Andhra Pradesh']
body = india(f, {'_all': '#d7ebb8'}) + fin(f, shade_states(f, dry, '#f28c28', .6) + shade_states(f, wet, '#4aa3df', .65))
body += arrowl([(f.x + f.w - 10, f.P(0, 14)[1]), (770, f.P(0, 14)[1] + 40)], '#8a4fb3', 6) + sm(T(748, f.P(0, 14)[1] + 80, 'Pacific', 's', 'middle'))
body += rect(30, 110, 22, 22, '#f28c28', 3) + sm(T(60, 128, 'summer: dry', 's', 'start')) + rect(30, 150, 22, 22, '#4aa3df', 3) + sm(T(60, 168, 'winter: wet', 's', 'start'))
put('sci.weather.monsoon-and-oceans.L5', 'expl.15', body + title('An El Niño year'))

# ===== 31. three small maps (wind-and-air L5 expl.13)
bodies = ''
def sm_map(x): return Fmap(x, 110, 250, 67, 99, 5.5, 37.5)
f1, f2, f3 = sm_map(25), sm_map(285), sm_map(545)
loop = [(63, 17.5), (73, 17.5), (73, 24), (63, 24)]
p1 = india(f1) + fin(f1, arrowl([f1.P(68.5, 17), f1.P(77, 17)], BLUE, 6) + arrowl([f1.P(77, 24.5), f1.P(68.5, 24.5)], ORG, 6) + arrowl([f1.P(77, 17), f1.P(77, 24.5)], '#8a4fb3', 5, '2 7') + arrowl([f1.P(68.5, 24.5), f1.P(68.5, 17)], '#8a4fb3', 5, '2 7'))
band = thickline([f2.P(*p) for p in smooth([(68, 22), (76, 25), (84, 26.5), (92, 27)])], '#8e9bb0', 40, extra='stroke-opacity=".6"')
p2 = india(f2) + fin(f2, band + cloud(*f2.P(74, 24.6), .8) + cloud(*f2.P(84, 26.5), .8) + cloud(*f2.P(92, 26.8), .7) + arrowl([f2.P(80, 14), f2.P(80, 21)], INK, 6))
wall = thickline([f3.P(*p) for p in smooth([(73, 35), (78, 33), (84, 29), (90, 27.8), (96, 28.2)])], '#a0693a', 16)
ba = ''.join(arrowl([f3.P(lo, 38), f3.P(lo, la)], BLUE, 6) for lo, la in ((76, 34.2), (82, 31.6), (88, 29.9)))
p3 = india(f3) + fin(f3, wall + ba)
cap = lambda f, s, s2='': sm(T(f.x + f.w / 2, 82, s, 's')) + (sm(T(f.x + f.w / 2, 396, s2, 's')) if s2 else '')
body = p1 + p2 + p3 + cap(f1, 'Sea breeze', 'sea to land') + cap(f2, 'Rain belt', 'moves north') + cap(f3, 'Himalaya', 'a wall') + title('Three ideas about the monsoon')
put('sci.weather.wind-and-air.L5', 'expl.13', body)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

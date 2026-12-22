"""Code-drawn MAPS, globes, plans and diagrams (batch h470): slots that mention a map, globe, sky, route or plan.
India and its neighbours use India's own point of view (Natural Earth ne_10m_admin_0_countries_ind, public domain).
Plans of neighbourhoods and cities are made-up schematic illustrations, not real places.
python3 app/build/drawings_py/map_h470.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE
from map_h443 import Fmap, centred, india, region, fin, clock, smooth, parrow, path_ll
from insects_l3 import wrap

GREEN, TAN, SAND, BROWN, W, CREAM = '#5fae4a', '#e3d3a0', '#ece3c8', '#a0693a', '#ffffff', '#fff6e0'
GREY, ROAD, DKGREEN = '#b9b4a6', '#f4efe0', '#3f8a3a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, fill, rx=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def title(s): return T(400, 40, s, 't')
def house(x, y, w=26, h=20, col='#e8a07a'):
    return poly([(x - w / 2, y + h / 2), (x - w / 2, y - h / 6), (x, y - h / 2 - 6), (x + w / 2, y - h / 6), (x + w / 2, y + h / 2)], col, 3)
def bird(x, y, s=1, col='#3b4a7a'):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="13" ry="8" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="11" cy="-6" r="6" fill="{col}" stroke="{INK}" stroke-width="3"/><polygon points="16,-8 24,-5 16,-3" fill="{ORG}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<polygon points="-11,0 -26,-4 -26,6" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>')

# ================= magpie-robins: three song patches =================
def street_grid(x0, y0, x1, y1, step, bg='#dcebc4', road=ROAD, rw=14):
    s = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{bg}"/>'
    for x in range(x0 + step // 2, x1, step): s += f'<rect x="{x - rw // 2}" y="{y0}" width="{rw}" height="{y1 - y0}" fill="{road}"/>'
    for y in range(y0 + step // 2, y1, step): s += f'<rect x="{x0}" y="{y - rw // 2}" width="{x1 - x0}" height="{rw}" fill="{road}"/>'
    return s
def blocks(x0, y0, x1, y1, step, seed=1, col='#e8a07a', skip=()):
    import random; rnd = random.Random(seed); s = ''
    for i, x in enumerate(range(x0, x1 - step + 1, step)):
        for j, y in enumerate(range(y0, y1 - step + 1, step)):
            if (i, j) in skip: continue
            for dx, dy in ((-14, -14), (14, -14), (-14, 14), (14, 14)):
                if rnd.random() < .8: s += house(x + step // 2 + dx, y + step // 2 + dy, 20, 15, rnd.choice(['#e8a07a', '#f0c27b', '#d98c7a', '#e9b58f']))
    return s
U = 'sci.animal-behaviour.animal-societies.L5'
patches = [([(70, 120), (270, 100), (300, 260), (250, 340), (80, 320)], '#e8593b', (170, 215)),
           ([(270, 100), (520, 120), (540, 300), (300, 260)], '#4aa3df', (410, 190)),
           ([(250, 340), (300, 260), (540, 300), (700, 360), (640, 530), (260, 530)], '#f6c744', (440, 420))]
body = street_grid(40, 70, 760, 560, 70) + blocks(40, 70, 740, 560, 70, 3)
for ps, col, c in patches: body += poly(ps, col, 4, 'fill-opacity=".38"')
for ps, col, c in patches:
    body += house(c[0], c[1] + 8, 54, 38, '#f2e4c8') + bird(c[0] + 3, c[1] - 24, 1.1) + T(c[0] + 40, c[1] - 40, '♪', 't')
put(U, 'expl.11', body + title('Three singers, three patches') + T(400, 590, 'A made-up neighbourhood seen from above', 's'))

# ================= courtship: crowded cove and scattered nests =================
U = 'sci.animals.courtship-and-mates.L5'
body = rect(20, 90, 370, 440, '#f1e2b0', 10) + f'<path d="M24,94 L386,94 L386,205 C340,225 300,200 260,230 C230,260 205,250 180,230 C150,205 100,230 24,215Z" fill="{OCEAN}" stroke="none"/>'
body += f'<path d="M24,215 C100,230 150,205 180,230 C205,250 230,260 260,230 C300,200 340,225 386,205" fill="none" stroke="{INK}" stroke-width="4"/>'
body += f'<path d="M150,300 C150,255 235,255 235,300 L235,330 C235,360 150,360 150,330Z" fill="{OCEAN}" stroke="{INK}" stroke-width="4"/>'
import random
rn = random.Random(5)
for _ in range(34):
    a, r = rn.random() * 6.28, rn.random() ** .5 * 38
    body += f'<ellipse cx="{192 + r * math.cos(a) * 1.0:.0f}" cy="{305 + r * math.sin(a) * .85:.0f}" rx="8" ry="5" fill="#8a7a62" stroke="{INK}" stroke-width="2"/>'
body += f'<ellipse cx="305" cy="330" rx="38" ry="22" fill="#5b4a3a" stroke="{INK}" stroke-width="4"/><circle cx="338" cy="322" r="11" fill="#5b4a3a" stroke="{INK}" stroke-width="3.5"/>'
body += T(205, 420, 'Females, one cove') + T(312, 380, 'Male') + T(205, 125, 'Sea', 's')
body += street_grid(410, 90, 780, 530, 90, '#dcebc4') + blocks(410, 90, 780, 530, 90, 7)
for x, y in [(450, 140), (700, 125), (590, 200), (460, 330), (730, 300), (610, 420), (500, 480), (735, 490)]:
    body += circ(x, y, 12, '#c9a36a', 3.5) + circ(x, y - 2, 5, W, 2.5)
body += rect(410, 90, 370, 440, 'none', 10) + T(595, 565, 'Pigeon nests, far apart') + T(205, 565, 'Beach, from above')
put(U, 'expl.12', body + title('Crowded or spread out'))

# ================= transport: three cities, one hour =================
U = 'sci.community.transport-and-communication.L4'
body = ''
for cx, r, name, col in ((133, 16, 'Walking city', '#f0c27b'), (400, 48, 'Tram city', '#9ad07a'), (667, 112, 'Car city', '#bfa2d6')):
    body += f'<defs><clipPath id="cc{cx}"><circle cx="{cx}" cy="300" r="{r}"/></clipPath></defs><g clip-path="url(#cc{cx})"><rect x="{cx - r}" y="{300 - r}" width="{2 * r}" height="{2 * r}" fill="{col}"/>'
    st = 8 if r < 20 else 14 if r < 60 else 28
    for k in range(-r, r + 1, st): body += f'<line x1="{cx + k}" y1="{300 - r}" x2="{cx + k}" y2="{300 + r}" stroke="{W}" stroke-width="{max(1.5, st / 5):.1f}"/><line x1="{cx - r}" y1="{300 + k}" x2="{cx + r}" y2="{300 + k}" stroke="{W}" stroke-width="{max(1.5, st / 5):.1f}"/>'
    body += f'</g>' + circ(cx, 300, r, 'none', 4) + pin(cx, 300, RED, 4 if r < 20 else 6)
    body += T(cx, 460, name) + clock(cx, 520, 32, 1, 0)
body += T(400, 110, 'Where you can get to in one hour', 's') + T(400, 150, 'all three drawn at the same scale', 's') + T(400, 585, 'made-up cities, seen from above', 's')
put(U, 'expl.10', body + title('One hour, three kinds of city'))

# ================= time zones: cut-away globe, angle to Chennai =================
U = 'sci.day-night-seasons.time-zones.L5'
cx, cy, R = 215, 330, 165
a13 = math.radians(13.08)
chx, chy = cx + R * math.cos(a13), cy - R * math.sin(a13)
body = circ(cx, cy, R, '#f0d9a8', 5)
body += f'<path d="M{cx},{cy} L{cx + R},{cy} A{R},{R} 0 0 0 {chx:.1f},{chy:.1f}Z" fill="{ORG}" fill-opacity=".55" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += circ(cx, cy, 55, '#e8b46a', 3) + circ(cx, cy, 12, '#c9503a', 3)
body += thickline([(cx - R, cy), (cx + R, cy)], RED, 5, '12 8') + thickline([(cx, cy), (chx, chy)], INK, 5)
body += f'<path d="M{cx + 90},{cy} A90,90 0 0 0 {cx + 90 * math.cos(a13):.1f},{cy - 90 * math.sin(a13):.1f}" fill="none" stroke="{INK}" stroke-width="4"/>'
body += pin(chx, chy, RED, 10) + T(chx - 8, chy - 36, 'Chennai') + T(cx + 122, cy + 34, '13°') + T(cx - 100, cy + 38, 'Equator', 's') + T(cx, cy + 62, 'centre', 's')
g = Globe(595, 325, 175, 22, 80)
lay = ''.join(g.lat(la, col=W, w=3) for la in (30, 60, 80)) + g.lat(0, col=RED, w=5) + g.lat(13, col=INK, w=4)
body += g.full(lay)
body += pin(*g.at(80.27, 13.08), INK, 8) + T(595, 548, 'Rings get smaller towards the pole', 's')
put(U, 'expl.2', body + title('Latitude is an angle from the centre'))

# ================= electricity: a number with a globe behind it =================
g = Globe(400, 310, 230, 20, 78)
body = '<g opacity=".45">' + g.full(''.join(g.lat(la, col=W, w=2) for la in (-60, -30, 0, 30, 60)) + ''.join(g.lon(lo, col=W, w=2) for lo in range(0, 360, 30))) + '</g>'
body += f'<text class="t" x="400" y="318" text-anchor="middle" style="font-size:64px;stroke-width:10px">1.602 × 10<tspan dy="-26" style="font-size:40px">−19</tspan></text>'
body += T(400, 380, 'coulombs: the charge of one electron') + T(400, 418, 'the same everywhere', 's')
put('sci.electricity.current-and-resistance.L5', 'term.38', body + title('A constant of nature'))

# ================= forces: field of wind arrows on nine towns =================
f = centred(500, 67, 99, 5.5, 37.5, 60)
towns = [('Delhi', 77.2, 28.6, 210, 1.0), ('Ahmedabad', 72.6, 23.0, 40, 1.3), ('Mumbai', 72.9, 19.1, 35, 1.7), ('Patna', 85.1, 25.6, 190, .8),
         ('Kolkata', 88.4, 22.6, 100, 1.0), ('Guwahati', 91.7, 26.1, 90, .7), ('Hyderabad', 78.5, 17.4, 15, 1.2), ('Chennai', 80.3, 13.1, 45, 1.0), ('Kochi', 76.3, 9.9, 38, 1.8)]
ar = ''
for n, lo, la, ang, k in towns:
    x, y = f.P(lo, la); a = math.radians(ang); d = 34 * k
    ar += pin(x, y, INK, 4) + arrowl([(x - d / 2 * math.cos(a) * 0, y), (x, y)][:0] or [(x, y), (x + d * math.cos(a), y - d * math.sin(a))], RED, 5)
nm = ''.join(T(*(lambda p: (p[0], p[1] + 28))(f.P(lo, la)), n, 's', 'middle') for n, lo, la, ang, k in towns if n in ('Delhi', 'Kolkata', 'Chennai', 'Mumbai'))
put('sci.forces.fields.L5', 'term.0', india(f) + fin(f, ar) + nm + title('Wind: a direction at every town') + T(400, 592, 'longer arrow = faster wind (an example)', 's'))

# ================= synthetic life: three icons on India =================
f = centred(440, 67, 99, 5.5, 37.5, 100)
def tank(x, y):
    return (rect(x - 24, y - 36, 48, 62, '#c9d6df', 8) + f'<rect x="{x - 24}" y="{y - 6}" width="48" height="32" rx="6" fill="#f2d27a" stroke="{INK}" stroke-width="4"/>'
            + circ(x - 8, y + 10, 4, W, 2) + circ(x + 8, y + 16, 3, W, 2) + rect(x - 8, y - 46, 16, 12, '#c9d6df', 3) + rect(x - 30, y + 26, 60, 8, '#8c93a6', 3))
def robot(x, y):
    return (rect(x - 28, y + 20, 56, 12, '#8c93a6', 3) + thickline([(x, y + 20), (x - 6, y - 14), (x + 28, y - 30)], '#6a78a8', 9) + thickline([(x - 6, y - 14), (x + 28, y - 30)], INK, 3)
            + circ(x - 6, y - 14, 8, YEL, 3) + circ(x, y + 20, 8, YEL, 3) + thickline([(x + 28, y - 30), (x + 40, y - 22)], INK, 5) + thickline([(x + 28, y - 30), (x + 42, y - 38)], INK, 5))
def sample(x, y):
    return (rect(x - 20, y - 10, 40, 40, '#9fd4f0', 10) + rect(x - 10, y - 26, 20, 16, '#c9d6df', 3) + circ(x, y + 14, 5, '#e8593b', 2) + circ(x - 8, y + 8, 3, '#e8593b', 2))
dl = f.P(77.2, 28.6); my = f.P(76.65, 12.3)
body = india(f) + fin(f, pin(*dl, RED, 6) + pin(*my, RED, 6))
rx, ry = 110, 170; tx, ty = 690, 440; sx_, sy_ = 690, 170
body += thickline([dl, (rx + 52, ry + 20)], INK, 3, '6 6') + robot(rx, ry + 20) + thickline([my, (tx - 40, ty)], INK, 3, '6 6') + tank(tx, ty) + sample(sx_, sy_)
body += T(rx, ry + 70, 'Biofoundry') + T(rx, ry + 98, 'New Delhi', 's') + T(tx, ty + 62, 'Yeast') + T(tx, ty + 90, 'Mysuru', 's') + T(sx_, sy_ + 62, 'Water test')
put('sci.frontiers.synthetic-life.L5', 'expl.14', body + title('Living labs in India'))

# ================= models: a table with three models =================
body = rect(60, 430, 680, 40, '#c9a36a', 6) + rect(110, 470, 24, 110, '#a77d44', 4) + rect(666, 470, 24, 110, '#a77d44', 4)
g = Globe(190, 290, 100, 18, 70)
body += rect(168, 392, 44, 38, '#8c93a6', 4) + thickline([(190, 392), (190, 385)], INK, 5) + g.full(g.lat(0, col=RED, w=3) + ''.join(g.lat(la, col=W, w=2) for la in (-30, 30)))
# split flower: two halves side by side, cut face with ovary
fx = 400
body += thickline([(fx, 430), (fx, 330)], '#3f8a3a', 9) + f'<path d="M{fx},400 C{fx + 40},395 {fx + 55},375 {fx + 60},365 C{fx + 30},372 {fx + 10},385 {fx},400Z" fill="#5fae4a" stroke="{INK}" stroke-width="3.5"/>'
body += f'<path d="M{fx},335 C{fx - 70},330 {fx - 100},270 {fx - 70},230 C{fx - 40},215 {fx - 10},250 {fx},290Z" fill="#f08cb4" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M{fx},335 C{fx + 70},330 {fx + 100},270 {fx + 70},230 C{fx + 40},215 {fx + 10},250 {fx},290Z" fill="#f4a3c4" stroke="{INK}" stroke-width="4" stroke-linejoin="round" transform="translate(26 0)"/>'
body += f'<ellipse cx="{fx + 13}" cy="330" rx="26" ry="20" fill="#f6c744" stroke="{INK}" stroke-width="4" />' + f'<ellipse cx="{fx + 13}" cy="332" rx="8" ry="11" fill="#9ad07a" stroke="{INK}" stroke-width="3"/>'
# wire model sun, earth, moon
sx, sy = 640, 330
body += circ(sx - 55, sy + 22, 40, '#ffd84a', 4) + thickline([(sx - 18, sy + 24), (sx + 22, sy + 10)], INK, 3) + circ(sx + 26, sy + 8, 13, BLUE, 3) + thickline([(sx + 36, sy + 2), (sx + 56, sy - 28)], INK, 3) + circ(sx + 60, sy - 36, 6, '#c9c9c9', 3)
body += thickline([(sx - 55, sy + 62), (sx - 55, 430)], INK, 3) + thickline([(sx - 70, 430), (sx - 40, 430)], INK, 4)
body += T(190, 459, 'Globe') + T(fx + 10, 459, 'Flower') + T(sx - 5, 459, 'Wire model')
put('sci.how-we-know.models-and-diagrams.L3', 'expl.2', body + title('Models you can hold'))

# ================= government: a globe of routes with a ship and a plane =================
def arc(a, b, n=40):
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    v1 = (math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1)); v2 = (math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2))
    om = math.acos(max(-1, min(1, sum(p * q for p, q in zip(v1, v2))))); o = []
    for k in range(n + 1):
        t = k / n; s1, s2 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
        v = [s1 * p + s2 * q for p, q in zip(v1, v2)]; o.append((math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2]))))
    return o
cities = {'Delhi': (77.2, 28.6), 'Mumbai': (72.9, 19.1), 'London': (-0.1, 51.5), 'Dubai': (55.3, 25.2), 'Nairobi': (36.8, -1.3), 'Singapore': (103.8, 1.35), 'Cairo': (31.2, 30.0)}
routes = [('Delhi', 'London'), ('Delhi', 'Dubai'), ('Mumbai', 'Nairobi'), ('Delhi', 'Singapore'), ('Dubai', 'Cairo'), ('Mumbai', 'Singapore'), ('Nairobi', 'Cairo')]
g = Globe(400, 320, 245, 22, 62)
lay = ''.join(g.curve(arc(cities[a], cities[b]), RED, 3) for a, b in routes) + ''.join(pin(*g.at(*v), INK, 6) for v in cities.values() if g.at(*v))
def plane(x, y, ang):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f})"><path d="M20,0 L-4,-5 L-14,-22 L-20,-22 L-12,-4 L-20,-3 L-24,-9 L-28,-9 L-24,0 L-28,9 L-24,9 L-20,3 L-12,4 L-20,22 L-14,22 L-4,5Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>'
def ship(x, y):
    return (f'<g transform="translate({x:.1f} {y:.1f})"><polygon points="-24,0 24,0 16,14 -16,14" fill="{RED}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<rect x="-8" y="-14" width="16" height="14" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="-3" y="-26" width="6" height="12" fill="{ORG}" stroke="{INK}" stroke-width="3"/></g>')
pa, pb = g.at(*arc(cities['Delhi'], cities['London'])[22]), g.at(*arc(cities['Delhi'], cities['London'])[24])
ang = math.degrees(math.atan2(pb[1] - pa[1], pb[0] - pa[0]))
sh = g.at(*arc(cities['Mumbai'], cities['Nairobi'])[20])
put('sci.india.government-and-rights.L3', 'term.19', g.full(lay) + plane(*pa, ang) + ship(*sh) + title('Routes round the world'))

# ================= unity in diversity: four language trees =================
f = Fmap(300, 318, 255, 67, 99, 5.5, 37.5)
fams = [('Indo-Aryan', ['Hindi', 'Bengali', 'Marathi'], (75.5, 25), 125, 'round', '#5fae4a'), ('Dravidian', ['Tamil', 'Kannada', 'Telugu'], (78.0, 13), 305, 'cone', '#2f8a5a'),
        ('Austroasiatic', ['Santali', 'Mundari', 'Khasi'], (86.0, 23.5), 495, 'wide', '#8aa83a'), ('Tibeto-Burman', ['Bodo', 'Manipuri', 'Naga'], (93.5, 25.5), 675, 'palm', '#3f9a8a')]
trees = ''; trunks = ''; labs = ''
for name, langs, (lo, la), tx, shape, col in fams:
    rx_, ry_ = f.P(lo, la); topy = 225
    trunks += f'<path d="M{rx_:.0f},{ry_:.0f} C{rx_:.0f},{ry_ - 50:.0f} {tx},{topy + 80} {tx},{topy + 30}" fill="none" stroke="#7a5230" stroke-width="12" stroke-linecap="round"/>'
    if shape == 'round': cr = f'<ellipse cx="{tx}" cy="150" rx="88" ry="80" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    elif shape == 'cone': cr = poly([(tx, 52), (tx + 90, 235), (tx - 90, 235)], col)
    elif shape == 'wide': cr = f'<ellipse cx="{tx}" cy="170" rx="105" ry="55" fill="{col}" stroke="{INK}" stroke-width="4"/><ellipse cx="{tx}" cy="130" rx="70" ry="42" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    else: cr = f'<path d="M{tx - 100},215 C{tx - 100},110 {tx - 40},85 {tx},85 C{tx + 40},85 {tx + 100},110 {tx + 100},215 C{tx + 60},185 {tx - 60},185 {tx - 100},215Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    trees += cr
    cyl = {'round': 128, 'cone': 160, 'wide': 140, 'palm': 135}[shape]
    for i, lg in enumerate(langs): labs += T(tx, cyl + i * 30 - (0 if shape != 'cone' else -12), lg, 's')
body = india(f, {'_all': '#d7ebb8'}) + fin(f, ''.join(pin(*f.P(*p), INK, 5) for _, _, p, *_ in fams)) + trunks + f'<g transform="translate(0 24)">{trees}{labs}</g>'
put('sci.india.unity-in-diversity.L5', 'expl.5', body + title('Four language families, one country'))

# ================= shadows: Moon in front of the Sun, a dark spot on a map =================
f = Fmap(120, 300, 285, 67, 99, 5.5, 37.5)
sp = f.P(77.0, 12.0)
sunx, suny, mx, my_ = 668, 125, 560, 205
cone = poly([(mx - 24, my_ + 14), (mx + 24, my_ + 14), (sp[0] + 28, sp[1] + 6), (sp[0] - 28, sp[1] + 6)], '#1f2440', 0, 'fill-opacity=".28"')
rays = ''.join(f'<line x1="{sunx + math.cos(a) * 58:.0f}" y1="{suny + math.sin(a) * 58:.0f}" x2="{sunx + math.cos(a) * 74:.0f}" y2="{suny + math.sin(a) * 74:.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
body = india(f) + fin(f, f'<ellipse cx="{sp[0]:.0f}" cy="{sp[1]:.0f}" rx="30" ry="16" fill="#1f2440" fill-opacity=".72"/>' + arrowl([(sp[0] + 40, sp[1] - 4), (sp[0] + 90, sp[1] - 30)], INK, 4)) + cone
body += rays + circ(sunx, suny, 46, '#ffd84a', 4) + circ(mx, my_, 30, '#9a9a9a', 4) + f'<circle cx="{mx - 8}" cy="{my_ - 6}" r="6" fill="#7d7d7d"/><circle cx="{mx + 9}" cy="{my_ + 9}" r="4" fill="#7d7d7d"/>'
body += T(sunx, suny + 100, 'Sun') + T(mx - 56, my_ + 6, 'Moon', 's', 'end') + T(sp[0] + 96, sp[1] - 36, 'Shadow moves', 's', 'start') + T(560, 560, 'not to scale', 's')
put('sci.light.shadows.L4', 'term.24', body + title('The Moon\'s shadow crosses the land'))

# ================= magnets: a satellite mapping Earth's field =================
cx, cy, R = 400, 320, 95
body = ''
for Lk, col in ((1.9, BLUE), (2.6, BLUE), (3.4, BLUE)):
    for sgn in (1, -1):
        ps = [(cx + sgn * R * Lk * math.cos(a) ** 3, cy - R * Lk * math.cos(a) ** 2 * math.sin(a)) for a in [math.radians(d) for d in range(-72, 73, 4)]]
        ps = [(x, y) for x, y in ps if (x - cx) ** 2 + (y - cy) ** 2 > (R * 1.02) ** 2]
        body += thickline(ps, col, 3.5)
body += circ(cx, cy, R, '#9ad07a', 5) + thickline([(cx, cy - R - 60), (cx, cy + R + 60)], RED, 3, '8 8') + f'<path d="M{cx - R + 18},{cy - 30} C{cx - 40},{cy - 70} {cx - 10},{cy - 20} {cx - 30},{cy + 10} C{cx - 55},{cy + 30} {cx - 70},{cy + 5} {cx - R + 18},{cy - 30}Z" fill="{LAND}" stroke="none"/>'
body += f'<ellipse cx="{cx}" cy="{cy}" rx="{R + 62}" ry="{R + 62}" fill="none" stroke="{ORG}" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round"/>'
satx, saty = cx + (R + 62) * math.cos(math.radians(-48)), cy + (R + 62) * math.sin(math.radians(-48))
body += M.sat(satx, saty, 1.3) + thickline([(satx + 60, saty - 50), (satx + 12, saty - 10)], INK, 3) + T(satx + 62, saty - 62, 'Fluxgate inside', 's', 'start')
body += T(400, 575, 'Field lines (blue) and a satellite measuring them', 's')
put('sci.magnets.compass-and-earth.L5', 'term.14', body + title('A satellite maps the Earth\'s field'))

# ================= germs: eradicate: red dots fading to none =================
body = ''
spots = [(-100, 20), (-70, 45), (-60, -10), (-45, 5), (-20, 35), (10, 50), (20, 10), (25, -20), (40, 28), (65, 15), (78, 24), (80, 8), (100, 14), (110, -5), (30, 0), (-40, -25), (-120, 45), (120, 30), (-55, 30), (15, -30)]
for i, (cx, nm_) in enumerate(((105, 'Many'), (300, 'Fewer'), (500, 'A few'), (695, 'None'))):
    g = Globe(cx, 300, 88, 15, 40)
    cnt = (18, 8, 3, 0)[i]
    body += g.full(''.join((pin(*g.at(*spots[k]), RED, 7) if g.at(*spots[k]) else '') for k in range(len(spots)) if k % (20 // max(cnt, 1)) == 0 and k // (20 // max(cnt, 1)) < cnt) if cnt else '') + T(cx, 440, nm_) + T(cx, 475, 'cases', 's')
body += ''.join(arrowl([(x, 300), (x + 24, 300)], INK, 5) for x in (190, 385, 585))
put('sci.microorganisms.germs.L4', 'term.18', body + title('Eradicated: no cases anywhere'))

# ================= pendulum: clocks at Paris and near the equator =================
a_, b_ = 175, 150; cx, cy = 400, 345
def pt_(lat, out=0):
    p = math.radians(lat); return cx + (a_ + out) * math.cos(p), cy - (b_ + out) * math.sin(p)
def pclock(x, y, tag):
    return (rect(x - 30, y - 44, 60, 88, '#c9a36a', 8) + circ(x, y - 18, 17, W, 3) + f'<line x1="{x}" y1="{y - 18}" x2="{x}" y2="{y - 28}" stroke="{INK}" stroke-width="3"/><line x1="{x}" y1="{y - 18}" x2="{x + 8}" y2="{y - 14}" stroke="{INK}" stroke-width="3"/>'
            + thickline([(x, y + 4), (x + tag, y + 30)], INK, 3) + circ(x + tag, y + 32, 7, YEL, 3))
body = f'<ellipse cx="{cx}" cy="{cy}" rx="{a_}" ry="{b_}" fill="{OCEAN}" stroke="{INK}" stroke-width="5"/>'
body += thickline([(cx - a_ - 25, cy), (cx + a_ + 25, cy)], RED, 3, '10 8') + thickline([(cx, cy - b_ - 28), (cx, cy + b_ + 28)], INK, 2.5, '6 6')
body += f'<path d="M{cx - 80},{cy - 70} C{cx - 30},{cy - 110} {cx + 30},{cy - 80} {cx + 20},{cy - 40} C{cx},{cy - 20} {cx - 60},{cy - 30} {cx - 80},{cy - 70}Z" fill="{LAND}" stroke="{INK}" stroke-width="3"/>'
px, py = pt_(49); ex, ey = pt_(5)
body += pclock(px + 30, py - 70, 8) + thickline([(px + 30, py - 26), (px, py)], INK, 3) + pin(px, py, RED, 7)
body += pclock(ex + 125, ey - 60, 18) + thickline([(ex + 125 - 20, ey - 16), (ex, ey)], INK, 3) + pin(ex, ey, RED, 7)
body += T(px + 30, py - 130, 'Paris') + T(ex + 125, ey - 120, 'Near the equator', 's') + T(ex + 125, ey + 34, '2½ minutes slow', 's')
body += T(cx - 20, cy + b_ + 70, 'Earth bulges at the equator (drawn bigger than real)', 's')
put('sci.motion.swings-and-pendulums.L5', 'expl.5', body + title('A clock slows near the equator'))

# ================= landforms: the Ghats of southern India =================
f = Fmap(250, 60, 520, 72.0, 85.5, 7.0, 22.5)
ghat = [(73.6, 21.0), (73.3, 19.5), (73.7, 17.9), (74.1, 16.0), (74.5, 14.8), (75.2, 13.2), (75.7, 12.2), (76.4, 11.6), (76.65, 11.2), (76.7, 10.9), (77.1, 10.5), (77.1, 9.5), (77.3, 8.9), (77.45, 8.2)]
gap = f.P(76.8, 10.8)
east = [[(84.4, 19.0), (83.3, 18.5)], [(82.6, 18.1), (82.0, 17.6)], [(79.8, 16.2), (78.8, 15.2)], [(79.3, 14.0), (78.9, 13.4)], [(78.7, 12.4), (78.2, 11.6)], [(78.4, 11.0), (78.2, 10.4)]]
body = india(f) + fin(f, thickline([f.P(*p) for p in ghat[:9]], '#6b4a2a', 16) + thickline([f.P(*p) for p in ghat[10:]], '#6b4a2a', 16) + thickline([f.P(*p) for p in ghat[8:11]], '#8a6a4a', 8, '1 12')
    + ''.join(thickline([f.P(*p) for p in seg], '#8a6a4a', 12) for seg in east) + f'<circle cx="{gap[0]:.0f}" cy="{gap[1]:.0f}" r="15" fill="none" stroke="{RED}" stroke-width="5"/>')
wp = f.P(73.9, 15.8)
body += thickline([(f.x - 6, wp[1]), wp], INK, 3) + T(f.x - 12, wp[1] + 7, 'Western Ghats', 's', 'end') + T(f.P(81.4, 14.6)[0], f.P(81.4, 14.6)[1], 'Eastern Ghats', 's', 'start')
body += thickline([(gap[0] - 20, gap[1] + 30), (gap[0] - 6, gap[1] + 18)], RED, 3) + T(gap[0] - 25, gap[1] + 52, 'Palakkad Gap', 's', 'end')
put('sci.planet-earth.landforms.L5', 'expl.16', body + title('The Ghats of southern India'))

# ================= soil and crops: four fields linked to places =================
f = Fmap(190, 80, 480, 67, 99, 5.5, 37.5)
def field(x, y, soil, kind):
    s = rect(x, y, 160, 108, soil, 8)
    if kind == 'cane':
        for k in range(7): s += thickline([(x + 20 + k * 20, y + 90), (x + 20 + k * 20, y + 28)], '#6aa84a', 6) + thickline([(x + 20 + k * 20, y + 40), (x + 30 + k * 20, y + 28)], '#3f8a3a', 3)
    elif kind == 'nut':
        for k in range(4): s += f'<ellipse cx="{x + 28 + k * 34}" cy="{y + 55}" rx="14" ry="10" fill="#4f9a3a" stroke="{INK}" stroke-width="3"/><ellipse cx="{x + 28 + k * 34}" cy="{y + 80}" rx="14" ry="10" fill="#4f9a3a" stroke="{INK}" stroke-width="3"/>'
    elif kind == 'wheat':
        for k in range(7): s += thickline([(x + 20 + k * 20, y + 95), (x + 20 + k * 20, y + 45)], '#c9a23a', 4) + f'<ellipse cx="{x + 20 + k * 20}" cy="{y + 36}" rx="5" ry="13" fill="#f2c94a" stroke="{INK}" stroke-width="2.5"/>'
    else:
        s += f'<path d="M{x + 85},{y + 95} L{x + 80},{y + 55} L{x + 135},{y + 55} L{x + 140},{y + 95}Z" fill="#fff" stroke="{INK}" stroke-width="3.5"/><line x1="{x + 82}" y1="{y + 60}" x2="{x + 138}" y2="{y + 60}" stroke="{INK}" stroke-width="3"/>' + thickline([(x + 20, y + 85), (x + 70, y + 85)], '#9a3f2a', 5) + thickline([(x + 20, y + 65), (x + 70, y + 65)], '#9a3f2a', 5)
    return s
cells = [(20, 80, '#8a6a5a', 'nut', 'Groundnut|sandy soil', (70.7, 21.6), 'l'), (20, 380, '#4a3a38', 'cane', 'Sugarcane|black clay', (75.5, 18.6), 'l'), (620, 80, '#a8825a', 'wheat', 'Wheat|river plain', (80.5, 27.0), 'r'), (620, 380, '#c4583a', 'lime', 'Red soil|add lime', (84.8, 21.2), 'r')]
body = india(f, {'_all': '#d7ebb8'}) + fin(f)
for x, y, soil, kind, nm_, (lo, la), side in cells:
    px, py = f.P(lo, la); ax = x + 160 if side == 'l' else x
    body += thickline([(ax, y + 54), (px, py)], INK, 3, '7 6') + pin(px, py, RED, 7) + field(x, y, soil, kind) + T(x + 80, y + 134, nm_.split('|')[0], 's') + T(x + 80, y + 160, nm_.split('|')[1], 's')
put('sci.planet-earth.soil-and-crops.L4', 'expl.12', body + title('Different soil, different crop'))

# ================= solar system: Lonar crater lake and its place =================
cx, cy = 200, 320
body = circ(cx, cy, 150, '#3f8a3a', 5) + circ(cx, cy, 112, '#7cc268', 3) + circ(cx, cy, 85, '#2f8a6a', 5)
import random
rn = random.Random(11)
for _ in range(34):
    a, r = rn.random() * 6.28, 118 + rn.random() * 28; x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#2f7a2f" stroke="{INK}" stroke-width="2"/>'
for a in (200, 255, 320):
    x, y = cx + 100 * math.cos(math.radians(a)), cy + 100 * math.sin(math.radians(a))
    body += poly([(x - 9, y + 8), (x - 6, y - 6), (x, y - 16), (x + 6, y - 6), (x + 9, y + 8)], '#f2d9a8', 3)
f = Fmap(420, 100, 380, 67, 99, 5.5, 37.5)
lo = f.P(76.51, 19.98)
body += india(f) + fin(f, pin(*lo, RED, 9)) + T(lo[0] - 14, lo[1] + 40, 'Lonar', 's', 'end')
body += T(cx, 524, 'Crater lake from above', 's') + T(cx, 560, 'low forest rim, temples on the shore', 's')
put('sci.sky.solar-system.L4', 'expl.5', body + title('Lonar crater lake, Maharashtra'))

# ================= stars: a neutron star as wide as a city =================
cx, cy, r = 400, 330, 150
body = street_grid(cx - r, cy - r, cx + r, cy + r, 50, '#dcebc4', ROAD, 12) + blocks(cx - r, cy - r, cx + r, cy + r, 50, 4)
body = f'<defs><clipPath id="cty"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs><g clip-path="url(#cty)">{body}</g>'
beam1 = poly([(cx, cy), (cx + 360, cy - 120), (cx + 360, cy - 40)], '#ffe066', 0, 'fill-opacity=".9"'); beam2 = poly([(cx, cy), (cx - 360, cy + 120), (cx - 360, cy + 40)], '#ffe066', 0, 'fill-opacity=".9"')
body = beam1 + beam2 + body + circ(cx, cy, r, '#bfe6ff', 5, 'fill-opacity=".55"')
body += T(cx, 530, 'A neutron star: a ball as wide as a city') + T(cx, 565, 'its beams sweep round like a lighthouse', 's')
put('sci.sky.stars-and-galaxies.L5', 'expl.17', body + title('A star the size of a city'))

# ================= phase map: water on Earth and Mars =================
X0, X1, Y0, Y1 = 80, 540, 90, 520
def px_(T_): return X0 + (T_ - 200) / 500 * (X1 - X0)
def py_(P): return Y1 - (math.log10(P) - 0) / 8 * (Y1 - Y0)
vap = [(273.16, 611.7), (300, 3535), (323, 12350), (348, 38600), (373.15, 101325), (423, 476000), (473, 1.555e6), (523, 3.98e6), (573, 8.58e6), (623, 16.5e6), (647.1, 22.06e6)]
sub = [(273.16, 611.7), (263, 260), (253, 103), (243, 38), (233, 12.9), (223, 3.9), (213, 1.0)]
melt = [(273.16, 611.7), (272.4, 1e7), (270.3, 1e8)]
cl = lambda ps: [(px_(t), py_(max(p, 1))) for t, p in ps]
body = rect(X0, Y0, X1 - X0, Y1 - Y0, '#f7efd6', 4, 4)
body += f'<polygon points="{pts(cl(sub[::-1]) + cl(melt[1:]) + [(px_(270.3), Y0), (X0, Y0), (X0, Y1), (px_(213), Y1)])}" fill="#cfe8f5" stroke="none"/>'
liq = cl(melt[::-1]) + cl(vap[1:]) + [(px_(647.1), Y0), (px_(270.3), Y0)]
body += f'<polygon points="{pts(liq)}" fill="#9fcdf0" stroke="none"/>'
gas = cl(sub[::-1][1:]) + cl(vap) + [(X1, py_(22.06e6)), (X1, Y1), (px_(213), Y1)]
body += f'<polygon points="{pts([(px_(213), Y1)] + cl(sub[::-1][1:]) + cl(vap[0:]) + [(px_(647.1), py_(22.06e6)), (X1, py_(22.06e6)), (X1, Y1)])}" fill="#f3e3b0" stroke="none"/>'
body += thickline(cl(sub), INK, 4) + thickline(cl(vap), INK, 4) + thickline(cl(melt), INK, 4)
body += f'<rect x="{X0}" y="{py_(1e5) - 14:.0f}" width="{X1 - X0}" height="28" fill="{BLUE}" fill-opacity=".45" stroke="{BLUE}" stroke-width="3"/>'
body += f'<rect x="{X0}" y="{py_(1100):.0f}" width="{X1 - X0}" height="{py_(650) - py_(1100):.0f}" fill="{RED}" fill-opacity=".5" stroke="{RED}" stroke-width="3"/>'
body += pin(px_(273.16), py_(611.7), INK, 7) + T(X0 + 90, py_(1e5) - 22, 'Earth: sea level', 's', 'start') + T(X0 + 10, py_(1100) - 12, 'Mars', 's', 'start')
body += T(px_(230), py_(3e6), 'Ice') + T(px_(420), py_(1e7), 'Water') + T(px_(520), py_(40), 'Vapour') + T(X0 - 2, Y0 - 12, 'Pressure ↑', 's', 'start') + T(px_(273.16), Y1 + 26, '0°C', 's') + T(px_(373.15), Y1 + 26, '100°C', 's') + T(X1, Y1 + 58, 'Temperature →', 's', 'end') + T(px_(273.16) + 30, py_(611.7) + 38, 'triple point', 's', 'start')
# cup of ice on a red plain
body += rect(580, 380, 200, 140, '#c4583a', 6) + f'<polygon points="640,420 720,420 710,490 650,490" fill="#e8f4fb" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + rect(646, 396, 28, 26, '#ffffff', 4) + rect(680, 398, 30, 24, '#ffffff', 4)
body += T(680, 336, 'Ice in a cup', 's') + T(680, 362, 'on a red plain', 's')
put('sci.states.phase-maps.L5', 'expl.13', body + title('Water on Earth and on Mars'))

# ================= neutrino through a globe =================
g = Globe(400, 320, 190, 18, 75)
body = g.full(g.lat(0, col=W, w=3)) + thickline([(110, 150), (690, 500)], YEL, 4, '3 14') + circ(110, 150, 9, YEL, 3) + circ(690, 500, 9, YEL, 3)
body += f'<path d="M110,150 L690,500" stroke="#f2a516" stroke-width="3" stroke-dasharray="5 11" fill="none"/>'
put('sci.the-very-small.antimatter.L5', 'term.28', body + T(150, 120, 'A neutrino', 's') + T(400, 585, 'goes straight through the whole Earth', 's') + title('Passing through without stopping'))

# ================= water story: a street plan, black bars around a pump =================
body = f'<rect x="30" y="70" width="740" height="490" fill="#efe4c8"/>'
rd = [(30, 160, 770, 160, 22), (30, 310, 770, 310, 30), (30, 460, 770, 460, 22), (150, 70, 150, 570, 22), (330, 70, 330, 570, 22), (520, 70, 520, 570, 30), (680, 70, 680, 570, 22), (180, 70, 330, 310, 14), (520, 310, 700, 560, 14)]
for x1, y1, x2, y2, w in rd: body += thickline([(x1, y1), (x2, y2)], '#fffaf0', w)
import random
rn = random.Random(3)
for x0, x1 in ((40, 140), (164, 318), (344, 508), (534, 668), (692, 760)):
    for y0, y1 in ((82, 148), (174, 296), (326, 448), (474, 560)):
        if rn.random() < .93: body += f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#d9c9a0" stroke="#bfae80" stroke-width="2"/>'
px, py = 430, 310
body += circ(px, py, 14, '#4aa3df', 4) + T(px + 26, py - 22, 'Pump', 't', 'start')
bars = [(-60, -5, 0), (-48, 12, 0), (-30, -3, 0), (-14, 14, 0), (14, -18, 0), (30, 12, 0), (48, -4, 0), (62, 12, 0), (80, -3, 0), (-80, 3, 0), (-100, 12, 0), (100, 4, 0), (-8, 34, 0), (20, 34, 0), (-30, -26, 0), (-70, -20, 0), (44, 36, 0), (6, -40, 0), (-8, -60, 0), (28, -56, 0), (-130, 3, 0), (130, 6, 0)]
for dx, dy, _ in bars: body += f'<rect x="{px + dx - 4}" y="{py + dy - 8}" width="8" height="16" fill="#1f2440" stroke="{INK}" stroke-width="1.5"/>'
put('sci.water.water-sources-and-uses.L3', 'story.6', body + title('Where the cholera cases clustered') + T(400, 592, 'A schematic street plan, not the exact map', 's'))

# ================= climate: a hotter globe with more heat leaving =================
def wavy(x0, y0, x1, y1, col, w=5, amp=9):
    n = 14; dx, dy = x1 - x0, y1 - y0; Ln = math.hypot(dx, dy); nx, ny = -dy / Ln, dx / Ln
    ps = [(x0 + dx * k / n + nx * amp * math.sin(k * 1.4), y0 + dy * k / n + ny * amp * math.sin(k * 1.4)) for k in range(n + 1)]
    return arrowl(ps, col, w)
def hot_globe(cx, cy, R, hot, narrows):
    g = Globe(cx, cy, R, 18, 80)
    s = g.full(''.join(g.lat(la, col=W, w=2) for la in (-30, 30)))
    if hot: s += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{RED}" fill-opacity=".33"/>'
    for k in range(narrows):
        a = math.radians((-125, -60, 125, -90, 90, 60, -150)[k] if hot else (-125, -60, 125)[k])
        s += wavy(cx + (R + 6) * math.cos(a), cy + (R + 6) * math.sin(a), cx + (R + 70) * math.cos(a), cy + (R + 70) * math.sin(a), ORG if not hot else RED, 5)
    return s
U = 'sci.weather.climate-science.L5'
body = hot_globe(165, 330, 85, False, 3) + hot_globe(635, 330, 85, True, 7)
body += arrowl([(275, 330), (525, 330)], INK, 6) + T(400, 300, 'until in and out', 's') + T(400, 372, 'match again', 's') + T(165, 510, 'Heat out: a little') + T(635, 510, 'Heat out: a lot')
put(U, 'expl.8', body + title('A warmer Earth sends out more heat'))

# ================= forecasting: warm Pacific and the Indian monsoon =================
f = Flat(40, 64, 720, 280, 110, 290, -35, 35, shift=True)
land = ''.join(f'<path d="{f.path(r)}"/>' for r in L.LAND_RINGS if not (min(p[1] for p in r) < -60))
base = (f'<defs><clipPath id="pac"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{OCEAN}"/>'
        f'<g clip-path="url(#pac)"><g fill="{LAND}" stroke="{L.COAST}" stroke-width="1.2" fill-rule="evenodd">' + ''.join(f'<path d="{f.path(r)}"/>' for r in L.LAND_RINGS if not (min(p[1] for p in r) < -60)) + '</g>')
warm = [(165, 0), (185, 8), (215, 10), (250, 9), (275, 5), (281, 0), (275, -5), (250, -9), (215, -10), (185, -8)]
base += f'<polygon points="{pts([f.P(*p) for p in warm])}" fill="{RED}" fill-opacity=".62" stroke="{RED}" stroke-width="3"/>'
base += f'</g><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="none" stroke="{INK}" stroke-width="4"/>'
w0 = f.P(222, 0)
body = base + T(w0[0], w0[1] - 62, 'warm Pacific = El Niño') + thickline([(w0[0], w0[1] - 50), (w0[0], w0[1] - 12)], INK, 3)
# desk with a monitor showing India and the monsoon arrow
body += rect(210, 520, 380, 30, '#c9a36a', 6) + rect(250, 550, 20, 40, '#a77d44', 3) + rect(530, 550, 20, 40, '#a77d44', 3)
body += rect(300, 372, 200, 140, '#2a3550', 8) + rect(396, 512, 8, 8, '#8c93a6', 2)
fi = Fmap(400 - 52, 380, 124, 67, 99, 5.5, 37.5)
sc = india(fi, {'_all': '#d7ebb8'}) + fin(fi, parrow(fi, [(66, 7), (70, 11), (73, 15)], BLUE, 6))
body += sc + T(590, 450, 'India', 's', 'start') + T(590, 480, 'monsoon', 's', 'start') + T(210, 450, 'Forecaster', 's', 'end') + T(210, 480, 'desk', 's', 'end')
put('sci.weather.forecasting.L5', 'term.34', body + title('A warm Pacific, India\'s monsoon'))

# ================= wind and air: the monsoon on the west coast =================
f = Fmap(190, 66, 500, 68.0, 80.5, 7.5, 22.5)
ghat = [(73.6, 21.0), (73.3, 19.5), (73.7, 17.9), (74.1, 16.0), (74.5, 14.8), (75.2, 13.2), (75.7, 12.2), (76.4, 11.6), (76.7, 10.9), (77.1, 10.5), (77.1, 9.5), (77.3, 8.9), (77.45, 8.2)]
def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40,12 C-58,12 -58,-12 -36,-12 C-34,-34 0,-38 8,-18 C26,-30 52,-14 40,6 C54,12 48,12 40,12Z" fill="#8c93a6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            + ''.join(f'<line x1="{dx}" y1="22" x2="{dx - 6}" y2="38" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for dx in (-28, -10, 8, 26)) + '</g>')
towns = [('Kerala', 76.27, 9.93, 'Kochi'), ('Karnataka', 74.85, 12.87, 'Mangaluru'), ('Mumbai', 72.83, 18.96, 'Mumbai')]
body = india(f, {'_all': '#d7ebb8'}) + fin(f, thickline([f.P(*p) for p in ghat], '#6b4a2a', 14) + ''.join(pin(*f.P(lo, la), INK, 7) for _, lo, la, _ in towns))
a0, a1 = f.P(69.2, 8.2), f.P(73.6, 12.0)
body += arrowl([a0, a1], BLUE, 16)
for nm_, lo, la, _ in towns:
    p = f.P(lo, la); body += T(p[0] - 18, p[1] + 8, nm_, 's', 'end') + cloud(p[0] - 70, p[1] - 40, .8)
gp = f.P(75.5, 14.8)
body += T(f.P(75.0, 17.4)[0], f.P(75.0, 17.4)[1], 'Western Ghats', 's', 'start') + T(f.P(69.5, 8.2)[0] + 20, f.P(69.5, 8.2)[1] + 50, 'Wind from the south-west', 's', 'start')
put('sci.weather.wind-and-air.L5', 'term.24', body + title('The monsoon meets the Ghats'))

# ================= small animal pictures (flat side views) for the maps =================
def limb(ps, w, col): return thickline(ps, INK, w + 6) + thickline(ps, col, w)
def cheetah(col='#e8b84a', spot='#5b3a1a'):
    s = limb([(-42, -4), (-80, -22), (-96, -6)], 9, col)                                   # tail
    s += ''.join(limb(p, 9, col) for p in ([(30, 8), (38, 44)], [(20, 8), (12, 44)], [(-30, 8), (-42, 42)], [(-20, 8), (-8, 44)]))
    s += f'<ellipse cx="0" cy="-2" rx="46" ry="17" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    s += f'<polygon points="28,-10 46,-30 58,-22 44,-4" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<ellipse cx="56" cy="-26" rx="14" ry="9" fill="{col}" stroke="{INK}" stroke-width="4"/><polygon points="48,-33 50,-42 56,-34" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{spot}"/>' for x, y in ((-30, -8), (-18, 2), (-6, -10), (6, 0), (18, -9), (-38, 3), (-24, -14), (10, -14), (28, 0), (-8, 8), (54, -27)))
    return s
def tahr():
    col = '#8a6a4a'
    s = ''.join(limb(p, 9, col) for p in ([(24, 8), (26, 42)], [(14, 8), (10, 42)], [(-26, 8), (-30, 42)], [(-16, 8), (-12, 42)]))
    s += f'<ellipse cx="0" cy="-2" rx="38" ry="19" fill="{col}" stroke="{INK}" stroke-width="4"/><polygon points="24,-10 40,-34 54,-26 38,0" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<ellipse cx="52" cy="-30" rx="12" ry="8" fill="{col}" stroke="{INK}" stroke-width="4" transform="rotate(20 52 -30)"/>' + limb([(42, -36), (36, -52), (28, -50)], 4, '#3a3028')
    s += limb([(-36, -6), (-46, 0)], 5, col)
    return s
def lion():
    col, mane = '#e0b060', '#7a4a22'
    s = limb([(-40, -2), (-74, -14), (-82, 4)], 6, col) + f'<circle cx="-84" cy="6" r="7" fill="{mane}" stroke="{INK}" stroke-width="3"/>'
    s += ''.join(limb(p, 10, col) for p in ([(26, 8), (30, 44)], [(14, 8), (10, 44)], [(-28, 8), (-32, 44)], [(-16, 8), (-12, 44)]))
    s += f'<ellipse cx="-4" cy="-2" rx="42" ry="19" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    s += f'<circle cx="46" cy="-16" r="26" fill="{mane}" stroke="{INK}" stroke-width="4"/><ellipse cx="58" cy="-10" rx="13" ry="11" fill="{col}" stroke="{INK}" stroke-width="3.5"/>'
    return s
def hornbill():
    s = thickline([(-70, 44), (60, 44)], '#7a5230', 7)
    s += f'<polygon points="-30,10 -92,38 -80,46 -20,26" fill="#2f3a4a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<ellipse cx="0" cy="0" rx="38" ry="25" fill="#3b4a5a" stroke="{INK}" stroke-width="4" transform="rotate(-15)"/><circle cx="40" cy="-24" r="14" fill="#3b4a5a" stroke="{INK}" stroke-width="4"/>'
    s += f'<path d="M50,-32 C86,-36 96,-14 84,0 C72,-8 56,-12 50,-18Z" fill="#f2b230" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M52,-34 C62,-48 80,-44 84,-34" fill="#e8593b" stroke="{INK}" stroke-width="3"/>'
    s += thickline([(-6, 22), (-6, 44)], INK, 4) + thickline([(10, 22), (10, 44)], INK, 4)
    return s
def sangai():
    col = '#9a6a3a'
    s = ''.join(limb(p, 8, col) for p in ([(24, 8), (28, 44)], [(14, 8), (12, 44)], [(-28, 8), (-32, 44)], [(-16, 8), (-12, 44)]))
    s += f'<ellipse cx="0" cy="-2" rx="40" ry="18" fill="{col}" stroke="{INK}" stroke-width="4"/><polygon points="26,-10 40,-36 54,-30 40,0" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<ellipse cx="54" cy="-34" rx="12" ry="8" fill="{col}" stroke="{INK}" stroke-width="4" transform="rotate(20 54 -34)"/>'
    s += limb([(44, -40), (36, -62), (46, -86), (64, -92), (72, -80)], 4, '#e8dcc0') + limb([(40, -50), (58, -56), (64, -50)], 3.5, '#e8dcc0')
    s += limb([(-38, -8), (-46, -2)], 5, col)
    return s
def wild_ass():
    col = '#d8c39a'
    s = limb([(-38, -4), (-48, 20)], 5, '#8a7a5a')
    s += ''.join(limb(p, 9, col) for p in ([(24, 8), (28, 44)], [(14, 8), (10, 44)], [(-26, 8), (-30, 44)], [(-14, 8), (-10, 44)]))
    s += f'<ellipse cx="0" cy="-2" rx="40" ry="19" fill="{col}" stroke="{INK}" stroke-width="4"/><polygon points="24,-10 36,-38 52,-32 40,-2" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<ellipse cx="52" cy="-32" rx="15" ry="9" fill="{col}" stroke="{INK}" stroke-width="4" transform="rotate(25 52 -32)"/>'
    s += f'<polygon points="32,-36 30,-56 40,-40" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><polygon points="40,-38 42,-58 48,-40" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    s += thickline([(-24, -20), (24, -20)], '#8a7a5a', 5)
    return s
def purple_frog():
    col = '#8a4fb3'
    s = limb([(-28, 10), (-52, 24), (-34, 42), (-10, 40)], 9, col) + limb([(18, 14), (28, 36), (40, 40)], 7, col)
    s += f'<ellipse cx="0" cy="0" rx="46" ry="30" fill="{col}" stroke="{INK}" stroke-width="4"/><ellipse cx="38" cy="-4" rx="14" ry="12" fill="#b58ad4" stroke="{INK}" stroke-width="4"/>'
    s += f'<circle cx="30" cy="-18" r="5" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>'
    return s
def neelakurinji():
    s = thickline([(0, 44), (0, -28)], '#3f8a3a', 6) + limb([(0, 20), (-26, 6)], 4, '#5fae4a') + limb([(0, 30), (26, 14)], 4, '#5fae4a')
    for x, y in ((0, -34), (-12, -18), (12, -18), (-6, -2), (8, -2), (-18, -6), (18, -6)):
        s += f'<path d="M{x - 8},{y - 4} C{x - 8},{y + 12} {x + 8},{y + 12} {x + 8},{y - 4} C{x + 8},{y - 12} {x - 8},{y - 12} {x - 8},{y - 4}Z" fill="#8a7ad4" stroke="{INK}" stroke-width="3"/>'
    return s
def badge(x, y, art, name, sc=.56, r=44):
    return circ(x, y, r, CREAM, 4) + f'<g transform="translate({x} {y + 4}) scale({sc})">{art}</g>' + T(x, y + r + 24, name, 's')
def link(f, lo, la, x, y, r=44):
    p = f.P(lo, la); a = math.atan2(p[1] - y, p[0] - x)
    return thickline([(x + r * math.cos(a), y + r * math.sin(a)), p], INK, 3, '7 6') + pin(*p, RED, 7)

f = centred(430, 67, 99, 5.5, 37.5, 90)
slots = [('Lion', lion, 70.8, 21.1, 100, 105), ('Nilgiri tahr', tahr, 76.7, 11.4, 100, 230), ('Neelakurinji', neelakurinji, 77.05, 10.2, 100, 355), ('Purple frog', purple_frog, 77.0, 9.0, 100, 480),
         ('Sangai', sangai, 93.8, 24.5, 700, 150), ('Narcondam hornbill', hornbill, 94.27, 13.43, 700, 340)]
body = india(f) + fin(f)
body += ''.join(link(f, lo, la, x, y) for _, _, lo, la, x, y in slots) + ''.join(badge(x, y, fn(), nm) for nm, fn, lo, la, x, y in slots)
put('sci.ecology.biodiversity.L5', 'expl.1', body + title('Each lives in one place only'))

f = centred(430, 67, 99, 5.5, 37.5, 90)
slots = [('Wild ass', wild_ass, 70.7, 23.6, 100, 160), ('Mountain goat', tahr, 76.7, 11.4, 100, 400), ('Sangai deer', sangai, 93.8, 24.5, 700, 190), ('Hornbill', hornbill, 94.27, 13.43, 700, 410)]
body = india(f) + fin(f) + ''.join(link(f, lo, la, x, y) for _, _, lo, la, x, y in slots) + ''.join(badge(x, y, fn(), nm) for nm, fn, lo, la, x, y in slots)
put('sci.habitats.lands-and-lives.L5', 'expl.12', body + title('Special places, special lives'))

fi = Fmap(50, 150, 340, 67, 99, 5.5, 37.5)
rings = [r for fe in M.CN if fe['properties']['ADM0_A3'] == 'IND' for r in rings_of(fe['geometry'])]
fa = Flat(430, 150, 340, 350, -20, 52, -36, 38)
cx_i = fi.P(78, 21); cx_a = fa.P(20, 2)
body = india(fi, {'_all': '#d7ebb8'}) + fin(fi, f'<g opacity=".35" transform="translate({cx_i[0]:.0f} {cx_i[1]:.0f}) scale(1.3)">{cheetah()}</g>')
body += fa.base(land='#d7ebb8') + fa.end(f'<g transform="translate({cx_a[0]:.0f} {cx_a[1]:.0f}) scale(1.4)">{cheetah()}</g>')
body += T(220, 540, 'India: gone', 's') + T(600, 540, 'Africa: still here', 's')
put('sci.evolution.fossils-and-extinction.L5', 'term.15', body + title('Gone from India, living in Africa'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn MAPS, globes, skies and plans (batch h471): clear, simple, true pictures for Science units. Real places come
from Natural Earth (public domain; India and its neighbours from India's own point of view); everything else is a flat
diagram or a made-up schematic plan (not a real place).
python3 app/build/drawings_py/map_h471.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import (Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, mark, label, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT)
from map_h443 import GREEN, TAN, SAND, BROWN, W, Fmap, centred, india, region, pathd, clock, smooth, path_ll, ell
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, WATER, GREY, LGREY = '#fff6e0', '#7fb7e6', '#9aa0b4', '#d9dce6'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def tri(x, y, w, h, fill, sw=3): return poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)], fill, sw)
def ball(x, y, r, fill, sw=4, sh='#00000026'):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/><path d="M{x},{y-r} A{r},{r} 0 0 1 {x},{y+r} A{r*.62:.1f},{r} 0 0 0 {x},{y-r}Z" fill="{sh}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="{sw}"/>')
def sun(x, y, r=36):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+24):.0f}" y2="{y+math.sin(a)*(r+24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')
def ship(x, y, s=1, sails=2):
    """old wooden sailing ship, hull bottom centred at (x, y)"""
    b = poly([(-70, -34), (70, -34), (52, 0), (-52, 0)], '#a0693a') + f'<line x1="-60" y1="-20" x2="60" y2="-20" stroke="{INK}" stroke-width="3"/>'
    b += poly([(70, -34), (92, -52), (70, -44)], '#a0693a', 3)
    for i in range(sails):
        mx = -26 + i * 52
        b += f'<line x1="{mx}" y1="-34" x2="{mx}" y2="-150" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        b += f'<path d="M{mx-34},{-132} Q{mx},{-118} {mx+34},{-132} L{mx+38},{-60} Q{mx},{-46} {mx-38},{-60}Z" fill="#fffaf0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    b += poly([(-26, -150), (-26, -168), (-6, -159)], RED, 3)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def waves(x0, x1, y, col='#ffffff', n=None):
    d = ''
    x = x0
    while x < x1: d += f'M{x},{y} q10,-9 20,0 t20,0 '; x += 56
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
def frog(x, y, s=1):
    b = (f'<ellipse cx="0" cy="0" rx="17" ry="12" fill="#5fae4a" stroke="{INK}" stroke-width="3.5"/><circle cx="-8" cy="-12" r="6" fill="#5fae4a" stroke="{INK}" stroke-width="3"/>'
         f'<circle cx="8" cy="-12" r="6" fill="#5fae4a" stroke="{INK}" stroke-width="3"/><circle cx="-8" cy="-12" r="2" fill="{INK}"/><circle cx="8" cy="-12" r="2" fill="{INK}"/>'
         f'<path d="M-15,6 L-27,14 L-18,14 M15,6 L27,14 L18,14" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def card(s): return f'<rect x="200" y="14" width="400" height="44" rx="10" fill="{CREAM}"/>' if s else ''
def title(s): return T(400, 42, s, 't')
def dipfig(cx, cy, R, numbers=None, lats=(-60, -30, 0, 30, 60)):
    """Cross-section of the Earth with a bar magnet inside. At each latitude on the right a ground card and the field arrow:
    tan(dip) = 2 tan(latitude), strength about 30 (equator) to 60 (poles) microtesla."""
    b = circ(cx, cy, R, '#9fd0ee') + T(cx, cy - R + 36, 'North Pole', 's') + T(cx, cy + R - 18, 'South Pole', 's')
    for la in list(lats) + [90, -90]:
        a = math.radians(la); n = (math.cos(a), -math.sin(a)); t = (-math.sin(a), -math.cos(a))
        P = (cx + R * n[0], cy + R * n[1])
        I = math.atan(2 * math.tan(a)) if abs(la) < 90 else math.copysign(math.pi / 2, la)
        v = (math.cos(I) * t[0] - math.sin(I) * n[0], math.cos(I) * t[1] - math.sin(I) * n[1])
        if la == 90: v = (0, 1)
        if la == -90: v = (0, 1)
        # ground card
        c = (P[0] + n[0] * 4, P[1] + n[1] * 4)
        b += thickline([(c[0] - t[0] * 40, c[1] - t[1] * 40), (c[0] + t[0] * 40, c[1] + t[1] * 40)], '#ffffff', 7) + thickline([(c[0] - t[0] * 40, c[1] - t[1] * 40), (c[0] + t[0] * 40, c[1] + t[1] * 40)], INK, 2.5)
        m = (P[0] + n[0] * 38, P[1] + n[1] * 38)
        b += arrowl([(m[0] - v[0] * 30, m[1] - v[1] * 30), (m[0] + v[0] * 30, m[1] + v[1] * 30)], '#d7263d', 7)
        if numbers and la in numbers:
            b += T(m[0] + 36, m[1] + 8, numbers[la], 't', 'start') if abs(la) == 90 else T(P[0] + n[0] * 82 + 4, P[1] + n[1] * 82 + 8, numbers[la], 't', 'start')
    return b
# ============ migration: the field tilts steeper towards the poles ============
U = 'sci.animal-behaviour.migration.L5'
put(U, 'term.31', dipfig(300, 320, 200) + T(400, 40, 'Earth\'s magnetic field arrow tilts more towards the poles', 's')
    + T(560, 345, 'level at the Equator', 's', 'start') + T(500, 150, 'steep near the pole', 's', 'start'))

# ============ vertebrate groups: India drifted as an island ============
U = 'sci.animals.vertebrate-groups.L5'
f = Fmap(170, 50, 470, 25, 105, -50, 40)
shift = lambda r, dl, da: [(x + dl, y + da) for x, y in r]
# long-ago India drawn as today's outline moved 45 degrees of latitude south and 12 west (schematic, not a dated reconstruction);
# Seychelles piece drawn beside India's west coast (today Seychelles is near 55E, 5S)
DL, DA = -12, -45
ind_old = [shift(r, DL, DA) for r in M.IND_RINGS]
body = region(f, '#e9e3c8') + f'<g fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="3 8" stroke-linecap="round" fill-rule="evenodd">{pathd(f, M.IND_RINGS)}</g>'
body += f'<g fill="{ORG}" fill-opacity=".9" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" fill-rule="evenodd">{pathd(f, ind_old)}</g>'
body += ell(f, 56, -29, 3.2, 2, '#c9a0dc', .95)
c0, c1 = f.P(79 + DL, 22 + DA + 8), f.P(79, 22 - 10)
body += f.end(arrowl([c0, c1], INK, 5, '3 11'))
fx, fy = f.P(78 + DL, 19 + DA); sx, sy = f.P(56, -29)
body += frog(fx, fy, 1.3) + frog(sx - 4, sy - 6, 1.0)
body += thickline([(fx + 20, fy + 10), (640, 400)], INK, 2.5) + T(640, 412, 'India, an island', 's', 'start') + thickline([(sx - 14, sy + 4), (150, 470)], INK, 2.5) + T(10, 492, 'Seychelles piece', 's', 'start')
mx, my = f.P(47, -19)
body += thickline([(mx - 8, my), (150, 360)], INK, 2.5) + T(150, 352, 'Madagascar', 's', 'end') + T(*f.P(33, 8), 'Africa', 's') + T(*f.P(95, 33), 'Asia', 's')
body += T(f.P(86, 4)[0], f.P(86, 4)[1] + 40, 'India today', 's')
put(U, 'expl.13', body + T(400, 38, 'Long ago: India an island, moving north', 't') )
# ============ day and night: dawn line seen from above the North Pole ============
U = 'sci.day-night-seasons.day-and-night.L4'
cx, cy, R = 400, 320, 200
g = Globe(cx, cy, R, 90, 0)
night = f'<rect x="{cx-R}" y="{cy-R}" width="{R}" height="{2*R}" fill="{NIGHT}" fill-opacity=".55"/>'
glow = thickline([(cx, cy), (cx, cy + R)], '#ffd84a', 14, extra='opacity=".6"') + thickline([(cx, cy), (cx, cy + R)], '#ffffff', 4)
body = g.full(night + g.lat(60, col=W, w=1.5) + g.lat(30, col=W, w=1.5) + glow) + sun(735, cy, 32)
for a in (128, 112, 98, 84, 70, 56):   # houses along a ring: the ones on the sunny side are already lit
    x = cx + R * .68 * math.cos(math.radians(a)); y = cy + R * .68 * math.sin(math.radians(a))
    body += rect(x - 15, y - 12, 30, 26, '#fffaf0', 3) + rect(x - 6, y - 5, 12, 12, '#ffd84a' if x > cx else '#5b6390', 2.5) + poly([(x - 18, y - 12), (x, y - 28), (x + 18, y - 12)], '#c0584a', 3)
body += T(cx + 16, cy + R + 36, 'dawn line', 's', 'start') + T(cx - 100, cy - R - 12, 'night', 's') + T(cx + 100, cy - R - 12, 'day', 's')
body += f'<path d="M{cx-R-34},{cy-20} A{R+34},{R+34} 0 0 0 {cx-80},{cy+R+30}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + f'<polygon points="{pts([(cx-66, cy+R+34),(cx-88, cy+R+18),(cx-88, cy+R+46)])}" fill="{INK}"/>' + T(cx - R - 20, cy + 150, 'Earth turns', 's', 'end')
put(U, 'roots.0', body + T(400, 40, 'Dawn reaches each house a little later', 't'))

# ============ time zones: ship at noon, home watch says 1 ============
U = 'sci.day-night-seasons.time-zones.L5'
body = f'<rect x="0" y="340" width="440" height="260" fill="#9fd0ee"/>' + waves(10, 440, 420) + waves(40, 440, 520) + ship(190, 400, 1.15, 2)
body += sun(130, 110, 40) + T(130, 190, 'Sun highest here', 's') + clock(350, 170, 52, 1, 0) + T(350, 250, 'home watch', 's')
gx, gy, gr = 620, 350, 150
ge = Globe(gx, gy, gr, 90, 0)
ah = -62; ash = ah + 15   # screen angles (y down); west is clockwise seen from above the North Pole
H = (gx + gr * math.cos(math.radians(ah)), gy + gr * math.sin(math.radians(ah))); S = (gx + gr * math.cos(math.radians(ash)), gy + gr * math.sin(math.radians(ash)))
wedge = f'<path d="M{gx},{gy} L{H[0]:.1f},{H[1]:.1f} A{gr},{gr} 0 0 1 {S[0]:.1f},{S[1]:.1f}Z" fill="{YEL}" fill-opacity=".9" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
body += ge.full(ge.lat(30, col=W, w=1.5) + ge.lat(60, col=W, w=1.5) + wedge) + pin(*H, RED, 8) + pin(*S, '#2a9d8f', 8)
mid = math.radians(ah + 7.5)
body += T(gx + (gr + 44) * math.cos(mid) + 10, gy + (gr + 44) * math.sin(mid) - 4, '15°', 't') + T(H[0] - 16, H[1] - 10, 'home', 's', 'end') + T(S[0] + 26, S[1] + 32, 'ship', 's', 'start')
body += T(gx, gy + gr + 36, 'Earth from above the North Pole', 's')
put(U, 'expl.10', body + T(400, 40, 'One hour of time is 15 degrees of travel', 't'))

# ============ biodiversity: four rich regions of India ============
U = 'sci.ecology.biodiversity.L5'
f = Fmap(290, 60, 480, 67, 99, 5.5, 37.5)
NE = '#e8c86a'; ISL = '#e07a9b'; GHT = '#2e8b57'; DEL = '#4aa3df'
fills = {'_all': '#d7ebb8', 'Andaman and Nicobar': ISL}
for n in ('Arunachal Pradesh', 'Nagaland', 'Manipur', 'Mizoram', 'Meghalaya', 'Tripura', 'Sikkim'): fills[n] = NE
ghats = [(73.6, 20.8), (73.4, 18.0), (73.8, 15.5), (74.8, 13.0), (75.7, 11.5), (77.0, 10.0), (77.4, 8.4)]   # Western Ghats, near the west coast
ip = f.P(92.9, 11.2)
body = india(f, fills) + f.end(thickline(path_ll(f, smooth(ghats)), GHT, 11) + ell(f, 89.0, 21.9, 1.5, .75, DEL, .9)
                                 + f'<circle cx="{ip[0]:.1f}" cy="{ip[1]:.1f}" r="26" fill="none" stroke="{ISL}" stroke-width="4"/>')
sw = lambda y, col, name: circ(40, y, 14, col, 3) + T(66, y + 8, name, 's', 'start')
body += sw(400, GHT, 'Western Ghats') + sw(450, DEL, 'Sundarbans delta') + sw(500, NE, 'North-east hills') + sw(550, ISL, 'Island chain')
put(U, 'expl.3', body + T(400, 38, 'Four regions rich in life', 't'))
# ============ energy: a made-up plan, not a real place ============
U = 'sci.energy.energy-around-us.L5'
def pylon(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-12,0 L0,-44 L12,0 M-7,-18 L7,-18 M-9,-9 L9,-9 M-20,-36 L20,-36 M0,-44 L0,-52" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
def wires(a, b, n=3):
    ps = [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
    return ''.join(pylon(x, y) for x, y in ps) + thickline([(x, y - 36) for x, y in ps], INK, 2.5)
body = f'<rect x="0" y="470" width="800" height="130" fill="#cfe5b0"/>'
# coal power station (top left)
body += rect(40, 160, 110, 60, '#c9ccd6', 4) + rect(60, 120, 22, 40, '#a8adbd', 4) + rect(104, 130, 22, 30, '#a8adbd', 4)
body += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r*1.4}" ry="{r}" fill="#e7e9f0" stroke="{INK}" stroke-width="3"/>' for x, y, r in ((74, 100, 12), (92, 78, 16), (116, 62, 20))) + T(95, 262, 'Coal power station', 's').replace('y="262"', 'y="262"')
# dam (middle left)
body += f'<rect x="30" y="330" width="130" height="90" fill="{WATER}"/>' + waves(34, 150, 365, '#ffffff') + poly([(160, 320), (200, 320), (210, 440), (150, 440)], '#b9b2a2', 4) + f'<rect x="200" y="410" width="90" height="30" fill="{WATER}"/>' + T(120, 470, 'Dam', 's')
# solar field (bottom left)
for i in range(4):
    for j in range(2):
        x = 50 + i * 62; y = 510 + j * 40
        body += poly([(x, y + 22), (x + 12, y), (x + 62, y), (x + 50, y + 22)], '#3a5ba0', 3)
body += T(330, 560, 'Solar panels', 's')
# town (right)
def house(x, y, w=44, col='#fffaf0', roof='#c0584a'): return rect(x, y - 30, w, 30, col, 3) + poly([(x - 5, y - 30), (x + w / 2, y - 56), (x + w + 5, y - 30)], roof, 3) + rect(x + w / 2 - 6, y - 18, 12, 18, '#a0693a', 2)
body += f'<rect x="470" y="200" width="320" height="260" rx="16" fill="#efe7cf" stroke="{INK}" stroke-width="3"/>'
body += house(490, 290) + house(550, 290) + house(490, 380) + house(550, 380, 44, '#fffaf0', '#4aa3df')
body += rect(630, 235, 120, 70, '#fffaf0', 4) + poly([(622, 235), (690, 205), (758, 235)], '#c0584a', 4) + rect(682, 248, 16, 44, RED, 2) + rect(672, 260, 36, 16, RED, 2) + T(690, 330, 'Hospital', 's')
# train
body += rect(620, 400, 36, 34, '#4aa3df', 3) + rect(660, 400, 36, 34, '#f6c744', 3) + rect(700, 400, 36, 34, '#4aa3df', 3) + ''.join(circ(x, 438, 6, INK, 2) for x in (632, 646, 672, 686, 712, 726)) + thickline([(600, 446), (780, 446)], INK, 4) + T(670, 480, 'Train', 's')
body += T(555, 190, 'Town', 't')
# lines of pylons
body += wires((150, 230), (470, 290), 4) + wires((290, 430), (470, 360), 3) + wires((300, 520), (470, 430), 3)
put(U, 'expl.12', body + T(400, 40, 'Power travels along pylon lines to the town', 't'))
# ============ human origins: oldest Homo sapiens fossils in Africa ============
U = 'sci.evolution.human-origins.L4'
f = Fmap(30, 60, 500, -20, 52, -37, 38)
body = region(f, '#e9e3c8', OCEAN)
# the Sahara (about 16 to 30 N) and the rainforest belt round the Congo basin (about 6 N to 5 S, 10 to 30 E), drawn as simple bands
sa = f.P(-17, 29), f.P(35, 16)
body += f'<rect x="{f.P(-17,30)[0]:.0f}" y="{f.P(-17,30)[1]:.0f}" width="{f.P(35,30)[0]-f.P(-17,30)[0]:.0f}" height="{f.P(-17,16)[1]-f.P(-17,30)[1]:.0f}" fill="#f2d98a" fill-opacity=".8"/>'
body += f'<rect x="{f.P(9,6)[0]:.0f}" y="{f.P(9,6)[1]:.0f}" width="{f.P(30,6)[0]-f.P(9,6)[0]:.0f}" height="{f.P(9,-5)[1]-f.P(9,6)[1]:.0f}" fill="#5fae4a" fill-opacity=".6"/>'
pts3 = {'Morocco': (-8.9, 31.9, 'about 300,000 years'), 'Ethiopia': (35.9, 5.4, 'about 230,000 years'), 'South Africa': (24.4, -34.1, 'about 100,000 years')}   # Jebel Irhoud, Omo Kibish, Klasies River
def skull(x, y):
    return (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="-4" rx="22" ry="20" fill="#fffaf0" stroke="{INK}" stroke-width="3.5"/><rect x="-12" y="8" width="24" height="12" rx="4" fill="#fffaf0" stroke="{INK}" stroke-width="3.5"/>'
            f'<ellipse cx="-8" cy="-2" rx="5" ry="6" fill="{INK}"/><ellipse cx="8" cy="-2" rx="5" ry="6" fill="{INK}"/><path d="M-5,10 v8 M0,10 v8 M5,10 v8" stroke="{INK}" stroke-width="2.5"/></g>')
ordr = ['Morocco', 'Ethiopia', 'South Africa']
P = [f.P(pts3[k][0], pts3[k][1]) for k in ordr]
body += f.end(thickline([P[0], P[1]], INK, 3, '3 9') + thickline([P[1], P[2]], INK, 3, '3 9') + thickline([P[0], P[2]], INK, 3, '3 9') + ''.join(pin(*p, RED, 7) for p in P))
cards = [(P[0], 'Morocco', 'about 300,000'), (P[1], 'Ethiopia', 'about 230,000'), (P[2], 'South Africa', 'about 100,000')]
for k, (p, nm, yr) in enumerate(cards):
    cy_ = 150 + k * 140
    body += thickline([(p[0] + 9, p[1]), (650, cy_ + 10)], INK, 2) + skull(690, cy_ + 10) + T(730, cy_ + 56, nm, 's').replace('x="730"', 'x="715"') + T(715, cy_ + 80, yr + ' years ago', 's').replace('s"', 's"')
body += rect(60, 500, 20, 20, '#f2d98a', 3) + T(90, 517, 'desert', 's', 'start') + rect(180, 500, 20, 20, '#5fae4a', 3) + T(210, 517, 'rainforest', 's', 'start')
put(U, 'expl.11', body + T(400, 38, 'Oldest Homo sapiens skulls found in Africa', 't'))

# ============ fields: an arrow at every town ============
U = 'sci.forces.fields.L5'
f = Fmap(250, 50, 500, 67, 99, 5.5, 37.5)
towns = [('Delhi', 77.2, 28.6, 30, 50), ('Ahmedabad', 72.6, 23.0, 52, 30), ('Mumbai', 72.9, 19.1, 70, 25), ('Hyderabad', 78.5, 17.4, 36, 15),
         ('Kolkata', 88.4, 22.6, 22, 60), ('Guwahati', 91.7, 26.1, 12, 90), ('Chennai', 80.3, 13.1, 46, 5)]
body = india(f, {'_all': '#d7ebb8'}) + f.end()
for n, lo, la, ln, ang in towns:
    x, y = f.P(lo, la); a = math.radians(ang)
    body += arrowl([(x, y), (x + ln * 1.7 * math.cos(a), y - ln * 1.7 * math.sin(a))], '#d7263d', 6) + circ(x, y, 7, INK, 2)
body += T(130, 250, 'Arrows show', 's') + T(130, 280, 'how strong', 's') + T(130, 310, 'and which way', 's') + T(130, 360, 'long arrow =', 's') + T(130, 390, 'strong', 's')
put(U, 'term.6', body + T(400, 38, 'A field: an arrow at every place', 't'))
# ============ mutations: sickle cells, mosquito, central India ============
U = 'sci.genetics.mutations.L5'
body = f'<rect x="20" y="110" width="360" height="150" rx="75" fill="#f9d0c8" stroke="{INK}" stroke-width="5"/>'
def rbc(x, y, r=22): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d7263d" stroke="{INK}" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="{r*.42:.0f}" ry="{r*.3:.0f}" fill="#b01c30"/>'
def sickle(x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-30,6 Q0,-34 30,6 Q0,-18 -30,6Z" fill="#d7263d" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>'
for x, y in ((80, 150), (140, 220), (215, 150), (275, 215), (325, 160), (175, 175)): body += rbc(x, y)
for x, y, r in ((105, 195, 20), (240, 195, -15), (300, 170, 40)): body += sickle(x, y, r)
body += T(200, 90, 'Round and curved blood cells', 's')
# mosquito
mx, my = 200, 440
body += f'<g stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M{mx-20},{my+10} L{mx-70},{my+50} M{mx-5},{my+14} L{mx-30},{my+66} M{mx+10},{my+14} L{mx+22},{my+66} M{mx+22},{my+8} L{mx+66},{my+48}" fill="none"/>'
body += f'<ellipse cx="{mx-30}" cy="{my-30}" rx="46" ry="14" transform="rotate(-30 {mx-30} {my-30})" fill="#e7f0fb"/><ellipse cx="{mx+4}" cy="{my-38}" rx="46" ry="14" transform="rotate(-10 {mx+4} {my-38})" fill="#e7f0fb"/>'
body += f'<ellipse cx="{mx}" cy="{my}" rx="52" ry="14" fill="#6b5a4f"/><ellipse cx="{mx-58}" cy="{my}" rx="16" ry="14" fill="#6b5a4f"/><path d="M{mx-72},{my+2} L{mx-110},{my+16}" fill="none" stroke-width="5"/><circle cx="{mx+6}" cy="{my-4}" r="0"/></g>'
body += T(mx, my + 100, 'Mosquito', 's')
# India with central states lightly shaded
f = Fmap(415, 90, 410, 67, 99, 5.5, 37.5)
sh = {'_all': '#d7ebb8'}
for n in ('Odisha', 'Chhattisgarh', 'Madhya Pradesh', 'Maharashtra', 'Jharkhand', 'Telangana'): sh[n] = '#f4a259'
body += india(f, sh) + f.end() + T(600, 535, 'central regions shaded', 's')
put(U, 'expl.8', body + T(400, 38, 'Sickle cells and malaria: a link', 't'))

# ============ landforms of a drifting India on a globe ============
U = 'sci.habitats.lands-and-lives.L5'
g = Globe(400, 330, 235, -8, 75)
sh2 = lambda r, dl, da: [(x + dl, y + da) for x, y in r]
old = [sh2(r, -12, -45) for r in M.IND_RINGS]; near = [sh2(r, -2, -8) for r in M.IND_RINGS]
ghost = f'<g fill="{ORG}" fill-opacity=".3" stroke="{INK}" stroke-width="2.5" stroke-dasharray="3 8">' + ''.join(f'<path d="{d}"/>' for d in (g.ring(r) for r in old) if d) + '</g>'
now = f'<g fill="{ORG}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">' + ''.join(f'<path d="{d}"/>' for d in (g.ring(r) for r in near) if d) + '</g>'
hills = ''
for lo in range(74, 95, 4):
    p = g.at(lo, 29.5 + (2 if 80 < lo < 90 else 0))
    if p: hills += tri(p[0], p[1] + 8, 26, 26, BROWN, 3)
path3 = [(79 - 12, 22 - 45 + 10), (79 - 10, 22 - 35), (79 - 8, 22 - 26), (79 - 6, 22 - 18), (79 - 4, 22 - 10)]
body = g.full(ghost + now + hills + g.curve(smooth(path3), INK, 4, '3 10'))
gp, hp = g.at(67, -23), g.at(84, 31)
body += thickline([(gp[0] - 6, gp[1]), (210, 500)], INK, 2.5) + T(210, 524, 'where India started', 's', 'end') + thickline([(hp[0] + 20, hp[1] - 8), (640, 130)], INK, 2.5) + T(645, 130, 'mountains', 's', 'start') + T(645, 156, 'crumple up', 's', 'start')
put(U, 'expl.17', body + T(400, 40, 'India drifting north towards Asia', 't'))

# ============ models and diagrams: three questions ============
U = 'sci.how-we-know.models-and-diagrams.L3'
g = Globe(240, 340, 170, 15, 78)
mg = f'<circle cx="240" cy="330" r="115" fill="#ffffff" fill-opacity=".25" stroke="{INK}" stroke-width="12"/><line x1="322" y1="412" x2="400" y2="500" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><line x1="322" y1="412" x2="400" y2="500" stroke="#a0693a" stroke-width="12" stroke-linecap="round"/>'
def bub(x, y, w, s, ty):
    return f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="28" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' + poly([(x + 3, y + 10), (x + 3, y + 48), (x - 40, ty)], '#ffffff', 4) + f'<rect x="{x}" y="{y+8}" width="7" height="42" fill="#ffffff"/>' + T(x + w / 2 + 6, y + 38, s, 's')
body = g.full() + mg + bub(470, 90, 220, 'shows?', 200) + bub(470, 230, 280, 'leaves out?', 300) + bub(470, 370, 300, 'breaks where?', 400)
put(U, 'expl.19', body + T(400, 40, 'Ask three questions of any model', 't'))
# ============ government and rights: things that cross borders ============
U = 'sci.india.government-and-rights.L3'
g = Globe(400, 320, 215, 22, 72)
def phone(x, y): return rect(x - 18, y - 32, 36, 64, '#3a4268', 4, 6) + rect(x - 13, y - 24, 26, 40, '#9fd0ee', 2) + circ(x, y + 24, 3, W, 1.5)
def sack(x, y): return poly([(x - 30, y + 30), (x - 34, y - 8), (x - 16, y - 30), (x + 16, y - 30), (x + 34, y - 8), (x + 30, y + 30)], '#e8d9a8', 4) + thickline([(x - 16, y - 30), (x + 16, y - 30)], INK, 6) + ''.join(f'<ellipse cx="{x+dx}" cy="{y+dy}" rx="5" ry="2.6" fill="#fffaf0" stroke="{INK}" stroke-width="1.5"/>' for dx, dy in ((-10, -2), (6, 6), (-2, 14), (12, -8)))
def sari(x, y): return f'<path d="M{x-32},{y-28} Q{x-14},{y-40} {x},{y-28} T{x+32},{y-28} L{x+32},{y+28} Q{x+14},{y+40} {x},{y+28} T{x-32},{y+28}Z" fill="#c2185b" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M{x-32},{y+14} Q{x-14},{y+26} {x},{y+14} T{x+32},{y+14}" fill="none" stroke="#f6c744" stroke-width="5"/>'
def bottle(x, y): return poly([(x - 8, y - 38), (x + 8, y - 38), (x + 8, y - 22), (x + 22, y - 6), (x + 22, y + 34), (x - 22, y + 34), (x - 22, y - 6), (x - 8, y - 22)], '#f2b632', 4) + rect(x - 10, y - 46, 20, 10, '#a0693a', 3)
items = [(phone, (95, 150), (104, 35), 'China'), (sack, (705, 150), (45, 24), 'Saudi Arabia'), (bottle, (95, 480), (43.7, 33), 'Iraq'), (sari, (705, 480), (80.7, 7.9), 'Sri Lanka')]
ov = ''
for fn, (ix, iy), (lo, la), nm in items:
    p = g.at(lo, la)
    ov += thickline([(ix, iy), p], INK, 3, '3 9') + pin(*p, RED, 8)
body = g.full() + ov + mark(g, 78.5, 21, '#ff9933', 10)
for fn, (ix, iy), (lo, la), nm in items: body += fn(ix, iy)
body += T(95, 205, 'phone', 's') + T(705, 205, 'rice', 's') + T(95, 540, 'oil', 's') + T(705, 540, 'silk sari', 's')
offs = {'China': (0, -14), 'Saudi Arabia': (-30, 32), 'Iraq': (-36, -14), 'Sri Lanka': (12, 34)}
for fn, (ix, iy), (lo, la), nm in items:
    p = g.at(lo, la); body += T(p[0] + offs[nm][0], p[1] + offs[nm][1], nm, 's')
ip = g.at(78.5, 21); body += T(ip[0] + 6, ip[1] - 16, 'India', 's')
put(U, 'expl.13', body + T(400, 40, 'Trade: things travel between countries', 't'))

# ============ India's six physical divisions ============
U = 'sci.india.states-and-features.L5'
f = Fmap(80, 60, 480, 67, 99, 5.5, 37.5)
C = dict(mtn='#a77b5a', plain='#8fcf72', desert='#f2d98a', plat='#e9a463', coast='#4aa3df', isl='#c68ad8')
def pg(ll): return f'<polygon points="{pts([f.P(*p) for p in ll])}"/>'
mtn = [(60, 45), (100, 45), (100, 27.0), (96, 27.0), (92, 26.8), (89.8, 26.7), (88.2, 26.5), (84, 27.3), (81, 28.5), (79, 29.3), (77.5, 30.3), (76, 31.0), (75.5, 32.0), (74, 32.6), (60, 32.6)]
nehill = [(92.4, 22.0), (97.5, 22.0), (97.5, 27.0), (94.5, 26.8), (93.0, 26.0), (92.6, 24.8)]
plain = [(60, 33), (74, 32.6), (75.5, 32.0), (76, 31.0), (77.5, 30.3), (79, 29.3), (81, 28.5), (84, 27.3), (88.2, 26.5), (89.8, 26.7), (92, 27.0), (96, 27.5), (96, 26.0), (92.8, 25.9),
         (90.2, 25.9), (89.3, 25.3), (89.0, 24.0), (88.3, 23.0), (88.0, 21.4), (86.5, 24.5), (84, 24.4), (81, 24.9), (79, 25.6), (77.6, 26.4), (76, 28.5), (74.5, 29.8), (74.0, 30.2)]
desert = [(68.5, 23.5), (71.8, 24.0), (73, 25.0), (73.9, 26.3), (75.0, 27.6), (75.8, 28.6), (74.8, 30.0), (74.2, 30.3), (73.2, 29.6), (71, 30.8), (68.5, 30.8)]
rings = M.IND_RINGS
def isl(r):
    xs = [p[0] for p in r]; ys = [p[1] for p in r]
    return (min(xs) > 91 and max(ys) < 14.5) or (min(xs) > 71 and max(xs) < 75 and max(ys) < 13)
main = [r for r in rings if not isl(r)]; islr = [r for r in rings if isl(r)]
nb = [r for c in M.CN if c['properties']['ADM0_A3'] != 'IND' for r in rings_of(c['geometry']) if M.inbox(r, (f.lon0, f.lon1, f.lat0, f.lat1))]
clip = f'<clipPath id="ind"><path d="{"".join(f.path(r) for r in main)}"/></clipPath><clipPath id="coastclip"><rect x="{f.P(60, 22.6)[0]:.0f}" y="{f.P(60, 22.6)[1]:.0f}" width="{f.P(87.8, 0)[0]-f.P(60, 0)[0]:.0f}" height="{f.P(60, 0)[1]-f.P(60, 22.6)[1]:.0f}"/></clipPath>'
body = (f'<defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath>{clip}</defs><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{OCEAN}"/><g clip-path="url(#{f.id})">'
        f'<g fill="{SAND}" stroke="#b9ad86" stroke-width="1" fill-rule="evenodd">{pathd(f, nb)}</g>'
        f'<g fill="{C["plat"]}" fill-rule="evenodd">{pathd(f, main)}</g><g clip-path="url(#ind)">'
        f'<g fill="{C["plain"]}">{pg(plain)}</g><g fill="{C["desert"]}">{pg(desert)}</g><g fill="{C["mtn"]}">{pg(mtn)}{pg(nehill)}</g>'
        f'<g clip-path="url(#coastclip)"><path d="{"".join(f.path(r) for r in main)}" fill="none" stroke="{C["coast"]}" stroke-width="13"/></g></g>'
        f'<g fill="none" stroke="{L.COAST}" stroke-width="2" fill-rule="evenodd">{pathd(f, main)}</g>'
        f'<g fill="{C["isl"]}" stroke="{C["isl"]}" stroke-width="7" stroke-linejoin="round" fill-rule="evenodd">{pathd(f, islr)}</g></g><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="none" stroke="{INK}" stroke-width="4"/>')
for i, (k, nm) in enumerate((('mtn', 'Northern Mountains'), ('plain', 'Northern Plains'), ('desert', 'Great Indian Desert'), ('plat', 'Peninsular Plateau'), ('coast', 'Coastal Plains'), ('isl', 'Islands'))):
    body += circ(570, 170 + i * 56, 14, C[k], 3) + T(594, 178 + i * 56, nm, 's', 'start')
put(U, 'expl.10', body + T(400, 38, 'The six physical divisions of India', 't'))
# ============ light and shadows: noon shadows at three Indian cities ============
U = 'sci.light.shadows.L5'
g = Globe(210, 320, 175, 20, 80, roll=0)
tilt = f'<g transform="rotate(23.4 210 320)">' + thickline([(210, 320 - 215), (210, 320 + 215)], INK, 4, '2 10') + '</g>'
cities = [('Thiruvananthapuram', 8.5, 77.0), ('Chennai', 13.1, 80.3), ('Delhi', 28.6, 77.2)]
body = g.full(g.lat(0, col=W, w=2)) + tilt
for nm, la, lo in cities: body += mark(g, lo, la, RED, 7)
body += T(210, 120, 'tilted axis', 's')
for nm, la, lo, dx, dy, an in (('Delhi', 28.6, 77.2, 14, 4, 'start'), ('Chennai', 13.1, 80.3, 14, 4, 'start'), ('Thiruvananthapuram', 8.5, 77.0, -6, 42, 'middle')):
    p = g.at(lo, la); body += T(p[0] + dx, p[1] + dy, nm, 's', an)
body += f'<rect x="400" y="70" width="390" height="500" rx="14" fill="#efe7cf" stroke="{INK}" stroke-width="3"/>' + T(560, 103, 'Noon shadows of a 1 m stick', 's') + T(745, 103, 'N →', 's')
def shadow(x, y, la, dec, col):
    H = 80
    z = la - dec    # sun's zenith distance in degrees; positive: sun is south of the stick, shadow points north (right)
    ln = H * math.tan(math.radians(abs(z)))
    d = 1 if z > 0 else -1
    b = thickline([(x, y), (x + d * ln, y)], col, 8) + thickline([(x, y), (x, y - H)], INK, 6)
    return b, ln / H
for i, (nm, la, lo) in enumerate(cities):
    y = 235 + i * 150
    body += T(420, y - 92, nm, 's', 'start') + thickline([(420, y), (770, y)], '#8c7a56', 4)
    b1, l1 = shadow(500, y, la, -23.4, '#4a6fa5'); b2, l2 = shadow(680, y, la, 23.4, '#e08a1e')
    body += b1 + b2 + T(500, y + 24, 'Dec: %.2f m' % l1, 's') + T(680, y + 24, 'Jun: %.2f m' % l2, 's')
body += T(400, 40, 'Shadows are longest in December', 't')
put(U, 'expl.3', body)

# ============ magnets: compass and earth ============
U = 'sci.magnets.compass-and-earth.L5'
nums = {-60: '54', -30: '40', 0: '30', 30: '40', 60: '54', 90: '60', -90: '60'}
put(U, 'expl.4', dipfig(270, 320, 185, nums) + T(400, 40, 'Arrows stand upright at the poles and lie flat at the Equator', 's') + T(430, 588, 'numbers: strength in microtesla', 's', 'start'))

# ============ germs: two town plans ============
U = 'sci.microorganisms.germs.L5'
def town(x0, y0, w=360, h=380):
    b = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="12" fill="#efe7cf" stroke="{INK}" stroke-width="4"/>'
    for yy in (y0 + 130, y0 + 250): b += f'<rect x="{x0}" y="{yy-12}" width="{w}" height="24" fill="#c9c4b4"/>'
    for xx in (x0 + 120, x0 + 240): b += f'<rect x="{xx-12}" y="{y0}" width="24" height="{h}" fill="#c9c4b4"/>'
    hs = []
    for cx_ in (x0 + 60, x0 + 180, x0 + 300):
        for cy_ in (y0 + 65, y0 + 190, y0 + 315):
            hs.append((cx_, cy_)); b += rect(cx_ - 20, cy_ - 14, 40, 28, '#fffaf0', 3) + poly([(cx_ - 24, cy_ - 14), (cx_, cy_ - 32), (cx_ + 24, cy_ - 14)], '#c0584a', 3)
    return b, hs
b1, h1 = town(30, 120); b2, h2 = town(410, 120)
src = h1[4]
b1 += ''.join(f'<circle cx="{src[0]}" cy="{src[1]}" r="{r}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="4 8"/>' for r in (75, 135))
b1 += ''.join(circ(src[0] + 44 * math.cos(a), src[1] + 44 * math.sin(a), 7, RED, 2) for a in (0.3, 2.0, 3.6, 5.2)) + ''.join(circ(src[0] + 105 * math.cos(a), src[1] + 105 * math.sin(a), 7, RED, 2) for a in (0.9, 1.9, 3.1, 4.1, 5.5)) + circ(src[0], src[1], 10, RED, 3)
wl = (h2[4][0] + 60, h2[4][1] + 60)
b2 += circ(*wl, 24, '#9fd0ee', 4) + circ(*wl, 12, '#4aa3df', 2) + ''.join(circ(wl[0] + 52 * math.cos(a), wl[1] + 52 * math.sin(a), 7, RED, 2) for a in (0.2, 1.1, 2.2, 3.4, 4.3, 5.4)) + circ(wl[0] + 88 * math.cos(2.6), wl[1] + 88 * math.sin(2.6), 7, RED, 2)
put(U, 'expl.15', b1 + b2 + T(210, 540, 'Passed from house to house', 's') + T(590, 540, 'All from one well', 's') + T(400, 40, 'Two ways an illness can spread', 't') + T(*(wl[0] + 8, wl[1] + 44), 'well', 's'))

# ============ order and chaos: an ensemble of forecasts ============
U = 'sci.order-chaos.order-and-chaos.L4'
rnd = random.Random(7)
paths = ''
ws = [rnd.uniform(-1, 1) for _ in range(50)]
for k, w_ in enumerate(ws):
    ps = []
    for i in range(41):
        t = i / 40; x = 70 + 660 * t
        y = 330 + 36 * math.sin(3.2 * t + w_ * .6) * (t + .15) + w_ * 190 * t ** 1.8 + 30 * w_ * math.sin(5 * t + k) * t ** 2
        ps.append((x, y))
    c = (int(74 + (242 - 74) * (abs(w_))), int(163 + (140 - 163) * abs(w_)), int(223 + (40 - 223) * abs(w_)))
    paths += thickline(ps, '#%02x%02x%02x' % c, 3, extra='opacity=".85"')
IC = [r for r in M.IND_RINGS if max(p[1] for p in r) > 7 and (max(p[0] for p in r) - min(p[0] for p in r)) > 5]
fi = Fmap(610, 410, 150, 67, 99, 5.5, 37.5)
body = paths + circ(70, 330, 9, INK, 3) + f'<rect x="{fi.x-8}" y="{fi.y-8}" width="{fi.w+16}" height="{fi.h+16}" rx="10" fill="#fffaf0" stroke="{INK}" stroke-width="3"/>' + f'<g fill="#d7ebb8" stroke="{INK}" stroke-width="1.5" fill-rule="evenodd">{pathd(fi, IC)}</g>'
put(U, 'term.14', body + T(70, 300, 'start', 's') + T(560, 160, 'ensemble', 't').replace('x="560"', 'x="400"') + T(630, 110, 'far end: wide spread', 's') + T(400, 40, 'Fifty forecasts from almost the same start', 't'))
# ============ landforms: the Luni river ============
U = 'sci.planet-earth.landforms.L5'
f = Fmap(150, 60, 500, 67.5, 78.5, 21.5, 30.5)
body = india(f, {'_all': '#efe6c4'})
# Thar sand (about 24 to 30 N, 70 to 75 E), Rann of Kutch salt marsh (about 23 to 24.7 N, 68.3 to 71.8 E), Aravalli hills from Mount Abu (24.6 N, 72.7 E) to Delhi (28.6 N, 77.2 E)
thar = [(69.6, 24.4), (70.2, 26.8), (70.4, 28.4), (72.3, 29.6), (74.0, 29.8), (75.0, 28.0), (74.0, 26.4), (72.7, 25.0)]
rann = [(68.3, 23.6), (69.5, 23.3), (71.0, 23.3), (71.8, 23.2), (71.8, 24.0), (70.6, 24.6), (69.2, 24.5)]
aravalli = [(72.7, 24.6), (73.4, 25.2), (74.2, 26.0), (74.8, 26.6), (75.6, 27.4), (76.6, 28.2), (77.2, 28.5)]
src = (74.6, 26.4)
river = [src, (74.0, 26.2), (73.3, 25.9), (72.6, 25.7), (72.0, 25.4), (71.6, 24.9), (71.2, 24.0)]    # Luni: from near Ajmer, south-west, into the Rann
body += (f'<polygon points="{pts([f.P(*p) for p in thar])}" fill="#f2d98a" fill-opacity=".85"/><polygon points="{pts([f.P(*p) for p in rann])}" fill="#f6f1e6" stroke="#b9ad86" stroke-width="2" stroke-dasharray="4 4"/>')
sm = smooth(river, 8); P3 = path_ll(f, sm); n = len(P3)
body += thickline(path_ll(f, smooth(aravalli)), '#8a7a5a', 16, extra='opacity=".7"') + ''.join(tri(*f.P(lo, la), 20, 20, '#8a7a5a', 2) for lo, la in ((73.4, 25.2), (74.5, 26.4), (76.0, 27.8)))
for i in range(n - 1):
    t = i / (n - 1)
    seg = [P3[i], P3[i + 1]]
    if .45 < t < .72: body += thickline(seg, '#b49a6c', 4, '2 8')
    else: body += thickline(seg, '#2f7fc1', max(2.5, 9 - 8 * t))
body += f.end(circ(*f.P(*src), 9, RED, 3))
body += T(*[v + d for v, d in zip(f.P(76.2, 26.2), (60, -8))], 'Aravalli', 's') + T(f.P(*src)[0] + 20, f.P(*src)[1] - 36, 'Luni begins', 's') + T(*f.P(70.5, 27.3), 'Thar desert', 's') + T(*f.P(70.0, 22.6), 'salt marsh', 's')
body += T(*[v + d for v, d in zip(f.P(72.4, 25.7), (-6, 54))], 'dry bed', 's')
put(U, 'expl.20', body + T(400, 38, 'The Luni river fades away', 't'))

# ============ photosynthesis: seasons of the northern half and CO2 ============
U = 'sci.plants.photosynthesis.L4'
body = ''
for i, (cy_, col, nm) in enumerate(((190, '#5fae4a', 'Northern summer'), (440, '#a0693a', 'Northern winter'))):
    gg = Globe(150, cy_, 100, 20, 80)
    body += gg.full(gg.shade(-180, 180, 0, 90, col, .7) + gg.lat(0, col=W, w=2)) + T(150, cy_ + 132, nm, 's')
x0, y0, x1, y1 = 350, 120, 770, 470
body += rect(x0, y0, x1 - x0, y1 - y0, '#fffaf0', 3)
def co2(t):
    x = t - 1958; return 315 + .75 * x + .0135 * x * x + 3 * math.cos(2 * math.pi * (t % 1 - .38))
lin = [(x0 + (t - 1958) / 66 * (x1 - x0), y1 - (co2(t) - 300) / 135 * (y1 - y0)) for t in [1958.2 + k / 12 for k in range(0, 66 * 12)]]
body += thickline(lin, '#d7263d', 3) + T(560, 106, 'Carbon dioxide in the air', 's') + T(x0 - 8, y1 - (320 - 300) / 135 * (y1 - y0) + 6, '320', 's', 'end') + T(x0 - 8, y1 - (380 - 300) / 135 * (y1 - y0) + 6, '380', 's', 'end') + T(x0 - 8, y1 - (420 - 300) / 135 * (y1 - y0) + 6, '420', 's', 'end')
for yr in (1960, 1980, 2000, 2020): body += T(x0 + (yr - 1958) / 66 * (x1 - x0), y1 + 28, str(yr), 's')
body += T(x0 + 40, y0 + 30, 'ppm', 's', 'start') 
put(U, 'expl.13', body + T(400, 40, 'The green half breathes in; the air curve wiggles each year', 's'))

# ============ Titan and Saturn ============
U = 'sci.sky.moons-asteroids-comets.L5'
body = f'<defs><radialGradient id="tg" cx=".38" cy=".35" r=".8"><stop offset="0" stop-color="#f6c36a"/><stop offset="1" stop-color="#d9822b"/></radialGradient></defs>'
body += f'<circle cx="170" cy="190" r="110" fill="url(#tg)" stroke="{INK}" stroke-width="5"/>' + T(170, 335, 'Titan: orange haze', 's')
sx, sy = 500, 190
body += f'<ellipse cx="{sx}" cy="{sy}" rx="170" ry="38" fill="none" stroke="#c9b27a" stroke-width="22" transform="rotate(-14 {sx} {sy})"/><ellipse cx="{sx}" cy="{sy}" rx="170" ry="38" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(-14 {sx} {sy})" opacity=".0"/>'
body += f'<circle cx="{sx}" cy="{sy}" r="82" fill="#e8d3a0" stroke="{INK}" stroke-width="5"/>' + ''.join(f'<path d="M{sx-80*math.cos(math.asin(dy/82)):.0f},{sy+dy} L{sx+80*math.cos(math.asin(dy/82)):.0f},{sy+dy}" stroke="#c9a96a" stroke-width="7" opacity=".7"/>' for dy in (-40, -10, 22, 50))
body += f'<g transform="rotate(-14 {sx} {sy})"><path d="M{sx-170},{sy} A170,38 0 0 0 {sx+170},{sy}" fill="none" stroke="#c9b27a" stroke-width="22"/></g>' + T(sx, 335, 'Saturn and its rings', 's')
ix, iy, iw, ih = 80, 380, 640, 190
body += f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="12" fill="#f2c993" stroke="{INK}" stroke-width="4"/><rect x="{ix}" y="{iy+130}" width="{iw}" height="{ih-130}" rx="0" fill="#b9732f"/>'
body += f'<path d="M{ix},{iy+ih-1} L{ix+iw},{iy+ih-1}" stroke="{INK}" stroke-width="4"/>'
rnd = random.Random(3)
for _ in range(16):
    px, py = ix + 30 + rnd.random() * (iw - 60), iy + 140 + rnd.random() * 40
    body += f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{rnd.randint(8,18)}" ry="{rnd.randint(6,11)}" fill="#8a5424" stroke="{INK}" stroke-width="2.5"/>'
body += f'<path d="M{ix+300},{iy+50} Q{ix+360},{iy-4} {ix+420},{iy+50}Z" fill="#fffaf0" stroke="{INK}" stroke-width="4"/>' + ''.join(thickline([(ix + 300 + 30 * k, iy + 50), (ix + 360, iy + 90)], INK, 2.5) for k in range(5))
body += rect(ix + 344, iy + 88, 32, 22, '#c9ccd6', 3) + T(ix + 440, iy + 66, 'probe on a parachute', 's', 'start') + T(ix + 24, iy + 50, 'dim plain with', 's', 'start') + T(ix + 24, iy + 76, 'rounded pebbles', 's', 'start')
put(U, 'expl.5', body + T(400, 40, 'Titan, Saturn, and a landing on Titan', 't'))

# ============ stargazing: Pole Star height equals latitude ============
U = 'sci.sky.stargazing.L4'
cx, cy, R = 250, 340, 175
body = circ(cx, cy, R, '#9fd0ee') + thickline([(cx, cy + R + 10), (cx, 70)], INK, 3, '3 9')
star = lambda x, y, r=16: poly([(x + r * math.sin(k * math.pi / 5) * (1 if k % 2 == 0 else .45), y - r * math.cos(k * math.pi / 5) * (1 if k % 2 == 0 else .45)) for k in range(10)], '#ffd84a', 3)
body += star(cx, 62, 22) + T(cx + 36, 68, 'Pole Star', 's', 'start')
for la, side, lab, lx, ly, anc in ((90, 1, 'North Pole: straw straight up', 300, 136, 'start'), (13, 1, 'Chennai: straw', 450, 262, 'start'), (0, -1, 'Equator: straw lies flat', 60, 560, 'start')):
    a = math.radians(la); n = (side * math.cos(a), -math.sin(a)); t = (-n[1], n[0])
    P = (cx + R * n[0], cy + R * n[1]); c = (P[0] + n[0] * 3, P[1] + n[1] * 3)
    body += thickline([(c[0] - t[0] * 55, c[1] - t[1] * 55), (c[0] + t[0] * 55, c[1] + t[1] * 55)], INK, 5)
    body += arrowl([(c[0] + n[0] * 8, c[1] + n[1] * 8 + 40), (c[0] + n[0] * 8, c[1] + n[1] * 8 - 40)], '#d7263d', 7) + pin(*P, RED, 7)
    body += T(lx, ly, lab, 's', anc) + (T(lx, ly + 26, 'tilts 13° up from the card', 's', anc) if la == 13 else '')
put(U, 'expl.2', body + T(400, 36, 'The Pole Star is as high as your latitude', 't'))
# ============ Hubble tension: a scale that is not level ============
U = 'sci.sound.doppler-and-shock.L5'
bx, by = 400, 200
ang = math.radians(-9)    # left side (73) lower
L_ = (bx - 230 * math.cos(ang), by - 230 * math.sin(ang)); R_ = (bx + 230 * math.cos(ang), by + 230 * math.sin(ang))
body = poly([(bx - 70, 560), (bx + 70, 560), (bx, by)], '#a0693a', 4) + thickline([L_, R_], INK, 10) + circ(bx, by, 14, YEL, 4)
def pan(p, s):
    b = thickline([p, (p[0] - 90, p[1] + 150)], INK, 3) + thickline([p, (p[0] + 90, p[1] + 150)], INK, 3) + f'<path d="M{p[0]-110},{p[1]+150} L{p[0]+110},{p[1]+150} Q{p[0]},{p[1]+210} {p[0]-110},{p[1]+150}Z" fill="#c9ccd6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return b + T(p[0], p[1] - 30, s, 't')
body += pan(L_, '73') + pan(R_, '67')
# ladder of stars (left pan)
lx, ly = L_[0], L_[1] + 150
body += thickline([(lx - 22, ly - 5), (lx - 22, ly - 105)], INK, 4) + thickline([(lx + 22, ly - 5), (lx + 22, ly - 105)], INK, 4) + ''.join(thickline([(lx - 22, ly - 20 - 28 * k), (lx + 22, ly - 20 - 28 * k)], INK, 4) for k in range(3))
star = lambda x, y, r=14: poly([(x + r * math.sin(k * math.pi / 5) * (1 if k % 2 == 0 else .45), y - r * math.cos(k * math.pi / 5) * (1 if k % 2 == 0 else .45)) for k in range(10)], '#ffd84a', 3)
body += star(lx + 52, ly - 24, 13) + star(lx - 56, ly - 60, 16) + star(lx + 54, ly - 98, 12)
# speckled oval map of the early universe (right pan)
rx_, ry_ = R_[0], R_[1] + 150
rnd = random.Random(11)
body += f'<ellipse cx="{rx_}" cy="{ry_-48}" rx="58" ry="40" fill="#4aa3df" stroke="{INK}" stroke-width="4"/>'
for _ in range(60):
    a = rnd.random() * 6.28; r = math.sqrt(rnd.random()); x = rx_ + 52 * r * math.cos(a); y = ry_ - 48 + 34 * r * math.sin(a)
    body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.randint(3,6)}" fill="{rnd.choice([ORG, YEL, "#e8593b", "#2a5fa0"])}" opacity=".8"/>'
body += T(L_[0], 580, 'ladder of stars', 's') + T(R_[0], 580, 'early universe map', 's')
put(U, 'expl.11', body + T(400, 40, 'Two ways to measure how fast space grows: 73 and 67', 's'))

# ============ phase map: around the critical point ============
U = 'sci.states.phase-maps.L5'
ox, oy, ex, ey = 130, 520, 740, 90
tp = (330, 400); cp = (610, 190)
def Q(a, b, c, n=20): return [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t * t * c[1]) for t in [k / n for k in range(n + 1)]]
boil = Q(tp, (480, 380), cp)
sg = Q((ox, oy), (230, 470), tp, 12)
sl = [tp, (355, 250), (385, ey)]
body = f'<polygon points="{pts([(ox, ey), (385, ey), (355, 250), tp] + sg[::-1][:-1] + [(ox, oy)])}" fill="#d9c9a0"/>'
body += f'<polygon points="{pts([(385, ey), (ex, ey)] + [(ex, cp[1])] + [cp] + boil[::-1][1:] + [tp, (355, 250)])}" fill="#bfe3f5"/>'
body += f'<polygon points="{pts([(ox, oy)] + sg[1:] + boil[1:] + [(ex, cp[1]), (ex, oy)])}" fill="#fbeed0"/>'
body += thickline([(ox, ey), (ox, oy), (ex, oy)], INK, 5) + thickline(sg, INK, 4) + thickline(sl, INK, 4) + thickline(boil, RED, 6)
body += pin(*cp, RED, 11) + pin(*tp, INK, 7)
body += T(ox - 10, ey - 12, 'pressure', 's', 'start') + T(ex - 10, oy + 36, 'temperature', 's', 'end') + T(230, 250, 'solid', 't') + T(515, 292, 'liquid', 't') + T(600, 450, 'vapour', 't')
body += T(cp[0] - 14, cp[1] - 14, 'critical point', 's', 'end') + T(465, 330, 'boiling line', 's').replace('x="465"', 'x="440"').replace('y="330"', 'y="398"')
loop = [(440, 260), (470, 120), (600, 95), (700, 140), (715, 300), (690, 370)]
body += arrowl(path_ll_ := [p for p in smooth(loop, 8)], INK, 5, '2 9').replace('stroke-dasharray', 'stroke-dasharray')
put(U, 'expl.14', body + T(400, 40, 'Going round the critical point: no boiling line crossed', 't'))

# ============ antimatter: a seam we do not see ============
U = 'sci.the-very-small.antimatter.L5'
def skymap(cx, cy, rx, ry):
    g_ = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#1f2a5c" stroke="{INK}" stroke-width="5"/>'
    return g_
rnd = random.Random(5)
def stars(cx, cy, rx, ry, n=70):
    o = ''
    for _ in range(n):
        a = rnd.random() * 6.28; r = math.sqrt(rnd.random()) * .95
        o += f'<circle cx="{cx + rx * r * math.cos(a):.0f}" cy="{cy + ry * r * math.sin(a):.0f}" r="{rnd.choice([1.5, 2, 2.5])}" fill="#fffaf0"/>'
    return o
lx_, rx2, cy_, rx, ry = 200, 600, 300, 170, 110
body = f'<defs><clipPath id="ska"><ellipse cx="{lx_}" cy="{cy_}" rx="{rx}" ry="{ry}"/></clipPath></defs>' + skymap(lx_, cy_, rx, ry)
body += f'<g clip-path="url(#ska)"><rect x="{lx_-rx}" y="{cy_-ry}" width="{rx}" height="{2*ry}" fill="#4aa3df" opacity=".8"/><rect x="{lx_}" y="{cy_-ry}" width="{rx}" height="{2*ry}" fill="#e8593b" opacity=".8"/></g>'
body += f'<path d="M{lx_},{cy_-ry} C{lx_-30},{cy_-40} {lx_+30},{cy_+40} {lx_},{cy_+ry}" fill="none" stroke="#ffe680" stroke-width="12" stroke-linecap="round"/>' + stars(lx_, cy_, rx, ry, 40)
body += thickline([(lx_ - 120, cy_ - 90), (lx_ + 120, cy_ + 90)], RED, 12) + thickline([(lx_ - 120, cy_ + 90), (lx_ + 120, cy_ - 90)], RED, 12)
body += skymap(rx2, cy_, rx, ry) + f'<ellipse cx="{rx2}" cy="{cy_}" rx="{rx}" ry="{ry}" fill="#3a4a8a"/>' + stars(rx2, cy_, rx, ry, 60) + f'<ellipse cx="{rx2}" cy="{cy_}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="5"/>'
body += T(lx_, 470, 'a seam between matter', 's') + T(lx_, 498, 'and antimatter regions', 's') + T(rx2, 470, 'what we see:', 's') + T(rx2, 498, 'no seam', 's') + T(lx_ - 100, 156, 'matter', 's') + T(lx_ + 100, 156, 'antimatter', 's')
put(U, 'expl.16', body + T(400, 60, 'Maps of the whole sky', 't'))

# ============ climate change: a screen with a globe of coloured bands ============
U = 'sci.weather.climate-change.L4'
body = rect(130, 90, 540, 360, '#2b3358', 6, 18) + rect(160, 118, 480, 304, '#101a3d', 4) + poly([(360, 450), (440, 450), (460, 520), (340, 520)], '#9aa0b4', 5) + rect(290, 518, 220, 22, '#9aa0b4', 5, 8)
gg = Globe(400, 270, 130, 15, 80)
cols = [(-90, -60, '#bfe3f5'), (-60, -30, '#ffe680'), (-30, 0, '#f6a23d'), (0, 30, '#e8593b'), (30, 60, '#f6a23d'), (60, 90, '#ffe680')]
body += gg.full(''.join(gg.shade(-180, 180, a, b, c, .65, 5) for a, b, c in cols))
body += T(400, 100, '', 's')
put(U, 'term.37', body + T(400, 580, 'a climate model on a computer', 's') + T(400, 50, 'A computer screen showing a globe', 't').replace('A computer screen showing a globe', 'A globe on a screen: colour shows warmth'))

# ============ climate science: grid boxes on a globe ============
U = 'sci.weather.climate-science.L5'
g = Globe(200, 300, 170, 20, 78)
grid = ''.join(g.lat(la, col=W, w=1.8) for la in range(-60, 61, 20)) + ''.join(g.lon(lo, col=W, w=1.8) for lo in range(30, 140, 20))
hl = g.shade(70, 90, 10, 30, '#f6c744', .85, 2)
body = g.full(grid + hl)
bx0, by0, bw, bh = 410, 150, 220, 140
lay = [('#e1f1fb', 0), ('#cfe8f7', 1), ('#bddff3', 2), ('#a9d3ee', 3)]
body += f'<path d="M{200+80},{300-50} L{bx0},{by0-10}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="3 7" fill="none"/><path d="M{200+80},{300-20} L{bx0},{by0+bh+110}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="3 7" fill="none"/>'
for i in range(4): body += rect(bx0, by0 + i * 35, bw, 35, lay[i][0], 3)
for i in range(3): body += rect(bx0, by0 + 4 * 35 + i * 35, bw, 35, ['#5ea8dc', '#3f8ac8', '#2a6eaf'][i], 3)
body += T(bx0 + bw / 2, by0 + 24, 'air', 's').replace('y=', 'y=') + T(bx0 + bw / 2, by0 + 4 * 35 + 24, 'sea', 's').replace('class="s"', 'class="s" fill="#fff"')
for xx in (bx0 - 60, bx0 + bw + 8): body += rect(xx, by0, 52, 245, '#e3eef6', 2).replace(f'fill="#e3eef6"', 'fill="#e3eef6" fill-opacity=".5" stroke-dasharray="5 5"')
body += arrowl([(bx0 - 56, by0 + 60), (bx0 + 70, by0 + 60)], '#7a8aa3', 6) + arrowl([(bx0 + bw - 70, by0 + 100), (bx0 + bw + 58, by0 + 100)], '#7a8aa3', 6)
body += arrowl([(bx0 + bw - 40, by0 + 4 * 35 + 20), (bx0 + bw - 40, by0 + 20)], RED, 7) + arrowl([(bx0 + 40, by0 + 5 * 35 + 20), (bx0 + 40, by0 + 4 * 35 + 6)], '#d7263d', 6) + arrowl([(bx0 + bw + 8, by0 + 5 * 35 + 30), (bx0 + bw - 70, by0 + 5 * 35 + 30)], RED, 6)
body += rect(bx0 + 10, by0 + 255, 14, 14, RED, 2) + T(bx0 + 34, by0 + 268, 'heat', 's', 'start') + rect(bx0 + 110, by0 + 255, 14, 14, '#7a8aa3', 2) + T(bx0 + 134, by0 + 268, 'wind', 's', 'start')
put(U, 'expl.12', body + T(400, 40, 'The globe cut into boxes: each box holds layers', 't').replace('The globe cut into boxes: each box holds layers', 'One box lifted out: layers of air and sea'))

# ============ forecasting: two paths at a fork ============
U = 'sci.weather.forecasting.L5'
def road(a, b, w=18): return thickline([a, b], '#d8cdb0', w)
rnd = random.Random(2)
body = f'<rect x="40" y="70" width="720" height="500" rx="14" fill="#e8f1d2" stroke="{INK}" stroke-width="4"/>'
nodes = []
def grow(p, ang, ln, depth, w, path):
    q = (p[0] + ln * math.cos(ang), p[1] + ln * math.sin(ang))
    path.append((p, q, w)); nodes.append(q)
    if depth == 0: return
    for da in (-.48, .48):
        grow(q, ang + da + rnd.uniform(-.1, .1), ln * .72, depth - 1, max(w - 3, 6), path)
edges = []; grow((400, 520), -math.pi / 2, 130, 4, 22, edges)
for p, q, w in edges: body += road(p, q, w)
for p, q, w in edges: body += circ(*q, 6, '#fffaf0', 2)
# the two paths: same road up the trunk, then left and right at the first fork
tr = edges[0]; q1 = tr[1]
left = [e for e in edges if e[0] == q1][0]; right = [e for e in edges if e[0] == q1][1]
def follow(e, side):
    ps = [e[0], e[1]]; cur = e
    while True:
        nx = [x for x in edges if x[0] == cur[1]]
        if not nx: break
        cur = nx[0] if side == 'l' else nx[1]; ps.append(cur[1])
    return ps
b1 = [(394, 530)] + [(tr[1][0] - 5, tr[1][1] + 2)] + follow(left, 'l')[1:]
b2 = [(406, 530)] + [(tr[1][0] + 5, tr[1][1] + 2)] + follow(right, 'r')[1:]
body += thickline(b1, '#e8593b', 4) + thickline(b2, '#2a6eaf', 4) + circ(394, 530, 6, '#e8593b', 2) + circ(406, 530, 6, '#2a6eaf', 2)
body += T(400, 556, 'start: side by side', 's') + T(130, 110, 'ends far apart', 's').replace('x="130"', 'x="150"') + T(650, 110, 'ends far apart', 's')
put(U, 'expl.12', body + T(400, 40, 'A tiny difference at the start, a big one at the end', 't').replace('y="40"', 'y="48"'))
# ============ monsoon and oceans: trade winds and a sailing ship ============
U = 'sci.weather.monsoon-and-oceans.L5'
body = f'<rect x="20" y="60" width="760" height="210" rx="12" fill="#d8eefa" stroke="{INK}" stroke-width="4"/><rect x="22" y="212" width="756" height="56" fill="#9fd0ee"/>' + waves(30, 780, 238) + waves(60, 780, 260)
body += f'<g transform="translate(400 226) scale(-1 1)">' + ship(0, 0, 1.0, 2) + '</g>'
body += ''.join(arrowl([(690 - 20 * k, 90 + 28 * k), (480 - 20 * k, 90 + 28 * k)], BLUE, 7) for k in range(2)) + ''.join(arrowl([(290 + 10 * k, 100 + 28 * k), (110 + 10 * k, 100 + 28 * k)], BLUE, 7) for k in range(2))
body += T(120, 192, 'trade winds', 's').replace('x="120"', 'x="580"').replace('y="192"', 'y="190"') + T(580, 215, 'east to west', 's') + T(320, 214, 'sailing ship', 's', 'end') + T(400, 262, '', 's')
f = Flat(20, 305, 760, 270, -180, 180, -50, 70)
body += f.base()
arrs = ''
for lo, la in ((-50, 15), (-30, 12), (-135, 14), (-110, 12), (165, 14), (-25, -12), (-5, -15), (-120, -10), (-95, -12), (70, -12), (90, -14)):
    s_ = 1 if la > 0 else -1
    a0 = f.P(lo + 12, la + 4 * s_); a1 = f.P(lo - 12, la - 4 * s_)
    arrs += arrowl([a0, a1], '#d7263d', 5)
body += f.end(arrs + thickline([f.P(-180, 0), f.P(180, 0)], '#ffffff', 2, '8 6'))
body += T(400, 38, 'Old sailing ships rode the trade winds', 't') + T(400, 588, 'sailing ship, and winds blowing east to west near the Equator', 's')
put(U, 'term.9', body)

# ============ wind and air: H, L, isobars and wind ============
U = 'sci.weather.wind-and-air.L5'
body = f'<rect x="40" y="70" width="720" height="500" rx="14" fill="#e8f1d2" stroke="{INK}" stroke-width="4"/>'
Hc, Lc = (230, 320), (570, 320)
def rings(c, col):
    return ''.join(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{r*1.05}" ry="{r*.9}" fill="none" stroke="{col}" stroke-width="3.5"/>' for r in (50, 95, 140))
body += rings(Hc, '#2a6eaf') + rings(Lc, '#c0584a')
body += T(Hc[0], Hc[1] + 20, 'H', 't').replace('class="t"', 'class="t" style="font-size:64px"') + T(Lc[0], Lc[1] + 20, 'L', 't').replace('class="t"', 'class="t" style="font-size:64px"')
# wind: out of H clockwise, into L anticlockwise, and from H towards L between
def spiral(c, r0, r1, a0, a1, n=14):
    return [(c[0] + (r0 + (r1 - r0) * k / n) * 1.05 * math.cos(a0 + (a1 - a0) * k / n), c[1] + (r0 + (r1 - r0) * k / n) * .9 * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
for a in (-2.2, -.6, 1.0, 2.6): body += arrowl(spiral(Hc, 62, 125, a, a + .7), INK, 5)
for a in (-2.0, -.4, 1.2, 2.8): body += arrowl(spiral(Lc, 125, 62, a, a - .7), INK, 5)
body += arrowl([(330, 250), (470, 250)], INK, 6) + arrowl([(330, 390), (470, 390)], INK, 6)
body += T(Hc[0], 540, 'High pressure', 's') + T(Lc[0], 540, 'Low pressure', 's') + T(400, 330, 'wind', 's').replace('y="330"', 'y="302"')
put(U, 'expl.5', body + T(400, 40, 'Wind blows from high towards low pressure', 't'))
#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

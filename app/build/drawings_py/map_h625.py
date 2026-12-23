"""Code-drawn set-up and 'spot it' pictures (batch h625), flat house look: dark outline, flat colour.
python3 app/build/drawings_py/map_h625.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, BLUE, GREEN, DG = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#3f8a3a'
W, CREAM, TAN, BROWN, STEEL, WOOD, WATER = '#ffffff', '#fff6e0', '#e3d3a0', '#a0693a', '#c9d3dc', '#c9a36a', '#bfe3f5'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def Pa(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def L(ps, w=4, col=INK, dash=None):
    return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def AR(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); h = 14
    return (L([(x1, y1), (x2 - 6 * math.cos(a), y2 - 6 * math.sin(a))], w, col) +
            P([(x2, y2), (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)), (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))], col, 2))
def title(s): return T(400, 40, s, 't')
def sun(x, y, r=26): return ''.join(L([(x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a)), (x + (r + 20) * math.cos(a), y + (r + 20) * math.sin(a))], 4, ORG) for a in [i * math.pi / 4 for i in range(8)]) + C(x, y, r, YEL)

# ---------- is-my-food-pure a5.1: cloth over a bowl, drops falling ----------
b = R(60, 380, 680, 30, WOOD, 6)
b += Pa('M250,400 C250,520 550,520 550,400Z', STEEL) + E(400, 400, 150, 22, '#9aa6b2') + E(400, 405, 120, 14, WATER, 3)
b += L([(150, 150), (650, 150)], 6, BROWN)
b += P([(220, 150), (580, 150), (580, 230), (540, 250), (500, 235), (400, 262), (300, 235), (260, 250), (220, 230)], '#fbf3e4', 4)
b += Pa('M330,262 L330,246 M400,262 L400,246', 'none', 3)
for x, y in ((400, 290), (394, 330), (404, 365)): b += Pa(f'M{x},{y-14} C{x-9},{y+2} {x-9},{y+10} {x},{y+10} C{x+9},{y+10} {x+9},{y+2} {x},{y-14}Z', WATER, 3)
b += T(400, 570, 'Cloth hung above a steel bowl') + T(640, 300, 'drops fall', 's', 'start') + AR(630, 296, 430, 315)
put('sci.food.is-my-food-pure.L5', 'setup.a5.1', b)

# ---------- junk-food g1.1: four reason cards ----------
b = ''
for i, (w, col) in enumerate((('AMOUNT', '#f6c744'), ('OFTEN', '#9ad07a'), ('WITH WHAT', '#9fd4f0'), ('MADE HOW', '#f4a98a'))):
    x = 40 + i * 185
    b += R(x, 190, 165, 230, col, 14) + R(x + 12, 202, 141, 206, 'none', 8, 2.5)
    b += T(x + 82, 316, w.split()[0], 't') + (T(x + 82, 350, w.split()[1], 't') if ' ' in w else '')
b += T(400, 500, 'Four reason cards in a row')
put('sci.food.junk-food.L5', 'setup.g1.1', b + title('The four reasons'))

# ---------- everyday-forces ch3.0: foil boat floating in basin ----------
b = Pa('M120,330 L680,330 L640,520 L160,520Z', '#dfe5ea') + E(400, 330, 280, 40, '#c9d3dc')
b += Pa('M140,350 L660,350 L632,505 L168,505Z', WATER, 4) + E(400, 350, 260, 26, '#d9effa', 3)
b += P([(310, 322), (490, 322), (462, 366), (338, 366)], '#e4e8ec', 4) + L([(310, 322), (490, 322)], 5, '#9aa6b2')
b += Pa('M250,365 C300,380 340,350 400,365 C460,380 500,350 550,365', 'none', 3, 'stroke-opacity=".5"')
b += T(560, 280, 'foil boat', 's', 'start') + AR(555, 285, 498, 322) + T(190, 560, 'basin of water', 's', 'start')
put('sci.forces.everyday-forces.L4', 'setup.ch3.0', b + title('A foil boat afloat'))

# ---------- habitats ch1.0: sunny balcony, ice cube on plate, clock ----------
b = R(0, 420, 800, 180, '#c8c2b4', 0) + L([(0, 420), (800, 420)], 5) + sun(690, 120, 40)
for x in range(60, 760, 70): b += L([(x, 420), (x - 10, 600)], 2.5, '#9a9486')
b += E(300, 470, 150, 40, W) + E(300, 466, 110, 26, '#f1ede2', 3)
b += R(255, 410, 90, 65, '#d9f0fa', 10, 4, 'fill-opacity=".85"') + L([(268, 425), (290, 422)], 4, W)
b += C(580, 440, 70, W) + C(580, 440, 6, INK)
for k in range(12): a = k * math.pi / 6; b += L([(580 + 56 * math.sin(a), 440 - 56 * math.cos(a)), (580 + 64 * math.sin(a), 440 - 64 * math.cos(a))], 3)
b += L([(580, 440), (580, 395)], 5) + L([(580, 440), (612, 455)], 4)
b += T(300, 540, 'ice cube on a plate') + T(580, 550, 'clock')
put('sci.habitats.habitats.L4', 'setup.ch1.0', b + title('Sunny balcony floor'))

# ---------- measuring a6.1: phone calculator divides price by mass; table ----------
b = R(40, 90, 270, 440, '#2b3150', 28) + R(58, 120, 234, 380, '#eef3f6', 8, 3) + R(72, 134, 206, 62, W, 6, 3)
b += T(84, 160, 'price ÷ mass', 's', 'start')
for r in range(4):
    for c in range(4): b += R(72 + c * 54, 214 + r * 58, 44, 48, ORG if c == 3 else '#dbe3ea', 8, 3)
b += T(95, 244, '7') + T(149, 244, '8') + T(203, 244, '9') + T(257, 244, '÷') + T(257, 302, '×') + T(257, 360, '−') + T(95, 418, '0') + T(257, 418, '=')
b += T(175, 560, 'phone calculator')
tx, ty = 360, 130
b += R(tx, ty, 400, 312, W, 8)
for i, h in enumerate(('Item', 'Price', 'Mass', 'Price per g')):
    pass
cols = [tx, tx + 110, tx + 200, tx + 290, tx + 400]
b += R(tx, ty, 400, 52, '#f6c744', 8)
for i, h in enumerate(('Item', 'Price', 'Mass', 'Result')): b += T((cols[i] + cols[i + 1]) / 2, ty + 36, h)
for r in range(1, 6):
    b += L([(tx, ty + 52 * r), (tx + 400, ty + 52 * r)], 3)
for c in cols[1:-1]: b += L([(c, ty), (c, ty + 312)], 3)
b += R(cols[3], ty + 52, 110, 260, '#d9f0c8', 0, 3)
b += T(560, 490, 'a table with a result column') + title('Price divided by mass')
put('sci.how-we-know.measuring-things.L4', 'setup.a6.1', b)

# ---------- enzymes p1.1: grains wrapped in damp cloth, tiny white tails ----------
b = R(0, 120, 800, 330, '#f3e6c8', 0, 0) + L([(120, 120), (120, 450)], 4, '#b5ab92') + R(40, 450, 720, 30, WOOD, 6) + L([(0, 450), (40, 450)], 4)
b += Pa('M200,440 C170,360 230,300 290,300 C350,300 410,360 380,440Z', '#a9c9e8') + Pa('M240,440 C235,390 260,350 290,330 M330,440 C335,390 320,350 290,330', 'none', 3, 'stroke-opacity=".5"')
b += Pa('M265,308 C262,270 318,270 315,308', '#a9c9e8') + Pa('M262,300 C240,265 235,255 232,262 M318,300 C340,270 345,260 350,266', '#a9c9e8', 4)
b += C(560, 270, 130, W, 5) + Pa('M440,350 L400,420', 'none', 3, 'stroke-dasharray="6 6"') + L([(395, 330), (458, 330)], 0)
for k, (x, y, r) in enumerate(((510, 235, 20), (565, 215, 160), (610, 260, 200), (530, 305, 120), (600, 320, 20), (470, 280, 80))):
    ex, ey = x + 12 * math.cos(math.radians(r)), y + 12 * math.sin(math.radians(r))
    b += L([(x, y), (x - 26 * math.cos(math.radians(r)), y - 26 * math.sin(math.radians(r)))], 9, INK) + L([(x, y), (x - 26 * math.cos(math.radians(r)), y - 26 * math.sin(math.radians(r)))], 4.5, W) + E(x, y, 15, 9, '#e8c872', 3, r)
b += T(290, 520, 'damp cloth in a warm corner') + T(560, 440, 'a close look at the grains', 's') + title('Sprouting in the warm')
put('sci.life-chemistry.enzymes.L4', 'setup.p1.1', b)

# ---------- light-in-space p1.0: pencil in clay on paper on windowsill ----------
b = R(0, 320, 800, 40, WOOD, 4) + R(0, 360, 800, 240, '#e6dcc4', 0, 0) + L([(0, 360), (800, 360)], 4)
b += R(200, 70, 400, 250, '#cfe9f7', 6, 6) + L([(400, 70), (400, 320)], 5) + L([(200, 195), (600, 195)], 5)
b += sun(100, 130, 30)
b += P([(220, 330), (470, 330), (520, 300), (270, 300)], W, 4)
b += E(360, 308, 38, 12, '#c98a6a') + R(354, 200, 12, 106, YEL, 2) + P([(354, 200), (366, 200), (360, 180)], '#f1d0a0', 2) + P([(357, 189), (363, 189), (360, 180)], INK, 1, '')
b += L([(354, 216), (366, 216)], 2.5)
b += T(400, 480, 'pencil in a lump of clay') + T(400, 515, 'on paper, on the windowsill', 's') + title('Morning light')
put('sci.light.light-in-space.L4', 'setup.p1.0', b)

# ---------- shadows a2.1: puppet at two distances in torch beam ----------
def puppet(x, y):
    return R(x - 14, y - 44, 28, 44, '#f2a65a', 6) + C(x, y - 58, 12, '#f6d08a') + R(x - 24, y, 48, 6, '#8c6a44', 2, 3)
def shadow(y, s): return f'<g transform="translate(720 {y}) scale({s})"><rect x="-14" y="-44" width="28" height="44" rx="6" fill="#4a4f66"/><circle cx="0" cy="-58" r="12" fill="#4a4f66"/></g>'
def row(y, px, s, lab):
    r = P([(110, y - 30), (700, y - 30 - 60 * s * 0.0 - (58 + 12) * s * 0 - 0), (700, y), (110, y - 8)], YEL, 0, 'fill-opacity=".22"')
    r += R(660, y - 150, 40, 156, '#e2dac6', 0, 0, 'fill-opacity="0"')
    r += R(40, y - 36, 62, 28, '#6a78a8', 6) + P([(102, y - 36), (122, y - 44), (122, y + 0), (102, y - 8)], YEL, 3)
    r += puppet(px, y - 6) + shadow(y - 4, s) + T(px, y + 34, lab, 's')
    return r
b = R(680, 60, 80, 500, '#e2dac6', 0, 4)
b += L([(30, 262), (680, 262)], 3, '#b5ab92') + L([(30, 502), (680, 502)], 3, '#b5ab92')
b += row(262, 240, 2.3, 'puppet close to the torch') + row(502, 520, 1.2, 'puppet far from the torch')
b += T(400, 580, 'the wall stays in the same place', 's')
put('sci.light.shadows.L4', 'setup.a2.1', b + title('Two distances, two shadows'))

# ---------- magnets ch1.0: staples in a 3 cm gap between two books ----------
b = R(40, 420, 720, 36, WOOD, 6)
b += R(120, 250, 160, 170, '#4aa3df', 6) + R(120, 250, 24, 170, '#2f7fb5', 0, 3) + R(520, 230, 170, 190, '#e8593b', 6) + R(520, 230, 24, 190, '#b9402a', 0, 3)
b += T(205, 340, 'book', 's') + T(612, 330, 'book', 's')
for x, rot in ((330, 8), (380, -6), (430, 4), (470, -10), (355, 0), (415, 0)):
    b +=  f'<g transform="rotate({rot} {x} 404)"><path d="M{x-20},410 v-16 h40 v16" fill="none" stroke="#7b8794" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>'
b += L([(280, 480), (520, 480)], 4) + L([(280, 468), (280, 492)], 4) + L([(520, 468), (520, 492)], 4)
b += T(400, 525, 'gap 3 cm') + T(400, 330, 'staples on the table', 's') + AR(400, 345, 400, 380)
put('sci.magnets.poles.L5', 'setup.ch1.0', b + title('Staples in a narrow gap'))

# ---------- sorting a3.2: three piles on newspaper ----------
import random
b = R(60, 80, 680, 460, '#efeadb', 6)
for y in range(150, 530, 22): b += L([(80, y), (720, y)], 2, '#cbc4ae')
b += R(80, 96, 640, 30, '#e5dfc9', 0, 0) + T(400, 118, 'NEWSPAPER', 's')
def pile(cx, cy, col, n, rr, seed, flat=False):
    rn = random.Random(seed); s = ''
    for _ in range(n):
        a, r = rn.random() * 6.28, rn.random() ** .5 * 70
        s += E(cx + r * math.cos(a), cy + r * math.sin(a) * .6, rr, rr * (.55 if flat else .9), col, 2, rn.random() * 180)
    return s
b += pile(180, 340, '#e8b23a', 70, 7, 1) + pile(400, 340, '#9a9a9a', 20, 11, 2) + pile(620, 340, '#7aa84a', 28, 12, 3, True)
b += R(110, 190, 140, 40, W, 6, 3) + T(180, 218, 'DAL') + R(330, 190, 140, 40, W, 6, 3) + T(400, 218, 'STONES') + R(550, 190, 140, 40, W, 6, 3) + T(620, 218, 'LEAVES')
put('sci.materials.sorting-materials.L3', 'setup.a3.2', b + title('Three small piles'))

# ---------- motion a1.2: coin measured from window, arrow to door ----------
b = R(0, 440, 800, 160, '#e6dcc4', 0, 0) + L([(0, 440), (800, 440)], 4)
b += R(40, 140, 130, 300, '#cfe9f7', 4, 5) + L([(105, 140), (105, 440)], 4) + L([(40, 290), (170, 290)], 4) + T(105, 120, 'window')
b += R(630, 120, 130, 320, '#b98150', 4, 5) + C(735, 290, 7, YEL, 3) + T(695, 100, 'door')
b += C(380, 456, 22, '#d8dde2') + C(380, 456, 14, 'none', 2) + T(380, 520, 'coin')
b += L([(170, 400), (170, 480)], 5) + AR(170, 470, 355, 470, RED, 6) + T(262, 575, 'measured from the window, towards the door')
put('sci.motion.describing-motion.L4', 'setup.a1.2', b + title('Measured from the window'))

# ---------- motion ch1.0: toy car on a ramp, bottle cap of water taped on its roof, tray ----------
b = R(40, 500, 720, 30, WOOD, 6)
b += P([(80, 500), (500, 500), (500, 260)], '#d9c08a', 5) + L([(80, 500), (500, 260)], 6, '#8c6a44')
b += R(520, 470, 220, 20, '#9aa6b2', 5) + R(520, 450, 10, 40, '#9aa6b2', 0, 3) + R(730, 450, 10, 40, '#9aa6b2', 0, 3)
a = math.degrees(math.atan2(-240, 420))
car = (R(-45, -34, 90, 22, '#e8593b', 6) + P([(-24, -34), (-14, -54), (22, -54), (32, -34)], '#e8593b', 4) + C(-26, -10, 12, '#3a3f58') + C(26, -10, 12, '#3a3f58')
       + R(-14, -64, 28, 10, '#c9d3dc', 3, 3) + R(-10, -72, 20, 10, WATER, 2, 2))
b += f'<g transform="translate(250 394) rotate({a:.1f})">{car}</g>'
b += T(250, 230, 'car with a bottle cap of water taped on top') + T(630, 440, 'tray at the bottom', 's')
put('sci.motion.describing-motion.L4', 'setup.ch1.0', b + title('Down the ramp'))

# ---------- order-and-chaos a1.0: squared paper, one square coloured in middle of top row ----------
b = R(100, 100, 600, 400, W, 4)
n = 15; cw = 600 / n; ch = 400 / 10
for i in range(n + 1): b += L([(100 + i * cw, 100), (100 + i * cw, 500)], 2, '#9fc0d8')
for j in range(11): b += L([(100, 100 + j * ch), (700, 100 + j * ch)], 2, '#9fc0d8')
b += R(100 + 7 * cw, 100, cw, ch, '#222a50', 0, 2) + R(100, 100, 600, 400, 'none', 4)
b += T(400, 545, 'one square coloured, in the middle of the top row')
put('sci.order-chaos.order-and-chaos.L4', 'setup.a1.0', b + title('Squared paper'))

# ---------- landforms / structure of earth g1.0: twelve cards in a pile, clue side up ----------
def cardpile():
    b = ''; rn = random.Random(4)
    for i in range(12):
        x, y, r = 400 + (i - 6) * 3 + rn.uniform(-6, 6), 290 + (i - 6) * 3 + rn.uniform(-5, 5), rn.uniform(-5, 5)
        b += f'<g transform="rotate({r:.1f} {x:.0f} {y:.0f})"><rect x="{x - 150:.0f}" y="{y - 100:.0f}" width="300" height="200" rx="14" fill="{W}" stroke="{INK}" stroke-width="4"/></g>'
    b += T(400, 270, 'CLUE', 't') + L([(290, 295), (510, 295)], 3, '#b5ab92') + L([(290, 325), (510, 325)], 3, '#b5ab92') + L([(290, 355), (450, 355)], 3, '#b5ab92')
    return b + T(400, 530, 'twelve cards cut out, clue side up')
for u in ('sci.planet-earth.landforms.L5', 'sci.planet-earth.structure-of-earth.L5'):
    put(u, 'setup.g1.0', cardpile() + title('A pile of clue cards'))

# ---------- rocks a5.0: four cloths in a stack, a book at each end of the table ----------
b = R(60, 400, 680, 30, WOOD, 6) + R(100, 430, 24, 150, '#a77d44', 3) + R(676, 430, 24, 150, '#a77d44', 3)
b += R(80, 300, 100, 100, '#4aa3df', 6) + R(80, 300, 18, 100, '#2f7fb5', 0, 3) + R(620, 300, 100, 100, '#e8593b', 6) + R(620, 300, 18, 100, '#b9402a', 0, 3)
for i, col in enumerate(('#f6c744', '#e8593b', '#5fae4a', '#8a4fb3')):
    y = 396 - i * 20; b += P([(215, y), (585, y), (595, y - 16), (225, y - 16)], col, 3)
b += T(130, 280, 'book') + T(670, 280, 'book') + T(400, 240, 'four cloths laid flat in a stack') + title('Cloths and books')
put('sci.planet-earth.rocks.L4', 'setup.a5.0', b)

# ---------- stars ch1.2: a hole covered with red plastic, another with blue ----------
b = ''
for x, col, nm in ((100, '#e8593b', 'red plastic'), (440, '#4aa3df', 'blue plastic')):
    b += R(x, 130, 260, 340, '#3a3f58', 10) + C(x + 130, 270, 62, '#12162e', 4)
    b += R(x + 78, 218, 104, 104, col, 6, 4, 'fill-opacity=".8"') + T(x + 130, 520, nm)
b += T(400, 100, 'a hole in dark card, covered with coloured plastic', 's')
put('sci.sky.stars-and-galaxies.L4', 'setup.ch1.2', b + title('Two covered holes'))

# ---------- sun-moon-stars a3.0: table, three days across, rows first/second high tide ----------
b = R(100, 120, 600, 340, W, 8) + R(100, 120, 600, 56, '#f6c744', 8)
b += L([(100, 176), (700, 176)], 4) + L([(100, 318), (700, 318)], 4)
b += L([(300, 120), (300, 460)], 4) + L([(450, 120), (450, 460)], 4) + L([(580, 120), (580, 460)], 4)
for x, s in ((375, 'Day 1'), (515, 'Day 2'), (640, 'Day 3')): b += T(x, 158, s)
b += T(200, 255, 'First', 't') + T(200, 285, 'high tide') + T(200, 395, 'Second', 't') + T(200, 425, 'high tide')
b += T(400, 520, 'times to be filled in each day')
put('sci.sky.sun-moon-stars.L4', 'setup.a3.0', b + title('Tide table'))

# ---------- adding-waves a1.2: blue dots where solid ring crosses dashed ring ----------
x1, x2, cy, r1, r2 = 280, 520, 320, 150, 190
b = f'<circle cx="{x1}" cy="{cy}" r="{r1}" fill="none" stroke="{INK}" stroke-width="5"/>' + f'<circle cx="{x2}" cy="{cy}" r="{r2}" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>'
d = x2 - x1; a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d); h = math.sqrt(r1 ** 2 - a ** 2); px = x1 + a
for sg in (1, -1): b += C(px, cy + sg * h, 11, BLUE, 4)
b += C(x1, cy, 10, INK) + C(x2, cy, 10, RED) + T(x1, cy + 34, 'dot A', 's') + T(x2, cy + 34, 'dot B', 's')
b += T(400, 560, 'solid ring from A, dashed ring from B, blue dots where they cross', 's')
put('sci.sound.adding-waves.L5', 'setup.a1.2', b + title('Where the rings cross'))

# ---------- noise ch1.2: card tube bent into a zigzag fitted over a window ----------
b = R(560, 90, 190, 440, '#e2dac6', 0, 4) + R(590, 150, 130, 320, '#cfe9f7', 4, 5) + T(655, 130, 'window')
tube = [(130, 230), (230, 330), (330, 230), (430, 330), (530, 330), (590, 310)]
b += L(tube, 34, INK) + L(tube, 24, '#d9b77a')
for p in tube[1:4]: b += C(p[0], p[1], 9, '#fff6e0', 3)
b += T(300, 420, 'card tube bent in a zigzag') + T(300, 460, 'a gap at each bend', 's')
b += AR(250, 400, 235, 345) + AR(350, 400, 332, 250)
put('sci.sound.noise-and-ears.L5', 'setup.ch1.2', b + title('A zigzag tube at the window'))

# ---------- noise ch2.1: phone on vibrate under a pillow, pad of folded towel around it ----------
b = R(60, 400, 680, 40, WOOD, 6)
b += R(150, 330, 500, 70, '#e8e2f2', 10) + P([(150, 380), (650, 380), (650, 400), (150, 400)], '#d9d0ec', 3)
b += R(250, 400, 300, 0.1, 'none', 0, 0)
b += R(300, 320, 200, 70, '#fff6e0', 0, 0, 'fill-opacity="0"')
b += Pa('M180,330 C180,250 330,230 400,240 C470,230 620,250 620,330Z', '#cfd8f5') + T(400, 300, 'pillow')
b += R(300, 340, 200, 60, '#f4c28a', 8, 4, 'fill-opacity=".9"') + R(300, 360, 200, 6, '#d9a06a', 0, 2) + R(300, 380, 200, 6, '#d9a06a', 0, 2) + R(365, 350, 70, 40, '#2b3150', 6, 3) + L([(345, 360), (345, 380)], 3) + L([(455, 360), (455, 380)], 3) + T(540, 372, 'phone', 's', 'start') + T(262, 372, 'towel', 's', 'end')
b += R(375, 410, 50, 22, '#2b3150', 5, 3) if False else ''
b += T(400, 500, 'phone on vibrate under the pillow, with a pad of folded towel around it', 's')
put('sci.sound.noise-and-ears.L5', 'setup.ch2.1', b + title('Phone under a pillow'))

# ---------- history of astronomy a3.2: a planet's path as a loop among stars with date scale ----------
b = R(250, 40, 300, 520, '#2b3150', 36) + R(268, 80, 264, 400, '#12162e', 8, 3)
import random as _r
rn = _r.Random(9)
for _ in range(26): b += C(rn.randint(285, 515), rn.randint(100, 460), 2.5, W, 0)
path = 'M290,330 C340,320 400,300 440,270 C480,235 470,190 430,195 C390,205 400,270 450,300 C490,325 500,345 515,350'
b += f'<path d="{path}" fill="none" stroke="{YEL}" stroke-width="6" stroke-linecap="round"/>'
b += C(290, 330, 8, ORG, 3) + T(300, 372, 'start', 's', 'start')
b += L([(285, 440), (515, 440)], 4, W) 
for k in range(5): b += L([(290 + k * 55, 430), (290 + k * 55, 450)], 3, W)
b += T(400, 470, 'date', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#12162e"')
b += T(400, 540, 'phone screen', 's').replace('class="s"', 'class="s"')
put('sci.sky.history-of-astronomy.L4', 'setup.a3.2', b )

# ---------- microbes c2.0: a gut crowded with many colours of dots, one red dot circled ----------
rn = _r.Random(3)
b = Pa('M120,200 C120,120 330,120 400,170 C470,120 680,120 680,200 C680,280 520,260 480,300 C440,340 600,360 600,430 C600,520 360,500 330,440 C300,380 400,330 300,300 C220,280 120,290 120,200Z', '#f5c9b8', 5)
cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#8a4fb3', '#f28c28', '#ffffff']
for _ in range(160):
    x, y = rn.randint(130, 670), rn.randint(130, 490)
    b += f'<circle cx="{x}" cy="{y}" r="6" fill="{rn.choice(cols[1:])}" stroke="{INK}" stroke-width="1.5"/>' if False else ''
dots = []
for _ in range(400):
    x, y = rn.randint(130, 670), rn.randint(130, 500)
    dots.append((x, y))
b += '<clipPath id="gut"><path d="M120,200 C120,120 330,120 400,170 C470,120 680,120 680,200 C680,280 520,260 480,300 C440,340 600,360 600,430 C600,520 360,500 330,440 C300,380 400,330 300,300 C220,280 120,290 120,200Z"/></clipPath><g clip-path="url(#gut)">'
for x, y in dots: b += f'<circle cx="{x}" cy="{y}" r="7" fill="{rn.choice(cols[1:6])}" stroke="{INK}" stroke-width="1.5"/>'
b += '</g>' + Pa('M120,200 C120,120 330,120 400,170 C470,120 680,120 680,200 C680,280 520,260 480,300 C440,340 600,360 600,430 C600,520 360,500 330,440 C300,380 400,330 300,300 C220,280 120,290 120,200Z', 'none', 5)
b += C(410, 190, 8, RED, 2) + f'<circle cx="410" cy="190" r="24" fill="none" stroke="{RED}" stroke-width="5"/>' + T(560, 90, 'one red dot, circled', 's') + AR(520, 100, 432, 175)
b += T(400, 570, 'a gut crowded with microbes of many kinds', 's')
put('sci.microorganisms.microbes-everywhere.L5', 'setup.c2.0', b + title('The crowd inside a gut'))

# ---------- spot: solar panel on a rooftop tilted to the sky, water tank beside ----------
b = R(0, 440, 800, 160, '#cfc6b0', 0, 0) + L([(0, 440), (800, 440)], 5) + R(0, 420, 800, 22, '#b5ab92', 0, 4)
b += sun(120, 110, 34)
b += R(560, 250, 110, 140, '#2b3a5a', 12) if False else ''
b += E(615, 400, 55, 12, '#9aa6b2', 3) + R(560, 270, 110, 130, '#3b6ea8', 10) + L([(560, 330), (670, 330)], 3, '#9fc7e8') + L([(560, 300), (670, 300)], 2, '#9fc7e8') + E(615, 270, 55, 14, '#4a82bf', 4) + R(600, 245, 30, 15, '#9aa6b2', 4) + R(570, 400, 10, 30, '#8c93a6', 0, 3) + R(650, 400, 10, 30, '#8c93a6', 0, 3)
pn = P([(190, 430), (400, 430), (480, 330), (270, 330)], '#2f5ea0', 5)
b += P([(180, 430), (400, 430), (470, 320), (250, 320)], '#2f5ea0', 5)
for t in (.33, .66): b += L([(180 + (400 - 180) * 0 + 0, 0)], 0) if False else L([(250 + (180 - 250) * t, 320 + 110 * t), (470 + (400 - 470) * t, 320 + 110 * t)], 3, '#9fc7e8')
for t in (.25, .5, .75): b += L([(250 + 220 * t, 320), (180 + 220 * t, 430)], 3, '#9fc7e8')
b += L([(235, 430), (205, 465)], 8, '#8c93a6') + L([(360, 430), (390, 465)], 8, '#8c93a6') if False else ''
b += AR(160, 200, 255, 290, ORG, 5) + T(400, 530, 'solar panel tilted to face the sky') + T(615, 450 + 80, 'water tank', 's') if False else ''
b += T(330, 290, 'solar panel, tilted', 's') + T(615, 480, 'water tank', 's') + T(400, 560, 'on a flat rooftop')
put('sci.light.light-in-space.L4', 'spot.4', b)

# ---------- spot: coir doormat at a flat's door with a pair of chappals ----------
b = R(150, 40, 500, 340, '#b98150', 8, 5) + R(190, 80, 180, 260, '#a06c3e', 6, 3) + R(430, 80, 180, 260, '#a06c3e', 6, 3) + C(400, 215, 9, YEL, 3)
b += R(0, 380, 800, 220, '#d8d1c0', 0, 0) + L([(0, 380), (800, 380)], 5)
b += P([(220, 420), (580, 420), (620, 500), (180, 500)], '#8a6a44', 5)
for k in range(10): b += L([(230 + k * 38, 428), (210 + k * 44, 492)], 2.5, '#6b4f30')
b += T(400, 462, 'WELCOME', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#6b4f30;font-size:30px"') if False else ''
for x in (660, 720):
    b += Pa(f'M{x-20},520 C{x-24},470 {x+24},470 {x+20},520 C{x+20},545 {x-20},545 {x-20},520Z', '#e8593b', 4) + Pa(f'M{x-8},480 L{x},506 L{x+8},480', 'none', 4)
b += T(400, 545, 'coir doormat', 's') + T(690, 575, 'chappals', 's')
put('sci.materials.properties.L1', 'spot.2', b)

# ---------- spot: wet road at night with long streaks under each street lamp ----------
b = R(0, 0, 800, 600, '#1c2244', 0, 0) + R(0, 330, 800, 270, '#2a3052', 0, 0) + L([(0, 330), (800, 330)], 4, '#3b4470')
for x in (150, 400, 650):
    b += L([(x, 330), (x, 110)], 8, '#6a78a8') + L([(x, 110), (x + 40, 100)], 6, '#6a78a8') + C(x + 44, 100, 14, '#ffe9a0', 3)
    b += f'<polygon points="{x+44-60},{500} {x+44+60},{500} {x+44+8},{340} {x+44-8},{340}" fill="#ffe9a0" fill-opacity=".35"/>'
    for k in range(7):
        yy = 345 + k * 26; w = 36 - k * 3
        b += L([(x + 44 - w, yy), (x + 44 + w, yy)], 5 - 0.3 * k, '#ffe9a0')
b += L([(0, 580), (800, 580)], 0) + T(400, 560, 'wet road, lamp light stretched in long streaks', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1c2244"')
put('sci.light.reflection.L4', 'spot.0', b + T(400, 40, 'A wet road at night', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1c2244"'))

# ---------- spot: dry stone step with first raindrops making dark spots in clumps and gaps ----------
b = P([(80, 200), (720, 200), (780, 330), (20, 330)], '#cfc6b0', 5) + R(20, 330, 760, 120, '#b9b09a', 0, 5) + R(0, 450, 800, 150, '#cfd8c0', 0, 0) + L([(0, 450), (800, 450)], 4)
rn = _r.Random(12)
cl = [(220, 260, 9), (240, 280, 7), (200, 275, 6), (480, 240, 8), (500, 262, 7), (465, 262, 5), (530, 245, 6), (600, 290, 3), (330, 225, 2)]
for x, y, n in cl: pass
for cx, cy, n in ((220, 265, 9), (500, 255, 10), (610, 285, 3)):
    for _ in range(n): b += E(cx + rn.randint(-32, 32), cy + rn.randint(-18, 18), rn.randint(5, 9), rn.randint(3, 5), '#6f6a5c', 2)
b += E(360, 240, 6, 3, '#6f6a5c', 2) + E(110, 235, 6, 3, '#6f6a5c', 2) + E(700, 230, 5, 3, '#6f6a5c', 2)
for x in (180, 300, 420, 540, 660): b += L([(x, 60), (x - 8, 100)], 4, BLUE) + L([(x + 60, 110), (x + 52, 150)], 4, BLUE)
b += T(400, 390, 'dry stone step, the first raindrops') + T(400, 560, 'dark spots in clumps, with gaps between', 's') + title('First drops of rain')
put('sci.order-chaos.chance.L4', 'spot.1', b)

# ---------- spot: a white TV dish on a flat roof, pointing to a satellite ----------
b = R(0, 460, 800, 140, '#cfc6b0', 0, 0) + L([(0, 460), (800, 460)], 5) + R(0, 440, 800, 22, '#b5ab92', 0, 4)
b += L([(280, 440), (280, 380)], 10, '#8c93a6') + L([(280, 380), (320, 430)], 8, '#8c93a6')
b += f'<g transform="translate(280 345) rotate(-35)">' + Pa('M-60,-40 C-10,-60 -10,60 -60,40 C-45,15 -45,-15 -60,-40Z', W, 5) + L([(-8, 0), (60, 0)], 5) + C(62, 0, 8, '#e8593b', 3) + '</g>'
b += L([(300, 330), (560, 130)], 4, INK, '10 8') 
b += R(540, 100, 70, 36, '#c9d3dc', 4, 4, 'transform="rotate(-20 575 118)"') + R(480, 108, 52, 20, '#3b6ea8', 2, 3, 'transform="rotate(-20 506 118)"') + R(612, 82, 52, 20, '#3b6ea8', 2, 3, 'transform="rotate(-20 638 92)"')
b += T(575, 170, 'satellite', 's') + T(280, 520, 'TV dish on a flat roof') + title('Pointing at the sky')
put('sci.sky.solar-system.L5', 'spot.1', b)


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

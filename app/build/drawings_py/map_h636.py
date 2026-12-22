"""Code-drawn set-up pictures and 'spot it' pictures (batch h636) for Science units: simple objects, tables and plans.
Everything is a flat diagram of everyday things; no people, no real places.
python3 app/build/drawings_py/map_h636.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

out = {}
CREAM, PAPER, WOOD, TABLE, WATER, GREY, GREEN, RED, ORG, YEL, BLUE = '#fff6e0', '#fffdf5', '#d9a566', '#e8c48a', '#8fc5ea', '#b9bccb', '#5fae4a', '#e8593b', '#f28c28', '#f6c744', '#4aa3df'
CLAY, STEEL, BRONZE = '#d9774a', '#c9ced8', '#b07a3a'
def put(uid, key, body, ttl='', dy=0): out[f'{uid}__{key}'] = wrap((G(body, 0, dy) if dy else body) + (title(ttl) if ttl else ''))
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 40, s, 't')
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def P(ps, f, sw=4): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def D(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def L(x1, y1, x2, y2, col=INK, w=4, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def G(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def table(y=400): return R(0, y, 800, 600 - y, TABLE, 0, 0) + L(0, y, 800, y, INK, 4)
def lines(x, y, w, n=2, gap=14, col='#9aa0b4'): return ''.join(L(x, y + i * gap, x + w * (1 if i < n - 1 else .6), y + i * gap, col, 3) for i in range(n))
def tickmark(x, y, s=1): return D(f'M{x-14*s},{y} L{x-4*s},{y+11*s} L{x+16*s},{y-14*s}', 'none', 7 * s, '#2a9d5c')
def clock(x, y, r=34):
    return C(x, y, r, 'white', 4) + L(x, y, x, y - r * .65, INK, 4) + L(x, y, x + r * .5, y + r * .2, INK, 4) + C(x, y, 3, INK, 0)
def sheet(x, y, w, h, rot=0, f=PAPER): return G(R(-w / 2, -h / 2, w, h, f, 3), x, y, 1, rot)

# ---------- states: four shapes on the plate ----------
U = 'sci.states.solids-liquids-gases.L4'
b = table(230) + E(400, 360, 330, 130, 'white', 5) + E(400, 360, 270, 96, '#eef0f6', 3)
b += D('M150,390 Q215,340 285,390 Q215,408 150,390Z', '#e8d29a')
b += ''.join(R(332, 270 + i * 36, 66, 36, c, 0, 4) for i, c in enumerate(['#e8593b', '#f6c744', '#4aa3df'])) 
b += D('M450,380 C440,342 480,322 505,340 C535,335 548,365 530,388 C510,408 462,406 450,380Z', '#c98a5a')
b += E(640, 385, 82, 26, '#8fc5ea', 4) + D('M600,379 Q620,371 640,377', 'none', 3, 'white')
b += T(215, 540, 'flat heap') + T(365, 540, 'tower') + T(495, 540, 'lumpy mass') + T(640, 540, 'puddle')
put(U, 'setup.a3.2', b, 'Four shapes on the plate')

# ---------- dark matter: three labels ----------
U = 'sci.story-of-universe.dark-matter-and-energy.L5'
b = table(180)
for x, y, rot, s, col in ((145, 340, -5, 'Measured', '#bfe3f5'), (400, 380, 3, 'Best explanation so far', '#ffe9a8'), (660, 340, -3, 'Nobody knows', '#e3d0f0')):
    w = 200 if len(s) < 14 else 270
    b += G(R(-w / 2, -48, w, 96, col, 8, 4), x, y, 1, rot) + G(T(0, 8, s, 's'), x, y, 1, rot)
put(U, 'setup.g1.0', b, 'Three paper labels')

# ---------- unfinished theories: one sheet against a ruler ----------
U = 'sci.the-very-small.unfinished-theories.L5'
b = table(260) + R(130, 330, 560, 70, '#f6e08a', 3, 4)
for i in range(0, 56):
    x = 150 + i * 9.6; h = 30 if i % 10 == 0 else 20 if i % 5 == 0 else 12
    b += L(x, 330, x, 330 + h, INK, 2.5)
for i, n in enumerate(range(0, 6)):
    b += T(150 + i * 96, 392, str(n), 's')
b += R(148.5, 250, 3, 80, '#6b6f86', 0, 1.5)
b += T(210, 215, 'one sheet of paper, edge on', 's', 'start') + L(200, 210, 156, 260, INK, 3) + T(400, 500, 'its thickness is smaller than one small mark', 's')
put(U, 'setup.ch1.0', b, 'A sheet against a ruler')

# ---------- waves of matter: dots strips ----------
U = 'sci.the-very-small.waves-of-matter.L5'
rn = random.Random(3)
b = ''
b += R(80, 100, 640, 140, PAPER, 6, 4) + R(80, 310, 640, 140, PAPER, 6, 4)
for i in range(10): b += C(rn.uniform(100, 700), rn.uniform(120, 220), 6, INK, 0)
n = 0
rn = random.Random(7)
while n < 60:
    cx = rn.choice([190, 190, 400, 400, 400, 610, 610]); x = rn.gauss(cx, 20)
    if 95 < x < 705: b += C(x, rn.uniform(325, 435), 5, INK, 0); n += 1
b += T(400, 275, '10 dots', 's') + T(400, 485, '60 dots', 's')
put(U, 'setup.a1.3', b, 'Few dots, then many dots')

# ---------- waves of matter: empty table ----------
U = 'sci.the-very-small.waves-of-matter.L5'
def grid(x, y, cw, rh, cols, rows, head=None):
    """a table: cols x rows cells of size cw x rh; the first row and first column are headings"""
    w, h = cw * cols, rh * rows
    b = R(x, y, w, h, PAPER, 6, 4) + R(x, y, w, rh, '#e3d0f0', 6, 4) + R(x, y, cw, h, '#e3d0f0', 6, 4) + R(x, y, w, h, 'none', 6, 4)
    for i in range(1, cols): b += L(x + i * cw, y, x + i * cw, y + h, INK, 3)
    for j in range(1, rows): b += L(x, y + j * rh, x + w, y + j * rh, INK, 3)
    return b
b = grid(100, 130, 200, 110, 3, 3)
b += T(400, 193, 'place') + T(600, 193, 'wavelength') + T(200, 303, 'bump') + T(200, 413, 'steady wave')
put(U, 'setup.a2.2', b, 'A table to fill in', 20)

# ---------- rainwater: five spots, soaked in or ran away ----------
U = 'sci.water.rainwater-harvesting.L3'
b = grid(90, 70, 200, 70, 3, 6)
b += T(190, 113, 'spot') + T(390, 113, 'soaked in') + T(590, 113, 'ran away')
for j in range(5): b += T(190, 183 + j * 70, 'spot ' + str(j + 1))
b += tickmark(390, 175, 1.2) + D('M570,175 L615,175 M598,160 L615,175 L598,190', 'none', 6, '#2f6fb0')
b += clock(740, 545, 30) + T(250, 548, 'tick = soaked in', 's') + T(480, 548, 'arrow = ran away', 's')
put(U, 'setup.a2.2', b, 'Where did the rain go?')

# ---------- water at home: bucket, old tyre, flower-pot plate ----------
U = 'sci.water.water-at-home.L1'
b = R(0, 380, 800, 220, '#d9c9a0', 0, 0) + L(0, 380, 800, 380, INK, 4)
# bucket
b += P([(90, 250), (260, 250), (240, 470), (110, 470)], '#6aa0d8') + E(175, 250, 85, 18, '#3d6fa8') + E(175, 256, 78, 13, WATER, 3) + D('M90,250 C100,160 250,160 260,250', 'none', 4)
b += E(175, 470, 65, 10, '#4a78b0', 3).replace('<ellipse', '<ellipse opacity="0"', 1)
# tyre
b += E(430, 470, 140, 55, '#3a3d4a', 5) + E(430, 455, 140, 55, '#4a4d5a', 5) + E(430, 450, 82, 28, '#4a4d5a', 4) + E(430, 450, 74, 24, WATER, 3) + D('M395,448 Q420,440 445,446', 'none', 3, 'white')
# plate (saucer) of a flower pot
b += E(670, 465, 100, 30, '#d9774a', 5) + E(670, 458, 82, 20, WATER, 3) + D('M640,455 Q665,448 690,453', 'none', 3, 'white')
b += T(175, 540, 'bucket') + T(430, 560, 'old tyre') + T(670, 540, 'flower-pot plate')
put(U, 'spot.4', b, 'Water standing in the lane')

# ---------- climate: phone forecast and a notebook of weather ----------
U = 'sci.weather.climate-change.L4'
def sun(x, y, r=14):
    return ''.join(L(x + math.cos(a) * (r + 4), y + math.sin(a) * (r + 4), x + math.cos(a) * (r + 10), y + math.sin(a) * (r + 10), '#f2a516', 3) for a in [k * math.pi / 4 for k in range(8)]) + C(x, y, r, YEL, 3)
def cloud(x, y, s=1, col='#e8edf5'): return G(D('M-26,10 C-38,10 -38,-8 -24,-8 C-22,-24 6,-26 10,-10 C26,-14 34,6 22,10Z', col, 3.5), x, y, s)
def rain(x, y, s=1): return cloud(x, y, s, '#aab4c8') + ''.join(L(x + dx * s, y + 18 * s, x + (dx - 4) * s, y + 32 * s, BLUE, 3.5) for dx in (-14, 0, 14))
b = R(60, 90, 220, 440, '#2a2f45', 30, 5) + R(76, 130, 188, 360, '#bfe3f5', 6, 3) + C(170, 112, 5, '#555a75', 0)
b += T(170, 175, 'Tomorrow', 's') + sun(150, 270, 30) + cloud(190, 290, 1.5)
b += R(110, 430, 40, 40, 'white', 6, 3) + R(190, 430, 40, 40, 'white', 6, 3) + D('M110,450 Q130,436 150,450', 'none', 3) 
b = b.replace(R(110, 430, 40, 40, 'white', 6, 3) + R(190, 430, 40, 40, 'white', 6, 3) + D('M110,450 Q130,436 150,450', 'none', 3), '')
b += R(330, 90, 410, 440, '#f6efdd', 8, 5) + L(380, 90, 380, 530, '#e8593b', 3)
for i in range(7): b += C(380, 120 + i * 62, 7, '#cfc6ad', 2)
b += T(560, 140, 'A month of past weather', 's')
kinds = [sun, lambda x, y: cloud(x, y, .55), lambda x, y: rain(x, y, .5)]
rn = random.Random(11)
for k in range(30):
    cx, cy = 425 + (k % 6) * 56, 185 + (k // 6) * 68
    b += R(cx - 25, cy - 28, 50, 58, 'white', 4, 2.5)
    b += (sun(cx, cy, 9) if rn.random() < .4 else cloud(cx, cy, .55) if rn.random() < .5 else rain(cx, cy - 3, .5))
put(U, 'spot.1', b, 'Forecast and a month of weather')

# ---------- clouds: the strip with three coloured bands ----------
U = 'sci.weather.clouds-and-rain.L4'
b = R(250, 90, 140, 420, '#fffdf5', 6, 4)
for i, (y, col, nm) in enumerate(((90, '#e8593b', 'high'), (230, '#f6c744', 'middle'), (370, '#4aa3df', 'low'))):
    b += R(250, y, 140, 140, col, 0, 4)
b += R(250, 90, 140, 420, 'none', 6, 5)
for y, nm, col in ((160, 'high band', '#e8593b'), (300, 'middle band', '#f6c744'), (440, 'low band', '#4aa3df')):
    b += L(400, y, 450, y, INK, 4) + T(465, y + 8, nm, 's', 'start')
put(U, 'setup.a3.1', b, 'One strip, three colours')

# ---------- monsoon: twelve cards in a pile, question side up ----------
U = 'sci.weather.monsoon-and-oceans.L5'
b = table(200)
rn = random.Random(4)
pile = ''
for i in range(12):
    x, y, rot = rn.uniform(-40, 40), rn.uniform(-30, 30), rn.uniform(-14, 14)
    pile += G(R(-90, -60, 180, 120, PAPER if i % 2 else '#fff0c4', 8, 4) + D('M-60,-34 L60,-34 M-60,-14 L40,-14', 'none', 3, '#9aa0b4'), x, y, 1, rot)
pile += G(R(-90, -60, 180, 120, '#fffdf5', 8, 4) + '<text x="0" y="28" text-anchor="middle" style="font:700 90px sans-serif;fill:#8a4fb3">?</text>', 8, 5, 1, 4)
b += G(pile, 400, 370, 1.5)
put(U, 'setup.g1.0', b, 'Twelve cards, question side up')

# ---------- edge of life: eight paper slips ----------
U = 'sci.what-is-life.edge-of-life.L5'
b = table(120)
for i in range(8):
    x, y = 130 + (i % 4) * 185, 250 + (i // 4) * 170
    rot = (-5, 3, -2, 5, 4, -3, 2, -4)[i]
    b += G(R(-75, -55, 150, 110, '#fffdf5', 4, 4) + L(-50, -22, 50, -22, '#9aa0b4', 3) + L(-50, 0, 50, 0, '#9aa0b4', 3) + L(-50, 22, 10, 22, '#9aa0b4', 3), x - 5, y, 1, rot)
put(U, 'setup.a6.0', b, 'Eight slips of paper')

# ---------- air: oil tin with one hole, glugging stream ----------
U = 'sci.air.air-around-us.L4'
b = table(470)
tin = R(-70, -90, 140, 180, '#d9a02a', 6, 5) + R(-70, -90, 140, 26, '#c48a1a', 6, 4) + R(-50, -50, 100, 90, '#f6e2a0', 4, 3) + E(0, -90, 24, 7, '#8a6a1a', 3)
b += G(tin, 250, 250, 1, 62)
b += C(331, 208, 6, INK, 0)
b += E(520, 470, 110, 26, '#c9ced8', 4) + D('M410,470 L430,540 L610,540 L630,470', '#c9ced8', 4) + E(520, 470, 100, 20, '#9fa5b5', 3)
b += D('M332,210 Q420,200 470,445', 'none', 11, '#e8b830', 'stroke-dasharray="46 26"')
put(U, 'spot.3', b + T(250, 400, 'oil tin, one hole', 's') + T(520, 575, 'bowl', 's'), 'Oil comes out in jerks')

# ---------- air: paper strip, sea line at the bottom, a mark every centimetre ----------
U = 'sci.air.air-around-us.L5'
b = R(330, 60, 140, 500, PAPER, 4, 4)
b += D('M300,545 q20,-14 40,0 t40,0 t40,0 t40,0 t40,0 t40,0', 'none', 6, BLUE) + T(400, 592, 'sea level', 's')
for i in range(0, 11):
    y = 520 - i * 45
    b += L(330, y, 330 + (50 if i % 5 == 0 else 30), y, INK, 3.5)
    if i % 5 == 0: b += T(500, y + 7, f'{i * 1} cm', 's') if False else ''
b += T(300, 520, '0', 's', 'end') + T(300, 295, '5', 's', 'end')
b = b.replace(T(300, 520, '0', 's', 'end'), T(318, 527, '0', 's', 'end')).replace(T(300, 295, '5', 's', 'end'), T(318, 302, '5', 's', 'end') + T(318, 77, '10', 's', 'end'))
put(U, 'setup.a4.0', b, 'A strip marked every centimetre')

# ---------- changes: clay pots in a market, wet clay beside them ----------
U = 'sci.changes.reversible-and-irreversible.L2'
def pot(x, y, s=1, col=CLAY):
    return G(D('M-34,-50 C-60,-30 -62,30 -30,50 L30,50 C62,30 60,-30 34,-50Z', col, 4) + E(0, -50, 34, 9, '#b85f36', 4) + D('M-52,-6 Q0,6 52,-6', 'none', 3, '#b85f36'), x, y, s)
b = table(240)
for x, y, sc in ((110, 330, 1), (230, 340, 1.1), (350, 330, .95), (170, 440, 1), (290, 450, 1.1)): b += pot(x, y, sc)
b += D('M470,440 C460,380 540,350 600,380 C680,360 740,410 700,455 C660,490 500,490 470,440Z', '#8a8d96', 5) + D('M510,420 Q560,400 600,420 M600,445 Q650,430 690,445', 'none', 3, '#6f727c')
b += T(230, 540, 'orange-red clay pots', 's') + T(600, 540, 'wet grey clay', 's')
put(U, 'spot.0', b, 'Pots in the market')

# ---------- acids: antacid strip, glass of water, spoon ----------
U = 'sci.chemistry.acids-and-bases.L4'
b = table(360) + G(R(-130, -50, 260, 100, '#d4d9e2', 6, 4), 220, 330, 1, -6)
for i in range(6): b += G(E(-95 + i * 38, 0, 15, 15, 'white', 3.5), 220, 330, 1, -6) if False else ''
tabs = ''.join(E(-100 + i * 40, -22 + (i % 2) * 0, 16, 16, 'white', 3.5) + E(-100 + i * 40, 22, 16, 16, 'white', 3.5) for i in range(6))
b += G(tabs, 220, 330, 1, -6)
b += D('M470,300 L490,500 L590,500 L610,300', '#dff1fb', 4) + D('M474,340 L612,340', 'none', 3, '#8fc5ea') + R(476, 345, 130, 0.1, WATER, 0, 0) + D('M475,345 L486,495 L594,495 L606,345Z', WATER, 0, WATER)
b += D('M470,300 L490,500 L590,500 L610,300', 'none', 4) + E(540, 300, 70, 10, 'none', 4)
b += G(E(0, 0, 18, 11, '#c9ced8', 4) + R(14, -4, 100, 8, '#c9ced8', 4, 4), 650, 480, 1, -12)
b += T(220, 440, 'antacid tablets in foil', 's') + T(540, 545, 'water', 's') + T(690, 520, 'spoon', 's')
put(U, 'spot.0', b, 'A strip of antacid tablets')

# ---------- acids: two pink cups, a spoon, and a tally ----------
U = 'sci.chemistry.acids-and-bases.L5'
b = table(330)
def cup(x, y, col='#f4a6c0'):
    return D(f'M{x-60},{y-90} L{x-45},{y+30} Q{x},{y+45} {x+45},{y+30} L{x+60},{y-90}Z', '#eaf4fb', 4) + D(f'M{x-57},{y-60} L{x-44},{y+28} Q{x},{y+42} {x+44},{y+28} L{x+57},{y-60}Z', col, 0) + E(x, y - 90, 60, 10, 'none', 4)
b += cup(200, 420) + cup(480, 420)
b += G(E(0, 0, 20, 12, '#c9ced8', 4) + R(16, -4, 110, 8, '#c9ced8', 4, 4), 460, 270, 1, 28)
b += R(580, 150, 190, 240, PAPER, 8, 4) + T(675, 190, 'teaspoons', 's')
for i in range(4): b += L(610 + i * 22, 220, 610 + i * 22, 270, INK, 5)
b += L(598, 262, 690, 228, INK, 5) + L(610, 310, 640, 310, INK, 0)
b += T(200, 545, 'cup A', 's') + T(480, 545, 'cup B', 's')
put(U, 'setup.a3.2', b, 'Two pink cups and a tally')

# ---------- seasons: floor with five tape marks ----------
U = 'sci.day-night-seasons.seasons.L3'
b = R(0, 0, 800, 600, '#e8dcc0', 0, 0)
for i in range(0, 9): b += L(0, i * 80, 800, i * 80, '#cfc2a0', 3)
for i in range(0, 11): b += L(i * 80, 0, i * 80, 600, '#cfc2a0', 3)
b += R(0, 70, 120, 460, '#fff6e0', 0, 5) + P([(120, 100), (330, 160), (330, 440), (120, 500)], '#fff0a8', 0).replace('fill="#fff0a8"', 'fill="#fff0a8" fill-opacity=".7"')
b += R(0, 70, 120, 460, 'none', 0, 5) + T(60, 305, 'window', 's')
for i, x in enumerate((170, 270, 370, 470, 570)):
    b += G(R(-9, -50, 18, 100, '#f2c94c', 2, 3), x + 20, 300, 1, 0) + G(R(-34, 62, 68, 30, 'white', 4, 3), x + 20, 300) 
put(U, 'setup.a3.1', b + T(320, 570, 'five tape marks, one on each date', 's'), 'Tape marks on the floor')

# ---------- ecology: three glasses ----------
U = 'sci.ecology.interdependence.L4'
b = R(40, 90, 720, 380, '#ffffff', 10, 5) + table(470)
def glass(x, col, op, label):
    return (D(f'M{x-60},200 L{x-50},440 L{x+50},440 L{x+60},200Z', 'rgba(255,255,255,.4)', 0) + D(f'M{x-58},230 L{x-50},438 L{x+50},438 L{x+58},230Z', col, 0, col, f'fill-opacity="{op}"')
            + D(f'M{x-60},200 L{x-50},440 L{x+50},440 L{x+60},200', 'none', 4) + E(x, 200, 60, 10, 'none', 4) + T(x, 520, label, 's'))
b += glass(170, '#8a5a2b', .95, 'muddy') + glass(400, '#b98a54', .55, 'a little muddy') + glass(630, '#8fc5ea', .35, 'clear')
put(U, 'setup.c1.2', b, 'Three glasses, one white paper')

# ---------- energy: string between two chairs, straw threaded on it ----------
def chair(x, y, flip=1):
    return G(R(-40, -10, 80, 12, '#c98a5a', 3, 4) + R(-36, 2, 8, 100, '#c98a5a', 0, 4) + R(28, 2, 8, 100, '#c98a5a', 0, 4) + R(-flip * 40 - (8 if flip < 0 else 0), -130, 8, 120, '#c98a5a', 0, 4) + R(-flip * 40 - (8 if flip < 0 else 0) + (0 if flip > 0 else 0) , -130, 8, 120, '#c98a5a', 0, 4), x, y)
U = 'sci.energy.energy-around-us.L5'
b = R(0, 440, 800, 160, '#dcc89a', 0, 0) + L(0, 440, 800, 440, INK, 4)
b += chair(90, 420, 1) + chair(710, 420, -1)
b += L(94, 320, 706, 320, INK, 3) + C(94, 320, 5, INK, 0) + C(706, 320, 5, INK, 0)
b += R(300, 314, 120, 12, '#f6c744', 6, 3)
b += T(360, 285, 'straw on the string', 's') + L(360, 292, 360, 312, INK, 3)
put(U, 'setup.a6.0', b + T(400, 540, 'string pulled tight across the room', 's'), 'A string between two chairs')
b = R(0, 440, 800, 160, '#dcc89a', 0, 0) + L(0, 440, 800, 440, INK, 4)
b += chair(90, 420, 1) + chair(710, 420, -1) + L(94, 320, 706, 320, INK, 3) + C(94, 320, 5, INK, 0) + C(706, 320, 5, INK, 0)
bal = E(0, 0, 62, 44, '#e8593b', 4) + P([(-62, -6), (-82, -12), (-82, 12), (-62, 6)], '#e8593b', 3)
b += R(460, 314, 120, 12, '#f6c744', 6, 3) + G(bal, 520, 366) + R(518, 322, 4, 20, INK, 0, 0)
for k, y in enumerate((356, 366, 376)): b += L(400, y, 310 - k * 12, y, '#8fc5ea', 5)
b += T(540, 285, 'balloon taped to the straw', 's') + T(340, 430, 'air rushes out this way', 's')
put(U, 'setup.a6.2', b, 'The balloon shoots along')

# ---------- vehicles: three small boats in a tray ----------
U = 'sci.energy.vehicles-and-fuels.L2'
b = R(40, 90, 720, 420, '#d9dce6', 18, 5) + R(70, 120, 660, 360, WATER, 10, 3)
def boat(x, y, sail):
    s = P([(-60, -20), (50, -20), (80, 0), (50, 20), (-60, 20)], '#c98a5a', 4)
    if sail: s += R(-8, -sail / 2, 6, sail, 'white', 2, 3)
    return G(s, x, y)
for i, (y, sail, nm) in enumerate(((190, 0, 'no sail'), (300, 44, 'small sail'), (410, 96, 'big sail'))):
    b += L(70, y + 55 if i < 2 else 0, 730, y + 55 if i < 2 else 0, '#ffffff', 2, '10 8') + boat(200, y, sail) + T(560, y + 8, nm, 's')
b += L(140, 120, 140, 480, RED, 4, '12 8') + T(140, 505, 'start line', 's')
put(U, 'setup.a3.2', b, 'Three boats, three sails')

# ---------- conservation: rack of seed packets ----------
U = 'sci.environment.conservation.L4'
b = R(60, 100, 680, 440, '#c98a5a', 10, 5) + R(80, 120, 640, 400, '#e6c9a0', 6, 3)
b += L(80, 320, 720, 320, INK, 5)
cols = ['#e8593b', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3', '#f28c28', '#e8593b', '#5fae4a']
def flower(x, y, col): return L(x, y + 30, x, y - 2, '#3f8a3a', 4) + ''.join(E(x + math.cos(a) * 14, y - 8 + math.sin(a) * 14, 9, 9, col, 3) for a in [k * math.pi / 3 for k in range(6)]) + C(x, y - 8, 7, YEL, 3)
for i in range(8):
    x, y = 150 + (i % 4) * 165, 215 if i < 4 else 415
    b += R(x - 55, y - 80, 110, 150, '#fffdf5', 6, 4) + R(x - 55, y - 80, 110, 28, cols[i], 6, 4) + flower(x, y - 6, cols[(i + 3) % 8])
    b += L(x - 38, y + 46, x + 38, y + 46, '#9aa0b4', 3) + L(x - 38, y + 58, x + 10, y + 58, '#9aa0b4', 3)
put(U, 'spot.7', b, 'Seed packets in a shop')

# ---------- engines and fridges: outdoor air-conditioner unit on a balcony wall ----------
U = 'sci.energy.engines-and-fridges.L5'
b = R(0, 0, 800, 600, '#f0e2c4', 0, 0) + R(0, 440, 800, 160, '#cfc2a0', 0, 0) + L(0, 440, 800, 440, INK, 4)
for r in range(0, 9):
    b += L(0, r * 50, 800, r * 50, '#d9c9a4', 1.5)
    for c in range(0, 10): b += L(c * 80 - (40 if r % 2 else 0), r * 50, c * 80 - (40 if r % 2 else 0), r * 50 + 50, '#d9c9a4', 1.5)
b += R(60, 290, 40, 18, '#9aa0b4', 0, 4) + R(60, 390, 40, 18, '#9aa0b4', 0, 4)
b += R(100, 230, 330, 230, '#f4f6fa', 14, 5) + C(265, 345, 92, '#dfe3ec', 5)
for k in range(5): b += L(265 - 80, 345 - 60 + k * 30, 265 + 80, 345 - 60 + k * 30, '#9aa0b4', 3)
b += C(265, 345, 18, '#9aa0b4', 4) + ''.join(P([(265, 345), (265 + 60 * math.cos(a), 345 + 60 * math.sin(a)), (265 + 60 * math.cos(a + .6), 345 + 60 * math.sin(a + .6))], '#b9bccb', 3) for a in (0, 2.09, 4.19))
b += C(265, 345, 92, 'none', 5)
for y in (270, 345, 420): b += L(450, y, 600, y, ORG, 8) + P([(620, y), (594, y - 14), (594, y + 14)], ORG, 3)
b += T(545, 235, 'warm air blown out', 's') + T(265, 500, 'outdoor unit on the balcony wall', 's')
put(U, 'spot.1', b, 'The air-conditioner outside')

# ---------- laws of energy: a table of designs and temperatures ----------
U = 'sci.energy.laws-of-energy.L5'
b = grid(60, 180, 170, 120, 4, 2)
b += T(315, 248, 'design A') + T(485, 248, 'design B') + T(655, 248, 'design C') + T(145, 358, 'temperature', 's') + T(145, 384, 'after 30 min', 's')
put(U, 'setup.ch1.2', b, 'A table for the designs')

# ---------- renewable: a fine pencil point at the "today" end of a string, with a magnifying glass ----------
U = 'sci.energy.renewable-and-not.L3'
b = table(360) + L(60, 400, 700, 400, '#8a4fb3', 8) + ''.join(L(60 + i * 64, 388, 60 + i * 64, 412, INK, 3) for i in range(11))
b += T(700, 450, 'today', 's') + L(700, 405, 700, 425, INK, 3)
b += G(P([(0, 0), (-12, -46), (12, -46)], '#e8c48a', 3) + P([(0, 0), (-3.5, -14), (3.5, -14)], INK, 2) + R(-12, -150, 24, 104, '#f6c744', 0, 4) + R(-12, -168, 24, 18, '#e8838f', 4, 4), 700, 395, 1, -8)
b += C(555, 250, 95, '#fffdf5', 6) + L(480, 250, 630, 250, '#8a4fb3', 22) + P([(555, 246), (527, 175), (583, 175)], '#e8c48a', 3) + P([(555, 246), (545, 222), (565, 222)], INK, 2)
b += C(555, 250, 95, 'none', 6) + C(555, 250, 80, 'none', 2) + L(622, 318, 690, 390, '#6b4a2a', 16)
put(U, 'setup.a2.2', b, 'The tip of the pencil, close up')

# ---------- evolution: bar chart on squared paper ----------
U = 'sci.evolution.population-change.L5'
b = R(70, 80, 660, 460, PAPER, 6, 4)
for i in range(1, 22): b += L(70 + i * 30, 80, 70 + i * 30, 540, '#cfe3f2', 1.5)
for j in range(1, 16): b += L(70, 80 + j * 30, 730, 80 + j * 30, '#cfe3f2', 1.5)
b += L(130, 130, 130, 480, INK, 5) + L(130, 480, 700, 480, INK, 5)
for x, h, col in ((180, 270, '#4aa3df'), (280, 70, '#f6c744'), (380, 70, '#f6c744'), (480, 70, '#f6c744'), (580, 270, '#4aa3df')):
    b += R(x - 30, 480 - h, 60, h, col, 0, 4)
for x, n in ((180, 0), (280, 2), (380, 4), (480, 6), (580, 8)): b += T(x, 520, str(n), 's')
b += T(415, 575, 'the example bars: your own counts will differ', 's', 'middle')
put(U, 'setup.p1.1', b.replace(T(415, 575, 'the example bars: your own counts will differ', 's', 'middle'), ''), 'Bars on squared paper')

# ---------- story of life: steel tumbler fizzing, torn sachet ----------
U = 'sci.evolution.story-of-life.L2'
b = table(400)
b += D('M270,200 L290,420 L430,420 L450,200Z', '#e1e5ee', 5) + D('M276,250 L291,415 L429,415 L444,250Z', '#e8f4fb', 0) + E(360, 200, 90, 12, '#c9ced8', 5) + E(360, 200, 80, 8, '#eaf6fd', 2)
b += D('M273,250 L444,250', 'none', 3, WATER)
rn = random.Random(2)
for _ in range(16): b += C(rn.uniform(295, 425), rn.uniform(215, 400), rn.uniform(4, 8), 'white', 2.5, 'fill-opacity=".8"')
for x, y in ((320, 175), (380, 160), (410, 185), (345, 140)): b += C(x, y, 7, 'white', 2.5, 'fill-opacity=".8"')
b += G(P([(-50, -30), (50, -30), (46, 30), (-50, 34)], '#f28c28', 4) + P([(-50, -30), (-30, -44), (-10, -30), (10, -44), (30, -30), (50, -30)], '#f28c28', 4), 600, 470, 1, 12)
b += T(360, 510, 'steel tumbler of water', 's') + T(600, 550, 'torn sachet', 's')
put(U, 'spot.0', b, 'Fizzing at the kitchen counter')

# ---------- story of life: string with labels crowded near one end ----------
U = 'sci.evolution.story-of-life.L5'
b = L(50, 300, 750, 300, '#8a4fb3', 8)
for i, x in enumerate([90, 170, 520, 560, 600, 640, 678, 714, 744]):
    col = ('#fffdf5', '#bfe3f5', '#ffe9a8', '#e3d0f0')[i % 4]
    y = (300 - 60, 300 + 60, 300 - 120, 300 + 120)[i % 4] if i > 1 else (300 - 60, 300 + 60)[i]
    b += L(x, 300, x, y, INK, 2.5) + R(x - 17, y - 12, 34, 24, col, 3, 3)
put(U, 'setup.a1.2', b, 'Labels taped along the string')

# ---------- food: tea leaves in a glass of water ----------
U = 'sci.food.is-my-food-pure.L5'
b = R(0, 0, 800, 600, '#fffdf5', 0, 0) + table(450)
b += D('M270,150 L290,450 L510,450 L530,150Z', '#eaf6fd', 5) + D('M276,190 L291,444 L509,444 L524,190Z', '#cfe6f5', 0) + E(400, 150, 130, 14, 'none', 5) + D('M275,190 L525,190', 'none', 3, WATER)
rn = random.Random(8)
for _ in range(14): b += E(rn.uniform(330, 460), rn.uniform(200, 215), 8, 4, '#6b4a2a', 2, rn.uniform(0, 180))
for _ in range(10): b += E(rn.uniform(340, 440), rn.uniform(225, 240), 8, 4, '#6b4a2a', 2, rn.uniform(0, 180))
b += D('M370,235 C350,290 400,330 375,390 C365,420 385,430 392,445', 'none', 24, '#c98a5a', 'opacity=".4"')
b += E(400, 150, 130, 14, 'none', 5) + T(400, 520, 'a pinch of tea leaves in clear water', 's')
put(U, 'spot.5', b, 'The brown trail begins')

# ---------- food: curd in a thin cloth tied with string ----------
U = 'sci.food.is-my-food-pure.L5'
b = R(0, 0, 800, 600, '#fff6e0', 0, 0) + table(500)
b += L(400, 70, 400, 150, '#8a4fb3', 5) + R(300, 55, 200, 16, '#c98a5a', 6, 4)
b += D('M400,150 C350,150 300,210 295,300 C290,390 340,440 400,440 C460,440 510,390 505,300 C500,210 450,150 400,150Z', '#fffdf5', 5)
b += D('M345,260 C360,300 380,320 400,340 M455,260 C440,300 420,320 400,340 M330,340 C350,370 375,385 400,390', 'none', 2.5, '#cfc6ad')
b += D('M382,178 L360,128 L392,152 L400,120 L408,152 L440,128 L418,178Z', '#fffdf5', 4) + D('M380,175 C386,160 392,150 400,148 C408,150 414,160 420,175 C410,185 390,185 380,175Z', '#fffdf5', 5) + D('M376,176 Q400,190 424,176', 'none', 6, '#8a4fb3')
b += D('M370,440 Q400,470 430,440', 'none', 0) + E(400, 515, 85, 20, '#c9ced8', 4) + R(330, 505, 140, 10, '#c9ced8', 0, 0)
b += T(400, 570, 'curd in a thin cloth, tied with string', 's') + T(620, 300, '4 tablespoons', 's') + L(540, 300, 505, 300, INK, 3)
put(U, 'setup.a5.0', b, 'Hanging the curd')

# ---------- nutrients: two packets with the green and brown marks ----------
U = 'sci.food.nutrients.L4'
def pack(x, col, mark, edge):
    s = P([(-110, -170), (110, -170), (100, 170), (-100, 170)], col, 5) + P([(-110, -170), (110, -170), (104, -150), (-104, -150)], '#ffffff', 0).replace('fill="#ffffff"', 'fill="#ffffff" fill-opacity=".35"')
    s += D('M-100,-140 l12,-14 l12,14 l12,-14 l12,14 l12,-14 l12,14 l12,-14 l12,14 l12,-14 l12,14 l12,-14 l12,14 l12,-14 l12,14 l12,-14 l12,14', 'none', 3)
    s += L(-70, -40, 70, -40, '#ffffff', 8) + L(-70, -10, 40, -10, '#ffffff', 8) + L(-70, 20, 55, 20, '#ffffff', 8)
    s += R(46, 90, 44, 44, '#ffffff', 2, 4) + R(52, 96, 32, 32, 'none', 0, 3.5, ''); 
    return s
def mark(x, y, col, s=1): return R(x - 20 * s, y - 20 * s, 40 * s, 40 * s, '#fffdf5', 2, 4).replace(f'stroke="{INK}"', f'stroke="{col}"') + C(x, y, 11 * s, col, 0)
b = table(520)
for x, base, col in ((220, '#f4a6c0', '#2a9d5c'), (580, '#f6c744', '#8a4a1f')):
    b += G(P([(-110, -170), (110, -170), (100, 170), (-100, 170)], base, 5) + L(-70, -60, 70, -60, 'white', 9) + L(-70, -25, 40, -25, 'white', 9) + L(-70, 10, 55, 10, 'white', 9), x, 300) + mark(x + 62, 300 + 120, col)
b += T(220, 565, 'green dot', 's') + T(580, 565, 'brown dot', 's')
put(U, 'spot.1', b, 'Two packets, two marks')

# ---------- forces: four strips stacked like steps ----------
U = 'sci.forces.balanced-forces.L5'
b = R(0, 440, 800, 160, '#dcc89a', 0, 0) + L(0, 440, 800, 440, INK, 4)
b += R(40, 380, 400, 60, '#c98a5a', 0, 5)
for i, (off, col) in enumerate(((0, '#e8593b'), (50, '#f6c744'), (100, '#5fae4a'), (150, '#4aa3df'))):
    b += R(80 + off, 340 - i * 40 + 0, 360, 40, col, 0, 4) if False else ''
for i, col in enumerate(('#e8593b', '#f6c744', '#5fae4a', '#4aa3df')):
    b += R(60 + i * 60, 380 - (i + 1) * 40, 340, 40, col, 0, 4)
b += T(250, 520, 'a table edge on the left, each strip pushed out a little farther', 's').replace('a table edge on the left, ', '')
b += L(60, 190, 60, 380, INK, 3, '8 6') 
put(U, 'setup.ch1.1', b, 'Strips stacked like steps')

# ---------- normal force: protractor taped to a stick, a key on a thread ----------
U = 'sci.forces.normal-force.L5'
b = R(0, 575, 800, 25, '#dcc89a', 0, 0) + L(0, 575, 800, 575, INK, 4)
b += R(140, 330, 520, 24, '#c98a5a', 6, 4)
cx, cy, r = 400, 330, 190
b += D(f'M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}Z', 'rgba(220,240,252,.8)', 4) + D(f'M{cx-r+40},{cy} A{r-40},{r-40} 0 0 1 {cx+r-40},{cy}', 'none', 2)
for a in range(0, 181, 10):
    t = math.radians(a); l = 22 if a % 30 == 0 else 12
    b += L(cx + r * math.cos(t), cy - r * math.sin(t), cx + (r - l) * math.cos(t), cy - (r - l) * math.sin(t), INK, 2.5)
for a in (0, 90, 180): b += T(cx + (r - 40) * math.cos(math.radians(a)) * .94, cy - (r - 40) * math.sin(math.radians(a)) * .94 + (8 if a == 90 else -4), str(a), 's') if False else ''
b += T(cx - 150, cy - 20, '0', 's') + T(cx, cy - 130, '90', 's') + T(cx + 150, cy - 20, '180', 's')
b += C(cx, cy, 6, INK, 0) + L(cx, cy, cx, cy + 105, INK, 3)
b += G(C(0, -2, 22, '#c9ced8', 4) + C(0, -2, 9, '#fff6e0', 3) + R(-7, 20, 14, 70, '#c9ced8', 3, 4) + R(7, 70, 18, 8, '#c9ced8', 0, 3) + R(7, 82, 14, 8, '#c9ced8', 0, 3), cx, cy + 128)
b += T(630, 270, 'thread from the centre point', 's', 'start') if False else T(400, 90, 'protractor taped to a stick; a thread and a key hang from the centre point', 's')
put(U, 'setup.p1.0', b, 'A plumb line on a protractor')

# ---------- chemical reactions: steel tiffin box packed with apple, ice pack ----------
U = 'sci.changes.chemical-reactions.L5'
b = table(380)
b += E(300, 410, 190, 40, '#c9ced8', 5) + D('M110,410 L110,330 Q300,300 490,330 L490,410', '#dfe3ec', 5)
b += E(300, 330, 190, 40, '#eef0f6', 5) + E(300, 330, 168, 30, '#b9bccb', 4)
rn = random.Random(6)
for i in range(18):
    x, y = 190 + (i % 6) * 44 + rn.uniform(-6, 6), 318 + (i // 6) * 11 + rn.uniform(-4, 4)
    b += D(f'M{x-24},{y} Q{x},{y-34} {x+24},{y} Q{x},{y+12} {x-24},{y}Z', '#fff2c4', 3) + D(f'M{x-22},{y-3} Q{x},{y-16} {x+22},{y-3}', 'none', 3, '#e8593b')
b += G(R(-70, -40, 140, 80, '#8fc5ea', 14, 5) + L(-40, -14, 40, -14, 'white', 5) + L(-40, 4, 20, 4, 'white', 5), 660, 470, 1, -6)
b += T(300, 500, 'steel tiffin box packed with apple', 's') + T(660, 540, 'ice pack', 's')
put(U, 'setup.ch1.1', b, 'Packing the apple')

# ---------- chemical reactions: old bronze bell with green patches ----------
U = 'sci.changes.chemical-reactions.L4'
b = R(0, 0, 800, 600, '#e6d3ad', 0, 0) + R(120, 100, 560, 36, '#8a6a3a', 0, 5) + R(100, 80, 600, 28, '#6b4a2a', 4, 5)
b += L(400, 136, 400, 190, INK, 6)
bell = D('M-30,-30 C-30,-50 30,-50 30,-30 C60,-30 120,30 130,110 L160,150 L-160,150 L-130,110 C-120,30 -60,-30 -30,-30Z', BRONZE, 5)
bell += E(0, 150, 160, 18, '#8a5a24', 5) + D('M-135,60 L135,60 M-148,100 L148,100', 'none', 4, '#7a4f1f')
for x, y, rx, ry in ((-90, 40, 26, 16), (70, 80, 30, 18), (-40, 120, 34, 14), (100, 30, 18, 12), (-120, 100, 18, 10)): bell += E(x, y, rx, ry, '#5fb8a0', 2.5)
b += G(bell, 400, 245) + C(400, 420, 16, '#6b4a2a', 4) + L(400, 395, 400, 404, INK, 4)
b += T(400, 500, 'old bronze bell, with green patches', 's')
put(U, 'spot.5', b, 'A temple bell')

# ---------- body messages: two folded paper bags on a shelf, one marked R ----------
U = 'sci.body.messages-in-the-body.L5'
b = R(0, 0, 800, 600, '#f0e2c4', 0, 0) + R(40, 400, 720, 26, '#c98a5a', 4, 5) + R(60, 426, 14, 70, '#a8683a', 0, 4) + R(726, 426, 14, 70, '#a8683a', 0, 4)
def bag(x, y, mark=None):
    s = P([(-80, -160), (80, -160), (86, 0), (-86, 0)], '#d9b27c', 5) + P([(-80, -160), (80, -160), (80, -138), (-80, -138)], '#c49a62', 4) + L(-80, -138, 80, -138, INK, 4)
    s += P([(-80, -138), (80, -138), (60, -112), (-60, -112)], '#e7c796', 3) + D('M-80,-160 L0,-140 L80,-160', 'none', 3)
    if mark: s += f'<text x="0" y="-40" text-anchor="middle" style="font:700 78px sans-serif;fill:#1f2440">{mark}</text>'
    return G(s, x, y)
b += bag(240, 400, 'R') + bag(560, 400)
b += T(400, 540, 'two folded paper bags; one has a pencilled letter', 's')
put(U, 'setup.a3.1', b, 'Two paper bags on a shelf')

# ---------- compost: three clay pots stacked on a balcony, plants around ----------
U = 'sci.waste.compost-and-disposal.L3'
b = R(0, 0, 800, 600, '#f0e2c4', 0, 0) + R(0, 470, 800, 130, '#cfc2a0', 0, 0) + L(0, 470, 800, 470, INK, 4) + R(0, 440, 800, 30, '#b8a67c', 0, 4)
def leaf(x, y, rot, s=1): return G(D('M0,0 C-18,-20 -10,-50 0,-60 C10,-50 18,-20 0,0Z', '#5fae4a', 3.5) + L(0, 0, 0, -50, '#3f8a3a', 2.5), x, y, s, rot)
def plant(x, y, s=1): return ''.join(leaf(x, y, a, s) for a in (-50, -20, 0, 22, 50))
def bpot(x, y, w, h, col=CLAY):
    return P([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 12, y), (x - w / 2 + 12, y)], col, 5) + R(x - w / 2 - 6, y - h, w + 12, 16, '#c0663c', 3, 5)
b += bpot(400, 440, 180, 90) + bpot(400, 345, 150, 80) + bpot(400, 260, 120, 70)
b += plant(400, 195, 1.1) + plant(400, 100 + 95, 0)
b += bpot(150, 440, 120, 70) + plant(150, 372, 1.1) + bpot(660, 440, 130, 74) + plant(660, 368, 1.2)
b += T(400, 520, 'three clay pots stacked, with plants', 's')
put(U, 'spot.1', b, 'Pots stacked on a balcony')

# ---------- reduce, reuse, recycle: dry waste in three groups ----------
U = 'sci.waste.reduce-reuse-recycle.L4'
b = table(250)
b += R(60, 300, 190, 22, '#fffdf5', 0, 4) + R(52, 322, 190, 22, '#f4e9d2', 0, 4) + R(66, 344, 190, 22, '#fffdf5', 0, 4) + R(58, 366, 190, 22, '#e9e0c8', 0, 4)
b += T(155, 440, 'paper', 's')
for x, y in ((330, 370), (420, 380), (375, 335)):
    b += E(x, y, 36, 12, '#c9ced8', 4) + D(f'M{x-36},{y} L{x-36},{y-50} A36,12 0 0 1 {x+36},{y-50} L{x+36},{y}', '#dfe3ec', 4) + E(x, y - 50, 36, 12, '#eef0f6', 4)
b += T(375, 440, 'tins', 's')
for i, x in enumerate((560, 620, 680)):
    b += G(R(-18, -60, 36, 110, '#bfe3f5', 14, 4) + R(-8, -88, 16, 30, '#bfe3f5', 3, 4) + R(-10, -96, 20, 10, '#2a9d5c', 2, 3), x, 380 + (i % 2) * 10, 1, (-12, 8, -4)[i] + (72 if i == 1 else 0))
b += T(620, 470, 'plastic bottles', 's')
put(U, 'spot.0', b, 'Dry waste in three groups')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

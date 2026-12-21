"""Code-drawn set-up pictures for Science L5 units (batch h380: air, animals, body, changes, chemistry, seasons, electricity, energy, evolution, food).
python3 app/build/drawings_py/l45_h380.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WOOD, PAPER = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#d9a066', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=6, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def table(y=430, f=WOOD): return rect(-10, y, 820, 620 - y, f, 0)
def wall(): return ''
def tumbler(cx, by, w=80, h=110, water=None, label=None, f=STEEL):
    b = path(f'M{cx-w/2},{by-h} L{cx+w/2},{by-h} L{cx+w*.38},{by} L{cx-w*.38},{by} Z', f)
    b += f'<ellipse class="o" cx="{cx}" cy="{by-h}" rx="{w/2}" ry="{w*.12}" fill="{water or "#8a90a0"}"/>'
    b += thin(cx - w * .3, by - h + 22, cx - w * .24, by - 18, '#fff', 5)
    if label: b += T(cx, by - h * .38, label, 't')
    return b
def katori(cx, by, w=110, fill=None, f=STEEL, label=None):
    b = path(f'M{cx-w/2},{by-38} L{cx+w/2},{by-38} Q{cx+w/2-8},{by} {cx},{by} Q{cx-w/2+8},{by} {cx-w/2},{by-38} Z', f)
    b += f'<ellipse class="o" cx="{cx}" cy="{by-38}" rx="{w/2}" ry="{w*.1}" fill="{fill or "#8a90a0"}"/>'
    if label: b += T(cx, by + 30, label, 's')
    return b
def plate(cx, cy, rx=110, ry=26, f=STEEL): return el(cx, cy + 5, rx, ry, '#8f96a6') + el(cx, cy, rx, ry, f) + el(cx, cy, rx * .65, ry * .6, '#dfe3ea')
def ruler(x, y, L, vert=False, step=20):
    if not vert:
        b = rect(x, y, L, 34, '#f6d77a', 3)
        for i in range(0, int(L) + 1, step): b += thin(x + i, y, x + i, y + (18 if i % (step * 5) == 0 else 11), INK, 2)
    else:
        b = rect(x, y, 34, L, '#f6d77a', 3)
        for i in range(0, int(L) + 1, step): b += thin(x, y + i, x + (18 if i % (step * 5) == 0 else 11), y + i, INK, 2)
    return b
def newspaper(x, y, w, h, rot=0):
    b = rect(x, y, w, h, '#efe9d8', 2)
    for i in range(int(h // 18)): b += thin(x + 8, y + 12 + i * 18, x + w - 8, y + 12 + i * 18, '#9a957f', 3)
    return f'<g transform="rotate({rot} {x+w/2} {y+h/2})">{b}</g>'
def bean(x, y, f='#8b3a2b', r=0): return el(x, y, 9, 6, f, r)
def coin(x, y, r=14, f='#d9b13a'): return circ(x, y, r, f) + circ(x, y, r * .55, '#e9c95a').replace('class="o"', 'class="o" style="stroke-width:2"')
def notebook(x, y, w=200, h=150, rot=0):
    b = rect(x, y, w, h, '#fff', 6) + rect(x, y, 22, h, '#4a7fc4', 4)
    for i in range(1, int(h // 24)): b += thin(x + 34, y + 10 + i * 22, x + w - 12, y + 10 + i * 22, '#a8c4e8', 2)
    return f'<g transform="rotate({rot} {x+w/2} {y+h/2})">{b}</g>'
def pencil(x, y, L=130, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, -7, L, 14, '#f2c230', 2) + poly_([(L, -7), (L + 22, 0), (L, 7)], '#f1d1a0') + poly_([(L + 15, -2.5), (L + 22, 0), (L + 15, 2.5)], INK) + rect(-14, -7, 14, 14, PINK, 3) + '</g>'
def poly_(pts, f): return poly(pts, f)
def bulb(cx, cy, glow=True, s=1):
    b = (f'<circle cx="{cx}" cy="{cy}" r="{44*s}" fill="#fff3a0" opacity=".8"/>' if glow else '')
    b += circ(cx, cy, 24 * s, '#ffe66a' if glow else '#e4eef3') + rect(cx - 13 * s, cy + 20 * s, 26 * s, 16 * s, GREY, 3)
    b += path(f'M{cx-8*s},{cy+10*s} L{cx-4*s},{cy-6*s} L{cx+4*s},{cy+4*s} L{cx+8*s},{cy-8*s}', 'none', 3)
    return b
def cell(x, y, w=140, h=44):
    return rect(x, y, w, h, '#4aa36a', 8) + rect(x + w - 22, y + 10, 24, h - 20, '#c9ced8', 3) + T(x + 26, y + h / 2 + 7, '+', 't')
def book(x, y, w, h, f): return rect(x, y, w, h, f, 4) + thin(x + 8, y + 7, x + w - 8, y + 7, '#fff', 3)
def marble(x, y, r=11, f=RED): return circ(x, y, r, f) + f'<circle cx="{x-r*.35}" cy="{y-r*.35}" r="{r*.25}" fill="#fff"/>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def strip(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 2)
def lamp_big(cx, cy): return circ(cx, cy, 30, '#ffe66a') + ''.join(thin(cx + math.cos(a) * 38, cy + math.sin(a) * 38, cx + math.cos(a) * 52, cy + math.sin(a) * 52, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
def torch(x, y, rot=0, tube=False):
    b = rect(0, -22, 130, 44, '#e8593b', 8) + rect(130, -28, 36, 56, '#444b60', 6) + el(168, 0, 6, 22, '#fff3a0')
    if tube: b += rect(166, -20, 70, 40, '#9b8466', 4)
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'

def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
# ================= part 1 =================
U = 'sci.air.air-around-us.L5'
b = table(440) + plate(230, 420, 150, 34) + el(230, 414, 100, 20, '#d9c36a') + el(230, 404, 62, 24, '#8a8f99') + el(230, 404, 40, 14, '#a4a9b3')
b += rect(530, 80, 24, 120, STEEL, 6) + path('M542,200 L542,230 L600,230', 'none', 18, STEEL, '') + path('M542,200 L542,230 L600,230', 'none', 8, STEEL)
b += ''.join(drop(596, 270 + k * 40, .6) for k in range(3)) + el(596, 400, 70, 22, '#8a8f99') + el(596, 392, 44, 14, '#a4a9b3')
b += T(230, 520, 'vinegar', 's') + T(596, 520, 'water', 's') + arrow(340, 400, 500, 400)
put(U, 'setup.e1.0', b)
b = table(450) + newspaper(60, 478, 300, 36, -2)
b += path('M520,390 L640,390 L664,520 L496,520 Z', '#6aa6d6') + el(580, 390, 60, 14, '#9ac4e6')
b += rect(540, 170, 80, 220, '#cfeaf7', 14) + rect(560, 140, 40, 34, '#9bd0ec', 4) + rect(540, 240, 80, 150, '#6bb8e6', 10)
b += T(580, 124, 'full of water', 's') + T(210, 545, 'newspaper strip', 's') + T(580, 560, 'upturned bucket', 's')
put(U, 'setup.e2.1', b)

U = 'sci.animal-behaviour.animal-societies.L5'
b = rect(150, 50, 500, 460, '#cfe9f6', 10) + thin(400, 50, 400, 510, INK, 6) + thin(150, 280, 650, 280, INK, 6)
b += rect(100, 500, 600, 36, WOOD, 4) + rect(250, 330, 22, 170, BROWN, 2).replace('<rect', '<rect', 1)
b = rect(150, 50, 500, 450, '#cfe9f6', 10) + rect(390, 330, 24, 170, BROWN, 4) + circ(400, 250, 110, '#4f9a45') + circ(320, 300, 70, '#5aa94f') + circ(480, 300, 70, '#5aa94f')
for x, y in ((350, 220), (430, 200), (400, 290), (320, 290), (480, 280), (370, 160)): b += circ(x, y, 11, RED)
for bx, by in ((250, 400), (540, 380), (450, 120)):
    b += el(bx, by, 24, 17, '#7a5a9a') + circ(bx - 22, by - 8, 11, '#7a5a9a') + poly([(bx - 33, by - 8), (bx - 46, by - 4), (bx - 33, by - 2)], YEL) + dot(bx - 24, by - 10, 3, '#fff') + poly([(bx + 20, by), (bx + 44, by + 8), (bx + 20, by + 8)], '#5b4378')
b += thin(400, 50, 400, 500, INK, 6) + thin(150, 270, 650, 270, INK, 6) + rect(120, 496, 560, 30, WOOD, 4) + T(400, 560, 'a tree birds already visit', 's')
put(U, 'setup.e1.0', b, '#e9dcc3')

U = 'sci.animals.animal-life-cycles.L5'
b = table(380) + rect(60, 400, 330, 130, '#e8593b', 6) + ''.join(thin(60, 412 + k * 22, 390, 412 + k * 22, '#fff6e0', 4) for k in range(5))
b += T(225, 470, 'towel', 't') .replace('class="t"', 'class="t" fill="#fff"')
b = table(380) + rect(50, 400, 350, 130, '#e8593b', 6) + ''.join(thin(50, 420 + k * 24, 400, 420 + k * 24, '#fff6e0', 4) for k in range(5)) + T(225, 480, 'towel', 't')
b += plate(520, 455, 100, 26) + ''.join(el(490 + (k % 4) * 22, 440 + (k // 4) * 14, 10, 7, '#8b3a2b', k * 30) for k in range(8)) + T(520, 520, 'rajma', 's')
b += tumbler(430, 470, 56, 80) + g(rect(0, 0, 60, 100, '#2a2f45', 8) + rect(6, 8, 48, 84, '#d6f0ff', 4) + T(30, 62, '0:30', 's'), 640, 400, 1)
put(U, 'setup.e1.0', b)
b = table(400)
for i, (x, lab) in enumerate(((120, '10'), (300, '100'), (480, '1,000'), (660, '10,000'))):
    b += tumbler(x, 500, 100, 120, SKY if i == 0 else '#d9eef8') + rect(x - 36, 430, 72, 36, '#fff', 3) + T(x, 456, lab, 's')
b += path('M170,300 L250,330', 'none', 8, INK) + el(262, 336, 22, 12, STEEL, 20) + drop(262, 360, .5)
b += arrow(200, 230, 290, 230) + T(210, 205, 'one spoon over', 's')
put(U, 'setup.e2.0', b)

U = 'sci.animals.courtship-and-mates.L5'
b = table(420) + newspaper(30, 480, 740, 70, 0) + rect(640, 330, 90, 140, '#6bb8e6', 14) + path('M730,360 Q770,370 730,440', 'none', 10, '#6bb8e6')
for x, l in ((130, 'A'), (300, 'B'), (470, 'C')): b += tumbler(x, 480, 100, 130, '#9bd0ec') + rect(x - 22, 395, 44, 36, '#fff', 3) + T(x, 421, l, 't')
b += T(685, 320, 'jug', 's')
put(U, 'setup.e1.0', b)
import random
rnd = random.Random(5)
b = newspaper(60, 90, 680, 420, 0)
for k in range(12): b += coin(130 + (k % 4) * 180 + rnd.randint(-30, 30), 170 + (k // 4) * 130 + rnd.randint(-25, 25))
b += T(400, 560, 'spread over the whole sheet', 's')
put(U, 'setup.e2.2', b, '#d8c9a3')
rnd = random.Random(9)
b = rect(0, 0, 800, 600, '#d8c9a3', 0)
b += thin(100, 480, 700, 480, INK, 5) + arrow(400, 520, 700, 520) + arrow(400, 520, 100, 520) + T(400, 575, 'two big steps wide', 's')
pts = [(120, 120), (230, 300), (330, 160), (410, 380), (500, 200), (560, 330), (640, 130), (690, 260), (170, 420), (280, 90), (600, 430), (460, 90)]
for x, y in pts: b += coin(x, y)
put(U, 'setup.e2.3', b, '#d8c9a3')

# ---- vertebrate, growing old, body ----
U = 'sci.animals.vertebrate-groups.L5'
b = table(430) + plate(180, 470, 120, 28) + path('M140,450 Q180,420 240,440', 'none', 6, '#6bb8e6')
b += tumbler(470, 500, 110, 160, '#9bd0ec') + rect(432, 400, 76, 60, '#6bb8e6', 4).replace('<rect', '<rect opacity=".0"', 1)
b += g(path('M0,0 L110,-40', 'none', 10, STEEL) + el(122, -44, 26, 15, STEEL, -20), 580, 330, 1) + drop(702, 330, .5)
b += T(470, 560, 'measure what is left', 's')
put(U, 'setup.e2.4', b)

U = 'sci.body.growing-old.L5'
b = rect(40, 380, 720, 26, WOOD, 4) + rect(60, 100, 680, 280, '#efe3cc', 8).replace('<rect', '<rect opacity=".5"', 1) + rect(40, 406, 720, 14, BROWN, 2)
for x in (190, 450):
    b += plate(x, 366, 110, 22) + path(f'M{x-100},360 Q{x},250 {x+100},360 Z', '#dfe3ea') + el(x, 360, 100, 16, STEEL)
b += g(notebook(0, 0, 120, 90), 600, 290, 1) + ruler(580, 396 - 8, 150).replace('y="388"', 'y="388"') + pencil(610, 270, 80, 10) + T(400, 80, 'same dim place', 's')
b = b.replace(ruler(580, 388, 150), '')
put(U, 'setup.e1.2', b)

U = 'sci.body.how-bodies-build-themselves.L5'
b = table(400) + rect(60, 280, 680, 100, '#e8d3a8', 6)
b += path('M110,330 Q400,290 690,330 L690,360 Q400,320 110,360 Z', '#6fbf4a') + thin(110, 345, 690, 345, '#3b7a2c', 3)
for k in range(4): b += rect(110 + k * 0, 405 + k * 26, 580, 12, '#7ab648', 4)
b = table(380) + rect(60, 250, 680, 110, '#e8d3a8', 6) + path('M100,300 L700,300 L700,330 L100,330 Z', '#6fbf4a') + thin(100, 315, 700, 315, '#3b7a2c', 3) + T(400, 285, 'leaf slit open and flat', 's')
b += ruler(100, 380, 400, False, 40).replace('y="380"', 'y="380"')
for k in range(5): b += rect(110, 440 + k * 22, 380, 12, '#7ab648', 5)
b += T(650, 480, '9 strips', 't') + T(650, 515, '10 cm each', 's')
put(U, 'setup.e1.0', b)
b = table(420) + tumbler(150, 520, 120, 170, '#9bd0ec') + tumbler(400, 520, 120, 170, '#cfeaf7') + plate(640, 470, 120, 28)
for x in (150, 400):
    for k in range(3): b += path(f'M{x-30+k*30},{350} q8,50 0,110', 'none', 8, '#5fae4a')
for k in range(3): b += rect(580 + k * 4, 442 + k * 12, 110, 9, '#7ab648', 3)
b += T(640, 570, 'dry', 's') + T(150, 570, 'plain water', 's') + T(400, 570, 'salt water', 's') + el(280, 540, 26, 10, '#fff') + T(280, 590, 'salt', 's')
put(U, 'setup.e1.1', b)
b = table(380) + plate(400, 440, 250, 56, '#eef0f4')
b += path('M170,435 C170,380 260,380 270,430 C275,450 250,440 240,430', 'none', 14, '#7ab648') + path('M170,435 C170,380 260,380 270,430', 'none', 8, '#9ad46a')
b += ruler(300, 500, 200, False, 20).replace('y="500"', 'y="500"')
b = table(380) + plate(400, 400, 260, 70, '#eef0f4') + path('M230,400 C230,350 300,350 310,395 C312,410 296,410 290,400', 'none', 16, '#6fbf4a')
b += thin(230, 440, 310, 440, RED, 4) + T(270, 480, 'gap', 's') + ruler(380, 395, 160, False, 20) + T(460, 460, 'cm', 's')
put(U, 'setup.e1.2', b)
b = notebook(120, 60, 560, 480) .replace('rect', 'rect')
b += thin(190, 120, 190, 470, INK, 4) + thin(190, 470, 640, 470, INK, 4)
b += T(190, 100, 'growth', 's') + T(400, 550, 'weeks', 's')
for i, w in enumerate(('0', '1', '2', '3', '4')): b += T(220 + i * 100, 495, w, 's')
b += f'<polyline points="220,450 320,380 420,300 520,220 620,150" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
b += f'<polyline points="220,450 320,420 420,390 520,360 620,330" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>'
b += T(520, 190, 'thumbnail', 's', 'end') + T(560, 320, 'big toenail', 's', 'start').replace('x="560"', 'x="480"').replace('y="320"', 'y="405"')
put(U, 'setup.e2.2', b)

U = 'sci.body.immune-system.L5'
b = table(430)
for x, l in ((100, '1'), (240, '2'), (380, '3')): b += tumbler(x, 520, 100, 130, '#cfeaf7') + rect(x - 18, 440, 36, 36, '#fff', 3) + T(x, 467, l, 't')
b += tumbler(600, 520, 110, 150, '#f6d24a') + T(600, 570, 'turmeric water', 's') + g(path('M0,0 L60,-120', 'none', 8, STEEL) + el(66, -130, 12, 22, STEEL, 20), 620, 400, 1)
put(U, 'setup.e1.0', b)
b = table(380)
cols = ['#e8593b', '#e8593b', '#e8593b', '#f28c28', '#f6c744']
for i, c in enumerate(cols): b += katori(90 + i * 125, 460, 100, c)
b += katori(700, 460, 100, '#f6c744') + thin(640, 330, 640, 480, INK, 3).replace('<line', '<line stroke-dasharray="6 6"') + T(700, 520, 'plain-water', 's') + T(700, 550, 'comparison', 's')
b = b.replace(thin(640, 330, 640, 480, INK, 3), '')
for i, l in enumerate(('1', '2', '3', '4', '5')): b += T(90 + i * 125, 520, l, 's')
put(U, 'setup.e1.2', b)

U = 'sci.body.keeping-balance.L5'
b = table(260) + rect(60, 330, 24, 14, PINK, 3) + rect(84, 330, 160, 14, '#f2c230', 2) + poly([(244, 330), (270, 337), (244, 344)], '#f1d1a0') + T(160, 380, 'pencil', 's')
b += ruler(60, 430, 300, False, 10) + T(210, 500, 'ruler 30 cm', 's')
b += rect(60, 530, 700, 18, '#c58b4e', 3) + T(410, 580, 'stick about 1 metre', 's')
put(U, 'setup.e1.0', b)
b = table(470) + path('M230,470 L230,350 Q230,290 330,290 L560,290 Q640,290 620,360 L560,470 Z', '#d9dde5')
b += rect(250, 235, 270, 60, '#444b60', 12) + circ(400, 340, 34, '#fff') + thin(400, 340, 420, 318, INK, 5) + T(400, 400, 'low', 's')
b += circ(580, 400, 12, '#ff3b30') + f'<circle cx="580" cy="400" r="22" fill="#ff3b30" opacity=".25"/>'
b += thin(300, 470, 300, 500, INK, 5) + path('M180,500 Q300,540 480,500', 'none', 6, '#444b60') + T(400, 570, 'standing on its heel', 's')
put(U, 'setup.e3.0', b)

U = 'sci.body.skeleton.L5'
b = table(400) + plate(300, 460, 200, 44, '#eef0f4') + rect(250, 380, 100, 110, '#e3b27b', 20) + el(300, 382, 50, 14, '#efc994')
b += ruler(480, 390, 160, False, 40).replace('x="480"', 'x="480"') + T(560, 450, '4 cm', 't') + thin(250, 530, 350, 530, RED, 4) + T(300, 565, '4 cm wide', 's')
b += rect(500, 150, 180, 200, '#f8f4e8', 6) + path('M540,350 L540,280 Q590,240 640,280 L640,350', '#d9c9a0') + T(590, 190, 'card', 's')
put(U, 'setup.e1.1', b)

# ---- changes, chemistry ----
U = 'sci.changes.reversible-and-irreversible.L5'
Y, RD = '#f2c230', '#d8452e'
def tstrip(x, y, w, h, f=Y, rot=0): return f'<g transform="rotate({rot} {x+w/2} {y+h/2})">' + rect(x, y, w, h, f, 3) + '</g>'
b = table(380) + newspaper(120, 330, 560, 200, 0) + tstrip(190, 380, 140, 70, Y) + tstrip(430, 380, 140, 70, Y) + circ(110, 300, 1, '#fff').replace('r="1"', 'r="0"')
b += katori(680, 330, 100, '#f2c230') + T(680, 372, 'turmeric paste', 's') + T(400, 560, 'two painted strips drying on newspaper', 's')
put(U, 'setup.e1.0', b)
b = table(390) + tstrip(150, 400, 280, 120, Y) + circ(260, 460, 20, RD) + f'<circle cx="260" cy="460" r="30" fill="{RD}" opacity=".25"/>'
b += g(rect(0, 0, 14, 100, '#fff', 4) + circ(7, 0, 11, '#fff'), 250, 330, 1, 20) + katori(580, 470, 130, '#f6e65a') + T(580, 530, 'lemon juice', 's') + T(260, 560, 'soapy dab turns red', 's')
put(U, 'setup.e1.1', b)
b = table(390) + tstrip(150, 400, 280, 120, Y) + circ(260, 460, 20, '#f6d24a') + g(rect(0, 0, 14, 100, '#fff', 4) + circ(7, 0, 11, '#f6e65a'), 250, 330, 1, 20) + katori(580, 470, 130, '#f6e65a') + T(260, 560, 'back to yellow', 's') + T(580, 530, 'lemon juice', 's')
put(U, 'setup.e1.2', b)
b = table(380) + tstrip(80, 420, 180, 80, Y) + tstrip(310, 420, 180, 80, Y) + rect(310, 420, 90, 80, '#8e7a60', 3) + tstrip(540, 420, 180, 80, Y)
b += T(170, 540, 'window', 's') + T(400, 540, 'half-covered', 's') + T(630, 540, 'drawer', 's') + T(400, 380, 'day 1', 't')
put(U, 'setup.e2.0', b)
b = rect(40, 60, 380, 460, '#cfe9f6', 10) + thin(230, 60, 230, 520, INK, 5) + rect(20, 500, 420, 28, WOOD, 4) + sun(120, 130)
b += tstrip(110, 300, 90, 40, Y) + tstrip(270, 300, 90, 40, Y) + rect(270, 300, 45, 40, '#8e7a60', 2) + circ(155, 300, 6, '#ccc') + circ(315, 300, 6, '#ccc')
b += rect(500, 160, 250, 320, '#c58b4e', 8) + rect(515, 290, 220, 40, '#e0a96a', 4) + tstrip(560, 300, 100, 18, Y) + circ(625, 365, 5, '#444') + T(625, 540, 'dark drawer', 's') + T(230, 560, 'sunny window', 's')
put(U, 'setup.e2.1', b)
b = table(330)
for x, f, l in ((130, '#f4e9b8', 'faded'), (400, '#f6d86a', 'half-faded'), (670, Y, 'yellow')): b += tstrip(x - 90, 380, 180, 90, f) + T(x, 520, l, 's')
b += tstrip(310, 380, 90, 90, '#f4e9b8') + T(400, 330, 'day 7', 't')
b = b.replace(tstrip(310, 380, 90, 90, '#f4e9b8'), '').replace(tstrip(310, 380, 180, 90, '#f6d86a'), tstrip(310, 380, 90, 90, '#f4e9b8') + tstrip(400, 380, 90, 90, Y))
put(U, 'setup.e2.2', b)

U = 'sci.chemistry.bonds.L5'
b = table(380) + rect(260, 392, 270, 50, '#fff', 4).replace('<rect', '<rect', 1) + plate(400, 440, 150, 34, '#dfe3ea') + coin(400, 436, 24)
for x, f, l in ((150, '#cfeaf7', 'water'), (560, '#f1e4ad', 'soapy water'), (700, '#e8c14a', 'oil')): b += katori(x, 560, 110, f)
b = table(380) + plate(400, 440, 170, 38, '#dfe3ea') + coin(400, 436, 26) + katori(120, 560, 110, '#9bd0ec', label='water') + katori(400, 560, 110, '#e8f0d8', label='soapy water') + katori(680, 560, 110, '#e8c14a', label='oil')
put(U, 'setup.e1.0', b)
b = table(470) + g(el(0, 0, 90, 12, '#d9a82e') + path('M-80,0 Q-70,-80 0,-85 Q70,-80 80,0 Z', '#9bd0ec') + path('M-80,0 Q0,-6 80,0', 'none', 3), 400, 440, 1.2)
b += g(rect(0, 0, 18, 110, '#fff', 4) + path('M3,110 L9,150', 'none', 6, INK) + path('M0,0 L18,0', 'none', 3), 391, 100, 1) + thin(409, 260, 409, 300, INK, 0)
b += drop(400, 250, .6) + thin(340, 255, 340, 330, INK, 3) + arrow(300, 330, 300, 255) + T(215, 300, '1 cm', 's')
put(U, 'setup.e1.1', b)

U = 'sci.chemistry.electrochemistry.L5'
labs = ['dry', 'tap water', 'salt water', 'oiled', 'foil']; fills = [None, '#cfeaf7', '#cfeaf7', '#f1e4ad', None]
def nailt(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-4, 0, 8, 100, '#8b8d96', 2) + rect(-12, -6, 24, 10, '#8b8d96', 2) + '</g>'
b = table(430)
for i in range(5):
    x = 90 + i * 155
    b += tumbler(x, 500, 100, 140, '#e8f4fb') + f'<rect x="{x-38}" y="440" width="76" height="52" fill="{fills[i] or "#e8f4fb"}" opacity=".55"/>' + nailt(x, 370 + (10 if i else 0)) + T(x, 550, labs[i], 's')
b = b.replace(nailt(90 + 4 * 155, 380), nailt(90 + 4 * 155, 380) + rect(90 + 4 * 155 - 38, 400, 76, 20, '#c9ced8', 3))
put(U, 'setup.e1.0', b)
b = rect(20, 260, 760, 24, WOOD, 4) + rect(30, 40, 740, 220, '#cfe9f6', 8) + sun(680, 100, 28)
for i in range(5):
    x = 100 + i * 120
    b += tumbler(x, 255, 80, 110, '#e8f4fb') + nailt(x, 170) + T(x, 305, str(i + 1), 's')
    if i in (1, 2): b += f'<rect x="{x-28}" y="195" width="56" height="58" fill="#c46a2e" opacity=".35"/>'
b += notebook(60, 360, 180, 130) + pencil(280, 440, 90, -8) + T(500, 450, 'rust haze in two', 's') + T(400, 560, 'look and draw every day', 's')
put(U, 'setup.e1.2', b, '#efe3cc')

U = 'sci.chemistry.elements.L5'
sym = ['H', 'He', 'C', 'N', 'O', 'Na', 'Mg', 'Al', 'Si', 'S', 'Cl', 'Ca', 'Fe', 'Cu', 'Zn', 'Ag', 'Sn', 'Au', 'Hg', 'Pb', 'K', 'Li', 'Ne', 'Ni']
dc = ['#e8593b', '#4aa3df', '#f6c744']
b = table(10, '#d9a066')
for i, s_ in enumerate(sym):
    x, y = 40 + (i % 6) * 125, 60 + (i // 6) * 125
    b += rect(x, y, 105, 100, '#fff', 6) + T(x + 52, y + 58, s_, 't') + circ(x + 86, y + 18, 8, dc[i % 3]) + thin(x + 14, y + 80, x + 60, y + 80, '#a8c4e8', 3)
b += T(400, 580, 'one card for each element', 's')
put(U, 'setup.e1.0', b)

U = 'sci.chemistry.reaction-speed.L5'
b = table(380)
for i, l in enumerate(('fridge', 'counter', 'wrapped warm', 'no starter')): b += katori(110 + i * 190, 480, 130, '#f4efe0', label=l)
put(U, 'setup.e1.0', b)
b = rect(20, 40, 240, 480, '#e8f3f8', 10) + rect(30, 200, 220, 10, '#aab4bf', 2) + katori(140, 200, 100, '#f4efe0') + T(140, 250, 'fridge', 's')
b += table(400).replace('x="-10"', 'x="290"').replace('width="820"', 'width="260"') + katori(350, 400, 90, '#f4efe0') + katori(470, 400, 90, '#f4efe0') + T(410, 450, 'counter', 's')
b += rect(590, 330, 170, 130, '#e8593b', 10) + rect(600, 300, 150, 40, '#c9ced8', 8) + ''.join(thin(590, 350 + k * 25, 760, 350 + k * 25, '#fff6e0', 4) for k in range(4)) + T(675, 500, 'towel + closed dabba', 's')
put(U, 'setup.e1.2', b)
b = table(450) + book(60, 330, 130, 40, '#4a7fc4') + book(60, 370, 130, 40, RED) + book(60, 410, 130, 40, GREEN)
b += poly([(60, 330), (60, 220), (420, 450), (200, 450)], 'none').replace('fill="none"', 'fill="#c9a97a"') if False else ''
b += path('M70,320 L260,395 L260,405 L70,330 Z', '#c9a97a') + book(540, 350, 130, 40, '#4a7fc4') + book(540, 390, 130, 60, RED)
b += path('M440,450 L540,350 L540,342 L430,445 Z', '#c9a97a') + T(130, 290, 'start ramp', 's') + T(600, 320, 'ridge', 's') + T(400, 520, 'flat floor', 's')
put(U, 'setup.e2.0', b)
b = table(450) + book(60, 330, 130, 40, '#4a7fc4') + book(60, 370, 130, 40, RED) + book(60, 410, 130, 40, GREEN) + path('M70,320 L260,395 L260,405 L70,330 Z', '#c9a97a')
b += marble(90, 312) + ruler(215, 310, 135, True, 20) + T(160, 240, 'measured height', 's')
b += book(540, 350, 130, 40, '#4a7fc4') + book(540, 390, 130, 60, RED) + path('M440,450 L540,350 L540,342 L430,445 Z', '#c9a97a') + marble(548, 330) + arrow(500, 300, 560, 300)
put(U, 'setup.e2.1', b)

U = 'sci.classification.keys-and-kingdoms.L5'
b = ''
letters = ['ACGTTACGGACT', 'ACGTTACGGATT', 'TCGAAGCGTACT', 'TCGAAGCGTATT']
for i in range(4):
    x, y = 40 + (i % 2) * 380, 40 + (i // 2) * 270
    b += rect(x, y, 340, 230, '#fff', 8) + T(x + 170, y + 40, f'Being {i+1}', 't') + T(x + 170, y + 90, letters[i], 't')
    if i in (0, 2):
        b += path(f'M{x+170},{y+210} L{x+170},{y+150}', 'none', 6, BROWN) + path(f'M{x+170},{y+165} Q{x+130},{y+140} {x+120},{y+130}', 'none', 4, GREEN) + path(f'M{x+170},{y+160} Q{x+210},{y+140} {x+220},{y+130}', 'none', 4, GREEN) + path(f'M{x+170},{y+210} L{x+140},{y+225} M{x+170},{y+210} L{x+200},{y+225}', 'none', 4, BROWN)
    else:
        b += el(x + 170, y + 180, 50, 24, '#6bb8e6') + poly([(x + 215, y + 180), (x + 250, y + 160), (x + 250, y + 200)], '#6bb8e6') + dot(x + 140, y + 174, 4)
put(U, 'setup.e1.2', b, '#e9dcc3')

# ---- seasons, time zones, ecology ----
U = 'sci.day-night-seasons.seasons.L5'
def card(x, y, w, h, rot=0, f='#fff'): return f'<g transform="rotate({rot} {x} {y+h})">' + rect(x - w / 2, y, w, h, f, 3) + '</g>'
b = table(400) + book(60, 340, 150, 30, '#4a7fc4') + book(60, 370, 150, 30, RED) + torch(70, 320, 0, True) + card(600, 250, 12, 150) + circ(606, 330, 20, '#ffe66a') + el(560, 330, 0, 0, '#fff')
b += thin(300, 320, 598, 320, '#f2a516', 4).replace('<line', '<line stroke-dasharray="3 9"') + arrow(330, 460, 580, 460) + arrow(580, 460, 330, 460) + T(455, 500, '30 cm', 's') + T(600, 235, 'white card', 's')
put(U, 'setup.e1.0', b)
b = table(400) + book(60, 340, 150, 30, '#4a7fc4') + book(60, 370, 150, 30, RED) + torch(70, 320, 0, True) + f'<g transform="rotate(-25 600 400)">' + rect(594, 240, 12, 160, '#fff', 3) + '</g>'
b += el(590, 320, 24, 52, '#ffe66a', 18) + thin(300, 320, 570, 320, '#f2a516', 4).replace('<line', '<line stroke-dasharray="3 9"') + arrow(330, 470, 580, 470) + arrow(580, 470, 330, 470) + T(455, 510, 'still 30 cm', 's') + T(620, 215, 'card leaned back', 's')
b += path('M560,400 A40,40 0 0 1 598,368', 'none', 3) + T(530, 435, 'angle', 's')
put(U, 'setup.e1.1', b)
b = table(400) + rect(0, 0, 0, 0, '#fff', 0) + ruler(30, 410, 450, False, 30) + book(30, 340, 130, 30, '#4a7fc4') + book(30, 370, 130, 30, RED)
b += torch(200, 372, 0, True).replace('translate(200 372)', 'translate(200 372)') + card(640, 250, 12, 150) + circ(646, 330, 16, '#ffe66a') + arrow(200, 475, 120, 475) + T(160, 520, 'back 1 cm', 's') + T(646, 235, 'card upright', 's')
put(U, 'setup.e1.3', b)
b = table(480) + circ(400, 270, 190, '#c6e04a') + circ(400, 270, 190, 'none') + ''.join(f'<ellipse cx="400" cy="{270+d}" rx="{int(190*math.sqrt(1-(d/190)**2))}" ry="12" fill="none" stroke="#e8593b" stroke-width="7"/>' for d in (0, -127, 127))
b += circ(400, 85, 9, RED) + T(470, 88, 'red dot (top)', 's', 'start') + T(400, 570, 'a sweet lime with three rubber bands', 's')
b = b.replace(circ(400, 270, 190, 'none'), '')
put(U, 'setup.e2.0', b)
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + circ(400, 300, 230, 'none').replace('class="o"', 'class="o" stroke-dasharray="8 8" style="stroke-width:3"')
b += tumbler(400, 340, 60, 80, STEEL) + bulb(400, 270, True, .8)
for i, (x, y) in enumerate(((400, 70), (630, 300), (400, 530), (170, 300))): b += rect(x - 22, y - 22, 44, 44, '#fff', 4) + T(x, y + 9, str(i + 1), 't')
b += T(400, 575, 'each mark 60 cm from the lamp', 's') + T(400, 188, 'lamp', 's').replace('y="188"', 'y="220"') if False else ''
b += T(400, 586, 'each 60 cm from the lamp', 's')
put(U, 'setup.e2.1', b)
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + tumbler(500, 520, 100, 120, STEEL) + rect(60, 400, 70, 120, '#c9ced8', 6) + lamp_big(130, 330)
b = table(470) + lamp_big(110, 330) + rect(70, 400, 80, 70, '#c9ced8', 6) + tumbler(520, 470, 120, 120, STEEL)
b += circ(520, 300, 100, '#4a9fd6') + f'<path d="M520,200 A100,100 0 0 0 520,400 A60,100 0 0 1 520,200Z" fill="#ffe66a" opacity=".6"/>' + path('M470,450 L570,150', 'none', 4, INK).replace('class="o"', 'class="o" style="stroke-dasharray:8 8"')
b = b.replace(path('M470,450 L570,150', 'none', 4, INK).replace('class="o"', 'class="o" style="stroke-dasharray:8 8"'), '')
b += circ(500, 205, 9, RED) + path('M575,300 A80,80 0 0 1 560,240', 'none', 3) + T(520, 150, 'top dot leans towards the lamp', 's').replace('x="520"', 'x="480"') + thin(210, 330, 400, 330, '#f2a516', 4).replace('<line', '<line stroke-dasharray="3 9"') + T(520, 575, 'place 1', 's')
put(U, 'setup.e2.2', b)
b = notebook(100, 40, 600, 500)
for i in range(4):
    x = 180 + i * 130
    b += rect(x, 440 - 60 - i * 6, 40, 60 + i * 6, BLUE, 2) + rect(x + 42, 440 - 60 - i * 6 + 0, 40, 60 + i * 6 - 0, '#e8593b', 2).replace('<rect', '<rect', 1) if False else ''
    h1, h2 = 100 + i * 0, 100 + i * 50
    b += rect(x, 440 - h1, 42, h1, BLUE, 2) + rect(x + 42, 440 - h2 - 0, 42, h2, ORG, 2) + T(x + 42, 475, 'city ' + 'ABCD'[i], 's')
b += thin(150, 440, 660, 440, INK, 4) + thin(150, 80, 150, 440, INK, 4) + T(250, 90, 'summer', 's', 'start') + rect(180, 70, 16, 16, ORG, 2) + rect(180, 100, 16, 16, BLUE, 2)
b = b.replace(rect(180, 70, 16, 16, ORG, 2) + rect(180, 100, 16, 16, BLUE, 2), rect(190, 60, 20, 20, BLUE, 2) + rect(400, 60, 20, 20, ORG, 2) + T(220, 78, 'winter', 's', 'start') + T(430, 78, 'summer', 's', 'start')).replace(T(250, 90, 'summer', 's', 'start'), '')
put(U, 'setup.e3.2', b)

U = 'sci.day-night-seasons.time-zones.L5'
b = rect(80, 60, 640, 480, '#fff', 8) 
cols = ['city', 'sunrise', 'sunset', 'middle']
for i, c in enumerate(cols): b += T(170 + i * 150, 120, c, 't') if i else T(150, 120, c, 't')
for r in range(1, 6): b += thin(80, 120 + r * 70 - 40, 720, 120 + r * 70 - 40, '#a8c4e8', 3)
for i in range(1, 4): b += thin(80 + i * 160 + (0 if i else 0), 80, 80 + i * 160, 500, '#a8c4e8', 3)
b = rect(60, 60, 680, 480, '#fff', 8)
for i, c in enumerate(('city', 'sunrise', 'sunset', 'middle')): b += T(135 + i * 170, 115, c, 't')
for r in range(5): b += thin(60, 140 + r * 80, 740, 140 + r * 80, '#a8c4e8', 3)
for i in range(1, 4): b += thin(60 + i * 170, 60, 60 + i * 170, 540, '#a8c4e8', 3)
rows = (('Delhi', '6:40', '17:30'), ('Kolkata', '', ''), ('', '', ''), ('', '', ''))
for r, (c, a, d) in enumerate(rows[:2]): b += T(135, 190 + r * 80, c, 's') + (T(305, 190, a, 's') + T(475, 190, d, 's') if a else '')
put(U, 'setup.e1.1', b, '#e9dcc3')

U = 'sci.ecology.interdependence.L5'
b = table(420)
for i, n in enumerate((4, 8, 16)):
    x = 150 + i * 250
    b += tumbler(x, 520, 150, 150, '#e8f4fb').replace('fill="#c9ced8"', 'fill="#dfe8ee"') + rect(x - 52, 470, 104, 36, '#8a6a42', 4)
    for k in range(n if n < 16 else 12):
        sx = x - 50 + (k * (100 / max(n - 1, 1) if n < 16 else 9)) if n < 16 else x - 50 + k * 9
        h = 85 - i * 18 + (k % 3) * 4
        b += path(f'M{sx},470 q{(3 if i<2 else (-1)**k*8)},{-h/2} {(0 if i<2 else (-1)**k*14)},{-h}', 'none', 4, '#5fae4a')
b += ruler(36, 330, 140, True, 14) if False else ''
b += T(150, 570, 'few', 's') + T(400, 570, 'some', 's') + T(650, 570, 'packed', 's')
put(U, 'setup.e1.2', b)
b = rect(0, 0, 800, 600, '#fff', 0) + rect(30, 30, 740, 400, '#fff', 4)
for gi in range(3):
    for k in range(4):
        x = 100 + gi * 240 + k * 36
        b += path(f'M{x},330 Q{x+6},230 {x},170', 'none', 5, '#5fae4a') + leaf(x + 12, 200, 14, 8, -30) + leaf(x - 12, 230, 14, 8, 30) + path(f'M{x},330 q-8,30 -12,50 M{x},330 q6,30 10,50', 'none', 3, '#8a6a42')
b += ruler(60, 470, 680, False, 20) + T(165, 80, 'few', 's') + T(405, 80, 'some', 's') + T(645, 80, 'packed', 's')
put(U, 'setup.e1.3', b, '#f3ece0')

U = 'sci.ecology.populations.L5'
b = rect(60, 60, 400, 400, '#d8c9a3', 6)
for i in range(1, 8): b += thin(60 + i * 50, 60, 60 + i * 50, 460, INK, 2) + thin(60, 60 + i * 50, 460, 60 + i * 50, INK, 2)
rr = random.Random(3)
cells_ = rr.sample([(i, j) for i in range(8) for j in range(8)], 20)
for i, j in cells_: b += circ(85 + i * 50, 85 + j * 50, 14, '#4f9a45') + path(f'M{85+i*50},{85+j*50+14} l0,6', 'none', 3, BROWN)
b += circ(85 + 7 * 50 - 100, 85 + 7 * 50, 14, '#fff').replace('fill="#fff"', 'fill="none" stroke-dasharray="4 4"') if False else ''
b += bean(560, 150, '#8b3a2b', 20) + arrow(560, 175, 560, 240) + T(560, 275, 'empty square:', 's') + T(560, 300, 'new tree', 's')
b += rect(520, 360, 220, 140, '#fff', 6) + T(630, 395, 'round | trees', 's') + thin(520, 410, 740, 410, '#a8c4e8', 3) + thin(520, 450, 740, 450, '#a8c4e8', 3) + thin(600, 360, 600, 500, '#a8c4e8', 3)
put(U, 'setup.e1.2', b, '#efe3cc')
b = table(300) + rect(90, 350, 400, 180, '#6aa6d6', 6) + ''.join(thin(90, 370 + k * 30, 490, 370 + k * 30, '#fff6e0', 3) for k in range(6)) + T(290, 560, 'folded cloth 40 by 30 cm', 's')
for k in range(12): b += bean(130 + ((k * 97) % 330), 380 + ((k * 53) % 130), '#8b3a2b', (k * 37) % 90)
b += rect(570, 400, 130, 130, '#c9a97a', 3) + T(635, 560, 'cardboard square', 's') + T(290, 330, '12 beans = the rats', 's')
put(U, 'setup.e2.0', b)

# ---- electricity, energy ----
FOIL = '#dfe3ea'
def lampholder(cx, cy, glow=False, dim=False):
    b = rect(cx - 30, cy + 10, 60, 24, GREY, 4) + circ(cx, cy - 12, 24, '#ffe66a' if glow else '#e4eef3')
    if glow: b = f'<circle cx="{cx}" cy="{cy-12}" r="{44 if not dim else 34}" fill="#fff3a0" opacity="{.8 if not dim else .5}"/>' + b
    return b + path(f'M{cx-8},{cy-4} L{cx-4},{cy-18} L{cx+4},{cy-8} L{cx+8},{cy-20}', 'none', 3)
def foil(pts): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#7c8494" stroke-width="12" stroke-linejoin="round"/><polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{FOIL}" stroke-width="7" stroke-linejoin="round"/>'
def cellrow(x, y, n=2):
    b = ''
    for i in range(n): b += rect(x + i * 80, y, 80, 46, '#4aa36a', 6) + rect(x + i * 80 + 76, y + 14, 8, 18, '#c9ced8', 2)
    return b + T(x + 14, y - 8, '+', 't') + T(x + n * 80 - 6, y - 8, '–', 't')
U = 'sci.electricity.circuits.L5'
b = rect(60, 70, 680, 460, '#d9c7a0', 10) + foil([(300, 300), (140, 300), (140, 160), (250, 160)]) + foil([(350, 160), (560, 160), (560, 300), (480, 300)]) + foil([(300, 300), (400, 300)])
b = rect(60, 70, 680, 460, '#d9c7a0', 10) + cellrow(320, 380) + foil([(140, 403), (140, 200), (250, 200)]) + foil([(370, 200), (440, 200)]) + foil([(560, 403), (560, 200), (520, 200)]) + foil([(140, 403), (320, 403)]) + foil([(480, 403), (560, 403)])
b += lampholder(300, 190) + lampholder(480, 190) + rect(420, 190, 0, 0, '#fff', 0) + T(400, 70, 'card base', 's').replace('y="70"', 'y="95"') + T(400, 500, 'switch left open', 's') + rect(270, 450, 0, 0, '#fff', 0)
b = b.replace(foil([(370, 200), (440, 200)]), foil([(330, 200), (450, 200)]))
put(U, 'setup.e1.1', b)
def clipsw(x, y, closed):
    b = circ(x - 40, y, 10, '#7c8494') + circ(x + 70, y, 10, '#7c8494')
    b += path(f'M{x-40},{y} L{x+(60 if closed else 40)},{y-(0 if closed else 40)}', 'none', 9, '#b9bfc9') + circ(x - 40, y, 6, INK)
    return b
b = table(300) if False else ''
for i, (cl, lab) in enumerate(((False, 'open'), (True, 'closed'))):
    ox = 60 + i * 380
    b += rect(ox, 100, 320, 330, '#d9c7a0', 10) + foil([(ox + 30, 300), (ox + 90, 300)]) + foil([(ox + 220, 300), (ox + 290, 300)]) + clipsw(ox + 130, 300, cl) + T(ox + 160, 470, lab, 't')
b += T(400, 560, 'paper clip on a pin, between two foil strips', 's')
put(U, 'setup.e1.2', b)
b = ''
for i, pos in enumerate(('1', '2', '3')):
    ox = 30 + i * 255
    b += rect(ox, 100, 235, 360, '#d9c7a0', 10) + cellrow(ox + 38, 380, 1).replace(T(ox + 38 + 14, 372, '+', 't'), '') + foil([(ox + 30, 300), (ox + 30, 190), (ox + 70, 190)]) + foil([(ox + 165, 190), (ox + 205, 190), (ox + 205, 300), (ox + 30, 300)]) + lampholder(ox + 117, 180) + T(ox + 117, 500, f'switch place {pos}', 's')
    sw = [(ox + 30, 245), (ox + 117, 300), (ox + 205, 245)][i]
    b += circ(sw[0], sw[1], 13, '#ffd84a') + path(f'M{sw[0]-8},{sw[1]} l16,0', 'none', 4)
put(U, 'setup.e1.3', b, '#efe3cc')
def diag(ox, oy, n, sw=True):
    w = 90 + n * 70
    b = rect(ox, oy, w, 110, 'none', 4).replace('fill="none"', 'fill="#fff"')
    b += rect(ox + 20, oy + 110 - 8, 30, 16, '#4aa36a', 2) + rect(ox + 56, oy + 110 - 8, 30, 16, '#4aa36a', 2) + circ(ox + 12, oy + 46, 0, '#fff')
    b += rect(ox + w - 80, oy + 110 - 14, 40, 28, '#fff6e0', 2) if False else ''
    for k in range(n): b += circ(ox + 60 + k * 70, oy, 17, '#fff3a0') + path(f'M{ox+50+k*70},{oy+4} l5,-9 l5,9 l5,-9', 'none', 2.5)
    b += circ(ox + w, oy + 55, 8, '#ffd84a')
    return b
b = ''
for i, n in enumerate((1, 2, 3)):
    oy = 70 + i * 170
    b += diag(60, oy, n) + T(560, oy + 70, f'{n} lamp' + ('s' if n > 1 else ''), 't', 'start') + T(60, oy - 30, '', 's')
put(U, 'setup.e2.0', b, '#fff')
b = rect(40, 80, 340, 400, '#d9c7a0', 10) + rect(420, 80, 340, 400, '#d9c7a0', 10)
b += cellrow(80, 400) + lampholder(210, 220, True) + foil([(80, 420), (60, 420), (60, 250), (180, 250)]) + foil([(240, 250), (360, 250), (360, 423), (240, 423)]) + T(210, 540, 'one lamp: bright', 's')
b += cellrow(460, 400) + lampholder(540, 200, True, True) + lampholder(660, 200, True, True) + foil([(460, 420), (440, 420), (440, 230), (510, 230)]) + foil([(570, 230), (630, 230)]) + foil([(690, 230), (740, 230), (740, 423), (620, 423)]) + T(590, 540, 'two lamps: each dimmer', 's')
put(U, 'setup.e2.1', b, '#efe3cc')

U = 'sci.electricity.static-and-charge.L5'
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(140, 40, 520, 330, '#fff', 4) + ''.join(thin(160 + k * 40, 50, 160 + k * 40, 360, '#7a90c4', 3) for k in range(13))
b += table(470) + tumbler(160, 520, 90, 120, STEEL) + tumbler(640, 520, 90, 120, STEEL) + rect(120, 392, 560, 18, '#f6d77a', 3) + thin(170, 392, 170, 392, INK, 0)
b += rect(380, 410, 40, 150, '#d6e4ee', 2) + T(400, 580, 'tape hanging still in front of the lines', 's').replace('y="580"', 'y="582"')
put(U, 'setup.e2.0', b)

U = 'sci.electricity.storing-charge.L5'
def capac(x, y, rot=0, stripe=True):
    b = rect(-18, -50, 36, 60, '#3a6fb0', 8) + rect(-18, -50, 12, 60, '#cdd8ea', 4) + path('M-9,-40 l0,40', 'none', 3, '#3a6fb0') + path('M-9,-10 l0,60 M9,-10 l0,80', 'none', 4, '#9a9fa8')
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def ledp(x, y, glow=False):
    b = (f'<circle cx="{x}" cy="{y-20}" r="60" fill="#ff7a6a" opacity=".45"/>' if glow else '') + path(f'M{x-20},{y} L{x-20},{y-30} A20,20 0 0 1 {x+20},{y-30} L{x+20},{y} Z', '#ff4a3a' if glow else '#e86a5a') + rect(x - 26, y, 52, 8, '#e86a5a', 2) + path(f'M{x-9},{y+8} l0,70 M{x+9},{y+8} l0,50', 'none', 4, '#9a9fa8')
    return b
def resistor(x, y): return path(f'M{x-50},{y} l20,0', 'none', 4, '#9a9fa8') + rect(x - 30, y - 12, 60, 24, '#e8c898', 10) + ''.join(thin(x - 18 + k * 14, y - 12, x - 18 + k * 14, y + 12, c, 5) for k, c in enumerate((BROWN, INK, RED))) + path(f'M{x+30},{y} l20,0', 'none', 4, '#9a9fa8')
b = table(380) + cellrow(60, 400) + capac(380, 450) + ledp(500, 470) + resistor(660, 470) + T(380, 575, 'striped leg', 's') + T(220, 470, 'cells', 's')
b += T(380, 345, 'capacitor', 's') + T(500, 360, 'LED', 's') + T(660, 345, 'resistor', 's')
b += T(545, 575, 'longer leg', 's')
put(U, 'setup.e1.0', b)
b = table(440) + cellrow(180, 330) + capac(210, 480, 0) + T(370, 270, 'touch the legs to the cells for 1 second', 's').replace('x="370"', 'x="400"') + path('M210,400 L210,376', 'none', 4, INK)
b = rect(0, 0, 0, 0, '#fff', 0) + table(440) + cellrow(200, 300) + path('M215,440 L215,346', 'none', 5, '#9a9fa8') + path('M293,440 L293,346', 'none', 5, '#9a9fa8') + rect(190, 440, 130, 40, '#3a6fb0', 8) + rect(190, 440, 36, 40, '#cdd8ea', 6) + T(400, 260, 'legs touch the cells', 's') + T(200, 270, '+', 't') + T(380, 330, '–', 't') + T(207, 520, 'striped leg to –', 's', 'start')
b = b.replace(T(200, 270, '+', 't'), '').replace(T(380, 330, '–', 't'), '').replace(T(207, 520, 'striped leg to –', 's', 'start'), T(255, 530, 'striped leg to the minus end', 's'))
b = b.replace(path('M215,440 L215,346', 'none', 5, '#9a9fa8'), path('M205,440 L205,346', 'none', 5, '#9a9fa8')).replace(path('M293,440 L293,346', 'none', 5, '#9a9fa8'), path('M285,440 L285,346', 'none', 5, '#9a9fa8'))
put(U, 'setup.e1.1', b)
b = table(430) + rect(80, 400, 130, 44, '#3a6fb0', 8) + rect(80, 400, 36, 44, '#cdd8ea', 6) + path('M100,444 L100,500 L300,500', 'none', 5, '#9a9fa8') + path('M190,444 L190,520 L520,520 L520,480', 'none', 5, '#9a9fa8') + resistor(380, 500).replace('y="488"', 'y="488"') if False else ''
b = table(450) + ledp(420, 330, True) + resistor(260, 400) + rect(80, 330, 90, 40, '#3a6fb0', 8) + rect(80, 330, 28, 40, '#cdd8ea', 6) + path('M150,370 L150,420 L210,420', 'none', 5, '#9a9fa8') + path('M311,400 L400,400 L400,340', 'none', 5, '#9a9fa8') + path('M80,350 L60,350 L60,470 L430,470 L430,410', 'none', 5, '#9a9fa8')
b += T(420, 530, 'LED glows', 't') + T(100, 305, 'capacitor', 's').replace('x="100"', 'x="125"')
put(U, 'setup.e1.2', b)
b = table(450) + rect(60, 330, 100, 44, '#3a6fb0', 8) + rect(60, 330, 30, 44, '#cdd8ea', 6) + rect(170, 330, 100, 44, '#3a6fb0', 8) + rect(170, 330, 30, 44, '#cdd8ea', 6) + path('M100,374 L100,420 L420,420', 'none', 5, '#9a9fa8') + path('M230,374 L230,400 L300,400', 'none', 5, '#9a9fa8')
b = table(450) + rect(60, 330, 100, 44, '#3a6fb0', 8) + rect(60, 330, 30, 44, '#cdd8ea', 6) + rect(170, 330, 100, 44, '#3a6fb0', 8) + rect(170, 330, 30, 44, '#cdd8ea', 6) + ledp(520, 340, True) + resistor(400, 430) + path('M270,350 L330,350 L330,430 L350,430', 'none', 5, '#9a9fa8') + path('M60,352 L40,352 L40,490 L540,490 L540,430', 'none', 5, '#9a9fa8')
b += T(215, 310, 'two capacitors side by side', 's') + T(400, 560, 'stripe to stripe', 's')
put(U, 'setup.e1.3', b)

U = 'sci.energy.engines-and-fridges.L5'
b = table(420) + katori(150, 520, 200, '#cfeaf7') + katori(400, 520, 200, '#9bd0ec') + katori(650, 520, 200, '#e8f4fb') + T(150, 570, 'room', 's') + T(400, 570, 'fridge-cold', 's') + T(650, 570, 'ice water', 's')
b += rect(120, 335, 60, 150, '#cfeaf7', 14) + rect(137, 307, 26, 32, '#9bd0ec', 4) + rect(120, 425, 60, 60, '#6bb8e6', 10)
for x, y in ((630, 460), (665, 470), (690, 452)): b += rect(x - 15, y - 15, 30, 30, '#f2fbff', 5)
put(U, 'setup.e2.0', b)

# ---- laws of energy, stored energy ----
U = 'sci.energy.laws-of-energy.L5'
def box(x, y, w, h, lid=True):
    b = rect(x, y, w, h, '#dff0f8', 8)
    return b + (rect(x - 6, y - 14, w + 12, 18, '#9bd0ec', 4) if lid else '')
def headcoin(x, y, h=True, r=24): return circ(x, y, r, '#d9b13a') + circ(x, y, r * .65, '#e9c95a').replace('class="o"', 'class="o" style="stroke-width:2"') + T(x, y + 8, 'H' if h else 'T', 's').replace('class="s"', 'class="s" style="font-size:20px"')
b = table(470) + box(220, 330, 360, 140) + headcoin(340, 430) + headcoin(450, 430) + T(400, 300, 'closed lid', 's').replace('y="300"', 'y="295"') + T(400, 550, '2 coins, heads up', 's')
put(U, 'setup.e1.0', b)
b = table(250) + rect(150, 300, 500, 200, '#dff0f8', 8) + ''.join(headcoin(230 + (k % 2) * 160, 370 + (k // 2) * 0 + 0 if False else 380, k % 3 != 1) for k in range(1)) 
b = table(250) + rect(150, 300, 500, 200, '#dff0f8', 8) + headcoin(270, 400, False) + headcoin(530, 400, True) + T(400, 560, 'lid off: a mix of heads and tails', 's')
put(U, 'setup.e1.2', b)
def thermo(x, y, lvl, col):
    return rect(x - 8, y - 90, 16, 120, '#fff', 8) + rect(x - 4, y + 30 - lvl, 8, lvl, col, 2) + circ(x, y + 36, 14, col)
b = table(440) + tumbler(230, 520, 130, 190, '#6bb8e6') + tumbler(570, 520, 130, 190, '#f6c89a') + thermo(230, 320, 60, '#2a7bd6') + thermo(570, 320, 100, RED) + T(230, 570, 'cold', 't') + T(570, 570, 'warm', 't')
put(U, 'setup.e2.0', b)
b = table(480) + path('M120,300 Q120,500 400,510 Q680,500 680,300 Z', '#dff0f8') + rect(122, 360, 556, 140, '#9bc4e6', 40) + el(400, 300, 280, 22, '#c8e4f4') + thermo(400, 330, 80, '#a060c0') if False else ''
b = table(500) + path('M120,300 Q120,500 400,510 Q680,500 680,300 Z', '#dff0f8') + path('M126,370 Q130,495 400,503 Q670,495 674,370 Z', '#a9c4e6') + el(400, 300, 280, 22, '#eef6fa') + thermo(430, 360, 70, '#9a6ac0').replace('y="270"', 'y="270"')
b += g(tumbler(0, 0, 90, 110, '#6bb8e6'), 130, 190, .8) + g(tumbler(0, 0, 90, 110, '#f6c89a'), 670, 190, .8) + path('M200,160 q40,40 70,100', 'none', 6, '#6bb8e6') + path('M600,160 q-40,40 -70,100', 'none', 6, '#f6c89a') + T(400, 570, 'stir gently, then read the thermometer', 's')
put(U, 'setup.e2.1', b)
b = table(430) + g(tumbler(0, 0, 100, 130, '#6bb8e6'), 120, 520, 1) + rect(100, 520, 0, 0, '#fff', 0)
b = table(430) + katori(230, 510, 120, '#6bb8e6') if False else table(430) + rect(90, 400, 110, 100, '#f6f6f6', 12).replace('fill="#f6f6f6"', 'fill="#f6c89a"') + T(145, 540, '1 cup warm', 's') + rect(250, 400, 330, 100, '#6bb8e6', 12) + T(415, 540, '3 cups cold', 's') + path('M245,400 L245,500', 'none', 4)
b = table(430) + g(path('M0,0 L110,0 L100,100 L10,100 Z', '#f6c89a') + el(55, 0, 55, 10, '#fbe0c4') + path('M110,20 q36,10 0,60', 'none', 8, STEEL), 80, 390, 1) + g(path('M0,0 L140,0 L128,100 L12,100 Z', '#6bb8e6') + el(70, 0, 70, 12, '#9bd0ec') , 260, 390, 1)
b += path('M200,380 q100,-90 220,-30', 'none', 4).replace('class="o"', 'class="o" marker-end="url(#a)"') + path('M120,300 q-40,0 0,0', 'none', 0)
b += path('M450,430 L750,430 L730,520 L470,520 Z', '#dff0f8') + el(600, 430, 150, 22, '#eef6fa') + T(135, 540, '1 cup warm', 's') + T(325, 540, '3 cups cold', 's') + T(600, 570, 'into the bowl', 's')
put(U, 'setup.e2.2', b)

U = 'sci.energy.stored-energy.L5'
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(90, 40, 40, 520, '#9a7a5a', 4) + rect(40, 40, 50, 520, '#b58e68', 2).replace('x="40"', 'x="40"')
b = rect(40, 30, 160, 560, '#b58e68', 4) + rect(200, 30, 60, 560, '#c9a97a', 4) + rect(260, 30, 520, 560, '#f3ece0', 0) + rect(200, 60, 70, 18, '#f2c230', 3) + rect(270, 64, 160, 10, '#f2c230', 3)
b = rect(0, 0, 800, 600, '#f3ece0', 0) + rect(0, 0, 130, 600, '#9a7a5a', 0) + rect(130, 0, 30, 600, '#c9a97a', 0) + rect(160, 74, 220, 14, '#f2c230', 3) + thin(300, 88, 300, 360, '#444', 3)
b += circ(300, 372, 12, '#9a9fa8') + circ(318, 386, 12, '#9a9fa8') + circ(284, 388, 12, '#9a9fa8') + ruler(560, 100, 400, True, 20) + T(600, 80, 'ruler on wall', 's') + T(300, 440, 'bob of 3 nuts', 's') + T(300, 60, 'pencil taped out sideways', 's')
b += T(250, 530, 'thread 50 cm', 's')
put(U, 'setup.e1.0', b)
b = rect(0, 0, 800, 600, '#f3ece0', 0) + rect(0, 0, 100, 600, '#9a7a5a', 0) + rect(100, 0, 24, 600, '#c9a97a', 0) + rect(124, 70, 260, 14, '#f2c230', 3) + rect(124, 280, 160, 14, '#f2c230', 3)
b += thin(380, 84, 380, 300, '#555', 3) + circ(380, 316, 14, '#9a9fa8')
b += path('M380,84 L220,284 A0,0 0 0 0 220,284', 'none', 0)
b += f'<path d="M380,84 L250,238" stroke="#555" stroke-width="3" stroke-dasharray="4 6"/>'
b += thin(124, 120, 770, 120, '#c33', 2).replace('<line', '<line stroke-dasharray="6 6"') + T(520, 108, 'release mark', 's') + thin(124, 120, 124, 120) + circ(260, 120, 12, '#9a9fa8') + circ(500, 125, 12, '#9a9fa8') + path('M380,84 L500,125', 'none', 0)
b = rect(0, 0, 800, 600, '#f3ece0', 0) + rect(0, 0, 90, 600, '#9a7a5a', 0) + rect(90, 0, 20, 600, '#c9a97a', 0) + rect(110, 60, 120, 14, '#f2c230', 3)
bx, by = 340, 60
b += thin(bx, by, bx, 390, '#555', 3) + path('M340,60 L130,260', 'none', 0)
b += thin(bx, by, bx - 200, by + 240, '#555', 3).replace('<line', '<line stroke-dasharray="5 6"') + circ(bx - 200, by + 252, 13, '#9a9fa8') + T(bx - 200, by + 300, 'let go here', 's')
b += thin(bx, by, bx + 190, by + 220, '#555', 3).replace('<line', '<line stroke-dasharray="5 6"') + circ(bx + 190, by + 232, 13, '#bbb') + T(bx + 200, by + 285, 'rises on the far side', 's')
b += circ(bx, 402, 13, '#9a9fa8') + thin(100, 280, 800, 280, '#c33', 2).replace('<line', '<line stroke-dasharray="6 6"') + T(560, 268, 'mark: nearly same height', 's')
b += rect(100, 250, 100, 12, '#f2c230', 3) + T(150, 235, 'lower pencil', 's')
put(U, 'setup.e1.2', b)
b = table(460) + book(70, 370, 160, 30, '#4a7fc4') + book(70, 400, 160, 30, RED) + book(70, 430, 160, 30, GREEN) + path('M80,330 L520,460 L520,470 L80,340', '#c9a97a') if False else ''
b = table(470) + book(60, 380, 150, 30, '#4a7fc4') + book(60, 410, 150, 30, RED) + book(60, 440, 150, 30, GREEN) + path('M62,380 L220,380 L420,470 L330,470 Z', '#c9a97a').replace('class="o"', 'class="o"')
b = table(470) + book(60, 320, 150, 40, '#4a7fc4') + book(60, 360, 150, 40, RED) + book(60, 400, 150, 70, GREEN) + path('M62,322 L62,312 L360,470 L340,470 Z', '#c9a97a') + marble(78, 296) + thin(222, 320, 360, 320, RED, 3).replace('<line', '<line stroke-dasharray="6 5"') + T(300, 305, 'tape: start height', 's') + ruler(250, 330, 140, True, 20).replace('x="250"', 'x="250"') if False else ''
b = table(470) + book(60, 330, 150, 40, '#4a7fc4') + book(60, 370, 150, 40, RED) + book(60, 410, 150, 60, GREEN) + path('M62,332 L250,470 L225,470 L62,318 Z', '#c9a97a') + marble(82, 308) + thin(212, 330, 420, 330, RED, 3).replace('<line', '<line stroke-dasharray="6 5"') + T(320, 315, 'tape marks the start height', 's') + thin(212, 330, 212, 470, INK, 3) + T(250, 520, '12 cm', 't')
put(U, 'setup.e2.0', b)
b = rect(0, 0, 800, 600, '#e8dcc0', 0)
for i in range(10):
    for j in range(8): b += rect(i * 80, 180 + j * 52, 80, 52, '#efe6cf' if (i + j) % 2 else '#e3d8bc', 0).replace('class="o"', 'class="o" style="stroke-width:1.5;stroke:#b9ad8f"')
b += marble(130, 320) + rect(60, 450, 640, 36, '#f6d24a', 4) + ''.join(thin(80 + k * 40, 450, 80 + k * 40, 450 + (24 if k % 5 == 0 else 14), INK, 3) for k in range(16)) + marble(480, 320, 12, '#5a3a9a') if False else ''
b = rect(0, 0, 800, 600, '#e8dcc0', 0)
for i in range(11):
    for j in range(8): b += rect(i * 76, 170 + j * 56, 76, 56, '#efe6cf' if (i + j) % 2 else '#e3d8bc', 0).replace('class="o"', 'class="o" style="stroke-width:1.5;stroke:#b9ad8f"')
b += marble(110, 330) + marble(600, 330) + ruler(110, 400, 500, False, 25) + arrow(120, 330, 580, 330) + T(360, 300, 'how far it rolled', 's') + T(360, 480, 'tape measure along the floor', 's')
b += marble(110, 330, 11, '#e8593b')
put(U, 'setup.e2.2', b)

# ---- evolution, food ----
def sqstrip(x, y, n, sq=24, col=None, lab=None, colour_idx=()):
    b = ''
    for i in range(n):
        b += rect(x + i * sq, y, sq, sq + 4, col if i in colour_idx else '#fff', 0).replace('class="o"', 'class="o" style="stroke-width:2"') + T(x + i * sq + sq / 2, y + sq - 3, str(i + 1), 's').replace('class="s"', 'class="s" style="font-size:11px;stroke-width:3px"')
    if lab: b += T(x - 18, y + 22, lab, 't', 'end')
    return b
def die(x, y, s=40): return rect(x, y, s, s, '#fff', 8) + ''.join(circ(x + px * s, y + py * s, 3.5, INK) for px, py in ((.3, .3), (.7, .3), (.3, .7), (.7, .7), (.5, .5)))
U = 'sci.evolution.family-tree-of-life.L5'
b = table(470).replace('820', '820')
for i, l in enumerate('ABM'): b += sqstrip(70, 70 + i * 70, 30, 22, lab='') + T(36, 95 + i * 70, l if l != 'M' else '?', 't')
b = rect(0, 0, 800, 600, '#fff6e0', 0) + sqstrip(125, 60, 30, 22) + sqstrip(125, 130, 30, 22) + sqstrip(125, 200, 30, 22) + sqstrip(125, 270, 30, 22)
for i, l in enumerate(('A', 'B', 'C', 'Mystery')): b += T(115, 84 + i * 70, l, 's', 'end')
b += table(400) + tumbler(250, 520, 130, 150, STEEL) + ''.join(rect(205 + k * 14, 385 - (k % 2) * 8, 18, 18, '#fff', 2).replace('class="o"', 'class="o" style="stroke-width:2"') for k in range(6)) + die(520, 460, 70) + T(250, 575, 'chits 1 to 30', 's') + T(555, 575, 'one die', 's')
b = b.replace('fill="#fff6e0"', 'fill="#fff6e0"')
put(U, 'setup.e1.0', b)
b = ''
for i, (l, n) in enumerate((('A', 3), ('B', 7), ('C', 11))):
    y = 100 + i * 150
    b += sqstrip(70, y, 30, 22, '#f28c28', colour_idx=range(n)) + T(55, y + 22, l, 't', 'end') + T(400, y + 66, f'{[10,20,40][i]} rounds: {n} coloured', 's')
put(U, 'setup.e1.3', b)
b = table(380)
b += sqstrip(150, 80, 12, 38, '#fff') + T(130, 112, 'FAST', 's', 'end') + sqstrip(150, 170, 12, 38) + T(130, 202, 'SLOW', 's', 'end')
b += die(220, 470, 70) + tumbler(450, 540, 130, 150, STEEL) + ''.join(rect(405 + k * 16, 400 - (k % 2) * 10, 20, 20, '#fff', 2).replace('class="o"', 'class="o" style="stroke-width:2"') for k in range(6)) + T(450, 580, '12 chits', 's')
put(U, 'setup.e2.0', b)
b = notebook(100, 50, 600, 500)
b += T(400, 100, 'rounds', 't')
for i, r in enumerate(('6', '12', '24', '48')):
    y = 160 + i * 90
    b += T(180, y + 20, r, 't') + (T(330, y + 20, '1', 't') + T(500, y + 20, '0', 't') if i == 0 else '')
b += T(330, 140, 'Fast', 's') + T(500, 140, 'Slow', 's') + thin(250, 120, 250, 520, '#a8c4e8', 3) + thin(420, 120, 420, 520, '#a8c4e8', 3) + thin(130, 150, 680, 150, INK, 3)
b = b.replace(T(330, 160 + 20, '1', 't') + T(500, 180, '0', 't'), '')
put(U, 'setup.e2.3', b)

U = 'sci.evolution.inheritance.L5'
b = table(300) + rect(0, 0, 0, 0, '#fff', 0) + tumbler(300, 480, 140, 100, '#e8c98a') + tumbler(500, 480, 140, 100, '#e8c98a') if False else ''
b = rect(40, 440, 720, 26, WOOD, 4) + rect(60, 466, 20, 100, BROWN, 2) + rect(720, 466, 20, 100, BROWN, 2) + katori(300, 440, 150, '#e8c98a') + katori(500, 440, 150, '#7a5a3a') + T(300, 350, 'A', 't') + T(500, 350, 'B', 't')
b += rect(200, 120, 420, 150, '#c9a97a', 8) + rect(200, 120, 420, 26, '#b58e68', 4) + arrow(410, 285, 410, 330) + T(410, 100, 'box lowered over both bowls', 's') + T(400, 520, 'one bowl of A, one of B', 's')
put(U, 'setup.e2.2', b)

U = 'sci.evolution.story-of-life.L5'
def bottle(cx, by, h=210, water=.33, col='#cfeaf7', wcol='#6bb8e6'):
    return rect(cx - 36, by - h, 72, h, col, 14) + rect(cx - 16, by - h - 30, 32, 34, '#9bd0ec', 4) + rect(cx - 33, by - h * water, 66, h * water - 3, wcol, 10)
b = table(440) + bottle(130, 520) + bottle(340, 520, wcol='#5fa9c6') + bottle(550, 520, wcol='#7a9a9a') + T(130, 570, 'plain', 's') + T(340, 570, 'sea', 's') + T(550, 570, 'very salty', 's') + rect(660, 460, 60, 70, '#fff', 4) + T(690, 505, 'salt', 's') + tumbler(730, 530, 50, 60) 
b = b.replace(tumbler(730, 530, 50, 60), '')
put(U, 'setup.e1.0', b)
b = rect(0, 0, 800, 600, '#fff6e0', 0) + bottle(300, 520, 360, .55, '#cfeaf7', '#9bd0ec') + rect(330, 250, 60, 140, '#fff', 8) if False else ''
b = table(500) + rect(240, 120, 150, 380, '#cfeaf7', 14) + rect(254, 134, 122, 190, '#b6dff3', 8) + rect(254, 324, 122, 100, '#9bd0ec', 8) + rect(254, 135, 122, 140, '#fff', 40).replace('fill="#fff"', 'fill="#fff" opacity=".8"') + T(315, 220, 'foam', 't') 
b = table(500) + rect(200, 70, 120, 430, '#dff0f8', 14) + rect(206, 250, 108, 244, '#9bd0ec', 10) + rect(206, 150, 108, 100, '#fff', 20) + ruler(360, 150, 350, True, 25).replace('x="360"', 'x="360"') + thin(320, 250, 360, 250, RED, 3) + thin(320, 150, 360, 150, RED, 3) + arrow(345, 230, 345, 170) + T(580, 260, 'foam: water line', 's') + T(580, 285, 'to top of foam', 's')
put(U, 'setup.e1.3', b)
b = table(480) + rect(240, 90, 320, 390, '#dff0f8', 18) + rect(246, 150, 308, 324, '#bfe3f5', 12) + rect(246, 150, 308, 20, '#d9f0fa', 6) + T(400, 70, 'big jar of cold water', 's') + rect(30, 400, 60, 80, '#cfeaf7', 10).replace('x="30"', 'x="30"') + rect(110, 440, 40, 40, '#cfeaf7', 8) + rect(660, 380, 70, 100, '#e8593b', 8) + T(695, 520, 'food colour', 's') + path('M100,400 q40,-120 140,-100', 'none', 3, INK) + T(80, 520, 'bottles', 's') + thin(130, 395, 130, 330, INK, 3).replace('<line', '<line stroke-dasharray="4 5"')
b = b.replace(thin(130, 395, 130, 330, INK, 3).replace('<line', '<line stroke-dasharray="4 5"'), '')
put(U, 'setup.e2.0', b)
b = rect(220, 60, 360, 450, '#dff0f8', 20) + rect(226, 130, 348, 374, '#bfe3f5', 14) + rect(226, 130, 348, 18, '#d9f0fa', 6) + rect(360, 420, 80, 84, '#cfeaf7', 10) + rect(376, 395, 48, 30, '#cfeaf7', 4)
b += path('M400,395 C390,330 410,270 395,200', 'none', 6, '#e8593b')
b += el(430, 180, 40, 18, '#e8593b', 20).replace('class="o"', 'class="o" style="stroke-width:0;opacity:.35"') + el(480, 170, 55, 22, '#e8593b', 5).replace('class="o"', 'class="o" style="stroke-width:0;opacity:.25"') + T(400, 40, 'watch from the side', 's') + T(400, 560, 'where does the colour go?', 's')
put(U, 'setup.e2.2', b)

U = 'sci.food.is-my-food-pure.L5'
b = table(500) + rect(90, 50, 10, 0, '#fff', 0) + path('M150,430 L620,460 L620,520 L150,520 Z', '#c9a97a') if False else ''
b = table(480) + book(120, 400, 140, 80, '#4a7fc4') + book(120, 440, 140, 40, RED) + book(280, 440, 0, 0, RED) if False else ''
b = table(490) + book(60, 420, 120, 35, '#4a7fc4') + book(60, 455, 120, 35, RED) + book(60, 385, 120, 35, GREEN)
b += g(rect(0, 0, 440, 22, STEEL, 4) + ''.join(el(70 + k * 130, -2, 3, 3, '#fff') for k in range(0)), 170, 395, 1, 12) if False else ''
b += f'<g transform="rotate(14 100 380)">' + rect(80, 330, 440, 24, STEEL, 6) + thin(120, 326, 120, 354, RED, 4) + circ(130, 318, 12, '#f4efe0') + circ(130, 318, 0, '#fff') + '</g>'
b += T(400, 560, 'plate tilted on three books', 's')
b = b.replace(circ(130, 318, 12, '#f4efe0'), '')
for k, (x, y, ln) in enumerate(((150, 328, 30), (200, 333, 100), (250, 337, 210))): pass
b += ''.join(f'<g transform="rotate(14 100 380)">' + circ(130 + ln, 342, 12, '#f4efe0') + '</g>' for ln in (40, 120, 230)) + T(300, 260, 'three drops start on one line', 's')
put(U, 'setup.e1.3', b)
b = table(400) + rect(300, 80, 120, 440, '#fff', 4) + thin(300, 440, 420, 440, '#444', 4) + circ(330, 440, 9, '#e8593b') + circ(360, 440, 9, '#4a8fd6') + circ(390, 440, 9, '#f6c744') + T(360, 560, '2 cm from the bottom', 's') + thin(440, 440, 440, 520, INK, 3) + arrow(440, 480, 440, 520) + arrow(440, 480, 440, 440)
b = b.replace(thin(440, 440, 440, 520, INK, 3) + arrow(440, 480, 440, 520) + arrow(440, 480, 440, 440), thin(450, 440, 450, 520, INK, 3) + T(520, 485, '2 cm', 's'))
put(U, 'setup.e2.0', b, '#e9dcc3')
b = table(500) + rect(130, 150, 500, 16, '#f2c230', 8) + rect(250, 160, 120, 18, '#fff', 0) if False else ''
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + tumbler(400, 510, 180, 240, '#e8f4fb') + rect(300, 305, 200, 190, '#9bd0ec', 10) + rect(120, 80, 560, 16, '#f2c230', 8) + rect(370, 90, 60, 330, '#fff', 3) + rect(370, 380, 60, 120, '#e8f4fb', 3).replace('fill="#e8f4fb"', 'fill="#c6dff0"') + T(400, 560, 'bottom just in the water, dot above it', 's') + circ(400, 360, 8, '#e8593b')
b = b.replace(rect(120, 80, 560, 16, '#f2c230', 8), rect(250, 250, 300, 14, '#f2c230', 6) + rect(380, 255, 40, 120, '#fff', 3)).replace(rect(370, 90, 60, 330, '#fff', 3), '').replace(rect(370, 380, 60, 120, '#e8f4fb', 3).replace('fill="#e8f4fb"', 'fill="#c6dff0"'), '')
b = b.replace(circ(400, 360, 8, '#e8593b'), circ(400, 300, 8, '#e8593b')).replace(rect(380, 255, 40, 120, '#fff', 3), rect(380, 258, 40, 190, '#fff', 3))
put(U, 'setup.e2.1', b)
b = ''
for x, bands in ((130, ((190, '#4a8fd6'), (270, '#f6c744'))), (400, ((180, '#e8593b'), (230, '#4a8fd6'), (290, '#f6c744'), (340, '#2a2f45'))), (670, ((250, '#2a2f45'),))):
    b += rect(x - 50, 80, 100, 400, '#fff', 3) + thin(x - 50, 440, x + 50, 440, '#999', 3) + thin(x - 50, 150, x + 50, 150, RED, 4)
    for y, c in bands: b += rect(x - 36, y + 40, 72, 22, c, 8).replace('class="o"', 'class="o" style="stroke-width:2"')
b += T(400, 540, 'red line: where the water reached', 's') + T(130, 540, '', 's')
put(U, 'setup.e2.2', b, '#e9dcc3')

U = 'sci.food.junk-food.L5'
b = table(420) + katori(150, 500, 130, '#c9a06a') + katori(330, 500, 130, '#e8d9a8') + katori(510, 500, 130, '#f2b8c6') + tumbler(690, 500, 90, 130, '#cfeaf7') + T(690, 555, 'rinse water', 's') + g(path('M0,0 L90,-30', 'none', 10, STEEL) + el(102, -34, 26, 14, STEEL, -18) + el(102, -36, 18, 7, '#c9a06a', -18), 120, 360, 1) + T(330, 570, 'one spoon, one cup at a time', 's') + T(150, 360, '', 's')
put(U, 'setup.e2.1', b)

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')

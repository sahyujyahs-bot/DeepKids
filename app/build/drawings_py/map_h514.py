"""Code-drawn single objects, set-up cards and diagrams (batch h514) for Science units: flat shapes, made-up schematics, no people.
python3 app/build/drawings_py/map_h514.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from map_h480 import (poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, sun, stopwatch, notebook, pencil, table, finger,
                      CREAM, WATER, GREY, LGREY, PAPER, SKIN, TICK, CROSS, WARN)
from l45_h320 import INK, RED, ORG, YEL, BLUE, NIGHT, arrowl, pts
from map_h443 import W
from insects_l3 import wrap

out = {}
import re
def dedupe(svg):
    def fix(m):
        tag = m.group(0); ms = list(re.finditer(r' ([a-z-]+)="[^"]*"', tag)); last = {a.group(1): a.start() for a in ms}
        for a in reversed(ms):
            if last[a.group(1)] != a.start(): tag = tag[:a.start()] + tag[a.end():]
        return tag
    return re.sub(r'<(?:rect|circle|ellipse|polygon|path|line)\b[^>]*>', fix, svg)
def put(uid, key, body): out[f'{uid}__{key}'] = dedupe(wrap(body))
STEEL, STEEL2, WOOD, GRASS, DGREEN, BRICK = '#c9ced9', '#e4e8f0', '#c9a778', '#8fcf6a', '#4f9a4a', '#c0584a'

def squared(x, y, w, h, step=24):
    b = rect(x, y, w, h, PAPER, 4, 4)
    for i in range(1, int(w // step) + 1):
        if x + i * step < x + w - 2: b += ln(x + i * step, y + 3, x + i * step, y + h - 3, '#c9d8ee', 1.5)
    for j in range(1, int(h // step) + 1):
        if y + j * step < y + h - 2: b += ln(x + 3, y + j * step, x + w - 3, y + j * step, '#c9d8ee', 1.5)
    return b
def card(x, y, w, h, fill='#ffffff', rot=0, inner=''):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, fill, 3.5, 10) + inner + '</g>'
def lines_on(x, y, w, n, gap=16, col=GREY): return ''.join(ln(x, y + i * gap, x + w * (1 if i < n - 1 else .6), y + i * gap, col, 4) for i in range(n))
def coin(x, y, r=24, col='#e3dcc0'): return circ(x, y, r, col, 3.5) + circ(x, y, r * .68, 'none', 1.8)

# ---- fair tests: notice board
U = 'sci.how-we-know.fair-tests.L3'
b = rect(60, 80, 680, 480, WOOD, 6, 10) + rect(80, 100, 640, 440, '#d9b98a', 3)
b += rect(150, 130, 500, 380, PAPER, 4, 4) + circ(400, 140, 8, RED, 3)
tb, c = table(180, 170, [170, 75, 75, 75, 75], 56, 6, None)
b += tb
for i, h in enumerate(('Mon', 'Tue', 'Wed', 'Thu')): b += plain(*c(0, i + 1), h, 19).replace('<text', '<text dy="7"')
b += plain(*c(0, 0), 'Name', 19).replace('<text', '<text dy="7"')
for r in range(1, 6):
    x0, y0 = c(r, 0); b += ln(x0 - 55, y0, x0 + 55, y0, GREY, 7)
for r, cc in ((1, 1), (1, 2), (1, 4), (2, 1), (2, 3), (3, 1), (3, 2), (3, 3), (3, 4), (4, 2), (4, 4), (5, 1), (5, 3)): b += tick(*c(r, cc), .8)
put(U, 'spot.2', b + title('A notice board with a table of ticks'))

# ---- molecules of life: timeline 0 to 60 s
U = 'sci.life-chemistry.molecules-of-life.L5'
b = notebook(60, 110, 680, 330)
x0, x1, y = 120, 680, 300
b += ln(x0, y, x1, y, INK, 5)
for k in range(7):
    x = x0 + k * (x1 - x0) / 6; b += ln(x, y - 14, x, y + 14, INK, 4) + plain(x, y + 44, k * 10, 24)
b += plain(400, y + 84, 'seconds', 22, GREY)
xm = x0 + 3 * (x1 - x0) / 6
b += pth(f'M{xm},{y-12} L{xm-20},{y-62} L{xm+20},{y-62} Z', RED, 4) + plain(xm, y - 78, 'mark at 30 seconds', 24, RED)
put(U, 'setup.a2.2', b + title('A line from 0 to 60 seconds'))

# ---- eye chart
U = 'sci.light.how-we-see.L3'
b = rect(160, 80, 480, 470, '#ffffff', 5, 6) + rect(150, 70, 500, 490, 'none', 3, 8)
rows = [('E', 110), ('F   P', 78), ('T   O   Z', 54), ('L   P   E   D', 38), ('P   E   C   F   D', 28), ('E   D   F   C   Z   P', 20)]
y = 100
for s, sz in rows:
    y += sz * .95 + 18; b += plain(400, y, s, sz, INK, w=800)
    y += sz * .05
put(U, 'spot.6', b + title('A wall chart: the letters shrink row by row'))

# ---- router with fibre
U = 'sci.light.lasers.L5'
b = rect(30, 440, 740, 110, '#e8d9b8', 4, 6) + rect(480, 150, 240, 130, '#fffdf5', 4, 8) + rect(500, 170, 200, 90, '#dfe9f7', 3, 6)
# wall socket
b += rect(560, 195, 80, 40, '#ffffff', 3, 4) + circ(600, 215, 8, INK, 3)
# cable from socket to router, yellow
b += pth('M600,235 C600,320 560,350 420,380 C340,395 300,380 280,350', 'none', 12, f'style="stroke:{INK}"') + pth('M600,235 C600,320 560,350 420,380 C340,395 300,380 280,350', 'none', 7).replace(f'stroke="{INK}"', 'stroke="#f2c230"')
# router box
b += rect(120, 330, 300, 90, '#2b2f45', 4, 14) + rect(120, 420, 300, 12, '#1f2440', 4, 4)
for ax in (160, 380): b += rect(ax - 7, 190, 14, 144, '#2b2f45', 4, 5) + circ(ax, 186, 9, '#2b2f45', 3)
for i, col in enumerate(('#3ddc6a', '#6a6f8a', '#6a6f8a', '#6a6f8a')): b += circ(160 + i * 50, 375, 9, col, 3)
b += circ(160, 375, 20, '#3ddc6a', 0, 'fill-opacity=".28" stroke="none"')
b += ln(160, 345, 160, 335, '#3ddc6a', 0)
b += txt(160, 478, 'small green light', 21) + ln(160, 440, 160, 388, INK, 2.5) + txt(520, 340, 'fibre cable', 22, a='start') + txt(280, 316, 'router', 22)
put(U, 'spot.4', b + title('A router with a fibre cable'))

# ---- car with flashing roof lights
U = 'sci.light.light-carries-messages.L4'
b = f'<defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2f6a"/><stop offset="1" stop-color="#f09a5a"/></linearGradient></defs>' + rect(0, 0, 800, 430, 'url(#dk)', 0)
b += rect(0, 430, 800, 170, '#4a4e5e', 0) + ''.join(rect(40 + i * 160, 505, 90, 10, '#f3e9c8', 0, 3) for i in range(5))
b += circ(120, 110, 5, '#fff6e0', 0) + circ(300, 70, 4, '#fff6e0', 0) + circ(600, 90, 5, '#fff6e0', 0) + circ(700, 160, 3.5, '#fff6e0', 0)
cx = 400; cy = 470
b += pth(f'M{cx-190},{cy} L{cx-190},{cy-50} Q{cx-185},{cy-72} {cx-150},{cy-76} L{cx-90},{cy-82} Q{cx-70},{cy-140} {cx-20},{cy-142} L{cx+60},{cy-142} Q{cx+100},{cy-138} {cx+120},{cy-84} L{cx+170},{cy-76} Q{cx+195},{cy-70} {cx+195},{cy-40} L{cx+195},{cy} Z', '#e8e8f0', 4)
b += pth(f'M{cx-62},{cy-84} Q{cx-48},{cy-128} {cx-18},{cy-128} L{cx+55},{cy-128} Q{cx+82},{cy-124} {cx+98},{cy-84} Z', '#9fd3ef', 3.5) + ln(cx + 18, cy - 128, cx + 18, cy - 84, INK, 3)
for wx in (cx - 105, cx + 105): b += circ(wx, cy, 36, '#2b2f45', 4) + circ(wx, cy, 15, '#c9ced9', 3)
b += rect(cx - 36, cy - 164, 80, 22, '#2b2f45', 3.5, 6) + rect(cx - 30, cy - 160, 28, 14, '#f6c744', 2.5, 4) + rect(cx + 6, cy - 160, 32, 14, '#f6c744', 2.5, 4)
for sgn in (-1, 1):
    for k, dy in enumerate((-14, -30, -46)):
        x = cx + 4 + sgn * (50 + k * 4); b += ln(x, cy - 150 + dy * .1 + k * 10, x + sgn * 38, cy - 150 + (k - 1) * 22, '#f6c744', 5)
put(U, 'spot.3', b + plain(400, 46, 'A car with flashing roof lights', 28, '#fff6e0', w=800))

# ---- light fingerprints: page on wall
U = 'sci.light.light-fingerprints.L5'
b = rect(0, 0, 800, 600, '#f3e2c0', 0) + rect(0, 520, 800, 80, '#d7bf92', 0)
b += rect(110, 90, 580, 400, '#ffffff', 5, 6) + circ(400, 108, 7, RED, 3)
rb = ['#e8593b', '#f28c28', '#f6c744', '#6bbf59', '#4aa3df', '#4a4fb3', '#8a4fb3']
for i, lab in enumerate(('Light 1', 'Light 2', 'Light 3', 'Light 4')):
    yy = 140 + i * 82; b += txt(165, yy + 36, lab, 20, a='middle') + rect(250, yy, 400, 56, '#1f2440', 3, 3)
    if i == 0:
        for j, c in enumerate(rb): b += f'<rect x="{252 + j*396/7:.1f}" y="{yy+2}" width="{396/7+.5:.1f}" height="52" fill="{c}"/>'
    elif i == 1:
        for x, c in ((290, '#6bbf59'), (330, '#f6c744'), (352, '#f28c28'), (470, '#4aa3df'), (560, '#e8593b')): b += rect(x, yy + 2, 12, 52, c, 0)
    elif i == 2:
        for x, c in ((300, '#f6c744'), (301, '#f6c744')): b += rect(x, yy + 2, 40, 52, c, 0)
        b += rect(380, yy + 2, 90, 52, '#f28c28', 0) + rect(470, yy + 2, 130, 52, '#e8593b', 0)
    else:
        for j, c in enumerate(rb[:4]): b += f'<rect x="{252 + j*100:.1f}" y="{yy+2}" width="100" height="52" fill="{c}" opacity="{.9 - j*.15}"/>'
put(U, 'setup.p1.2', b + title('A gallery of bands of colour'))

# ---- binoculars 8 x 42
U = 'sci.light.refraction.L5'
def barrel(x):
    s = poly([(x - 56, 130), (x + 56, 130), (x + 64, 470), (x - 64, 470)], '#3b3f5a', 4, ) if False else ''
    s = rect(x - 62, 150, 124, 270, '#3b3f5a', 4, 22) + rect(x - 56, 110, 112, 60, '#2b2f45', 4, 14) + rect(x - 50, 80, 100, 36, '#1f2440', 4, 12)
    s += circ(x, 450, 74, '#2b2f45', 4) + circ(x, 450, 58, '#9fd3ef', 4) + circ(x - 18, 432, 14, '#ffffff', 0, 'fill-opacity=".6" stroke="none"')
    s += circ(x, 66, 38, '#1f2440', 4) + circ(x, 66, 26, '#5b86b8', 3)
    return s
b = barrel(230) + barrel(570) + rect(310, 270, 180, 40, '#2b2f45', 4, 14) + circ(400, 290, 20, '#6a6f8a', 3.5)
b += plain(230, 320, '8 x 42', 36, '#fff6e0', w=800)
b = f'<g transform="translate(40 50) scale(.9)">{b}</g>'
b += rect(280, 395, 240, 70, '#2b2f45', 0, 0) if False else ''
b += txt(400, 560, 'front lenses 42 mm wide, 8 times bigger', 22) if False else txt(400, 570, 'the numbers are printed on the body', 22)
put(U, 'spot.3', b + title('Binoculars marked 8 x 42'))

# ---- beach with dark streaks
U = 'sci.magnets.magnets-and-materials.L3'
b = rect(0, 0, 800, 170, '#7fb7e6', 0) + ''.join(pth(f'M{-20+i*130},{60+(i%2)*40} q30,-18 60,0 t60,0', 'none', 4).replace(f'stroke="{INK}"', 'stroke="#fff6e0"') for i in range(7))
b += pth('M0,170 C150,200 250,150 400,185 C550,215 650,160 800,185 L800,600 L0,600 Z', '#f0e0b4', 4)
import random; rnd = random.Random(5)
for k in range(14):
    x0 = rnd.randint(40, 600); y0 = rnd.randint(250, 540); w_ = rnd.randint(110, 240)
    for t in range(int(w_ / 3)):
        xx = x0 + t * 3 + rnd.randint(-2, 2); yy = y0 + math.sin(t / 9) * 6 + rnd.randint(-5, 5); b += circ(xx, yy, rnd.choice((1.6, 2.2, 2.8)), '#3a3440', 0)
for k in range(120):
    x = rnd.randint(10, 790); y = rnd.randint(215, 590); b += circ(x, y, 2, '#d8c690', 0)
b += txt(580, 270, 'dark streaks in the pale sand', 22) + ln(540, 280, 450, 345, INK, 2.5)
put(U, 'spot.3', b + title('A beach with dark streaks in the sand'))

# ---- induction stove
U = 'sci.materials.magnetic-materials.L4'
b = rect(40, 500, 720, 50, '#c9a778', 4, 6) + rect(110, 430, 580, 75, '#1f2440', 4, 14) + rect(120, 438, 560, 14, '#3a3f5c', 0, 7)
b += ''.join(circ(190 + i * 70, 478, 10, '#6a6f8a', 3) for i in range(3)) + rect(520, 465, 130, 26, '#3a3f5c', 2.5, 5) + plain(585, 484, '00:00', 18, '#f6c744')
b += elp(400, 432, 190, 18, '#2b2f45', 3) + elp(400, 432, 150, 12, 'none', 2.5)
b += rect(290, 280, 220, 150, STEEL, 4, 6) + elp(400, 280, 110, 14, STEEL2, 4) + rect(510, 300, 120, 22, STEEL, 4, 8) + ln(300, 300, 300, 410, '#fff', 6)
b += txt(400, 580, 'flat black top, steel pan', 22) if False else txt(400, 590, 'a flat black top with a steel pan', 22)
put(U, 'spot.0', b + title('An induction stove with a steel pan'))

# ---- pond with green film
U = 'sci.microorganisms.microbes-everywhere.L4'
b = rect(0, 0, 800, 600, '#c8a777', 0)
b += pth('M110,300 C100,160 280,110 420,130 C600,110 720,200 700,330 C690,460 540,520 400,500 C230,520 120,440 110,300 Z', '#6fb0d8', 5)
g = pth('M110,300 C100,160 280,110 420,130 C500,120 560,130 610,160 C500,200 420,180 330,210 C220,230 170,290 190,360 C150,420 120,380 110,300 Z', '#7fcf55', 0, 'stroke="none" fill-opacity=".85"')
b += g
b += txt(250, 100, 'green film near the edge', 22) + ln(250, 112, 210, 175, INK, 2.5) + txt(520, 330, 'clear water', 22)
put(U, 'spot.4', b + title('A still pond seen from above'))

# ---- microbes table
U = 'sci.microorganisms.microbes-everywhere.L4'
b = notebook(70, 90, 660, 440)
tb, c = table(110, 130, [190, 190, 190], 66, 6, None)
b += tb
for i, h in enumerate(('Food', 'Microbe', 'Group')): b += plain(*c(0, i), h, 26, w=800).replace('<text', '<text dy="9"')
b += pencil(660, 500, -40, 90)
put(U, 'setup.a3.1', b + title('Food, microbe and group'))

# ---- card pile and mat
def pile(x, y, n=7, face=True, w=150, h=210, label=None):
    s = ''
    rnd = random.Random(n)
    for k in range(n):
        s += card(x + rnd.randint(-8, 8), y - k * 5, w, h, '#ffffff' if k < n - 1 else '#fffdf5', rnd.randint(-5, 5))
    top = f'<g transform="translate({x} {y-(n-1)*5})">' + lines_on(-50, -50, 100, 4, 22) + circ(0, 70, 0, 'none') + '</g>'
    return s + top
U = 'sci.microorganisms.microbes-everywhere.L5'
b = rect(60, 120, 400, 380, '#6bbf8a', 5, 16) + rect(80, 140, 360, 340, 'none', 3, 10).replace(f'stroke="{INK}"', 'stroke="#fff6e0"') + plain(260, 320, 'mat', 34, '#fff6e0', w=800)
b += pile(620, 340, 8)
put(U, 'setup.g1.1', b + title('Shuffle and pile the cards, clue side up'))

U = 'sci.plants.inside-plants.L5'
b = rect(30, 440, 740, 110, WOOD, 4, 6) + pile(400, 420, 9, w=170, h=240)
b += txt(400, 530, 'clue side up', 22) if False else ''
b = rect(30, 400, 740, 150, '#e8d9b8', 4, 6) + pile(400, 330, 9, w=170, h=240) + txt(400, 530, 'cards in a pile, clue side up', 22)
put(U, 'setup.g2.0', b + title('Put the cards in a pile'))
b = rect(30, 420, 740, 130, '#e8d9b8', 4, 6)
b += card(250, 290, 220, 300, '#ffffff', -4, lines_on(-70, -70, 140, 5, 30)) + txt(250, 470, 'clue side', 22)
b += card(550, 290, 220, 300, '#fff1c2', 4, plain(0, -90, 'ANSWER', 30, w=800) + ln(-70, -30, 70, -30, INK, 3) + ln(-70, 20, 70, 20, GREY, 4) + ln(-70, 50, 30, 50, GREY, 4)) + txt(550, 470, 'answer side', 22)
b += arrowl([(370, 290), (430, 290)], INK, 5)
put(U, 'setup.g2.2', b + title('Turn the card over to check'))

# ---- newton: tray stops, marble rolls on
U = 'sci.motion.newtons-laws.L5'
b = rect(30, 400, 740, 30, WOOD, 4, 6) + rect(110, 395, 300, 10, '#c9ced9', 4, 2)
b += poly([(110, 395), (110, 362), (122, 362), (122, 395)], STEEL, 4) + poly([(398, 395), (398, 362), (410, 362), (410, 395)], STEEL, 4)
b += rect(425, 355, 14, 76, RED, 4, 3) + txt(432, 345, 'stop', 22, RED)
b += circ(560, 370, 26, '#4aa3df', 4) + circ(552, 362, 7, '#fff', 0, 'fill-opacity=".7" stroke="none"')
for x in (500, 440): b += circ(x, 374, 22, '#4aa3df', 2, 'fill-opacity=".15" stroke-dasharray="5 5"')
b += arrowl([(600, 300), (720, 300)], INK, 6) + txt(670, 270, 'marble rolls on', 22)
b += arrowl([(130, 300), (350, 300)], '#9aa0b4', 6) + txt(240, 270, 'tray was moving', 22) + txt(260, 470, 'tray', 24)
put(U, 'setup.a4.2', b + title('The tray stops; the marble rolls on'))

# ---- spinning: ruler with coins at ends
U = 'sci.motion.spinning.L5'
b = rect(80, 270, 640, 62, '#f6c744', 4, 6)
for i in range(1, 30): b += ln(80 + i * 640 / 30, 270, 80 + i * 640 / 30, 270 + (22 if i % 5 == 0 else 12), INK, 2)
for xx in (110, 690):
    b += rect(xx - 38, 285, 76, 32, '#9fd3ef', 2.5, 3).replace('fill="#9fd3ef"', 'fill="#9fd3ef" fill-opacity=".5"') + coin(xx, 301, 28) + coin(xx, 301, 28).replace('r="28"', 'r="28"') if False else coin(xx, 301, 28) + rect(xx - 36, 291, 72, 20, '#f3f0e0', 0).replace('fill="#f3f0e0"', 'fill="#ffffff" fill-opacity=".45"') + ln(xx - 38, 301, xx + 38, 301, '#ffffff', 0)
b += rect(375, 220, 50, 150, SKIN, 0, 0).replace('stroke-width="0"', 'stroke="none"') if False else ''
b += rect(378, 232, 44, 40, SKIN, 3.5, 18) + rect(378, 330, 44, 40, SKIN, 3.5, 18)
b += pth('M310,200 q-40,50 0,100', 'none', 5) if False else ''
b += pth('M250,215 Q210,280 250,345', 'none', 5) + pth('M550,215 Q590,280 550,345', 'none', 5)
b += f'<polygon points="236,208 262,220 244,232" fill="{INK}"/><polygon points="564,352 538,340 556,328" fill="{INK}"/>'
b += txt(110, 380, 'coin', 22) + txt(690, 380, 'coin', 22) + txt(400, 430, 'held in the middle, then twisted', 22) + txt(400, 480, 'coins taped at the two ends', 24, w=800)
put(U, 'setup.a1.1', b + title('Move the coins to the two ends'))

# ---- tea with milk swirl
U = 'sci.order-chaos.order-and-chaos.L4'
b = circ(400, 310, 215, '#fffdf5', 5) + circ(400, 310, 180, '#c9783a', 4) + circ(400, 310, 160, '#d79a5a', 0, 'stroke="none"')
sp = ''
for k in range(0, 560, 6):
    a = k * math.pi / 180 * 1.6; r = 18 + k * .26
    sp += f'{"M" if k == 0 else "L"}{400 + math.cos(a) * r:.1f},{310 + math.sin(a) * r * .95:.1f} '
b += pth(sp, 'none', 16).replace(f'stroke="{INK}"', 'stroke="#fff6e8"') + pth('M150,230 q-10,-28 22,-34', 'none', 0)
b += pth('M588,300 q50,-6 50,34 q0,40 -50,34', 'none', 14).replace(f'stroke="{INK}"', f'stroke="{INK}"') if False else rect(594, 270, 74, 80, 'none', 8, 38)
b += txt(400, 580, 'a thread of milk swirling into the tea', 22)
put(U, 'spot.1', b + title('A cup of tea from above'))

# ---- drumstick with string
U = 'sci.plants.inside-plants.L4'
b = pth('M70,430 C250,380 450,330 700,170', 'none', 56, 'style="stroke:#3d6b3a"').replace(f'stroke="{INK}"', f'stroke="{INK}"')
b = pth('M70,430 C250,380 450,330 700,170', 'none', 62).replace(f'stroke="{INK}"', f'stroke="{INK}"') + pth('M70,430 C250,380 450,330 700,170', 'none', 54).replace(f'stroke="{INK}"', 'stroke="#8cc255"')
for off in (-14, 0, 14): b += pth(f'M80,{430+off} C250,{380+off} 450,{330+off} 690,{172+off}', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#5f9a3a"')
b += pth('M700,170 C730,150 745,135 760,120', 'none', 24) + pth('M700,170 C730,150 745,135 760,120', 'none', 16).replace(f'stroke="{INK}"', 'stroke="#8cc255"')
# string peeled from the edge
SP = 'M420,366 C440,440 330,470 380,520 C420,560 520,520 560,570'
b += pth(SP, 'none', 9) + pth(SP, 'none', 5).replace(f'stroke="{INK}"', 'stroke="#f4f2c0"')
b += txt(560, 500, 'a long string pulled from the edge', 22, a='start') if False else txt(570, 505, 'long string', 22, a='start') + ln(560, 520, 560, 540, INK, 0)
b += txt(210, 300, 'drumstick pod', 22)
put(U, 'spot.5', b + title('A drumstick with a string'))

# ---- lotus leaf with beads
U = 'sci.plants.plant-parts.L3'
b = circ(400, 320, 250, '#5a9f55', 5) + circ(400, 320, 210, 'none', 0)
for k in range(16):
    a = k * math.pi / 8; b += ln(400, 320, 400 + math.cos(a) * 245, 320 + math.sin(a) * 245, '#3d7a3d', 4)
b += circ(400, 320, 14, '#3d7a3d', 3)
for x, y, r in ((280, 230, 20), (470, 200, 26), (560, 340, 18), (330, 420, 28), (440, 360, 14), (230, 340, 15), (500, 450, 17), (390, 160, 14)):
    b += circ(x, y, r, '#e8f4ff', 3.5, 'fill-opacity=".9"') + circ(x - r * .3, y - r * .3, r * .28, '#ffffff', 0, 'stroke="none"')
b += arrowl([(560, 340), (610, 380)], INK, 4) if False else ''
b += txt(400, 80, 'water beads roll on the leaf', 22) if False else txt(400, 590, 'silvery beads of water roll over the leaf', 22)
put(U, 'spot.5', b + title('A lotus leaf with water beads'))

# ---- bamboo scaffolding
U = 'sci.plants.plant-variety.L3'
b = rect(0, 500, 800, 100, '#c8b68a', 0)
b += rect(60, 110, 310, 392, '#b9bfce', 5) + ''.join(rect(90 + i * 90, 150 + j * 100, 50, 64, '#dfe9f7', 3.5) for i in range(3) for j in range(3))
b += rect(60, 90, 310, 24, '#9aa0b4', 4)
poles = ''
for x in (400, 520, 640, 750): poles += rect(x - 8, 100, 16, 400, '#d9c16a', 3.5, 4)
for y in (180, 290, 400): poles += rect(395, y - 7, 360, 14, '#d9c16a', 3.5, 4)
for x in (400, 520, 640, 750):
    for y in (180, 290, 400): poles += rect(x - 10, y - 10, 20, 20, '#8a6a3a', 2.5, 4)
poles += ln(400, 400, 520, 290, '#b8a24a', 9) + ln(520, 290, 640, 180, '#b8a24a', 9)
b += poles + txt(580, 560, 'bamboo poles tied with rope', 22) + txt(215, 560, 'new building', 22)
put(U, 'spot.5', b + title('Bamboo scaffolding beside a new building'))

# ---- grass with pale rectangle
U = 'sci.plants.what-plants-need.L3'
b = rect(0, 0, 800, 600, GRASS, 0)
rnd = random.Random(9)
for k in range(110):
    x = rnd.randint(10, 790); y = rnd.randint(10, 590); b += pth(f'M{x},{y} l-3,-14 M{x},{y} l4,-16 M{x},{y} l9,-11', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#3d7a3d"')
b += rect(180, 190, 300, 210, '#e3e69a', 4, 6) + rect(190, 200, 280, 190, 'none', 0, 4)
b += poly([(520, 440), (710, 410), (730, 500), (540, 530)], '#a8743a', 4) + ''.join(ln(540 + i * 22, 524 - i * 6, 520 + i * 22, 438 - i * 6, '#7c5226', 3) for i in range(8))
b += arrowl([(520, 470), (440, 400)], INK, 4, '8 6') if False else ''
b += txt(330, 150, 'pale patch of grass', 22) + ln(330, 160, 330, 195, INK, 2.5) + txt(620, 570, 'the doormat lay here', 22) if False else txt(330, 150, 'pale patch of grass', 22) + ln(330, 160, 330, 195, INK, 2.5) + txt(630, 570, 'doormat, moved aside', 22)
put(U, 'spot.0', b + title('Grass where a doormat was lying'))

# ---- balance with ruler on pencil
U = 'sci.senses.perception.L5'
b = rect(30, 500, 740, 50, '#e8d9b8', 4, 6)
b += poly([(360, 500), (440, 500), (400, 420)], '#f6c744', 4) if False else ''
b += circ(400, 478, 24, '#f6c744', 4) + circ(400, 478, 8, '#f3d9b0', 3)
b += rect(90, 436, 620, 24, '#9fd3ef', 4, 3) + ''.join(ln(90 + i * 31, 436, 90 + i * 31, 450 if i % 2 else 456, INK, 2) for i in range(1, 20))
for x in (150, 650):
    b += ln(x - 22, 440, x, 330, INK, 3) + ln(x + 22, 440, x, 330, INK, 3) + pth(f'M{x-72},{330} q8,-6 16,0 l-10,110 h72 l-10,-110 q8,-6 16,0 Z', 'none', 0) if False else ln(x - 25, 438, x, 340, INK, 3) + ln(x + 25, 438, x, 340, INK, 3)
b += pth('M105,340 L195,340 Q205,340 203,352 L192,420 Q190,430 180,430 L120,430 Q110,430 108,420 L97,352 Q95,340 105,340 Z', '#e8793b', 4) + pth('M605,340 L695,340 Q705,340 703,352 L692,420 Q690,430 680,430 L620,430 Q610,430 608,420 L597,352 Q595,340 605,340 Z', '#4aa3df', 4)
b += txt(150, 300, 'bag', 22) + txt(650, 300, 'bag', 22) + txt(400, 410, 'ruler', 22) + txt(400, 540, 'pencil', 22, w=700) if False else txt(150, 300, 'bag', 22) + txt(650, 300, 'bag', 22) + txt(400, 410, 'ruler', 22) + txt(400, 585, 'pencil under the middle', 22)
put(U, 'setup.ch1.1', b + title('A balance from a ruler and a pencil'))

# ---- dappled sunlight
U = 'sci.sky.sun-moon-stars.L3'
b = rect(0, 0, 800, 600, '#7a6b52', 0) + rect(0, 0, 800, 600, '#8f7d5e', 0, 0, 'opacity=".5"')
rnd = random.Random(4)
for k in range(46):
    x = rnd.randint(30, 770); y = rnd.randint(190, 570); r = rnd.randint(12, 34); b += elp(x, y, r, r * .95, '#ffe58a', 0, 0).replace('stroke-width="0"', 'stroke="none"') if False else f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe58a" fill-opacity=".92"/>'
b += pth('M0,0 L800,0 L800,120 C740,170 700,110 640,150 C560,200 520,120 440,160 C360,210 320,120 240,170 C160,200 100,130 0,160 Z', '#3d7a3d', 4)
for x, y in ((90, 80), (260, 100), (430, 70), (600, 90), (720, 60)): b += pth(f'M{x},{y} q30,-30 60,0 q-30,24 -60,0', '#5a9f55', 3)
for x in (150, 350, 560): b += ln(x, 160, x + 20, 200, '#ffe58a', 5)
b += txt(400, 585, 'round patches of sunlight under the tree', 22)
put(U, 'spot.3', b + title('Sunlight dappled under a neem tree'))

# ---- cross to cube
U = 'sci.space-time.dimensions.L4'
s = 54; ox, oy = 90, 200
cells = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
b = squared(50, 130, 330, 330, 30) + ''.join(rect(ox + 20 + cx * s, oy - 0 + cy * s, s, s, '#9fd3ef', 3.5) for cx, cy in cells)
b += arrowl([(400, 300), (470, 300)], INK, 6)
cx0, cy0, a = 560, 330, 80
top = [(cx0, cy0 - a * 1.1), (cx0 + a, cy0 - a * .6), (cx0, cy0 - a * .1), (cx0 - a, cy0 - a * .6)]
left = [(cx0 - a, cy0 - a * .6), (cx0, cy0 - a * .1), (cx0, cy0 + a * 1.0), (cx0 - a, cy0 + a * .5)]
right = [(cx0, cy0 - a * .1), (cx0 + a, cy0 - a * .6), (cx0 + a, cy0 + a * .5), (cx0, cy0 + a * 1.0)]
b += poly(left, '#7fb7e6', 4) + poly(right, '#a8d4f0', 4) + poly(top, '#d5eefb', 4)
b += txt(210, 500, 'flat cross of 6 squares', 22) + txt(560, 500, 'fold it into a cube?', 22)
put(U, 'setup.p1.1', b + title('A paper cross folding into a cube'))

# ---- tea with wisp of steam and a clock
U = 'sci.story-of-universe.big-bang.L4'
b = rect(30, 500, 740, 50, WOOD, 4, 6)
b += pth('M170,380 L170,420 Q180,490 260,490 L330,490 Q410,490 420,420 L420,380 Z', '#ffffff', 4) + elp(295, 380, 125, 22, '#c9783a', 4) + pth('M420,395 q60,0 55,40 q-5,36 -70,22', 'none', 12)
for dx in (-30, 10, 50): b += pth(f'M{295+dx},330 q-26,-34 0,-68 q26,-34 0,-68', 'none', 5).replace(f'stroke="{INK}"', 'stroke="#c9ced9"')
b += circ(600, 340, 100, '#ffffff', 5) + ''.join(ln(600 + math.sin(k * math.pi / 6) * 80, 340 - math.cos(k * math.pi / 6) * 80, 600 + math.sin(k * math.pi / 6) * 92, 340 - math.cos(k * math.pi / 6) * 92, INK, 4) for k in range(12))
b += ln(600, 340, 600, 280, INK, 6) + ln(600, 340, 640, 360, RED, 4) + circ(600, 340, 7, INK, 2)
b += txt(295, 585, 'tea with a faint wisp of steam', 20) + txt(600, 470, 'clock', 22)
put(U, 'spot.5', b + title('A cup of tea and a clock'))

# ---- solar streetlight
U = 'sci.the-very-small.light-as-particles.L5'
b = f'<defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2f6a"/><stop offset="1" stop-color="#e88a5a"/></linearGradient></defs>' + rect(0, 0, 800, 430, 'url(#dk)', 0)
b += poly([(0, 430), (800, 430), (800, 600), (0, 600)], '#5b5f6e', 0) + poly([(250, 430), (390, 430), (330, 600), (100, 600)], '#494d5c', 0) + ''.join(ln(250 - i * 6, 440 + i * 24, 200 - i * 12, 470 + i * 24, '#f3e9c8', 4) for i in range(0)) 
b += rect(0, 420, 800, 16, '#8a8a7a', 0)
b += rect(560, 130, 16, 300, '#4a4e5e', 4, 3) + rect(550, 420, 36, 18, '#4a4e5e', 4, 3)
b += poly([(500, 100), (640, 80), (660, 130), (520, 150)], '#2f4a8a', 4) + ''.join(ln(500 + i * 40 + 6, 100 - i * 6 + 14, 520 + i * 40 + 6, 148 - i * 6, '#7fa7e6', 2) for i in range(4))
b += pth('M568,200 Q568,170 520,170 L440,170', 'none', 9) + rect(400, 168, 60, 22, '#4a4e5e', 4, 8) + circ(430, 200, 40, '#ffe58a', 0, 'fill-opacity=".35" stroke="none"') + circ(430, 192, 14, '#fff6c0', 3)
b += poly([(410, 202), (450, 202), (500, 430), (360, 430)], '#ffe58a', 0, 'fill-opacity=".2" stroke="none"')
b += circ(120, 90, 4, '#fff6e0', 0) + circ(260, 50, 3.5, '#fff6e0', 0) + circ(700, 40, 4, '#fff6e0', 0)
b += txt(580, 74, 'solar panel', 20, '#fff6e0') if False else ''
b += txt(430, 560, 'lamp', 22) if False else ''
put(U, 'spot.1', b + plain(400, 46, 'A solar streetlight beside a lane', 28, '#fff6e0', w=800) + plain(710, 112, 'panel', 22, '#fff6e0') + plain(430, 150, 'lamp', 22, '#fff6e0'))

# ---- raw egg and boiled egg
U = 'sci.the-very-small.molecules.L5'
b = rect(30, 520, 740, 40, '#e8d9b8', 4, 6)
b += pth('M60,380 Q60,500 190,500 Q320,500 320,380 Z', '#ffffff', 5) + elp(190, 380, 130, 28, '#e8f0f5', 4) + elp(190, 378, 80, 17, '#f6c744', 3.5) + circ(170, 372, 6, '#fff', 0, 'fill-opacity=".7" stroke="none"')
b += txt(190, 585, 'raw egg in a bowl', 22)
b += elp(560, 385, 100, 130, '#ffffff', 5) + elp(560, 400, 56, 70, '#f6c744', 3.5) + circ(545, 375, 8, '#fff', 0, 'fill-opacity=".5" stroke="none"')
b += txt(560, 585, 'boiled egg, cut in half', 22)
put(U, 'spot.1', b + title('A raw egg and a boiled egg'))

# ---- smoke alarm
U = 'sci.the-very-small.nucleus.L4'
b = rect(0, 0, 800, 600, '#f0e6cf', 0)
b += circ(400, 290, 205, '#ffffff', 5) + circ(400, 290, 160, '#f2f2f2', 3.5)
for r_ in (60, 90, 120, 148): b += circ(400, 290, r_, 'none', 5, 'stroke-dasharray="14 12"').replace(f'stroke="{INK}"', 'stroke="#c9ced9"')
b += circ(400, 290, 42, '#ffffff', 4) + circ(540, 150, 9, '#3ddc6a', 3) if False else circ(400, 290, 42, '#ffffff', 4) + circ(530, 160, 9, '#3ddc6a', 3)
b += rect(345, 350, 110, 56, '#fffdf5', 3, 3) + lines_on(358, 366, 84, 3, 13)
b += txt(400, 560, 'a small label on the alarm', 22) + ln(400, 540, 400, 412, INK, 2.5) if False else txt(400, 572, 'a small label on the alarm', 22) + ln(400, 548, 400, 412, INK, 2.5)
put(U, 'spot.0', b + title('A round smoke alarm on the ceiling'))

# ---- bucket under tap with timer
U = 'sci.water.saving-water.L5'
b = rect(0, 520, 800, 80, '#e8d9b8', 0) + rect(60, 60, 200, 330, '#d7e6f2', 4, 4) if False else rect(0, 520, 800, 80, '#e8d9b8', 0)
b += rect(40, 90, 320, 80, '#dfe9f7', 0, 0) if False else ''
b += rect(100, 120, 40, 120, STEEL, 4, 6) if False else ''
b += rect(60, 120, 120, 50, STEEL, 4, 8) + rect(90, 165, 50, 70, STEEL, 4, 6) + rect(70, 85, 20, 40, '#4aa3df', 4, 6) + rect(150, 125, 14, 40, STEEL, 3, 3)
b += rect(104, 235, 22, 30, '#4aa3df', 3, 4)
b += ''.join(circ(115, 285 + i * 36, 6, '#4aa3df', 2.5) for i in range(2))
b += poly([(40, 330), (230, 330), (210, 520), (60, 520)], '#e8793b', 5) + elp(135, 330, 95, 14, '#c9602a', 4) + rect(40, 400, 190, 8, '#c9602a', 0)
b += pth('M42,332 Q135,250 228,332', 'none', 5)
b += stopwatch(560, 380, 90, sweep=120) + txt(560, 520, 'timer', 22) + txt(130, 560, 'bucket', 22) + txt(160, 70, 'tap', 22)
put(U, 'setup.a1.0', b + title('Bucket under the tap, timer ready'))

# ---- payasam bowl
U = 'sci.what-is-life.cells.L4'
b = rect(30, 500, 740, 50, WOOD, 4, 6)
b += pth('M110,300 Q110,480 400,480 Q690,480 690,300 Z', '#fffdf5', 5) + elp(400, 300, 290, 62, '#f3e3b0', 5) + elp(400, 300, 262, 46, '#f8ecc8', 0).replace('stroke-width="0"', 'stroke="none"')
rnd = random.Random(11)
for x, y in ((250, 300), (330, 285), (430, 310), (500, 290), (560, 306), (380, 320), (300, 322), (470, 276), (210, 292)):
    b += elp(x, y, 22, 12, '#7a4a2a', 3.5, rnd.randint(-25, 25)) + ln(x - 10, y, x + 10, y - 2, '#4a2a14', 1.5)
b += txt(400, 580, 'plump raisins floating in the payasam', 22)
put(U, 'spot.3', b + title('A bowl of payasam with raisins'))

# ---- foraging table
U = 'sci.animal-behaviour.foraging-and-survival.L5'
b = notebook(100, 90, 600, 440)
tb, c = table(140, 130, [260, 200], 62, 6, None)
b += tb + plain(*c(0, 0), 'Kind of visitor', 24, w=800).replace('<text', '<text dy="8"') + plain(*c(0, 1), 'Seconds', 24, w=800).replace('<text', '<text dy="8"')
put(U, 'setup.p1.1', b + pencil(650, 500, -40, 80) + title('Each visit and how long it lasted'))

# ---- dabba in plate of water
U = 'sci.basic-needs.basic-needs.L3'
b = rect(30, 480, 740, 30, WOOD, 4, 6) + rect(30, 510, 740, 70, '#a8863e', 4, 4)
b += poly([(100, 440), (700, 440), (650, 480), (150, 480)], '#e8e8f0', 5) + poly([(130, 442), (670, 442), (640, 462), (160, 462)], '#9fd3ef', 0, 'stroke="none" fill-opacity=".9"')
b += rect(250, 250, 300, 190, STEEL, 5, 10) + rect(240, 220, 320, 40, STEEL2, 5, 12) + circ(400, 205, 14, STEEL, 4)
b += ln(262, 270, 262, 428, '#ffffff', 8) + ln(250, 330, 550, 330, '#9aa0b4', 3) + ln(250, 380, 550, 380, '#9aa0b4', 3) if False else ln(262, 270, 262, 428, '#ffffff', 8)
b += txt(400, 575, 'steel dabba standing in a shallow plate of water', 22, '#fff6e0') if False else txt(660, 410, 'water', 22) + ln(640, 418, 590, 452, INK, 2.5) + txt(400, 160, 'steel dabba', 22) + plain(120, 548, 'shelf', 22, '#fff6e0')
put(U, 'spot.1', b + title('A dabba in a plate of water'))

# ---- batter vessel
U = 'sci.changes.chemical-reactions.L5'
b = rect(30, 520, 740, 40, WOOD, 4, 6)
b += pth('M130,230 L150,470 Q155,520 210,520 L590,520 Q645,520 650,470 L670,230 Z', STEEL, 5) + elp(400, 230, 270, 70, STEEL2, 5) + elp(400, 236, 245, 56, '#f2e6c8', 4)
rnd = random.Random(21)
for k in range(46):
    x = 400 + rnd.randint(-215, 215); y = 236 + rnd.randint(-40, 40)
    if ((x - 400) / 225) ** 2 + ((y - 236) / 48) ** 2 < 1: r = rnd.randint(4, 12); b += circ(x, y, r, '#fffdf5', 2.5) + circ(x - r * .3, y - r * .3, r * .25, '#ffffff', 0)
b +=  txt(400, 590, 'bubbles on the batter', 22) + txt(400, 140, 'steel vessel', 22)
put(U, 'spot.3', b + title('Batter with bubbles on its surface'))

# ---- lime-washed wall with old plaster patch
U = 'sci.changes.reversible-and-irreversible.L5'
b = rect(0, 0, 800, 600, '#fbf8f0', 0)
rnd = random.Random(8)
for k in range(60):
    x = rnd.randint(10, 790); y = rnd.randint(10, 590); b += ln(x, y, x + rnd.randint(6, 18), y + rnd.randint(-3, 3), '#ece4d2', 3)
b += pth('M240,200 L400,170 L560,210 L590,330 L520,430 L360,450 L260,390 L220,290 Z', '#c9c4b8', 4)
rnd = random.Random(3)
for k in range(80):
    x = rnd.randint(250, 560); y = rnd.randint(200, 430)
    if 240 < x < 570: b += circ(x, y, 2.5, '#a8a396', 0)
b += pth('M300,260 L340,250 L380,290 L350,320', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#8a8578"')
b += txt(400, 120, 'white lime-washed wall', 22) + txt(400, 520, 'old plaster showing', 22) + ln(400, 460, 400, 495, INK, 2.5) if False else txt(400, 120, 'white lime-washed wall', 22) + txt(400, 520, 'patch of old plaster', 22) + ln(400, 452, 400, 495, INK, 2.5)
put(U, 'spot.4', b + title('A lime-washed wall with an old patch'))

# ---- clay lump drying
U = 'sci.changes.reversible-and-irreversible.L5'
b = rect(0, 400, 800, 200, '#d9c9a0', 0) + sun(110, 110, 50)
b += poly([(100, 450), (700, 450), (650, 500), (150, 500)], '#fffdf5', 5) + elp(400, 450, 300, 24, '#f2efe0', 4) if False else elp(400, 470, 290, 56, '#fffdf5', 5) + elp(400, 466, 240, 40, '#f2efe0', 3)
b += pth('M320,450 Q300,390 350,370 Q400,330 460,370 Q510,395 485,450 Q440,478 380,474 Q340,470 320,450 Z', '#9a6a3a', 5) + pth('M360,400 q30,-18 60,-4', 'none', 4).replace(f'stroke="{INK}"', 'stroke="#c9976a"')
b += ''.join(ln(110 + math.cos(k * math.pi / 4) * 62, 110 + math.sin(k * math.pi / 4) * 62, 230 + math.cos(k * math.pi / 4) * 20, 110 + math.sin(k * math.pi / 4) * 20, '#f6c744', 0) for k in range(0))
b += txt(400, 560, 'a small lump of clay drying in the Sun', 22) + txt(400, 340, 'clay lump', 22) + txt(640, 400, 'plate', 22) if False else txt(400, 570, 'a small lump of clay drying in the Sun', 22) + txt(400, 340, 'clay lump', 22)
put(U, 'setup.p1.0', b + title('Dry the clay lump in the Sun'))

# ---- mobile phone tower on rooftop
U = 'sci.community.transport-and-communication.L4'
b = f'<rect width="800" height="600" fill="#cfe8f8"/>' + rect(60, 430, 680, 170, '#b9bfce', 5, 4) + rect(40, 410, 720, 30, '#9aa0b4', 4, 4)
b += ''.join(rect(100 + i * 120, 480 + 0, 70, 70, '#dfe9f7', 3.5) for i in range(5))
for i in range(0, 11): pass
b += poly([(400, 80), (350, 410), (450, 410)], 'none', 5)
for k in range(1, 7):
    y1 = 80 + k * 55; hw = (y1 - 80) / 330 * 50; b += ln(400 - hw, y1, 400 + hw, y1, INK, 3.5)
    if k < 6: y2 = y1 + 55; hw2 = (y2 - 80) / 330 * 50; b += ln(400 - hw, y1, 400 + hw2, y2, INK, 2.5) + ln(400 + hw, y1, 400 - hw2, y2, INK, 2.5)
b += ln(400, 60, 400, 80, INK, 6)
for dx in (-60, 0, 60): b += rect(400 + dx - 14, 90, 28, 100, '#e8e8f0', 4, 4)
for dx, ds in ((-60, 'left'), (0, 'front'), (60, 'right')): pass
b += txt(400, 40, 'three aerials', 22, a='middle') if False else ''
b += ln(400, 130, 400, 130, INK, 0)
put(U, 'spot.3', b + title('A phone tower on a rooftop with three aerials') if False else b + txt(610, 120, 'three aerials', 22) + ln(560, 125, 470, 130, INK, 2.5) + txt(570, 330, 'tower on the roof', 22) + title('A mobile phone tower on a rooftop'))

# ---- paper cup up / upside down
U = 'sci.electricity.switches.L4'
def cup(x, y, flip, s=1):
    g = poly([(-50, -70), (50, -70), (36, 70), (-36, 70)], '#fffdf5', 4) + rect(-45, -86, 90, 16, '#fffdf5', 4, 6) + ''.join(ln(-47 + k * 5, -30 + k * 20, 47 - k * 5, -30 + k * 20, '#e8593b', 5) for k in range(0, 1))
    g += poly([(-44, -30), (44, -30), (40, -2), (-40, -2)], '#e8593b', 0, 'stroke="none"')
    return f'<g transform="translate({x} {y}) scale({s}) {"scale(1 -1)" if flip else ""}">{g}</g>'
b = rect(30, 440, 740, 40, '#e8d9b8', 4, 6) + cup(230, 360, False) + cup(570, 360, True)
b += txt(230, 535, 'standing up: on', 26, w=800) + txt(570, 535, 'upside down: off', 26, w=800)
put(U, 'setup.a3.0', b + title('One cup is one switch'))

# ---- flask and tiffin
U = 'sci.energy.heat.L5'
b = rect(30, 440, 740, 40, '#c9602a', 5, 6) + rect(60, 480, 680, 80, '#a85a2a', 4, 4)
b += rect(120, 190, 120, 250, STEEL, 5, 22) + rect(115, 130, 130, 70, '#2f4a8a', 5, 14) + rect(135, 118, 90, 20, '#2f4a8a', 4, 8) + ln(138, 215, 138, 420, '#fff', 8)
b += pth('M240,230 q50,0 50,60 q0,60 -50,60', 'none', 14)
for i in range(3): b += rect(420, 380 - i * 92, 220, 74, STEEL, 5, 14) + ln(430, 396 - i * 92 + 18, 630, 396 - i * 92 + 18, '#ffffff', 5) if False else rect(420, 366 - i * 90, 220, 74, STEEL, 5, 14) + ln(440, 380 - i * 90, 620, 380 - i * 90, '#fff', 5)
b += ln(404, 440, 404, 140, INK, 4) + ln(656, 440, 656, 140, INK, 4) + rect(380, 100, 300, 40, STEEL2, 5, 12) + pth('M470,100 q80,-48 160,0', 'none', 8)
b += plain(180, 525, 'steel flask', 22, '#fff6e0') + plain(530, 525, 'stack of tiffin boxes', 22, '#fff6e0')
put(U, 'spot.5', b + title('A steel flask and tiffin boxes on a stall'))

# ---- hundred square
U = 'sci.evolution.closest-cousins.L5'
b = rect(130, 70, 540, 480, PAPER, 4, 4)
b += rect(190, 140, 420, 360, 'none', 7, 0) if False else ''
for i in range(11):
    x = 210 + i * 38; y = 130 + i * 38
    b += ln(x, 130, x, 130 + 380, '#4aa3df', 3) + ln(210, y, 210 + 380, y, '#4aa3df', 3)
b += rect(210, 130, 380, 380, 'none', 7, 0) + plain(400, 118, '10 boxes', 22) + plain(160, 330, '10 boxes', 22, extra='transform="rotate(-90 160 330)"')
put(U, 'setup.a2.0', b + title('A square of 100 boxes'))

# ---- book flat on table with eraser
U = 'sci.forces.everyday-forces.L4'
b = rect(0, 0, 800, 600, '#d9b98a', 0) + rect(0, 0, 40, 600, '#a8863e', 0) + txt(120, 40, 'table edge', 22, a='middle') if False else rect(0, 0, 800, 600, '#d9b98a', 0) + rect(0, 0, 36, 600, '#a8863e', 4, 0)
b += rect(36, 120, 640, 20, '#d9b98a', 0, 0) if False else ''
b += rect(36, 130, 600, 380, '#2f4a8a', 5, 6) + rect(46, 140, 580, 360, 'none', 0, 3) + rect(36, 130, 28, 380, '#1f2f66', 4, 3)
b += plain(340, 330, 'BOOK', 56, '#f6c744', w=800)
b += rect(300, 400, 90, 40, '#e8798a', 4, 8) + rect(300, 400, 40, 40, '#ffffff', 4, 6)
b += txt(210, 80, 'short end at the table edge', 22) if False else txt(400, 90, 'one short end at the table edge', 22) + ln(120, 100, 60, 130, INK, 2.5) if False else txt(400, 90, 'short end at the table edge', 22)
b += txt(345, 475, 'eraser', 22) if False else txt(430, 540, 'eraser near the middle', 22) + ln(430, 522, 370, 446, INK, 2.5)
put(U, 'setup.a6.0', b + title('Book flat, eraser near the middle') if False else b + title('Book flat, eraser near the middle'))

# ---- paper bridge with cup of coins
U = 'sci.forces.everyday-forces.L4'
b = rect(30, 470, 740, 40, '#e8d9b8', 4, 6)
b += rect(100, 330, 140, 140, '#2f4a8a', 5, 4) + rect(560, 330, 140, 140, '#a8433a', 5, 4)
PB = 'M200,322 L240,322 C300,322 340,400 400,400 C460,400 500,322 560,322 L600,322'
b += pth(PB, 'none', 12) + pth(PB, 'none', 6).replace(f'stroke="{INK}"', 'stroke="#ffffff"')
b += pth('M350,330 L450,330 L440,392 Q436,398 428,398 L372,398 Q364,398 360,392 Z', '#e8793b', 4) + elp(400, 330, 50, 8, '#c9602a', 4)
for x in (376, 396, 416, 436) if False else (378, 398, 418): b += circ(x, 330, 9, '#e3dcc0', 2.5)
b += txt(170, 310, 'book', 22) + txt(630, 310, 'book', 22) + txt(400, 285, 'cup of coins', 22) + txt(400, 540, 'the paper sags in the middle', 22)
put(U, 'setup.ch1.1', b + title('A cup of coins presses the paper down'))

# ---- seed fluff
U = 'sci.forces.flight.L3'
b = rect(0, 0, 800, 600, '#cfe8f8', 0) + rect(0, 500, 800, 100, '#c8b68a', 0)
b += ''.join(circ(x, y, r, c, 4) for x, y, r, c in ((120, 470, 90, '#4f9a4a'), (230, 480, 70, '#5aa850'), (60, 500, 60, '#3d7a3d')))
def fluff(x, y, s=1, rot=0):
    g = ''.join(f'<line x1="0" y1="0" x2="{math.cos(a)*40:.1f}" y2="{math.sin(a)*40-28:.1f}" stroke="#8a8fa4" stroke-width="2.5" stroke-linecap="round"/>' for a in [(-90 + d) * math.pi / 180 for d in range(-75, 80, 15)])
    g += ''.join(circ(math.cos(a) * 40, math.sin(a) * 40 - 28, 3, '#ffffff', 1.5) for a in [(-90 + d) * math.pi / 180 for d in range(-75, 80, 15)])
    g += ellipse_seed
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{g}</g>'
ellipse_seed = elp(0, 6, 5, 9, '#7a4a2a', 2.5)
for x, y, s, r in ((330, 200, 1.4, 20), (480, 300, 1.1, -30), (600, 160, 1.6, 10), (400, 400, 1, 40), (680, 330, 1.2, -15), (250, 330, 1.0, 25)): b += fluff(x, y, s, r)
b += txt(160, 380, 'roadside bush', 22) + txt(500, 560, 'white seed fluff floating past', 22)
put(U, 'spot.3', b + title('Silky seed fluff drifting by'))

# ---- door top view
U = 'sci.forces.simple-machines.L5'
b = rect(60, 190, 200, 30, '#b9bfce', 4, 2) + rect(540, 190, 200, 30, '#b9bfce', 4, 2) + rect(260, 190, 280, 30, '#ffffff', 0, 0) if False else rect(60, 190, 200, 30, '#b9bfce', 4, 2) + rect(540, 190, 200, 30, '#b9bfce', 4, 2)
b += rect(260, 214, 280, 16, '#c9a778', 4, 2) + circ(268, 222, 11, '#6a6f8a', 4) + circ(532, 222, 8, '#e8793b', 3.5) + rect(520, 230, 8, 20, '#6a6f8a', 3, 2) if False else rect(260, 214, 280, 16, '#c9a778', 4, 2) + circ(268, 222, 11, '#6a6f8a', 4) + rect(520, 230, 12, 40, '#6a6f8a', 3.5, 4)
b += pth('M532,280 A272,272 0 0 1 380,500', 'none', 5, 'stroke-dasharray="10 10"') if False else ''
b += pth('M532,300 A272,272 0 0 0 300,480', 'none', 4, 'stroke-dasharray="10 10"') + f'<polygon points="285,490 316,482 305,468" fill="{INK}"/>'
b += txt(268, 270, 'hinge', 22) + ln(268, 244, 268, 232, INK, 2.5) + txt(560, 330, 'handle', 22) + txt(400, 590, 'the handle is as far from the hinge as it can be', 22) if False else txt(268, 270, 'hinge', 22) + ln(268, 244, 268, 234, INK, 2.5) + txt(580, 300, 'handle', 22) + txt(400, 575, 'handle far from the hinge', 22)
put(U, 'spot.6', b + title('A door seen from above'))

# ---- blank graph
U = 'sci.frontiers.medicine-of-tomorrow.L4'
b = squared(100, 80, 620, 440, 40) if False else rect(100, 80, 620, 440, PAPER, 4, 6)
for i in range(1, 8): b += ln(150 + i * 70, 90, 150 + i * 70, 470, '#c9d8ee', 1.5)
for j in range(1, 7): b += ln(150, 470 - j * 63, 710, 470 - j * 63, '#c9d8ee', 1.5)
b += arrowl([(150, 470), (150, 90)], INK, 5) + arrowl([(150, 470), (700, 470)], INK, 5)
for i in range(0, 8): b += ln(150 + i * 70, 470, 150 + i * 70, 480, INK, 3)
b += plain(430, 515, 'days', 26, w=700) + plain(66, 280, 'number of defending cells', 22, w=700, extra='transform="rotate(-90 66 280)"')
put(U, 'setup.a2.0', b + title('Days along the bottom, defending cells up the side'))

# ---- RNA strip
U = 'sci.genetics.dna-and-rna.L4'
seq = 'AUGGGCAAACCCGAAUGGUAA'
b = rect(30, 240, 740, 120, '#fffdf5', 0, 0) if False else ''
b += squared(50, 170, 700, 260, 26) if False else ''
b += rect(40, 250, 720, 100, '#fffdf5', 4, 4)
w_ = 680 / len(seq)
for i, ch in enumerate(seq):
    b += ln(60 + i * w_, 250, 60 + i * w_, 350, '#c9d8ee', 2) if i else ''
    b += plain(60 + i * w_ + w_ / 2, 318, ch, 30, w=800)
b += pencil(560, 480, -20, 100) + txt(400, 410, 'messenger RNA strip', 22) + txt(400, 140, 'copy it one letter in each box', 22) if False else pencil(600, 500, -20, 100) + txt(400, 410, 'messenger RNA strip', 22) + txt(400, 140, 'one letter in each box', 22)
put(U, 'setup.a2.0', b + title('A paper strip of RNA letters'))

# ---- born-knowing: three fields on squared paper
U = 'sci.animal-behaviour.born-knowing.L5'
b = squared(40, 100, 720, 420, 18)
st = 18
for x0, wsq, lab in ((62, 6, 'width 6'), (292, 3, 'width 3'), (522, 0, 'width 0')):
    if wsq: b += rect(x0, 140, st * 8 if False else 150, wsq * st, '#9fd3ef', 4, 0) if False else rect(x0, 380 - wsq * st, 180, wsq * st, '#9fd3ef', 4, 0)
    else: b += ln(x0, 380, x0 + 180, 380, INK, 7)
    b += plain(x0 + 90, 430, lab, 24, w=800) + plain(x0 + 75, 460, 'length 10' if False else '', 1)
b += txt(400, 500, 'the same field, with the width changed', 22)
put(U, 'setup.a2.1', b + title('Same length, three widths'))

# ---- magnifier over tape
U = 'sci.air.air-around-us.L5'
b = rect(0, 400, 800, 200, '#e8d9b8', 0) + rect(0, 0, 800, 600, '#e8d9b8', 0) if False else rect(0, 0, 800, 600, '#e8d9b8', 0)
b += rect(40, 230, 720, 140, '#f6efd0', 4, 4) + rect(40, 230, 720, 140, 'none', 0, 4)
rnd = random.Random(6)
for k in range(30): b += circ(rnd.randint(60, 740), rnd.randint(245, 355), 2, '#8a8578', 0)
b += circ(400, 300, 150, '#fff6e0', 6) + circ(400, 300, 135, '#f6efd0', 3) + ''.join(circ(400 + math.cos(rnd.random() * 6.28) * rnd.random() * 120, 300 + math.sin(rnd.random() * 6.28) * rnd.random() * 120, rnd.randint(4, 9), '#8a8578', 2) for _ in range(14))
b += pth('M500,410 L640,560', 'none', 22) + pth('M500,410 L640,560', 'none', 14).replace(f'stroke="{INK}"', 'stroke="#8a5a2a"')
b += txt(400, 80, 'tiny specks on the tape, seen through the lens', 22) + txt(130, 210, 'tape', 22)
put(U, 'setup.p1.2', b + title('A magnifying glass over the tape'))

# ---- string telephone with ring at the corner
U = 'sci.sound.sound-moves.L4'
b = rect(0, 0, 800, 600, '#f0e6cf', 0) + poly([(0, 0), (800, 0), (800, 140), (260, 140), (260, 600), (0, 600)], '#b9bfce', 5)
b += poly([(260, 140), (800, 140), (800, 200), (320, 200), (320, 600), (260, 600)], '#b9bfce', 0, 'stroke="none"') if False else ''
b += txt(130, 360, 'wall', 24) + txt(680, 110, 'wall', 24)
b += pth('M120,520 L310,520 L310,300 L320,230 L610,230', 'none', 0) if False else ''
b += ln(100, 520, 292, 520, INK, 3) if False else ''
b += pth('M110,470 L305,300 L560,260 L675,236', 'none', 0) if False else ''
b += circ(290, 165, 18, 'none', 7).replace(f'stroke="{INK}"', 'stroke="#c9a02a"') + circ(290, 165, 18, 'none', 2) 
b += ln(330, 460, 290, 165, INK, 3) if False else ln(330, 480, 308, 170, INK, 3) if False else ''
b += pth('M330,520 L274,172 L560,330', 'none', 0) if False else ''
b += ln(330, 520, 280, 175, INK, 3) + ln(280, 175, 560, 340, INK, 3) if False else ln(340, 500, 290, 150, INK, 3) if False else ''
# cups: one in each corridor, string through the ring
b += ln(340, 530, 290, 165, INK, 3) + ln(290, 165, 580, 330, INK, 3)
b += poly([(340, 500), (410, 540), (410, 520), (340, 520)], '#fffdf5', 0) if False else ''
b += f'<g transform="translate(340 540) rotate(20)">' + poly([(-26, -16), (26, -30), (26, 30), (-26, 16)], '#fffdf5', 4) + '</g>'
b += f'<g transform="translate(610 345) rotate(-80)">' + poly([(-26, -16), (26, -30), (26, 30), (-26, 16)], '#fffdf5', 4) + '</g>'
b += txt(180, 205, 'smooth ring at the corner', 22, a='middle') + ln(250, 192, 276, 172, INK, 2.5) + txt(400, 570, 'cup', 22) + txt(640, 400, 'cup', 22)
put(U, 'setup.ch1.1', b + title('A string telephone round the corner'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

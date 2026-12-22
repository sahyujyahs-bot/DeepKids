"""Code-drawn objects, set-ups and diagrams (batch h532) for Science units. Flat diagrams of everyday things; no people, no animals.
python3 app/build/drawings_py/map_h532.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from map_h480 import (poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, sun, notebook, pencil, table, phone, arrowl,
                      INK, RED, ORG, YEL, BLUE, GREEN, BROWN, TAN, W, WATER, GREY, LGREY, PAPER, SKIN, TICK, CROSS, WARN, wrap)
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def mk(x, y): return f'{x},{y}'

# ---- saving water: cistern with red colour, bowl that stayed clear
U = 'sci.water.saving-water.L5'
b = rect(120, 110, 300, 190, '#f4f4f0', 4, 14) + rect(100, 90, 340, 28, '#dcdfe8', 4, 8)
b += rect(130, 200, 280, 90, '#e8593b', 0, 6, 'fill-opacity=".75"') + pth('M130,200 q35,-10 70,0 t70,0 t70,0 t70,0', 'none', 3)
b += rect(450, 130, 40, 14, '#c9ced9', 3, 3) + pth('M470,144 v34 h-20', 'none', 5) + circ(446, 178, 7, '#c9ced9', 3)
b += plain(270, 255, 'water + red colour', 22) + txt(270, 330, 'cistern (tank)', 22)
b += pth('M520,370 q0,110 140,110 q140,0 140,-110z'.replace('M520', 'M500').replace('140,110 q140', '110,110 q110') if False else 'M470,350 h250 q0,100 -125,100 q-125,0 -125,-100z', '#ffffff', 4)
b += rect(480, 352, 230, 16, '#d5eefb', 2.5, 6) + txt(595, 490, 'bowl of clear water', 22)
b += ln(270, 305, 270, 330, INK, 0) + tick(595, 410, 1.3)
b += arrowl([(450, 178), (520, 320)], INK, 4)
put(U, 'setup.a5.2', b + title('Red in the cistern, clear in the bowl'))

# ---- climate change: notebook with four questions
U = 'sci.weather.climate-change.L5'
b = notebook(120, 70, 560, 490)
for i in range(4):
    y = 140 + i * 105
    b += circ(165, y - 8, 20, '#f6c744', 3) + plain(165, y, str(i + 1), 24, w=800)
    b += plain(205, y - 4, '?', 30, w=800) + ln(235, y + 4, 640, y + 4, INK, 2.5) + ln(205, y + 44, 640, y + 44, '#9aa0b4', 2, '4 6')
b += pencil(560, 540, -20, 70)
put(U, 'setup.a3.1', b + title('Four questions, space for answers'))

# ---- forecasting: funnel over narrow tube with ruler
U = 'sci.weather.forecasting.L5'
b = poly([(250, 130), (450, 130), (370, 260), (330, 260)], '#e8eef8', 4) + ln(258, 142, 440, 142, W, 3)
b += rect(333, 258, 34, 40, '#e8eef8', 4) + rect(325, 296, 50, 240, '#e6f4ff', 4, 8, 'fill-opacity=".55"')
b += rect(327, 440, 46, 94, WATER, 0, 6, 'fill-opacity=".85"') + ln(327, 440, 373, 440, INK, 2.5)
b += rect(405, 300, 54, 240, '#f2d98a', 4, 4)
for k in range(13): b += ln(405, 300 + k * 20, 405 + (30 if k % 2 == 0 else 18), 300 + k * 20, INK, 2.5)
b += txt(190, 150, 'funnel', 24) + txt(500, 380, 'ruler', 24, a='start') + txt(240, 400, 'narrow tube', 22, a='end')
b += ln(205, 160, 270, 190, INK, 2) + ln(250, 395, 322, 395, INK, 2) + ln(496, 375, 462, 375, INK, 2)
b += arrowl([(520, 150), (440, 175)], INK, 4) + txt(540, 140, 'rain falls in', 22, a='start')
put(U, 'setup.ch1.1', b + title('A funnel over a narrow tube'))

# ---- wind: tea with steam straight
U = 'sci.weather.wind-and-air.L5'
b = pth('M250,330 h300 q0,120 -150,120 q-150,0 -150,-120z', '#fffdf5', 4) + pth('M550,350 q60,0 60,40 q0,40 -70,40', 'none', 12) + pth('M550,350 q60,0 60,40 q0,40 -70,40', 'none', 4, f'style="stroke:#fffdf5"').replace(f'stroke="{INK}"', 'stroke="#fffdf5"').replace('stroke-width="4"', 'stroke-width="6"')
b += elp(400, 330, 150, 22, '#b9763c', 4) + rect(300, 440, 200, 18, '#e3dcc0', 3, 6)
b += ''.join(pth(f'M{x},300 C{x-8},260 {x+8},230 {x},190 S{x+8},130 {x},100', 'none', 7).replace(f'stroke="{INK}"', 'stroke="#aab4c8"') for x in (350, 400, 450))
b += arrowl([(520, 250), (520, 110)], INK, 4) + txt(540, 190, 'straight up', 22, a='start') + txt(400, 520, 'no wind to bend the steam', 22)
put(U, 'spot.4', b + title('Steam in a still room'))

# ---- cells: jersey on a line
U = 'sci.what-is-life.cells.L5'
b = ln(40, 120, 760, 120, INK, 4) + rect(30, 110, 12, 150, '#c9a778', 3, 3) + rect(758, 110, 12, 150, '#c9a778', 3, 3)
jx, jy = 400, 140
b += poly([(jx-60, jy+10), (jx-30, jy), (jx-14, jy+20), (jx+14, jy+20), (jx+30, jy), (jx+60, jy+10), (jx+110, jy+90), (jx+78, jy+110), (jx+54, jy+80), (jx+54, jy+300), (jx-54, jy+300), (jx-54, jy+80), (jx-78, jy+110), (jx-110, jy+90)], '#2f6fd0', 4)
b += rect(jx-54, jy+150, 108, 22, '#f6c744', 0) + plain(jx, jy+110, '10', 54, '#ffffff', w=900)
b += poly([(jx-14, jy+20), (jx, jy+36), (jx+14, jy+20)], '#fffdf5', 3)
for dx in (-60, 60): b += rect(jx+dx-6, 108, 12, 30, '#e8593b', 3, 3)
b += ''.join(pth(f'M{x},{y} q-6,12 0,22 q6,-10 0,-22z', '#7fb7e6', 2.5) for x, y in ((jx-30, jy+230), (jx+20, jy+250), (jx+40, jy+200), (jx-10, jy+190)))
b += txt(jx, 520, 'a sweat-soaked jersey on a clothes line', 22)
put(U, 'spot.3', b + title('A sweaty jersey on the line'))

# ---- other minds: paper in three columns
U = 'sci.what-is-real.other-minds.L4'
b = rect(150, 100, 500, 400, PAPER, 4, 4) + ln(317, 100, 317, 500, INK, 3, '10 8') + ln(483, 100, 483, 500, INK, 3, '10 8')
for i, (h, ws) in enumerate((('Sure', ('I feel hungry', 'I see red')), ('Think so', ('friends feel too',)), ('Not sure', ('a tree feels?', 'a stone?')))):
    cx = 233 + i * 167
    b += plain(cx, 150, h, 26, w=800) + ln(cx - 60, 164, cx + 60, 164, INK, 2.5)
    for j, w_ in enumerate(ws): b += plain(cx, 220 + j * 60, w_, 19)
put(U, 'setup.a2.0', b + title('Fold the paper into three columns'))

# ---- jaali
U = 'sci.air.fresh-air-in-the-house.L5'
b = rect(150, 70, 500, 300, '#d9c9a6', 4, 4)
for r in range(4):
    for c in range(6):
        x, y = 175 + c * 78, 95 + r * 68
        b += f'<polygon points="{x+30},{y} {x+60},{y+27} {x+30},{y+54} {x},{y+27}" fill="#fff4b8" stroke="{INK}" stroke-width="3"/>'
b += rect(120, 370, 560, 30, '#a9906a', 4, 4) + rect(90, 400, 620, 150, '#e3dcc0', 4)
for r in range(2):
    for c in range(6):
        x, y = 150 + c * 78 + (r % 2) * 20, 425 + r * 60
        b += f'<polygon points="{x+30},{y} {x+66},{y+14} {x+30},{y+36} {x-6},{y+14}" fill="#ffe27a" stroke="{INK}" stroke-width="2" fill-opacity=".9"/>'
b += txt(690, 120, 'stone jaali', 22, a='end').replace('x="690"', 'x="780"') + txt(400, 580, 'patches of light on the floor', 22)
put(U, 'spot.4', b + title('Light through a jaali'))

# ---- ORS packet
U = 'sci.basic-needs.basic-needs.L3'
b = poly([(180, 170), (330, 170), (330, 450), (180, 450)], '#ffffff', 4) + ''.join(ln(x, 170, x, 150, INK, 4) for x in ()) + poly([(180, 170), (330, 170), (330, 150), (180, 150)], '#d9dce6', 4)
b += ''.join(ln(186 + k * 12, 150, 186 + k * 12, 170, INK, 2) for k in range(12))
b += rect(190, 220, 130, 110, '#3c8a3f', 3, 8) + plain(255, 295, 'ORS', 52, '#ffffff', w=900) + plain(255, 360, 'powder', 22) + plain(255, 395, 'in a packet', 18)
b += pth('M470,200 h230 l-22,250 h-186z', '#e6f4ff', 4) + rect(488, 290, 194, 150, WATER, 0, 4, 'fill-opacity=".7"') + ln(485, 290, 675, 290, INK, 2.5)
b += txt(585, 490, 'tumbler of clean water', 22) + txt(255, 490, 'ORS packet', 22) + plain(400, 330, '+', 54, w=800)
put(U, 'spot.5', b + title('ORS packet and a tumbler of water'))

# ---- growing old: plate, beans, die
U = 'sci.body.growing-old.L5'
b = rect(60, 380, 680, 30, '#c9a778', 4, 6)
b += elp(250, 350, 180, 36, '#ffffff', 4) + elp(250, 345, 130, 22, '#f1f1ee', 3) + plain(250, 352, 'DAMAGE', 24, w=800)
import random
rnd = random.Random(5)
bb = ''
for k in range(14):
    x, y = 640 + rnd.uniform(-50, 50), 355 + rnd.uniform(-14, 14) - (k // 5) * 12
    bb += elp(round(x), round(y), 15, 9, '#c9763a', 2.5, rnd.randint(-30, 30)) + ln(round(x) - 5, round(y), round(x) + 5, round(y) - 2, '#fff6e0', 1.5)
b += bb + txt(640, 440, 'heap of beans', 22)
b += rect(455, 320, 56, 56, '#ffffff', 4, 9) + ''.join(circ(455 + 28 + dx, 320 + 28 + dy, 5, INK, 1) for dx, dy in ((-14, -14), (14, -14), (-14, 14), (14, 14), (-14, 0), (14, 0)))
b += txt(250, 440, 'plate marked damage', 22) + txt(483, 440, 'die', 22)
b = f'<g transform="translate(0 -90)">{b}</g>'
put(U, 'setup.a1.0', b + title('Plate, beans and a die'))

# ---- gut checklist
U = 'sci.body.gut-and-bladder-health.L4'
b = rect(200, 80, 400, 480, PAPER, 4, 10) + rect(330, 62, 140, 34, '#c9ced9', 4, 8)
items = (('Drink enough water', 1), ('Eat fruit and veg', 1), ('Go when I need to', 1), ('Enough sleep', 0))
for i, (t, ok) in enumerate(items):
    y = 160 + i * 100
    b += rect(225, y - 26, 44, 44, '#ffffff', 3.5, 6) + (tick(247, y - 4, 1.1) if ok else '') + plain(290, y + 6, t, 23, a='start')
b += elp(395, 160 + 3 * 100 - 6 + 0, 125, 36, 'none', 5).replace(f'stroke="{INK}"', f'stroke="{RED}"') + plain(400, 530, 'circle one to improve', 22, '#e8593b', w=800)
put(U, 'setup.a3.1', b + title('Tick, then circle one to improve'))

# ---- nails table
U = 'sci.changes.chemical-reactions.L5'
b = notebook(70, 70, 660, 480)
tb, c = table(110, 120, [150, 100, 100, 100, 100], 66, 6, None)
b += tb
for i, h in enumerate(('Nail', 'Day 1', 'Day 2', 'Day 3', 'Day 4')): b += plain(*c(0, i), h, 22).replace('<text', '<text dy="8"')
for r in range(1, 6): b += plain(*c(r, 0), f'nail {r}', 22).replace('<text', '<text dy="8"')
put(U, 'setup.p1.1', b + title('Days across, nails down'))

# ---- tamarind
U = 'sci.chemistry.acids-and-bases.L3'
b = pth('M170,270 h460 q-10,200 -230,200 q-220,0 -230,-200z', '#d9dce6', 4) + elp(400, 270, 230, 34, '#c9ced9', 4) + elp(400, 274, 210, 26, '#8a5230', 3)
b += elp(400, 286, 90, 16, '#6b3a1e', 3) + elp(400, 280, 78, 11, '#a0693a', 2)
b += pth('M360,276 q40,-14 80,0', 'none', 2.5).replace(f'stroke="{INK}"', 'stroke="#3a1c0c"')
b += txt(400, 520, 'steel bowl', 22) + txt(650, 230, 'brown water', 22, a='start') + txt(150, 230, 'tamarind lump', 22, a='end')
b += ln(560, 262, 640, 236, INK, 2) + ln(330, 262, 258, 236, INK, 2)
put(U, 'spot.1', b + title('Tamarind soaking in water'))

# ---- ink drops in cups
U = 'sci.chemistry.reaction-energy.L4'
b = ''
for i, (cx, lab, fill) in enumerate(((220, 'cold water', '#dff1ff'), (580, 'hot water', '#ffe3d6'))):
    b += pth(f'M{cx-100},200 h200 l-18,250 h-164z', '#f4faff', 4) + rect(cx-91, 250, 182, 192, fill, 0, 4, 'fill-opacity=".9"')
    b += pth(f'M{cx-100},200 h200 l-18,250 h-164z', 'none', 4) + ln(cx-95, 250, cx+95, 250, INK, 2.5)
    b += circ(cx, 150, 12, '#3b2f8a', 2.5) + pth(f'M{cx},166 v22', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#3b2f8a"')
    b += txt(cx, 490, lab, 24)
    sw = (1, 1.0) if i == 0 else (1.6, 1.0)
    b += pth(f'M{cx},262 q{-25*sw[0]:.0f},30 {-10*sw[0]:.0f},62 q{-5*sw[0]:.0f},30 {10*sw[0]:.0f},50', 'none', 9 if i == 0 else 13).replace(f'stroke="{INK}"', 'stroke="#4b3aa8"').replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-opacity=".75"')
    if i: b += pth(f'M{cx},262 q42,40 60,80 q10,25 -10,60', 'none', 11).replace(f'stroke="{INK}"', 'stroke="#4b3aa8"') + pth(f'M{cx},262 q-45,40 -70,75', 'none', 11).replace(f'stroke="{INK}"', 'stroke="#4b3aa8"')
put(U, 'setup.a2.1', b + title('One drop of ink in each cup'))

# ---- curtains
U = 'sci.energy.engines-and-fridges.L4'
b = rect(180, 110, 440, 340, '#bfe3f5', 4, 4) + sun(560, 170, 30) + ln(400, 110, 400, 450, INK, 4) + ln(180, 280, 620, 280, INK, 4)
b += rect(150, 450, 500, 22, '#c9a778', 4, 4) + ln(130, 90, 670, 90, INK, 6)
for x0, x1 in ((150, 330), (470, 650)):
    p = [(x0, 90)]
    b += f'<path d="M{x0},96 H{x1} V440 H{x0}Z" fill="#c0584a" stroke="{INK}" stroke-width="4"/>'
    for k in range(1, 6): b += ln(x0 + (x1 - x0) * k / 6, 100, x0 + (x1 - x0) * k / 6, 436, '#8f3a30', 3)
b += txt(400, 520, 'thick curtains drawn across the sunny window', 22) + txt(240, 70, 'sunlight from outside', 20, '#e08a1e', a='middle') if False else txt(400, 520, 'thick curtains drawn across a sunny window', 22) + txt(400, 570, 'afternoon', 22)
b += ''.join(arrowl([(690, 150 + k * 60), (640, 175 + k * 60)], '#e08a1e', 5) for k in range(3))
put(U, 'setup.p1.1', b + title('Curtains shut on the afternoon sun'))

# ---- boiling pot rice loop (convection)
U = 'sci.energy.heat-moves.L4'
b = pth('M180,170 h440 v250 q0,40 -40,40 h-360 q-40,0 -40,-40z', '#d9dce6', 4) + rect(190, 200, 420, 250, '#d5eefb', 0, 4, 'fill-opacity=".8"') + ln(190, 200, 610, 200, INK, 2.5)
b += rect(150, 145, 50, 20, '#c9ced9', 4, 6) + rect(600, 145, 50, 20, '#c9ced9', 4, 6)
b += ''.join(poly([(250 + k * 50, 520), (265 + k * 50, 470), (280 + k * 50, 520)], '#ff9a2e', 3) for k in range(5)) + rect(200, 500, 400, 12, '#4a4f66', 3, 4) if False else ''.join(poly([(250 + k * 70, 560), (270 + k * 70, 500), (290 + k * 70, 560)], '#ff9a2e', 3) for k in range(4))
b += pth('M400,420 V250 Q400,225 350,225 H300', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#e8593b"')
b += pth('M270,235 V410 Q270,430 330,430', 'none', 6, 'stroke-dasharray="1 0"').replace(f'stroke="{INK}"', 'stroke="#4aa3df"')
b += pth('M400,420 V250 Q400,225 450,225 H500', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#e8593b"') + pth('M530,235 V410 Q530,430 470,430', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#4aa3df"')
b += poly([(290, 214), (310, 225), (290, 236)], '#e8593b', 2) + poly([(510, 214), (490, 225), (510, 236)], '#e8593b', 2)
b += poly([(330, 420), (350, 430), (330, 440)], '#4aa3df', 2) + poly([(470, 420), (450, 430), (470, 440)], '#4aa3df', 2)
for x, y in ((400, 300), (400, 360), (270, 300), (270, 360), (530, 300), (530, 360), (340, 225), (460, 225)): b += elp(x, y, 9, 5, '#fffdf5', 2, 20)
b += txt(400, 285, 'hot water rises', 20, '#c0392b') .replace('x="400"', 'x="420"').replace('middle', 'start') + txt(250, 300, 'cooler', 20, '#2b6aa8', a='end') + txt(250, 322, 'water sinks', 20, '#2b6aa8', a='end')
b += txt(400, 100, 'pot on the flame, rice grains travel in a loop', 22)
put(U, 'spot.1', b + title('Rice grains show the water moving'))

# ---- tea with swirl of colour
U = 'sci.energy.laws-of-energy.L5'
b = pth('M230,230 h260 q0,170 -130,170 q-130,0 -130,-170z', '#fffdf5', 4) + pth('M490,260 q60,0 60,40 q0,40 -66,40', 'none', 12) + elp(360, 232, 130, 18, '#e8c493', 4)
b += pth('M340,236 q-30,10 -10,40 q30,40 -10,70', 'none', 10, 'stroke-opacity=".8"').replace(f'stroke="{INK}"', 'stroke="#c0392b"') + pth('M345,236 q40,-10 50,20 q10,40 -30,40', 'none', 8).replace(f'stroke="{INK}"', 'stroke="#c0392b"')
b += circ(340, 150, 11, '#c0392b', 3) + pth('M340,162 v24', 'none', 3) + txt(400, 480, 'one drop of colour spreads out by itself', 22) + txt(140, 160, 'a drop of colour', 22, a='middle').replace('x="140"', 'x="250"').replace('y="160"', 'y="150"').replace('middle', 'end')
put(U, 'spot.5', b + title('A drop of colour in a cup of tea'))

# ---- washing line
U = 'sci.energy.renewable-and-not.L3'
b = sun(660, 120, 40) + rect(60, 480, 680, 40, '#c9ced9', 4, 4) + rect(100, 120, 14, 360, '#a9906a', 3) + rect(690, 160, 14, 320, '#a9906a', 3) if False else sun(660, 100, 40) + rect(60, 480, 680, 40, '#c9ced9', 4, 4) + rect(90, 150, 14, 330, '#a9906a', 3) + rect(700, 150, 14, 330, '#a9906a', 3)
b += pth('M104,170 Q400,230 700,170', 'none', 4)
def cloth(x, y, w, h, col, kind):
    if kind == 'shirt': return poly([(x, y + 14), (x + w * .3, y), (x + w * .7, y), (x + w, y + 14), (x + w - 8, y + 44), (x + w * .8, y + 36), (x + w * .8, y + h), (x + w * .2, y + h), (x + w * .2, y + 36), (x + 8, y + 44)], col, 3.5)
    if kind == 'cloth': return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, 3.5) + ln(x + 10, y + 20, x + w - 10, y + 20, '#ffffff', 3)
    return poly([(x, y), (x + w, y), (x + w - 10, y + h), (x + 10, y + h)], col, 3.5)
def sag(x): return 170 + 60 * 4 * ((x - 104) / 596) * (1 - (x - 104) / 596) / 1
cl = [(150, '#e8593b', 'shirt'), (260, '#f6c744', 'cloth'), (360, '#4aa3df', 'shirt'), (470, '#8a4fb3', 'cloth'), (570, '#3c8a3f', 'shirt')]
for x, col, k in cl:
    y = sag(x + 40)
    b += cloth(x, y + 2, 80, 130 if k == 'shirt' else 150, col, k) + rect(x + 30, y - 10, 12, 24, '#e3dcc0', 2.5, 3)
b += txt(400, 560, 'clothes dry in the sun and wind', 22)
put(U, 'spot.5', b + title('Clothes drying on a terrace line'))
if True:
    pass

# ---- card channel with lining
U = 'sci.energy.transfers.L5'
b = poly([(120, 330), (680, 250), (680, 390), (120, 470)], '#d5b27a', 4) + poly([(120, 330), (680, 250), (680, 270), (120, 350)], '#e9cf9d', 3)
b += poly([(130, 360), (670, 285), (670, 300), (130, 380)], '#7fb7e6', 3) + poly([(130, 380), (670, 300), (670, 360), (130, 440)], '#b7d7f2', 3)
b += ln(130, 385, 670, 310, INK, 1.5)
b += txt(400, 190, 'card channel (folded card)', 22).replace('y="190"', 'y="200"') + txt(400, 540, 'second strip taped inside as a lining', 22)
b += arrowl([(400, 215), (400, 290)], INK, 4) + arrowl([(400, 515), (400, 440)], INK, 4)
b += ''.join(rect(x, y, 26, 14, '#f6c744', 2.5, 2, 'transform="rotate(-8 %d %d)"' % (x + 13, y + 7)) for x, y in ((220, 355), (560, 296)))
put(U, 'setup.ch1.1', b + title('Line the channel with a second strip'))

# ---- rice bin with neem leaves
U = 'sci.food.food-safety.L5'
b = pth('M200,220 h400 l-30,300 h-340z', '#c9ced9', 4) + elp(400, 220, 200, 36, '#e3e6ee', 4) + elp(400, 224, 180, 28, '#fff3d6', 3)
for k in range(30):
    x = 270 + (k * 53) % 260; y = 214 + (k * 17) % 22
    b += elp(x, y, 9, 3, '#ffffff', 1.2, (k * 37) % 180)
for (x, y, r) in ((340, 218, -20), (440, 224, 25), (390, 232, 80)):
    b += f'<g transform="translate({x} {y}) rotate({r})">' + pth('M-26,0 Q-8,-14 26,0 Q-8,14 -26,0z', '#5fae4a', 3) + ln(-26, 0, 26, 0, '#2b6a2a', 1.8) + '</g>'
b += rect(150, 120, 420, 36, '#c9ced9', 4, 8) if False else ''
b += txt(400, 580, 'open steel bin of rice, dry neem leaves on top', 21) + txt(790, 190, 'dry neem leaves', 22, a='end') + ln(450, 222, 620, 196, INK, 2) + txt(150, 190, 'steel bin', 22, a='end') + ln(210, 300, 160, 200, INK, 2)
put(U, 'spot.4', b + title('Rice with neem leaves on top'))

# ---- plumb line beside brick wall (two units)
def brickwall(x0, y0, w, h, rows):
    bw, bh = 60, h / rows
    s = rect(x0, y0, w, h, '#c9663a', 4)
    for r in range(rows):
        y = y0 + r * bh
        if r: s += ln(x0, y, x0 + w, y, '#f0c8a8', 3)
        off = (r % 2) * bw / 2
        k = x0 + off
        while k < x0 + w - 2:
            if k > x0 + 2: s += ln(k, y, k, y + bh, '#f0c8a8', 3)
            k += bw
    return s
def plumb(x, ytop, ybob):
    return ln(x, ytop, x, ybob, INK, 3) + poly([(x - 14, ybob), (x + 14, ybob), (x, ybob + 40)], '#7d8296', 3.5) + rect(x - 14, ybob - 8, 28, 10, '#9aa0b4', 3, 3)
for U, key, ttl in (('sci.forces.fields.L4', 'spot.1', 'A plumb line beside a half-built wall'), ('sci.gravity.falling.L3', 'spot.0', 'A plumb bob hangs straight down')):
    b = rect(50, 490, 700, 30, '#a9906a', 4, 3) + brickwall(120, 270, 260, 220, 8)
    b += rect(420, 100, 20, 12, '#c9a778', 3) if False else ''
    b += rect(430, 120, 220, 16, '#a9906a', 4, 3) + rect(450, 136, 14, 354, '#a9906a', 3) if False else ''
    b += pth('M420,130 h130 v14 h-130z', '#a9906a', 4) + rect(560, 130, 14, 360, '#c9a778', 3) if False else ''
    b += rect(400, 130, 200, 18, '#a9906a', 4, 3) + rect(425, 148, 18, 342, '#c9a778', 3, 2) if False else ''
    b += rect(380, 232, 90, 12, '#a9906a', 3.5, 3) + plumb(450, 244, 400)
    b += txt(520, 200, 'string', 22, a='start') + ln(515, 195, 454, 300, INK, 2) + txt(500, 440, 'weight (bob)', 22, a='start') + ln(495, 435, 462, 420, INK, 2)
    b += txt(520, 330, 'half-built brick wall', 22, a='start') + ln(515, 328, 380, 360, INK, 2) + txt(400, 570, 'the string hangs straight down, so the wall can be checked', 20) if key == 'spot.1' else txt(520, 330, 'brick wall', 22, a='start') + ln(515, 328, 380, 360, INK, 2) + txt(400, 570, 'the weight pulls the string straight down', 21)
    put(U, key, b + title(ttl))

# ---- bookshelf with slight curve
U = 'sci.forces.normal-force.L4'
b = pth('M70,300 Q400,350 730,300 v26 Q400,376 70,326z', '#a9906a', 4) + rect(50, 300, 30, 220, '#a9906a', 4, 3) + rect(720, 300, 30, 220, '#a9906a', 4, 3)
import colorsys
x = 90; cols = ['#e8593b', '#4aa3df', '#f6c744', '#3c8a3f', '#8a4fb3', '#f28c28', '#2b6aa8']
k = 0
while x < 700:
    w = 28 + (k * 7) % 14; h = 120 + (k * 19) % 50
    yb = 300 + 50 * (1 - ((x + w / 2 - 400) / 330) ** 2) * (1) * 1 - 0 + 0
    yb = 308 + 38 * (1 - ((x + w / 2 - 400) / 330) ** 2) - 12
    b += rect(x, yb - h, w, h, cols[k % 7], 3, 2)
    x += w + 2; k += 1
b += ln(60, 305, 740, 305, '#e8593b', 3, '10 8')
b += txt(400, 440, 'the shelf sags a little in the middle', 22) + txt(400, 475, '(drawn bigger than in real life; the red dashed line is straight)', 18)
put(U, 'spot.1', b + title('A long shelf of books bends a little'))

# ---- human enhancement: bucket and chalk line
U = 'sci.frontiers.human-enhancement.L5'
b = rect(60, 470, 680, 60, '#d9d3c0', 4, 3) + rect(70, 60, 30, 410, '#e3dcc0', 4, 3) if False else rect(50, 470, 700, 60, '#d9d3c0', 4, 3) + rect(40, 60, 40, 410, '#e3dcc0', 4, 2)
b += pth('M110,330 h90 l-14,140 h-62z', '#c9ced9', 4) + elp(155, 330, 45, 10, '#e3e6ee', 3.5) + pth('M115,335 q-18,-60 35,-60 q53,0 35,60', 'none', 3.5)
b += rect(60, 340, 8, 130, '#9aa0b4', 0) if False else ''
b += ln(80, 500, 740, 500, '#ffffff', 7)
b += txt(300, 250, 'steel bucket', 22) + txt(300, 280, 'against the wall', 20) + ln(240, 285, 195, 320, INK, 2) + txt(420, 560, 'chalk line on the floor', 22)

put(U, 'setup.a2.0', b + title('Bucket at the wall, chalk line on the floor'))

# ---- card turned over, slips
U = 'sci.forces.flight.L5'
b = rect(150, 90, 260, 300, '#fffdf5', 4, 14) + plain(280, 160, 'Question', 26, w=800) + ln(180, 180, 380, 180, INK, 2.5) + plain(280, 250, 'What lifts a kite?', 22) + plain(280, 290, '(side 1)', 20, '#646985')
b += rect(430, 120, 240, 260, '#fff1c2', 4, 14, 'transform="rotate(6 550 250)"') + f'<g transform="rotate(6 550 250)">' + plain(550, 180, 'Answer', 26, w=800) + ln(460, 200, 640, 200, INK, 2.5) + plain(550, 260, 'side 2', 22, '#646985') + '</g>'
b += pth('M420,110 q40,-50 100,-30', 'none', 5) + poly([(512, 65), (528, 88), (500, 90)], INK, 2)
for i, (x, y, r) in enumerate(((190, 430, -4), (330, 440, 3), (470, 430, -3), (610, 435, 4))):
    b += rect(x, y, 120, 54, '#d5eefb', 3.5, 6, f'transform="rotate({r} {x+60} {y+27})"') + plain(x + 60, y + 34, 'slip', 20, '#646985').replace('<text', f'<text transform="rotate({r} {x+60} {y+27})"')
b += txt(400, 540, 'turn the card over, then match the slips', 21)
put(U, 'setup.g1.2', b + title('Turn the card over'))

# ---- safe at home pan and ladle
U = 'sci.health.safe-at-home.L2'
b = elp(300, 330, 190, 60, '#7d8296', 4) + pth('M110,330 v90 q0,50 190,50 q190,0 190,-50 v-90', '#9aa0b4', 4) + elp(300, 330, 160, 40, '#4a4f66', 3.5)
b += rect(490, 320, 220, 30, '#b9763c', 4, 14) + rect(490, 320, 70, 30, '#6b3a1e', 0, 10) if False else rect(490, 316, 150, 32, '#b9763c', 4, 14) + circ(620, 332, 5, INK, 1.5)
b += ln(520, 332, 620, 332, '#8a5230', 3)
b += pth('M240,200 h150 l0,0', 'none', 0) if False else ''
b += rect(230, 90, 180, 160, '#9aa0b4', 0, 0) if False else ''
b += pth('M560,260 h80 q10,60 -40,60 q-50,0 -40,-60z', '#9aa0b4', 4) if False else ''
# ladle
b += pth('M150,250 v-40', 'none', 0) if False else ''
b += rect(120, 130, 18, 190, '#b9763c', 4, 8) + pth('M129,320 q0,12 0,12', 'none', 0) if False else ''
b += f'<g transform="translate(710 60) rotate(0)">' + rect(-9, 0, 18, 170, '#b9763c', 4, 8) + pth('M0,170 v30', 'none', 6) + pth('M-50,200 q50,70 100,0z', '#9aa0b4', 4) + '</g>'
b += txt(300, 520, 'pan with a wooden handle', 21) + txt(660, 440, 'ladle with', 21) + txt(660, 468, 'a wooden handle', 21)
b += txt(605, 300, 'wood', 22, '#8a5230').replace('x="605"', 'x="610"') if False else ''
b += txt(610, 395, 'wooden handle', 22, '#8a5230').replace('y="395"', 'y="385"') if False else ''
put(U, 'spot.1', b + title('Wooden handles stay cooler to hold'))

# ---- phone over cut tomato
U = 'sci.how-we-know.models-and-diagrams.L3'
b = rect(60, 470, 680, 30, '#a9906a', 4, 3) + elp(400, 450, 180, 22, '#ffffff', 3.5)
b += circ(400, 405, 85, '#e8593b', 4) if False else elp(400, 425, 100, 40, '#e8593b', 4)
b += elp(400, 415, 85, 32, '#f9b4a4', 3) + ''.join(pth(f'M400,415 L{400+math.cos(a)*65:.0f},{415+math.sin(a)*24:.0f}', 'none', 3) for a in [k * math.pi / 2 + .6 for k in range(4)])
b += ''.join(elp(400 + dx, 415 + dy, 9, 4, '#fff1a8', 2) for dx, dy in ((-40, -4), (40, 4), (-12, 14), (14, -14), (-12, -14), (14, 14)))
b += phone(310, 120, 180, 170, '#e8f1ff') if False else ''
b += rect(300, 90, 200, 120, '#2b2f45', 4, 16) + rect(312, 102, 176, 96, '#e8f1ff', 2.5, 4) + circ(480, 150, 7, '#6a6f8a', 2)
b += elp(400, 150, 36, 16, '#e8593b', 3) + elp(400, 150, 26, 10, '#f9b4a4', 2)
b += ln(400, 215, 400, 380, '#9aa0b4', 3, '8 8') + arrowl([(400, 230), (400, 370)], INK, 4)
b += txt(400, 560, 'phone held over the cut tomato, photo from above', 22) + txt(560, 150, 'phone', 22, a='start') + txt(530, 425, 'cut tomato', 22, a='start')
put(U, 'setup.a2.1', b + title('Photograph from straight above'))

# ---- lasers: rainbow band on wall from tilted disc
U = 'sci.light.lasers.L4'
b = rect(560, 70, 190, 470, '#e8e2d0', 4, 4) + plain(655, 100, 'wall', 22)
b += rect(60, 480, 460, 30, '#a9906a', 4, 3)
cols = ['#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#3b4fb5', '#8a4fb3']
for i, c in enumerate(cols): b += rect(560, 240 + i * 22, 190, 22, c, 0, 0, 'fill-opacity=".85"')
b += rect(560, 240, 190, 154, 'none', 3)
b += f'<g transform="translate(250 360) rotate(-24)">' + elp(0, 0, 110, 14, '#d9dce6', 4) + elp(0, 0, 100, 10, '#c9ced9', 2) + ''.join(elp(0, 0, 100 - k * 10, 10 - k, 'none', 1, 0) for k in ())+ '</g>'
b += elp(250, 360, 30, 4, '#ffffff', 0) if False else ''
b += ln(60, 240, 240, 350, '#e8c200', 7) + arrowl([(60, 240), (200, 325)], '#e8c200', 5) if False else ''
b += ln(70, 200, 246, 350, '#fff1a8', 10) + ln(70, 200, 246, 350, '#f0b400', 4)
b += ln(262, 350, 560, 300, '#f6c744', 3, '8 6') + txt(400, 270, 'light bounces off', 21) + txt(160, 175, 'a beam of light', 22)
b += txt(250, 440, 'disc, tilted slowly', 22) + txt(655, 440, 'band of colours', 22) .replace('y="440"', 'y="450"')
put(U, 'setup.a2.1', b + title('Tilt the disc, watch the wall'))

# ---- traffic light
U = 'sci.light.light-carries-messages.L4'
b = rect(330, 100, 140, 330, '#2b2f45', 4, 22) + rect(386, 430, 28, 130, '#7d8296', 4, 2)
for i, (c, on) in enumerate((('#e8393b', 1), ('#5a4a20', 0), ('#1f4a2e', 0))):
    b += circ(400, 170 + i * 100, 40, c, 3) 
b += ''.join(circ(400, 170, r, '#ff5a50', 0, 'fill-opacity=".25"') for r in (55,))
b += circ(400, 170, 40, '#ff3b30', 3) + circ(388, 158, 10, '#ff9a90', 0)
b += txt(580, 180, 'red: stop', 26, '#c0392b', a='start')
# crossing sign (pedestrian crossing): a blue square with a white triangle, no figure
b += rect(90, 140, 140, 140, '#2b6aa8', 4, 10) + poly([(160, 160), (210, 260), (110, 260)], '#ffffff', 3.5) + ''.join(rect(124 + k * 22, 240, 12, 16, INK, 0) for k in range(3)) if False else ''
b += rect(120, 130, 140, 140, '#2b6aa8', 4, 14) + ''.join(rect(136, 154 + k * 28, 108, 14, '#ffffff', 2) for k in range(4)) + rect(176, 270, 28, 150, '#7d8296', 4, 2)
b += txt(190, 470, 'crossing sign', 22) + txt(590, 330, 'a signal we see by light', 21, a='middle').replace('x="590"', 'x="590"') + txt(580, 440, 'light carries the message', 22, a='middle').replace('y="440"', 'y="500"') if False else txt(190, 470, 'crossing sign', 22) + txt(400, 590, 'light carries the message: stop', 22)
put(U, 'spot.2', b + title('A red light says stop'))

# ---- festival string lights
U = 'sci.light.light-carries-messages.L4'
b = pth('M60,170 Q400,330 740,170', 'none', 4)
bulbs = []
cols = ['#e8593b', '#f6c744', '#5fae4a', '#4aa3df']
for k in range(11):
    t = (k + .5) / 11; x = 60 + t * 680; y = 170 + 4 * 80 * t * (1 - t) * 1.0 * 1
    y = 170 + 320 * 0 + 160 * 4 * t * (1 - t) * .5 + 0
    on = k % 3 != 2
    b += ln(x, y, x, y + 14, INK, 3) + elp(round(x), round(y + 36), 14, 22, cols[k % 4] if on else '#c9ced9', 3.5)
    if on: b += circ(round(x), round(y + 36), 34, cols[k % 4], 0, 'fill-opacity=".22"')
b += txt(400, 400, 'lit, lit, dark, lit, lit, dark: a pattern runs along the string', 22) + plain(400, 460, 'on  on  off   on  on  off ...', 24, '#646985')
b += txt(400, 540, 'a pattern of light can carry a message', 22)
put(U, 'spot.4', b + title('Festival lights with a pattern'))

# ---- glass of water, pencil
U = 'sci.light.refraction.L5'
b = pth('M250,160 h300 l-24,330 q-2,20 -22,20 h-208 q-20,0 -22,-20z', '#e8f4ff', 4) + rect(264, 270, 272, 226, WATER, 0, 6, 'fill-opacity=".45"') if False else pth('M250,160 h300 l-24,330 q-2,20 -22,20 h-208 q-20,0 -22,-20z', '#f0f8ff', 4)
b += f'<path d="M263.5,270 h273 l-12,210 q-2,20 -22,20 h-206 q-20,0 -22,-20z" fill="{WATER}" fill-opacity=".5"/>' + ln(262, 270, 538, 270, INK, 2.5)
# pencil above the water straight; below the water: shifted and wider
b += f'<g transform="translate(470 80) rotate(20)">' + rect(0, 0, 18, 190, '#f6c744', 3.5) if False else ''
def pen(x, y, ang, w, L_): return f'<g transform="translate({x} {y}) rotate({ang})">' + rect(-w / 2, 0, w, L_, '#f6c744', 3.5) + poly([(-w / 2, L_), (w / 2, L_), (0, L_ + 28)], '#f3d9b0', 3.5) + poly([(-5, L_ + 18), (5, L_ + 18), (0, L_ + 28)], INK, 1) + rect(-w / 2, -16, w, 16, '#e8798a', 3.5) + '</g>'
import math as _m
b += f'<clipPath id="above"><rect x="0" y="0" width="800" height="270"/></clipPath><clipPath id="below"><rect x="270" y="270" width="260" height="230"/></clipPath>'
b += f'<g clip-path="url(#above)">{pen(400, 100, 18, 22, 300)}</g>'
b += f'<g clip-path="url(#below)">{pen(366, 100, 18, 34, 300)}</g>'
b += pth('M250,160 h300 l-24,330 q-2,20 -22,20 h-208 q-20,0 -22,-20z', 'none', 4)
b += txt(640, 200, 'pencil in air', 22, a='middle') + ln(560, 205, 468, 190, INK, 2) + txt(640, 380, 'looks wider and', 22) + txt(640, 408, 'shifted in water', 22) + ln(560, 385, 520, 360, INK, 2)
b += txt(400, 560, 'it is not really bent or fatter: light bends at the water', 20)
put(U, 'spot.1', b + title('A pencil seen through water'))

# ---- compact disc under a lamp
U = 'sci.light.what-is-light.L5'
b = circ(400, 360, 190, '#e3e6ee', 4) + ''.join(circ(400, 360, r, 'none', 0) for r in ())
cols = ['#e8593b', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3']
import math
for i, c in enumerate(cols):
    a0 = -20 + i * 10
    b += f'<path d="M400,360 L{400+math.cos(math.radians(a0))*186:.0f},{360+math.sin(math.radians(a0))*186:.0f} A186,186 0 0 1 {400+math.cos(math.radians(a0+10))*186:.0f},{360+math.sin(math.radians(a0+10))*186:.0f}Z" fill="{c}" fill-opacity=".6"/>'
    b += f'<path d="M400,360 L{400+math.cos(math.radians(a0+180))*186:.0f},{360+math.sin(math.radians(a0+180))*186:.0f} A186,186 0 0 1 {400+math.cos(math.radians(a0+190))*186:.0f},{360+math.sin(math.radians(a0+190))*186:.0f}Z" fill="{c}" fill-opacity=".6"/>'
b += circ(400, 360, 186, 'none', 4) + circ(400, 360, 50, '#fff6e0', 4) + circ(400, 360, 18, '#e3e6ee', 3)
# lamp
b += rect(380, 60, 40, 14, '#7d8296', 3, 3) + pth('M340,75 h120 l30,60 h-180z', '#f6c744', 4) + ''.join(ln(400 + k * 30, 140, 400 + k * 12, 170, '#f0b400', 4) for k in (-1, 0, 1))
b += txt(560, 110, 'lamp', 22, a='start') + txt(790, 380, 'bands of rainbow', 22, a='end') + txt(790, 408, 'colour on the disc', 22, a='end')
put(U, 'spot.1', b + title('A compact disc under a lamp'))

# ---- compass in a lift
U = 'sci.magnets.compass-and-earth.L5'
b = rect(60, 70, 680, 470, '#e3e6ee', 4, 8) + rect(70, 500, 660, 30, '#9aa0b4', 3, 3)
b += plain(400, 110, 'inside a lift (steel walls and floor)', 24)
b += rect(300, 150, 200, 340, '#2b2f45', 4, 26) + rect(314, 185, 172, 270, '#f4f8ff', 2.5, 6)
b += circ(400, 320, 72, '#ffffff', 4)
for k in range(8): b += ln(400 + math.sin(k * math.pi / 4) * 58, 320 - math.cos(k * math.pi / 4) * 58, 400 + math.sin(k * math.pi / 4) * 68, 320 - math.cos(k * math.pi / 4) * 68, INK, 2.5)
b += poly([(412, 320 - 54), (394, 320 - 4), (418, 320 + 6)], RED, 2.5) + poly([(388, 320 + 54), (394, 320 - 4), (418, 320 + 6)], '#9aa0b4', 2.5) + circ(400, 320, 5, INK, 1)
b += ''.join(pth(f'M{x},{y} q{d*16},8 0,18 q{-d*16},8 0,18', 'none', 4).replace(f'stroke="{INK}"', f'stroke="{WARN}"') for x, y, d in ((270, 280, -1), (530, 280, 1)))
b += txt(400, 580, 'the needle jumps about', 22)
put(U, 'spot.1', b + title('A compass app inside a lift'))

# ---- electricity from magnets table
U = 'sci.magnets.electricity-from-magnets.L4'
b = notebook(70, 90, 660, 440)
tb, c = table(110, 130, [190, 130, 130, 130], 70, 5, None)
b += tb
for i, h in enumerate(('Idea', 'Try 1', 'Try 2', 'Try 3')): b += plain(*c(0, i), h, 22).replace('<text', '<text dy="8"')
for r, nm in enumerate(('idea A', 'idea B', 'idea C', 'idea D'), 1): b += plain(*c(r, 0), nm, 21).replace('<text', '<text dy="8"')
put(U, 'setup.ch1.2', b + title('Each idea down, three tries across'))

# ---- pole with transformer box
U = 'sci.magnets.electricity-from-magnets.L5'
b = rect(60, 520, 680, 30, '#9aa0b4', 4, 3) + rect(380, 70, 26, 450, '#a9906a', 4, 3) + rect(300, 100, 190, 14, '#a9906a', 4, 3)
b += ''.join(circ(x, 98, 7, '#e3e6ee', 3) for x in (315, 393, 475))
b += pth('M60,130 Q200,150 315,98 Q400,140 393,98 M393,98 Q440,150 475,98 Q600,150 740,120', 'none', 2.5) if False else pth('M40,130 Q180,170 315,98', 'none', 3) + pth('M475,98 Q620,170 760,130', 'none', 3)
b += rect(330, 230, 130, 150, '#7d8296', 4, 8) + ''.join(ln(340, 252 + k * 20, 450, 252 + k * 20, '#5b6076', 3) for k in range(6)) + plain(395, 410, '', 20)
b += pth('M393,114 V230', 'none', 3.5) if False else ''
for k, (x, y) in enumerate(((560, 220), (600, 260), (560, 300))):
    b += pth(f'M{x-30},{y} q8,-12 16,0 t16,0 t16,0 t16,0', 'none', 4.5).replace(f'stroke="{INK}"', 'stroke="#e8793b"')
b += txt(395, 450, 'grey transformer box', 22).replace('y="450"', 'y="430"') .replace('x="395"', 'x="560"') + txt(640, 200, 'a low hum', 22, a='middle') + txt(395, 585, 'the box buzzes: wavy lines show the sound', 21)
put(U, 'spot.1', b + title('A pole and a humming box'))

# ---- tokens
U = 'sci.magnets.electricity-from-magnets.L5'
b = rect(110, 190, 580, 40, '#f4f4f0', 4, 4)
for k in range(5): b += rect(110 + k * 116, 190, 116, 40, ['#fff1c2', '#fffdf5'][k % 2], 3, 0)
b += txt(400, 170, 'the strip', 22)
for i, x in enumerate((210, 400, 590)):
    b += circ(x, 380, 62, '#fff1c2', 4) + plain(x, 372, 'black-', 21, w=800) + plain(x, 398, 'out', 21, w=800)
b += txt(400, 500, 'three paper tokens marked blackout', 22) + txt(400, 540, 'one goes on the strip when the lights fail', 20)
b += arrowl([(400, 310), (400, 240)], INK, 4)
put(U, 'setup.g1.2', b + title('Three blackout tokens beside the strip'))

# ---- magnetic clasp
U = 'sci.magnets.poles.L4'
b = pth('M60,230 Q250,420 330,300', 'none', 6) if False else pth('M40,220 Q160,420 330,320', 'none', 6) + pth('M760,220 Q640,420 470,320', 'none', 6)
for x, side in ((330, 'L'), (470, 'R')):
    b += rect(x - 10 if side == 'L' else x - 40, 285, 50, 70, '#f6c744', 4, 8) if False else ''
b += rect(300, 290, 100, 60, '#f6c744', 4, 10) + rect(400, 290, 100, 60, '#e8c85a', 4, 10) + ln(400, 290, 400, 350, INK, 3)
b += rect(342, 305, 14, 30, '#9aa0b4', 2.5, 3) + rect(444, 305, 14, 30, '#9aa0b4', 2.5, 3) + txt(349, 328, 'N', 14, INK).replace('stroke-width', 'stroke-width') if False else ''
b += rect(324, 306, 52, 28, '#9aa0b4', 3, 4) + rect(424, 306, 52, 28, '#9aa0b4', 3, 4) + plain(350, 327, 'N', 20, w=800, col='#c0392b') + plain(450, 327, 'S', 20, w=800, col='#2b6aa8')
b += arrowl([(250, 190), (330, 280)], INK, 4) if False else ''
b += txt(400, 240, 'two small magnets join the clasp', 22) + txt(400, 460, 'unlike poles (N and S) pull together', 21) + txt(150, 400, 'necklace chain', 22) + ln(150, 380, 130, 330, INK, 2)
put(U, 'spot.7', b + title('A magnetic necklace clasp'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

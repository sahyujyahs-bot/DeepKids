"""Code-drawn set-up and 'spot it' pictures (batch h527): single objects, simple tools and set-ups.
python3 app/build/drawings_py/map_h527.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import T, pin, arrowl, thickline, pts, INK, RED, ORG, YEL, PURPLE, BLUE
from map_h480 import (rect, circ, poly, elp, pth, ln, txt, plain, table, notebook, pencil, sun, W, CREAM, WATER, GREY, LGREY,
                      PAPER, SKIN, TICK, CROSS, WARN)
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def title(s): return T(400, 40, s, 't')
def lab(x, y, s, size=20): return txt(x, y, s, size)
def rr(x, y, w, h, fill, r=8, sw=4): return rect(x, y, w, h, fill, sw, r)
def tabletop(y=470, col='#c9a36a'): return rect(0, y, 800, 600 - y, col, 4, 0)
def floor(y=470, col='#d8c39a'): return rect(-10, y, 820, 640 - y, col, 4, 0)
def wall(y=470, col='#f3e6c8'): return rect(-10, 60, 820, y - 60, col, 0, 0)

# ---- where food comes from: rice grains on a tray, score table
U = 'sci.food.where-food-comes-from.L4'
b = tabletop(440, '#d8c39a')
b += poly([(50, 300), (400, 300), (440, 440), (10, 440)], '#b9bdc9', 4) + poly([(75, 318), (385, 318), (410, 420), (40, 420)], '#e4e7ee', 3)
random.seed(4)
for _ in range(24):
    x, y, a = 150 + random.random() * 120, 345 + random.random() * 55, random.random() * 180
    b += elp(x, y, 7, 3.2, '#fffdf0', 1.8, a)
b += f'<g transform="translate(300 330) rotate(-25)">' + elp(0, 0, 24, 14, '#d5dae6', 3.5) + rr(20, -4, 80, 8, '#d5dae6', 4, 3.5) + '</g>'
for x, y in ((290, 380), (320, 362), (255, 395)): b += elp(x, y, 7, 3.2, '#fffdf0', 1.8, 40)
b += lab(215, 470 + 40, 'tray with the spilled rice', 21)
tb, cell = table(470, 150, [150, 150], 56, 5, ['Round', 'Grains'], size=21)
b += tb + plain(545, cell(0, 0)[1] + 7, 'Round', 21) + plain(695, cell(0, 1)[1] + 7, 'Grains', 21)
b += lab(620, 130, 'score table', 22)
put(U, 'setup.ch1.2', b + title('Spilled rice and a score table'))

# ---- balanced forces: bag on a hook
U = 'sci.forces.balanced-forces.L4'
b = wall(600) + rr(300, 70, 200, 14, '#a0693a', 4) 
b += pth('M400,84 L400,140 q0,22 -22,22', 'none', 8, 'style="stroke:#7a7f8e"') + pth('M400,84 L400,140 q0,22 -22,22', 'none', 4, 'style="stroke:#c9ced9"')
b += pth('M345,230 q0,-70 55,-70 q55,0 55,70', 'none', 9) + pth('M345,230 q0,-70 55,-70 q55,0 55,70', 'none', 4, 'style="stroke:#6b7bb3"')
b += rr(310, 230, 180, 210, '#4a6fa5', 26) + rr(310, 230, 180, 85, '#5b82bd', 26) + ln(330, 322, 470, 322, INK, 3) + rr(355, 350, 90, 62, '#3d5c8a', 12, 3.5)
b += circ(400, 262, 9, '#f6c744', 3) 
b += arrowl([(560, 380), (560, 190)], TICK, 9) + arrowl([(640, 230), (640, 420)], RED, 9)
b += lab(560, 165, 'hook pulls up', 22) + lab(640, 455, 'weight pulls down', 22) + lab(400, 530, 'A school bag, not moving', 24)
put(U, 'spot.0', b + title('Spot it: balanced forces'))

# ---- direction and size: cereal box pushed low and high
U = 'sci.forces.direction-and-size.L4'
def cereal(x, y, w=110, h=230):
    return rr(x, y, w, h, '#f6c744', 6) + rr(x + 14, y + 30, w - 28, 80, '#e8593b', 10, 3.5) + circ(x + w / 2, y + 70, 20, '#fff6e0', 3) + ln(x + 14, y + 135, x + w - 14, y + 135, INK, 3) + ln(x + 14, y + 155, x + w - 30, y + 155, INK, 3)
b = tabletop(440)
b += cereal(130, 210) + cereal(500, 210)
b += arrowl([(40, 410), (125, 410)], RED, 10) + arrowl([(410, 250), (495, 250)], RED, 10)
b += lab(160, 500, 'push near the bottom', 23) + lab(520, 500, 'push near the top', 23)
b += lab(185, 190, 'box 1', 21) + lab(555, 190, 'box 2', 21)
put(U, 'setup.a2.2', b + title('Same box, same push, two places'))

# ---- everyday forces: coins and distances table
U = 'sci.forces.everyday-forces.L4'
b = notebook(100, 80, 600, 400)
tb, cell = table(150, 140, [220, 280], 56, 6, ['Coins', 'Distance'], size=22)
b += tb + plain(*(lambda p: (p[0], p[1] + 7))(cell(0, 0)), 'Coins on top', 22) + plain(*(lambda p: (p[0], p[1] + 7))(cell(0, 1)), 'Distance moved', 22)
for r in range(1, 6): b += plain(cell(r, 0)[0], cell(r, 0)[1] + 8, str(r), 24)
b += pencil(560, 520, -20, 100)
b += lab(400, 560, 'coins added one at a time, distance measured', 21)
put(U, 'setup.a4.2', b + title('A table for the coin test'))

# ---- flight: paper plane flying along a room, tape measure beside it
U = 'sci.forces.flight.L5'
def plane(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + poly([(-70, 0), (70, 0), (-70, 30)], '#e9eef8', 4) + poly([(-70, 0), (70, 0), (-52, -26)], '#cfd8ea', 4) + ln(-70, 0, 70, 0, INK, 3) + '</g>'
b = wall(430) + floor(430)
b += pth('M120,330 Q300,260 450,300 T650,330', 'none', 4, 'stroke-dasharray="3 14"') + plane(130, 335, .8, 6) + plane(640, 345, .8, 12)
b += rect(40, 480, 720, 50, '#f6c744', 4, 3)
for i in range(0, 15):
    x = 60 + i * 47.5
    b += ln(x, 480, x, 505 if i % 2 else 515, INK, 3)
    if i % 2 == 0: b += plain(x, 548, str(i // 2), 18)
b += lab(400, 458, 'tape measure along the floor (metres)', 19)
b += arrowl([(130, 420), (640, 420)], INK, 4)
put(U, 'setup.ch1.2', b + title('How far did the plane fly?'))

# ---- four forces: comb over scraps of paper, ruler
U = 'sci.forces.four-forces.L5'
b = tabletop(420)
for x, y, a in ((330, 405, 10), (365, 412, -15), (400, 408, 25)): b += rect(x, y, 22, 14, '#fff', 3, 2).replace('<rect', f'<rect transform="rotate({a} {x} {y})"')
b += rect(362, 372, 22, 14, W, 3, 2) + rect(335, 345, 18, 12, W, 3, 2)
b += '<g transform="translate(290 245) rotate(10)">' + rr(0, 0, 240, 46, '#4aa3df', 8) + ''.join(ln(10 + 11 * k, 46, 10 + 11 * k, 80, INK, 4) for k in range(21)) + '</g>'
b += rr(40, 510, 340, 46, '#f6c744', 4, 4) + ''.join(ln(55 + 15 * k, 510, 55 + 15 * k, 526 if k % 5 else 538, INK, 2.5) for k in range(21))
b += lab(210, 588, 'ruler', 19) + lab(600, 250, 'plastic comb', 23) + lab(600, 370, 'scraps of paper', 22)
put(U, 'spot.5', b + title('Spot it: a comb and paper scraps'))

# ---- simple machines: jar lid half unscrewed
U = 'sci.forces.simple-machines.L4'
b = tabletop(480)
b += rr(260, 250, 280, 240, '#cfe8f2', 30) + rr(310, 215, 180, 45, '#cfe8f2', 6)
for k in range(5): b += pth(f'M310,{225 + 8 * k} q90,{14} 180,0', 'none', 3.5, 'style="opacity:.8"')
b += rr(310, 340, 180, 90, '#e8793b', 14, 3.5) + lab(400, 392, 'jam', 24)
b += '<g transform="translate(400 190) rotate(-6)">' + rr(-100, -34, 200, 50, '#c9ced9', 8) + ''.join(ln(-85 + 14 * k, -28, -85 + 14 * k, 10, '#9aa0b4', 3) for k in range(13)) + '</g>'
b += arrowl([(600, 270), (505, 232)], INK, 4) + lab(655, 285, 'screw thread', 22)
put(U, 'spot.3', b + title('Spot it: a jar lid is a screw'))

# ---- stretching springs: steel tape measure kinked
U = 'sci.forces.stretching-springs.L4'
b = tabletop(430, '#d8c39a')
b += rr(60, 320, 140, 110, '#e8593b', 20) + circ(160, 375, 28, '#c8412a', 3) + rr(190, 360, 18, 30, '#9aa0b4', 4, 3)
b += pth('M205,375 L440,375 C470,375 470,330 500,300 C515,285 535,300 520,320 C505,340 560,392 600,392 L740,392', 'none', 22, 'style="stroke:#1f2440"') + pth('M205,375 L440,375 C470,375 470,330 500,300 C515,285 535,300 520,320 C505,340 560,392 600,392 L740,392', 'none', 15, 'style="stroke:#f6c744"')
for k in range(12): b += ln(235 + 17 * k, 368, 235 + 17 * k, 382, INK, 2.5)
b += arrowl([(520, 230), (505, 285)], INK, 4) + lab(520, 215, 'kink', 24)
b += lab(130, 470, 'steel tape measure', 22)
put(U, 'spot.7', b + title('Spot it: a tape that kinks'))

# ---- DNA: banana cut across
U = 'sci.genetics.dna-and-rna.L4'
b = tabletop(470, '#d8c39a')
b += '<path d="M40,400 C100,500 250,500 330,380 C345,360 370,372 360,392 C290,530 90,540 25,425 C15,405 32,385 40,400Z" fill="#f6d84a" stroke="#1f2440" stroke-width="4" stroke-linejoin="round"/>'
b += circ(590, 300, 150, '#c9a21e', 5) + circ(590, 300, 132, '#fbf3c2', 4)
random.seed(2)
for k in range(9):
    a = k * 0.7; r_ = 0 if k == 0 else 20 + (k % 3) * 8
    b += circ(590 + r_ * math.cos(a), 300 + r_ * math.sin(a), 6, '#3b2a1a', 0)
b += lab(590, 520, 'the banana cut across', 23) + arrowl([(690, 130), (606, 285)], INK, 4) + lab(700, 112, 'small dark dots', 22)
put(U, 'spot.1', b + title('Spot it: dots inside a banana'))

# ---- DNA: string of six beads
U = 'sci.genetics.dna-and-rna.L4'
b = pth('M60,330 C200,290 300,370 420,320 C540,270 640,350 740,310', 'none', 7, 'style="stroke:#7a5a3a"')
cols = ['#e8393b', '#f28c28', '#f6d84a', '#4fae4a', '#4aa3df', '#8a4fb3']
xs = [120, 218, 316, 414, 512, 610]
def sy(x): 
    t = (x - 60) / 680; return 330 + 22 * math.sin(t * 6.1) * (-1)
for i, (x, c) in enumerate(zip(xs, cols)):
    b += circ(x, 330 - 0, 34, c, 4) + circ(x - 11, 316, 8, W, 0, 'opacity=".6"')
b = pth('M40,330 L760,330', 'none', 7, 'style="stroke:#7a5a3a"') + ''.join(circ(x, 330, 34, c, 4) + circ(x - 11, 317, 8, W, 0, 'opacity=".6"') for x, c in zip(xs, cols))
b += lab(400, 440, 'six beads in a row, each a different colour', 24)
put(U, 'setup.a2.2', b + title('A string of six beads'))

# ---- diseases: newspaper folded in half on the floor
U = 'sci.health.how-diseases-spread.L4'
b = floor(60, '#d8c39a')
b += rect(160, 120, 480, 380, W, 4, 2)
for k in range(10): b += ln(185, 160 + 32 * k, 400, 160 + 32 * k, '#9aa0b4', 6) 
for k in range(8): b += ln(420, 175 + 36 * k, 615, 175 + 36 * k, '#9aa0b4', 6)
b += rect(185, 138, 215, 8, INK, 0, 0)
b += ln(400, 105, 400, 515, RED, 4, '14 9')
b += pth('M560,100 C500,50 420,50 340,100', 'none', 6, 'style="stroke:#1f2440"') + poly([(330, 108), (352, 78), (362, 112)], INK, 2)
b += lab(400, 570, 'fold the sheet in half along the dashed line', 23)
put(U, 'setup.a2.0', b + title('Folding the newspaper'))

# ---- sleep: window at dawn, light slanting across a mat
U = 'sci.health.sleep.L4'
b = wall(520, '#f3e6c8') + floor(470, '#d8c39a')
b += poly([(170, 250), (180, 130), (430, 130), (440, 250)], 'none', 0)
b += rect(180, 90, 220, 250, '#ffd89a', 5, 3)
b += f'<defs><linearGradient id="dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb8e8"/><stop offset=".6" stop-color="#ffc58a"/><stop offset="1" stop-color="#ff9a5a"/></linearGradient></defs>'
b += rect(195, 105, 190, 220, 'url(#dw)', 3, 0) + circ(290, 305, 30, '#ffd84a', 0) + rect(195, 290, 190, 35, '#c0a98a', 0, 0)
b += ln(290, 105, 290, 325, INK, 5) + ln(195, 215, 385, 215, INK, 5) + rect(180, 90, 220, 250, 'none', 7, 3) + rect(170, 338, 240, 14, '#c9a36a', 4, 3)
b += poly([(195, 325), (385, 325), (610, 545), (260, 545)], '#fff0a8', 0, 'fill-opacity=".55"')
b += poly([(250, 470), (560, 470), (610, 560), (200, 560)], '#2b9d8f', 4) + ''.join(ln(215 + 25 * k + 0, 560 - 0, 262 + 26 * k, 470, '#6fd0c4', 3) for k in range(14))
b += lab(600, 130, 'light slants in', 23) + arrowl([(560, 145), (430, 220)], INK, 4) + lab(400, 590, 'a sleeping mat on the floor', 22)
put(U, 'spot.5', b + title('Spot it: dawn light on the mat'))

# ---- molecules: beads and water drops
U = 'sci.life-chemistry.molecules-of-life.L5'
b = tabletop(380, '#d8c39a')
for x, c in ((130, '#e8393b'), (230, '#4aa3df'), (330, '#f6d84a'), (430, '#4fae4a')): b += circ(x, 345, 30, c, 4) + circ(x - 10, 333, 7, W, 0, 'opacity=".6"')
for x, y, s in ((560, 400, 1), (630, 430, .8), (690, 395, 1.1), (600, 480, .7), (660, 490, .9)):
    b += f'<g transform="translate({x} {y}) scale({s})"><path d="M0,-28 C20,0 26,10 26,22 A26,26 0 0 1 -26,22 C-26,10 -20,0 0,-28Z" fill="#7fb7e6" stroke="{INK}" stroke-width="3.5"/><ellipse cx="-9" cy="18" rx="5" ry="9" fill="#fff" opacity=".6"/></g>'
b += lab(280, 440, 'single beads on a table', 23) + lab(620, 570, 'tiny water drops', 23)
put(U, 'setup.a1.1', b + title('Beads and drops'))

# ---- colour: sunset over the sea, streetlights
U = 'sci.light.colour.L3'
b = f'<defs><linearGradient id="ss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b4a9a"/><stop offset=".55" stop-color="#f28c4a"/><stop offset="1" stop-color="#ffd27a"/></linearGradient></defs>'
b += rect(-10, 60, 820, 280, 'url(#ss)', 0, 0) + circ(400, 330, 62, '#ffe28a', 0) + rect(-10, 330, 820, 270, '#3a6a9a', 0, 0)
for k, w in enumerate((120, 90, 150, 70, 110)): b += rect(400 - w / 2, 345 + 22 * k, w, 7, '#ffd27a', 0, 3)
b += ln(-10, 330, 810, 330, INK, 4) + rect(-10, 500, 820, 100, '#8a7f6a', 4, 0)
for x in (90, 230, 370, 510, 650, 770):
    b += rect(x - 4, 400, 8, 100, '#3b4a5a', 2.5, 2) + circ(x, 396, 12, '#ffe8a0', 3.5) + ln(x - 12, 396, x + 12, 396, '#f6c744', 2)
b += lab(400, 560, 'sunset over the sea, with a line of streetlights', 23)
put(U, 'spot.6', b + title('Spot it: orange sunset'))

# ---- lasers: puddle with rainbow oil bands
U = 'sci.light.lasers.L4'
b = rect(-10, 60, 820, 540, '#6b6f78', 0, 0)
random.seed(6)
for _ in range(120): b += circ(random.random() * 800, 70 + random.random() * 520, 1.6, '#8a8f99', 0)
b += elp(400, 320, 330, 190, '#46506a', 5)
cols = ['#e8393b', '#f6a02a', '#f6e04a', '#4fae4a', '#4aa3df', '#8a4fb3']
for i, c in enumerate(cols): b += f'<ellipse cx="{360 + 6 * i}" cy="{315 + 3 * i}" rx="{235 - 32 * i}" ry="{120 - 17 * i}" fill="{c}" fill-opacity=".8" transform="rotate({-10 + 4 * i} 400 320)"/>'
b += elp(400, 320, 330, 190, 'none', 5) + lab(400, 565, 'a puddle with a thin film of oil, seen from above', 22)
put(U, 'spot.3', b + title('Spot it: rainbow bands in a puddle'))

# ---- lasers L5: rope with two loops
U = 'sci.light.lasers.L5'
b = rect(60, 220, 18, 200, '#a0693a', 4, 3) + rect(722, 220, 18, 200, '#a0693a', 4, 3)
pa = [(78 + 644 * i / 100, 320 - 90 * math.sin(2 * math.pi * 2 * i / 100 / 2 * 1 * 1)) for i in range(101)]
pa = [(78 + 644 * i / 100, 320 - 90 * math.sin(2 * math.pi * i / 100)) for i in range(101)]
pb = [(x, 640 - y) for x, y in pa]
b += thickline(pb, '#9aa0b4', 5, '10 8') + thickline(pa, '#e8593b', 8)
b += circ(400, 320, 6, INK, 0) + lab(235, 190, 'loop 1', 24) + lab(565, 460, 'loop 2', 24)
b += lab(400, 540, 'a shorter, tighter rope: two loops', 24)
put(U, 'setup.ch1.1', b + title('Two loops on the rope'))

# ---- shadows: card behind an orange
U = 'sci.light.shadows.L4'
b = tabletop(430, '#d8c39a')
b += rr(60, 335, 110, 80, '#c0584a', 6) + poly([(170, 345), (225, 322), (225, 428), (170, 405)], '#e8e4d8', 4) + poly([(180, 362), (214, 349), (214, 401), (180, 388)], '#fff3a8', 3)
b += '<defs><linearGradient id="bm" x1="0" x2="1"><stop offset="0" stop-color="#fff3a8" stop-opacity=".8"/><stop offset="1" stop-color="#fff3a8" stop-opacity=".15"/></linearGradient></defs>'
b += poly([(214, 349), (214, 401), (560, 400), (560, 215)], 'url(#bm)', 0)
b += rr(365, 405, 50, 25, '#c9a36a', 3, 3.5) + circ(390, 370, 36, '#f28c28', 4) + pth('M390,335 q10,-12 20,-8', 'none', 4, 'style="stroke:#3f8a3a"')
b += rect(560, 200, 150, 230, W, 4, 4) + circ(635, 360, 42, '#3b3f50', 0, 'fill-opacity=".85"')
b += lab(115, 465, 'torch', 21) + lab(390, 465, 'orange', 21) + lab(635, 465, 'white card', 21) + lab(635, 262, 'shadow', 21)
put(U, 'setup.a3.1', b + title('A torch, an orange, a white card'))

# ---- magnets: pylon seen from below (three arms each side, a wire from each)
U = 'sci.magnets.electricity-from-magnets.L5'
b = f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb8e8"/><stop offset="1" stop-color="#d9ecf8"/></linearGradient></defs>' + rect(-10, 60, 820, 540, 'url(#sk)', 0, 0)
cx = 400
b += poly([(cx - 30, 95), (cx + 30, 95), (cx + 120, 580), (cx - 120, 580)], 'none', 6)
for y0, y1 in ((95, 170), (170, 260), (260, 370), (370, 490), (490, 580)):
    def hw(y): return 30 + (y - 95) * 90 / 485
    b += ln(cx - hw(y0), y0, cx + hw(y1), y1, INK, 4) + ln(cx + hw(y0), y0, cx - hw(y1), y1, INK, 4) + ln(cx - hw(y1), y1, cx + hw(y1), y1, INK, 5)
for y, L_ in ((130, 150), (200, 220), (270, 290)):
    hwy = 30 + (y - 95) * 90 / 485
    for sd in (-1, 1):
        x0 = cx + sd * hwy; x1 = cx + sd * L_
        b += ln(x0, y, x1, y, INK, 8) + ln(x0, y + 14, x1 - sd * 40, y, INK, 4)
        b += ln(x1, y, x1, y + 30, '#7a7f8e', 5) + circ(x1, y + 36, 6, '#d9dce6', 3)
        b += pth(f'M{x1},{y+42} C{x1 + sd * 60},{y+140} {x1 + sd * 200},{y+190} {x1 + sd * 330},{y+210}', 'none', 3)
b += lab(165, 575, 'a pylon seen from below', 22)
put(U, 'spot.0', b + title('Spot it: a pylon and its wires'))

# ---- magnets: wooden toy train
U = 'sci.magnets.magnets-and-materials.L4'
b = tabletop(400, '#d8c39a') + rect(0, 410, 800, 14, '#8a8f99', 3, 0)
def carriage(x, col):
    return rr(x, 290, 130, 85, col, 8) + ''.join(rr(x + 14 + 38 * k, 305, 30, 28, '#fff6e0', 4, 3) for k in range(3)) + ''.join(circ(x + 30 + 70 * k, 385, 20, '#7a5a3a', 4) + circ(x + 30 + 70 * k, 385, 5, INK, 0) for k in range(2))
def magnet(x, y): return rr(x, y, 36, 16, '#e8393b', 3, 3.5) + rr(x + 22, y, 14, 16, '#d9dce6', 3, 3.5)
b += carriage(40, '#4aa3df') + carriage(200, '#f6c744') + carriage(360, '#4fae4a')
b += rr(520, 250, 100, 125, '#e8593b', 8) + rr(540, 215, 40, 40, '#e8593b', 6) + circ(570, 235, 8, '#fff6e0', 3) + ''.join(circ(545 + 55 * k, 385, 20, '#7a5a3a', 4) + circ(545 + 55 * k, 385, 5, INK, 0) for k in range(2))
for x in (170, 330, 490): b += magnet(x, 345)
b += arrowl([(300, 240), (338, 340)], INK, 4) + lab(300, 225, 'a small magnet joins each pair', 22)
b += lab(400, 480, 'a wooden toy train', 24)
put(U, 'spot.7', b + title('Spot it: magnets join the carriages'))

# ---- viruses: strainer, muslin, tea bag
U = 'sci.microorganisms.viruses.L4'
b = tabletop(430, '#d8c39a')
b += '<path d="M60,330 A100,100 0 0 0 260,330Z" fill="#e4e7ee" stroke="#1f2440" stroke-width="4"/>' + ''.join(ln(75 + 17 * k, 337, 75 + 17 * k, 380 if 3 < k < 9 else 360, '#9aa0b4', 2) for k in range(12)) + ''.join(ln(70, 337 + 20 * k, 250, 337 + 20 * k, '#9aa0b4', 2) for k in range(3)) + rect(50, 322, 220, 16, '#b9bdc9', 4, 6) + rect(260, 324, 110, 12, '#b9bdc9', 4, 6)
b += poly([(430, 330), (620, 320), (640, 430), (420, 430)], '#f3ecd8', 4)
for k in range(1, 12): b += ln(430 + k * 16 - 2, 330 + k * -1 + 0, 422 + k * 18, 430, '#d9cfb0', 1.5)
for k in range(1, 6): b += ln(426 + 0, 330 + k * 17, 636, 328 + k * 17, '#d9cfb0', 1.5)
b += rr(690, 300, 80, 90, '#e9dcc0', 6, 4) + ln(690, 322, 770, 322, '#c9b890', 3) + pth('M730,300 C730,260 690,250 670,230', 'none', 3) + rect(650, 205, 36, 24, '#e8793b', 3, 2)
b += lab(160, 465, 'tea strainer', 21) + lab(530, 465, 'muslin cloth', 21) + lab(730, 465, 'tea bag', 21)
put(U, 'spot.1', b + title('Spot it: three kitchen filters'))

# ---- brain habits: 24 cards cut from a sheet and shuffled
U = 'sci.mind.brain-habits.L5'
b = rect(60, 140, 330, 300, W, 4, 2)
for i in range(1, 6): b += ln(60 + 55 * i, 140, 60 + 55 * i, 440, '#9aa0b4', 3, '8 6')
for j in range(1, 4): b += ln(60, 140 + 75 * j, 390, 140 + 75 * j, '#9aa0b4', 3, '8 6')
b += lab(225, 480, 'a sheet of 6 by 4 = 24 cards', 21) + arrowl([(410, 290), (490, 290)], INK, 6)
random.seed(8)
cl = ['#fff', '#fffdf0', '#f2f7ff']
for i in range(24):
    x, y, a = 600 + random.uniform(-80, 80), 290 + random.uniform(-100, 100), random.uniform(-70, 70)
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">' + rect(-26, -35, 52, 70, cl[i % 3], 3, 4) + '</g>'
b += lab(600, 480, 'cut apart and shuffled in a pile', 21)
put(U, 'setup.g1.0', b + title('Cut 24 cards and shuffle'))

# ---- sense of self: slips of paper and a pencil on a table
U = 'sci.mind.sense-of-self.L4'
b = tabletop(120, '#d8c39a')
random.seed(3)
for i in range(8):
    x, y, a = 130 + (i % 4) * 150 + random.uniform(-12, 12), 220 + (i // 4) * 150 + random.uniform(-10, 10), random.uniform(-9, 9)
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">' + rect(-55, -30, 110, 60, W, 3.5, 2) + ln(-40, -8, 40, -8, '#9aa0b4', 5) + ln(-40, 10, 22, 10, '#9aa0b4', 5) + '</g>'
b += pencil(560, 540, -12, 110) + lab(300, 560, 'small slips of paper, one item on each', 22)
put(U, 'setup.a1.0', b + title('Writing items on slips'))

# ---- motion: kites above rooftops
U = 'sci.motion.kinds-of-motion.L1'
b = f'<defs><linearGradient id="sk2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb4ec"/><stop offset="1" stop-color="#d9f0fb"/></linearGradient></defs>' + rect(-10, 60, 820, 540, 'url(#sk2)', 0, 0)
def kite(x, y, a, col, tail=True):
    g = f'<g transform="translate({x} {y}) rotate({a})">'
    if tail: g += pth('M0,60 C-15,90 15,110 0,140 C-12,165 12,180 0,200', 'none', 3.5)
    g += poly([(0, -55), (38, -5), (0, 60), (-38, -5)], col, 4) + ln(0, -55, 0, 60, INK, 2.5) + ln(-38, -5, 38, -5, INK, 2.5) + '</g>'
    return g
b += kite(160, 170, -15, '#e8393b') + kite(420, 150, 10, '#f6d84a') + kite(650, 210, 0, '#4fae4a', False)
b += pth('M610,175 A62,62 0 0 1 700,175', 'none', 4) + poly([(702, 168), (692, 190), (714, 184)], INK, 2)
b += pth('M692,262 A62,62 0 0 1 606,255', 'none', 4) + poly([(603, 262), (616, 242), (598, 238)], INK, 2)
b += lab(650, 120, 'this kite spins', 22)
for x, w, h, c in ((0, 150, 110, '#c0584a'), (150, 140, 160, '#e8d4a0'), (290, 170, 100, '#d98c7a'), (460, 130, 140, '#e8d4a0'), (590, 120, 90, '#c0584a'), (710, 140, 130, '#e8d4a0')):
    b += poly([(x - 6, 600), (x - 6, 600 - h), (x + w / 2, 600 - h - 36), (x + w + 6, 600 - h), (x + w + 6, 600)], c, 4)
put(U, 'spot.3', b + title('Spot it: kites over the rooftops'))

# ---- swings: brass temple bell hanging from a beam on a rope
U = 'sci.motion.swings-and-pendulums.L4'
b = wall(600, '#f3e6c8') + rect(150, 70, 500, 34, '#7a5a3a', 5, 3) + ''.join(ln(170 + 40 * k, 74, 170 + 40 * k, 100, '#5b4228', 2) for k in range(12))
b += circ(400, 134, 11, '#c9ced9', 3) + rect(396, 140, 8, 80, '#c9a778', 3, 3)
b += '<path d="M335,225 C335,200 465,200 465,225 L505,420 C440,445 360,445 295,420Z" fill="#d9a63a" stroke="#1f2440" stroke-width="5" stroke-linejoin="round"/>'
b += '<path d="M350,235 C345,300 330,360 315,415" fill="none" stroke="#f6e08a" stroke-width="8" stroke-linecap="round"/>'
b += ln(318, 330, 482, 330, '#a37a1e', 5) + ln(305, 378, 495, 378, '#a37a1e', 5)
b += elp(400, 424, 106, 18, '#b8861e', 5) + ln(400, 430, 400, 480, INK, 4) + circ(400, 490, 15, '#a37a1e', 4)
b += pth('M400,495 L400,545', 'none', 5, 'style="stroke:#c9a778"') + lab(400, 580, 'a brass temple bell on a rope', 23)
put(U, 'spot.2', b + title('Spot it: a bell that can swing'))

# ---- landforms: notebook with three lines
U = 'sci.planet-earth.landforms.L4'
b = notebook(130, 90, 540, 360)
for k, w in enumerate(('Height', 'Slope', 'Water')):
    y = 190 + k * 80
    b += plain(240, y, w + ':', 32, w=700) + ln(340, y + 6, 620, y + 6, INK, 3)
b += pencil(560, 520, -15, 110) + lab(340, 505, 'three lines for each landform we look at', 21)
put(U, 'setup.a4.1', b + title('Three lines in the notebook'))

# ---- landforms: groove lined with a plastic strip in sand
U = 'sci.planet-earth.landforms.L5'
b = rect(60, 270, 680, 210, '#b9bdc9', 4, 8) + '<path d="M72,300 L728,300 L728,470 L72,470Z" fill="#e8d29a" stroke="#1f2440" stroke-width="3"/>'
b += '<path d="M72,300 L250,300 C290,300 300,380 400,380 C500,380 510,300 550,300 L728,300 L728,470 L72,470Z" fill="#e8d29a" stroke="#1f2440" stroke-width="4"/>'
b += '<path d="M72,300 L250,300 C290,300 300,380 400,380 C500,380 510,300 550,300 L728,300 L728,310 L550,310 C510,310 500,390 400,390 C300,390 290,310 250,310 L72,310Z" fill="#8fd3f0" fill-opacity=".85" stroke="#1f2440" stroke-width="3"/>'
random.seed(1)
for _ in range(140): b += circ(80 + random.random() * 640, 330 + random.random() * 130, 1.8, '#c9ad6a', 0)
b += arrowl([(400, 190), (400, 290)], INK, 5) + lab(400, 170, 'plastic strip pressed into the groove', 23) + lab(400, 520, 'sand in a tray, cut across', 22)
put(U, 'setup.ch1.1', b + title('A groove lined with plastic'))

# ---- maps: patch of morning sunlight on a wall above a sofa
U = 'sci.planet-earth.maps-and-directions.L3'
b = wall(500, '#f3e6c8') + floor(500, '#d8c39a')
b += poly([(120, 100), (360, 100), (440, 330), (200, 330)], '#fff3a8', 0, 'fill-opacity=".9"')
b += poly([(120, 100), (360, 100), (440, 330), (200, 330)], 'none', 3, 'stroke-dasharray="8 8"')
b += rr(260, 380, 380, 120, '#4a6fa5', 14) + rr(240, 350, 80, 150, '#3d5c8a', 16) + rr(580, 350, 80, 150, '#3d5c8a', 16) + rr(310, 335, 270, 90, '#5b82bd', 14) + rect(270, 500, 20, 24, '#7a5a3a', 3, 2) + rect(610, 500, 20, 24, '#7a5a3a', 3, 2)
b += lab(590, 200, 'bright patch of morning sun', 23) + arrowl([(480, 215), (390, 215)], INK, 4) + lab(450, 570, 'a sofa below the wall', 22)
put(U, 'spot.5', b + title('Spot it: sun on the wall'))

# ---- soil: terracotta pots and clay lamps at a stall
U = 'sci.planet-earth.soil-and-crops.L3'
b = rect(30, 400, 740, 30, '#a0693a', 5, 4) + rect(60, 430, 12, 100, '#7a5a3a', 3, 0) + rect(728, 430, 12, 100, '#7a5a3a', 3, 0)
def pot(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40,-60 L40,-60 L28,0 L-28,0Z" fill="#d9703a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + rect(-46, -76, 92, 18, '#c85f2c', 4, 4) + '</g>'
def diya(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30,-18 C-30,6 30,6 30,-18Z" fill="#d9703a" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><path d="M26,-14 C40,-18 48,-24 52,-28 C46,-12 40,-8 30,-4Z" fill="#d9703a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>'
for x, h in ((110, 3), (230, 2), (350, 3)):
    for k in range(h): b += pot(x, 396 - 52 * k, 1.0)
b += pot(465, 396, .85)
for k in range(4):
    for j in range(4 - k): b += diya(545 + j * 56 - k * 28 + 28, 394 - k * 24, .7)
b += lab(230, 470, 'terracotta pots', 23) + lab(650, 470, 'clay lamps', 23)
put(U, 'spot.3', b + title('Spot it: pots and lamps made of clay'))

# ---- coconut: whole, hairy husk, and cut
U = 'sci.plants.plants-near-me.L1'
b = tabletop(470, '#d8c39a')
b += elp(210, 330, 120, 130, '#8a5a2a', 5)
random.seed(5)
for _ in range(70):
    x, y = 210 + random.uniform(-100, 100), 330 + random.uniform(-110, 110)
    if ((x - 210) / 112) ** 2 + ((y - 330) / 122) ** 2 < 1: b += ln(x, y, x + random.uniform(-14, 14), y + random.uniform(8, 20), '#5b3a18', 2.5)
b += circ(190, 300, 11, '#3b2a1a', 0) + circ(230, 300, 11, '#3b2a1a', 0) + circ(210, 330, 11, '#3b2a1a', 0)
b += circ(590, 340, 130, '#8a5a2a', 5) + circ(590, 340, 100, '#4a3220', 4) + circ(590, 340, 82, '#fffdf0', 3) + circ(590, 340, 44, '#e9f4fa', 3)
b += lab(210, 510, 'whole, with its hairy coat', 22) + lab(590, 510, 'cut open', 22)
put(U, 'spot.3', b + title('Spot it: a coconut'))

# ---- seeds: moong sprouts in a steel bowl
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L1'
b = tabletop(480, '#d8c39a')
random.seed(7)
mound = ''
for _ in range(130):
    x = 400 + random.uniform(-1, 1) * 190
    y = 326 - random.uniform(0, 1) * 70 * math.sqrt(max(0, 1 - ((x - 400) / 200) ** 2)) - 8
    a = random.uniform(0, 6.28); L_ = random.uniform(14, 24)
    mound += pth(f'M{x:.0f},{y:.0f} q{math.cos(a) * L_:.0f},{math.sin(a) * L_ * 0.6:.0f} {math.cos(a + 1) * L_:.0f},{math.sin(a + 1) * L_:.0f}', 'none', 8, '') + pth(f'M{x:.0f},{y:.0f} q{math.cos(a) * L_:.0f},{math.sin(a) * L_ * 0.6:.0f} {math.cos(a + 1) * L_:.0f},{math.sin(a + 1) * L_:.0f}', 'none', 4.5, 'style="stroke:#fffdf0"').replace(f'stroke="{INK}"', 'stroke="#fffdf0"')
    mound += elp(x, y, 12, 8, '#8fcf6a', 2.5, random.uniform(0, 180))
b += mound + '<path d="M180,320 L620,320 C620,430 540,500 400,500 C260,500 180,430 180,320Z" fill="#c9ced9" stroke="#1f2440" stroke-width="5" stroke-linejoin="round"/>' + '<path d="M180,320 Q400,350 620,320" fill="none" stroke="#1f2440" stroke-width="5"/>'
b += lab(400, 560, 'moong beans with short white tails', 23)
put(U, 'spot.1', b + title('Spot it: sprouts in a bowl'))

# ---- mango stone with a red new shoot in soil
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L3'
b = rect(-10, 380, 820, 220, '#8a5a3a', 0, 0) + rect(-10, 380, 820, 14, '#6b4328', 0, 0) + ln(-10, 380, 810, 380, INK, 4)
random.seed(9)
for _ in range(90): b += circ(random.random() * 800, 400 + random.random() * 190, random.uniform(2, 5), random.choice(['#6b4328', '#a07048', '#7a4e30']), 0)
b += '<g transform="translate(300 470) rotate(-12)">' + elp(0, 0, 100, 52, '#e8e0cc', 4.5) + ''.join(ln(-80 + 14 * k, -26, -70 + 14 * k, 26, '#c9b890', 2.5) for k in range(11)) + '</g>'
b += pth('M330,430 C340,360 350,300 360,230', 'none', 12, 'style="stroke:#1f2440"').replace('stroke-width="12"', 'stroke-width="15"') + pth('M330,430 C340,360 350,300 360,230', 'none', 8, 'style="stroke:#c0392b"').replace('stroke="#1f2440"', 'stroke="#c0392b"')
for (x, y, a, c) in ((405, 215, 25, '#c0392b'), (320, 205, -30, '#d9553a'), (395, 280, 40, '#e8793b')):
    b += f'<g transform="translate({x} {y}) rotate({a})">' + elp(0, 0, 44, 18, c, 4) + ln(-40, 0, 40, 0, '#7a2a1a', 2.5) + '</g>'
b += lab(640, 210, 'red new shoot and leaves', 22) + arrowl([(540, 225), (440, 235)], INK, 4) + lab(300, 560, 'the mango stone, half in the soil', 22)
put(U, 'spot.7', b + title('Spot it: a mango stone sprouting'))

# ---- TV with a spiral of cloud
U = 'sci.sky.exploring-space.L5'
b = rect(-10, 60, 820, 540, '#f3e6c8', 0, 0) + rr(100, 100, 600, 400, '#3b3f50', 24) + rr(130, 125, 540, 340, '#1f3a6a', 10)
b += rect(130, 125, 540, 340, 'none', 0, 0)
for k in range(6): b += ln(130, 150 + 55 * k, 670, 150 + 55 * k, '#2a4a80', 1.5)
cx, cy = 400, 295
spiral = []
for i in range(0, 300):
    t = i / 299 * 3.4 * math.pi * 2
    r_ = 8 + t * 5.2
    spiral.append((cx + r_ * math.cos(t) * 1.0, cy + r_ * math.sin(t) * .78))
for arm in (0, 2.094, 4.188):
    ps = []
    for i in range(0, 200):
        t = i / 199 * 1.5 * math.pi * 2; r_ = 14 + t * 13
        ps.append((cx + r_ * math.cos(t + arm), cy + r_ * math.sin(t + arm) * .72))
    b += thickline(ps, '#eef4fb', 16, None, 'opacity=".9"')
b += circ(cx, cy, 15, '#1f3a6a', 0)
b += rr(330, 500, 140, 20, '#3b3f50', 4) + rr(290, 520, 220, 14, '#3b3f50', 4)
b += lab(400, 570, 'a cyclone seen from above, on a weather-news screen', 22)
put(U, 'spot.4', b + title('Spot it: a spiral of cloud on TV'))

# ---- calendar: February with 29th circled
U = 'sci.sky.history-of-astronomy.L4'
b = rr(160, 80, 480, 470, W, 10) + rect(160, 80, 480, 70, '#e8593b', 4, 8) + plain(400, 130, 'February', 38, '#fff', w=700) + circ(210, 80, 9, '#d9dce6', 3) + circ(590, 80, 9, '#d9dce6', 3)
days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
for i, d in enumerate(days): b += plain(200 + i * 67, 185, d, 22, '#6b7080', w=700)
start = 4  # Thursday: 1 February 2024
for n in range(1, 30):
    c, rw = (start + n - 1) % 7, (start + n - 1) // 7
    x, y = 200 + c * 67, 240 + rw * 62
    b += plain(x, y + 8, str(n), 26, w=600)
x, y = 200 + ((start + 28) % 7) * 67, 240 + ((start + 28) // 7) * 62
b += circ(x, y, 27, 'none', 5, f'style="stroke:{RED}"').replace(f'stroke="{INK}"', f'stroke="{RED}"')
b += lab(400, 580, 'February in a leap year: it has a 29th day', 22)
put(U, 'spot.6', b + title('Spot it: the 29th of February'))

# ---- milk drop falling into a plate of water
U = 'sci.sky.moons-asteroids-comets.L5'
b = tabletop(520, '#d8c39a')
b += elp(400, 400, 330, 110, '#fffdf5', 5) + elp(400, 395, 290, 88, '#cfe8f2', 4)
for k, (rx, ry) in enumerate(((50, 15), (95, 29), (140, 43), (185, 57), (230, 71))): b += elp(400, 395, rx, ry, 'none', 3, 0).replace(f'stroke="{INK}"', 'stroke="#fff"')
b += elp(400, 395, 22, 7, '#ffffff', 2)
b += '<g transform="translate(400 215)"><path d="M0,-40 C26,-5 34,12 34,28 A34,34 0 0 1 -34,28 C-34,12 -26,-5 0,-40Z" fill="#ffffff" stroke="#1f2440" stroke-width="4"/></g>'
b += arrowl([(400, 280), (400, 345)], INK, 4)
b += lab(400, 570, 'a milk drop falls into a plate of water', 23) + lab(640, 250, 'ripples spread out', 22) + arrowl([(620, 265), (560, 350)], INK, 4)
put(U, 'spot.2', b + title('Spot it: a drop and its ripples'))

# ---- evaporation: scooter seat with drops
U = 'sci.states.evaporation-and-condensation.L3'
b = rect(-10, 60, 820, 540, '#d9ecf8', 0, 0)
b += '<path d="M90,330 C90,250 260,230 420,250 L700,290 C740,300 740,350 700,360 L130,380 C100,380 90,360 90,330Z" fill="#3b3f50" stroke="#1f2440" stroke-width="5" stroke-linejoin="round"/>'
random.seed(12)
n = 0
while n < 95:
    x, y = random.uniform(130, 700), random.uniform(262, 365)
    if (y > 250 + 0.14 * (x - 420) * (x > 420) + 0) and y < 372 - (x - 130) * 0.03 and x < 720: 
        rr_ = random.uniform(3, 6.5); b += circ(x, y, rr_, '#cfe8f2', 1.5, 'fill-opacity=".8"') + circ(x - rr_ * .3, y - rr_ * .3, rr_ * .25, W, 0); n += 1
b += rect(380, 380, 20, 130, '#9aa0b4', 4, 3) + rr(330, 505, 120, 30, '#3b3f50', 8) + ln(-10, 545, 810, 545, INK, 4)
b += lab(400, 590, 'tiny drops on a scooter seat, early in the morning', 22)
put(U, 'spot.4', b + title('Spot it: dew on a seat'))

# ---- liquids: toothpick with soap touching one drop
U = 'sci.states.liquids-up-close.L5'
b = rr(60, 150, 680, 330, '#dfe9f7', 20) + rr(80, 170, 640, 290, '#eef4fb', 14)
for x in (200, 400, 600): b += f'<g><ellipse cx="{x}" cy="330" rx="46" ry="38" fill="#9ad6f0" fill-opacity=".85" stroke="{INK}" stroke-width="3.5"/><ellipse cx="{x - 14}" cy="318" rx="10" ry="7" fill="#fff" opacity=".7"/></g>'
b += f'<ellipse cx="400" cy="330" rx="86" ry="70" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="8 7"/>'
b += arrowl([(450, 330), (490, 330)], RED, 4) + arrowl([(350, 330), (310, 330)], RED, 4)
b += '<g transform="translate(400 330) rotate(-30)">' + rect(0, -4, 200, 8, '#e8c98a', 3, 3) + rect(-8, -6, 16, 12, W, 2.5, 3) + '</g>'
b += lab(400, 130, 'a dry toothpick with a touch of soap', 22) + lab(400, 530, 'the touched drop spreads out (dashed line); the others stay round', 21)
put(U, 'setup.a3.2', b + title('Soap on one drop'))

# ---- plasma: night sky, blue-white star and red star circled
U = 'sci.states.plasma.L4'
b = rect(-10, 60, 820, 540, '#1f2a5c', 0, 0)
random.seed(21)
for _ in range(110): b += circ(random.uniform(10, 790), random.uniform(75, 590), random.choice([1.5, 2, 2.5, 3]), '#fff6e0', 0)
def star(x, y, r, col, halo):
    return circ(x, y, r * 2.2, halo, 0, 'fill-opacity=".25"') + ''.join(ln(x - r * 2.2 * math.cos(a), y - r * 2.2 * math.sin(a), x + r * 2.2 * math.cos(a), y + r * 2.2 * math.sin(a), col, 2) for a in (0, 1.5708)) + circ(x, y, r, col, 0)
b += star(230, 280, 11, '#cfe6ff', '#8fc3ff') + star(570, 380, 10, '#ff6a4a', '#ff3a1a')
b += circ(230, 280, 48, 'none', 4, 'style="stroke:#f6d84a"').replace(f'stroke="{INK}"', 'stroke="#f6d84a"') + circ(570, 380, 48, 'none', 4).replace(f'stroke="{INK}"', 'stroke="#f6d84a"')
b += plain(230, 215, 'blue-white star', 24, '#fff6e0') + plain(570, 465, 'red star', 24, '#fff6e0')
put(U, 'spot.5', b + title('Spot it: two different stars'))

# ---- light as packet: phone screen zoomed into a dark corner
U = 'sci.the-very-small.light-wave-or-packet.L4'
b = rr(60, 110, 280, 440, '#3b3f50', 34) + rr(78, 150, 244, 360, '#c9d8ee', 6)
b += poly([(78, 380), (230, 300), (322, 340), (322, 510), (78, 510)], '#3a4a6a', 0) + poly([(78, 300), (150, 260), (230, 300), (78, 380)], '#8fb8e8', 0)
b += circ(250, 220, 22, '#f6d84a', 0) + circ(260, 465, 55, 'none', 5, 'stroke-dasharray="8 6"') + circ(200, 130, 5, '#1f2440', 0)
b += ln(296, 428, 440, 275, INK, 4) + ln(300, 500, 445, 400, INK, 4)
b += circ(590, 330, 170, '#111522', 6)
random.seed(4)
for _ in range(420):
    a, r_ = random.uniform(0, 6.28), 160 * math.sqrt(random.random())
    v = random.choice(['#2a3350', '#46506a', '#1a2038', '#5a6890', '#3a2a50', '#2a4a50'])
    b += rect(590 + r_ * math.cos(a) - 7, 330 + r_ * math.sin(a) - 7, 14, 14, v, 0, 0)
b += circ(590, 330, 170, 'none', 6) + lab(590, 545, 'zoomed in: speckles of grain', 22) + lab(200, 580, 'a phone photo taken in the dark', 21)
put(U, 'spot.2', b + title('Spot it: grain in a dark photo'))

# ---- doppler: second spectrum strip, lines slightly nearer the red end
U = 'sci.sound.doppler-and-shock.L5'
grad = '<defs><linearGradient id="sp" x1="0" x2="1"><stop offset="0" stop-color="#6a2fbf"/><stop offset=".2" stop-color="#3a5fe0"/><stop offset=".4" stop-color="#2fb7b7"/><stop offset=".55" stop-color="#4fc04a"/><stop offset=".72" stop-color="#f6e04a"/><stop offset=".86" stop-color="#f28c28"/><stop offset="1" stop-color="#d7263d"/></linearGradient></defs>'
b = grad + txt(400, 130, 'first strip', 24) + rect(80, 150, 640, 110, 'url(#sp)', 4, 0)
for x in (260, 420, 560): b += rect(x - 3, 150, 6, 110, '#1f2440', 0, 0)
b += txt(400, 325, 'second strip: the same lines, slightly nearer the red end', 24) + rect(80, 350, 640, 110, 'url(#sp)', 4, 0)
for x in (260, 420, 560): b += rect(x + 27, 350, 6, 110, '#1f2440', 0, 0) 
b += txt(80, 500, 'violet end', 21, a='start') + txt(720, 500, 'red end', 21, a='end')
put(U, 'setup.a2.2', b + title('Spectrum lines shifted towards red'))

# ---- thinking without brains: thread laid along a winding route, then held against a ruler
U = 'sci.mind.thinking-without-brains.L5'
def bez(p0, p1, p2, p3, n=60):
    return [tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * p1[k] + 3 * (1 - t) * t * t * p2[k] + t ** 3 * p3[k] for k in (0, 1)) for t in (i / n for i in range(n + 1))]
segs = [((60, 230), (150, 120), (230, 330), (320, 220)), ((320, 220), (380, 150), (330, 330), (360, 400))]
poly_pts = bez(*segs[0]) + bez(*segs[1])[1:]
length = sum(math.dist(poly_pts[k], poly_pts[k + 1]) for k in range(len(poly_pts) - 1))
sc = 0.55
ox, oy = 90, 190
route = 'M{:.0f},{:.0f} '.format(ox + 60 * sc, oy + 230 * sc) + ' '.join('C{:.0f},{:.0f} {:.0f},{:.0f} {:.0f},{:.0f}'.format(*[v for p in seg[1:] for v in (ox + p[0] * sc, oy + p[1] * sc)]) for seg in segs)
b = rr(30, 130, 360, 330, '#fffdf5', 10) + pth(route, 'none', 14, 'style="stroke:#d9c27a"')
b += pth(route, 'none', 7, 'style="stroke:#e8393b"').replace('stroke="#1f2440"', 'stroke="#e8393b"') + circ(ox + 60 * sc, oy + 230 * sc, 12, '#4fae4a', 3.5) + circ(ox + 360 * sc, oy + 400 * sc, 12, '#f6c744', 3.5)
b += lab(210, 490, 'the thread laid along the route', 21) + arrowl([(400, 300), (440, 300)], INK, 5)
b += rect(450, 340, 330, 54, '#f6c744', 4, 3) + ''.join(ln(465 + 15 * k, 340, 465 + 15 * k, 358 if k % 5 else 372, INK, 2.5) for k in range(21))
b += pth(f'M465,326 L{465 + length * sc:.0f},326', 'none', 7, 'style="stroke:#e8393b"').replace('stroke="#1f2440"', 'stroke="#e8393b"')
b += lab(615, 440, 'thread pulled straight', 21) + lab(615, 468, 'and held against a ruler', 21)
put(U, 'setup.a2.1', b + title('Measure the route with thread'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

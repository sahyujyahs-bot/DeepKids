"""Code-drawn spot-it and set-up pictures (batch h544): single objects, simple tools and set-ups, diagrams.
python3 app/build/drawings_py/map_h544.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, BLUE, GREEN, W = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#ffffff'
STEEL, STEEL2, WOOD, WOOD2, SKY, CARD = '#c4ccd6', '#9aa5b4', '#c9a36a', '#a77d44', '#bfe3f5', '#f4e6c0'
GOLD, FOIL, BRASS = '#f2c230', '#dfe4ea', '#d9a93a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def _st(sw, s, op): return f'stroke="{s}" stroke-width="{sw}"' if sw else 'stroke="none"' + (f' opacity="{op}"' if op != 1 else '')
def _o(op): return f' opacity="{op}"' if op != 1 else ''
def R(x, y, w, h, f, rx=0, sw=4, s=INK, op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {_st(sw, s, 1)} stroke-linejoin="round"{_o(op)}/>'
def C(x, y, r, f, sw=4, s=INK, op=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {_st(sw, s, 1)}{_o(op)}/>'
def E(x, y, rx, ry, f, sw=4, s=INK, op=1, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {_st(sw, s, 1)}{_o(op)} transform="rotate({rot} {x} {y})"/>'
def P(ps, f, sw=4, s=INK, op=1): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" {_st(sw, s, 1)} stroke-linejoin="round"{_o(op)}/>'
def D(d, f='none', sw=4, s=INK, op=1, dash=None): return f'<path d="{d}" fill="{f}" {_st(sw, s, 1)} stroke-linecap="round" stroke-linejoin="round"{_o(op)}' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def L(x1, y1, x2, y2, sw=4, s=INK, op=1, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round"{_o(op)}' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def AR(x1, y1, x2, y2, col=RED, sw=6):
    a = math.atan2(y2 - y1, x2 - x1); n = 12 + sw * 2
    h = [(x2, y2), (x2 - n * math.cos(a - .5), y2 - n * math.sin(a - .5)), (x2 - n * math.cos(a + .5), y2 - n * math.sin(a + .5))]
    return L(x1, y1, x2 - n * .6 * math.cos(a), y2 - n * .6 * math.sin(a), sw, col) + P(h, col, 2, col)
def T(x, y, s, c='s', a='middle', light=False):
    t = text(x, y, s, c, a)
    return t.replace(f'class="{c}"', f'class="{c}" style="fill:#fff;stroke:#1c2350"') if light else t
def title(s, light=False): return T(400, 40, s, 't', 'middle', light)
def ground(y, col='#d7ebb8'): return R(-5, y, 810, 610 - y, col, 0, 4)
def sky(y=0, h=600, col=SKY): return R(0, y, 800, h, col, 0, 0)
def table(y=430): return R(30, y, 740, 26, WOOD, 6) + R(80, y + 26, 24, 600 - y - 26, WOOD2, 3) + R(696, y + 26, 24, 600 - y - 26, WOOD2, 3)
def marble(x, y, r=14, col=BLUE): return C(x, y, r, col) + C(x - r / 3, y - r / 3, r / 4, W, 0)
def coin(x, y, r=16): return C(x, y, r, '#e3b341') + C(x, y, r * .6, 'none', 2)
def sun(x, y, r=40):
    return ''.join(L(x + (r + 12) * math.cos(a), y + (r + 12) * math.sin(a), x + (r + 28) * math.cos(a), y + (r + 28) * math.sin(a), 5, '#f2a516') for a in [k * math.pi / 6 for k in range(12)]) + C(x, y, r, '#ffd84a')

# ===== gold in a shop window =====
b = R(40, 80, 720, 440, '#fbe9c0', 10) + R(62, 102, 676, 396, '#e9f4fa', 6) + R(62, 410, 676, 88, '#8a2f3a', 0)
for x in (150, 290, 430):
    for j in range(4): b += E(x, 462 - j * 15, 56, 14, 'none', 11, GOLD) + E(x, 462 - j * 15, 56, 14, 'none', 2)
for x in (580, 690):
    d = f'M{x-45},120 C{x-45},330 {x+45},330 {x+45},120'
    b += D(d, 'none', 14, INK) + D(d, 'none', 8, GOLD) + C(x, 292, 14, GOLD) + C(x, 292, 5, '#d98a1a', 2)
b += P([(80, 102), (200, 102), (120, 498), (62, 498), (62, 150)], W, 0, op=.35)
put('sci.chemistry.elements.L2', 'spot.2', b + T(400, 560, 'Gold bangles and necklaces: still shiny', 's') + title('Behind the shop window'))

# ===== aluminium foil beside steel pan =====
b = R(-5, 380, 810, 230, '#e7d5ae', 0)
b += R(70, 270, 250, 110, FOIL, 6) + E(70, 325, 38, 55, '#eef1f5') + E(70, 325, 22, 32, WOOD) + E(70, 325, 9, 13, WOOD2, 3)
b += D('M115,300 C170,290 220,330 316,320', 'none', 4, W) + D('M110,352 C190,366 250,340 316,352', 'none', 2, STEEL2)
b += E(560, 372, 150, 24, STEEL2) + P([(410, 290), (710, 290), (700, 362), (420, 362)], STEEL, 0) + L(410, 290, 420, 362) + L(710, 290, 700, 362) + E(560, 362, 140, 24, STEEL, 0)
b += D('M420,362 C440,392 680,392 700,362', 'none', 4) + E(560, 290, 150, 30, STEEL) + E(560, 292, 128, 20, '#e3e8ee', 3)
b += R(706, 284, 84, 22, STEEL2, 9) + L(432, 316, 432, 344, 4, W)
b += T(195, 440, 'Aluminium foil') + T(560, 440, 'Steel pan') + T(400, 500, 'Two metals in one kitchen', 's')
put('sci.chemistry.elements.L5', 'spot.2', b + title('On the kitchen counter'))

# ===== bar graph =====
b = L(110, 100, 110, 470, 5) + L(110, 470, 740, 470, 5)
for i, (nm, h, col) in enumerate((('Li', 70, '#f6c744'), ('Na', 140, '#f6a244'), ('K', 215, '#f28c28'), ('Rb', 290, '#e8593b'), ('Cs', 360, '#c9303a'))):
    x = 150 + i * 118
    b += R(x, 470 - h, 82, h, col, 4) + T(x + 41, 510, nm, 't')
b += AR(110, 470, 110, 85, INK, 5) + f'<g transform="translate(68 290) rotate(-90)">{T(0, 0, "How fiercely it reacts", "s")}</g>' + T(440, 565, 'Lithium to caesium, down the group', 's')
put('sci.chemistry.elements.L5', 'setup.a2.1', b + title('A second bar graph'))

# ===== two buckets =====
def bucket(x, y, w=100):
    return D(f'M{x-w},{y} C{x-60},{y-100} {x+60},{y-100} {x+w},{y}', 'none', 5) + P([(x - w, y), (x + w, y), (x + w - 20, y + 170), (x - w + 20, y + 170)], '#6fa8dc') + E(x, y, w, 18, '#4f86b8')
b = R(-5, 470, 810, 140, '#d8c9a8', 0) + bucket(210, 300) + bucket(590, 300)
for cx, cy, r in ((150, 292, 28), (205, 282, 34), (260, 292, 28), (178, 258, 28), (235, 256, 28), (205, 228, 24)): b += C(cx, cy, r, W, 3)
b += E(590, 300, 90, 13, '#8d8f96', 3) + E(590, 300, 70, 8, '#a8aab0', 0)
b += T(210, 530, 'Lots of foam') + T(590, 530, 'A grey scum ring') + T(400, 575, 'The same soap in two kinds of water', 's')
put('sci.chemistry.kinds-of-reactions.L5', 'spot.5', b + title('Washing day'))

# ===== street lamps at dusk =====
b = '<defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a7a"/><stop offset=".7" stop-color="#5f6fb5"/><stop offset="1" stop-color="#f0a070"/></linearGradient></defs><rect width="800" height="600" fill="url(#dk)"/>'
b += R(-5, 470, 810, 140, '#4a4d5e', 0) + ''.join(R(x, 530, 70, 10, '#e8e0c8', 3, 0) for x in range(20, 800, 150))
for i, x in enumerate((110, 280, 450, 620)):
    lit = i < 3; s = 1 - i * .1; h = 300 * s
    b += L(x, 470, x, 470 - h, 10) + L(x, 470, x, 470 - h, 4, '#8a90a0') + L(x, 470 - h, x + 42 * s, 470 - h - 8, 8)
    lx, ly = x + 46 * s, 470 - h - 8
    if lit: b += C(lx, ly + 20, 60 * s, '#ffe9a0', 0, op=.3) + C(lx, ly + 20, 34 * s, '#ffe9a0', 0, op=.5)
    b += P([(lx - 22 * s, ly), (lx + 22 * s, ly), (lx + 15 * s, ly + 16 * s), (lx - 15 * s, ly + 16 * s)], '#5a5f70') + E(lx, ly + 18 * s, 13 * s, 6 * s, '#fff3b0' if lit else '#8d93a6', 3)
put('sci.day-night-seasons.day-and-night.L3', 'spot.7', b + T(400, 575, 'Lamps blink on, one after another', 's', 'middle', True) + title('Lights after sunset', True))

# ===== bare streetlight with halo =====
b = '<rect width="800" height="600" fill="#1c2350"/>' + R(-5, 500, 810, 110, '#3d4156', 0)
b += '<defs><radialGradient id="hl"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".9"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient></defs><circle cx="440" cy="150" r="210" fill="url(#hl)"/>'
b += P([(440, 150), (330, 500), (550, 500)], '#ffe9a0', 0, op=.28)
b += L(300, 500, 300, 130, 10) + L(300, 500, 300, 130, 4, '#8a90a0') + L(300, 130, 420, 112, 8) + P([(404, 112), (476, 112), (462, 136), (418, 136)], '#5a5f70') + E(440, 140, 24, 8, '#fff3b0', 3)
for dx in (-90, -45, 0, 45, 90): b += AR(440 + dx * .3, 100, 440 + dx, 100 - 62 + abs(dx) * .35, '#ffe9a0', 4)
b += T(640, 300, 'Light goes up', 's', 'middle', True) + T(640, 335, 'as well as down', 's', 'middle', True) + T(400, 560, 'A bare lamp, no shade over the top', 's', 'middle', True)
put('sci.day-night-seasons.day-and-night.L4', 'spot.4', b)

# ===== flagpole shortest shadow =====
b = sky(0, 420, '#cfeaff') + ground(420, '#cfd8a8') + sun(640, 110, 38)
b += R(390, 130, 12, 320, '#e8e8ee', 3) + R(402, 140, 76, 44, ORG, 3) + C(396, 122, 9, YEL, 3) + R(366, 438, 60, 24, '#b8b0a0', 3)
b += E(425, 474, 44, 8, '#3d4156', 0, op=.5) + L(398, 466, 470, 476, 7, '#3d4156', .5)
b += T(400, 535, 'Midday: the shortest shadow of the day', 's') + T(400, 570, 'The Sun is highest, so the shadow is shortest', 's')
put('sci.day-night-seasons.time-zones.L5', 'spot.1', b + title('Flagpole at noon'))

# ===== door frame with mud line (flood) =====
b = R(-5, 520, 810, 90, '#bfae8c', 0) + R(150, 60, 500, 460, '#8a5a34', 6) + R(190, 100, 420, 420, '#efe3c8', 4)
b += R(190, 400, 420, 120, '#b69a74', 0, 0) + D('M190,400 C230,388 270,412 310,398 C350,386 400,414 450,398 C500,384 550,410 610,396', 'none', 5, '#7a5c3a')
for y in (420, 450, 480, 505): b += D(f'M190,{y} C260,{y-6} 340,{y+6} 420,{y} C500,{y-6} 560,{y+6} 610,{y}', 'none', 2, '#8a6c46', .8)
b += R(190, 100, 420, 420, 'none', 4) + AR(700, 300, 622, 392, RED, 5)
b += T(700, 275, 'Mud line', 's') + T(400, 565, 'A pale line of dried mud, as high as the water rose', 's')
put('sci.ecology.cycles-and-decomposers.L4', 'spot.4', b + title('A door frame after a flood'))

# ===== pressure cooker =====
b = R(-5, 450, 810, 160, '#e7d5ae', 0) + R(130, 440, 540, 22, '#4a4d5e', 6) + R(180, 462, 20, 40, '#4a4d5e', 3) + R(600, 462, 20, 40, '#4a4d5e', 3)
b += P([(270, 290), (530, 290), (545, 440), (255, 440)], STEEL) + E(400, 440, 145, 12, STEEL, 0) + L(255, 440, 545, 440, 4)
b += R(246, 266, 308, 40, STEEL2, 12) + R(170, 360, 86, 26, '#3b3f4e', 10) + R(544, 360, 86, 26, '#3b3f4e', 10)
b += R(388, 242, 24, 28, '#3b3f4e', 4) + R(380, 216, 40, 30, '#5a5f70', 6)
for dx, dy, r in ((-24, -30, 22), (22, -72, 26), (-16, -120, 28)): b += E(400 + dx, 216 + dy, r * 1.2, r * .8, '#f6f6fa', 3, op=.95)
b += T(400, 540, 'Steam hissing out of the whistle', 's')
put('sci.ecology.levels-of-life.L5', 'spot.4', b + title('A pressure cooker'))

# ===== electricity towers =====
b = sky(0, 330, '#cfeaff') + R(-5, 330, 810, 280, '#cfd8a8', 0, 0) + L(0, 330, 800, 330, 4)
b += R(-5, 430, 810, 70, '#6a6d7c', 0, 4) + L(0, 465, 800, 465, 5, '#e8e0c8', dash='30 24')
xs = (130, 440, 750)
for x in xs:
    b += D(f'M{x-40},400 L{x-12},120 L{x+12},120 L{x+40},400', 'none', 8) + L(x - 30, 330, x + 30, 330, 6) + L(x - 22, 250, x + 22, 250, 6) + L(x - 17, 180, x + 17, 180, 6)
    b += D(f'M{x-28},325 L{x+22},250 M{x+28},325 L{x-22},250 M{x-20},245 L{x+16},180 M{x+20},245 L{x-16},180', 'none', 3)
    b += L(x - 70, 140, x + 70, 140, 8) + L(x - 56, 112, x + 56, 112, 6)
for x1, x2 in zip(xs, xs[1:]):
    for dx, y0 in ((-70, 140), (70, 140), (-56, 112), (56, 112)):
        pass
    for a, y0 in ((70, 140), (56, 112)):
        b += D(f'M{x1+a},{y0+16} Q{(x1+x2)/2},{y0+60} {x2-a},{y0+16}', 'none', 3)
for x in xs:
    for dx, y0 in ((-70, 140), (70, 140), (-56, 112), (56, 112)): b += L(x + dx, y0, x + dx, y0 + 16, 5, '#5a8a6a')
b += T(400, 565, 'Steel towers carry power along wires, field to field', 's')
put('sci.electricity.simple-circuits.L3', 'spot.2', b + title('Towers beside a road'))

# ===== dam =====
b = sky(0, 600, '#cfeaff') + sun(680, 100, 34)
b += P([(-5, 240), (160, 300), (230, 360), (230, 610), (-5, 610)], '#7fbf64') + P([(805, 240), (640, 300), (570, 360), (570, 610), (805, 610)], '#6fb056')
b += P([(150, 296), (650, 296), (570, 360), (230, 360)], '#5aa8de') + T(400, 332, 'Lake', 's')
b += P([(230, 360), (570, 360), (600, 520), (200, 520)], '#c8cad2') + L(230, 360, 570, 360, 8, '#a0a4ae')
for xx in (270, 330, 400, 470, 530): b += L(xx, 360, 400 + (xx - 400) * 1.15, 520, 2, '#9aa0ab')
b += L(222, 410, 578, 410, 2, '#9aa0ab') + L(214, 465, 586, 465, 2, '#9aa0ab')
b += R(200, 520, 400, 12, '#a0a4ae', 3) + P([(200, 532), (600, 532), (700, 610), (100, 610)], '#5aa8de', 4)
b += T(400, 572, 'River below', 's') + T(400, 440, 'Dam wall', 's')
b += T(120, 420, 'Green', 's').replace('Green', 'Hill') + T(680, 420, 'Hill', 's')
put('sci.electricity.uses-of-electricity.L2', 'spot.1', b + title('A dam holding back a lake'))

# ===== clothes peg with foil on jaws =====
b = R(-5, 500, 810, 110, '#e7d5ae', 0)
g = D('M-46,-170 L-20,-170 L-6,0 L-4,160 L-32,160 L-30,0Z', WOOD, 5) + D('M46,-170 L20,-170 L6,0 L4,160 L32,160 L30,0Z', WOOD, 5)
g += R(-36, 100, 34, 64, FOIL, 4) + R(2, 100, 34, 64, FOIL, 4) + L(-30, 112, -8, 112, 2, STEEL2) + L(30, 112, 8, 112, 2, STEEL2) + L(-30, 140, -8, 140, 2, STEEL2) + L(30, 140, 8, 140, 2, STEEL2)
g += C(0, -10, 16, STEEL2) + C(0, -10, 6, W, 3) + D('M-14,-14 q-26,-30 -22,-56 M14,-14 q26,-30 22,-56', 'none', 4, STEEL2)
b += f'<g transform="translate(400 305) scale(1.2)">{g}</g>'
b += AR(660, 260, 458, 440, RED, 4) + T(660, 240, 'Foil on each jaw', 's') + T(400, 560, 'A wooden clothes peg, foil wrapped round both jaw ends', 's')
put('sci.electricity.switches.L4', 'setup.a1.0', b + title('A peg switch'))

# ===== box with lid and sprouting seeds =====
b = R(-5, 480, 810, 130, '#e7d5ae', 0)
b += P([(120, 250), (680, 250), (700, 480), (100, 480)], '#c9a36a') + R(110, 190, 580, 60, '#b88e50', 6)
b += P([(130, 480), (670, 480), (680, 440), (120, 440)], '#a77d44', 0, op=0)
b += E(600, 140, 160, 40, '#c9a36a', 4, rot=0) + R(0, 0, 0, 0, 'none', 0)
b = R(-5, 480, 810, 130, '#e7d5ae', 0)
# lid lifted at right, plate with seeds inside shown cut away
b += R(150, 250, 500, 230, '#c9a36a', 6) + R(210, 300, 380, 150, '#4a4030', 4)
b += E(400, 430, 130, 18, '#f4f4f8', 4) + E(400, 420, 118, 12, '#e3e8ee', 0)
for x in range(300, 510, 32):
    b += D(f'M{x},418 q4,-14 -2,-22', 'none', 4, '#7a9a3a') + E(x, 416, 7, 5, '#c9b27a', 3)
b += P([(130, 210), (670, 210), (650, 250), (150, 250)], '#b88e50') + P([(130, 210), (670, 210), (700, 180), (160, 180)], '#d4ad70')
b += T(400, 280, 'Inside is dark', 's', 'middle', True).replace('fill:#fff;stroke:#1c2350', 'fill:#fff;stroke:#4a4030') + T(400, 540, 'A box with a lid, cut open to show the seeds inside', 's')
put('sci.energy.energy-in-living-things.L4', 'setup.ch1.0', b + title('The dark box'))

# ===== cards with coins on balloons =====
def balloon(x, y, col):
    return E(x, y, 70, 88, col) + P([(x - 8, y + 86), (x + 8, y + 86), (x, y + 100)], col, 3) + D(f'M{x},{y+98} q-10,30 6,60 q10,20 -4,50', 'none', 3)
b = R(-5, 520, 810, 90, '#e7d5ae', 0)
for x, n, col in ((210, 1, '#e8593b'), (590, 3, '#4aa3df')):
    b += balloon(x, 250, col) + R(x - 70, 140, 140, 24, CARD, 4)
    ps = [(0, 0)] if n == 1 else [(-34, 0), (34, 0), (0, -26)]
    for dx, dy in ps: b += coin(x + dx, 120 + dy * 0.5 + (0 if n == 1 else 8), 20)
b += T(210, 480, 'One coin') + T(590, 480, 'Three coins') + T(400, 560, 'Each card rests on top of a balloon', 's')
put('sci.energy.engines-and-fridges.L5', 'setup.ch1.1', b + title('Coins on balloons'))

# ===== card channel with marbles and ruler (from above) =====
b = R(-5, 70, 810, 530, '#d9b77e', 0, 0)
b += R(100, 190, 600, 90, CARD, 5) + R(100, 190, 600, 18, '#e0cf9c', 4) + R(100, 262, 600, 18, '#e0cf9c', 4) + R(100, 208, 600, 54, '#fbf3da', 0, 0)
for x in (170, 230, 290): b += marble(x, 235, 17)
b += R(100, 330, 600, 56, '#f0d98a', 4)
for i in range(0, 61):
    x = 100 + i * 10; b += L(x, 330, x, 330 + (30 if i % 10 == 0 else 20 if i % 5 == 0 else 12), 2)
for i in range(0, 7): b += T(100 + i * 100, 378, str(i * 10), 's', 'middle') if False else ''
b += T(400, 460, 'A card channel (folded edges) with three marbles in a row', 's') + T(400, 500, 'and a ruler lying beside it', 's')
put('sci.energy.transfers.L5', 'setup.ch1.0', b + title('Marbles in a channel'))

# ===== phone charging =====
b = R(-5, 70, 810, 540, '#e6dcc8', 0, 0) + R(520, 120, 150, 190, '#f7f3ea', 10) + R(590, 160, 18, 40, '#3b3f4e', 5) + R(560, 160, 18, 40, '#3b3f4e', 5) + R(600, 160, 4, 4, '#3b3f4e', 0)
b = R(-5, 70, 810, 540, '#e6dcc8', 0, 0) + R(470, 110, 190, 180, '#f7f3ea', 12) + R(525, 160, 16, 44, '#3b3f4e', 5) + R(590, 160, 16, 44, '#3b3f4e', 5)
b += R(535, 292, 70, 30, '#3b3f4e', 8) + D('M570,322 C570,380 460,380 400,380', 'none', 8, '#3b3f4e') + D('M570,322 C570,380 460,380 400,380', 'none', 4, W)
b += R(150, 220, 260, 330, '#2d3347', 28) + R(168, 250, 224, 270, '#7fc8ee', 8)
b += R(220, 330, 120, 56, W, 8) + R(340, 346, 10, 24, INK, 3, INK) + R(226, 336, 52, 44, '#5fae4a', 0, 0) 
b += P([(266, 290), (300, 290), (284, 322), (306, 322), (270, 372), (278, 336), (256, 336)], YEL, 3, INK, 0) 
b += T(280, 440, 'half full', 's') + T(400, 585, 'A phone charging: energy stored in its battery', 's')
put('sci.energy.stored-energy.L4', 'spot.5', b + title('Plugged in to charge'))

# ===== box A black, box B white =====
b = sky(0, 400, '#cfeaff') + ground(400, '#e7d5ae') + sun(680, 100, 34)
for x, col, nm in ((100, '#2a2c38', 'A'), (430, '#f4f4f0', 'B')):
    b += R(x, 270, 260, 130, '#c9a36a', 5) + R(x + 22, 284, 216, 108, col, 4) + T(x + 130, 252, 'Box ' + nm, 't')
b += T(230, 440, 'lined with black paper', 's') + T(560, 440, 'lined with white paper', 's')
b += T(400, 520, 'Both boxes stand in the same sunshine', 's') 
put('sci.energy.using-the-sun.L3', 'setup.p1.2', b + title('Two boxes in the Sun'))

# ===== moss near tap =====
b = R(-5, 60, 810, 540, '#dbe8ee', 0, 0)
for y in range(110, 600, 60): b += L(0, y, 800, y, 2, '#b8c8d0')
for x in range(0, 820, 60): b += L(x, 60, x, 600, 2, '#b8c8d0', op=.7)
b += P([(-5, 500), (805, 500), (805, 610), (-5, 610)], '#9aa0ab', 0) + L(0, 500, 800, 500, 4)
b += R(300, 160, 100, 36, '#9aa5b4', 10) + R(330, 190, 44, 78, '#9aa5b4', 8) + R(320, 130, 24, 36, '#e8593b', 5) + P([(360, 268), (380, 268), (386, 296), (354, 296)], '#c4ccd6', 4) 
b += E(366, 360, 14, 20, '#7fc8ee', 3) + P([(366, 322), (354, 358), (378, 358)], '#7fc8ee', 3, INK) 
b = b.replace('', '')
for cx, cy, r in ((250, 480, 40), (300, 470, 46), (360, 478, 40), (420, 476, 36), (470, 482, 30), (230, 440, 26), (280, 420, 30), (340, 426, 28), (400, 430, 26)):
    b += C(cx, cy, r, '#5fae4a', 0)
for cx, cy, r in ((250, 480, 40), (300, 470, 46), (360, 478, 40), (420, 476, 36), (470, 482, 30)): b += C(cx - 8, cy - 8, r * .5, '#7fc95a', 0)
b += E(366, 530, 60, 14, '#7fc8ee', 3) + T(400, 570, 'A damp bathroom corner: moss grows where it stays wet', 's') + T(560, 300, 'Dripping tap', 's')
put('sci.environment.caring.L3', 'spot.1', b + title('A patch of green'))

# ===== brass lamp with smudge =====
b = R(-5, 60, 810, 540, '#efe3c8', 0, 0) + R(-5, 470, 810, 140, WOOD, 0, 4) + R(-5, 470, 810, 16, WOOD2, 0, 0)
b += E(400, 200, 160, 120, '#3b3b44', 0, op=.5) + E(400, 215, 100, 80, '#2b2b32', 0, op=.55) + E(400, 240, 60, 48, '#1b1b20', 0, op=.55)
b += R(330, 460, 140, 14, BRASS, 4) + P([(350, 460), (450, 460), (430, 400), (370, 400)], BRASS) + R(385, 340, 30, 64, BRASS, 5) + E(400, 340, 60, 14, BRASS) + P([(350, 340), (450, 340), (430, 300), (370, 300)], BRASS, 4, INK, 0)
b += R(385, 296, 30, 50, BRASS, 4) + E(400, 290, 40, 12, BRASS) + D('M360,290 C360,320 440,320 440,290', BRASS, 4)
b += D('M400,282 C380,270 390,248 400,240 C410,252 420,270 400,282', ORG, 3) + D('M400,274 C392,266 396,254 400,252 C404,258 408,266 400,274', YEL, 0)
b += T(400, 540, 'Soot from the flame blackens the wall above', 's') + AR(610, 160, 480, 200, RED, 4) + T(640, 140, 'Black smudge', 's')
put('sci.environment.pollution.L3', 'spot.5', b + title('A brass lamp on a shelf'))

# ===== stone tree trunk in fenced park =====
b = sky(0, 400, '#cfeaff') + ground(400, '#9ad07a')
b += E(400, 480, 250, 34, '#6e7a5a', 0, op=.35) + R(150, 400, 500, 100, '#a9a39a', 5) + P([(150, 400), (650, 400), (650, 500), (150, 500)], '#b4aea4', 0)
b += R(150, 400, 500, 100, '#b4aea4', 0, 0) + E(150, 450, 42, 50, '#c4beb4') + E(150, 450, 30, 38, 'none', 2) + E(150, 450, 18, 24, 'none', 2) + E(150, 450, 6, 10, 'none', 2)
b += L(150, 400, 650, 400, 5) + L(150, 500, 650, 500, 5) + E(650, 450, 42, 50, '#a29c92', 4)
b += D('M200,430 C300,420 400,445 520,432 M200,470 C300,480 420,460 560,474', 'none', 2, '#8d877d')
b = b.replace('', '')
for x in range(40, 780, 70): b += R(x - 5, 330, 10, 150, '#4a4d5e', 2, 3) + P([(x - 5, 330), (x + 5, 330), (x, 316)], '#4a4d5e', 2)
b += R(20, 360, 760, 8, '#4a4d5e', 2, 3) + R(20, 430, 760, 8, '#4a4d5e', 2, 3)
b += T(400, 535, 'A tree trunk turned to stone, kept behind a fence', 's') + T(400, 570, 'Its rings can still be seen on the end', 's')
put('sci.evolution.fossils-and-extinction.L5', 'spot.5', b + title('A fossil in the park'))

# ===== grid with one bright square =====
b = ''
n, s, x0, y0 = 10, 42, 190, 100
for i in range(n):
    for j in range(n): b += R(x0 + i * s, y0 + j * s, s, s, '#d8d2c0', 0, 3)
b += R(x0 + (n - 1) * s, y0, s, s, '#e8593b', 0, 4) + R(x0, y0, n * s, n * s, 'none', 0, 6)
b += T(400, 560, '100 squares, only one coloured brightly, in a corner', 's')
put('sci.evolution.fossils-and-extinction.L5', 'setup.a1.2', b + title('One bright square'))

# ===== three sacks of rice =====
b = R(-5, 470, 810, 140, '#e7d5ae', 0)
grains = (('#f4efe0', 22, 7, 0), ('#e0c9a0', 14, 8, 20), ('#b8442f', 18, 6, -15))
import random
for x, (col, rx, ry, rot), nm in ((150, grains[0], 'Rice'), (400, grains[1], 'Rice'), (650, grains[2], 'Rice')):
    b += P([(x - 100, 230), (x + 100, 230), (x + 110, 470), (x - 110, 470)], '#c9a36a') + P([(x - 100, 230), (x + 100, 230), (x + 80, 190), (x - 80, 190)], '#b88e50', 0, op=0)
    b += E(x, 250, 100, 26, '#7a5c3a') + E(x, 254, 90, 18, col, 3)
    rn = random.Random(x)
    for _ in range(30): b += E(x - 80 + rn.random() * 160, 246 + rn.random() * 14, 7, 3, col, 1.5, rot=rn.random() * 180)
    b += E(x, 330, 40, 40, 'none', 0, op=0) + D(f'M{x-100},230 C{x-80},260 {x-100},290 {x-110},470', 'none', 0)
    b += T(x, 515, nm, 's')
b += T(400, 570, 'Three sacks, three kinds of rice', 's')
put('sci.evolution.inheritance.L4', 'spot.5', b + title('Open sacks of rice'))

# ===== beads bowl, die, notebook =====
b = '<g transform="translate(0 -90)">' + table(450)
b += R(480, 330, 190, 118, W, 4) + R(480, 330, 24, 118, '#e8593b', 0, 4) + L(520, 360, 650, 360, 2, '#9aa5b4') + L(520, 385, 650, 385, 2, '#9aa5b4') + L(520, 410, 650, 410, 2, '#9aa5b4')
b += R(700, 405, 40, 40, W, 6) + ''.join(C(700 + 8 + (dx * 12), 405 + 8 + (dy * 12), 3, INK, 0) for dx, dy in ((0, 0), (1, 1), (2, 2))) if False else ''
b += R(300 + 130, 0, 0, 0, 'none', 0, 0) if False else ''
b += P([(120, 330), (380, 330), (360, 448), (140, 448)], '#e8e0d0') + E(250, 330, 130, 24, '#d8cfbe') + E(250, 334, 118, 17, '#6a5a44', 2)
import random as rd
r = rd.Random(4); pale = {3, 9, 14, 20, 25, 28, 31, 36}
k = 0
for row in range(5):
    for col in range(8):
        k += 1
        x = 160 + col * 24 + (row % 2) * 10; y = 326 + row * 3.6 + (col % 3) * 2 - 6 if False else 324 + row * 4 + (col % 2) * 3
        b += C(x, y, 7, '#f1ead8' if k in pale else '#3a2f2a', 1.5)
b += R(700, 410, 40, 40, W, 6) + C(712, 422, 4, INK, 0) + C(728, 438, 4, INK, 0) + C(720, 430, 4, INK, 0) + C(712, 438, 4, INK, 0) + C(728, 422, 4, INK, 0)
b += T(250, 300, '32 dark + 8 pale', 's') if False else T(250, 290, 'Bowl: 32 dark, 8 pale', 's')
b += T(575, 310, 'Notebook', 's') + T(720, 395, 'Die', 's') + T(400, 580+90, 'A bowl of 40 beads, a die and a notebook', 's')
b += '</g>'
put('sci.evolution.natural-selection.L4', 'setup.a3.0', b + title('Beads for the game'))

# ===== sweets counter with net cover =====
b = R(-5, 470, 810, 140, '#e7d5ae', 0) + R(60, 220, 680, 260, '#e9f4fa', 6) + R(60, 400, 680, 80, '#9b6a3a', 4)
b += R(60, 220, 680, 14, '#c4ccd6', 4) + P([(60, 220), (110, 150), (690, 150), (740, 220)], '#e9f4fa', 4, INK, .6)
cols = ['#e8593b', '#f6c744', '#f28c28', '#8a4fb3', '#5fae4a', '#f2a6c0']
for x, c in zip((90, 240, 390), (cols[0], cols[1], cols[2])):
    b += E(x + 60, 395, 80, 14, '#b8bcc6') + P([(x - 10, 395), (x + 130, 395), (x + 125, 405), (x - 5, 405)], '#8d93a6', 3)
    for k in range(12): b += C(x + 8 + (k % 6) * 22, 378 - (k // 6) * 18, 10, c, 3)
b += D('M120,395 C120,300 240,280 240,395', 'none', 0)
# net over the open tray (right)
b += E(640, 395, 70, 12, '#b8bcc6') + ''.join(C(590 + (k % 5) * 25, 380 - (k // 5) * 18, 10, cols[3 + k % 2], 3) for k in range(10))
b += D('M575,400 C575,310 705,310 705,400', 'none', 3, '#6a7080', op=.9)
for k in range(-4, 5): b += D(f'M{640+k*14},{400-abs(k)*3} C{640+k*12},330 {640+k*10},330 {640+k*8},{323}', 'none', 1.5, '#6a7080', .7)
for k in range(1, 5): b += D(f'M{585+k*0},{400-k*16} C610,{340-k*2+16*k*0} 670,{340-k*2} 698,{400-k*16}', 'none', 1.5, '#6a7080', .7)
b += AR(690, 270, 650, 330, RED, 4) + T(690, 255, 'Fine net cover', 's') + T(400, 540, 'A glass counter of sweets, one open tray under a net', 's')
put('sci.food.food-safety.L3', 'spot.0', b + title('At the sweet shop'))

# ===== ORS packets on shelf =====
b = R(-5, 60, 810, 540, '#efe3c8', 0, 0) + R(60, 380, 680, 22, WOOD, 6) + R(60, 402, 680, 14, WOOD2, 3, 3)
b += R(60, 200, 680, 14, WOOD, 4) + R(60, 214, 680, 12, WOOD2, 2, 3) + R(40, 80, 14, 520, WOOD2, 3) + R(746, 80, 14, 520, WOOD2, 3)
for i in range(7):
    x = 100 + i * 90
    b += R(x, 270, 64, 110, ORG, 4) + L(x + 4, 276, x + 60, 276, 3, '#c8641a') + L(x + 4, 374, x + 60, 374, 3, '#c8641a') + T(x + 32, 336, 'ORS', 's')
b += T(400, 460, 'Small orange packets of ORS in a row', 's') + T(400, 500, 'Oral rehydration salts, mixed into clean water', 's')
put('sci.food.food-through-life.L1', 'spot.5', b + title('At the chemist shop'))

# ===== iodised salt packet =====
b = R(-5, 470, 810, 140, '#e7d5ae', 0)
b += P([(250, 80), (550, 80), (570, 470), (230, 470)], '#f6f6fa') + R(250, 70, 300, 22, '#dfe4ea', 4) + P([(250, 80), (550, 80), (570, 470), (230, 470)], 'none', 5)
b += R(236, 130, 328, 70, BLUE, 0, 3) + T(400, 180, 'SALT', 't')
b = b.replace('class="t" x="400" y="180"', 'class="t" style="fill:#fff;stroke:#1f2440;font-size:44px" x="400" y="180"')
b += T(400, 290, 'iodised', 't')
b += C(400, 380, 44, '#2f6fb5', 4) + f'<text x="400" y="394" text-anchor="middle" style="font:700 42px sans-serif;fill:#fff">+F</text>'
b += T(400, 520, 'A packet of iodised salt with the blue +F sign', 's') + T(400, 560, 'The +F sign means the food is fortified', 's')
put('sci.food.is-my-food-pure.L5', 'spot.6', b + title('On the packet'))

# ===== ragi mudde and saaru =====
b = R(-5, 420, 810, 300, '#e7d5ae', 0)
b += E(280, 440, 220, 52, STEEL, 4) + E(280, 430, 196, 40, '#e3e8ee', 3)
b += C(280, 380, 82, '#6a4a3a', 4) + C(255, 350, 24, '#7e5c4a', 0, op=.7) + D('M215,360 C240,330 300,330 330,370', 'none', 3, '#4a3328', .8)
b += P([(520, 400), (700, 400), (680, 480), (540, 480)], '#e8e0d0', 4) + E(610, 400, 90, 16, '#d8cfbe') + E(610, 404, 78, 10, '#c9761a', 3)
b += E(610, 484, 70, 8, '#b8bcc6', 0, op=.5) + C(580, 402, 3, '#5fae4a', 0) + C(630, 405, 3, '#5fae4a', 0) + C(610, 400, 3, '#e8593b', 0)
b += T(280, 520, 'Ragi mudde, a round ball') + T(610, 520, 'Saaru') + T(400, 575, 'Ragi mudde on a steel plate with a bowl of saaru', 's')
put('sci.food.nutrients.L3', 'spot.4', '<g transform="translate(0 -110)">' + b + '</g>' + title('A Karnataka meal'))

# ===== eight numbered claim slips =====
b = table(400) 
for i in range(8):
    x = 70 + i * 86
    b += R(x, 270, 70, 120, W, 4) + T(x + 35, 345, str(i + 1), 't') + L(x + 10, 292, x + 60, 292, 3, '#9aa5b4') + L(x + 10, 304, x + 60, 304, 3, '#9aa5b4')
b += T(400, 500, 'Eight numbered slips of paper, one claim on each', 's') + T(400, 545, 'laid in a row on the table', 's')
put('sci.electricity.static-and-charge.L5', 'setup.a3.1', b + title('Claim slips'))

# ===== rocket launch =====
b = sky(0, 470, '#6fa6dc') + R(-5, 470, 810, 140, '#e7d5ae', 0) + R(-5, 470, 810, 4, INK, 0, 0)
b += P([(-5, 440), (800, 440), (805, 470), (-5, 470)], '#5aa8de', 0, op=0) + R(-5, 440, 810, 30, '#3f8fcf', 0, 0) + L(0, 440, 800, 440, 4)
b += E(260, 380, 60, 8, W, 0, op=.0)
# pad and tower
b += R(160, 440, 360, 30, '#8d93a6', 4) + R(150, 200, 22, 240, '#b9bcc4', 4) + L(172, 240, 240, 240, 4) + L(172, 320, 240, 320, 4)
# flame
b += '<g transform="translate(0 -50)">' + P([(340, 410), (400, 410), (370, 600)], '#f28c28', 4) + P([(352, 410), (388, 410), (370, 520)], YEL, 0)
b += E(260, 470, 40, 10, W, 0, op=0)
for dx in (-120, -50, 50, 120): b += C(370 + dx, 470, 34, W, 4, op=1) if False else ''
# rocket
b += P([(340, 410), (400, 410), (398, 190), (370, 120), (342, 190)], '#f6f6fa') + P([(370, 120), (342, 190), (398, 190)], RED) + C(370, 240, 16, SKY, 4)
b += P([(342, 360), (310, 420), (342, 410)], RED) + P([(398, 360), (430, 420), (398, 410)], RED) + '</g>'
b += T(610, 300, 'Rising on a column of fire', 's') + T(610, 335, 'from a launch pad by the sea', 's')
for cx, cy, r in ((300, 470, 30), (440, 470, 30), (250, 490, 26)): b += C(cx, cy, r, W, 3)
b += T(400, 580, 'The sea is just beyond the pad', 's')
put('sci.gravity.falling.L3', 'spot.7', b + title('A rocket leaves the ground'))

# ===== cricket ball arc =====
b = sky(0, 430, '#cfeaff') + ground(430, '#9ad07a') + sun(110, 100, 34)
b += D('M120,425 C220,120 520,120 640,425', 'none', 5, INK, 1, '4 14')
for t in (.0, .25, .5, .75, 1):
    pass
b += C(120, 425, 18, RED, 4) + D('M107,418 q13,-9 26,0 M107,432 q13,9 26,0', 'none', 2, W) + C(640, 425, 18, RED, 4) + D('M627,418 q13,-9 26,0 M627,432 q13,9 26,0', 'none', 2, W)
b += C(380, 160, 22, RED, 4) + D('M362,150 q18,-10 36,0 M362,170 q18,10 36,0', 'none', 2.5, W)
b += T(400, 500, 'A cricket ball curves up, then down', 's') + T(400, 540, 'Dotted line: the path through the air', 's')
put('sci.gravity.orbits.L4', 'spot.3', b + title('A ball thrown across the ground'))

# ===== tuning fork ripples =====
b = '<rect x="0" y="60" width="800" height="540" fill="#efe3c8"/>'
for k, r in enumerate((90, 140, 190, 240)): b += D(f'M{400-r*.9},{240-r*.45} A{r},{r} 0 0 1 {400-r*.9},{240+r*.45}', 'none', 4, BLUE, 1 - k * .15) + D(f'M{400+r*.9},{240-r*.45} A{r},{r} 0 0 0 {400+r*.9},{240+r*.45}', 'none', 4, BLUE, 1 - k * .15)
b += P([(372, 80), (388, 80), (392, 270), (408, 270), (412, 80), (428, 80), (424, 290), (376, 290)], STEEL, 0, op=0)
b += D('M378,90 L378,270 Q378,300 400,300 Q422,300 422,270 L422,90', 'none', 22, INK) + D('M378,90 L378,270 Q378,300 400,300 Q422,300 422,270 L422,90', 'none', 14, STEEL)
b += R(392, 296, 16, 120, STEEL, 4) + C(400, 424, 10, STEEL2, 4)
b += T(400, 500, 'A struck tuning fork: its prongs shake', 's') + T(400, 540, 'and the shaking spreads through the air as ripples', 's')
put('sci.forces.stretching-springs.L4', 'spot.4', b + title('A tuning fork humming'))

# ===== card through water: flat vs edge-first =====
def tub(x):
    return P([(x - 150, 250), (x + 150, 250), (x + 125, 470), (x - 125, 470)], '#e9f4fa', 5, INK, .5) + P([(x - 142, 320), (x + 142, 320), (x + 125, 470), (x - 125, 470)], '#6fb6e6', 0, op=.8) + L(x - 142, 320, x + 142, 320, 3, '#3f8fcf')
b = R(-5, 70, 810, 540, '#efe3c8', 0, 0)
b += tub(200) + tub(600)
b += R(100, 340, 200, 10, CARD, 4) + AR(200, 180, 200, 330, RED, 6)
b += R(595, 280, 10, 150, CARD, 4) + AR(600, 180, 600, 270, RED, 6)
b += T(200, 520, 'Card flat') + T(600, 520, 'Card edge-first') + T(400, 570, 'The same stiff card, pushed down through the water', 's')
put('sci.forces.air-water-resistance.L4', 'setup.a2.2', b + title('Pushing a card through water'))

# ===== marble in bowl, marble on upturned bowl =====
b = R(-5, 470, 810, 140, '#e7d5ae', 0) + L(0, 470, 800, 470, 4)
b += D('M80,330 C80,470 330,470 330,330Z', STEEL) + R(65, 322, 280, 16, STEEL2, 6) + marble(205, 438, 22, BLUE)
b += D('M470,470 C470,330 720,330 720,470Z', STEEL) + R(455, 462, 280, 12, STEEL2, 6) + marble(595, 310, 22, BLUE)
b += T(205, 520, 'Marble in a steel bowl') + T(595, 520, 'Marble on an upturned bowl') + T(400, 575, 'Nudge each one a little: what does it do?', 's')
put('sci.forces.balanced-forces.L4', 'setup.a4.1', b + title('Two bowls, two marbles'))

# ===== folded rock layers in a road cut =====
b = sky(0, 160, '#cfeaff') + R(-5, 160, 810, 330, '#c9a36a', 0, 0)
cols = ['#d9b47a', '#b9855a', '#e3c48e', '#a67048', '#cfa06a', '#c4936a']
for k, c in enumerate(cols):
    y = 210 + k * 46
    b += D(f'M-5,{y} C120,{y-70} 220,{y+70} 340,{y} C450,{y-70} 560,{y+70} 690,{y} C760,{y-30} 800,{y-10} 805,{y-20} L805,{y+46} C760,{y+26} 700,{y+46} 690,{y+46} C560,{y+116} 450,{y-24} 340,{y+46} C220,{y+116} 120,{y-24} -5,{y+46}Z', c, 3)
b += P([(-5, 160), (805, 160), (805, 200), (-5, 200)], '#7fbf64', 0, op=0) + R(-5, 150, 810, 18, '#7fbf64', 0, 4)
b += R(-5, 490, 810, 120, '#6a6d7c', 0, 4) + L(0, 545, 800, 545, 5, '#e8e0c8', dash='36 26')
b += T(400, 585, 'A road cut through a hill: the rock layers are folded in curves', 's') + T(400, 112, 'Layers bent like a wave', 's')
put('sci.forces.changing-motion.L3', 'spot.6', b + title('Folded rock beside the road'))

# ===== boat and river arrows =====
b = R(-5, 70, 810, 530, '#bfe3f5', 0, 0) + R(-5, 70, 810, 40, '#9ad07a', 0, 4) + R(-5, 560, 810, 50, '#9ad07a', 0, 4)
sx, sy = 170, 500
b += AR(sx, sy, sx, 180, ORG, 7) + AR(sx, sy, 560, sy, BLUE, 7) + AR(sx, sy, 560, 180, RED, 7)
b += C(sx, sy, 12, INK, 3) + P([(sx - 24, sy - 130), (sx + 24, sy - 130), (sx + 14, sy - 100), (sx - 14, sy - 100)], '#c9a36a', 4, INK, 0)
b += T(sx - 6, sy + 44, 'Start', 's', 'end') + T(sx + 16, 250, 'Boat: straight across', 's', 'start') + T(360, sy + 38, 'River: carries it sideways', 's') + T(520, 330, 'Result', 's', 'start')
put('sci.forces.direction-and-size.L5', 'setup.a2.1', b + title('Two pushes, one path'))

# ===== ruler beside string =====
b = R(-5, 70, 810, 540, '#efe3c8', 0, 0) + R(250, 80, 300, 16, WOOD, 4) + L(400, 96, 400, 470, 5) + C(400, 485, 20, '#7a8090', 4)
b += R(440, 100, 60, 440, '#f0d98a', 4) + R(440, 100, 60, 104, '#f6c744', 0, 0)
for i in range(0, 41):
    y = 100 + i * 10.4; b += L(440, y, 440 + (30 if i % 10 == 0 else 22 if i % 5 == 0 else 14), y, 2)
b += L(430, 204, 510, 204, 3, RED, dash='6 5') + T(530, 210, '1 cm', 's', 'start') + T(530, 108, '0', 's', 'start')
b += T(200, 300, 'String', 's') + L(246, 296, 392, 296, 2) + T(400, 575, 'A ruler held next to the string, first centimetre marked', 's')
put('sci.forces.four-forces.L4', 'setup.a4.1', b + title('Measuring the string'))

# ===== carton with coins on tilted tray =====
b = R(-5, 500, 810, 110, '#e7d5ae', 0) + R(-5, 500, 810, 4, INK, 0, 0)
g = R(-250, -20, 500, 20, '#b9c2cc', 5) + R(-90, -120, 180, 100, '#e8c98a', 5) + R(-90, -120, 180, 100, 'none', 0)
g += ''.join(coin(-60 + i * 30, -134, 14) for i in range(5)) + L(-90, -95, 90, -95, 2, '#a98a52')
b += f'<g transform="translate(400 380) rotate(-14)">{g}</g>' + R(120, 440, 40, 60, STEEL2, 4, INK, 0)
b += AR(560, 220, 560, 330, RED, 0).replace('', '') if False else ''
b += T(400, 560, 'A carton with five coins taped on top, on the tilted tray', 's')
put('sci.forces.normal-force.L5', 'setup.a2.2', b + title('Heavier carton on a slope'))

# ===== scissors cutting a paper strip =====
b = table(430)
seg = ['#f6c744', '#e8593b', '#4aa3df', '#5fae4a', '#8a4fb3', '#f28c28', '#f2a6c0', '#9ad07a']
for i, c in enumerate(seg): b += R(70 + i * 80, 350, 80, 60, c, 0, 4)
b += L(310 + 0, 330, 310, 430, 0)
b += L(390, 330, 390, 430, 3, INK, dash='7 6')
sc = L(0, 0, -34, 100, 12, '#7a8090') + L(0, 0, 34, 100, 12, '#7a8090') + L(0, 0, -34, 100, 6, STEEL) + L(0, 0, 34, 100, 6, STEEL) + L(0, 0, 40, -90, 10, RED) + L(0, 0, -40, -90, 10, RED) + C(0, 0, 8, STEEL2, 3)
sc += C(50, -112, 26, 'none', 10, RED) + C(-50, -112, 26, 'none', 10, RED)
b += f'<g transform="translate(390 250)">{sc}</g>'
b += T(400, 520, 'Cut at the dashed line, the matching place', 's')
put('sci.frontiers.gene-editing.L4', 'setup.a3.1', b + title('Cutting the strip'))

# ===== ruler beside a sprout =====
b = R(-5, 70, 810, 540, '#efe3c8', 0, 0) + R(60, 450, 360, 20, WOOD, 4) 
b += R(110, 400, 130, 50, '#b9855a', 5) + R(120, 390, 110, 16, '#6a4a2a', 4)
b += D('M175,392 C175,330 180,280 176,250', 'none', 10, GREEN) + D('M175,392 C175,330 180,280 176,250', 'none', 4, '#3f8a3a')
b += E(150, 262, 28, 14, GREEN, 4, rot=-25) + E(204, 246, 28, 14, GREEN, 4, rot=20)
b += R(290, 120, 54, 340, '#f0d98a', 4)
for i in range(0, 34):
    y = 460 - i * 10; b += L(344, y, 344 - (24 if i % 10 == 0 else 16 if i % 5 == 0 else 10), y, 2)
for k in (0, 1, 2, 3): b += T(260, 458 - k * 100, str(k * 10), 's', 'end') if False else ''
b += R(470, 160, 270, 200, W, 4) + L(470, 220, 740, 220, 3) + L(470, 290, 740, 290, 3) + L(605, 160, 605, 360, 3)
b += T(538, 200, 'Day', 's') + T(672, 200, 'Length', 's') + T(538, 262, '1', 's') + T(538, 332, '2', 's')
b += T(400, 520, 'A ruler beside the sprout; the length goes in the table', 's')
put('sci.genetics.mutations.L5', 'setup.p1.2', b + title('Measuring a sprout'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

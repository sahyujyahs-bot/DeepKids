"""Code-drawn set-up pictures and 'Spot it around you' pictures (batch h617), flat house look: bold dark outline, flat colour.
python3 app/build/drawings_py/map_h617.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py. No people, no lifelike animals: only objects, tools, plans and diagrams."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap

INK, CREAM, W = '#1f2440', '#fff6e0', '#ffffff'
RED, ORG, YEL, GREEN, BLUE, PURPLE = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
WATER, TERRA, WOOD, STEEL, SOIL, SKY, PAPER = '#bfe3f5', '#c9704a', '#c9a36a', '#c4ccd6', '#8a5a3a', '#d6eefa', '#fffdf3'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def P(*a): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in a)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def PG(ps, f, sw=4, extra=''): return f'<polygon points="{P(*ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def PL(ps, col=INK, w=4, dash=None): return f'<polyline points="{P(*ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def LN(x1, y1, x2, y2, col=INK, w=4, dash=None): return PL([(x1, y1), (x2, y2)], col, w, dash)
def PA(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def T(x, y, s, c='s', a='middle', extra=''): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" {extra}>{s}</text>'
def title(s): return T(400, 44, s, 't')
def arrow(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 11 + w * 2
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return LN(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{P(*h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def drop(x, y, s=1, f='#4aa3df'):
    return f'<path d="M{x},{y - 14 * s} C{x + 9 * s},{y - 2 * s} {x + 9 * s},{y + 10 * s} {x},{y + 10 * s} C{x - 9 * s},{y + 10 * s} {x - 9 * s},{y - 2 * s} {x},{y - 14 * s}Z" fill="{f}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
def leaf(x, y, rx, ry, rot, f=GREEN): return E(x, y, rx, ry, f, 3.5, rot)
def sprout(x, y, s=1, f=GREEN):
    return PL([(x, y), (x, y - 26 * s)], INK, 4) + leaf(x - 11 * s, y - 28 * s, 12 * s, 6 * s, -25, f) + leaf(x + 11 * s, y - 28 * s, 12 * s, 6 * s, 25, f)
def sun(x, y, r=28):
    rays = ''.join(LN(x + math.cos(k * math.pi / 4) * (r + 8), y + math.sin(k * math.pi / 4) * (r + 8), x + math.cos(k * math.pi / 4) * (r + 22), y + math.sin(k * math.pi / 4) * (r + 22), '#f2a516', 6) for k in range(8))
    return rays + C(x, y, r, '#ffd84a')
def cloud_blob(x, y, s, f='#ece6d6'):
    d = ''.join(f'<circle cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" r="{r * s:.1f}" fill="{f}"/>' for dx, dy, r in ((0, 0, 14), (14, 3, 11), (-13, 4, 11), (6, -8, 10), (-5, -9, 9), (22, 8, 6), (-22, 9, 6)))
    return d

# ============ plant-senses L5: board after paying (game) ============
U = 'sci.plants.plant-senses.L5'
cx, cy, rr = 400, 322, 185
names = ['A', 'E', 'C', 'B', 'F', 'D']
pos = {n: (cx + rr * math.cos(math.radians(-90 + 60 * i)), cy + rr * math.sin(math.radians(-90 + 60 * i)) * .88) for i, n in enumerate(names)}
b = ''
for i, n in enumerate(names):
    a, c2 = pos[n], pos[names[(i + 1) % 6]]
    b += LN(a[0], a[1], c2[0], c2[1], INK, 5)
b += C(cx, cy, 42, '#e8d6b0') + T(cx, cy + 6, 'bowl', 's')
for n in names:
    x, y = pos[n]
    b += C(x, y, 50, '#cfeab8' if n != 'F' else '#e9e2d0')
    if n == 'F':
        b += C(x, y + 8, 24, '#f6c744') + C(x, y + 8, 15, '#f6c744', 2.5)
    else:
        for dx, dy in ((-16, 0), (14, -2), (0, 22)):
            b += E(x + dx, y + dy + 4, 11, 7, '#f1e7c8', 3, 20)
    b += T(x, y - 28, n, 't')
b += T(70, 420, 'coin', 's') + arrow(100, 410, 182, 405, INK, 3)
put(U, 'setup.g2.3', b + title('The board after the trees pay'))

# ============ water-transport L3: coriander crisp in a glass ============
U = 'sci.plants.water-transport.L3'
b = R(40, 540, 720, 30, '#e2c9a0', 6)
stems = [(-62, -240, -30), (-34, -300, -12), (-8, -330, 0), (20, -310, 10), (46, -270, 22), (68, -230, 34)]
for dx, ty, rot in stems:
    x0 = 400 + dx * .35
    xt = 400 + dx * 1.7
    b += PL([(x0, 420), (xt, 420 + ty)], '#4f9a3c', 6)
    yt = 420 + ty
    for k, (ox, oy, rx, ry, ang) in enumerate(((-26, 10, 22, 11, -35), (26, 10, 22, 11, 35), (0, -22, 14, 22, 0), (-28, -16, 18, 10, -60), (28, -16, 18, 10, 60))):
        b += leaf(xt + ox, yt + oy, rx, ry, ang, '#6bbd4f' if k % 2 else '#5fae4a')
b += f'<path d="M290,410 L310,520 Q312,540 330,540 L470,540 Q488,540 490,520 L510,410Z" fill="{WATER}" fill-opacity=".55" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M297,450 L503,450 L496,520 Q494,538 474,538 L326,538 Q306,538 304,520Z" fill="{BLUE}" fill-opacity=".35"/>'
b += PL([(297, 450), (503, 450)], INK, 3)
b += T(400, 592, 'an hour later: crisp and upright in water', 's') + T(612, 330, 'stems cut', 's') + T(612, 356, 'under water', 's')
put(U, 'setup.a3.2', b + title('The bunch after one hour'))

# ============ what-plants-need L3 spot.7: drip pipe ============
U = 'sci.plants.what-plants-need.L3'
b = R(0, 380, 800, 220, '#9c6b45', 0, 0) + R(0, 380, 800, 40, '#7e5436', 0, 0) + PL([(0, 380), (800, 380)], INK, 5)
b += R(0, 0, 800, 380, SKY, 0, 0) + sun(690, 110, 36)
b += PL([(20, 400), (780, 400)], '#2a2a35', 12)
for x in range(110, 760, 130):
    b += R(x - 8, 400, 16, 18, '#2a2a35', 4, 3) + drop(x, 452, 1.15)
    b += f'<ellipse cx="{x}" cy="490" rx="46" ry="14" fill="#6e4528" opacity=".7"/>'
    b += PL([(x, 380), (x, 330)], INK, 5) + leaf(x - 16, 326, 18, 8, -30) + leaf(x + 16, 326, 18, 8, 30) + leaf(x, 304, 8, 18, 0)
b += T(400, 570, 'a thin black pipe, a small drop at each plant', 's')
put(U, 'spot.7', b + title('A drip pipe'))
b = None

# ============ seed-dispersal L4: empty graph for day 6 ============
U = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
b = R(60, 80, 480, 440, PAPER, 8)
b += LN(110, 160, 110, 450) + LN(110, 450, 510, 450)
for i in range(4): b += LN(104, 450 - i * 100, 116, 450 - i * 100, INK, 3)
for i, d in enumerate(('Day 3', 'Day 4', 'Day 5')): b += T(190 + i * 130, 485, d, 's')
b += T(122, 140, 'Height', 's', 'start')
for i in range(3): b += LN(110, 350 - i * 100, 510, 350 - i * 100, '#d9cfae', 2, '6 6')
b += T(300, 108, 'Shoot height, cup and tray', 's')
b += R(570, 140, 190, 150, '#fff2a8', 8) + T(665, 178, 'Note', 't')
b += T(665, 214, 'what colour?', 's') + T(665, 246, 'which way do', 's') + T(665, 270, 'they lean?', 's')
b += C(590, 330, 10, RED, 3) + T(610, 338, 'Crowded cup', 's', 'start') + C(590, 370, 10, BLUE, 3) + T(610, 378, 'Spread tray', 's', 'start')
put(U, 'setup.p1.3', b + T(400, 565, 'two lines to draw: one for each container', 's') + title('Day 6: draw the graph'))

# ============ seeds-and-germination L1 spot.2: nursery bags ============
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L1'
b = R(0, 0, 800, 600, SKY, 0, 0) + R(0, 150, 800, 450, '#c9b48a', 0, 0) + R(0, 150, 800, 18, '#a89468', 0, 0) + LN(0, 150, 800, 150, INK, 4)
b += R(0, 520, 800, 80, '#5a5a66', 0, 0) + LN(0, 520, 800, 520, INK, 4)
for x in range(60, 800, 110): b += R(x, 552, 50, 8, '#f1efe6', 3, 0)
b += R(580, 40, 190, 70, '#2f7a45', 8) + T(675, 84, 'NURSERY', 't', 'middle', 'style="fill:#fff6e0;stroke:#1f2440"')
b += LN(610, 110, 610, 170, INK, 5) + LN(740, 110, 740, 170, INK, 5)
for row, y in enumerate((310, 410, 500)):
    for k in range(8):
        x = 50 + k * 90 + (row % 2) * 40
        if x > 760: continue
        b += PG([(x - 28, y - 40), (x + 28, y - 40), (x + 22, y + 24), (x - 22, y + 24)], '#2d2d38', 4)
        b += E(x, y - 40, 28, 7, '#5a3a22', 3)
        b += sprout(x, y - 42, 1.05 + (k % 3) * .1, GREEN if (k + row) % 2 else '#79c25a')
b += T(190, 190, 'seedlings in black bags', 's')
put(U, 'spot.2', b)

# ============ birth-of-solar-system L4 spot.0: dust balls under a cot ============
U = 'sci.sky.birth-of-solar-system.L4'
b = R(0, 440, 800, 160, '#d9b98a', 0, 0) + LN(0, 440, 800, 440, INK, 4)
b += R(100, 230, 520, 40, WOOD, 8)
for x in (118, 566): b += R(x, 270, 36, 170, '#b98d5a', 6)
b += R(100, 150, 36, 120, '#b98d5a', 6) + R(584, 190, 36, 80, '#b98d5a', 6)
b += R(125, 200, 480, 30, '#e8b3a8', 8)
def dust(x, y, s=1):
    import random; rn = random.Random(int(x * 3 + y))
    d = ''
    for k in range(14):
        a = k / 14 * 6.28
        d += f'<circle cx="{x + math.cos(a) * 20 * s + rn.uniform(-3, 3):.1f}" cy="{y + math.sin(a) * 15 * s + rn.uniform(-3, 3):.1f}" r="{rn.uniform(9, 13) * s:.1f}" fill="#bdbcc2" stroke="{INK}" stroke-width="3"/>'
    for k in range(10):
        a = k / 10 * 6.28 + .3
        d += f'<circle cx="{x + math.cos(a) * 16 * s:.1f}" cy="{y + math.sin(a) * 11 * s:.1f}" r="{rn.uniform(8, 11) * s:.1f}" fill="#d4d3d8"/>'
    d += f'<circle cx="{x}" cy="{y}" r="{12 * s}" fill="#dedde2"/>'
    return d
b += dust(250, 395, 1.2) + dust(380, 405, .9) + dust(480, 392, 1.1)
b += PL([(700, 520), (770, 60)], '#8a6a3a', 16) + PL([(700, 520), (770, 60)], WOOD, 8)
b += T(210, 520, 'soft grey balls of dust under the cot', 's')
put(U, 'spot.0', b + title('Dust balls under a cot'))

# ============ seed-dispersal L5: dry pod halves twisted ============
U = 'sci.seeds-and-life-cycles.seed-dispersal.L5'
b = E(400, 340, 330, 190, '#f4f4ee', 5) + E(400, 340, 270, 140, '#ffffff', 3)
def coil(x, y, r0, r1, turns, rot, f):
    pts_ = []
    n = 60
    for i in range(n + 1):
        t = i / n; a = t * turns * 6.283; r = r0 + (r1 - r0) * t
        pts_.append((r * math.cos(a), r * math.sin(a) * .8))
    return f'<g transform="translate({x} {y}) rotate({rot})">' + PL(pts_, INK, 17) + PL(pts_, f, 9) + '</g>'
b += coil(300, 290, 10, 62, 1.15, 20, '#a8703c') + coil(500, 270, 8, 56, 1.1, -30, '#b8814a') + coil(400, 400, 10, 68, 1.2, 60, '#a8703c')
b += coil(590, 390, 8, 48, 1.1, 110, '#b8814a') + coil(230, 410, 8, 46, 1.0, 0, '#b8814a')
b += T(400, 580, 'dry pod halves after two days in the sun', 's')
put(U, 'setup.a2.2', b + title('Twisted into loose spirals'))

# ============ more-senses L5: torch with a cardboard hood ============
U = 'sci.senses.more-senses.L5'
b = R(0, 470, 800, 130, '#e2c9a0', 0, 0) + LN(0, 470, 800, 470, INK, 4)
b += R(700, 90, 60, 380, '#e8e0d0', 4)
b += R(70, 432, 150, 24, WOOD, 6) + LN(90, 456, 90, 470) + LN(200, 456, 200, 470)
b += PG([(300, 385), (700, 362), (700, 428), (300, 405)], '#ffe98a', 0, 'fill-opacity=".75"')
b += R(100, 380, 100, 52, '#ffd84a', 6) + R(80, 392, 22, 28, '#9a9aa6', 4)
b += R(190, 366, 110, 80, '#b98d5a', 6) + LN(215, 366, 215, 446, '#8a6a3a', 3) + LN(245, 366, 245, 446, '#8a6a3a', 3) + LN(275, 366, 275, 446, '#8a6a3a', 3)
b += E(702, 395, 12, 34, '#fff2a8', 4)
b += T(190, 330, 'torch in a', 's') + T(190, 356, 'cardboard tube', 's')
b += T(520, 290, 'small bright patch', 's', 'end') + arrow(525, 296, 690, 380, INK, 3)
b += T(400, 545, 'the torch sits on a stool, aimed along the floor', 's')
put(U, 'setup.ch1.2', b + title('A hood makes a smaller patch'))

# ============ birth-of-solar-system L5: drift trap result ============
U = 'sci.sky.birth-of-solar-system.L5'
import random
rn = random.Random(4)
b = R(0, 470, 800, 130, '#e2c9a0', 0, 0) + LN(0, 470, 800, 470, INK, 4)
b += R(60, 440, 400, 30, '#b98d5a', 4) + R(80, 416, 380, 24, '#d9a86a', 4)
g = '<g transform="rotate(14 330 330)">' + R(110, 340, 460, 22, '#c4ccd6', 6) + R(110, 316, 20, 26, '#c4ccd6', 4) + R(550, 316, 20, 26, '#c4ccd6', 4)
for k in range(70):
    gx = 462 - rn.random() ** 1.6 * 110; top = 340 - 5 - max(0, 44 - (462 - gx) * .5)
    gy = rn.uniform(top, 337)
    g += C(gx, gy, 4.5, rn.choice(['#f6f0e0', '#e6c27a', '#d6a05a', '#ffffff']), 1.8)
g += R(466, 296, 22, 44, '#e9d6a8', 4) + '</g>'
b += g
b += R(590, 420, 140, 50, '#9ad07a', 8) + E(660, 420, 70, 11, '#7bb25f', 4)
for k in range(6): b += C(625 + k * 14, 458 + (k % 2) * 4, 4.5, rn.choice(['#f6f0e0', '#e6c27a', '#d6a05a']), 2)
b += T(600, 250, 'ridge of folded card', 's') + arrow(570, 262, 486, 322, INK, 3)
b += T(170, 290, 'grains caught behind it', 's', 'start') + arrow(290, 300, 412, 350, INK, 3)
b += T(660, 515, 'a few grains slipped', 's') + T(660, 541, 'into the bowl', 's')
b += T(250, 520, 'tray tilted on books', 's')
put(U, 'setup.ch1.2', b + title('What the trap caught'))

# ============ exploring-space L3 spot.0: rooftop dishes ============
U = 'sci.sky.exploring-space.L3'
b = R(0, 0, 800, 600, '#cfeaf7', 0, 0) + sun(90, 90, 30)
def dish(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + LN(0, 0, 0, -18, INK, 5) + LN(0, 0, -12, 14, INK, 4)
            + f'<g transform="rotate(-40 0 -22)"><path d="M-30,-22 Q0,18 30,-22 Z" fill="#e8e8ee" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            + LN(0, -10, 0, -46, INK, 3) + C(0, -48, 4, RED, 2.5) + '</g></g>')
bl = [(20, 300, 150, 300, '#e9b58f'), (190, 250, 130, 350, '#d98c7a'), (340, 330, 170, 270, '#f0c27b'), (530, 270, 120, 330, '#cfa0d6'), (670, 340, 140, 260, '#9fd0c0')]
for x, y, w, h, c in bl:
    b += R(x, y, w, h, c, 4)
    for wx in range(x + 18, x + w - 24, 40):
        for wy in range(y + 50, y + h - 30, 55): b += R(wx, wy, 22, 30, '#fff6e0', 3, 3)
    b += R(x - 6, y - 10, w + 12, 14, '#b9b4a6', 3)
for x, y, w, h, c in bl[:5]:
    b += dish(x + 34, y - 10, 1.2) + dish(x + w - 36, y - 10, 1.0) if w > 140 else dish(x + w / 2, y - 10, 1.2)
b += R(0, 585, 800, 15, '#8a8a96', 0, 0)
put(U, 'spot.0', b + title('Dishes all point the same way'))

# ============ life-beyond-earth L4: three coloured sheets, three rainbows ============
U = 'sci.sky.life-beyond-earth.L4'
bands = ['#e32f2f', '#f28c28', '#f6e03a', '#4fae3a', '#3b8be0', '#4b49b8', '#8a4fb3']
names = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet']
def strip(x, y, keep):
    s = ''
    for i, c in enumerate(bands):
        on = i in keep
        s += f'<rect x="{x}" y="{y + i * 42}" width="170" height="40" fill="{c if on else "#efe9d8"}" stroke="{INK}" stroke-width="{3 if on else 2}" ' + ('' if on else 'stroke-dasharray="6 6" opacity=".9"') + '/>'
    return s
b = ''
for x, keep, nm, sheet in ((60, {0}, 'red sheet', RED), (315, {3}, 'green sheet', GREEN), (570, {4, 5}, 'blue sheet', BLUE)):
    b += R(x + 40, 120, 90, 30, sheet, 6, 4) + strip(x, 170, keep) + T(x + 85, 100, nm, 't')
b += T(400, 520, 'filled bands: colours that get through; dashed: colours that are missing', 's') + T(400, 556, 'a sketch of what to look for: your own sheets may differ', 's')
put(U, 'setup.a4.2', b + title('Colours taken away'))

# ============ other-worlds L4 spot.1: steelyard ============
U = 'sci.sky.other-worlds.L4'
b = '<g transform="translate(0 70)">'
b += LN(420, 60, 420, 150, INK, 4) + C(420, 52, 12, 'none', 4)
b += PG([(150, 160), (650, 148), (650, 164), (150, 176)], '#9a9aa6', 4, '') if False else R(150, 150, 520, 18, STEEL, 6, 4, 'transform="rotate(-1 420 160)"')
for k in range(9): b += LN(300 + k * 42, 168, 300 + k * 42, 182, INK, 3)
b += PL([(150, 160), (108, 214)], INK, 4) + PL([(150, 160), (192, 214)], INK, 4) + PL([(150, 160), (150, 214)], INK, 4)
b += PA('M70,214 L230,214 L210,300 L90,300 Z', '#c9a36a', 5) + LN(90, 238, 214, 238, '#8a6a3a', 3) + LN(98, 266, 208, 266, '#8a6a3a', 3)
for cx_, cy_, c in ((105, 206, '#e8593b'), (140, 202, '#e8593b'), (178, 206, '#d94a2c'), (122, 196, '#5fae4a'), (160, 194, '#7ac15c')): b += C(cx_, cy_, 17, c, 3.5)
b += LN(560, 168, 560, 196, INK, 4) + PG([(560, 196), (542, 260), (578, 260)], '#5a5a66', 4) + R(540, 258, 40, 14, '#5a5a66', 4)
b += R(400, 156, 40, 22, '#d9a86a', 4)
b += T(150, 340, 'basket of vegetables', 's') + T(560, 308, 'sliding weight', 's') + T(560, 334, '(slid farther out', 's') + T(560, 358, 'for heavier goods)', 's') + '</g>'
put(U, 'spot.1', b + title('A steelyard'))
b = None

# ============ stargazing L4 spot.3: star trails on a phone ============
U = 'sci.sky.stargazing.L4'
b = R(150, 40, 500, 540, '#2a2a35', 36)
b += R(172, 75, 456, 470, '#0f1738', 12)
b += '<clipPath id="ph"><rect x="172" y="75" width="456" height="470" rx="12"/></clipPath><g clip-path="url(#ph)">'
import random
rn = random.Random(9)
cx_, cy_ = 400, 300
for r in range(40, 420, 28):
    a0 = rn.uniform(0, 6.28); span = rn.uniform(.55, .95)
    for k in range(3):
        rr_ = r + k * 7; col = ['#ffffff', '#cfe0ff', '#fff2c0'][(r // 28 + k) % 3]
        d = f'M{cx_ + rr_ * math.cos(a0):.1f},{cy_ + rr_ * math.sin(a0):.1f} A{rr_},{rr_} 0 {1 if span > .5 else 0} 1 {cx_ + rr_ * math.cos(a0 + span * 6.28):.1f},{cy_ + rr_ * math.sin(a0 + span * 6.28):.1f}'
        b += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{2 + (k == 1)}" stroke-linecap="round" opacity=".9"/>'
b += C(cx_, cy_, 5, '#fff', 0)
b += PG([(172, 480), (260, 470), (330, 480), (330, 545), (172, 545)], '#14141c', 0) if False else ''
b += R(172, 470, 456, 80, '#14141c', 0, 0) + R(172, 455, 456, 22, '#1d1d28', 0, 0) + '</g>'
b += LN(172, 475, 628, 475, '#3a3a4a', 3)
b += R(172, 75, 456, 470, 'none', 12) + C(400, 560, 8, '#4a4a58', 3)
b += T(400, 330, 'centre', 's', 'middle', 'style="fill:#fff6e0;stroke:#0f1738"') + arrow(400, 335, 400, 345, '#fff6e0', 2) if False else ''
b += T(690, 305, 'trails curve', 's', 'start') if False else ''
put(U, 'spot.3', b)
b = None

# ============ the-sun L3 spot.2: solar panels by a runway ============
U = 'sci.sky.the-sun.L3'
b = R(0, 0, 800, 340, '#bfe3f5', 0, 0) + sun(700, 90, 34) + R(0, 340, 800, 260, '#9ad07a', 0, 0) + LN(0, 340, 800, 340, INK, 4)
b += PG([(0, 520), (800, 480), (800, 600), (0, 600)], '#6a6a76', 4) + LN(0, 560, 800, 540, W, 6, '40 30')
def palm(x, y, s=1):
    d = LN(x, y, x + 6 * s, y - 120 * s, INK, 14 * s) + LN(x, y, x + 6 * s, y - 120 * s, '#b98d5a', 8 * s)
    for ang in (-170, -135, -100, -60, -25, 10):
        a = math.radians(ang); tx, ty = x + 6 * s + math.cos(a) * 70 * s, y - 120 * s + math.sin(a) * 40 * s + 20 * s
        d += f'<path d="M{x + 6 * s},{y - 120 * s} Q{x + 6 * s + math.cos(a) * 40 * s},{y - 120 * s - 40 * s} {tx},{ty}" fill="none" stroke="{INK}" stroke-width="{12 * s}" stroke-linecap="round"/><path d="M{x + 6 * s},{y - 120 * s} Q{x + 6 * s + math.cos(a) * 40 * s},{y - 120 * s - 40 * s} {tx},{ty}" fill="none" stroke="#3f8a3a" stroke-width="{6 * s}" stroke-linecap="round"/>'
    return d
for x in (60, 150, 250, 560, 660, 760): b += palm(x, 345, .7)
for row, y in enumerate((375, 425)):
    for k in range(7):
        x = 60 + k * 100 - row * 20
        b += PG([(x, y + 40), (x + 80, y + 40), (x + 94, y), (x + 14, y)], '#2f5fb8', 4)
        for g_ in (1, 2): b += LN(x + 27 * g_ - 2 * 0, y + 40, x + 27 * g_ + 14, y, '#9ec2f0', 2)
        b += LN(x + 7, y + 20, x + 87, y + 20, '#9ec2f0', 2)
b += T(400, 590, 'solar panels beside the runway', 's')
put(U, 'spot.2', b)

# ============ noise-and-ears L5 spot.3: hall plan ============
U = 'sci.sound.noise-and-ears.L5'
b = R(60, 80, 680, 470, '#f1e8cc', 10)
b += R(60, 80, 680, 90, '#c97a8a', 10) + T(400, 134, 'stage', 't')
for x in (110, 600):
    b += R(x, 95, 90, 60, '#3a3a4a', 8) + C(x + 45, 125, 22, '#6a6a7a', 4) + C(x + 45, 125, 8, '#3a3a4a', 3)
for x in (155, 645):
    for k in range(3): b += PA(f'M{x - 30},{180 + k * 14} Q{x},{194 + k * 14} {x + 30},{180 + k * 14}', 'none', 4, ORG)
for row in range(7):
    for k in range(14):
        x = 100 + k * 46; y = 225 + row * 44
        full = row >= 3
        b += R(x, y, 28, 26, ORG if full else '#fff', 5, 3.5)
b += T(400, 575, 'orange chairs: taken, filling from the back', 's')
put(U, 'spot.3', b)

# ============ sound-moves L4: string through a smooth ring at a corner ============
U = 'sci.sound.sound-moves.L4'
b = R(400, 300, 380, 260, '#d9cfb8', 6) + T(590, 440, 'a room', 't') + T(590, 476, 'wall corner, seen from above', 's')
cups = ((190, 440), (590, 150))
b += LN(190, 440, 388, 292, '#3a3a4a', 4) + LN(388, 292, 590, 150, '#3a3a4a', 4)
b += PA('M388,292 m-16,0 a16,16 0 1,0 32,0 a16,16 0 1,0 -32,0', 'none', 9, INK) + PA('M388,292 m-16,0 a16,16 0 1,0 32,0 a16,16 0 1,0 -32,0', 'none', 4, YEL)
for x, y in cups: b += C(x, y, 40, '#e8e8ee', 5) + C(x, y, 28, '#c4ccd6', 3.5)
b += T(190, 520, 'cup', 's') + T(590, 100, 'cup', 's') + T(220, 250, 'smooth ring,', 's') + T(220, 276, 'hanging from a thread', 's') + arrow(300, 285, 365, 292, INK, 3)
b += T(400, 580, 'the string goes through the ring and bends round the corner', 's') if False else ''
put(U, 'setup.p1.1', b + title('A whisper round a corner'))

# ============ crystals L3 spot.2: salt heaps seen from the road ============
U = 'sci.states.crystals.L3'
b = R(0, 0, 800, 600, '#cfeaf7', 0, 0) + R(0, 180, 800, 420, '#e8dcc0', 0, 0) + LN(0, 180, 800, 180, INK, 4) + sun(700, 90, 32)
b += R(0, 180, 800, 30, '#bfe3f5', 0, 0) if False else ''
def pan(x, y, w, h): return R(x, y, w, h, '#b9d9e8', 4, 4) + LN(x + 12, y + h * .35, x + w - 12, y + h * .35, '#e8f6fb', 3)
def heap(x, y, s=1):
    return PG([(x - 80 * s, y), (x - 24 * s, y - 70 * s), (x + 24 * s, y - 70 * s), (x + 80 * s, y)], '#fbfbf8', 5) + LN(x - 40 * s, y - 20 * s, x - 10 * s, y - 62 * s, '#d5dce2', 3) + LN(x + 8 * s, y - 16 * s, x + 22 * s, y - 60 * s, '#d5dce2', 3)
for row, (y, h) in enumerate(((225, 40), (285, 52), (355, 68))):
    for k in range(5 - 0):
        w = 150 + row * 8; x = 18 + k * (w + 12) - (row * 6)
        b += pan(x, y, w, h)
for x, y, s in ((120, 480, 1.15), (330, 505, 1.35), (590, 485, 1.2), (740, 440, .8), (30, 440, .7)): b += heap(x, y, s)
b += R(0, 545, 800, 55, '#7a7a86', 0, 0) + LN(0, 545, 800, 545, INK, 4) + LN(0, 575, 800, 575, W, 5, '40 30')
b += T(400, 150, 'salt pans along the coast, seen from the road', 's')
put(U, 'spot.2', b)
b = None

# ============ crystals L5 p1.2: poster ============
U = 'sci.states.crystals.L5'
b = R(70, 70, 660, 470, PAPER, 8) + LN(70, 70, 730, 70, INK, 4)
b += T(400, 128, 'Crystals hiding at home', 't')
def cube(x, y, s):
    return PG([(x - s, y - s * .3), (x, y - s), (x + s, y - s * .3), (x, y + s * .4)], '#e8f0f8', 4) + PG([(x - s, y - s * .3), (x, y + s * .4), (x, y + s * 1.4), (x - s, y + s * .7)], '#c9d8e6', 4) + PG([(x + s, y - s * .3), (x, y + s * .4), (x, y + s * 1.4), (x + s, y + s * .7)], '#b3c6d8', 4)
def prism(x, y, s):
    return PG([(x - s, y - s * .6), (x + s * .6, y - s * 1.2), (x + s * 1.4, y - s * .3), (x - s * .2, y + s * .3)], '#fff3d0', 4) + PG([(x - s, y - s * .6), (x - s * .2, y + s * .3), (x - s * .2, y + s * 1.3), (x - s, y + s * .5)], '#e6cf9a', 4) + PG([(x + s * 1.4, y - s * .3), (x - s * .2, y + s * .3), (x - s * .2, y + s * 1.3), (x + s * 1.4, y + s * .6)], '#d9bf80', 4)
def snow(x, y, r):
    d = ''
    for k in range(6):
        a = k * math.pi / 3
        d += LN(x, y, x + r * math.cos(a), y + r * math.sin(a), '#4a8bbf', 6)
        for t in (.5,):
            px, py = x + r * t * math.cos(a), y + r * t * math.sin(a)
            for sg in (-1, 1): d += LN(px, py, px + r * .3 * math.cos(a + sg * .9), py + r * .3 * math.sin(a + sg * .9), '#4a8bbf', 5)
    return d + C(x, y, 7, '#e8f6fb', 3)
b += cube(190, 250, 45) + T(190, 360, 'salt', 's') + prism(380, 255, 40) + T(380, 360, 'sugar', 's') + snow(560, 270, 55) + T(560, 360, 'ice', 's')
import random
rn = random.Random(3)
g_ = f'<path d="M150,440 C180,410 215,470 250,440 C285,410 300,470 330,445 C300,500 250,490 200,500 C165,490 140,475 150,440Z" fill="#cfeee8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += g_ + ''.join(C(165 + rn.random() * 150, 430 + rn.random() * 55, 3, '#4a8bbf', 0) for _ in range(26)) + T(240, 520, 'glass', 's')
b += T(520, 465, '?', 't', 'middle', 'style="font-size:90px;stroke-width:12px"') + T(520, 520, 'what else?', 's')
b += T(400, 395, 'in a crystal, the pieces sit in neat rows', 's') + LN(280, 405, 520, 405, '#d9cfae', 2, '6 6') if False else ''
put(U, 'setup.p1.2', b)

# ============ dissolving L3 spot.4: pans and heaps by the sea ============
U = 'sci.states.dissolving.L3'
b = R(0, 0, 800, 600, '#cfeaf7', 0, 0) + R(0, 0, 800, 170, '#7ec3e6', 0, 0)
b += PA('M0,150 C100,130 160,170 260,150 C360,130 440,170 540,150 C640,130 720,160 800,145', 'none', 4)
b += R(0, 170, 800, 430, '#eadfc4', 0, 0) + LN(0, 170, 800, 170, INK, 4)
for y in (210, 330):
    for k in range(4):
        b += R(22 + k * 192, y, 170, 90, '#b9d9e8', 4, 4) + LN(36 + k * 192, y + 32, 170 + k * 192, y + 32, '#e8f6fb', 3)
for k, x in enumerate((110, 300, 500, 690)):
    s = 1.0 if k % 2 == 0 else .85
    b += PG([(x - 70 * s, 540), (x - 22 * s, 462), (x + 22 * s, 462), (x + 70 * s, 540)], '#fbfbf8', 5) + LN(x - 30 * s, 525, x - 8 * s, 475, '#d5dce2', 3) + LN(x + 6 * s, 520, x + 18 * s, 474, '#d5dce2', 3)
b += T(400, 100, 'the sea', 's') + T(400, 580, 'tall white heaps of salt beside the pans', 's')
put(U, 'spot.4', b + title('Salt pans by the sea'))

# ============ expanding L4 spot.5: thermometer ============
U = 'sci.states.expanding-when-hot.L4'
b = R(40, 245, 720, 70, '#e9f2f7', 35, 5) + R(70, 270, 580, 20, '#fff', 10, 3)
b += R(70, 270, 240, 20, RED, 10, 0) + R(70, 270, 580, 20, 'none', 10, 3)
b += E(720, 280, 46, 46, '#eef3f7', 5) + C(720, 280, 26, RED, 3)
for i, t in enumerate(range(35, 43)):
    x = 100 + i * 70
    b += LN(x, 242, x, 232, INK, 4) + T(x, 218, str(t), 's')
    if t < 42:
        for m in range(1, 5): b += LN(x + m * 14, 242, x + m * 14, 236, INK, 2.5)
b += PL([(170, 340), (170, 360), (310, 360), (310, 340)], INK, 4) + T(240, 400, 'a long way', 't')
b += arrow(262, 430, 172, 420, INK, 3) if False else ''
b += C(172, 285, 5, W, 0) if False else ''
b += T(170, 460, '36', 't') + T(310, 460, '38', 't')
b += LN(170, 300, 170, 340, INK, 3, '6 6') + LN(310, 300, 310, 340, INK, 3, '6 6')
b += T(400, 540, 'the red line climbs a long way for a small change', 's') + T(400, 570, 'because the tube is very thin', 's')
put(U, 'spot.5', b + title('A fever thermometer'))

# ============ expanding L4 a1.0: 25 seeds in a 5 by 5 block ============
U = 'sci.states.expanding-when-hot.L4'
b = R(80, 90, 640, 440, STEEL, 28, 6) + R(110, 120, 580, 380, '#dfe5ec', 18, 3)
for r in range(5):
    for c in range(5):
        b += E(150 + c * 34, 160 + r * 34, 15, 11, '#6d8f3a' if (r + c) % 2 else '#5f8030', 3, 0)
b += T(250, 330, 'a 5 by 5 block: 25 seeds', 's') + arrow(250, 338, 232, 300, INK, 3) if False else ''
b += T(480, 250, '25 seeds in a', 't') + T(480, 286, '5 by 5 block', 't') + arrow(405, 262, 345, 240, INK, 4)
b += T(400, 575, 'steel tray, seen from above', 's')
put(U, 'setup.a1.0', b)

# ============ expanding L5 ch1.0: bottle with a straw and a ruler ============
U = 'sci.states.expanding-when-hot.L5'
b = R(0, 520, 800, 80, '#e2c9a0', 0, 0) + LN(0, 520, 800, 520, INK, 4)
b += PA('M250,520 L250,330 Q250,290 290,260 L310,240 L310,200 L370,200 L370,240 L390,260 Q430,290 430,330 L430,520 Z', '#e8f6fb', 5)
b += PA('M252,520 L252,350 L428,350 L428,520 Z', '#6bbde8', 0, INK) if False else ''
b += f'<path d="M253,520 L253,345 L427,345 L427,520Z" fill="{BLUE}" fill-opacity=".55"/>'
b += PA('M250,520 L250,330 Q250,290 290,260 L310,240 L310,200 L370,200 L370,240 L390,260 Q430,290 430,330 L430,520 Z', 'none', 5)
b += R(322, 190, 36, 40, '#c9704a', 6) + R(335, 80, 10, 380, '#e8c0c0', 3, 3)
b += f'<rect x="337" y="330" width="6" height="130" fill="{BLUE}" fill-opacity=".8"/>'
b += R(520, 90, 70, 430, '#ffe9a8', 4, 4)
for i in range(0, 41):
    y = 520 - i * 10.5
    b += LN(520, y, 520 + (26 if i % 5 == 0 else 14), y, INK, 2.5)
for i in (0, 10, 20, 30, 40): b += T(560, 520 - i * 10.5 + 7, str(i), 's') if i else ''
b += LN(450, 330, 592, 330, BLUE, 4, '8 6') + LN(450, 250, 592, 250, RED, 4, '8 6')
b += T(690, 340, 'cold mark', 's') + T(690, 260, 'warm mark', 's')
b += T(215, 570, 'bottle, clay plug and straw', 's', 'middle') if False else ''
b += T(330, 570, 'bottle with a straw in a plug', 's') + T(555, 570, 'ruler', 's')
put(U, 'setup.ch1.0', b + title('Reading the climb on a ruler'))

# ============ floating-and-sinking L4 spot.4: coconut in a pond ============
U = 'sci.states.floating-and-sinking.L4'
b = R(0, 0, 800, 600, '#d6eefa', 0, 0) + R(0, 330, 800, 270, '#7ec3e6', 0, 0)
b += E(400, 330, 70, 0, 'none', 0) if False else ''
b += C(400, 372, 100, '#9a6a3a', 5)
for k in range(9): b += PA(f'M{340 + k * 15},{300} Q{345 + k * 15},{280} {350 + k * 12},{274}', 'none', 3, '#7a4f2a')
b += R(0, 330, 800, 270, BLUE, 0, 0, 'fill-opacity=".3"')
b += PA('M0,330 C80,318 140,342 220,330 C290,318 330,342 400,330 C470,318 520,342 600,330 C690,318 740,342 800,330', 'none', 5, INK)
b += PA('M250,380 Q280,372 310,380', 'none', 3, '#d6eefa') + PA('M500,400 Q540,392 580,400', 'none', 3, '#d6eefa') + PA('M120,430 Q160,422 200,430', 'none', 3, '#d6eefa')
b += T(400, 560, 'a small part above the water, most of it below', 's') + T(650, 280, 'air', 's') + T(650, 370, 'water', 's')
put(U, 'spot.4', b + title('A coconut afloat'))

# ============ melting-and-solidifying L2 spot.5: snow melts into a stream ============
U = 'sci.states.melting-and-solidifying.L2'
b = R(0, 0, 800, 600, '#cfeaf7', 0, 0) + sun(110, 110, 32)
b += PG([(30, 360), (230, 110), (330, 250), (430, 170), (640, 380)], '#aab6c8', 5)
b += PG([(230, 110), (190, 175), (225, 165), (250, 190), (280, 180), (330, 250), (290, 140)][:6] + [(330, 250)], '#ffffff', 4) if False else ''
b += PG([(230, 110), (176, 182), (212, 170), (235, 200), (262, 175), (292, 190)], W, 4) + PG([(430, 170), (382, 238), (412, 226), (434, 252), (460, 224), (487, 238)], W, 4)
b += PG([(330, 250), (306, 286), (330, 276), (352, 296), (360, 270)], W, 4) if False else ''
b += PG([(0, 380), (130, 330), (300, 370), (480, 340), (800, 400), (800, 600), (0, 600)], '#7bc25f', 5)
b += PA('M236,205 C240,250 270,270 258,320 C246,370 300,380 280,430 C262,480 330,500 300,600', 'none', 22, INK) + PA('M236,205 C240,250 270,270 258,320 C246,370 300,380 280,430 C262,480 330,500 300,600', 'none', 12, '#7ec3e6')
for x, y in ((520, 470), (650, 440), (140, 460)):
    b += PL([(x, y), (x, y - 28)], INK, 5) + C(x, y - 40, 18, '#3f8a3a', 4)
b += T(520, 100, 'snow melting in spring', 's') + T(560, 560, 'meltwater runs down to the valley', 's')
put(U, 'spot.5', b)

# ============ particles L3 spot.0: tumbler and dabara, sugar going in ============
U = 'sci.states.particles.L3'
b = R(0, 520, 800, 80, '#e2c9a0', 0, 0) + LN(0, 520, 800, 520, INK, 4)
b += E(400, 505, 200, 30, STEEL, 5) + PA('M205,505 C205,490 595,490 595,505', 'none', 0)
b += PA('M215,495 C215,420 240,370 260,360 L540,360 C560,370 585,420 585,495 Z', '#d9dfe7', 5) if False else ''
b += PG([(215, 500), (225, 440), (575, 440), (585, 500)], STEEL, 5) + E(400, 440, 175, 22, '#d9dfe7', 5) + E(400, 440, 150, 14, '#6b3f22', 3)
b += PG([(300, 500), (310, 330), (490, 330), (500, 500)], STEEL, 5) if False else ''
b += PG([(318, 495), (305, 330), (495, 330), (482, 495)], '#e3e8ee', 5)
b += E(400, 330, 95, 16, '#6b3f22', 5) + E(400, 330, 78, 10, '#8a5a3a', 0)
b += LN(330, 360, 322, 480, W, 6) + LN(345, 350, 340, 410, W, 4)
b += PA('M600,330 C640,300 700,300 720,250', 'none', 12, INK) + PA('M600,330 C640,300 700,300 720,250', 'none', 6, '#b9b4a6') if False else ''
b += f'<g transform="translate(560 170) rotate(25)">' + LN(-20, 0, 70, 20, INK, 11) + LN(-20, 0, 70, 20, STEEL, 5) + E(-34, -3, 28, 18, STEEL, 5, 15) + '</g>'
for x, y in ((515, 190), (500, 225), (508, 262), (490, 292), (520, 232)): b += R(x - 5, y - 5, 10, 10, W, 2.5, 2.5, f'transform="rotate({x} {x} {y})"')
b += T(400, 590, 'steel tumbler and dabara of filter coffee, with a spoon of sugar going in', 's')
b += T(190, 330, 'tumbler', 's') + arrow(230, 340, 310, 400, INK, 3) + T(160, 440, 'dabara', 's') + arrow(200, 452, 230, 480, INK, 3)
put(U, 'spot.0', b)

# ============ phase-maps L5 spot.0: freezer tray, shrunken cubes ============
U = 'sci.states.phase-maps.L5'
b = R(30, 70, 740, 500, '#e4eef7', 14)
b += R(60, 100, 440, 300, '#9fc3e0', 14) if False else ''
b += R(60, 110, 450, 300, '#bcd7ea', 14)
for r in range(3):
    for c in range(5):
        x = 80 + c * 85; y = 130 + r * 90
        b += R(x, y, 72, 72, '#a9cbe3', 8, 3)
        if True:
            s = 18 + (r * 5 + c) % 3 * 3
            b += R(x + 36 - s, y + 36 - s, s * 2, s * 2, '#eef5fa', 6, 3.5) + LN(x + 36 - s + 6, y + 36 - s + 8, x + 36 - s + 14, y + 36 - s + 8, '#a9cbe3', 3)
b += R(560, 130, 190, 260, '#f6fbff', 18, 5) + LN(565, 150, 745, 150, '#bcd7ea', 3)
b += R(600, 210, 110, 110, '#eaf4fa', 12, 5) + LN(612, 226, 630, 226, '#bcd7ea', 4) + LN(612, 240, 622, 240, '#bcd7ea', 4)
b += T(285, 450, 'cubes left out a week', 's') + T(285, 478, 'smaller and cloudy, no puddle', 's')
b += T(655, 450, 'a full cube,', 's') + T(655, 478, 'kept in a bag', 's')
b += T(400, 540, 'inside the freezer', 's')
put(U, 'spot.0', b)

# ============ dark-matter L5 ch1.1: clip on a thread above a grid ============
U = 'sci.story-of-universe.dark-matter-and-energy.L5'
b = R(0, 520, 800, 80, '#e2c9a0', 0, 0) + LN(0, 520, 800, 520, INK, 4)
b += R(120, 470, 100, 50, '#b98d5a', 5) + R(580, 470, 100, 50, '#b98d5a', 5)
b += PG([(100, 470), (700, 470), (660, 360), (150, 360)], '#d9b98a', 5)
for r in range(3):
    for c in range(4):
        t = (c + .5) / 4; u = (r + .5) / 3
        yb = 470 - u * 110; xl = 100 + (150 - 100) * u; xr = 700 - (700 - 660) * u
        b += C(xl + t * (xr - xl), yb, 7, INK, 2)
b += LN(400, 60, 400, 262, '#7a5a3a', 3)
b += PA('M392,262 L408,262 L408,290 Q408,300 398,300 Q388,300 388,290', 'none', 7, INK) + PA('M392,262 L408,262 L408,290 Q408,300 398,300 Q388,300 388,290', 'none', 3, '#c4ccd6')
b += T(470, 160, 'clip on a thread,', 's', 'start') + T(470, 186, 'held just above the sheet', 's', 'start') + arrow(465, 192, 425, 270, INK, 3)
b += T(400, 570, '12 marked spots on the cardboard', 's')
put(U, 'setup.ch1.1', b + title('Testing each spot with a clip'))

# ============ dark-matter L5 ch1.2: compass on the sheet ============
b = R(60, 80, 680, 460, '#d9b98a', 10)
for r in range(3):
    for c in range(4): b += C(160 + c * 160, 150 + r * 130, 7, INK, 2) if (r, c) != (1, 2) else ''
b += C(480, 280, 100, '#e8e8ee', 6) + C(480, 280, 86, '#fffdf3', 3)
for k in range(12): b += LN(480 + 86 * math.cos(k * math.pi / 6), 280 + 86 * math.sin(k * math.pi / 6), 480 + 74 * math.cos(k * math.pi / 6), 280 + 74 * math.sin(k * math.pi / 6), INK, 3)
for ch, a in (('N', -90), ('E', 0), ('S', 90), ('W', 180)): b += T(480 + 58 * math.cos(math.radians(a)), 280 + 58 * math.sin(math.radians(a)) + 8, ch, 's')
ang = math.radians(-90 + 70)
tip = (480 + 64 * math.cos(ang), 280 + 64 * math.sin(ang)); tail = (480 - 64 * math.cos(ang), 280 - 64 * math.sin(ang))
px, py = -math.sin(ang) * 11, math.cos(ang) * 11
b += PG([tip, (480 + px, 280 + py), (480 - px, 280 - py)], RED, 4) + PG([tail, (480 + px, 280 + py), (480 - px, 280 - py)], '#e8e8ee', 4) + C(480, 280, 6, INK, 2)
b += T(170, 330, 'needle turned', 's', 'middle') + T(170, 358, 'away from north', 's', 'middle')
put(U, "setup.ch1.2", b + title("The compass needle swings"))

# ============ light-wave L4 spot.4: solar streetlight ============
U = 'sci.the-very-small.light-wave-or-packet.L4'
b = R(0, 0, 800, 600, '#cfeaf7', 0, 0) + sun(120, 110, 34)
b += R(0, 470, 800, 130, '#d9cfb8', 0, 0) + LN(0, 470, 800, 470, INK, 4) + R(0, 540, 800, 60, '#8a8a96', 0, 0) + LN(0, 540, 800, 540, INK, 4)
b += R(500, 330, 300, 140, '#e9b58f', 4) + LN(500, 380, 800, 380, '#c98f6a', 3)
b += R(370, 120, 16, 350, '#5a5a66', 4)
b += LN(378, 140, 470, 150, INK, 12) + LN(378, 140, 470, 150, '#5a5a66', 6)
b += PG([(470, 140), (540, 140), (530, 170), (470, 170)], '#f6e08a', 4) + C(500, 170, 9, '#fff6c8', 3)
b += '<g transform="rotate(-18 378 110)">' + R(303, 98, 150, 24, '#1f2a5c', 5) + ''.join(LN(303 + k * 30, 98, 303 + k * 30, 122, '#4a6aa8', 2) for k in range(1, 5)) + '</g>'
b += R(350, 462, 56, 14, '#5a5a66', 4)
b += T(200, 300, 'small dark panel', 's') + arrow(230, 270, 320, 135, INK, 3)
b += T(590, 250, 'lamp', 's') + arrow(580, 225, 530, 178, INK, 3)
put(U, 'spot.4', b + title('A solar streetlight'))

# ============ water-at-home L1 spot.2: matka on a stand ============
U = 'sci.water.water-at-home.L1'
b = R(0, 520, 800, 80, '#e2c9a0', 0, 0) + LN(0, 520, 800, 520, INK, 4)
for x in (230, 570): b += LN(x, 400, x - 30, 520, INK, 14) + LN(x, 400, x - 30, 520, '#5a5a66', 7) + LN(x, 400, x + 30, 520, INK, 14) + LN(x, 400, x + 30, 520, '#5a5a66', 7)
b += R(180, 385, 440, 28, '#5a5a66', 8) if False else R(200, 385, 400, 24, '#5a5a66', 8)
b += PA('M330,160 C250,190 210,260 215,320 C220,370 290,390 400,390 C510,390 580,370 585,320 C590,260 550,190 470,160 Z', TERRA, 5)
b += PA('M300,215 C340,235 460,235 500,215', 'none', 4, '#9a4f30') + PA('M240,300 C300,320 500,320 560,300', 'none', 4, '#9a4f30')
b += E(400, 160, 78, 14, '#b9603c', 5) + PA('M330,150 C340,110 460,110 470,150 Z', '#d9805a', 5) + C(400, 98, 12, '#b9603c', 4)
b += R(570, 295, 40, 18, '#c4ccd6', 5) + PA('M606,295 L630,295 L630,330 L616,330', '#c4ccd6', 5) if False else ''
b += R(580, 305, 50, 16, STEEL, 4) + R(626, 305, 14, 34, STEEL, 4) + drop(633, 360, .9)
b += LN(660, 140, 660, 220, INK, 5) + PA('M660,140 L700,140', 'none', 5) if False else ''
b += LN(150, 330, 150, 150, INK, 5) if False else ''
b += LN(700, 100, 700, 180, '#5a5a66', 8) + LN(700, 100, 740, 100, '#5a5a66', 8) if False else ''
b += R(680, 130, 90, 14, '#5a5a66', 4) + LN(725, 144, 725, 180, '#5a5a66', 8) + E(725, 215, 26, 36, STEEL, 5) + R(715, 160, 20, 56, STEEL, 4) if False else ''
b += R(640, 62, 130, 12, '#5a5a66', 4) + LN(690, 74, 690, 130, INK, 5)
b += PA('M690,130 L690,200', 'none', 8, INK) + PA('M690,130 L690,200', 'none', 3, '#5a5a66')
b += E(690, 235, 32, 24, STEEL, 5) + R(662, 235, 56, 6, STEEL, 0, 0) + LN(690, 258, 690, 270, STEEL, 5) if False else ''
b += PA('M690,200 C690,230 690,230 690,250', 'none', 10, INK) + PA('M690,200 C690,230 690,230 690,250', 'none', 5, STEEL)
b += E(690, 270, 34, 22, STEEL, 5) + E(690, 262, 28, 14, '#dfe5ec', 3)
b += T(400, 450, 'a clay matka on a stand', 's') + T(400, 570, 'lid, tap on the side, a ladle hanging beside it', 's')
b += T(250, 110, 'lid', 's') + arrow(275, 118, 335, 135, INK, 3) + T(660, 440, 'tap', 's') + arrow(640, 420, 618, 328, INK, 3)
put(U, 'spot.2', b)

# ============ climate-science L5 p1.1: diary table ============
U = 'sci.weather.climate-science.L5'
b = R(80, 70, 640, 500, PAPER, 8)
for k in range(9): b += C(80, 110 + k * 52, 7, '#bfc4cc', 2) if False else ''
b += T(400, 108, 'Temperature diary', 't')
cols = [(110, 190, 'Day'), (300, 250, 'Temperature (°C)'), (550, 150, 'Sky')]
b += R(110, 125, 560, 30, '#fff2a8', 0, 3)
for x, w, name in cols: b += T(x + w / 2, 147, name, 's')
for i in range(15):
    y = 155 + i * 27
    b += R(110, y, 560, 27, W if i % 2 == 0 else '#f4f4ec', 0, 2) + T(205, y + 20, str(i + 1), 's')
b += LN(300, 125, 300, 560, INK, 3) + LN(550, 125, 550, 560, INK, 3) + R(110, 125, 560, 435, 'none', 0, 4)
put(U, 'setup.p1.1', b.replace('y="563"', 'y="563"'))

# ============ natural-events L4 ch1.1: tilted plate with barriers ============
U = 'sci.weather.natural-events.L4'
b = R(0, 500, 800, 100, '#e2c9a0', 0, 0) + LN(0, 500, 800, 500, INK, 4)
b += R(120, 450, 130, 50, '#b98d5a', 5) + R(135, 410, 100, 40, '#d9a86a', 5)
b += '<g transform="rotate(16 400 330)">' + R(140, 330, 520, 22, '#e8e8ee', 8)
for x in (230, 330, 500): b += R(x, 296, 14, 36, '#c9a36a', 3)
b += PG([(400, 330), (460, 330), (448, 352), (412, 352)], '#cfeee8', 4) + R(395, 322, 70, 10, '#cfeee8', 3) + '</g>'
b += R(560, 430, 130, 70, '#9ad07a', 10) + E(625, 430, 65, 12, '#7bb25f', 4)
b += R(125, 395, 20, 16, '#4aa3df', 3, 3) if False else ''
for x, y in ((250, 220), (350, 210), (450, 225)): b += drop(x, y, 1)
b += T(170, 150, 'rain poured at the top', 's', 'start') + arrow(250, 160, 252, 195, INK, 3)
b += T(330, 270, 'cardboard strips', 's') if False else ''
b += T(350, 400, 'strips and a sunk cup', 's') if False else ''
b += T(735, 470, 'bowl', 's', 'middle')
b += T(400, 560, 'tilted plate: cardboard strips across the slope, a cup sunk in the middle', 's')
put(U, 'setup.ch1.1', b + title('Barriers and holders on the slope'))

# ============ wind-and-air L5 spot.3: exhaust fan high on the kitchen wall ============
U = 'sci.weather.wind-and-air.L5'
b = R(0, 0, 800, 600, '#f4ecd2', 0, 0) + R(0, 440, 800, 160, '#d9cfb8', 0, 0) + LN(0, 440, 800, 440, INK, 4)
b += R(0, 0, 800, 18, '#c9bfa6', 0, 0)
b += R(500, 120, 130, 130, '#f0f0f4', 8) + C(565, 185, 48, '#fff', 4) + C(565, 185, 8, INK, 3)
for k in range(4):
    a = k * math.pi / 2 + .4
    b += PG([(565, 185), (565 + 44 * math.cos(a - .5), 185 + 44 * math.sin(a - .5)), (565 + 44 * math.cos(a + .5), 185 + 44 * math.sin(a + .5))], '#c4ccd6', 3)
b += R(120, 360, 300, 80, '#9a9aa6', 8) + R(150, 340, 80, 22, '#5a5a66', 5) + R(280, 340, 80, 22, '#5a5a66', 5)
b += R(150, 270, 90, 72, STEEL, 6) + R(143, 262, 104, 14, '#9aa4b0', 5) + R(235, 285, 26, 10, STEEL, 4)
for x, y, s_ in ((190, 250, 1), (180, 205, 1), (200, 160, 1)):
    b += PA(f'M{x},{y} C{x - 24},{y - 20} {x + 24},{y - 40} {x},{y - 60}', 'none', 5, '#c9d4de')
b += PA('M215,150 C260,110 330,130 380,110 C430,95 480,150 500,165', 'none', 6, '#c9d4de', 'stroke-dasharray="14 12"')
b += T(480, 280, 'exhaust fan, high on the wall', 's', 'start') + T(180, 410, 'stove, pot with steam', 's', 'start') if False else ''
b += T(565, 290, 'exhaust fan', 's') + T(565, 316, 'high on the wall', 's') + T(270, 400, 'cooking pot', 's', 'start') if False else ''
b += T(565, 290, 'exhaust fan,', 's') + T(565, 316, 'high on the wall', 's') + T(270, 468, 'steam rises to the top', 's') if False else ''
b += T(565, 290, 'exhaust fan,', 's') + T(565, 316, 'high on the wall', 's') + T(270, 482, 'the steam rises up to it', 's')
put(U, 'spot.3', b + title('Hot air and steam go up'))

# ============ energy-from-food L5 g1.2: card placed under BUILD UP ============
U = 'sci.body.energy-from-food.L5'
b = R(0, 0, 800, 600, '#e2c9a0', 0, 0)
b += R(60, 90, 330, 90, '#fff', 8) + T(225, 150, 'BREAK DOWN', 't') + R(410, 90, 330, 90, '#fff', 8) + T(575, 150, 'BUILD UP', 't')
b += R(430, 240, 290, 230, '#fffdf3', 12) + LN(430, 290, 720, 290, '#bfc4cc', 3) + T(575, 275, 'Answer', 's')
b += T(575, 340, 'BUILD UP', 't', 'middle', 'style="fill:#e8593b"') + LN(470, 385, 680, 385, '#bfc4cc', 4) + LN(470, 415, 650, 415, '#bfc4cc', 4) + LN(470, 445, 620, 445, '#bfc4cc', 4)
b += R(70, 240, 290, 230, '#fffdf3', 12) + T(215, 330, '?', 't', 'middle', 'style="font-size:100px;stroke-width:12px"') + T(215, 400, 'pile of cards', 's')
b += T(215, 215, '', 's') + arrow(540, 232, 575, 190, INK, 4) if False else arrow(575, 236, 575, 196, INK, 4)
b += T(400, 540, 'turn the card over, check the answer, then place it', 's')
put(U, 'setup.g1.2', b)

# ============ chemical-reactions L4 spot.1 and reaction-speed L4 spot.0: rusty grills ============
def grill(rust_level, painted):
    g = R(0, 0, 800, 600, '#cfeaf7', 0, 0)
    g += R(0, 330, 800, 270, '#5aa9d6', 0, 0) + PA('M0,330 C100,318 200,342 300,330 C400,318 500,342 600,330 C700,318 760,338 800,330', 'none', 4, INK)
    g += R(0, 0, 800, 0, '#fff', 0, 0)
    g += E(120, 90, 0, 0, '#fff', 0)
    col = '#3f7fbf' if painted else '#6b5a4a'
    # frame
    g += R(70, 90, 660, 430, 'none', 0, 0)
    for x in range(120, 700, 80): g += R(x, 110, 20, 400, col, 4, 4)
    for y in (190, 330, 430): g += R(70, y, 660, 22, col, 4, 4)
    g += R(60, 80, 680, 32, col, 6, 5) + R(60, 508, 680, 32, col, 6, 5)
    import random
    rn = random.Random(rust_level)
    spots = [(x + 10, y + 11) for x in range(120, 700, 80) for y in (190, 330, 430)] + [(x + 10, 96) for x in range(120, 700, 80)] + [(x + 10, 524) for x in range(120, 700, 80)]
    for x, y in spots:
        if rn.random() < .75:
            for k in range(3 + rust_level):
                g += E(x + rn.uniform(-14, 14), y + rn.uniform(-12, 12), rn.uniform(5, 10), rn.uniform(4, 8), rn.choice(['#c9602a', '#d9772e', '#a8481f']), 2.5, rn.uniform(0, 180))
    return g
put('sci.changes.chemical-reactions.L4', 'spot.1', grill(0, True) + T(400, 570, 'rust at every chip in the paint, near the sea', 's'))
b = grill(3, False)
for fx, fy in ((200, 160), (380, 395), (560, 300), (640, 470)): b += PG([(fx, fy), (fx + 14, fy + 18), (fx + 2, fy + 30), (fx - 8, fy + 14)], '#d9772e', 2.5)
put('sci.chemistry.reaction-speed.L4', 'spot.0', b + T(400, 570, 'flaking orange-brown rust on an iron grill, the sea behind', 's'))

# ============ fire L4 spot.0: gas burner ============
U = 'sci.changes.fire.L4'
b = R(0, 0, 800, 600, '#3a3f5a', 0, 0) + R(0, 430, 800, 170, '#c4ccd6', 0, 0) + LN(0, 430, 800, 430, INK, 4)
b += R(260, 410, 280, 26, '#2a2a34', 6) + R(340, 340, 120, 75, '#8a7a5a', 6) + R(325, 305, 150, 38, '#b9a070', 6)
for k in range(5): b += C(350 + k * 25, 380, 5, INK, 0)
b += E(400, 305, 75, 16, '#d9c28a', 5) + E(400, 305, 52, 9, '#2a2a34', 0)
for k in range(16):
    a = k / 16 * 2 * math.pi
    x, y = 400 + 66 * math.cos(a), 302 + 13 * math.sin(a)
    b += f'<path d="M{x - 7:.1f},{y:.1f} C{x - 8:.1f},{y - 18:.1f} {x:.1f},{y - 26:.1f} {x:.1f},{y - 34:.1f} C{x:.1f},{y - 26:.1f} {x + 8:.1f},{y - 18:.1f} {x + 7:.1f},{y:.1f}Z" fill="#5aa9ff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
b += T(160, 380, 'small air holes', 's') + arrow(222, 372, 340, 378, '#fff6e0', 3) + T(640, 230, 'blue ring of flame', 's', 'middle', 'style="fill:#fff6e0;stroke:#1f2440"') + arrow(610, 240, 470, 285, '#fff6e0', 3)
b += T(400, 520, 'a burner of a gas stove', 's')
put(U, 'spot.0', b)

# ============ metals-and-colours L5 c1.1: sticky label ============
U = 'sci.chemistry.metals-and-colours.L5'
b = R(150, 40, 500, 540, PAPER, 8) + R(150, 40, 500, 40, '#e6e0cc', 8)
for k in range(9): b += LN(190, 270 + k * 34, 610, 270 + k * 34, '#cfd8e0', 2)
b += R(210, 100, 380, 130, '#fff2a8', 6) + '<g>' + T(400, 160, 'only works', 't') + T(400, 198, 'when very cold', 't') + '</g>'
b += R(210, 100, 380, 22, '#f6dd6a', 6) if False else ''
put(U, 'setup.c1.1', b)

# ============ reaction-energy L5 g1.1: two labels ============
U = 'sci.chemistry.reaction-energy.L5'
b = R(0, 0, 800, 600, '#e2c9a0', 0, 0)
b += R(70, 200, 290, 130, '#fff', 8) + T(215, 280, 'Gives out', 't') + R(440, 200, 290, 130, '#fff', 8) + T(585, 280, 'Takes in', 't')
b += R(70, 380, 120, 160, '#9fc3e0', 10) + R(250, 400, 120, 160, '#9fc3e0', 10) + R(430, 380, 120, 160, '#9fc3e0', 10) + R(610, 400, 120, 160, '#9fc3e0', 10)
for x in (130, 310, 490, 670): b += T(x, 475, '?', 't', 'middle', 'style="font-size:60px;stroke-width:10px"')
b += T(400, 120, 'two labels on the table, a pile of face-down cards below', 's')
put(U, 'setup.g1.1', b + title('Two labels') if False else b)

# ============ keys-and-kingdoms L5 spot.2: idli batter ============
U = 'sci.classification.keys-and-kingdoms.L5'
b = R(0, 480, 800, 120, '#e2c9a0', 0, 0) + LN(0, 480, 800, 480, INK, 4)
b += PG([(220, 190), (580, 190), (560, 480), (240, 480)], STEEL, 6) + R(205, 170, 390, 30, '#d9dfe7', 8) + R(160, 230, 50, 20, '#9aa4b0', 8) + R(590, 230, 50, 20, '#9aa4b0', 8)
b += PA('M222,190 C230,110 300,80 400,80 C500,80 570,110 578,190 Z', '#fbf6e6', 5)
import random
rn = random.Random(12)
for k in range(26): b += C(rn.uniform(260, 540), rn.uniform(110, 175), rn.uniform(4, 11), '#fffdf4', 2.5)
b += LN(260, 300, 260, 440, '#e8edf2', 8) if False else ''
b += T(400, 540, 'a steel vessel of idli batter, risen overnight to the brim', 's') + T(670, 130, 'bubbles', 's') + arrow(655, 135, 560, 150, INK, 3)
put(U, 'spot.2', b)

# ============ keys-and-kingdoms L5 spot.6: leaking tap, green slime ============
b = R(0, 0, 800, 600, '#e4dcc8', 0, 0) + R(0, 480, 800, 120, '#a8a8b2', 0, 0) + LN(0, 480, 800, 480, INK, 4)
b += PL([(0, 160), (480, 160)], '#5a5a66', 26) + PL([(0, 160), (480, 160)], '#8a8a98', 14)
b += R(440, 130, 56, 60, '#c4ccd6', 6) + R(450, 185, 40, 70, '#c4ccd6', 6) + R(420, 110, 100, 20, '#9aa4b0', 6) + LN(470, 110, 470, 80, INK, 8)
b += PA('M440,215 L400,215 L400,235', 'none', 10, INK) if False else ''
b += drop(470, 285, 1) + drop(470, 350, .9)
b += PA('M455,260 C420,330 470,380 430,480 L520,480 C510,420 530,360 485,260 Z', '#2f6a30', 4, INK, 'fill-opacity=".9"')
b += PA('M430,260 C400,320 440,400 410,480 L440,480 C470,400 440,320 455,260 Z', '#3f8a3a', 0)
b += T(220, 280, 'leaking tap', 's') + T(640, 330, 'dark green slime', 's') + arrow(620, 340, 520, 370, INK, 3)
b += T(400, 570, 'a streak of green slime on the wall below a leaking tap', 's')
put(U, 'spot.6', b)

# ============ keys-and-kingdoms L5 spot.1: mushrooms on a termite mound ============
b = R(0, 0, 800, 600, '#b9c2cc', 0, 0) + R(0, 480, 800, 120, '#7a5a3a', 0, 0) + LN(0, 480, 800, 480, INK, 4)
b += cloud_blob(150, 100, 3.2, '#dde3ea') + cloud_blob(600, 140, 3.6, '#dde3ea')
for k in range(7): b += LN(100 + k * 110, 40, 90 + k * 110, 110, '#7ec3e6', 3)
b += PA('M200,480 C210,380 260,230 300,150 C330,90 380,90 410,150 C440,230 520,380 580,480 Z', '#a87a52', 5)
for x, y in ((300, 400), (380, 330), (330, 250), (470, 420), (260, 330), (360, 190), (430, 280)): b += PA(f'M{x},{y} q12,-8 24,0', 'none', 3, '#7a5236')
def mush(x, y, s):
    return LN(x, y, x, y - 36 * s, INK, 13 * s) + LN(x, y, x, y - 36 * s, '#f1efe6', 7 * s) + f'<path d="M{x - 26 * s},{y - 34 * s} C{x - 26 * s},{y - 66 * s} {x + 26 * s},{y - 66 * s} {x + 26 * s},{y - 34 * s} Z" fill="#fbf9f0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
for x, y, s in ((330, 430, 1.1), (380, 450, 1.3), (425, 425, .9), (300, 455, .9), (360, 405, .8), (470, 460, 1)): b += mush(x, y, s)
b += T(400, 570, 'white mushrooms on a wet termite mound, monsoon sky', 's', 'middle', 'style="fill:#fff6e0;stroke:#1f2440"')
put(U, 'spot.1', b)

# ============ particles L5 g1.2: strips held up, card turned over ============
U = 'sci.states.particles.L5'
b = R(0, 0, 800, 600, '#e2c9a0', 0, 0)
for i, (x, rot) in enumerate(((120, -6), (240, 2), (360, -3))):
    b += f'<g transform="rotate({rot} {x + 50} 300)">' + R(x, 140, 100, 330, PAPER, 6) + ''.join(LN(x + 14, 190 + k * 34, x + 86, 190 + k * 34, '#bfc4cc', 3) for k in range(5)) + T(x + 50, 175, ['A', 'B', 'A'][i] if False else 'winner', 's') + '</g>'
b += R(500, 180, 230, 290, '#fffdf3', 12) + LN(500, 240, 730, 240, '#bfc4cc', 3) + T(615, 220, 'Answer', 't')
for k in range(5): b += LN(525, 280 + k * 36, 705 - (k == 4) * 60, 280 + k * 36, '#bfc4cc', 4)
b += T(240, 530, 'strips held up together', 's') + T(615, 530, 'then the card turned over', 's')
put(U, 'setup.g1.2', b + title('Reveal together, then check'))

# ============ insects L3 spot.4: wrigglers in a pot of rainwater ============
U = 'sci.animals.insects.L3'
b = R(0, 520, 800, 80, '#e2c9a0', 0, 0) + LN(0, 520, 800, 520, INK, 4)
b += PA('M210,170 C185,250 190,340 210,430 C222,490 270,520 400,520 C530,520 578,490 590,430 C610,340 615,250 590,170 Z', '#d9805a', 5)
b += f'<path d="M222,250 C226,330 222,400 232,440 C240,480 280,506 400,506 C520,506 560,480 568,440 C578,400 574,330 578,250 Z" fill="#cfe9f7" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += LN(224, 250, 576, 250, INK, 4)
b += R(200, 160, 400, 22, '#e8a07a', 6, 5)
def wriggler(x, y, s=1, flip=1):
    d = f'<g transform="translate({x} {y}) scale({flip * s} {s})">'
    body = 'M0,14 C0,32 8,50 22,64 C30,72 32,80 28,88'
    d += LN(0, 0, 0, 14, INK, 4) + PA(body, 'none', 16, INK) + PA(body, 'none', 9, '#e6dcbc') + E(27, 92, 12, 10, '#e6dcbc', 3.5)
    return d + '</g>'
for x, s_, f_ in ((275, 1, 1), (355, .85, 1), (445, 1, 1), (525, .9, 1)): b += wriggler(x, 250, s_, f_)
b += T(690, 232, 'water surface', 's') + arrow(640, 240, 584, 250, INK, 3)
b += T(400, 570, 'wrigglers hang from the surface by a thin tube at the tail end', 's')
put(U, 'spot.4', b + title('Wrigglers in rainwater'))

# ============ fire L3 spot.6: kadai on a charcoal stove ============
U = 'sci.changes.fire.L3'
b = R(0, 0, 800, 600, '#2a2f4a', 0, 0) + R(0, 490, 800, 110, '#4a3f3a', 0, 0) + LN(0, 490, 800, 490, INK, 4)
b += PG([(260, 430), (540, 430), (515, 520), (285, 520)], '#5a4a44', 5) + E(400, 430, 140, 24, '#3a2f2c', 5)
for x, y, c in ((335, 436, '#ff5a2a'), (385, 440, '#ffb02a'), (440, 434, '#ff5a2a'), (485, 440, '#ffb02a'), (360, 426, '#ffe05a'), (420, 428, '#ff7a2a')): b += E(x, y, 20, 10, c, 3, 0)
b += PA('M190,300 C205,380 320,420 400,420 C480,420 595,380 610,300 Z', '#3a3a46', 6)
b += E(400, 300, 210, 34, '#2a2a34', 6) + E(400, 304, 188, 24, '#d9a05a', 3)
b += R(100, 290, 90, 16, '#3a3a46', 5) + R(610, 290, 90, 16, '#3a3a46', 5)
for x, y in ((300, 240), (460, 220), (400, 190)): b += PA(f'M{x},{y} C{x - 20},{y - 30} {x + 20},{y - 50} {x},{y - 80}', 'none', 8, '#9a9ab0')
for x, y in ((250, 470), (330, 485), (470, 480), (545, 470)): b += E(x, y, 14, 9, '#ff7a2a', 3, 0)
b += T(400, 570, 'a kadai on a charcoal stove, the embers glowing red', 's', 'middle', 'style="fill:#fff6e0;stroke:#1f2440"')
put(U, 'spot.6', b)

# ============ finding-out-whats-inside L3 spot.4: spread dye ring on a kurta ============
U = 'sci.chemistry-detectives.finding-out-whats-inside.L3'
b = R(0, 0, 800, 600, '#fff6e0', 0, 0)
b += PG([(300, 60), (500, 60), (680, 170), (680, 300), (595, 300), (565, 220), (565, 560), (235, 560), (235, 220), (205, 300), (120, 300), (120, 170)], '#e9a23b', 5)
b += PA('M340,60 C340,100 460,100 460,60', '#fff6e0', 5) + LN(400, 98, 400, 250, '#c9822a', 4) + C(400, 140, 5, INK, 0) + C(400, 185, 5, INK, 0) + C(400, 230, 5, INK, 0)
b += LN(400, 520, 400, 560, '#c9822a', 4) if False else ''
for k in range(7): b += LN(240, 280 + k * 40, 560, 280 + k * 40, '#d99430', 2) if k else ''
b += E(480, 410, 85, 68, '#e8b060', 0) + E(480, 410, 62, 50, '#f6d9a0', 0) + E(480, 410, 85, 68, 'none', 4, 0, 'stroke-dasharray="10 8"')
b += T(480, 416, 'wet', 's')
b += T(660, 410, 'dye spread', 's') + T(660, 436, 'in a ring', 's') if False else ''
b += T(690, 480, 'dye spread', 's') + T(690, 506, 'in a ring', 's') + arrow(650, 470, 568, 440, INK, 3)
b += T(400, 590, 'a coloured cotton kurta, a wet mark with the dye spread out', 's')
put(U, 'spot.4', b)

# ============ acids-and-bases L5 a3.1: six cups in colour order ============
U = 'sci.chemistry.acids-and-bases.L5'
b = R(0, 400, 800, 200, '#e2c9a0', 0, 0) + LN(0, 400, 800, 400, INK, 4)
cols = ['#ee6fa0', '#e58ab8', '#c07ad0', '#8f6ad6', '#5f86e0', '#3fb8b0']
for i, c in enumerate(cols):
    x = 95 + i * 122
    b += PG([(x - 48, 190), (x + 48, 190), (x + 38, 400), (x - 38, 400)], '#eaf6fb', 0, 'fill-opacity=".7"')
    b += PG([(x - 46, 230), (x + 46, 230), (x + 38, 400), (x - 38, 400)], c, 0)
    b += PL([(x - 48, 190), (x - 38, 400), (x + 38, 400), (x + 48, 190)], INK, 5) + LN(x - 48, 190, x + 48, 190, INK, 5)
b += arrow(110, 460, 690, 460, INK, 4) + T(110, 510, 'more acid', 's', 'start') + T(690, 510, 'less acid, more base', 's', 'end')
b += T(400, 130, 'six cups of cabbage water, lined up by colour', 's') + T(400, 164, 'pink on the left, blue-green on the right', 's')
put(U, 'setup.a3.1', b + title('The cups in colour order'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

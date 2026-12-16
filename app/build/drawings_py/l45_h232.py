"""Code-drawn diagrams for Science L4 units: zero-sum, fractals, symmetry, landforms, rocks, soil, structure of Earth,
volcanoes, plants, seeds, senses, sky units.
python3 app/build/drawings_py/l45_h232.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, arrow, curve, butterfly, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, BROWN, rect, path, thin, dashed, T, title,
                    ground, sc, pol, arc, sine, wl, sun, drop, stars, barrow, water, clock)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def ring(cx, cy, r, col, w=4): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="10 8"/>'
def pts(p): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in p)
def pline(p, col=INK, w=4, f='none'): return f'<polyline points="{pts(p)}" fill="{f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def night(): return '<rect width="800" height="600" fill="#1f2440"/>' + stars(40)
def ST(x, y, s, c='s', a='middle'): return T(x, y, s, c, a).replace(f'class="{c}"', f'class="{c}" style="fill:#fff6e0;stroke:#1f2440"')
def cross(x, y, r=26): return thin(x - r, y - r, x + r, y + r, RED, 7) + thin(x - r, y + r, x + r, y - r, RED, 7)
def bean(x, y, s=1, rot=0, f='#c98f5a'): return g(el(0, 0, 14, 9, f), x, y, s, rot)

# ---------- zero-sum ----------
ZS = 'sci.order-chaos.zero-sum.L4'
put(ZS, 'expl.6', title('Zero-sum: what one wins, the other loses')
    + T(310, 105, 'Player B: heads', 's') + T(520, 105, 'Player B: tails', 's')
    + g(T(0, 0, 'Player A: heads', 's'), 105, 235, 1, -90).replace('rotate(-90)', 'rotate(-90)') + g(T(0, 0, 'Player A: tails', 's'), 105, 425, 1, -90)
    + ''.join(rect(205 + c * 210, 130 + r * 190, 200, 180, '#fff', 10) + T(305 + c * 210, 215 + r * 190, '+1' if (r + c) % 2 == 0 else '-1', 't').replace('class="t"', 'class="t" style="fill:#2c8a3a"' if (r + c) % 2 == 0 else 'class="t" style="fill:#c0392b"')
              + T(305 + c * 210, 255 + r * 190, 'B gets ' + ('-1' if (r + c) % 2 == 0 else '+1'), 's') for r in (0, 1) for c in (0, 1))
    + circ(680, 220, 26, '#a9a9b0') + rect(640, 290, 80, 60, '#fff', 4) + thin(655, 390, 705, 450, INK, 5) + thin(705, 390, 655, 450, INK, 5) + circ(655, 465, 10, '#fff') + circ(705, 465, 10, '#fff')
    + T(680, 270, 'stone', 's') + T(680, 380, 'paper', 's').replace('y="380"', 'y="372"') + T(680, 510, 'scissors', 's')
    + T(400, 560, 'every box adds to 0', 's'))

put(ZS, 'expl.11', title('A trade that only works both ways')
    + rect(0, 250, 800, 350, BROWN, 0) + rect(0, 250, 800, 14, '#6b8f3a', 0)
    + '<path class="o n" d="M400,260 L400,340 Q400,400 300,430 M400,340 Q400,400 500,430 M400,300 L400,380" style="stroke-width:12;stroke:#d9b27c"/>'
    + '<path d="M400,260 L400,340 Q400,400 300,430 M400,340 Q400,400 500,430" fill="none" stroke="#d9b27c" stroke-width="12" stroke-linecap="round"/>'
    + sc(el(0, 0, 36, 30, '#7ab648') + el(0, 0, 14, 10, '#9bd36b'), 400, 160) + thin(400, 190, 400, 262, '#5a9a3a', 8)
    + el(300, 440, 52, 44, '#e9d6b8') + el(500, 440, 22, 18, '#b9a98a') + T(300, 520, 'plump lump', 's') + T(500, 520, 'shrivelled lump', 's')
    + barrow(255, 380, 255, 330, GREEN, 8) + barrow(345, 330, 345, 380, ORG, 8) + T(235, 322, 'nitrogen', 's', 'end') + T(362, 322, 'sugar', 's', 'start')
    + barrow(500, 360, 500, 410, ORG, 8) + cross(500, 385, 24)
    + T(180, 560, 'both give, both gain', 's') + T(560, 560, 'plant stops the supply', 's'))

put(ZS, 'expl.14', title('Balance is not a perfect pair of scales')
    + rect(70, 320, 200, 12, '#c9ced8', 4) + thin(170, 330, 170, 420, INK, 8) + rect(120, 420, 100, 16, '#8f8f98', 4)
    + '<path class="o" d="M90,326 L130,326 L120,370 L100,370Z" fill="#e0b13c" transform="translate(-10 0)"/>' + '<path class="o" d="M210,326 L250,326 L240,370 L220,370Z" fill="#e0b13c" transform="translate(10 0)"/>'
    + cross(170, 270, 38) + T(170, 480, 'exactly level', 's') + T(170, 510, 'never lasts', 's')
    + thin(340, 500, 740, 500, INK, 4) + thin(340, 500, 340, 160, INK, 4)
    + dashed([(340, 250), (740, 250)], GREY) + dashed([(340, 370), (740, 370)], GREY)
    + wl([(340 + i, 310 + 28 * math.sin(i / 17) * math.cos(i / 41)) for i in range(0, 241, 5)] + [(580 + k * 8, 310 - k * 15) for k in range(1, 12)], RED, 5)
    + T(560, 150, 'wobbles, then jumps out', 's') + T(540, 535, 'time', 's'))

put(ZS, 'expl.17', night()
    + ST(400, 52, 'Could the universe add up to zero?', 't')
    + poly([(130, 190), (190, 190), (190, 250), (250, 250), (250, 310), (190, 310), (190, 370), (130, 370), (130, 310), (70, 310), (70, 250), (130, 250)], '#3a3f78')
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd84a"/>' for x, y, r in ((100, 280, 4), (160, 215, 5), (160, 340, 4), (220, 280, 5), (160, 280, 7), (140, 260, 3), (180, 300, 3)))
    + el(160, 280, 34, 12, 'none', 25).replace('fill="none"', 'fill="none" stroke="#ff9ec4"')
    + rect(310, 255, 170, 50, '#3a3f78', 4) + ''.join(f'<path d="M{330 + k * 40},265 Q{350 + k * 40},280 {330 + k * 40},295" fill="none" stroke="#7ab6ff" stroke-width="4"/>' for k in range(4))
    + ST(160, 420, 'matter and energy', 's') + ST(395, 345, 'gravity', 's')
    + ST(530, 300, '=', 't') + ST(630, 305, '0 ?', 't') + ST(400, 520, 'an idea scientists are still testing', 's'))

# ---------- fractals ----------
FR = 'sci.patterns-symmetry.fractals-and-spirals.L4'
def koch(p, n):
    for _ in range(n):
        q = []
        for (x0, y0), (x1, y1) in zip(p, p[1:]):
            dx, dy = (x1 - x0) / 3, (y1 - y0) / 3
            a, b = (x0 + dx, y0 + dy), (x0 + 2 * dx, y0 + 2 * dy)
            c = (a[0] + dx * .5 + dy * .866, a[1] + dy * .5 - dx * .866)
            q += [(x0, y0), a, c, b]
        p = q + [p[-1]]
    return p
def gridsq(x, y, n, s, col):
    return ''.join(rect(x + i * s, y + j * s, s, s, col, 2) for i in range(n) for j in range(n))
def cube2(x, y, k=60):
    top = poly([(x, y - k), (x + k * 1.2, y - k * .4), (x, y + k * .2), (x - k * 1.2, y - k * .4)], '#bfe3f5')
    left = poly([(x - k * 1.2, y - k * .4), (x, y + k * .2), (x, y + k * 1.4), (x - k * 1.2, y + k * .8)], '#8cc4e8')
    right = poly([(x + k * 1.2, y - k * .4), (x, y + k * .2), (x, y + k * 1.4), (x + k * 1.2, y + k * .8)], '#5aa5d8')
    mid = thin(x - k * .6, y - k * .7, x + k * .6, y + k * .1, INK, 2) + thin(x + k * .6, y - k * .7, x - k * .6, y + k * .1, INK, 2) + thin(x, y + k * .2, x, y + k * 1.4, INK, 2)
    return top + left + right + mid + thin(x - k * .6, y - k * .1, x - k * .6, y + k * 1.1, INK, 2) + thin(x + k * .6, y - k * .1, x + k * .6, y + k * 1.1, INK, 2)
put(FR, 'expl.0', title('Double the size: how many small copies?')
    + T(130, 120, 'line', 't') + T(400, 120, 'square', 't') + T(670, 120, 'cube', 't')
    + rect(70, 300, 60, 24, '#f6c744', 3) + rect(130, 300, 60, 24, '#f28c28', 3) + T(130, 360, 'one small = 1', 's')
    + gridsq(335, 250, 2, 65, '#7ab648') + T(400, 410, 'one small = 1 box', 's')
    + cube2(670, 250, 55) + T(670, 410, 'one small = 1 block', 's')
    + T(130, 480, '2', 't') + T(400, 480, '4', 't') + T(670, 480, '8', 't')
    + T(130, 520, 'copies', 's') + T(400, 520, 'copies', 's') + T(670, 520, 'copies', 's') + T(400, 575, 'each side is twice as long', 's'))
put(FR, 'expl.2', title('The Koch curve: each round adds one third')
    + ''.join(pline([(40 + c * 250 + x * 230, 380 + y * 230) for x, y in koch([(0, 0), (1, 0)], c)], col, 5)
            + T(155 + c * 250, 470, f'round {c}', 's') + T(155 + c * 250, 505, f'length {(27, 36, 48)[c]}', 't') for c, col in ((0, BLUE), (1, GREEN), (2, RED)))
    + T(400, 570, 'every segment is replaced by 4 shorter ones: length x 4/3', 's'))

def dots(p, col, r=2): return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>' for x, y in p)
def chaos_game():
    rnd = random.Random(7); v = [(0, 1), (1, 1), (.5, 0)]; x, y = .3, .5; p = []
    for i in range(2600):
        a = rnd.choice(v); x, y = (x + a[0]) / 2, (y + a[1]) / 2
        if i > 10: p.append((60 + x * 300, 130 + y * 300))
    return p
def fern():
    rnd = random.Random(3); x = y = 0; p = []
    for i in range(3500):
        r = rnd.random()
        if r < .01: x, y = 0, .16 * y
        elif r < .86: x, y = .85 * x + .04 * y, -.04 * x + .85 * y + 1.6
        elif r < .93: x, y = .2 * x - .26 * y, .23 * x + .22 * y + 1.6
        else: x, y = -.15 * x + .28 * y, .26 * x + .24 * y + .44
        if i > 10: p.append((590 + x * 40, 520 - y * 42))
    return p
put(FR, 'expl.3', title('Dice make shapes: rules, not drawing')
    + dots(chaos_game(), BLUE) + dots(fern(), '#3a8f2c')
    + T(210, 500, 'dots placed by dice:', 's') + T(210, 530, 'holes appear in the middle', 's')
    + T(590, 565, 'a computer fern from 4 rules', 's'))

def branch_tree(x, y, ang, ln, w, d, col):
    if d == 0: return ''
    x2, y2 = x + ln * math.sin(math.radians(ang)), y - ln * math.cos(math.radians(ang))
    b = thin(x, y, x2, y2, col, w)
    s = w * .7
    return b + branch_tree(x2, y2, ang - 32, ln * .78, s, d - 1, col) + branch_tree(x2, y2, ang + 32, ln * .78, s, d - 1, col)
put(FR, 'expl.4', title('A branch splits: the widths follow a rule')
    + branch_tree(190, 500, 0, 100, 28, 5, '#8a5a2b') + thin(190, 500, 190, 400, '#8a5a2b', 28)
    + T(140, 520, '10', 't') + T(130, 370, '7', 't') + T(250, 370, '7', 't') + T(190, 560, 'tree', 's')
    + branch_tree(610, 500, 0, 100, 28, 5, '#c0392b') + thin(610, 500, 610, 400, '#c0392b', 28)
    + T(560, 520, '10', 't') + T(550, 370, '7', 't') + T(670, 370, '7', 't') + T(610, 560, 'blood vessel', 's')
    + T(400, 110, 'the same way of splitting, in wood and in blood', 's'))

def spiral(cx, cy, turns, f, n=400):
    return [(cx + f(t) * math.cos(t), cy + f(t) * math.sin(t)) for t in [turns * 2 * math.pi * i / n for i in range(n + 1)]]
put(FR, 'expl.6', title('Two spirals: rope and shell')
    + pline(spiral(200, 330, 4, lambda t: 12 + 34 * t / (2 * math.pi), 500), INK, 24) + pline(spiral(200, 330, 4, lambda t: 12 + 34 * t / (2 * math.pi), 500), '#c9a06a', 16)
    + T(200, 520, 'rope: equal gaps', 's')
    + pline(spiral(600, 330, 3, lambda t: 10 * math.exp(.15 * t), 500), INK, 5)
    + T(600, 520, 'shell: gaps grow outward', 's') + T(400, 110, 'one adds, one multiplies', 's'))

def spin_dots(cx, cy, n, deg, r0, grow, col, lab=True):
    p = [pol(cx, cy, r0 + grow * math.sqrt(k), k * deg) for k in range(n)]
    return pline(p, GREY, 2) + ''.join(circ(x, y, 15, col) + T(x, y + 7, str(k), 's') for k, (x, y) in enumerate(p))
put(FR, 'expl.7', title('Leaves turn a fixed angle round the stem')
    + circ(210, 330, 8, '#5a9a3a') + spin_dots(210, 330, 9, 137.5, 25, 38, '#9bd36b') + T(210, 520, 'seen from above', 's')
    + T(500, 140, '144 degrees', 's') + T(640, 140, '135 degrees', 's')
    + circ(500, 230, 52, 'none') + dots([pol(500, 230, 52, k * 144) for k in range(5)], INK, 8) + pline([pol(500, 230, 52, k * 144) for k in range(6)], RED, 3)
    + circ(640, 230, 52, 'none') + dots([pol(640, 230, 52, k * 135) for k in range(8)], INK, 8) + pline([pol(640, 230, 52, k * 135) for k in range(9)], BLUE, 3)
    + T(500, 320, '5 leaves', 's') + T(500, 348, '2 turns', 's') + T(640, 320, '8 leaves', 's') + T(640, 348, '3 turns', 's')
    + T(570, 450, 'these repeat after a few leaves;', 's') + T(570, 480, 'about 137.5 degrees never repeats', 's'))

# ---------- symmetry ----------
SY = 'sci.patterns-symmetry.symmetry-in-nature.L4'
F_PTS = [(0, 0), (70, 0), (70, 20), (22, 20), (22, 42), (55, 42), (55, 62), (22, 62), (22, 100), (0, 100)]
def fglyph(mat, col):
    return f'<g transform="matrix({mat})"><polygon points="{pts(F_PTS)}" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>'
def fpanel(ox, oy, mat, col, deco, lab):
    return (rect(ox, oy, 360, 250, '#fff', 10) + fglyph(f'.7 0 0 .7 {ox + 40} {oy + 30}', '#d9d9de') + fglyph(mat, col) + deco + T(ox + 180, oy + 235, lab, 's'))
put(SY, 'expl.0', title('Four moves that keep the shape')
    + fpanel(30, 70, f'-.7 0 0 .7 330 100', BLUE, dashed([(200, 85), (200, 245)], RED, 4), 'flip over a line')
    + fpanel(410, 70, '0 .7 -.7 0 710 110', GREEN, curve('M450,190 Q500,165 560,185').replace('class="o n"', 'class="o n" style="stroke-width:3"'), 'turn round a point')
    + fpanel(30, 330, '.7 0 0 .7 280 360', ORG, arrow(130, 395, 270, 395), 'slide along')
    + fpanel(410, 330, '.7 0 0 -.7 660 530', PINK, dashed([(430, 445), (760, 445)], RED, 4) + arrow(520, 400, 640, 400), 'flip and slide (glide)'))
SHAPE_FITS = ((130, 'square', 8, [(-45, -45), (45, -45), (45, 45), (-45, 45)], '#f6c744'), (330, 'triangle', 6, [(0, -52), (50, 38), (-50, 38)], '#7ab648'),
              (530, 'rectangle', 4, [(-60, -35), (60, -35), (60, 35), (-60, 35)], '#4aa3df'), (700, 'hexagon', 12, [pol(0, 0, 55, k * 60) for k in range(6)], '#f4a6b8'))
put(SY, 'expl.1', title('How many ways does a shape fit back?')
    + ''.join(poly([(cx + x, 260 + y) for x, y in sh], col) + T(cx, 400, name, 's') + T(cx, 470, str(n), 't') + T(cx, 505, 'fits', 's')
              for cx, name, n, sh, col in SHAPE_FITS)
    + T(400, 565, 'turns and flips that leave it looking the same', 's'))

# ---------- landforms ----------
LF = 'sci.planet-earth.landforms.L4'
SAND = '#f0d28a'
def land(profile, f, base=560): return poly(profile + [(profile[-1][0], base), (profile[0][0], base)], f)
put(LF, 'expl.0', title('Land from left to right')
    + land([(-10, 460), (60, 300), (100, 170), (150, 300), (190, 270), (200, 262), (330, 262), (345, 330), (355, 400), (480, 402), (500, 385), (520, 375), (545, 395), (575, 370), (600, 392), (625, 380), (650, 440), (670, 470)], '#a9c27a')
    + poly([(100, 170), (75, 230), (95, 215), (110, 235), (125, 215), (138, 235)], '#fff')
    + land([(190, 270), (200, 262), (330, 262), (345, 330), (355, 400)], '#c9a06a') + land([(500, 385), (520, 375), (545, 395), (575, 370), (600, 392), (625, 380), (650, 440)], SAND)
    + '<rect x="640" y="440" width="170" height="130" fill="#7cc4ee"/>' + poly([(740, 440), (760, 410), (790, 440)], '#a9c27a')
    + wl([(360, 405), (390, 395), (420, 410), (450, 396), (480, 408)], BLUE, 6)
    + wl([(645, 442), (660, 436), (675, 442), (690, 436)], '#fff', 4)
    + T(105, 150, 'snowy mountains', 's') + T(265, 240, 'plateau', 's') + T(420, 378, 'plain with river', 's') + T(560, 350, 'desert', 's') + T(700, 425, 'coast', 's', 'end') + T(760, 400, 'island', 's') + T(725, 520, 'sea', 's'))
elevs = ((110, 'Chennai', 'just above 0', 4), (260, 'Bengaluru', '900 m', 40), (430, 'Leh', '3,500 m', 154), (640, 'Mount Everest', '8,849 m', 390))
put(LF, 'expl.1', title('Height above the sea')
    + water(0, 500, 800, 100) + thin(0, 500, 800, 500, BLUE, 5) + T(40, 540, 'sea level = 0 metres', 's', 'start')
    + ''.join(rect(cx - 45, 500 - h, 90, h, '#a9c27a', 4) for cx, n, v, h in elevs[:3])
    + poly([(640 - 90, 500), (640, 500 - 390), (640 + 90, 500)], '#8a7a68') + poly([(640, 110), (625, 172), (640, 156), (655, 172)], '#fff')
    + ''.join(T(cx, 500 - h - 45, n, 's') + T(cx, 500 - h - 18, v, 't') for cx, n, v, h in elevs[:3]) + T(640, 565, 'Mount Everest 8,849 m', 't')
    + thin(30, 500, 30, 120, INK, 4) + ''.join(thin(22, 500 - k * 43.9 * 1, 38, 500 - k * 43.9, INK, 3) for k in range(1, 9)) + T(60, 130, 'metres', 's', 'start'))
put(LF, 'expl.3', title('A plateau: a table of land')
    + ground(430, '#a9c27a')
    + poly([(120, 430), (210, 250), (590, 250), (680, 430)], '#a9794a')
    + ''.join(rect(150 + k * 8, 258 + k * 36, 500 - k * 16, 36, c, 0, '') for k, c in enumerate(('#4a4a58', '#5a5a68', '#4a4a58', '#5a5a68', '#4a4a58')))
    + poly([(120, 430), (210, 250), (210, 430)], '#c9b17a').replace('#c9b17a', '#a9c27a') * 0
    + ''.join(rect(300 + k * 55, 210 - h, 40, h, c, 3) for k, (h, c) in enumerate(((50, '#e0b13c'), (80, '#e8593b'), (40, '#4aa3df'), (65, '#f28c28'))))
    + T(400, 125, 'city on top of the plateau', 's') + T(130, 355, 'steep edge', 's', 'end').replace('x="130"', 'x="140"') + T(400, 520, 'cut-away: lava layers stacked like steps', 's'))
put(LF, 'expl.12', title('West to east across South India')
    + '<rect x="0" y="380" width="100" height="220" fill="#7cc4ee"/><rect x="700" y="400" width="100" height="200" fill="#7cc4ee"/>'
    + land([(100, 400), (130, 385), (180, 240), (215, 270), (260, 300), (480, 345), (520, 335), (545, 355), (560, 330), (585, 360), (610, 340), (640, 400), (700, 410)], '#a9c27a', 600)
    + ''.join(sc(el(0, 0, 40, 22, '#c9ced8') + el(25, 6, 30, 18, '#c9ced8'), x, y) for x, y in ((50, 250), (100, 230)))
    + ''.join(thin(x, y, x - 6, y + 22, BLUE, 4) for x, y in ((40, 280), (75, 285), (110, 275), (145, 300)))
    + T(50, 365, 'Arabian', 's') + T(50, 392, 'Sea', 's') + T(745, 385, 'Bay of', 's') + T(745, 412, 'Bengal', 's')
    + T(230, 225, 'Western Ghats', 's') + T(380, 320, 'Deccan plateau', 's') + T(555, 305, 'Eastern Ghats', 's')
    + T(118, 450, 'narrow coast', 's').replace('x="118"', 'x="125"') + T(660, 450, 'wide coast', 's')
    + T(60, 100, 'west', 's') + T(740, 100, 'east', 's') + T(400, 555, 'rain falls on the windward side of the Ghats', 's'))
put(LF, 'expl.13', title('Mountains float on a deep root')
    + rect(0, 380, 480, 220, '#f28c28', 0) + T(240, 570, 'mantle', 's')
    + poly([(0, 330), (90, 330), (150, 200), (200, 130), (240, 190), (300, 100), (350, 190), (400, 330), (480, 330), (480, 380), (380, 380), (310, 480), (170, 480), (100, 380), (0, 380)], '#b9b0a0')
    + poly([(200, 130), (186, 160), (200, 152), (214, 165), (228, 152), (240, 190), (222, 145)], '#fff') * 0
    + T(430, 120, 'mountain range', 's', 'start') + T(240, 420, 'deep root of crust', 's') + T(380, 275, 'crust', 's')
    + water(500, 330, 300, 270, .9) + thin(500, 330, 800, 330, BLUE, 4)
    + poly([(570, 330), (620, 285), (660, 305), (700, 330), (730, 400), (700, 470), (650, 540), (600, 520), (560, 440), (545, 380)], '#e8f3fa')
    + T(650, 270, 'iceberg', 's') + T(650, 575, 'most is under water', 's') + T(400, 600, '', 's'))

# ---------- rocks ----------
RK = 'sci.planet-earth.rocks.L4'
def rock_blob(cx, cy, rx, ry, f='#a8a6a8'): return el(cx, cy, rx, ry, f, -8)
def grains(cx, cy, n, seed, cols, r=(5, 9), rx=120, ry=75):
    rnd = random.Random(seed); b = ''
    for _ in range(n):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0, .85); b += f'<circle cx="{cx + rx * d * math.cos(a):.0f}" cy="{cy + ry * d * math.sin(a):.0f}" r="{rnd.randint(*r)}" fill="{rnd.choice(cols)}" stroke="#1f2440" stroke-width="1.5"/>'
    return b
put(RK, 'expl.0', title('Granite is a crowd of grains')
    + rock_blob(190, 310, 150, 100) + grains(190, 310, 45, 1, ['#f2f2f2', '#e8a6a0', '#2a2a30', '#d9d6cf'])
    + ''.join(thin(250 - k * 0, 270 + k * 40, 520, 140 + k * 160, INK, 3) for k in range(0)) + ''
    + circ(600, 140, 62, '#f4f6fa') + T(600, 235, 'quartz', 's') + thin(300, 250, 540, 150, INK, 3)
    + circ(600, 320, 62, '#e8a6a0') + T(600, 415, 'feldspar', 's') + thin(310, 310, 538, 320, INK, 3)
    + circ(600, 500, 52, '#d9d6cf') + ''.join(poly([(580 + k * 12, 480 + (k % 2) * 20), (590 + k * 12, 470), (600 + k * 12, 520)], '#2a2a30') for k in range(3)) + T(600, 575, 'mica', 's') + thin(290, 360, 548, 480, INK, 3))
def panel_title(x, s): return T(x, 100, s, 's')
put(RK, 'expl.1', title('Three ways to make rock')
    + panel_title(135, 'cools from melt') + el(135, 200, 85, 45, '#f26a21') + el(135, 190, 45, 20, '#ffd84a') + arrow(135, 255, 135, 305)
    + rect(55, 310, 160, 100, '#b5b3b8', 8) + grains(135, 360, 20, 2, ['#f2f2f2', '#e8a6a0', '#2a2a30'], (4, 7), 55, 30) + T(135, 450, 'speckled rock', 's')
    + panel_title(400, 'settles in water') + rect(320, 130, 160, 120, '#7cc4ee', 6) + ''.join(f'<circle cx="{340 + k * 20}" cy="{150 + (k * 37) % 70}" r="5" fill="#c9a06a" stroke="{INK}" stroke-width="1.5"/>' for k in range(7)) + arrow(400, 255, 400, 305)
    + ''.join(rect(320, 310 + k * 25, 160, 25, c, 0) for k, c in enumerate(('#d9b27c', '#b98a5a', '#e5c79a', '#a9794a'))) + rect(320, 310, 160, 100, 'none', 8) + T(400, 450, 'layered rock', 's')
    + panel_title(665, 'squeezed and hot') + barrow(570, 200, 625, 200, RED, 14) + barrow(760, 200, 705, 200, RED, 14) + rect(635, 170, 60, 60, '#d9b27c', 6) + arrow(665, 255, 665, 305)
    + rect(585, 310, 160, 100, '#8a8794', 8) + ''.join(wl([(590, 325 + k * 22 + (k % 2) * 6), (665, 318 + k * 22), (740, 325 + k * 22 - (k % 2) * 6)], ['#e8d8d0', '#3a3a48'][k % 2], 6) for k in range(4)) + T(665, 450, 'banded rock', 's')
    + T(400, 530, 'melted and cooled, settled and pressed, squeezed and heated', 's'))
put(RK, 'expl.3', title('Slow cooling, big grains')
    + rock_blob(200, 290, 150, 110) + ''.join(poly([(200 + dx, 290 + dy), (200 + dx + w, 290 + dy - 8), (200 + dx + w + 6, 290 + dy + h), (200 + dx - 4, 290 + dy + h + 6)], c) for dx, dy, w, h, c in ((-110, -60, 50, 40, '#f2f2f2'), (-30, -70, 60, 50, '#e8a6a0'), (50, -50, 55, 55, '#f2f2f2'), (-90, 0, 55, 45, '#e8a6a0'), (0, -5, 50, 50, '#2a2a30'), (70, 10, 55, 40, '#f2f2f2'), (-50, 55, 60, 35, '#e8a6a0'), (30, 60, 50, 30, '#2a2a30')))
    + T(200, 450, 'granite: cooled slowly,', 's') + T(200, 480, 'deep down', 's')
    + rock_blob(600, 290, 150, 110, '#3a3a44') + dots([(600 + random.Random(k).uniform(-110, 110), 290 + random.Random(k + 99).uniform(-70, 70)) for k in range(40)], '#8f8f98', 2.5)
    + T(600, 450, 'basalt: cooled quickly,', 's') + T(600, 480, 'at the surface', 's'))
LAYS = ('#c9a06a', '#d9b27c', '#a9794a', '#e5c79a', '#b98a5a')
put(RK, 'expl.7', title('Oldest at the bottom, youngest on top')
    + rect(150, 100, 440, 450, '#b98a5a', 4)
    + ''.join(rect(150, 460 - k * 90, 440, 90, c, 0) for k, c in enumerate(LAYS)) + rect(150, 100, 440, 450, 'none', 4)
    + wl(sine(160, 415, 420, 6, 36, 0, 4), '#7a5a30', 4)
    + ''.join(sc(f'<path class="o" d="M-14,8 Q-14,-12 0,-12 Q14,-12 14,8Z" fill="#fff6e0"/>' + thin(0, -10, 0, 6, INK, 2), x, y) for x, y in ((250, 235), (350, 255), (470, 225)))
    + ''.join(circ(630, 505 - k * 90, 18, '#fff') + T(630, 513 - k * 90, str(k + 1), 's') for k in range(5))
    + T(150, 85, '5 = youngest', 's', 'start') + T(150, 575, '1 = oldest', 's', 'start') + T(660, 423, 'ripple marks', 's', 'start') + T(660, 243, 'shells', 's', 'start'))
def stone(x, y, f, kind=''):
    b = rect(x, y, 130, 80, f, 14)
    if kind == 'shell': b += ''.join(sc(f'<path d="M-12,8 Q-12,-10 0,-10 Q12,-10 12,8Z" fill="#fff6e0" stroke="{INK}" stroke-width="2"/>', x + 30 + k * 35, y + 38) for k in range(3))
    if kind == 'dots': b += ''.join(dot(x + 18 + (k * 31) % 100, y + 18 + (k * 17) % 48, 3, '#b98a5a') for k in range(14))
    if kind == 'layer': b += ''.join(thin(x + 8, y + 16 + k * 16, x + 122, y + 16 + k * 16, '#6a5a48', 3) for k in range(4))
    if kind == 'sheet': b += ''.join(thin(x + 10, y + 8 + k * 14, x + 120, y + 8 + k * 14, '#555566', 2) for k in range(5))
    if kind == 'vein': b += wl([(x + 10, y + 60), (x + 50, y + 30), (x + 80, y + 55), (x + 120, y + 20)], '#9a9aa8', 3)
    if kind == 'spk': b += ''.join(dot(x + 15 + (k * 29) % 100, y + 15 + (k * 19) % 52, 3.5, ['#2a2a30', '#e8a6a0'][k % 2]) for k in range(16))
    if kind == 'band': b += ''.join(wl([(x + 8, y + 14 + k * 17), (x + 65, y + 8 + k * 17), (x + 122, y + 16 + k * 17)], ['#f2f2f2', '#2a2a30'][k % 2], 5) for k in range(4))
    return b
PAIRS = (('limestone', '#e9dcb8', 'shell', 'marble', '#f4f4f8', 'vein'), ('sandstone', '#e0b87a', 'dots', 'quartzite', '#f0d6cc', ''),
         ('mudstone', '#a98a6a', 'layer', 'slate', '#6a7080', 'sheet'), ('granite', '#cfcfd4', 'spk', 'gneiss', '#cfcfd4', 'band'))
put(RK, 'expl.12', title('Heat and pressure change one rock into another')
    + ''.join(stone(70, 100 + k * 115, c1, k1) + T(135, 215 + k * 115 - 15, a, 's') + barrow(240, 140 + k * 115, 540, 140 + k * 115, ORG, 12) + stone(600, 100 + k * 115, c2, k2) + T(665, 215 + k * 115 - 15, b, 's')
              for k, (a, c1, k1, b, c2, k2) in enumerate(PAIRS)).replace('y="200"', 'y="205"')
    + T(390, 125, 'heat and squeezing', 's') + T(400, 575, 'the old rock changes without melting', 's'))
ROCKS = {'igneous': (140, 150, '#8f8f98'), 'sedimentary': (660, 150, '#d9b27c'), 'metamorphic': (400, 480, '#8a8794')}
put(RK, 'expl.13', title('The rock cycle')
    + ''.join(rect(x - 100, y - 40, 200, 80, c, 14) + T(x, y + 8, n, 't') for n, (x, y, c) in ROCKS.items())
    + barrow(250, 150, 550, 150, ORG, 14) + T(400, 128, 'rain and rivers', 's') + T(400, 182, 'wear rock down', 's')
    + barrow(650, 205, 480, 440, ORG, 14) + T(640, 330, 'buried and', 's', 'start').replace('x="640"', 'x="620"') + T(640, 358, 'squeezed', 's', 'start').replace('x="640"', 'x="620"')
    + barrow(320, 440, 150, 205, ORG, 14) + T(160, 330, 'melted, then', 's', 'start').replace('x="160"', 'x="120"') + T(160, 358, 'cooled', 's', 'start').replace('x="160"', 'x="120"')
    + T(400, 565, 'a rock can also take a shorter route', 's'))
def zircon(cx, cy, grey, lab):
    rnd = random.Random(5); xs = [(cx + rnd.uniform(-30, 30), cy + rnd.uniform(-70, 70)) for _ in range(20)]
    return (poly([(cx - 40, cy - 40), (cx, cy - 100), (cx + 40, cy - 40), (cx + 40, cy + 70), (cx, cy + 110), (cx - 40, cy + 70)], '#f3e6c8')
            + ''.join(dot(x, y, 7, '#6a6a76' if k < grey else '#4cb04a') for k, (x, y) in enumerate(xs)) + T(cx, cy + 160, lab, 's'))
put(RK, 'expl.15', title('A zircon clock: uranium slowly becomes lead')
    + zircon(150, 250, 0, 'when it formed') + zircon(400, 250, 10, 'one half-life later') + zircon(650, 250, 15, 'much later')
    + barrow(215, 250, 335, 250, ORG, 12) + barrow(465, 250, 585, 250, ORG, 12)
    + circ(230, 520, 9, '#4cb04a') + T(250, 527, 'uranium', 's', 'start') + circ(420, 520, 9, '#6a6a76') + T(440, 527, 'lead', 's', 'start') + T(400, 580, 'counting the lead tells the age', 's'))
put(RK, 'expl.2', title('Magma: some stops, some erupts')
    + rect(0, 330, 800, 270, '#8a7a68', 0) + poly([(100, 330), (280, 170), (320, 150), (360, 170), (520, 330)], '#8a7a68')
    + poly([(320, 150), (280, 170), (310, 165), (330, 180), (355, 165), (360, 170)], '#6a5a48')
    + '<path d="M320,160 L320,420" stroke="#e8593b" stroke-width="22" stroke-linecap="round"/>' + el(320, 470, 130, 70, '#e8593b') + '<path d="M320,350 L540,350 L560,300" fill="none" stroke="#e8593b" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
    + el(600, 300, 70, 36, '#f26a21') + wl([(320, 150), (270, 190), (240, 260)], '#f26a21', 14)
    + T(320, 480, 'magma chamber', 's') + T(600, 380, 'magma stops here', 's') + T(600, 255, 'cools underground', 's').replace('y="255"', 'y="250"') + T(170, 230, 'lava at the surface', 's', 'end').replace('x="170"', 'x="230"').replace('y="230"', 'y="120"'))

# ---------- soil ----------
SO = 'sci.planet-earth.soil-and-crops.L4'
def packed(x0, y0, w, h, r, cols, seed, step=None):
    rnd = random.Random(seed); st = step or r * 2.1; b = ''
    for i in range(int(w / st)):
        for j in range(int(h / st)):
            b += f'<circle cx="{x0 + st / 2 + i * st + rnd.uniform(-1, 1):.1f}" cy="{y0 + st / 2 + j * st + rnd.uniform(-1, 1):.1f}" r="{r * rnd.uniform(.85, 1):.1f}" fill="{rnd.choice(cols)}" stroke="{INK}" stroke-width="{min(1.2, r / 8):.1f}"/>'
    return b
def jar(cx, soil, water_top=None):
    return (rect(cx - 75, 140, 150, 230, '#eaf6ff', 10) + soil + (water(cx - 71, water_top, 142, 366 - water_top, .6) if water_top else '')
            + rect(cx - 75, 140, 150, 230, 'none', 10) + thin(cx, 100, cx, 250, '#f4f4f4', 6) + wl([(cx, 250), (cx - 20, 290), (cx + 25, 320)], '#f4f4f4', 4))
put(SO, 'expl.1', title('Gaps between grains decide the water')
    + jar(140, packed(70, 150, 140, 212, 13, ['#e8c27a', '#d9b27c'], 1)) + jar(400, packed(330, 150, 140, 212, 4, ['#a9794a', '#8a5a2b'], 2, 8), 150)
    + jar(660, packed(590, 150, 140, 212, 4, ['#8a6a3a', '#6b4a2a', '#c9a06a'], 3, 9) + packed(590, 150, 140, 212, 9, ['#a9794a'], 4, 28))
    + ''.join(drop(140 + k * 22 - 22, 410 + (k % 2) * 40, .7) for k in range(3)) + drop(660, 410, .7)
    + T(140, 105, 'sand', 't') + T(400, 105, 'clay', 't') + T(660, 105, 'loam', 't')
    + T(140, 520, 'big gaps:', 's') + T(140, 548, 'water drains fast', 's') + T(400, 520, 'tiny gaps:', 's') + T(400, 548, 'water stays', 's') + T(660, 520, 'in between:', 's') + T(660, 548, 'holds and drains', 's'))
def bed(x, mulch):
    b = rect(x, 360, 300, 150, '#6b4a2a' if mulch else '#a9794a', 6) + (rect(x, 360, 300, 30, '#e8d9a8', 6) if not mulch else '')
    if mulch: b += ''.join(thin(x + 10 + (k * 41) % 270, 352 + (k % 3) * 7, x + 40 + (k * 41) % 270, 348 + (k % 3) * 7, '#e0b13c', 5) for k in range(18))
    n = 2 if mulch else 6
    return b + ''.join(wl(sine(x + 30 + k * (260 // n), 345, 0, 0, 1) + [(x + 30 + k * (260 // n), 330), (x + 20 + k * (260 // n), 290), (x + 40 + k * (260 // n), 250), (x + 30 + k * (260 // n), 215)], '#9bbfe0', 4) for k in range(n))
put(SO, 'expl.4', title('Straw keeps the soil damp')
    + sun(170, 110, 34) + sun(630, 110, 34) + bed(20, False) + bed(480, True)
    + T(170, 545, 'bare: pale, dry top', 's') + T(630, 545, 'straw: dark and damp', 's') + T(170, 585, 'much water escapes', 's').replace('y="585"', 'y="575"') + T(630, 575, 'little water escapes', 's'))
def plant_np(cx, base):
    b = thin(cx, base, cx, base - 200, '#5a9a3a', 10)
    for k, (dx, dy, rot) in enumerate(((-45, -150, -25), (45, -120, 25), (-45, -80, -20), (50, -50, 20))): b += el(cx + dx, base + dy + 40, 48, 20, '#7ab648', rot)
    b += circ(cx, base - 215, 16, '#f4a6b8') + circ(cx, base - 215, 6, YEL)
    return b + ''.join(wl([(cx, base), (cx + dx, base + 40), (cx + dx * 1.4, base + 85)], '#d9b27c', 4) for dx in (-40, -15, 15, 40))
put(SO, 'expl.5', title('N, P and K: three jobs')
    + rect(0, 400, 800, 200, '#a9794a', 0) + plant_np(250, 400)
    + circ(110, 230, 22, GREEN) + T(110, 238, 'N', 't') + thin(132, 230, 200, 250, INK, 3) + T(110, 275, 'leaves', 's')
    + circ(420, 205, 22, ORG) + T(420, 213, 'P', 't') + thin(398, 207, 266, 190, INK, 3) + thin(420, 227, 330, 470, INK, 3) + T(420, 255, 'roots and', 's') + T(420, 281, 'flowers', 's')
    + circ(100, 340, 22, BLUE) + T(100, 348, 'K', 't') + thin(122, 345, 244, 330, INK, 3) + T(100, 385, 'water and health', 's', 'start').replace('x="100"', 'x="40"').replace('y="385"', 'y="385"')
    + rect(520, 190, 220, 260, '#f3e6c8', 10) + T(630, 250, 'fertiliser', 's') + T(630, 345, '10 : 26 : 26', 't') + T(630, 395, 'N : P : K', 's')
    + T(400, 560, 'the three numbers show how much of each', 's'))
def maize(cx, base):
    b = thin(cx, base, cx, base - 270, '#5a9a3a', 14) + el(cx, base - 270, 14, 22, '#e0b13c')
    for k in range(5): b += el(cx + (45 if k % 2 else -45), base - 60 - k * 42, 42, 12, '#7ab648', 25 if k % 2 else -25)
    return b
put(SO, 'expl.8', title('Three sisters: maize, beans, squash')
    + rect(0, 400, 800, 200, '#a9794a', 0) + rect(0, 392, 800, 10, '#6b8f3a', 0)
    + maize(250, 395) + maize(400, 395) + maize(550, 395)
    + wl([(250 + 22 * math.sin(k / 3), 395 - k * 8) for k in range(0, 31)], '#7a3a8a', 5) + wl([(400 - 22 * math.sin(k / 3), 395 - k * 8) for k in range(0, 31)], '#7a3a8a', 5)
    + ''.join(el(x, 385, 70, 18, '#4a9a3a') for x in (150, 330, 480, 650)) + ''.join(circ(x, 372, 10, '#f28c28') for x in (330, 650))
    + ''.join(thin(x, 404, x + dx, 404 + dy, '#d9b27c', 3) for x in (150, 650) for dx, dy in ((-60, 12), (60, 12), (-30, 20), (30, 20)))
    + ''.join(thin(x, 404, x + dx, 404 + dy, '#d9b27c', 3) for x in (250, 400, 550) for dx, dy in ((-40, 55), (40, 55), (-18, 75), (18, 75)))
    + thin(325, 404, 325, 540, '#d9b27c', 5) + ''.join(circ(325 + dx, y, 8, '#f3e6c8') for dx, y in ((-14, 450), (14, 480), (-12, 510)))
    + T(150, 450, 'squash:', 's') + T(150, 478, 'shallow', 's') + T(700, 450, 'maize: middle', 's').replace('x="700"', 'x="640"') + T(325, 570, 'beans: deeper, with lumps', 's').replace('x="325"', 'x="400"')
    + T(590, 150, 'tall: maize', 's', 'start') + T(590, 180, 'climbing: beans', 's', 'start') + T(590, 210, 'on the ground: squash', 's', 'start'))

# ---------- structure of Earth ----------
SE = 'sci.planet-earth.structure-of-earth.L4'
def earth_ball(cx, cy, r, layers=True):
    b = circ(cx, cy, r, '#4a3a2a')
    if layers: b += circ(cx, cy, r * .94, '#f28c28') + circ(cx, cy, r * .55, '#f6c744') + circ(cx, cy, r * .22, '#fff0b0')
    return b
put(SE, 'expl.0', title('We have only scratched the skin')
    + circ(190, 300, 130, '#e8593b') + circ(190, 300, 108, '#fff0c8') + ''.join(el(190 + dx, 300 + dy, 7, 12, '#5a3a2a', k * 20) for k, (dx, dy) in enumerate(((-20, -10), (20, -10), (0, 20))))
    + thin(325, 140, 305, 180, '#8f8f98', 6) + circ(327, 136, 9, RED) + T(190, 480, 'an apple cut in half', 's')
    + earth_ball(600, 300, 130) + thin(600, 300, 600, 170, INK, 3) + thin(590, 170, 610, 170, RED, 7)
    + T(600, 130, '12 km of 6,400 km', 't') + T(600, 480, 'the deepest hole ever drilled', 's') + T(600, 510, 'reaches 12 km', 's'))
def scale_cube(cx, name, f, kg):
    return (rect(cx - 90, 420, 180, 40, '#8f8f98', 8) + rect(cx - 70, 395, 140, 25, '#c9ced8', 4) + rect(cx - 55, 290, 110, 105, f, 8) + T(cx, 350, name, 's')
            + circ(cx, 500, 0, 'none') + rect(cx - 50, 465, 100, 40, '#fff', 8) + T(cx, 495, kg, 't') + T(cx, 270, '1 litre', 's'))
put(SE, 'expl.2', title('Rock and metal are heavier than water')
    + scale_cube(150, 'water', '#7cc4ee', '1 kg') + scale_cube(400, 'granite', '#b5b3b8', '2.7 kg') + scale_cube(650, 'iron', '#6a7080', '7.9 kg')
    + earth_ball(400, 140, 55) + T(400, 80, 'Earth overall: 5.5 kg per litre', 's').replace('y="80"', 'y="95"') * 0
    + T(560, 150, 'whole Earth: 5.5 kg per litre', 's', 'start').replace('x="560"', 'x="470"') + T(400, 570, 'so the inside must be heavier than surface rock', 's'))
def dots_row(y, mode, x0=60, n=14, stop=None):
    b = thin(x0 - 20, y + 62, 760, y + 62, GREY, 2) * 0; xs = []
    for i in range(n):
        x = x0 + i * 46; dx = 14 * math.sin(i * .9) if mode == 'P' else 0; dy = (30 * math.sin(i * .9) if (stop is None or x < stop) else 0) if mode == 'S' else 0
        b += circ(x + dx, y + dy, 11, ORG if mode == 'P' else BLUE)
    return b
put(SE, 'expl.5', title('Two kinds of earthquake wave')
    + T(40, 120, 'P wave: pushes and pulls along the row', 's', 'start') + dots_row(185, 'P') + barrow(60, 240, 700, 240, ORG, 8) + T(400, 280, 'dots bunch and spread', 's')
    + T(40, 340, 'S wave: shakes across the row', 's', 'start') + dots_row(420, 'S', stop=520) + rect(570, 345, 190, 140, '#7cc4ee', 10) + T(665, 420, 'liquid:', 's') + T(665, 448, 'S wave stops', 's')
    + barrow(60, 520, 520, 520, BLUE, 8) + T(300, 565, 'dots move up and down', 's'))
put(SE, 'expl.6', title('A boundary under every continent and ocean')
    + rect(0, 255, 800, 345, '#f28c28', 0) + T(400, 560, 'mantle', 't')
    + '<rect x="0" y="200" width="330" height="55" fill="#4a3a2a"/>' + '<rect x="0" y="145" width="330" height="55" fill="#7cc4ee" opacity=".9"/>'
    + poly([(330, 255), (330, 200), (400, 190), (480, 100), (560, 190), (800, 200), (800, 360), (330, 360)], '#d9cdb8') + poly([(480, 100), (462, 140), (480, 132), (500, 144), (508, 130), (520, 140)], '#fff')
    + '<path d="M0,255 L330,255 L330,360 L800,360" fill="none" stroke="#fff6e0" stroke-width="6" stroke-dasharray="10 8"/>'
    + T(165, 232, 'thin ocean crust', 's') + T(560, 290, 'thick continental crust', 's') + T(165, 130, 'sea', 's') + T(400, 400, 'the boundary found in 1909', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
def ball(cx, cy, r, kind):
    b = circ(cx, cy, r, '#8a7a68')
    if kind == 0:
        rnd = random.Random(2); b += ''.join(f'<circle cx="{cx + rnd.uniform(-.8, .8) * r * .8:.0f}" cy="{cy + rnd.uniform(-.8, .8) * r * .6:.0f}" r="{rnd.randint(4, 8)}" fill="{rnd.choice(["#a9b6c8", "#6a5a48", "#a9b6c8"])}" stroke="{INK}" stroke-width="1.5"/>' for _ in range(24))
    if kind == 1:
        b = circ(cx, cy, r, '#f26a21') + circ(cx, cy, r * .6, '#ffb347') + ''.join(circ(cx + dx, cy + dy, 9, '#3a3a48') for dx, dy in ((-30, -50), (35, -40), (-50, 10), (50, 20), (0, 55))) + ''.join(thin(cx + dx * 1.15, cy + dy * 1.15, cx + dx * .55, cy + dy * .55, INK, 3) for dx, dy in ((-30, -50), (35, -40), (-50, 10), (50, 20), (0, 55)))
    if kind == 2: b = earth_ball(cx, cy, r) + circ(cx, cy, r * .94, 'none') + circ(cx, cy, r * .22, '#c9ced8')
    return b
put(SE, 'expl.12', title('How the Earth got its layers')
    + ball(140, 270, 100, 0) + ball(400, 270, 100, 1) + ball(660, 270, 100, 2) + barrow(250, 270, 290, 270, ORG, 10) + barrow(510, 270, 550, 270, ORG, 10)
    + T(140, 430, 'a mixed ball', 's') + T(140, 458, 'of rock and metal', 's') + T(400, 430, 'hot and soft: heavy', 's') + T(400, 458, 'iron sinks in', 's') + T(660, 430, 'layers:', 's') + T(660, 458, 'metal core, rock above', 's'))
def globe(cx, cy, r, st):
    b = circ(cx, cy, r, '#bfe3f5') + el(cx, cy - r * .62, r * .62, r * .26, '#c9b17a')
    ind = {0: (cx + 8, cy + 14), 1: (cx + 18, cy - 4), 2: (cx + 20, cy - 32), 3: (cx + 20, cy - 32)}[st]
    if st == 0: b += el(cx - r * .35, cy + 4, 24, 40, '#a9c27a') + el(cx + 4, cy + r * .55, 40, 18, '#fff')
    if st == 1: b += el(cx - r * .55, cy + 20, 14, 30, '#a9c27a') + el(cx - r * .05, cy + r * .62, 36, 14, '#fff')
    if st >= 2: b += el(cx - r * .6, cy + 30, 10, 24, '#a9c27a') + el(cx - r * .2, cy + r * .7, 26, 10, '#fff')
    b += poly([(ind[0] - 16, ind[1] - 12), (ind[0] + 16, ind[1] - 12), (ind[0], ind[1] + 24)], RED)
    if st == 3: b += wl([(ind[0] - 36 + k * 8, ind[1] - 20 - 6 * (k % 2)) for k in range(10)], '#fff', 4)
    return b + circ(cx, cy, r, 'none')
GLOBES = ('joined', 'drifting north', 'touching Asia', 'today')
globes = lambda: ''.join(globe(100 + k * 200, 260, 85, k) + T(100 + k * 200, 400, GLOBES[k], 's') for k in range(4)) + T(400, 480, 'India is drawn in red', 's')
put(SE, 'expl.17', title('India travels north') + globes())
put('sci.planet-earth.volcanoes-and-earthquakes.L4', 'expl.7', title('India travels north') + globes())

# ---------- volcanoes and earthquakes ----------
VE = 'sci.planet-earth.volcanoes-and-earthquakes.L4'
def fence_panel(ox, kind, lab):
    b = rect(ox, 130, 240, 320, '#d9c89a', 8) + dashed([(ox + 120, 130), (ox + 120, 450)], RED, 4)
    if kind == 0: b += pline([(ox + 10, 290), (ox + 230, 290)], '#6a4a2a', 6)
    if kind == 1: b += pline([(ox + 10, 290)] + [(ox + 70 + k * 10, 290 - 28 * math.tanh((k - 5) / 2)) for k in range(0, 11)] + [(ox + 230, 262)], '#6a4a2a', 6) + barrow(ox + 60, 230, ox + 60, 180, GREEN, 8) + barrow(ox + 180, 350, ox + 180, 400, GREEN, 8)
    if kind == 2: b += pline([(ox + 10, 250), (ox + 118, 250)], '#6a4a2a', 6) + pline([(ox + 122, 330), (ox + 230, 330)], '#6a4a2a', 6) + barrow(ox + 60, 200, ox + 60, 160, GREEN, 8) + barrow(ox + 180, 380, ox + 180, 420, GREEN, 8)
    return b + T(ox + 120, 490, lab, 's') + ''.join(dot(ox + 10 + k * 55, {0: 290, 1: 262 if k > 2 else 290, 2: 250 if k < 2 else 330}[kind], 7, '#6a4a2a') for k in range(5) if kind == 0 or k in (0, 4))
put(VE, 'expl.3', title('A fence across a fault, seen from above')
    + fence_panel(30, 0, 'straight') + fence_panel(280, 1, 'strain: it bends') + fence_panel(530, 2, 'slip: it breaks') + T(400, 560, 'red dashed line = the fault', 's'))
put(VE, 'expl.8', title('Lava layers like a giant staircase')
    + rect(0, 440, 800, 160, '#3a2a22', 0) + ''.join(circ(80 + k * 90, 470, 14, '#fff') for k in range(8)) + ''.join(thin(80 + k * 90, 485, 80 + k * 90, 520, '#5a9a3a', 5) for k in range(8))
    + ''.join(poly([(150 + k * 42, 440 - k * 55), (650 - k * 42, 440 - k * 55), (650 - k * 42, 385 - k * 55), (150 + k * 42 + 42, 385 - k * 55 + 0)], c) for k, c in enumerate(('#4a4a58', '#5a5a68', '#4a4a58', '#5a5a68', '#4a4a58', '#5a5a68')))
    + T(190, 130, 'many lava flows,', 's') + T(190, 158, 'one on top of another', 's') + T(400, 555, 'black cotton soil from the weathered lava', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
# ---------- colours of fruit and flowers ----------
CF = 'sci.plants.colours-of-fruit-and-flowers.L4'
def tumbler_liq(x, y, col, w=110, h=170):
    return (f'<path d="M{x},{y} L{x + w},{y} L{x + w - 12},{y + h} L{x + 12},{y + h}Z" fill="#eaf6ff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            + f'<path d="M{x + 4},{y + 50} L{x + w - 4},{y + 50} L{x + w - 13},{y + h - 3} L{x + 13},{y + h - 3}Z" fill="{col}" opacity=".9"/>')
def lemon(x, y): return el(x, y, 42, 30, '#f6e04a', -10) + circ(x, y, 14, '#fff3a0')
def spoon_powder(x, y): return rect(x - 8, y - 6, 16, 80, '#c9ced8', 6) + el(x, y - 10, 34, 16, '#c9ced8') + el(x, y - 18, 24, 10, '#fff')
put(CF, 'expl.5', title('Cabbage water changes colour')
    + tumbler_liq(70, 170, '#e86a9a') + lemon(285, 330) + T(125, 400, 'acid', 't') + T(125, 435, 'with lemon', 's')
    + tumbler_liq(345, 170, '#8a4aa8') + T(400, 400, 'neutral', 't') + T(400, 435, 'nothing added', 's')
    + tumbler_liq(620, 170, '#3aa89a') + spoon_powder(750, 270) + T(675, 400, 'base', 't') + T(675, 435, 'white powder (soda)', 's')
    + T(400, 530, 'the pigment in red cabbage is anthocyanin', 's'))
MANGO_STAGES = ('#7ab648', '#b5c84a', '#e6b83a', '#f6a43a')
BAR_ROWS = (('chlorophyll', '#4cb04a', (1, .7, .35, .1)), ('carotenoid', ORG, (.1, .3, .65, .95)), ('starch', '#a9a9b8', (.9, .6, .3, .1)), ('sugar', '#e86a9a', (.1, .3, .65, .95)))
put(CF, 'expl.12', title('A mango ripens, step by step')
    + ''.join(el(300 + k * 140, 160, 44, 56, c, 20) + thin(318 + k * 140, 108, 324 + k * 140, 92, '#6b4a3a', 5) for k, c in enumerate(MANGO_STAGES))
    + ''.join(T(190, 322 + r * 62, name, 's', 'end') + ''.join(rect(255 + k * 140, 300 + r * 62, 90 * v + 6, 26, col, 4) for k, v in enumerate(vals)) for r, (name, col, vals) in enumerate(BAR_ROWS))
    + T(300, 560, 'green', 's') + T(720, 560, 'ripe', 's'))
put(CF, 'expl.13', title('One ripe banana ripens the mangoes')
    + path('M130,260 L670,260 L690,520 L110,520Z', '#d9b27c') + path('M130,260 L670,260 L670,230 L130,230Z', '#c9a06a')
    + pline([(200, 470), (250, 485), (310, 470), (360, 430)], INK, 36) + pline([(200, 470), (250, 485), (310, 470), (360, 430)], '#f6d84a', 28)
    + ''.join(el(480 + k * 70, 440 - k * 22, 36, 44, '#7ab648', 20) for k in range(3))
    + ''.join(wl(sine(330 + k * 25, 320 + k * 50, 130, 8, 40, k), '#9bbfe0', 4) for k in range(3))
    + T(250, 500, 'ripe banana', 's').replace('y="500"', 'y="495"') + T(580, 500, 'green mangoes', 's') + T(400, 170, 'a gas called ethylene drifts across', 's') + T(400, 570, 'in a closed bag the gas stays and speeds ripening', 's'))

# ---------- inside plants ----------
IP = 'sci.plants.inside-plants.L4'
put(IP, 'expl.0', title('A leaf is made of tiny rooms')
    + el(190, 330, 150, 80, '#5fae4a', -20) + thin(280, 270, 440, 190, INK, 3) + thin(250, 340, 480, 410, INK, 3) + T(190, 470, 'hibiscus leaf', 's')
    + circ(560, 170, 100, '#fff') + ''.join(rect(485 + i * 30, 95 + j * 30, 28, 28, '#9bd36b', 3) for i in range(5) for j in range(5)) + circ(560, 170, 100, 'none') + T(560, 300, 'packed together like boxes', 's')
    + circ(580, 470, 100, '#fff') + rect(510, 400, 140, 140, '#9bd36b', 8) + ''.join(circ(540 + (k % 3) * 40, 435 + (k // 3) * 55, 13, '#2e8a3a') for k in range(6)) + T(580, 580, 'one room, with green dots', 's').replace('y="580"', 'y="582"'))
put(IP, 'expl.2', title('Animal cell and plant cell')
    + circ(200, 300, 110, '#f4b6c6') + circ(200, 300, 38, '#c46f8a') + T(200, 470, 'animal cell: soft, round', 's') + T(200, 500, 'no wall', 's')
    + rect(430, 180, 300, 240, '#c9a06a', 6) + rect(446, 196, 268, 208, '#e8f3e0', 60) + circ(580, 300, 50, '#c46f8a')
    + T(580, 470, 'plant cell: a balloon', 's') + T(580, 500, 'pressed inside a stiff box', 's') + T(580, 150, 'cell wall', 's') + thin(540, 162, 480, 186, INK, 3))
def cell_row(y, sac_h, droop):
    b = ''.join(rect(120 + k * 110, y, 100, 120, '#e9e9d0', 4) + rect(130 + k * 110, y + (120 - sac_h) / 2, 80, sac_h, '#4aa3df', 20) for k in range(5))
    return b + (path(f'M110,{y - 20} Q250,{y - 60} 400,{y - 25} T690,{y + 20}', '#5fae4a') if droop else rect(110, y - 40, 580, 22, '#5fae4a', 10))
put(IP, 'expl.4', title('Water-filled cells hold the leaf up')
    + cell_row(150, 100, False) + T(400, 95, 'full cells: the leaf stands flat', 's') + cell_row(400, 40, True) + T(400, 335, 'shrunken cells: the leaf droops', 's'))
def bundle_ring(cx, cy, rr): return ''.join(circ(cx + rr * math.cos(math.radians(k * 30)), cy + rr * math.sin(math.radians(k * 30)), 26, '#7a5a30') + circ(cx + rr * math.cos(math.radians(k * 30)), cy + rr * math.sin(math.radians(k * 30)), 10, '#7cc4ee') for k in range(12))
put(IP, 'expl.6', title('A slice across a young stem')
    + circ(380, 310, 220, '#6bbf4a') + circ(380, 310, 195, '#e5f3d8') + bundle_ring(380, 310, 130)
    + thin(590, 170, 560, 215, INK, 3) + T(600, 165, 'outer skin', 's', 'start') + T(560, 330, 'pale packing', 's', 'start') + thin(555, 325, 400, 320, INK, 3)
    + T(580, 480, 'ring of pipe bundles', 's', 'start').replace('x="580"', 'x="560"') + thin(555, 472, 480, 420, INK, 3))
def leaf_skin():
    rnd = random.Random(4); v = [[(110 + i * 72 + rnd.uniform(-12, 12), 100 + j * 70 + rnd.uniform(-12, 12)) for i in range(9)] for j in range(7)]
    guards = {(2, 1), (5, 2), (1, 4), (6, 4), (4, 0)}; b = ''
    for j in range(6):
        for i in range(8):
            b += poly([v[j][i], v[j][i + 1], v[j + 1][i + 1], v[j + 1][i]], '#e8f3e0')
            if (i, j) in guards:
                cx = (v[j][i][0] + v[j + 1][i + 1][0]) / 2; cy = (v[j][i][1] + v[j + 1][i + 1][1]) / 2
                b += el(cx - 11, cy, 10, 24, '#4cb04a') + el(cx + 11, cy, 10, 24, '#4cb04a')
    return b
put(IP, 'expl.7', title('Leaf skin under a microscope') + leaf_skin() + T(400, 565, 'pairs of bean-shaped cells sit among the clear skin cells', 's'))
def stoma(cx, cy, open_):
    if open_: return sc('<path class="o" d="M-6,-62 Q-70,0 -6,62 Q-30,0 -6,-62Z" fill="#4cb04a"/><path class="o" d="M6,-62 Q70,0 6,62 Q30,0 6,-62Z" fill="#4cb04a"/>', cx, cy)
    return sc(el(-14, 0, 14, 62, '#4cb04a') + el(14, 0, 14, 62, '#4cb04a'), cx, cy)
put(IP, 'expl.8', title('How a pore opens and closes')
    + rect(60, 130, 320, 330, '#e8f3e0', 10) + stoma(220, 295, False) + T(220, 500, 'closed: slack guard cells touch', 's')
    + rect(420, 130, 320, 330, '#e8f3e0', 10) + stoma(580, 295, True) + T(580, 500, 'open: swollen guard cells', 's')
    + barrow(450, 190, 520, 240, BLUE, 10) + barrow(710, 190, 650, 240, BLUE, 10) + T(580, 165, 'water in', 's'))
def leaf_section(label_in, label_out, xin=400, xout=590):
    b = rect(80, 140, 640, 60, '#e8f3e0', 6) + rect(80, 200, 640, 130, '#7ab648', 0) + rect(80, 330, 640, 50, '#e8f3e0', 6) + rect(378, 326, 44, 60, CREAM, 0)
    b += ''.join(circ(110 + k * 56, 262, 24, '#4cb04a') for k in range(11) if abs(110 + k * 56 - 400) > 40)
    b += '<path class="o" d="M372,330 Q340,355 372,382 Q382,355 380,330Z" fill="#4cb04a"/><path class="o" d="M428,330 Q460,355 428,382 Q418,355 420,330Z" fill="#4cb04a"/>'
    return (b + barrow(385, 515, 385, 395, RED, 14) + T(xin, 550, label_in, 's')
            + ''.join(barrow(425, 395, x, y, BLUE, 8) for x, y in ((450, 505), (530, 495), (600, 460))) + T(xout, 550, label_out, 's'))
put(IP, 'expl.9', title('One open pore: carbon dioxide in, water out') + leaf_section('carbon dioxide in', 'water vapour out', 300, 590))
put(IP, 'expl.11', title('Xylem: a pipe with strong, ringed walls')
    + rect(335, 120, 130, 380, '#bfe3f5', 4) + thin(335, 120, 335, 500, '#7a5a30', 12) + thin(465, 120, 465, 500, '#7a5a30', 12) + ''.join(thin(329, y, 471, y, '#7a5a30', 6) for y in range(140, 500, 46))
    + ''.join(barrow(400 + dx, 490, 400 + dx, 150, BLUE, 14) for dx in (-30, 30))
    + T(490, 300, 'thick ringed walls', 's', 'start') + T(490, 360, 'no end walls:', 's', 'start') + T(490, 388, 'one long open pipe', 's', 'start') + T(400, 560, 'water goes up', 's'))
put(IP, 'expl.12', title('Phloem: living cells that carry sugar')
    + ''.join(rect(345, 150 + k * 80, 110, 80, '#fff1c9', 6) + circ(400, 190 + k * 80, 12, '#e0b13c') for k in range(4)) + ''.join(thin(345, y, 455, y, INK, 5) for y in (230, 310, 390))
    + sc(circ(0, 0, 40, RED) + thin(0, -40, 0, -56, '#5a9a3a', 6), 400, 105, .8) + ''.join(thin(400 + dx, 470, 400 + dx * 1.6, 535, '#d9b27c', 6) for dx in (-30, 0, 30)) + T(400, 575, 'root', 's')
    + barrow(300, 190, 300, 460, ORG, 14) + barrow(500, 460, 500, 190, ORG, 14)
    + T(280, 330, 'sugar down', 's', 'end') + T(280, 358, 'to the root', 's', 'end') + T(520, 330, 'sugar up', 's', 'start') + T(520, 358, 'to the fruit', 's', 'start'))
put(IP, 'expl.15', title('The tip of a root')
    + poly([(300, 100), (500, 100), (500, 250), (470, 420), (400, 500), (330, 420), (300, 250)], '#f3e6c8')
    + ''.join(rect(310 + i * 46, 110 + j * 70, 44, 66, '#bfe3b0', 2) for i in range(4) for j in range(2))
    + ''.join(rect(310 + i * 46, 252 + j * 40, 44, 38, '#cfe8a8', 2) for i in range(4) for j in range(2))
    + ''.join(rect(340 + i * 28, 340 + j * 24, 26, 22, '#7ab648', 2) for i in range(4) for j in range(3) if not (j == 2 and i in (0, 3)))
    + ''.join(thin(300, y, 230, y - 14, '#d9b27c', 4) + thin(500, y, 570, y - 14, '#d9b27c', 4) for y in (130, 190, 250))
    + T(30, 140, 'skin cells with', 's', 'start') + T(30, 168, 'root hairs', 's', 'start') + T(590, 330, 'long, stretched', 's', 'start').replace('x="590"', 'x="530"') + T(530, 358, 'cells', 's', 'start')
    + T(560, 440, 'tiny dividing cells', 's', 'start').replace('x="560"', 'x="500"') + T(500, 468, 'at the tip', 's', 'start'))

# ---------- plant senses ----------
PS = 'sci.plants.plant-senses.L4'
def curved_stem(x, y, dx, h, w=12, col='#7ab648'):
    p = [(x + dx * (k / 20) ** 2, y - h * k / 20) for k in range(21)]
    return pline(p, INK, w + 6) + pline(p, col, w) + circ(p[-1][0], p[-1][1], w * .75, '#9bd36b')
def mimosa(x, y, folded):
    b = thin(x, y, x, y - 150, '#6a8a3a', 7)
    for k in range(6):
        yy = y - 25 - k * 22
        for sd in (-1, 1):
            b += el(x + sd * 8, yy + 14, 5, 16, '#5fae4a', sd * 8) if folded else el(x + sd * 24, yy, 22, 7, '#5fae4a', -sd * 8)
    return b
put(PS, 'expl.1', title('Slow bending and quick folding')
    + rect(30, 100, 350, 400, '#fff', 12) + rect(30, 430, 350, 70, '#a9794a', 0) + curved_stem(130, 430, 70, 230)
    + clock(300, 190, 44, .35) + T(300, 270, 'hours', 't') + T(205, 540, 'a seedling bends slowly', 's')
    + rect(420, 100, 350, 400, '#fff', 12) + rect(420, 430, 350, 70, '#a9794a', 0) + mimosa(500, 430, False) + mimosa(630, 430, True)
    + clock(710, 190, 44, .02) + T(710, 270, '1 second', 't') + T(595, 540, 'touch-me-not folds quickly', 's')
    + T(500, 120, 'open', 's') + T(630, 120, 'folded', 's'))
def lamp(x, y, col='#f6c744'): return path(f'M{x},{y} L{x + 50},{y} L{x + 36},{y + 36} L{x + 14},{y + 36}Z', col) + thin(x + 25, y + 36, x + 25, y + 100, INK, 8) + rect(x, y + 100, 50, 12, '#8f8f98', 3)
def seedling_set(x, label, cap=None, collar=False):
    bend = 0 if cap == 'dark' else -60
    b = curved_stem(x, 480, bend, 220, 14)
    if cap == 'dark': b += rect(x - 14, 250, 28, 38, '#3a3a48', 3)
    if cap == 'clear': b += rect(x - 86, 240, 28, 38, '#e8f3fa', 3)
    if collar: b += rect(x - 14, 440, 28, 26, '#3a3a48', 3)
    return b + T(x, 540, label, 's')
put(PS, 'expl.2', title('Which part senses the light?')
    + lamp(40, 220) + ''.join(thin(110, 240 + k * 22, 160, 240 + k * 22, '#f6c744', 4) for k in range(3))
    + seedling_set(300, 'bare') + seedling_set(440, 'dark cap', 'dark') + seedling_set(580, 'clear cap', 'clear') + seedling_set(720, 'dark collar', None, True)
    + T(460, 130, 'light comes from the left', 's') + T(400, 585, 'only the dark-capped tip stays straight', 's'))
put(PS, 'expl.3', title('Shade side grows longer')
    + sun(690, 200, 44) + barrow(620, 270, 520, 290, ORG, 12) + T(690, 300, 'light', 's')
    + ''.join(rect(320, 100 + k * 70, 70, 66, '#bfe3b0', 3) for k in range(6)) + ''.join(rect(392, 100 + k * 70 + 17, 70, 32, '#bfe3b0', 3) for k in range(6))
    + ''.join(dot(340 + (k * 17) % 30, 120 + k * 60, 6, RED) for k in range(7))
    + T(300, 220, 'shade side:', 's', 'end') + T(300, 248, 'hormone gathers,', 's', 'end') + T(300, 276, 'cells grow long', 's', 'end') + T(300, 360, 'red dots = auxin', 's', 'end')
    + T(480, 470, 'lit side: short cells', 's', 'start') + T(400, 565, 'the longer side pushes the tip towards the light', 's'))
put(PS, 'expl.4', title('Seedlings prefer blue light')
    + lamp(60, 150, '#4aa3df') + lamp(690, 150, '#e8593b')
    + ''.join(thin(115, 170 + k * 22, 190, 170 + k * 22, '#4aa3df', 5) for k in range(3)) + ''.join(thin(685, 170 + k * 22, 610, 170 + k * 22, '#e8593b', 5) for k in range(3))
    + rect(250, 480, 300, 40, '#a9794a', 6) + curved_stem(400, 480, -95, 260, 16)
    + T(85, 330, 'blue', 't') + T(715, 330, 'red', 't') + T(400, 570, 'it bends clearly towards the blue lamp', 's'))
def statolith_root(cx, cy, low):
    b = poly([(cx - 90, cy - 150), (cx + 90, cy - 150), (cx + 90, cy + 30), (cx, cy + 130), (cx - 90, cy + 30)], '#f3e6c8')
    for i in range(4):
        for j in range(3):
            x0, y0 = cx - 80 + i * 40, cy - 140 + j * 50; b += rect(x0, y0, 40, 50, '#e9f2d0', 2)
            b += ''.join(dot(x0 + 10 + d * 10, y0 + 40 - (d % 2) * 7, 4.5, '#4a2a6a') for d in range(3)) if low == 'down' else ''.join(dot(x0 + 6 + (d % 2) * 7, y0 + 10 + d * 15, 4.5, '#4a2a6a') for d in range(3))
    return b
put(PS, 'expl.9', title('Heavy grains tell the root which way is down')
    + statolith_root(210, 300, 'down') + T(210, 500, 'grains rest on the low side', 's')
    + g(statolith_root(0, 0, 'side'), 590, 300, 1, -90) + T(590, 500, 'tilt the root: the grains slide', 's') + T(590, 528, 'to the new low side', 's'))

# ---------- plant variety ----------
PV = 'sci.plants.plant-variety.L4'
put(PV, 'expl.14', title('A pot: soil, water, air and roots')
    + '<path class="o" d="M200,150 L600,150 L560,490 L240,490Z" fill="#8a5a2b"/>'
    + packed(214, 158, 372, 320, 14, ['#c9a06a', '#a9794a', '#d9b27c'], 3, 33)
    + ''.join(dot(x, y, 8, '#4aa3df') for x, y in ((250, 220), (300, 290), (380, 360), (470, 250), (520, 330), (330, 420), (430, 430))) + ''.join(dot(x, y, 7, '#fff') for x, y in ((280, 330), (360, 240), (450, 330), (510, 420), (270, 410)))
    + ''.join(pline([(400, 150), (400 + dx, 230), (400 + dx * 1.4, 330 + k * 20)], '#fff6e0', 5) for dx, k in ((-60, 0), (0, 4), (60, 1), (-100, 3)))
    + rect(370, 480, 60, 22, CREAM, 3) + T(400, 530, 'drainage hole', 's') + T(100, 300, 'blue: water', 's', 'start') + T(100, 330, 'white: air', 's', 'start') + T(400, 105, 'roots need air as well as water', 's'))
put(PV, 'expl.15', title('Roots from a cutting')
    + tumbler_liq(260, 280, '#7cc4ee', 150, 240)
    + pline([(335, 100), (330, 250), (335, 380)], INK, 12) + pline([(335, 100), (330, 250), (335, 380)], '#7ab648', 6)
    + ''.join(poly([(335 + 12 * sd, 150 + k * 60), (335 + 70 * sd, 120 + k * 60), (335 + 45 * sd, 190 + k * 60)], '#5fae4a') for k, sd in ((0, -1), (1, 1)))
    + ''.join(thin(335, 380, 335 + dx, 380 + dy, '#fff', 5) for dx, dy in ((-40, 50), (-10, 80), (30, 60), (50, 30)))
    + circ(620, 280, 130, '#fff') + pline([(540, 230), (700, 230)], INK, 22) + pline([(540, 230), (700, 230)], '#7ab648', 14) + ''.join(pline([(620 + dx * .2, 240), (620 + dx, 330 + (k % 2) * 20), (620 + dx * 1.3, 380 + k * 10)], '#fff6e0', 7) for dx, k in ((-60, 0), (-20, 1), (25, 2), (65, 3)))
    + thin(410, 330, 520, 290, INK, 3) + T(620, 450, 'white roots grow', 's') + T(620, 478, 'out of the node', 's') + T(335, 570, 'money plant cutting in water', 's'))

# ---------- water transport ----------
WT = 'sci.plants.water-transport.L4'
def wcell(x, plump):
    b = rect(x, 150, 300, 260, '#c9a06a', 10) + rect(x + 14, 164, 272, 232, '#e8f3e0', 14)
    return b + (rect(x + 14, 164, 272, 232, '#bfe3f5', 14) + circ(x + 150, 280, 40, '#c46f8a') if plump else rect(x + 60, 200, 180, 160, '#bfe3f5', 40) + circ(x + 150, 280, 34, '#c46f8a'))
put(WT, 'expl.1', title('Water crosses the skin of a cell')
    + wcell(60, True) + ''.join(barrow(x, 100, x, 190, BLUE, 10) for x in (140, 210, 280)) + T(210, 450, 'water moves in: cell is plump', 's')
    + wcell(440, False) + barrow(500, 280, 450, 280, BLUE, 10) + barrow(700, 280, 750, 280, BLUE, 10) + barrow(590, 215, 590, 170, BLUE, 10)
    + T(590, 450, 'water moves out: cell shrinks', 's') + T(590, 480, 'and pulls away from its wall', 's'))
put(WT, 'expl.2', title('Root hairs reach between soil grains')
    + rect(0, 100, 800, 500, '#a9794a', 0) + ''.join(circ(60 + (k * 113) % 700, 130 + (k * 71) % 420, 20 + (k % 3) * 6, ['#c9a06a', '#8a5a2b', '#d9b27c'][k % 3]) for k in range(26))
    + rect(330, 100, 140, 500, '#f3e6c8', 6) + rect(385, 100, 30, 500, '#4aa3df', 0) + ''.join(thin(330, y, 470, y, INK, 2) for y in range(150, 600, 50))
    + ''.join(thin(330, y, 250, y - 25, '#fff6e0', 5) + thin(470, y, 550, y - 25, '#fff6e0', 5) for y in (180, 260, 340, 420, 500))
    + ''.join(barrow(300, y - 10, 372, y + 10, BLUE, 7) + barrow(500, y - 10, 428, y + 10, BLUE, 7) for y in (200, 330, 460))
    + T(150, 560, 'root hairs', 's') + T(650, 540, 'water crosses the cells', 's') + T(650, 568, 'into the central tube', 's'))
put(WT, 'expl.5', title('Vapour leaves through the pore') + leaf_section('carbon dioxide in', 'water vapour out', 300, 590))
put(WT, 'expl.6', title('Guard cells open and close the pore')
    + rect(60, 130, 320, 330, '#e8f3e0', 10) + stoma(220, 295, True) + T(220, 500, 'plump: the pore is open', 's')
    + rect(420, 130, 320, 330, '#e8f3e0', 10) + stoma(580, 295, False) + T(580, 500, 'flat: the pore is shut', 's'))
put(WT, 'expl.9', title('Two sets of pipes in a stem')
    + rect(280, 100, 240, 440, '#8a5a2b', 6) + rect(310, 100, 180, 440, '#e8f3e0', 0) + rect(380, 100, 40, 440, '#4aa3df', 0) + ''.join(rect(x, 100, 14, 440, '#e0b13c', 0) for x in (290, 496))
    + rect(280, 330, 240, 36, CREAM, 0) + el(285, 322, 20, 18, '#e0b13c') + el(515, 322, 20, 18, '#e0b13c')
    + T(265, 180, 'gold: sugar pipes', 's', 'end') + T(535, 180, 'blue: water pipes', 's', 'start')
    + T(260, 322, 'ring cut', 's', 'end') + T(550, 295, 'sugar swells', 's', 'start') + T(550, 323, 'above the cut', 's', 'start'))
put(WT, 'expl.4', title('Water goes down a long staircase')
    + ''.join(poly([(40 + k * 130, 150 + k * 45), (40 + (k + 1) * 130, 150 + k * 45), (40 + (k + 1) * 130, 560), (40 + k * 130, 560)], c) for k, c in enumerate(('#8a5a2b', '#d9b27c', '#7ab648', '#5fae4a')))
    + ''.join(T(105 + k * 130, 210 + k * 45, n, 's') for k, n in enumerate(('wet soil', 'root', 'stem', 'leaf')))
    + poly([(560, 330), (560, 560), (800, 560), (800, 330)], '#f4e6c8') + T(680, 440, 'dry air:', 't') + T(680, 475, 'a huge drop', 's')
    + ''.join(drop(105 + k * 130, 115 + k * 45, .6) for k in range(4)) + T(400, 590, 'small steps in the plant, one huge cliff at the leaf', 's'))

# ---------- what plants need ----------
WN = 'sci.plants.what-plants-need.L4'
def leafy(x, base, lower, upper, veins=False):
    b = thin(x, base, x, base - 230, '#5a9a3a', 10)
    for dy, col in ((-30, lower), (-80, lower), (-140, upper), (-190, upper)):
        for sd in (-1, 1):
            b += el(x + sd * 50, base + dy, 45, 18, col, -sd * 20)
            if veins: b += thin(x + sd * 15, base + dy, x + sd * 85, base + dy - 12, '#4aa04a', 3) if sd > 0 else thin(x - 15, base + dy, x - 85, base + dy - 12, '#4aa04a', 3)
    return b
put(WN, 'expl.3', title('Pale leaves tell what is missing')
    + rect(0, 480, 800, 120, '#a9794a', 0)
    + leafy(200, 480, '#e8e07a', '#5fae4a') + T(200, 530, 'not enough nitrogen:', 's') + T(200, 558, 'old, lower leaves pale', 's')
    + leafy(600, 480, '#5fae4a', '#e8e07a', True) + T(600, 530, 'not enough iron:', 's') + T(600, 558, 'young top leaves pale,', 's') + T(600, 586, 'veins stay green', 's')
    + T(200, 130, 'tomato', 't') + T(600, 130, 'lemon', 't'))
put(WN, 'expl.5', title('Roots in water still need air')
    + rect(250, 230, 300, 280, '#eaf6ff', 14) + water(254, 330, 292, 176, .85) + rect(250, 230, 300, 280, 'none', 14)
    + rect(300, 210, 200, 26, '#c9a06a', 6) + pline([(400, 80), (400, 210)], INK, 14) + pline([(400, 80), (400, 210)], '#7ab648', 8)
    + el(340, 130, 50, 20, '#5fae4a', -20) + el(460, 120, 50, 20, '#5fae4a', 20)
    + ''.join(thin(400 + dx * .3, 236, 400 + dx, 320 + k * 25, '#fff', 6) for dx, k in ((-70, 1), (-30, 4), (10, 2), (60, 3), (100, 0)))
    + el(470, 480, 30, 12, '#a9a9b8') + ''.join(circ(460 + k * 12, 440 - k * 25, 6 + k, '#fff').replace('class="o"', 'class="o" opacity=".8"') for k in range(4))
    + T(400, 570, 'a bubble stone adds air to the water', 's') + T(570, 400, 'bubbles', 's', 'start') + T(240, 420, 'white roots', 's', 'end'))
def heap(x, y):
    b = f'<path class="o" d="M{x - 90},{y} Q{x - 50},{y - 90} {x},{y - 100} Q{x + 50},{y - 90} {x + 90},{y}Z" fill="#b9a060"/>'
    return b + ''.join(el(x - 40 + k * 28, y - 30 - (k % 2) * 25, 18, 8, ['#c9733a', '#8a6a3a', '#7ab648'][k % 3], k * 30) for k in range(4))
put(WN, 'expl.9', title('Waste becomes compost')
    + heap(130, 400) + T(130, 440, 'dry leaves and peels', 's') + barrow(235, 340, 285, 340, ORG, 10)
    + rect(290, 280, 220, 140, '#6b4a2a', 10) + ''.join(pline(sine(300, 310 + k * 30, 190, 8, 50, k), '#fff6e0', 3) for k in range(3)) + ''.join(el(330 + k * 80, 330 + (k % 2) * 40, 28, 7, '#e8a6a0', 20) for k in range(3))
    + T(400, 460, 'worms and fungus threads', 's') + T(400, 488, 'break it down', 's') + barrow(515, 340, 565, 340, ORG, 10)
    + '<path class="o" d="M590,380 L740,380 L722,500 L608,500Z" fill="#c0574a"/>' + rect(600, 330, 130, 55, '#3a2a22', 8)
    + ''.join(thin(665 + dx, 330, 665 + dx * 1.3, 280, '#5a9a3a', 5) + el(665 + dx * 1.5, 275, 18, 8, '#7ab648', 20) for dx in (-30, 0, 30))
    + T(665, 540, 'dark, crumbly compost', 's'))
put(WN, 'expl.12', title('Roots grow towards what they need')
    + rect(0, 110, 800, 490, '#a9794a', 0)
    + el(250, 330, 90, 60, '#a2a2aa') + el(260, 320, 50, 30, '#b8b8c0') + el(600, 400, 130, 80, '#5a3a22')
    + pline([(330, 110), (330, 200), (312, 280), (360, 380), (440, 420), (530, 420)], INK, 16) + pline([(330, 110), (330, 200), (312, 280), (360, 380), (440, 420), (530, 420)], '#fff6e0', 9)
    + ''.join(pline([(480 + k * 15, 420), (500 + k * 15, 450 + (k % 2) * 25), (490 + k * 15, 480 + k * 10)], '#fff6e0', 5) for k in range(6))
    + T(250, 440, 'rock: the root bends away', 's').replace('y="440"', 'y="445"') + T(600, 500, 'rich soil: it branches', 's') + T(600, 530, 'and spreads', 's'))

# ---------- plant life cycle, photosynthesis ----------
PL = 'sci.seeds-and-life-cycles.plant-life-cycle.L4'
RING_W = (14, 20, 12, 8, 16, 26, 10, 6, 14, 22, 12, 18)
RING_EDGE = [20 + sum(RING_W[:k + 1]) for k in range(len(RING_W))]
def ring_point(k, deg): return pol(300, 320, RING_EDGE[k] - RING_W[k] / 2, deg)
put(PL, 'expl.14', title('A tree keeps a diary in its rings')
    + circ(300, 320, 225, '#6b4a2a') + ''.join(circ(300, 320, rr, '#e5c79a' if k % 2 else '#d9b27c') for k, rr in reversed(list(enumerate(RING_EDGE)))) + circ(300, 320, 20, '#a9794a')
    + thin(*ring_point(5, 50), 540, 170, INK, 3) + T(550, 160, 'wide ring:', 's', 'start') + T(550, 188, 'a good rain year', 's', 'start')
    + thin(*ring_point(7, 110), 540, 400, INK, 3) + T(550, 395, 'narrow ring:', 's', 'start') + T(550, 423, 'a drought year', 's', 'start')
    + T(300, 590, 'bark is the dark outer edge', 's'))
PH = 'sci.plants.photosynthesis.L4'
def frond_tree(x, y, s=1):
    b = rect(-8, -90, 16, 90, '#7a5a30', 3) + ''.join(pline([(0, -90), (sd * 40, -125 + k * 8), (sd * 70, -105 + k * 14)], '#4cb04a', 8) for sd in (-1, 1) for k in range(3))
    return sc(b, x, y, s)
put(PH, 'expl.11', title('From swamp forest to power station')
    + rect(30, 120, 170, 330, '#cfe8d8', 10) + frond_tree(70, 380) + frond_tree(150, 390, .8) + T(115, 480, 'swamp forest', 's') + T(115, 508, 'giant ferns', 's')
    + barrow(205, 280, 235, 280, ORG, 10) + rect(240, 120, 170, 330, '#8a5a2b', 10) + rect(240, 120, 170, 90, '#c9a06a', 10) + rect(240, 210, 170, 60, '#a9794a', 0) + ''.join(el(280 + k * 50, 330, 20, 8, '#4cb04a') for k in range(3)) + T(325, 480, 'buried under', 's') + T(325, 508, 'rock layers', 's')
    + barrow(415, 280, 445, 280, ORG, 10) + rect(450, 120, 170, 330, '#a9794a', 10) + rect(450, 270, 170, 50, '#2a2a30', 0) + T(535, 480, 'a seam of coal', 's') + T(535, 508, 'black and hard', 's')
    + barrow(625, 280, 655, 280, ORG, 10) + rect(660, 300, 120, 150, '#8f8f98', 6) + rect(700, 180, 40, 120, '#b0b0b8', 4) + ''.join(el(720 + k * 22, 150 - k * 30, 24 + k * 5, 18, '#c9ced8') for k in range(3)) + T(720, 480, 'power station', 's') + T(720, 508, 'burns the coal', 's'))

# ---------- pollination ----------
PO = 'sci.seeds-and-life-cycles.pollination.L4'
put(PO, 'expl.0', title('Inside a hibiscus flower')
    + el(400, 230, 85, 120, '#d94a30') + el(270, 250, 150, 70, '#e8593b', -35) + el(530, 250, 150, 70, '#e8593b', 35)
    + rect(375, 190, 50, 260, '#f3e6c8', 12) + el(400, 440, 62, 52, '#f6d57a')
    + ''.join(circ(380 + (k % 3) * 20, 425 + (k // 3) * 22, 7, '#c9733a') for k in range(6))
    + ''.join(circ(400 + 10 * sd, 300 + k * 20, 10, '#f6c744') for k, sd in ((0, -2), (1, 2), (2, -2), (3, 2)))
    + ''.join(circ(400 + dx, 175, 11, '#e8593b') for dx in (-24, -8, 8, 24)) + dashed([(425, 300), (500, 250), (430, 190)], BLUE, 4)
    + T(470, 175, 'stigma: catches pollen', 's', 'start') + T(480, 310, 'anthers: make pollen', 's', 'start') + T(480, 470, 'ovules: become seeds', 's', 'start')
    + T(400, 570, 'pollen travels from anther to stigma', 's'))
put(PO, 'expl.9', title('A lantana flower cluster from above')
    + ''.join(circ(400 + r * math.cos(a), 300 + r * math.sin(a), 23, '#f4a6b8' if r > 100 else '#f6c744') for r, n in ((0, 1), (50, 6), (95, 12), (140, 18)) for a in [k * 2 * math.pi / n for k in range(n)])
    + sc(butterfly(0, 0, .8), 430, 215) + thin(430, 230, 400, 290, INK, 3)
    + T(110, 120, 'older flowers: pink', 's', 'start') + T(110, 540, 'new flowers: yellow, in the centre', 's', 'start') + T(400, 580, 'the colour tells a butterfly which flowers still have nectar', 's'))
def pollen_event(x, y, kind):
    if kind == 'cone': return poly([(x, y - 50), (x + 30, y), (x - 30, y)], '#8a5a2b') + ''.join(thin(x - 20 + k * 14, y - 12, x - 10 + k * 14, y - 30, INK, 2) for k in range(3))
    if kind == 'beetle': return el(x, y, 36, 22, '#3a3a48') + thin(x, y - 22, x, y + 22, '#fff', 3) + thin(x + 30, y - 8, x + 48, y - 22, INK, 3)
    if kind == 'flower': return ''.join(el(x + 28 * math.cos(a), y + 28 * math.sin(a), 16, 10, '#fff', math.degrees(a)) for a in [k * 1.26 for k in range(5)]) + circ(x, y, 10, YEL)
    return circ(x, y, 50, '#e8a43a') + el(x, y, 22, 12, '#f6c744') + thin(x - 8, y - 12, x - 8, y + 12, INK, 3) + thin(x + 6, y - 12, x + 6, y + 12, INK, 3)
put(PO, 'expl.15', title('Pollinators before and after flowers')
    + thin(60, 330, 740, 330, INK, 6) + ''.join(thin(x, 318, x, 342, INK, 5) + T(x, 375, f'{m}', 't') for x, m in ((130, 165), (350, 130), (600, 100))) + T(400, 410, 'million years ago', 's')
    + pollen_event(110, 250, 'cone') + pollen_event(170, 250, 'beetle') + T(140, 170, 'beetles visit', 's') + T(140, 198, 'cone plants', 's')
    + pollen_event(350, 250, 'flower') + T(350, 170, 'first small', 's') + T(350, 198, 'flower', 's')
    + pollen_event(600, 250, 'amber') + T(600, 170, 'a bee caught', 's') + T(600, 198, 'in amber', 's') + T(400, 540, 'bees came after the first flowers', 's'))
put(PO, 'expl.3', title('Tape grass pollinates on the water')
    + water(0, 250, 800, 350, .85) + thin(0, 250, 800, 250, BLUE, 4) + rect(0, 540, 800, 60, '#a9794a', 0)
    + ''.join(pline([(120 + k * 70, 540), (110 + k * 70, 430), (130 + k * 70, 330)], '#4cb04a', 10) for k in range(6))
    + pline([(500, 540), (440, 480), (520, 420), (460, 350), (500, 270)], '#4cb04a', 6) + circ(500, 255, 26, '#f4f6fa') + circ(500, 255, 8, YEL)
    + ''.join(path(f'M{x - 22},{250} Q{x},{272} {x + 22},{250} Q{x},{244} {x - 22},{250}Z', '#f3e6c8') for x in (200, 280, 360)) + ''.join(thin(x - 6, 248, x - 6, 232, INK, 3) for x in (200, 280, 360))
    + T(280, 185, 'tiny male flowers float', 's') + T(280, 213, 'like boats', 's') + T(500, 150, 'seed flower on a long stalk', 's'))

# ---------- seed dispersal ----------
SD = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
def little_tree(x, y, s=1): return sc(rect(-14, -80, 28, 80, '#7a5a30', 3) + circ(0, -130, 70, '#4cb04a') + circ(-45, -100, 45, '#5fae4a') + circ(45, -100, 45, '#5fae4a'), x, y, s)
def seed_dot(x, y): return el(x, y, 10, 6, '#c98f5a', -20)
put(SD, 'expl.0', title('Four ways to leave the parent')
    + ground(500, '#a9c27a') + little_tree(400, 500)
    + dashed([(400, 330), (220, 190), (120, 120)], INK) + el(100, 110, 28, 14, '#d9a066') + thin(90, 104, 70, 90, INK, 3) + seed_dot(220, 190) + T(110, 60, 'by a bird', 's')
    + dashed([(470, 300), (600, 200), (700, 160)], INK) + ''.join(thin(690 + k * 10, 110 + k * 12, 740 + k * 10, 110 + k * 12, '#9bbfe0', 4) for k in range(3)) + seed_dot(700, 160) + T(690, 60, 'by wind', 's')
    + dashed([(420, 520), (520, 540), (640, 545)], INK) + wl(sine(560, 560, 200, 6, 60), BLUE, 6) + seed_dot(650, 550) + T(680, 590, 'by water', 's')
    + dashed([(340, 500), (240, 530), (150, 540)], INK) + el(100, 530, 60, 28, '#c98f5a') + circ(160, 510, 18, '#c98f5a') + circ(95, 530, 8, '#8a5a2b') + T(120, 590, 'on fur', 's'))
put(SD, 'expl.2', title('Seedlings in shade and in a gap')
    + ground(470, '#a9c27a') + sc(rect(-18, -250, 36, 250, '#7a5a30', 3) + circ(0, -280, 130, '#2e7a3a') + circ(-110, -230, 80, '#2e7a3a'), 200, 470)
    + ''.join(thin(70 + k * 24, 470, 72 + k * 24, 430 - (k % 3) * 8, '#cfe0a0', 5) + circ(72 + k * 24, 428 - (k % 3) * 8, 5, '#cfe0a0') for k in range(9))
    + sun(620, 110, 40) + thin(620, 470, 620, 400, '#4cb04a', 12) + el(595, 405, 24, 11, '#4cb04a', -25) + el(645, 395, 24, 11, '#4cb04a', 25)
    + T(200, 520, 'deep shade: many thin,', 's') + T(200, 548, 'pale seedlings', 's') + T(620, 520, 'sunny gap: one', 's') + T(620, 548, 'sturdy seedling', 's'))
put(SD, 'expl.8', title('Floating seeds')
    + water(0, 340, 800, 260, .85) + wl(sine(0, 345, 800, 8, 80), '#fff', 4)
    + circ(220, 340, 90, '#8a5a2b') + circ(220, 340, 62, '#fff6e0') + circ(220, 340, 30, '#e8f3fa') + T(220, 190, 'coconut: husk,', 's') + T(220, 218, 'shell, seed', 's') + T(220, 470, 'floats across the sea', 's')
    + pline([(500, 80), (520, 140), (600, 150)], '#7a5a30', 10) + ''.join(thin(x, 150, x, 150 + 50 + k * 12, '#4cb04a', 9) + circ(x, 205 + k * 12, 8, '#4cb04a') for k, x in enumerate((540, 570, 600))) + T(600, 270, 'mangrove seedlings', 's') + T(600, 298, 'hang from the branch', 's'))
def cone(x, y, open_):
    if not open_: return ''.join(poly([(x - 36, y + k * 32), (x + 36, y + k * 32), (x + 30, y + k * 32 + 34), (x - 30, y + k * 32 + 34)], '#8a5a2b') for k in range(5))
    return ''.join(poly([(x - 28 - k * 10, y + k * 32), (x + 28 + k * 10, y + k * 32), (x + 36 + k * 12, y + 20 + k * 32), (x - 36 - k * 12, y + 20 + k * 32)], '#8a5a2b') for k in range(5))
put(SD, 'expl.15', title('A pine cone opens in the dry')
    + ''.join(thin(80 + k * 56, 110, 70 + k * 56, 150, BLUE, 4) for k in range(5)) + cone(210, 190, False) + T(210, 160, 'wet: closed', 't') + T(210, 450, 'scales shut tight', 's')
    + sun(570, 130, 30) + cone(570, 200, True) + T(570, 450, 'dry: scales spread,', 's') + T(570, 478, 'seeds fall out', 's')
    + T(400, 580, 'two layers shrink by different amounts, so each scale bends', 's'))

# ---------- seeds and germination ----------
GM = 'sci.seeds-and-life-cycles.seeds-and-germination.L4'
put(GM, 'expl.1', title('Seeds sprout in a lazy S')
    + thin(100, 500, 100, 110, INK, 5) + thin(100, 500, 720, 500, INK, 5)
    + wl([(100 + k * 8, 500 - 360 / (1 + math.exp(-(k - 38) / 9))) for k in range(0, 78)], RED, 7)
    + dashed([(100, 320), (409, 320), (409, 500)], GREY, 3) + dot(409, 320, 10, INK)
    + T(410, 540, 'hours', 's') + T(100, 90, 'seeds sprouted so far', 's', 'start') + T(430, 305, 'half have sprouted', 's', 'start') + T(400, 580, 'a few early, most in the middle, a few late', 's'))
def padlock(x, y, open_):
    sh = f'<path d="M{x - 24},{y} L{x - 24},{y - 34} Q{x - 24},{y - 62} {x},{y - 62} Q{x + 24},{y - 62} {x + 24},{y - 34} L{x + 24},{y - (34 if not open_ else 10)}" fill="none" stroke="{INK}" stroke-width="9"/>'
    return sh + rect(x - 36, y, 72, 56, '#e0b13c', 8) + circ(x, y + 26, 8, INK)
put(GM, 'expl.3', title('A lock on the seed coat')
    + rect(0, 380, 800, 220, '#a9794a', 0) + el(200, 450, 60, 38, '#c98f5a') + padlock(200, 330, False) + T(200, 530, 'locked: the seed waits', 's')
    + el(600, 450, 60, 38, '#c98f5a') + pline([(630, 470), (680, 520), (690, 560)], '#fff6e0', 7) + pline([(590, 415), (580, 350), (600, 300)], '#7ab648', 7) + padlock(600, 270, True) + T(600, 585, 'unlocked: the root comes out', 's'))
put(GM, 'expl.5', title('Sleep and wake signals balance')
    + thin(400, 250, 400, 470, INK, 8) + poly([(340, 470), (460, 470), (400, 420)], '#8f8f98') + rect(180, 238, 440, 14, '#c9a06a', 4)
    + thin(200, 252, 160, 360, INK, 3) + thin(200, 252, 240, 360, INK, 3) + thin(600, 252, 560, 360, INK, 3) + thin(600, 252, 640, 360, INK, 3)
    + rect(130, 360, 140, 14, '#c9ced8', 5) + rect(530, 360, 140, 14, '#c9ced8', 5)
    + rect(165, 300, 70, 60, '#6a7080', 6) + T(200, 340, 'ABA', 's') + rect(565, 300, 70, 60, '#4cb04a', 6) + T(600, 340, 'GA', 's')
    + T(200, 410, 'sleep signal', 's') + T(600, 410, 'wake signal', 's') + el(400, 214, 26, 16, '#c98f5a') + T(400, 560, 'the balance decides when the seed sprouts', 's'))
put(GM, 'expl.6', title('Deep sowing: small seed against big seed')
    + rect(0, 190, 800, 410, '#a9794a', 0) + rect(0, 180, 800, 12, '#6b8f3a', 0)
    + circ(200, 480, 8, '#c98f5a') + pline([(200, 472), (200, 400), (205, 360)], '#e8e0c0', 7) + cross(210, 330, 22)
    + el(600, 480, 36, 26, '#e0c070') + pline([(600, 455), (600, 300), (600, 190)], '#7ab648', 12) + circ(600, 180, 14, '#7ab648') + sun(600, 100, 28)
    + T(200, 540, 'tiny mustard seed:', 's') + T(200, 568, 'food runs out first', 's') + T(600, 540, 'big chana seed:', 's') + T(600, 568, 'enough food to reach light', 's'))
put(GM, 'expl.8', title('Three ways to come up')
    + rect(0, 330, 800, 270, '#a9794a', 0)
    + el(130, 400, 22, 16, '#c98f5a') + pline([(130, 385), (130, 270)], '#e8e0c0', 8) + el(100, 250, 30, 14, '#7ab648', -30) + el(160, 250, 30, 14, '#7ab648', 30) + T(130, 480, 'moong: seed leaves', 's') + T(130, 508, 'lifted into the air', 's')
    + el(400, 400, 26, 20, '#d9b27c') + pline([(400, 380), (400, 250)], '#7ab648', 8) + el(385, 220, 14, 28, '#4cb04a', -10) + T(400, 480, 'chana: seed leaves', 's') + T(400, 508, 'stay buried', 's')
    + el(670, 400, 22, 16, '#f3e6c8') + path('M660,385 L664,260 L676,260 L680,385Z', '#e0e8c0') + T(670, 480, 'rice: a pointed', 's') + T(670, 508, 'sheath leads', 's') + thin(0, 330, 800, 330, '#6b8f3a', 6))
def seedling_row(y, tall, col, n=5):
    return ''.join(pline([(130 + k * 75, y), (130 + k * 75 + (k % 2) * 4, y - tall)], INK, 12 if tall < 100 else 8) + pline([(130 + k * 75, y), (130 + k * 75 + (k % 2) * 4, y - tall)], col, 7 if tall < 100 else 4) + el(130 + k * 75, y - tall, 14, 8, col, 20) for k in range(n))
put(GM, 'expl.9', title('Seedlings grown in the dark and in light')
    + rect(60, 90, 680, 220, '#3a3a48', 10) + seedling_row(300, 150, '#f0eed0') + T(400, 345, 'dark box: tall, thin, pale', 's')
    + rect(60, 380, 680, 150, '#bfe3f5', 10) + sun(700, 420, 20) + seedling_row(520, 55, '#4cb04a') + T(400, 565, 'window: short, sturdy, green', 's'))
# ---------- senses ----------
PC = 'sci.senses.perception.L4'
def pacman(cx, cy, r, face_deg):
    a, b = math.radians(face_deg + 30), math.radians(face_deg - 30)
    return circ(cx, cy, r, INK).replace('class="o"', 'class="o" stroke="none"') + f'<polygon points="{cx},{cy} {cx + 2 * r * math.sin(a):.1f},{cy - 2 * r * math.cos(a):.1f} {cx + 2 * r * math.sin(b):.1f},{cy - 2 * r * math.cos(b):.1f}" fill="#fff"/>'
TRI = [(400, 130), (560, 410), (240, 410)]
put(PC, 'expl.4', title('A triangle that is not there')
    + rect(150, 90, 500, 420, '#fff', 12)
    + ''.join(pacman(x, y, 50, d) for (x, y), d in zip(TRI, (180, -60, 60)))
    + dashed(TRI + [TRI[0]], '#c9ced8', 3) + T(400, 560, 'your brain draws the white edges itself', 's'))

# ---------- sky ----------
def planet_earth(cx, cy, r): return circ(cx, cy, r, '#4aa3df') + el(cx - r * .3, cy - r * .2, r * .35, r * .25, '#7ab648', 20) + el(cx + r * .35, cy + r * .3, r * .25, r * .2, '#7ab648', -20)
def moon(cx, cy, r): return circ(cx, cy, r, '#c9ced8') + ''.join(circ(cx + dx * r, cy + dy * r, r * s, '#a9b0bc') for dx, dy, s in ((-.3, -.3, .2), (.3, .1, .25), (-.1, .4, .15)))
BS = 'sci.sky.birth-of-solar-system.L4'
put(BS, 'expl.0', title('All about 4.5 billion years old')
    + sun(120, 260, 40) + planet_earth(320, 260, 62) + moon(510, 260, 46) + poly([(650, 220), (700, 200), (740, 240), (730, 290), (680, 310), (640, 270)], '#3a3a48')
    + T(120, 400, 'the Sun', 's') + T(320, 400, 'the Earth', 's') + T(510, 400, 'the Moon', 's') + T(690, 400, 'a meteorite', 's')
    + T(400, 500, 'they formed close together in time', 's'))
MONTHS = 'JFMAMJJASOND'
put(BS, 'expl.1', title('The whole story squeezed into one year')
    + ''.join(rect(50 + k * 59, 280, 59, 70, ['#bfe3f5', '#fff'][k % 2], 0) + T(80 + k * 59, 325, MONTHS[k], 't') for k in range(12)) + rect(50, 280, 708, 70, 'none', 0)
    + barrow(70, 200, 70, 270, ORG, 12) + T(70, 145, 'Sun forms:', 's', 'start') + T(70, 172, '1 January', 's', 'start')
    + barrow(735, 440, 735, 360, RED, 10) + T(750, 480, 'humans: the last half hour', 's', 'end') + T(750, 510, 'of 31 December', 's', 'end'))
def cloud_ball(cx, cy, r, f): return circ(cx, cy, r, f).replace('class="o"', 'class="o" stroke-dasharray="10 8"')
put(BS, 'expl.4', title('Spinning faster as it shrinks')
    + cloud_ball(130, 260, 110, '#d9d0e8') + arc(130, 260, 70, 200, 300) + T(130, 430, 'big ball of cloud', 's') + T(130, 458, 'turning slowly', 's')
    + cloud_ball(400, 260, 70, '#cfc4e0') + arc(400, 260, 45, 120, 300) + arc(400, 260, 25, 300, 480) + T(400, 430, 'smaller:', 's') + T(400, 458, 'turning faster', 's')
    + el(670, 260, 115, 26, '#bfb2d6') + el(670, 252, 28, 20, YEL) + barrow(560, 300, 600, 312, ORG, 8) + barrow(780, 300, 740, 312, ORG, 8) + T(670, 430, 'flat disc with', 's') + T(670, 458, 'a bulge: fast', 's'))
put(BS, 'expl.8', night() + ST(400, 52, 'Rock inside the frost line, ice and gas outside', 't')
    + ring(400, 320, 150, '#9bd8ff') + circ(400, 320, 20, '#ffd84a')
    + ''.join(circ(400 + r * math.cos(a), 320 + r * math.sin(a), rad, c) for r, a, rad, c in ((55, .4, 8, '#c9733a'), (85, 2.0, 11, '#4aa3df'), (115, 3.8, 10, '#c9733a'), (135, 5.2, 8, '#e0c8a0')))
    + ''.join(circ(400 + r * math.cos(a), 320 + r * math.sin(a), rad, c) for r, a, rad, c in ((200, .6, 26, '#e0b87a'), (235, 2.6, 22, '#e8d6a8'), (255, 4.0, 18, '#7ab6ff'), (215, 5.6, 16, '#4a7ad8')))
    + ST(400, 570, 'dotted circle: the frost line', 's'))
rnd_oort = random.Random(8)
put(BS, 'expl.11', night() + ST(400, 52, 'The Sun\'s family reaches very far', 't')
    + dots([pol(400, 320, rnd_oort.uniform(165, 265), rnd_oort.uniform(0, 360)) for _ in range(260)], '#8fa8c8', 2.5)
    + dots([pol(400, 320, rnd_oort.uniform(110, 135), k * 6) for k in range(60)], '#9bd8ff', 3)
    + circ(400, 320, 14, '#ffd84a') + ''.join(circ(400 + r, 320, 5, '#8fd0ff') for r in (28, 44, 60, 78, 95))
    + ST(40, 120, 'Kuiper belt: a ring beyond Neptune', 's', 'start') + thin(150, 135, 330, 215, '#fff6e0', 2)
    + ST(470, 368, 'planets', 's', 'start') + ST(400, 585, 'Oort cloud: a huge faint ball of icy lumps (not yet seen)', 's'))
def hourglass(cx, cy):
    b = poly([(cx - 90, cy - 150), (cx + 90, cy - 150), (cx + 8, cy), (cx - 8, cy)], '#eaf6ff') + poly([(cx - 8, cy), (cx + 8, cy), (cx + 90, cy + 150), (cx - 90, cy + 150)], '#eaf6ff')
    b += poly([(cx - 52, cy - 80), (cx + 52, cy - 80), (cx + 6, cy - 6), (cx - 6, cy - 6)], '#4cb04a') + poly([(cx - 62, cy + 150), (cx + 62, cy + 150), (cx + 40, cy + 100), (cx - 40, cy + 100)], '#6a6a76')
    return b + rect(cx - 110, cy - 168, 220, 18, '#8a5a2b', 4) + rect(cx - 110, cy + 150, 220, 18, '#8a5a2b', 4) + thin(cx, cy - 4, cx, cy + 96, '#6a6a76', 4)
put(BS, 'expl.14', title('A sand timer made of atoms')
    + hourglass(400, 310) + ''
    + T(540, 200, '4.5 billion years', 't', 'start') + T(540, 232, 'for half the uranium', 's', 'start') + T(540, 260, 'to turn into lead', 's', 'start') + T(540, 330, 'top: uranium', 's', 'start') + T(540, 440, 'bottom: lead', 's', 'start') + T(400, 590, 'half run through', 's'))
put(BS, 'expl.20', night() + ST(400, 52, 'The Moon is slowly moving away', 't')
    + planet_earth(220, 320, 100) + moon(580, 320, 36) + barrow(630, 320, 740, 320, ORG, 12) + ST(660, 285, '3.8 cm a year', 's')
    + ST(220, 460, 'Earth', 's') + ST(580, 400, 'Moon', 's') + ST(400, 560, 'about the speed your fingernails grow', 's'))

# ---------- exploring space ----------
ES = 'sci.sky.exploring-space.L4'
put(ES, 'expl.0', title('Fire faster and faster from a mountain')
    + circ(400, 560, 380, '#4aa3df') + el(330, 330, 90, 24, '#7ab648', -15) + el(560, 420, 90, 36, '#7ab648', 30) + poly([(340, 192), (400, 118), (460, 192)], '#8a7a68')
    + ring(400, 560, 442, RED)
    + rect(396, 100, 48, 14, '#3a3a48', 4)
    + path('M440,110 Q470,100 500,196', 'none', 5, RED) + path('M440,110 Q560,70 650,280', 'none', 5, ORG) + ST(505, 175, '1', 't') + ST(655, 255, '2', 't') + ST(130, 330, '3', 't')
    + ST(120, 460, '1  slow: lands near', 's', 'start') + ST(120, 495, '2  faster: lands far', 's', 'start') + ST(120, 530, '3  fast enough: keeps', 's', 'start') + ST(155, 560, 'falling round the Earth', 's', 'start'))
ORBITS = ((70, '#e8593b', 'space station: 90 minutes a lap'), (125, '#f28c28', 'navigation satellite: 12 hours'), (185, '#4cb04a', 'geostationary satellite: 24 hours'))
put(ES, 'expl.2', title('Higher orbit, longer lap (not to scale)')
    + planet_earth(400, 290, 42) + ''.join(ring(400, 290, r, col) + rect(400 + r * .7 - 9, 290 - r * .7 - 6, 18, 12, col, 3) for r, col, _ in ORBITS)
    + ''.join(circ(150, 480 + k * 40, 10, col) + T(175, 488 + k * 40, lab, 's', 'start') for k, (_, col, lab) in enumerate(ORBITS)))
put(ES, 'expl.3', title('Most of a rocket is fuel')
    + poly([(400, 80), (432, 130), (368, 130)], '#4aa3df') + T(500, 120, 'payload: a tiny part', 's', 'start')
    + rect(368, 130, 64, 70, '#c9ced8', 0) + T(500, 175, 'rocket body: thin shell', 's', 'start') + thin(432, 165, 490, 170, INK, 2)
    + rect(368, 200, 64, 300, '#f28c28', 0) + T(500, 360, 'propellant: most of the weight', 's', 'start') + thin(432, 350, 490, 355, INK, 2)
    + poly([(368, 440), (320, 520), (368, 500)], '#8f8f98') + poly([(432, 440), (480, 520), (432, 500)], '#8f8f98') + poly([(380, 500), (420, 500), (430, 540), (370, 540)], '#3a3a48') + thin(432, 120, 490, 118, INK, 2))
SPECTRUM = (('radio', '#8a5a2b', 120), ('infrared', '#c0392b', 120), ('visible', None, 160), ('ultraviolet', '#7a3aa8', 150), ('X-rays', '#3a6ad8', 150))
def band_strip():
    b = ''; x = 50
    for name, col, w in SPECTRUM:
        if col is None:
            b += ''.join(rect(x + k * w / 6, 280, w / 6 + 1, 70, c, 0) for k, c in enumerate(('#e8593b', '#f28c28', '#f6e04a', '#4cb04a', '#4aa3df', '#7a3aa8')))
        else: b += rect(x, 280, w, 70, col, 0)
        b += T(x + w / 2, 390, name, 's') + g(rect(-6, -50, 12, 50, '#c9ced8', 3) + thin(0, 0, -22, 50, INK, 4) + thin(0, 0, 22, 50, INK, 4), x + w / 2, 240, .9) if col is not None or name == 'visible' else ''
        x += w
    return b + rect(50, 280, 700, 70, 'none', 0)
put(ES, 'expl.6', title('Telescopes for light we cannot see') + band_strip()
    + barrow(80, 500, 720, 500, GREY, 10) + T(80, 550, 'longer waves', 's', 'start') + T(720, 550, 'shorter waves', 's', 'end'))
put(ES, 'expl.7', title('How long light takes (not to scale)')
    + thin(70, 300, 740, 300, INK, 5) + planet_earth(70, 300, 28)
    + moon(220, 300, 18) + T(220, 360, 'Moon', 's') + T(220, 390, '1.3 seconds', 's')
    + sun(390, 300, 22) + T(390, 360, 'Sun', 's') + T(390, 390, '8 minutes', 's')
    + circ(540, 300, 16, '#c0392b') + T(540, 360, 'Mars', 's') + T(540, 390, 'up to 22 minutes', 's')
    + rect(690, 288, 24, 24, '#c9ced8', 4) + thin(714, 300, 740, 300, INK, 5) + T(690, 360, 'Voyager 1', 's') + T(690, 390, 'about a day', 's')
    + T(70, 240, 'Earth', 's'))

# ---------- history of astronomy ----------
HA = 'sci.sky.history-of-astronomy.L4'
def mars_geometry(t, ae=1, am=1.52): return (ae * math.cos(t), ae * math.sin(t)), (am * math.cos(.53 * t), am * math.sin(.53 * t))
def mars_longitude(t):
    (ex, ey), (mx, my) = mars_geometry(t)
    return math.degrees(math.atan2(my - ey, mx - ex))
MARS_PATH = [(400 + 30 * (mars_longitude(k * .08) - mars_longitude(0)), 480 - (k + 16) * 8.5) for k in range(-16, 17)]
put(HA, 'expl.0', night() + ST(400, 52, 'Mars wanders back and forth among the stars', 't')
    + ''.join(f'<circle cx="{(k * 137) % 760 + 20}" cy="{(k * 91) % 400 + 90}" r="{1.5 + k % 3}" fill="#fff6e0"/>' for k in range(60))
    + pline(MARS_PATH, '#ff8a6a', 5) + ''.join(circ(*MARS_PATH[i], 17, '#ff8a6a') + ST(MARS_PATH[i][0], MARS_PATH[i][1] + 7, str(n), 's') for n, i in ((1, 5), (2, 16), (3, 27)))
    + ST(400, 580, '1 forward, 2 backward, 3 forward again: over several months', 's'))

def venus_phase(cx, cy, r, f):
    rx = r * abs(f)
    return circ(cx, cy, r, '#6a6a76') + f'<path d="M{cx},{cy - r} A{r},{r} 0 0,1 {cx},{cy + r} A{rx:.1f},{r} 0 0,{0 if f > 0 else 1} {cx},{cy - r}Z" fill="#fff3b0"/>' + circ(cx, cy, r, 'none')
put(HA, 'expl.5', title('What Galileo saw through his telescope')
    + ''.join(venus_phase(x, 190, r, f) for x, r, f in ((90, 16, .9), (200, 22, .6), (320, 30, .1), (460, 42, -.5), (640, 60, -.88)))
    + T(90, 280, 'far, small, full', 's') + T(640, 280, 'near, big, a crescent', 's') + T(380, 125, 'Venus changes shape and size', 's')
    + circ(80, 440, 38, '#e0c8a0') + ''.join(thin(46, 428 + k * 12, 114, 428 + k * 12, '#b98a5a', 4) for k in range(3)) + T(80, 510, 'Jupiter', 's')
    + ''.join(thin(260, 380 + n * 60, 720, 380 + n * 60, '#3a3a58', 2) + T(240, 388 + n * 60, f'night {n + 1}', 's', 'end') + ''.join(dot(x, 380 + n * 60, 8, YEL) for x in xs) for n, xs in enumerate(((300, 400, 520, 640), (330, 440, 560, 700), (280, 380, 500, 610)))))
STONES = ((120, 70, 110), (220, 60, 140), (330, 70, 150), (470, 70, 150), (580, 60, 140), (680, 70, 110))
put(HA, 'expl.10', '<rect width="800" height="600" fill="#f6b265"/><rect width="800" height="300" fill="#f9d79a" opacity=".7"/>'
    + ''.join(circ(400, 380, r, '#ffe28a').replace('class="o"', 'class="o" stroke="none" opacity="%s"' % o) for r, o in ((120, .35), (90, .6)))
    + circ(400, 395, 62, '#ff8a3a').replace('class="o"', 'class="o" stroke="none"') + '<rect x="0" y="400" width="800" height="200" fill="#3f4a2a"/>'
    + ''.join(rect(x - w / 2, 460 - h, w, h, '#3a3a48', 4) for x, w, h in STONES)
    + ST(400, 52, 'Dawn light between two stones', 't') + ST(400, 575, 'stone rings kept time by the Sun', 's'))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

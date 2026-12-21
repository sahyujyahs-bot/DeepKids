"""Code-drawn diagrams (second pass) for Science units: inheritance, natural selection, story of life, food, forces, gene editing.
python3 app/build/drawings_py/l45_h144.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, arrow, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN, WOOD, PAPER = (
    '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8', '#a9794a', '#e2c08d', '#fffdf5')
IN, NS, SL, FD, AW, BF, DS, EF, FI, FF, TOY, NF, GE = (
    'sci.evolution.inheritance.L4', 'sci.evolution.natural-selection.L4', 'sci.evolution.story-of-life.L4',
    'sci.food.where-food-comes-from.L4', 'sci.forces.air-water-resistance.L4', 'sci.forces.balanced-forces.L4',
    'sci.forces.direction-and-size.L4', 'sci.forces.everyday-forces.L4', 'sci.forces.fields.L4',
    'sci.forces.four-forces.L4', 'sci.forces.how-toys-work.L4', 'sci.forces.normal-force.L4', 'sci.frontiers.gene-editing.L4')

def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="3" stroke-dasharray="8 7"/>'
def sarrow(x1, y1, x2, y2): return f'<line class="o" style="stroke-width:3" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def floor(y): return rect(-10, y, 820, 620 - y, '#d9c59a', 0)
def grid(x, y, w, h, n, m, col='#b9d3e8'):
    b = rect(x, y, w, h, PAPER, 4)
    for i in range(1, n): b += thin(x + w * i / n, y, x + w * i / n, y + h, col, 1.5)
    for j in range(1, m): b += thin(x, y + h * j / m, x + w, y + h * j / m, col, 1.5)
    return b
def cross(x, y, r=7): return thin(x - r, y - r, x + r, y + r, INK, 3) + thin(x - r, y + r, x + r, y - r, INK, 3)
def ruler_v(x, y, h, step=20, w=34):
    b = rect(x, y, w, h, YEL, 3)
    for i in range(0, int(h / step) + 1): b += thin(x, y + i * step, x + (w * .6 if i % 5 == 0 else w * .35), y + i * step, INK, 2)
    return b
def ruler_h(x, y, w, step=20, h=34):
    b = rect(x, y, w, h, YEL, 3)
    for i in range(0, int(w / step) + 1): b += thin(x + i * step, y, x + i * step, y + (h * .6 if i % 5 == 0 else h * .35), INK, 2)
    return b
def band(x, y1, y2): return f'<ellipse cx="{x}" cy="{(y1 + y2) / 2}" rx="9" ry="{(y2 - y1) / 2}" fill="none" stroke="{INK}" stroke-width="11"/><ellipse cx="{x}" cy="{(y1 + y2) / 2}" rx="9" ry="{(y2 - y1) / 2}" fill="none" stroke="{RED}" stroke-width="5"/>'
def door(): return rect(40, 20, 720, 560, '#f3e3c3', 12) + rect(330, 70, 140, 16, STEEL, 8) + rect(345, 52, 10, 20, STEEL, 2) + rect(445, 52, 10, 20, STEEL, 2)
def bottle(x, y, w, h, fill, lvl=1.0, cap='#4aa3df'):
    b = rect(x + w * .3, y - 16, w * .4, 18, cap, 3) + rect(x + w * .25, y, w * .5, 16, '#e9f4fb', 3) + rect(x, y + 14, w, h - 14, '#e9f4fb', 14)
    if lvl > 0: b += f'<rect x="{x + 3}" y="{y + 14 + (h - 18) * (1 - lvl) + 2}" width="{w - 6}" height="{(h - 18) * lvl}" rx="11" fill="{fill}"/>'
    return b
def bag(cx, y, w, h, f='#c98b5a'): return path(f'M{cx - w * .3},{y} L{cx + w * .3},{y} L{cx + w / 2},{y + h} L{cx - w / 2},{y + h}Z', f, 'stroke-linejoin="round"')
def book(x, y, w, h, c): return rect(x, y, w, h, c, 3) + thin(x + 8, y + 5, x + 8, y + h - 5, '#fff6e0', 3)
def plate(cx, cy, rx=100, ry=30): return el(cx, cy, rx, ry, STEEL) + el(cx, cy, rx - 20, ry - 8, '#e4e8ee', 0, 'style="stroke-width:2"')
def clip(cx, cy, s=1): return f'<path d="M{cx - 14 * s},{cy + 14 * s} L{cx - 14 * s},{cy - 14 * s} A{14 * s},{14 * s} 0 0 1 {cx + 14 * s},{cy - 14 * s} L{cx + 14 * s},{cy + 20 * s} A{8 * s},{8 * s} 0 0 1 {cx - 2 * s},{cy + 20 * s} L{cx - 2 * s},{cy - 6 * s}" fill="none" stroke="{INK}" stroke-width="{4 * s}" stroke-linecap="round"/>'
def hexnut(cx, cy, r): return poly([(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)], '#9aa0ab') + circ(cx, cy, r * .4, '#fff6e0')

# ---------- inheritance ----------
def hill(x, y, heights, cw=42, ch=26, labels=None):
    b = thin(x, y, x + cw * len(heights), y, INK, 4)
    for i, hh in enumerate(heights):
        for k in range(hh): b += cross(x + cw * i + cw / 2, y - 16 - k * ch, 8)
        if labels: b += T(x + cw * i + cw / 2, y + 26, labels[i], 's')
    return b
put(IN, 'setup.e1.2', title('One cross for each bean') + grid(70, 90, 660, 420, 26, 17) + hill(110, 470, (1, 2, 4, 6, 5, 3, 1), 80, 54, ('10', '11', '12', '13', '14', '15', '16')) + T(400, 565, 'bean length in mm', 's'))
put(IN, 'setup.e2.0', title('Three empty charts') + ''.join(
    thin(x, 400, x + 66 * n, 400, INK, 4) + thin(x, 400, x, 150, INK, 4) + ''.join(T(x + 33 + 66 * i, 435, str(i), 's') for i in range(n)) + T(x + 33 * n, 480, lab, 's')
    for x, n, lab in ((40, 2, 'one coin'), (240, 3, 'two coins'), (460, 5, 'four coins'))))
def barchart(x, y, vals, cw, sc, col, lab=None):
    b = thin(x, y, x + cw * len(vals), y, INK, 4)
    for i, v in enumerate(vals):
        if v: b += rect(x + cw * i + 4, y - v * sc, cw - 8, v * sc, col, 3)
        b += T(x + cw * i + cw / 2, y + 28, str(i), 's')
    return b + (T(x + cw * len(vals) / 2, y + 66, lab, 's') if lab else '')
put(IN, 'setup.e2.2', title('Shapes get rounder') + barchart(20, 400, (14, 16), 45, 13, BLUE, 'one coin') + barchart(180, 400, (8, 15, 7), 45, 13, GREEN, 'two coins')
    + barchart(350, 400, (2, 7, 11, 7, 3), 40, 13, YEL, 'four coins') + barchart(580, 400, (0, 1, 5, 9, 8, 5, 2), 31, 13, RED, 'six coins'))
put(IN, 'setup.e1.3', title('Toss six coins, count heads') + plate(210, 330, 170, 75)
    + ''.join(circ(x, y, 26, '#f6c744') + T(x, y + 8, 'H' if k % 2 else 'T', 's') for k, (x, y) in enumerate(((140, 305), (205, 290), (270, 310), (130, 365), (200, 360), (275, 370))))
    + thin(440, 420, 760, 420, INK, 4) + thin(440, 420, 440, 150, INK, 4) + ''.join(T(465 + 45 * i, 455, str(i), 's') for i in range(7)) + T(600, 500, 'number of heads', 's'))
rnd = random.Random(7)
beans = [(rnd.uniform(-95, 95), rnd.uniform(-48, 48)) for _ in range(60)]
beans = [(x, y) for x, y in beans if (x / 105) ** 2 + (y / 55) ** 2 < 1][:30]
put(IN, 'setup.e1.0', title('Thirty rajma beans') + plate(290, 330, 220, 120) + ''.join(el(290 + x * 1.8, 330 + y * 1.5, 12, 8, '#9b2d2d', rnd.randint(0, 150)) for x, y in beans)
    + ruler_v(600, 190, 340, 20, 40) + ''.join(T(660, 218 + 40 * i, str(i * 2) if i else '0', 's', 'start') for i in range(0, 8)) + T(680, 560, 'mm', 's', 'start')
    + rect(500, 160, 14, 380, '#f2b94a', 3, 'transform="rotate(8 507 350)"') + poly([(498, 540), (516, 540), (507, 570)], '#e8c9a0'))

# ---------- natural selection ----------
def moth(cx, cy, f, s=1):
    return poly([(cx, cy), (cx - 34 * s, cy - 26 * s), (cx - 26 * s, cy + 20 * s)], f) + poly([(cx, cy), (cx + 34 * s, cy - 26 * s), (cx + 26 * s, cy + 20 * s)], f) + el(cx, cy, 5 * s, 22 * s, INK)
def newsmoth(cx, cy, s=1): return moth(cx, cy, '#f0ece0', s) + thin(cx - 24 * s, cy - 8 * s, cx - 8 * s, cy - 8 * s, GREY, 2) + thin(cx + 8 * s, cy - 8 * s, cx + 24 * s, cy - 8 * s, GREY, 2)
put(NS, 'setup.e1.0', title('20 + 20 moths, same size') + rect(-10, 250, 820, 360, WOOD, 0)
    + ''.join(newsmoth(80 + (k % 4) * 80, 340 + (k // 4) * 70, 1.4) for k in range(8))
    + ''.join(moth(450 + (k % 4) * 80, 340 + (k // 4) * 70, '#4a3f3a', 1.4) for k in range(8)) + T(200, 530, 'newspaper: 20', 's') + T(580, 530, 'dark paper: 20', 's'))
mrnd = random.Random(3)
put(NS, 'setup.e1.3', title('Hunt on dark cloth') + rect(30, 100, 460, 450, '#2f2b36', 10) + ''.join(
    (newsmoth if k % 2 else lambda a, b, s: moth(a, b, '#5a4f50', s))(mrnd.randint(80, 440), mrnd.randint(150, 500), .9) for k in range(16))
    + rect(540, 110, 100, 150, '#5a6270', 10) + rect(552, 124, 76, 34, '#cfe8c8', 4) + ''.join(circ(566 + 24 * i, 190 + 24 * j, 8, '#e9eef5') for i in range(3) for j in range(3))
    + rect(520, 300, 240, 220, PAPER, 6) + ''.join(thin(520, 340 + 36 * i, 760, 340 + 36 * i, GREY, 2) for i in range(5)) + thin(640, 300, 640, 520, GREY, 2) + T(580, 328, 'round', 's') + T(700, 328, 'eaten', 's'))

# ---------- story of life ----------
put(SL, 'term.26', title('One body, many cells') + path('M200,330 C170,160 330,110 430,150 C560,110 650,200 600,340 C620,480 470,530 390,490 C280,540 190,460 200,330Z', '#f4d9c0') + ''.join(
    circ(x, y, 24, c) for (x, y), c in zip(((290, 220), (390, 210), (500, 215), (560, 300), (270, 330), (370, 320), (470, 310), (330, 430), (440, 420), (530, 400)), (RED, BLUE, GREEN, YEL, ORG, '#c58bd8', SKY, GREEN, RED, BLUE)))
    + T(400, 570, 'different kinds of cells, all in one body', 's'))
put(SL, 'term.27', title('A line of cells passes on') + ''.join(el(150 + 250 * i, 300, 100, 120, '#f4d9c0') + T(150 + 250 * i, 470, lab, 's') for i, lab in enumerate(('parent', 'child', 'grandchild')))
    + ''.join(circ(150 + 250 * i, 300, 20, RED) for i in range(3)) + ''.join(arrow(172 + 250 * i, 300, 278 + 250 * i, 300) for i in range(2)) + T(400, 150, 'one line of cells runs through every body', 's'))
put(SL, 'setup.e1.0', title('Draw it, then hide it') + rect(60, 130, 360, 380, PAPER, 6) + el(240, 320, 90, 55, ORG) + poly([(325, 320), (385, 270), (385, 370)], ORG) + poly([(210, 268), (240, 225), (270, 268)], YEL) + poly([(215, 372), (240, 415), (265, 372)], YEL)
    + circ(180, 310, 12, '#fff') + dot(180, 310, 5) + thin(250, 285, 250, 355, INK, 6) + thin(285, 285, 285, 355, INK, 6) + thin(320, 295, 320, 345, INK, 6)
    + rect(380, 180, 360, 320, '#b9d3e8', 6, 'transform="rotate(6 560 340)"') + T(570, 345, 'cover it', 't') + T(120, 175, 'eye', 's') + T(240, 205, 'fin', 's') + T(255, 455, 'fin', 's'))

# ---------- food ----------
put(FD, 'setup.e1.0', title('Rule five columns') + rect(50, 100, 560, 440, PAPER, 6) + ''.join(thin(50 + 112 * i, 100, 50 + 112 * i, 540, '#d98a8a', 3) for i in range(1, 5))
    + ''.join(thin(50, 150 + 55 * i, 610, 150 + 55 * i, '#b9d3e8', 2) for i in range(8)) + ''.join(T(106 + 112 * i, 135, s, 's') for i, s in enumerate(('meal', 'left', 'spoons', 'why', 'where')))
    + el(680, 400, 40, 30, STEEL, 0) + rect(666, 400, 28, 160, STEEL, 12) + rect(720, 170, 22, 300, '#f2b94a', 3) + poly([(720, 470), (742, 470), (731, 505)], '#e8c9a0') + T(690, 580, 'spoon, pencil', 's'))
put(FD, 'setup.e1.3', title('Add up the spoons by reason') + rect(60, 90, 680, 450, PAPER, 6) + ''.join(thin(60, 135 + 50 * i, 740, 135 + 50 * i, '#b9d3e8', 2) for i in range(8))
    + ''.join(T(110, 170 + 50 * i, 'day ' + str(i + 1), 's', 'middle') for i in range(7)) + ''.join(
    f'<circle cx="{260 + 80 * j}" cy="{160 + 50 * i}" r="17" fill="none" stroke="{c}" stroke-width="6"/>' + dot(260 + 80 * j, 160 + 50 * i, 5, INK)
    for i, j, c in ((0, 0, RED), (1, 1, BLUE), (2, 0, RED), (3, 2, GREEN), (4, 0, RED), (5, 1, BLUE), (6, 0, RED))) + ''.join(circ(250 + 150 * k, 565, 10, c) + T(268 + 150 * k, 572, w, 's', 'start') for k, (c, w) in enumerate(((RED, 'full'), (BLUE, 'disliked'), (GREEN, 'extra'))))
)
def bowl(cx, cy, rx, lab, fill=None):
    b = path(f'M{cx - rx},{cy} Q{cx},{cy + rx * 1.05} {cx + rx},{cy} Z', STEEL) + el(cx, cy, rx, 22, '#e4e8ee')
    if fill: b += el(cx, cy + 4, rx - 14, 15, fill[0]) + ''.join(el(cx + dx, cy + 4 + dy, 8, 5, fill[1], 20) for dx, dy in ((-30, 0), (0, 4), (30, 0), (-12, -4), (15, -4)))
    return b + T(cx, cy + rx + 38, lab, 's')
put(FD, 'setup.e2.0', title('Soak one spoonful of each') + ''.join(bowl(150 + 250 * i, 280, 100, lab, ('#a9d4f0', c)) for i, (lab, c) in enumerate((('moong', GREEN), ('wheat', '#d8b062'), ('rice', '#f4efe2')))))
def dish(cx, cy, tint, grains, lab, rx=105):
    return el(cx, cy, rx, 38, STEEL) + el(cx, cy - 2, rx - 20, 24, tint) + ''.join(grains(cx, cy)) + T(cx, cy + 85, lab, 's')
def seeds(c): return lambda cx, cy: [el(cx + dx, cy + dy, 11, 7, c, 15 * dx) for dx, dy in ((-30, -4), (-8, 4), (14, -4), (36, 2), (-14, -12), (20, -14), (0, -6))]
put(FD, 'setup.e2.1', title('Damp tissue, then a lid') + dish(150, 330, '#e6eef7', seeds(GREEN), 'moong') + dish(400, 330, '#e6eef7', seeds('#d8b062'), 'wheat')
    + el(650, 330, 105, 38, STEEL) + path('M550,330 C550,210 750,210 750,330Z', STEEL) + el(650, 330, 100, 24, '#c9ced8', 0, 'fill-opacity=".6"') + T(650, 415, 'rice, bowl lid', 's'))
put(FD, 'setup.e2.2', title('Measure the root') + ruler_h(100, 340, 600, 30, 70) + ''.join(T(100 + 60 * i, 450, str(i), 's') for i in range(0, 11)) + T(400, 500, 'cm', 's')
    + el(160, 280, 44, 24, GREEN, -10) + path('M120,296 C100,310 90,300 80,320', 'none', 'style="stroke:#fff;stroke-width:9"') + path('M120,296 C100,310 90,300 80,320', 'none', 'style="stroke-width:3"') + T(440, 230, 'moong seed with a short white root', 's'))
def shoots(cx, cy, n, tall, col, rootlen):
    b = ''
    for i in range(n):
        x = cx - 40 + i * (80 / max(n - 1, 1))
        if tall: b += thin(x, cy, x + 4 * (i % 2 * 2 - 1), cy - tall - (i % 2) * 14, col, 7) + el(x + 5, cy - tall - 6, 9, 6, '#4f9a3a')
        if rootlen: b += thin(x, cy, x - 3, cy + rootlen, '#fff', 4)
    return b
put(FD, 'setup.e2.3', title('Day 5: compare') + ''.join(el(150 + 250 * i, 360, 105, 38, STEEL) + el(150 + 250 * i, 358, 85, 24, '#e6eef7') for i in range(3))
    + shoots(150, 350, 6, 120, '#7ab648', 0) + shoots(400, 350, 5, 22, '#d8b062', 30) + ''.join(el(640 + dx, 360 + dy, 11, 7, '#f4efe2', 15) for dx, dy in ((-30, 0), (-8, 6), (14, 0), (36, 4), (-14, -8), (20, -10)))
    + T(150, 445, 'moong', 's') + T(400, 445, 'wheat', 's') + T(650, 445, 'rice', 's') + T(150, 480, 'many shoots', 's') + T(400, 480, 'short roots', 's') + T(650, 480, 'bare', 's'))
stages = ('field', 'godown', 'lorry', 'shop', 'kitchen')
put(FD, 'expl.13', title('Some grain is lost at every step') + path('M50,230 L750,270 L750,340 L50,380Z', '#d9b97a') + thin(70, 270, 730, 295, '#b99455', 3) + thin(70, 330, 730, 335, '#b99455', 3)
    + ''.join(
    circ(120 + 140 * i, 330 - 6 * i + 24, 8 - i, '#fff6e0') + ''.join(el(120 + 140 * i + dx, 360 + 20 * k + 40 * 0 + 24 - 6 * i, 6, 4, '#d8b062', 20) for k, dx in enumerate((-4, 6, -2)) if k <= 3 - i // 2) + T(120 + 140 * i, 520, w, 's') for i, w in enumerate(stages))
    + T(400, 150, 'a sack with small holes: less and less remains', 's'))

# ---------- air and water resistance ----------
sand = lambda x, y: bottle(x, y, 76, 150, '#d8b062')
put(AW, 'setup.e1.0', title('Sand bottle in air') + door() + ruler_v(260, 86, 440, 20, 34) + band(400, 86, 190) + band(400, 190, 294) + sand(362, 312) + T(520, 160, '2 bands', 's', 'start') + T(520, 400, 'sand bottle', 's', 'start'))
def under(water, salt, ext):
    return (band(400, 86, 86 + ext) + sand(362, 86 + ext + 16) + rect(300, 186, 200, 314, water, 8, 'fill-opacity=".6"') + rect(290, 180, 220, 320, 'none', 12)
            + ''.join(el(330 + 28 * i, 484, 12, 8, '#fff') for i in range(6) if salt) + rect(250, 500, 300, 24, '#6b9ac4', 4) + rect(260, 524, 280, 24, '#d96a55', 4))
put(AW, 'setup.e1.1', door() + under('#5db4e6', False, 125) + T(530, 330, 'plain water', 's', 'start') + T(570, 545, 'books', 's', 'start'))
put(AW, 'setup.e1.2', door() + under('#9fd3ee', True, 112) + T(530, 330, 'salty water', 's', 'start') + T(570, 495, 'salt', 's', 'start'))
put(AW, 'setup.e1.3', title('Same foil, two shapes') + path('M150,170 L650,170 L610,520 L190,520Z', '#eef6fb') + path('M158,260 L642,260 L610,520 L190,520Z', '#8ecbee', 'fill-opacity=".85"')
    + circ(280, 480, 30, '#b8bcc6') + thin(262, 470, 296, 495, GREY, 3) + thin(270, 495, 300, 462, GREY, 3) + path('M440,240 L600,240 L570,290 L470,290Z', '#d0d4dc')
    + ''.join(el(520, 232 - 14 * k, 26, 9, '#d9b34a') for k in range(3)) + T(280, 560, 'ball sinks', 's') + T(540, 335, 'boat floats', 's'))
def square_with_threads(x, y, s):
    b = rect(x, y, s, s, '#d9eef7', 2)
    for cx, cy in ((x, y), (x + s, y), (x, y + s), (x + s, y + s)):
        b += thin(cx, cy, x + s / 2, y + s / 2, INK, 2) + rect(cx - 8, cy - 8, 16, 16, '#f2d98a', 1)
    return b
put(AW, 'setup.e2.0', title('Three canopies, four threads each') + square_with_threads(40, 280, 90) + square_with_threads(220, 250, 150) + square_with_threads(480, 215, 210)
    + T(85, 430, '15 cm', 's') + T(295, 450, '25 cm', 's') + T(585, 470, '35 cm', 's'))
put(AW, 'setup.e2.1', title('Join the threads, add dough') + path('M200,200 C280,130 520,130 600,200 C520,230 280,230 200,200Z', '#d9eef7') + ''.join(thin(x, 200 + (x - 400) ** 2 / 2400 * 0 + 12, 400, 430, INK, 3) for x in (225, 330, 470, 575))
    + circ(400, 450, 40, '#e8c995') + T(400, 560, 'dough', 's') + T(400, 110, 'plastic square', 's') + T(250, 340, 'threads', 's'))

# ---------- balanced forces ----------
put(BF, 'setup.e1.0', title('A band tied into each end') + ''.join(rect(10 + 100 * i, 330 + 85 * j, 98, 83, '#d6e6df' if (i + j) % 2 else '#c4d8d0', 0) for i in range(8) for j in range(3))
    + path('M60,440 C200,400 330,490 470,440 C560,410 640,470 740,430', 'none', f'style="stroke:{INK};stroke-width:20;stroke-linecap:round"') + path('M60,440 C200,400 330,490 470,440 C560,410 640,470 740,430', 'none', 'style="stroke:#e8d3a8;stroke-width:12;stroke-linecap:round"')
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="14" fill="none" stroke="{INK}" stroke-width="13" transform="rotate({r} {x} {y})"/><ellipse cx="{x}" cy="{y}" rx="26" ry="14" fill="none" stroke="{RED}" stroke-width="7" transform="rotate({r} {x} {y})"/>' for x, y, r in ((135, 433, -10), (670, 450, -10)))
    + T(135, 380, 'band', 's') + T(670, 395, 'band', 's') + T(400, 540, 'cotton rope on the floor', 's'))
put(BF, 'setup.e2.0', title('Mark the relaxed length') + door() + ruler_v(250, 86, 440, 20, 34) + band(400, 86, 190) + rect(360, 188, 80, 10, '#fff', 2) + dashed(284, 190, 360, 190) + T(470, 200, 'card marks the end', 's', 'start'))
put(BF, 'setup.e2.1', title('One bottle') + door() + ruler_v(250, 86, 440, 20, 34) + band(400, 86, 250) + bottle(362, 266, 76, 130, '#8ecbee', 1, BLUE) + dashed(284, 190, 360, 190) + T(470, 190, 'relaxed', 's', 'start') + T(470, 250, 'stretched', 's', 'start'))
put(BF, 'setup.e2.2', title('Three bottles in a bag') + door() + ruler_v(250, 86, 440, 20, 34) + band(400, 86, 340) + bag(400, 340, 190, 130) + ''.join(bottle(340 + 40 * k, 360, 36, 100, '#8ecbee', 1, BLUE) for k in range(3)) + dashed(284, 190, 360, 190) + T(470, 190, 'relaxed', 's', 'start') + T(520, 340, 'more stretch', 's', 'start'))
put(BF, 'setup.e2.3', title('Two bands share two bottles') + door() + ruler_v(250, 86, 440, 20, 34) + band(340, 86, 210) + band(460, 86, 210) + thin(340, 210, 460, 210, INK, 5) + bag(400, 210, 200, 120) + ''.join(bottle(360 + 40 * k, 232, 34, 80, '#8ecbee', 1, BLUE) for k in range(2)) + dashed(284, 190, 330, 190) + T(500, 150, 'each band stretches less', 's', 'start'))

# ---------- direction and size ----------
def rubber(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 13) + thin(x1, y1, x2, y2, RED, 7)
def hook_bar(x): return rect(x - 80, 62, 160, 16, STEEL, 8) + rect(x - 60, 44, 10, 20, STEEL, 2) + rect(x + 50, 44, 10, 20, STEEL, 2)
put(DS, 'setup.e1.0', hook_bar(400) + rubber(400, 78, 400, 290) + rubber(400, 300, 230, 470) + rubber(400, 300, 570, 470)
    + thin(378, 305, 210, 455, '#6b6b78', 4) + thin(422, 305, 590, 455, '#6b6b78', 4) + clip(400, 300, 1.6)
    + T(150, 505, 'thread stop', 's') + T(650, 505, 'thread stop', 's') + T(470, 160, 'hooked on handle', 's', 'start') + T(400, 570, 'three bands, one paper clip', 't'))
put(DS, 'setup.e1.2', hook_bar(600) + rubber(410, 290, 600, 80) + rubber(400, 300, 150, 300) + rubber(400, 300, 400, 530) + book(250, 306, 144, 160, '#7a6bb5') + clip(400, 300, 1.6)
    + f'<path d="M366,306 L366,340 L394,340" fill="none" stroke="{INK}" stroke-width="3"/>' + T(600, 500, 'book corner = right angle', 's'))
put(DS, 'setup.e1.3', circ(400, 300, 150, '#f4ecd6') + ''.join(thin(400, 300, 400 + 150 * math.sin(math.radians(a)), 300 - 150 * math.cos(math.radians(a)), '#b9a97a', 3) for a in (0, 120, 240))
    + ''.join(rubber(400, 300, 400 + 230 * math.sin(math.radians(a)), 300 - 230 * math.cos(math.radians(a))) for a in (0, 120, 240)) + clip(400, 300, 1.6)
    + T(190, 90, 'paper circle folded in thirds', 's') + T(400, 570, 'bands lie along the folds like fan blades', 's'))
def chair(x, d):
    bx = x if d == 1 else x + 92
    return rect(x, 400, 110, 18, '#8a6a4a', 3) + rect(bx, 290, 18, 128, '#8a6a4a', 3) + rect(x + 6, 418, 14, 110, '#8a6a4a', 2) + rect(x + 90, 418, 14, 110, '#8a6a4a', 2)
def sack(cx, y): return bag(cx, y, 90, 80, '#b98a5a') + thin(cx - 20, y, cx + 20, y, INK, 5)
def chairs(xl, xr, mid):
    return (floor(528) + chair(xl, 1) + chair(xr, -1) + sack(xl + 62, 330) + sack(xr + 48, 330)
            + mid)
def hband(x1, x2, y): return f'<ellipse cx="{(x1 + x2) / 2}" cy="{y}" rx="{(x2 - x1) / 2}" ry="11" fill="none" stroke="{INK}" stroke-width="13"/><ellipse cx="{(x1 + x2) / 2}" cy="{y}" rx="{(x2 - x1) / 2}" ry="11" fill="none" stroke="{RED}" stroke-width="7"/>'
def cstring(x1, y1, x2, y2): return thin(x1, y1, x2, y2, '#7a5a3a', 5)
put(DS, 'setup.e2.0', chairs(60, 630, hband(180, 290, 390) + cstring(290, 390, 510, 390) + hband(510, 620, 390)) + T(400, 450, 'string', 's') + T(235, 440, 'band', 's') + T(565, 440, 'band', 's') + T(400, 100, 'two chairs face to face', 't') + T(400, 150, 'heavy bags on the seats', 's'))
put(DS, 'setup.e2.1', chairs(60, 630, hband(180, 285, 390) + f'<path d="M285,390 Q400,520 515,390" fill="none" stroke="#7a5a3a" stroke-width="5"/>' + hband(515, 620, 390)) + bag(400, 458, 60, 60, '#c98b5a') + T(400, 100, 'hang a light bag in the middle', 't') + T(400, 580, 'the string sags', 's'))
put(DS, 'setup.e2.2', chairs(10, 680, hband(120, 250, 390) + cstring(250, 390, 550, 394) + hband(550, 680, 390)) + bag(400, 400, 60, 60, '#c98b5a') + T(400, 100, 'pull the chairs further apart', 't') + T(400, 580, 'the string is almost flat, the bands longer', 's'))

# ---------- everyday forces ----------
def scale(x, y, reading, books=0):
    b = rect(x, y + 50, 400, 120, '#cfd6e0', 24) + rect(x + 50, y + 10, 300, 40, '#e9edf3', 6) + rect(x + 130, y + 80, 140, 56, '#cfe8c8', 6) + T(x + 200, y + 120, reading, 't')
    for k in range(books): b += book(x + 90, y - 40 * (k + 1) + 10, 220, 40, ('#7a6bb5', '#4aa3df')[k])
    return b
put(EF, 'setup.e2.0', rect(-10, 480, 820, 140, WOOD, 0) + scale(200, 290, '0') + T(400, 100, 'scale on a flat table', 't') + T(400, 250, 'switch on with nothing on it', 's'))
put(EF, 'setup.e2.1', rect(-10, 480, 820, 140, WOOD, 0) + scale(200, 290, '1200', 2) + T(400, 100, 'books on the scale', 't') + T(400, 560, 'write the reading, then add a third book', 's'))
put(EF, 'setup.e3.0', rect(80, 130, 170, 330, '#e8a64a', 8) + rect(100, 160, 130, 90, '#fff6e0', 6) + T(165, 215, 'cereal', 's') + ''.join(dashed(100 + 43 * k, 270, 100 + 43 * k, 440) for k in range(1, 3)) + dashed(100, 355, 230, 355)
    + ''.join(rect(330 + 48 * (k % 3), 340 + 48 * (k // 3), 40, 40, '#e8a64a', 2) for k in range(6)) + T(400, 480, 'squares about 5 cm', 's', 'start')
    + rect(560, 150, 150, 70, '#c4c9d4', 10) + rect(560, 150, 150, 28, RED, 10) + clip(635, 270, 1.6) + T(635, 355, 'clip sticks to the magnet', 's') + T(400, 590, 'cut 20 squares from the cereal box', 's'))

# ---------- fields and four forces ----------
def magnet_u(cx, y, s=1):
    return (f'<path d="M{cx - 50 * s},{y + 70 * s} L{cx - 50 * s},{y + 25 * s} A{50 * s},{50 * s} 0 0 1 {cx + 50 * s},{y + 25 * s} L{cx + 50 * s},{y + 70 * s}" fill="none" stroke="{INK}" stroke-width="{38 * s}" stroke-linejoin="round"/>'
            f'<path d="M{cx - 50 * s},{y + 70 * s} L{cx - 50 * s},{y + 25 * s} A{50 * s},{50 * s} 0 0 1 {cx + 50 * s},{y + 25 * s} L{cx + 50 * s},{y + 70 * s}" fill="none" stroke="{RED}" stroke-width="{30 * s}" stroke-linejoin="round"/>'
            + rect(cx - 66 * s, y + 70 * s, 32 * s, 22 * s, STEEL, 2) + rect(cx + 34 * s, y + 70 * s, 32 * s, 22 * s, STEEL, 2))
def tableline(y): return rect(-10, y, 820, 620 - y, WOOD, 0)
put(FI, 'setup.e1.0', tableline(500) + magnet_u(400, 130) + clip(400, 400, 1.3) + thin(400, 416, 400, 500, '#7a5a3a', 4) + rect(384, 488, 32, 14, '#fff', 2) + ruler_v(560, 220, 280, 20, 34)
    + T(250, 200, 'magnet', 's', 'end') + T(300, 410, 'clip', 's', 'end') + T(300, 470, '1 cm thread', 's', 'end') + title('The clip hangs up in the air'))
put(FI, 'setup.e1.2', tableline(500) + magnet_u(400, 130) + clip(400, 400, 1.3) + thin(400, 416, 400, 500, '#7a5a3a', 4) + rect(260, 330, 280, 12, PAPER, 2) + ruler_v(640, 220, 280, 20, 34)
    + T(250, 200, 'magnet', 's', 'end') + T(300, 420, 'clip', 's', 'end') + T(400, 310, 'paper in the gap', 's') + title('The clip is still up'))
put(FI, 'setup.e2.0', floor(500) + rect(20, 180, 400, 28, WOOD, 4) + rect(40, 208, 24, 292, WOOD, 2) + thin(380, 208, 380, 380, '#7a5a3a', 4) + hexnut(380, 400, 26)
    + rect(460, 220, 150, 280, '#4aa3df', 6) + rect(460, 220, 22, 280, '#2f78ad', 3) + T(535, 340, 'book', 't') + T(300, 470, 'nut', 's') + T(240, 150, 'table edge', 's') + T(400, 80, 'let the nut hang still', 't'))
def lift(top, bottom, lab, ytop=150):
    return tableline(500) + top + bottom + ruler_v(560, 250, 250, 20, 34) + T(400, 90, lab, 't')
comb = rect(330, 150, 150, 36, '#4aa3df', 6) + ''.join(rect(338 + 14 * k, 186, 6, 34, '#4aa3df', 1) for k in range(10))
put(FF, 'setup.e1.2', lift(comb, rect(385, 300, 40, 26, PAPER, 2, 'transform="rotate(-12 405 313)"') + sarrow(405, 380, 405, 345) + rect(385, 480, 40, 20, PAPER, 2), 'The scrap jumps up to the comb') + T(250, 320, 'paper scrap', 's', 'end') + T(250, 200, 'rubbed comb', 's', 'end'))
put(FF, 'setup.e1.3', lift(magnet_u(400, 140, .9), clip(400, 300, 1.2) + sarrow(400, 380, 400, 345) + clip(400, 470, 1.2), 'The clip jumps up to the magnet') + T(250, 190, 'magnet', 's', 'end') + T(300, 470, 'clip on the table', 's', 'end'))
def flagruler():
    b = ruler_v(250, 86, 440, 20, 34)
    for i in range(0, 23, 5): b += T(236, 98 + 20 * i + 6, str(i), 's', 'end')
    return b
put(FF, 'setup.e2.0', door() + flagruler() + band(400, 86, 220) + bag(400, 220, 120, 90) + T(520, 150, 'band', 's', 'start') + T(520, 300, 'small bag', 's', 'start') + T(400, 560, '0 at the top of the ruler', 's'))
put(FF, 'setup.e2.1', door() + flagruler() + band(400, 86, 220) + bag(400, 220, 120, 90) + rect(284, 218, 100, 16, '#ff9ab5', 2) + T(520, 150, 'band', 's', 'start') + T(400, 560, 'paper flag points at a number', 's'))
def packet(x, y): return rect(x, y, 36, 50, '#f4d9c0', 4) + thin(x + 6, y + 14, x + 30, y + 14, GREY, 3)
put(FF, 'setup.e2.2', door() + flagruler() + band(400, 86, 250) + bag(400, 250, 120, 90) + packet(385, 292) + rect(284, 248, 100, 16, '#ff9ab5', 2) + ''.join(packet(520 + 52 * k, 470) for k in range(4)) + T(590, 450, 'four packets', 's') + T(400, 570, 'add one at a time, wait 10 seconds', 's'))
put(FF, 'setup.e2.3', title('Stretch against packets') + thin(150, 500, 700, 500, INK, 5) + thin(150, 500, 150, 120, INK, 5) + ''.join(thin(150 + 130 * i, 500, 150 + 130 * i, 510, INK, 4) + T(150 + 130 * i, 545, str(i), 's') for i in range(1, 5))
    + dashed(150, 500, 670, 180, '#9aa0ab') + ''.join(circ(150 + 130 * i, 500 - 70 * i, 12, RED) for i in range(1, 5)) + T(430, 590, 'number of packets', 's') + T(165, 160, 'stretch', 's', 'start'))

# ---------- how toys work ----------
def taped(x, y, w, h, fill, lvl, tape, letter):
    return bottle(x, y, w, h, fill, lvl) + rect(x + 8, y + h * .45, w - 16, 44, tape, 3) + T(x + w / 2, y + h * .45 + 32, letter, 't')
put(TOY, 'setup.e1.0', rect(-10, 500, 820, 120, WOOD, 0) + taped(100, 220, 120, 280, '#8ecbee', 1, '#fff', 'A') + taped(340, 220, 120, 280, '#d8b062', 1, '#fff', 'B') + taped(580, 220, 120, 280, '#e9f4fb', 0, '#fff', 'C')
    + T(160, 550, 'water', 's') + T(400, 550, 'sand', 's') + T(640, 550, 'empty', 's') + T(400, 100, 'three bottles, same size', 't') + T(400, 150, 'caps on all three', 's'))
put(TOY, 'setup.e1.1', floor(470) + ''.join(book(40, 430 - 40 * k, 160, 40, c) for k, c in enumerate(('#7a6bb5', '#4aa3df', '#e8593b'))) + poly([(60, 310), (740, 450), (740, 470), (60, 330)], '#e2c08d')
    + thin(190, 336, 190, 308, RED, 6) + T(330, 300, 'start line', 's') + rect(700, 456, 80, 14, YEL, 2) + T(700, 520, 'finish: ruler', 's') + T(130, 270, 'raised about 10 cm', 's', 'start') + title('A sloping board'))
put(TOY, 'setup.e1.3', title('Tick the winner of each race') + rect(70, 110, 660, 400, PAPER, 6) + ''.join(thin(70, 190 + 80 * i, 730, 190 + 80 * i, '#b9d3e8', 3) for i in range(4)) + ''.join(thin(250 + 160 * i, 110, 250 + 160 * i, 510, '#d98a8a', 3) for i in range(4))
    + ''.join(T(330 + 160 * i, 160, f'race {i + 1}', 's') for i in range(3)) + ''.join(T(160, 245 + 80 * i, s, 't') for i, s in enumerate(('A v B', 'A v C', 'B v C'))))
CARD = [(310, 150), (590, 190), (640, 390), (450, 520), (270, 360)]
HOLES = ((345, 180), (585, 215), (460, 485))
def holes(): return ''.join(circ(x, y, 9, '#fff6e0') for x, y in HOLES)
put(TOY, 'setup.e2.1', poly(CARD, '#e2c08d') + holes() + '<g transform="translate(345 180) rotate(-28)">' + poly([(40, -14), (40, 14), (0, 0)], '#e8c9a0') + rect(40, -14, 250, 28, '#f2b94a', 3) + '</g>')
SHIFT = [(x, y - 50) for x, y in CARD]
put(TOY, 'setup.e2.2', poly(SHIFT, '#e2c08d') + rect(120, 120, 560, 24, '#f2b94a', 3) + rect(70, 144, 80, 50, '#4aa3df', 3) + rect(650, 144, 80, 50, '#4aa3df', 3)
    + circ(345, 130, 9, '#fff6e0') + thin(345, 130, 345, 500, '#7a5a3a', 3) + dashed(345, 140, 345, 330, RED) + circ(345, 520, 22, '#c9a03a') + rect(335, 540, 20, 40, '#c9a03a', 2) + T(400, 95, 'pencil', 's') + T(560, 300, 'draw along the thread', 's'))
P = (470, 330)
def through(h, k): return (h[0] + (P[0] - h[0]) * k, h[1] + (P[1] - h[1]) * k)
put(TOY, 'setup.e2.3', poly(CARD, '#e2c08d') + ''.join(thin(x, y, *through((x, y), 1.35), RED, 4) for x, y in HOLES) + holes() + circ(P[0], P[1], 10, INK) + T(560, 330, 'balance point', 's', 'start') + T(400, 90, 'the lines cross at one point', 't'))

# ---------- normal force ----------
put(NF, 'setup.e2.0', floor(470) + ''.join(book(120, 470 - 40 * (k + 1), 150, 40, c) + book(530, 470 - 40 * (k + 1), 150, 40, c) for k, c in enumerate(('#7a6bb5', '#4aa3df', '#e8593b')))
    + rect(110, 346, 580, 10, '#f2d98a', 2) + sarrow(400, 400, 275, 400) + sarrow(400, 400, 525, 400) + T(400, 440, 'gap about 22 cm', 's') + T(400, 100, 'a card bridge', 't') + T(400, 320, 'card strip', 's'))
def sagbridge(x, n, sag):
    b = book(x, 420, 60, 50, '#7a6bb5') + book(x + 190, 420, 60, 50, '#7a6bb5')
    b += f'<path d="M{x},418 Q{x + 125},{418 + 2 * sag} {x + 250},418" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{x},418 Q{x + 125},{418 + 2 * sag} {x + 250},418" fill="none" stroke="#f2d98a" stroke-width="6" stroke-linecap="round"/>'
    for k in range(n): b += bottle(x + 125 - 14 * n + 28 * k - 4, 418 + sag - 76 + 16, 26, 60, '#8ecbee', 1, BLUE)
    return b + T(x + 125, 540, f'{n} bottle' + ('s' if n > 1 else ''), 's')
put(NF, 'setup.e2.2', floor(470) + sagbridge(30, 1, 8) + sagbridge(290, 2, 20) + sagbridge(550, 4, 38) + title('The card bends more each time'))
def field_loop(a, u, sign):
    return f'<path d="M520,300 C{520 + a},{300 + sign * u} {280 - a},{300 + sign * u} 280,300" fill="none" stroke="{INK}" stroke-width="3.5"/>' + f'<polygon points="388,{300 + sign * .75 * u} 410,{300 + sign * .75 * u - 10} 410,{300 + sign * .75 * u + 10}" fill="{INK}"/>'
put(NF, 'term.23', title('A bar magnet and its field') + ''.join(field_loop(a, u, sg) for a, u in ((50, 110), (110, 170), (170, 230)) for sg in (-1, 1))
    + rect(280, 265, 120, 70, BLUE, 2) + rect(400, 265, 120, 70, RED, 2) + T(340, 312, 'S', 't') + T(460, 312, 'N', 't') + T(400, 580, 'lines run from the N end round to the S end', 's'))
put(NF, 'expl.16', title('Where a fingertip meets a table') + rect(100, 110, 600, 130, '#f4d9c0', 20) + rect(100, 370, 600, 130, '#d9b97a', 6)
    + ''.join(circ(160 + 120 * i, 200, 44, '#8ecbee').replace('class="o"', 'class="o" fill-opacity=".5"') + dot(160 + 120 * i, 200, 9, RED) + circ(160 + 120 * i, 410, 44, '#c3e08a').replace('class="o"', 'class="o" fill-opacity=".5"') + dot(160 + 120 * i, 410, 9, INK) for i in range(5))
    + ''.join(sarrow(220 + 120 * i, 305, 220 + 120 * i, 262) + sarrow(220 + 120 * i, 305, 220 + 120 * i, 348) for i in (0, 2)) + sarrow(460, 305, 460, 262) + sarrow(460, 305, 460, 348)
    + T(400, 95, 'atoms of the fingertip', 's') + T(400, 540, 'atoms of the table', 's') + T(660, 310, 'clouds push apart', 's', 'end'))

# ---------- gene editing ----------
def tick(x, y): return f'<polyline points="{x - 12},{y} {x - 3},{y + 10} {x + 14},{y - 12}" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round"/>'
def tiny(x, y, s, col=INK): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 15px sans-serif;fill:{col}">{s}</text>'
grng = random.Random(11)
def letters(n): return ''.join(grng.choice('ACGT') for _ in range(n))
def sheet(y, name):
    b = grid(60, y, 680, 150, 40, 6, '#9bbfdc') + T(400, y - 14, name, 't')
    return b + ''.join(tiny(68.5 + 17 * i, y + 18 + 25 * j, c) for j in range(2) for i, c in enumerate(letters(8)))
put(GE, 'setup.e1.0', sheet(120, 'rice') + sheet(370, 'fish') + T(400, 570, '6 rows of 40 squares on each sheet', 's'))
row = 'GACCAGTCATGCAGTC'
guide = 'GACCA'
put(GE, 'setup.e1.2', title('Slide a 5-letter guide along the row') + ''.join(rect(40 + 45 * i, 350, 45, 56, PAPER, 2) + T(62 + 45 * i, 390, c, 't') for i, c in enumerate(row))
    + ''.join(rect(40 + 45 * (3 + i), 220, 45, 56, '#f2d98a', 2) + T(62 + 45 * (3 + i), 260, c, 't') for i, c in enumerate(guide)) + tick(62 + 45 * 4, 435) + T(400, 520, 'one match ticked: the same letter in the same place', 's'))
pts = [(0, 165), (1, 205), (2, 300), (3, 480)]
put(GE, 'setup.e1.3', title('Graph the averages') + thin(120, 520, 720, 520, INK, 5) + thin(120, 520, 120, 110, INK, 5) + ''.join(thin(200 + 160 * i, 520, 200 + 160 * i, 530, INK, 4) for i in range(4))
    + f'<polyline points="{" ".join(f"{200 + 160 * i},{y}" for i, y in pts)}" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 7"/>'
    + ''.join(circ(200 + 160 * i, y, 13, RED) for i, y in pts) + T(420, 580, 'guide length', 's') + T(140, 130, 'matches', 's', 'start'))
gr2 = random.Random(21)
put(GE, 'setup.e2.0', title('100 random letters') + ''.join(rect(60 + 34 * c, 100 + 60 * r, 34, 60, PAPER, 2) + T(77 + 34 * c, 140 + 60 * r, gr2.choice('ACGT'), 't') for r in range(5) for c in range(20)) + T(400, 480, 'five rows of twenty', 's'))
base = letters(12)
def mutate(t, rg):
    L = list(t); i = rg.randrange(len(L)); L[i] = rg.choice([c for c in 'ACGT' if c != L[i]]); return ''.join(L), i
rows = [(base, None)]
mr = random.Random(2)
for _ in range(3):
    t, i = mutate(rows[-1][0], mr); rows.append((t, i))
put(GE, 'setup.e2.2', title('Copy the copy, circle each slip') + ''.join(
    ''.join(rect(40 + 50 * c, 110 + 110 * k, 50, 60, PAPER, 2) + T(65 + 50 * c, 152 + 110 * k, ch, 't') for c, ch in enumerate(t)) + (f'<ellipse cx="{65 + 50 * i}" cy="{140 + 110 * k}" rx="30" ry="40" fill="none" stroke="{RED}" stroke-width="5"/>' if i is not None else '')
    + T(40, 100 + 110 * k, ('original', 'copy 1', 'copy 2', 'copy 3')[k], 's', 'start') for k, (t, i) in enumerate(rows)))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

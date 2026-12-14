"""Code-drawn diagrams for Science units: photosynthesis L5, plant senses L5, plant variety L5, plant life cycle L5,
pollination L5, seed dispersal L5, seeds and germination L5, more senses L5.
python3 app/build/drawings_py/l45_h121.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, caterpillar, INK

out = {}
RED, BLUE, GREEN, DGREEN, YEL, PINK, SKY, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#3f8a35', '#f6c744', '#f4a6b8', '#bfe3f5', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, col=None):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def ground(y, f='#c9a06a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def lf(x, y, rx, ry, rot=0, f=GREEN): return el(x, y, rx, ry, f, rot) + f'<line class="o" x1="{x - rx * .85}" y1="{y}" x2="{x + rx * .85}" y2="{y}" transform="rotate({rot} {x} {y})" style="stroke-width:2.5"/>'
def seed(x, y, s=1, f='#e8c26a', rot=0): return el(x, y, 14 * s, 9 * s, f, rot)
def plant(x, y, h, f=GREEN, leaves=4, flower=None):
    b = thin(x, y, x, y - h, DGREEN, 8)
    for k in range(leaves):
        yy = y - h * (k + 1) / (leaves + 1); s = 1 if k % 2 == 0 else -1
        b += lf(x + s * 34, yy, 34, 14, -s * 25, f)
    if flower: b += circ(x, y - h - 4, 16, flower)
    return b
def wavy(x0, y0, L, amp, wlen, col=INK, w=4, ph=0, step=5):
    pts = [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
    return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    pts = [(cx + r * math.cos(math.radians(60 * k + rot)), cy + r * math.sin(math.radians(60 * k + rot))) for k in range(6)]
    return poly([(round(x), round(y)) for x, y in pts], f)
def timeline(y, x0=60, x1=740): return thin(x0, y, x1, y, INK, 5) + f'<path d="M{x1-12},{y-9} L{x1+6},{y} L{x1-12},{y+9}" fill="none" stroke="{INK}" stroke-width="4"/>'
def balance(tilt, left, right, lx=220, rx=580):
    y = 250
    b = f'<path class="o" d="M400,{y+20} L360,520 L440,520Z" fill="#b8b8c0"/>' + rect(300, 520, 200, 24, '#8f8f98', 6)
    dy = tilt
    b += thin(lx, y - dy, rx, y + dy, INK, 8) + circ(400, y, 12, YEL)
    for x, yy in ((lx, y - dy), (rx, y + dy)):
        b += thin(x, yy, x - 70, yy + 110, INK, 3) + thin(x, yy, x + 70, yy + 110, INK, 3) + path(f'M{x-90},{yy+110} L{x+90},{yy+110} Q{x},{yy+150} {x-90},{yy+110}Z', '#c9ced8')
    return b + g(left, lx, y - dy + 110) + g(right, rx, y + dy + 110)

P1, P2, P3, P4, P5, P6, P7, P8 = ('sci.plants.photosynthesis.L5', 'sci.plants.plant-senses.L5', 'sci.plants.plant-variety.L5', 'sci.seeds-and-life-cycles.plant-life-cycle.L5',
    'sci.seeds-and-life-cycles.pollination.L5', 'sci.seeds-and-life-cycles.seed-dispersal.L5', 'sci.seeds-and-life-cycles.seeds-and-germination.L5', 'sci.senses.more-senses.L5')

# ---------- photosynthesis ----------
put(P1, 'term.0', sun(110, 110, 38) + lf(400, 300, 190, 95, -8, GREEN) + thin(300, 330, 100, 420, DGREEN, 8)
    + arrow(90, 210, 250, 280) + T(130, 200, 'carbon dioxide', 's', 'start').replace('x="130"', 'x="40"') + arrow(90, 480, 300, 350) + T(90, 520, 'water', 's')
    + arrow(480, 230, 640, 130) + T(680, 120, 'sugar', 's') + arrow(540, 330, 700, 330) + T(715, 380, 'oxygen', 's'))
put(P1, 'term.3', rect(100, 90, 600, 420, '#c9e8a8', 24) + rect(125, 115, 550, 370, '#eaf7d8', 14) + ''.join(el(x, y, 46, 28, DGREEN, r) + el(x, y, 30, 8, GREEN, r) for x, y, r in ((230, 220, 15), (400, 190, -10), (540, 250, 20), (300, 370, -20), (480, 400, 10), (600, 380, -15)))
    + el(180, 410, 40, 38, '#9ec9e8') + T(400, 560, 'chloroplasts in one cell', 's') )
put(P1, 'term.4', sun(110, 300, 55) + ''.join(circ(235 + k * 52, 300 + (k % 2) * 6, 11, '#ffe27a') for k in range(6)) + lf(640, 300, 90, 55, -10) + T(400, 440, 'light travels as tiny packets', 's') + T(400, 480, 'of energy', 's'))
def atom():
    b = circ(0, 0, 20, RED) + f'<circle cx="0" cy="0" r="70" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="0" r="130" fill="none" stroke="{INK}" stroke-width="3"/>'
    return b + circ(70, 0, 11, BLUE) + circ(-70, 0, 11, BLUE) + circ(0, -130, 11, YEL) + arrow(60, -26, 78, -100)
put(P1, 'term.11', path('M400,100 C650,150 680,420 400,520 C120,420 150,150 400,100Z', '#fff2cc') + path('M400,150 C560,190 580,400 400,470 C220,400 240,190 400,150Z', GREEN) + thin(400, 110, 400, 520, INK, 4) + thin(400, 520, 400, 570, DGREEN, 10)
    + T(400, 330, 'green', 's') + T(168, 300, 'cream', 's') + T(168, 328, 'edge', 's'))
def hill():
    return path('M60,470 Q300,470 380,330 Q430,230 520,200 Q620,170 740,180', 'none', 8)
put(P1, 'expl.3', title('Making sugar is a climb uphill') + hill() + rect(60, 480, 220, 60, SKY, 10) + T(170, 520, 'CO2 + water', 's') + rect(560, 110, 200, 60, '#fff', 10) + T(660, 150, 'sugar + oxygen', 's')
    + arrow(190, 440, 330, 330) + T(150, 380, 'sunlight', 's') + sun(120, 270, 28) + path('M610,200 Q560,330 440,440', 'none').replace('class="o"', 'class="o" marker-end="url(#a)" stroke-dasharray="9 8"') + T(600, 380, 'energy out', 's') + T(600, 410, '(when we use it)', 's'))
def vleaf(brown=False):
    b = path('M400,60 C640,120 660,350 400,500 C140,350 160,120 400,60Z', '#fff2cc')
    b += path('M400,110 C560,160 570,330 400,440 C230,330 240,160 400,110Z', '#2f6f95' if brown else GREEN)
    return b + thin(400, 70, 400, 500, INK, 3) + thin(400, 500, 400, 560, DGREEN, 10)
put(P1, 'expl.7', title('Only the green parts make starch') + g(vleaf(False), 20, 20, .6) + g(vleaf(True).replace('#fff2cc', '#d9b98a'), 400, 20, .6) + T(210, 480, 'before', 's') + T(590, 480, 'after iodine', 's') + T(210, 520, 'green and cream', 's') + T(590, 520, 'blue-black = starch', 's') + T(590, 555, 'cream stays brown', 's'))

# ---------- plant senses ----------
def bitten(x, y):
    return lf(x, y, 80, 38, 0) + circ(x - 20, y - 36, 14, '#fff6e0') + circ(x - 4, y - 38, 12, '#fff6e0')
def sender_receiver():
    return (thin(150, 520, 150, 330, DGREEN, 8) + lf(150, 330, 85, 36, -20) + circ(122, 290, 14, '#fff6e0') + thin(640, 520, 640, 330, DGREEN, 8) + lf(640, 330, 85, 36, 20)
            + path('M240,300 Q400,200 560,300', 'none', 6).replace('class="o"', 'class="o" marker-end="url(#a)"'))
put(P2, 'expl.0', title('Plants pass a warning') + sender_receiver() + T(150, 580, 'sender', 's') + T(640, 580, 'receiver', 's') + T(400, 205, 'carrier', 's') + T(150, 160, 'bitten leaf', 's') + T(640, 160, 'far leaf', 's') + thin(150, 520, 640, 520, '#c9a06a', 3))
put(P2, 'term.2', title('Sender, carrier, receiver') + lf(130, 340, 80, 34, -15) + circ(105, 305, 12, '#fff6e0') + T(130, 420, 'sender', 's') + wavy(250, 300, 300, 24, 100, BLUE, 5) + T(400, 400, 'carrier', 's') + T(400, 430, '(smell in the air)', 's')
    + el(660, 330, 50, 18, YEL, -10) + el(630, 305, 30, 14, '#e8f0f5', -30) + el(680, 305, 30, 14, '#e8f0f5', 30) + T(660, 420, 'receiver', 's') + T(660, 450, '(wasp)', 's'))
put(P2, 'term.4', thin(300, 540, 300, 190, DGREEN, 9) + lf(210, 250, 70, 28, 25) + lf(390, 200, 75, 30, -20) + lf(220, 400, 65, 26, 20) + circ(160, 230, 12, '#fff6e0') + ''.join(circ(300, 480 - k * 55, 9, YEL) for k in range(5)) + T(160, 190, 'damaged leaf', 's') + T(500, 160, 'healthy leaf', 's') + T(520, 520, 'a message travels up the stem', 's') + thin(300, 540, 300, 575, '#8a5a30', 6))
put(P2, 'term.5', title('Cell to cell') + ''.join(rect(40 + k * 150, 230, 130, 140, '#d9f0c0', 16) + circ(105 + k * 150, 300, 28, '#9ec9e8') for k in range(5)) + ''.join(f'<polygon points="{150 + k * 150},265 {172 + k * 150},300 {156 + k * 150},300 {170 + k * 150},335 {136 + k * 150},292 {152 + k * 150},292" fill="{YEL}" stroke="{INK}" stroke-width="2.5"/>' for k in range(4)) + T(400, 450, 'a tiny electric signal hops from cell to cell', 's'))
put(P2, 'term.9', ground(300) + path('M330,300 Q330,200 400,200 Q470,200 470,300Z', '#e8593b') + rect(385, 300, 30, 70, '#fff', 6) + ''.join(f'<polyline points="{400},{370} {400 + dx},{420 + k * 20} {400 + dx * 2},{470 + k * 15}" fill="none" stroke="#fff" stroke-width="3"/>' for k, dx in enumerate((-90, -50, -20, 20, 50, 90, -120, 120))) + ''.join(thin(400, 370, 400 + dx, 540, '#fff', 3) for dx in (-200, -150, 150, 200)) + T(400, 150, 'mushroom', 's') + T(400, 580, 'the web of threads is much bigger', 's'))
put(P2, 'term.10', title('A swap') + ground(240, '#b88a5a') + rect(330, 60, 140, 190, '#8a5a30', 10) + path('M400,240 Q300,350 200,380 M400,240 Q400,360 400,430 M400,240 Q500,350 600,380', 'none', 14, '#8a5a30') + ''.join(thin(x, y, x + dx, y + 30, '#fff', 3) for x, y, dx in ((250, 365, -60), (300, 330, -60), (400, 400, -50), (400, 400, 60), (550, 360, 60), (500, 330, 70), (210, 380, 20)))
    + arrow(180, 450, 280, 380) + T(180, 495, 'sugar to fungus', 's') + arrow(620, 460, 540, 380) + T(630, 505, 'minerals to tree', 's'))
put(P2, 'term.11', title('Two plants, one web') + ground(300, '#b88a5a') + plant(220, 300, 190, GREEN, 3) + plant(580, 300, 160, GREEN, 3) + path('M220,300 Q220,370 150,400 M220,300 Q240,380 260,420', 'none', 6, '#8a5a30') + path('M580,300 Q580,370 650,400 M580,300 Q560,380 540,420', 'none', 6, '#8a5a30') + wavy(160, 420, 480, 30, 160, '#fff', 5) + wavy(160, 480, 480, 20, 120, '#fff', 4, 1) + T(400, 575, 'fine threads link the roots', 's'))
put(P2, 'expl.1', title('A signal in two minutes') + path('M400,200 C560,230 560,420 400,500 C240,420 240,230 400,200Z', GREEN) + thin(400, 200, 400, 500, INK, 3) + ''.join(thin(400, 330 + k * 30 - 40, 400 + s * 90, 300 + k * 30, INK, 3) for s in (-1, 1) for k in (0, 1)) + circ(330, 260, 16, '#fff6e0') + ''.join(f'<circle cx="400" cy="400" r="{r}" fill="none" stroke="{YEL}" stroke-width="5" opacity=".8"/>' for r in (35, 70, 105)) + circ(660, 160, 60, '#fff') + thin(660, 160, 660, 115, INK, 5) + thin(660, 160, 690, 175, INK, 5) + T(660, 250, '2 minutes', 's') + T(400, 560, 'seen from above', 's'))
put(P2, 'term.7', ground(230, '#b88a5a') + path('M400,230 Q380,330 400,430', 'none', 18, '#8a5a30') + ''.join(circ(400 + math.cos(a) * r, 440 + math.sin(a) * r, 5, BLUE) for a, r in ((0.3, 60), (1.0, 90), (2.0, 80), (2.8, 100), (3.6, 90), (4.3, 110), (5.2, 70), (6.0, 100))) + T(400, 180, 'root tip', 's') + T(400, 570, 'dots spread into the soil water', 's'))


put(P1, 'term.5', g(atom(), 400, 310) + T(400, 520, 'light pushes an electron to a higher ring', 's'))
put(P1, 'term.9', ground(500, '#b88a5a') + thin(300, 500, 300, 190, DGREEN, 9) + lf(240, 230, 60, 26, 25) + lf(380, 170, 60, 26, -25) + path('M300,500 L240,570 M300,500 L300,580 M300,500 L360,570', 'none', 7, '#8a5a30')
    + thin(300, 330, 510, 300, DGREEN, 8) + circ(535, 300, 45, RED) + thin(300, 250, 300, 470, YEL, 4).replace('stroke-width="4"', 'stroke-width="4" stroke-dasharray="2 12"') + arrow(330, 290, 460, 300) + T(300, 120, 'leaf makes sugar', 's') + T(420, 400, 'tubes carry sugar', 's') + T(535, 372, 'fruit', 's') + T(300, 595, 'root', 's'))
put(P2, 'term.0', title('A caterpillar bite') + lf(400, 340, 250, 120, 0) + circ(630, 260, 22, '#fff6e0') + circ(660, 300, 22, '#fff6e0') + circ(648, 345, 18, '#fff6e0') + caterpillar(560, 215, .8) + T(400, 520, 'a leaf with a bite taken out', 's'))
put(P2, 'expl.2', title('Smell as a message') + ground(500, '#b88a5a') + plant(210, 500, 260, GREEN, 4) + circ(150, 260, 12, '#fff6e0') + wavy(270, 250, 250, 26, 110, BLUE, 4) + ''.join(circ(300 + k * 45, 330 + (k % 2) * 25, 6, BLUE) for k in range(5)) + plant(600, 500, 200, GREEN, 3) + el(500, 160, 38, 14, YEL, -5) + el(482, 140, 22, 10, '#e8f0f5', -30) + el(520, 140, 22, 10, '#e8f0f5', 30)
    + T(210, 110, 'chewed maize', 's') + T(620, 290, 'neighbour', 's') + T(500, 205, 'wasp', 's'))
put(P2, 'expl.3', ground(190, '#b88a5a') + rect(100, 50, 100, 140, '#8a5a30', 10) + path('M150,190 Q150,300 90,370 M150,190 Q230,290 270,340', 'none', 12, '#8a5a30') + ''.join(thin(x, y, x + dx, y + 25, '#fff', 3) for x, y, dx in ((120, 270, -50), (150, 290, -40), (200, 260, 50), (230, 300, 60), (100, 330, 30), (260, 335, 50)))
    + wavy(290, 420, 440, 20, 140, '#fff', 4) + wavy(200, 500, 520, 16, 120, '#fff', 4, 2) + arrow(430, 250, 300, 300) + T(560, 245, 'sugar to the fungus', 's') + arrow(620, 330, 520, 330) + T(610, 365, 'water and minerals to the root', 's').replace('610', '540'))

# ---------- plant variety ----------
def bean_half(x, y):
    return el(x, y, 120, 80, '#c8553d') + el(x + 4, y, 100, 62, '#f3e2b8') + el(x - 40, y - 6, 22, 30, '#9fd06a', 30) + path(f'M{x-20},{y-20} q40,30 20,50', 'none', 5, '#6fae48')
put(P3, 'term.3', title('A bean holds a baby plant') + bean_half(400, 300) + arrow(240, 460, 360, 330) + T(240, 495, 'tiny young plant', 's') + T(400, 420, 'food store', 's') + T(400, 560, 'soaked rajma bean, split open', 's'))
put(P3, 'term.11', rect(60, 60, 680, 480, '#bfe3f5', 14) + path('M400,100 C660,170 650,420 400,520 C150,420 140,170 400,100Z', '#7ab648') + thin(400, 100, 400, 520, '#e9f6c8', 6) + ''.join(thin(400, 150 + k * 70, 400 + s * 150, 120 + k * 70, '#e9f6c8', 4) for s in (-1, 1) for k in range(4)) + ''.join(thin(400 + s * 75, 135 + k * 70, 400 + s * 85, 105 + k * 70 + 25, '#e9f6c8', 2.5) for s in (-1, 1) for k in range(3)) + T(400, 575, 'veins against a bright window', 's'))
def branch_tree(labels):
    b = thin(400, 120, 400, 190, INK, 5) + thin(150, 190, 650, 190, INK, 5)
    for k, (x, lab, f) in enumerate(labels):
        b += thin(x, 190, x, 260, INK, 5) + rect(x - 85, 260, 170, 90, f, 14) + T(x, 315, lab, 's')
    return b + rect(300, 70, 200, 60, '#fff', 14) + T(400, 108, 'plants', 's')
put(P3, 'term.13', title('Four big plant groups') + branch_tree([(150, 'mosses', '#9fd06a'), (320, 'ferns', '#7ab648'), (480, 'conifers', '#3f8a35'), (650, 'flowering', PINK)]) + T(400, 450, 'each group is a branch,', 's') + T(400, 482, 'not a step on a ladder', 's'))
put(P3, 'term.15', title('A tree of plant groups') + thin(400, 560, 400, 450, BROWN, 14) + ''.join(thin(400, 450, x, 330, BROWN, 9) for x in (130, 290, 510, 670)) + ''.join(rect(x - 70, 270, 140, 56, f, 14) + T(x, 307, lab, 's') for x, lab, f in ((130, 'mosses', '#9fd06a'), (290, 'ferns', '#7ab648'), (510, 'conifers', '#3f8a35'), (670, 'flowering', PINK))) + el(400, 540, 90, 26, '#6fc08a') + T(400, 590, 'green alga at the root', 's'))
def cycle_item(x, y, kind):
    if kind == 'seed': return el(x, y, 34, 22, '#e8c26a')
    if kind == 'seedling': return thin(x, y + 30, x, y - 10, DGREEN, 6) + lf(x - 22, y - 12, 22, 10, 30) + lf(x + 22, y - 12, 22, 10, -30)
    if kind == 'plant': return plant(x, y + 40, 90, GREEN, 3)
    if kind == 'flower': return thin(x, y + 40, x, y, DGREEN, 6) + ''.join(el(x + 24 * math.cos(a), y - 6 + 24 * math.sin(a), 16, 10, PINK, math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)]) + circ(x, y - 6, 12, YEL)
    return path(f'M{x-14},{y-30} Q{x+14},{y-30} {x+16},{y+30} Q{x-4},{y+36} {x-14},{y-30}Z', '#9fd06a') + ''.join(seed(x + 1, y - 14 + k * 16, .6, '#e8c26a', 90) for k in range(3))
put(P4, 'term.0', title('A plant life cycle') + ''.join(cycle_item(x, y, k) for x, y, k in ((400, 120, 'seed'), (610, 230, 'seedling'), (560, 430, 'plant'), (240, 430, 'flower'), (190, 230, 'pod'))) + ''.join(arrow(*v) for v in ((450, 120, 560, 190), (620, 300, 600, 360), (500, 480, 330, 480), (210, 380, 190, 300), (230, 175, 340, 125)))
    + T(400, 80, 'seed', 's').replace('y="80"', 'y="75"') + T(700, 250, 'seedling', 's') + T(640, 540, 'grown plant', 's') + T(240, 540, 'flower', 's') + T(110, 240, 'pod of', 's').replace('x="110"', 'x="100"') + T(100, 268, 'seeds', 's'))
put(P4, 'term.2', title('The same plant, growing') + ''.join(ground(520) if k == 0 else '' for k in range(1)) + ''.join(plant(160 + k * 240, 520, h, GREEN, n) for k, (h, n) in enumerate(((100, 1), (200, 3), (330, 5)))) + T(160, 580, 'week 1', 's') + T(400, 580, 'week 3', 's') + T(640, 580, 'week 6', 's'))
put(P4, 'term.3', title('Mustard in flower') + ground(540) + thin(400, 540, 400, 190, DGREEN, 8) + ''.join(lf(400 + s * 40, 470 - k * 60, 40, 14, -s * 20) for s in (-1, 1) for k in range(2)) + ''.join(circ(400 + dx, 160 + dy, 17, YEL) for dx, dy in ((0, 0), (-34, 20), (34, 20), (-18, 50), (18, 50), (0, 24))) + thin(400, 190, 330, 220, DGREEN, 5) + circ(320, 225, 14, YEL) + thin(400, 220, 470, 250, DGREEN, 5) + circ(480, 255, 14, YEL) + T(400, 590, 'many small yellow flowers', 's'))
put(P4, 'term.12', title('Paddy through the months') + timeline(470, 40, 760) + ''.join(plant(110 + k * 190, 470, h, c, 3 if h > 100 else 1) + T(110 + k * 190, 520, lab, 's') + thin(110 + k * 190, 470, 110 + k * 190, 480, INK, 3) for k, (h, c, lab) in enumerate(((70, GREEN, 'June'), (190, '#4fae4a', 'August'), (230, YEL, 'October'), (150, '#d9b96a', 'December')))) + T(400, 580, 'seedling, green plant, grain, dry straw', 's'))
put(P4, 'term.15', title('Short life, long life') + timeline(250, 60, 760) + rect(60, 200, 40, 40, GREEN, 6) + T(80, 190, 'moong', 's') + timeline(420, 60, 760) + rect(60, 370, 560, 40, BROWN, 6) + T(340, 360, 'coconut palm', 's') + T(400, 530, 'same time line, very different bars', 's'))
put(P4, 'term.19', title('Seeds or wood') + balance(0, plant(0, 70, 70, GREEN, 2) + ''.join(seed(-40 + k * 20, 78, .7) for k in range(5)), rect(-50, -10, 100, 70, BROWN, 8) + thin(0, -10, 0, -60, BROWN, 18)))
put(P3, 'expl.5', title('Not a ladder: a bush') + g(thin(0, 0, 0, 260, '#8f8f98', 8) + thin(90, 0, 90, 260, '#8f8f98', 8) + ''.join(thin(0, y, 90, y, '#8f8f98', 7) for y in (30, 90, 150, 210)) + thin(-20, 260, 110, 20, RED, 9) + thin(110, 260, -20, 20, RED, 9), 130, 200)
    + thin(560, 570, 560, 440, BROWN, 14) + ''.join(thin(560, 440, x, 340, BROWN, 8) for x in (440, 520, 600, 680)) + ''.join(rect(x - 48, 280, 96, 50, f, 12) + T(x, 313, lab, 's') for x, lab, f in ((440, 'moss', '#9fd06a'), (520, 'fern', '#7ab648'), (600, 'pine', '#3f8a35'), (680, 'lotus', PINK))))
put(P4, 'expl.4', title('A trade: seeds or a strong body') + balance(0, plant(0, 70, 70, GREEN, 2) + ''.join(seed(-60 + k * 20, 80, .7) for k in range(7)), rect(-50, 0, 100, 60, BROWN, 8) + thin(0, 0, 0, -60, BROWN, 22) + el(0, -75, 35, 18, DGREEN)) + T(150, 550, 'small plant,', 's') + T(150, 578, 'many seeds', 's') + T(650, 550, 'young tree,', 's') + T(650, 578, 'no seeds yet', 's'))

# ---------- pollination ----------
put(P5, 'term.2', title('Five petals') + ''.join(el(400 + 120 * math.sin(math.radians(a)), 320 - 120 * math.cos(math.radians(a)), 70, 105, RED, a) for a in (-72, -36, 0, 36, 72)).replace('rx="70"', 'rx="48"') + circ(400, 440, 20, '#b9372a') + T(400, 560, 'petals laid out in a fan', 's'))
put(P5, 'term.9', title('Stigma, style, ovary') + thin(400, 160, 400, 380, '#9fd06a', 16) + el(400, 150, 50, 28, RED) + el(400, 440, 100, 80, '#9fd06a') + T(560, 160, 'stigma', 's', 'start') + T(470, 290, 'style', 's', 'start') + T(530, 450, 'ovary', 's', 'start') + T(400, 570, 'the carpel', 's'))
put(P5, 'term.19', path('M300,150 Q400,110 500,150 L520,430 Q400,520 280,430Z', '#d9f0c0') + circ(400, 140, 24, YEL) + path('M400,160 Q420,260 400,330', 'none', 7, '#f2a516') + el(400, 390, 40, 30, '#fff') + dot(400, 390, 10, '#9ec9e8') + T(400, 70, 'pollen grain on the stigma', 's') + T(620, 300, 'pollen tube', 's') + T(620, 400, 'ovule', 's') + T(400, 570, 'cut-open carpel', 's'))
put(P5, 'term.20', el(400, 380, 150, 130, '#fff') + el(400, 410, 60, 50, '#9ec9e8') + dot(400, 410, 14, '#e8593b') + dot(360, 360, 8, '#f2a516') + dot(440, 360, 8, '#f2a516') + path('M400,40 Q460,160 410,280', 'none', 9, '#f2a516') + T(560, 120, 'pollen tube', 's') + T(620, 400, 'ovule', 's') + T(400, 580, 'two small cells ready to join the egg', 's'))

# ---------- seed dispersal ----------
def tree(x, y, s=1):
    return g(rect(-18, -10, 36, 140, BROWN, 6) + circ(0, -60, 90, '#4fae4a') + circ(-70, -30, 60, '#3f8a35') + circ(70, -30, 60, '#3f8a35'), x, y, s)
put(P6, 'term.0', ground(500) + tree(400, 280, 1) + ''.join(arrow(400 + 110 * math.cos(math.radians(a)), 200 - 70 * math.sin(math.radians(a)) * 1.2, 400 + 250 * math.cos(math.radians(a)), 200 - 150 * math.sin(math.radians(a))) for a in (20, 55, 125, 160)) + ''.join(seed(x, y, .8) for x, y in ((645, 140), (555, 52), (245, 52), (155, 140))))
put(P6, 'term.3', title('Sheet or ball: which falls slower?') + rect(160, 150, 120, 12, '#fff', 3) + ''.join(arrow(180 + k * 25, 330, 180 + k * 25, 190).replace('stroke', 'stroke') for k in range(5)) + circ(580, 160, 30, '#fff') + arrow(580, 260, 580, 200) + T(220, 400, 'flat sheet: air pushes', 's') + T(220, 430, 'up on a wide area', 's') + T(580, 400, 'ball: less air push', 's') + T(220, 500, 'slow fall', 's') + T(580, 500, 'fast fall', 's'))
put(P6, 'term.4', title('Weight against drag') + g(el(0, 0, 14, 20, '#e8c26a') + el(-40, -40, 50, 14, '#cfa56a', 30), 400, 280, 1.6) + arrow(400, 330, 400, 460) + T(400, 500, 'weight (pulls down)', 's') + arrow(400, 230, 400, 100) + T(400, 85, 'drag (pushes up)', 's') + T(620, 290, 'equal arrows:', 's') + T(620, 320, 'steady slow fall', 's'))
put(P6, 'term.9', title('Most seeds land close') + ground(500) + tree(400, 280, .5) + ''.join(seed(400 + dx, 490, .6) for dx in (-60, -40, -25, -12, 10, 25, 38, 55, 70, -80, 90)) + ''.join(seed(400 + dx, 490, .6) for dx in (150, 190, -170)) + ''.join(seed(x, 490, .6) for x in (320, 480)) + T(400, 560, 'many near the trunk, few far away, three very far', 's'))
put(P6, 'term.14', rect(-10, 380, 820, 240, '#7cc4ee', 0) + thin(0, 380, 800, 380, INK, 4) + path('M120,60 Q400,20 680,80', 'none', 14, BROWN) + ''.join(el(x, 155, 14, 70, '#6fae48', 0) + circ(x, 90, 10, '#8a5a30') for x in (300, 400, 500)) + g(el(0, 0, 14, 70, '#6fae48'), 560, 450) + T(400, 560, 'seedling floats upright', 's'))
put(P6, 'expl.10', title('Biggest seed, smallest seed') + balance(-50, el(0, 0, 55, 36, '#6b4a2a'), ''.join(dot(-30 + k * 12, 0, 3, '#8a5a30') for k in range(6))) + T(220, 560, 'coco de mer', 's') + T(580, 560, 'orchid dust seeds', 's'))

# ---------- seeds and germination ----------
put(P7, 'term.7', title('Three labels for a fair test') + ''.join(rect(120, 110 + k * 140, 560, 100, f, 16) + T(400, 172 + k * 140, lab, 't') for k, (lab, f) in enumerate((('change one thing', '#f9d4cc'), ('measure the result', SKY), ('keep the rest the same', '#d9f0c0')))))
put(P7, 'expl.3', title('Dry cell and wet cell') + rect(60, 130, 300, 260, '#e8e0cc', 10) + ''.join(rect(90 + (k % 3) * 90, 160 + (k // 3) * 100, 70, 70, '#cfc4a8', 6) for k in range(6)) + rect(440, 130, 300, 260, '#d9eef7', 40) + ''.join(circ(480 + (k % 3) * 90, 190 + (k // 3) * 100, 32, '#9ec9e8') + thin(470 + (k % 3) * 90, 240 + (k // 3) * 100, 500 + (k % 3) * 90, 250 + (k // 3) * 100, INK, 3) for k in range(6)) + T(210, 450, 'dry seed cell: packed', 's') + T(210, 480, 'and held still', 's') + T(590, 450, 'wet seed cell: parts', 's') + T(590, 480, 'move about', 's'))
put(P7, 'expl.7', title('How long can a seed wait?') + timeline(330, 60, 760) + ''.join(thin(x, 320, x, 340, INK, 3) + T(x, 370, lab, 's') for x, lab in ((60, '0'), (105, '140'), (476, '1,300'), (700, '2,000'))) + ''.join(el(x, 270, 20, 13, c) + T(x, 230, lab, 's') for x, c, lab in ((105, '#d9c49a', 'mullein'), (476, '#8a5a30', 'lotus'), (700, '#6b4a2a', 'date palm'))) + T(400, 450, 'years since the seed was formed', 's'))

# ---------- more senses ----------
def compass(r=110):
    b = circ(0, 0, r, '#fff') + ''.join(T(*v) for v in ((0, -r + 28, 'N', 't'), (0, r - 12, 'S', 't'), (r - 20, 9, 'E', 't'), (-r + 20, 9, 'W', 't')))
    return b + poly([(0, -r + 40), (14, 0), (-14, 0)], RED) + poly([(0, r - 40), (14, 0), (-14, 0)], '#c9ced8') + circ(0, 0, 7, INK)
put(P8, 'term.15', title('A compass needle') + g(compass(), 400, 320, 1.4) + T(400, 580, 'the red end points north', 's'))
def comb(x, y, rot=0):
    return g(rect(-120, -22, 240, 44, '#4aa3df', 6) + ''.join(thin(-110 + k * 14, 22, -110 + k * 14, 60, INK, 3) for k in range(17)), x, y, 1, rot)
put(P8, 'term.7', title('A rubbed comb lifts paper bits') + comb(400, 150) + ''.join(T(400 + k * 40 - 80, 150 + 7, '+', 't') for k in range(5)) + ''.join(rect(x, y, 22, 14, '#fff', 2) for x, y in ((300, 300), (360, 380), (430, 330), (480, 400), (390, 450), (330, 440))) + ''.join(arrow(x + 10, y - 6, x + 10 + (400 - x) * .2, 230) for x, y in ((300, 290), (430, 320), (480, 390))) + T(400, 560, 'paper bits leap up to the comb', 's'))
put(P8, 'expl.19', title('Which one is kiki?') + poly([(200 + 90 * math.cos(math.radians(a)) * (1 if k % 2 == 0 else .4), 270 + 90 * math.sin(math.radians(a)) * (1 if k % 2 == 0 else .4)) for k, a in enumerate(range(-90, 270, 36))], YEL) + ''.join(circ(560 + dx, 270 + dy, 52, '#cfd8e0') for dx, dy in ((0, 0), (-50, 20), (50, 20), (-25, -35), (30, -30))) + rect(130, 410, 140, 60, '#fff', 8) + T(200, 450, 'kiki', 't') + rect(490, 410, 140, 60, '#fff', 8) + T(560, 450, 'bouba', 't') + T(400, 540, 'most people match the sharp word to the spiky shape', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

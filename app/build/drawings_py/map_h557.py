"""Code-drawn everyday objects, set-ups and diagrams (batch h557): Spot-it and set-up step pictures, flat style.
python3 app/build/drawings_py/map_h557.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK, ant
out = {}
GREEN, DK, BROWN, W, STEEL, GL = '#5fae4a', '#3f8a3a', '#a0693a', '#ffffff', '#c9d2dc', '#cfeaf7'
RED, ORG, YEL, BLUE, TAN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#e3d3a0'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def P(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def rect(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def el(x, y, rx, ry, f, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def poly(ps, f, sw=4, extra=''): return f'<polygon points="{P(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def path(d, f='none', sw=4, extra=''):
    st = '' if 'stroke="' in extra else f'stroke="{INK}" '
    return f'<path d="{d}" fill="{f}" {st}stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(ps, col=INK, w=4, dash=None): return f'<polyline points="{P(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arr(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 14
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln([(x1, y1), (x2 - 8 * math.cos(a), y2 - 8 * math.sin(a))], col, w) + f'<polygon points="{P(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 42, s, 't')
def tbl(x, y, cw, rh, heads, rows, hf='#f6e3a8'):
    s = ''
    for j, h in enumerate(heads): s += rect(x + sum(cw[:j]), y, cw[j], rh, hf, 0, 3) + T(x + sum(cw[:j]) + cw[j] / 2, y + rh / 2 + 7, h, 's')
    for i, r in enumerate(rows):
        for j, c in enumerate(r): s += rect(x + sum(cw[:j]), y + rh * (i + 1), cw[j], rh, W, 0, 3) + (T(x + sum(cw[:j]) + cw[j] / 2, y + rh * (i + 1) + rh / 2 + 7, c, 's') if c else '')
    return s
def drop(x, y, s=1, f=BLUE): return f'<path d="M{x},{y - 14 * s} C{x + 10 * s},{y - 2 * s} {x + 9 * s},{y + 10 * s} {x},{y + 10 * s} C{x - 9 * s},{y + 10 * s} {x - 10 * s},{y - 2 * s} {x},{y - 14 * s}Z" fill="{f}" stroke="{INK}" stroke-width="3"/>'
def table_top(y=470): return rect(0, y, 800, 130, '#d9b98a', 0, 4)

# ---- water-transport L3: grass blades with a drop at each tip
U = 'sci.plants.water-transport.L3'
b = rect(0, 500, 800, 100, '#8a6a44', 0)
for i, x in enumerate(range(110, 720, 100)):
    h = 330 + (i % 3) * 20; lean = (i % 3 - 1) * 30
    b += poly([(x - 16, 500), (x + lean, 500 - h), (x + 16, 500)], GREEN, 4) + ln([(x, 500), (x + lean * .9, 500 - h + 30)], DK, 3)
    b += drop(x + lean, 500 - h + 24, 1.3)
b += T(400, 560, 'one drop at the tip of each blade', 't')
put(U, 'setup.a6.1', b + title('Grass blades up close'))

# ---- seed dispersal L4: hook side pressed on sock and spoon
U = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
b = ''
sock = path('M110,150 L220,150 L220,330 C300,350 330,400 290,440 C250,480 150,470 120,420 C100,380 110,330 110,300Z', '#e8a0b4', 4)
for k in range(8): b += ''
b += sock + ''.join(path(f'M{112},{175 + 28 * k} L{218},{175 + 28 * k}', 'none', 2, 'opacity=".4"') for k in range(5))
b += rect(110, 135, 110, 24, '#f4c9d4', 5)
# spoon
b += el(560, 380, 70, 105, STEEL, 4, 0) + el(560, 380, 48, 82, '#e6ebf0', 3) + rect(545, 90, 30, 190, STEEL, 12)
# hook strips
def strip(x, y, w=80, h=46):
    s = rect(x, y, w, h, '#4a5a7a', 6)
    for i in range(7):
        for j in range(3): s += path(f'M{x + 10 + i * 10},{y + 10 + j * 12} q4,-8 8,0', 'none', 2, 'stroke="#d9e2f0"')
    return s
b += strip(215, 250) + strip(480, 360, 80, 46)
b += arr(250, 200, 250, 246, INK, 4) + arr(520, 310, 520, 356, INK, 4)
b += T(165, 500, 'Woollen sock') + T(560, 535, 'Steel spoon') + T(255, 580, 'hook side pressed on each', 's')
put(U, 'setup.a1.1', b + title('Press the hooks on and lift'))

# ---- perception L5: pencil in tumbler looks bent
U = 'sci.senses.perception.L5'
b = table_top(470)
b += path('M270,200 L300,500 Q400,520 500,500 L530,200Z', GL, 5, 'fill-opacity=".8"')
b += f'<path d="M277,290 L525,290 L504,495 Q400,515 296,495Z" fill="{BLUE}" fill-opacity=".35"/>'
b += ln([(277, 290), (525, 290)], BLUE, 4)
# pencil: above water straight, below shifted to the right
pc = '#f6c744'
b += poly([(398, 90), (438, 100), (448, 290), (410, 290)], pc, 4)
b += poly([(398, 90), (388, 70), (432, 82)], '#f2d9b0', 3) + poly([(388, 70), (392, 74), (396, 66)], INK, 2)
b += poly([(410, 290), (448, 290), (475, 440), (437, 445)], pc, 4)
b += T(155, 292, 'water line', 's') + arr(215, 288, 270, 288, INK, 3)
b += T(400, 575, 'a pencil in a tumbler of water', 's')
put(U, 'setup.a2.0', b + title('It looks bent at the water line'))

# ---- birth of solar system L4: tumbler from above, tea leaves spiral
U = 'sci.sky.birth-of-solar-system.L4'
b = circ(400, 320, 220, STEEL, 6) + circ(400, 320, 188, '#c98a3f', 5) + circ(400, 320, 188, 'none', 2, 'stroke-opacity=".3"')
sp = []
for i in range(160):
    t = i / 160 * 4.2 * math.pi; r = 8 + t * 13.5
    sp.append((400 + r * math.cos(t), 320 + r * math.sin(t)))
rn = random.Random(3)
for i in range(0, 160, 4):
    x, y = sp[i]; b += el(x + rn.uniform(-4, 4), y + rn.uniform(-4, 4), 9, 4.5, '#4f6b2a', 2.5, rn.randint(0, 180))
b += path('M360,160 Q470,140 560,230', 'none', 5, 'stroke-dasharray="1 14"') if False else ''
b += arr(300, 520, 235, 470, INK, 3) if False else ''
put(U, 'spot.2', b + T(400, 590, 'tea leaves circling in a steel tumbler, seen from above', 's') + title('A spiral in the tumbler'))

# ---- exploring space L4: reading glasses and a pocket magnifier
U = 'sci.sky.exploring-space.L4'
b = table_top(360)
# glasses
for cx in (170, 340): b += circ(cx, 300, 62, GL, 6, 'fill-opacity=".7"') + path(f'M{cx - 35},{275} q20,-18 45,-12', 'none', 4, 'stroke="#fff"')
b += path('M232,290 Q255,265 278,290', 'none', 6) + ln([(108, 292), (60, 255), (45, 300), (48, 340)], INK, 6) + ln([(402, 292), (440, 270)], INK, 6)
b += T(255, 415, 'Reading glasses')
# magnifier
b += circ(600, 270, 70, GL, 6, 'fill-opacity=".7"') + circ(600, 270, 56, 'none', 2, 'stroke-opacity=".4"') + path('M565,240 q15,-20 40,-22', 'none', 4, 'stroke="#fff"')
b += ln([(650, 322), (715, 395)], '#6b4a3a', 20) + ln([(650, 322), (715, 395)], '#a0693a', 12) + ln([(645, 317), (655, 327)], INK, 14)
b += T(620, 470, 'Pocket magnifier')
put(U, 'spot.8', b + title('Two kinds of glass lens'))

# ---- doppler L5: string along balloon, then ruler
U = 'sci.sound.doppler-and-shock.L5'
b = ''
b += el(400, 200, 190, 105, '#e8593b', 5) + poly([(392, 300), (408, 300), (400, 318)], '#c84a30', 3)
ps = []
for t in range(0, 101):
    a = math.radians(-180 + 1.8 * t * 1.0); ps.append((400 + 190 * math.cos(a) * 1.0, 200 + 105 * math.sin(a) * -1 * -1))
b += circ(215, 205, 8, INK, 2) + circ(585, 205, 8, INK, 2)
b += path('M215,205 C230,330 570,330 585,205', 'none', 5, f'stroke="{YEL}"')
b += path('M215,205 C230,330 570,330 585,205', 'none', 2, 'stroke-dasharray="1 10"')
b += T(215, 175, 'dot', 's') + T(585, 175, 'dot', 's') + T(400, 355, 'string along the balloon', 's')
# ruler with string straight
b += rect(100, 440, 600, 56, '#f2d9a0', 4)
for i in range(0, 61): b += ln([(100 + i * 10, 440), (100 + i * 10, 440 + (28 if i % 10 == 0 else 14 if i % 5 == 0 else 8))], INK, 2)
b += ln([(130, 425), (560, 425)], YEL, 6) + circ(130, 425, 6, INK, 2) + circ(560, 425, 6, INK, 2)
b += T(400, 540, 'then the string laid straight against a ruler', 's')
put(U, 'setup.a3.1', b + title('Measure the string'))

# ---- music L4: phone with a spectrum app, one tall line
U = 'sci.sound.music.L4'
b = rect(250, 70, 300, 500, '#2d3350', 36, 6) + rect(268, 120, 264, 400, '#10142e', 8, 3) + rect(370, 88, 60, 10, '#10142e', 5, 0)
b += circ(400, 545, 12, '#10142e', 2)
b += ln([(285, 470), (515, 470)], '#8c93a6', 3)
rn = random.Random(7)
for i in range(30):
    x = 290 + i * 7.5; h = 6 + rn.random() * 14
    if i == 11: continue
    b += ln([(x, 470), (x, 470 - h)], '#7fd0f0', 3)
b += ln([(290 + 11 * 7.5, 470), (290 + 11 * 7.5, 215)], '#f6c744', 8)
b += T(400, 170, 'Spectrum', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#10142e"')
b += T(400, 505, 'pitch  →', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#10142e"')
b += T(655, 240, 'one tall line', 's') + arr(610, 250, 395 - 10 + 0, 280, INK, 3) if False else T(655, 300, 'one tall', 's') + T(655, 328, 'line = a', 's') + T(655, 356, 'whistle', 's') + arr(600, 320, 560 - 8, 320, INK, 3) if False else ''
b += T(125, 300, 'one tall line', 's') + T(125, 328, 'for a whistle', 's') + arr(185, 345, 282 + 0, 400, INK, 3) if False else ''
put(U, 'setup.a3.0', b + T(660, 300, 'A whistle:', 's') + T(660, 328, 'one tall line', 's') + title('A spectrum app listens'))

# ---- space L4: football with highlighted panels
U = 'sci.space-time.space.L4'
b = circ(400, 320, 230, W, 6)
def pent(cx, cy, r, rot): return [(cx + r * math.cos(math.radians(rot + 72 * k)), cy + r * math.sin(math.radians(rot + 72 * k))) for k in range(5)]
def hexa(cx, cy, r, rot): return [(cx + r * math.cos(math.radians(rot + 60 * k)), cy + r * math.sin(math.radians(rot + 60 * k))) for k in range(6)]
b += f'<defs><clipPath id="fb"><circle cx="400" cy="320" r="228"/></clipPath></defs><g clip-path="url(#fb)">'
b += poly(pent(400, 320, 62, -90), '#2d3350', 4)
cols = ['#e8593b', '#f6c744', '#4aa3df', '#8a4fb3', '#5fae4a']
for k in range(5):
    a = math.radians(-90 + 36 + 72 * k - 36 + 36)  # direction of each neighbour
    a = math.radians(-90 + 72 * k + 36) - math.radians(36)
    a = math.radians(-54 + 72 * k)
    cx = 400 + 118 * math.cos(a); cy = 320 + 118 * math.sin(a)
    b += poly(hexa(cx, cy, 60, math.degrees(a) + 30 + 0), cols[k], 4)
for k in range(5):
    a = math.radians(-90 + 72 * k)
    cx = 400 + 215 * math.cos(a); cy = 320 + 215 * math.sin(a)
    b += poly(pent(cx, cy, 62, -90 + 72 * k + 180), '#2d3350', 4)
b += '</g>' + circ(400, 320, 230, 'none', 6)
put(U, 'spot.0', b + T(400, 590, 'a football stitched from flat panels', 's') + title('Panels make a ball'))

# ---- space L4: ant winding out, straight home
U = 'sci.space-time.space.L4'
b = ''
for i in range(0, 800, 100): b += ln([(i, 70), (i, 540)], '#d8c9a0', 3)
for j in range(70, 541, 94): b += ln([(0, j), (800, j)], '#d8c9a0', 3)
b += rect(0, 70, 800, 470, 'none', 0, 0)
nest = (640, 400)
wind = [(640, 400), (590, 450), (520, 430), (470, 360), (390, 330), (330, 380), (300, 300), (230, 250), (180, 300), (160, 220), (200, 160)]
b += path('M' + ' L'.join(f'{x},{y}' for x, y in wind), 'none', 5, 'stroke-dasharray="14 10"')
b += ln([(200, 160), (640, 400)], RED, 5)
b += circ(640, 400, 30, '#6b4a3a', 4) + circ(640, 400, 12, '#3a2a20', 2)
b += f'<g transform="translate(200 160) rotate(40) scale(.36)">{ant()}</g>'
b += T(280, 130, 'winding path out', 's', 'start') + T(470, 215, 'straight line home', 's', 'start').replace('class="s"', 'class="s" style="fill:#c84a30"')
put(U, 'spot.5', b + title('An ant on the floor') if False else b + title('An ant on a tiled floor'))

# ---- evaporation L3: misty mirror with a clear patch
U = 'sci.states.evaporation-and-condensation.L3'
b = rect(160, 80, 480, 440, '#e4edf2', 14, 8)
b += rect(176, 96, 448, 408, '#dfe9ee', 6, 0)
rn = random.Random(1)
b += f'<defs><clipPath id="mc"><rect x="176" y="96" width="448" height="408"/></clipPath></defs><g clip-path="url(#mc)">'
b += el(400, 300, 200, 190, '#f4f7f9', 0, 0, 'opacity=".9"')
for i in range(90): b += f'<circle cx="{rn.uniform(180, 620):.0f}" cy="{rn.uniform(100, 500):.0f}" r="{rn.uniform(2, 4.5):.1f}" fill="#fff" stroke="#9db2c0" stroke-width="1.5"/>'
b += el(400, 300, 115, 85, '#a9cde0', 3, 0) + '</g>'
b += path('M310,255 q40,-30 90,-28', 'none', 5, 'stroke="#fff" stroke-opacity=".8"')
b += drop(595, 190, 1.3) + ln([(595, 230), (595, 300)], '#fff', 3, '1 10')
b += T(400, 575, 'a clear patch wiped in the mist', 's')
put(U, 'spot.3', b + title('A misty bathroom mirror'))

# ---- liquids up close L5 a1.0: soapy water bowl, straw blowing froth
U = 'sci.states.liquids-up-close.L5'
b = table_top(470)
b += path('M150,300 L190,455 Q400,490 610,455 L650,300Z', '#f2efe6', 5)
b += path('M165,350 L650,350 L618,452 Q400,486 182,452Z', '#cfeaf7', 0, 'fill-opacity=".9"')
b += path('M162,350 L638,350', 'none', 4, 'stroke="#4aa3df"')
rn = random.Random(4)
for i in range(46):
    x = rn.uniform(250, 560); y = rn.uniform(296, 345); b += circ(x, y, rn.uniform(10, 22), '#ffffff', 3, 'fill-opacity=".7"')
b += ln([(560, 80), (500, 200), (470, 340)], '#e8593b', 14) + ln([(560, 80), (500, 200), (470, 340)], '#f28a7a', 6)
b += T(650, 150, 'straw', 's') + T(400, 570, 'an inch of soapy water; blow gently', 's')
put(U, 'setup.a1.0', b + title('Blow froth into the bowl'))

# ---- liquids a3.0: four surfaces side by side
U = 'sci.states.liquids-up-close.L5'
b = ''
cx4 = [(140, 'Steel plate', STEEL), (320, 'Plastic', '#7fb8e0'), (500, 'Leaf', GREEN), (680, 'Paper', '#f4efe0')]
for x, n, c in cx4:
    b += rect(x - 70, 250, 140, 120, c, 8)
    if n == 'Leaf': b += ln([(x - 60, 310), (x + 60, 310)], DK, 3)
    if n == 'Paper': b += ''.join(ln([(x - 55, 275 + 22 * k), (x + 55, 275 + 22 * k)], '#c8c0a8', 2) for k in range(4))
    if n == 'Steel plate': b += ln([(x - 50, 275), (x - 20, 270)], W, 5)
    b += T(x, 420, n, 's')
b += T(400, 520, 'the same test on each', 's')
put(U, 'setup.a3.0', b + title('Four surfaces to try'))

# ---- particles p1.1: toothpick pushing blue blob into jelly (side view)
U = 'sci.states.particles.L5'
b = table_top(500)
b += path('M200,500 L240,260 Q400,180 560,260 L600,500Z', '#f6a8b8', 5)
b += path('M240,260 Q400,180 560,260', 'none', 3, 'stroke="#fff" stroke-opacity=".7"')
b += ln([(400, 80), (400, 330)], '#d9b98a', 8)
b += el(400, 345, 36, 28, BLUE, 4)
b += T(400, 570, 'toothpick pushes blue colour into the centre', 's')
b += T(660, 380, 'jelly', 's') + arr(630, 370, 580, 370, INK, 3)
put(U, 'setup.p1.1', b + title('Colour into the jelly'))

# ---- plasma a2.1: bulb box with printed words
U = 'sci.states.plasma.L4'
b = poly([(150, 190), (560, 190), (680, 120), (270, 120)], '#e9c98e', 4) + poly([(560, 190), (680, 120), (680, 400), (560, 470)], '#c9a36a', 4) + rect(150, 190, 410, 280, '#f0d9a8', 3)
b += rect(200, 240, 310, 180, '#fff6e0', 6) + T(355, 300, 'LED', 't') + T(355, 345, 'CFL', 't') + T(355, 390, 'fluorescent', 't')
b += path('M590,430 q-10,-60 20,-70 q30,10 20,70', 'none', 0)
put(U, 'setup.a2.1', b + T(400, 540, 'a spare bulb box, words printed on the side', 's') + title('Read the box'))

# ---- dark matter spot.5: fan from below, two blade tips marked
U = 'sci.story-of-universe.dark-matter-and-energy.L5'
b = ''
for k in range(3):
    a = math.radians(-90 + 120 * k + 20)
    c, s_ = math.cos(a), math.sin(a)
    pts_ = [(400 + 30 * math.cos(a - .3), 310 + 30 * math.sin(a - .3)), (400 + 250 * math.cos(a - .12), 310 + 250 * math.sin(a - .12)), (400 + 250 * math.cos(a + .12), 310 + 250 * math.sin(a + .12)), (400 + 30 * math.cos(a + .3), 310 + 30 * math.sin(a + .3))]
    b += poly(pts_, '#cfa56a', 4)
b += circ(400, 310, 42, STEEL, 5) + circ(400, 310, 14, '#8c93a6', 3)
tips = []
for k in (0, 1):
    a = math.radians(-90 + 120 * k + 20); tips.append((400 + 255 * math.cos(a), 310 + 255 * math.sin(a)))
for (x, y), n in zip(tips, ('A', 'B')): b += circ(x, y, 14, RED, 4) + T(x + (30 if x > 400 else -30), y + 8, n, 't')
b += T(400, 590, 'ceiling fan switched on, seen from below', 's')
put(U, 'spot.5', b + title('Two blade tips'))

# ---- dark matter a2.0: 100 squares on squared paper
U = 'sci.story-of-universe.dark-matter-and-energy.L5'
b = rect(180, 70, 440, 440, '#fffdf4', 0, 5)
for i in range(1, 10):
    b += ln([(180 + 44 * i, 70), (180 + 44 * i, 510)], '#7fb0d0', 2) + ln([(180, 70 + 44 * i), (620, 70 + 44 * i)], '#7fb0d0', 2)
b += rect(180, 70, 440, 440, 'none', 0, 5)
b += arr(180, 540, 620, 540, INK, 3) + T(400, 580, '10 across', 's') + arr(150, 70, 150, 510, INK, 3) + T(75, 295, '10 down', 's')
put(U, 'setup.a2.0', b + title('A block of 100 squares') if False else b + T(400, 38, '100 squares', 't'))

# ---- atoms spot.7: pencil line with zoom of layers
U = 'sci.the-very-small.atoms.L3'
b = rect(30, 440, 740, 100, '#f4efe0', 0, 4) + ln([(60, 490), (420, 490)], '#5a5a66', 12)
b += poly([(420, 490), (500, 430), (545, 470), (470, 520)], '#f2d9b0', 4) + poly([(420, 490), (432, 507), (452, 508), (470, 520)], '#5a5a66', 3)
b += ln([(500, 430), (700, 280)], '#f6c744', 36) + ln([(500, 430), (700, 280)], INK, 3) if False else ''
b += circ(560, 280, 170, W, 6)
b += f'<defs><clipPath id="zm"><circle cx="560" cy="280" r="166"/></clipPath></defs><g clip-path="url(#zm)">'
for row in range(5):
    y = 170 + row * 52
    for i in range(10):
        x = 400 + i * 40 + (20 if row % 2 else 0)
        b += circ(x, y, 17, '#6b6f86', 3)
    b += ln([(380, y + 26), (760, y + 26)], '#fff', 0)
b += '</g>' + circ(560, 280, 170, 'none', 6)
b += ln([(330, 450), (440, 380)], INK, 3, '8 8')
b += T(560, 70, 'zoom in: layers of atoms', 's') if False else ''
b += T(150, 578, 'a line of pencil', 's') + T(580, 578, 'layers of atoms (schematic)', 's')
put(U, 'spot.7', b + title('Pencil lead, zoomed in'))

# ---- light wave or packet L4 a3.3: two paper pictures coloured by counts
U = 'sci.the-very-small.light-wave-or-packet.L4'
def dots(x0, y0, n, spread, seed):
    rn = random.Random(seed); s = ''
    for i in range(n):
        x = x0 + 120 + rn.gauss(0, spread[0]); y = y0 + 150 + rn.gauss(0, spread[1])
        if x0 + 8 < x < x0 + 232 and y0 + 8 < y < y0 + 292: s += f'<rect x="{x - 4:.0f}" y="{y - 4:.0f}" width="9" height="9" fill="#2d3350" opacity=".75"/>'
    return s
b = rect(60, 130, 240, 300, '#fffdf4', 4) + dots(60, 130, 60, (60, 60), 1) + rect(500, 130, 240, 300, '#fffdf4', 4)
rn = random.Random(2)
for i in range(11):
    for j in range(14):
        v = 80 + int(40 * math.sin(i / 2) * 0)
        b += f'<rect x="{508 + i * 20.6:.1f}" y="{138 + j * 20.6:.1f}" width="20.6" height="20.6" fill="#2d3350" opacity=".5"/>'
b += T(180, 475, 'blotchy', 't') + T(620, 475, 'smooth', 't') + T(180, 505, 'few marks', 's') + T(620, 505, 'many marks', 's')
put(U, 'setup.a3.3', b + title('Coloured in by counts'))

# ---- rivers spot.4: spilled water along tiles to a drain
U = 'sci.water.rivers.L5'
b = ''
for i in range(0, 800, 100):
    for j in range(60, 540, 100): b += rect(i, j, 100, 100, '#e8e4d8', 0, 3)
b += path('M110,170 C180,170 200,250 280,260 C380,275 390,320 470,340 C550,360 560,420 640,440', 'none', 36, f'stroke="{BLUE}" stroke-opacity=".55" ')
b += path('M110,170 C180,170 200,250 280,260 C380,275 390,320 470,340 C550,360 560,420 640,440', 'none', 4, 'stroke="#fff" stroke-opacity=".7" stroke-dasharray="1 16"')
b += circ(110, 150, 52, STEEL, 5) + circ(110, 150, 36, '#7a4a2a', 3) + el(110, 170, 36, 12, BLUE, 3)
b += circ(690, 460, 38, '#8c93a6', 5) + ''.join(ln([(690 - 28, 460 + k), (690 + 28, 460 + k)], INK, 3) for k in (-12, 0, 12))
b += T(110, 240, 'spilled mug', 's') + T(690, 520, 'drain', 's')
put(U, 'spot.4', b + title('A tiny river on the floor') if False else b + T(400, 38, 'Spilled water finds its way', 't'))

# ---- clouds spot.4: heaped white clouds with flat grey bottoms
U = 'sci.weather.clouds-and-rain.L4'
b = rect(0, 0, 800, 600, '#bfe3f5', 0, 0, 'opacity="0"')
b += rect(0, 70, 800, 450, '#cfeaf7', 0, 0)
def cumulus(cx, base, w, h):
    cs = [(-.3, .45), (0, .62), (.3, .5), (-.1, .5), (.15, .42)]
    k = f'cl{cx}'
    s = f'<defs><clipPath id="{k}"><rect x="0" y="0" width="800" height="{base}"/></clipPath></defs><g clip-path="url(#{k})">'
    for fill in (INK, W):
        for dx, r in cs:
            s += f'<circle cx="{cx + dx * w:.0f}" cy="{base - h * .45:.0f}" r="{r * h * .7 + (3 if fill == INK else 0):.0f}" fill="{fill}"/>'
    s += f'<rect x="0" y="{base - 22}" width="800" height="22" fill="#8c93a6" fill-opacity="0"/></g>'
    x0 = cx - .3 * w - .45 * h * .7; x1 = cx + .3 * w + .5 * h * .7
    s += f'<rect x="{x0:.0f}" y="{base - 20}" width="{x1 - x0:.0f}" height="20" fill="#8c93a6"/>' + ln([(x0 - 2, base), (x1 + 2, base)], INK, 4)
    return s
b += cumulus(150, 300, 150, 130) + cumulus(400, 330, 190, 190) + cumulus(650, 300, 150, 140)
b += ln([(40, 312), (760, 312)], '#6b6f86', 3, '10 10') if False else ''
b += T(400, 560, 'heaped white tops, flat grey bottoms', 's')
put(U, 'spot.4', b + title('A row of clouds'))

# ---- cells-divide spot.4: lawn with new blades from the base
U = 'sci.what-is-life.cells-divide.L4'
b = rect(0, 460, 800, 140, '#7a5a38', 0, 4) + rect(0, 400, 800, 64, '#6b4a2a', 0, 0) if False else rect(0, 470, 800, 130, '#7a5a38', 0, 4)
rn = random.Random(9)
for i in range(70):
    x = 20 + i * 11 + rn.uniform(-3, 3); h = rn.uniform(110, 170); l = rn.uniform(-12, 12)
    b += ln([(x, 470), (x + l, 470 - h)], '#4a9a3a' if i % 3 else '#5fae4a', 9)
for i in range(16):
    x = 50 + i * 46 + rn.uniform(-8, 8); h = rn.uniform(60, 90)
    b += ln([(x, 470), (x + rn.uniform(-6, 6), 470 - h)], '#b8e06a', 8)
b += T(400, 250, 'new blades push up from the base', 't')
b += arr(400, 275, 400, 440, INK, 3)
put(U, 'spot.4', b + title('A lawn keeps growing'))

# ---- cells L5 spot.4: dosa batter risen with plate on top
U = 'sci.what-is-life.cells.L5'
b = table_top(470)
b += path('M230,260 L250,470 Q400,495 550,470 L570,260Z', STEEL, 5) + el(400, 260, 170, 24, '#e6ebf0', 5)
b += path('M232,262 Q400,170 568,262 Q400,290 232,262Z', '#fff6e0', 4)
rn = random.Random(5)
for i in range(16): b += circ(rn.uniform(290, 510), rn.uniform(222, 258), rn.uniform(3, 6), '#f0e6c8', 2)
b += el(400, 205, 175, 20, STEEL, 5) + el(400, 199, 140, 10, '#e6ebf0', 2)
b += T(400, 560, 'batter risen to the brim; a plate on top', 's')
put(U, 'spot.4', b + title('Dosa batter, next morning'))

# ---- pressure cooker with steam
U = 'sci.air.air-around-us.L4'
b = rect(60, 470, 680, 60, '#4a4a56', 6) + ''.join(el(x, 470, 55, 12, '#ffd84a', 3) for x in (250, 550))
b += path('M200,300 L200,430 Q200,460 230,460 L570,460 Q600,460 600,430 L600,300Z', STEEL, 5)
b += path('M185,300 Q400,240 615,300 L600,300 Q400,262 200,300Z', '#aab4c0', 4) + rect(160, 285, 480, 24, '#8c93a6', 10)
b += rect(380, 235, 40, 26, '#4a4a56', 6) + rect(395, 195, 10, 42, '#8c93a6', 3) + rect(380, 170, 40, 32, INK, 5)
b += rect(100, 330, 100, 28, '#4a4a56', 8) + rect(600, 330, 100, 28, '#4a4a56', 8)
for k, (dx, c) in enumerate(((0, 0), (-30, 1), (30, 1))):
    b += path(f'M{400 + dx},150 q-24,-30 0,-55 q24,-25 0,-55', 'none', 8, 'stroke="#fff" stroke-opacity=".9"') if False else ''
for dx in (-26, 0, 26):
    b += path(f'M{400 + dx},158 q-18,-26 0,-48 q18,-22 0,-48', 'none', 9, 'stroke="#fff"') + path(f'M{400 + dx},158 q-18,-26 0,-48 q18,-22 0,-48', 'none', 3, 'stroke="#9db2c0"')
put(U, 'spot.2', b + T(400, 580, 'steam rushing out of the whistle', 's') + T(400, 38, 'A pressure cooker', 't'))

# ---- air p1.0: card with sticky tape on a window ledge
U = 'sci.air.air-around-us.L5'
b = rect(60, 60, 680, 330, '#cfeaf7', 0, 6) + ln([(400, 60), (400, 390)], INK, 6) + ln([(60, 225), (740, 225)], INK, 6)
b += rect(30, 390, 740, 60, '#d9b98a', 0, 5) + poly([(120, 390), (680, 390), (700, 360), (140, 360)], '#d9b98a', 0, 'opacity="0"')
b += poly([(240, 385), (480, 385), (500, 330), (260, 330)], '#fffdf4', 4)
b += poly([(290, 370), (440, 370), (452, 345), (302, 345)], '#f6e7a0', 3, 'fill-opacity=".8"')
b += T(400, 500, 'a card, sticky tape facing up, on the ledge', 's')
b += arr(640, 470, 470, 372, INK, 3) if False else ''
put(U, 'setup.p1.0', b + title('A dust catcher on the window'))

# ---- bonds spot.2: biscuit end in tea
U = 'sci.chemistry.bonds.L5'
b = table_top(500)
b += path('M200,230 L220,470 Q400,495 580,470 L600,230Z', W, 5)
b += path('M208,300 L586,300 L576,468 Q400,490 224,468Z', '#c98a3f', 0, 'fill-opacity=".9"') + path('M205,300 L596,300', 'none', 3, 'stroke="#8a5a2a"')
b += path('M600,260 q70,10 70,70 q0,60 -70,70', 'none', 10)
b += poly([(360, 80), (440, 80), (440, 330), (360, 330)], '#e4b873', 4, 'transform="rotate(8 400 300)"')
b += poly([(362, 235), (440, 235), (440, 330), (360, 330)], '#a06a30', 0, 'transform="rotate(8 400 300)" opacity=".6"')
b += T(700, 200, 'dark wet line', 's') + arr(650, 212, 450, 250, INK, 3)
put(U, 'spot.2', b + T(400, 575, 'a biscuit dipped in tea; the dark line creeps up', 's') + T(400, 38, 'Tea climbs the biscuit', 't'))

# ---- reaction energy ch1.1: three wrapped ice cubes in cups
U = 'sci.chemistry.reaction-energy.L4'
b = table_top(470)
for x, wrapc, n in ((160, STEEL, 'Foil'), (400, '#e7e2d2', 'Newspaper'), (640, '#e8a0b4', 'Cloth')):
    b += path(f'M{x - 80},300 L{x - 62},470 L{x + 62},470 L{x + 80},300Z', W, 5, 'fill-opacity=".9"') + el(x, 300, 80, 12, '#f3f9fd', 4)
    b += rect(x - 42, 340, 84, 74, wrapc, 12, 4)
    if n == 'Newspaper': b += ''.join(ln([(x - 30, 355 + 12 * k), (x + 30, 355 + 12 * k)], '#8a8a90', 2) for k in range(5))
    if n == 'Foil': b += ln([(x - 30, 355), (x - 10, 395)], W, 4)
    if n == 'Cloth': b += ''.join(ln([(x - 38, 350 + 14 * k), (x + 38, 350 + 14 * k)], '#c8788f', 2, '4 6') for k in range(5))
    b += T(x, 520, n, 's')
put(U, 'setup.ch1.1', b + T(400, 580, 'each wrapped cube sits in its own cup', 's') + title('Three ways to wrap ice'))

# ---- circuits spot.4: lighthouse
U = 'sci.electricity.circuits.L2'
b = rect(0, 0, 800, 600, '#2d3a6c', 0, 0) + rect(0, 440, 800, 160, '#2f6fa8', 0, 0)
rn = random.Random(8)
for i in range(30): b += circ(rn.uniform(20, 780), rn.uniform(60, 330), 2.5, '#fff6e0', 0)
for y in (470, 505, 540): b += path(f'M0,{y} q50,-12 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0', 'none', 3, 'stroke="#7fb0d8"')
b += poly([(110, 470), (230, 470), (400, 440), (520, 440), (700, 470), (700, 600), (110, 600)], '#5a5a66', 0, 'opacity="0"')
b += path('M250,470 L300,430 L520,430 L560,470Z', '#6b6f86', 5)
b += poly([(340, 430), (460, 430), (435, 190), (365, 190)], '#f4efe0', 5)
b += poly([(354, 340), (446, 340), (452, 380), (347, 380)], RED, 0) + poly([(364, 240), (436, 240), (441, 280), (359, 280)], RED, 0)
b += rect(352, 160, 96, 36, '#8c93a6', 4) + rect(368, 112, 64, 50, '#ffe27a', 5) + poly([(358, 112), (400, 74), (442, 112)], RED, 5)
b += poly([(432, 130), (780, 70), (780, 190)], '#ffe27a', 0, 'opacity=".35"') + poly([(368, 130), (20, 70), (20, 190)], '#ffe27a', 0, 'opacity=".35"')
b += T(400, 580, 'a lighthouse lamp shining at dusk', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2d3a6c"')
put(U, 'spot.4', b)

# ---- dimensions spot.2: chair with long and short shadows
U = 'sci.space-time.dimensions.L4'
def chair(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + rect(0, -60, 70, 14, '#c58f55', 3) + rect(0, -150, 14, 100, '#c58f55', 3) + rect(2, -150, 66, 14, '#c58f55', 3)
            + rect(0, -46, 12, 46, '#a0693a', 2) + rect(58, -46, 12, 46, '#a0693a', 2) + '</g>')
b = rect(0, 70, 800, 380, '#f0e6d0', 0, 0) + rect(0, 450, 800, 150, '#d9b98a', 0, 4)
# morning: long shadow to the right on the wall
b += poly([(150, 430), (230, 430), (385, 300), (470, 190), (360, 190), (260, 280)], '#8a7e66', 0, 'opacity=".55"')
b += chair(150, 440, 1.5)
b += T(250, 500, 'Morning', 't') if False else ''
b += rect(480, 70, 4, 380, INK, 0, 0)
b += poly([(560, 440), (620, 440), (650, 390), (650, 350), (580, 350), (560, 400)], '#8a7e66', 0, 'opacity=".55"') + chair(560, 440, 1.0)
b += T(250, 530, 'long shadow, morning', 's') + T(640, 530, 'short shadow, noon', 's')
put(U, 'spot.2', b + title('One chair, two shadows'))

# ---- saree border with mango motifs
U = 'sci.patterns-symmetry.symmetry-in-nature.L4'
def mango(x, y, s=1, f='#f6c744', rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0,-50 C30,-50 48,-20 40,15 C32,50 0,62 -22,45 C-45,25 -40,-30 0,-50Z" fill="{f}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-10,-50 q-4,-18 6,-24 q16,0 20,18 q-10,10 -26,6Z" fill="{GREEN}" stroke="{INK}" stroke-width="3"/><path d="M-12,-8 q8,24 24,30" fill="none" stroke="#e8593b" stroke-width="4" stroke-linecap="round"/></g>')
b = rect(0, 150, 800, 300, '#8a2d4a', 0, 0) + rect(0, 150, 800, 20, '#f6c744', 0, 0) + rect(0, 430, 800, 20, '#f6c744', 0, 0)
for i in range(6): b += mango(75 + i * 130, 300, .9, '#f2a516', 0)
b += ln([(0, 192), (800, 192)], '#f6c744', 3, '4 6') + ln([(0, 408), (800, 408)], '#f6c744', 3, '4 6')
put(U, 'spot.1', b + T(400, 520, 'one motif, repeated, all pointing the same way', 's') + title('A saree border'))

# ---- plant-variety spot.0: rice tin with neem leaves
U = 'sci.plants.plant-variety.L4'
b = table_top(470)
b += path('M200,240 L215,470 Q400,495 585,470 L600,240Z', STEEL, 5) + el(400, 240, 200, 36, '#e6ebf0', 5)
b += el(400, 245, 178, 26, '#f4efe0', 3)
rn = random.Random(11)
for i in range(60): b += el(rn.uniform(250, 550), rn.uniform(232, 258), 7, 2.2, '#fff', 1.5, rn.randint(0, 150))
for x, y, r in ((330, 246, -10), (400, 238, 15), (470, 248, 5), (370, 255, 40)):
    b += f'<g transform="translate({x} {y}) rotate({r})">' + ln([(-40, 0), (40, 0)], '#5a7a30', 4) + ''.join(el(dx, dy, 9, 4, '#5a9a3a', 2, 30 if dy < 0 else -30) for dx in (-30, -12, 8, 26) for dy in (-6, 6)) + '</g>'
b += T(400, 570, 'dry neem leaves lie on top of the rice', 's')
b += T(400, 38, 'A steel rice tin', 't')
put(U, 'spot.0', b)

# ---- inside plants L4 a3.1: stalk with red lines up the leaves
U = 'sci.plants.inside-plants.L4'
b = table_top(500) + '<g transform="translate(0 70) scale(1 .88)">'
b += path('M400,500 L395,330', 'none', 36, 'stroke="#9fd07a"') + path('M400,500 L395,330', 'none', 6, 'stroke="#7fb05a"')
b += path('M395,330 C380,250 330,200 300,130', 'none', 24, 'stroke="#9fd07a"') + path('M395,330 C410,250 450,190 490,120', 'none', 24, 'stroke="#9fd07a"')
for x0, y0, x1, y1 in ((300, 130, 250, 60), (490, 120, 540, 60)):
    pass
b += leafs if False else ''
def lf(cx, cy, rx, ry, rot): return el(cx, cy, rx, ry, '#7fc060', 4, rot)
b += lf(285, 120, 62, 36, -60) + lf(510, 105, 62, 36, 60) + lf(330, 190, 56, 30, -20) + lf(465, 180, 56, 30, 20)
b += path('M400,500 L396,340', 'none', 5, f'stroke="{RED}"') + path('M391,495 L389,345', 'none', 3, f'stroke="{RED}"') + path('M409,495 L405,345', 'none', 3, f'stroke="{RED}"')
b += path('M395,330 C380,250 335,205 295,130', 'none', 4, f'stroke="{RED}"') + path('M395,330 C410,250 455,195 495,120', 'none', 4, f'stroke="{RED}"')
b += path('M330,190 L395,200', 'none', 3, f'stroke="{RED}"') + path('M465,180 L405,200', 'none', 3, f'stroke="{RED}"')
b += '</g>' + T(400, 570, 'red lines running up the stalk and its leaves', 's') + T(400, 38, 'The next morning', 't')
put(U, 'setup.a3.1', b)

# ---- inside plants L5 a2.2: tally sheet
U = 'sci.plants.inside-plants.L5'
def tally(x, y, n):
    s = ''
    for g_ in range(n // 5):
        for k in range(4): s += ln([(x + g_ * 46 + k * 9, y), (x + g_ * 46 + k * 9, y + 36)], INK, 3)
        s += ln([(x + g_ * 46 - 6, y + 30), (x + g_ * 46 + 34, y + 6)], INK, 3)
    for k in range(n % 5): s += ln([(x + (n // 5) * 46 + k * 9, y), (x + (n // 5) * 46 + k * 9, y + 36)], INK, 3)
    return s
b = rect(80, 100, 640, 400, '#fffdf4', 0, 5) + ln([(80, 190), (720, 190)], INK, 4) + ln([(293, 100), (293, 500)], INK, 3) + ln([(506, 100), (506, 500)], INK, 3)
b += T(186, 158, 'core', 't') + T(400, 158, 'outer ring', 't') + T(613, 158, "can't tell", 't')
b += tally(110, 270, 7) + tally(320, 270, 3) + tally(535, 270, 1)
b += ''
put(U, 'setup.a2.2', b)

# ---- animal-learning table
U = 'sci.animal-behaviour.animal-learning.L5'
b = tbl(100, 110, [160, 220, 220], 62, ['Day', 'Who', 'How soon'], [[str(i), '', ''] for i in range(1, 6)])
put(U, 'setup.p1.1', b + title('Write it down each day'))

# ---- seeds & germination spot.5: mango stone with a red shoot in compost -- skipped (plant)
# ---- life-cycle spot.5: potato with white shoots and onion with green tip in a basket
U = 'sci.seeds-and-life-cycles.plant-life-cycle.L3'
b = table_top(500)
b += path('M170,300 L200,500 Q400,525 600,500 L630,300Z', '#c58f55', 5)
for k in range(9): b += ln([(190 + k * 50, 306), (205 + k * 50 - 4, 505)], '#a0693a', 2)
b += path('M165,300 Q400,270 635,300', 'none', 6)
# potato
b += el(300, 270, 82, 54, '#c9a06a', 5, -12) + ''.join(circ(300 + dx, 262 + dy, 4, '#8a6a3a', 0) for dx, dy in ((-30, 0), (20, 15), (35, -18), (-5, 18)))
for x, y, a in ((250, 230, -40), (280, 218, -10), (265, 224, -25)): b += f'<g transform="translate({x} {y}) rotate({a})">' + ln([(0, 0), (0, -52)], INK, 14) + ln([(0, 0), (0, -52)], '#f2f2e8', 8) + '</g>'
# onion
b += path('M480,200 C440,215 400,270 430,310 Q510,330 570,305 C590,260 540,215 505,200Z', '#d98c7a', 5) + ln([(470, 220), (450, 300)], '#b8684f', 2) + ln([(505, 215), (505, 310)], '#b8684f', 2)
b += ln([(492, 205), (490, 130)], GREEN, 14) + ln([(492, 205), (490, 130)], INK, 2) if False else poly([(484, 205), (500, 205), (494, 120)], '#7fc060', 4)
b += T(400, 570, 'a potato with white shoots, an onion with a green tip', 's')
put(U, 'spot.5', b + title('Waking up in the basket') if False else b + T(400, 38, 'Shoots in the basket', 't'))

# ---- plasma etc done; tally of tests skipped
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

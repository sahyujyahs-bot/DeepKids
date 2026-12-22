"""Code-drawn everyday objects, set-up cards and diagrams (batch h535): 'Spot it around you' and set-up step pictures.
Tables with numbers are labelled as examples. python3 app/build/drawings_py/map_h535.py <out dir> writes <unit id>__<key>.svg;
render with render_svg.js, then add with add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap
INK, CREAM, W = '#1f2440', '#fff6e0', '#ffffff'
RED, ORG, YEL, BLUE, GREEN, DGREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#3f8a3a'
WOOD, STEEL, STEELD, SKY, NIGHT, BRICK = '#c9a36a', '#cfd8de', '#9aa7b0', '#bfe3f5', '#1f2a5c', '#d98c7a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def st(sw=4): return f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
def S(sw, extra): return extra if 'stroke="' in extra else st(sw) + ' ' + extra
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {S(sw, extra)}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {S(sw, extra)}/>'
def E(x, y, rx, ry, f, rot=0, sw=4, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})" {S(sw, extra)}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" {st(sw)} {extra}/>'
def PL(ps, sw=4, col=INK, dash=None, extra=''):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + f' {extra}/>'
def PA(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def T(x, y, s, c='s', a='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
def title(s): return T(400, 44, s, 't')
def arr(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 14
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return PL([(x1, y1), (x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a))], w, col) + P(h, col, 2, f'stroke="{col}"').replace(st(2), '')
def ground(y, f='#e3d3a0'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/><line x1="0" y1="{y}" x2="800" y2="{y}" {st(4)}/>'
def table(x, y, cw, rh, rows, head=True, fill='#fffdf5', hf='#f6e3a8', fs='s'):
    s = ''
    for i, r in enumerate(rows):
        xx = x
        for j, c in enumerate(r):
            w = cw[j]
            s += R(xx, y + i * rh, w, rh, hf if (head and i == 0) else fill, 0, 3) + (T(xx + w / 2, y + i * rh + rh / 2 + 7, c, fs) if c else '')
            xx += w
    return s

# ---------- speed L5: example trip table ----------
rows = [['Part', 'Distance', 'Time', 'Speed'], ['A to B', '6 km', '12 min', '30 km/h'], ['B to C', '10 km', '30 min', '20 km/h'], ['C to D', '4 km', '12 min', '20 km/h'], ['Whole trip', '20 km', '54 min', 'about 22 km/h']]
put('sci.motion.speed.L5', 'setup.p1.2', table(90, 130, [150, 150, 150, 170], 66, rows) + R(90, 130 + 4 * 66, 620, 66, 'none', 0, 5) + T(400, 500, 'speed = distance ÷ time    (6 km in 12 min = 30 km an hour)', 's') + T(400, 540, 'An example trip with made-up numbers', 's') + title('Each part, then the whole trip'))

# ---------- pendulum: hanging scale with sack ----------
b = R(200, 70, 400, 20, '#8a7a62', 4) + PL([(400, 90), (400, 150)], 5) + C(400, 165, 14, 'none', 5)
b += P([(400, 110), (400, 110)], 'none')
b += R(350, 180, 100, 110, STEEL, 14) + C(400, 235, 38, W, 4) + PL([(400, 235), (418, 215)], 4) + PL([(375, 235), (381, 235)], 3) + PL([(400, 202), (400, 208)], 3) + PL([(425, 235), (419, 235)], 3)
b += PL([(400, 290), (400, 320)], 5) + PA('M400,318 C340,330 320,400 335,470 C350,515 450,515 465,470 C480,400 460,330 400,318Z', '#e8d8b0', 4) + PL([(370, 338), (430, 338)], 4) + PA('M365,345 C375,325 425,325 435,345', 'none', 4)
b += PA('M300,500 Q400,540 500,500', 'none', 4, INK, 'stroke-dasharray="3 12"') + arr(298, 470, 292, 498, INK, 3) + arr(502, 470, 508, 498, INK, 3)
b += T(400, 570, 'It swings gently, to and fro, while it hangs', 's') + T(560, 250, 'Hanging scale', 's') + T(560, 420, 'Sack of rice', 's', 'start').replace('x="560"', 'x="490"')
put('sci.motion.swings-and-pendulums.L4', 'spot.6', b + title('A sack on a hanging scale'))

# ---------- infinity: textbook with number line ----------
b = P([(80, 150), (400, 175), (400, 520), (80, 495)], '#fffdf5', 5) + P([(720, 150), (400, 175), (400, 520), (720, 495)], '#fffdf5', 5)
b += PL([(400, 175), (400, 520)], 5)
nl = PL([(450, 330), (690, 322)], 5) + arr(670, 323, 700, 321, INK, 5)
for i in range(5): x = 465 + i * 48; nl += PL([(x, 322 + (-1 if False else 0) - 10 + 0), (x + 0, 336)], 4)
for i, n in enumerate('01234'): nl += T(465 + i * 48, 372 - i * 0.0, n, 's')
b += nl + T(570, 296, 'Number line', 's')
for y in range(210, 300, 28): b += PL([(110, y - 0 + (y - 210) * .0), (370, y + 8)], 3, '#9aa7b0')
for y in range(400, 480, 28): b += PL([(110, y - 20), (370, y - 12)], 3, '#9aa7b0')
b += PL([(450, 230), (690, 224)], 3, '#9aa7b0') + PL([(450, 440), (690, 436)], 3, '#9aa7b0') + PL([(450, 470), (640, 466)], 3, '#9aa7b0')
b += T(400, 570, 'The arrow says the numbers go on without end', 's')
put('sci.nothing-and-forever.infinity.L3', 'spot.0', b + title('A number line in a maths book'))

# ---------- entropy: tray tilted on a book ----------
b = ground(430) + R(470, 350, 230, 80, '#7a9ad0', 4) + R(470, 350, 230, 80, 'none', 4) + PL([(480, 395), (690, 395)], 2, W) + T(585, 400, 'Book', 's')
b += P([(90, 430), (100, 405), (480, 335), (490, 350)], STEELD, 4) + PL([(98, 408), (478, 338)], 4, STEEL)
random.seed(4)
for i, (t, d) in enumerate([(.08, 0), (.17, 0), (.26, 0), (.35, 0), (.44, 0), (.53, 0), (.62, 0), (.71, 0), (.8, 0), (.89, 0)]):
    x = 100 + t * 380; y = 405 - t * 70 - 13
    b += C(x, y, 10, ['#e8593b', '#f6c744', '#e8593b', '#f6c744'][i % 4], 3)
b += arr(300, 300, 190, 325, RED, 5) + T(330, 270, 'Grains roll down', 's')
b += T(400, 560, 'A steel tray tilted on a book. Round grains roll down the slope.', 's')
put('sci.order-chaos.entropy.L4', 'setup.ch1.2', b + title('Tilt the tray and let go'))

# ---------- fractals: broccoli ----------
def floret(cx, cy, s, depth=2):
    g = ''
    ring = [(0, -1), (.9, -.45), (.85, .4), (-.9, -.45), (-.85, .4), (0, .1)]
    for dx, dy in ring: g += C(cx + dx * 22 * s, cy + dy * 18 * s, 15 * s, '#4f9a3f', 3)
    for dx, dy in ring[:5]: g += C(cx + dx * 22 * s, cy + dy * 18 * s, 4 * s, '#79c060', 2)
    g += C(cx, cy + 2 * s, 17 * s, '#5fae4a', 3)
    for k in range(6): g += C(cx + math.cos(k * 1.05) * 10 * s, cy + math.sin(k * 1.05) * 9 * s, 5 * s, '#79c060', 2)
    return g
def broc(cx, cy, s):
    g = PA(f'M{cx - 22 * s},{cy + 90 * s} L{cx - 12 * s},{cy + 10 * s} L{cx + 12 * s},{cy + 10 * s} L{cx + 22 * s},{cy + 90 * s}Z', '#9ccf7a', 4)
    for dx, dy, k in [(-70, -10, 1.3), (70, -10, 1.3), (0, -62, 1.4), (-38, -50, 1.2), (40, -50, 1.2), (-45, 25, 1.1), (45, 25, 1.1), (0, 5, 1.3)]:
        g += floret(cx + dx * s, cy + dy * s, k * s)
    return g
b = broc(250, 260, 1.5) + floret(600, 400, 2.4) + PA('M600,470 L598,520', 'none', 8, '#9ccf7a') + PA('M600,470 L598,520', 'none', 4)
b += T(250, 560, 'The whole head', 's') + T(600, 560, 'One floret: same shape again', 's') + R(0, 0, 0, 0, 'none')
put('sci.patterns-symmetry.fractals-and-spirals.L4', 'spot.0', b + title('Broccoli: small copies of the big one'))

# ---------- landforms: road cutting ----------
b = f'<rect x="0" y="0" width="800" height="600" fill="{SKY}"/>'
b += R(0, 120, 800, 40, '#79b85a', 0, 4)
layers = ['#b08a60', '#9a9a9a', '#c7a070', '#8a8a8a', '#a8794a', '#b6b6b6', '#c49a64']
y = 160; hs = [50, 45, 60, 40, 55, 45, 40]
for c, h in zip(layers, hs):
    b += f'<rect x="0" y="{y}" width="800" height="{h}" fill="{c}" stroke="{INK}" stroke-width="3"/>'; y += h
b += P([(0, 490), (800, 490), (800, 600), (0, 600)], '#6b6b73', 4) + PL([(60, 545), (160, 545)], 6, W, '30 24') + PL([(240, 545), (340, 545)], 6, W, '30 24') + PL([(420, 545), (520, 545)], 6, W, '30 24') + PL([(600, 545), (700, 545)], 6, W, '30 24')
b += R(0, 470, 800, 20, '#a89a80', 0, 3) + T(400, 100, 'Soil and grass on top', 's') + T(400, 330, 'Layers of rock, one on another', 's') + T(400, 462, 'Road', 's').replace('y="462"', 'y="590"').replace('class="s"', 'class="s"')
put('sci.planet-earth.landforms.L4', 'spot.1', b + title('A road cutting'))

# ---------- mango tree red young leaves ----------
def leaf(x, y, rot, col, s=1): return E(x, y, 19 * s, 8 * s, col, rot, 3)
b = ground(470, '#cfe3a8') + PA('M385,470 L392,330 L408,330 L415,470Z', '#8a6a45', 4)
b += PL([(398, 350), (350, 290)], 8, '#8a6a45') + PL([(402, 350), (455, 285)], 8, '#8a6a45')
random.seed(11)
b += E(400, 235, 215, 135, '#3f7f3a', 0, 5)
for _ in range(120):
    x = 400 + random.uniform(-190, 190); y = 235 + random.uniform(-110, 110)
    if ((x - 400) / 200) ** 2 + ((y - 235) / 120) ** 2 < 1: b += leaf(x, y, random.randint(-60, 60), '#2f6a30', 1)
for x, y, r in [(260, 175, -30), (310, 130, 20), (400, 108, -10), (500, 135, 25), (560, 180, 30), (230, 235, 10), (580, 240, -20), (330, 205, 40), (470, 190, -30), (520, 240, 10)]:
    b += leaf(x, y, r, '#c4412e', 1.5) + leaf(x + 14, y + 12, r + 40, '#d9603a', 1.2)
b += T(400, 540, 'Young leaves are red. Old leaves are dark green.', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'spot.4', b + title('A mango tree in new leaf'))

# ---------- design a flower: labels ----------
fl = PL([(300, 500), (300, 330)], 10, '#3f8a3a') + E(250, 440, 45, 16, '#5fae4a', -25, 4)
fl += PA('M270,300 C230,230 240,150 275,100 L325,100 C360,150 370,230 330,300Z', '#e24a3b', 4)
fl += PA('M262,110 C240,80 235,60 245,50 C270,60 275,85 280,105Z', '#e24a3b', 3) + PA('M338,110 C360,80 365,60 355,50 C330,60 325,85 320,105Z', '#e24a3b', 3)
fl += PL([(300, 120), (300, 330)], 3, '#9a2a20') + PL([(292, 100), (285, 70)], 4) + PL([(308, 100), (315, 70)], 4) + C(285, 66, 5, YEL, 3) + C(315, 66, 5, YEL, 3)
b = f'<g transform="translate(0 45)">{fl}</g>'
b += T(600, 150, 'Colour: red, which', 's') + T(600, 176, 'a sunbird sees well', 's') + arr(495, 160, 345, 190, INK, 3)
b += T(600, 266, 'Shape: a long tube', 's') + T(600, 292, 'for a long beak', 's') + arr(495, 280, 345, 290, INK, 3)
b += T(600, 376, 'Scent: only a little', 's') + arr(495, 370, 340, 345, INK, 3)
b += T(600, 466, 'Opens by day,', 's') + T(600, 492, 'when sunbirds feed', 's') + arr(495, 470, 330, 395, INK, 3) if False else ''
b += T(600, 466, 'Opens by day,', 's') + T(600, 492, 'when sunbirds feed', 's') + arr(495, 480, 335, 330, INK, 3)
b += T(400, 580, 'An example flower for a sunbird', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.a5.2', b + title('One flower, designed for one visitor'))

# ---------- ripening diary notebook ----------
pale = '#dfe9a0'
rows = [['Day', 'Banana', 'Tomato', 'Guava']] + [[f'Day {i}', '', '', ''] for i in range(1, 8)]
b = R(80, 80, 640, 480, '#fffdf5', 12, 5) + ''.join(C(100, 120 + i * 62, 7, '#d8cfb4', 3) for i in range(7))
b += table(130, 100, [110, 150, 150, 150], 52, rows)
for j, c in enumerate(['#8fc45a', pale, '#7ab84a']): b += R(240 + j * 150 + 40, 152 + 8, 70, 36, c, 6, 3)
b += T(400, 586, 'Day 1 coloured in. Colour one box for each fruit, each day.', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.p1.1', b + title('A ripening notebook'))

# ---------- seed dispersal: hooks on fastener strip ----------
b = R(60, 360, 300, 40, '#6b6b73', 6) + ''.join(PA(f'M{80 + i * 30},360 L{80 + i * 30},335 C{80 + i * 30},315 {96 + i * 30},315 {96 + i * 30},330', 'none', 3, '#444') for i in range(9))
b += T(210, 440, 'A fastener strip, as you see it', 's') + T(210, 470, 'Hooks too small to see well', 's')
b += C(560, 280, 190, '#fff9ea', 6)
b += R(405, 380, 310, 50, '#6b6b73', 0, 4, 'clip-path="url(#mc)"') if False else ''
b += f'<defs><clipPath id="mc"><circle cx="560" cy="280" r="186"/></clipPath></defs><g clip-path="url(#mc)">' + R(360, 400, 400, 120, '#6b6b73', 0, 4)
for i in range(6):
    x = 430 + i * 55
    b += PA(f'M{x},400 L{x},340 C{x},270 {x + 46},270 {x + 46},320 L{x + 46},335', 'none', 12, '#444') + PA(f'M{x},400 L{x},340 C{x},270 {x + 46},270 {x + 46},320 L{x + 46},335', 'none', 7, '#9aa7b0')
b += '</g>' + C(560, 280, 190, 'none', 6) + PL([(430, 420), (360, 470)], 1, 'none') + PA('M690,418 L760,495', 'none', 14) + T(560, 140, 'Magnified', 's')
b += T(400, 570, 'Each tiny hook is curved, and can catch on cloth or fur', 's')
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'setup.a2.1', b + title('Tiny hooks, magnified'))

# ---------- other worlds L5: steel tumbler, mark and ruler ----------
b = ground(500) + P([(250, 500), (230, 180), (450, 180), (430, 500)], STEEL, 5) + E(340, 180, 110, 18, '#e9eef1', 0, 4) + PL([(236, 300), (444, 300)], 5, RED) if False else ''
b = ground(500) + P([(250, 500), (225, 180), (455, 180), (430, 500)], STEEL, 5) + E(340, 180, 115, 18, '#e9eef1', 0, 4)
b += PL([(238, 300), (442, 300)], 5, RED) + PL([(235, 300), (225, 300)], 5, RED)
b += R(510, 170, 70, 330, '#f6e3a8', 4, 4)
for i in range(0, 17):
    y = 500 - i * 20; ln = 36 if i % 5 == 0 else 22
    b += PL([(510, y), (510 + ln, y)], 3)
    if i % 5 == 0 and i: b += T(552, y + 6, str(i * 1), 's').replace('x="552"', 'x="558"')
b += PL([(442, 300), (505, 300)], 3, RED, '8 6') + T(340, 560, 'Steel tumbler', 's') + T(545, 560, 'Ruler (cm)', 's') + T(150, 300, 'Mark of', 's', 'middle') + T(150, 326, 'the water level', 's', 'middle').replace('x="150"', 'x="130"')
put('sci.sky.other-worlds.L5', 'setup.p1.1', b + title('Mark the water level, then measure'))

# ---------- moon timeline ----------
x0, x1, ytop = 130, 740, 120
hw = (x1 - x0) / 12
b = ''
for h in range(13):
    x = x0 + h * hw; lab = ['6 pm', '7', '8', '9', '10', '11', '12', '1 am', '2', '3', '4', '5', '6 am'][h]
    b += PL([(x, ytop), (x, 520)], 2, '#cfc3a3') + T(x, 108, lab, 's') if h % 2 == 0 else PL([(x, ytop), (x, 520)], 2, '#cfc3a3')
for d in range(8):
    mins = d * 50; x = x0 + mins / 60 * hw; y = 150 + d * 45
    b += R(x, y - 14, x1 - x, 28, '#f6e3a8', 6, 3) + C(x, y, 15, '#fff3c0', 4) + T(90, y + 7, f'Day {d}', 's', 'end').replace('x="90"', 'x="106"')
b += R(x0 - 2, 135, 0, 0, 'none') + T(400, 560, 'Moonrise comes 50 minutes later each day. Shaded: the Moon is up.', 's')
put('sci.sky.sun-moon-stars.L4', 'setup.a2.2', b + title('The Moon on the clock'))

# ---------- waves: drop into bucket ----------
b = ground(520) + P([(240, 250), (270, 510), (530, 510), (560, 250)], '#6aa0d6', 5) + E(400, 250, 160, 38, '#7ec8f0', 0, 5) + R(228, 238, 0, 0, 'none', 0, 1)
for rx, ry in [(40, 9), (80, 18), (120, 27)]: b += f'<ellipse cx="400" cy="250" rx="{rx}" ry="{ry}" fill="none" stroke="{W}" stroke-width="3"/>'
b += PA('M400,115 C384,150 380,170 400,182 C420,170 416,150 400,115Z', '#4aa3df', 4) + arr(400, 195, 400, 232, INK, 3)
b += PA('M240,250 C225,230 225,210 260,200', 'none', 5) + PA('M560,250 C575,230 575,210 540,200', 'none', 5)
b += T(400, 570, 'The rings spread out in every direction', 's') + T(690, 250, 'Ripples', 's')
put('sci.sound.waves.L5', 'spot.0', b + title('A drop falls into water'))

# ---------- relativity: three arcs crossing ----------
tx, ty = 400, 300
stn = [(130, 150), (150, 470), (680, 420)]
b = ''
for (x, y), lab, col in zip(stn, 'ABC', [RED, BLUE, ORG]):
    r = math.hypot(tx - x, ty - y)
    ang = math.atan2(ty - y, tx - x)
    b += f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="4 10" opacity=".6"/>'
    a0, a1 = ang - .25, ang + .25
    b += PA(f'M{x + r * math.cos(a0):.1f},{y + r * math.sin(a0):.1f} A{r:.1f},{r:.1f} 0 0 1 {x + r * math.cos(a1):.1f},{y + r * math.sin(a1):.1f}', 'none', 6, col)
    b += R(x - 18, y - 18, 36, 36, col, 6) + T(x, y + 8, lab, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440;stroke-width:5px"')
b += C(tx, ty, 14, YEL, 5) + C(tx, ty, 5, INK, 2) + arr(520, 190, 418, 288, INK, 3) + T(585, 190, 'The true point', 's') + T(400, 575, 'Each station gives a distance. The three arcs cross at one point.', 's')
put('sci.space-time.relativity.L4', 'setup.ch1.2', b + title('Three arcs, one place'))

# ---------- particles: two cups of sugar ----------
def cup(cx, water=True):
    g = P([(cx - 85, 220), (cx - 65, 470), (cx + 65, 470), (cx + 85, 220)], 'rgba(191,227,245,.55)', 5)
    g += P([(cx - 79, 270), (cx - 65, 470), (cx + 65, 470), (cx + 79, 270)], '#cfeaf7', 0).replace(st(0), '')
    return g
b = ground(500) + cup(210) + cup(590)
b += ''.join(C(150 + (i % 6) * 24 + (i // 6) % 2 * 10, 462 - (i // 6) * 9, 7, W, 2) for i in range(18)) + ''.join(PA(f'M{120 + i * 18},470 L{140 + i * 18},470', 'none', 0) for i in range(0))
b += PA('M127,272 L293,272', 'none', 3, '#4aa3df') + PA('M507,272 L673,272', 'none', 3, '#4aa3df')
b += E(630, 500, 0, 0, 'none') + ''.join(C(x, y, 3, '#ffffff', 1) for x, y in [(560, 400), (610, 350), (640, 430), (590, 310), (650, 330)]) if False else ''
b += T(210, 540, 'Sugar settled at the bottom', 's') + T(590, 540, 'Sugar mixed in: the water is clear', 's')
put('sci.states.particles.L5', 'spot.4', b + title('Two cups of sweet water'))

# ---------- plasma: two street lamps ----------
def lamp(cx, col, glow):
    g = f'<circle cx="{cx}" cy="190" r="95" fill="{glow}" opacity=".35"/><circle cx="{cx}" cy="190" r="55" fill="{glow}" opacity=".45"/>'
    g += R(cx - 7, 140, 14, 330, '#555a6b', 4) + PA(f'M{cx},150 L{cx},110 C{cx},90 {cx - 40},82 {cx - 52},96', 'none', 10, '#555a6b') if False else ''
    g += R(cx - 6, 200, 12, 270, '#555a6b', 3) + R(cx - 40, 172, 80, 28, '#555a6b', 12, 4) + E(cx, 208, 34, 14, col, 0, 4)
    return g
b = f'<rect width="800" height="600" fill="{NIGHT}"/>' + ''.join(PL([(x, y), (x, y)], 7, '#fff6c0') for x, y in [(60, 60), (150, 110), (300, 70), (470, 60), (720, 90), (650, 160), (90, 200)])
b += lamp(220, '#ffb347', '#ff9d2a') + lamp(580, '#fffdf0', '#ffffff') + P([(0, 470), (800, 470), (800, 600), (0, 600)], '#3a3f55', 4)
b += T(220, 530, 'Orange lamp', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440;stroke-width:5px"') + T(580, 530, 'White lamp', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440;stroke-width:5px"')
b += T(400, 575, 'Both give light, but the colours differ', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440;stroke-width:5px"')
put('sci.states.plasma.L4', 'spot.3', b + title('Two street lamps at night').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440;stroke-width:6px"'))

# ---------- light as particles: 21 ways ----------
pairs = [(a, c) for a in range(1, 7) for c in range(a, 7)]
def dice(x, y, n, s=40):
    pos = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return R(x, y, s, s, W, 6, 3) + ''.join(C(x + s / 2 + dx * s * .27, y + s / 2 + dy * s * .27, 3.6, INK, 0) for dx, dy in pos)
b = ''
for i, (a, c) in enumerate(pairs):
    col, row = i % 7, i // 7
    x = 62 + col * 100; y = 100 + row * 125
    dbl = a == c
    b += R(x - 8, y - 8, 96, 62, '#fdd7cc' if dbl else '#fffdf5', 8, 4 if dbl else 2.5) + dice(x, y + 1, a, 38) .replace('', '') + dice(x + 44, y + 1, c, 38)
    if dbl: b += T(x + 40, y + 82, 'double', 's').replace('class="s"', 'class="s" style="font-size:18px"')
b += T(400, 520, '21 ways with no name tags: 6 doubles and 15 others', 's') + T(400, 556, 'The 6 doubles are shaded', 's')
put('sci.the-very-small.light-as-particles.L5', 'setup.p1.3', b + title('Two dice, without name tags'))

# ---------- bonds: ice cube in glass ----------
b = ground(500) + P([(250, 150), (275, 480), (525, 480), (550, 150)], 'rgba(220,240,250,.55)', 5)
b += P([(257, 246), (277, 480), (523, 480), (543, 246)], '#a8d8f0', 0).replace(st(0), '') + PL([(257, 246), (543, 246)], 4, '#4aa3df')
b += R(335, 232, 130, 120, 'rgba(240,250,255,.85)', 14, 5) + R(335, 246, 130, 106, 'rgba(210,235,248,.7)', 0, 0).replace(st(0), '') + PL([(335, 246), (465, 246)], 3, '#4aa3df')
b += R(335, 232, 130, 120, 'none', 14, 5) + PL([(360, 250), (385, 248)], 3, W) + arr(590, 200, 470, 238, INK, 3) + T(660, 190, 'Small part above', 's') + T(660, 216, 'the water line', 's') + T(95, 400, 'Most of the cube', 's', 'middle') + T(95, 426, 'is under water', 's') + arr(110, 360, 330, 320, INK, 3)
b += T(400, 560, 'Ice floats, with most of it below the water', 's')
put('sci.chemistry.bonds.L5', 'spot.3', b + title('An ice cube in a glass'))

# ---------- bonds: pond skater ----------
b = f'<rect width="800" height="600" fill="{CREAM}"/>' + R(0, 330, 800, 270, '#7ec8f0', 0, 0).replace(st(0), '') + PL([(0, 330), (800, 330)], 4)
feet = [(250, 330), (330, 330), (410, 330), (500, 330), (580, 330), (660, 330)]
xs = [300, 350, 400, 450, 500, 550]
b += P([(0, 330)] + [(0, 330)], 'none', 0)
dents = ''
for fx in [250, 335, 420, 560, 640]: dents += PA(f'M{fx - 38},330 Q{fx},352 {fx + 38},330', '#a8dcf5', 4)
legs = ''
body = E(450, 255, 118, 22, '#5a4a3a', -4, 4)
b += dents
b += PL([(380, 262), (310, 280), (260, 332)], 5) + PL([(500, 262), (570, 280), (630, 332)], 5) + PL([(405, 270), (360, 295), (345, 332)], 5) + PL([(490, 270), (530, 295), (555, 332)], 5) + PL([(560, 245), (610, 220), (665, 228)], 5) + PL([(345, 245), (300, 225), (252, 235)], 5)
b += body + C(552, 246, 14, '#5a4a3a', 4) + PL([(560, 232), (590, 205)], 4)
b += arr(110, 150, 160, 322, INK, 3) if False else ''
b += T(400, 440, 'Small dents in the water surface under each foot', 's') + T(400, 560, 'The surface bends like a thin skin but does not break', 's')
put('sci.chemistry.bonds.L5', 'spot.7', b + title('A pond skater on water'))

# ---------- gold bangle 916 ----------
b = E(260, 330, 150, 150, 'none', 0, 4) + f'<circle cx="260" cy="330" r="140" fill="none" stroke="{INK}" stroke-width="3"/>' + f'<circle cx="260" cy="330" r="120" fill="none" stroke="#c99a1a" stroke-width="2"/>'
b = f'<circle cx="260" cy="330" r="150" fill="#e4b830" {st(5)}/><circle cx="260" cy="330" r="116" fill="{CREAM}" {st(5)}/><path d="M150,300 A120,120 0 0 1 240,214" fill="none" stroke="#fff3b0" stroke-width="8" stroke-linecap="round"/>'
b += C(260, 330, 116, 'none', 0) + R(228, 214, 62, 24, '#f6d060', 3, 3) + T(259, 232, '916', 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += C(560, 270, 150, '#fff9ea', 6) + R(425, 235, 270, 70, '#e4b830', 8, 5) + T(560, 285, '916', 't').replace('class="t"', 'class="t" style="font-size:44px"') + PA('M450,237 L670,237', 'none', 3, '#fff3b0')
b += PA('M365,300 L290,236', 'none', 3, INK, 'stroke-dasharray="6 6"') + PA('M470,170 L270,224', 'none', 3, INK, 'stroke-dasharray="6 6"') + PA('M620,380 L690,455', 'none', 14)
b += T(560, 358, 'Magnified', 's') + T(400, 560, '916 means 91.6 parts in 100 are gold', 's')
put('sci.chemistry.elements.L4', 'spot.4', b + title('A stamp inside a gold bangle'))

# ---------- reaction energy L4: foods and thermometer ----------
b = f'<ellipse cx="400" cy="340" rx="340" ry="190" fill="#f3f3f3" {st(5)}/><ellipse cx="400" cy="340" rx="290" ry="150" fill="none" stroke="#d8d8d8" stroke-width="3"/>'
for dx in (0, 26, 52): b += E(190 + dx * 0 + dx * .6, 320 + dx * .4, 40, 40, '#8fc45a', 0, 4) if False else ''
for i in range(3): b += C(180 + i * 30, 300 + i * 22, 40, '#cfe5a8', 4) + C(180 + i * 30, 300 + i * 22, 30, '#e9f3d2', 2)
b += PA('M360,270 C380,230 420,240 450,250 C490,230 530,250 520,290 C540,310 520,340 490,330 C470,350 430,340 410,320 C380,330 350,300 360,270Z', '#e0b878', 4) + PL([(400, 275), (440, 285)], 3, '#b88a48') + PL([(470, 295), (500, 300)], 3, '#b88a48')
for lx, ly, r in [(560, 400, 20), (590, 420, 70), (535, 435, 150), (600, 380, 0)]: b += E(lx, ly, 32, 17, '#4fa047', r, 4) + PL([(lx - 25, ly), (lx + 25, ly)], 2, '#2f6a30').replace('<polyline', '<polyline transform="rotate(%d %d %d)"' % (r, lx, ly))
b += PA('M250,430 C330,410 440,450 520,430', 'none', 0) + PA('M200,400 C260,380 300,440 380,420 C340,440 270,455 200,400Z', '#3f9a3a', 4) if False else ''
b += PA('M250,420 C300,400 400,410 470,430 C400,460 300,450 250,420Z', '#4fa047', 4)
b += R(520, 150, 200, 20, '#e8e8e8', 8, 4, 'transform="rotate(48 620 160)"') if False else ''
b += PL([(630, 140), (452, 405)], 22, INK) + PL([(630, 140), (452, 405)], 14, '#eef3f6') + PL([(618, 158), (500, 332)], 9, RED) + C(452, 405, 0, 'none', 0)
b += T(175, 415, 'cucumber', 's') + T(400, 215, 'ginger', 's') + T(360, 470, 'green chilli', 's') + T(610, 470, 'mint leaves', 's') + T(690, 110, 'thermometer', 's')
put('sci.chemistry.reaction-energy.L4', 'setup.p1.1', b + title('Four foods and a thermometer'))

# ---------- reaction energy L5: sloping book ----------
b = ground(450) + R(470, 330, 230, 120, '#7a9ad0', 4) + PL([(470, 360), (700, 360)], 2, W) + PL([(470, 400), (700, 400)], 2, W)
b += P([(100, 450), (100, 432), (480, 322), (480, 340)], '#c0392b', 4) + P([(100, 432), (480, 322), (484, 332), (104, 442)], '#e8c070', 3).replace('#e8c070', '#f2e6c8') if False else ''
b += P([(100, 452), (100, 432), (490, 310), (490, 332)], '#c24a3a', 4) + PL([(100, 432), (490, 310)], 4, '#f4d58a')
b += T(300, 530, 'Hardback book', 's') + T(585, 500, 'Stack of books', 's') + arr(430, 280, 190, 342, RED, 5) + T(330, 255, 'Slopes down', 's') + PL([(100, 452), (100, 452)], 1)
put('sci.chemistry.reaction-energy.L5', 'setup.a2.0', b + title('Prop up one end of the book'))

# ---------- four rusty nails ----------
b = f'<rect x="80" y="170" width="640" height="280" rx="14" fill="#fffdf5" {st(5)}/>'
rust = [0, 1, 3, 5]
for i, rc in enumerate(rust):
    y = 215 + i * 62
    b += R(130, y, 540, 18, '#9aa7b0', 8, 4) + C(150, y + 9, 22, '#9aa7b0', 4) + PL([(150, y + 3), (660, y + 3)], 2, '#cfd8de')
    random.seed(i)
    for _ in range(rc * 7):
        x = random.uniform(190, 650); b += E(x, y + 9, random.uniform(6, 16), random.uniform(5, 9), random.choice(['#b5651d', '#9c4a1a', '#c8782a']), random.randint(-20, 20), 0)
    b += PA(f'M130,{y + 9} L130,{y + 9}', 'none', 0) + R(130, y, 540, 18, 'none', 8, 4)
b += T(400, 495, 'Day 5: four nails, with different amounts of brown rust', 's')
put('sci.chemistry.reaction-energy.L5', 'setup.p1.3', b + title('Compare the four nails'))

# ---------- keys-and-kingdoms: touch and smell key ----------
def box(x, y, w, s, f='#fffdf5'): return R(x - w / 2, y - 28, w, 56, f, 10, 4) + T(x, y + 7, s, 's').replace('class="s"', 'class="s" style="font-size:19px"')
b = box(400, 110, 260, 'Hard and cold?') + box(210, 230, 220, 'Soft and thin?') + box(610, 230, 240, 'Smell sour?') if False else ''
b = box(400, 110, 270, 'Hard and cold to touch?', '#fdeab0') + box(200, 245, 280, 'Thin and soft, like a leaf?', '#fdeab0') + box(600, 245, 290, 'Smells sharp or sour?', '#fdeab0')
b += arr(340, 142, 220, 213, INK, 3) + arr(460, 142, 580, 213, INK, 3) + T(430, 90, '', 's')
b += T(270, 165, 'no', 's').replace('x="270"', 'x="300"') + T(500, 165, 'yes', 's') if False else ''
b += T(305, 190, 'no', 's') + T(500, 190, 'no', 's') if False else ''
b += T(520, 190, '', 's')
# the key: Q1 yes -> spoon; no -> Q2
b = box(400, 110, 300, 'Hard and cold to touch?', '#fdeab0') + box(250, 280, 340, 'Thin and soft, like a leaf?', '#fdeab0') + box(250, 440, 340, 'Smell sour?', '#fdeab0')
b += arr(525, 110, 640, 110, INK, 3) + R(640, 82, 110, 56, '#cfe5a8', 10, 4) + T(695, 117, 'Spoon', 's') + T(580, 98, 'yes', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += arr(330, 140, 280, 250, INK, 3) + T(280, 192, 'no', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += arr(425, 280, 560, 280, INK, 3) + R(560, 252, 190, 56, '#cfe5a8', 10, 4) + T(655, 287, 'Curry leaves', 's') + T(492, 268, 'yes', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += arr(250, 310, 250, 410, INK, 3) + T(276, 360, 'no', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += arr(425, 440, 560, 440, INK, 3) + R(560, 412, 190, 56, '#cfe5a8', 10, 4) + T(655, 447, 'Lemon', 's') + T(492, 428, 'yes', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += arr(250, 470, 250, 535, INK, 3) + R(150, 535, 200, 50, '#cfe5a8', 10, 4) + T(250, 568, 'Onion', 's') + T(276, 508, 'no', 's').replace('class="s"', 'class="s" style="font-size:17px"')
put('sci.classification.keys-and-kingdoms.L4', 'setup.a1.2', b.replace('<text class="t" x="400" y="44"', '<text class="t" x="400" y="44"') + T(560, 540, 'An example key: 3 questions,', 's') + T(560, 566, '4 names', 's'))

# ---------- circuits: torch circuit diagram in notebook ----------
b = R(110, 70, 580, 480, '#fffdf5', 12, 5) + ''.join(C(130, 110 + i * 62, 7, '#d8cfb4', 3) for i in range(7))
b += T(400, 120, 'Torch', 't')
# loop
b += PL([(250, 200), (250, 400), (550, 400), (550, 200), (250, 200)], 5)
b += R(340, 183, 120, 34, '#fffdf5', 0, 0).replace(st(0), '')  # gap
# two cells in series on bottom: break bottom wire
b += R(330, 385, 140, 30, '#fffdf5', 0, 0).replace(st(0), '')
for x, tall in [(355, 1), (385, 0), (415, 1), (445, 0)]:
    h = 34 if tall else 18; w = 4 if tall else 8
    b += f'<line x1="{x}" y1="{400 - h}" x2="{x}" y2="{400 + h}" stroke="{INK}" stroke-width="{4 if tall else 9}" stroke-linecap="round"/>'
b += T(400, 460, '2 cells', 's') + T(355, 352, '+', 's')
# switch top-left side
b += R(240, 270, 20, 40, '#fffdf5', 0, 0).replace(st(0), '') + C(250, 268, 5, INK, 2) + C(250, 312, 5, INK, 2) + PL([(250, 312), (280, 280)], 4) + T(232, 300, 'Switch', 's', 'end')
# lamp right side
b += R(540, 250, 20, 80, '#fffdf5', 0, 0).replace(st(0), '') + C(550, 290, 26, '#fff3a8', 4) + PL([(532, 272), (568, 308)], 3) + PL([(568, 272), (532, 308)], 3) + T(600, 296, 'Lamp', 's', 'start').replace('x="600"', 'x="620"')
b += T(400, 520, 'A line is a wire. Each part has its own sign.', 's')
put('sci.electricity.circuits.L5', 'setup.p1.1', b)

# ---------- pressure cooker ----------
def cooker():
    g = ground(500, '#e3d3a0') + R(300, 470, 200, 30, '#555a6b', 6) + PL([(320, 470), (320, 440)], 0)
    g += P([(250, 470), (255, 330), (545, 330), (550, 470)], STEEL, 5) + PA('M250,330 C250,300 300,290 400,290 C500,290 550,300 550,330Z', STEELD, 5)
    g += R(150, 372, 100, 24, '#3a3f55', 10, 4) + R(550, 372, 80, 24, '#3a3f55', 10, 4)
    g += R(385, 262, 30, 30, STEEL, 4, 4) + R(375, 212, 50, 34, '#3a3f55', 6, 4) + PL([(380, 230), (420, 230)], 3, '#9aa7b0')
    g += PL([(360, 360), (360, 440)], 3, W) + PA('M330,200 C310,170 350,150 335,120 C325,100 350,85 360,70', 'none', 5, W) + PA('M330,200 C310,170 350,150 335,120 C325,100 350,85 360,70', 'none', 2, '#9aa7b0')
    g += PA('M400,205 C380,170 420,150 405,115 C395,95 420,80 430,65', 'none', 6, W) + PA('M470,210 C450,180 490,160 475,130', 'none', 6, W)
    g += PA('M400,205 C380,170 420,150 405,115 C395,95 420,80 430,65', 'none', 2, '#9aa7b0') + PA('M470,210 C450,180 490,160 475,130', 'none', 2, '#9aa7b0')
    g += arr(458, 250, 458, 218, RED, 3).replace('<polyline', '<polyline') if False else ''
    g += T(240, 222, 'Weight, lifted', 's') + T(240, 248, 'by the steam', 's') + T(400, 545, 'Pressure cooker on the stove', 's') + T(640, 300, 'Lid', 's') + arr(610, 310, 520, 318, INK, 3)
    return g
put('sci.energy.engines-and-fridges.L4', 'spot.1', cooker() + title('A cooker letting off steam'))
put('sci.energy.sources-and-saving.L4', 'spot.2', cooker() + title('A cooker letting off steam'))

def lt(s, x, y, a='middle', fs=None):  # light text on dark
    return T(x, y, s, 's', a).replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440;stroke-width:5px"')

# ---------- heat moves: ladle in a pot of sambar ----------
b = ground(470, '#cdbf9a') + R(190, 440, 420, 30, '#555a6b', 6)
for fx in (260, 330, 400, 470, 540): b += P([(fx - 14, 440), (fx, 410), (fx + 14, 440)], ORG, 3)
b += P([(220, 440), (230, 280), (570, 280), (580, 440)], STEEL, 5) + R(215, 268, 360, 24, STEELD, 8, 4) + R(150, 320, 70, 22, '#3a3f55', 10, 4) + R(580, 320, 70, 22, '#3a3f55', 10, 4)
b += E(400, 272, 175, 14, '#b5651d', 0, 4)
b += PL([(450, 275), (520, 120)], 14, INK) + PL([(450, 275), (520, 120)], 7, STEELD) + E(432, 300, 30, 18, STEELD, 20, 4) if False else ''
b += PL([(470, 272), (540, 110)], 16, INK) + PL([(470, 272), (540, 110)], 8, STEEL) + C(470, 272, 20, STEELD, 4)
for x in (330, 380, 430): b += PA(f'M{x},250 C{x - 22},215 {x + 22},195 {x},160 C{x - 10},140 {x + 8},125 {x},105', 'none', 6, W) + PA(f'M{x},250 C{x - 22},215 {x + 22},195 {x},160 C{x - 10},140 {x + 8},125 {x},105', 'none', 2, '#9aa7b0')
b += T(640, 90, 'Steel ladle', 's') + arr(640, 100, 560, 140, INK, 3) + T(180, 250, 'Steaming sambar', 's') + arr(200, 262, 280, 272, INK, 3) + T(400, 520, 'Ladle left standing in a hot pot on the stove', 's').replace('y="520"', 'y="530"')
put('sci.energy.heat-moves.L3', 'spot.3', b + title('A ladle in a hot pot'))

# ---------- matka ----------
b = ground(500, '#e3d3a0') + PA('M300,500 C220,480 190,380 235,300 C260,250 300,230 320,205 L320,175 C300,172 300,150 320,150 L480,150 C500,150 500,172 480,175 L480,205 C500,230 540,250 565,300 C610,380 580,480 500,500Z', '#c6683a', 5)
b += PA('M300,175 L500,175', 'none', 4, INK)
for x, y in [(300, 330), (350, 400), (260, 380), (450, 430), (520, 340), (400, 300), (330, 270), (480, 270), (420, 380), (370, 460)]: b += E(x, y, 14, 9, '#6e3a20', 0, 0, 'opacity=".55"')
b += PA('M560,330 C562,355 548,372 560,392', 'none', 4, '#8fd0f0')
b += PA('M575,396 C562,418 560,428 575,436 C590,428 588,418 575,396Z', '#4aa3df', 3)
b += T(400, 100, 'Clay matka', 's') + T(690, 310, 'Damp outside', 's') + arr(660, 320, 595, 340, INK, 3) + T(675, 470, 'A drop on its side', 's') + arr(650, 455, 592, 435, INK, 3)
b += T(400, 560, 'The outside of the pot feels cool and damp', 's')
put('sci.energy.laws-of-energy.L5', 'spot.4', b + title('A matka of water'))

# ---------- growing old: paper circle ----------
b = ground(450, '#e8dcc0') + C(330, 270, 170, W, 5) + C(330, 270, 8, INK, 2) + PL([(330, 270), (330, 270)], 1)
b += R(540, 140, 70, 320, '#f6e3a8', 4, 4)
for i in range(0, 21):
    y = 450 - i * 15; ln = 36 if i % 5 == 0 else 22
    b += PL([(540, y), (540 + ln, y)], 3)
b += T(575, 500, 'Ruler', 's') + T(330, 500, 'A paper circle, about 20 cm across', 's') + arr(120, 270, 308, 270, INK, 3) + T(120, 235, 'Dot in the middle', 's') + T(120, 345, 'the first year', 's') if False else ''
b += T(120, 190, 'Dot in the middle:', 's').replace('x="120"', 'x="150"') + T(150, 216, 'the first year', 's') + arr(160, 230, 316, 264, INK, 3) + T(330, 520, 'Paper circle', 's') + T(575, 520, 'Ruler', 's')
put('sci.body.growing-old.L5', 'setup.a2.0', b + title('Start at the centre'))

# ---------- fresh air: sunbeam with specks ----------
b = f'<rect width="800" height="600" fill="{CREAM}"/>' + R(0, 0, 800, 600, '#e9dcc0', 0, 0).replace(st(0), '')
b += R(90, 90, 300, 300, SKY, 0, 7) + PL([(240, 90), (240, 390)], 5) + PL([(90, 240), (390, 240)], 5) + R(70, 390, 340, 24, '#b99a6a', 4, 4)
b += P([(110, 110), (380, 110), (760, 540), (540, 590)], 'rgba(255,230,120,.45)', 0).replace(st(0), '')
random.seed(8)
for _ in range(34):
    x = random.uniform(300, 700); y = 110 + (x - 300) * 1.1 + random.uniform(-70, 40)
    if y < 560: b += C(x, y, random.choice([2.5, 3.5, 4.5]), W, 1.5, 'stroke="#c9a020"')
b += P([(0, 560), (800, 560), (800, 600), (0, 600)], '#c9b48a', 4)
b += T(240, 450, 'Kitchen window', 's') + T(580, 300, 'Specks floating in the sunbeam', 's')
b += T(400, 585, 'Specks are always in the air. The beam lets us see them.', 's')
put('sci.air.fresh-air-in-the-house.L5', 'spot.2', b + title('A sunbeam in the kitchen'))

# ---------- khus mat in a window ----------
b = R(0, 0, 800, 600, '#ecdcc0', 0, 0).replace(st(0), '') + R(180, 90, 440, 400, '#d8efd8', 0, 8) + PL([(400, 90), (400, 490)], 5)
b += R(150, 490, 500, 26, '#b99a6a', 4, 4) + R(200, 100, 400, 360, '#a89a58', 4, 5)
for i in range(1, 12): b += PL([(200 + i * 33.3, 100), (200 + i * 33.3, 460)], 2.5, '#7a6a30')
for j in range(1, 9): b += PL([(200, 100 + j * 40), (600, 100 + j * 40)], 2.5, '#7a6a30')
for x, y in [(240, 470), (330, 480), (430, 474), (520, 482), (560, 470)]: b += PA(f'M{x},{y} C{x - 8},{y + 14} {x - 8},{y + 22} {x},{y + 24} C{x + 8},{y + 22} {x + 8},{y + 14} {x},{y}Z', '#4aa3df', 2.5)
b += R(200, 90, 400, 14, '#6b5a30', 4, 4)
for y in (190, 300, 400): b += arr(40, y, 175, y, BLUE, 6) + arr(625, y, 760, y + 10, BLUE, 6)
b += T(400, 560, 'A wet khus mat hangs in the window. The breeze passes through it.', 's') + T(110, 160, 'Breeze', 's') + T(690, 160, 'Cooler air', 's') if False else T(400, 560, 'A wet khus mat hangs in the window. The breeze passes through it.', 's') + T(100, 150, 'Breeze', 's') + T(680, 150, 'Air after the mat', 's')
put('sci.air.fresh-air-in-the-house.L5', 'spot.6', b + title('A wet khus mat in a window'))

# ---------- exhaust fan over a stove ----------
b = R(0, 0, 800, 600, '#e9ddc4', 0, 0).replace(st(0), '') + ''.join(PL([(0, y), (800, y)], 2, '#cfc3a3') for y in range(80, 400, 40)) + ''.join(PL([(x, 80 + (k % 2) * 0), (x, 80)], 1) for k, x in [(0, 0)])
b += R(280, 70, 240, 240, '#f2f2f2', 22, 6) + C(400, 190, 98, '#cfd8de', 5) + C(400, 190, 90, '#9aa7b0', 3)
for k in range(4):
    a = k * math.pi / 2 + .3
    b += PA(f'M400,190 C{400 + 80 * math.cos(a - .5):.0f},{190 + 80 * math.sin(a - .5):.0f} {400 + 90 * math.cos(a + .3):.0f},{190 + 90 * math.sin(a + .3):.0f} {400 + 60 * math.cos(a + .9):.0f},{190 + 60 * math.sin(a + .9):.0f}Z', W, 4)
b += C(400, 190, 14, STEELD, 4)
b += R(60, 440, 680, 50, '#555a6b', 8, 5) + C(250, 430, 40, '#3a3f55', 5) + C(550, 430, 40, '#3a3f55', 5) if False else ''
b += R(60, 460, 680, 40, '#555a6b', 8, 5) + R(200, 436, 100, 24, '#3a3f55', 6, 4) + R(500, 436, 100, 24, '#3a3f55', 6, 4)
b += P([(270, 436), (240, 436), (260, 400), (280, 400)], ORG, 3) if False else ''
b += R(560, 360, 110, 76, STEEL, 8, 4) + R(550, 350, 130, 16, STEELD, 6, 4) + R(670, 380, 50, 14, '#3a3f55', 6, 4)
b += PA('M580,340 C570,320 590,305 580,285', 'none', 5, W) + PA('M620,340 C610,320 630,305 620,285', 'none', 5, W)
b += arr(400, 330, 400, 300, INK, 0) if False else ''
b += T(400, 560, 'A small round fan in the kitchen wall, above the stove', 's') + T(135, 190, 'Exhaust fan', 's') + arr(190, 190, 290, 190, INK, 3) + T(135, 475, 'Gas stove', 's').replace('x="135"', 'x="130"').replace('y="475"', 'y="535"') if False else T(400, 560, 'A small round fan in the kitchen wall, above the stove', 's') + T(135, 190, 'Exhaust fan', 's') + arr(190, 190, 290, 190, INK, 3) + T(130, 430, 'Gas stove', 's')
put('sci.basic-needs.basic-needs.L3', 'spot.3', b + title('An exhaust fan in the kitchen'))

# ---------- rusty iron gate ----------
b = ground(520, '#c9b48a') + R(120, 100, 560, 420, 'none', 0, 0)
b += R(100, 100, 24, 420, '#4a5a68', 4, 4) + R(676, 100, 24, 420, '#4a5a68', 4, 4) + R(100, 130, 600, 24, '#4a5a68', 4, 4) + R(100, 460, 600, 24, '#4a5a68', 4, 4) + R(100, 295, 600, 20, '#4a5a68', 4, 4)
for i in range(11): b += R(150 + i * 50, 154, 14, 306, '#4a5a68', 4, 4) + P([(150 + i * 50, 154), (157 + i * 50, 132), (164 + i * 50, 154)], '#4a5a68', 3)
random.seed(2)
for _ in range(40):
    x = random.choice([random.uniform(100, 700), random.uniform(100, 130), random.uniform(670, 700)]); y = random.choice([random.uniform(130, 150), random.uniform(295, 312), random.uniform(460, 480), random.uniform(300, 500), random.uniform(160, 450)])
    b += E(x, y, random.uniform(7, 17), random.uniform(5, 10), random.choice(['#b5651d', '#9c4a1a', '#c8782a']), random.randint(0, 90), 0)
b += T(400, 575, 'Patches of red-brown rust where the paint has chipped off', 's')
put('sci.changes.reversible-and-irreversible.L5', 'spot.0', b + title('An iron gate'))

# ---------- onion with a green shoot ----------
b = ground(520, '#e3d3a0')
b += PA('M200,330 L240,500 L560,500 L600,330Z', '#c9a36a', 5)
for k in range(8): b += PL([(210 + k * 5 + k * 50, 335), (245 + k * 40, 497)], 3, '#a07c44')
for k in range(4): b += PL([(222 + k * 4, 380 + k * 40), (578 - k * 4, 380 + k * 40)], 3, '#a07c44')
b += PA('M400,235 C305,240 270,330 320,375 C355,402 445,402 480,375 C530,330 495,240 400,235Z', '#b8326a', 5)
b += PA('M400,240 C370,280 360,340 378,396', 'none', 3, '#8a1f4e') + PA('M400,240 C430,280 440,340 422,396', 'none', 3, '#8a1f4e')
b += PA('M392,240 C385,200 380,150 390,100 C400,70 420,70 420,100 C426,150 420,200 410,240Z', '#79c060', 4) + PA('M402,240 C440,200 480,170 490,120 C492,100 470,104 462,120 C440,170 410,200 402,240Z', '#79c060', 4)
b += A if False else ''
b += T(560, 150, 'Green shoot', 's') + arr(530, 160, 480, 175, INK, 3) + T(230, 300, 'Onion', 's') + arr(262, 310, 322, 330, INK, 3) + T(400, 560, 'An onion in a basket, with a shoot growing from its top', 's')
put('sci.what-is-life.signs-of-life.L1', 'spot.4', b + title('A sprouting onion'))

# ---------- touch-me-not ----------
def sprig(x0, y0, folded):
    g = PL([(x0, y0), (x0, y0 - 230)], 7, '#6b5a30')
    for i in range(7):
        y = y0 - 30 - i * 30
        for sx in (-1, 1):
            if folded: g += E(x0 + sx * 8, y - 8, 7, 28, '#3f8a3a', sx * -4, 3)
            else: g += E(x0 + sx * 42, y - 4, 40, 10, '#5fae4a', sx * -10, 3)
    return g
b = ground(500, '#cfe3a8') + sprig(210, 500, False) + sprig(590, 500, True)
b += T(210, 540, 'Leaflets open', 's') + T(590, 540, 'Leaflets folded after a touch', 's') + T(400, 585, 'Touch-me-not (lajjalu) leaves', 's')
put('sci.what-is-real.other-minds.L4', 'spot.2', b + title('A leaf that closes when touched'))

# ---------- mushrooms on a stump ----------
b = ground(480, '#b9a77a') + PA('M240,480 C250,420 235,380 250,330 L550,330 C565,380 550,420 560,480Z', '#8a6a45', 5) + E(400, 330, 150, 34, '#c9a36a', 0, 5) + E(400, 330, 100, 20, 'none', 0, 3, 'stroke="#8a6a45"') + E(400, 330, 55, 10, 'none', 0, 3, 'stroke="#8a6a45"')
for x, y, r in [(330, 316, 26), (380, 304, 22), (440, 312, 28), (490, 322, 20), (415, 335, 18), (355, 340, 16), (460, 338, 15)]:
    b += R(x - 5, y, 10, 20, '#e8dcc0', 3, 3) + PA(f'M{x - r},{y + 2} C{x - r},{y - r} {x + r},{y - r} {x + r},{y + 2}Z', '#a8683a', 4)
b += T(400, 560, 'Small brown mushrooms on an old stump after rain', 's')
put('sci.ecology.cycles-and-decomposers.L3', 'spot.0', b + title('Mushrooms on a stump'))

# ---------- lightning behind rooftops ----------
b = f'<rect width="800" height="600" fill="#2b2f5c"/>' + E(200, 130, 190, 70, '#4a4f7c', 0, 0) + E(520, 100, 250, 80, '#4a4f7c', 0, 0) + E(380, 190, 200, 60, '#5a5f8c', 0, 0)
b += PA('M440,170 L395,270 L430,270 L380,370 L450,285 L415,285 L470,170Z', '#fff3a0', 4)
for i, (x, w, h) in enumerate([(0, 120, 110), (110, 150, 150), (250, 130, 90), (370, 170, 130), (530, 110, 100), (630, 170, 140)]):
    y = 520 - h; b += R(x, y, w, h + 80, '#1a1c34', 0, 4) + P([(x, y), (x + w / 2, y - 34), (x + w, y)], '#14162a', 4)
    b += R(x + 20, y + 30, 18, 26, '#f6d060', 2, 2) if i % 2 == 0 else ''
b += lt('Lightning flash behind the rooftops', 400, 575)
put('sci.electricity.storing-charge.L5', 'spot.3', b + lt('Seen from a window', 400, 44).replace('class="s"', 'class="t"').replace('class="t" style="fill', 'class="t" style="font-size:26px;fill'))

# ---------- peepal seedling in a wall crack ----------
b = f'<rect width="800" height="600" fill="#d9a07a"/>'
for r in range(8):
    for c in range(8):
        off = 50 if r % 2 else 0
        b += R(c * 100 - off, r * 75, 100, 75, '#c9825a' if (r + c) % 3 else '#bd7650', 0, 4)
b += PA('M340,600 L360,480 L335,420 L370,350 L345,300 L380,250 L400,260 L385,310 L410,360 L380,430 L405,490 L390,600Z', '#3a2a22', 4)
b += PA('M385,300 C372,260 368,230 372,200', 'none', 7, '#79c060') + PA('M372,200 C360,180 340,170 330,180 C325,200 350,215 372,200Z', '#5fae4a', 4) + PA('M372,200 C380,180 410,165 425,175 C430,195 400,215 372,200Z', '#5fae4a', 4)
b += PA('M372,200 C380,220 400,245 395,262', 'none', 0)
b += lt('A peepal seedling in a crack in an old wall', 400, 570) + lt('Old brick wall', 560, 330)
put('sci.seeds-and-life-cycles.plant-life-cycle.L3', 'spot.6', b + lt('Growing from a crack', 400, 44).replace('class="s"', 'class="t"'))

# ---------- houses with raised steps ----------
def hse(x, y, w, h, col, plinth, roof='#a8523a'):
    g = R(x, y + 60 - plinth, w, plinth, '#b9b4a6', 0, 4) if plinth else ''
    for k in range(3 if plinth else 0): g += PL([(x + w / 2 - 22, y + 60 - plinth + k * plinth / 3 + 1), (x + w / 2 + 22, y + 60 - plinth + k * plinth / 3 + 1)], 2)
    g += R(x + 6, y - h + 60 - plinth, w - 12, h, col, 0, 4) + P([(x - 4, y - h + 60 - plinth), (x + w / 2, y - h - 36 + 60 - plinth), (x + w + 4, y - h + 60 - plinth)], roof, 4)
    g += R(x + w / 2 - 14, y - 44 + 60 - plinth, 28, 44, '#6b4a30', 2, 3)
    return g
b = ground(440, '#cfe3a8') + R(0, 440, 800, 40, '#a89a80', 0, 4)
cols = ['#f0c27b', '#e8a07a', '#e9b58f', '#d98c7a', '#f2d49a']
for i, x in enumerate([40, 190, 340, 490, 640]):
    pl = 70 if i == 2 else 22
    b += hse(x, 440 - 60 + 60 - 60 + 0, 130, 100, cols[i], pl).replace('', '') if False else hse(x, 380 + 0, 130, 100, cols[i], pl)
b += lt('Steps up to the doors, and one house on a tall plinth', 400, 530) + T(405, 215, 'Tall plinth', 's') + arr(405, 225, 405, 300, INK, 3)
put('sci.weather.natural-events.L4', 'spot.1', b + title('Houses raised above the street'))

# ---------- hills with pines in fog ----------
b = f'<rect width="800" height="600" fill="#dfe8ee"/>'
def pine(x, y, s, col):
    return P([(x, y - 90 * s), (x - 24 * s, y - 40 * s), (x + 24 * s, y - 40 * s)], col, 3) + P([(x, y - 66 * s), (x - 32 * s, y - 10 * s), (x + 32 * s, y - 10 * s)], col, 3) + R(x - 4 * s, y - 10 * s, 8 * s, 20 * s, '#5a4030', 0, 2)
b += PA('M0,330 C120,250 240,270 340,320 C440,260 560,240 800,330 L800,600 L0,600Z', '#8fb59a', 5)
for x in (80, 140, 560, 640, 720): b += pine(x, 340 + (x % 3) * 8, .8, '#4f8a60')
b += R(0, 320, 800, 40, 'rgba(255,255,255,.55)', 0, 0).replace(st(0), '')
b += PA('M0,420 C150,350 300,380 450,420 C560,370 680,380 800,430 L800,600 L0,600Z', '#5f9a6e', 5)
for x in (60, 150, 260, 400, 520, 620, 740): b += pine(x, 470 + (x % 4) * 8, 1.3, '#357a4a')
b += R(0, 410, 800, 70, 'rgba(255,255,255,.65)', 0, 0).replace(st(0), '') + R(0, 250, 800, 40, 'rgba(255,255,255,.55)', 0, 0).replace(st(0), '')
b += lt('Pine trees on the hills, half hidden in morning fog', 400, 575)
put('sci.states.solids-liquids-gases.L2', 'spot.4', b + title('Fog on the hills'))

# ---------- solar panel and electric meter ----------
b = ground(500, '#c9b48a') + P([(40, 300), (200, 240), (200, 500), (40, 500)], '#d98c7a', 4) if False else ground(500, '#c9b48a')
b += P([(60, 400), (340, 300), (340, 440), (60, 440)], '#e8a07a', 0).replace(st(0), '') if False else ''
b += P([(40, 330), (200, 200), (360, 330)], '#a8523a', 5) + R(60, 330, 280, 170, '#f0c27b', 0, 5) if False else ''
b += P([(30, 380), (210, 210), (390, 380)], '#a8523a', 5) + R(55, 380, 310, 120, '#f0c27b', 0, 5)
b += P([(130, 330), (250, 315), (270, 262), (150, 276)], '#2f4a8a', 4)
for k in (1, 2): b += PL([(130 + k * 40 - k * 6 * 0, 330 - k * 5), (150 + k * 40, 276 - k * 5)], 2, '#8fb0e8') if False else ''
b += PL([(170, 322), (190, 270)], 2, '#8fb0e8') + PL([(210, 318), (230, 266)], 2, '#8fb0e8') + PL([(140, 303), (260, 289)], 2, '#8fb0e8')
b += E(110, 120, 32, 32, YEL, 0, 4) + T(205, 360, 'Solar panel on the roof', 's', 'middle').replace('y="360"', 'y="545"').replace('x="205"', 'x="210"')
b += R(460, 110, 280, 390, '#e6e0d0', 0, 5) + R(520, 170, 160, 220, '#cfd8de', 12, 5) + R(545, 195, 110, 50, '#fffdf5', 4, 4)
b += T(600, 233, '0 3 4 7 2', 's').replace('class="s"', 'class="s" style="font-size:26px"') + C(600, 305, 28, W, 4) + PL([(600, 305), (614, 290)], 3) + R(560, 350, 80, 14, STEELD, 4, 3)
b += T(600, 545, 'Electric meter in a stairwell', 's') + T(600, 140, 'Stairwell wall', 's')
put('sci.weather.climate-change.L5', 'spot.4', b + title('Sun on the roof, a meter on the wall'))

# ---------- two buses ----------
def bus(x, y, col):
    g = R(x, y, 330, 110, col, 18, 5) + R(x + 10, y + 12, 310, 14, col, 0, 0).replace(st(0), '')
    for k in range(6): g += R(x + 20 + k * 46, y + 22, 36, 36, SKY, 4, 3)
    g += R(x + 290, y + 22, 26, 60, SKY, 4, 3) + PL([(x, y + 70), (x + 330, y + 70)], 3) + C(x + 70, y + 112, 24, '#3a3f55', 5) + C(x + 260, y + 112, 24, '#3a3f55', 5) + C(x + 70, y + 112, 9, STEEL, 2) + C(x + 260, y + 112, 9, STEEL, 2)
    return g
b = P([(0, 250), (800, 250), (800, 600), (0, 600)], '#6b6b73', 0).replace(st(0), '') + PL([(0, 250), (800, 250)], 5) + PL([(0, 420), (800, 420)], 6, W, '40 28')
b += bus(130, 140, '#e8a030') + bus(60, 330, '#4aa3df')
b += arr(500, 215, 640, 215, INK, 4) + lt('Bus ahead', 560, 190, 'middle') if False else ''
b += T(400, 125, 'Orange bus is a little ahead', 's') + T(400, 560, 'Blue bus is a little behind', 's')
put('sci.motion.speed.L5', 'spot.3', b + title('Two buses side by side'))

# ---------- jars of pulses ----------
b = R(0, 0, 800, 600, '#e9ddc4', 0, 0).replace(st(0), '') + R(40, 400, 720, 24, '#9a6a3a', 4, 5)
def jar(x, y, lab, col):
    g = R(x - 80, y - 190, 160, 190, STEEL, 20, 5) + R(x - 90, y - 214, 180, 30, STEELD, 10, 5) + R(x - 60, y - 140, 120, 64, '#fffdf5', 8, 3) + T(x, y - 96, lab, 's')
    for k in range(7): g += E(x - 54 + k * 18, y + 14, 10, 7, col, k * 20, 3)
    return g
b += jar(160, 400, 'karamani', '#e8d8b0').replace('y="14"', '') + jar(400, 400, 'chana', '#d9a24a') + jar(640, 400, 'moong', '#79c060')
b += lt('Steel jars on a kitchen shelf, with a few pulses in front of each', 400, 520)
b = b.replace('y="274"', 'y="244"') if False else b
put('sci.what-is-life.edge-of-life.L3', 'spot.0', b + title('Pulses in the kitchen'))

# ---------- bright planet over a rooftop ----------
b = f'<rect width="800" height="600" fill="{NIGHT}"/>'
for x, y in [(80, 90), (200, 160), (320, 100), (460, 190), (560, 90), (700, 160), (130, 260), (650, 270), (380, 250), (740, 60)]:
    b += PL([(x - 9, y), (x + 9, y)], 2.5, '#fff6c0') + PL([(x, y - 9), (x, y + 9)], 2.5, '#fff6c0') + C(x, y, 3, '#fff6c0', 0)
b += f'<circle cx="480" cy="300" r="60" fill="#fff6c0" opacity=".25"/><circle cx="480" cy="300" r="34" fill="#fff6c0" opacity=".45"/>' + C(480, 300, 17, '#fffdf0', 3)
b += P([(0, 600), (0, 430), (300, 430), (300, 600)], '#1a1c34', 4) + P([(260, 430), (460, 360), (700, 430), (700, 600), (260, 600)], '#14162a', 4) + R(540, 395, 24, 40, '#1a1c34', 0, 4) + R(40, 400, 70, 30, '#1a1c34', 4, 4)
b += lt('Planet: bright and steady', 480, 240) + lt('Stars twinkle', 160, 330) + lt('A planet over a rooftop', 400, 44).replace('class="s"', 'class="t"')
put('sci.sky.other-worlds.L4', 'spot.3', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

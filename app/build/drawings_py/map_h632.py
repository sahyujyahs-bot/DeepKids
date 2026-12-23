"""Code-drawn set-up and 'spot it' pictures (batch h632): single objects, simple set-ups and plans in the flat house look.
python3 app/build/drawings_py/map_h632.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js, then add with add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK

RED, ORG, YEL, BLUE, GREEN, BROWN = '#e8593b', '#f0933c', '#f6c744', '#4aa3df', '#5fae4a', '#a0693a'
CARD, STEEL, WOOD, SAND, W, WATER, CLEAR = '#c9a36a', '#b8c0cc', '#d9a566', '#ecd9a0', '#ffffff', '#8fcdf0', '#dff1fb'
out = {}
def put(uid, key, body, ttl, dy=0):
    if dy: body = f'<g transform="translate(0 {dy})">{body}</g>'
    out[f'{uid}__{key}'] = wrap(body + T(400, 42, ttl, 't'))
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def L(ps, col=INK, w=4, dash=None, extra=''):
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + f' {extra}/>')
def PA(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def AR(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); s = 12 + w
    h = [(x2, y2), (x2 - s * math.cos(a - .5), y2 - s * math.sin(a - .5)), (x2 - s * math.cos(a + .5), y2 - s * math.sin(a + .5))]
    return L([(x1, y1), (x2 - 4 * math.cos(a), y2 - 4 * math.sin(a))], col, w) + f'<polygon points="{pts(h)}" fill="{col}"/>'
def S(x, y, s, a='middle'): return T(x, y, s, 's', a)
def floor(y, col='#e9dcc0'): return f'<rect x="0" y="{y}" width="800" height="{900 - y}" fill="{col}"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'

# ---- pendulum from a table edge
U = 'sci.motion.swings-and-pendulums.L5'
b = floor(520)
b += R(40, 230, 440, 34, WOOD, 4) + R(70, 264, 26, 256, WOOD) + R(370, 264, 26, 256, WOOD)
b += R(430, 218, 36, 14, '#f4efe0', 2, 3)  # tape
b += L([(448, 232), (448, 380)], INK, 3)
b += L([(448, 232), (448, 380)], INK, 1) + C(448, 404, 24, ORG)
b += PA('M448,232 L338,372', 'none', 2, 'stroke-dasharray="7 7" opacity=".55"') + PA('M448,232 L558,372', 'none', 2, 'stroke-dasharray="7 7" opacity=".55"')
b += S(490, 350, 'short thread', 'start') + AR(486, 344, 454, 330, INK, 3) + S(448, 112, 'tape holds the thread', 'middle')
b += AR(448, 128, 448, 214, INK, 3)
b += R(560, 190, 200, 120, '#fff9c4', 8) + T(660, 238, 'Note:', 's') + T(660, 280, '20 swings', 't')
put(U, 'setup.ch1.0', b, 'A pendulum at the table edge')

# ---- zero-sum strip
U = 'sci.order-chaos.zero-sum.L4'
b = R(60, 230, 680, 150, '#f4efe0', 12) + R(100, 262, 210, 86, W, 8) + R(490, 262, 210, 86, W, 8) + AR(325, 305, 475, 305, INK, 6)
b += T(205, 220, 'Before total', 's') + T(595, 220, 'After total', 's')
b += T(400, 460, 'Write each total in its box', 's')
put(U, 'setup.a1.1', b, 'Total before, total after')

# ---- shoe box with straw and sand (cut-away)
U = 'sci.planet-earth.volcanoes-and-earthquakes.L5'
b = floor(500, '#f1e6cc')
b += R(100, 220, 600, 240, '#e6cfa0', 0, 4)
b += f'<rect x="102" y="330" width="596" height="128" fill="{SAND}"/>' + L([(102, 330), (698, 330)], INK, 4)
for i in range(40): b += f'<circle cx="{120 + (i * 53) % 560}" cy="{350 + (i * 37) % 95}" r="2.5" fill="#c9a96a"/>'
b += R(100, 220, 600, 240, 'none', 0, 5)
b += R(560, 390, 230, 16, '#e8593b', 8, 4)
b += S(400, 200, 'shoe box, front wall cut away') + S(300, 385, 'smooth sand') + S(560, 540, 'straw, one end sticks out of the side') + AR(640, 520, 700, 412, INK, 3)
put(U, 'setup.a2.0', b, 'Shoe box, sand and a straw')

# ---- three bars
U = 'sci.sky.other-worlds.L5'
b = R(80, 150, 640, 60, '#9ad07a', 6) + R(80, 270, 240, 60, '#f6c744', 6) + f'<rect x="80" y="390" width="4" height="60" fill="{INK}"/>'
b += S(400, 138, 'Bar A') + S(200, 258, 'Bar B') + S(110, 478, 'Bar C', 'start') + S(400, 540, 'Same kind of bar, very different lengths')
put(U, 'setup.a1.1', b, 'Three bars')

# ---- boat at low and high tide
U = 'sci.sky.sun-moon-stars.L4'
def boat(x, y):
    return (P([(x - 70, y - 40), (x + 70, y - 40), (x + 45, y), (x - 45, y)], '#c9503a') + L([(x, y - 40), (x, y - 120)], INK, 5)
            + P([(x + 4, y - 116), (x + 4, y - 56), (x + 50, y - 56)], W, 3))
b = ''
b += f'<rect x="20" y="110" width="370" height="400" fill="#fff1d6" stroke="{INK}" stroke-width="4"/><rect x="410" y="110" width="370" height="400" fill="#fff1d6" stroke="{INK}" stroke-width="4"/>'
b += f'<rect x="22" y="440" width="366" height="68" fill="#8a6a4a"/><rect x="22" y="420" width="366" height="20" fill="{WATER}" opacity="0"/>'
b += f'<path d="M22,440 L240,440 L300,470 L388,470 L388,508 L22,508Z" fill="#8a6a4a"/><path d="M300,470 L388,470 L388,490 L330,490Z" fill="{WATER}"/>'
b += boat(150, 440)
b += f'<rect x="412" y="440" width="366" height="68" fill="#8a6a4a"/><rect x="412" y="340" width="366" height="100" fill="{WATER}"/>'
b += L([(412, 340), (778, 340)], INK, 4) + boat(590, 365) + f'<rect x="520" y="342" width="140" height="23" fill="{WATER}" opacity=".5"/>'
b += R(22, 440, 366, 68, 'none', 0, 0) + S(205, 145, 'Low tide') + S(595, 145, 'High tide') + S(400, 550, 'Same boat, same place, seen from the side')
put(U, 'setup.a3.1', b, 'A boat at low and high tide')

# ---- three mystery strips (bands)
U = 'sci.states.plasma.L4'
b = ''
bands = {'A': [(120, '#ff5a3c'), (260, '#f6c744'), (400, '#5fae4a')], 'B': [(80, '#4aa3df'), (300, '#a779d9'), (360, '#4aa3df'), (560, '#ff5a3c')], 'C': [(200, '#f6c744'), (210, '#f6c744'), (480, '#ff5a3c'), (560, '#5fae4a'), (590, '#4aa3df')]}
for k, (nm, bs) in enumerate(bands.items()):
    y = 120 + k * 150
    b += R(120, y, 620, 90, '#15182d', 8) + S(70, y + 55, 'star ' + nm, 'middle')
    for x, col in bs: b += f'<rect x="{120 + x - 6}" y="{y + 8}" width="10" height="74" fill="{col}"/>'
b += S(430, 560, 'Mystery strips: which star is which?')
put(U, 'setup.a3.1', b, 'Three mystery strips')

# ---- tissue strip climbing colour
U = 'sci.states.properties-of-water.L5'
b = floor(520) + f'<path d="M300,340 L320,516 L480,516 L500,340Z" fill="{CLEAR}" opacity=".75"/>'
b += f'<path d="M308,440 L320,516 L480,516 L492,440Z" fill="#e8593b" opacity=".55"/>'
b += f'<rect x="372" y="342" width="56" height="160" fill="#fbfbf5" stroke="{INK}" stroke-width="4"/><rect x="374" y="395" width="52" height="105" fill="#e8593b" opacity=".6"/>'
b += L([(300, 340), (320, 516), (480, 516), (500, 340)], INK, 4) + R(270, 326, 260, 16, '#c9a36a', 8, 3)
b += L([(340, 395), (460, 395)], INK, 4, '6 5') + L([(462, 395), (520, 360)], INK, 3) + S(526, 356, 'pencil mark, 5 minutes', 'start')
b += S(258, 322, 'pencil', 'end') + S(400, 565, 'tissue strip hangs in coloured water')
put(U, 'setup.a2.1', b, 'Colour climbing a tissue strip', -150)

# ---- atom dots
U = 'sci.the-very-small.inside-the-atom.L4'
rnd = random.Random(7)
b = R(130, 90, 540, 440, W, 10)
for _ in range(50):
    x = 400 + rnd.gauss(0, 80); y = 310 + rnd.gauss(0, 70)
    x = max(160, min(640, x)); y = max(120, min(500, y))
    b += C(round(x), round(y), 6, INK, 0)
b += S(400, 566, 'About fifty dots on one sheet')
put(U, 'setup.a2.2', b, 'Dots on a sheet')

# ---- cup with 5 cm line
U = 'sci.the-very-small.molecules.L4'
b = floor(500)
cup = [(300, 160), (500, 160), (480, 480), (320, 480)]
b += P(cup, CLEAR, 4, 'fill-opacity=".8"')
b += f'<polygon points="{pts([(307.5, 280), (492.5, 280), (480, 480), (320, 480)])}" fill="{WATER}" opacity=".8"/>' + L([(300, 160), (320, 480), (480, 480), (500, 160)], INK, 4)
b += L([(306, 280), (494, 280)], RED, 4, '8 6')
b += R(220, 160, 36, 320, '#f0d27a', 4, 3)
for k in range(0, 9): b += L([(256, 480 - k * 40), (256 - (22 if k % 5 == 0 else 12), 480 - k * 40)], INK, 3)
b += S(505, 287, '5 cm line', 'start') + S(206, 287, '5', 'end') + S(238, 150, 'ruler') + S(400, 545, 'water filled to the line')
put(U, 'setup.a3.0', b, 'A cup filled to the 5 cm line')

# ---- steel plate with two foggy patches
U = 'sci.body.how-we-breathe.L3'
b = R(110, 130, 580, 340, '#c7ced8', 22) + f'<ellipse cx="270" cy="300" rx="120" ry="90" fill="{W}" opacity=".8"/><ellipse cx="270" cy="300" rx="120" ry="90" fill="none" stroke="{W}" stroke-width="3" stroke-dasharray="3 7"/>'
b += f'<ellipse cx="540" cy="300" rx="82" ry="60" fill="{W}" opacity=".8"/><ellipse cx="540" cy="300" rx="82" ry="60" fill="none" stroke="{W}" stroke-width="3" stroke-dasharray="3 7"/>'
b += R(110, 130, 580, 340, 'none', 22) + S(270, 440, 'left patch', 'middle') + S(540, 440, 'right patch', 'middle') + S(400, 530, 'Fog left on a steel plate')
put(U, 'setup.a1.1', b, 'A steel plate with two foggy patches')

# ---- paper strip with twelve boxes and times
U = 'sci.body.inside-a-tooth.L4'
b = R(40, 250, 720, 90, '#fff', 6)
for k in range(12): b += L([(40 + 60 * k, 250), (40 + 60 * k, 340)], INK, 3)
for k, t in enumerate(['12:00', '1:00', '2:00', '3:00', '4:00', '5:00', '6:00']): b += T(40 + 120 * k, 228, t, 's')
b += S(400, 400, 'Twelve boxes, each box half an hour') + S(400, 450, 'times written above the strip')
put(U, 'setup.a5.0', b, 'A paper strip for 12:00 to 6:00')

# ---- four day strips
U = 'sci.body.inside-a-tooth.L4'
b = ''
for d, n in enumerate((3, 6, 2, 5)):
    y = 100 + d * 110
    b += S(80, y + 52, f'Day {d + 1}')
    for k in range(10): b += R(150 + 56 * k, y + 15, 56, 56, '#4aa3df' if k < n else '#fff', 0, 4)
b += S(400, 560, 'An example: more colour means more of the day filled')
put(U, 'setup.p1.2', b, 'Four day strips')

# ---- bowl of mixed things from above
U = 'sci.changes.reversible-and-irreversible.L5'
rnd = random.Random(3)
b = C(400, 310, 220, '#e9dcc0', 5) + C(400, 310, 190, '#f6efe0', 4)
def at(r0, r1):
    while True:
        x, y = rnd.uniform(-r1, r1), rnd.uniform(-r1, r1)
        if r0 < math.hypot(x, y) < r1: return 400 + x, 310 + y
for _ in range(120):
    x, y = at(0, 172); b += C(round(x), round(y), 4, '#fff', 1.5)
for _ in range(90):
    x, y = at(0, 172); b += C(round(x), round(y), 4, '#a67c52', 0)
for _ in range(14):
    x, y = at(0, 165); b += P([(x - 9, y - 5), (x + 8, y - 8), (x + 10, y + 5), (x - 6, y + 8)], '#faf7f0', 2)
for _ in range(7):
    x, y = at(0, 160); a = rnd.uniform(0, 180)
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><rect x="-16" y="-6" width="32" height="12" rx="6" fill="none" stroke="{INK}" stroke-width="5"/><rect x="-16" y="-6" width="32" height="12" rx="6" fill="none" stroke="#c9d0d8" stroke-width="2.5"/></g>'
b += S(400, 580, 'salt, sand, paper bits and paper clips, mixed')
put(U, 'setup.ch1.0', b, 'A bowl of mixed things')

# ---- six glasses
U = 'sci.chemistry.acids-and-bases.L3'
b = R(40, 140, 720, 330, W, 6)
cols = ['#e03a3a', '#f08ab0', '#8a5fc9', '#3a6fd1', '#4aa860', '#c9d84a']
for k, c in enumerate(cols):
    x = 90 + k * 118
    b += f'<polygon points="{pts([(x - 36, 210), (x + 36, 210), (x + 28, 430), (x - 28, 430)])}" fill="{CLEAR}" opacity=".5"/>'
    b += f'<polygon points="{pts([(x - 33, 290), (x + 33, 290), (x + 28, 430), (x - 28, 430)])}" fill="{c}" opacity=".85"/>'
    b += L([(x - 36, 210), (x - 28, 430), (x + 28, 430), (x + 36, 210)], INK, 4) + T(x, 462 + 0, '', 's')
b += S(400, 520, 'red, pink, purple, blue, green, yellow-green') + S(400, 180, 'six glasses on white paper')
put(U, 'setup.c1.1', b, 'Six glasses, six colours')

# ---- places and numbers table
U = 'sci.chemistry.elements.L5'
b = R(180, 110, 440, 70, '#f0d27a', 0) + S(290, 155, 'Place') + S(510, 155, 'Number')
for k, (p, n) in enumerate(((2, 1), (6, 3), (10, 5), (14, 7))):
    y = 180 + k * 70; b += R(180, y, 440, 70, W, 0) + T(290, y + 46, str(p), 't') + T(510, y + 46, str(n), 't')
b += L([(400, 110), (400, 460)], INK, 4)
put(U, 'setup.a1.1', b, 'Places and numbers')

# ---- three saucers on a small scale
U = 'sci.chemistry.equilibrium.L5'
b = floor(470) + R(90, 400, 620, 70, '#d9dde4', 16) + R(300, 420, 200, 30, '#2a3a2e', 6) + T(400, 444, '0.0 g', 's').replace('class="s"', 'class="s" style="fill:#9fe8a8;stroke:none"')
b += R(110, 380, 580, 24, STEEL, 10)
for k, (nm, heap, wet) in enumerate((('salt damp', W, True), ('salt dry', W, False), ('sugar damp', '#fdf6e8', True))):
    x = 200 + k * 200
    b += E(x, 372, 78, 18, '#f4f1ea', 4) + f'<path d="M{x - 40},366 Q{x},320 {x + 40},366Z" fill="{heap}" stroke="{INK}" stroke-width="3"/>'
    if wet: b += ''.join(f'<path d="M{x + dx},{y} q-5,9 0,13 q5,-4 0,-13z" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/>' for dx, y in ((-18, 348), (6, 340), (22, 355)))
    b += S(x, 520, nm)
b += S(400, 570, 'three saucers on a small kitchen scale')
put(U, 'setup.p1.0', b, 'Three saucers on a scale', -150)

# ---- two steel tumblers
U = 'sci.weather.weather.L4'
b = floor(480, '#e9dcc0') + ''
def tumbler(x): return P([(x - 55, 220), (x + 55, 220), (x + 45, 470), (x - 45, 470)], '#cfd5de', 4) + E(x, 220, 55, 10, '#e4e9ef', 3) + L([(x - 38, 240), (x - 32, 450)], W, 6)
b += tumbler(230) + tumbler(570)
b += f'<polygon points="{pts([(168, 262), (292, 262), (279, 470), (181, 470)])}" fill="#7fa8c9" stroke="{INK}" stroke-width="4" stroke-linejoin="round" opacity=".92"/>'
for dx, dy in ((200, 300), (250, 330), (215, 380), (262, 410), (200, 440), (240, 280)): b += f'<path d="M{dx},{dy} q-6,10 0,15 q6,-5 0,-15z" fill="{WATER}" stroke="{INK}" stroke-width="2"/>'
b += S(230, 530, 'wrapped in a damp cloth') + S(570, 530, 'bare') + S(400, 580, 'two steel tumblers of water', 'middle')
put(U, 'setup.ch1.0', b, 'Two tumblers', -60)

# ---- table with three columns
U = 'sci.day-night-seasons.rhythms-of-nature.L5'
b = ''
for k, h in enumerate(('Journey', 'Hours difference', 'Days to settle')):
    x = 60 + k * 230
    b += R(x, 110, 230, 70, '#f0d27a', 0) + T(x + 115, 155, h, 's')
    for r in range(4): b += R(x, 180 + r * 70, 230, 70, W, 0)
b += S(400, 540, 'fill in one row for each journey')
put(U, 'setup.a3.1', b, 'A table for journeys')

# ================= spot it around you =================
# ---- smoke alarm on a ceiling
U = 'sci.senses.five-senses.L4'
b = f'<rect x="0" y="80" width="800" height="70" fill="#f1ece0"/>' + L([(0, 150), (800, 150)], INK, 4)
b += E(400, 166, 110, 24, W, 5) + E(400, 158, 110, 20, W, 0) + L([(290, 158), (290, 170)], INK, 0) + E(400, 172, 110, 22, '#fbfbf7', 5) + E(400, 180, 62, 12, '#e5e3dc', 3)
b += C(468, 196, 9, RED, 3)
for r in (60, 100, 140): b += PA(f'M{400 - r},{250 + r * .2} Q400,{250 + r * 1.3} {400 + r},{250 + r * .2}', 'none', 4, 'opacity=".55"')
for dx, dy in ((492, 216), (520, 236), (508, 190)): b += L([(468 + (dx - 468) * .3, 196 + (dy - 196) * .3), (dx, dy)], RED, 4)
b += S(400, 440, 'round white alarm on the ceiling') + S(400, 480, 'a loud beep and a flashing red light')
put(U, 'spot.3', b, 'A smoke alarm')

# ---- compass and steel spoon
U = 'sci.senses.more-senses.L5'
b = f'<rect x="0" y="0" width="800" height="600" fill="#e3bf86"/>'
b += C(470, 320, 110, '#dfe4ea', 6) + C(470, 320, 90, W, 3)
a = math.radians(200)
tip = (470 + 80 * math.cos(a), 320 + 80 * math.sin(a)); tail = (470 - 80 * math.cos(a), 320 - 80 * math.sin(a))
nx, ny = -math.sin(a) * 10, math.cos(a) * 10
b += P([tip, (470 + nx, 320 + ny), (470 - nx, 320 - ny)], RED, 3) + P([tail, (470 + nx, 320 + ny), (470 - nx, 320 - ny)], '#dfe4ea', 3) + C(470, 320, 6, INK, 2)
for k in range(8):
    t = math.radians(k * 45); b += L([(470 + 86 * math.cos(t), 320 + 86 * math.sin(t)), (470 + 78 * math.cos(t), 320 + 78 * math.sin(t))], INK, 3)
b += E(190, 330, 70, 40, '#e3e7ec', 5, 'transform="rotate(-18 190 330)"') + P([(240, 305), (350, 270), (352, 282), (244, 322)], '#e3e7ec', 4)
b += S(190, 410, 'steel spoon') + S(470, 480, 'compass')
put(U, 'spot.2', b, 'A compass beside a spoon')

# ---- lemonade glass with sugar at the bottom
U = 'sci.states.dissolving.L3'
b = f'<rect x="0" y="470" width="800" height="130" fill="#d9a566"/>' + L([(0, 470), (800, 470)], INK, 4) + R(0, 470, 800, 20, '#c28b4c', 0, 4)
b += f'<polygon points="{pts([(290, 150), (510, 150), (480, 470), (320, 470)])}" fill="{CLEAR}" opacity=".6"/><polygon points="{pts([(298, 210), (502, 210), (480, 470), (320, 470)])}" fill="#f6e27a" opacity=".85"/>'
b += f'<polygon points="{pts([(322, 440), (478, 440), (480, 470), (320, 470)])}" fill="#fff"/>' + L([(322, 440), (478, 440)], INK, 3)
for k in range(10): b += f'<circle cx="{330 + k * 15}" cy="{432 + (k % 2) * 4}" r="3" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
b += L([(290, 150), (320, 470), (480, 470), (510, 150)], INK, 5) + L([(430, 220), (470, 70)], '#e8593b', 9) + L([(430, 220), (470, 70)], INK, 2)
b += S(580, 300, 'lemonade', 'start') + S(30, 380, 'white sugar', 'start') + S(30, 408, 'at the bottom', 'start') + AR(185, 400, 322, 450, INK, 3) + S(400, 540, 'a glass on a stall counter')
put(U, 'spot.1', b, 'Lemonade with sugar underneath')

# ---- dal pot from above
U = 'sci.sky.the-sun.L4'
b = C(400, 320, 230, '#b7bcc6', 6) + C(400, 320, 190, '#dde1e8', 4) + C(400, 320, 168, '#e8b94a', 4)
b += R(110, 300, 50, 40, '#b7bcc6', 8) + R(640, 300, 50, 40, '#b7bcc6', 8)
rnd = random.Random(2)
for k in range(26):
    r = 8 + k * 2.4 % 14; a = k * 2.4
    d = 15 + 135 * (k / 26) ** .8
    b += C(round(400 + d * math.cos(a)), round(320 + d * math.sin(a)), round(5 + (k % 4) * 2), '#f3d684', 3)
for k in range(8):
    a = k * math.pi / 4 + .2; b += AR(400 + 32 * math.cos(a), 320 + 32 * math.sin(a), 400 + 110 * math.cos(a), 320 + 110 * math.sin(a), '#c0392b', 4)
b += S(400, 580, 'dal bubbling, seen from above')
put(U, 'spot.3', b, 'A pot of dal from above')

# ---- steaming pot with lid
U = 'sci.weather.clouds-and-rain.L3'
b = f'<rect x="0" y="470" width="800" height="130" fill="#8b8f9c"/>' + L([(0, 470), (800, 470)], INK, 4)
b += R(250, 440, 300, 30, '#4a4f60', 6) + P([(270, 440), (290, 400), (310, 440)], ORG, 3) + P([(390, 440), (400, 405), (410, 440)], ORG, 3) + P([(490, 440), (510, 405), (530, 440)], ORG, 3)
b += R(270, 300, 260, 120, STEEL, 12) + R(552, 330, 40, 16, '#454b5c', 6) + R(208, 330, 62, 16, '#454b5c', 6)
b += PA('M274,296 Q400,246 526,296 L526,282 Q400,230 274,282Z', '#cfd5de', 4, 'transform="rotate(-4 400 280)"')
b += C(400, 238, 8, '#454b5c', 3)
for k in (0, 1, 2): b += f'<path d="M{340 + k * 60},215 q-14,-18 0,-38" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 9" opacity=".6"/>'
for cx, cy, r in ((380, 112, 36), (430, 104, 44), (484, 116, 34), (410, 132, 32)): b += C(cx, cy, r, W, 4)
b += S(560, 215, 'clear gap', 'start') + AR(552, 208, 470, 190, INK, 3) + S(560, 112, 'white puff', 'start') + S(400, 530, 'a steaming pot on a stove')
put(U, 'spot.3', b, 'A steaming pot')

# ---- wire between two poles with a pencil mark on a far wall
U = 'sci.states.expanding-when-hot.L3'
b = R(0, 100, 800, 330, '#e9b78f', 0, 4)
for yy in range(140, 430, 40): b += L([(0, yy), (800, yy)], '#c9946c', 2)
b += floor(430, '#c9b48a')
def pole(x): return R(x - 12, 150, 24, 330, '#8a6a4a', 3) + R(x - 50, 175, 100, 14, '#8a6a4a', 3) + R(x - 18, 160, 36, 10, '#c9d0d8', 3)
b += pole(120) + pole(680)
b += PA('M120,172 Q400,330 680,172', 'none', 5) + L([(340, 251), (460, 251)], '#555', 6)
b += AR(400, 330, 400, 262, INK, 3) + S(400, 360, 'pencil mark on the wall,') + S(400, 388, 'at the wire\'s lowest point')
b += S(400, 520, 'a wire strung between two poles')
put(U, 'spot.2', b, 'A wire between two poles')

# ---- three hot roads
def road(extra, horizon=250):
    r = f'<rect x="0" y="0" width="800" height="{horizon}" fill="#cfe8f6"/>' + f'<rect x="0" y="{horizon}" width="800" height="{600 - horizon}" fill="#c9b48a"/>'
    r += P([(360, horizon), (440, horizon), (800, 600), (0, 600)], '#3b3f4a', 4)
    for k in range(5):
        y0 = horizon + 20 + k * k * 14 + k * 20; h = 8 + k * 9
        r += P([(398 - h * .06, y0), (402 + h * .06, y0), (402 + h * .1, y0 + h), (398 - h * .1, y0 + h)], '#f4efe0', 0)
    return r + extra
def shimmer(y, x0=140, x1=660, n=3):
    return ''.join(f'<path d="M{x0},{y + k * 14} q{(x1 - x0) / 8},-9 {(x1 - x0) / 4},0 t{(x1 - x0) / 4},0 t{(x1 - x0) / 4},0 t{(x1 - x0) / 4},0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".85"/>' for k in range(n))
# far building, wobbly
def wobbly(x, y, w, h):
    d = f'M{x},{y + h}'
    for k in range(0, h, 12): d += f' q{6 if (k // 12) % 2 else -6},-6 0,-12'
    d += f' L{x + w},{y}'
    for k in range(0, h, 12): d += f' q{-6 if (k // 12) % 2 else 6},6 0,12'
    return PA(d + 'Z', '#d98c7a', 4) + ''.join(R(x + 14 + 24 * c, y + 14 + 24 * r_, 12, 12, '#fff6e0', 0, 2) for c in range(3) for r_ in range(3))
U = 'sci.sky.stargazing.L4'
b = road(wobbly(350, 150, 100, 100) + shimmer(262, 120, 680, 3)) + S(400, 560, 'hot tarmac: the air above it shimmers', 'middle')
put(U, 'spot.5', b, 'A hot road, a wobbly building')
U = 'sci.what-is-real.perception-and-reality.L2'
b = road(f'<ellipse cx="400" cy="318" rx="70" ry="8" fill="#bfe3f7" opacity=".9"/><ellipse cx="400" cy="318" rx="46" ry="4" fill="#fff" opacity=".8"/>') + S(400, 560, 'a shiny patch ahead, like water')
put(U, 'spot.1', b, 'A long straight road on a hot day')
U = 'sci.states.melting-and-solidifying.L4'
b = f'<rect x="0" y="0" width="800" height="150" fill="#cfe8f6"/><rect x="0" y="150" width="800" height="450" fill="#33363f"/>' + shimmer(172, 60, 740, 2)
b += '<g transform="rotate(-12 400 380)">' + R(150, 320, 500, 110, '#2a2c34', 6, 3)
for k in range(11): b += L([(190 + k * 42, 335), (211 + k * 42, 375), (190 + k * 42, 415)], '#555966', 7)
b += '</g>' + S(400, 520, 'a tyre print pressed into the soft tar')
put(U, 'spot.6', b, 'A black road in the heat')

# ---- temple tank from above
U = 'sci.community.community-and-helpers.L3'
b = R(100, 70, 600, 480, '#d8cfbf', 6)
for k, c in enumerate(('#c9c0ae', '#d8cfbf', '#c9c0ae', '#d8cfbf', '#c9c0ae')):
    m = 12 + k * 28; b += R(100 + m, 70 + m, 600 - 2 * m, 480 - 2 * m, c, 0, 3)
b += R(252, 206, 296, 208, WATER, 0, 5) + f'<rect x="258" y="212" width="284" height="196" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="14 12" opacity=".7"/>'
b += R(350, 260, 100, 100, '#e8c9a0', 4, 4) + R(364, 274, 72, 72, '#c9503a', 2, 4) + L([(364, 274), (436, 346)], INK, 3) + L([(436, 274), (364, 346)], INK, 3)
b += S(400, 586, 'stone steps on all four sides, a small shrine in the middle')
put(U, 'spot.4', b, 'A temple tank from above', -6)

# ---- compost pit cross-section
U = 'sci.body.gut-and-bladder-health.L4'
b = f'<rect x="0" y="150" width="800" height="450" fill="#8a5a36"/>' + f'<rect x="0" y="100" width="800" height="50" fill="#bfe08a"/>' + L([(0, 150), (800, 150)], INK, 4)
b += f'<rect x="150" y="150" width="500" height="330" fill="#5b3a22" stroke="{INK}" stroke-width="5"/>'
b += f'<rect x="152" y="152" width="496" height="110" fill="#8b6b3c"/>' + L([(152, 262), (648, 262)], INK, 3, '10 8')
rnd = random.Random(4)
for k in range(26):
    x, y = rnd.uniform(175, 620), rnd.uniform(165, 245); c = rnd.choice(['#e8a43c', '#d9d27a', '#7fbf55', '#c9503a'])
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({rnd.randint(0, 180)})"><ellipse rx="16" ry="6" fill="{c}" stroke="{INK}" stroke-width="2.5"/></g>'
for k in range(40): b += f'<circle cx="{rnd.uniform(170, 630):.0f}" cy="{rnd.uniform(280, 465):.0f}" r="{rnd.choice([2, 3, 4])}" fill="#3a2414"/>'
b += S(700, 205, 'peels', 'middle') + S(700, 235, 'at the top', 'middle') + S(700, 380, 'dark soil', 'middle') + S(700, 410, 'below', 'middle') + S(400, 540, 'a garden compost pit, cut open to show its layers')
put(U, 'spot.4', b, 'A compost pit, cut open')

# ---- torn newspaper
U = 'sci.chemistry.polymers.L4'
b = f'<rect x="0" y="0" width="800" height="600" fill="#d9a566"/>' + L([(0, 150), (800, 150)], '#c28b4c', 3) + L([(0, 300), (800, 300)], '#c28b4c', 3) + L([(0, 450), (800, 450)], '#c28b4c', 3)
rnd = random.Random(9)
wav = ''.join(f' L{650 + rnd.randint(-22, 22)},{110 + k * 24}' for k in range(1, 18))
b += f'<path d="M160,110 L650,110{wav} L650,510 L160,510Z" fill="#eceae2" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += R(180, 130, 380, 44, '#d4d1c6', 0, 0)
for k in range(11): b += L([(180, 200 + k * 28), (560 - (k % 3) * 40, 200 + k * 28)], '#9a978c', 5)
b += S(160, 80, 'straight edge', 'middle') + AR(160, 90, 160, 160, INK, 3) + S(680, 80, 'wavy edge', 'middle') + AR(680, 90, 655, 160, INK, 3)
b += S(400, 560, 'a newspaper torn two ways')
put(U, 'spot.0', b, 'A torn newspaper')

# ---- shallow dish with a stone and a marker line
U = 'sci.animals.pets-and-birds.L2'
b = f'<rect x="0" y="0" width="800" height="600" fill="#fff6e0"/>' + R(0, 120, 800, 40, '#cfc6b4', 0, 4) + f'<rect x="0" y="160" width="800" height="440" fill="#bdb29c"/>'
b += f'<rect x="0" y="160" width="800" height="440" fill="#1f2440" opacity=".12"/>'
b += PA('M200,330 L600,330 Q590,420 500,430 L300,430 Q210,420 200,330Z', '#c9d6df', 5) + f'<path d="M206,350 L594,350 Q588,418 500,424 L300,424 Q212,418 206,350Z" fill="{WATER}"/>'
b += E(400, 330, 200, 14, '#dfe8ee', 4, '') + PA('M205,350 Q400,368 595,350', 'none', 3, 'opacity=".4"')
b += f'<path d="M360,350 Q372,300 410,292 Q452,296 462,350Q410,366 360,350Z" fill="#8c8478" stroke="{INK}" stroke-width="4"/>'
b += L([(204, 350), (232, 350)], RED, 6) + L([(568, 350), (596, 350)], RED, 6)
b += S(60, 250, 'red marker line at', 'start') + S(60, 278, 'the water level', 'start') + AR(120, 288, 214, 345, INK, 3) + S(400, 520, 'a shallow dish with a stone in it, on a shady ledge')
put(U, 'setup.p1.0', b, 'A water dish and a marker line')

# ---- air quality board at a crossing
U = 'sci.body.heart-blood-breath.L3'
b = f'<rect x="0" y="470" width="800" height="130" fill="#6a6f7a"/>' + L([(0, 470), (800, 470)], INK, 4)
for x in (60, 220, 380, 540, 700): b += R(x, 520, 80, 14, '#f4efe0', 0, 0)
b += R(380, 330, 36, 140, '#8c93a6', 3) + R(130, 120, 540, 240, '#22262f', 14, 6)
b += T(400, 185, 'AIR QUALITY', 's').replace('class="s"', 'class="s" style="fill:#f4efe0;stroke:none"')
b += R(300, 205, 200, 110, ORG, 12, 4) + T(400, 285, '250', 't').replace('class="t"', 'class="t" style="font-size:64px;fill:#1f2440;stroke:none"')
b += T(560, 270, 'AQI', 's').replace('class="s"', 'class="s" style="fill:#f4efe0;stroke:none"')
b += S(400, 580, 'a big electronic board at a crossing')
put(U, 'spot.6', b, 'An air quality board')

# ---- zebra crossing from above, near a school gate
U = 'sci.basic-needs.staying-safe.L1'
b = f'<rect x="0" y="0" width="800" height="600" fill="#bfe08a"/>' + R(-10, 220, 820, 200, '#4a4f5a', 0, 4)
for k in range(8): b += R(300 + k * 26, 232, 16, 176, W, 0, 0)
b += L([(0, 320), (280, 320)], '#f6c744', 5, '24 18') + L([(520, 320), (800, 320)], '#f6c744', 5, '24 18')
b += R(-10, 130, 820, 90, '#d8cfbf', 0, 4) + R(-10, 420, 820, 90, '#d8cfbf', 0, 4)
b += R(90, 232, 40, 176, '#f6c744', 0, 3)
for k in range(4): b += R(94 + k * 10, 232, 5, 176, INK, 0, 0)
b += R(540, 440, 230, 60, '#e8a07a', 6) + R(630, 460, 50, 40, '#fff6e0', 3, 3) + S(655, 426, 'school gate', 'middle')
b += S(200, 195, 'footpath') + S(410, 195, 'zebra crossing') + AR(410, 205, 410, 236, INK, 3) + S(110, 465, 'speed breaker') + AR(110, 440, 110, 414, INK, 3) + S(400, 560, 'a street seen from above')
put(U, 'spot.3', b, 'Street near a school gate')

# ---- money plant cutting in a clear bottle
U = 'sci.plants.plant-variety.L4'
def heart(x, y, sz, rot, col='#4fa84a'):
    d = f'M0,{sz} C{-sz * 1.3},{-sz * .1} {-sz * .5},{-sz * 1.1} 0,{-sz * .35} C{sz * .5},{-sz * 1.1} {sz * 1.3},{-sz * .1} 0,{sz}Z'
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="{d}" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><path d="M0,{sz} L0,{-sz * .2}" stroke="#2d6e2d" stroke-width="2.5"/></g>'
b = R(60, 60, 680, 470, '#cfe8f6', 0, 6) + R(40, 500, 720, 40, '#d9a566', 0, 5)
body = 'M350,215 Q350,195 372,185 L372,150 L428,150 L428,185 Q450,195 450,215 L450,500 L350,500Z'
b += f'<path d="{body}" fill="{CLEAR}" opacity=".6"/><path d="M351,380 L449,380 L449,500 L351,500Z" fill="{WATER}" opacity=".7"/>' + L([(350, 500), (350, 215), (372, 185), (372, 150)], INK, 4) + L([(450, 500), (450, 215), (428, 185), (428, 150)], INK, 4) + L([(350, 500), (450, 500)], INK, 4)
b += L([(372, 150), (428, 150)], INK, 4)
b += L([(398, 120), (398, 440)], '#5fae4a', 6) + L([(398, 190), (360, 180)], '#5fae4a', 4) + L([(398, 250), (440, 240)], '#5fae4a', 4)
b += heart(398, 98, 26, 0) + heart(352, 176, 22, -50) + heart(446, 232, 22, 60) + heart(372, 300, 20, -40)
for x2, y2 in ((360, 475), (374, 488), (392, 490), (410, 488), (426, 486), (438, 472)):
    b += f'<path d="M398,440 Q{(398 + x2) / 2},{448} {x2},{y2}" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/><path d="M398,440 Q{(398 + x2) / 2},{448} {x2},{y2}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
b += S(580, 300, 'cutting with', 'middle') + S(580, 330, 'heart-shaped leaves', 'middle') + S(210, 440, 'white roots', 'middle') + AR(260, 450, 346, 468, INK, 3) + S(400, 570, 'a clear bottle on a windowsill')
put(U, 'spot.4', b, 'A money plant cutting in water')

# ---- clouds with flat bases over a paddy field
U = 'sci.states.evaporation-and-condensation.L5'
b = f'<rect x="0" y="0" width="800" height="600" fill="#bfe3f7"/>' + f'<rect x="0" y="400" width="800" height="200" fill="#8fcf5a"/>' + L([(0, 400), (800, 400)], INK, 4)
for k in range(8): b += L([(0, 440 + k * 22), (800, 440 + k * 22)], '#5fae4a', 5)
def cloud(x, w, h):
    base = 250
    b = f'<path d="M{x - w / 2},{base} a{w * .16},{h * .45} 0 0 1 {w * .12},{-h * .5} a{w * .2},{h * .6} 0 0 1 {w * .3},{-h * .35} a{w * .2},{h * .65} 0 0 1 {w * .38},{h * .15} a{w * .12},{h * .4} 0 0 1 {w * .2},{h * .7} Z" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return b
for x, w, h in ((150, 190, 100), (400, 240, 130), (650, 200, 110)): b += cloud(x, w, h)
b += L([(30, 250), (770, 250)], INK, 3, '10 8') + S(400, 300, 'all the flat bases at the same height') + S(400, 560, 'clouds over a paddy field')
put(U, 'spot.5', b, 'Clouds with flat bases')

# ---- paper strip with a ruler and a blue patch
U = 'sci.water.rainwater-harvesting.L3'
b = R(60, 280, 680, 90, '#fbf7ea', 4) + R(60, 220, 680, 56, '#f0d27a', 4)
for k in range(0, 69): b += L([(60 + k * 10, 276), (60 + k * 10, 276 - (28 if k % 10 == 0 else 14 if k % 5 == 0 else 8))], INK, 2.5)
b += R(60, 296, 60, 58, '#6fb8ea', 6, 3) + S(90, 400, 'blue patch', 'middle') + AR(90, 384, 90, 360, INK, 3)
b += S(400, 180, 'ruler along the edge') + AR(400, 190, 400, 214, INK, 3) + S(400, 470, 'a long paper strip') + S(400, 520, 'the blue patch is at one end')
put(U, 'setup.a5.0', b, 'A paper strip with a ruler')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

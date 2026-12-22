"""Code-drawn everyday objects and set-ups (batch h541): 'Spot it around you' and set-up step pictures.
python3 app/build/drawings_py/map_h541.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import T, pts, thickline, arrowl, INK, RED, ORG, YEL, PURPLE, BLUE
from insects_l3 import wrap

W, CREAM, GREY, STEEL, GREEN, BROWN = '#ffffff', '#fff6e0', '#b9b4a6', '#c7ced6', '#5fae4a', '#a0693a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, fill, rx=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def poly(ps, fill, sw=4): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def path(d, fill='none', sw=4, extra=''):
    col = INK
    if 'stroke="' in extra: col = extra.split('stroke="')[1].split('"')[0]; extra = extra.replace(f'stroke="{col}"', '')
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def ttl(s): return T(400, 40, s, 't')
def drop(x, y, s=1, col='#9bd3f2'):
    return f'<path d="M{x},{y - 16 * s} C{x + 10 * s},{y - 2 * s} {x + 10 * s},{y + 10 * s} {x},{y + 10 * s} C{x - 10 * s},{y + 10 * s} {x - 10 * s},{y - 2 * s} {x},{y - 16 * s}Z" fill="{col}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
def sun(x, y, r=34):
    rays = ''.join(f'<line x1="{x + math.cos(a) * (r + 8):.0f}" y1="{y + math.sin(a) * (r + 8):.0f}" x2="{x + math.cos(a) * (r + 24):.0f}" y2="{y + math.sin(a) * (r + 24):.0f}" stroke="#f2a516" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 5 for k in range(10)])
    return rays + circ(x, y, r, '#ffd84a')
def cloud(x, y, s=1, col='#e4e8ee'):
    return (f'<g transform="translate({x} {y}) scale({s})">' + circ(-30, 6, 26, col) + circ(8, -8, 34, col) + circ(44, 8, 24, col) + rect(-30, 10, 74, 20, col, 0, 0) + path('M-30,32 L44,32', 'none', 4) + '</g>')

# ---- cotton wool under a lens
U = 'sci.plants.inside-plants.L4'
b = ''
r_ = random.Random(2)
for cx, cy, rr in [(150, 360, 40), (195, 335, 44), (240, 365, 38), (185, 385, 40), (215, 395, 30)]: b += circ(cx, cy, rr, '#fbfbfb', 3)
for _ in range(14):
    x, y = 140 + r_.random() * 120, 320 + r_.random() * 100; b += path(f'M{x:.0f},{y:.0f} q{r_.uniform(-18, 18):.0f},{r_.uniform(-14, 6):.0f} {r_.uniform(-26, 26):.0f},{r_.uniform(-10, 10):.0f}', 'none', 2, 'stroke="#c9ccd2"')
b += T(200, 465, 'cotton wool') + T(200, 495, 'teased out', 's')
b += '<defs><clipPath id="lens"><circle cx="575" cy="290" r="150"/></clipPath></defs><g clip-path="url(#lens)"><rect x="420" y="140" width="310" height="300" fill="#f4f1ea"/>'
for i in range(16):
    y0 = 150 + i * 19; b += path(f'M410,{y0} C480,{y0 - 60 + r_.randint(0, 40)} 540,{y0 + 70 - r_.randint(0, 40)} 600,{y0 + r_.randint(-30, 30)} S700,{y0 + 40} 740,{y0 - 30}', 'none', 5 if i % 3 else 7, 'stroke="#ffffff" stroke-opacity=".95"') + path(f'M410,{y0 + 4} C480,{y0 - 56} 540,{y0 + 74} 600,{y0 + 4} S700,{y0 + 44} 740,{y0 - 26}', 'none', 1.5, 'stroke="#9aa0ab"')
b += '</g>' + circ(575, 290, 150, 'none', 8) + thickline([(680, 400), (740, 475)], '#8a5a2b', 22) + thickline([(680, 400), (740, 475)], '#c98f4a', 10)
b += T(575, 520, 'through the lens: a tangle of fibres', 's')
put(U, 'setup.a4.1', b + ttl('Cotton wool, held up to a lens'))

# ---- banana and orange, peeled
U = 'sci.plants.inside-plants.L5'
b = path('M110,430 C90,300 160,190 250,150 C290,135 310,150 300,175 C250,230 230,320 250,430 C220,455 140,455 110,430Z', '#f7e27a', 4)
for dx in (150, 180, 210, 235): b += path(f'M{dx - 20},{425} C{dx - 40},{330} {dx - 5},{230} {dx + 55},{170}', 'none', 2, 'stroke="#d8c25a"')
for dx in (-8, 0, 8): b += path(f'M{160 + dx},{428} C{130 + dx},{440} {120 + dx},{470} {105 + dx},{490}', 'none', 3, 'stroke="#e9d68a"')
b += path('M300,165 C335,120 360,115 372,140 C355,150 330,175 300,175Z', '#a39a4a', 3)
b += T(200, 535, 'banana: thin strings') + T(200, 566, 'run along its length', 's')
b += circ(580, 330, 125, '#f7a84a', 5)
for k in range(10):
    a = k * math.pi / 5
    b += path(f'M580,330 L{580 + 120 * math.cos(a):.0f},{330 + 120 * math.sin(a):.0f}', 'none', 4, 'stroke="#fff3d8"')
    for j in (.35, .7): b += path(f'M{580 + 120 * j * math.cos(a):.0f},{330 + 120 * j * math.sin(a):.0f} L{580 + 120 * (j + .1) * math.cos(a + .1):.0f},{330 + 120 * (j + .1) * math.sin(a + .1):.0f}', 'none', 2, 'stroke="#f2ca90"')
b += circ(580, 330, 14, '#fff3d8', 3)
b += T(580, 535, 'orange: strings run') + T(580, 566, 'from the middle outwards', 's')
put(U, 'spot.0', b + ttl('Strings inside fruit'))

# ---- lifted brick and pale grass
U = 'sci.plants.photosynthesis.L3'
b = rect(30, 300, 740, 260, '#8a6a45', 0, 4) + rect(30, 300, 740, 36, '#6a4f33', 0, 0)
b += path('M30,300 L770,300', 'none', 4)
def blades(x0, x1, y, col, hmin, hmax, seed):
    rr = random.Random(seed); s = ''
    for x in range(x0, x1, 10): s += path(f'M{x},{y} q{rr.randint(-6, 6)},{-rr.randint(hmin, hmax) // 2} {rr.randint(-8, 8)},{-rr.randint(hmin, hmax)}', 'none', 4, f'stroke="{col}"')
    return s
b += rect(280, 295, 240, 14, '#e8dc8a', 0, 0) + blades(280, 520, 300, '#d9cc72', 28, 55, 3)
b += blades(30, 270, 300, GREEN, 40, 80, 1) + blades(530, 770, 300, GREEN, 40, 80, 2)
b += poly([(250, 150), (500, 100), (540, 175), (290, 225)], '#c9573b', 4) + poly([(290, 225), (540, 175), (540, 215), (290, 268)], '#a8452e', 4) + poly([(250, 150), (290, 225), (290, 268), (250, 195)], '#b24c33', 4)
b += T(410, 380, 'pale, yellow patch', 't') + arrowl([(410, 345), (410, 312)], INK, 4)
b += T(150, 220, 'green grass', 's') + T(640, 150, 'a brick, lifted', 's')
put(U, 'spot.2', b + ttl('Under the brick'))

# ---- notes page with a star
U = 'sci.plants.plant-senses.L4'
b = rect(180, 80, 440, 480, W, 12) 
for i, y in enumerate(range(150, 540, 48)):
    b += path(f'M215,{y} L585,{y}', 'none', 2.5, 'stroke="#9bb7d4"')
    if i < 7: b += path(f'M240,{y - 8} q30,-14 60,0 t60,0 t60,0 t{60 + (i % 3) * 20},0', 'none', 4, 'stroke="#4b5a8a"')
b += path('M215,80 L215,560', 'none', 2.5, 'stroke="#e8593b"')
cx, cy = 215, 342; star = [(cx + (28 if k % 2 == 0 else 12) * math.sin(k * math.pi / 5), cy - (28 if k % 2 == 0 else 12) * math.cos(k * math.pi / 5)) for k in range(10)]
b += poly(star, YEL, 4)
b += T(400, 590, 'a star beside the most surprising answer', 's')
put(U, 'setup.a3.2', b + ttl('Notes, with one star'))

# ---- ruler and paper strip at 11.5 cm
U = 'sci.states.expanding-when-hot.L4'
x0, sc = 50, 44
b = rect(x0 - 30, 330, 16 * sc + 60, 80, '#f2d36b', 6)
for i in range(0, 161):
    x = x0 + i * sc / 10; h = 36 if i % 10 == 0 else 24 if i % 5 == 0 else 14
    b += f'<line x1="{x:.1f}" y1="330" x2="{x:.1f}" y2="{330 + h}" stroke="{INK}" stroke-width="2"/>'
for k in range(0, 17): b += T(x0 + k * sc, 392, str(k), 's')
b += T(x0 + 8 * sc, 436, 'centimetres', 's')
b += rect(x0, 262, 12 * sc, 54, W, 4)
b += f'<line x1="{x0 + 11.5 * sc}" y1="236" x2="{x0 + 11.5 * sc}" y2="316" stroke="{RED}" stroke-width="5"/>'
b += T(x0 + 11.5 * sc, 215, '11.5 cm', 't') + T(x0 + 150, 296, 'paper strip, left end at 0', 's')
b += poly([(430, 520), (700, 480), (706, 500), (436, 540)], YEL, 4) + poly([(700, 480), (730, 488), (712, 510), (706, 500)], '#e9a8a0', 4) + poly([(430, 520), (410, 531), (420, 540), (436, 540)], '#444', 3)
b += T(300, 580, 'pencil: mark the line at 11.5', 's')
put(U, 'setup.a3.0', b + ttl('Measure and mark 11.5 cm'))

# ---- steel tumbler of ice water with drops outside
U = 'sci.weather.clouds-and-rain.L3'
b = poly([(260, 190), (540, 190), (505, 520), (295, 520)], STEEL, 5) + ell(400, 190, 140, 22, '#e9eef3', 5) + ell(400, 192, 122, 15, '#bfe3f5', 3)
for x, y, r in [(350, 190, 20), (410, 186, 22), (455, 192, 18)]: b += f'<rect x="{x - r}" y="{y - r * .7:.0f}" width="{2 * r}" height="{r * 1.2:.0f}" rx="5" fill="#eaf6fb" stroke="{INK}" stroke-width="3" transform="rotate({(x % 7) * 4 - 10} {x} {y})"/>'
b += path('M285,215 L300,490', 'none', 6, 'stroke="#eef2f6" stroke-opacity=".8"')
rr = random.Random(4)
for _ in range(34):
    y = rr.uniform(250, 500); half = 140 - (y - 190) / 330 * 35
    x = 400 + rr.uniform(-.7, .7) * half; b += drop(x, y, rr.uniform(.45, .8))
b += ell(400, 548, 190, 14, '#dcc9a0', 3).replace('stroke-width="3"', 'stroke-width="0"') + path('M215,548 L585,548', 'none', 3)
b += T(680, 340, 'drops on', 's') + T(680, 368, 'the outside', 's') + arrowl([(630, 345), (530, 345)], INK, 4)
b += T(150, 150, 'ice water', 's') + arrowl([(190, 165), (270, 195)], INK, 4)
put(U, 'setup.p1.1', b + ttl('A cold steel tumbler'))

# ---- AC pipe with a drop
U = 'sci.states.evaporation-and-condensation.L3'
b = rect(0, 70, 800, 530, '#e8c9a8', 0, 0)
for y in range(100, 600, 46):
    b += f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="#cfa982" stroke-width="3"/>'
    for x in range(-(46 if (y // 46) % 2 else 0), 800, 92): b += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 46}" stroke="#cfa982" stroke-width="3"/>'
b += rect(150, 110, 500, 150, '#f4f4f0', 14) + rect(180, 215, 440, 20, '#dcdcd6', 6)
for i in range(7): b += f'<line x1="{200 + i * 62}" y1="150" x2="{200 + i * 62}" y2="195" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
b += circ(590, 150, 6, '#6dd16d', 3)
b += path('M520,260 L520,330 C520,360 560,360 560,390 L560,430', 'none', 14, 'stroke="#1f2440"') + path('M520,260 L520,330 C520,360 560,360 560,390 L560,430', 'none', 9, 'stroke="#ffffff"')
b += drop(560, 480, 1.2) + f'<g opacity=".7">' + ell(560, 570, 40, 9, '#bfe3f5', 3) + '</g>'
b += T(210, 330, 'AC unit, on the wall', 's') + T(640, 440, 'thin pipe', 's') + T(670, 490, 'a drop falls', 's')
put(U, 'spot.7', b + ttl('Water from the AC pipe'))

# ---- freezer wall with frost and an ice tray
U = 'sci.sky.life-beyond-earth.L3'
b = rect(60, 80, 680, 480, '#e6f2f8', 12)
rr = random.Random(6)
for _ in range(60):
    x, y = rr.uniform(90, 710), rr.uniform(110, 300)
    b += poly([(x + rr.uniform(-26, 26) * math.cos(a) * (1 if k % 2 else .5), y + rr.uniform(-26, 26) * math.sin(a)) for k, a in enumerate([j * math.pi / 4 for j in range(8)])], W, 2.5).replace(f'stroke="{INK}"', 'stroke="#b6d3e3"')
b += rect(60, 380, 680, 22, '#b9c6cf', 0, 4) + rect(60, 402, 680, 14, '#9aa8b1', 0, 0)
b += rect(190, 318, 420, 62, '#8fd0ee', 8)
for i in range(8): b += rect(204 + i * 50, 326, 42, 44, '#d9f0fa', 6, 3)
b += T(400, 470, 'ice tray on the shelf', 's') + T(400, 150, 'white frost on the wall', 't') + T(400, 520, 'a freezer, seen from inside', 's')
put(U, 'spot.1', b + ttl('Frost in the freezer'))

# ---- bottle with a tight clear sleeve
U = 'sci.chemistry.polymers.L4'
b = path('M360,150 L440,150 L440,190 C440,230 490,240 490,300 L490,520 C490,545 470,555 440,555 L360,555 C330,555 310,545 310,520 L310,300 C310,240 360,230 360,190Z', '#d8eef8', 5)
b += rect(355, 118, 90, 34, '#e8593b', 6) 
b += path('M320,285 L480,285 L480,470 L320,470Z', '#ffffff', 3, 'fill-opacity=".35"')
b += rect(332, 320, 136, 100, '#f6c744', 4) + circ(400, 370, 24, '#e8593b', 4) + path('M345,335 L380,335 M420,335 L455,335 M345,405 L455,405', 'none', 4)
b += path('M313,285 L487,285', 'none', 3, 'stroke="#8bb5cc"') + path('M313,470 L487,470', 'none', 3, 'stroke="#8bb5cc"')
b += path('M334,300 L334,455', 'none', 5, 'stroke="#ffffff" stroke-opacity=".9"')
b += T(640, 290, 'clear plastic sleeve,', 's') + T(640, 318, 'tight around the bottle', 's') + arrowl([(540, 330), (492, 345)], INK, 4)
b += T(640, 400, 'the label is printed', 's') + T(640, 428, 'on the sleeve', 's') + arrowl([(540, 395), (472, 385)], INK, 4)
b += T(150, 140, 'cap', 's') + arrowl([(190, 140), (350, 135)], INK, 4)
put(U, 'spot.3', b + ttl('A bottle in a sleeve'))

# ---- lift panel with raised Braille
U = 'sci.community.caring-for-others.L2'
b = rect(250, 70, 300, 510, '#c7ced6', 16)
dots = {1: (1,), 2: (1, 2), 3: (1, 4), 4: (1, 4, 5), 5: (1, 5)}
pos = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (1, 0), 5: (1, 1), 6: (1, 2)}
for i, n in enumerate((5, 4, 3, 2, 1)):
    y = 130 + i * 90
    b += circ(340, y, 32, '#eef0f2', 5) + T(340, y + 11, str(n), 't')
    for d in range(1, 7):
        cx, cy = 430 + pos[d][0] * 26, y - 24 + pos[d][1] * 24
        b += circ(cx, cy, 7 if d in dots[n] else 3, '#6b7480' if d in dots[n] else '#b0b8c0', 2.5 if d in dots[n] else 0)
b += T(650, 250, 'raised dots,', 's') + T(650, 278, 'read by touch', 's') + arrowl([(590, 262), (500, 285)], INK, 4)
b += T(150, 250, 'buttons', 's') + arrowl([(180, 262), (298, 292)], INK, 4)
put(U, 'spot.2', b + ttl('Braille in the lift'))

# ---- washing line, bright and cloudy
def shirt(x, y, col):
    return poly([(x - 14, y), (x - 38, y + 16), (x - 30, y + 36), (x - 20, y + 28), (x - 20, y + 80), (x + 20, y + 80), (x + 20, y + 28), (x + 30, y + 36), (x + 38, y + 16), (x + 14, y), (x, y + 8)], col, 3.5)
def towel(x, y, col): return rect(x - 26, y, 52, 90, col, 2, 3.5) + ''.join(f'<line x1="{x - 26}" y1="{y + 78 - j * 7}" x2="{x + 26}" y2="{y + 78 - j * 7}" stroke="{INK}" stroke-width="1.8"/>' for j in range(0, 2))
def line(x0, x1, y, items):
    s = rect(x0 - 6, y - 10, 12, 320 - y + 120, '#8a6a45', 2, 4) + rect(x1 - 6, y - 10, 12, 320 - y + 120, '#8a6a45', 2, 4) + path(f'M{x0},{y} Q{(x0 + x1) // 2},{y + 14} {x1},{y}', 'none', 3)
    for x, f, c in items: s += f(x, y + 6, c) + rect(x - 4, y - 6, 8, 18, '#e8593b', 2, 2.5)
    return s
U = 'sci.basic-needs.basic-needs.L3'
b = rect(0, 60, 800, 300, '#bfe3f5', 0, 0) + sun(690, 140, 40) + rect(0, 360, 800, 240, '#d9cdb4', 0, 0) + path('M0,360 L800,360', 'none', 4)
b += line(80, 720, 200, [(170, shirt, '#4aa3df'), (280, towel, '#f28c28'), (390, shirt, '#e8593b'), (500, towel, '#8a4fb3'), (610, shirt, '#5fae4a')])
b += rect(0, 480, 800, 20, '#8a6a45', 0, 4) + T(400, 550, 'cloths drying on a sunny balcony', 's')
put(U, 'spot.4', b + ttl('Washing on the line'))
U = 'sci.weather.climate-change.L5'
b = rect(20, 70, 375, 470, '#bfe3f5', 10) + rect(405, 70, 375, 470, '#c9cdd4', 10) + sun(330, 150, 32) + cloud(560, 140, 1.4, '#eef0f3') + cloud(690, 190, 1, '#e4e8ee')
b += line(55, 360, 260, [(130, shirt, '#4aa3df'), (210, towel, '#f28c28'), (290, shirt, '#e8593b')]).replace(f'height="{320 - 260 + 120}"', 'height="120"')
b += line(440, 745, 260, [(515, shirt, '#4aa3df'), (595, towel, '#f28c28'), (675, shirt, '#e8593b')]).replace(f'height="{320 - 260 + 120}"', 'height="120"')
b += T(207, 510, 'bright day', 't') + T(592, 510, 'cloudy day', 't') + T(400, 580, 'the same kind of cloths on a line', 's')
put(U, 'spot.3', b + ttl('Washing line, two days'))

# ---- iron gate with a paint chip and rust
U = 'sci.changes.chemical-reactions.L5'
b = rect(100, 120, 600, 400, '#dfe6d6', 0, 0)
b += rect(110, 150, 580, 18, '#2f6b4a', 3) + rect(110, 470, 580, 18, '#2f6b4a', 3)
for x in range(140, 690, 56): b += rect(x, 150, 16, 338, '#2f6b4a', 3)
b += path('M200,150 q8,-26 16,0 M312,150 q8,-26 16,0', 'none', 4)
rr = random.Random(8)
cx, cy = 420, 330
blob = [(cx + (72 + rr.uniform(-14, 16)) * math.cos(a), cy + (58 + rr.uniform(-12, 14)) * math.sin(a)) for a in [k * math.pi / 8 for k in range(16)]]
b += poly(blob, '#c1632b', 3)
b += f'<defs><clipPath id="rc"><polygon points="{pts(blob)}"/></clipPath></defs><g clip-path="url(#rc)">' + ''.join(circ(cx + rr.uniform(-62, 62), cy + rr.uniform(-48, 48), rr.uniform(4, 10), rr.choice(['#9a4a1f', '#d9873f', '#b0521f']), 0) for _ in range(30)) + '</g>'
b += poly(blob, 'none', 3) + poly([(cx - 10, cy - 8), (cx + 8, cy - 14), (cx + 16, cy + 2), (cx + 2, cy + 14), (cx - 12, cy + 6)], '#8a8f94', 3)
b += T(610, 130, 'paint chipped off', 's') + T(400, 565, 'brown rust around the chip', 's') + arrowl([(560, 140), (452, 300)], INK, 4)
put(U, 'spot.2', b + ttl('Rust on an iron gate'))

# ---- door frame with pencil heights
U = 'sci.body.growing.L2'
b = rect(250, 70, 40, 470, '#c9a36a', 0) + rect(510, 70, 40, 470, '#c9a36a', 0) + rect(250, 70, 300, 30, '#c9a36a', 0)
b += rect(290, 100, 220, 440, '#7f95a8', 0, 4) + rect(200, 540, 400, 12, '#8a6a45', 0, 4)
for i, (y, nm) in enumerate([(500, 'Asha, 6'), (455, 'Asha, 7'), (415, 'Asha, 8'), (370, 'Asha, 9')]):
    b += f'<line x1="250" y1="{y}" x2="290" y2="{y}" stroke="{INK}" stroke-width="4"/>' + T(205, y + 8, nm, 's', 'end')
    b += f'<line x1="510" y1="{y - 20}" x2="550" y2="{y - 20}" stroke="#4a6a3a" stroke-width="4"/>' + T(595, y - 12, 'Ravi, ' + str(6 + i), 's', 'start')
b += T(400, 40 + 0, 'Heights marked on the door frame', 't').replace('y="40"', 'y="40"')
b += T(400, 585, 'a pencil line and a name beside each one', 's')
put(U, 'spot.1', b)

# ---- railway tracks meeting far away
U = 'sci.what-is-real.perception-and-reality.L4'
vx, vy = 400, 250
b = rect(0, 70, 800, vy - 70, '#bfe3f5', 0, 0) + rect(0, vy, 800, 350, '#cdb98f', 0, 0) + path(f'M0,{vy} L800,{vy}', 'none', 3)
b += poly([(230, 590), (355, 590), (vx - 2, vy), (vx + 2, vy)], '#a98d62', 0).replace('stroke-width="0"', 'stroke-width="0"') + poly([(445, 590), (570, 590), (vx + 2, vy), (vx - 2, vy)], '#a98d62', 0)
for k in range(11):
    t = (k / 10) ** 2; y = vy + 6 + t * (590 - vy - 6); w = 2 + t * 170
    b += f'<line x1="{vx - w - 8 * t * 1.3:.1f}" y1="{y:.1f}" x2="{vx + w + 8 * t * 1.3:.1f}" y2="{y:.1f}" stroke="#6a4f33" stroke-width="{3 + t * 12:.1f}" stroke-linecap="round"/>'
b += thickline([(230, 590), (vx - 3, vy)], '#5b6470', 8) + thickline([(570, 590), (vx + 3, vy)], '#5b6470', 8)
b += thickline([(250, 590), (vx - 2, vy + 2)], '#d6dbe1', 3) + thickline([(550, 590), (vx + 2, vy + 2)], '#d6dbe1', 3)
b += T(400, 215, 'they seem to meet here', 's') + arrowl([(400, 224), (400, 244)], INK, 4)
b += rect(50, 535, 700, 50, CREAM, 8, 3) + T(400, 568, 'The rails stay the same distance apart all the way', 's')
put(U, 'spot.1', b + ttl('Railway tracks'))

# ---- phone chat
U = 'sci.what-is-real.other-minds.L4'
b = rect(250, 70, 300, 500, '#2f3552', 36, 5) + rect(268, 120, 264, 400, '#f4f7fb', 8, 3) + rect(360, 85, 80, 12, '#14182e', 6, 0)
b += rect(284, 150, 190, 54, '#e3e7ee', 16, 3) + T(380, 183, 'Hello!', 's')
b += rect(310, 232, 208, 56, '#bfe3f5', 16, 3) + T(414, 266, 'I am happy to help', 's').replace('s"', 's"')
b += rect(284, 460, 190, 40, W, 20, 3) + T(380, 487, 'Type here', 's') + circ(500, 480, 17, BLUE, 3) + poly([(493, 470), (511, 480), (493, 490)], W, 2.5)
b += T(660, 240, 'a chat box', 's') + T(660, 268, 'on a phone', 's') + arrowl([(610, 262), (545, 262)], INK, 4)
put(U, 'spot.4', b + ttl('A chat on a phone'))

# ---- puffed crisp packet beside a bus window
U = 'sci.air.air-around-us.L5'
b = rect(60, 100, 680, 440, '#8aa0b4', 24) + rect(100, 140, 600, 360, '#bfe3f5', 12)
b += poly([(100, 440), (230, 330), (330, 400), (470, 290), (700, 430), (700, 500), (100, 500)], '#7fb06a', 3) + poly([(330, 400), (470, 290), (560, 360), (440, 500), (330, 500)], '#6aa05a', 0)
b += path('M100,440 L230,330 L330,400 L470,290 L700,430', 'none', 3) + sun(620, 210, 24)
b += path('M260,380 C240,330 270,270 350,270 L470,270 C560,270 580,330 560,390 L560,470 C580,520 540,540 480,530 L340,530 C270,540 240,520 260,470Z', '#e8593b', 5)
b += path('M268,300 C300,282 330,280 350,278 L470,278 M268,500 C300,520 330,526 350,526', 'none', 3, 'stroke="#fff6e0" stroke-opacity=".7"')
for x in range(275, 556, 14): b += f'<line x1="{x}" y1="{268 + abs(x - 410) * .02:.0f}" x2="{x}" y2="{250 + abs(x - 410) * .02:.0f}" stroke="{INK}" stroke-width="3"/>'
b += path('M275,262 C320,252 500,252 548,262', 'none', 4)
b += rect(250, 380, 320, 24, '#f6c744', 0, 3).replace('<rect', '<rect', 1) + rect(250, 420, 320, 12, '#fff6e0', 0, 3)
b += rect(60, 538, 680, 46, '#6b7480', 10, 4) + T(400, 569, 'a sealed packet, puffed up beside a window', 's')
put(U, 'spot.0', b + ttl('A packet that puffed up'))

# ---- colocasia leaf with silver drops
def leaf_drops(cx, cy, n, seed, rmin, rmax, rx, ry):
    rr = random.Random(seed); s = ''
    for _ in range(n):
        a, d = rr.random() * 6.283, rr.random() ** .6; x, y = cx + rx * d * math.cos(a), cy + ry * d * math.sin(a); r = rr.uniform(rmin, rmax)
        s += circ(f'{x:.0f}', f'{y:.0f}', f'{r:.0f}', '#e8f3f8', 2.5) + f'<circle cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" r="{max(1.5, r * .28):.1f}" fill="#ffffff"/>'
    return s
U = 'sci.chemistry.bonds.L5'
leaf = 'M400,330 C260,330 170,260 190,170 C250,190 330,150 400,100 C470,150 550,190 610,170 C630,260 540,330 400,330Z'
leaf = 'M400,150 C330,90 200,120 170,230 C150,330 280,440 400,430 C520,440 650,330 630,230 C600,120 470,90 400,150Z'
b = path(leaf, '#4f9a45', 5)
for a in range(-5, 6):
    ang = math.radians(90 + a * 26); b += path(f'M400,270 L{400 + 210 * math.cos(ang):.0f},{270 + 150 * math.sin(ang) * -1 + 0:.0f}', 'none', 3, 'stroke="#7fc16f"') if abs(a) < 5 else ''
b += path('M400,270 L400,440 C400,500 410,540 420,580', 'none', 9, 'stroke="#3f7a38"') + circ(400, 270, 10, '#3f7a38', 3)
b += leaf_drops(400, 270, 22, 3, 5, 15, 170, 110)
b += T(660, 130, 'silver round drops', 's') + arrowl([(640, 145), (560, 230)], INK, 4) + T(400, 590, 'a colocasia leaf, after rain', 's')
put(U, 'spot.1', b + ttl('Rain on a leaf'))

# ---- dew-covered leaf close-up
U = 'sci.plants.water-transport.L3'
leaf = 'M120,330 C200,120 500,90 700,310 C500,520 220,540 120,330Z'
b = path(leaf, '#58a64a', 5) + path('M110,330 L690,310', 'none', 8, 'stroke="#3f7a38"')
for k in range(7):
    x = 190 + k * 70; b += path(f'M{x},{326 - k * 2} L{x + 70},{150 + abs(k - 3) * 6 + 30 * (k > 3)}', 'none', 3, 'stroke="#7fc16f"') + path(f'M{x},{326 - k * 2} L{x + 70},{500 - abs(k - 3) * 8 - 30 * (k > 3)}', 'none', 3, 'stroke="#7fc16f"')
b += leaf_drops(420, 320, 130, 5, 3, 8, 250, 160)
b += T(400, 580, 'tiny dew drops all over the leaf', 's')
put(U, 'setup.a6.2', b + ttl('A leaf covered with dew'))

# ---- beetroot juice and cubes on a chopping board
U = 'sci.what-is-life.inside-a-cell.L4'
b = rect(90, 120, 620, 400, '#d9a766', 22) + rect(110, 140, 580, 360, '#e4b97b', 14, 3) + circ(140, 160, 9, '#b98544', 3)
b += path('M200,420 C180,320 260,250 340,270 C420,200 520,240 520,320 C600,330 620,420 540,450 C470,490 360,470 300,460 C250,470 210,450 200,420Z', '#b0214d', 3, 'fill-opacity=".8"')
for (x, y) in [(280, 330), (350, 360), (430, 320), (330, 300), (410, 400), (500, 380)]:
    b += poly([(x - 26, y), (x, y - 14), (x + 26, y), (x, y + 14)], '#d4385f', 3.5) + poly([(x - 26, y), (x, y + 14), (x, y + 44), (x - 26, y + 30)], '#8a1d40', 3.5) + poly([(x + 26, y), (x, y + 14), (x, y + 44), (x + 26, y + 30)], '#a8284f', 3.5)
b += T(400, 580, 'red juice and cubes of beetroot', 's')
put(U, 'spot.0', b + ttl('Beetroot on a board'))

# ---- line graph, four points near one half
U = 'sci.the-very-small.quantum.L5'
x0, y0, wd, ht = 150, 500, 560, 340
def gy(v): return y0 - v * ht
b = path(f'M{x0},{y0} L{x0 + wd},{y0} M{x0},{y0} L{x0},{gy(1) - 10}', 'none', 4)
for v, lab in ((0, '0'), (.5, 'one half'), (1, '1')):
    b += f'<line x1="{x0 - 8}" y1="{gy(v)}" x2="{x0}" y2="{gy(v)}" stroke="{INK}" stroke-width="3"/>' + T(x0 - 14, gy(v) + 7, lab, 's', 'end')
b += path(f'M{x0},{gy(.5)} L{x0 + wd},{gy(.5)}', 'none', 3, f'stroke="{RED}" stroke-dasharray="10 8"')
vals = [.25, .60, .44, .52]; xs = [x0 + 80 + i * 150 for i in range(4)]
b += thickline([(x, gy(v)) for x, v in zip(xs, vals)], BLUE, 4)
for x, v in zip(xs, vals): b += circ(x, gy(v), 11, YEL, 4)
for i, x in enumerate(xs): b += T(x, y0 + 32, str(i + 1), 's')
b += T(x0 + wd / 2, y0 + 70, 'tries, one after another', 's')
b += T(400, 570 + 20, 'the points settle close to one half', 's') if False else ''
put(U, 'setup.a2.2', b + ttl('Drifting close to one half'))

# ---- foil wall between two sheets of cardboard
U = 'sci.the-very-small.inside-the-atom.L4'
b = rect(60, 470, 680, 30, '#c9a36a', 0, 4)
b += poly([(250, 470), (290, 470), (290, 190), (250, 190)], '#c9a36a', 4) + poly([(290, 470), (305, 470), (305, 190), (290, 190)], '#dfe3e8', 4) + poly([(305, 470), (345, 470), (345, 190), (305, 190)], '#c9a36a', 4)
b += T(235, 250, 'cardboard', 's', 'end') + arrowl([(240, 262), (252, 290)], INK, 4) + T(365, 250, 'cardboard', 's', 'start') + arrowl([(360, 262), (343, 290)], INK, 4)
b += T(298, 150, 'foil', 's') + arrowl([(298, 162), (298, 186)], INK, 4) + T(298, 530, 'seen from the side', 's')
b += poly([(500, 470), (700, 470), (700, 200), (500, 200)], '#c9a36a', 4) + T(600, 165, 'from the front: cardboard', 's')
b += arrowl([(120, 330), (240, 330)], RED, 6) + circ(100, 330, 14, '#f6c744', 3) + T(110, 380, 'throw from here', 's') + T(600, 530, 'the same wall, face on', 's')
put(U, 'setup.ch1.2', b + ttl('A foil wall in a sandwich'))

# ---- rooftop with solar panels and a water tank
U = 'sci.sky.sun-moon-stars.L3'
b = rect(0, 70, 800, 330, '#bfe3f5', 0, 0) + sun(120, 150, 36)
for x, w, h, c in [(20, 100, 120, '#e8a07a'), (130, 80, 160, '#d98c7a'), (620, 90, 150, '#f0c27b'), (720, 90, 110, '#e9b58f')]:
    b += rect(x, 400 - h, w, h, c, 0, 3) + ''.join(rect(x + 16 + (j % 2) * 34, 400 - h + 20 + (j // 2) * 36, 20, 22, '#6b8db0', 2, 2.5) for j in range(min(6, int(w // 30) * 2)))
b += rect(0, 400, 800, 190, '#d4cdbf', 0, 0) + rect(0, 400, 800, 28, '#b9b4a6', 0, 4) + rect(0, 560, 800, 30, '#9c9788', 0, 0)
b += path('M0,400 L800,400', 'none', 4)
for x in (470,): pass
b += rect(60, 340, 160, 60, '#8a8f94', 4, 4) if False else ''
# water tank on a stand
b += rect(480, 330, 14, 70, '#7a7f84', 0, 3) + rect(560, 330, 14, 70, '#7a7f84', 0, 3) + rect(470, 320, 114, 14, '#7a7f84', 3, 3)
b += rect(485, 190, 84, 130, '#2f3a4a', 12) + ell(527, 190, 42, 12, '#3f4c5f', 3) + rect(505, 170, 44, 22, '#2f3a4a', 6) + path('M492,215 L492,300', 'none', 5, 'stroke="#5b6b82"')
b += T(527, 150, 'water tank', 's')
# solar panels tilted
for i in range(2):
    x = 90 + i * 190
    b += poly([(x, 470), (x + 160, 470), (x + 190, 420), (x + 30, 420)], '#2f4f86', 4) + ''.join(f'<line x1="{x + 40 * k + 8 * (1 - k / 4)}" y1="470" x2="{x + 40 * k + 30 * (1 - 0) - 0}" y2="420" stroke="#7fa5da" stroke-width="2.5"/>' for k in range(1, 4)) + f'<line x1="{x + 15}" y1="445" x2="{x + 175}" y2="445" stroke="#7fa5da" stroke-width="2.5"/>'
    b += path(f'M{x + 30},470 L{x + 20},500 M{x + 140},470 L{x + 150},500', 'none', 5, 'stroke="#6b7480"')
b += T(225, 395, 'solar panels', 's') + T(400, 585, 'a flat rooftop in a town', 's')
put(U, 'spot.4', b + ttl('Panels and a tank on a roof'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

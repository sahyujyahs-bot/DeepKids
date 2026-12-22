"""Code-drawn setups and 'spot it' pictures (batch h607): single objects, simple tools, tables and plans.
python3 app/build/drawings_py/map_h607.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

out = {}
W, CREAM, RED, ORG, YEL, BLUE, GREEN, BROWN, GREY, PINK = '#ffffff', '#fff6e0', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#8cc56a', '#a0693a', '#cfcabd', '#f08ab0'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def Tx(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return Tx(400, 44, s, 't')
def R(x, y, w, h, f, rx=0, ex=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {ex}/>'
def C(x, y, r, f, ex=''): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" {ex}/>'
def E(x, y, rx, ry, f, rot=0, ex=''): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})" {ex}/>'
def P(ps, f, ex=''): return f'<polygon class="o" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" {ex}/>'
def Ln(x1, y1, x2, y2, w=4, col=INK, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def Pa(d, f='none', w=4, col=INK, dash=None, ex=''):
    return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + f' {ex}/>'
def Ar(x1, y1, x2, y2, w=5, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + w
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return Ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), w, col) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def squig(x, y, w, n=1, gap=14):  # grey scribble lines standing for writing
    return ''.join(Ln(x, y + i * gap, x + w * (1 if i < n - 1 else .6), y + i * gap, 4, '#9a96a8') for i in range(n))

# ---------- forces: direction and size, g1.2: pull cards each side of the knot, score sheet ----------
U = 'sci.forces.direction-and-size.L4'
b = Ln(80, 250, 720, 250, 6, '#8a6a3a') + C(400, 250, 16, RED)
b += Ln(400, 205, 400, 295, 3, INK, '8 8')
for i, (x, n) in enumerate([(120, 2), (190, 3), (260, 1)]):
    pass
def pullcards(xs, vals, col):
    s = ''
    for x, v in zip(xs, vals):
        s += R(x, 170, 52, 68, col, 6) + Tx(x + 26, 218, str(v), 't')
    return s
b += pullcards([100, 164, 228], [2, 3, 1], '#cfe6fa') + pullcards([520, 584, 648], [3, 2, 2], '#fde3b8')
b += Tx(190, 150, 'Pull cards, left side') + Tx(610, 150, 'Pull cards, right side')
b += Ar(380, 330, 320, 330, 6, BLUE) + Ar(420, 330, 480, 330, 6, ORG) + Tx(400, 372, 'Knot: it moves towards the bigger pull', 's')
b += R(180, 410, 440, 140, W, 8) + Ln(180, 455, 620, 455, 3) + Ln(400, 410, 400, 550, 3) + Tx(290, 441, 'Left total') + Tx(510, 441, 'Right total')
b += squig(220, 495, 120, 2, 28) + squig(440, 495, 120, 2, 28) + Tx(400, 585, 'Score sheet: who pulled harder?', 's')
put(U, 'setup.g1.2', b + title('Pull cards and the score sheet'))

# ---------- everyday forces ch1.2: three bridges ----------
U = 'sci.forces.everyday-forces.L4'
b = ''
for x0, name in [(25, 'Flat sheet'), (290, 'Concertina'), (555, 'Tube')]:
    b += R(x0, 270, 50, 90, '#d98c6a') + R(x0 + 165, 270, 50, 90, '#d98c6a') + Ln(x0 + 8, 300, x0 + 42, 300, 3) + Ln(x0 + 173, 300, x0 + 207, 300, 3)
    b += Tx(x0 + 107, 410, name, 't') + Tx(x0 + 107, 450, 'end view:', 's')
x0 = 25
b += Pa(f'M{x0+30},262 C{x0+80},290 {x0+135},290 {x0+185},262', 'none', 12, INK) + Pa(f'M{x0+30},262 C{x0+80},290 {x0+135},290 {x0+185},262', 'none', 6, '#f4ecd8')
b += Ln(x0 + 62, 488, x0 + 152, 488, 7, INK) + Ln(x0 + 62, 488, x0 + 152, 488, 3, '#f4ecd8')
x0 = 290
b += R(x0 + 30, 252, 155, 14, '#f4ecd8', 2) + ''.join(Ln(x0 + 30 + i * 155 / 6, 252, x0 + 30 + i * 155 / 6, 266, 2) for i in range(1, 6))
zz = [(x0 + 62 + i * 90 / 8, 505 if i % 2 else 482) for i in range(9)]
b += Pa('M' + ' L'.join(f'{x:.1f},{y}' for x, y in zz), 'none', 8, INK) + Pa('M' + ' L'.join(f'{x:.1f},{y}' for x, y in zz), 'none', 3.5, '#f4ecd8')
x0 = 555
b += R(x0 + 30, 244, 155, 28, '#f4ecd8', 6) + Ln(x0 + 30, 258, x0 + 185, 258, 2)
b += C(x0 + 107, 497, 20, '#f4ecd8')
put(U, 'setup.ch1.2', '<g transform="translate(0 -50)">' + b + '</g>' + title('Three bridges from one kind of paper') + Tx(400, 560, 'Same gap between two stacks of books', 's'))

# ---------- synthetic life spot.1: flavouring bottle and two lemons ----------
U = 'sci.frontiers.synthetic-life.L5'
b = R(40, 440, 720, 22, '#c9a36a', 4) + R(40, 462, 720, 90, '#e2c28a', 0, 'style="stroke:none"') + Ln(40, 462, 760, 462, 4)
def lemon(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path class="o" d="M-78,-8 L-66,-12 C-60,-40 -30,-48 0,-48 C30,-48 60,-40 66,-12 L78,-8 L70,2 L66,12 C60,40 30,48 0,48 C-30,48 -60,40 -66,12 L-70,2Z" fill="#f7dc3a"/>'
            f'<path d="M-44,-14 C-34,-28 -14,-34 6,-34" fill="none" stroke="#fff6a8" stroke-width="6" stroke-linecap="round"/></g>')
b += lemon(470, 396, -6) + lemon(640, 398, 8)
# bottle
b += R(230, 290, 110, 150, '#fff3b0', 14) + R(250, 250, 70, 44, '#fff3b0', 6) + R(252, 222, 66, 32, '#3b6fb5', 6)
b += R(230, 340, 110, 70, '#f7dc3a', 4, 'opacity=".95"') + Tx(285, 382, 'LEMON', 's') + R(240, 432, 90, 4, '#f4e07a', 0, 'style="stroke:none"')
b += Pa('M244,300 L244,430', 'none', 5, W, None, 'opacity=".7"')
put(U, 'spot.1', b + title('Flavouring bottle and lemons on a shelf'))

# ---------- diseases a3.0: plate traced with 24 marks ----------
U = 'sci.health.diseases-of-modern-living.L5'
cx, cy, r = 400, 325, 165
b = R(130, 100, 540, 450, W, 10, 'transform="rotate(0)"') + C(cx, cy, r, '#fdf0d0') + C(cx, cy, r - 40, 'none', 'stroke-dasharray="10 8"')
for k in range(24):
    a = math.radians(k * 15 - 90); big = k % 6 == 0
    b += Ln(cx + (r + 8) * math.cos(a), cy + (r + 8) * math.sin(a), cx + (r + (30 if big else 20)) * math.cos(a), cy + (r + (30 if big else 20)) * math.sin(a), 5 if big else 3.5, RED)
b += Tx(cx, cy - 4, 'plate edge', 's') + Tx(cx, cy + 24, 'traced on paper', 's')
b += Tx(cx, 84, '24 marks, one for each hour', 't') + Tx(cx, 590, 'Marks sit evenly round the edge: 15 degrees apart', 's')
put(U, 'setup.a3.0', b)

# ---------- safe-touch a4.0: help card ----------
U = 'sci.health.safe-touch.L2'
b = R(110, 130, 580, 350, '#fff9d6', 24) + R(110, 130, 580, 70, ORG, 24) + R(110, 170, 580, 30, ORG, 0, 'style="stroke:none"') + Ln(110, 200, 690, 200, 4)
b += Tx(400, 180, 'WHO TO CALL', 't')
b += Tx(280, 310, '112', 't').replace('class="t"', 'class="t" style="font-size:96px;stroke-width:10px"') + Tx(280, 350, 'emergency', 's')
b += Tx(520, 310, '1098', 't').replace('class="t"', 'class="t" style="font-size:96px;stroke-width:10px"') + Tx(520, 350, 'Childline', 's')
b += Ln(400, 235, 400, 375, 3, '#bdb59a', '8 8') + Ln(150, 395, 650, 395, 3, '#bdb59a')
b += Tx(150, 435, 'My street:', 's', 'start') + Ln(262, 440, 650, 440, 3) + Tx(150, 470, '', 's')
put(U, 'setup.a4.0', b + title('My help card'))

# ---------- measuring spot.6: ends of two rulers with different zero positions ----------
U = 'sci.how-we-know.measuring-things.L4'
def ruler(x, y, zero, col, n=12):
    s = f'<rect class="o" x="{x}" y="{y}" width="600" height="90" rx="6" fill="{col}"/>'
    for i in range(n + 1):
        px = x + zero + i * 40
        if px > x + 585: break
        s += Ln(px, y, px, y + (40 if i % 5 == 0 else 28), 3.5) + Tx(px, y + 70, str(i), 's')
    return s
b = ruler(150, 140, 34, '#ffe39a') + ruler(150, 300, 110, '#c8e8c0')
b += Ln(150, 100, 150, 430, 3, RED, '10 8') + Tx(150, 462, 'Both rulers start at this line', 's', 'start')
b += Tx(450, 130, 'Ruler A: the 0 is a little in from the end', 's') + Tx(450, 290, 'Ruler B: the 0 is much further in', 's')
b += Tx(400, 540, 'Look for the 0 mark before you measure', 's')
put(U, 'spot.6', b + title('Two rulers, two different zeros'))

# ---------- measuring a1.3: thread along the line, then pulled straight beside a ruler ----------
CURVE = 'M110,230 C190,100 280,270 380,170 S560,120 680,220'
b = R(60, 80, 680, 220, '#fffdf4', 8) + f'<g transform="translate(60 30) scale(.9)">' + Pa(CURVE, 'none', 4, '#8a8a96') + Pa(CURVE, 'none', 5, RED) + C(110, 230, 7, YEL) + C(680, 220, 7, YEL) + '</g>'
b += Tx(150, 274, 'start', 's') + Tx(672, 268, 'end', 's')
b += Tx(400, 330, 'Step 1: lay the thread along the pencil line', 's')
b += R(60, 410, 680, 70, '#ffe39a', 4) + ''.join(Ln(100 + i * 40, 410, 100 + i * 40, 410 + (36 if i % 5 == 0 else 24), 3.5) + (Tx(100 + i * 40, 468, str(i), 's') if i % 5 == 0 else '') for i in range(0, 16))
b += Ln(100, 392, 685, 392, 6, RED) + C(100, 392, 7, YEL) + C(685, 392, 7, YEL)
b += Tx(400, 530, 'Step 2: pull the thread straight beside a ruler', 's') + Tx(400, 566, 'Read where it ends: that is the length of the line', 's')
put('sci.how-we-know.measuring-things.L4', 'setup.a1.3', b + title('Measuring a curved line'))

# ---------- science and right and wrong ch1.0: big sheet, three columns ----------
b = R(60, 100, 680, 440, W, 10) + R(60, 100, 680, 70, '#cfe6fa', 10) + R(61, 140, 678, 30, '#cfe6fa', 0, 'style="stroke:none"') + Ln(60, 170, 740, 170, 4)
for i, n in enumerate(['Meeting 1', 'Meeting 2', 'Meeting 3']):
    x = 60 + i * 680 / 3
    b += Tx(x + 680 / 6, 148, n, 't')
    if i: b += Ln(x, 100, x, 540, 4)
    b += squig(x + 30, 215, 130, 3, 34)
put('sci.how-we-know.science-and-right-wrong.L4', 'setup.ch1.0', b + title('The big sheet'))

# ---------- stories of discovery spot.0: fridge door with sticky notes ----------
U = 'sci.how-we-know.stories-of-discovery.L3'
b = R(200, 60, 400, 500, '#e6eef2', 26) + Ln(200, 250, 600, 250, 5) + R(566, 120, 14, 90, '#b0bcc4', 6) + R(566, 290, 14, 140, '#b0bcc4', 6)
notes = [(235, 85, -4), (345, 80, 3), (445, 95, -2), (240, 180, 2), (350, 175, -5), (450, 190, 4), (235, 290, -3), (340, 285, 3), (445, 300, -2), (250, 395, 4), (360, 392, -3), (450, 405, 2)]
for x, y, r in notes:
    b += f'<g transform="rotate({r} {x + 45} {y + 40})">' + R(x, y, 90, 80, '#fde86a', 3) + squig(x + 12, y + 24, 66, 3, 18) + '</g>'
put(U, 'spot.0', b + title('A fridge covered in sticky notes'))

# ---------- colour a1.1: magnified red patch with pink and yellow dots ----------
U = 'sci.light.colour.L5'
b = R(200, 95, 400, 430, '#fffdf4', 10) + f'<defs><clipPath id="pt"><rect x="225" y="120" width="350" height="380"/></clipPath></defs>'
dots = ''
for row in range(10):
    for col in range(9):
        x, y = 255 + col * 38 + (19 if row % 2 else 0), 145 + row * 38
        dots += f'<circle cx="{x}" cy="{y}" r="12" fill="#ff7fb0"/><circle cx="{x + 9}" cy="{y + 10}" r="8" fill="#ffe14a"/>'
b += f'<g clip-path="url(#pt)">{dots}</g>' + R(225, 120, 350, 380, 'none', 4)
b += R(30, 220, 110, 110, '#ea4a5a', 4) + Tx(85, 360, 'looks red', 's') + Ar(150, 275, 215, 275, 5)
b += Tx(400, 78, 'Seen close up through a magnifier', 's') + Tx(400, 565, 'Pink dots and yellow dots on white paper', 's')
put(U, 'setup.a1.1', b)

# ---------- invisible light a4.0: rough floor plan with eight crosses ----------
U = 'sci.light.invisible-light.L4'
b = R(80, 90, 640, 440, '#fdfaf0', 4) + R(80, 90, 300, 190, 'none') + R(380, 90, 340, 190, 'none') + R(80, 280, 200, 250, 'none') + R(280, 280, 200, 250, 'none') + R(480, 280, 240, 140, 'none') + R(480, 420, 240, 110, 'none')
for x, y, n in [(230, 190, 'Bedroom 1'), (550, 190, 'Living room'), (180, 420, 'Bedroom 2'), (380, 420, 'Kitchen'), (610, 316, 'Bathroom'), (600, 480, 'Balcony')]:
    b += Tx(x, y, n, 's')
for x, y in [(130, 150), (330, 235), (440, 130), (660, 245), (130, 480), (340, 330), (440, 490), (560, 385)]:
    b += Ln(x - 12, y - 12, x + 12, y + 12, 6, RED) + Ln(x - 12, y + 12, x + 12, y - 12, 6, RED)
put(U, 'setup.a4.0', b + title('My flat: eight places to test') + Tx(400, 570, 'Each cross marks one place to check', 's'))

# ---------- invisible light L5 ch1.2: two bowls of different widths, bright spot from each ----------
U = 'sci.light.invisible-light.L5'
def bowl(cx, half, name):
    s = f'<path class="o" d="M{cx - half},220 C{cx - half * .8},420 {cx - half * .35},470 {cx},470 C{cx + half * .35},470 {cx + half * .8},420 {cx + half},220Z" fill="#cfd6dc"/>'
    s += f'<ellipse class="o" cx="{cx}" cy="220" rx="{half}" ry="{half * .14:.0f}" fill="#eef2f5"/>'
    for k in (-.8, -.4, 0, .4, .8):
        s += Ln(cx + k * half, 80, cx + k * half, 215, 4, YEL)
    s += C(cx, 400, 14 + half / 12, '#fff59a') + Tx(cx, 520, name, 't')
    return s
b = '<defs/>' + bowl(210, 120, 'Narrow bowl') + bowl(590, 175, 'Wide bowl') + Tx(400, 570, 'Same sunlight on both: a bright spot inside each', 's')
put(U, 'setup.ch1.2', b + title('Two bowls, two bright spots'))

# ---------- reflection spot.6: bathroom mirror, fog in the middle, clear ring round the edge ----------
U = 'sci.light.reflection.L4'
b = R(150, 80, 500, 440, '#6d4c34', 24) + R(180, 110, 440, 380, '#d6eaf2', 14)
b += '<defs><radialGradient id="fg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f4f7f8" stop-opacity="1"/><stop offset=".7" stop-color="#f4f7f8" stop-opacity=".95"/><stop offset="1" stop-color="#f4f7f8" stop-opacity="0"/></radialGradient></defs>'
b += '<ellipse cx="400" cy="300" rx="190" ry="160" fill="url(#fg)" style="stroke:none"/>'
b += Pa('M250,150 C270,130 300,125 330,128', 'none', 6, W, None, 'opacity=".8"')
b += Tx(400, 305, 'fog', 't') + Tx(400, 560, 'Clear ring at the edge, misty in the middle', 's')
put(U, 'spot.6', b + title('A steamed-up bathroom mirror'))

# ---------- properties spot.7: paper clip and plastic spoon bent, pale line at the bend ----------
U = 'sci.materials.properties.L4'
b = Pa('M180,320 L330,320 C360,320 360,278 330,278 L220,278 C190,278 190,240 220,240 L400,240', 'none', 11, '#8a8f99')
b += Pa('M180,320 L330,320 C360,320 360,278 330,278 L220,278 C190,278 190,240 220,240 L400,240', 'none', 6, '#d4d9e0')
b += Tx(290, 205, 'Paper clip, bent', 's')
b += f'<g transform="translate(150 430)"><path class="o" d="M0,0 L250,0 C300,0 330,-40 360,-40 C390,-40 410,-10 410,25 C410,60 380,70 350,70 C320,70 290,50 250,40 L0,40Z" fill="#5aa6dd" style="display:none"/></g>'
# spoon: handle then bent at a pale crease, bowl turned up
b += P([(130, 470), (360, 470), (400, 452), (400, 482), (360, 500), (130, 500)], '#4aa3df') if False else ''
b += P([(120, 470), (330, 470), (360, 448), (370, 476), (340, 498), (120, 498)], '#4aa3df')
b += Pa('M330,468 L342,498', 'none', 9, '#cfe8f8') + Pa('M120,484 L330,484', 'none', 3, '#9fd0f0', None, 'opacity=".7"')
b += E(440, 440, 50, 34, '#4aa3df', -24) + E(440, 440, 32, 20, '#79c0ee', -24)
b += Tx(300, 540, 'Plastic spoon, bent: a pale line shows at the bend', 's') + Tx(300, 570, '', 's')
put(U, 'spot.7', b + title('Both bent, both changed'))

# ---------- sorting spot.7: steel sieve over a bowl, flour falling, lumps left behind ----------
U = 'sci.materials.sorting-materials.L4'
b = E(400, 470, 190, 50, '#e8b27a') + R(210, 330, 380, 140, '#e8b27a', 0, 'style="stroke:none"') + Ln(210, 470, 210, 330, 4) + Ln(590, 470, 590, 330, 4)
b += f'<path d="M210,470 C210,545 590,545 590,470" fill="#e8b27a" class="o"/>' + E(400, 330, 190, 40, '#f6e9d4')
# flour in bowl and falling
b += f'<path d="M340,345 C380,330 430,330 460,345 L470,470 L330,470Z" fill="#fffdf4" style="stroke:none"/>'
for i, x in enumerate(range(360, 450, 15)): b += Ln(x, 300 + (i % 3) * 8, x, 340 + (i % 2) * 10, 3, '#e8e2d2', '2 8')
b += R(150, 205, 500, 14, '#aeb6c0', 6) + P([(190, 219), (610, 219), (560, 290), (240, 290)], '#c4ccd4')
for i in range(5): b += Ln(260 + i * 70, 226, 275 + i * 56, 284, 2.5, '#7e8792')
for i in range(7): b += Ln(210 + i * 30 + 10, 252, 590 - (6 - i) * 30 - 10, 252, 2.5, '#7e8792') if False else ''
b += ''.join(C(x, y, r, '#f2e4c8') for x, y, r in [(260, 207, 9), (300, 204, 11), (350, 208, 8), (440, 206, 10), (500, 204, 12), (540, 208, 8)]) if False else ''
b += ''.join(E(x, 211, r, r * .8, '#f2e4c8') for x, r in [(250, 12), (300, 14), (352, 10), (452, 13), (505, 11), (555, 12)])
b += Ln(150, 210, 100, 190, 14, '#aeb6c0') + R(80, 170, 30, 26, '#aeb6c0', 8, 'transform="rotate(-20 95 183)"')
put(U, 'spot.7', b + title('Sieving flour') + Tx(400, 585, 'Fine flour falls through; lumps stay on the sieve', 's'))

# ---------- testing spot.3: shop scale, pointer at zero, rice in pan ----------
U = 'sci.materials.testing-materials.L4'
b = R(330, 440, 140, 24, '#7b6f60', 8) + R(375, 300, 50, 150, '#8a7f70', 4)
b += C(400, 220, 98, W) + C(400, 220, 82, '#fffdf4')
for i in range(0, 25):
    a = math.radians(-120 + i * 10)
    b += Ln(400 + 70 * math.sin(a + 0), 220 - 70 * math.cos(a), 400 + 80 * math.sin(a), 220 - 80 * math.cos(a), 3 if i % 4 else 5)
b += Ln(400, 220, 400, 150, 6, RED) + C(400, 220, 8, INK) + Tx(400, 262, '0', 't')
b += Ln(400, 300, 400, 330, 6) + Pa('M240,342 C240,395 560,395 560,342Z', '#c8ced4', 4) + Pa('M240,342 L560,342', 'none', 6)
b += P([(330, 342), (400, 280), (470, 342)], '#f2ecd6') + ''.join(E(380 + (i * 37) % 80, 332 - (i * 13) % 12, 8, 3.4, '#fffdf4', (i * 40) % 90 - 40) for i in range(12))
put(U, 'spot.3', b + title('A shop scale') + Tx(400, 540, 'The pointer rests at zero, then the rice goes in the pan', 's'))

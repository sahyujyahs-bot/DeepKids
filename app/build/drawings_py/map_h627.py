"""Code-drawn set-up and spot pictures (batch h627): simple objects, set-ups, sheets and diagrams for Science units.
python3 app/build/drawings_py/map_h627.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK, el, circ, dot, line, poly
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def P(d, f='none', sw=4, extra='', col=INK): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def L(x1, y1, x2, y2, sw=4, col=INK, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def DT(x, y, s_, c='s'): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-weight="700" font-size="{26 if c == "t" else 21}" fill="#fff6e0">{s_}</text>'
def title(s): return T(400, 40, s, 't')
def lab(x, y, s, tx, ty, a='middle', c='s'): return L(x, y, tx, ty - (18 if ty > y else -6), 3) + T(tx, ty, s, c, a)
WOOD, TAPE, PAPER, WATER, GLASS, STEEL = '#d9b27c', '#f3d9a0', '#ffffff', '#8fcdf0', '#e3f4fb', '#c4cbd4'
RED, ORG, YEL, GRN, BLU = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df'

# ---- tumbler brim full, card on the mouth
b = R(120, 500, 560, 40, '#d6dbe2', 10) + R(90, 540, 620, 22, '#b9c0ca', 8)
b += P('M330,200 L470,200 L450,470 L350,470Z', GLASS, 4)
b += P('M333,225 L467,225 L450,470 L350,470Z', WATER, 0) + P('M330,200 L470,200 L450,470 L350,470Z', 'none', 5)
b += L(341, 220, 356, 440, 5, '#ffffff') + R(300, 187, 200, 14, PAPER, 3, 4)
b += lab(300, 187, 'Card', 190, 150, 'end') + lab(465, 330, 'Water to the brim', 590, 330, 'start') + T(400, 590, 'Over the sink, in case of spills', 's')
put('sci.forces.balanced-forces.L5', 'setup.a2.0', b + title('Full tumbler, card on the mouth'))

# ---- three tray surfaces
b = ''
surf = [(60, 'Rubber mat', '#4b4f58'), (300, 'Cloth', '#e8a07a'), (540, 'Sandpaper', '#caa46a')]
for x, name, col in surf:
    b += R(x, 200, 200, 260, '#ede4d0', 12) + R(x + 14, 214, 172, 232, col, 6, 3)
    if name == 'Rubber mat':
        for i in range(5):
            for j in range(7): b += dot(x + 40 + i * 30, 240 + j * 30, 4, '#2f333b')
    if name == 'Cloth':
        for i in range(8): b += L(x + 14, 232 + i * 28, x + 186, 232 + i * 28, 2.5, '#b9654a') + L(x + 28 + i * 21, 214, x + 28 + i * 21, 446, 2.5, '#b9654a')
    if name == 'Sandpaper':
        import random; r = random.Random(4)
        for _ in range(130): b += dot(x + 20 + r.random() * 160, 220 + r.random() * 220, 2, '#8a6a3a')
    b += R(x + 56, 290, 88, 110, '#fff6e0', 6, 4) + R(x + 56, 290, 88, 22, '#f6c744', 4, 3) + L(x + 70, 340, x + 130, 340, 3) + L(x + 70, 360, x + 120, 360, 3)
    b += T(x + 100, 500, name)
put('sci.forces.normal-force.L5', 'setup.ch1.1', b + title('Three surfaces, one packet on each') + T(400, 560, 'Trays seen from above', 's'))

# ---- ruler on a pivot
b = P('M395,480 L405,330 L415,480Z', '#b9c0ca', 4) + R(330, 478, 140, 22, '#b9c0ca', 6)
b += R(110, 300, 580, 34, '#f6d77a', 4)
for i in range(0, 29):
    x = 120 + i * 20; b += L(x, 300, x, 316 if i % 5 else 324, 2.5)
b += circ(400, 317, 9, '#e8593b')
# band hanging at left
b += P('M150,334 C120,380 120,440 150,470 C180,440 180,380 150,334Z', 'none', 6, '', RED)
b += P('M150,334 C120,380 120,440 150,470 C180,440 180,380 150,334Z', 'none', 3, '', '#f6a08a')
b += circ(150, 484, 10, '#c4cbd4')
# load at right
b += L(640, 334, 640, 380, 3) + P('M605,380 L675,380 L665,450 L615,450Z', '#ede4d0', 4) + R(618, 420, 44, 28, '#9ec8e8', 4, 0)
b += lab(150, 440, 'Band', 90, 540) + lab(640, 440, 'Load', 700, 520) + lab(400, 395, 'Pivot', 520, 440, 'start')
put('sci.forces.stretching-springs.L5', 'setup.ch1.2', b + title('Ruler on a pivot: band and load'))

# ---- sheet with A T G C
b = R(180, 80, 440, 480, PAPER, 6) + ''.join(L(200, 195 + i * 80, 600, 195 + i * 80, 1.5, '#cdd6e6') for i in range(5))
for i, ch in enumerate('ATGC'):
    b += f'<text x="260" y="{150 + i * 80 + 30}" font-family="sans-serif" font-weight="700" font-size="62" fill="{INK}" text-anchor="middle">{ch}</text>'
b += P('M330,170 L350,170 L350,470 L330,470', 'none', 5) + L(350, 320, 380, 320, 5)
b += f'<text x="500" y="345" font-family="sans-serif" font-weight="700" font-size="48" fill="{INK}" text-anchor="middle">count: 4</text>'
b += R(560, 500, 120, 14, '#f6c744', 4) + P('M680,500 L710,507 L680,514Z', '#f2d6a8', 3)
put('sci.genetics.dna-and-rna.L4', 'setup.a1.0', b + title('The four letters, and a count'))

# ---- grid 10x10 with three red squares
b = ''; x0, y0, c = 180, 90, 42
for i in range(10):
    b += T(x0 + i * c + c / 2, y0 - 8, str(i)) + T(x0 - 16, y0 + i * c + c / 2 + 8, str(i), 's', 'end')
for i in range(10):
    for j in range(10):
        red = (i, j) in ((2, 7), (5, 3), (8, 6))
        b += R(x0 + i * c, y0 + j * c, c, c, RED if red else PAPER, 0, 2.5)
b += R(x0, y0, 10 * c, 10 * c, 'none', 0, 5) + T(x0 + 5 * c, y0 + 10 * c + 38, 'columns', 's') + f'<text transform="translate({x0 - 78} {y0 + 5 * c}) rotate(-90)" class="s" text-anchor="middle">rows</text>'
put('sci.genetics.mutations.L5', 'setup.a2.0', b.replace(f'y="{y0 - 8}"', f'y="{y0 - 12}"') + title('A grid: three red squares'))
import random

# ---- orange with two flags on toothpicks
b = ''
for sx in (-1, 1):
    x0, y0, x1, y1 = 400 + sx * 60, 300, 400 + sx * 215, 170
    b += L(x0, y0, x1, y1, 7, INK) + L(x0, y0, x1, y1, 3.5, '#e8c98a')
    b += P(f'M{x1},{y1} L{x1 + sx * 8},{y1 - 62} L{x1 + sx * 66},{y1 - 40} L{x1 + sx * 8},{y1 - 22}Z', YEL if sx < 0 else RED, 4)
b += C(400, 330, 130, ORG) + P('M380,208 C380,190 395,182 410,178 C408,196 398,206 380,208Z', GRN, 4)
r = random.Random(2)
for _ in range(40):
    a, d = r.random() * 6.28, r.random() ** .5 * 105; b += dot(400 + d * math.cos(a), 335 + d * math.sin(a), 2.5, '#c8641a')
b += P('M330,290 C350,262 380,250 410,252', 'none', 5, 'opacity=".5"', '#ffd9a0')
b += T(400, 500, 'Orange') + T(130, 240, 'Flag on a') + T(130, 270, 'toothpick') + T(670, 240, 'Flag on a') + T(670, 270, 'toothpick')
put('sci.gravity.orbits.L4', 'setup.a1.1', b + title('Two flags on opposite sides'))

# ---- cup with two tape marks
b = P('M280,150 L520,150 L490,520 L310,520Z', GLASS, 5) + L(298, 180, 322, 480, 6, '#ffffff')
b += R(286, 270, 228, 26, TAPE, 2, 4) + R(296, 400, 208, 26, TAPE, 2, 4)
b += L(516, 283, 560, 283, 3) + T(570, 292, 'Bare plate', 's', 'start') + L(506, 413, 560, 413, 3) + T(570, 422, 'Sponge model', 's', 'start')
put('sci.habitats.city-nature.L4', 'setup.ch1.2', b + title('A cup with two tape marks'))

# ---- notebook table
b = R(40, 70, 720, 490, '#fffdf5', 8) + ''.join(C(40, 110 + i * 80, 11, '#d9d2bf', 3) for i in range(6))
cols = [(70, 150, 'food'), (220, 160, 'place'), (380, 130, 'land'), (510, 240, 'how I found out')]
b += R(70, 90, 680, 60, '#f6e3a3', 0, 4) + R(70, 90, 680, 440, 'none', 0, 4)
for x, w, h in cols: b += L(x, 90, x, 530, 4) + T(x + w / 2, 130, h, 't')
for i in range(1, 6): b += L(70, 150 + i * 76, 750, 150 + i * 76, 3)
put('sci.habitats.lands-and-lives.L4', 'setup.p1.0', b + title('The notebook table'))

# ---- window card with ledge
b = R(120, 500, 560, 30, WOOD, 6) + R(270, 200, 260, 300, '#fffdf5', 6) + R(305, 250, 190, 150, '#bfe3f5', 4) + L(400, 250, 400, 400, 4) + L(305, 325, 495, 325, 4)
b += P('M270,200 L530,200 L575,160 L315,160Z', '#e9dcc0', 4) + R(290, 188, 60, 26, TAPE, 2, 3, 'opacity=".9"') + R(450, 188, 60, 26, TAPE, 2, 3, 'opacity=".9"')
b += L(498, 330, 600, 330, 3) + T(610, 338, 'Window', 's', 'start') + L(560, 172, 600, 160, 3) + T(610, 166, 'Ledge, taped', 's', 'start')
b += T(400, 560, 'Upright card')
put('sci.light.shadows.L4', 'setup.ch1.0', b + title('An upright card with a window'))

# ---- tape, bowl and needle from above
b = R(40, 80, 720, 480, WOOD, 10) + ''.join(L(40, 80 + i * 60, 760, 80 + i * 60, 1.5, '#b88a54') for i in range(1, 8))
b += R(60, 288, 680, 44, TAPE, 2, 4) + C(400, 310, 170, '#e3f4fb', 5, 'fill-opacity=".6"') + C(400, 310, 140, 'none', 3)
b += L(318, 310, 484, 310, 11, INK) + L(318, 310, 484, 310, 5, '#c4cbd4')
b += L(110, 340, 110, 390, 3) + T(110, 420, 'Tape') + L(400, 485, 400, 520, 3) + T(400, 550, 'Bowl, on the tape') + L(484, 304, 556, 210, 3) + T(560, 200, 'Needle, along the tape', 's', 'start')
put('sci.magnets.compass-and-earth.L4', 'setup.p1.0', b + title('Seen from above'))

# ---- pencil box, magnet in lid, steel plate in base
b = P('M170,90 L630,90 L650,300 L150,300Z', '#e8a07a', 5)
b += P('M190,110 L610,110 L626,285 L174,285Z', '#f4cfae', 3) + C(400, 200, 46, '#c4cbd4', 5) + C(400, 200, 26, '#8a93a1', 4) + L(386, 190, 414, 190, 3, '#ffffff')
b += P('M150,300 L650,300 L650,360 L150,360Z', '#d98c6a', 4)
b += P('M120,420 L680,420 L720,500 L80,500Z', '#e8a07a', 5) + P('M120,420 L680,420 L680,390 L120,390Z', '#d98c6a', 0)
b += P('M150,430 L650,430 L682,490 L118,490Z', STEEL, 4) + L(190, 445, 300, 445, 4, '#ffffff') + L(80, 500, 720, 500, 4) + R(80, 500, 640, 40, '#e8a07a', 4)
b += L(646, 190, 690, 190, 3) + T(700, 196, 'Magnet', 's', 'start') + T(700, 226, 'in the lid', 's', 'start')
b += L(560, 470, 560, 560, 3) + T(560, 585, 'Steel plate in the base', 's')
put('sci.magnets.magnets-and-materials.L4', 'spot.4', b + title('A pencil box that clicks shut'))

# ---- card tripod with straw legs and small box
b = R(150, 540, 500, 12, '#d9b27c', 4, 3)
for x2 in (230, 570, 400):
    ya = 545 if x2 == 400 else 540
    b += P(f'M{ 330 if x2 < 400 else 470 if x2 > 400 else 400},300 L{x2},{ya}', 'none', 14, '', INK) + P(f'M{ 330 if x2 < 400 else 470 if x2 > 400 else 400},300 L{x2},{ya}', 'none', 8, '', '#f6c744')
b += P('M290,300 L510,300 L480,325 L320,325Z', '#e9dcc0', 4) + R(350, 220, 100, 80, '#e8a07a', 5) + L(350, 245, 450, 245, 3)
b += L(450, 262, 600, 220, 3) + T(610, 226, 'Small box', 's', 'start') + L(500, 312, 600, 300, 3) + T(610, 306, 'Card', 's', 'start') + L(235, 470, 200, 452, 3) + T(20, 420, 'Straw legs,', 's', 'start') + T(20, 448, 'spread wide', 's', 'start')
put('sci.making-things.biomimicry.L5', 'setup.p1.0', b + title('A card tripod holding a box'))

# ---- tube taped to a tilted tray
g = R(120, 440, 560, 24, '#9ec8e8', 6) + R(120, 464, 560, 8, '#7aa8c8', 2, 3)
g += R(335, 190, 90, 250, '#f6c744', 6) + P('M335,190 A45,12 0 0 1 425,190', 'none', 4) + P('M335,190 A45,12 0 0 0 425,190', '#e0ac1f', 4)
for x in (300, 425): g += P(f'M{x + 10},440 L{x},440 L{x + 25 if x > 380 else x + 35},440', 'none', 0)
g += R(275, 428, 62, 12, '#e0ac1f', 3, 4) + R(423, 428, 62, 12, '#e0ac1f', 3, 4)
g += R(290, 420, 36, 28, TAPE, 2, 3, 'opacity=".95"') + R(436, 420, 36, 28, TAPE, 2, 3, 'opacity=".95"')
b = f'<g transform="rotate(-12 400 440)">{g}</g>' + T(400, 565, 'Tray, tilted') + T(150, 250, 'Tube') + T(150, 290, 'with feet', 's') + L(230, 270, 330, 300, 3) + T(540, 340, 'Tape on each foot', 's', 'start') + L(560, 350, 485, 418, 3)
put('sci.making-things.design-and-build.L5', 'setup.a3.1', b + title('Feet taped to the tray'))

# ---- dough brain
b = P('M400,320 L450,320 L462,490 L418,490Z', '#e8b4a2', 5)
b += P('M230,230 C230,130 330,100 400,108 C490,100 580,150 570,240 C575,310 500,340 400,335 C300,340 225,310 230,230Z', '#f2cfc0', 5)
for d in ('M280,200 C320,160 350,210 390,170', 'M410,160 C450,130 480,190 520,160', 'M270,270 C310,240 350,290 390,250 C420,225 450,290 490,255', 'M500,215 C530,200 545,240 548,265', 'M300,150 C330,130 360,140 380,128'):
    b += P(d, 'none', 4, 'opacity=".7"', '#b98574')
b += P('M470,335 C470,300 560,300 590,335 C610,370 560,400 520,398 C480,396 470,370 470,335Z', '#e8b4a2', 5)
for y in (338, 354, 370, 384): b += P(f'M{490 if y < 370 else 500},{y} C530,{y + 8} 560,{y + 8} {575 if y < 370 else 560},{y}', 'none', 3, 'opacity=".7"', '#b98574')
b += L(310, 150, 150, 120, 3) + T(150, 112, 'Big top part', 's', 'end') + L(560, 380, 640, 450, 3) + T(600, 475, 'Small part', 's', 'start') + T(600, 503, 'at the back', 's', 'start') + L(425, 440, 300, 520, 3) + T(300, 535, 'Stalk', 's', 'end')
b += T(130, 330, 'front', 's') + L(170, 345, 215, 345, 3) if False else T(120, 300, 'front') + L(160, 310, 215, 295, 3)
put('sci.mind.brain-and-nerves.L5', 'setup.a2.1', b + title('A brain made of dough'))

# ---- two groups joined by a new circle
b = ''
left = [(150, 250), (260, 190), (270, 330), (160, 410), (250, 480)]
edges = [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4)]
for sx, col, base in ((1, BLU, 0), (-1, ORG, 800)):
    pts = [((x if sx == 1 else 800 - x), y) for x, y in left]
    for i, j in edges: b += L(*pts[i], *pts[j], 5)
    for x, y in pts: b += C(x, y, 26, col)
n = (400, 330)
b += L(270, 330, 400, 330, 5) + L(530, 330, 400, 330, 5) + C(*n, 32, GRN, 5)
b += P('M400,215 L411,243 L440,245 L418,263 L425,291 L400,276 L375,291 L382,263 L360,245 L389,243Z'.replace('215', '208').replace('243', '236').replace('245', '238').replace('263', '256').replace('291', '284').replace('276', '269'), YEL, 4)
b += T(180, 560, 'Group one') + T(620, 560, 'Group two') + T(400, 400, 'New circle', 's') + L(400, 365, 400, 385, 3) if False else T(200, 160, 'Group one') + T(600, 160, 'Group two') + T(400, 400, 'New circle', 's') + T(400, 195, 'merge', 's')
put('sci.mind.sense-of-self.L4', 'setup.g1.2', b + title('Two groups, one new circle'))

# ---- carved wooden swing
b = R(200, 50, 400, 60, '#8a5a34', 4) + ''.join(L(200, 62 + i * 14, 600, 62 + i * 14, 1.5, '#6b4526') for i in range(4))
for cx in (290, 510):
    b += C(cx, 120, 9, STEEL, 3)
    for k in range(10):
        y = 130 + k * 24; b += el(cx, y + 10, 8, 14, '#e0b13a') if k % 2 == 0 else f'<ellipse cx="{cx}" cy="{y + 10}" rx="14" ry="6" fill="#f2d070" stroke="{INK}" stroke-width="4"/>'
b += R(230, 372, 340, 44, '#a0693a', 8) + P('M230,416 L570,416 L560,440 L240,440Z', '#7d4f28', 4)
for i in range(7): b += C(262 + i * 46, 394, 9, '#d9b27c', 3)
b += ''
b += L(160, 80, 150, 80, 1) + T(670, 90, 'Ceiling beam', 's', 'start') if False else T(620, 90, 'Ceiling beam', 's', 'start') + L(600, 82, 612, 82, 3) + T(560, 265, 'Brass chains', 's', 'start') + L(516, 260, 552, 260, 3) + T(590, 405, 'Carved wooden seat', 's', 'start') + L(570, 394, 584, 400, 3)
put('sci.motion.swings-and-pendulums.L3', 'spot.0', b + title('A carved swing on chains'))

# ---- pendulum: tape measure to the middle of the bob
b = R(80, 70, 360, 40, '#d9b27c', 6) + R(380, 100, 22, 28, TAPE, 2, 3, 'opacity=".95"')
b += L(391, 110, 391, 462, 4) + C(391, 498, 38, '#9aa3b0', 5) + C(391, 498, 5, INK, 1)
b += R(470, 120, 44, 430, '#f6d77a', 4)
for i in range(0, 44):
    y = 128 + i * 9.6; b += L(470, y, 470 + (22 if i % 5 == 0 else 12), y, 2.5)
b += L(391, 120, 470, 120, 3, INK, '8 6') + L(391, 498, 470, 498, 3, INK, '8 6')
b += L(560, 124, 560, 494, 4) + P('M550,140 L560,122 L570,140Z', INK, 2) + P('M550,478 L560,496 L570,478Z', INK, 2)
b += T(620, 316, '99.4', 't') + T(620, 346, 'centimetres', 's') + T(240, 180, 'Tape holds the string', 's') + L(300, 160, 380, 120, 3)
b += T(240, 540, 'Bob') + L(280, 530, 345, 506, 3)
put('sci.motion.swings-and-pendulums.L5', 'setup.a2.1', b + title('Measure to the middle of the bob'))

# ---- petrol pump display and milk packet
b = R(100, 90, 260, 440, '#e8593b', 16) + R(125, 115, 210, 130, '#2b3a3a', 10, 4)
b += f'<text x="320" y="165" text-anchor="end" font-family="monospace" font-weight="700" font-size="34" fill="#7dff9a">0.00</text><text x="320" y="225" text-anchor="end" font-family="monospace" font-weight="700" font-size="34" fill="#7dff9a">0.00</text>'
b += ''.join(f'<text x="140" y="{y}" font-family="sans-serif" font-weight="700" font-size="22" fill="#cfe8d8">{t}</text>' for y, t in ((160, 'Rs'), (220, 'Litre')))
b += R(125, 290, 210, 160, '#fff6e0', 8, 3) + R(125, 470, 210, 60, '#b72f19', 8, 3)
b += P('M360,300 C440,300 420,420 400,430', 'none', 12, '', INK) + P('M360,300 C440,300 420,420 400,430', 'none', 6, '', '#4b4f58')
b += R(380, 420, 40, 60, '#4b4f58', 8)
b += P('M520,170 C560,150 640,150 680,170 L690,200 C700,260 700,380 690,430 C640,460 560,460 510,430 C500,380 500,260 510,200Z', '#cfe8f7', 5)
b += P('M520,170 L680,170', 'none', 6) + L(520, 196, 680, 196, 3) + L(520, 408, 680, 408, 3) + R(535, 255, 130, 100, '#fffdf5', 6, 3)
b += T(600, 295, 'MILK', 't') + T(600, 335, '500 mL', 't')
b += T(230, 575, 'Petrol pump display: zeros') + T(600, 515, 'A milk packet', 's')
put('sci.how-we-know.measuring-things.L4', 'spot.1', b + title('Numbers with units'))

# ---- six boxes with arrows on a sheet, with a pencil
b = R(30, 130, 740, 340, PAPER, 6)
for i in range(6):
    x = 60 + i * 120; b += R(x, 250, 80, 100, '#fffdf5', 6, 4)
    if i < 5: b += L(x + 88, 300, x + 108, 300, 4) + P(f'M{x + 104},291 L{x + 116},300 L{x + 104},309Z', INK, 2)
b += R(380, 500, 300, 18, YEL, 4) + P('M680,500 L720,509 L680,518Z', '#f2d6a8', 3) + P('M706,505 L720,509 L706,513Z', INK, 1)
put('sci.life-chemistry.energy-currency.L5', 'setup.a3.0', b + title('Six boxes in a row, with arrows'))

# ---- three cards, the middle moved sideways, no dot on the wall
b = R(60, 360, 90, 60, '#4b4f58', 8) + R(150, 380, 14, 20, '#ffd84a', 2, 3)
b += R(700, 120, 30, 380, '#d9d2bf', 4)
for x, shift in ((290, 0), (400, 90), (510, 0)):
    gap = 390 + shift
    b += R(x - 9, 140, 18, gap - 25 - 140, '#e9dcc0', 2, 4) + R(x - 9, gap + 25, 18, 500 - gap - 25, '#e9dcc0', 2, 4)
b += R(164, 387, 126, 6, '#ffe58a', 0, 1) + R(409, 387, 0.1, 6, '#ffe58a', 0, 1)
b += R(164, 387, 235, 6, '#ffe58a', 0, 1)
b += T(110, 450, 'Torch') + T(290, 560, 'Card') + T(400, 560, 'Card, moved', 's') + T(510, 560, 'Card') + T(715, 560, 'Wall', 's') + T(690, 316, 'no dot', 's', 'end')
put('sci.light.light-carries-messages.L4', 'setup.a2.2', b + title('Move the middle card: the dot is gone'))

# ---- squares: uncovered half lighter, covered half darker
b = ''
for i in range(3):
    x = 80 + i * 240
    b += R(x, 150, 200, 200, '#f6e08a', 4, 5) + R(x, 250, 200, 100, '#c9962f', 0, 5) + R(x, 150, 200, 200, 'none', 4, 5) + L(x, 250, x + 200, 250, 3, INK, '10 8')
b += T(180, 410, 'Uncovered: lighter') + T(180, 450, 'Covered: darker', 's') if False else T(400, 130, 'Top half: uncovered, lighter', 's') + T(400, 400, 'Bottom half: covered, darker', 's') + T(400, 470, 'Three squares, side by side', 's')
put('sci.light.invisible-light.L4', 'setup.p1.3', b + title('Lighter half, darker half'))

# ---- narrow beam of sunlight through dusty room
b = R(60, 80, 680, 440, '#5e5a66', 6) + R(60, 460, 680, 60, '#b8a07a', 0, 5)
b += R(392, 70, 16, 26, '#fff6e0', 0, 0) + P('M392,94 L408,94 L500,462 L452,462Z', '#fff3b8', 0, 'opacity=".8"') + P('M380,94 L430,462 M420,94 L520,462', 'none', 0, 'opacity=".0"')
b += P('M452,462 L500,462 L490,486 L430,486Z', '#fff3b8', 0, 'opacity=".9"')
r = random.Random(9)
for _ in range(60):
    t = r.random(); x = 400 + t * 78 + (r.random() - .5) * (12 + t * 36); y = 100 + t * 360; b += dot(x, y, 2.6, '#ffffff')
b += T(560, 200, 'Gap in the roof', 's', 'start') + L(425, 82, 555, 192, 3) + T(560, 330, 'Dust specks in the beam', 's', 'start') + L(490, 330, 555, 326, 3) + T(560, 500, 'Bright patch', 's', 'start') if False else ''
b += T(120, 210, 'Gap in the roof', 's', 'start') + L(280, 202, 386, 92, 3) + T(560, 330, 'Dust in the beam', 's', 'start') + L(500, 320, 555, 326, 3) + T(590, 440, 'Patch of light', 's', 'start')
put('sci.light.how-we-see.L4', 'spot.0', b + title('A beam of sunlight in a dusty room'))

# ---- Orion, the hunter: seven bright stars joined by dotted lines
b = R(40, 70, 720, 500, '#1f2a5c', 10, 4)
r = random.Random(11)
for _ in range(70): b += dot(60 + r.random() * 680, 90 + r.random() * 460, 1.6, '#c9d3f2')
st = {'Betelgeuse': (280, 160, 15, '#ff9a6a'), 'Bellatrix': (500, 175, 11, '#dce8ff'), 'Alnitak': (350, 320, 10, '#dce8ff'), 'Alnilam': (395, 305, 11, '#ffffff'), 'Mintaka': (440, 291, 9, '#dce8ff'), 'Saiph': (270, 470, 10, '#dce8ff'), 'Rigel': (500, 455, 15, '#bfe0ff')}
for a_, b_ in (('Betelgeuse', 'Bellatrix'), ('Betelgeuse', 'Alnitak'), ('Bellatrix', 'Mintaka'), ('Alnitak', 'Alnilam'), ('Alnilam', 'Mintaka'), ('Alnitak', 'Saiph'), ('Mintaka', 'Rigel')):
    b += L(st[a_][0], st[a_][1], st[b_][0], st[b_][1], 3, '#f6e9a8', '3 9')
for n, (x, y, rr, col) in st.items(): b += circ(x, y, rr + 6, col) .replace(f'fill="{col}"', f'fill="{col}" fill-opacity=".25"').replace('class="o"', 'style="stroke:none"') + circ(x, y, rr, col).replace('class="o"', 'style="stroke:#fff6e0;stroke-width:2"')
lbl = lambda s_, x, y, a: f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="sans-serif" font-weight="600" font-size="21" fill="#fff6e0">{s_}</text>'
b += lbl('Betelgeuse', 255, 142, 'end') + lbl('Bellatrix', 525, 160, 'start') + lbl('Rigel', 530, 480, 'start') + lbl('Saiph', 245, 495, 'end') + lbl('Belt of three', 560, 296, 'start') + L(452, 291, 552, 292, 2, '#fff6e0')
b += lbl('Seven bright stars', 400, 545, 'middle')
put('sci.senses.perception.L4', 'spot.7', b + title('The hunter in the night sky'))

# ---- string compass: pencil on a string around a pin
b = R(40, 80, 720, 480, PAPER, 8) + P('M520,310 A210,210 0 1 0 330,520 ', 'none', 4, 'stroke-dasharray="1 0"')
b = R(40, 80, 720, 480, PAPER, 8) + C(400, 330, 200, 'none', 4, 'stroke-dasharray="14 8"')
b += L(400, 330, 590, 392, 4, '#6b4a3a') + L(400, 330, 590, 392, 1.5, '#e8c98a')
b += circ(400, 330, 9, RED) + R(575, 372, 120, 22, YEL, 4, 4, 'transform="rotate(20 585 392)"') + P('M674,389 L703,402 L688,408Z', '#f2d6a8', 3) if False else ''
b += C(400, 330, 9, RED, 4)
b += f'<g transform="rotate(20 590 392)">' + R(576, 380, 130, 24, YEL, 4, 4) + P('M706,380 L736,392 L706,404Z', '#f2d6a8', 3) + P('M726,388 L736,392 L726,396Z', INK, 1) + '</g>'
b += T(330, 300, 'Pin at the centre', 's', 'end') + L(338, 296, 392, 324, 3) + T(480, 390, 'String', 's') + T(650, 345, 'Pencil', 's') + T(400, 575, 'The circle it draws', 's') if False else T(330, 300, 'Pin, at the centre', 's', 'end') + L(338, 296, 392, 324, 3) + T(470, 440, 'String') + L(470, 405, 490, 372, 3) + T(660, 470, 'Pencil', 's') + L(660, 440, 655, 420, 3) + T(400, 118, 'The circle it draws', 's')
put('sci.sky.moons-asteroids-comets.L5', 'setup.a1.0', b + title('String, pencil and pin'))

# ---- rooftop weather station with a rain gauge
b = R(0, 440, 800, 160, '#b9b4a6', 0, 4) + R(0, 410, 800, 40, '#d9d2bf', 0, 4)
b += L(300, 410, 300, 250, 8, INK) + L(300, 410, 300, 250, 3, STEEL) + L(240, 410, 240, 330, 5, INK) + L(360, 410, 360, 330, 5, INK) + L(240, 410, 360, 410, 5)
b += R(215, 190, 170, 140, '#ffffff', 6)
for i in range(6): b += L(222, 205 + i * 22, 378, 205 + i * 22, 4, '#c4cbd4')
b += R(215, 190, 170, 140, 'none', 6) + P('M205,190 L300,150 L395,190Z', '#e9ecf0', 5)
b += P('M520,300 L600,300 L584,410 L536,410Z', GLASS, 5) + P('M508,260 L612,260 L600,300 L520,300Z', '#e8593b', 5) + R(525, 372, 70, 38, WATER, 0, 0) + P('M520,300 L600,300 L584,410 L536,410Z', 'none', 5)
for y in (330, 360, 390): b += L(520 + (y - 300) * .15, y, 534 + (y - 300) * .15, y, 3)
b += L(300, 140, 300, 100, 3) if False else ''
b += T(300, 110, 'White box for the thermometer', 's') + L(300, 118, 300, 145, 3) + T(560, 235, 'Rain gauge', 's') + T(400, 520, 'On a rooftop', 's')
put('sci.how-we-know.asking-questions.L3', 'spot.3', b + title('A small weather station'))

# ---- telescope dome on a hill, night sky
b = R(0, 0, 800, 600, '#1f2a5c', 0, 0)
r = random.Random(5)
for _ in range(150): b += dot(r.random() * 800, 70 + r.random() * 380, r.choice((1.3, 1.6, 2.2)), '#fff6e0')
b += P('M0,520 C120,430 240,400 400,420 C560,400 700,440 800,500 L800,600 L0,600Z', '#8a6a44', 5)
b += P('M300,420 A100,100 0 0 1 500,420Z', '#ffffff', 5) + R(300, 420, 200, 36, '#ece8e0', 4, 5) + P('M385,325 L415,325 L418,420 L382,420Z', '#4b4f58', 4)
b += P('M345,346 C365,333 435,333 455,346', 'none', 3, '', '#c4cbd4')
b += DT(400, 520, 'Telescope dome')
put('sci.sky.sun-moon-stars.L1', 'spot.6', b + DT(400, 40, 'A telescope dome under the stars', 't'))

# ---- six cups
b = ''
for i in range(6):
    x = 40 + i * 120
    b += P(f'M{x},230 L{x + 100},230 L{x + 88},420 L{x + 12},420Z', GLASS, 5) + P(f'M{x + 3},262 L{x + 97},262 L{x + 88},420 L{x + 12},420Z', '#8a4fb3', 0, 'opacity=".85"') + P(f'M{x},230 L{x + 100},230 L{x + 88},420 L{x + 12},420Z', 'none', 5)
    b += T(x + 50, 470, str(i + 1), 't')
b += T(400, 160, 'Purple cabbage water in every cup', 's') + T(400, 530, 'A different kitchen liquid goes into each', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.ch1.0', b + title('Six cups in a row'))

# ---- same shore at low tide and at high tide
def shore(x0, y0, w, h, high):
    pts_ = [(x0 + i * w / 40, y0 + h * .45 + 34 * math.sin(i * .28) + 16 * math.sin(i * .7 + 1)) for i in range(41)]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts_)
    off = 0 if high else 36
    sea = [(x, y + off) for x, y in pts_]
    land = f'<path d="M{x0},{y0} L{x0 + w},{y0} L{x0 + w},{pts_[-1][1] + off:.1f} ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in sea[::-1]) + 'Z" fill="#9ad07a"/>'
    beach = f'<path d="M{pts_[0][0]},{pts_[0][1]:.1f} ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in pts_) + f' L{x0 + w},{pts_[-1][1] + 36:.1f} ' + ' '.join(f'L{x:.1f},{y + 36:.1f}' for x, y in pts_[::-1]) + 'Z" fill="#ece3c8"/>'
    seaw = f'<path d="M{x0},{y0 + h} L{x0 + w},{y0 + h} L{x0 + w},{sea[-1][1]:.1f} ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in sea[::-1]) + f'Z" fill="{OCEAN}"/>'
    return f'<clipPath id="c{int(x0)}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#c{int(x0)})"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#9ad07a"/>{beach}{seaw}<path d="M{x0},{sea[0][1]:.1f} ' + ' '.join(f'L{x:.1f},{y:.1f}' for x, y in sea) + f'" fill="none" stroke="{INK}" stroke-width="4"/></g>' + R(x0, y0, w, h, 'none', 0, 5)
OCEAN = '#bfe3f5'
b = shore(30, 110, 350, 380, False) + shore(420, 110, 350, 380, True)
b += T(205, 530, 'Low tide') + T(595, 530, 'High tide') + T(400, 575, 'The same shore, seen from above', 's')
put('sci.planet-earth.landforms.L4', 'spot.3', b.replace('class="s"', 'class="s"') + title('A shoreline: sea edge moves'))

# ---- thread laid straight with a paper ovule at the far end
b = R(40, 140, 720, 360, '#e6d7b4', 8)
for i in range(1, 6): b += L(40, 140 + i * 60, 760, 140 + i * 60, 2, '#cdbb92')
for i in range(1, 12): b += L(40 + i * 60, 140, 40 + i * 60, 500, 2, '#cdbb92')
b += L(90, 320, 645, 320, 8, INK) + L(90, 320, 645, 320, 4, '#e8593b') + C(90, 320, 12, '#e8593b', 4)
b += el(690, 320, 40, 26, '#fff6e0') + el(690, 320, 14, 8, '#f6c744')
b += T(90, 380, 'One end', 's') + T(370, 290, 'Thread, straight along the floor', 's') + T(680, 380, 'Paper ovule', 's')
put('sci.plants.flower-parts-and-sexes.L5', 'setup.a3.1', b + title('Thread laid out straight'))

# ---- a page with a drawn leaf and a drawn flower, two lines each
b = R(120, 70, 560, 500, PAPER, 6)
b += P('M240,300 C170,240 190,150 260,110 C330,150 340,240 260,300Z', GRN, 5) + L(260, 305, 260, 135, 4) + L(260, 230, 220, 190, 3) + L(260, 200, 300, 165, 3) + L(260, 270, 300, 235, 3) + L(260, 270, 225, 240, 3)
for k in range(5):
    a = math.radians(-90 + k * 72); b += el(540 + 40 * math.cos(a), 190 + 40 * math.sin(a), 30, 20, '#ee8fb0', math.degrees(a))
b += C(540, 190, 18, YEL, 4)
for x in (260, 540):
    for y in (360, 410): b += P(f'M{x - 100},{y} C{x - 60},{y - 14} {x - 40},{y + 14} {x},{y} S{x + 70},{y - 12} {x + 100},{y}', 'none', 3, 'opacity=".8"')
put('sci.plants.plant-variety.L3', 'setup.a8.1', b + T(260, 470, 'Leaf: two lines', 's') + T(540, 470, 'Flower: two lines', 's') + title('Draw it, then describe it'))

# ---- fishing boats: wide and narrow, with waterlines
def boat(x, w, depth, col):
    top = 392 - depth
    hull = f'M{x - w / 2},{top} L{x + w / 2},{top} L{x + w / 2 - 25},{top + 60} L{x - w / 2 + 25},{top + 60}Z'
    return P(hull, col, 5) + R(x - 20, top - 50, 56, 50, '#fff6e0', 4, 4) + L(x - 60, top, x - 60, top - 100, 5) + L(x - 60, top - 100, x - 80, top - 70, 4)
b = boat(190, 230, 38, '#e8593b') + boat(580, 130, 24, '#4aa3df')
b += R(0, 392, 800, 208, '#8fcdf0', 0, 0, 'opacity=".75"') + L(0, 392, 800, 392, 4)
b += T(190, 520, 'Wide boat') + T(580, 520, 'Narrow boat') + T(400, 575, 'Each hull sits in the water to its own line', 's')
put('sci.forces.air-water-resistance.L4', 'spot.3', b + title('Boats in a harbour'))

# ---- cut-glass bowl with flashes
b = R(60, 470, 680, 30, '#8a5a34', 6) + R(60, 500, 680, 60, '#a0693a', 0, 4)
b += P('M210,250 L590,250 C590,390 500,470 400,470 C300,470 210,390 210,250Z', '#e3f4fb', 5)
for x in range(230, 600, 60): b += P(f'M{x},252 L{400 + (x - 400) * .3:.0f},468', 'none', 3, 'opacity=".6"', '#7aa8c8')
for x in (260, 320, 380, 440, 500, 560): b += P(f'M{x},252 L{x + 30},320 L{x + 60},252', 'none', 3, 'opacity=".6"', '#7aa8c8')
for y in (330, 390): b += P(f'M{250 + (y - 330) * .5},{y} L{550 - (y - 330) * .5},{y}', 'none', 3, 'opacity=".6"', '#7aa8c8')
b += P('M210,250 L590,250', 'none', 6)
def flash(x, y, s=1): return P(f'M{x},{y - 34 * s} L{x + 8 * s},{y - 8 * s} L{x + 34 * s},{y} L{x + 8 * s},{y + 8 * s} L{x},{y + 34 * s} L{x - 8 * s},{y + 8 * s} L{x - 34 * s},{y} L{x - 8 * s},{y - 8 * s}Z', '#fff3b8', 3)
b += flash(300, 330, 1) + flash(470, 380, 1.1) + flash(520, 290, .8) + flash(250, 200, 1) + flash(620, 210, .8)
put('sci.light.refraction.L4', 'spot.1', b + T(400, 590, 'Cut-glass bowl on a shelf', 's') + title('Flashes across the facets'))

# ---- dark trees at night covered in flashing dots
b = R(0, 0, 800, 600, '#1f2a5c', 0, 0)
for cx, sc in ((200, 1.0), (430, 1.25), (650, .95)):
    b += R(cx - 12 * sc, 400, 24 * sc, 140, '#2c2a3a', 0, 3) if False else f'<rect x="{cx - 12 * sc}" y="{380}" width="{24 * sc}" height="{170}" fill="#15192e"/>'
    b += f'<ellipse cx="{cx}" cy="{300}" rx="{120 * sc}" ry="{140 * sc}" fill="#15192e"/><ellipse cx="{cx - 50 * sc}" cy="{360}" rx="{70 * sc}" ry="{70 * sc}" fill="#15192e"/><ellipse cx="{cx + 50 * sc}" cy="{360}" rx="{70 * sc}" ry="{70 * sc}" fill="#15192e"/>'
    r = random.Random(int(cx))
    for _ in range(32):
        a, d = r.random() * 6.28, r.random() ** .5 * 110 * sc; x, y = cx + d * math.cos(a), 310 + d * math.sin(a) * 1.15
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#e8f46a" fill-opacity=".25"/><circle cx="{x:.0f}" cy="{y:.0f}" r="3.4" fill="#e8f46a"/>'
b += R(0, 540, 800, 60, '#0f1226', 0, 0)
put('sci.light.light-sources.L1', 'spot.4', b + DT(400, 585, 'Tiny flashing lights in the dark trees') + DT(400, 40, 'Trees full of tiny lights', 't'))

# ---- a week calendar with the sky body of each day
b = R(40, 80, 720, 480, PAPER, 8) + R(40, 80, 720, 70, RED, 8, 5) + T(400, 128, 'One week', 't').replace('class="t"', 'class="t" style="fill:#ffffff;stroke:#a33a22"')
days = [('Sun', 'sun'), ('Mon', 'moon'), ('Tue', 'mars'), ('Wed', 'mercury'), ('Thu', 'jupiter'), ('Fri', 'venus'), ('Sat', 'saturn')]
for i, (d, p) in enumerate(days):
    x = 56 + i * 100
    b += R(x, 170, 92, 360, '#fffdf5', 4, 3) + T(x + 46, 210, d, 't')
    cx, cy = x + 46, 360
    if p == 'sun': b += ''.join(L(cx + 38 * math.cos(k * .785), cy + 38 * math.sin(k * .785), cx + 52 * math.cos(k * .785), cy + 52 * math.sin(k * .785), 5, '#f2a516') for k in range(8)) + C(cx, cy, 30, '#ffd84a', 4)
    elif p == 'moon': b += C(cx, cy, 36, '#f2dc7a', 4) + C(cx + 20, cy - 8, 32, '#fffdf5', 0)
    elif p == 'saturn': b += C(cx, cy, 24, '#e8c98a', 4) + f'<ellipse cx="{cx}" cy="{cy}" rx="42" ry="10" fill="none" stroke="{INK}" stroke-width="4" transform="rotate(-18 {cx} {cy})"/>' + P(f'M{cx - 22},{cy + 3} A22,22 0 0 0 {cx + 22},{cy + 3}', 'none', 0)
    else:
        col, rr = {'mars': ('#d9573a', 18), 'mercury': ('#a8a39a', 14), 'jupiter': ('#d9a56a', 34), 'venus': ('#efd9a0', 22)}[p]
        b += C(cx, cy, rr, col, 4)
        if p == 'jupiter': b += P(f'M{cx - 31},{cy - 8} L{cx + 31},{cy - 8} M{cx - 33},{cy + 6} L{cx + 33},{cy + 6}', 'none', 3, 'opacity=".6"', '#a0693a')
    b += T(cx, 490, p.capitalize(), 's')
put('sci.sky.solar-system.L3', 'spot.3', b + title('Seven days, seven sky bodies'))

# ---- two sprays of one leaf: open at midday, folded at dusk
def spray(x, open_):
    s_ = L(x, 540, x, 150, 8, INK) + L(x, 540, x, 150, 4, '#5f8a3a')
    for k in range(7):
        y = 190 + k * 48
        for sx in (-1, 1):
            if open_: s_ += el(x + sx * 46, y, 42, 14, GRN, sx * -4)
            else: s_ += el(x + sx * 12, y + 12, 11, 30, GRN, sx * 6)
    return s_
b = spray(200, True) + spray(600, False) + T(200, 575, 'Midday: leaflets open') + T(600, 575, 'Dusk: leaflets folded') + L(400, 150, 400, 520, 3, INK, '4 10')
put('sci.health.sleep.L5', 'spot.3', b + title('The same leaf, twice'))

# ---- road at night: one light that becomes two
b = R(0, 0, 800, 600, '#1b1f3a', 0, 0) + P('M340,230 L460,230 L800,600 L0,600Z', '#3a3d4f', 0) + L(400, 230, 400, 600, 5, '#d9d2bf', '24 22')
def glow(x, y, rr): return f'<circle cx="{x}" cy="{y}" r="{rr * 2.2}" fill="#fff3b8" fill-opacity=".18"/><circle cx="{x}" cy="{y}" r="{rr * 1.4}" fill="#fff3b8" fill-opacity=".35"/><circle cx="{x}" cy="{y}" r="{rr}" fill="#fffbe0"/>'
b += glow(400, 250, 6) + glow(150, 480, 4) + glow(650, 480, 4) if False else ''
for i, (cx, y, gap, rr) in enumerate(((140, 330, 0, 14), (400, 330, 0, 14), (660, 330, 0, 14))): pass
b = R(0, 0, 800, 600, '#1b1f3a', 0, 0)
for k, (x0, w_, gap, rr, name) in enumerate(((20, 240, 6, 8, 'Far away'), (280, 240, 26, 11, 'Nearer'), (540, 240, 70, 15, 'Close'))):
    b += R(x0 + 8, 110, w_ - 16, 400, '#262b4d', 8, 3) + P(f'M{x0 + 90},250 L{x0 + w_ - 90},250 L{x0 + w_ - 12},510 L{x0 + 12},510Z', '#3a3d4f', 0)
    cx = x0 + w_ / 2
    if k == 0: b += f'<circle cx="{cx}" cy="260" r="26" fill="#fff3b8" fill-opacity=".3"/><circle cx="{cx}" cy="260" r="13" fill="#fff3b8" fill-opacity=".55"/><circle cx="{cx}" cy="260" r="5" fill="#fffbe0"/>'
    else:
        for sx in (-1, 1):
            x = cx + sx * gap * (1.0 if k == 1 else 1.1); yy = 330 if k == 1 else 400
            b += f'<circle cx="{x}" cy="{yy}" r="{rr * 2.6}" fill="#fff3b8" fill-opacity=".22"/><circle cx="{x}" cy="{yy}" r="{rr * 1.6}" fill="#fff3b8" fill-opacity=".4"/><circle cx="{x}" cy="{yy}" r="{rr}" fill="#fffbe0"/>'
    b += DT(cx, 555, name)
b += f'<text x="400" y="95" text-anchor="middle" font-family="sans-serif" font-weight="600" font-size="21" fill="#fff6e0">A car coming towards us, at three moments</text>'
put('sci.light.invisible-light.L5', 'spot.1', b + DT(400, 40, 'One light becomes two', 't'))

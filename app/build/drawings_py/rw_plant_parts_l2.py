"""Pictures for sci.plants.plant-parts.L2.  python3 app/build/drawings_py/rw_plant_parts_l2.py <out dir>   writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, arrow, INK
from l45_h4 import rect, path, dashed, thin, sun
from l5_two_strands import big, TEAL

O = sys.argv[1]; os.makedirs(O, exist_ok=True)
RED, SOIL, WATER, LEAF, STEM, WOOD, POT, CAR, BRI, CREAM, STEEL = '#d9432b', '#a9794a', '#9fd3ee', '#5fae4a', '#8cc66a', '#a98560', '#d9b27a', '#f28c28', '#6b3fa0', '#fff6e0', '#c9ced8'
def put(k, b): open(f'{O}/{k}.svg', 'w').write(wrap(b))
def b2(x, y, s, size=26, col=INK, a='middle'): return ''.join(big(x, y + i * size * 1.15, t, size, col, a) for i, t in enumerate(s.split('|')))
def lab(x, y, s, x2, y2, a='start', size=27):  # a label with a line to what it names
    w = 8 if a == 'end' else -8
    return thin(x + w, y - 9, x2, y2) + dot(x2, y2, 5) + b2(x, y, s, size, INK, a)
def rl(x, y, rx, ry, rot, f=LEAF): return el(x, y, rx, ry, f, rot) + f'<g transform="rotate({rot} {x} {y})">{thin(x - rx * .8, y, x + rx * .8, y, INK, 2)}</g>'
def carrot(x, y, s=1, rot=0): return g(rl(-10, -30, 26, 9, -110) + rl(10, -30, 26, 9, -70) + path('M-24,-8 Q0,-22 24,-8 Q20,60 0,120 Q-20,60 -24,-8Z', CAR) + thin(-14, 20, 0, 22) + thin(2, 50, 11, 48), x, y, s, rot)
def potato(x, y, s=1, rot=0): return g(path('M-50,0 Q-52,-36 -10,-36 Q50,-42 54,-4 Q54,34 6,34 Q-46,38 -50,0Z', POT) + dot(-22, -8, 4) + dot(12, 10, 4) + dot(28, -14, 4), x, y, s, rot)
def brinjal(x, y, s=1, rot=0): return g(path('M-50,-20 Q20,-48 62,-20 Q84,0 62,22 Q20,46 -50,20Z', BRI) + path('M-50,-24 L-28,-14 L-36,0 L-28,14 L-50,24 L-62,8 L-78,6 L-78,-6 L-62,-8Z', LEAF), x, y, s, rot)
def tomato(x, y, s=1): return g(el(0, 0, 44, 38, '#e23b2e') + poly([(0, -30), (-22, -44), (-6, -44), (0, -60), (6, -44), (22, -44)], LEAF), x, y, s)
def bowl(x, y, w, h, lvl=36): return path(f'M{x+lvl*.3},{y+lvl} L{x+w-lvl*.3},{y+lvl} L{x+w-50},{y+h} L{x+50},{y+h}Z', WATER) + path(f'M{x},{y} L{x+50},{y+h} L{x+w-50},{y+h} L{x+w},{y}')
def piece(x, y, w, h, f): return rect(x - w / 2, y - h / 2, w, h, f, 7)
def table(y=470): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="#e6c48f"/>' + thin(0, y, 800, y, INK, 4)
def qm(x, y, s=60): return big(x, y, '?', s, RED)
def jar(x, y, w=190, h=300): return rect(x + 4, y + 70, w - 8, h - 74, WATER, 14) + path(f'M{x},{y} L{x},{y+h-16} Q{x},{y+h} {x+16},{y+h} L{x+w-16},{y+h} Q{x+w},{y+h} {x+w},{y+h-16} L{x+w},{y}')
def money(x, top, bot, bump=None): return line([(x, top), (x, bot)], 15) + line([(x, top), (x, bot)], 8, f'stroke="{STEM}"') + rl(x - 50, top + 24, 46, 26, 20) + rl(x + 50, top + 4, 46, 26, -20) + rl(x, top - 34, 24, 40, 0) + (circ(x, bump, 11, '#6f9a4a') if bump else '')
def peg(x, y): return rect(x - 9, y, 18, 58, '#d99a5b', 4) + thin(x, y + 4, x, y + 54)
def magnifier(x, y, r): return line([(x + r * .7, y + r * .7), (x + r * 1.45, y + r * 1.45)], 20) + circ(x, y, r, 'none')
def flower4(x, y, s=1): return g(''.join(el(0, -13, 9, 13, '#f6c744', a) .replace(f'rotate({a} 0 -13)', f'rotate({a})') for a in (0, 90, 180, 270)) + circ(0, 0, 5, '#b9a22a'), x, y, s)

def arr(x1, y1, x2, y2, col=RED, w=7):  # an arrow with a small head
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; bx, by = x2 - ux * 20, y2 - uy * 20
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {bx - uy * 13},{by + ux * 13} {bx + uy * 13},{by - ux * 13}" fill="{col}"/>'

# hook and opening
put('hook', bowl(110, 190, 580, 320, 60) + ''.join(piece(x, 246, 70, 56, '#d8d2c4') for x in (230, 395, 560)) + ''.join(piece(x, 478, 70, 56, '#d8d2c4') for x in (250, 400, 550)) + b2(400, 70, 'Six pieces of vegetable,|all the same size', 32) + b2(400, 165, 'these three float', 27, TEAL) + b2(400, 425, 'these three sink', 27, TEAL) + b2(400, 565, 'Why?', 36, RED))
put('intro', table(430) + bowl(330, 210, 430, 250, 50) + el(165, 470, 150, 44, '#f4f6fa') + piece(85, 452, 46, 40, POT) + piece(140, 458, 46, 40, CAR) + piece(195, 458, 46, 40, BRI) + piece(246, 452, 46, 40, LEAF) + b2(165, 385, 'potato, carrot,|brinjal, cucumber', 25) + b2(545, 130, 'Float or sink?', 40, RED) + b2(545, 350, 'water', 28) + b2(400, 570, 'What is your guess?', 30))
# card 1: the whole plant
s = f'<rect x="0" y="455" width="800" height="145" fill="{SOIL}"/>' + thin(0, 455, 800, 455, INK, 4)
s += ''.join(line(p, 6, f'stroke="{CREAM}"') for p in ([(400, 455), (400, 585)], [(400, 480), (345, 540), (320, 585)], [(400, 490), (455, 545), (485, 580)], [(400, 520), (365, 575)], [(400, 525), (430, 580)]))
s += line([(400, 458), (400, 110)], 20) + line([(400, 458), (400, 110)], 12, f'stroke="{STEM}"')
s += rl(325, 400, 78, 30, 18) + rl(475, 385, 78, 30, -18) + rl(335, 325, 64, 24, 25)
for x, y, r in ((452, 262, 62), (348, 235, 118), (455, 205, 62)): s += f'<g transform="rotate({r} {x} {y})">' + rect(x - 8, y - 48, 16, 96, '#7fbf55', 8) + '</g>'
s += ''.join(flower4(x, y, 1.15) for x, y in ((400, 84), (352, 104), (448, 104), (372, 150), (430, 152)))
s += lab(540, 100, 'flowers', 468, 104) + lab(560, 205, 'fruits (thin pods)', 492, 190) + lab(600, 400, 'leaves', 535, 375) + lab(230, 290, 'stem', 392, 290, 'end') + lab(220, 530, 'roots', 340, 546, 'end')
s += rect(50, 130, 190, 34, '#b7dd8f', 17) + ''.join(circ(78 + k * 34, 147, 9, '#7a4a2a') for k in range(5)) + b2(145, 105, 'seeds', 27) + b2(145, 200, '(a pod cut open)', 24)
put('expl.0', s + b2(650, 560, 'mustard plant', 27, '#fff'))
# card 2: flower to fruit
def okra(x, y, L, cut=False): return path(f'M{x-22},{y} Q{x-30},{y+L*.35} {x},{y+L} Q{x+30},{y+L*.35} {x+22},{y}Z', '#d9efb8' if cut else '#6fae4a') + (''.join(circ(x + (8 if k % 2 else -8), y + 26 + k * 25, 9, '#fff') for k in range(int(L / 34))) if cut else thin(x - 8, y + 10, x - 3, y + L * .75, INK, 2) + thin(x + 8, y + 10, x + 3, y + L * .75, INK, 2)) + path(f'M{x-26},{y+2} Q{x},{y-22} {x+26},{y+2}Z', '#4d8f3a') + line([(x, y - 12), (x, y - 50)], 9, 'stroke="#4d8f3a"')
fl = ''.join(f'<g transform="rotate({a})">' + path('M0,0 Q-62,-60 -26,-108 Q0,-124 26,-108 Q62,-60 0,0Z', '#f8eda0') + '</g>' for a in range(0, 360, 72)) + circ(0, 0, 30, '#7a2f4a') + el(0, 0, 9, 9, '#f6c744')
put('expl.1', g(fl, 140, 270, .95) + arrow(262, 270, 312, 270) + '<g transform="rotate(180 400 285)">' + okra(400, 220, 130) + path('M392,350 Q384,384 402,392 Q416,380 408,350Z', '#c9a86a') + '</g>' + arrow(498, 270, 548, 270) + '<g transform="rotate(180 655 270)">' + okra(655, 150, 280, True) + '</g>' + b2(140, 430, '1. The flower|opens') + b2(400, 430, '2. A small bhindi|grows from the|middle of it') + b2(655, 470, '3. Cut open later:|seeds inside') + b2(400, 60, 'A bhindi is a fruit', 34) + lab(450, 165, 'dried petals', 404, 192, 'start', 24))
# card 3: under the soil
s = f'<rect x="0" y="250" width="800" height="350" fill="{SOIL}"/>' + thin(0, 250, 800, 250, INK, 4)
s += ''.join(rl(135 + math.sin(math.radians(a)) * 62, 250 - math.cos(math.radians(a)) * 62, 52, 13, a - 90) for a in (-50, -18, 18, 50)) + carrot(135, 262, 1.75).replace(rl(-10, -30, 26, 9, -110) + rl(10, -30, 26, 9, -70), '')
s += line([(400, 250), (400, 110)], 12, f'stroke="{STEM}"') + rl(352, 170, 50, 20, 20) + rl(448, 155, 50, 20, -20) + rl(400, 100, 20, 36, 0) + line([(400, 250), (400, 300)], 12, f'stroke="{STEM}"') + line([(400, 290), (330, 352)], 7, f'stroke="{CREAM}"') + line([(400, 290), (470, 372)], 7, f'stroke="{CREAM}"') + ''.join(line([(400, 295), (400 + d, 330 + abs(d) * -.3)], 3, f'stroke="{CREAM}"') for d in (-20, 0, 20)) + potato(325, 380, 1.1) + potato(478, 400, 1.15, 15)
s += ''.join(rl(665 + d, 165, 82, 11, 90 + d * .5, '#6fae4a') for d in (-34, 0, 34)) + ''.join(path(f'M665,{262+k*4} Q{665-k*17},{300+k*3} {665-k*16},{345} Q{665-k*14},{398-(5-k)*6} 665,{402-(5-k)*6} Q{665+k*14},{398-(5-k)*6} {665+k*16},345 Q{665+k*17},{300+k*3} 665,{262+k*4}Z', c) for k, c in ((5, '#c9648a'), (4, '#f3d3de'), (3, '#e6a3bb'), (2, '#f3d3de'), (1, '#e6a3bb'))) + ''.join(line([(665 + d * .4, 404), (665 + d, 450)], 4, f'stroke="{CREAM}"') for d in (-34, -12, 12, 34))
s += ''.join(b2(x, 520, t, 27, '#fff') for x, t in ((135, 'carrot:|a thick root'), (400, 'potatoes:|thick pieces of stem'), (665, 'onion: fat leaves|(cut open here)'))) + b2(400, 40, 'Food stored under the soil', 32)
put('expl.2', s)
# card 4: inside a leaf
s = ''.join(rect(60 + k * 68, 130, 64, 30, '#dff0c8', 8) for k in range(7)) + ''.join(rect(64 + k * 47, 166, 40, 100, LEAF, 18) for k in range(10))
s += ''.join(circ(x, y, r, '#7cc46a') for x, y, r in ((95, 305, 28), (170, 318, 24), (250, 300, 26), (335, 312, 27), (415, 300, 24), (488, 322, 28), (110, 385, 26), (192, 392, 28), (385, 388, 26), (470, 400, 27)))
s += ''.join(rect(60 + k * 68, 432, 64, 30, '#dff0c8', 8) for k in range(7) if k != 3)
s += arr(297, 545, 297, 350, TEAL)
s += lab(575, 150, 'skin of the leaf', 530, 145) + lab(575, 225, 'cells that|make food', 515, 225) + lab(575, 345, 'air spaces|(white gaps)', 440, 350) + lab(430, 515, 'tiny hole in the skin', 300, 452) + b2(280, 575, 'air goes in', 27, TEAL) + b2(400, 60, 'A leaf cut across, made much bigger', 32)
put('expl.3.0', f'<rect x="58" y="128" width="478" height="336" fill="#fff"/>' + s)
# card 5: same amount of water
def balance(cx, name, f, down):
    t = 26 if down else -26; yl, yr = 220 + t, 220 - t
    b = line([(cx, 200), (cx, 420)], 12) + rect(cx - 50, 415, 100, 18, STEEL, 6) + line([(cx - 105, yl), (cx + 105, yr)], 10) + circ(cx, 220, 12, STEEL)
    for x, y, h in ((cx - 105, yl, f), (cx + 105, yr, WATER)):
        b += thin(x, y, x - 50, y + 110) + thin(x, y, x + 50, y + 110) + rect(x - 62, y + 110, 124, 14, STEEL, 6) + rect(x - 34, y + 54, 68, 54, h, 6)
    return b + b2(cx - 105, 460 + 16, name, 24) + b2(cx + 105, 460 + 16, 'same amount|of water', 24)
put('expl.4', balance(205, 'piece of|potato', POT, True) + balance(595, 'piece of|brinjal', BRI, False) + thin(400, 110, 400, 530, '#c9b17a', 3) + b2(400, 50, 'Which side is heavier?', 34) + b2(205, 130, 'The potato is heavier.', 27, RED) + b2(595, 130, 'The water is heavier.', 27, RED) + b2(205, 570, 'So the potato sinks.', 27, TEAL) + b2(595, 570, 'So the brinjal floats.', 27, TEAL))
put('expl.4.0', bowl(90, 190, 620, 340, 56) + brinjal(290, 236, 1.35) + piece(540, 244, 18, 14, BRI) + potato(290, 486, 1.15) + piece(540, 520, 18, 14, POT) + b2(290, 145, 'big brinjal', 28) + b2(540, 145, 'tiny brinjal', 28) + thin(540, 158, 540, 228) + b2(290, 420, 'big potato', 28) + b2(540, 420, 'tiny potato', 28) + thin(540, 434, 540, 506) + b2(400, 60, 'The size changes, and what is inside stays the same', 29))
# card 6: cactus
s = f'<rect x="0" y="430" width="800" height="170" fill="#dcb878"/>' + thin(0, 430, 800, 430, INK, 4) + sun(700, 90, 36)
for dx, y in ((-330, 480), (-240, 530), (-120, 555), (120, 555), (240, 530), (330, 480)): s += f'<path d="M400,430 Q{400+dx*.3},{y-25} {400+dx},{y}" fill="none" stroke="#7a4a2a" stroke-width="7" stroke-linecap="round"/>'
s += path('M310,435 L310,190 Q310,90 400,90 Q490,90 490,190 L490,435Z', LEAF) + path('M400,112 Q470,112 470,190 L470,418 L400,418Z', '#c5ecd8') + ''.join(el(425 + (k % 2) * 24, 160 + k * 42, 8, 11, '#4aa3df') for k in range(6))
s += ''.join(thin(x, 120 + 0 * k + (80 if x != 350 else 30), x, 428, '#3f7d33', 3) for k in range(1) for x in (335, 368))
for y in range(170, 420, 48):
    for x, a in ((310, 180), (490, 0), (352, 215)): s += ''.join(thin(x, y, x + 34 * math.cos(math.radians(a + d)), y + 34 * math.sin(math.radians(a + d)), INK, 4) for d in (-28, 0, 28))
put('expl.5', s + lab(560, 190, 'spines: these|are the leaves', 522, 218) + lab(560, 330, 'stored water|(stem cut open)', 455, 330) + lab(215, 150, 'thick green|stem', 330, 190, 'end') + b2(400, 586, 'roots spread out wide, near the top of the soil', 27) + b2(440, 50, 'A cactus', 34))
# card 7: lotus
s = f'<rect x="0" y="170" width="800" height="270" fill="{WATER}"/><rect x="0" y="440" width="800" height="160" fill="#8a6a4a"/>' + thin(0, 170, 800, 170, INK, 4) + thin(0, 440, 800, 440, INK, 4)
for x, y in ((190, 166), (420, 110)): s += line([(x, y), (x, 490)], 30) + line([(x, y), (x, 490)], 22, 'stroke="#8cc66a"') + line([(x, y + 10), (x, 490)], 9, 'stroke="#ffffff"') + el(x, y, 105, 15, LEAF)
s += line([(590, 110), (590, 490)], 16) + line([(590, 110), (590, 490)], 8, 'stroke="#8cc66a"') + ''.join(el(590 + dx, 92, 15, 38, '#f4a6b8', r) for dx, r in ((-30, -40), (30, 40), (-15, -18), (15, 18), (0, 0)))
s += rect(90, 475, 250, 62, '#f0dfb8', 30) + rect(330, 475, 290, 62, '#f0dfb8', 30) + ''.join(rect(x, y, w, 11, '#fff', 5) for x, w in ((112, 205), (352, 245)) for y in (490, 511)) + ''.join(line([(x, 537), (x + d, 570)], 4, f'stroke="{CREAM}"') for x in (150, 230, 330, 420, 520) for d in (-14, 12))
s += ''.join(arr(x, a, x, a + 75, RED, 5) for x in (190, 420) for a in (215, 335))
put('expl.6.0', s + b2(300, 60, 'leaf', 27) + thin(318, 70, 370, 104) + b2(690, 90, 'flower', 27) + lab(640, 250, 'stalk', 596, 262) + lab(215, 290, 'air goes|down', 198, 300, 'start', 26) + b2(725, 480, 'stem in|the mud', 26, '#fff') + thin(672, 486, 612, 502, '#fff') + b2(720, 575, 'thin roots', 26, '#fff') + thin(650, 568, 534, 565, '#fff') + b2(720, 210, 'pond water', 25) + b2(60, 575, 'mud', 26, '#fff'))
# card 8: banyan
def ban(cx, stage):
    b = rect(cx - 112, 130, 50, 322, WOOD, 6) + path(f'M{cx-66},190 Q{cx+20},165 {cx+118},185 L{cx+118},215 Q{cx+20},200 {cx-66},235Z', WOOD) + ''.join(rl(cx - 100 + k * 42, 150 - (k % 2) * 22, 30, 17, -20 + k * 9) for k in range(6))
    x = cx + 62
    if stage == 1: b += line([(x, 208), (x + 4, 330)], 9) + line([(x, 208), (x + 4, 330)], 5, 'stroke="#d9b27a"')
    if stage == 2: b += line([(x, 208), (x, 500)], 13) + line([(x, 208), (x, 500)], 8, 'stroke="#d9b27a"') + ''.join(line([(x, 470), (x + d, 505)], 4, 'stroke="#f0dfb8"') for d in (-24, 24))
    if stage == 3: b += path(f'M{x-24},205 L{x+24},205 L{x+30},455 L{x-30},455Z', WOOD) + ''.join(line([(x + d * .5, 458), (x + d, 510)], 7, 'stroke="#d9b27a"') for d in (-44, 0, 44))
    return b
put('expl.7', f'<rect x="0" y="450" width="800" height="150" fill="{SOIL}"/>' + thin(0, 450, 800, 450, INK, 4) + ''.join(ban(128 + k * 262, k + 1) for k in range(3)) + b2(135, 545, '1. a thin root|hangs down', 26, '#fff') + b2(400, 545, '2. it reaches|the soil', 26, '#fff') + b2(665, 545, '3. years later:|a thick pillar', 26, '#fff') + b2(400, 60, 'How a prop root grows', 34))
# card 10: 19,000 square metres beside two football fields (1 m = 2 px)
def field(y): return rect(70, y, 210, 136, '#7cc46a', 2) + thin(175, y, 175, y + 136, '#fff', 4) + circ(175, y + 68, 20, 'none').replace('class="o"', 'style="stroke:#fff;stroke-width:4"') + rect(70, y + 34, 34, 68, 'none', 0).replace('class="o"', 'style="stroke:#fff;stroke-width:4"') + rect(246, y + 34, 34, 68, 'none', 0).replace('class="o"', 'style="stroke:#fff;stroke-width:4"')
put('expl.9', field(150) + field(300) + circ(560, 293, 156, '#4f9a45') + ''.join(el(560 + r * math.cos(a), 293 + r * math.sin(a), 20, 14, '#6fbf5a', k * 40) for k, (r, a) in enumerate((r, i * 6.283 / n) for r, n in ((35, 4), (80, 8), (124, 13)) for i in range(n))) + b2(175, 480, 'two football fields', 28) + b2(560, 490, 'the ground under the branches|of one banyan', 28) + b2(400, 60, 'Seen from above, drawn to the same scale', 31) + b2(400, 575, 'The real shape is not a perfect circle.', 24))
# flashcards
put('term.1', el(270, 290, 220, 130, '#f4f6fa') + ''.join(line([(130 + k * 10, 250 + k * 50), (380 + k * 10, 230 + k * 50)], 6, 'stroke="#4d8f3a"') + ''.join(el(150 + k * 10 + i * 30, 247 + k * 50 - i * 2.2 + (13 if i % 2 else -13), 13, 9, LEAF) for i in range(8)) for k in range(3)) + g(rect(-250, -13, 500, 26, '#6f9a4a', 13) + ''.join(thin(-200 + k * 50, -12, -200 + k * 50, 12, INK, 2) for k in range(9)), 480, 470, 1, -10) + b2(270, 120, 'drumstick leaves', 32) + b2(560, 545, 'drumstick', 32) + b2(400, 55, 'Both are edible', 36, TEAL))
s = rl(200, 350, 150, 74, -15, '#3f9a3a') + line([(60, 388), (20, 410)], 12, 'stroke="#3f9a3a"') + circ(230, 335, 16, 'none') + dashed([(238, 320), (400, 150)]) + dashed([(244, 346), (420, 430)]) + circ(545, 290, 180, '#fff') + '<clipPath id="c"><circle cx="545" cy="290" r="178"/></clipPath><g clip-path="url(#c)">' + ''.join(circ(385 + (k % 5) * 80 + (40 if (k // 5) % 2 else 0), 130 + (k // 5) * 80, 29, '#7cc46a') for k in range(25)) + '</g>'
put('term.4', s + b2(190, 500, 'a leaf', 32) + b2(545, 520, 'a tiny bit of the leaf, made|much bigger: green cells,|white air spaces', 28))
put('term.5', bowl(190, 170, 420, 350, 50) + circ(330, 214, 52, '#e8593b') + thin(290, 200, 370, 200, '#fff', 6) + g(el(70, 0, 34, 20, STEEL) + rect(-90, -7, 130, 14, STEEL, 6), 400, 494) + lab(640, 200, 'floats', 384, 200, 'start', 34) + lab(640, 440, 'sinks', 490, 486, 'start', 34) + b2(330, 130, 'plastic ball', 28) + b2(390, 450, 'steel spoon', 28))
# things needed
def chana(x, y, r=12): return circ(x, y, r, '#e0b878') + thin(x - 4, y - 3, x + 3, y - 6, INK, 2)
def ruler(x, y, n=15, u=24): return rect(x - 12, y, n * u + 24, 56, '#f6c744', 4) + ''.join(thin(x + k * u, y, x + k * u, y + (22 if k % 5 == 0 else 12)) for k in range(n + 1)) + ''.join(big(x + k * u, y + 46, str(k), 24) for k in range(0, n + 1, 5))
put('flow.e2', ''.join(chana(110 + (k % 5) * 42, 160 + (k // 5) * 38, 14) for k in range(20)) + b2(194, 350, '20 dry chana', 28) + ''.join(path(f'M{x-85},170 Q{x-70},290 {x},290 Q{x+70},290 {x+85},170Z', STEEL) for x in (430, 650)) + b2(540, 350, 'two small bowls', 28) + ruler(90, 430) + b2(270, 535, 'ruler with centimetres', 28) + path('M590,410 L710,410 L698,490 L602,490Z', WATER) + path('M585,395 L715,395 L698,495 L602,495Z') + b2(650, 535, 'half a cup of water', 28) + b2(400, 70, 'What you need', 34))
put('flow.p1', b2(400, 70, 'What you need', 34) + jar(70, 180, 170, 260).replace(rect(74, 250, 162, 186, WATER, 14), '') + b2(155, 490, 'clear jar', 28) + money(360, 220, 430, 380) + lab(395, 430, 'small bump', 370, 383, 'start', 25) + b2(370, 490, 'money plant stem', 28) + b2(503, 300, 'or', 30) + ''.join(line([(x, 440), (x, 190)], 8, 'stroke="#4d8f3a"') + ''.join(rl(x + d * 24, y, 22, 13, d * -25, '#4f9a45') for y in (210, 265, 320) for d in (-1, 1)) for x in (605, 715)) + b2(660, 490, 'two stems of mint', 28) + b2(400, 560, 'and tap water', 28))
# steps
six = ('root', 'stem', 'leaf', 'flower', 'fruit', 'seed')
def papers(y): return ''.join(rect(28 + k * 126, y, 112, 120, '#fff', 4) + big(84 + k * 126, y + 40, t, 27) for k, t in enumerate(six))
def hand2(x, y): return path(f'M{x-40},{y+150} L{x-34},{y+50} Q{x-66},{y+20} {x-50},{y-6} Q{x-36},{y-14} {x-26},{y+14} L{x+30},{y+14} Q{x+44},{y-16} {x+56},{y-4} Q{x+66},{y+26} {x+34},{y+54} L{x+40},{y+150}Z', '#c68a5e')
put('setup.a1.1', papers(60) + hand2(230, 400) + tomato(232, 378, 1.1) + b2(232, 290, 'Which paper?', 30, RED) + carrot(520, 385, .8, 30) + brinjal(640, 385, .8, -20) + potato(590, 400, .7) + path('M450,410 L750,410 L715,550 L485,550Z', '#c99a5a') + thin(462, 455, 738, 455) + thin(474, 500, 726, 500) + b2(600, 585, 'vegetable basket', 26))
put('setup.a1.2', rect(80, 130, 640, 340, '#e6c48f', 24) + tomato(330, 320, 2.5) + dashed([(330, 205), (330, 440)], '#fff', 6) + g(path('M0,-16 L190,-16 Q176,18 0,18Z', '#e3e8ee') + rect(-100, -16, 104, 34, '#8a5a34', 10), 560, 330, .8, 100) + b2(400, 80, 'A grown-up cuts here', 34) + b2(400, 530, 'What will you see inside?', 32, RED))
cl = path('M-9,-20 L9,-20 L6,110 L0,122 L-6,110Z', '#6b4226') + circ(0, -44, 20, '#8a5a34') + ''.join(path(f'M{a*6},-22 Q{a*34},-34 {a*32},-56 Q{a*16},-44 {a*6},-22Z', '#6b4226') for a in (-1, 1))
s = g(cl, 130, 240, 1.15) + g(rect(-95, -24, 190, 48, '#b5713c', 20) + thin(-85, -4, 85, -4, '#7a4a2a') + path('M95,-20 Q70,0 95,20', 'none'), 320, 250, .9, -40) + g(path('M-90,-10 Q0,-44 84,10 Q0,26 -90,-10Z', '#b82a1e') + line([(-90, -10), (-122, -22)], 9, 'stroke="#6f8a3a"'), 545, 250, .85) + ''.join(circ(665 + (k % 4) * 28, 215 + (k // 4) * 32, 10, '#4a2f20') for k in range(11))
put('setup.a2.1', s + ''.join(b2(x, 420, t, 27) + qm(x, 510, 54) for x, t in ((130, 'clove'), (320, 'cinnamon'), (535, 'red chilli'), (705, 'mustard'))) + b2(400, 80, 'Which plant part was each one?', 34))
# a3: three plants to colour
P = lambda d, w=4: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
s = ''.join(rect(25 + k * 255, 90, 240, 360, '#fff', 4) for k in range(3)) + ''.join(big(145 + k * 255, 70, t, 30) for k, t in enumerate(('cactus', 'lotus', 'banyan')))
s += P('M110,370 L110,200 Q110,150 145,150 Q180,150 180,200 L180,370') + thin(30, 370, 260, 370) + ''.join(P(f'M145,370 Q{145+d*.4},{395} {145+d},{404+abs(d)*-.05}') for d in (-100, -55, 55, 100)) + ''.join(P(f'M{x},{y} l{a*16},-8 M{x},{y} l{a*16},8') for y in (200, 245, 290, 335) for x, a in ((110, -1), (180, 1)))
s += P('M285,200 Q330,190 345,200 T400,200 T455,200 T515,200', 3) + thin(285, 370, 515, 370) + el(350, 196, 52, 10, '#fff') + el(450, 160, 48, 10, '#fff') + P('M350,206 L350,385 M450,170 L450,385') + rect(315, 385, 175, 32, '#fff', 15) + ''.join(P(f'M{x},417 l-6,20 M{x},417 l8,20', 3) for x in (340, 400, 460))
s += thin(540, 370, 770, 370) + P('M636,370 L640,260 L565,240 M674,370 L670,260 L748,240 M640,262 L640,230 M670,262 L670,230') + ''.join(circ(x, y, 32, '#fff') for x, y in ((575, 212), (620, 190), (660, 180), (702, 190), (742, 212))) + P('M580,246 L580,368 M730,246 L730,368 M600,252 L600,330') + P('M650,370 l-30,40 M655,370 l0,45 M660,370 l30,40')
put('setup.a3.0', s + ''.join(g(rect(-60, -15, 120, 30, c, 4) + poly([(60, -15), (88, 0), (60, 15)], c), x, 500) + b2(x + 5, 560, t, 27) for x, c, t in ((140, '#8a5a34', 'roots'), (395, CAR, 'stems'), (650, LEAF, 'leaves'))))
def kid(shirt, arms, skin='#b87a50', hair='#2a2030'): return circ(0, -118, 30, skin) + path('M-31,-120 Q-30,-154 0,-154 Q30,-154 31,-120 Q10,-138 -31,-120Z', hair) + dot(-10, -114, 3) + dot(10, -114, 3) + P('M-8,-102 Q0,-96 8,-102', 3) + ''.join(line(a, 20) + line(a, 13, f'stroke="{skin}"') for a in arms) + ''.join(line([(x, 20), (x, 104)], 24) + line([(x, 20), (x, 104)], 17, 'stroke="#4a6fa5"') for x in (-14, 14)) + rect(-32, -84, 64, 112, shirt, 16)
bf = ''.join(P(f'M{x},-62 l{d},34', 5) for x in (-132, 132) for d in (-10, 0, 10))
put('setup.a3.1', table(440) + g(kid('#e8593b', ([(-34, -66), (-42, 20)], [(34, -66), (42, 20)])), 130, 350, 1.1) + g(kid('#f2b632', ([(-28, -66), (-30, -140 + 74), (-95, -66)], [(28, -66), (95, -66)]), '#9c6440'), 385, 512, .8, -90) + g(kid('#4aa37a', ([(-28, -66), (-132, -66)], [(28, -66), (132, -66)]), '#c68a5e') + bf, 635, 350, 1) + b2(130, 560, 'cactus', 30) + b2(590, 560, 'banyan', 30) + b2(385, 400, 'lotus', 30))
slc = circ(0, 0, 70, '#f0e2c0') + ''.join(el(40 * math.cos(k * .785), 40 * math.sin(k * .785), 11, 11, '#8a7a5a') for k in range(8)) + circ(0, 0, 9, '#8a7a5a')
put('setup.a4.1', bowl(160, 290, 480, 240, 50) + g(slc, 400, 140, 1.1) + arr(400, 228, 400, 285) + qm(560, 170, 90) + b2(400, 575, 'Float or sink? Count to 10.', 32) + b2(200, 150, 'slice of|lotus stem', 28))
rows = ('potato', 'carrot', 'brinjal', 'cucumber', 'palak leaf', 'dry chana')
s = ''.join(rect(40 + x, 90, w, 70, '#f6e3b0', 0) + b2(40 + x + w / 2, 120 if '|' in t else 134, t, 25) for x, w, t in ((0, 190, 'Food'), (190, 170, 'My guess|F or S'), (360, 190, 'What|happened'), (550, 170, 'Tiny piece|F or S')))
s += ''.join(rect(40 + x, 160 + r * 62, w, 62, '#fff', 0) for r in range(6) for x, w in ((0, 190), (190, 170), (360, 190), (550, 170))) + ''.join(big(135, 200 + r * 62, t, 26) for r, t in enumerate(rows)) + ''.join(big(675, 200 + r * 62, 'not tested', 23, '#8f8f98') for r in (1, 3, 4, 5))
put('setup.e1.5', s + b2(400, 60, 'F = float     S = sink', 30) + b2(400, 575, 'Was your guess the same as what happened?', 28, RED))
ic = (carrot(0, -20, .45), line([(0, 40), (0, -40)], 16) + line([(0, 40), (0, -40)], 9, f'stroke="{STEM}"') + thin(-7, 10, 7, 10) + thin(-7, -14, 7, -14), rl(0, 0, 38, 20, -40), flower4(0, 0, 1.9), tomato(0, 6, .8), ''.join(el(x, y, 9, 13, '#8a5a34', 20) for x, y in ((-16, 4), (14, -10), (8, 22))))
def pcards(y): return ''.join(rect(28 + k * 126, y, 112, 150, '#fff', 10) + g(ic[k], 84 + k * 126, y + 60) + big(84 + k * 126, y + 136, t, 27) for k, t in enumerate(six))
put('setup.g1.0', pcards(100) + b2(400, 60, '6 part cards in a row', 30) + ''.join(rect(330 - k * 5, 330 - k * 5, 130, 170, '#fff', 10) for k in range(5)) + g(brinjal(0, 0, .6), 378, 385) + big(375, 455, 'Brinjal'.replace('Brinjal', 'Bhindi'), 27).replace('Bhindi', '18 foods') + b2(395, 550, 'food cards, food side up: don\'t look at the back yet', 27))
put('setup.g1.2', pcards(110) + ''.join(rect(28 + k * 126, 285, 112, 150, 'none', 10).replace('class="o"', 'style="stroke:#8f8f98;stroke-width:3;stroke-dasharray:9 8"') + qm(84 + k * 126, 380, 56) for k in range(6)) + b2(400, 65, 'Put every food card under its part', 30) + b2(400, 510, 'How many are there under each part?', 32, RED))
def dayjar(x): return jar(x, 190, 190, 310) + money(x + 95, 150, 440, 370)
put('setup.p1.1', table(480) + dayjar(200) + magnifier(295, 375, 82) + lab(470, 330, 'look here, at the part|under the water', 376, 362, 'start', 28) + b2(560, 200, 'Day 5', 44, TEAL) + b2(560, 255, 'Has anything changed?', 28, RED) + b2(400, 560, 'Then change the water.', 30))
put('setup.p1.2', table(520) + rect(130, 60, 430, 480, '#fff', 8) + thin(170, 60, 170, 540, RED, 2) + big(360, 115, 'Day 9', 40, TEAL) + rect(200, 145, 320, 270, '#f7f3e8', 4) + b2(360, 275, 'draw your stem|here', 28, '#77788a') + b2(345, 480, 'number of roots:', 28) + thin(465, 485, 530, 485) + g(rect(-110, -14, 190, 28, '#f6c744', 2) + poly([(80, -14), (116, 0), (80, 14)], '#f0dfb8') + rect(-130, -14, 24, 28, '#f4a6b8', 2), 660, 350, 1, 115))
put('setup.p1.3', b2(400, 75, 'Put your three photos next to each other', 32) + ''.join(rect(35 + k * 250, 120, 230, 320, '#fff', 4) + rect(50 + k * 250, 135, 200, 235, '#dfeef5', 2) + g(path('M-45,-25 L-20,-25 L-10,-42 L16,-42 L26,-25 L50,-25 L50,38 L-45,38Z', STEEL) + circ(2, 6, 22, '#fff') + circ(2, 6, 11, '#4a4f66'), 150 + k * 250, 255) + big(150 + k * 250, 418, f'Day {n}', 34, TEAL) for k, n in enumerate((1, 9, 14))) + b2(400, 520, 'Where on the stem did the roots come out?', 32, RED))
# the paper banyan
def tree(droop, props=()):
    b = table(450) + path('M90,250 L210,250 L225,450 L75,450Z', STEEL) + rect(60, 205, 180, 45, '#4a6fa5', 4) + thin(70, 240, 230, 240, '#fff', 4)
    br = 'M205,290 Q480,285 680,390' if droop else 'M205,290 L680,290'
    b += f'<path d="{br}" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path d="{br}" fill="none" stroke="#f4f1e6" stroke-width="30" stroke-linecap="round"/>'
    b += ''.join(rect(x - 9, 309, 18, 141, '#f4f1e6', 4) + rect(x - 24, 282, 48, 32, '#f6e3b0', 3) for x in props) + rect(190, 268, 46, 46, '#f6e3b0', 3)
    return b + peg(668, 392 if droop else 296)
T = lambda: b2(150, 180, 'heavy book', 27) + b2(150, 490, 'steel tumbler|(the trunk)', 27)
put('setup.c1.0', tree(True) + T() + b2(450, 250, 'paper branch, at least 40 cm', 27) + lab(300, 385, 'tape', 218, 305, 'start', 27) + b2(640, 500, 'clothes peg', 27) + b2(400, 70, 'One very long branch', 34))
put('setup.c1.1', tree(False, (420, 600)) + T() + b2(510, 490, 'paper prop roots, taped to the branch|and standing on the table', 26) + b2(700, 250, 'peg', 27) + b2(400, 70, 'Hold the branch up from below', 34))
put('setup.c1.2', tree(False, (420, 600)) + T() + thin(225, 130, 225, 262, RED, 4) + thin(698, 130, 698, 262, RED, 4) + rect(225, 100, 473, 40, '#f6c744', 3) + ''.join(thin(225 + k * 23.6, 100, 225 + k * 23.6, 112 + (6 if k % 5 == 0 else 0)) for k in range(21)) + b2(460, 75, 'measure from the trunk to the end', 28, RED) + b2(510, 510, 'How many prop roots?', 30, RED))
# card 9: why the drop rolls off; a slice of lotus stem; a potato with shoots
put('expl.8', ''.join(path(f'M{x},470 Q{x+10},390 {x+27},388 Q{x+44},390 {x+54},470Z', LEAF) for x in range(-20, 800, 62)) + f'<rect x="0" y="466" width="800" height="134" fill="{LEAF}"/>' + ''.join(path(f'M{x+12},404 Q{x+27},372 {x+42},404', 'none', 7, '#f6c744') for x in range(-20, 800, 62)) + path('M345,386 C225,350 215,140 400,135 C585,140 575,350 455,386Z', WATER) + b2(400, 265, 'drop of water', 30) + lab(625, 250, 'wax on|every bump', 565, 384) + b2(400, 540, 'top of the lotus leaf', 30, '#fff') + b2(400, 60, 'A drop on a lotus leaf, made much bigger', 32) + b2(125, 300, 'The drop touches|only the tips', 26))
put('expl.6.1', circ(400, 320, 205, '#f0e2c0') + circ(400, 320, 190, '#f8f0d8') + ''.join(el(400 + 122 * math.sin(k * .785), 320 - 122 * math.cos(k * .785), 24, 36, '#6b5a44', k * 45) for k in range(8)) + circ(400, 320, 15, '#6b5a44') + lab(640, 200, 'air tunnel', 508, 233) + lab(640, 430, 'stored food|is in the|white part', 560, 372) + b2(400, 60, 'A slice of lotus stem', 34))
put('expl.2.0', potato(360, 360, 3.6).replace(dot(-22, -8, 4) + dot(12, 10, 4) + dot(28, -14, 4), '') + ''.join(el(x, y, 22, 13, '#b98a50') for x, y in ((280, 240), (430, 232), (530, 330), (300, 400), (440, 420))) + ''.join(path(f'M{x-13},{y} Q{x-12},{y-70} {x},{y-95} Q{x+12},{y-70} {x+13},{y}Z', '#b7dd8f') + rl(x - 15, y - 92, 20, 9, 40) + rl(x + 15, y - 92, 20, 9, -40) for x, y in ((280, 240), (430, 232))) + lab(600, 170, 'new shoot', 442, 180) + lab(620, 300, 'eye', 548, 326) + b2(400, 560, 'Shoots grow out of the eyes, as they do on a stem', 28) + b2(400, 60, 'A potato that has started to grow', 32))

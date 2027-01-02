"""Pictures for sci.plants.photosynthesis.L4: leaf jobs, pond oxygen, graphs, stomata, C4 and CAM, the carbon cycle, and steps.
python3 app/build/drawings_py/rw_photosynthesis_l4.py <out dir>   writes <slot key>.svg"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big

O2, CO2, SUGAR, GREEN, DARK, SKY, NIGHT, WATER, RED, ORANGE, SOIL = '#2f8fe0', '#6b6b75', '#f6c744', '#5fae4a', '#2f7d3a', '#cdeafc', '#2b3566', '#a9dcf2', '#c8362e', '#f0903c', '#8a5a34'
BROWN, CREAM = '#b0764a', '#fffdf5'
out = {}
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def box(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def W(x, y, s, size=26, a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:700 {size}px sans-serif;fill:#fff">{s}</text>'
def t(x, y, s, size=26, col=INK, a='middle'): return ''.join(big(x, y + k * (size + 6), p, size, col, a) for k, p in enumerate(s.split('|')))
def ar(x1, y1, x2, y2, col=INK, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.4
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = [(x2, y2), (bx + h * .6 * math.sin(a), by - h * .6 * math.cos(a)), (bx - h * .6 * math.sin(a), by + h * .6 * math.cos(a))]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def sun(x, y, r=36): return ''.join(thin(x + math.cos(k * .785) * r * 1.3, y + math.sin(k * .785) * r * 1.3, x + math.cos(k * .785) * r * 1.7, y + math.sin(k * .785) * r * 1.7, ORANGE, 5) for k in range(8)) + circ(x, y, r, '#ffd24a')
def moon(x, y, r=36): return path(f'M{x},{y-r} A{r},{r} 0 1 0 {x+r},{y+r*.3} A{r*.8},{r*.8} 0 0 1 {x},{y-r} Z', '#ffe79a')
def gas(x, y, c=O2, r=11): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2.5"/>'
def leaf(cx, cy, rx, ry, f=GREEN):
    b = path(f'M{cx-rx},{cy} Q{cx},{cy-2*ry} {cx+rx},{cy} Q{cx},{cy+2*ry} {cx-rx},{cy} Z', f) + thin(cx - rx, cy, cx + rx, cy, DARK, 4)
    for k in range(-3, 3):
        x = cx + k * rx / 4; h = ry * .55 * (1 - (abs(k + .5) / 4))
        b += thin(x, cy, x + rx * .14, cy - h, DARK, 3) + thin(x, cy, x + rx * .14, cy + h, DARK, 3)
    return b
def fish(x, y, s=1, f=ORANGE, up=False, flip=1):
    b = poly([(-38, 0), (-66, -20), (-66, 20)], f) + el(0, 0, 44, 22, f) + dot(24, -5, 4.5) + (circ(45, 0, 6, '#7a2a1a') if up else '')
    return f'<g transform="translate({x} {y}) rotate({-50 if up else 0}) scale({s * flip} {s})">{b}</g>'
def weed(x, y, h, f=DARK):
    return path(f'M{x},{y} q-14,{-h/3} 0,{-h*.5} q14,{-h/4} 0,{-h*.5}', w=6, col=f) + ''.join(el(x + (-1) ** k * 12, y - h * (k + 1) / 6, 14, 6, GREEN, (-1) ** k * -28) for k in range(5))
def jar(x, y, w, h, f, lid=True, lab='', top=14):
    b = rect(x, y, w, h, '#f4fbff', 12) + box(x + 4, y + top + 8, w - 8, h - top - 14, f) + rect(x, y, w, h, 'none', 12)
    return b + (rect(x - 5, y - 20, w + 10, 24, '#c9ccd6', 5) if lid else '') + (t(x + w / 2, y + h + 34, lab, 28) if lab else '')
def cup(x, y, w, h, f, s=''):
    return path(f'M{x},{y} L{x+w},{y} L{x+w*.86},{y+h} L{x+w*.14},{y+h} Z', f) + (t(x + w / 2, y + h + 34, s, 26) if s else '')
def axes(x0, y0, x1, y1): return ar(x0, y0, x1, y0, INK, 5) + ar(x0, y0, x0, y1, INK, 5)
def side(x, y, s, size=25): return f'<g transform="translate({x} {y}) rotate(-90)">{big(0, 0, s, size)}</g>'
def smooth(pts, col, w=7):
    d = f'M{pts[0][0]},{pts[0][1]}'
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        d += f' C{p1[0]+(p2[0]-p0[0])/6:.0f},{p1[1]+(p2[1]-p0[1])/6:.0f} {p2[0]-(p3[0]-p1[0])/6:.0f},{p2[1]-(p3[1]-p1[1])/6:.0f} {p2[0]},{p2[1]}'
    return path(d, w=w, col=col)
def chloro(x, y, r=0, s=1): return el(x, y, 30 * s, 17 * s, '#3f9a45', r) + el(x, y, 15 * s, 6 * s, '#8fd07a', r)
def mito(x, y, r=0, s=1): return el(x, y, 17 * s, 9 * s, ORANGE, r)
def note(title, rows):
    b = rect(130, 60, 540, 490, CREAM) + ''.join(circ(130, y, 9, '#c9ccd6') for y in range(100, 540, 60)) + t(400, 110, title, 30)
    for k, r in enumerate(rows):
        y = 175 + k * 125
        b += t(170, y, r, 28, '#0f766e', 'start') + thin(170, y + 42, 630, y + 42, '#9db7d6', 3) + thin(170, y + 80, 630, y + 80, '#9db7d6', 3)
    return b
def qm(x, y, s=90): return big(x, y, '?', s, RED)

# --- opening
def hook():
    b = bg('#f6c9a0') + box(0, 0, 800, 120, '#8b87b8') + box(0, 120, 800, 70, '#d9a7a8') + box(0, 250, 800, 350, '#5f9f6a') + el(400, 255, 380, 16, '#8fc48f')
    b += path('M0,250 L0,215 Q120,190 240,222 T520,212 T800,220 L800,250 Z', '#3c5b46')
    for x in (70, 150, 300, 430, 590, 690, 750): b += weed(x, 600, 170 + x % 90)
    return b + ''.join(fish(x, 292, 1, '#b9c4cc', True) for x in (130, 260, 385, 520, 660)) + t(400, 60, 'Just before sunrise', 30)
out['hook'] = hook()
# --- cards
out['expl.0.0'] = (sun(110, 90) + ar(165, 140, 290, 235, ORANGE) + t(205, 88, 'light', 28, a='start') + leaf(400, 300, 190, 75) + ar(60, 300, 200, 300, CO2) + ''.join(gas(x, 262, CO2) for x in (80, 115, 150)) + t(28, 350, 'carbon dioxide', 27, a='start')
    + ar(400, 520, 400, 392, '#2b7fb8') + t(400, 556, 'water from the roots', 27) + ar(600, 270, 730, 180, O2) + ''.join(gas(x, y) for x, y in ((625, 205), (660, 180), (695, 156))) + t(770, 120, 'oxygen out', 27, a='end')
    + rect(620, 350, 120, 62, SUGAR) + t(680, 391, 'sugar', 28) + ar(560, 345, 615, 372, '#c08a10') + t(680, 448, 'stays in the plant', 24))
out['expl.0.1'] = (circ(400, 290, 145, '#f8e2c6') + t(400, 205, 'a living cell', 27) + el(400, 290, 74, 38, ORANGE) + t(400, 372, 'sugar is', 25) + t(400, 402, 'broken down', 25)
    + rect(40, 180, 120, 62, SUGAR) + t(100, 221, 'sugar', 28) + ar(165, 218, 262, 255, '#c08a10') + ''.join(gas(x, 370) for x in (60, 95, 130)) + ar(150, 365, 262, 322, O2) + t(95, 420, 'oxygen', 28)
    + ar(540, 230, 640, 180, RED) + t(700, 165, 'energy', 30, RED) + ar(548, 300, 640, 300, CO2) + ''.join(gas(x, 300, CO2) for x in (665, 700, 735)) + t(690, 350, 'carbon dioxide', 27) + ar(535, 350, 620, 430, '#2b7fb8') + t(680, 462, 'water', 28)
    + t(400, 530, 'In leaves, roots, flowers and in you, day and night', 27))
def noon(day):
    b = bg(SKY if day else NIGHT); T = t if day else (lambda x, y, s, z=26, **k: W(x, y, s, z))
    b += sun(100, 90) if day else moon(100, 90, 42)
    b += leaf(400, 310, 240, 105) + T(400, 70, 'Noon, bright sun' if day else 'Midnight, no light', 32)
    if day:
        b += ''.join(gas(245 + k * 34, 285) for k in range(9)) + gas(400, 345, O2) + big(430, 353, '1 used', 24, a='start') + big(400, 248, '10 made', 26)
        b += ar(640, 290, 740, 220, O2, 10) + ''.join(gas(600 + (k % 5) * 32, 120 + (k // 5) * 32) for k in range(9)) + t(665, 92, '9 go out', 28)
    else:
        b += big(400, 290, '0 made', 26) + gas(400, 330) + big(430, 338, '1 used', 24, a='start') + gas(110, 240) + ar(135, 255, 245, 300, '#8cc8ff', 10) + W(125, 205, '1 comes in', 28)
    return b + gas(290, 503) + T(320, 512, 'one bit of oxygen', 26, a='start') if day else b + gas(270, 503) + W(300, 512, 'one bit of oxygen', 26, 'start')
out['expl.1.0'], out['expl.1.1'] = noon(True), noon(False)
LAD = ('#5a6fc4', '#7767c0', '#9560b6', '#b65fa8', '#d65f96')
out['expl.2.0'] = t(400, 80, 'The same cabbage water, with more and more acid', 28) + ''.join(cup(50 + k * 145, 190, 120, 190, c) for k, c in enumerate(LAD)) + ar(90, 440, 710, 440, RED, 10) + t(90, 490, 'no acid', 28, a='start') + t(710, 490, 'most acid', 28, a='end')
random.seed(3)
def scat(n, x, y, w, h, c, r=10): 
    p = []
    while len(p) < n:
        q = (random.randint(x, x + w), random.randint(y, y + h))
        if all(math.dist(q, z) > 2.6 * r for z in p): p.append(q)
    return ''.join(gas(a, b_, c, r) for a, b_ in p)
out['expl.2.1'] = (t(210, 90, 'bluer', 34, '#3f50a8') + t(590, 90, 'pinker', 34, '#a8326e') + cup(90, 130, 240, 300, '#6d6cc2') + cup(470, 130, 240, 300, '#cf63a0') + scat(3, 145, 170, 130, 220, '#d9d9e2') + scat(16, 525, 170, 130, 220, '#d9d9e2')
    + t(210, 480, 'less carbon dioxide', 27) + t(590, 480, 'more carbon dioxide', 27) + gas(262, 541, '#d9d9e2', 10) + t(284, 550, 'carbon dioxide', 25, a='start'))
def cellpic(green):
    if green: b = rect(60, 70, 480, 440, '#d9efc0', 24) + rect(74, 84, 452, 412, '#eaf7dc', 18) + el(300, 290, 135, 95, '#cfe6fa') + t(300, 282, 'watery', 24) + t(300, 312, 'space', 24)
    else: b = el(300, 290, 245, 215, '#fbdcd6')
    b += circ(430 if green else 300, 420 if green else 290, 44, '#b79ad8')
    if green:
        b += ''.join(chloro(x, y, r) for x, y, r in ((130, 140, 20), (225, 130, -8), (325, 125, 10), (425, 140, -15), (480, 220, 80), (485, 320, 95), (120, 240, 85), (115, 345, 95), (150, 440, -20), (255, 455, 5)))
        ms = ((178, 168), (278, 165), (378, 168), (340, 445), (175, 390), (440, 265), (470, 168), (205, 455))
    else: ms = ((180, 190), (270, 150), (380, 170), (450, 250), (470, 340), (410, 430), (300, 440), (190, 410), (130, 320), (140, 240), (230, 300), (385, 320))
    b += ''.join(mito(x, y, (k * 47) % 180) for k, (x, y) in enumerate(ms))
    if green: b += thin(512, 212, 570, 180) + t(575, 160, 'chloroplast:|sugar is|made here', 25, DARK, 'start') + thin(458, 268, 570, 320) + t(575, 325, 'mitochondrion:|sugar is|broken down|here', 25, '#b45a10', 'start') + thin(474, 425, 570, 478) + t(575, 490, 'nucleus', 25, a='start') + t(300, 560, 'one cell of a leaf', 30)
    else: b += thin(486, 338, 570, 310) + t(575, 290, 'mitochondrion:|sugar is|broken down|here', 25, '#b45a10', 'start') + thin(342, 280, 570, 190) + t(575, 190, 'nucleus', 25, a='start') + t(300, 560, 'one of your cells', 30)
    return b
out['expl.3.0'], out['expl.3.1'] = cellpic(True), cellpic(False)
out['term.2'] = cellpic(True); out['term.3'] = cellpic(False)
def engel():
    cs = (('red', '#e8453c', 16), ('yellow', '#f4d03c', 5), ('green', '#54b848', 2), ('blue', '#3f6fd8', 14)); b = ''
    random.seed(5)
    for k, (n, c, m) in enumerate(cs):
        x = 40 + k * 180
        b += f'<polygon points="{x+30},90 {x+150},90 {x+180},440 {x},440" fill="{c}" opacity=".38"/>' + t(x + 90, 72, n, 30)
        for j in range(m):
            px, s = x + random.randint(10, 168), random.choice((-1, 1)); py = 290 + s * random.randint(44, 88)
            b += f'<ellipse cx="{px}" cy="{py}" rx="11" ry="5" fill="{INK}" transform="rotate({random.randint(0,170)} {px} {py})"/>'
    b += rect(40, 262, 720, 56, '#8fcf6c', 26) + ''.join(thin(x, 264, x, 316, DARK, 3) for x in range(130, 760, 90)) + ''.join(chloro(x, 290, 0, .8) for x in range(85, 760, 90))
    return b + t(400, 490, 'the long green thread is algae', 27) + dot(240, 534, 7) + t(262, 543, 'small black marks are bacteria', 25, a='start')
out['expl.4.0'] = engel()
G = lambda pts: smooth(pts, '#0f766e')
out['expl.5.0'] = (axes(110, 500, 740, 70) + dashed([(110, 340), (720, 340)], INK, 4) + G([(112, 420), (180, 400), (260, 340), (380, 220), (500, 160), (620, 145), (710, 143)]) + circ(260, 340, 13, RED)
    + t(300, 385, 'compensation point', 27, RED, 'start') + t(470, 120, 'oxygen goes out', 27) + t(125, 462, 'oxygen comes in', 25, a='start') + t(560, 330, 'making = using', 25) + t(140, 545, 'dark', 27) + t(690, 545, 'bright', 27) + t(410, 545, 'more light', 27) + side(68, 290, 'oxygen in or out'))
def pond(day):
    b = bg(SKY if day else NIGHT) + box(0, 190, 800, 330, '#7cc79a' if day else '#3e6b66') + box(0, 520, 800, 80, SOIL) + (sun(100, 85) if day else moon(100, 85, 40))
    b += ''.join(weed(x, 525, h) for x, h in ((70, 190), (150, 230), (640, 220), (730, 180))) + fish(360, 300, 1.1) + fish(500, 410, 1.1, flip=-1)
    random.seed(7)
    b += scat(20 if day else 5, 210, 225, 380, 260, O2, 9)
    if day: b += ar(150, 290, 205, 240, O2) + ar(640, 300, 590, 240, O2) + t(480, 70, 'plants and algae make oxygen', 28) + t(480, 110, 'everybody uses some', 28) + W(400, 572, 'mud with bacteria')
    else: b += W(480, 70, 'nobody makes oxygen', 28) + W(480, 110, 'everybody uses it', 28) + W(60, 555, 'plants', 25, 'start') + W(400, 555, 'bacteria in the mud', 25) + W(740, 555, 'plants', 25, 'end') + big(430, 365, 'fish', 25)
    return b + gas(600, 150) + (t if day else W)(622, 159, 'oxygen', 25, a='start')
out['expl.6.0'], out['expl.6.1'] = pond(True), pond(False)
def daygraph():
    X = lambda h: 120 + (h - 6) * 24.6; v = ((6, 3), (9, 4.5), (12, 7), (15, 9), (18, 8), (21, 6.5), (24, 5), (27, 3.8), (30, 2.8)); Y = lambda o: 480 - o * 38
    b = box(X(18), 90, X(30) - X(18), 390, '#c9cfe8') + axes(120, 480, 745, 80) + smooth([(X(h), Y(o)) for h, o in v], '#2f6fc0')
    b += t(X(12), 118, 'day', 28) + t(X(25), 118, 'night', 28) + ''.join(thin(X(h), 480, X(h), 492) + t(X(h), 520, s, 24) for h, s in ((6, '6 am'), (12, 'noon'), (18, '6 pm'), (24, 'midnight'), (30, '6 am')))
    return b + circ(X(15), Y(9), 10, RED) + big(X(15) + 24, Y(9) - 6, 'highest', 26, RED, 'start') + circ(X(30), Y(2.8), 10, RED) + big(X(30) - 26, Y(2.8) + 36, 'lowest', 26, RED, 'end') + side(75, 290, 'oxygen in the water') + t(430, 570, 'time', 26)
out['expl.6.2'] = daygraph()
random.seed(9)
out['expl.7.0'] = (cup(100, 140, 230, 320, '#bfe4f7') + cup(470, 140, 230, 320, '#f8dcc8') + scat(24, 150, 180, 130, 250, O2) + scat(12, 520, 190, 130, 240, O2) + ''.join(ar(x, 130, x, 70, O2, 5) for x in (545, 625)) + t(585, 52, 'some gets away', 25)
    + t(215, 500, 'cold water', 30) + t(585, 500, 'warm water', 30) + gas(280, 552) + t(302, 561, 'oxygen', 26, a='start') + t(620, 561, '(not to scale)', 23))
def bloom():
    b = ''
    for k, (f, s) in enumerate((('#a9dcf2', '1. Rain washes|minerals in'), ('#5fae4a', '2. Algae grow|thick and green'), ('#6b7a3a', '3. Algae die|and rot'))):
        x = 15 + k * 262
        b += box(x, 190, 246, 200, f) + box(x, 390, 246, 40, SOIL) + rect(x, 90, 246, 340, 'none') + t(x + 123, 475, s, 25)
        if k == 0: b += ''.join(thin(x + a, 105, x + a - 12, 150, '#2b7fb8', 4) for a in range(50, 240, 40)) + ''.join(box(x + a, y, 11, 11, '#e0559a') for a, y in ((30, 210), (70, 250), (120, 225), (165, 265), (205, 230))) + fish(x + 130, 330, .9)
        if k == 1: b += ''.join(dot(x + 15 + (j * 37) % 220, 205 + (j * 53) % 170, 5, '#1f5a2a') for j in range(60)) + fish(x + 130, 320, .9)
        if k == 2: b += ''.join(dot(x + 15 + (j * 37) % 220, 368 + (j * 7) % 18, 6, '#3a3a1c') for j in range(34)) + fish(x + 80, 222, .8, '#b9c4cc', True) + fish(x + 175, 222, .8, '#b9c4cc', True) + ''.join(el(x + 30 + j * 27, 350 - (j % 2) * 16, 9, 4, '#f3e3ff', j * 40) for j in range(8))
    return b + box(60, 548, 14, 14, '#e0559a') + t(84, 563, 'minerals', 24, a='start') + dot(270, 555, 7, '#1f5a2a') + t(286, 563, 'algae', 24, a='start') + el(430, 555, 11, 5, '#f3e3ff') + t(450, 563, 'bacteria who rot them', 24, a='start')
out['expl.8.0'] = bloom()
def bars(v, names, y0=470, u=100, line_=None):
    b = ''
    for k, (a, n) in enumerate(zip(v, names)):
        x = 130 + k * 200
        b += rect(x, y0 - a * u, 130, a * u, (SUGAR, '#9a9aa6', ORANGE)[k]) + t(x + 65, y0 + 36, n, 25)
    return b
out['expl.9.0'] = bars((3.4, 1.4, 2.6), ('light', 'carbon|dioxide', 'warmth')) + thin(70, 470, 730, 470) + dashed([(70, 330), (700, 330)], RED, 6) + t(400, 60, 'How much of each thing the leaf has', 28) + t(395, 290, 'the least', 26, RED) + t(620, 588, 'red line: speed of photosynthesis', 24, RED, 'middle').replace('x="620"', 'x="400"')
out['expl.10.0'] = (axes(110, 490, 750, 70) + smooth([(112, 488), (200, 400), (290, 325), (370, 300), (500, 295), (700, 295)], '#6b6b75') + smooth([(112, 488), (200, 392), (300, 285), (400, 200), (500, 165), (700, 158)], DARK) + t(560, 135, 'more carbon dioxide', 26, DARK) + t(545, 335, 'ordinary air', 26, '#55555f')
    + t(285, 436, 'going up: light', 24, a='start') + t(285, 464, 'is the limit', 24, a='start') + t(590, 380, 'flat: something else', 24) + t(590, 410, 'is the limit', 24) + t(140, 530, 'dark', 26) + t(705, 530, 'bright', 26) + t(420, 572, 'brighter and brighter light', 26) + side(68, 290, 'speed of photosynthesis'))
def stoma(cx, cy, o):
    g = 34 if o else 3
    return path(f'M{cx},{cy-120} Q{cx-g*2-95},{cy} {cx},{cy+120} Q{cx-g*1.9},{cy} {cx},{cy-120} Z', '#8fd07a') + path(f'M{cx},{cy-120} Q{cx+g*2+95},{cy} {cx},{cy+120} Q{cx+g*1.9},{cy} {cx},{cy-120} Z', '#8fd07a') + (path(f'M{cx},{cy-116} Q{cx-g*1.9},{cy} {cx},{cy+116} Q{cx+g*1.9},{cy} {cx},{cy-116} Z', '#3b4a3a') if o else '')
out['expl.11.0'] = (rect(20, 110, 370, 330, '#dff0cc') + rect(410, 110, 370, 330, '#dff0cc') + stoma(205, 275, True) + stoma(595, 275, False) + ar(60, 180, 190, 250, CO2, 9) + ar(222, 300, 350, 375, '#2b7fb8', 9) + t(205, 80, 'open', 32) + t(595, 80, 'closed', 32)
    + t(36, 143, 'carbon dioxide', 24, a='start') + t(375, 415, 'water vapour', 24, a='end') + thin(655, 275, 690, 330) + t(708, 358, 'guard cell', 25) + t(205, 485, 'guard cells full of water', 25) + t(595, 485, 'guard cells have lost water', 25) + t(400, 550, 'Seen very close. Each one is thinner than a hair.', 25))
def c4(lab=True):
    b = circ(330, 300, 215, '#a9d98a')
    for k in range(12): a = k * math.pi / 6; b += thin(330 + 128 * math.cos(a), 300 + 128 * math.sin(a), 330 + 215 * math.cos(a), 300 + 215 * math.sin(a))
    b += circ(330, 300, 128, '#5f9f4a')
    for k in range(8): a = k * math.pi / 4; b += thin(330 + 52 * math.cos(a), 300 + 52 * math.sin(a), 330 + 128 * math.cos(a), 300 + 128 * math.sin(a))
    b += circ(330, 300, 52, '#f4e6c0') + t(330, 309, 'vein', 24)
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8
        for r, d in ((74, 0), (100, -.17), (100, .17)): b += gas(330 + r * math.cos(a + d), 300 + r * math.sin(a + d), '#dcdce4', 8)
    for k in (2, 5, 8, 11): a = k * math.pi / 6 + math.pi / 12; b += ar(330 + 200 * math.cos(a), 300 + 200 * math.sin(a), 330 + 132 * math.cos(a), 300 + 132 * math.sin(a), RED, 6)
    b += gas(50, 60, '#dcdce4', 8) + gas(75, 82, '#dcdce4', 8) + ar(85, 95, 165, 170, CO2, 7) + t(95, 50, 'carbon dioxide comes in', 25, a='start')
    b += thin(528, 240, 570, 215) + t(575, 200, 'outer cells:|catch it and|pass it in', 25, a='start') + thin(440, 340, 570, 380) + t(575, 370, 'inner cells:|packed with it,|sugar is made|here', 25, a='start')
    return b + t(340, 570, 'part of a sugarcane leaf, cut across, seen very close', 25)
out['expl.12.0'] = out['term.19'] = c4()
def cam():
    b = box(0, 0, 400, 600, NIGHT) + box(400, 0, 400, 600, SKY) + box(0, 480, 800, 120, '#d9b36a') + moon(70, 70, 34) + sun(735, 72, 30)
    for x in (200, 600): b += rect(x - 45, 200, 90, 285, GREEN, 44) + rect(x - 110, 290, 38, 110, GREEN, 18) + rect(x - 80, 365, 40, 30, GREEN, 6) + ''.join(thin(x + d, 230, x + d, 470, DARK, 3) for d in (-20, 0, 20))
    b += W(215, 52, 'Night', 32) + t(560, 52, 'Day', 32) + W(215, 92, 'stomata open', 26) + t(560, 92, 'stomata shut', 26)
    b += ''.join(gas(x, y, '#dcdce4') for x, y in ((330, 210), (355, 250), (325, 290))) + ar(312, 250, 255, 290, '#dcdce4') + W(300, 170, 'carbon dioxide') .replace('x="300"', 'x="285"')
    b += rect(163, 330, 74, 90, '#e8d23c') + t(200, 383, 'acid', 24) + rect(563, 330, 74, 90, SUGAR) + t(600, 383, 'sugar', 24) + ar(690, 130, 640, 215, ORANGE)
    return b + t(200, 530, 'It is stored|as an acid', 25) + t(600, 530, 'With light, the store|is made into sugar', 25)
out['expl.13.0'] = cam()
def batt(x, y, full): return rect(x, y, 54, 84, '#8fd07a' if full else '#f2f2f2') + box(x + 17, y - 10, 20, 10, INK) + (t(x + 27, y + 55, '+', 36) if full else '')
out['expl.14.0'] = (el(400, 300, 375, 190, '#cbe8b0') + dashed([(400, 112), (400, 488)], INK, 4) + sun(70, 62, 28) + ar(110, 95, 170, 185, ORANGE) + t(290, 185, 'light stage', 28) + t(530, 185, 'sugar-building|stage', 25)
    + ar(50, 475, 130, 370, '#2b7fb8') + t(50, 512, 'water', 25) + ar(235, 400, 205, 515, O2) + t(215, 548, 'oxygen out', 26) + batt(250, 220, True) + ar(320, 262, 470, 262, INK) + t(277, 335, 'charged', 24) + batt(500, 345, False) + ar(490, 390, 325, 390, INK) + t(527, 460, 'empty', 24)
    + ar(740, 90, 680, 235, CO2) + t(690, 68, 'carbon dioxide', 26) + rect(590, 290, 110, 58, SUGAR) + t(645, 329, 'sugar', 27) + ar(665, 352, 700, 500, '#c08a10') + t(690, 540, 'to the cell', 26) + t(400, 585, 'batteries stand for the energy carriers', 24))
out['expl.15.0'] = (path('M420,130 Q620,90 700,240 Q760,420 600,500 Q430,550 370,430 L470,360 Q500,310 460,270 L350,250 Q340,160 420,130 Z', '#b79ad8') + t(600, 320, 'rubisco', 32) + thin(330, 200, 430, 290) + t(310, 190, 'pocket', 25)
    + ''.join(dot(x, y, 15, '#3b3b44') + gas(x - 24, y, RED, 12) + gas(x + 24, y, RED, 12) for x, y in ((90, 210), (170, 275), (90, 345))) + gas(140, 455, RED, 12) + gas(164, 455, RED, 12) + ar(235, 300, 345, 312, INK) + ar(200, 440, 345, 345, RED)
    + t(150, 150, '3 carbon dioxide', 25) + t(155, 510, '1 oxygen, by mistake', 25) + t(400, 575, 'Each ball is an atom. Black is carbon, red is oxygen.', 25))
def cloud(x, y): return ''.join(f'<circle cx="{x+a}" cy="{y+b_}" r="{r}" fill="#9aa3b5"/>' for a, b_, r in ((-34, 6, 22), (0, -6, 30), (36, 6, 22)))
def strips():
    b = box(170, 60, 250, 420, '#fdeaa8') + box(420, 60, 340, 420, '#cfd6e2') + sun(295, 105, 24) + cloud(590, 105) + t(295, 190, 'strong sun', 27) + t(590, 190, 'a cloud comes', 27)
    for y, w, n in ((240, 240, 'ordinary|leaf'), (360, 80, 'changed|leaf')): b += t(85, y + 26, n, 26) + rect(170, y, 250 + w, 66, RED, 2) + rect(420 + w, y, 340 - w, 66, GREEN, 2)
    return b + ar(170, 510, 760, 510, INK, 5) + t(465, 548, 'time', 26) + box(90, 566, 24, 20, RED) + t(124, 585, 'throwing light away', 24, a='start') + box(430, 566, 24, 20, GREEN) + t(464, 585, 'using all the light it can', 24, a='start').replace('all the light it can', 'all the light')
out['expl.17.0'] = strips()
def kid(x, y, s=1, c='#3f7fc8'): return f'<g transform="translate({x} {y}) scale({s})">' + rect(-26, 34, 52, 66, c, 12) + circ(0, 8, 28, BROWN) + path('M-29,4 Q-26,-32 0,-30 Q26,-32 29,4 Q0,-12 -29,4 Z', INK) + dot(-9, 10, 3) + dot(9, 10, 3) + path('M-8,20 q8,7 16,0', w=3) + '</g>'
def rice(x, y): return ''.join(path(f'M{x},{y} Q{x+d*.3},{y-90} {x+d},{y-110}', w=6, col=GREEN) for d in (-50, -22, 20, 48)) + ''.join(el(x + 48 + k * 4, y - 110 + k * 13, 5, 9, SUGAR) for k in range(5))
def cycle():
    b = rect(300, 30, 200, 70, SKY, 30) + t(400, 75, 'air', 32)
    b += rice(660, 300) + t(660, 340, 'rice plant', 26) + el(600, 480, 16, 28, SUGAR, 20) + el(640, 485, 16, 28, SUGAR, -15) + t(660, 548, 'grain of rice', 26) + kid(330, 410) + t(330, 548, 'child', 26)
    b += path('M70,395 q50,-70 100,0 q-50,40 -100,0 Z', '#a5793c') + ''.join(path(f'M{x-16},378 q16,-26 32,0 Z', RED) + thin(x, 378, x, 396, INK, 4) for x in (100, 145)) + t(120, 440, 'fallen leaf,', 25) + t(120, 470, 'rotting', 25)
    b += ar(505, 85, 620, 175, DARK) + t(600, 110, 'photosynthesis', 24, a='start') + ar(690, 360, 665, 440, INK) + t(700, 410, 'stored', 24, a='start') + ar(565, 480, 385, 480, INK) + t(475, 460, 'eaten', 24) + ar(350, 376, 395, 112, CO2) + t(385, 300, 'breathed out', 24, a='start')
    return b + ar(120, 350, 300, 100, CO2) + t(30, 215, 'breathed out', 24, a='start') + t(30, 245, 'by fungi and', 24, a='start') + t(30, 275, 'bacteria', 24, a='start')
out['expl.18.0'] = cycle()
def tree(x, y, h):  # a giant clubmoss: a bare trunk with diamond scars, forking at the top into tufts of narrow leaves
    b = poly([(x - 13, y), (x - 8, y - h * .72), (x + 8, y - h * .72), (x + 13, y)], '#8a7a4e') + ''.join(path(f'M{x - 9},{y - k} l9,-8 l9,8 l-9,8Z', w=1.5) for k in range(14, int(h * .7), 16))
    for d in (-1, 1):
        a, c = x + d * 20, y - h * .86; b += thin(x, y - h * .72, a, c, INK, 11) + thin(x, y - h * .72, a, c, '#8a7a4e', 7)
        for e in (-1, 1): p, q = a + e * 13, y - h; b += thin(a, c, p, q, '#8a7a4e', 6) + ''.join(thin(p, q, p + 24 * math.cos(r), q - 24 * math.sin(r), DARK, 4) for r in [k * math.pi / 7 - .2 for k in range(9)])
    return b
def coal():
    b = ''
    for k, s in enumerate(('1. Giant|clubmosses', '2. They fall|into wet mud', '3. Mud and rock|press on them', '4. Coal')):
        x = 12 + k * 197; b += box(x, 90, 185, 350, SKY if k < 2 else '#b89b76')
        if k == 0: b += box(x, 360, 185, 80, '#7a8f5a') + ''.join(tree(x + a, 375, h) for a, h in ((60, 160), (125, 215)))
        if k == 1: b += box(x, 330, 185, 110, '#5d4a35') + tree(x + 120, 335, 170) + ''.join(thin(x + 18, y, x + 165, y + 8, '#a37a4c', 14) for y in (362, 392, 420))
        if k == 2: b += box(x, 90, 185, 90, '#a9a9ad') + box(x, 180, 185, 80, '#c9a87c') + box(x, 260, 185, 80, '#8f8378') + box(x, 340, 185, 50, '#4a3626') + ''.join(ar(x + a, 110, x + a, 320, INK, 6) for a in (50, 135))
        if k == 3: b += box(x, 90, 185, 100, '#a9a9ad') + box(x, 190, 185, 100, '#c9a87c') + box(x, 290, 185, 60, '#8f8378') + box(x, 350, 185, 34, '#17171c') + W(x + 92, 376, 'coal', 24)
        b += rect(x, 90, 185, 350, 'none', 2) + t(x + 92, 480, s, 24)
    return b + ar(20, 580, 780, 580, INK, 6) + t(400, 560, 'about 300 million years', 26)
out['expl.19.0'] = coal()
def flame(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M0,-70 Q34,-20 24,14 Q0,40 -24,14 Q-34,-20 0,-70 Z', '#ffb02e') + path('M0,-28 Q14,0 8,16 Q0,24 -8,16 Q-14,0 0,-28 Z', '#fff0a8') + '</g>'
out['expl.19.1'] = (sun(95, 290, 44) + ar(180, 290, 245, 290, ORANGE, 10) + tree(315, 380, 190) + ar(385, 290, 450, 290, ORANGE, 10) + poly([(470, 330), (485, 265), (540, 250), (590, 280), (580, 340), (520, 355)], '#26262e') + ar(605, 290, 660, 290, ORANGE, 10) + flame(725, 300, 1.3)
    + t(95, 430, 'sunlight', 27) + t(315, 430, 'giant clubmoss', 27) + t(530, 430, 'coal', 27) + t(725, 430, 'fire today', 27) + t(400, 130, 'Follow the orange arrows. They show the energy.', 28) + t(315, 470, '300 million', 24) + t(315, 500, 'years ago', 24))
def keel2():  # highest in May (month 4.5), lowest in September (month 8.5)
    key = []; f = lambda m: 380 - m * 2.8
    for y in range(3):
        for m, d in ((0, 0), (2.5, -34), (4.5, -58), (6.5, 8), (8.5, 62), (10.5, 30)): key.append((y * 12 + m, d))
    key.append((36, 0)); P = [(130 + m * 16, f(m) + d) for m, d in key]
    b = axes(110, 490, 755, 80) + smooth(P, '#2f6fc0')
    for y in range(3):
        a, c = P[y * 6 + 2], P[y * 6 + 4]
        b += circ(*a, 8, RED) + t(a[0], a[1] - 22, 'May', 24, RED) + circ(*c, 8, DARK) + t(c[0], c[1] + 38, 'Sept.', 24, DARK) + thin(130 + y * 192, 490, 130 + y * 192, 504) + t(226 + y * 192, 530, f'year {y+1}', 25)
    return b + thin(706, 490, 706, 504) + side(68, 290, 'carbon dioxide in the air') + t(430, 52, 'Down in summer, up in winter, and higher each year', 27)
out['expl.20.0'] = keel2()
# --- flashcards
out['term.8'] = (bg('#cfeefb') + ''.join(gas(x, y) for x, y in ((90, 200), (150, 260), (80, 310), (160, 360), (100, 420), (210, 190), (640, 470), (700, 180), (560, 130))) + f'<g transform="translate(450 300) scale(-2.6 2.6)">{poly([(-38, 0), (-72, -24), (-72, 24)], ORANGE) + el(0, 0, 50, 27, ORANGE) + dot(30, -6, 4) + path("M14,-20 Q4,0 14,20", w=4)}</g>'
    + ar(200, 300, 300, 300, O2, 9) + ar(425, 385, 500, 455, '#2b7fb8', 9) + t(190, 130, 'water with oxygen goes in', 27, a='middle').replace('x="190"', 'x="215"') + t(440, 500, 'and out past the gills', 27) + gas(290, 556) + t(312, 565, 'dissolved oxygen', 26, a='start'))
out['term.15'] = (rect(300, 30, 200, 70, SKY, 30) + t(400, 75, 'air', 32) + tree(660, 380, 150) + t(660, 420, 'plant', 27) + kid(400, 420, 1) + t(400, 560, 'animals', 27) + el(130, 350, 75, 32, SOIL) + ''.join(path(f'M{x-16},330 q16,-28 32,0 Z', RED) + thin(x, 330, x, 346, INK, 4) for x in (105, 155)) + t(130, 420, 'soil, fungi', 27)
    + ar(510, 80, 625, 195, DARK) + t(600, 120, 'photosynthesis', 24, a='start') + ar(610, 430, 460, 480, INK) + t(560, 505, 'eating', 24) + ar(400, 400, 400, 112, CO2) + t(415, 300, 'respiration', 24, a='start') + ar(340, 480, 200, 440, INK) + t(235, 510, 'dead bodies', 24) + ar(130, 300, 290, 90, CO2) + t(30, 190, 'rotting', 25, a='start'))
# --- story
def rain(): return ''.join(thin(x, y, x - 10, y + 34, '#8fa3c8', 3) for x, y in [((k * 97) % 800, (k * 61) % 330) for k in range(40)])
out['story.4'] = (bg('#1f2848') + rain() + box(0, 330, 800, 270, '#2e5560') + path('M0,340 L0,300 Q90,280 190,305 L230,340 Z', '#3a4a35') + circ(110, 262, 24, '#ffd97a') + rect(92, 284, 36, 14, '#55555f', 3) + path('M95,238 q15,-24 30,0', w=4, col='#c9ccd6') + f'<polygon points="134,262 420,360 300,420" fill="#ffe79a" opacity=".3"/>'
    + thin(620, 90, 470, 390, '#a5793c', 20) + f'<g transform="rotate(27 455 425)">{rect(430, 375, 50, 110, "#a5793c", 20)}</g>' + ''.join(f'<circle cx="{455 + math.cos(k*1.7)*(40+k*5)}" cy="{460 + math.sin(k*1.7)*(14+k*1.6)}" r="{9 + k % 4 * 5}" fill="#fff" opacity=".85"/>' for k in range(30)))
# --- steps

JP = '#c070aa'; BL = '#7767c0'
def plant_in(x, y, h): return ''.join(path(f'M{x+d},{y} q-8,{-h/2} 0,{-h}', w=5, col=DARK) for d in (-14, 0, 14)) + ''.join(el(x + d + (-1) ** k * 8, y - 12 - k * h / 6, 9, 4, GREEN) for d in (-14, 14) for k in range(5))
def e10():
    b = t(400, 62, 'What do you think will happen in each jar?', 29)
    for k, (n, s) in enumerate((('A', 'breath'), ('B', 'breath,|plant, light'), ('C', 'breath,|plant, dark'), ('D', 'nothing'))):
        x = 40 + k * 190; b += jar(x, 140, 140, 210, BL)
        if k in (1, 2): b += plant_in(x + 70, 340, 140)
        if k == 2: b += f'<rect x="{x-4}" y="118" width="148" height="236" rx="12" fill="#c9ccd6" opacity=".78" stroke="{INK}" stroke-width="4"/>' + t(x + 70, 210, 'foil', 26)
        b += t(x + 70, 395, n, 34) + t(x + 70, 440, s, 25)
    return b + qm(400, 570, 70)
out['setup.e1.0'] = e10()
def e14():
    b = t(400, 50, 'colour ladder', 28) + rect(60, 295, 680, 250, '#fff', 4) + ''.join(cup(70 + k * 140, 75, 95, 100, c, str(k + 1)) for k, c in enumerate(LAD))
    return b + t(70, 255, 'bluest', 25, a='start') + t(730, 255, 'pinkest', 25, a='end') + ''.join(jar(110 + k * 160, 335, 100, 150, '#dcdce8', lab=n) for k, n in enumerate('ABCD')) + t(400, 582, 'The jars have no colour here, because you will see that yourself.', 23)
out['setup.e1.4'] = e14()
out['setup.e1.5'] = out['setup.e3.3'] = note('My test', ('What I think happened', 'What I saw', 'Why it happened'))
def places(q):
    b = ''
    for k, (f, s) in enumerate(((SKY, 'sun'), ('#9aa3b5', 'shade'), ('#23263a', 'dark'))):
        x = 20 + k * 260; b += rect(x, 90, 240, 330, f) + jar(x + 65, 220, 110, 170, '#d3ecdc') + t(x + 120, 470, s, 32)
    return b + sun(140, 150, 24) + ''.join(path(f'M{x},92 Q{x+14},150 {x},210', w=5, col='#5a6178') for x in range(300, 510, 25)) + t(400, 60, 'Which one will turn the greenest?', 29) + qm(400, 565, 80)
out['setup.e2.0'] = places(True)
def e24():
    b = rect(40, 120, 430, 300, '#fff', 4) + ''.join(jar(70 + k * 130, 200, 100, 150, '#dfe7e2', lab=n) for k, n in enumerate('ABC')) + rect(20, 90, 470, 360, 'none', 30) + circ(255, 480, 17, '#fff') + t(255, 62, 'take a photo', 27)
    b += rect(520, 120, 260, 330, CREAM, 4) + t(650, 105, 'scores', 27) + ''.join(thin(520, 120 + k * 66, 780, 120 + k * 66) for k in range(1, 5)) + ''.join(thin(x, 120, x, 450) for x in (595, 657, 719))
    return b + t(557, 163, 'day', 24) + ''.join(t(626 + k * 62, 163, n, 26) for k, n in enumerate('ABC')) + ''.join(t(557, 229 + k * 66, n, 26) for k, n in enumerate('1358')) + t(400, 560, 'Your jars and your scores go here.', 26)
out['setup.e2.4'] = e24()
out['setup.e3.0'] = (path('M70,180 L210,180 L200,430 L80,430 Z', '#bfe4f7') + path('M208,220 q55,10 50,80 q-5,60 -54,60', w=8) + t(140, 470, 'water from|the fridge', 26) + ''.join(cup(330 + k * 155, 230, 110, 170, '#f4fbff', s) for k, s in enumerate(('icy', 'cool', 'warm'))) + ar(260, 200, 340, 200, '#2b7fb8') + t(540, 120, 'Which glass will get the most bubbles?', 26) + qm(540, 540, 80))
out['setup.a1.0'] = leaf(210, 290, 170, 85, '#4f9f3f') + leaf(590, 290, 170, 85, '#a5d08a') + t(210, 430, 'top side', 29) + t(590, 430, 'underside', 29) + t(400, 90, 'Where could the openings be?', 30) + qm(400, 215, 90)
out['setup.a1.1'] = (thin(400, 60, 400, 560, '#c9b17a', 4) + leaf(200, 330, 165, 80, '#a5d08a') + el(200, 330, 42, 30, '#eef7ff') + thin(215, 320, 300, 200, INK, 10) + rect(285, 130, 50, 80, '#eef7ff', 8).replace('rx="8"', 'rx="8" transform="rotate(35 310 170)"') + t(200, 90, '1. A grown-up paints', 25) + t(200, 120, 'the underside', 25) + t(200, 470, 'patch of clear polish,|dry for 10 minutes', 25)
    + leaf(540, 410, 110, 55, '#a5d08a') + rect(510, 300, 160, 46, '#fdf3c0', 3).replace('rx="3"', 'rx="3" transform="rotate(-28 590 323)"') + el(560, 340, 30, 18, '#eef7ff', -28) + ar(650, 270, 715, 205, RED) + rect(640, 470, 140, 60, '#dff1fb', 4) + rect(665, 482, 90, 36, '#fdf3c0', 2) + t(600, 90, '2. Peel it off with tape', 25) + t(600, 120, 'and stick it on a slide', 25) + t(710, 562, 'slide', 25))
def diya(x, y): return path(f'M{x-100},{y} Q{x-80},{y+80} {x},{y+80} Q{x+80},{y+80} {x+120},{y-10} Z', '#c0603a') + el(x + 5, y, 102, 16, '#e8b93c') + flame(x + 108, y - 22, 1.3)
out['setup.a3.1'] = (box(0, 470, 800, 130, '#e6c48a') + diya(300, 385) + el(420, 272, 66, 18, '#c9ccd6') + thin(480, 268, 640, 240, '#9a9da8', 14) + rect(600, 205, 90, 66, '#e0559a', 14) + el(725, 232, 42, 28, BROWN) + t(660, 180, "a grown-up's hand", 25) + t(660, 320, 'thick cloth', 25) + t(330, 215, 'cold steel spoon', 26) + thin(330, 225, 390, 258) + t(120, 330, 'yellow tip', 26) + thin(190, 325, 385, 300) + rect(560, 490, 190, 20, '#c9ccd6', 8) + t(655, 548, 'steel plate', 26) + t(250, 548, 'diya', 26) + t(400, 60, 'Count slowly to 5. Stay one metre away.', 27))
TM = ('6', '9', '12', '3', '6', '9', '12', '3', '6'); SU = (3.0, 4.5, 7.0, 9.0, 8.0, 6.5, 5.0, 3.8, 2.8); CD = (2.8, 3.2, 4.0, 4.5, 4.2, 3.6, 3.0, 2.2, 1.5)
def paper(x0, x1, y0=500, y1=90, lab=True):
    st = (x1 - x0) / 8; h = (y0 - y1) / 10; b = box(x0 - 2, y1, x1 - x0 + 4, y0 - y1, '#fff')
    b += ''.join(thin(x0 + k * st, y1, x0 + k * st, y0, '#c5d8ea', 2) + t(x0 + k * st, y0 + 32, TM[k], 23) for k in range(9)) + ''.join(thin(x0, y0 - k * h, x1, y0 - k * h, '#c5d8ea', 2) for k in range(1, 11)) + ''.join(t(x0 - 12, y0 - k * h + 8, str(k), 23, a='end') for k in range(0, 11, 2))
    return b + thin(x0, y0, x1, y0, INK, 5) + thin(x0, y0, x0, y1, INK, 5), (lambda k, v: (x0 + k * st, y0 - v * h))
def a50():
    b, _ = paper(130, 740)
    return b + side(60, 300, 'oxygen (milligrams in a litre)', 24) + t(435, 572, 'time, from 6 in the morning to 6 the next morning', 24) + t(435, 60, 'What shape will the line make?', 29) + qm(435, 330, 120)
out['setup.a5.0'] = a50()
def a51():
    b, f = paper(430, 770, 480, 110); rows = ('6 am', '9 am', '12 noon', '3 pm', '6 pm', '9 pm', 'midnight', '3 am', '6 am')
    b += rect(15, 60, 345, 480, CREAM, 4) + box(17, 62, 341, 44, '#f4e6c0') + t(75, 92, 'time', 24) + t(200, 92, 'sunny', 24, '#b06a00') + t(305, 92, 'cloudy', 24, '#3f6fd8') + thin(145, 60, 145, 540) + thin(255, 60, 255, 540)
    for k, r in enumerate(rows): y = 106 + k * 48; b += thin(15, y, 360, y, INK, 2) + t(78, y + 33, r, 24) + t(200, y + 33, f'{SU[k]:.1f}', 24) + t(305, y + 33, f'{CD[k]:.1f}', 24)
    b += ''.join(circ(*f(k, SU[k]), 8, ORANGE) for k in range(3)) + line([f(k, SU[k]) for k in range(3)], 4, f'stroke="{ORANGE}"')
    return b + t(600, 60, 'the first 3 sunny dots', 25) + t(600, 560, 'time', 25) + t(430, 95, 'oxygen', 24)
out['setup.a5.1'] = a51()
def a52():
    b, f = paper(130, 740)
    return b + dashed([f(0, 3), f(8, 3)], RED, 6) + t(435, f(0, 3)[1] - 16, 'many fish are in trouble below this line', 25, RED) + side(60, 300, 'oxygen (milligrams in a litre)', 24) + t(435, 572, 'time', 25) + t(435, 60, 'Your two lines are on this graph too', 27)
out['setup.a5.2'] = a52()
def pjar(x, y, w, h, lid=True):
    b = rect(x, y, w, h, '#eef8fc', 16) + box(x + 4, y + h * .55, w - 8, h * .3, '#6b4a2f') + ''.join(circ(x + 14 + (k * 23) % (w - 26), y + h * .89 + (k % 2) * h * .05, max(5, w * .035), '#b9b9c0') for k in range(int(w / 9)))
    for a, hh in ((.32, .3), (.68, .36)):
        px, py = x + w * a, y + h * .56; b += thin(px, py, px, py - h * hh, DARK, 5) + ''.join(el(px + s * w * .07, py - h * hh * q, w * .08, h * .025, GREEN, -25 * s) for q in (.45, .75, 1) for s in (-1, 1))
    return b + rect(x, y, w, h, 'none', 16) + (rect(x - 5, y - 22, w + 10, 26, RED, 6) if lid else '')
out['setup.p1.0'] = (pjar(270, 150, 260, 350) + sun(90, 120, 32) + ar(140, 170, 285, 250, ORANGE, 9) + t(190, 88, 'light gets in', 26, a='start') + ar(700, 230, 560, 250, O2, 9) + thin(590, 205, 640, 285, RED, 9) + thin(640, 205, 590, 285, RED, 9) + t(690, 180, 'no new air', 26) + ar(700, 400, 560, 380, '#2b7fb8', 9) + thin(590, 350, 640, 430, RED, 9) + thin(640, 350, 590, 430, RED, 9) + t(690, 475, 'no new water', 26) + t(400, 560, 'Closed for four weeks. What will happen?', 28))
out['setup.p1.3'] = ''.join(rect(12 + k * 197, 130, 184, 300, '#fff', 4) + (pjar(40 + k * 197, 185, 128, 200) if k < 1 else '') + t(104 + k * 197, 480, f'day {n}', 30) + (t(104 + k * 197, 310, 'your|photo', 28, '#8a8a96') if k else '') for k, n in enumerate((1, 7, 14, 28))) + t(400, 80, 'Your four photos in a row', 30) + t(400, 555, 'What changed? What stayed the same?', 28)
def price():
    b = rect(40, 110, 560, 330, CREAM, 6) + box(42, 112, 556, 66, '#f4e6c0') + t(400, 155, 'level 2', 28) + t(520, 155, 'level 3', 28) + t(60, 155, 'price in coins', 27, a='start')
    for k, (n, a, c) in enumerate((('light', 20, 50), ('carbon dioxide', 30, 60), ('warmth', 10, 40))): y = 178 + k * 87; b += thin(40, y, 600, y) + t(60, y + 54, n, 28, a='start') + t(400, y + 54, str(a), 32) + t(520, y + 54, str(c), 32)
    return b + thin(335, 110, 335, 440) + thin(460, 110, 460, 440) + ''.join(el(695, 400 - k * 16, 52, 15, SUGAR) for k in range(10)) + t(695, 455, 'you have', 26) + t(695, 487, '100 coins', 28) + t(400, 60, 'Level 1 is free', 28) + t(320, 520, 'Each price is the whole price from level 1.', 26)
out['setup.c1.1'] = price()
out['setup.g1.3'] = (''.join(rect(30 + k * 126, 110, 112, 110, '#ffe79a' if k > 3 else '#e8e8ec') + t(86 + k * 126, 178, str(k + 1), 40) + (thin(50 + k * 126, 200, 122 + k * 126, 130, '#8a8a96', 6) if k < 4 else '') for k in range(6)) + t(400, 75, 'Six days. Days 5 and 6 are left.', 29) + el(400, 380, 290, 120, '#a9d4f2') + fish(260, 380) + fish(400, 340) + fish(530, 400) + t(400, 560, 'How many fish are alive after day 6?', 29) + qm(620, 360, 70))
def diary():
    b = rect(40, 90, 720, 440, CREAM, 4) + box(42, 92, 716, 78, '#f4e6c0') + ''.join(thin(x, 90, x, 530) for x in (130, 300, 530)) + t(85, 138, 'day', 25) + t(215, 138, 'weather', 25) + t(415, 125, 'oxygen after|the day', 24) + t(645, 125, 'oxygen after|the night', 24)
    return b + ''.join(thin(40, 170 + k * 60, 760, 170 + k * 60) + t(85, 211 + k * 60, str(k + 1), 28) for k in range(6)) + t(400, 60, 'Pond diary', 32) + t(400, 575, 'In which box was the oxygen lowest?', 27)
out['setup.g1.4'] = diary()
def tok(x, y, s): return circ(x, y, 50, '#fff3c4' if s else '#d8effc') + (sun(x, y, 18) if s else ''.join(path(f'M{x-28},{y-14+k*14} q14,-10 28,0 t28,0', w=5, col='#3f7fc8') for k in range(3)))
out['setup.g2.2'] = (rect(300, 70, 200, 120, '#fff', 10) + t(400, 140, 'both', 36) + thin(160, 310, 640, 310, INK, 10) + thin(400, 310, 400, 470, INK, 10) + poly([(330, 480), (470, 480), (400, 440)], '#c9ccd6') + tok(170, 250, True) + tok(630, 250, False) + t(170, 365, 'photosynthesis', 26) + t(630, 365, 'respiration', 26) + qm(400, 285, 80) + t(400, 550, 'Which one is bigger?', 30))
out['setup.g2.3'] = (rect(50, 110, 430, 380, CREAM, 4) + t(160, 155, 'player', 26) + t(370, 155, 'points', 26) + thin(270, 110, 270, 490) + ''.join(thin(50, 175 + k * 79, 480, 175 + k * 79) for k in range(4)) + ''.join(rect(570 + k * 6, 200 - k * 6, 150, 210, '#8fd0c6', 10) for k in range(5)) + t(665, 455, '24 cards played', 26) + t(400, 70, 'Add up your points', 30) + t(400, 560, 'Which card surprised you the most?', 28))
# --- things needed
def icon(k, x, y):
    i = {
     'jars': ''.join(jar(x - 72 + j * 38, y - 30, 32, 66, '#e4f3fb').replace('height="24"', 'height="12"') for j in range(4)), 'jars3': ''.join(jar(x - 62 + j * 46, y - 30, 38, 66, '#e4f3fb') for j in range(3)),
     'cabbage': circ(x, y, 42, '#8a4fa8') + path(f'M{x},{y+40} Q{x-10},{y} {x},{y-38} M{x-4},{y+6} Q{x-26},{y-6} {x-32},{y-18} M{x-4},{y+6} Q{x+20},{y-6} {x+30},{y-20}', w=4, col='#e0c8ee'),
     'strainer': path(f'M{x-44},{y-10} A40,40 0 0 0 {x+36},{y-10} Z', '#d8dbe4') + thin(x + 36, y - 10, x + 74, y - 22, INK, 7), 'bowl': path(f'M{x-52},{y-20} Q{x},{y+70} {x+52},{y-20} Z', '#d8dbe4'),
     'bowls': ''.join(path(f'M{x-76+j*52},{y-12} Q{x-52+j*52},{y+50} {x-28+j*52},{y-12} Z', '#d8dbe4') for j in range(3)), 'spoon': el(x - 26, y + 14, 24, 14, '#c9ccd6', -30) + thin(x - 8, y + 2, x + 50, y - 32, '#9a9da8', 9),
     'soda': rect(x - 32, y - 40, 64, 80, '#fff') + t(x, y + 8, 'soda', 23), 'straws': ''.join(thin(x - 30 + j * 30, y + 42, x - 16 + j * 30, y - 42, c, 9) for j, c in enumerate((RED, '#3f7fc8', ORANGE))), 'weed': weed(x - 26, y + 45, 90) + weed(x + 26, y + 45, 90),
     'lemon': el(x, y, 44, 30, '#f6dc4a') + poly([(x + 42, y - 7), (x + 56, y), (x + 42, y + 7)], '#f6dc4a'), 'cups': ''.join(cup(x - 80 + j * 33, y - 18, 28, 40, '#e4f3fb') for j in range(5)), 'foil': rect(x - 50, y - 18, 100, 36, '#c9ccd6', 16) + circ(x + 48, y, 15, '#eef0f4'), 'paper': rect(x - 32, y - 42, 64, 84, '#fff', 3),
     'pen': thin(x - 36, y + 28, x + 30, y - 24, INK, 14) + thin(x + 30, y - 24, x + 42, y - 33, RED, 8), 'clock': circ(x, y, 40, '#fff') + thin(x, y, x, y - 26, INK, 5) + thin(x, y, x + 18, y + 8, INK, 5), 'phone': rect(x - 26, y - 44, 52, 88, '#3b4258', 9) + box(x - 19, y - 34, 38, 62, '#bfe4f7'),
     'jug': path(f'M{x-36},{y-40} L{x+30},{y-40} L{x+24},{y+42} L{x-28},{y+42} Z', '#bfe4f7') + path(f'M{x+28},{y-24} q32,4 26,30 q-4,20 -28,18', w=7), 'green': path(f'M{x-36},{y-10} L{x+36},{y-10} L{x+26},{y+36} L{x-26},{y+36} Z', '#8fcf6c'), 'fert': rect(x - 24, y - 20, 48, 62, '#8fd0c6') + rect(x - 11, y - 42, 22, 22, ORANGE, 3),
     'cloth': ''.join(rect(x - 62 + j * 42, y - 22 + j * 6, 40, 40, ('#f0a8b8', '#fbe0a0', '#a8d8f0')[j], 2) for j in range(3)) + el(x + 20, y + 42, 30, 7, 'none'), 'cross': rect(x - 38, y - 42, 76, 84, '#fff', 3) + thin(x - 22, y, x + 22, y, INK, 11) + thin(x, y - 24, x, y + 24, INK, 11), 'book': rect(x - 36, y - 42, 72, 84, '#4aa3df', 5) + rect(x - 20, y - 26, 40, 24, '#fff', 3),
     'glasses': ''.join(cup(x - 76 + j * 52, y - 34, 44, 70, '#e4f3fb') for j in range(3)), 'ice': ''.join(rect(x - 44 + a, y - 24 + c, 38, 38, '#dff1fb', 6) for a, c in ((0, 24), (44, 24), (22, -18))), 'thermo': rect(x - 50, y - 12, 90, 24, '#fff', 10) + box(x - 26, y - 6, 30, 12, '#a9d8c0') + thin(x + 40, y, x + 58, y, '#9a9da8', 8), 'lens': circ(x - 10, y - 8, 30, '#dff1fb') + thin(x + 12, y + 14, x + 42, y + 42, SOIL, 12),
     'pot': path(f'M{x-28},{y+4} L{x+28},{y+4} L{x+20},{y+44} L{x-20},{y+44} Z', '#c0603a') + ''.join(el(x + d, y - 18, 24, 11, GREEN, r) for d, r in ((-18, 40), (18, -40), (0, 90))), 'grid': rect(x - 40, y - 42, 80, 84, '#fff', 3) + ''.join(thin(x - 40, y - 42 + q, x + 40, y - 42 + q, '#7fb0d8', 2) + thin(x - 40 + q, y - 42, x - 40 + q, y + 42, '#7fb0d8', 2) for q in (16, 32, 48, 64)), 'pencil': thin(x - 38, y + 26, x + 26, y - 18, SUGAR, 14) + poly([(x + 20, y - 24), (x + 32, y - 9), (x + 44, y - 30)], '#f8e2c6'),
     'ruler': rect(x - 62, y - 14, 124, 30, SUGAR, 3) + ''.join(thin(x - 54 + q * 12, y - 14, x - 54 + q * 12, y - 2, INK, 2) for q in range(10)), 'greens': ''.join(thin(x - 44, y - 26 + j * 26, x + 36, y - 26 + j * 26, c, 16) for j, c in enumerate(('#b8e08a', '#5fae4a', '#2f6a34'))), 'two': thin(x - 44, y - 16, x + 36, y - 16, ORANGE, 14) + thin(x - 44, y + 16, x + 36, y + 16, '#3f6fd8', 14),
     'pebbles': ''.join(circ(x + a, y + c, 16, '#b9b9c0') for a, c in ((-36, 20), (-6, 24), (26, 20), (-20, -4), (12, -4))), 'soil': path(f'M{x-56},{y+36} Q{x},{y-70} {x+56},{y+36} Z', SOIL), 'pots': '', 'spray': rect(x - 20, y - 12, 44, 58, '#7cc8c0', 8) + rect(x - 24, y - 40, 46, 20, '#0f766e', 4) + box(x - 4, y - 22, 12, 12, '#0f766e'), 'bigjar': jar(x - 34, y - 30, 68, 76, '#e4f3fb'),
     'diya': f'<g transform="translate({x-10} {y-4}) scale(.45) translate({-x} {-y})">{diya(x, y)}</g>', 'oil': rect(x - 20, y - 18, 40, 62, '#e8b93c', 8) + rect(x - 9, y - 42, 18, 24, '#fff', 3), 'match': rect(x - 40, y - 22, 80, 46, RED, 4) + rect(x - 26, y - 10, 52, 22, SUGAR, 2), 'plate': el(x, y + 6, 58, 20, '#d8dbe4') + el(x, y + 4, 38, 11, '#eef0f4'), 'rag': rect(x - 44, y - 28, 88, 58, '#e0559a', 12), 'water': path(f'M{x-52},{y-20} Q{x},{y+70} {x+52},{y-20} Z', '#d8dbe4') + el(x, y - 18, 48, 10, '#6fb8e8')}[k]
    return i
def needs(items, cols=4):
    rows = -(-len(items) // cols); cw, rh = 800 / cols, 560 / rows; b = ''
    for k, (i, s) in enumerate(items): x, y = cw * (k % cols + .5), 20 + rh * (k // cols) + rh / 2 - 26; b += icon(i, x, y) + t(x, y + 76, s, 23)
    return b

out['flow.e1'] = needs((('jars', '4 jars'), ('cabbage', 'red cabbage'), ('strainer', 'strainer'), ('bowl', 'bowl'), ('soda', 'baking soda'), ('spoon', 'spoon'), ('straws', '3 straws'), ('weed', 'water plants'), ('lemon', 'lemon'), ('cups', '5 small cups'), ('foil', 'foil'), ('paper', 'white paper'), ('pen', 'marker'), ('clock', 'clock'), ('phone', 'phone'), ('jug', 'hot water')))
out['flow.e2'] = needs((('jars3', '3 jars'), ('jug', 'water'), ('green', 'green water'), ('fert', 'plant fertiliser'), ('cloth', 'cloth and bands'), ('cross', 'card with cross'), ('pen', 'marker'), ('book', 'notebook')))
out['flow.e3'] = needs((('jug', 'cold water'), ('glasses', '3 glasses'), ('bowls', '3 bowls'), ('ice', 'ice'), ('thermo', 'thermometer'), ('lens', 'magnifying glass'), ('clock', 'clock'), ('paper', 'white paper')))
out['flow.a2'] = needs((('pot', 'a plant'), ('grid', 'squared paper'), ('pencil', 'pencil'), ('ruler', 'ruler'), ('lens', 'magnifying glass'), ('greens', '3 green crayons')), 3)
out['flow.a3'] = needs((('diya', 'diya and wick'), ('oil', 'oil'), ('match', 'matches'), ('spoon', 'steel spoon'), ('rag', 'thick cloth'), ('plate', 'steel plate'), ('water', 'bowl of water'), ('paper', 'white paper')))
out['flow.a5'] = needs((('grid', 'squared paper'), ('ruler', 'ruler'), ('two', '2 coloured pencils')), 3)
out['flow.p1'] = needs((('bigjar', 'big jar with lid'), ('pebbles', 'pebbles'), ('soil', 'soil'), ('pot', '2 small plants'), ('spoon', 'spoon'), ('spray', 'spray bottle'), ('ruler', 'ruler'), ('book', 'notebook')))

# ------------------------------------------------ redrawn: the notebook of the story, and the sunny day cards
def leafy(x, y): return ''.join(path(f'M{x},{y} q{d * 34},-16 {d * 46},-56 q{-d * 40},8 {-d * 46},56Z', GREEN) for d in (-1, 1)) + path(f'M{x},{y} q-22,-44 0,-86 q22,42 0,86Z', GREEN)
def fish(x, y): return poly([(x + 34, y), (x + 62, y - 20), (x + 62, y + 20)], '#9fb0bd') + el(x, y, 42, 23, '#9fb0bd') + dot(x - 24, y - 5, 4)
out['story.3'] = (bg('#5a3d2b') + rect(40, 30, 720, 540, CREAM, 10) + thin(400, 30, 400, 570, INK, 5) + box(43, 440, 354, 126, '#e6f4fb') + box(403, 440, 354, 126, '#dfe3f2') + sun(95, 96, 24) + t(235, 106, 'DAY', 38) + path('M500,72 a30,30 0 1 0 18,48 a25,25 0 1 1 -18,-48Z', '#f3d976') + t(610, 106, 'NIGHT', 38)
    + t(220, 166, 'oxygen given out', 27, DARK) + t(580, 166, 'oxygen used up', 27, RED) + leafy(130, 480) + leafy(300, 480) + ''.join(ar(x, y, x + d, y - 130, GREEN, 9) for x, y, d in ((96, 390, -14), (130, 364, 0), (168, 390, 14), (266, 390, -14), (300, 364, 0), (338, 390, 14)))
    + leafy(470, 480) + fish(600, 440) + ''.join(el(x, 540, 11, 7, '#a06a3c') for x in (620, 660, 700)) + ar(470, 250, 470, 374, RED, 9) + ar(600, 250, 600, 400, RED, 9) + ar(700, 330, 670, 514, RED, 9) + t(492, 524, 'green things', 24) + t(600, 226, 'fish', 24) + t(694, 272, 'tiny|creatures', 24)
    + t(215, 540, 'green things', 24) + f'<g transform="translate(770 470) rotate(-118)">' + rect(-60, -9, 130, 18, SUGAR, 2) + poly([(70, -9), (98, 0), (70, 9)], '#f1d3a5') + '</g>')
out['card.sunny'] = (sun(150, 130, 62) + box(0, 540, 800, 60, SOIL) + thin(0, 540, 800, 540, INK, 4) + thin(400, 540, 400, 300, INK, 20) + thin(400, 540, 400, 300, GREEN, 13)
    + ''.join(f'<g transform="translate(400 {y}) rotate({r}) scale(1.7)">' + path('M0,0 C18,-34 62,-36 84,-10 C62,14 22,18 0,0Z', GREEN) + thin(8, -2, 66, -9, INK, 2.5) + '</g>' for y, r in ((470, -12), (470, 205), (380, -24), (380, 216), (304, -84)))
    + ''.join(circ(x, y, 46, '#d8effc') + t(x, y + 11, 'O₂', 32) for x, y in ((590, 250), (680, 140))))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, b in out.items():
        open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(b))

"""Pictures for sci.plants.plant-senses.L4 (how plants sense and respond).
python3 app/build/drawings_py/rw_plant_senses_l4.py <out dir>   writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el, arrow, curve, g, leaf, INK
from l45_h4 import rect, path, dashed, thin, tube, sun, drop, clock, ground, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN
from l5_two_strands import big
out = {}
STEM, DARK, SKIN, SOIL, AUX = '#8cc63f', '#2b2f45', '#a8683c', '#8a5a34', '#f28c28'
def put(k, b, bg=CREAM): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def B(x, y, s, size=25, a='middle', col=INK): return ''.join(big(x, y + i * size * 1.25, t, size, col, a) for i, t in enumerate(s.split('|')))
def shoot(x, y, h, lean=0, w=12, lv=1, col=STEM):
    b = tube(f'M{x},{y} L{x},{y-h*.35:.0f} Q{x},{y-h*.75:.0f} {x+lean},{y-h:.0f}', w, col)
    r = math.degrees(math.atan2(lean, h * .3)) if lean else 0
    return b + (g(leaf(-20, -6, 22, 10, 25) + leaf(20, -6, 22, 10, -25), x + lean, y - h, lv, r) if lv else '')
def pot(x, y, s=1): return g(poly([(-46, 0), (46, 0), (34, 74), (-34, 74)], '#d9743f') + rect(-54, -18, 108, 20, '#d9743f', 4), x, y, s)
def plant(x, y, h, lean=0, s=1):
    b = tube(f'M{x},{y} Q{x},{y-h*.6:.0f} {x+lean},{y-h}', 9, STEM)
    for t, sd in ((.35, -1), (.5, 1), (.68, -1), (.82, 1)):
        px = (1-t)**2*x + 2*t*(1-t)*x + t*t*(x+lean); py = (1-t)**2*y + 2*t*(1-t)*(y-h*.6) + t*t*(y-h)
        b += leaf(px + sd * 30, py - 10, 32, 15, -20 * sd + lean * .15)
    return b + leaf(x + lean, y - h - 16, 15, 28, 90 * 0 + lean * .3)
def window(x, y, w, h): return rect(x, y, w, h, SKY, 4) + thin(x + w / 2, y, x + w / 2, y + h, INK, 4) + thin(x, y + h / 2, x + w, y + h / 2, INK, 4)
def moon(x, y, r=28): return path(f'M{x+r*.3},{y-r} A{r},{r} 0 1 0 {x+r},{y+r*.35} A{r*.85},{r*.85} 0 0 1 {x+r*.3},{y-r}Z', '#ffe9a0')
def lamp(x, y, col, d=1): return poly([(x - 24, y - 26), (x + 24, y - 26), (x + 14, y + 20), (x - 14, y + 20)], col) + thin(x, y + 20, x, y + 80, INK, 8) + rect(x - 26, y + 78, 52, 12, GREY, 4) + ''.join(thin(x + d * 36, y - 18 + k * 18, x + d * 84, y - 18 + k * 18, col, 5) for k in range(3))
def panel(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 10)
def finger(x, y, rot=0): return g(path('M0,0 Q-14,-4 -14,-20 L-14,-80 L-30,-130 L46,-130 L40,-70 Q30,-50 14,-60 L14,-20 Q14,-4 0,0Z', SKIN), x, y, 1, rot)
def tmn(x, y, n=7, shut=0, s=1, rot=0):
    """A leaf of a touch-me-not lying to the right, tip at the right; the last `shut` pairs are closed."""
    b = thin(-60, 0, n * 32 + 6, 0, '#4b7a2a', 7)
    for k in range(n):
        c = k >= n - shut; px = k * 32
        for sd in (-1, 1): b += leaf(px + (20 if c else 4), sd * (6 if c else 30), 24 if c else 28, 6 if c else 11, sd * (8 if c else 84))
    return g(b, x, y, s, rot)
def paper(x, y, w=120, h=150, n=5): return rect(x, y, w, h, '#fff', 3) + ''.join(thin(x + 14, y + 28 + i * (h - 40) / n, x + w - 14, y + 28 + i * (h - 40) / n, '#9db4d6', 3) for i in range(n))
def ruler(x, y, w=200, rot=0): return g(rect(0, 0, w, 30, YEL, 3) + ''.join(thin(12 + i * 14, 0, 12 + i * 14, 9 if i % 2 else 14, INK, 2) for i in range(int((w - 16) / 14))), x, y, 1, rot)
def pencil(x, y, s=1, rot=-25): return g(rect(0, 0, 120, 18, YEL, 2) + poly([(120, 0), (148, 9), (120, 18)], '#f3d9b0') + rect(-16, 0, 18, 18, '#f4a6b8', 3), x, y, s, rot)
def tape(x, y): return circ(x, y, 38, ORG) + circ(x, y, 17, CREAM) + poly([(x + 30, y + 24), (x + 78, y + 24), (x + 72, y + 40), (x + 18, y + 38)], '#fff3c9')
def scissors(x, y): return thin(x - 26, y - 60, x + 16, y + 30, '#8f95a8', 12) + thin(x + 26, y - 60, x - 16, y + 30, '#8f95a8', 12) + f'<g fill="none">' + f'<circle cx="{x-24}" cy="{y+48}" r="18" stroke="{RED}" stroke-width="10"/><circle cx="{x+24}" cy="{y+48}" r="18" stroke="{RED}" stroke-width="10"/></g>'
def cup(x, y, lab='', s=1, sp=0):
    b = poly([(-52, 0), (52, 0), (38, 62), (-38, 62)], STEEL) + el(0, 0, 52, 12, '#fffdf5')
    for k in range(6):
        b += circ(-35 + k * 14, -2, 6, '#5e8d3a') if not sp else tube(f'M{-35+k*14},-2 L{-35+k*14},{-sp} q2,-12 10,-4', 5, '#dfe9b0')
    return g(b, x, y, s) + (B(x, y + 42 * s, lab, 26) if lab else '')
def box(x, y, film, w=180, h=150): return rect(x, y, w, h, '#c99a63', 6) + rect(x - 6, y - 24, w + 12, 28, '#b5854f', 6) + rect(x + w / 2 - 34, y + 42, 68, 48, film, 2)
def person(x, y, s=1, shirt='#4aa3df', hair='short', arms='down', legs=True):
    b = (thin(-14, 70, -16, 150, '#4d4660', 16) + thin(14, 70, 16, 150, '#4d4660', 16)) if legs else ''
    if hair == 'plait': b += tube('M20,-50 Q44,-10 34,30', 9, '#1d1a1a')
    A = {'down': ((-52, 50), (52, 50)), 'leaves': ((-84, -36), (84, -36)), 'read': ((34, 20), (44, 30)), 'knees': ((-20, 84), (22, 84))}[arms]
    b += ''.join(tube(f'M{sx},-4 L{ax},{ay}', 12, SKIN) for sx, (ax, ay) in zip((-26, 26), A))
    b += path('M-32,-16 Q0,-28 32,-16 L30,78 L-30,78Z', shirt) + circ(0, -54, 32, SKIN)
    b += path('M-33,-52 Q-36,-92 0,-90 Q36,-92 33,-52 Q20,-72 0,-72 Q-20,-72 -33,-52Z', '#1d1a1a') + dot(-11, -50, 3.5) + dot(11, -50, 3.5) + path('M-9,-37 Q0,-30 9,-37', 'none', 3)
    return g(b, x, y, s)
def grains(x, y, w, h, n=4): return ''.join(circ(x + w * (i + .5) / n, y + h - 11, 8, '#7a4a20') for i in range(n))

# ---- top of the lesson
b = ''
for x, l, t in ((20, 0, 'day 1'), (410, -70, 'some days later')):
    b += panel(x, 40, 370, 470) + window(x + 24, 80, 96, 210) + plant(x + 250, 400, 220, l) + pot(x + 250, 410) + B(x + 185, 555, t, 30)
put('hook', b)
put('summary', panel(15, 60, 250, 480) + tmn(75, 330, 5, 2, .9) + finger(222, 318) + panel(275, 60, 250, 480) + window(292, 130, 80, 180) + shoot(450, 440, 190, -60) + pot(450, 440, .9) + panel(535, 60, 250, 480, '#2b3566') + moon(730, 120) + thin(550, 250, 770, 220, '#8a5a34', 9) + ''.join(leaf(570 + k * 32, 282 - k * 4, 9, 34, 6) + leaf(578 + k * 32, 282 - k * 4, 9, 34, -6) for k in range(6)))
# ---- cards
b = plant(400, 440, 250) + el(400, 450, 130, 20, SOIL)
ic = [(120, 110, sun(0, 0, 26), 'light'), (400, 60, moon(0, 0, 26), 'length of the night'), (670, 110, ''.join(path(f'M-40,{k*16-16} q20,-14 40,0 t40,0', 'none', 5, '#7fa8c9') for k in range(3)), 'wind'), (110, 285, finger(0, 50), 'touch'), (690, 275, leaf(0, 0, 46, 24) + circ(26, -18, 15, CREAM), 'a bite'), (130, 490, drop(0, 0, 1.2), 'water'), (400, 510, '', ''), (670, 480, rect(-10, -44, 20, 70, '#fff', 10) + rect(-4, -14, 8, 36, RED, 3) + circ(0, 30, 15, RED), 'heat and cold')]
for x, y, i, t in ic: b += g(i, x, y) + (B(x, y + (80 if t in ('touch', 'light', 'heat and cold') else 62), t, 26) if t else '')
put('expl.0', b + arrow(400, 485, 400, 540) + B(400, 575, 'gravity pulls down', 26))
b = leaf(130, 270, 105, 52, -15) + rect(150, 235, 22, 22, '#fff', 2) + B(130, 400, 'a leaf') + dashed([(172, 235), (285, 150)]) + dashed([(172, 257), (285, 390)])
b += rect(285, 150, 220, 240, '#d6ecc0', 14) + rect(296, 161, 198, 218, '#eaf6dc', 10) + circ(350, 300, 30, '#c9a0e0') + el(430, 250, 36, 62, SKY) + B(395, 425, 'one cell') + circ(478, 200, 9, '#8e63c9') + circ(330, 200, 9, '#8e63c9') + circ(462, 350, 9, '#8e63c9')
b += dashed([(487, 194), (590, 170)]) + dashed([(487, 207), (590, 320)]) + panel(590, 130, 190, 230) + path('M640,190 q40,-40 70,0 q50,30 10,70 q-10,50 -60,30 q-60,-30 -20,-100Z', '#8e63c9') + B(685, 395, 'one sensor,|a big molecule') + B(400, 90, 'going smaller and smaller', 30) + B(400, 540, 'The purple dots are sensors in the cell.', 25)
put('expl.0.0', b)
b = panel(20, 90, 370, 370) + panel(410, 90, 370, 370) + B(205, 60, 'made by growing', 29) + B(595, 60, 'made by moving water', 29)
b += sun(75, 150, 24) + shoot(170, 420, 180, 0) + shoot(320, 420, 180, -60) + B(170, 448, 'at first', 23) + B(320, 448, 'hours later', 23) + tmn(500, 200, 7, 0, .85) + tmn(500, 360, 7, 7, .85) + B(595, 270, 'at first', 23) + B(595, 420, '1 or 2 seconds later', 23)
put('expl.1', b + B(205, 505, 'The bend stays.') + B(595, 505, 'The leaf opens again|after some minutes.'))
b = lamp(56, 230, YEL) + B(56, 360, 'lamp') + thin(120, 490, 790, 490, SOIL, 10)
for i, (t, be) in enumerate((('nothing|on it', 1), ('dark cap|on the tip', 0), ('clear glass|cap', 1), ('dark cover|lower down', 1))):
    x = 215 + i * 155; d = f'M{x},486 L{x},420 Q{x},340 {x-52},270' if be else f'M{x},486 L{x},262'
    tx, ty = (x - 52, 270) if be else (x, 262); r = -33 if be else 0
    b += tube(d, 16, STEM)
    if i == 1: b += rect(x - 17, 244, 34, 50, DARK, 8)
    if i == 2: b += f'<g transform="rotate({r} {tx} {ty})"><rect x="{tx-18}" y="{ty-16}" width="36" height="52" rx="8" fill="#cfeaf7" fill-opacity=".6" stroke="{INK}" stroke-width="4"/></g>'
    if i == 3: b += tube(f'M{x},478 L{x},420 Q{x},382 {x-11},352', 26, DARK)
    b += B(x - 10, 528, t, 24)
put('expl.2', b + B(420, 70, 'Light comes from the left.', 29) + B(420, 110, 'Which shoots bend to it?', 25))
def ring(cx, cy, r0, r1, a0, a1, f):
    p = lambda r, a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p(r0, a0), p(r1, a0), p(r1, a1), p(r0, a1)
    return path(f'M{x0:.0f},{y0:.0f} L{x1:.0f},{y1:.0f} A{r1},{r1} 0 0 0 {x2:.0f},{y2:.0f} L{x3:.0f},{y3:.0f} A{r0},{r0} 0 0 1 {x0:.0f},{y0:.0f}Z', f), p((r0 + r1) / 2, (a0 + a1) / 2)
b = sun(70, 110, 32) + arrow(125, 150, 200, 200) + B(95, 205, 'light', 26)
for k in range(6):
    for c, (r0, r1) in enumerate(((215, 290), (290, 365))):
        s, (px, py) = ring(170, 520, r0, r1, k * 11, k * 11 + 11, '#d9efb8' if c == 0 else '#b9de86'); b += s
        b += ''.join(dot(px + dx, py + dy, 7, AUX) for dx, dy in (((0, 0),) if c == 0 and k % 2 else () if c == 0 else ((-14, -8), (12, -4), (-2, 12), (18, 14))))
put('expl.3', b + B(260, 410, 'bright side:|shorter cells', 26) + thin(345, 420, 392, 420) + B(665, 290, 'shady side:|longer cells', 26) + thin(585, 300, 515, 330) + dot(560, 480, 8, AUX) + B(580, 488, '= a lot of auxin', 25, 'start') + B(400, 575, 'A shoot cut open, with its cells drawn very big', 24))
b = ''
for i, t in enumerate(('1. Light from above:|auxin equal on|both sides', '2. Light from the left:|more auxin on|the right', '3. The right side|grows longer,|the shoot bends')):
    x = 15 + i * 260; b += panel(x, 60, 250, 370) + B(x + 125, 470, t, 23) + thin(x + 20, 400, x + 230, 400, SOIL, 9)
    b += sun(x + 125, 110, 22) if i == 0 else sun(x + 50, 130, 22) + arrow(x + 72, 158, x + 90, 184)
    b += tube(f'M{x+140},396 L{x+140},190' if i < 2 else f'M{x+150},396 L{x+150},330 Q{x+150},250 {x+96},205', 44, '#d9efb8')
    P = [(x + 125, 215 + k * 42) for k in range(4)] + [(x + 155, 215 + k * 42) for k in range(4)] if i == 0 else [(x + 157 - (k % 2) * 9, 210 + k * 24) for k in range(8)] if i == 1 else [(x + 125, 218), (x + 140, 236), (x + 152, 256), (x + 161, 280), (x + 165, 305), (x + 166, 330), (x + 166, 355), (x + 160, 380)]
    b += ''.join(dot(a, c, 6, AUX) for a, c in P)
put('expl.3.0', b + dot(300, 578, 7, AUX) + B(318, 586, '= auxin', 25, 'start'))
b = ''
for x, be, f, t in ((20, 1, '#ffcf8a', 'jelly with something|from the tips in it'), (410, 0, '#eef3f7', 'plain jelly')):
    b += panel(x, 70, 370, 370, '#d8d5e4') + thin(x + 30, 410, x + 340, 410, SOIL, 9); cx = x + 185
    b += (tube(f'M{cx},406 L{cx},340 Q{cx},260 {cx+46},200', 34, STEM) + g(rect(-22, -30, 24, 28, f, 4), cx + 46, 194, 1, 36)) if be else tube(f'M{cx},406 L{cx},196', 34, STEM) + rect(cx - 22, 150, 24, 28, f, 4)
    b += B(cx, 480, t) + B(cx, 548, 'bends' if be else 'stays straight', 28)
put('expl.4', b + B(400, 45, 'the jelly sits on the left side only, in the dark', 26))
b = ''
for i, t in enumerate(('1. The tips stand|on jelly', '2. Tips away,|cut the jelly', '3. A piece on one|side of the cut', '4. Hours later:|bent away')):
    x = 12 + i * 196; b += panel(x, 90, 188, 330, '#d8d5e4') + B(x + 94, 462, t, 22); c = x + 94
    if i == 0: b += rect(x + 24, 300, 140, 40, '#ffe3b5', 5) + ''.join(tube(f'M{x+50+k*44},296 L{x+50+k*44},262', 18, STEM) + arrow(x + 50 + k * 44, 306, x + 50 + k * 44, 330) for k in range(3))
    if i == 1: b += ''.join(rect(x + 24 + k * 50, 300, 40, 40, '#ffcf8a', 5) for k in range(3))
    if i == 2: b += tube(f'M{c},416 L{c},250', 30, STEM) + rect(c - 20, 206, 22, 26, '#ffcf8a', 4)
    if i == 3: b += tube(f'M{c-10},416 L{c-10},350 Q{c-10},280 {c+30},236', 30, STEM) + g(rect(-20, -28, 22, 26, '#ffcf8a', 4), c + 30, 230, 1, 36)
put('expl.4.0', b + B(400, 56, 'All of it in the dark', 28))
b = ''
for x, c, l, t in ((20, BLUE, -70, 'only blue light'), (410, RED, 0, 'only red light')): b += panel(x, 70, 370, 400) + lamp(x + 60, 180, c) + shoot(x + 245, 420, 230, l) + thin(x + 30, 424, x + 340, 424, SOIL, 9) + B(x + 185, 520, t, 29)
put('expl.5', b)
b = ''.join(B(x, 60, t, 27) for x, t in ((130, 'sensor'), (390, 'answers to'), (650, 'one of its jobs')))
for k, (n, c, l, j) in enumerate((('phototropin', (BLUE,), 'blue light', 'bending|to the light'), ('phytochrome', (RED, '#8a1f1f'), 'red and far-red', 'noticing shade,|waking seeds'), ('cryptochrome', (BLUE,), 'blue light', 'keeping time'), ('one more', ('#a78bd6',), 'ultraviolet', 'protection from|strong sunlight'))):
    y = 90 + k * 122; b += panel(20, y, 760, 110) + B(130, y + 64, n, 26) + ''.join(dot(390 + (i - (len(c) - 1) / 2) * 50, y + 38, 17, q) for i, q in enumerate(c)) + B(390, y + 90, l, 24) + B(650, y + (48 if '|' in j else 64), j, 24)
put('expl.5.0', b)
b = thin(10, 500, 790, 500, SOIL, 10) + sun(80, 90, 32) + shoot(150, 496, 120) + B(150, 545, 'alone: short', 26) + shoot(440, 496, 230, 0, 8) + B(440, 545, 'beside a neighbour:|tall and thin', 26) + plant(660, 496, 330) + leaf(590, 330, 50, 20, 10) + B(690, 545, 'neighbour', 26)
for y in (300, 345, 390): b += f'<line x1="585" y1="{y+5}" x2="470" y2="{y-10}" stroke="#a01c2c" stroke-width="6" stroke-dasharray="14 8"/>' + poly([(470, y - 20), (470, y), (453, y - 12)], '#a01c2c')
put('expl.6', b + B(375, 190, 'far-red light bounces|off the neighbour', 26, col='#a01c2c'))
b = B(380, 50, 'The same plant, three kinds of night', 28)
for k, (n0, n1, fl, t) in enumerate(((16, 24, 0, 'short night'), (9, 24, 0, 'long night'), (9, 24, 1, 'long night, broken|by a short light'))):
    y = 90 + k * 165; f = lambda h: 30 + h * 20
    b += rect(30, y + 20, 480, 60, '#ffe48a', 4) + rect(f(n0), y + 20, 480 - n0 * 20, 60, '#2b3566', 4) + B(f(n0 / 2), y + 58, 'day', 25) + B(f((n0 + 24) / 2) + (40 if fl else 0), y + 58, 'night', 25, col='#fff') + (rect(f(14.5), y + 12, 10, 76, YEL, 2) if fl else '') + B(270, y + 112, t, 24)
    b += shoot(620, y + 125, 100, 0, 8, .8) + (''.join(circ(620 + 17 * math.cos(a), y + 10 + 17 * math.sin(a), 9, '#f4a6b8') for a in [q * math.pi / 3 for q in range(6)]) + circ(620, y + 10, 10, YEL) if k == 1 else '') + B(715, y + 80, 'flowers' if k == 1 else 'no|flowers', 24)
put('expl.7', b)
b = B(400, 55, 'Three days in a dark cupboard', 30, col='#fff')
for k in range(6):
    x = 78 + k * 129; op = k % 2 == 0; b += g(tmn(0, 0, 4, 0 if op else 4, .8), x, 330, 1, -90) + B(x, 440, 'morning' if op else 'evening', 24, col='#fff') + (B(x + 64, 500, f'day {k//2+1}', 27, col='#ffe48a') if op else '') + B(x, 180, 'open' if op else 'closed', 24, col='#fff')
put('expl.8', b, '#2b2f45')
b = B(400, 48, 'The very end of a root, drawn very big', 27)
b += path('M110,90 L110,330 Q110,460 215,470 Q320,460 320,330 L320,90', '#f6e7c8') + path('M110,250 L320,250 L320,330 Q320,460 215,470 Q110,460 110,330Z', '#d9d0f0')
b += ''.join(rect(124 + c * 62, 268 + r * 64, 58, 58, '#fffdf5', 6) + grains(124 + c * 62, 268 + r * 64, 58, 58, 3) for r in range(2) for c in range(3)) + B(215, 170, 'root', 26) + B(215, 515, 'The grains lie at the|bottom of each cell.', 24)
b += path('M410,200 L590,200 L680,200 Q780,205 785,300 Q780,395 680,400 L410,400', '#f6e7c8') + path('M570,200 L680,200 Q780,205 785,300 Q780,395 680,400 L570,400Z', '#d9d0f0')
b += ''.join(rect(584 + c * 64, 208 + r * 62, 58, 58, '#fffdf5', 6) + grains(584 + c * 64, 208 + r * 62, 58, 58, 3) for r in range(3) for c in range(2)) + B(490, 310, 'root', 26) + B(600, 450, 'Root tilted: the grains have|slid to the new lowest side.', 24) + B(660, 180, 'root cap', 25) + B(360, 365, 'root|cap', 25) + arrow(372, 90, 372, 160) + B(390, 130, 'down', 25, 'start')
put('expl.9', b)
def bean(x, y, turned):
    b = el(x, y, 46, 30, '#b98a4a')
    b += (path(f'M{x+40},{y} Q{x+100},{y} {x+108},{y+80}', 'none', 16) + path(f'M{x+40},{y} Q{x+100},{y} {x+108},{y+78}', 'none', 10, '#fffdf5') + tube(f'M{x-40},{y} Q{x-95},{y} {x-100},{y-76}', 11, STEM) + leaf(x - 100, y - 90, 12, 24)) if turned else tube(f'M{x+42},{y} L{x+105},{y}', 10, '#fffdf5') + tube(f'M{x-42},{y} L{x-100},{y}', 11, STEM) + leaf(x - 114, y, 22, 11)
    return b
b = panel(20, 80, 370, 390, '#4a4763') + panel(410, 80, 370, 390, '#4a4763') + bean(200, 280, 0) + bean(595, 280, 1) + B(205, 520, 'laid on its side') + B(595, 520, 'one day later')
W_ = lambda x, y, t: B(x, y, t, 25, col='#fff')
put('expl.9.0', b + W_(85, 330, 'shoot') + W_(305, 330, 'root') + W_(495, 150, 'shoot') + W_(700, 400, 'root') + B(400, 50, 'in the dark', 28))
b = rect(0, 90, 800, 510, '#b98a58', 0) + path('M470,600 Q480,330 800,300 L800,600Z', '#5d3f26') + B(660, 540, 'damp soil', 27, col='#fff') + B(110, 560, 'dry soil', 27)
d = 'M240,90 L240,250 Q240,272 262,274 L372,274 Q392,276 392,300 L392,370 Q395,450 560,480'
put('expl.11', b + el(290, 330, 84, 50, '#9a9aa6') + B(290, 340, 'stone', 26) + path(d, 'none', 20) + path(d, 'none', 13, '#fff6e0') + shoot(240, 90, 70, 0, 10, .8) + B(400, 210, '1. touches the stone|and slides along it', 24, 'start') + B(420, 345, '2. turns down|at the edge', 24, 'start') + B(690, 410, '3. grows to|the damp side', 24, col='#fff'), SKY)
b = ''
for y, lim in ((170, 0), (430, 1)):
    b += tube(f'M30,{y} L230,{y}', 34, STEM) + el(310, y, 96, 76, '#cfe8ae')
    b += ''.join(circ(245 + k * 43, y - 34, 21, '#7cc5ea') for k in range(4))
    b += ''.join((el(245 + k * 43, y + 34, 14, 7, '#a8c9d6') if lim else circ(245 + k * 43, y + 34, 21, '#7cc5ea')) for k in range(4))
    b += ''.join(drop(265 + k * 45, y + 102, .7) for k in range(3)) if lim else ''
    b += g(tmn(0, 0, 6, 0 if not lim else 6, 1), 450, y, 1, 24 if lim else 0) if lim else tmn(455, y, 7, 0, 1)
put('expl.12', b + B(110, 120, 'leaf stalk') + B(310, 75, 'joint: all cells full of water') + B(640, 265, 'leaf held out') + B(400, 322, 'after a touch: the lower cells lose water and go soft', 25) + B(130, 490, 'water goes out', 24) + B(660, 400, 'the leaf drops', 25))
b = ''
for k, (s, t) in enumerate(((1, 'just touched'), (3, '1 second later'), (6, '2 seconds later'))): b += tmn(330, 130 + k * 175, 8, s, 1.25) + B(20, 138 + k * 175, t, 24, 'start')
put('expl.12.0', b + finger(640, 116) + B(720, 180, 'touched here', 24))
def trap(x, y, shut):
    b = ''
    for sd in (-1, 1):
        r = sd * (6 if shut else 46)
        b += g(path('M0,0 C-60,-50 -50,-150 0,-180 C34,-150 34,-50 0,0Z' if sd < 0 else 'M0,0 C60,-50 50,-150 0,-180 C-34,-150 -34,-50 0,0Z', GREEN) + ''.join(thin(sd * -14 + sd * k * 9, -168 + abs(k - 1) * 8, sd * -30 + sd * k * 9, -204 + k * 6, '#4b7a2a', 5) for k in range(4)) + ('' if shut else ''.join(thin(sd * -20, -62 - k * 32, sd * -44, -70 - k * 32, INK, 3) for k in range(3))), x, y, 1, r)
    return b + tube(f'M{x},{y} L{x},{y+90}', 16, STEM)
def fly(x, y): return el(x, y, 20, 12, DARK) + circ(x + 20, y - 3, 9, '#a33') + el(x - 6, y - 14, 16, 8, '#dfeaf2', -20)
def bolt(x, y): return poly([(x, y), (x + 18, y), (x + 8, y + 20), (x + 22, y + 20), (x - 8, y + 56), (x + 2, y + 28), (x - 10, y + 28)], YEL)
b = panel(20, 70, 370, 400) + panel(410, 70, 370, 400) + trap(205, 360, 0) + fly(168, 276) + bolt(205, 90) + trap(595, 360, 1) + bolt(565, 90) + bolt(615, 90)
put('expl.13.0', b + B(205, 515, 'one touch on a hair:|nothing moves', 26) + B(595, 515, 'a second touch soon after:|shut', 26) + B(400, 45, 'The yellow marks are electric pulses.', 25))
b = ''
for x in (270, 480, 690): b += rect(x - 10, 90, 20, 400, '#d6b45f', 4)
for k, (x, t) in enumerate(((150, 'swings round|in circles'), (360, 'touches the stick|and starts to curl'), (580, 'winds round, and|twists into a spring'))):
    b += tube(f'M{x-90 if k==0 else x-70},500 L{x-90 if k==0 else x-70},110', 14, '#4b9b3a') + B(x - (10 if k == 0 else -20 if k == 1 else -60), 535, t, 24)
b += path('M60,300 Q130,200 190,260 Q215,290 185,310', 'none', 6, '#4b7a2a') + arc_ if (arc_ := curve('M110,210 Q160,150 215,205')) else ''
b += path('M290,290 Q380,240 470,272 Q505,285 492,310', 'none', 6, '#4b7a2a')
sp = 'M510,300 ' + ' '.join(f'q9,-26 18,0 q-4,22 -4,0' for _ in range(11))
b += path(sp, 'none', 5, '#4b7a2a') + ''.join(path(f'M676,{286+k*18} Q690,{300+k*18} 706,{282+k*18}', 'none', 7, '#4b7a2a') for k in range(4))
put('expl.14', b + B(400, 50, 'the same kind of tendril at three times', 26))
def rosette(x, y, glow, s=1):
    b = ''
    for k, a in enumerate((0, 60, 120, 180, 240, 300)):
        on = k in glow; f = '#ffe45c' if on else GREEN
        b += g(path('M0,0 L0,-34 C-34,-50 -30,-104 0,-112 C30,-104 34,-50 0,-34', f) + (circ(20, -96, 12, '#fff') if k == 1 else ''), x, y, s, a)
    return b + circ(x, y, 14 * s, '#ffe45c' if len(glow) > 1 else GREEN)
b = ''
for k, (gl, t) in enumerate((((1,), 'just bitten'), ((1, 2, 0), 'about half a|minute later'), ((0, 1, 2, 3, 4, 5), 'about two|minutes later'))): x = 135 + k * 265; b += panel(x - 125, 110, 250, 300, '#3a3f5c') + rosette(x, 268, gl, 1.0) + B(x, 455, t, 25)
put('expl.15.0', b + B(400, 60, 'yellow = more calcium in the cells', 27) + B(400, 560, 'The hole in one leaf is where the caterpillar bit.', 24))
b = shoot(400, 430, 170, 0, 14) + leaf(300, 330, 90, 36, 18) + leaf(510, 330, 90, 36, -18) + tube('M400,360 L372,350', 8, STEM) + tube('M400,360 L428,350', 8, STEM) + ground(430, SOIL) + circ(228, 290, 20, CREAM)
for k in range(5): b += circ(150 + k * 17, 290 - (k % 2) * 7, 14, '#e8c33a')
put('expl.15', b + dot(226 - 10, 288, 3) + B(140, 205, 'a caterpillar|bites here', 26) + B(630, 250, 'How does this leaf|find out?', 26) + arrow(630, 295, 585, 318))
b = rect(20, 420, 760, 30, SOIL, 2) + rect(70, 310, 120, 110, '#c99a63', 6) + circ(160, 340, 16, STEEL) + B(130, 490, 'sends out|radio waves', 25) + rect(370, 120, 60, 300, '#c8795a', 2) + ''.join(thin(370, 150 + k * 30, 430, 150 + k * 30, INK, 2) for k in range(9)) + B(400, 490, 'a thick wall', 25) + rect(610, 310, 120, 110, '#c99a63', 6) + path('M660,310 q-50,-60 20,-80', 'none', 5) + circ(690, 228, 20, YEL) + B(670, 490, 'catches them|and rings a bell', 25)
put('expl.16', b + ''.join(f'<path d="M{200+k*34},{320-k*6} q14,30 0,{50+k*12}" fill="none" stroke="{BLUE}" stroke-width="6"/>' for k in range(4)) + ''.join(f'<path d="M{455+k*34},{300-k*3} q14,40 0,{85+k*6}" fill="none" stroke="{BLUE}" stroke-width="6"/>' for k in range(4)) + B(400, 60, 'Kolkata, 1895: radio waves go through walls', 28))
b = panel(20, 90, 370, 360) + panel(410, 90, 370, 360)
for x in (90, 250): b += thin(x - 40, 420, x + 60, 420, SOIL, 9)
b += shoot(90, 416, 150, 0, 11) + shoot(250, 416, 220, 0, 11) + dashed([(60, 260), (325, 260)]) + dashed([(215, 190), (325, 190)]) + arrow(308, 255, 308, 198) + B(354, 232, '2 cm', 25) + B(205, 500, 'In one day you can see it.') + shoot(510, 416, 150, 0, 11) + shoot(660, 416, 150, 0, 11) + thin(460, 420, 730, 420, SOIL, 9)
put('expl.17', b + B(595, 500, 'In one second it is only|0.00023 millimetres.') + B(90, 130, 'today', 24) + B(250, 130, 'tomorrow', 24) + B(510, 130, 'now', 24) + B(660, 130, '1 second later', 24))
def lever(px, py, x1, rise, d=0): return (dashed if d else lambda p: line(p, 9))([(px, py), (x1, py - rise)])
b = shoot(130, 540, 150, 0, 12, .8) + thin(130, 380, 130, 352, INK, 4) + lever(100, 350, 400, 0) + lever(100, 350, 400, 30, 1) + circ(100, 350, 11, RED) + thin(400, 350, 400, 252, INK, 4) + lever(340, 250, 640, 0) + lever(340, 250, 640, 150, 1) + circ(340, 250, 11, RED) + rect(664, 70, 90, 260, DARK, 4)
b += dot(676, 250, 5, '#fff') + dot(676, 100, 5, '#fff') + arrow(650, 240, 650, 110) + B(708, 365, 'dark glass|plate', 24) + B(560, 285, 'lever 2', 25) + B(270, 390, 'lever 1', 25) + B(165, 500, 'the shoot grows|a tiny bit', 24, 'start') + circ(470, 470, 11, RED) + B(492, 478, '= fixed point, the lever', 24, 'start') + B(492, 508, 'turns here', 24, 'start') + dashed([(455, 545), (485, 545)]) + B(492, 553, '= after growing', 24, 'start') + B(455, 110, 'the pointer moves|a long way', 25)
put('expl.17.0', b)
b = ''
for x, st, t in ((20, 14, 'growing slowly:|dots close together'), (410, 36, 'growing fast:|dots far apart')): b += rect(x, 80, 370, 380, DARK, 6) + ''.join(dot(x + 60 + k * 28, 430 - k * st, 7, '#fff') for k in range(10)) + B(x + 185, 505, t, 26)
put('expl.17.1', b + B(400, 50, 'The same time between one dot and the next', 27))
b = pot(110, 430) + tube('M110,412 L110,330', 9, STEM) + tmn(150, 320, 4, 0, .9) + thin(270, 320, 270, 210, INK, 3) + line([(250, 200), (480, 210)], 7) + circ(330, 203, 10, RED) + B(330, 170, 'light pointer', 25) + arrow(450, 198, 450, 168) + arrow(450, 222, 450, 252) + B(440, 290, 'shakes', 24) + rect(500, 90, 200, 330, DARK, 6) + ''.join(dot(512 + k * 22, 212, 5, '#fff') for k in range(8)) + arrow(560, 455, 660, 455) + B(610, 500, 'the plate slides|to the side', 25) + B(284, 290, 'thread', 24, 'start')
put('expl.18', b + B(600, 250, 'a row of dots', 24, col='#fff') + B(110, 550, 'touch-me-not', 25))
b = rect(40, 130, 720, 300, DARK, 6) + ''.join(dot(110 + k * 32, 230, 8, '#fff') for k in range(11)) + ''.join(dot(430 + (k + 1) * 32, 230 + (k + 1) ** 1.8 * 7, 8, '#fff') for k in range(6)) + bolt(106, 150) + f'<path d="M110,262 L110,280 L430,280 L430,262" fill="none" stroke="{YEL}" stroke-width="5"/>' + B(270, 322, '10 gaps = 10 hundredths', 25, col='#fff') + B(270, 354, 'of a second', 25, col='#fff') + B(110, 105, 'shock', 26) + B(560, 105, 'here the leaf begins to move', 26) + arrow(440, 125, 432, 210).replace('class="o"', 'class="o" style="stroke:#f6c744"')
put('expl.18.0', b + B(400, 490, 'From one dot to the next is one hundredth of a second.', 25))
b = ''
for k, (h, c, t) in enumerate((('held up', '#cfe8ae', 'Ordinary plants|carry electric|signals.||They respond|more slowly|when tired.'), ('did not', '#f6c9bd', 'Living cells|pump water|up the stem.||(It is pulled|up from the|leaves.)'), ('still argued', '#ffe9a0', 'Do the signals|mean that a|plant feels|something?'))): x = 15 + k * 262; b += panel(x, 90, 246, 420, c) + B(x + 123, 140, h, 30) + B(x + 123, 210, t, 25)
put('expl.19', b + B(400, 55, 'What Bose said about plants', 30))
b = ground(470, SOIL)
for x, dr, t in ((190, 1, 'too little water:|10 to 35 clicks an hour'), (590, 0, 'enough water:|hardly any clicks')):
    b += tube(f'M{x},470 L{x},250', 13, STEM) + ''.join(leaf(x + sd * 46, yy + (22 if dr else -14), 46, 20, sd * (48 if dr else -22)) for sd, yy in ((-1, 300), (1, 340), (-1, 380), (1, 265))) + rect(x + 120, 330, 30, 70, DARK, 14) + thin(x + 135, 400, x + 135, 470, INK, 6) + B(x + 20, 110, t, 26)
    b += ''.join(thin(x + 20 + k * 22, 215 - (k % 2) * 16, x + 30 + k * 22, 195 - (k % 2) * 16, RED, 6) for k in range(4)) if dr else ''
put('expl.21', b + B(400, 560, 'black: microphones. red: clicks too high for our ears', 24, col='#fff'))
# ---- steps of the experiment
b = B(400, 55, 'Day 2', 30) + el(400, 190, 330, 22, '#dfe3ea') + B(400, 150, 'a plate on top, then into a dark cupboard', 25)
put('setup.e1.1', b + ''.join(cup(150 + k * 250, 320, '', 1.9) + ''.join(circ(85 + k * 250 + i * 26, 302, 9, '#5e8d3a') for i in range(6)) + B(150 + k * 250, 398, l, 34) + B(150 + k * 250, 490, f'for the {c}|window', 25) for k, (l, c) in enumerate((('R', 'red'), ('B', 'blue'), ('C', 'clear')))))
put('setup.e1.2', B(400, 60, 'Day 3', 30) + cup(330, 350, '', 2.4, 18) + g(el(0, 0, 44, 20, STEEL) + thin(42, 0, 190, -60, '#8f95a8', 12), 470, 230) + drop(440, 275, .9) + drop(415, 300, .7) + B(330, 560, 'one spoonful of water, then tip out the rest', 26))
b = B(400, 60, 'Day 4', 30)
for k, (f, t) in enumerate((('#e8473a', '2 layers of|red film'), ('#3f7fe0', '2 layers of|blue film'), ('#eef8fd', '1 piece of|clear plastic'))): b += box(60 + k * 250, 200, f) + B(150 + k * 250, 410, t, 26)
put('setup.e1.3', b + B(400, 520, 'Same box, same size of window, same height', 27) + B(400, 560, 'A grown-up cuts the windows.', 25))
b = B(590, 50, 'Day 5', 30) + rect(30, 70, 130, 440, SKY, 2) + thin(95, 70, 95, 510, INK, 4) + thin(30, 290, 160, 290, INK, 4) + B(95, 548, 'bright window', 25) + rect(190, 440, 590, 20, SOIL, 2)
for k, (f, l) in enumerate((('#e8473a', 'R'), ('#3f7fe0', 'B'), ('#eef8fd', 'C'))):
    y = 90 + k * 118; b += poly([(240, y), (420, y), (450, y + 30), (270, y + 30)], '#b5854f') + rect(270, y + 30, 180, 66, '#c99a63', 3) + poly([(240, y), (270, y + 30), (270, y + 96), (240, y + 66)], '#a87845') + poly([(247, y + 28), (263, y + 44), (263, y + 74), (247, y + 58)], f) + B(360, y + 74, l, 30) + f'<line x1="172" y1="{y+48}" x2="228" y2="{y+50}" stroke="#f2a516" stroke-width="6"/>'
put('setup.e1.4', b.replace(rect(190, 440, 590, 20, SOIL, 2), '') + B(620, 220, 'The little windows|face the daylight.', 25) + B(620, 330, 'Lids closed.', 25) + B(450, 500, 'the three boxes seen from above', 24))
def table(x, y, cw, ch, heads, rows, size=23, w0=None):
    b = ''; w0 = w0 or cw
    for r, row in enumerate([heads] + rows):
        for c in range(len(heads)): X = x + (w0 + (c - 1) * cw if c else 0); b += rect(X, y + r * ch, cw if c else w0, ch, '#f7e3a3' if r == 0 or c == 0 else '#fff', 0) + B(X + (cw if c else w0) / 2, y + r * ch + ch / 2 + (8 if '|' not in row[c] else -5), row[c], size)
    return b
put('setup.e1.6', B(400, 50, 'Day 7', 30) + table(40, 80, 230, 62, ['window', 'leaning after|24 hours', 'leaning after|48 hours'], [['red', '', ''], ['blue', '', ''], ['clear', '', '']], 24, 200) + panel(40, 360, 690, 200) + B(60, 410, 'I thought:', 26, 'start') + B(60, 470, 'I saw:', 26, 'start') + B(60, 530, 'I think it happened because:', 26, 'start') + thin(200, 414, 700, 414, '#9db4d6') + thin(150, 474, 700, 474, '#9db4d6') + thin(430, 534, 700, 534, '#9db4d6'))
# ---- game
def grid(up=()): return ''.join(rect(60 + c * 116, 50 + r * 128, 100, 112, '#fff' if (r, c) in up else '#7a6bb0', 8) for r in range(4) for c in range(6))
put('setup.g1.0', grid() + B(400, 585, '24 cards, face down', 25))
put('setup.g1.1', grid({(1, 1), (2, 4)}) + ''.join(thin(190 + dx, 210 + dy + k * 18, 262 + dx, 210 + dy + k * 18, GREY, 4) for dx, dy in ((0, 0), (348, 128)) for k in range(4)) + B(400, 585, 'two cards turned over', 25))
b = rect(40, 400, 720, 50, SOIL, 6) + person(190, 300, 1.3, '#e8743b', 'plait', legs=False) + person(610, 300, 1.3, '#4aa3df', legs=False)
put('setup.g1.2', b + rect(30, 395, 740, 60, SOIL, 6) + ''.join(rect(130 + k * 7, 372 - k * 6, 90, 20, '#fff', 3) for k in range(5)) + ''.join(rect(560 + k * 7, 372 - k * 6, 90, 20, '#fff', 3) for k in range(4)) + B(400, 520, 'How many pairs in each pile?', 28))
# ---- activities
b = rect(60, 470, 680, 16, SOIL, 2)
put('setup.a1.0', b + person(250, 300, 1.15, GREEN, 'plait', 'leaves') + person(600, 290, 1.25, '#c26bb0', 'plait', 'read') + paper(630, 300, 60, 76, 3) + B(250, 530, 'arms = leaves, body = stem,|feet = roots', 25) + B(600, 530, 'someone reads', 25))
chair = rect(0, 0, 14, 190, BROWN, 2) + rect(0, 90, 100, 14, BROWN, 2) + rect(86, 100, 14, 90, BROWN, 2) + rect(0, 0, 14, 90, BROWN, 2)
put('setup.a1.1', b + person(210, 300, 1.15, GREEN, 'plait', 'down') + g(chair, 340, 282) + person(610, 290, 1.25, '#c26bb0', 'plait', 'read') + paper(640, 300, 60, 76, 3) + B(390, 530, 'the stick', 25) + B(210, 530, 'the plant', 25) + B(610, 530, 'someone reads', 25))
put('setup.a1.2', rect(90, 40, 620, 520, '#fff', 4) + ''.join(rect(110 + c * 148, 70 + r * 240, 136, 170, '#fdf8ea', 4) + B(178 + c * 148, 100 + r * 240, str(r * 4 + c + 1), 26) + B(178 + c * 148, 272 + r * 240, 'quick / slow', 22) for r in range(2) for c in range(4)))
put('setup.a2.0', ''.join(rect(190, 440 - k * 72, 144, 72, '#d9efb8', 0) for k in range(6)) + B(262, 550, 'the tower, 12 cm tall', 25) + rect(500, 230, 200, 100, '#d9efb8', 0) + B(600, 370, '4 cm wide', 26) + B(712, 290, '2 cm', 26, 'start') + B(600, 190, 'one cell', 27))
b = rect(260, 150, 280, 210, '#fff', 0) + poly([(260, 360), (260, 220), (540, 150), (540, 360)], '#b9de86') + dashed([(260, 220), (540, 150)], RED, 6) + B(225, 300, '2 cm', 27) + B(585, 265, '3 cm', 27) + B(400, 400, '4 cm', 27) + dot(260, 220, 8, RED) + B(400, 110, 'cut along the red line', 27)
put('setup.a2.1', b + B(400, 470, 'Left edge: 2 cm. Right edge: 3 cm.', 27) + B(400, 515, 'Make six of these.', 27))
put('setup.a2.2', ''.join(rect(90, 110 + k * 130, 620, 100, '#fff', 8) + B(400, 172 + k * 130, t, 32) for k, t in enumerate(('bright side', 'shady side', 'light, with an arrow'))) + B(400, 65, 'Write these next to your second shoot', 28) + B(400, 560, 'Where does each one go?', 27))
put('setup.a3.0', table(30, 60, 130, 76, ['', 'plant 1', 'plant 2', 'plant 3'], [[t, '', '', ''] for t in ('1. Where is the light?', '2. Is the stem leaning?', '3. Does anything touch it?', '4. Is there water?', '5. Are others close?', '6. Has it been bitten?')], 24, 350).replace('3. Does anything touch it?', '3. Is anything touching?').replace('6. Has it been bitten?', '6. Any bites?'))
b = ground(470, '#cdbd94') + rect(520, 90, 260, 380, '#d9b48a', 2) + shoot(560, 470, 150, -26, 9) + leaf(530, 400, 32, 13, 20) + leaf(584, 410, 32, 13, -20) + circ(520, 394, 8, '#d9b48a')
put('setup.a3.1', b + person(250, 320, 1.15, '#f28c28', 'plait', 'knees') + B(250, 550, 'look, don\'t touch', 27) + B(650, 200, 'a weed|by a wall', 26))
put('setup.p1.0', window(290, 40, 220, 150) + rect(40, 440, 720, 20, SOIL, 2) + plant(160, 350, 190) + pot(160, 358, 1.05) + B(160, 510, 'one pot stands', 26) + poly([(380, 440), (760, 440), (740, 412), (400, 412)], STEEL) + g(plant(0, 0, 190) + pot(0, 8, 1.05) + el(0, -8, 58, 15, '#f4a6b8'), 500, 366, 1, 90) + B(570, 510, 'one lies on a tray, a cloth|tied over the soil', 26) + B(570, 90, 'The stem points|along the window.', 24, 'start'))
put('setup.p1.1', rect(230, 90, 300, 330, '#fff', 3) + plant(380, 420, 250) + pot(380, 424, 1.1) + pencil(440, 270, 1.1, 150) + path('M389,420 Q389,300 389,262', 'none', 4, '#4d4660') + B(150, 180, 'paper behind|the plant', 25) + B(650, 260, 'the pencil|follows|the stem', 25) + B(400, 560, 'Write the day on the sheet.', 26))
b = B(400, 70, 'the lying plant', 28)
for k in range(5): x = 20 + k * 155; b += rect(x, 110, 142, 330, '#fff', 3) + B(x + 71, 480, f'day {k+1}', 27) + (path(f'M{x+14},340 L{x+120},340', 'none', 5, '#4d4660') if k == 0 else B(x + 71, 300, '?', 50, col=GREY))
put('setup.p1.2', b + B(400, 545, 'What line will you get on the other days?', 26))
b = rect(30, 440, 740, 24, SOIL, 2) + rect(60, 424, 480, 14, YEL, 2) + poly([(40, 414), (110, 414), (110, 440), (40, 440)], '#fff3c9') + thin(535, 430, 690, 430, '#4aa3df', 9) + rect(700, 250, 50, 190, '#fff', 3) + ''.join(thin(700, 265 + k * 16, 720, 265 + k * 16, INK, 2) for k in range(11)) + rect(100, 300, 70, 16, '#fff', 2) + arrow(135, 322, 135, 408)
put('setup.ch1.0', b + B(75, 510, 'tape', 26) + B(300, 400, 'ruler, 30 cm', 26) + B(615, 400, 'straw, 10 cm', 26) + B(660, 225, 'card to mark on', 25) + B(245, 235, '10 sheets of paper: push in here,|2 cm from the taped end', 25) + B(400, 560, 'seen from the side', 24))
put('setup.ch1.1', table(30, 90, 150, 88, ['what I changed', 'try 1', 'try 2', 'try 3'], [['stack 2 cm from|the taped end', '', '', ''], ['stack 1 cm from|the taped end', '', '', ''], ['longer pointer', '', '', '']], 25, 290) + B(400, 510, 'Write how far the tip moved, in millimetres.', 26))
b = rect(30, 470, 740, 24, SOIL, 2) + line([(70, 462), (400, 420)], 12, f'stroke="{YEL}"') + rect(110, 455, 50, 12, '#fff', 1) + circ(70, 462, 11, RED) + rect(300, 390, 50, 80, BROWN, 3) + line([(325, 384), (720, 200)], 12, f'stroke="{YEL}"') + circ(325, 384, 11, RED) + thin(398, 418, 398, 354, INK, 5) + arrow(745, 330, 745, 200)
put('setup.ch1.2', b + B(190, 545, 'first ruler', 26) + B(520, 250, 'second ruler', 26, 'end') + B(240, 345, 'a block to lift it up', 24) + circ(480, 545, 11, RED) + B(500, 553, '= taped end, turns here', 24, 'start') + B(590, 420, 'seen from the side', 24))
put('setup.ch1.3', rect(140, 30, 520, 540, '#fff', 4) + B(400, 80, 'My best design', 30) + rect(180, 105, 440, 290, '#fdf8ea', 4) + B(400, 255, 'draw it here', 27, col=GREY) + B(180, 445, 'How many times bigger:', 25, 'start') + thin(470, 449, 620, 449, '#9db4d6') + B(180, 500, 'How I measured it:', 25, 'start') + thin(420, 504, 620, 504, '#9db4d6') + thin(180, 545, 620, 545, '#9db4d6'))
# ---- things needed
def things(k, *r):
    b = ''; n = len(r); cols = 3 if n > 4 else 2 if n > 1 else 1; rows = math.ceil(n / cols)
    for i, (s, x0, y0, t) in enumerate(r): cx = 800 / cols * (i % cols + .5); cy = (600 / rows) * (i // cols + .5) - 20; b += g(s, cx + x0, cy + y0) + B(cx, cy + (600 / rows) * .36, t, 24)
    put(k, b, '#f6e6c4')
bx = g(rect(0, 0, 100, 70, '#c99a63', 4) + rect(-4, -16, 108, 18, '#b5854f', 4), 0, 0)
things('flow.a1', (rect(-120, -60, 240, 110, '#fff', 4) + arrow(0, 75, 118, 75) + arrow(0, 75, -118, 75), 0, -20, 'free space, 2 metres wide'), (chair, -50, -100, 'a chair'), (paper(-50, -65, 100, 130), 0, 0, 'paper'), (pencil(-60, 20), 0, 0, 'a pencil'))
things('flow.a2', (paper(-50, -65, 100, 130, 0), 0, 0, 'a sheet of paper'), (ruler(-100, 0, 200, -10), 0, 0, 'a ruler'), (pencil(-60, 20), 0, 0, 'a pencil'), (scissors(0, 0), 0, 0, 'scissors'), (tape(-15, 0), 0, 0, 'sticky tape'))
things('flow.a3', (rect(-50, -65, 100, 130, BLUE, 5) + rect(-28, -45, 56, 34, '#fff', 3), 0, 0, 'a notebook'), (pencil(-60, 20), 0, 0, 'a pencil'), (g(plant(0, 0, 90) + pot(0, 6, .8), 0, 10, .9), -80, 0, '') , (tube('M0,60 L0,-10', 20, BROWN) + circ(0, -40, 52, GREEN), 0, 0, ''))
b = rect(50, 50, 100, 130, BLUE, 5) + rect(72, 72, 56, 34, '#fff', 3) + B(100, 225, 'a notebook') + pencil(230, 140) + B(300, 225, 'a pencil') + plant(140, 450, 120) + pot(140, 456, .9) + tube('M400,520 L400,400', 24, BROWN) + circ(400, 350, 72, GREEN) + shoot(650, 522, 110, 20, 8) + leaf(625, 470, 30, 12, 20) + thin(590, 524, 710, 524, SOIL, 8) + B(400, 575, 'three plants: one in a pot, a tree, a weed', 26)
put('flow.a3', b, '#f6e6c4')
b = path('M50,180 Q110,80 170,180Z', '#6fa83c') + B(110, 220, 'whole moong', 24) + ''.join(cup(270 + k * 90, 130, '', .75) for k in range(3)) + B(360, 220, '3 small cups', 24) + ''.join(circ(590 + k * 40, 140 - (k % 2) * 22, 30, '#fff') for k in range(3)) + B(630, 220, 'cotton wool', 24)
b += ''.join(g(bx, 40 + k * 125, 320, 1) for k in range(3)) + B(215, 425, '3 boxes with lids', 24) + rect(450, 300, 80, 90, '#e8473a', 2) + rect(550, 300, 80, 90, '#3f7fe0', 2) + rect(650, 300, 80, 90, '#eef8fd', 2) + B(595, 425, 'red film, blue film, clear plastic', 24)
b += g(scissors(0, 0), 70, 500, .7) + g(tape(0, 0), 175, 500, .8) + el(320, 510, 60, 16, STEEL) + ruler(420, 490, 130) + g(paper(0, 0, 70, 80, 3), 590, 460) + pencil(690, 510, .6) + B(400, 580, 'scissors, tape, a plate, a ruler, paper, a pencil', 24)
put('flow.e1', b, '#f6e6c4')
b = ruler(40, 100, 230) + B(155, 190, 'a 30 cm ruler', 24) + thin(320, 130, 500, 100, BLUE, 12) + B(410, 190, 'a straw', 24) + el(630, 115, 30, 44, '#e8743b') + thin(630, 158, 700, 150, '#e8743b', 4) + B(650, 190, 'thread', 24)
b += ''.join(rect(50 + k * 5, 290 - k * 5, 110, 80, '#fff', 2) for k in range(5)) + B(120, 410, '10 sheets of paper', 24) + tape(350, 310) + B(360, 410, 'tape', 24) + g(pencil(0, 0), 480, 340) + rect(660, 300, 70, 36, '#f4a6b8', 6) + B(600, 410, 'pencil and eraser', 24) + rect(90, 470, 80, 60, SKY, 6) + g(rect(0, 0, 90, 34, GREY, 4) + poly([(90, -8), (116, -18), (116, 52), (90, 42)], STEEL), 230, 485) + B(220, 575, 'if you like: mirror, torch', 24) + rect(520, 455, 80, 90, '#fff', 3) + ''.join(thin(520, 468 + k * 12, 538, 468 + k * 12, INK, 2) for k in range(6)) + B(560, 575, 'a card to mark on', 24)
put('flow.ch1', b, '#f6e6c4')
# ---- flashcards and things to spot
put('term.3', ground(300, SOIL) + sun(90, 90, 30) + shoot(330, 300, 190, -60) + path('M330,300 Q330,420 350,520', 'none', 18) + path('M330,300 Q330,420 350,518', 'none', 11, '#fff6e0') + arrow(450, 260, 450, 130) + B(470, 180, 'the shoot grows|up, to the light', 27, 'start') + arrow(450, 380, 450, 510) + B(470, 440, 'the root|grows down', 27, 'start', '#fff'), SKY)
b = B(400, 60, 'one day and one night, 24 hours', 28)
for y, n0, t in ((110, 15, 'short night: no flowers yet'), (340, 11, 'long night: this rice flowers')): b += rect(80, y, 640, 90, '#ffe48a', 4) + rect(80 + n0 * 26.7, y, 640 - n0 * 26.7, 90, '#2b3566', 4) + B(80 + n0 * 13.3, y + 55, 'day', 29) + B(80 + (n0 + 24) * 13.3, y + 55, 'night', 29, col='#fff') + B(400, y + 140, t, 28)
put('term.11', b)
b = B(400, 60, 'in a dark cupboard', 29, col='#fff') + g(tmn(0, 0, 6, 0, 1.2), 220, 400, 1, -90) + g(tmn(0, 0, 6, 6, 1.2), 580, 400, 1, -90) + B(220, 530, 'morning: open', 28, col='#fff') + B(580, 530, 'evening: closed', 28, col='#fff')
put('term.13', b, '#2b2f45')
put('term.16', path('M290,40 L290,330 Q290,510 400,520 Q510,510 510,330 L510,40', '#f6e7c8') + path('M276,350 Q400,420 524,350 Q524,530 400,545 Q276,530 276,350Z', '#c9b8ea') + B(400, 170, 'root', 30) + B(400, 465, 'root cap', 30) + B(640, 300, 'grows|this way', 26) + arrow(640, 360, 640, 480))
b = tube('M20,300 L250,300', 44, STEM) + el(370, 300, 130, 110, '#cfe8ae') + ''.join(circ(285 + k * 56, 250, 27, '#7cc5ea') for k in range(4)) + ''.join(el(285 + k * 56, 355, 18, 9, '#a8c9d6') for k in range(4)) + g(tube('M0,0 L210,0', 30, STEM), 500, 320, 1, 28)
put('term.20', b + B(130, 250, 'leaf stalk', 27) + B(370, 165, 'cells full of water', 27) + B(370, 455, 'cells that lost water', 27) + B(680, 290, 'the leaf drops', 27) + B(370, 60, 'the joint, drawn very big', 28))
put('term.28', pot(110, 470) + shoot(110, 455, 150, 0, 11, .8) + thin(110, 300, 110, 262, INK, 4) + line([(80, 260), (370, 260)], 9) + circ(80, 260, 11, RED) + thin(370, 260, 370, 170, INK, 4) + line([(315, 168), (600, 130)], 9) + circ(315, 168, 11, RED) + rect(615, 80, 150, 330, DARK, 6) + ''.join(dot(630 + k * 15, 350 - k * 26, 6, '#fff') for k in range(9)) + B(240, 310, 'lever 1', 27) + B(450, 200, 'lever 2', 27) + B(690, 455, 'dark glass plate|with dots', 26) + B(270, 520, 'a growing plant', 26))
out['term.31'] = out['expl.18']
b = B(400, 60, 'a stem cut open along its length', 28)
for y, c in ((100, '#d9efb8'), (170, '#7cc5ea'), (240, '#d9efb8'), (310, '#ffcf6a'), (380, '#d9efb8')): b += rect(40, y, 480, 70, c, 0)
put('term.34', b + B(540, 215, 'water tube', 27, 'start') + B(540, 340, 'phloem:|sugar tube', 27, 'start') + ''.join(arrow(90 + k * 140, 345, 170 + k * 140, 345) for k in range(3)) + B(400, 520, 'In the phloem, sugar goes from the leaves to other parts.', 25))
def twig(x, y, op): return thin(x, y, x + 300, y, '#8a5a34', 9) + ''.join((leaf(x + 24 + k * 36, y - 34, 11, 30) + leaf(x + 24 + k * 36, y + 34, 11, 30)) if op else (leaf(x + 34 + k * 36, y - 5, 28, 7, 8) + leaf(x + 34 + k * 36, y + 6, 28, 7, -8)) for k in range(8))
put('spot.1', rect(0, 0, 400, 600, SKY, 0) + rect(400, 0, 400, 600, '#2b3566', 0) + sun(80, 90, 30) + moon(710, 90) + twig(50, 300, 1) + twig(450, 300, 0) + B(200, 470, 'tamarind by day', 28) + B(600, 470, 'in the evening', 28, col='#fff'))
b = ''.join(rect(c * 130 - (r % 2) * 60, r * 75, 126, 71, '#c8795a', 2) for r in range(8) for c in range(8)) + path('M330,190 L350,260 L320,340 L370,420 L340,560', 'none', 12, '#3a2a22')
for d in ('M330,190 Q345,240 346,262 Q318,320 324,345 Q372,410 362,425 Q338,500 342,555', 'M330,190 Q250,230 230,300', 'M330,190 Q420,230 430,290'): b += path(d, 'none', 14) + path(d, 'none', 8, '#e9d6ad')
put('spot.4', b + tube('M330,190 L330,90', 10, '#8a5a34') + leaf(285, 120, 44, 26, 20) + leaf(378, 110, 44, 26, -20) + leaf(330, 70, 26, 42) + rect(470, 380, 300, 110, '#fff6e0', 8) + B(620, 425, 'The roots follow|a crack in the wall.', 25))
d = sys.argv[1]; os.makedirs(d, exist_ok=True)
_y = lambda x: 360 - (x - 215) * .36
put('term.30', B(400, 60, 'Lever', 34) + dashed([(110, 360), (710, 360)]) + line([(110, _y(110)), (710, _y(710))], 24) + f'<line x1="110" y1="{_y(110)}" x2="710" y2="{_y(710)}" stroke="#e5c48a" stroke-width="16" stroke-linecap="round"/>' + poly([(215, 374), (170, 455), (260, 455)], YEL) + circ(215, 360, 10, RED) + B(215, 492, 'fixed point', 27)
    + arrow(78, 358, 78, 396) + B(100, 300, 'small move|down', 26) + arrow(742, 356, 742, 190) + B(770, 400, 'big move up', 27, 'end') + B(400, 560, 'The far end moves much more.', 27))
for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
print(len(out))

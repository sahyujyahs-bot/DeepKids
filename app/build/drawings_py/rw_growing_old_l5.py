# Pictures for sci.body.growing-old.L5. Run: python3 rw_growing_old_l5.py <out folder>
import math, os, sys
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin, sun
from l5_two_strands import big, TEAL

RED, GREEN, BLUE, GOLD, GREY, SKIN, BROWN, PINK, WHITE = '#d9473b', '#4f9d4a', '#3f8fd0', '#f2b632', '#a9a9b5', '#f6d3b0', '#9a6a3c', '#f2a3bd', '#ffffff'
out = {}
def L(x, y, s, size=26, col=INK): return big(x, y, s, size, col, 'start')
def ttl(s): return big(400, 54, s, 34)
def ar(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 20 * math.cos(a), y2 - 20 * math.sin(a); nx, ny = 12 * math.sin(a), -12 * math.cos(a)
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx+nx:.0f},{by+ny:.0f} {bx-nx:.0f},{by-ny:.0f}" fill="{col}"/>'
def mouse(x, y, s=1, f='#a98f7c', ear=14): return g(path('M-50,8 Q-95,20 -88,-22', w=5) + el(0, 0, 52, 28, f) + circ(30, -24, ear, PINK) + path('M34,-16 Q72,-8 74,8 Q54,20 34,16Z', f) + dot(54, -1, 4) + dot(74, 7, 5) + thin(-20, 27, -20, 36, INK, 5) + thin(20, 27, 20, 36, INK, 5), x, y, s)
def tortoise(x, y, s=1): return g(el(74, 4, 24, 16, '#8b8a5a', -25) + dot(84, -4, 4) + rect(-46, 22, 24, 28, '#8b8a5a') + rect(22, 22, 24, 28, '#8b8a5a') + path('M-70,26 Q-66,-56 0,-58 Q66,-56 70,26Z', '#6f8f4e') + path('M-36,24 L-26,-20 L26,-20 L36,24 M-26,-20 L-36,-44 M26,-20 L36,-44', w=3), x, y, s)
def elephant(x, y, s=1): return g(rect(-56, 20, 24, 52, '#8f97a8') + rect(24, 20, 24, 52, '#8f97a8') + el(0, 0, 74, 48, '#9aa3b5') + circ(74, -20, 34, '#9aa3b5') + path('M98,-8 Q116,30 98,66 Q92,70 88,62 Q98,30 82,10', '#9aa3b5') + el(58, -18, 20, 28, '#7f889b') + dot(88, -28, 4) + path('M-72,-10 Q-90,10 -82,34', w=4), x, y, s)
def whale(x, y, s=1): return g(path('M-170,0 Q-170,-62 -80,-66 Q40,-74 130,-14 L176,-52 L168,2 L184,40 L126,14 Q40,62 -80,52 Q-165,46 -170,0Z', '#3c4a66') + path('M-168,8 Q-130,-26 -92,10 Q-110,46 -140,38 Q-164,30 -168,8Z', '#f2f2f2') + dot(-88, 4, 6, WHITE) + dot(-88, 4, 3), x, y, s)
def dog(x, y, s=1): return g(path('M-50,-10 Q-80,-30 -74,-52', w=7) + rect(-46, 10, 14, 44, '#c68b4e') + rect(24, 10, 14, 44, '#c68b4e') + el(0, 0, 54, 26, '#c68b4e') + circ(54, -24, 23, '#c68b4e') + path('M66,-28 L92,-20 L88,-6 L62,-8Z', '#c68b4e') + el(44, -22, 9, 19, '#7a4e26') + dot(62, -30, 4), x, y, s)
def bat(x, y, s=1): return g(path('M0,-10 Q-40,-60 -100,-30 Q-80,-16 -84,14 Q-60,0 -50,22 Q-30,8 0,22 Q30,8 50,22 Q60,0 84,14 Q80,-16 100,-30 Q40,-60 0,-10Z', '#6b5a50') + el(0, 4, 18, 28, '#8a7465') + poly([(-14, -18), (-12, -42), (0, -24)], '#8a7465') + poly([(14, -18), (12, -42), (0, -24)], '#8a7465') + dot(-6, -12, 3) + dot(6, -12, 3), x, y, s)
def moler(x, y, s=1): return g(path('M-50,6 Q-76,10 -84,22', w=5) + el(0, 0, 54, 25, '#edb8ac') + path('M30,-20 Q72,-18 76,4 Q66,22 30,20Z', '#edb8ac') + dot(56, -8, 3) + rect(72, 2, 12, 6, '#fff7d0', 1) + rect(72, 9, 12, 6, '#fff7d0', 1) + thin(-22, 24, -22, 34, INK, 5) + thin(18, 24, 18, 34, INK, 5) + path('M-20,-22 Q-16,-6 -22,10 M0,-24 Q4,-6 -2,10', w=2), x, y, s)
def person(x, y, s=1, f=TEAL): return g(circ(0, -58, 18, '#a5693f') + path('M-20,-36 Q0,-44 20,-36 L24,14 L-24,14Z', f) + rect(-18, 14, 14, 42, '#4d4660', 3) + rect(4, 14, 14, 42, '#4d4660', 3), x, y, s)
def owl(x, y, s=1): return g(el(0, 0, 34, 46, '#9a6a3c') + circ(-13, -18, 13, WHITE) + circ(13, -18, 13, WHITE) + dot(-13, -18, 6) + dot(13, -18, 6) + poly([(-5, -6), (5, -6), (0, 6)], GOLD), x, y, s)
def possum(x, y, s=1): return g(path('M-50,6 Q-96,22 -92,-26', w=6, col='#c99') + el(0, 0, 52, 28, '#b9b9c4') + path('M30,-22 Q70,-16 92,4 Q60,20 30,18Z', '#f2f2f2') + circ(36, -26, 10, INK) + dot(62, -4, 4) + dot(92, 4, 5, PINK) + thin(-22, 26, -22, 38, INK, 5) + thin(18, 26, 18, 38, INK, 5), x, y, s)
def helix(x, y, w, h, gap=None, n=3):
    b, N = '', int(w / 6); f = lambda i: math.sin(2 * math.pi * n * i / N)
    ok = lambda X: not gap or not gap[0] < X < gap[1]
    for i in range(0, N + 1, 3):
        if ok(x + i * 6) and abs(f(i)) > .2: b += thin(x + i * 6, y - h * f(i), x + i * 6, y + h * f(i), ('#e8a13b', '#7ab648')[i % 2], 4)
    for sg, c in ((1, BLUE), (-1, '#8a5cc0')):
        seg = []
        for i in range(N + 1):
            if ok(x + i * 6): seg.append((x + i * 6, round(y + sg * h * f(i))))
            elif seg: b += line(seg, 7, f'stroke="{c}"') if 0 else pl(seg, c); seg = []
        if seg: b += pl(seg, c)
    return b
def pl(p, c, w=7): return f'<polyline points="{" ".join(f"{a},{b}" for a, b in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cell(x, y, rx, ry, f=SKIN, nuc=True): return el(x, y, rx, ry, f) + (circ(x, y, min(rx, ry) * .36, PINK) if nuc else '')
def moong(x, y, rot=0, s=1): return g(el(0, 0, 11, 8, '#5f9a3c') + thin(-4, -2, 4, -2, '#e8f0d0', 2), x, y, s, rot)
def seeds(cx, cy, dx, dy): return ''.join(moong(cx + (i % 5 - 2) * dx, cy + (i // 5 - 1.5) * dy, i * 37 % 90) for i in range(20))
def bean(x, y, rot=0): return el(x, y, 15, 10, '#b5532f', rot)
def die(x, y, n, s=70):
    P = {3: [(-1, -1), (0, 0), (1, 1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[n]
    return rect(x - s / 2, y - s / 2, s, s, WHITE, 12) + ''.join(dot(x + a * 19, y + b * 19, 7) for a, b in P)
def plate(x, y, rx, ry): return el(x, y, rx, ry, '#e6e4dc') + el(x, y, rx * .76, ry * .72, WHITE)
def page(x, y, w, h): return rect(x, y, w, h, WHITE, 6) + thin(x + 34, y + 4, x + 34, y + h - 4, '#e39a9a', 3)
def bar(x, y, w, h, f): return rect(x, y, w, h, f, 4)
def jar(x, y, s=1): return g(rect(-80, 0, 160, 190, '#d9eef7', 24) + path('M-80,70 L80,70 L80,166 Q80,190 56,190 L-56,190 Q-80,190 -80,166Z', '#c9743e') + rect(-72, -46, 144, 48, GOLD, 8) + ''.join(thin(x0, -36, x0, -8, '#b98412', 3) for x0 in range(-56, 60, 16)), x, y, s)
def rings(cx, cy, widths, px, f=('#ecd19a', '#dfbb78')):
    r, R = 0, []
    for w in widths: r += w * px; R.append(r)
    return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{f[i % 2]}" stroke="#7a4e26" stroke-width="3"/>' for i, r in reversed(list(enumerate(R)))), R
def drop(x, y, s=1, f=BLUE): return g(path('M0,-18 C12,-2 14,4 14,8 A14,14 0 0 1 -14,8 C-14,4 -12,-2 0,-18Z', f, w=3), x, y, s)

# --- opening
out['hook'] = ttl('Both are two years old') + rect(-10, 430, 820, 180, '#d8c48c', 0) + mouse(190, 380, 1.3) + tortoise(570, 355, 1.5) + big(190, 490, 'already old', 32, RED) + big(570, 490, 'still very young', 32, GREEN) + big(400, 560, 'not drawn to the same scale', 24)

# --- cards
b = ttl('The same scrape, two ages')
for y, n, R in ((200, 'age 9', (34, 0, 0, 0)), (410, 'age 90', (34, 28, 18, 8))):
    b += big(90, y + 10, n, 30)
    for k, r in enumerate(R):
        x = 240 + k * 155; b += rect(x - 62, y - 62, 124, 124, '#c98f63', 20) + (el(x, y, r, r * .8, RED) if r else el(x, y, 34, 27, '#dba57c', 0, 'stroke-opacity=".25"'))
for k, t in enumerate(('first day', '2 weeks', '4 weeks', '6 weeks')): b += big(240 + k * 155, 306, t, 25)
out['expl.0.0'] = b + circ(250, 535, 13, RED) + L(276, 544, 'still open') + rect(450, 520, 30, 30, '#dba57c', 8) + L(494, 544, 'closed')

b = ttl('How long they can live, in years')
for k, (n, v, t, f) in enumerate((('mouse', 2, '2', '#a98f7c'), ('dog', 12, '12', '#c68b4e'), ('elephant', 60, '60 or more', '#9aa3b5'), ('person', 80, '80, record 122', TEAL), ('tortoise', 150, 'over 150', '#6f8f4e'), ('bowhead whale', 200, 'over 200', '#3c4a66'))):
    y = 110 + k * 78; w = v * 1.9; b += big(236, y + 30, n, 28, INK, 'end') + bar(252, y, max(w, 5), 42, f)
    b += L(252 + w + 14, y + 30, t) if v < 150 else big(252 + w - 14, y + 30, t, 26, WHITE, 'end').replace('class="t"', 'class="t" stroke="none"')
out['expl.1'] = b
out['expl.1.0'] = ttl('200 years and 4,800 years') + bar(60, 150, 28.3, 60, '#3c4a66') + L(104, 190, 'bowhead whale: about 200') + bar(60, 290, 680, 60, GREEN) + L(60, 400, 'bristlecone pine: more than 4,800') + big(400, 510, 'The pine has lived 24 times as long as such a whale.', 26)

b = path('M60,470 L60,300 Q40,250 52,226 Q66,216 78,240 L92,290 L90,150 Q92,130 106,130 Q120,132 120,150 L124,260 L130,120 Q134,102 146,104 Q160,106 158,122 L156,262 L170,138 Q176,122 188,126 Q200,132 196,146 L186,276 L206,186 Q214,174 224,180 Q234,188 230,200 L206,330 Q200,400 190,470Z', '#a5693f') + rect(120, 330, 34, 34, 'none', 2)
b += dashed([(154, 330), (290, 190)]) + dashed([(154, 364), (290, 410)]) + f'<clipPath id="c"><rect x="290" y="190" width="220" height="220"/></clipPath><g clip-path="url(#c)">' + ''.join(cell(310 + i * 58 + (j % 2) * 28, 214 + j * 44, 30, 23, '#d9a06f') for j in range(6) for i in range(-1, 5)) + '</g>' + f'<rect class="o n" x="290" y="190" width="220" height="220"/>'
b += dashed([(478, 300), (570, 220)]) + dashed([(478, 318), (570, 390)]) + cell(665, 305, 105, 100, '#d9a06f')
out['expl.2'] = ttl('Skin, closer and closer') + b + big(130, 520, 'a hand', 28) + big(400, 460, 'many skin cells', 28) + big(665, 460, 'one cell', 28)

b = cell(150, 210, 110, 100) + helix(118, 210, 66, 16, n=2) + ar(268, 210, 330, 210) + f'<rect x="490" y="150" width="120" height="120" rx="10" fill="#ffe27a"/>' + helix(340, 210, 420, 42, n=4)
b += big(150, 350, 'a cell', 30) + big(400, 300, 'DNA', 30, BLUE) + big(552, 132, 'one gene', 30, '#a06a00') + ar(552, 285, 552, 400) + L(576, 350, 'the cell uses it')
out['expl.3'] = ttl('From DNA to a protein') + b + path('M490,470 Q480,420 530,424 Q560,400 590,430 Q630,440 612,480 Q610,516 570,506 Q530,526 510,500 Q490,496 490,470Z', GREEN) + big(440, 480, 'a protein', 30, GREEN, 'end') + big(400, 575, 'not to scale', 23)

b = ttl('Three proteins at work')
b += path('M70,330 L270,330', w=10, col=GREY) + path('M140,300 Q150,270 180,272 Q206,276 200,304 L196,326 M150,300 L146,326', '#8a5cc0', w=6) + circ(172, 218, 52, '#f3dca6') + big(172, 226, 'load', 25) + ar(214, 300, 262, 300)
for i in range(5): b += rect(318 + (i % 3) * 52 + (i // 3) * 26, 320 - (i // 3) * 36, 50, 34, '#e9a06a', 5)
b += el(420, 232, 44, 30, BLUE) + rect(396, 250, 50, 34, '#e9a06a', 5)
b += helix(560, 320, 200, 26, n=2, gap=(640, 682)) + el(661, 314, 36, 42, GREEN)
out['expl.3.0'] = b + big(170, 420, 'carries', 32, '#8a5cc0') + big(405, 420, 'builds', 32, BLUE) + big(661, 420, 'mends DNA', 32, GREEN) + big(400, 530, 'not to scale, and not their real shapes', 24)

b = cell(400, 330, 230, 190, SKIN, False) + el(400, 330, 150, 80, '#f9d9e4') + helix(292, 330, 216, 34, n=3)
b += sun(110, 130, 36) + ar(160, 160, 276, 270, RED) + big(110, 222, 'sunlight', 27) + path('M660,160 q-16,-22 0,-42 q16,-20 0,-42 M690,160 q-16,-22 0,-42 q16,-20 0,-42 M720,160 q-16,-22 0,-42 q16,-20 0,-42', w=6, col=RED) + big(690, 196, 'heat', 27) + ar(650, 180, 530, 270, RED)
b += ''.join(circ(70 + k * 34, 440 + (k % 2) * 22, 12, '#8d7a55') for k in range(3)) + ar(165, 440, 290, 375, RED) + big(112, 510, 'chemicals', 27) + big(112, 540, '(food, smoke)', 24) + ''.join(poly([(x, 462), (x + 16, 462), (x + 8, 448)], GOLD) for x in (420, 446, 472)) + ar(456, 440, 446, 378, RED)
out['expl.4'] = ttl('What damages the DNA in a cell') + b + big(560, 552, "leftovers from the cell's own work", 26) + thin(470, 524, 458, 470, INK, 3) + big(400, 246, 'DNA', 26)
b = ''
for k, (y, t) in enumerate(((150, '1. A spot is broken'), (320, '2. Repair proteins fix it'), (490, '3. Mended'))):
    b += helix(60, y, 360, 34, n=4, gap=(215, 268) if k == 0 else (226, 256) if k == 1 else None) + L(460, y + 10, t, 28)
    if k == 0: b += poly([(241, y - 20), (254, y), (241, y + 20), (228, y)], RED)
    if k == 1: b += el(226, y - 20, 30, 24, GREEN) + el(262, y + 20, 30, 24, GREEN)
out['expl.4.0'] = ttl('Mending the DNA') + b
b = ttl('Spots that were never mended')
for k, (n, a) in enumerate(((1, 'age 10'), (4, 'age 40'), (9, 'age 80'))):
    x = 140 + k * 260; b += cell(x, 290, 112, 130, SKIN, False) + helix(x - 84, 290, 168, 50, n=2)
    b += ''.join(poly([(X, Y - 15), (X + 11, Y), (X, Y + 15), (X - 11, Y)], RED) for X, Y in [(x + dx, 290 + dy) for dx, dy in ((0, 0), (-50, 42), (50, -42), (40, 44), (-42, -48), (-78, 0), (78, 4), (-16, 60), (14, -60))[:n]]) + big(x, 470, a, 32) + big(x, 510, f'{n} spot' + 's' * (n > 1), 28, RED)
out['expl.4.1'] = b + big(400, 570, 'numbers chosen for this picture', 24)

b = ttl('How soon are the cells replaced?')
for k, (n, t, f) in enumerate((('gut lining', 'every few days', '#f2a3bd'), ('outer skin', 'about a month', '#d9a06f'), ('red blood cells', 'about 4 months', RED), ('fat cells', 'about 10 years', GOLD), ('heart muscle', 'less than half in a life', '#b5474a'), ('most brain nerve cells', 'never', '#8a5cc0'))):
    y = 92 + k * 80; b += rect(50, y, 700, 66, WHITE, 12) + circ(92, y + 33, 20, f) + L(128, y + 43, n, 28) + big(730, y + 43, t, 27, INK, 'end')
out['expl.5'] = b
b = cell(110, 300, 74, 74) + helix(86, 300, 48, 12, n=1) + ar(200, 300, 244, 300) + cell(350, 300, 92, 78, SKIN, False) + helix(320, 275, 60, 12, n=1) + helix(320, 328, 60, 12, n=1) + ar(458, 300, 502, 300) + cell(600, 220, 70, 66) + helix(576, 220, 48, 12, n=1) + cell(600, 390, 70, 66) + helix(576, 390, 48, 12, n=1)
out['expl.5.0'] = ttl('One cell becomes two') + b + big(110, 420, 'one cell', 27) + big(350, 420, 'DNA copied', 27) + L(680, 300, 'two', 27) + L(680, 332, 'cells', 27)

def paddle(x, k):
    F = [(-66, 70), (-34, 20), (0, 6), (34, 20), (66, 62)]; c = '#dba57c'
    b = f'<path class="o" d="M{x-28},440 L{x-34},380 Q{x-112},330 {x-100},250 Q{x-90},150 {x},140 Q{x+90},150 {x+100},250 Q{x+112},330 {x+34},380 L{x+28},440Z" fill="{c}"/>' if k < 2 else f'<path class="o" d="M{x-28},440 L{x-40},380 Q{x-88},340 {x-84},290 L{x+84},290 Q{x+88},340 {x+40},380 L{x+28},440Z" fill="{c}"/>' + ''.join(f'<path class="o" d="M{x+X-14},300 L{x+X*1.25-13},{160+Y} a13,13 0 0 1 26,0 L{x+X+14},300Z" fill="{c}"/>' for X, Y in F) + f'<rect x="{x-78}" y="286" width="156" height="30" fill="{c}"/>'
    if k == 1: b += ''.join(f'<path d="M{x+X},300 L{x+X*1.3},{180+Y}" stroke="#8b2f4a" stroke-width="13" stroke-linecap="round" stroke-dasharray="1 20"/>' for X, Y in ((-50, 26), (-17, 2), (17, 2), (50, 26)))
    return b
out['expl.6'] = ttl('How a hand gets five fingers') + paddle(135, 0) + paddle(400, 1) + paddle(665, 2) + ar(244, 290, 290, 290) + ar(510, 290, 556, 290) + big(135, 490, '1. a flat paddle', 27) + big(400, 490, '2. cells in four', 27) + big(400, 522, 'strips die', 27) + big(665, 490, '3. five fingers', 27) + big(665, 522, 'are free', 27)

def street(label=True):
    b = ''.join(rect(56 + i * 138, 260, 128, 130, '#c9c9d2' if i == 2 else SKIN, 16) + circ(120 + i * 138, 325, 26, '#8d8d9a' if i == 2 else PINK) for i in range(5))
    b += ''.join(dot(396 + dx, 240 - dy, 8, RED) for dx, dy in ((-60, 20), (-24, 44), (20, 30), (58, 56), (-100, 54), (100, 18), (-140, 22), (140, 48)))
    return b + big(396, 124, 'chemical messages', 30, RED) + ar(396, 470, 396, 400) + big(396, 506, 'a stopped cell', 30) + big(396, 542, 'alive, but never divides again', 26)
out['expl.7'] = out['term.13'] = ttl('A cell who has stopped dividing') + street() + big(118, 430, 'healthy cell', 23) + big(672, 430, 'healthy cell', 23)

def worn(x, y, s=1): return g(path('M-16,-12 L0,-4 L14,-16 L16,10 L2,4 L-12,16Z', BROWN), x, y, s)
b = cell(400, 320, 370, 225, SKIN, False) + worn(150, 300, 1.4) + ar(195, 300, 240, 300) + circ(296, 300, 42, '#e6f2fb') + worn(296, 300, 1.4) + ar(350, 300, 396, 300) + circ(478, 300, 70, '#9ed3a4') + circ(440, 256, 30, '#e6f2fb') + worn(440, 256, .9) + worn(486, 316, .5) + worn(510, 290, .4) + worn(470, 340, .4) + ar(560, 300, 606, 300)
b += ''.join(dot(x, y, 9, c) for x, y, c in ((630, 276, RED), (656, 300, BLUE), (634, 326, GOLD), (672, 268, GREEN), (676, 332, '#8a5cc0')))
out['expl.8'] = ttl('Recycling inside one cell') + b + big(150, 366, '1. worn', 25) + big(150, 394, 'part', 25) + big(296, 376, '2. wrapped', 25) + big(296, 404, 'in a bag', 25) + big(478, 406, '3. cut up in', 25) + big(478, 434, 'the lysosome', 25) + big(652, 376, '4. pieces', 25) + big(652, 404, 'used again', 25)
out['term.14'] = out['expl.8']
b = rect(70, 200, 150, 190, '#f7c7cf', 18) + circ(145, 290, 34, PINK) + worn(104, 236) + worn(186, 350) + big(145, 440, 'gut cell', 30) + big(145, 476, 'replaced in', 25) + big(145, 504, 'a few days', 25)
b += path('M360,300 L740,300', w=30, col=INK) + path('M360,300 L738,300', w=22, col='#c9b2e6') + ''.join(thin(360, 300, 360 + 90 * math.cos(a), 300 + 90 * math.sin(a), INK, 12) for a in (2, 2.8, 3.6, 4.4)) + circ(372, 300, 52, '#c9b2e6') + circ(372, 300, 20, PINK) + worn(350, 268, .8) + worn(400, 330, .8) + worn(480, 300, .6) + worn(560, 300, .6) + worn(650, 300, .6)
out['expl.8.0'] = ttl('Where do the worn parts go?') + b + big(530, 440, 'nerve cell in the brain', 30) + big(530, 476, 'stays for your whole life', 25)
def herd(ttle, ns, labs):
    b = ttl(ttle) + owl(716, 120, .8)
    for k, n in enumerate(ns):
        y = 190 + k * 145; b += L(40, y - 34, labs[k], 26) + ''.join(mouse(90 + i * 72, y + 24, .52, GOLD if i < n else '#a98f7c', 20 if i < n else 13) for i in range(10))
    return b + circ(190, 578, 11, GOLD) + L(210, 586, 'hears well', 24) + circ(430, 578, 11, '#a98f7c') + L(450, 586, 'hears less well', 24)
out['expl.9'] = out['term.17'] = herd('The mice change, over many lives', (2, 5, 9), ('at first', 'after many generations', 'after many more'))
b = ttl('Wild mice: how many are still alive?') + line([(110, 110), (110, 480), (740, 480)])
for x, h, n, a, f in ((160, 340, 'many', '3 months', GREEN), (370, 90, 'few', '1 year', GOLD), (580, 7, 'almost none', '3 years', RED)): b += rect(x, 480 - h, 130, h, f, 2) + big(x + 65, 466 - h, n, 28) + big(x + 65, 520, a, 28)
out['expl.10'] = b + big(400, 572, 'The heights show the idea. They are not exact counts.', 24)
b = big(200, 60, 'harm at 2 months', 30, RED) + big(600, 60, 'harm at 3 years', 30, RED) + thin(400, 30, 400, 560, GREY, 3)
b += mouse(200, 150) + ar(200, 200, 200, 250) + big(200, 290, 'ill at 2 months', 27) + big(200, 322, 'dies before having young', 25) + ar(200, 345, 200, 395) + big(200, 440, 'not passed on', 30) + big(200, 478, 'soon gone', 27)
b += mouse(600, 150) + ar(600, 200, 600, 250) + big(600, 290, 'well at 1 year', 27) + big(600, 322, 'has young', 25) + ar(600, 345, 600, 395) + ''.join(mouse(510 + k * 90, 430, .45) for k in range(3)) + big(600, 490, 'the young carry it too', 27) + big(600, 524, 'passed on again and again', 25)
out['expl.10.0'] = b
b = circ(150, 310, 92, '#e6e4dc') + circ(150, 310, 68, WHITE) + el(130, 290, 30, 20, GOLD) + el(172, 300, 22, 26, GREEN) + el(146, 340, 32, 14, '#c9743e') + big(150, 450, 'energy', 30) + big(150, 484, 'from food', 30)
for y, t, t2, f in ((140, 'growing', '', GREEN), (310, 'having young', '', GOLD), (480, 'repair', '', BLUE)): b += ar(256, 310 + (y - 310) * .25, 446, y, f, 12) + rect(460, y - 46, 290, 92, f, 20) + big(605, y + 11, t, 34)
out['expl.11'] = ttl('One supply of energy, three uses') + b
b = ''
for y, an, nm, sh in ((190, mouse(110, 190, 1), 'a mouse', (3, 6, 1)), (400, tortoise(110, 395, 1), 'a tortoise', (3, 2, 5))):
    c = sum(([f] * n for f, n in zip((GREEN, GOLD, BLUE), sh)), []); b += an + big(110, y + 82, nm, 28) + ''.join(circ(258 + i * 56, y, 25, f) for i, f in enumerate(c))
out['expl.11.0'] = ttl('Ten parts of energy, shared out') + b + ''.join(circ(x, 540, 14, f) + L(x + 24, 549, t, 27) for x, f, t in ((120, GREEN, 'growing'), (330, GOLD, 'having young'), (600, BLUE, 'repair')))
b = rect(20, 90, 370, 330, '#dfe9c8', 14) + rect(410, 90, 370, 330, '#a9d4ec', 14) + el(595, 275, 160, 110, '#dfe9c8') + owl(100, 190, .9) + big(100, 262, 'owl', 24) + dog(260, 180, .9).replace('#c68b4e', '#8c7a6c') + big(260, 262, 'wild dog', 24) + possum(200, 340) + possum(595, 290)
b += big(205, 126, 'mainland: hunters', 28) + big(595, 126, 'island: almost none', 28) + bar(40, 440, 150, 36, RED) + L(40, 510, 'shorter life', 26) + bar(410, 440, 350, 36, GREEN) + L(410, 510, 'longer life', 26)
out['expl.12'] = b + ttl('Opossums in two places') + big(400, 565, 'The bars show which was longer, not exact years.', 24)
b = ttl('Heartbeats in a whole life')
for x, t in ((330, 'in a minute'), (500, 'years'), (680, 'in a life')): b += big(x, 130, t, 27, TEAL)
for y, an, r in ((215, mouse(120, 215, .9), ('600', '2', '0.6 billion')), (350, elephant(115, 345, .8), ('30', '60', '0.9 billion')), (495, person(120, 500, .9), ('70', '80', '2.9 billion'))): b += an + ''.join(big(x, y + 10, t, 32) for x, t in zip((330, 500, 680), r)) + thin(40, y + 68, 760, y + 68, GREY, 3)
out['expl.13'] = out['term.22'] = b
b = ttl('Three ways to find an age')
b += rect(40, 150, 220, 180, WHITE, 6) + rect(56, 166, 188, 130, '#d8ceb4', 2) + tortoise(145, 236, .8).replace('#6f8f4e', '#8f8a78') + big(150, 322, '1880s', 24)
r, _ = rings(400, 240, [1] * 8, 11); b += circ(400, 240, 98, BROWN) + r + el(655, 240, 110, 74, WHITE) + circ(655, 240, 50, '#4a3526') + circ(655, 240, 28, '#dff1fb') + ar(655, 360, 655, 276)
out['expl.14'] = b + big(150, 400, 'a record', 30) + big(150, 434, 'made at the time', 24) + big(400, 400, 'tree rings', 30) + big(400, 434, 'one for each year', 24) + big(655, 400, 'the eye lens', 30) + big(655, 434, 'a slow change', 24)
r, R = rings(250, 300, [26, 24, 25, 20, 27, 22, 24, 22], 1); b = circ(250, 300, 212, BROWN) + r + rect(250, 289, 222, 22, '#fff3d0', 4) + ''.join(thin(250 + q, 291, 250 + q, 309, '#7a4e26', 4) for q in R)
b += ar(560, 300, 484, 300) + L(570, 290, 'a thin stick', 27) + L(570, 322, 'of wood', 27) + rect(470, 436, 290, 30, '#fff3d0', 6) + ''.join(thin(470 + q * 1.5, 438, 470 + q * 1.5, 464, '#7a4e26', 5) + big(470 + q * 1.5 - 18, 500, k + 1, 24) for k, q in enumerate(R)) + big(610, 540, '8 lines, 8 years', 26) + big(466, 424, 'middle', 23, INK, 'start') + big(765, 424, 'bark', 23, INK, 'end')
out['expl.14.0'] = ttl('Counting without cutting the tree') + b
X = lambda v: 70 + v * 2.2
out['expl.14.1'] = out['term.25'] = ttl('211 years, give or take 35') + thin(70, 320, 730, 320, INK, 5) + rect(X(176), 296, 154, 48, '#f7d58a', 4) + ''.join(thin(X(v), 310, X(v), 332, INK, 4) + big(X(v), 376, v, 27) for v in (0, 50, 100, 150, 200, 250, 300)) + dot(X(211), 320, 13, RED) + big(X(211), 268, 'best estimate: 211', 28, RED) + big(X(211), 430, 'margin of error', 28, '#a06a00') + big(X(211), 464, 'about 176 to 246', 26, '#a06a00') + big(150, 430, 'years', 26)
b = rect(-10, 410, 820, 200, '#9cbf6a', 0) + tortoise(210, 350, 2) + rect(190, 300, 44, 28, RED, 4) + rect(430, 110, 330, 180, WHITE, 6) + rect(446, 126, 150, 148, '#d8ceb4', 2) + tortoise(515, 210, .6).replace('#6f8f4e', '#8f8a78') + big(680, 190, 'photo,', 27) + big(680, 222, '1880s', 27) + rect(430, 310, 330, 180, WHITE, 6) + big(595, 346, 'weight each year', 26) + ''.join(thin(450, y, 740, y, '#b9c4dd', 3) for y in (380, 415, 450))
out['expl.15'] = ttl('How a tortoise can have a sure age') + b + big(212, 500, 'a tag with a number', 28) + ar(212, 470, 212, 334)
Y = lambda v: 80 + (v - 1832) * 3.3
b = dashed([(80, 300), (Y(1882), 300)], INK, 10) + thin(Y(1882), 300, Y(2026), 300, GREEN, 14) + ''.join(dot(Y(v), 300, 13, c) + big(Y(v), 260, t, 30) for v, t, c in ((1832, 'about 1832', RED), (1882, '1882', INK), (2026, '2026', INK))).replace(f'x="{Y(1832)}"', 'x="110"')
out['expl.15.0'] = ttl("Jonathan's long life") + b + big(105, 350, 'hatched?', 26) + big(Y(1882) + 20, 350, 'came by ship,', 26) + big(Y(1882) + 20, 380, 'fully grown', 26) + big(Y(2026) - 20, 350, 'about 194,', 26) + big(Y(2026) - 20, 380, 'still alive', 26) + thin(90, 470, 150, 470, INK, 0) + dashed([(130, 480), (200, 480)], INK, 8) + L(220, 489, 'worked out') + thin(430, 480, 500, 480, GREEN, 12) + L(520, 489, 'from records')
out['expl.16'] = f'<rect width="800" height="600" fill="#8cc4e4"/>' + rect(-10, -10, 820, 60, WHITE, 0) + big(400, 36, 'sea ice', 27) + whale(420, 230, 1.5) + rect(40, 400, 330, 160, WHITE, 12) + circ(100, 480, 36, '#dff1fb') + L(152, 470, 'the lens', 27) + L(152, 502, 'of the eye', 27) + ar(230, 400, 284, 254) + rect(430, 400, 330, 160, WHITE, 12) + poly([(462, 510), (520, 440), (532, 452), (474, 522)], '#7d7f8c') + L(560, 470, 'an old', 27) + L(560, 502, 'harpoon point', 27) + ar(600, 400, 520, 250)
b = ttl('1 dot and 1,000 dots') + person(150, 300, 1.2) + dot(150, 430, 5, RED) + big(150, 490, 'cells of a', 27) + big(150, 522, 'person', 27) + ''.join(dot(310 + i * 11.2, 210 + j * 11, 4, RED) for i in range(40) for j in range(25)) + whale(530, 145, .62) + big(530, 522, 'cells of a bowhead whale', 27)
out['expl.17'] = b + big(400, 575, 'each dot stands for about 30 trillion cells', 24)
def bars(t, rows):
    b = ttl(t)
    for k, (an, n, v, lab, f) in enumerate(rows):
        y = 190 + k * (360 / len(rows)); b += an(110, y, .9) + bar(215, y - 28, v * 11, 52, f) + L(215, y + 62, f'{n}: {lab}', 27)
    return b
out['expl.18'] = bars('The same size, very different lives', ((mouse, 'mouse', 3, 'about 3 years', '#a98f7c'), (moler, 'naked mole-rat', 30, 'more than 30 years', '#edb8ac')))
out['expl.19'] = bars('A bat who lived longer than a dog can', ((mouse, 'mouse, about 20 grams', 3, 'about 3 years', '#a98f7c'), (lambda x, y, s: dog(x, y, .9), 'dog, many kilograms', 13, 'about 13 years', '#c68b4e'), (lambda x, y, s: bat(x, y, .8), 'bat, 7 grams', 41, 'at least 41 years', '#8a7465')))
b = rect(-10, 400, 820, 210, '#b08a5c', 0) + path('M370,400 L380,230 L300,160 M380,250 L480,150 M390,220 L400,110 M420,400 L414,240 L500,160', w=10) + path('M368,404 L380,220 L420,220 L432,404Z', BROWN) + path('M380,404 L388,300', w=7, col='#7bd16a') + path('M362,404 L376,222 M438,404 L424,222', w=7, col='#58c04a') + path('M380,404 Q320,440 260,450 M400,404 L400,500 M420,404 Q480,440 540,450', w=12, col=BROWN)
b += ''.join(el(x, y, 26, 18, '#58c04a', r) for x, y, r in ((290, 150, 30), (262, 176, 0), (320, 126, 60), (380, 100, 80), (420, 92, 100), (470, 130, 120), (512, 140, 20), (528, 170, 0), (350, 150, 20), (440, 160, 0))) + ''.join(dot(x, y, 12, '#58c04a') for x, y in ((256, 452), (400, 504), (544, 452)))
out['expl.20'] = ttl('The young parts of an old tree') + b.replace(path('M380,404 L388,300', w=7, col='#7bd16a'), '') + big(120, 110, 'new leaves', 27, GREEN) + big(120, 140, 'and twigs', 27, GREEN) + ar(196, 132, 236, 164) + L(560, 280, 'a thin layer', 27, GREEN) + L(560, 312, 'under the bark', 27, GREEN) + ar(550, 296, 440, 310) + big(400, 560, 'the tips of the roots', 27) + big(160, 320, 'older wood', 27) + ar(238, 312, 396, 330)
r, R = rings(270, 320, [26, 26, 24, 26, 22, 28, 24], 1, ('#ecd19a', '#e3c385')); hw, _ = rings(270, 320, [26, 26, 24, 26], 1, ('#a5693f', '#96592f'))
out['expl.20.0'] = ttl('A trunk cut across') + circ(270, 320, 216, '#6b4526') + circ(270, 320, 190, '#58c04a') + r + hw + ''.join(ar(560, y, x, yy) + L(572, y + 9, t, 28) for y, x, yy, t in ((150, 430, 180, 'bark'), (250, 462, 270, 'thin living layer'), (350, 420, 340, 'wood'), (450, 320, 380, 'dark heartwood')))
b = line([(110, 110), (110, 470), (730, 470)]) + pl([(130, 190), (250, 196), (370, 240), (490, 310), (610, 370), (720, 420)], RED, 9) + pl([(130, 380), (250, 300), (370, 250), (490, 215), (610, 205), (720, 222)], BLUE, 9) + ''.join(big(x, 508, t, 27) for x, t in ((130, '20'), (330, '40'), (530, '60'), (720, '80'))) + big(430, 548, 'age in years', 27)
out['expl.21'] = ttl('What changes with age, on average') + b + L(450, 170, 'words a person knows', 27, BLUE) + big(470, 400, 'speed at new puzzles', 27, RED, 'end') + big(84, 300, 'more', 25).replace('<text', '<text transform="rotate(-90 84 300)"') + big(400, 588, 'drawn to show the idea, not exact', 23)
def wave(x, y, s=1): return g(path('M-100,60 L-100,10 Q-70,-70 20,-60 Q70,-50 60,-6 Q30,-34 4,-8 Q-10,20 30,60Z', BLUE), x, y, s)
def hill(x, y): return path(f'M{x-110},{y} Q{x-20},{y-190} {x+110},{y}Z', '#8fbf6a')
b = ''.join(rect(20 + k * 260, 110, 240, 320, '#dff0f8', 12) for k in range(3)) + wave(140, 340, .9) + rect(188, 352, 44, 44, '#c9743e', 2) + poly([(180, 352), (240, 352), (210, 322)], BROWN) + person(340, 350, 1.1, '#8a5cc0') + person(415, 375, .7, GOLD) + person(470, 375, .7, RED) + path('M350,200 h130 v50 h-100 l-16,22 v-22 h-14Z', WHITE) + big(416, 234, 'run uphill!', 23)
b += hill(660, 428) + ''.join(person(640 + k * 30, 266 + abs(k - 1) * 12, .5, c) for k, c in enumerate((TEAL, GOLD, RED))) + wave(590, 410, .3)
out['expl.22.0'] = ttl('A story that saved people') + b + big(140, 476, '1907', 32) + big(140, 512, 'a huge wave', 26) + big(400, 476, '97 years', 32) + big(400, 512, 'elders tell of it', 26) + big(660, 476, '2004', 32) + big(660, 512, 'people run uphill', 26)
b = ''
for y, a, c in ((170, 'kind thoughts', 'longer life'), (310, 'good health', 'both of them')): b += rect(40, y - 44, 290, 88, '#f7d58a', 14) + big(185, y + 10, a, 29) + ar(345, y, 450, y) + rect(465, y - 44, 295, 88, '#bfe0c4', 14) + big(612, y + 10, c, 29)
b += rect(40, 406, 290, 88, '#f7d58a', 14) + big(185, 442, 'something else,', 27) + big(185, 474, 'such as money', 27) + ar(345, 450, 450, 450) + rect(465, 406, 295, 88, '#bfe0c4', 14) + big(612, 460, 'both of them', 29)
out['expl.24'] = ttl('What could be causing what?') + b + big(400, 556, 'The study alone cannot tell us which.', 27)
b = rect(40, 100, 720, 380, '#fbf3de', 4) + thin(300, 100, 300, 230, INK, 8) + thin(300, 330, 300, 480, INK, 8) + thin(520, 100, 520, 230, INK, 8) + thin(520, 330, 520, 480, INK, 8) + rect(64, 130, 130, 210, '#9fc3e6', 10) + rect(78, 142, 102, 44, WHITE, 10) + circ(410, 150, 40, '#fff0a0') + circ(410, 150, 15, GOLD) + rect(600, 130, 70, 50, WHITE, 6) + el(635, 205, 32, 36, WHITE) + rect(580, 380, 80, 60, '#c9743e', 8) + rect(730, 180, 14, 130, TEAL, 6) + dashed([(210, 280), (590, 280)], GREEN, 8)
out['expl.25.0'] = ttl('From the bed to the toilet, seen from above') + b + big(130, 374, 'bed', 26) + big(410, 222, 'night light', 26) + big(410, 312, 'clear floor', 26, GREEN) + big(620, 470, 'strong seat', 26) + big(640, 345, 'handle', 26) + ar(686, 336, 726, 300) + big(560, 172, 'toilet', 24).replace('x="560"', 'x="712"') + big(170, 530, 'bedroom', 26) + big(410, 530, 'passage', 26) + big(640, 530, 'bathroom', 26)
def monkey(x, y): return circ(x - 40, y, 15, '#c69a74') + circ(x + 40, y, 15, '#c69a74') + circ(x, y, 42, '#8c6a4c') + el(x, y + 10, 29, 26, '#e6c3a0') + dot(x - 11, y + 2, 4) + dot(x + 11, y + 2, 4) + path(f'M{x-10},{y+20} Q{x},{y+28} {x+10},{y+20}', w=3)
out['expl.26'] = ttl('Less food: two studies of adult monkeys') + rect(40, 100, 345, 400, WHITE, 14) + rect(415, 100, 345, 400, WHITE, 14) + monkey(212, 180) + monkey(588, 180) + ''.join(big(x, 270, a, 30) + big(x, 306, c, 26) + big(x, 400, r, 30, f) + big(x, 436, r2, 30, f) for x, a, c, r, r2, f in ((212, 'Wisconsin', 'reported in 2009', 'they lived', 'longer', GREEN), (588, 'National Institute', 'reported in 2012', 'they did not', 'live longer', RED))) + big(400, 556, 'The food and the monkeys were not the same.', 26)
b = ''
for y, n, h in ((180, 'first person', 70), (370, 'second person', 87)): b += L(40, y - 20, n, 29) + bar(40, y, 90 * 8, 70, GREY) + bar(40, y, h * 8, 70, GREEN) + big(40 + h * 4, y + 45, f'{h} years in good health', 27)
out['expl.27'] = ttl('Two lives of ninety years') + b + rect(40, 500, 34, 30, GREY, 4) + L(88, 524, 'years of being ill and in pain: 20 and 3', 27)

b = f'<rect width="800" height="600" fill="#cfe8f2"/><rect y="90" width="800" height="510" fill="#b98a5a"/>' + ''.join(path(q, w=44, col='#5f4026') for q in ('M140,90 L140,260 L640,260', 'M390,260 L390,450 L660,450', 'M640,260 L700,160')) + ''.join(el(x, y, w, 52, '#5f4026') for x, y, w in ((140, 260, 90), (640, 260, 100), (390, 450, 100), (660, 450, 105)))
out['expl.18.0'] = b + moler(140, 262, .75) + moler(620, 262, 1.1) + moler(355, 456, .7) + moler(430, 462, .5) + moler(640, 456, .75) + big(400, 56, 'A colony under the ground', 34) + big(640, 190, 'the queen', 27) + big(140, 350, 'a worker, digging', 26) + big(390, 540, 'babies and a helper', 26) + big(660, 540, 'food: roots', 26) + el(712, 448, 20, 13, '#e0a04a')

# --- flashcards
out['term.12'] = out['expl.6']
out['term.16'] = ttl('More carbon-14 in the air, then in the cell') + ''.join(big(x, 530, t, 27) for x, t in ((130, 'bomb tests'), (130 + 270, 'plants and food'), (670, 'DNA of new cells'))) + big(130, 562, '1950s and 1960s', 23) + el(130, 250, 90, 56, '#c8d6e2') + el(130, 400, 30, 60, '#c8d6e2') + ''.join(dot(x, y, 9, RED) for x, y in ((90, 240), (130, 268), (172, 236), (130, 390), (380, 250), (424, 226), (408, 300), (640, 294), (674, 306), (712, 292))) + ar(240, 300, 300, 300) + path('M400,440 L400,280', w=10, col=GREEN) + el(370, 250, 44, 26, '#7bc062', 30) + el(434, 230, 44, 26, '#7bc062', -30) + el(430, 310, 40, 22, '#7bc062', -20) + ''.join(dot(x, y, 9, RED) for x, y in ((370, 250), (434, 230), (430, 310))) + ar(500, 300, 560, 300) + cell(675, 300, 100, 110, SKIN, False) + helix(615, 300, 120, 26, n=2) + ''.join(dot(x, y, 9, RED) for x, y in ((640, 286), (676, 312), (714, 290))) + dot(330, 120, 9, RED) + L(350, 129, 'carbon-14', 26)
out['term.31'] = ttl('How fast can you solve something new?') + circ(220, 320, 120, WHITE) + rect(200, 168, 40, 32, GREY, 4) + thin(220, 320, 220, 230, INK, 8) + thin(220, 320, 280, 350, RED, 6) + big(220, 500, 'time', 30) + rect(450, 210, 110, 110, BLUE, 4) + rect(570, 210, 110, 110, GOLD, 4) + rect(450, 330, 110, 110, RED, 4) + rect(570, 330, 110, 110, 'none', 4, 'stroke-dasharray="10 9"') + big(625, 402, '?', 50) + big(565, 500, 'a puzzle you have never seen', 27)

# --- things needed
mat = rect(20, 20, 760, 560, '#f0dcb0', 20)
pencil = lambda x, y, c=GOLD: g(rect(-60, -9, 104, 18, c, 2) + poly([(44, -9), (44, 9), (70, 0)], '#f7e3c0'), x, y, 1, -20)
ruler = lambda x, y, w=200: rect(x, y, w, 40, '#f7df8a', 4) + ''.join(thin(x + 10 + k * 10, y, x + 10 + k * 10, y + (18 if k % 5 == 0 else 10), INK, 2) for k in range(int(w / 10) - 1))
out['flow.a1'] = mat + die(130, 130, 6) + big(130, 210, 'a die', 27) + ''.join(bean(330 + (i % 10) * 36 + (i // 10) % 2 * 12, 80 + i // 10 * 22, i * 50) for i in range(60)) + big(500, 240, '60 beans', 27) + plate(160, 380, 110, 60) + plate(410, 380, 110, 60) + big(160, 389, 'damage', 26) + big(410, 389, 'mended', 26) + big(285, 480, 'two plates', 27) + page(590, 320, 130, 150) + pencil(660, 420) + big(655, 510, 'notebook, pencil', 25)
out['flow.a2'] = mat + circ(150, 180, 100, WHITE) + circ(370, 180, 100, WHITE) + big(260, 330, 'two paper circles, 20 cm across', 27) + ruler(520, 130) + big(620, 210, 'a ruler', 27) + pencil(140, 440) + big(140, 510, 'a pencil', 27) + pencil(400, 420, RED) + pencil(480, 440, GREEN) + pencil(560, 460, BLUE) + big(480, 530, 'coloured pencils', 27)
pk = lambda x, y, t, f: rect(x, y, 120, 140, f, 8) + rect(x + 14, y + 60, 92, 40, WHITE, 4) + big(x + 60, y + 89, t, 24) + ''.join(moong(x + 36 + k * 24, y + 36) for k in range(3))
out['flow.e1'] = mat + pk(50, 50, 'old', '#e6cfa0') + pk(190, 50, 'fresh', '#bfe0c4') + big(180, 228, 'whole moong, 20 of each', 25) + plate(440, 100, 80, 44) + plate(630, 100, 80, 44) + plate(440, 180, 80, 44) + plate(630, 180, 80, 44) + big(535, 258, '2 plates and 2 covers', 25) + rect(60, 300, 100, 90, '#9fc3e6', 6) + rect(180, 300, 100, 90, '#9fc3e6', 6) + big(170, 430, '2 cloths', 25) + path('M350,290 L440,290 L430,390 L360,390Z', '#dff1fb') + path('M354,330 L436,330 L430,390 L360,390Z', '#7cc4ee') + big(395, 430, 'water', 25) + rect(520, 310, 70, 44, WHITE, 4) + rect(610, 310, 70, 44, WHITE, 4) + big(600, 395, '2 labels', 25) + ruler(70, 470) + big(170, 548, 'ruler with millimetres', 25) + pencil(420, 490) + big(420, 548, 'pencil', 25) + page(540, 430, 110, 90) + big(600, 552, 'notebook', 25)

# --- steps: experiment
def two(lbl='old fresh'): a, c = lbl.split(); return rect(150, 70, 110, 50, WHITE, 6) + big(205, 104, a, 30) + rect(540, 70, 110, 50, WHITE, 6) + big(595, 104, c, 30)
out['setup.e1.0'] = two() + plate(205, 300, 180, 130) + plate(595, 300, 180, 130) + seeds(205, 300, 34, 30) + seeds(595, 300, 34, 30) + big(205, 480, '20 old seeds', 30) + big(595, 480, '20 fresh seeds', 30)
out['setup.e1.1'] = two() + ''.join(plate(x, 300, 185, 145) + rect(x - 130, 200, 260, 200, '#9fc3e6', 14) + seeds(x, 300, 50, 46) for x in (205, 595)) + big(400, 500, '3 tablespoons of water on each cloth', 28) + big(400, 540, 'seeds not touching', 28)
cov = lambda x: path(f'M{x-120},400 Q{x},300 {x+120},400Z', '#d5d8de') + el(x, 404, 140, 16, '#e6e4dc')
out['setup.e1.2'] = rect(-10, 420, 820, 40, BROWN, 0) + cov(180) + cov(480) + big(180, 290, 'old', 30) + big(480, 290, 'fresh', 30) + page(650, 300, 120, 118) + big(716, 350, 'my', 26) + big(716, 380, 'guess', 26) + big(400, 530, 'same shady place, same cover', 29) + ttl('Now leave them until tomorrow')
ms = lambda x, y, k: g((path('M30,10 Q60,20 70,60 Q74,76 64,78 Q50,60 44,40 Q30,34 16,30Z', '#fffdf0') if k == 2 else '') + el(0, 0, 70 - 8 * (k == 0), 50, '#5f9a3c') + thin(-14, -14, 14, -14, '#e8f0d0', 6) + (path('M30,-36 Q48,-10 40,28', w=9, col='#f4f0c8') if k == 1 else ''), x, y, 1.1)
out['setup.e1.3'] = ttl('Has this seed got a root?') + ms(130, 260, 0) + ms(400, 260, 1) + ms(660, 260, 2) + big(130, 400, 'only fat', 29) + big(130, 440, 'no', 34, RED) + big(400, 400, 'skin has split', 29) + big(400, 440, 'no', 34, RED) + big(670, 400, 'white root', 29) + big(670, 440, 'yes, count it', 32, GREEN)
out['setup.e1.4'] = page(80, 60, 640, 470) + big(430, 110, 'Day 3', 34) + rect(140, 150, 250, 300, '#fffdf5', 4, 'stroke-dasharray="10 9"') + rect(430, 150, 250, 300, '#fffdf5', 4, 'stroke-dasharray="10 9"') + big(265, 500, 'old', 32) + big(555, 500, 'fresh', 32) + pencil(610, 300)
out['setup.e1.5'] = ttl('Measure the whole white part') + rect(60, 330, 690, 90, '#f7df8a', 4) + ''.join(thin(130 + k * 10, 330, 130 + k * 10, 330 + (40 if k % 10 == 0 else 28 if k % 5 == 0 else 18), INK, 2 + (k % 10 == 0)) for k in range(61)) + ''.join(big(130 + k * 100, 404, k * 10, 28) for k in range(7)) + path('M130,290 Q250,280 340,292 Q420,300 480,290', w=24, col=INK) + path('M130,290 Q250,280 340,292 Q420,300 480,290', w=16, col='#fffdf0') + el(104, 286, 34, 26, '#5f9a3c') + ar(130, 200, 130, 262) + big(150, 180, 'start here, at 0', 27) + ar(480, 200, 480, 262) + big(500, 180, 'read here, at the tip', 27) + big(400, 480, 'millimetres (drawn much bigger than real)', 27) + big(400, 530, 'Your sprout will have a length of its own.', 25)
out['setup.e1.6'] = rect(40, 90, 345, 420, '#dff0e0', 14) + rect(415, 90, 345, 420, '#fbe3c8', 14) + big(212, 140, 'the same', 32, GREEN) + big(588, 140, 'different', 32, RED) + ''.join(L(76, 200 + k * 52, t, 28) for k, t in enumerate(('number of seeds', 'kind of seed', 'cloth and cover', 'water', 'place'))) + L(450, 200, 'the age of the seeds', 28) + L(450, 260, 'and what else?', 28) + ''.join(thin(450, y, 725, y, GREY, 4) for y in (330, 390, 450))

# --- steps: beans
for k, n in enumerate((5, 4, 3)):
    b = ttl(f'Repair limit: {n}') + die(110, 230, 3, 84) + ar(170, 230, 220, 230) + plate(340, 230, 110, 80) + bean(300, 220) + bean(345, 245, 40) + bean(380, 215, 80) + ar(460, 230, 520, 230) + plate(645, 230, 110, 80)
    b += big(110, 350, '1. roll', 28) + big(340, 350, '2. put that many', 27) + big(340, 382, 'on damage', 27) + big(645, 350, f'3. take off up to {n}', 27) + big(645, 382, 'and put them here', 27) + big(645, 140, 'mended', 27) + big(340, 140, 'damage', 27)
    out[f'setup.a1.{k}'] = b + big(300, 490, 'at most in one round:', 28) + ''.join(bean(500 + i * 42, 480, 20) for i in range(n))
def table(t, heads, rows, x0=60, w=(260, 210, 210), y=120, h=84):
    b = ttl(t); X = [x0]
    for a in w: X.append(X[-1] + a)
    for r, row in enumerate([heads] + rows):
        for c, v in enumerate(row): b += rect(X[c], y + r * h, w[c], h, '#dfeee9' if r == 0 else WHITE, 0) + big(X[c] + w[c] / 2, y + r * h + h / 2 + 9, v, 27)
    return b
out['setup.a1.3'] = table('My beans', ('repair limit', 'my guess', 'beans left'), [(f'up to {n}', '', '') for n in (5, 4, 3)])
rain = (3, 3, 3, 3, 1, 2, 2, 2, 3, 3, 1, 3)
out['setup.a2.0'] = ttl('Rain in the life of our tree') + ''.join(rect(50 + (i % 6) * 118, 100 + i // 6 * 210, 110, 180, WHITE, 8) + big(105 + (i % 6) * 118, 138 + i // 6 * 210, f'year {i+1}', 24) + ''.join(drop(105 + (i % 6) * 118 + (j - (n - 1) / 2) * 32, 210 + i // 6 * 210) for j in range(n)) for i, n in enumerate(rain)) + ''.join(''.join(drop(x + j * 24, 552, .7) for j in range(n)) + L(x + n * 24, 560, t, 25) for x, n, t in ((80, 3, 'good'), (330, 2, 'middling'), (590, 1, 'poor')))
W3 = {3: 1, 2: .5, 1: .2}
b = circ(300, 320, 240, WHITE) + ''.join(f'<circle class="o n" cx="300" cy="320" r="{r}"/>' for r in (40, 80)) + dot(300, 320, 7) + ''.join(dot(300 + 120 * math.cos(a), 320 + 120 * math.sin(a), 6, RED) for a in [k * math.pi / 3.5 for k in range(7)]) + rect(380, 320, 170, 40, '#f7df8a', 2) + ''.join(thin(380 + k * 4, 320, 380 + k * 4, 340 if k % 10 == 0 else 330, INK, 2) for k in range(41)) + big(388, 356, '0', 23) + big(420, 356, '1', 23) + big(460, 356, '2', 23)
out['setup.a2.1'] = ttl('Measure, mark, then join the marks') + b + L(570, 190, 'rings of year 1', 26) + L(570, 222, 'and year 2', 26) + thin(562, 196, 366, 284, INK, 3) + L(570, 440, 'red marks for', 26, RED) + L(570, 472, 'year 3, to join', 26, RED) + thin(562, 446, 384, 412, RED, 3) + L(562, 350, 'the ruler, in cm', 26)
r, R = rings(560, 310, [W3[n] for n in (3, 2, 3, 1, 1, 3, 2, 3)], 32, ('#ecd19a', '#dfbb78'))
out['setup.a2.2'] = ttl('Can somebody read your rings?') + circ(560, 310, 215, WHITE) + r + page(70, 150, 230, 300) + poly([(70, 150), (300, 150), (300, 300), (70, 330)], '#e6e4dc') + big(185, 240, 'my secret list', 27) + big(190, 500, 'folded over', 27) + big(560, 570, '8 rings, 8 years', 27)
tick = lambda x, y: pl([(x - 16, y), (x - 4, y + 14), (x + 20, y - 18)], GREEN, 9)
cross = lambda x, y: pl([(x - 15, y - 15), (x + 15, y + 15)], RED, 9) + pl([(x + 15, y - 15), (x - 15, y + 15)], RED, 9)
out['setup.a3.1'] = ttl('Tick what helps, cross what could trip') + rect(60, 100, 680, 380, '#fbf3de', 4) + rect(290, 230, 200, 120, '#e98a6d', 6) + big(390, 300, 'loose rug', 26) + cross(520, 290) + circ(150, 170, 28, GOLD) + big(150, 228, 'light', 26) + tick(215, 170) + path('M560,110 Q600,200 680,180 T740,260', w=7, col=INK) + big(630, 242, 'wire', 26) + cross(560, 180) + rect(300, 462, 180, 16, TEAL, 4) + big(390, 446, 'handle', 26) + tick(500, 440) + tick(250, 540) + L(285, 549, 'helps', 28) + cross(450, 540) + L(485, 549, 'could trip somebody', 28)

# --- steps: talk with an elder
out['setup.p1.0'] = page(90, 90, 620, 430) + big(430, 150, 'My questions', 32) + ''.join(L(150, 220 + k * 76, f'{k+1}. {t}', 29) for k, t in enumerate(('How did you learn to … ?', 'What was hard at first?', 'What was this street like?', 'How do you know when … ?')))
stool = lambda x: el(x, 330, 80, 24, '#c68b4e') + thin(x - 55, 342, x - 70, 450, INK, 10) + thin(x + 55, 342, x + 70, 450, INK, 10) + thin(x, 352, x, 460, INK, 10)
cup = lambda x: path(f'M{x-20},330 L{x+20},330 L{x+14},372 L{x-14},372Z', WHITE) + el(x, 330, 20, 6, '#b5723c')
out['setup.p1.1'] = ttl('Ready for the talk') + stool(140) + stool(660) + rect(290, 376, 220, 20, BROWN, 4) + thin(310, 396, 310, 460, INK, 10) + thin(490, 396, 490, 460, INK, 10) + cup(325) + cup(475) + rect(365, 356, 70, 18, WHITE, 2) + big(140, 510, 'for the older', 26) + big(140, 542, 'person', 26) + big(660, 510, 'for you', 26) + big(400, 510, 'tea, and your notebook', 26)
pg = lambda: page(160, 90, 480, 450) + rect(220, 120, 390, 170, '#fffdf5', 4, 'stroke-dasharray="10 9"') + big(415, 214, 'a drawing', 28)
ln = lambda ys: ''.join(thin(220, y, 605, y, '#8fa0c0', 6) for y in ys)
out['setup.p1.2'] = ttl('My page') + pg() + ln((335, 375, 470, 510)) + rect(220, 398, 300, 48, '#fff0a0', 6) + big(370, 431, 'gap: ask tomorrow', 27)
out['setup.p1.3'] = ttl('Read it aloud and correct it') + pg() + ln((335, 470, 510)) + L(220, 384, 'for', 30) + L(275, 384, 'two', 30) + thin(270, 375, 334, 375, RED, 6) + L(350, 384, 'ten', 30, RED) + L(408, 384, 'years', 30) + ln((425,))

# --- steps: jar
out['setup.ch1.0'] = ttl('How hard is it to open?') + jar(250, 210, 1.1) + path('M150,160 Q250,110 350,160', w=7) + poly([(356, 172), (330, 168), (350, 144)], INK) + L(470, 190, '1  very easy', 28) + L(470, 240, '2', 28) + L(470, 290, '3', 28) + L(470, 340, '4', 28) + L(470, 390, "5  can't open it", 28) + big(250, 480, 'bare, dry hand', 28)
out['setup.ch1.1'] = ttl('Two helpers to test') + jar(200, 200) + rect(122, 166, 156, 26, '#c0392b', 10) + jar(600, 200) + path('M510,230 Q500,150 600,140 Q700,150 690,230 Q660,206 640,232 Q600,206 566,232 Q540,206 510,230Z', '#9fc3e6') + big(200, 440, 'rubber band', 30) + big(200, 474, 'round the lid', 26) + big(600, 440, 'damp cloth', 30) + big(600, 474, 'over the lid', 26)
out['setup.ch1.2'] = ttl('A cloth strip and a spoon') + jar(230, 230) + rect(150, 196, 160, 28, '#5aa7a0', 6) + rect(300, 203, 300, 16, '#c68b4e', 6) + el(630, 211, 50, 26, '#c68b4e') + circ(308, 210, 20, '#5aa7a0') + ar(640, 320, 640, 250) + big(600, 356, 'push the far end,', 26) + big(600, 388, 'round the jar', 26) + ar(360, 120, 318, 184) + big(440, 110, 'knot, with the handle under it', 26) + big(230, 480, 'hold the jar', 27)
out['setup.ch1.3'] = table('My numbers, from 1 to 5', ('helper', 'number'), [('bare hand', ''), ('rubber band', ''), ('damp cloth', ''), ('cloth and spoon', ''), ('my own', '')], 130, (320, 220), 90, 76)

# --- steps: game
def cd(x, y, t, yr=False, w=150, h=84): return rect(x, y, w, h, '#fbe3a8' if yr else WHITE, 10) + ''.join(big(x + w / 2, y + h / 2 + 9 + (k - (len(t.split('|')) - 1) / 2) * 30, s, 24) for k, s in enumerate(t.split('|')))
out['setup.g1.0'] = ttl('Names up, years hidden') + cd(330, 270, 'a name') + cd(322, 262, 'a name') + big(400, 390, 'the pile', 27) + ''.join(cd(40 + k * 245 + 0, 110, t) for k, t in enumerate(('mouse', 'rice plant', 'teak tree'))) + ''.join(cd(40 + k * 245, 440, t) for k, t in enumerate(('dog', 'mayfly', 'person'))) + big(690, 300, 'one player', 25) + ar(690, 270, 650, 200) + big(110, 330, 'another player', 25) + ar(110, 350, 110, 430)
out['setup.g1.1'] = ttl('Where does your card go?') + cd(60, 190, 'mouse|2 years', True, 180, 110) + cd(560, 190, 'person|80 years', True, 180, 110) + cd(310, 390, 'your card', False, 180, 110) + ar(400, 380, 400, 260) + big(400, 220, 'here?', 30, RED) + big(150, 350, 'shorter life', 27) + big(650, 350, 'longer life', 27) + big(400, 560, 'Say why, then turn your card over.', 27)
out['setup.g1.2'] = ttl('After the game') + ''.join(cd(30 + k * 190, 160, t, True, 170, 110) for k, t in enumerate(('mouse|2 years', 'dog|12 years', 'person|80 years', 'tortoise|150 years'))) + cd(324, 420, '') + cd(316, 412, 'tricky|heap') + ar(390, 400, 304, 290) + big(400, 560, 'Put these cards where they belong.', 27)

# --- story: the cut end of the log; each ring as wide as that year's rain made it
_w = (15, 9, 17, 5, 13, 18, 6, 16, 4, 15, 19, 14, 4, 20, 17, 5, 18)
_r, _R = rings(270, 310, _w, 1); _edge = _R[-1]
out['story.2'] = circ(270, 310, _edge + 24, '#6b4423') + f'<circle cx="270" cy="310" r="{_edge + 8}" fill="#f6ecc0"/>' + _r + f'<circle cx="270" cy="310" r="{_R[7]}" fill="#7a4420" opacity=".55"/>' + ''.join(thin(x1, y1, x2, y2, INK, 3) + dot(x1, y1, 6) + L(560, y2 + 8 - (0 if '|' not in s else 14), s.split('|')[0], 25) + (L(560, y2 + 24, s.split('|')[1], 25) if '|' in s else '') for x1, y1, x2, y2, s in ((270 + 222 * math.cos(-.75), 310 + 222 * math.sin(-.75), 550, 110, 'the new layer,|just under the bark'), (270 + (_R[13] - 10) * math.cos(-.3), 310 + (_R[13] - 10) * math.sin(-.3), 550, 220, 'wide ring:|good rains'), (270 + (_R[12] - 2) * math.cos(.1), 310 + (_R[12] - 2) * math.sin(.1), 550, 335, 'thin ring:|the rains failed'), (270 + 60 * math.cos(.5), 310 + 60 * math.sin(.5), 550, 450, 'dark heartwood')))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, b in out.items(): open(f'{sys.argv[1]}/{k}.svg', 'w').write(wrap(b))
    print(len(out))

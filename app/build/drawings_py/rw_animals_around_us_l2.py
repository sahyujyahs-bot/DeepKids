"""Drawings for sci.animals.animals-around-us.L2, written again in January 2027. Run: python3 rw_animals_around_us_l2.py <out folder>"""
import os, sys
OUT = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, ant
from l45_h4 import rect, path, dashed
from l5_two_strands import big
from card_h366 import ORG, bird, sparrow, cow, gecko, spider

RED, BLUE, CREAM, WALL, SKIN, WOOD, DOUGH, WATER = '#d0342c', '#1f6fb2', '#fbf3e0', '#f3e2c0', '#b9794a', '#c99a5e', '#f0dcae', '#a9d3f2'
SKY, GRASS, PINK, SAND = '#dcefff', '#e6f2d8', '#f7ddd6', '#fbe7c0'
def go(x1, y1, x2, y2, col=RED, w=7):
    import math
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d: (x2 - 24 * math.cos(a + d), y2 - 24 * math.sin(a + d))
    return path(f'M{x1},{y1} L{x2 - 12 * math.cos(a)},{y2 - 12 * math.sin(a)}', 'none', w, col) + f'<polygon points="{x2},{y2} {q(.45)[0]},{q(.45)[1]} {q(-.45)[0]},{q(-.45)[1]}" fill="{col}"/>'
def snake(): return path('M-180,20 Q-120,-60 -60,10 T60,10 T160,-20', 'none', 40, INK) + path('M-180,20 Q-120,-60 -60,10 T60,10 T160,-20', 'none', 32, '#6fae4e') + el(176, -26, 36, 24, '#6fae4e', -12) + dot(186, -34, 5) + path('M210,-32 L234,-38', 'none', 4, RED)
def cat(): return path('M-80,60 Q-170,60 -150,-30', 'none', 18, '#e29a4a') + ''.join(rect(x, 60, 24, 78, '#e29a4a', 11) for x in (-84, -52, 30, 62)) + el(0, 40, 95, 62, '#e29a4a') + poly([(62, -60), (68, -112), (98, -76)], '#e29a4a') + poly([(112, -76), (146, -108), (148, -56)], '#e29a4a') + circ(104, -30, 50, '#e29a4a') + dot(120, -38, 6) + dot(90, -38, 6) + poly([(100, -20), (112, -20), (106, -12)], '#f08ca0')
pics = {}
def crow(): return bird('#2a2d3a', None, '#4a4d57', '#3a3d4a').replace(ORG, '#3a3a44')
def put(k, body, bg=CREAM): pics[k] = f'<rect width="800" height="600" fill="{bg}"/>' + body
def fr(x, y, w, h, f): return rect(x, y, w, h, f, 16)
def lab(x, y, s, x1, y1, x2, y2, size=30, col=INK, a='middle'): return line([(x1, y1), (x2, y2)], 4, f'stroke="{col}"') + big(x, y, s, size, col, a)
def q(x, y, s=110): return big(x, y, '?', s, RED)
def floor(y, f=WOOD): return rect(-10, y, 820, 620 - y, f, 0)
def fish(c='#f0913a', f='#d9622b', scales=True):
    b = path('M-150,0 L-250,-78 Q-214,0 -250,78Z', f) + path('M70,-76 Q10,-156 -70,-134 Q-56,-100 -76,-60Z', f) + path('M44,72 L8,126 L-14,70Z', f) + path('M-62,62 L-104,108 L-112,40Z', f)
    b += path('M180,0 Q90,-98 -60,-70 Q-130,-42 -162,-14 L-162,14 Q-130,42 -60,70 Q90,98 180,0Z', c)
    if scales: b += ''.join(path(f'M{x},{y-11} q-15,11 0,22', 'none', 3) for x, y in ((30, -44), (-10, -44), (-50, -40), (10, -20), (-30, -20), (-70, -20), (-110, -14), (-10, 4), (-50, 4), (-90, 4), (-130, 2), (-70, 28), (-30, 30), (-110, 22), (-40, 50)))
    return b + path('M92,-58 Q70,0 92,58', 'none', 4) + path('M76,6 Q20,12 -4,54 Q50,62 86,30Z', f) + circ(128, -18, 13, '#ffffff') + dot(130, -18, 7) + path('M176,8 Q160,18 150,16', 'none', 4)
def girl(eyes=True, dress='#e0703a', arms='down'):
    """a child seen from the front: feet at y 200, top of the head at y -232"""
    b = el(0, -160, 60, 76, '#241d2e') + rect(-34, 70, 24, 118, SKIN, 8) + rect(10, 70, 24, 118, SKIN, 8) + el(-28, 192, 28, 13, SKIN) + el(28, 192, 28, 13, SKIN)
    A = {'down': ((-46, -84, -74, 24), (46, -84, 74, 24)), 'up': ((-46, -84, -74, 24), (46, -84, 100, -190)), 'hold': ((-46, -84, -60, -10), (46, -84, 60, -10))}[arms]
    b += ''.join(path(f'M{a},{c} L{e},{f}', 'none', 26, INK) + path(f'M{a},{c} L{e},{f}', 'none', 19, SKIN) + circ(e, f, 13, SKIN) for a, c, e, f in A)
    b += path('M-34,-104 L34,-104 Q58,-98 56,-70 L66,92 L-66,92 L-56,-70 Q-58,-98 -34,-104Z', dress) + rect(-12, -122, 24, 24, SKIN, 5) + circ(0, -166, 48, SKIN) + path('M-49,-166 Q-52,-220 0,-220 Q52,-220 49,-166 Q30,-196 0,-198 Q-30,-196 -49,-166Z', '#241d2e')
    return b + (dot(-17, -162, 5) + dot(17, -162, 5) if eyes else path('M-26,-160 q9,8 18,0 M8,-160 q9,8 18,0', 'none', 4)) + path('M-14,-142 Q0,-130 14,-142', 'none', 4)
def side(lean=0, dress='#e0703a'):
    """a child from the side, facing right, leaning from the ankles; ankle at 0,0"""
    b = path('M0,-6 L0,-120', 'none', 34, INK) + path('M0,-6 L0,-120', 'none', 27, SKIN) + path('M-30,-240 Q0,-262 26,-240 L34,-110 L-34,-110Z', dress) + path('M0,-226 L2,-146', 'none', 22, INK) + path('M0,-226 L2,-146', 'none', 15, SKIN)
    b += el(-10, -300, 50, 56, '#241d2e') + circ(6, -298, 42, SKIN) + path('M-36,-300 Q-38,-346 8,-344 Q46,-342 46,-312 Q16,-322 -4,-318 Q-20,-312 -18,-280 Q-34,-280 -36,-300Z', '#241d2e') + dot(28, -300, 5) + poly([(46, -298), (57, -286), (46, -280)], SKIN)
    return path('M-22,2 L52,2 Q50,-16 20,-22 L-20,-22Z', SKIN) + g(b, 0, 0, 1, lean)
def dough(legs, rot=0, feet=False):
    """the dough animal: a fat egg on sticks; legs = (x at the body, x at the foot); feet stand at y 130"""
    b = ''.join(path(f'M{a},30 L{c},128', 'none', 11, INK) + path(f'M{a},30 L{c},128', 'none', 5, '#d9a45c') for a, c in legs)
    if feet: b += ''.join(el(c, 130, 34, 9, DOUGH) for a, c in legs)
    return g(b + el(0, 0, 92, 56, DOUGH) + dot(56, -14, 6) + dot(76, -8, 5) + path('M60,10 q12,6 20,0', 'none', 4), 0, 0, 1, rot)
def finger(x, y, rot=0, s=1): return g(rect(-36, 128, 78, 90, '#e0703a', 8) + rect(-30, 62, 68, 76, SKIN, 20) + rect(-28, 0, 24, 92, SKIN, 12) + rect(-4, 52, 22, 40, SKIN, 10) + rect(16, 56, 22, 40, SKIN, 10), x, y, s, rot)
def hand(x, y, rot=0, s=1): return g(rect(-40, 112, 80, 90, '#e0703a', 8) + ''.join(rect(-42 + k * 21, (14, 2, 4, 18)[k], 20, 74, SKIN, 10) for k in range(4)) + rect(-42, 56, 84, 74, SKIN, 20) + g(rect(-11, 0, 22, 62, SKIN, 11), 56, 52, 1, 30), x, y, s, rot)
def paper(x, y, w, h, body=''): return rect(x, y, w, h, '#fffdf5', 4) + body
def plate(x, y, rx, ry): return el(x, y, rx, ry, '#c9d0da') + el(x, y - 3, rx * .84, ry * .8, '#eef1f5')
def feather(c='#8d97a8'): return path('M-190,14 L-130,6', 'none', 9, '#efe6d0') + path('M-140,4 Q-90,-56 60,-52 Q150,-46 190,0 Q120,44 20,44 Q-90,42 -140,4Z', c) + path('M-186,13 Q0,0 186,0', 'none', 6, '#fffdf5') + ''.join(path(f'M{x},2 l24,{-38 + abs(x) * .1:.0f} M{x},2 l20,{34 - abs(x) * .1:.0f}', 'none', 3) for x in range(-110, 160, 24))
def squirrel(): return path('M-40,30 Q-110,20 -110,-50 Q-100,-90 -66,-70 Q-70,-20 -20,0Z', '#b59a74') + el(0, 20, 56, 32, '#a5835a') + ''.join(path(f'M-40,{10+k*10} Q0,{k*10-4} 44,{12+k*8}', 'none', 4, '#f6ead0') for k in range(3)) + circ(60, -8, 26, '#a5835a') + circ(52, -34, 8, '#a5835a') + dot(68, -12, 5)
def flying(c='#2a2d3a'): return el(0, 20, 110, 40, c) + poly([(-90, 10), (-190, -10), (-180, 50), (-90, 40)], c) + circ(110, 0, 40, c) + poly([(144, -6), (196, 8), (144, 18)], '#4a4d57') + dot(120, -8, 7, '#ffffff') + poly([(-50, 0), (-110, -140), (60, 0)], '#3a3d4a')
def duck(fly=False, paddle=False):
    b = '' if fly or paddle else path('M-20,70 L-20,120 L10,120 M30,70 L30,120 L60,120', 'none', 8, '#e08a2a')
    b += path('M-130,-6 Q-60,-50 40,-20 Q100,-10 96,30 Q70,84 -20,80 Q-110,70 -130,-6Z', '#c9b08a') + path('M66,10 L74,-60 L110,-50 L96,34Z', '#3c7a55') + circ(96, -74, 36, '#3c7a55') + path('M126,-82 L176,-70 L128,-58Z', '#e0a13a') + dot(104, -82, 6)
    return b + (poly([(-50, 0), (-90, -130), (46, -6)], '#a58a60') if fly else el(-20, 24, 66, 30, '#a58a60', 6))
def bottle(fin=False):
    """a bottle on its side, seen from the side"""
    b = (rect(-90, 44, 190, 70, '#8f7cc0', 2) + rect(-84, 36, 178, 18, '#f4ead0', 2)) if fin else ''
    return b + rect(-196, -20, 40, 40, '#4a7fd0', 6) + path('M-160,-20 L-130,-46 L120,-46 Q140,-46 140,-26 L140,26 Q140,46 120,46 L-130,46 L-160,20Z', '#e8f4fb') + circ(0, -24, 13, RED)
def bucket(body): return rect(70, 250, 660, 300, '#e3e8ee', 20) + rect(80, 320, 640, 222, WATER, 14) + body + rect(80, 330, 640, 212, WATER, 14).replace('class="o"', 'opacity=".45"')
def table(cols, rows, x=60, y=90, w=680, h=400, size=28):
    n, m = len(cols), len(rows) + 1; cw, rh = w / n, h / m
    b = rect(x, y, w, h, '#fffdf5', 4) + rect(x, y, w, rh, SAND, 4) + ''.join(line([(x + cw * i, y), (x + cw * i, y + h)], 4) for i in range(1, n)) + ''.join(line([(x, y + rh * j), (x + w, y + rh * j)], 4) for j in range(1, m))
    for j, r in enumerate([cols] + rows):
        for i, s in enumerate(r):
            P = s.split('|'); b += ''.join(big(x + cw * (i + .5), y + rh * (j + .5) + 10 + (k - (len(P) - 1) / 2) * 32, t, size) for k, t in enumerate(P))
    return b
def pencil(x, y, rot=0): return g(rect(-70, -9, 120, 18, '#f0b93a', 2) + poly([(50, -9), (78, 0), (50, 9)], '#f4e3c0') + dot(74, 0, 4) + rect(-86, -9, 18, 18, '#e88a92', 4), x, y, 1, rot)
def boxes(cells, size=32):
    b = ''
    for i, (body, s, f, word) in enumerate(cells):
        x, y = 20 + i % 2 * 390, 20 + i // 2 * 285
        b += fr(x, y, 370, 270, f) + g(body, x + 185, y + 110, s) + big(x + 185, y + 250, word, size)
    return b
shell = circ(0, 0, 88, '#b5733c') + path('M0,0 q16,-16 26,6 q6,34 -32,34 q-44,-6 -38,-46 q12,-42 58,-36 q50,14 44,66 q-16,54 -76,50', 'none', 6, '#5a3518')
def fur(w, h, x, y): return rect(x, y, w, h, '#e2a05a', 10) + ''.join(path(f'M{x+14+i*17+(j%2)*8},{y+14+j*26} l8,20', 'none', 4, '#8a4f22') for i in range(int((w - 24) / 17)) for j in range(int(h / 26) - 0) if y + 14 + j * 26 + 20 < y + h)
def scales(w, h, x, y, c='#8fb8c9'):
    b = f'<clipPath id="s{x}{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/></clipPath><g clip-path="url(#s{x}{y})">' + rect(x, y, w, h, c, 10)
    for j in range(int(h / 24) + 2, -2, -1): b += ''.join(circ(x + i * 46 + (j % 2) * 23, y + j * 24, 27, c) for i in range(int(w / 46) + 2))
    return b + '</g>' + rect(x, y, w, h, 'none', 10)

# ---- opening
b = rect(0, 0, 800, 430, WALL, 0) + g(girl(), 660, 290, 1) + rect(-10, 430, 560, 190, WOOD, 0) + g(cow(), 170, 320, .5)
b += g(girl(True, '#8f7cc0'), 420, 410, .5, 90) + big(170, 510, 'toy cow: stands', 30) + big(390, 560, 'doll: falls over', 30) + big(660, 540, 'you: ?', 34, RED)
put('hook', b, '#e0c592')

# ---- cards
b = ''
for i, (w, a) in enumerate((('fur (a cat)', fur(220, 170, 0, 0)), ('feathers (a crow)', rect(0, 0, 220, 170, SKY, 10) + g(feather('#3a3d4a'), 110, 86, .52, -20)), ('scales (a fish)', scales(220, 170, 0, 0)), ('a shell (a snail)', rect(0, 0, 220, 170, GRASS, 10) + g(shell, 110, 88, .85)), ('bare skin (a frog)', rect(0, 0, 220, 170, '#9fae5a', 10) + ''.join(el(x, y, 15, 9, '#8a9a48') for x, y in ((50, 50), (120, 90), (170, 40), (70, 130), (180, 130)))))):
    x, y = (20 + i * 265, 60) if i < 3 else (152 + (i - 3) * 265, 320)
    b += g(a, x, y) + big(x + 110, y + 208, w, 27)
put('expl.0', b)
b = fr(20, 20, 370, 560, SKY) + fr(410, 20, 370, 560, SAND) + g(feather(), 205, 300, 1.05, -62) + lab(112, 90, 'thin threads', 130, 102, 190, 190, 27) + lab(286, 540, 'the stick in the middle', 180, 512, 128, 446, 27)
b = b.replace('x="286"', 'x="205"') + scales(290, 380, 450, 60) + big(595, 490, 'scales on a fish,', 30) + big(595, 526, 'drawn much bigger than real', 25)
put('expl.0.0', b)
nail = rect(-36, -80, 72, 170, SKIN, 34) + rect(-25, -74, 50, 62, '#f6d0c0', 20)
horn = path('M-60,70 Q-90,-40 30,-96 Q0,-10 20,70Z', '#8a7a68')
hair = ''.join(path(f'M{x},80 q{-20+abs(x)//3},-80 {x//2},-160', 'none', 7, '#241d2e') for x in range(-50, 60, 20))
b = fr(20, 20, 500, 560, SKY) + fr(540, 20, 240, 560, PINK) + big(270, 66, 'made of keratin', 34) + big(660, 66, 'made of a', 30) + big(660, 102, 'bony material', 30)
for x, y, a, w, s in ((105, 190, hair, 'hair', .9), (270, 190, nail, 'nail', .9), (430, 190, horn, "cow's horn", .9), (150, 430, g(feather('#3a3d4a'), 0, 0, 1, -25), 'feather', .58), (390, 430, scales(170, 120, -85, -60, '#d8b87a'), "gecko's scales", 1)): b += g(a, x, y, s) + big(x, y + 128, w, 29)
put('expl.1', b + scales(180, 220, 570, 170) + big(660, 440, "fish's scales", 29))
b = ''
for i, (a, s, w, k) in enumerate(((snake(), .29, 'snake', 0), (sparrow(), .29, 'sparrow', 2), (cow(), .25, 'cow', 4), (ant(), .37, 'ant', 6), (spider(), .33, 'spider', 8))):
    x = 12 + i * 157; b += fr(x, 90, 148, 420, (GRASS, SAND, SKY, PINK, GRASS)[i]) + g(a, x + 72 - (6 if i == 2 else 0), 210, s) + big(x + 74, 340, w, 29) + big(x + 74, 450, str(k), 76, RED)
put('expl.2.0', b + big(400, 60, 'How many legs?', 36))
put('expl.3', boxes(((cow(), .5, GRASS, 'legs'), (flying(), .62, SKY, 'wings'), (fish(), .58, WATER, 'fins'), (snake(), .72, SAND, 'the whole body'))))
b = rect(0, 0, 800, 600, SKY, 0) + rect(0, 400, 330, 200, '#8ccf6a', 0) + rect(330, 430, 480, 170, '#7db8e0', 0) + g(duck(), 150, 300, .85) + g(duck(paddle=True), 560, 400, .85) + rect(400, 436, 320, 60, '#7db8e0', 0).replace('class="o"', '')
b += g(duck(fly=True), 420, 150, .85, -8) + big(150, 470, 'on land: walks', 30) + big(560, 540, 'in water: paddles', 30) + big(640, 120, 'in the air:', 30) + big(640, 156, 'flies', 30)
put('expl.3.0', b)
b = rect(0, 0, 800, 600, WATER, 0) + g(fish(), 430, 300, 1.15)
b += lab(470, 50, 'back fin: stops her rolling over', 420, 64, 418, 146, 30) + lab(110, 470, 'tail fin:', 130, 440, 168, 360, 30) + big(110, 506, 'pushes her', 30) + big(110, 542, 'forward', 30) + lab(660, 480, 'side fin: helps her', 620, 450, 480, 348, 30) + big(660, 516, 'turn and stop', 30) + lab(390, 544, 'belly fins:', 420, 514, 440, 440, 30) + big(390, 580, 'stop her rolling', 30) + line([(366, 514), (322, 424)], 4)
put('expl.4', b)
def front(rot): return g(path('M0,-80 L-7,-176 L7,-176Z', '#d9622b') + path('M0,80 L-7,172 L7,172Z', '#d9622b') + el(0, 0, 62, 96, '#f0913a') + path('M-60,20 L-104,52 L-52,46Z', '#d9622b') + path('M60,20 L104,52 L52,46Z', '#d9622b') + circ(-34, -26, 13, '#ffffff') + circ(34, -26, 13, '#ffffff') + dot(-36, -26, 6) + dot(36, -26, 6) + el(0, 26, 15, 10, '#7a2530'), 0, 0, 1, rot)
b = fr(20, 20, 370, 560, WATER) + fr(410, 20, 370, 560, WATER) + g(front(0), 205, 290) + g(front(24), 595, 290) + big(205, 550, 'upright', 32) + big(595, 550, 'starting to roll', 32)
b += lab(310, 90, 'back fin', 262, 92, 214, 124, 28) + lab(310, 480, 'belly fin', 250, 470, 212, 440, 28) + path('M596,66 Q660,64 708,112', 'none', 8, RED) + poly([(700, 120), (722, 128), (718, 102)], RED) + go(764, 176, 690, 148, BLUE) + go(426, 404, 500, 432, BLUE)
put('expl.4.0', b)
def sole(x, y, s=1): return g(el(0, 0, 24, 24, '#d9a45c'), x, y, s)
b = ''
for i, (P, w) in enumerate((([(0, 0)], '1 foot: a dot'), ([(-70, 0), (70, 0)], '2 thin feet: a line'), ([(0, -66), (-76, 56), (76, 56)], '3 feet: a triangle'), ([(-76, -60), (76, -60), (76, 60), (-76, 60)], '4 feet: a box'))):
    x, y = 20 + i % 2 * 390, 20 + i // 2 * 285; cx, cy = x + 185, y + 110
    Z = [(cx + a, cy + c) for a, c in P]; b += fr(x, y, 370, 270, '#e9d3a8') + (poly(Z, '#9ed0a0') if len(Z) > 2 else line(Z, 7, 'stroke="#3c8c40"') if len(Z) == 2 else '') + ''.join(dot(a, c, 13, '#8a4f22') for a, c in Z) + big(cx, y + 248, w, 31)
put('expl.6', b)
b = fr(20, 20, 370, 560, SKY) + fr(410, 20, 370, 560, PINK)
for cx, legs, lean in ((205, ((-40, -110), (0, -20), (40, 64)), 20), (595, ((-10, -62), (10, -36)), 50)):
    b += g(dough(legs), cx + lean, 290, 1.05) + rect(cx - 150, 430, 300, 24, WOOD, 4)
    X = cx + lean; b += dot(X, 292, 11) + dashed([(X, 300), (X, 428)], RED, 5)
b += big(205, 70, 'three legs: stays up', 31) + big(595, 70, 'two thin legs: falls', 31) + big(205, 500, 'middle still above', 28) + big(205, 534, 'the space between the feet', 27) + big(595, 500, 'middle is past', 28) + big(595, 534, 'the feet', 28)
b += lab(310, 190, 'middle', 300, 202, 236, 282, 28) + lab(710, 190, 'middle', 700, 202, 654, 280, 28)
put('expl.6.0', b)
b = g(girl(), 400, 320, 1.25) + lab(140, 110, 'Her eyes see', 242, 108, 372, 118, 30) + big(140, 146, 'the room tilt.', 30) + lab(665, 200, 'Deep in each ear,', 590, 168, 452, 122, 28) + big(665, 236, 'a tiny part feels', 28) + big(665, 272, 'her head tilt.', 28) + lab(140, 420, 'Muscles in her', 262, 412, 374, 452, 30) + big(140, 456, 'legs pull her back.', 30).replace('x="140"', 'x="145"') + lab(650, 500, 'Her feet feel', 556, 512, 462, 552, 30) + big(650, 536, 'the floor.', 30)
put('expl.7', b)
b = ''
for i, (l, w) in enumerate(((13, 'She leans a little.'), (13, 'Muscles pull her back.'), (0, 'Upright again.'))):
    x = 12 + i * 262; b += fr(x, 20, 252, 560, (PINK, SAND, GRASS)[i]) + line([(x, 470), (x + 252, 470)], 5) + dashed([(x + 104, 464), (x + 104, 70)], '#8a8a94', 4) + g(side(l), x + 104, 466, 1.08) + big(x + 126, 530, w, 23 if i != 1 else 22)
b += go(138, 92, 214, 104) + go(484, 104, 400, 92, BLUE) + path('M368,424 Q352,388 376,350', 'none', 10, BLUE)
put('expl.7.0', b.replace('font-size:22px', 'font-size:23px').replace('Muscles pull her back.', 'Muscles pull back.'))
bowl = lambda x, y, f, s=1: g(path('M-60,-20 L60,-20 L44,26 L-44,26Z', '#b9c1cc') + el(0, -20, 60, 14, f), x, y, s)
can = rect(-34, -40, 68, 110, '#b9c1cc', 8) + rect(-20, -62, 40, 24, '#9aa3b0', 4) + path('M-30,-50 Q0,-100 30,-50', 'none', 6)
b = fr(12, 20, 252, 560, SAND) + fr(274, 20, 252, 560, GRASS) + fr(536, 20, 252, 560, SKY)
b += g(cat(), 142, 210, .72) + bowl(138, 372, '#a9713c', .9) + g(cow(), 396, 210, .4) + g(can, 400, 360, .7) + g(crow(), 662, 190, .55) + rect(566, 273, 190, 150, '#3a4a5a', 10) + rect(620, 262, 80, 14, '#2a3644', 4)
for x, a, c, e in ((138, 'pet', 'A family', 'feeds her.'), (400, 'farm animal', 'Kept for', 'her milk.'), (662, 'wild animal', 'Finds her', 'own food.')): b += big(x, 474, a, 34, RED) + big(x, 520, c, 28) + big(x, 554, e, 28)
put('expl.8', b)
b = rect(0, 0, 800, 600, SKY, 0) + circ(680, 100, 46, '#ffd34d') + rect(0, 400, 800, 200, '#d9c4b4', 0) + rect(0, 380, 800, 34, '#b9a494', 0)
b += bowl(400, 346, '#7db8e0', 1.7) + g(sparrow(), 190, 296, .55) + g(squirrel(), 620, 330, 1.1).replace('translate(620 330) rotate(0) scale(1.1)', 'translate(620 322) scale(-1.1 1.1)') + big(400, 490, 'fresh water on a hot day', 34)
put('expl.9', b)
put('expl.10.0', table(['Who?', 'What fools us', 'When we|look closely'], [['bat', 'wings,|like a bird', 'fur, and milk|for her baby'], ['dolphin', 'fins,|like a fish', 'breathes air, and|milk for her baby'], ['penguin', "can't fly", 'feathers, so|she is a bird']], 30, 50, 740, 500, 28))
b = rect(0, 480, 800, 120, '#b59a6a', 0) + path('M330,300 Q180,250 50,200 Q170,310 320,370Z', '#c9783a') + ''.join(path(f'M{x},{y} l-14,46', 'none', 12, '#f6ead0') for x, y in ((130, 246), (180, 268), (230, 288)))
b += path('M380,370 L350,430 L390,480 L430,480 M440,370 L470,430 L440,480 L486,480', 'none', 18, '#8a4f22') + el(410, 320, 120, 72, '#c9783a', -14) + path('M490,300 Q540,250 560,180 L610,210 Q580,300 510,350Z', '#c9783a') + el(606, 180, 62, 34, '#c9783a', 8) + dot(606, 170, 7) + path('M620,196 L664,196', 'none', 4) + path('M500,350 L540,372 L528,394', 'none', 12, '#8a4f22')
b += ''.join(path(f'M{x},{y} q-10,14 -2,26 m10,-24 q-10,14 -2,26', 'none', 4, '#7a3f1a') for x, y in ((320, 300), (360, 270), (400, 290), (440, 260), (370, 330), (420, 340), (470, 300), (530, 270), (560, 220), (280, 300)))
put('expl.11.0', b + lab(200, 130, 'short, fluffy feathers', 240, 146, 360, 262, 32) + big(400, 555, 'about as big as a hen', 30), SKY)

# ---- story and flash card
mouse = el(0, 10, 70, 44, '#9a9aa2') + circ(66, 0, 30, '#9a9aa2') + circ(52, -30, 18, '#e8b8b8') + dot(78, -6, 5) + dot(97, 4, 5) + path('M-68,20 Q-130,30 -120,-30', 'none', 6, '#9a7a7a') + line([(-30, 50), (-30, 66)], 7) + line([(30, 50), (30, 66)], 7)
roach = ''.join(line([(x, 20 * sg), (x - 14, 62 * sg)], 5) for x in (-30, 0, 34) for sg in (-1, 1)) + el(0, 0, 80, 32, '#8a4a24') + line([(-76, 0), (50, 0)], 4) + circ(74, 0, 20, '#6b3518') + path('M90,-8 Q130,-40 160,-30 M90,8 Q130,40 160,30', 'none', 4)
b = rect(30, 40, 740, 520, '#fffdf5', 8) + big(400, 104, 'WHO IS IT?', 38) + ''.join(rect(60 + i * 232, 140, 216, 230, '#ffffff', 4) for i in range(3)) + g(mouse, 172, 250, .8) + g(roach, 390, 250, .68) + q(632, 292, 120)
b += ''.join(big(168 + i * 232, 420, a, 30) + big(168 + i * 232, 462, c, 27) + big(168 + i * 232, 498, e, 27) for i, (a, c, e) in enumerate((('mouse', 'fur', '4 legs'), ('cockroach', 'hard case', '6 legs'))))
put('story.2', b + pencil(660, 470, -30), WOOD)
b = rect(0, 0, 800, 600, WALL, 0) + floor(440, '#c9785a') + el(330, 462, 220, 40, '#8f7cc0') + g(cat(), 330, 300, 1.15) + path('M392,308 Q450,330 504,300', 'none', 14, RED) + circ(450, 330, 11, '#ffd34d') + bowl(590, 500, '#a9713c', 1) + bowl(715, 500, '#7db8e0', 1) + big(590, 570, 'food', 30, '#ffffff') + big(715, 570, 'water', 30, '#ffffff')
put('term.9', b)

# ---- Dough Legs
sticks = lambda x, y, k=6, L=110: ''.join(rect(x + i * 20, y, 8, L, '#e3b878', 3) for i in range(k))
coin = lambda x, y, r=42: circ(x, y, r, '#d9a441') + circ(x, y, r * .68, '#c9ccd2') + big(x, y + 12, '10', 32)
lump = lambda x, y, s=1: g(el(0, 0, 110, 70, DOUGH), x, y, s)
b = rect(60, 110, 680, 400, WOOD, 16) + lump(260, 290) + circ(440, 250, 24, DOUGH) + circ(440, 330, 24, DOUGH) + sticks(560, 230, 6, 130) + big(230, 420, 'dough body', 30) + big(440, 420, '2 small bits', 30) + big(640, 420, '6 sticks', 30)
put('flow.e1', b + big(400, 70, 'How many legs does she need?', 36))
b = rect(40, 150, 720, 400, WOOD, 16) + hand(150, 130, 158, 1).replace('translate(150 130)', 'translate(160 320)') + g(el(0, 0, 120, 74, DOUGH) + rect(-5, 60, 10, 90, '#e3b878', 3), 300, 330) + circ(480, 270, 24, DOUGH) + circ(480, 350, 24, DOUGH) + sticks(590, 250, 5, 120) + big(330, 530, 'first leg', 28) + big(480, 430, 'keep aside', 28) + big(654, 430, '5 more legs', 28)
put('setup.e1.0', b + big(400, 90, 'a fat egg, as big as a lime', 32))
b = floor(400) + lump(210, 400, 1) + paper(380, 90, 340, 400, big(550, 150, 'My guess', 34) + ''.join(big(440 + i % 3 * 110, 250 + i // 3 * 100, str(k), 54) for i, k in enumerate((1, 2, 3, 4, 6)))) + q(210, 270, 130) + pencil(690, 470, -40)
put('setup.e1.1', b, WALL)
b = rect(60, 470, 680, 40, WOOD, 8) + g(dough(((0, 0),)), 330, 334, 1.05) + hand(330, 300, 180, 1) + go(200, 200, 200, 130) + big(130, 180, 'let go', 30) + sticks(570, 340, 5, 110) + big(610, 320, 'next legs', 28) + big(400, 560, 'Count: 1, 2, 3, 4, 5', 34)
put('setup.e1.2', b)
b = floor(480) + coin(170, 250, 62) + el(330, 250, 62, 62, DOUGH) + el(470, 250, 62, 62, DOUGH) + big(170, 360, 'coin', 30) + big(400, 360, 'two flat feet, as wide', 30) + big(400, 396, 'as the coin', 30) + rect(645, 170, 12, 240, '#e3b878', 3) + el(651, 412, 62, 16, DOUGH) + big(651, 140, 'push the', 28) + big(651, 462, 'stick in', 28)
put('setup.e1.3', b.replace('>push the<', '>leg<').replace('>stick in<', '>foot<'), WALL)
def grown(): return g(girl(True, '#3c7a8a'), 0, 0, 1.12)
b = rect(0, 0, 800, 510, WALL, 0) + rect(60, 0, 90, 510, '#d9b98a', 0) + floor(510, '#c9785a') + g(girl(False), 290, 330, .9) + g(grown(), 560, 286) + big(105, 260, 'wall', 30) + big(290, 560, 'eyes shut', 30, '#ffffff') + big(560, 560, 'grown-up', 30, '#ffffff')
put('setup.e1.4', b)
put('setup.e1.5', table(['Number|of legs', 'Did she|stand?', 'Did she|wobble?'], [[k, '', ''] for k in '12346'], 90, 40, 620, 500, 30) + pencil(650, 510, -35), WOOD)
# ---- Roll Stopper
strip = lambda x, y: rect(x, y, 240, 80, '#8f7cc0', 3)
b = g(bottle(), 260, 180, .9) + big(260, 270, 'bottle with a bindi', 29) + strip(510, 140) + big(630, 262, 'strip for the fin', 29) + path('M120,360 L350,360 L320,540 L150,540Z', '#4a9ad0') + el(235, 360, 115, 26, WATER) + big(235, 580, 'bucket of water', 29) + circ(630, 430, 62, '#f4ead0') + circ(630, 430, 30, CREAM) + big(630, 540, 'sticky tape', 29)
put('flow.e2', b)
b = bucket(g(bottle(), 420, 316) + path('M264,340 L556,340', 'none', 5, BLUE))
put('setup.e2.0', b + lab(420, 60, 'bindi facing up', 420, 74, 420, 272, 32) + lab(150, 190, 'water inside:', 190, 236, 320, 346, 28) + big(150, 224, 'a quarter full', 28))
b = bucket(g(bottle(), 420, 316)) + finger(470, 256, 180, 1) + go(500, 226, 620, 226)
put('setup.e2.1', b + big(150, 150, 'Brush quickly', 30) + big(150, 186, 'sideways.', 30))
b = bucket(g(bottle(), 470, 316)) + strip(70, 90) + go(70, 190, 310, 190, INK, 4) + go(310, 190, 70, 190, INK, 4) + big(190, 228, '12 cm', 28) + big(366, 140, '4 cm', 28) + q(560, 190, 140)
put('setup.e2.2', b)
b = g(bottle(True), 400, 240, 1.7) + lab(620, 500, 'the strip', 580, 470, 500, 400, 29) + big(620, 536, 'stands straight out', 29) + lab(170, 460, 'tape along', 200, 430, 270, 332, 29) + big(170, 496, 'the edge', 29)
put('setup.e2.3', b)
b = bucket(g(bottle(True), 420, 316)) + finger(470, 256, 180, 1) + go(500, 226, 620, 226) + lab(210, 500, 'fin in the water', 240, 470, 322, 412, 30)
put('setup.e2.4', b)
put('setup.e2.5', table(['Bottle', 'Flick 1', 'Flick 2', 'Flick 3'], [['No fin', '', '', ''], ['With a fin', '', '', '']], 50, 110, 700, 340, 30) + pencil(640, 490, -35), WOOD)
# ---- other steps
card = lambda x, y, f='#ffffff', w=90, h=120: rect(x, y, w, h, f, 8)
b = ''.join(card(70 + i * 110, 110, '#fffdf5') + big(115 + i * 110, 184, str(i + 1), 40) for i in range(6)) + ''.join(card(70 + i * 110, 350, '#fffdf5') + big(115 + i * 110, 424, str(i + 1), 40) for i in range(5)) + big(200, 80, 'your cards', 32) + big(230, 320, "the other player's", 32)
put('setup.g1.2', b + finger(700, 226, -20, .9), '#e6c792')
be1 = el(0, 0, 80, 46, '#8fc98a') + ''.join(line([(x, 40), (x, 90)], 7) for x in (-50, -18, 18, 50)) + circ(86, -26, 28, '#8fc98a') + dot(94, -32, 5) + poly([(-30, -40), (-70, -110), (30, -42)], '#f6d37a')
be2 = el(0, 0, 50, 80, '#e2a05a') + line([(-20, 76), (-20, 110)], 7) + line([(20, 76), (20, 110)], 7) + circ(0, -90, 36, '#e2a05a') + dot(-12, -94, 5) + dot(12, -94, 5) + path('M48,40 Q110,60 110,-20', 'none', 9)
be3 = path('M-90,10 Q-40,-60 0,0 T90,0', 'none', 40, INK) + path('M-90,10 Q-40,-60 0,0 T90,0', 'none', 32, '#8f9ad0') + circ(90, -6, 26, '#8f9ad0') + dot(98, -12, 5) + poly([(-30, -44), (-10, -100), (14, -30)], '#d9622b')
b = ''.join(paper(20 + i * 258, 120, 244, 340) + g(a, 142 + i * 258, 270, .95) + big(142 + i * 258, 430, w, 32) for i, (a, w) in enumerate(((be1, 'Zumbo'), (be2, 'Tikki'), (be3, 'Lalu'))))
put('setup.g2.2', b + big(400, 540, 'Which one is the strangest?', 34), '#e6c792')
b = rect(0, 0, 800, 600, WALL, 0) + g(girl(True, '#e0703a', 'up'), 250, 330, 1.2) + floor(540, '#c9785a') + q(470, 250, 150) + g(ant(), 620, 290, .28) + big(620, 370, 'an ant', 32)
put('setup.a1.1', b)
b = ''.join(rect(i * 200, j * 200, 200, 200, '#efe7d6' if (i + j) % 2 else '#e6dcc4', 0) for i in range(4) for j in range(3)) + el(400, 420, 260, 130, '#ffffff') + el(400, 414, 210, 96, '#f6f6f2') + ''.join(dot(380 + k % 4 * 11, 402 + k // 4 * 10, 5, '#9fb0c0') for k in range(10)) + ''.join(g(ant(), x, y, .13, r) for x, y, r in ((350, 410, 200), (450, 400, 0), (400, 450, 100), (300, 440, 190)))
b += g(rect(-80, -140, 160, 290, '#2a2d3a', 20) + circ(-46, -106, 15, '#8fb8d9'), 400, 170, .95, 90) + hand(520, 176, -90, .9) + big(210, 60, 'Hold the phone close.', 32)
put('setup.a1.2', b)
foot = lambda x, y, m=1: g(path('M-34,80 Q-46,-20 -32,-60 Q0,-84 32,-60 Q46,-10 30,80 Q0,110 -34,80Z', SKIN) + ''.join(circ(-32 + k * 16, -74 - (8 if k in (1, 2) else 0), 10 if k else 14, SKIN) for k in range(5)), x, y, 1).replace('scale(1)', f'scale({m} 1)')
b = fr(20, 60, 330, 480, SKY) + fr(450, 60, 330, 480, GRASS) + foot(130, 260) + foot(240, 260, -1) + big(185, 470, '2', 90, RED) + go(360, 300, 440, 300) + g(ant(), 620, 240, .2) + q(615, 480, 120)
put('setup.a1.3', b)
hairs = lambda x0, x1, y, k: ''.join(path(f'M{x0+(x1-x0)*i/k:.0f},{y} q8,-16 20,-22', 'none', 3) for i in range(k))
b = rect(0, 380, 800, 130, SKIN, 0) + hairs(40, 760, 380, 26) + hairs(60, 740, 430, 20) + g(circ(0, 0, 130, '#eaf4f8') + rect(-14, 128, 28, 130, '#6b4a2a', 8), 430, 240, 1, 50) + '<clipPath id="m"><circle cx="430" cy="240" r="126"/></clipPath><g clip-path="url(#m)">' + rect(290, 260, 300, 200, '#c98a5a', 0) + ''.join(el(x, 268, 13, 6, '#7a4a2a') + path(f'M{x},268 q20,-60 56,-90', 'none', 7) for x in (340, 400, 460, 520)) + '</g>'
put('flow.a2', b + big(400, 560, 'your arm, seen very close', 32))
b = finger(330, 250, 8, 1.5).replace('#e0703a', '#3c7a8a') + g(rect(-44, -60, 88, 280, SKIN, 44) + rect(-30, -50, 60, 84, '#f6d0c0', 24), 320, 250, 1, 0) + finger(440, 260, -70, 1.2) + q(660, 190, 140)
put('setup.a2.2', g(rect(-60, -80, 120, 420, SKIN, 60) + rect(-42, -66, 84, 120, '#f6d0c0', 34), 300, 250) + finger(362, 220, 120, 1.15) + lab(520, 420, 'nail', 480, 404, 322, 282, 34) + q(660, 180, 140))
slip = lambda x, y, s, w=130: rect(x - w / 2, y - 26, w, 52, '#fffdf5', 4) + big(x, y + 10, s, 28)
pl = ''.join(plate(145 + i * 255, 190, 118, 100) + slip(145 + i * 255, 120 - 60, s, 110) for i, s in enumerate(('Pet', 'Farm', 'Wild')))
put('setup.a4.1', pl + slip(120, 400, 'crow') + slip(290, 430, 'cow') + slip(460, 400, 'gecko') + slip(630, 430, 'cat') + big(400, 550, 'Who gives her food?', 36), '#e6c792')
put('setup.a4.2', pl + slip(145, 190, 'cat') + slip(400, 190, 'cow') + slip(655, 190, 'crow') + slip(340, 420, 'street dog', 190) + q(520, 460, 130), '#e6c792')
fp = el(400, 330, 340, 190, '#b9c1cc') + el(400, 322, 290, 150, '#e6eaf0') + g(feather(), 270, 320, .6, -12) + rect(460, 240, 170, 160, '#ffffff', 4) + big(270, 420, 'feather', 30) + big(545, 332, 'paper', 30)
spoon = lambda x, y: g(path('M50,0 L200,0', 'none', 18, INK) + path('M50,0 L200,0', 'none', 11, '#b9c1cc') + el(0, 0, 62, 36, '#b9c1cc') + el(0, 0, 48, 25, '#7db8e0'), x, y)
put('flow.a5', fp + spoon(540, 560).replace('translate(540 560)', 'translate(560 556)') + big(360, 566, 'spoon of water', 30), '#e6c792')
drop = lambda x, y: path(f'M{x},{y-22} Q{x+18},{y+4} {x},{y+14} Q{x-18},{y+4} {x},{y-22}Z', '#7db8e0')
put('setup.a5.1', fp + finger(560, 176, 180, .9) + drop(570, 208) + big(190, 90, '3 drops on each', 34), '#e6c792')
put('setup.a5.2', fp + finger(580, 330, 150, .9).replace('translate(580 330)', 'translate(570 300)') + q(250, 130, 110), '#e6c792')
b = rect(0, 0, 800, 600, WALL, 0) + rect(40, 90, 500, 360, WATER, 8) + rect(42, 400, 496, 48, '#d9b98a', 0) + path('M90,400 Q70,330 96,270 M110,400 Q126,340 104,300', 'none', 9, '#4f9a3c') + g(fish(), 300, 250, .72) + floor(450) + g(girl(True, '#8f7cc0'), 660, 330, 1.05) + big(290, 530, 'How many fins can you find?', 32)
put('setup.a6.0', b)
white = fish('#ffffff', '#ffffff', False)
put('setup.a6.1', paper(90, 60, 620, 440, g(white, 410, 280, 1.15)) + big(400, 560, 'Mark each fin you see moving.', 32) + pencil(640, 440, -140), WOOD)
b = rect(0, 0, 800, 600, WALL, 0) + g(girl(True, '#8f7cc0', 'hold'), 400, 330, 1.25) + paper(300, 286, 200, 140, g(white, 408, 356, .36)) + circ(302, 350, 17, SKIN) + circ(498, 350, 17, SKIN)
put('setup.a6.2', b + floor(576, '#c9785a'))
ears = path('M-130,-110 Q-150,-200 -70,-170Z', '#f0913a') + path('M130,-110 Q150,-200 70,-170Z', '#f0913a')
def tiger(holes, wool):
    b = ears + circ(0, 0, 170, '#f0913a') + el(0, 70, 74, 54, '#ffffff') + poly([(-22, 30), (22, 30), (0, 54)], '#e88a92') + path('M0,54 L0,76 M-36,84 Q-18,98 0,76 Q18,98 36,84', 'none', 5) + ''.join(path(f'M{x},{y} l{a},{c}', 'none', 13) for x, y, a, c in ((0, -160, 0, 50), (-44, -150, 8, 44), (44, -150, -8, 44), (-164, -10, 46, 6), (164, -10, -46, 6), (-160, 36, 44, -4), (160, 36, -44, -4)))
    if wool: b += ''.join(path(f'M{x},{y} q14,-18 24,0 q10,18 22,0', 'none', 8, c) for x, y, c in ((-130, -80, '#d9622b'), (-90, -110, '#f6b25a'), (-140, 70, '#d9622b'), (-100, 110, '#f6b25a'), (60, -90, '#d9622b'), (100, -60, '#f6b25a'), (90, 80, '#d9622b'), (50, 130, '#f6b25a'), (-60, 146, '#d9622b')))
    for x in (-64, 64): b += circ(x, -34, 30, '#3a2a22' if holes else '#fffdf5') + ('' if holes else dashed([(x - 20, -34), (x + 20, -34)], RED, 4))
    return b
cray = lambda x, y, c: rect(x, y, 90, 22, c, 4) + poly([(x + 90, y), (x + 112, y + 11), (x + 90, y + 22)], c)
put('setup.a7.0', g(tiger(False, False), 330, 320, 1.15) + cray(600, 200, '#f0913a') + cray(600, 250, '#2a2d3a') + cray(600, 300, '#e88a92') + lab(600, 90, 'cut here for the eyes', 580, 104, 430, 262, 29), '#e6c792')
put('setup.a7.1', g(tiger(True, True), 320, 310, 1.15) + lab(640, 90, 'bits of wool', 610, 104, 460, 220, 30) + rect(610, 260, 70, 130, '#ffffff', 10) + rect(630, 222, 30, 40, '#e0703a', 6) + big(645, 340, 'glue', 28) + path('M600,500 q30,-50 60,0 t60,0', 'none', 7, '#8a4f22') + big(660, 560, 'string', 30), '#e6c792')
b = rect(0, 0, 800, 600, WALL, 0) + floor(560, '#c9785a') + g(girl(True, '#3c7a8a', 'up'), 400, 336, 1.25) + g(tiger(True, True), 400, 126, .46) + g(girl(True, '#3c7a8a', 'up'), 0, 0, 0)
put('setup.a7.2', b.replace(g(girl(True, '#3c7a8a', 'up'), 0, 0, 0), ''))
def page(a, s, lines): return paper(0, 0, 400, 500, g(a, 200, 130, s) + ''.join(big(24, 300 + i * 54, w, 27, INK, 'start') + line([(230, 304 + i * 54), (376, 304 + i * 54)], 3) for i, w in enumerate(lines)))
L = ['covering', 'legs', 'wings or fins', 'pet, farm, wild']
b = g(''.join(paper(20 + k * 8, 110 + k * 8, 180, 240) for k in range(3)) + dashed([(126, 126), (126, 366)], RED, 4), 0, 0) + big(130, 410, '3 sheets', 29) + big(130, 444, 'fold, then staple', 27) + go(238, 240, 320, 240) + g(page(crow(), .55, L), 350, 50)
put('setup.p1.0', b, '#e6c792')
put('setup.p1.1', g(page(fish(), .6, L), 200, 50) + pencil(660, 480, -40), '#e6c792')
put('setup.p1.2', g(page(girl(), .48, L[:3]), 200, 50) + pencil(660, 480, -40), '#e6c792')
b = rect(80, 180, 640, 300, WOOD, 16) + lump(300, 330, 1.1) + rect(520, 240, 12, 180, '#e3b878', 3) + rect(580, 240, 12, 180, '#e3b878', 3) + big(300, 460, 'dough', 30) + big(556, 460, '2 sticks', 30)
put('setup.c1.0', b + big(400, 120, 'Only two legs!', 38))
b = rect(120, 480, 560, 34, WOOD, 8) + g(dough(((-34, -40), (34, 40))), 400, 282, 1.5) + lab(140, 130, 'the body?', 190, 146, 300, 240, 34, RED) + lab(660, 330, 'the legs?', 590, 336, 470, 390, 34, RED) + lab(160, 420, 'the feet?', 220, 430, 326, 474, 34, RED) + big(400, 570, 'Change one thing, then test again.', 32)
put('setup.c1.1', b)
b = rect(120, 440, 560, 34, WOOD, 8) + hand(400, 290, 180, 1.1) + q(400, 420, 100) + go(560, 320, 560, 220) + big(640, 280, 'let go', 32) + big(400, 550, '1  2  3  4  5  6  7  8  9  10', 42)
put('setup.c1.2', b)
# ---- worksheets
box = lambda x, y, w=190: rect(x, y, w, 54, '#ffffff', 6)
def ask(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 4, f'stroke="{RED}"') + dot(x2, y2, 7, RED)
put('ws.ws-core.2', rect(0, 470, 800, 130, '#c9a46a', 0) + g(bird('#c4733a', '#e8b888', '#e0a13a', '#a85a2a', '#7a3f1a') + path('M70,-96 q6,-34 22,-12 q10,-28 24,2 q18,-16 14,14Z', RED), 195, 343, .85) + g(path('M-120,-10 Q-170,-30 -150,-110', 'none', 22, INK) + path('M-120,-10 Q-170,-30 -150,-110', 'none', 15, '#8f97a3') + ''.join(rect(x, 30, 26, 110, '#8f97a3', 10) for x in (-116, -76, 54, 92)) + el(0, 0, 136, 58, '#8f97a3') + poly([(108, -82), (112, -134), (142, -100)], '#8f97a3') + poly([(156, -100), (190, -128), (190, -78)], '#8f97a3') + circ(148, -52, 50, '#8f97a3') + dot(134, -58, 6) + dot(166, -58, 6) + poly([(144, -44), (158, -44), (151, -35)], '#f08ca0'), 590, 334, 1), SKY)
F = g(fish(), 410, 290, 1.1)
put('ws.ws-core.8', F + box(30, 480) + ask(110, 480, 172, 350) + box(280, 40) + ask(380, 94, 392, 170) + box(560, 500) + ask(620, 500, 462, 330) + box(300, 500) + ask(390, 500, 344, 318))
put('ws.ws-challenge.10', F + box(20, 470, 240) + ask(110, 470, 172, 350) + box(260, 30, 260) + ask(390, 84, 392, 170) + box(520, 490, 250) + ask(620, 490, 462, 330))
pale = bird('#5a5f6e', None, '#2a2d3a', '#3f4452').replace(ORG, '#2a2d3a')
put('ws.ws-stretch.10', g(pale, 400, 260, 1.2) + box(590, 60) + ask(680, 114, 620, 204) + box(30, 60) + ask(150, 114, 360, 262) + box(590, 340) + ask(590, 360, 478, 322) + box(560, 500) + ask(560, 520, 436, 420), SKY)

os.makedirs(OUT, exist_ok=True)
for k, v in pics.items(): open(os.path.join(OUT, k + '.svg'), 'w').write(wrap(v))
print(len(pics))

"""Drawings for How animals learn, L3. python3 app/build/drawings_py/rw_animal_learning_l3.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed
from l5_two_strands import big
RED, BLUE, GRN, YEL, CARD = '#d8402f', '#5b92d6', '#3fa59a', '#f5c542', '#d3a566'
SKIN, SKIN2 = '#b9784b', '#8f5a3a'
out = {}
def put(k, b, bg='#f3e8d2'): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def grp(b, x=0, y=0, sx=1, sy=None, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({sx} {sy or abs(sx)})">{b}</g>'
def room(y=430, f='#e0b66a'): return rect(-10, y, 820, 620 - y, f, 0)
def lines(x, y, ss, size=25, gap=31, a='middle', col=INK): return ''.join(big(x, y + i * gap, s, size, col, a) for i, s in enumerate(ss))
def bubble(x, y, w, h, ss, tx, ty, size=26):
    return poly([(x + w * .4, y + h - 3), (x + w * .4 + 34, y + h - 3), (tx, ty)], '#fff') + rect(x, y, w, h, '#fff', 16) + line([(x + w * .4 + 3, y + h), (x + w * .4 + 31, y + h)], 7, 'stroke="#ffffff"') + lines(x + w / 2, y + h / 2 + 9 - (len(ss) - 1) * 16, ss, size, 32)
def arrow(x1, y1, x2, y2):
    n = math.hypot(x2 - x1, y2 - y1); c, k = (x2 - x1) / n, (y2 - y1) / n; bx, by = x2 - 20 * c, y2 - 20 * k
    return line([(x1, y1), (bx, by)], 5) + poly([(x2, y2), (bx - 11 * k, by + 11 * c), (bx + 11 * k, by - 11 * c)], INK)
def limb(pts, f, w):
    return line(pts, w + 7) + line(pts, w, f'stroke="{f}"')
def person(x, y, s=1, shirt=BLUE, lh=None, rh=None, hair='short', skin=SKIN, legs=True):
    """Feet at x, y; lh and rh are where the hands are, in the picture."""
    P = lambda a, b: (x + a * s, y + b * s)
    b = ''
    if hair == 'long': b += rect(x - 36 * s, y - 232 * s, 72 * s, 82 * s, '#2b2238', 28 * s)
    if legs: b += limb([P(-17, -80), P(-17, -8)], '#5b4a86', 20 * s) + limb([P(17, -80), P(17, -8)], '#5b4a86', 20 * s)
    b += rect(x - 36 * s, y - 180 * s, 72 * s, 108 * s, shirt, 20 * s)
    b += circ(x, y - 214 * s, 33 * s, skin)
    b += path(f'M{x-33*s},{y-216*s} A{33*s},{33*s} 0 0 1 {x+33*s},{y-216*s} Q{x},{y-240*s} {x-33*s},{y-216*s} Z', '#2b2238')
    if hair == 'bun': b += circ(x, y - 252 * s, 13 * s, '#2b2238')
    b += dot(x - 12 * s, y - 208 * s, 3.6 * s) + dot(x + 12 * s, y - 208 * s, 3.6 * s) + path(f'M{x-9*s},{y-196*s} Q{x},{y-189*s} {x+9*s},{y-196*s}', w=3)
    for k, h in ((-1, lh), (1, rh)):
        sx, sy = P(k * 34, -162); h = h or P(k * 46, -84)
        ex, ey = (sx + h[0]) / 2 + k * 7 * s, (sy + h[1]) / 2 + 9 * s
        b += limb([(sx, sy), (ex, ey), h], shirt, 15 * s) + circ(*h, 10 * s, skin)
    return b
DOG = '#c98a4b'
def head(x, y, up=0):
    return grp(el(0, 0, 34, 28, DOG) + el(30, 9, 22, 15, '#e6b781') + dot(48, 4, 6) + el(-14, -14, 11, 24, '#8a5a30', 22) + dot(9, -6, 4.5), x, y, 1, rot=-up)
def dog(x, y, pose='stand', s=1, up=0):
    """Paws at x, y; looks right (s below 0: left)."""
    if pose == 'stand':
        b = path('M-72,-88 Q-118,-118 -104,-150', w=16) + path('M-72,-88 Q-118,-118 -104,-150', w=9, col=DOG)
        b += ''.join(limb([(a, -62), (a, -6)], '#b0763c' if i % 2 else DOG, 13) for i, a in enumerate((-46, -62, 44, 58)))
        b += el(0, -84, 78, 32, DOG) + limb([(56, -96), (82, -122)], DOG, 24) + head(92, -138, up)
    elif pose == 'sit':
        b = path('M-50,-14 Q-98,-10 -100,-44', w=16) + path('M-50,-14 Q-98,-10 -100,-44', w=9, col=DOG)
        b += el(-8, -66, 40, 66, DOG, 22) + el(-30, -28, 36, 27, DOG) + limb([(26, -74), (32, -6)], DOG, 14) + limb([(14, -98), (28, -130)], DOG, 24) + head(36, -148, up)
    else:
        b = path('M-80,-16 Q-122,-10 -128,-30', w=16) + path('M-80,-16 Q-122,-10 -128,-30', w=9, col=DOG)
        b += el(-6, -30, 82, 28, DOG) + limb([(40, -10), (104, -8)], DOG, 13) + head(86, -38)
    return grp(b, x, y, s)
def crow(x, y, s=1, opened=False, rot=0):
    b = poly([(-58, -34), (-112, -12), (-108, -30), (-64, -52)], '#2b2b38') + line([(-4, -14), (-6, 12)], 5) + line([(12, -14), (14, 12)], 5)
    b += el(-10, -42, 58, 29, '#2b2b38', -14) + circ(44, -74, 24, '#3a3a4a')
    b += (poly([(62, -84), (106, -92), (66, -74)], '#555') + poly([(62, -72), (98, -60), (62, -64)], '#555')) if opened else poly([(62, -84), (108, -68), (62, -64)], '#555')
    return grp(b + dot(50, -79, 5, '#fff') + dot(51, -79, 2.6), x, y, s, rot=rot)
def turtle(x, y, s=1):
    return grp(el(40, -8, 30, 9, '#6d7f63', 24) + el(-38, -6, 22, 8, '#6d7f63', -20) + circ(60, -26, 15, '#7f9473') + dot(66, -30, 3) + path('M-50,-10 Q-44,-54 4,-54 Q48,-52 50,-10 Z', '#55664d') + path('M-22,-48 L-16,-12 M8,-53 L10,-12 M-46,-30 L46,-30', w=2.5), x, y, s)
def biscuit(x, y): return rect(x - 15, y - 9, 30, 18, '#e2ad5c', 5)
def sweet(x, y, s=1): return grp(poly([(-16, 0), (-32, -11), (-32, 11)], '#f4a3b5') + poly([(16, 0), (32, -11), (32, 11)], '#f4a3b5') + el(0, 0, 19, 13, RED), x, y, s)
def spoon(x, y, rot=0, s=1): return grp(rect(-4, -4, 8, 100, '#c9cfd8', 4) + el(0, -24, 16, 24, '#dfe4ea'), x, y, s, rot=rot)
def clear(x, y, w=190, h=110, lid='shut'):
    b = rect(x, y, w, h, '#dcecf2', 6) + sweet(x + w / 2, y + h - 18, .9)
    return b + (rect(x - 8, y - 14, w + 16, 16, '#a9d3df', 5) if lid == 'shut' else grp(rect(0, -8, w + 16, 16, '#a9d3df', 5), x - 2, y - 14, 1, rot=-38))
def carton(x, y, w=190, h=120, side=True):
    d = 46
    b = poly([(x, y), (x + d, y - d), (x + w + d, y - d), (x + w, y)], '#e3bd84') + poly([(x + w, y), (x + w + d, y - d), (x + w + d, y + h - d), (x + w, y + h)], '#b98a4d') + rect(x, y, w, h, CARD, 0)
    if side:
        b += rect(x + w * .3, y + h * .22, w * .4, h * .62, '#dcb47a', 2) + circ(x + w * .5, y + h * .36, 6, BLUE)
        b += poly([(x + 52, y - 12), (x + 72, y - 34), (x + w - 2, y - 34), (x + w - 22, y - 12)], '#eccb98') + circ(x + w / 2 + 24, y - 20, 6, BLUE)
    return b
def note(x, y, w, h): return rect(x, y, w, h, '#fffdf5', 6)
def pencil(x, y, rot=35, s=1): return grp(rect(-8, -80, 16, 70, YEL, 2) + poly([(-8, -10), (8, -10), (0, 12)], '#f0d7ac') + rect(-8, -94, 16, 15, '#f29bb0', 3), x, y, s, rot=rot)
def grid(x, y, ws, hs):
    b = note(x, y, sum(ws), sum(hs)); a = x
    for w in ws[:-1]: a += w; b += line([(a, y), (a, y + sum(hs))], 3)
    a = y
    for h in hs[:-1]: a += h; b += line([(x, a), (x + sum(ws), a)], 3)
    return b
def boxes(x, y, n=5, w=62): return ''.join(rect(x + i * (w + 8), y, w, w, '#fffdf5', 6) for i in range(n))
def bottle(x, y, s=1):
    b = path('M-22,-232 L-22,-186 Q-58,-166 -58,-130 L-58,0 L58,0 L58,-130 Q58,-166 22,-186 L22,-232 Z', '#dcecf2') + el(0, -232, 22, 6, '#eef7fa')
    b += ''.join(el(-43 + (i % 5) * 21 + (i // 5 % 2) * 4, -11 - (i // 5) * 16, 11, 7, '#fffaf0') for i in range(20))
    return grp(b, x, y, s)
def plate(x, y, f, rice): return el(x, y, 92, 32, f) + el(x, y, 68, 21, f) + (''.join(el(x + a, y + b, 8, 5, '#fffdf5') for a, b in ((-30, 0), (-12, -7), (8, 4), (24, -5), (-16, 7), (38, 3), (2, -3))) if rice else '')
def tick(x, y): return line([(x - 14, y), (x - 4, y + 13), (x + 17, y - 15)], 7, 'stroke="#2e8b57"')
def cross(x, y): return line([(x - 13, y - 13), (x + 13, y + 13)], 7, 'stroke="#d8402f"') + line([(x - 13, y + 13), (x + 13, y - 13)], 7, 'stroke="#d8402f"')
def q(x, y, s=70): return big(x, y, '?', s, RED)
def cols(*xs): return ''.join(line([(x, 0), (x, 600)], 4) for x in xs)
def mound(x, y, s=1): return grp(path('M-150,0 Q-120,-120 -76,-200 Q-50,-290 -8,-280 Q34,-292 52,-210 Q110,-130 140,0 Z', '#b5643c'), x, y, s)
def chimp(x, y, s=1, hand=(0, 0)):
    """Sitting; hand is where the right hand is, in the picture."""
    F, K = '#c79a78', '#33303d'
    b = el(x, y - 66 * s, 50 * s, 64 * s, K) + el(x - 26 * s, y - 16 * s, 42 * s, 17 * s, K) + el(x + 34 * s, y - 16 * s, 42 * s, 17 * s, K)
    b += circ(x - 36 * s, y - 158 * s, 14 * s, F) + circ(x + 40 * s, y - 158 * s, 14 * s, F) + circ(x + 2 * s, y - 158 * s, 37 * s, K) + el(x + 4 * s, y - 150 * s, 26 * s, 25 * s, F)
    b += dot(x - 5 * s, y - 162 * s, 4 * s) + dot(x + 15 * s, y - 162 * s, 4 * s) + path(f'M{x-7*s},{y-138*s} Q{x+5*s},{y-131*s} {x+17*s},{y-138*s}', w=3)
    return b + limb([(x + 36 * s, y - 104 * s), ((x + 36 * s + hand[0]) / 2, (y - 104 * s + hand[1]) / 2 + 22 * s), hand], K, 17 * s) + circ(*hand, 11 * s, F)

# opening picture
b = rect(0, 0, 266, 600, '#26315c', 0) + rect(0, 300, 266, 70, '#3f6ea8', 0) + rect(0, 262, 266, 38, '#7288bd', 0) + rect(0, 370, 266, 230, '#d9bd84', 0) + turtle(120, 480, 1.25)
b += rect(266, 0, 268, 600, '#f3e8d2', 0) + rect(266, 480, 268, 120, '#e0b66a', 0) + person(470, 520, 1.2, GRN, lh=(408, 310), hair='long') + bubble(290, 60, 150, 70, ["'Sit!'"], 430, 250, 32) + dog(340, 530, 'sit', .95, 8)
b += rect(534, 0, 266, 600, '#cfe3c0', 0) + rect(534, 480, 266, 120, '#a9844f', 0) + mound(720, 530, .72) + chimp(600, 560, 1, (668, 352)) + line([(640, 320), (716, 392)], 6, 'stroke="#6f9a3a"')
put('hook', b + cols(266, 534))
# 0 the beach
b = rect(0, 0, 800, 600, '#1f2a55', 0) + '<defs><linearGradient id="k" x1="0" x2="1"><stop offset="0" stop-color="#1f2a55"/><stop offset="1" stop-color="#9fb6e0"/></linearGradient></defs><rect x="250" y="160" width="550" height="200" fill="url(#k)"/>'
b += rect(540, 356, 270, 250, '#3f6ea8', 0) + path('M-10,350 L340,350 Q480,360 600,470 L640,610 L-10,610 Z', '#cdb27c')
b += ''.join(rect(x - 8, 250, 16, 104, '#3a2d33', 3) + el(x, 220, 60, 62, '#1d3a33') for x in (50, 150, 236)) + turtle(360, 440, .9)
b += line([(440, 420), (530, 420)], 7, 'stroke="#f5c542"') + poly([(528, 406), (556, 420), (528, 434)], YEL)
b += lines(140, 560, ['dark land']) + big(300, 500, 'baby turtle', 25) + lines(620, 120, ['brighter sky', 'low over the sea'], col='#ffffff') + big(715, 560, 'the sea', 25, '#ffffff')
put('expl.0.0', b)
def van(x, y): return rect(x, y - 130, 200, 110, '#fff', 12) + rect(x + 10, y - 116, 50, 44, '#bfe0f2', 6) + lines(x + 130, y - 62, ['MILK'], 30) + circ(x + 46, y - 18, 22, '#444') + circ(x + 156, y - 18, 22, '#444')
b = rect(0, 0, 800, 600, '#d5e9f3', 0) + rect(0, 200, 800, 100, '#cfd0b4', 0) + rect(0, 500, 800, 100, '#cfd0b4', 0)
b += lines(20, 40, ['The first day'], 30, a='start') + van(560, 250) + dog(190, 272, 'lie') + lines(20, 342, ['Some days later'], 30, a='start') + van(560, 550) + dog(350, 576) + line([(506, 420), (506, 520)], 8) + line([(530, 420), (530, 530)], 8) + big(518, 404, 'gate', 25)
b += line([(506, 120), (506, 220)], 8) + line([(530, 120), (530, 230)], 8) + big(518, 108, 'gate', 25) + line([(0, 300), (800, 300)], 4)
put('expl.1.0', b)
b = cols(266, 534)
for i, t in enumerate(("1. 'Sit.'", '2. She sits.', '3. Biscuit!')): b += big(133 + 267 * i, 60, t, 32)
b = room(470) + b + dog(100, 530, 'stand', .9, 24) + person(-40, 0) + limb([(266, 250), (228, 320)], BLUE, 20) + circ(222, 330, 14, SKIN) + biscuit(208, 350)
b += dog(390, 530, 'sit', 1, 22) + limb([(534, 230), (486, 290)], BLUE, 20) + circ(480, 300, 14, SKIN) + biscuit(464, 318)
b += dog(640, 530, 'sit', 1, 4) + limb([(800, 250), (752, 366)], BLUE, 20) + circ(746, 378, 14, SKIN) + biscuit(722, 386)
put('expl.3.0', b)
def bag(x, y, torn=False):
    b = path('M-60,0 Q-84,-70 -14,-104 L14,-104 Q84,-70 60,0 Z', '#f4f1f6') + path('M-14,-104 L-30,-136 L0,-116 L30,-136 L14,-104 Z', '#f4f1f6')
    return grp(b + (poly([(34, 2), (68, -36), (78, 2)], '#3a3a4a') + el(86, -2, 14, 8, '#e2ad5c') if torn else ''), x, y)
b = room(440, '#bdb7a8') + cols(266, 534)
for i, (t, u) in enumerate((('pulls the knot', 'stays tied'), ('pecks the side', 'slides away'), ('stands on it, pecks', 'it tears!'))): b += big(133 + 267 * i, 60, t, 25) + big(133 + 267 * i, 545, u, 27, GRN if i == 2 else RED)
b += bag(196, 480) + crow(74, 418, .62, rot=-8) + bag(460, 480) + crow(338, 482, .68) + line([(470, 500), (515, 500)], 5) + poly([(512, 490), (530, 500), (512, 510)], INK) + bag(650, 480, True) + crow(644, 376, .8, rot=52)
put('expl.4.0', b)
b = rect(0, 480, 800, 120, '#a9844f', 0) + path('M120,500 Q190,260 260,160 Q330,60 410,90 Q500,70 540,200 Q620,340 660,500 Z', '#b5643c') + path('M350,92 L366,230 Q372,330 330,400 L400,470 Q440,400 420,300 L388,88 Z', '#5a2f22')
b += line([(366, 20), (380, 230), (384, 420)], 8, 'stroke="#8ab648"')
for x, y, k in ((382, 260, 1), (383, 310, -1), (384, 360, 1), (384, 402, -1)): b += grp(el(24, 0, 13, 7, '#f4e6c8') + circ(8, 0, 6, '#d98a3a') + line([(20, 6), (18, 13)], 2.5) + line([(28, 6), (30, 13)], 2.5), x + k * 3, y, k, 1)
b += circ(364, 20, 17, '#c79a78') + limb([(200, 0), (346, 16)], '#33303d', 20) + big(590, 60, 'grass stem', 27) + line([(510, 52), (382, 62)], 3) + big(690, 250, 'termites', 27) + line([(624, 248), (424, 262)], 3, 'stroke="#ffffff"') + line([(624, 248), (424, 262)], 3)
b += lines(80, 250, ['mound of', 'hard mud'], 27) + line([(150, 264), (226, 290)], 3) + big(90, 400, 'tunnel', 27) + line([(138, 394), (350, 394)], 3)
put('expl.5.0', b)
bx = lambda x, y: rect(x, y, 110, 90, '#f2a03d', 6)
b = room(470) + cols(400) + person(70, 540, 1.3, '#b65c9c', lh=(30, 440), rh=(150, 396), hair='long') + bx(132, 400) + dog(322, 556, 'sit', -.66) + bx(620, 420) + dog(505, 530, 'stand', .8) + big(200, 50, '1. She touches the box.', 27) + big(600, 50, "2. 'Do it!' The dog does.", 27)
put('expl.6.0', b)
b = rect(0, 480, 800, 120, '#9db37c', 0) + rect(250, 70, 34, 420, '#7a5636', 4) + el(250, 70, 230, 76, '#5b9150') + line([(270, 250), (470, 220)], 16, 'stroke="#7a5636"') + line([(262, 360), (110, 330)], 16, 'stroke="#7a5636"')
b += crow(190, 330, .8, True) + crow(372, 222, .8, True) + crow(440, 510, .85, True) + person(640, 560, 1.5, '#64748b') + el(640, 240, 52, 60, '#a8a497') + poly([(628, 236), (652, 236), (640, 276)], '#8c887c') + circ(620, 226, 9, '#fff') + circ(660, 226, 9, '#fff') + dot(620, 226, 4) + dot(660, 226, 4) + line([(618, 284), (662, 284)], 5) + line([(604, 208), (630, 216)], 6) + line([(676, 208), (650, 216)], 6)
b += big(640, 150, 'rubber mask', 26) + big(440, 314, 'caught once', 26, RED) + big(112, 404, 'never caught', 26) + big(420, 560, 'never caught', 26)
put('expl.7.0', b)
def mango(x, y): return line([(x, y - 46), (x, y - 20)], 4) + el(x, y, 19, 25, '#f3ae2f', 12)
b = rect(0, 500, 800, 100, '#a9c97f', 0) + rect(-10, 70, 820, 24, '#7a5636', 6) + ''.join(el(x, 62, 72, 42, '#5b9150') for x in range(30, 830, 92)) + mango(300, 140) + mango(566, 140) + mango(420, 140) + cols()
b += person(190, 550, 1.15, '#ef8c3a', rh=(256, 300), lh=(236, 340), hair='long') + line([(226, 380), (300, 172)], 9, 'stroke="#8a5a30"') + path('M300,172 Q310,150 322,164', w=8, col='#8a5a30')
b += rect(528, 440, 124, 16, '#c98a4b', 4) + limb([(542, 462), (532, 540)], '#c98a4b', 10) + limb([(638, 462), (648, 540)], '#c98a4b', 10) + person(590, 438, 1.05, '#b65c9c', lh=(566, 172), hair='long')
b += lines(190, 584, ['long stick'], 27) + lines(590, 584, ['stool'], 27)
put('expl.8.0', b)
def pbox(x, y, s=1, lab=True):
    b = rect(0, 0, 300, 300, '#dcecf2', 6) + rect(120, -5, 60, 10, '#f3e8d2', 0) + rect(0, 140, 300, 14, '#7f97a5', 0) + sweet(200, 268, 1.2) + rect(-8, 190, 16, 96, '#ef8c3a', 3)
    return grp(b, x, y, s)
b = pbox(250, 190) + line([(400, 40), (400, 300)], 13, 'stroke="#8a5a30"') + big(516, 70, 'stick', 27) + line([(470, 62), (412, 76)], 3) + lines(660, 120, ['hole on top'], 27) + line([(576, 122), (436, 184)], 3) + lines(660, 240, ['empty space'], 27) + line([(570, 236), (480, 250)], 3) + lines(660, 350, ['shelf that', 'closes it off'], 27) + line([(582, 350), (552, 340)], 3) + big(660, 470, 'reward', 27) + line([(606, 462), (490, 460)], 3) + lines(120, 420, ['small door', 'at the front'], 27) + line([(200, 424), (238, 424)], 3)
put('expl.9.0', b)
b = line([(0, 300), (800, 300)], 4) + lines(20, 50, ['Most chimpanzees'], 32, a='start') + lines(20, 350, ['Most children'], 32, a='start')
b += pbox(170, 110, .55) + limb([(20, 246), (132, 240)], '#33303d', 18) + circ(142, 238, 13, '#c79a78') + big(560, 190, 'only open the door', 30)
b += pbox(170, 420, .55) + line([(252, 360), (252, 480)], 10, 'stroke="#8a5a30"') + limb([(390, 352), (270, 368)], '#ef8c3a', 18) + circ(258, 370, 13, SKIN) + lines(580, 440, ['poke the hole,', 'and then open', 'the door'], 30, 40)
put('expl.9.1', b)
b = rect(0, 470, 800, 130, '#b9c3c9', 0) + path('M330,480 L350,560 L720,560 L740,480 Z', '#dfe6ea') + grp(path('M-130,-90 L-110,80 L110,80 L130,-90 Z', '#8d98a3') + el(0, -90, 130, 32, '#a9b4be') + ''.join(rect(a, c, 46, 24, '#fff3d6', 8) for a, c in ((-90, -104), (-36, -96), (20, -102), (-62, -84), (4, -78))), 330, 270, 1, rot=48)
b += path('M424,262 Q500,300 506,500 L560,500 Q556,270 440,238 Z', '#a9d8ea') + limb([(80, 440), (246, 346)], GRN, 26) + circ(262, 336, 19, SKIN) + limb([(90, 90), (250, 172)], GRN, 26) + circ(264, 178, 19, SKIN) + big(560, 90, 'boiled tapioca', 29) + line([(470, 100), (402, 190)], 3) + lines(690, 320, ['hot water,', 'thrown away'], 29) + line([(590, 330), (552, 350)], 3) + big(535, 530, 'sink', 27)
put('expl.10.0', b)
b = big(400, 70, 'Does Sheru come? (made-up results)', 30) + grid(50, 110, [260, 110, 110, 110, 110], [80, 130, 130]) + big(180, 160, 'what you do', 27) + ''.join(big(365 + 110 * i, 160, f'try {i+1}', 26) for i in range(4)) + lines(180, 248, ['only ring', 'the bell'], 28) + lines(180, 378, ['only show', 'the bowl'], 28)
b += ''.join((tick if v else cross)(365 + 110 * i, 255) for i, v in enumerate((1, 1, 0, 1))) + ''.join((tick if v else cross)(365 + 110 * i, 385) for i, v in enumerate((0, 0, 1, 0))) + tick(230, 520) + big(258, 530, 'he came', 27, a='start') + cross(460, 520) + big(488, 530, "he didn't come", 27, a='start')
put('expl.11.0', b)
def mk(x, y, t, f='#c9a07a', r=34): return circ(x - r * .9, y, r * .3, '#e59a86') + circ(x + r * .9, y, r * .3, '#e59a86') + circ(x, y, r, f) + el(x, y + 4, r * .66, r * .68, '#e59a86') + dot(x - 8, y - 2, 4) + dot(x + 8, y - 2, 4) + big(x, y + r + 30, t, 25)
b = arrow(346, 262, 272, 212) + arrow(454, 262, 528, 212) + arrow(400, 346, 400, 438) + arrow(184, 156, 126, 118) + arrow(612, 156, 666, 118) + arrow(446, 480, 560, 480)
b += mk(400, 290, '', YEL, 46) + big(520, 300, 'Imo', 34) + mk(226, 186, '') + big(178, 200, 'playmate', 25, a='end') + mk(574, 186, '') + big(622, 200, 'playmate', 25, a='start') + mk(400, 480, "Imo's mother") + mk(80, 90, '') + big(86, 40, 'her mother', 25) + mk(712, 90, '') + big(706, 40, 'her mother', 25) + mk(606, 480, 'a baby') + el(290, 340, 30, 17, '#a8506e', -20) + big(290, 394, 'potato', 25)
put('expl.12.0', b)
def slide(x, k): return rect(x, 190, 300, 220, CARD, 8) + rect(x + 90, 230, 120, 120, '#3a2d33', 4) + el(x + 150, 320, 34, 14, '#d99a3c') + el(x + 138, 306, 14, 8, '#e2ad5c') + rect(x + (6 if k < 0 else 174), 222, 120, 136, '#8fc0e0', 4) + line([(x + 150 - 20 * k, 450), (x + 150 + 50 * k, 450)], 7) + poly([(x + 150 + 48 * k, 436), (x + 150 + 76 * k, 450), (x + 150 + 48 * k, 464)], INK)
b = slide(60, -1) + slide(440, 1) + big(210, 130, 'pushed left', 30) + big(590, 130, 'pushed right', 30) + big(400, 530, 'the same food behind the same door', 29)
put('expl.13.0', b)
b = rect(0, 490, 800, 110, '#7d9160', 0) + el(360, 480, 230, 52, '#9a9a98') + circ(360, 412, 30, '#8a5a30') + limb([(40, 60), (270, 200)], '#33303d', 44) + el(360, 250, 92, 64, '#b3b1ac') + el(292, 214, 34, 26, '#4a3c3a', 30) + ''.join(el(320 + 34 * i, 198 + 4 * i, 14, 26, '#4a3c3a', -8) for i in range(3)) + arrow(480, 260, 480, 370)
b += lines(620, 190, ['the stone', 'that hits'], 28) + line([(556, 196), (452, 232)], 3) + big(620, 416, 'the nut', 28) + line([(566, 408), (394, 412)], 3) + lines(700, 480, ['flat stone'], 28) + line([(630, 476), (584, 478)], 3)
put('expl.14.0', b)
def wheel(x, y, r, n, f='none', w=5): 
    return circ(x, y, r, f) + ''.join(line([(x, y), (x + r * math.cos(6.2832 * i / n), y + r * math.sin(6.2832 * i / n))], w) for i in range(n)) + circ(x, y, r * .14, INK)
b = circ(130, 300, 92, '#b98a4d') + line([(90, 218), (90, 382)], 4) + line([(170, 218), (170, 382)], 4) + circ(130, 300, 14, INK) + circ(370, 300, 92, '#b98a4d') + wheel(370, 300, 74, 10, '#f3e8d2', 8) + arrow(228, 300, 272, 300) + arrow(468, 300, 516, 300)
b += wheel(582, 340, 58, 14, 'none', 2) + wheel(734, 340, 58, 14, 'none', 2) + line([(582, 340), (614, 262), (704, 262), (650, 340), (582, 340)], 8, 'stroke="#d8402f"') + line([(614, 262), (650, 340)], 8, 'stroke="#d8402f"') + line([(734, 340), (700, 240), (724, 228)], 8) + line([(614, 262), (606, 236)], 7) + line([(588, 234), (626, 234)], 11)
b += lines(130, 460, ['wooden wheel'], 27) + lines(370, 460, ['lighter wheel,', 'with spokes'], 27) + lines(656, 460, ['cycle'], 27)
put('expl.15.0', b)
b = room(470, '#d9c39a') + crow(150, 470, 1.2) + line([(276, 386), (336, 430)], 8, 'stroke="#8a5a30"') + big(300, 340, 'short stick', 26)
b += rect(400, 120, 340, 110, '#fffdf5', 6) + line([(450, 180), (700, 180)], 9, 'stroke="#8a5a30"') + ''.join(line([(x, 120), (x, 230)], 5) for x in (400, 428)) + big(570, 100, 'long stick behind bars', 26) + circ(364, 176, 24, YEL) + big(364, 186, '1', 28)
b += rect(400, 360, 340, 110, '#dcecf2', 6) + el(706, 440, 24, 14, '#c0504a') + big(600, 340, 'meat, deep inside', 26) + circ(364, 436, 24, YEL) + big(364, 446, '2', 28)
put('expl.16.0', b)

# The Useless Step Test
b = cols(266, 534) + ''.join(big(133 + 267 * i, 70, t, 29) for i, t in enumerate(('tap twice', 'turn it once', 'lift the lid')))
b += clear(38, 330) + spoon(150, 290, 200) + line([(104, 296), (92, 278)], 5) + line([(190, 300), (206, 284)], 5) + clear(305, 330) + path('M320,490 Q400,540 476,486', w=6) + poly([(468, 474), (494, 472), (484, 498)], INK) + clear(572, 330, lid='up')
put('setup.e1.0', b)
b = note(60, 40, 680, 520) + big(90, 96, 'My guess:', 30, a='start') + line([(240, 100), (700, 100)], 3) + grid(90, 140, [140, 120, 120, 120, 120], [70, 75, 75, 75, 75]) + ''.join(big(x, 184, t, 25) for x, t in ((160, 'name'), (290, 'tapped'), (410, 'turned'), (530, 'opened'), (650, 'why'))) + pencil(700, 530)
put('setup.e1.1', b)
tbl = rect(200, 430, 400, 22, '#c98a4b', 4) + rect(220, 452, 18, 130, '#c98a4b', 2) + rect(562, 452, 18, 130, '#c98a4b', 2)
b = person(110, 560, 1.35, '#ef8c3a') + person(690, 560, 1.6, BLUE, hair='bun', skin=SKIN2) + tbl + clear(310, 320, 170, 100) + spoon(536, 412, 90, .7) + bubble(170, 40, 330, 110, ["'Now you get", "the prize out.'"], 130, 220, 29)
put('setup.e1.2', b)
b = rect(540, 0, 24, 600, '#b98a4d', 0) + person(70, 560, 1.05, '#ef8c3a') + rect(150, 430, 250, 20, '#c98a4b', 4) + rect(164, 450, 16, 120, '#c98a4b', 2) + rect(370, 450, 16, 120, '#c98a4b', 2) + clear(196, 340, 140, 80) + spoon(376, 418, 90, .5) + person(470, 560, 1.15, GRN, hair='long') + person(630, 560, 1.15, BLUE, skin=SKIN2) + person(730, 560, .95, '#b65c9c', hair='long') + big(270, 70, 'one person here', 29) + lines(680, 60, ['the others', 'wait here'], 29, 36)
put('setup.e1.3', b)
b = person(160, 560, 1.35, '#ef8c3a', lh=(130, 420), rh=(206, 420)) + note(128, 388, 90, 66) + person(620, 560, 1.6, BLUE, hair='bun', skin=SKIN2) + bubble(200, 50, 360, 110, ["'Why did you tap?'", "or 'Why didn't you?'"], 190, 230, 29)
put('setup.e1.4', b)
blank = lambda x, y: rect(x, y, 90, 80, '#fff', 8)
b = note(80, 90, 640, 420) + blank(130, 150) + big(300, 202, 'out of', 32) + blank(370, 150) + big(480, 202, 'tapped', 32, a='start') + blank(130, 330) + big(300, 382, 'out of', 32) + blank(370, 330) + big(480, 382, 'turned it', 32, a='start') + pencil(670, 500)
put('setup.e1.5', b)
# Pass It On
b = room(430) + carton(170, 290, 260, 190) + big(560, 190, 'top door', 28) + line([(498, 186), (360, 262)], 3) + big(92, 560, 'side door', 28) + line([(130, 532), (246, 440)], 3) + poly([(580, 430), (720, 430), (740, 500), (600, 500)], '#fffdf5') + line([(590, 465), (730, 465)], 3) + big(660, 540, 'your secret slip', 28)
put('setup.e2.0', b)
def row(qs): return person(110, 470, 1.1, '#ef8c3a') + person(330, 470, 1.25, BLUE, skin=SKIN2) + person(540, 470, 1.2, GRN, hair='long') + person(725, 470, 1.15, '#b65c9c', hair='bun') + arrow(180, 300, 258, 300) + arrow(402, 300, 468, 300) + arrow(608, 300, 656, 300) + ''.join(big(x, 520, t, 27) for x, t in ((110, 'you'), (330, 'person 1'), (540, 'person 2'), (725, 'person 3'))) + qs
put('setup.e2.1', row(q(725, 150, 80) + lines(390, 80, ['Which door will the last person use?'], 30)))
tb = lambda x: rect(x, 440, 330, 20, '#c98a4b', 4) + rect(x + 20, 460, 16, 110, '#c98a4b', 2) + rect(x + 294, 460, 16, 110, '#c98a4b', 2)
b = person(110, 560, 1.3, '#ef8c3a') + person(680, 560, 1.5, BLUE, skin=SKIN2) + tb(235) + carton(290, 330, 170, 108) + big(110, 200, 'you', 29) + big(680, 120, 'person 1', 29)
put('setup.e2.2', b)
b = person(84, 560, 1.1, '#ef8c3a', lh=(66, 440), rh=(118, 446)) + note(52, 416, 78, 56) + person(290, 560, 1.4, BLUE, skin=SKIN2, rh=(396, 400)) + tb(366).replace('width="330"', 'width="290"').replace(f'x="{366+294}"', 'x="620"') + carton(430, 330, 160, 108) + person(715, 560, 1.35, GRN, hair='long') + big(84, 250, 'you', 27) + big(290, 190, 'person 1', 27) + big(715, 200, 'person 2', 27)
put('setup.e2.3', b)
b = person(560, 560, 1.45, '#8a6fc0', hair='short') + tb(140) + carton(200, 330, 170, 108) + q(290, 220, 90) + lines(400, 60, ["Nobody has shown this person anything."], 30)
put('setup.e2.4', b)
b = poly([(60, 200), (330, 170), (350, 330), (80, 360)], '#fffdf5') + line([(195, 185), (215, 345)], 3) + big(200, 420, 'your slip', 29) + grid(420, 120, [170, 170], [70, 80, 80, 80]) + big(505, 166, 'person', 27) + big(675, 166, 'door', 27) + ''.join(big(505, 240 + 80 * i, str(i + 1), 30) for i in range(3)) + q(675, 400, 60) + big(590, 490, 'your list', 29)
put('setup.e2.5', b)
# Who Taught You That?
H = (['born', 'knowing'], ['from what', 'happened', 'before'], ['by', 'watching', 'others'], ['by being', 'told'])
def four(x, y, w, h, hh=100): return grid(x, y, [w] * 4, [hh, h]) + ''.join(lines(x + w * (i + .5), y + hh / 2 + 8 - 14 * (len(t) - 1), t, 23, 28) for i, t in enumerate(H))
b = four(20, 40, 138, 440) + note(600, 40, 180, 540) + ''.join(big(616, 96 + 62 * i, f'{i+1}.', 27, a='start') + line([(648, 98 + 62 * i), (764, 98 + 62 * i)], 3) for i in range(8)) + pencil(560, 570)
put('setup.a1.0', b)
b = four(60, 260, 170, 200) + ''.join(rect(x, 50, 210, 60, YEL, 10) + big(x + 105, 90, t, 27) for x, t in ((40, 'whistle'), (295, 'ride a cycle'), (550, 'cry'))) + q(400, 210, 80)
put('setup.a1.1', b)
put('setup.a1.2', four(60, 60, 170, 210) + ''.join(circ(145 + 170 * i, 460, 44, '#fff') + arrow(145 + 170 * i, 376, 145 + 170 * i, 404) for i in range(4)) + big(400, 560, 'How many in each column?', 30))
def comb(x, y): return rect(x - 40, y - 24, 80, 20, '#d8506a', 4) + ''.join(line([(x - 34 + 11 * i, y - 4), (x - 34 + 11 * i, y + 22)], 4) for i in range(7))
def odd(x, y): return line([(x, y - 60), (x, y)], 8) + rect(x - 16, y - 84, 32, 28, '#8a5a30', 6) + path(f'M{x-32},{y} L{x+32},{y} L{x+32},{y+30} L{x+18},{y+12} L{x+4},{y+30} L{x-10},{y+12} L{x-32},{y+30} Z', '#b9c3cc')
def cup(x, y): return path(f'M{x+26},{y-22} Q{x+54},{y-20} {x+48},{y+8} Q{x+40},{y+20} {x+22},{y+14}', w=7) + path(f'M{x-32},{y-34} L{x-24},{y+34} L{x+24},{y+34} L{x+32},{y-34} Z', GRN)
def key(x, y): return circ(x - 28, y, 20, YEL) + circ(x - 28, y, 7, '#e0b66a') + line([(x - 8, y), (x + 44, y)], 8) + line([(x + 28, y), (x + 28, y + 18)], 7) + line([(x + 42, y), (x + 42, y + 18)], 7)
six = lambda y: spoon(80, y - 20, 0, .85) + comb(200, y) + odd(330, y + 10) + pencil(450, y + 34, 0, .95) + cup(570, y) + key(710, y)
put('setup.a2.0', room(200) + big(400, 120, '6 things in a row', 32) + six(380))
b = room(400) + person(150, 400, 1.15, '#ef8c3a') + person(660, 400, 1.35, BLUE, hair='bun', skin=SKIN2) + bubble(230, 24, 300, 96, ["'Please pass me", "the dax.'"], 612, 150, 29) + six(490) + q(150, 120, 64)
put('setup.a2.1', b)
def tag(x, y, t): return rect(x - 50, y, 100, 40, '#fffdf5', 6) + big(x, y + 29, t, 25)
b = room(420) + person(56, 560, 1.3, BLUE) + dog(214, 540, 'stand', .8) + bubble(110, 50, 460, 110, ["'Bring ...' and then a name", 'she has never heard!'], 100, 250, 29)
b += circ(370, 440, 34, RED) + path('M338,430 Q370,452 402,430', w=4) + tag(370, 510, 'ball') + el(490, 450, 40, 25, YEL) + circ(520, 420, 20, YEL) + poly([(538, 416), (558, 424), (538, 430)], '#ef8c3a') + dot(524, 416, 3) + tag(490, 510, 'duck')
b += circ(608, 446, 30, '#a8774a') + circ(588, 420, 11, '#a8774a') + circ(628, 420, 11, '#a8774a') + dot(599, 442, 3) + dot(617, 442, 3) + dot(608, 454, 4) + tag(608, 510, 'bear') + poly([(722, 404), (733, 434), (764, 436), (740, 456), (748, 486), (722, 468), (696, 486), (704, 456), (680, 436), (711, 434)], '#8a6fc0')
put('setup.a2.2', b)
# Termite Fishing
tray = lambda x: rect(x - 130, 470, 260, 20, '#a9b4be', 6)
b = room(430) + tray(200) + bottle(200, 468, 1.15) + line([(370, 530), (640, 480)], 8, 'stroke="#8a5a30"') + el(620, 390, 90, 24, '#fffdf5') + el(620, 388, 52, 12, '#e39a1f') + big(345, 250, 'puffed rice', 28) + line([(330, 266), (246, 420)], 3) + big(620, 340, 'honey', 28) + big(500, 570, 'thin stick', 28) + big(120, 530, 'tray', 28)
put('setup.a3.0', b)
def fish(who, lab, n):
    b = room(430) + tray(250) + bottle(250, 468, 1.1) + line([(252, 110), (250, 240)], 7, 'stroke="#8a5a30"') + who
    return b + (big(590, 330, lab, 29) + boxes(440, 350, 5, 56) + big(590, 460, 'grains each time', 27) if lab else '')
child = person(90, 560, 1.5, '#ef8c3a', rh=(250, 130))
put('setup.a3.1', fish(child, 'before watching', 0))
b = room(430) + tray(300) + bottle(300, 468, 1.1) + line([(304, 150), (300, 454)], 7, 'stroke="#8a5a30"') + person(130, 570, 1.7, BLUE, rh=(304, 168), hair='bun', skin=SKIN2) + person(620, 560, 1.4, '#ef8c3a') + bubble(440, 60, 290, 70, ['What do they do?'], 600, 190, 28)
put('setup.a3.2', b)
put('setup.a3.3', fish(child, 'after watching', 0))
b = note(40, 60, 720, 480) + big(70, 120, 'before watching', 29, a='start') + boxes(70, 150, 5, 84) + big(70, 340, 'after watching', 29, a='start') + boxes(70, 370, 5, 84) + ''.join(big(660, y - 52, 'total', 29) + circ(660, y + 20, 54, '#fff') for y in (172, 392)) + big(560, 204, '=', 40) + big(560, 424, '=', 40)
put('setup.a3.4', b)
b = note(40, 40, 720, 520) + grid(40, 40, [180, 240, 300], [110, 100, 100, 100, 110]) + big(130, 104, 'animal', 28) + big(340, 104, 'what they did', 28) + lines(610, 88, ['how they may', 'have learned it'], 28, 34) + pencil(730, 540)
put('setup.a4.1', b)
# Plate Lesson
sky = rect(0, 0, 800, 250, '#cfe6f2', 0) + ''.join(line([(x, 150), (x, 250)], 5) for x in range(30, 800, 74)) + line([(0, 150), (800, 150)], 9) + rect(-10, 250, 820, 360, '#d3c29a', 0)
b = sky + big(400, 70, 'Day 1', 36) + plate(260, 400, RED, True) + plate(540, 400, BLUE, False) + big(260, 480, 'red: rice', 29) + big(540, 480, 'blue: empty', 29) + line([(364, 400), (436, 400)], 4) + big(400, 340, "a hand's width apart", 27)
put('setup.p1.0', b)
b = line([(0, 300), (800, 300)], 4) + big(110, 170, 'Day 2', 34) + big(110, 470, 'Day 3', 34) + plate(360, 150, BLUE, False) + plate(620, 150, RED, True) + plate(360, 450, RED, True) + plate(620, 450, BLUE, False) + big(360, 230, 'empty', 28) + big(620, 230, 'rice', 28) + big(360, 530, 'rice', 28) + big(620, 530, 'empty', 28)
put('setup.p1.1', b, '#d3c29a')
b = sky + big(400, 70, 'Day 4: rice on both', 34) + plate(260, 430, BLUE, True) + plate(540, 430, RED, True) + q(400, 350, 90) + big(400, 540, 'Where will the first bird go?', 30)
put('setup.p1.2', b)
b = plate(200, 190, RED, True) + plate(460, 190, BLUE, True) + big(330, 90, 'Day 5: rice on both', 32) + grid(140, 290, [150, 370], [70, 85, 85]) + big(215, 336, 'day', 28) + big(475, 336, 'the first bird went to', 28) + big(215, 412, '4', 32) + big(215, 497, '5', 32) + pencil(720, 520)
put('setup.p1.3', b, '#d3c29a')
# Two-Door Prize Box
def cap(x, y): return el(x, y, 26, 18, BLUE) + el(x, y - 5, 18, 10, '#8fc0e0')
def tape(x, y): return circ(x, y, 42, YEL) + circ(x, y, 20, '#e0b66a')
def sciss(x, y, s=1, rot=0): return grp(poly([(-4, 0), (6, 0), (20, -120), (10, -116)], '#c9cfd8') + poly([(4, 0), (-6, 0), (-20, -120), (-10, -116)], '#c9cfd8') + circ(-20, 24, 20, '#ef8c3a') + circ(20, 24, 20, '#ef8c3a') + circ(-20, 24, 9, '#e0b66a') + circ(20, 24, 9, '#e0b66a') + dot(0, -4, 5), x, y, s, rot=rot)
plain = lambda: carton(130, 250, 290, 190, False)
b = room(360) + plain() + tape(600, 400) + cap(540, 500) + cap(620, 510) + sweet(720, 500, 1.1) + q(280, 380, 100)
put('setup.c1.0', b)
put('flow.c1', room(360) + plain() + tape(600, 380) + cap(540, 480) + cap(620, 490) + sweet(720, 400, 1.1) + sciss(700, 540, .9, 20))
b = room(300) + rect(60, 180, 560, 320, CARD, 6) + dashed([(150, 400), (150, 260), (420, 260)], INK, 5) + dashed([(420, 260), (420, 400)], INK, 5) + line([(150, 400), (420, 400)], 3, 'stroke="#8a6a3c"') + sciss(470, 300, 1.2, -62) + limb([(800, 330), (560, 330)], BLUE, 46) + circ(524, 326, 32, SKIN2) + big(284, 340, 'cut along this line', 28) + big(284, 444, 'leave this side uncut', 28) + big(640, 410, "grown-up's hand", 27)
put('setup.c1.1', b)
b = circ(150, 300, 96, '#fffdf5') + rect(138, 176, 24, 26, '#a9b4be', 4) + line([(150, 300), (150, 226)], 6) + line([(150, 300), (196, 330)], 5) + big(150, 450, 'seconds', 29) + grid(300, 130, [140, 155, 155], [80, 85, 85, 85]) + big(370, 180, 'try', 28) + big(517, 180, 'door 1', 28) + big(672, 180, 'door 2', 28) + ''.join(big(370, 262 + 85 * i, str(i + 1), 30) for i in range(3))
put('setup.c1.2', b)
# How Did They Learn?
def spider(x, y): return ''.join(line([(x, y), (x + k * (34 + 8 * abs(i)), y - 22 + 15 * i), (x + k * (56 + 6 * i), y + 2 + 20 * i)], 4) for k in (-1, 1) for i in range(-1, 3)) + circ(x, y - 4, 15, '#5a4a6a') + el(x, y + 26, 22, 27, '#5a4a6a')
M = (['Born', 'knowing'], ['From what', 'happened', 'before'], ['By', 'watching', 'others'], ['By', 'working', 'it out'])
mat = lambda y, h=170: ''.join(rect(40 + 184 * i, y, 168, h, '#fffdf5', 10) + lines(124 + 184 * i, y + h / 2 + 8 - 15 * (len(t) - 1), t, 25, 31) for i, t in enumerate(M))
put('setup.g1.1', room(0) + rect(310, 40, 180, 230, '#fffdf5', 12) + spider(400, 140) + q(590, 190, 90) + mat(370))
pile = lambda x, n: ''.join(rect(x, 190 - 9 * i, 120, 150, GRN, 10) for i in range(n))
b = room(0) + pile(90, 6) + pile(290, 4) + big(150, 390, 'player 1', 28) + big(350, 390, 'player 2', 28) + rect(590, 130, 130, 170, '#fffdf5', 10) + q(655, 236, 70) + lines(655, 346, ['Could it go', 'in two boxes?'], 27) + mat(440, 140)
put('setup.g1.3', b)
# worksheet: label the puzzle box
b = pbox(330, 180) + rect(510, 40, 250, 76, '#fff', 8) + line([(520, 116), (488, 170)], 4) + rect(30, 400, 210, 76, '#fff', 8) + line([(240, 430), (318, 424)], 4) + big(480, 300, 'empty space', 26)
put('ws.ws-stretch.2', b)
for k, v in out.items(): open(f'{OUT}/{k}.svg', 'w').write(v)
print(len(out))

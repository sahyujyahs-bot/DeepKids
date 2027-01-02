"""Pictures of sci.animals.animal-life-cycles.L5: python3 rw_life-cycles_l5.py <out folder>"""
import math, os, random, sys
OUT = sys.argv[1]
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin, drop
from l5_two_strands import big
B, Y, R, G, BR, O, P, W, SKY, SOIL = '#7cc4ee', '#f6c744', '#e8593b', '#7ab648', '#a9794a', '#f28c28', '#c9a0e0', '#ffffff', '#cfeaf8', '#b98a58'
SEA = '#4f9fce'
n = 0
def put(k, body, bg=None):
    global n; n += 1
    s = wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + body)
    f = os.path.join(OUT, k + '.svg')
    open(f, 'w').write(s)
def L(x, y, s, size=26, col=INK, a='middle'): return big(x, y, s, size, col, a)
def ar(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); h = w * 3
    bx, by = x2 - c * h, y2 - s * h
    return thin(round(x1), round(y1), round(bx), round(by), col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx - s * h * .6:.0f},{by + c * h * .6:.0f} {bx + s * h * .6:.0f},{by - c * h * .6:.0f}" fill="{col}"/>'
def q(x, y, s=70, col=R): return L(x, y, '?', s, col)
def X(x, y, r=9, col=R, w=5): return thin(x - r, y - r, x + r, y + r, col, w) + thin(x - r, y + r, x + r, y - r, col, w)
def scatter(n, x, y, w, h, gap, seed=1):
    rnd = random.Random(seed); p = []
    while len(p) < n:
        for _ in range(4000):
            a, b = rnd.uniform(x, x + w), rnd.uniform(y, y + h)
            if all((a - c) ** 2 + (b - d) ** 2 > gap * gap for c, d in p): p.append((round(a), round(b))); break
        else: gap *= .93
    return p
# ---- animals and things
def fish(x, y, s=1, f='#c9ced8', flip=False, belly=None):
    b = poly([(-58, 0), (-96, -28), (-88, 0), (-96, 28)], f) + el(0, 0, 66, 27, f) + path('M-16,-26 Q4,-48 22,-25', f) + path('M30,-20 Q20,0 30,20') + dot(46, -6, 5)
    if belly: b += el(18, 22, 20, 13, belly)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def nymph(x, y, s=1, rot=0):
    b = line([(8, 14), (2, 34), (-8, 42)]) + line([(18, 14), (20, 34), (14, 44)]) + line([(28, 10), (48, 24), (62, 12)], 8) + el(-34, 0, 40, 23, '#b0763c')
    b += ''.join(line([(k, -19), (k, 19)], 2.5) for k in (-50, -36, -22)) + el(14, 0, 22, 21, '#9a6330') + el(40, -2, 15, 15, '#b0763c') + dot(46, -8, 4.5)
    return g(b, x, y, s, rot)
def cicada(x, y, s=1, rot=0):
    b = ''.join(line([(sg * 10, yy), (sg * 32, yy + dy), (sg * 40, yy + dy + 12)], 3.5) for sg in (-1, 1) for yy, dy in ((-22, -14), (-14, 2), (-6, 14)))
    b += el(0, 26, 15, 34, '#2c2c38') + el(0, -14, 18, 18, '#2c2c38') + el(0, -36, 17, 11, '#2c2c38') + circ(-16, -38, 6, R) + circ(16, -38, 6, R)
    b += path('M-10,-14 Q-46,20 -24,82 Q-4,50 -6,0Z', '#fbe3b8', 3, O) + path('M10,-14 Q46,20 24,82 Q4,50 6,0Z', '#fbe3b8', 3, O)
    return g(b, x, y, s, rot)
def bird(x, y, s=1, f='#7a5a3c', fat=False, flip=False):
    b = line([(-4, 24), (-4, 44)], 4) + line([(10, 24), (10, 44)], 4) + poly([(-34, 2), (-70, -4), (-66, 16)], f) + el(0, 2, 40, 30 if fat else 25, f) + circ(34, -24, 18, f) + poly([(50, -28), (70, -22), (50, -16)], Y) + dot(38, -28, 3.5) + path('M-20,-4 Q0,18 18,0')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def tree(x, y, s=1, leaf=True, flower=False):
    b = rect(-11, -90, 22, 90, BR, 3)
    if leaf: b += circ(0, -130, 52, '#6fb257') + (''.join(dot(a, c, 7, '#f4a6b8') for a, c in ((-28, -150), (8, -165), (30, -130), (-10, -120), (14, -98), (-36, -112))) if flower else '')
    else: b += ''.join(line([(0, -88), (a, c)], 6, 'stroke="#a9794a"') for a, c in ((-34, -140), (0, -160), (34, -140)))
    return g(b, x, y, s)
def tadpole(x, y, f, s=1): return g(path('M-10,0 Q-34,-12 -50,2 Q-34,10 -10,6Z', f, 3) + el(4, 2, 17, 12, f) + dot(12, -2, 3), x, y, s)
def frog(x, y, f=G, s=1): return g(path('M-34,20 Q-46,-6 -18,-6 L-10,20Z', f) + el(0, 2, 32, 20, f) + line([(20, 16), (26, 26), (38, 26)]) + line([(-30, 20), (-20, 26), (-8, 26)]) + circ(18, -16, 9, f) + dot(20, -17, 4) + path('M18,2 Q28,4 32,-2'), x, y, s)
def medusa(x, y, s=1, f='#f3c4dc'):
    b = ''.join(path(f'M{k},8 q-6,18 0,34 q6,16 0,30', 'none', 3) for k in (-40, -28, -16, 16, 28, 40)) + path('M-50,10 Q-52,-58 0,-60 Q52,-58 50,10 Q25,20 0,10 Q-25,20 -50,10Z', f) + el(0, -16, 16, 22, R) + rect(-7, 8, 14, 20, f, 5)
    return g(b, x, y, s)
def polyp(x, y, s=1, buds=True, rock=True, f='#f4a6b8'):
    b = (path('M-80,46 Q-60,18 0,20 Q62,16 80,46Z', '#9a9aa4') if rock else '') + ''.join(path(f'M{k * .25:.0f},-62 Q{k * .6:.0f},-92 {k},-104', 'none', 5) for k in (-48, -28, -9, 9, 28, 48)) + rect(-12, -66, 24, 92, f, 10)
    if buds: b += el(-23, -18, 12, 15, f, 20) + el(24, 0, 12, 15, f, -20)
    return g(b, x, y, s)
def egg(x, y, r=20): return circ(x, y, r, '#fbe3b8') + circ(x, y, r * .38, O)
def larva(x, y, s=1): return g(''.join(thin(k, -22, k - 3, -34, INK, 2.5) + thin(k, 22, k - 3, 34, INK, 2.5) for k in range(-34, 40, 10)) + el(0, 0, 48, 22, '#f6c9a0'), x, y, s)
def calf(x, y, s=1, f='#9fa4b0'):
    return g(''.join(rect(k, 14, 15, 36, f, 4) for k in (-36, -14, 10, 28)) + el(0, 0, 50, 32, f) + circ(50, -16, 24, f) + el(38, -14, 13, 19, '#b8bdc8') + path('M70,-8 Q88,10 76,38', 'none', 9) + path('M70,-8 Q88,10 76,38', 'none', 4, '#9fa4b0') + dot(60, -20, 3.5) + path('M-50,-4 Q-62,8 -58,20'), x, y, s)
def hen(x, y, s=1): return g(line([(-4, 30), (-4, 50)], 4, 'stroke="#f2a516"') + line([(12, 30), (12, 50)], 4, 'stroke="#f2a516"') + path('M-50,-26 Q-44,32 4,32 Q46,30 44,-14 Q20,-2 -10,-4 Q-34,-6 -50,-26Z', '#c9733a') + circ(40, -24, 16, '#c9733a') + poly([(55, -26), (69, -21), (55, -16)], Y) + path('M30,-38 q4,-14 9,-2 q5,-14 10,2', R, 3) + dot(44, -27, 3), x, y, s)
def person(x, y, s=1): return g(line([(-10, 34), (-14, 70)], 9) + line([(10, 34), (14, 70)], 9) + line([(-18, -8), (-36, 24)], 8) + line([(18, -8), (36, 24)], 8) + path('M-20,-16 L20,-16 L26,38 L-26,38Z', O) + circ(0, -38, 19, '#a5693f') + path('M-20,-38 Q-20,-62 0,-60 Q20,-62 20,-38 Q0,-52 -20,-38Z', '#2c2030', 3), x, y, s)
def mayfly(x, y, s=1): return g(''.join(line([(-4, 2), (k, 24)], 3) for k in (-14, 0, 12)) + line([(-34, 4), (-80, -10)], 3) + line([(-34, 4), (-82, 6)], 3) + poly([(-2, -4), (-24, -62), (18, -56)], '#dff0fa') + el(-16, 2, 26, 6, '#8a6a44') + el(8, 0, 12, 9, '#8a6a44') + circ(22, -2, 7, '#8a6a44'), x, y, s)
def rajma(x, y, rot=0, s=1): return g(path('M-12,2 Q-14,-10 0,-9 Q14,-10 12,2 Q9,10 3,5 Q0,2 -3,5 Q-9,10 -12,2Z', '#8e2f2a', 2.5), x, y, s, rot)
def towel(x, y, w, h, f='#8ecae6'): return rect(x, y, w, h, f, 6) + thin(x + 12, y + 8, x + 12, y + h - 8, W, 4) + thin(x + w - 12, y + 8, x + w - 12, y + h - 8, W, 4)
def beans(n, x, y, w, h, gap, seed=1, s=1): return ''.join(rajma(a, b, (k * 67) % 180, s) for k, (a, b) in enumerate(scatter(n, x, y, w, h, gap, seed)))
def tumbler(x, y, s=1, water=None, steel=True):
    f = '#d5dae2' if steel else '#f4fbff'
    return g(poly([(-32, -48), (32, -48), (25, 48), (-25, 48)], f) + (poly([(-29, -22), (29, -22), (25, 46), (-25, 46)], water) if water else '') + el(0, -48, 32, 7, W if not steel else '#b9c0cc'), x, y, s)
def katori(x, y, s=1, water=None): return g(path('M-56,-14 Q-50,36 0,36 Q50,36 56,-14Z', '#d5dae2') + el(0, -14, 56, 13, water or '#b9c0cc'), x, y, s)
def plate(x, y, rx=110, ry=36): return el(x, y, rx, ry, '#e8ecf2') + el(x, y, rx * .72, ry * .66, W)
def ruler(x, y, cm, px, label=True):
    return rect(x - 8, y, cm * px + 16, 44, '#fbe08a', 4) + ''.join(thin(x + k * px, y, x + k * px, y + (20 if k % 5 == 0 else 12), INK, 2.5) for k in range(cm + 1))
def pencil(x, y, f=Y, rot=-25, s=1): return g(rect(-60, -9, 100, 18, f, 2) + poly([(40, -9), (66, 0), (40, 9)], '#fbe3b8') + poly([(58, -3), (66, 0), (58, 3)], INK) + rect(-74, -9, 16, 18, '#f4a6b8', 3), x, y, s, rot)
def paper(x, y, w, h, f=W): return rect(x, y, w, h, f, 3)
def timer(x, y, t='0:10', s=1): return g(rect(-36, -60, 72, 120, '#2c3350', 10) + rect(-29, -48, 58, 92, '#dff0fa', 4) + L(0, 6, t, 25), x, y, s)
def spoon(x, y, rot=-20, s=1): return g(el(48, 0, 22, 14, '#c9ced8') + line([(-60, 0), (28, 0)], 6), x, y, s, rot)
def potato(x, y, s=1): return g(el(0, 0, 54, 36, '#c9a06a') + dot(-18, -8, 4, '#8a6a44') + dot(16, 8, 4, '#8a6a44') + dot(10, -14, 4, '#8a6a44'), x, y, s)
def sw(x, y, on, s=1): return g(rect(-17, -28, 34, 56, W, 8) + rect(-12, -23 if on else 1, 24, 22, G if on else '#a9a9b4', 5), x, y, s)
def books(x, base, h, w=130):
    k = max(1, round(h / 26)); hh = h / k
    return ''.join(rect(x - w / 2, base - (i + 1) * hh, w, hh, (R, G, '#4a7cc4', Y)[i % 4], 3) for i in range(k))
def table(x, y, cols, rows, cw, rh):
    w = sum(cw); b = rect(x, y, w, rh * (len(rows) + 1), W, 3) + rect(x, y, w, rh, '#dfe9fa', 3); cx = x
    for c, a in zip(cols, cw): b += L(cx + a / 2, y + rh / 2 + 9, c, 24) + (thin(cx, y, cx, y + rh * (len(rows) + 1)) if cx > x else ''); cx += a
    for i, r in enumerate(rows): b += thin(x, y + rh * (i + 1), x + w, y + rh * (i + 1)) + L(x + cw[0] / 2, y + rh * (i + 1.5) + 9, r, 25)
    return b
def axes(x0, y0, x1, y1): return ar(x0, y0, x1, y0, INK, 4) + ar(x0, y0, x0, y1, INK, 4)
def wave(x, y): return path(f'M{x},{y} q-12,-16 0,-32 q12,-16 0,-32', 'none', 4, '#8a6ac4')
def check(x, y, col=G): return path(f'M{x-12},{y} l9,11 l18,-24', 'none', 7, col)
def drongo(x, y, s=1): return g(line([(-4, 26), (-6, 44)], 4) + line([(8, 26), (6, 44)], 4) + poly([(-30, 6), (-96, 44), (-82, 46), (-92, 66), (-24, 20)], '#23232e') + el(0, 4, 40, 25, '#23232e', -18) + circ(32, -22, 18, '#23232e') + poly([(47, -28), (70, -20), (47, -15)], '#23232e') + circ(37, -25, 3.5, R), x, y, s)
def skin(x, y, s=1): return g(''.join(line([(sg * 12, yy), (sg * 34, yy + 6), (sg * 42, yy + d)], 4) for sg in (-1, 1) for yy, d in ((-26, -16), (-14, 20), (-4, 32))) + el(0, 30, 22, 40, '#d9a25e') + ''.join(line([(-18, k), (18, k)], 2.5) for k in (22, 36, 50)) + el(0, -14, 22, 22, '#d9a25e') + el(0, -42, 18, 13, '#d9a25e') + path('M0,-36 Q-9,-10 0,12 Q9,-10 0,-36Z', '#4a2f1c', 3), x, y, s)

# ================= cards
put('expl.0.0', L(400, 50, "One hen's life", 32) + thin(90, 330, 720, 330, INK, 8) + thin(90, 330, 134, 330, B, 14) + thin(134, 330, 720, 330, Y, 14)
    + egg(90, 270, 24) + L(90, 220, 'hatches') + hen(240, 240, .9) + thin(134, 290, 134, 372, INK, 4) + L(134, 404, '5 months:', 25) + L(134, 434, 'first egg', 25)
    + ''.join(el(k, 372, 11, 14, '#fbe3b8') for k in range(250, 700, 45)) + L(470, 430, 'goes on laying eggs') + L(720, 290, 'about', 25) + L(720, 316, '6 years', 25)
    + L(400, 500, '1. How long does she grow?   2. When is her first young?', 25) + L(400, 540, '3. How often does she have young?', 25))
def bars(k, title, full):
    b = L(400, 46, title, 29)
    for i, (nm, fr, t) in enumerate((('human', .2, '14 of 70 years'), ('elephant', .25, '15 of 60 years'), ('hen', .07, '5 months of 6 years'), ('cicada', .995, '17 years, then 4 weeks'), ('mayfly', .9975, '1 year, then 1 or 2 days'))):
        y = 90 + i * 82; b += L(160, y + 34, nm, 27, a='end') + rect(180, y, 580, 46, Y if full else W, 3)
        if full: b += f'<rect x="182" y="{y+2}" width="{576*fr:.0f}" height="42" fill="{B}"/>' + L(470, y + 33, t, 25)
    return b
put('expl.0.1', bars(0, 'How much of each life is growing up?', True) + rect(230, 524, 30, 30, B) + L(272, 548, 'growing up', 26, a='start') + rect(460, 524, 30, 30, Y) + L(502, 548, 'adult', 26, a='start'))
def pool(wet):
    b = f'<rect width="800" height="600" fill="{SKY}"/>' + rect(-10, 250, 820, 360, SOIL, 0) + el(400, 380, 330, 120, '#8fcdf0' if wet else '#d3a873')
    return b
put('expl.1.0', pool(True) + L(400, 50, 'Week 0: the pool is full', 32) + ''.join(tadpole(x, y, G) for x, y in ((230, 340), (300, 400), (210, 410), (330, 330))) + ''.join(tadpole(x, y, O) for x, y in ((510, 340), (590, 400), (500, 420), (600, 335)))
    + L(200, 130, 'green family:', 27, '#3f7a22') + L(200, 164, '6 weeks to become frogs', 25, '#3f7a22') + L(600, 130, 'orange family:', 27, '#b85a10') + L(600, 164, '10 weeks to become frogs', 25, '#b85a10') + L(400, 560, 'The water will be gone after 8 weeks.', 27))
put('expl.1.1', pool(False) + L(400, 50, 'Week 8: the water is gone', 32) + ''.join(path(d, 'none', 4, '#8a6238') for d in ('M180,330 l60,40 l-20,60 l70,40', 'M330,290 l30,70 l80,10 l20,90', 'M560,310 l-40,60 l60,40 l40,50', 'M360,360 l-90,20', 'M520,370 l-80,10'))
    + ''.join(frog(x, y, G, .95) for x, y in ((110, 240), (200, 226), (610, 226), (700, 240))) + L(400, 130, 'The green family are small frogs now.', 27, '#3f7a22') + L(400, 560, 'The orange tadpoles needed 2 more weeks.', 27))
def soil(y=170): return f'<rect width="800" height="600" fill="{SKY}"/>' + rect(-10, y, 820, 620 - y, SOIL, 0)
put('expl.2.0', soil() + rect(590, 30, 70, 150, BR, 3) + L(120, 50, 'above the ground', 25) + path('M625,170 Q600,290 420,330 Q260,360 60,350', 'none', 32) + path('M625,170 Q600,290 420,330 Q260,360 60,350', 'none', 24, '#e9cf9f')
    + nymph(330, 440, 1.5, -12) + line([(396, 412), (424, 342)], 4) + ar(470, 318, 590, 250, SEA, 9) + ar(620, 160, 620, 60, SEA, 9)
    + L(130, 320, 'tree root', 27) + L(300, 545, 'nymph', 28) + thin(412, 385, 520, 430) + L(530, 440, 'sucking mouth', 26, a='start') + L(672, 80, 'sap goes', 26, a='start') + L(672, 112, 'up', 26, a='start') )
def ring(items, cx=400, cy=310, rx=270, ry=180): return
put('expl.2.1', L(400, 44, 'The life of a 17-year cicada', 30) + line([(90, 190), (320, 150)], 16, 'stroke="#a9794a"') + ''.join(thin(x, 184 - (x - 120) * .17, x + 8, 170 - (x - 120) * .17, INK, 5) for x in range(130, 300, 28)) + L(200, 240, 'eggs in a twig:') + L(200, 270, '6 to 10 weeks')
    + ar(360, 170, 470, 170) + rect(500, 90, 220, 120, SOIL, 10) + nymph(610, 150, 1) + L(610, 245, 'nymph in the soil:') + L(610, 276, '17 years', 30)
    + ar(610, 300, 610, 360) + rect(570, 380, 74, 130, BR, 3) + nymph(607, 440, .8, -90) + L(610, 545, 'climbs out:') + L(610, 575, 'one evening')
    + ar(540, 450, 330, 450) + cicada(200, 440, 1.1) + L(200, 560, 'adult: about 4 weeks') + ar(200, 370, 200, 292))
b = L(400, 44, 'Do they count years, or springs?', 30)
for r, (y, t, sp, end) in enumerate(((215, 'ordinary tree', (1, 0, 1, 0), 'come out after 17 years'), (475, 'tree with two springs in one year', (1, 0, 1, 0), 'come out after 16 years'))):
    b += L(30, y - 128, t, 27, a='start') + ''.join(tree(90 + k * 118, y, .62, bool(v), bool(v)) for k, v in enumerate(sp)) + thin(40, y, 500, y, INK, 4)
    b += (L(150, y + 34, 'year 16', 26) + L(386, y + 34, 'year 17', 26) + thin(268, y, 268, y + 40) if r == 0 else L(268, y + 34, 'all in year 16', 26)) + ar(510, y - 40, 570, y - 40) + cicada(680, y - 62, .8) + L(660, y + 34, end, 23)
put('expl.3.0', b + L(400, 570, 'flowers = spring,  bare = winter', 25))
b = L(400, 44, 'The bird eats 8 both times', 32) + rect(40, 110, 200, 380, W) + rect(290, 110, 470, 380, W) + L(140, 95, '10 cicadas', 28) + L(525, 95, '80 cicadas', 28)
for k in range(10): x, y = 95 + k % 2 * 90, 155 + k // 2 * 72; b += dot(x, y, 12, '#5a4632') + (X(x, y, 17) if k < 8 else '')
for k in range(80): x, y = 322 + k % 10 * 45, 140 + k // 10 * 46; b += dot(x, y, 12, '#5a4632') + (X(x, y, 17) if k in (3, 17, 24, 38, 41, 55, 66, 79) else '')
put('expl.4.0', b + L(140, 530, '2 are left', 28) + L(525, 530, '72 are left', 28) + X(300, 568, 12) + L(326, 577, '= eaten', 26, a='start'))
b = L(400, 44, 'A feast every summer', 32)
for k, c in enumerate((2, 3, 4, 6, 8)):
    x = 90 + k * 155; b += rect(x - 70, 90, 140, 420, W) + L(x, 130, f'year {k+1}', 26) + cicada(x - 28, 190, .5) + cicada(x + 28, 190, .5) + ''.join(bird(x - 30 + i % 2 * 62, 275 + i // 2 * 58, .55) for i in range(c)) + L(x, 550, f'{c} birds', 27)
put('expl.5.0', b)
b = L(400, 44, 'A feast once in 17 years', 32)
for k, (t, c, f) in enumerate((('year 0', 2, 1), ('year 1', 3, 0), ('year 2', 2, 0), ('… 16', 2, 0), ('year 17', 2, 1))):
    x = 90 + k * 155; b += rect(x - 70, 90, 140, 420, W) + L(x, 130, t, 26) + (cicada(x - 28, 190, .5) + cicada(x + 28, 190, .5) if f else L(x, 200, 'none', 25, '#77778a')) + ''.join(bird(x - 30 + i % 2 * 62, 275 + i // 2 * 58, .55) for i in range(c)) + L(x, 550, f'{c} birds', 27)
put('expl.5.1', b)
def hand(x, y, s=1): return g(path('M-34,-60 L-34,-4 Q-36,20 -20,26 L-14,46 M-34,-60 L30,-60 L32,0 Q34,22 18,24 L14,48 Q6,52 4,44 L6,20 Q0,16 -4,20 L-6,46 Q-12,52 -16,44', '#b97a4c') + path('M-34,-90 h64 v34 h-64z', '#8ecae6'), x, y, s)
b = L(400, 46, 'In our model', 30)
for i, (d1, t1, d2, t2) in enumerate(((rajma(120, 140, 0, 2.2), 'a rajma', cicada(560, 132, .8), 'a cicada'), (hand(120, 315, .9), 'a picking hand', bird(572, 296, .85), 'a hungry bird'), (timer(120, 480, '0:10', .95), '10 seconds', circ(560, 480, 44, '#2c3350') + circ(578, 466, 30, Y), 'one evening'))):
    y = (140, 300, 480)[i]; b += d1 + d2 + L(185, y + 10, t1, 26, a='start') + ar(390, y, 490, y) + L(640, y + 10, t2, 24, a='start')
put('expl.6.0', b + L(440, 90, 'stands for', 25))
put('expl.6.1', rect(30, 70, 350, 480, W) + rect(420, 70, 350, 480, W) + L(205, 50, 'towel and forest', 29) + L(595, 50, 'only in the forest', 29) + beans(18, 70, 110, 270, 110, 34, 3) + L(205, 280, 'many are there') + hand(205, 400, .8) + L(205, 500, 'only so many') + L(205, 530, 'can be taken')
    + cicada(520, 130, .6, 50) + ar(570, 130, 660, 110) + L(595, 220, 'cicadas fly away') + bird(595, 290, .95, fat=True) + L(595, 375, 'birds get full') + bird(520, 440, .6) + bird(600, 430, .6) + bird(680, 440, .6) + L(595, 515, 'more birds arrive'))
b = L(400, 46, 'Who is out in numbers in which year?', 30) + thin(50, 200, 750, 200, INK, 5)
for k, yr in enumerate(range(12, 19)):
    x = 100 + k * 100; b += (circ(x, 160, 34, Y) if yr in (13, 17) else '') + L(x, 171, str(yr), 32) + thin(x, 200, x, 216, INK, 4) + (circ(x, 262, 24, R) if yr % 2 == 0 else '') + (rect(x - 23, 315, 46, 46, P, 4) if yr % 3 == 0 else '')
put('expl.7.0', b + circ(110, 450, 20, R) + L(146, 459, 'predator with good years every 2 years', 26, a='start') + rect(91, 500, 38, 38, P, 4) + L(146, 529, 'predator with good years every 3 years', 26, a='start'))
b = L(400, 46, 'When do two broods meet again?', 30)
for y, (p1, p2, m) in ((190, (12, 16, 48)), (430, (13, 17, 221))):
    sx = lambda v: 60 + v * 660 / 221
    b += thin(60, y, 740, y, INK, 5) + ''.join(thin(sx(v), y, sx(v), y - 34, R, 5) for v in range(0, 222, p1)) + ''.join(thin(sx(v), y, sx(v), y + 34, '#4a7cc4', 5) for v in range(0, 222, p2)) + L(60, y - 62, f'every {p1} years', 25, R, 'start') + L(60, y + 72, f'every {p2} years', 26, '#4a7cc4', 'start')
    for v in range(m, 222, m): b += f'<circle cx="{sx(v):.0f}" cy="{y}" r="22" fill="none" stroke="{INK}" stroke-width="5"/>'
    b += L(sx(m) + (80 if m == 48 else 0), y - 62 if m == 48 else y + 72, f'after {m} years', 26, INK, 'start' if m == 48 else 'end')
put('expl.7.1', b + L(400, 570, 'circle = both come out in the same year (line: 221 years)', 24))
def smap(lbl=True):
    b = f'<rect width="800" height="600" fill="#a9d68a"/>' + path('M560,620 Q560,420 820,330 L820,620Z', B) + ''.join(poly([(x - 60, 130), (x, 40), (x + 60, 130)], '#b6a58e') for x in (70, 150)) + path('M120,130 Q200,190 250,220 Q300,260 340,270 Q470,330 600,480', 'none', 42) + path('M120,130 Q200,190 250,220 Q300,260 340,270 Q470,330 600,480', 'none', 34, B) + el(300, 245, 80, 46, B) + path('M560,440 L610,500', 'none', 30, B)
    return b
put('expl.8.0', smap() + ar(385, 262, 540, 385, '#1f5fa8', 7) + ar(530, 420, 375, 318, R, 7) + ar(160, 130, 225, 170, '#1f5fa8', 7) + ar(215, 226, 145, 178, R, 7) + fish(300, 245, .5) + fish(680, 490, .9) + ''.join(dot(x, y, 6, O) for x, y in ((112, 148), (124, 158), (134, 146)))
    + L(250, 60, '1  stream: eggs hatch here,', 25, a='start') + L(282, 92, 'and salmon spawn here', 25, a='start') + L(400, 215, '2  lake: a year or two', 25, a='start') + L(690, 555, '3  ocean:', 25) + L(690, 585, '2 to 3 years', 25) + L(330, 420, '4  back up', 25) + L(340, 452, 'the same river', 25))
b = L(400, 46, "A sockeye salmon's life", 31)
for (x, y, d, t) in ((120, 150, ''.join(circ(120 + a, 150 + c, 17, O) for a, c in ((-24, 0), (14, -14), (16, 22))), ('egg, as big', 'as a pea')), (400, 150, fish(400, 150, .7, '#d9c9a3', belly=O), ('tiny fish with', 'a bag of yolk')), (670, 150, fish(670, 150, 1, '#dfe5ee'), ('smolt: silver,', 'ready for the sea')), (610, 400, fish(600, 400, 1.6, '#c9d3e0'), ('in the ocean:', 'eats and grows')), (210, 400, fish(210, 400, 1.6, R), ('back in the stream:', 'red, spawns, dies'))):
    b += d + L(x, y + 84, t[0], 25) + L(x, y + 114, t[1], 25)
put('expl.8.1', b + ar(190, 150, 300, 150) + ar(490, 150, 570, 150) + ar(680, 285, 650, 335) + ar(430, 400, 380, 400))
b = f'<rect width="800" height="600" fill="#cfe8b8"/>' + ''.join(path(d, 'none', w, c) for w, c in ((98, INK), (90, B)) for d in ('M800,300 L440,300 Q300,290 0,130', 'M800,300 L440,300 Q300,310 0,480'))
b += fish(700, 300, .6, '#c9ced8', True) + fish(590, 300, .6, Y, True) + ar(660, 375, 540, 375) + L(600, 415, 'set free below the split', 25) + L(190, 50, 'branch A: caught here', 26, a='start') + L(190, 575, 'branch B', 26, a='start')
b += ''.join(fish(x, y, .5, '#c9ced8', True) for x, y in ((70, 130), (160, 168), (255, 200), (355, 245), (350, 352))) + ''.join(fish(x, y, .5, Y, True) for x, y in ((75, 175), (185, 222))) + ''.join(fish(x, y, .5, Y, True) for x, y in ((75, 440), (200, 405)))
put('expl.9.0', b + fish(480, 90, .55, '#c9ced8') + L(530, 99, 'nose open', 26, a='start') + fish(480, 150, .55, Y) + L(530, 159, 'nose plugged', 26, a='start'))
b = L(400, 46, 'Water moves to the saltier side', 31) + rect(40, 90, 340, 400, B, 6) + rect(420, 90, 340, 400, B, 6) + ''.join(rect(386, y, 28, 52, '#f4a6b8', 8) for y in range(92, 480, 68)) + ''.join(dot(x, y, 8, W) for x, y in scatter(8, 70, 130, 270, 330, 60, 2)) + ''.join(dot(x, y, 8, W) for x, y in scatter(60, 445, 115, 290, 350, 30, 4))
b += ''.join(ar(300, y, 500, y, '#0f4f8a', 10) for y in (152, 288, 424))
put('expl.10.0', b + L(210, 530, 'little salt', 27) + L(590, 530, 'a lot of salt', 27) + thin(400, 480, 400, 548) + L(400, 578, 'thin skin with tiny gaps', 25))
def rs(k, arrows):
    b = ''
    for x0, c, t, flow in ((0, '#a9dbf5', 'river: hardly any salt', 1), (400, '#3f8fc0', 'sea: a lot of salt', 0)):
        b += rect(x0 + 15, 70, 370, 500, c, 12) + L(x0 + 200, 50, t, 27) + fish(x0 + 200, 300, 1.5, Y)
        b += ''.join(dot(x0 + a, e, 6, W) for a, e in (scatter(40, 35, 95, 330, 130, 34, 5) + scatter(36, 35, 440, 330, 60, 34, 6) if not flow else ((60, 120), (320, 480))))
        if arrows:
            b += (''.join(ar(x0 + a, e, x0 + a2, e2, '#0f4f8a', 8) for a, e, a2, e2 in ((240, 180, 235, 250), (150, 180, 165, 250), (290, 420, 245, 350))) + ''.join(drop(x0 + a, 375, .8, Y) for a in (110, 140, 170)) + L(x0 + 200, 430, '') + rect(x0 + 30, 505, 340, 50, W) + L(x0 + 200, 539, 'much watery urine', 25) if flow
                  else ''.join(ar(x0 + a, e, x0 + a2, e2, '#0b3560', 8) for a, e, a2, e2 in ((235, 250, 240, 180), (165, 250, 150, 180))) + ar(x0 + 245, 320, x0 + 275, 410, W, 8) + ar(x0 + 375, 300, x0 + 312, 300, '#0b3560', 8) + rect(x0 + 30, 505, 340, 50, W) + L(x0 + 200, 539, 'drinks, salt out at gills', 25))
    return b
put('expl.10.1', rs(0, True))
b = L(400, 46, 'Once, or many times?', 32)
sx = lambda v: 80 + v * 11
b += L(60, 130, 'salmon', 29, a='start') + thin(80, 290, 740, 290, INK, 5) + rect(sx(4) - 12, 130, 24, 160, R, 3) + L(sx(4) + 26, 175, '3,000 eggs, then she dies', 26, a='start') + ''.join(thin(sx(v), 290, sx(v), 302) + L(sx(v), 332, str(v), 25) for v in range(0, 61, 10))
b += L(60, 400, 'elephant', 29, a='start') + thin(80, 490, 740, 490, INK, 5) + ''.join(calf(sx(v), 466, .3) for v in range(15, 56, 5)) + L(430, 425, 'one calf every 4 or 5 years', 26) + ''.join(thin(sx(v), 490, sx(v), 502) + L(sx(v), 532, str(v), 25) for v in range(0, 61, 10))
b = b.replace('>salmon<', '>salmon<'); put('expl.11.0', b.replace(L(60, 130, 'salmon', 29, a='start'), L(400, 110, 'salmon', 29)) + L(400, 575, 'age in years', 26))
b = ''
for x, y, d, t in ((200, 130, fish(200, 130, 1.3, '#c9d3e0'), ('1  A salmon grows', 'in the sea')), (600, 130, el(600, 125, 62, 42, '#5a4030') + circ(658, 100, 30, '#5a4030') + circ(642, 74, 9, '#5a4030') + circ(672, 74, 9, '#5a4030') + dot(666, 96, 4) + ''.join(rect(k, 150, 18, 40, '#5a4030', 4) for k in (552, 580, 612, 638)) + fish(700, 120, .5, R), ('2  A bear carries one', 'into the forest')), (600, 420, rect(470, 360, 270, 110, SOIL, 8) + fish(600, 395, .7, '#d99a8a') + ''.join(dot(a, c, 5, '#5a4030') for a, c in scatter(26, 485, 420, 240, 40, 18, 2)), ('3  What is left', 'becomes soil')), (200, 420, tree(200, 430, .72) + rect(80, 430, 240, 44, SOIL, 6) + ''.join(line([(200, 428), (200 + k, 462)], 5, 'stroke="#7a5030"') for k in (-60, -20, 20, 60)), ('4  Tree roots take', 'up the nitrogen'))):
    b += d + L(x, y + (88 if y == 130 else 88), t[0], 25) + L(x, y + 118, t[1], 25)
put('expl.12.0', b + ar(345, 130, 480, 130) + ar(600, 268, 600, 345) + ar(450, 420, 345, 420))
b = L(400, 46, '200 grams for eggs, used in two ways', 30) + ''.join(el(120 + k % 2 * 130, 190 + k // 2 * 190, 56, 76, '#fbe3b8') for k in range(4)) + L(185, 520, '4 eggs,', 28) + L(185, 554, '50 grams each', 28) + L(400, 300, 'or', 32)
put('expl.13.0', b + ''.join(el(465 + k % 20 * 15.5, 135 + k // 20 * 33, 6.2, 8.4, '#fbe3b8', extra='style="stroke-width:1.6"') for k in range(200)) + L(612, 520, '200 eggs,', 28) + L(612, 554, '1 gram each', 28))
b = f'<rect width="800" height="600" fill="{B}"/>' + fish(110, 230, .95, '#c9ced8') + fish(110, 330, .95, '#dfe5ee') + L(110, 420, '2 parents', 28) + ar(195, 280, 255, 280) + ''.join(dot(x, y, 4, O) for x, y in scatter(300, 275, 130, 230, 300, 12, 3)) + L(390, 480, 'a million eggs', 28) + L(390, 512, '(far too many to draw)', 24) + ar(525, 280, 590, 280) + fish(690, 230, .95, '#c9ced8') + fish(690, 330, .95, '#dfe5ee') + L(690, 420, '2 grow up', 28)
put('expl.14.0', b + L(400, 60, 'If the number of fish stays the same', 30))
def curve(lbl=True):
    b = axes(130, 480, 760, 70) + ''.join(thin(124, 480 - v * 3.7, 136, 480 - v * 3.7) + L(112, 489 - v * 3.7, str(v), 24, a='end') for v in range(0, 101, 20)) + L(435, 560, 'age', 27) + L(170, 510, 'born', 24) + L(700, 510, 'oldest age', 24) + L(150, 52, 'number still alive', 26, a='start')
    return b
pts = lambda v: [(130 + k * 145, 480 - a * 3.7) for k, a in enumerate(v)]
put('expl.14.1', curve() + path('M130,110 C330,130 520,150 600,260 Q660,360 710,470', 'none', 8, '#3a86c8') + path('M130,110 Q280,350 710,462', 'none', 8, '#4f9a2c') + path('M130,110 Q140,455 200,466 L710,476', 'none', 8, R) + L(560, 140, 'elephants', 27, '#2a6aa8', 'start') + L(330, 300, 'small birds', 27, '#3f7a22', 'start') + L(215, 440, 'fish', 27, '#c43c20', 'start'))
b = L(400, 46, 'If every egg lived', 32)
for k, t in enumerate(('2 frogs', '1,000 frogs', '500,000 frogs', '250,000,000 frogs')):
    y = 80 + k * 128; b += rect(220, y, 360, 66, W) + L(400, y + 43, t, 30) + (ar(400, y + 70, 400, y + 122) + L(430, y + 106, '÷ 2, then × 1,000', 26, a='start') if k < 3 else '') + (frog(160, y + 34, G, .9) + frog(90, y + 34, G, .9) if k == 0 else '')
put('expl.15.0', b)
def cyc(back=False):
    return egg(400, 120, 26) + L(400, 76, 'egg', 27) + larva(650, 210) + L(650, 280, 'swimming larva', 25) + polyp(570, 460, .95) + L(570, 545, 'polyp on a rock', 26) + medusa(230, 455, .6) + L(230, 545, 'small medusa', 26) + medusa(140, 200, 1) + L(140, 312, 'adult medusa', 26) + ar(445, 130, 580, 180) + ar(650, 300, 620, 365) + ar(470, 460, 300, 460) + ar(205, 400, 165, 330) + ar(210, 155, 345, 124)
put('expl.16.0', cyc(), '#dff2fb')
b = L(400, 46, 'The step backwards', 32)
for x, y, d, t in ((120, 160, medusa(120, 160, .95), ('1  hurt, starving', 'or old')), (400, 170, circ(400, 180, 34, '#f3c4dc'), ('2  shrinks into', 'a ball')), (670, 170, path('M590,225 Q670,195 750,225Z', '#9a9aa4') + circ(670, 180, 34, '#f3c4dc'), ('3  sinks and', 'sticks')), (560, 420, polyp(560, 430, .9, False), ('4  grows into a polyp,', 'in about 3 days')), (210, 420, polyp(260, 430, .8, True) + medusa(110, 390, .42) + medusa(160, 460, .42), ('5  new medusae', 'come off'))):
    b += d + L(x, y + 112 if y < 300 else 516, t[0], 25) + L(x, y + 142 if y < 300 else 546, t[1], 25)
put('expl.16.1', b + ar(205, 180, 340, 180) + ar(460, 180, 575, 180) + ar(670, 330, 625, 375) + ar(470, 430, 350, 430), '#dff2fb')
def muscle(x, y, s=1): return g(path('M-110,0 Q-60,-38 0,-38 Q60,-38 110,0 Q60,38 0,38 Q-60,38 -110,0Z', '#ef9a8a') + ''.join(thin(k, -28, k, 28, '#b8503e', 3) for k in (-66, -42, 42, 66)) + circ(0, 0, 15, '#8a3a5a'), x, y, s)
b = L(400, 46, 'Same genes, different ones switched on', 30) + muscle(200, 190, 1.2) + el(600, 190, 120, 46, '#f6c9a0') + circ(600, 190, 17, '#8a3a5a') + L(200, 290, 'muscle cell', 28) + L(600, 290, 'skin cell', 28)
for x0, on in ((200, (1, 3, 4)), (600, (2, 3, 6))): b += ''.join(sw(x0 - 130 + k * 52, 380, k + 1 in on, 1.1) + L(x0 - 130 + k * 52, 450, str(k + 1), 25) for k in range(6))
put('expl.17.0', b + sw(230, 535, True, .9) + L(258, 544, '= on', 26, a='start') + sw(440, 535, False, .9) + L(468, 544, '= off', 26, a='start'))
b = L(400, 46, 'One cell turns into another kind', 31) + muscle(140, 200, .95) + circ(400, 200, 56, '#fbe3b8') + circ(400, 200, 15, '#8a3a5a') + el(660, 200, 62, 78, '#fff2c0') + path('M640,160 q40,0 40,20 q-50,10 -40,28 q50,4 34,30 q-20,8 -34,0', 'none', 5) + circ(700, 240, 12, '#8a3a5a') + ar(255, 200, 330, 200) + ar(470, 200, 580, 200) + L(140, 300, 'muscle cell', 26) + L(400, 300, 'simpler cell', 26) + L(660, 310, 'stinging cell', 26) + L(660, 340, '(coiled thread inside)', 23)
for x0, on in ((140, (1, 3, 4)), (400, (3, )), (660, (3, 5, 6))): b += ''.join(sw(x0 - 92 + k * 37, 420, k + 1 in on, .9) for k in range(6))
put('expl.17.1', b + L(400, 520, 'green = switched on, grey = switched off', 26))
b = L(400, 46, "John Gurdon's test", 32) + tadpole(110, 130, G, 1.6) + L(110, 200, 'tadpole', 25) + rect(40, 250, 150, 90, '#f6c9a0', 20) + circ(115, 295, 20, '#8a3a5a') + L(115, 375, 'gut cell', 26) + ar(200, 295, 310, 295) + L(255, 255, 'nucleus', 25) + circ(400, 295, 66, '#fbe3b8') + circ(400, 295, 20, '#8a3a5a') + L(400, 400, "frog's egg,", 26) + L(400, 430, 'own nucleus', 26) + L(400, 460, 'destroyed', 26) + ar(480, 295, 590, 295) + tadpole(700, 295, G, 2) + L(690, 375, 'a whole', 26) + L(690, 405, 'tadpole', 26)
put('expl.18.0', b + circ(190, 530, 15, '#8a3a5a') + L(216, 539, '= nucleus, where the genes are', 26, a='start'))
b = ''.join(rect(20 + k % 2 * 390, 20 + k // 2 * 285, 370, 272, c, 12) for k, c in enumerate(('#cfeaf8', '#e6f4d6', '#9fd6f0', '#f0dcc0')))
b += g(el(0, 0, 70, 24, '#f6c0cc') + path('M-64,-8 Q-120,-22 -140,4 Q-110,18 -64,10Z', '#f6c0cc') + circ(72, -4, 28, '#f6c0cc') + dot(84, -12, 4) + path('M80,8 q10,4 16,-4') + ''.join(path(f'M52,-22 Q{40-k*14},{-44-k*4} {34-k*16},{-52+k*10}', 'none', 7, R) for k in range(3)) + line([(-34, 20), (-44, 40)], 6) + line([(30, 20), (24, 40)], 6), 220, 140, 1) + L(205, 232, 'axolotl: keeps the gills,', 25) + L(205, 262, 'lives in water', 25)
def aphid(x, y, s): return g(''.join(line([(8, 6), (k, 34)], 4) for k in (-16, 6, 28)) + el(-8, 0, 38, 26, '#8fc95a') + circ(34, -2, 14, '#8fc95a') + dot(40, -6, 3.5) + line([(44, -10), (64, -28)], 3) + line([(40, -14), (54, -36)], 3) + line([(-34, -14), (-46, -28)], 4), x, y, s)
b += aphid(560, 140, 1.5) + aphid(700, 165, .55) + L(595, 232, 'aphid: daughters born', 25) + L(595, 262, 'without a father', 25)
b += ''.join(path(f'M{k},488 q-10,-45 4,-90', 'none', 15, '#d98ab0') for k in range(70, 170, 18)) + g(poly([(-58, 0), (-92, -24), (-92, 24)], O) + el(0, 0, 64, 34, O) + path('M-22,-32 q10,32 0,64 l16,2 q10,-34 0,-68Z', W, 3) + path('M24,-31 q8,30 0,62 l12,-5 q8,-26 0,-52Z', W, 3) + dot(48, -8, 5), 285, 420, .95) + L(205, 524, 'clownfish: a male can', 25) + L(205, 554, 'become a female', 25)
b += ''.join(path(d, 'none', 4, '#9a7448') for d in ('M430,360 l60,50 l70,-20 l50,40', 'M490,410 l-20,60', 'M610,430 l90,-40 l60,20', 'M610,430 l10,50', 'M560,390 l20,-60')) + ''.join(circ(x, y, 9, '#fbe3b8') for x, y in ((520, 445), (545, 455), (533, 430), (668, 450), (690, 440), (676, 428))) + L(595, 524, 'killifish eggs wait', 25) + L(595, 554, 'in dry mud', 25)
put('expl.20.0', b)

# ================= flashcards, opening, story
b = bars(0, '', False); b = L(400, 60, 'Two whole lives', 32)
for y, nm, fr in ((180, 'hen', .07), (350, 'cicada', .9955)): b += L(150, y + 46, nm, 30, a='end') + rect(170, y, 590, 70, Y) + f'<rect x="172" y="{y+2}" width="{586*fr:.0f}" height="66" fill="{B}"/>'
put('term.0', b + L(180, 285, '5 months', 26, a='start') + L(758, 455, 'about 4 weeks', 26, a='end') + rect(230, 510, 32, 32, B) + L(274, 536, 'growing up', 27, a='start') + rect(470, 510, 32, 32, Y) + L(514, 536, 'adult', 27, a='start'))
b = rect(-10, 380, 820, 240, SOIL, 0) + ''.join(tree(x, 400, 1.2) for x in (110, 280, 520, 690)) + line([(400, 120), (400, 600)], 4) + L(195, 100, 'come up in 2024', 28) + L(605, 100, 'come up in 2025', 28) + ''.join(nymph(x, y, .5) for x, y in ((100, 450), (200, 470), (300, 450), (130, 510), (260, 515))) + ''.join(nymph(x, y, .5) for x, y in ((500, 450), (600, 470), (700, 450), (530, 510), (660, 515))) + L(195, 575, 'one brood', 29) + L(605, 575, 'another brood', 29)
put('term.3', b, SKY)
def raisin(x, y, fat): return el(x, y, 46, 42, '#c98a4a') if fat else g(el(0, 0, 32, 21, '#8a5a30') + path('M-20,-6 q10,8 18,0 q10,8 20,0') + path('M-18,7 q12,-6 18,2 q8,-6 18,0'), x, y)
b = L(400, 50, 'Raisins in plain water', 32)
for x, t, fat in ((200, 'evening', 0), (600, 'next morning', 1)): b += poly([(x - 130, 120), (x + 130, 120), (x + 105, 470), (x - 105, 470)], '#f4fbff') + poly([(x - 124, 190), (x + 124, 190), (x + 105, 468), (x - 105, 468)], '#bfe3f5') + raisin(x - 46, 410, fat) + raisin(x + 50, 415, fat) + raisin(x, 325, fat) + L(x, 520, t, 28)
put('term.10', b + ''.join(ar(x1, y1, x2, y2, '#0f4f8a', 7) for x1, y1, x2, y2 in ((125, 325, 162, 325), (275, 325, 238, 325), (200, 250, 200, 298))) + L(200, 568, 'arrows = water going in', 25) + L(600, 568, 'round and fat', 25))
def strips(names=True, y0=90, dy=72):
    return ''.join(rect(70, y0 + i * dy, 560, 42, W, 2) + L(645, y0 + 31 + i * dy, nm, 26, a='start') for i, nm in enumerate(('human', 'elephant', 'hen', 'cicada', 'mayfly')))
put('intro', L(400, 48, 'Life Bars: one strip, one whole life', 30) + strips() + ruler(70, 470, 20, 28) + L(350, 556, '20 centimetres', 27) + pencil(700, 530, O))
b = rect(90, -10, 170, 620, '#8a6238', 0) + ''.join(path(f'M{x},{y} q8,40 -2,80', 'none', 4, '#6a4828') for x, y in ((120, 40), (230, 90), (115, 260), (235, 330), (125, 460), (225, 500))) + skin(175, 250, 1.35) + rect(560, 360, 24, 250, '#a9794a', 2) + thin(260, 420, 820, 420, '#77778a', 5) + thin(260, 510, 820, 510, '#77778a', 5) + drongo(470, 372, 1.15) + L(300, 200, 'the empty skin', 29, a='start') + path('M292,195 Q250,200 222,220', 'none', 4) + circ(700, 110, 48, Y)
put('story.3', b, '#fdebc8')
b = ''.join(dot((k * 173) % 800, (k * 61) % 200, 2.5, W) for k in range(40)) + ''.join(rect(x, -10, 100, 440, '#5d4026', 0) for x in (90, 350, 610)) + rect(-10, 420, 820, 200, '#4a3420', 0)
b += ''.join(nymph(x, y, .55, -90) for x, y in ((120, 80), (165, 150), (115, 220), (165, 290), (120, 360), (380, 60), (425, 130), (378, 190), (424, 260), (380, 330), (428, 385), (640, 90), (686, 160), (638, 230), (684, 300), (640, 370)))
b += ''.join(el(x, y, 13, 6, '#1c120a') for x, y in scatter(30, 20, 450, 760, 130, 48, 9)) + nymph(250, 480, .55, 0) + nymph(540, 500, .55, 0) + rect(660, 490, 90, 60, '#b9c0cc', 4) + el(705, 490, 45, 9, '#8f96a4') + ''.join(f'<polygon points="{x},{y} {x+d-60},60 {x+d+60},60" fill="#ffe9a0" opacity=".22"/>' for x, y, d in ((280, 440, -140), (560, 440, 100))) + g(rect(-9, 0, 18, 40, '#c9ced8', 3), 280, 440, 1, -20) + g(rect(-9, 0, 18, 40, '#c9ced8', 3), 560, 440, 1, 15)
put('story.5', b, '#141c3c')

# ================= steps
put('setup.g1.0', g(''.join(rect(130 - k * 5, 120 - k * 5, 250, 340, W, 10) for k in range(6, 0, -1)), 30, 30) + L(250, 210, 'Clue 1', 30) + L(250, 300, 'Clue 2', 30) + L(250, 390, 'Clue 3', 30) + table(470, 150, ('player 1', 'player 2'), ('', '', ''), (150, 150), 76) + L(620, 130, 'points', 28))
put('setup.g1.1', rect(120, 60, 360, 480, W, 12) + L(300, 110, 'Clue 1', 30) + ''.join(thin(160, y, 440, y, '#8f8f98', 5) for y in (145, 175)) + rect(90, 215, 420, 290, '#fbe08a', 4) + L(300, 360, 'Clue 2 and Clue 3', 28) + L(300, 395, 'covered', 28) + ''.join(L(650, y, t, 30) for y, t in ((130, '3 points'), (300, '2 points'), (440, '1 point'))) + L(650, 165, 'after Clue 1', 25) + L(650, 335, 'after Clue 2', 25) + L(650, 475, 'after Clue 3', 25))
put('setup.g1.2', el(210, 200, 170, 130, W) + el(590, 200, 170, 130, W) + L(210, 208, 'breeds once', 28) + L(590, 195, 'breeds many', 28) + L(590, 227, 'times', 28) + ''.join(g(rect(-45, -110, 90, 130, '#dfe9fa', 8), 400, 520, 1, r) for r in (-48, -32, -16, 0, 16, 32, 48)))
chit = lambda x, y, t: rect(x - 42, y - 34, 84, 68, W, 4) + L(x, y + 11, t, 30)
put('setup.g2.0', L(200, 60, 'your 10 cicadas', 27) + beans(10, 110, 110, 190, 110, 46, 5, 1.5) + L(580, 60, "birds' meal chart,", 27) + rect(480, 120, 200, 130, '#dfe9fa', 4) + L(580, 92, 'face down', 27) + L(400, 350, 'the years you can choose', 27) + ''.join(chit(85 + k * 105, 430, str(12 + k)) for k in range(7)))
put('setup.g2.1', beans(10, 70, 90, 190, 110, 46, 5, 1.5) + beans(10, 540, 90, 190, 110, 46, 6, 1.5) + L(165, 270, 'player 1', 27) + L(635, 270, 'player 2', 27) + rect(210, 350, 120, 96, '#dfe9fa', 5) + rect(470, 350, 120, 96, '#dfe9fa', 5) + L(400, 510, 'two secret years, face down', 28))
put('setup.g2.2', table(110, 60, ('round', 'year I chose', 'cicadas left of 10'), ('1', '2', '3', '4', '5', '6', 'total'), (120, 200, 270), 60))
put('setup.e1.0', rect(-10, 60, 820, 560, '#e9cfa4', 0) + towel(40, 120, 420, 380) + L(250, 550, 'bath towel, spread flat', 26) + plate(620, 210, 130, 52) + beans(26, 555, 182, 130, 50, 22, 2, .9) + L(620, 300, '100 rajma', 26) + tumbler(560, 410, 1.1) + L(560, 510, 'tumbler', 26) + timer(700, 400) + L(700, 510, '10 seconds', 26))
b = L(400, 46, 'Plan A: ten each evening', 30)
for k in range(6): b += towel(25 + k * 128, 80, 112, 130) + beans(10, 47 + k * 128, 98, 68, 94, 24, k + 1, .62) + L(81 + k * 128, 240, str(k + 1), 25)
b += L(400, 320, 'Plan B: all sixty on one evening', 30)
for k in range(6): b += towel(25 + k * 128, 355, 112, 130) + (beans(60, 42 + k * 128, 366, 78, 108, 12, 7, .36) if k == 0 else '') + L(81 + k * 128, 515, str(k + 1), 25)
put('setup.e1.1', b + L(400, 570, 'the numbers are the six evenings', 25))
put('setup.e1.3', rect(-10, -10, 820, 640, '#e9cfa4', 0) + towel(40, 60, 560, 440) + beans(60, 85, 85, 470, 390, 46, 11, 1.1) + tumbler(700, 200, 1.1) + L(700, 300, 'tumbler', 26) + timer(700, 400) + L(320, 555, '60 rajma', 30))
b = ''
for k, (c, w) in enumerate(((5, 120), (10, 120), (20, 130), (40, 150), (80, 170))):
    x = (20, 152, 284, 426, 588)[k]; b += towel(x, 170, (w if k < 4 else 192) - 2, 250) + beans(c, x + 22, 190, (w if k < 4 else 192) - 46, 210, 30 if c < 30 else 20, k + 20, .7 if c < 50 else .5) + L(x + w / 2, 470, str(c), 32)
put('setup.e1.4', L(400, 90, 'Five crowds, 10 seconds for each', 31) + b + L(400, 540, 'rajma on the towel', 27))
put('setup.e1.5', table(20, 70, ('crowd', 'eaten', 'share'), ('5', '10', '20', '40', '80'), (100, 100, 130), 72) + axes(440, 480, 780, 90) + L(430, 60, 'number eaten', 26, a='start') + ''.join(L(440 + v * 3.9 + (4 if v == 10 else 0), 512, str(v), 23) + thin(440 + v * 3.9, 476, 440 + v * 3.9, 486) for v in (10, 20, 40, 80)) + L(456, 512, '5', 23) + thin(459.5, 476, 459.5, 486) + ''.join(L(428, 488 - v * 17, str(v), 23, a='end') + thin(434, 480 - v * 17, 446, 480 - v * 17) for v in (0, 5, 10, 15, 20)) + L(600, 556, 'rajma put out (crowd)', 26))
put('setup.e1.6', L(195, 60, 'our model', 31) + L(605, 60, 'a real forest', 31) + towel(50, 290, 300, 200) + beans(16, 85, 315, 230, 150, 40, 4) + hand(200, 215, 1.05) + rect(470, 90, 90, 420, BR, 3) + ''.join(cicada(x, y, .5) for x, y in ((495, 140), (535, 200), (495, 260), (535, 330), (495, 400), (535, 460))) + bird(660, 290, 1.2, flip=True) + q(400, 320, 90))
cup = lambda x, t, y=330, c='#bfe3f5': tumbler(x, y, 1.25, c, False) + rect(x - 62, y + 66, 124, 46, W, 3) + L(x, y + 99, t, 27)
b = ''.join(cup(x, t) for x, t in ((110, '10'), (300, '100'), (490, '1,000'), (680, '10,000')))
b += ''.join(path(f'M{x+20},262 Q{x+95},170 {x+165},256', 'none', 6) + poly([(x + 172, 266), (x + 148, 252), (x + 172, 238)], INK) + L(x + 95, 180, '1 spoon', 25) for x in (110, 300, 490)) + ar(110, 145, 110, 262) + L(110, 100, '1 spoon of', 25) + L(110, 130, 'the smell', 25)
put('setup.e2.0', b + L(400, 510, '9 spoons of water in every cup first', 28) + L(400, 555, 'rinse the spoon each time', 27))
put('setup.e2.1', tumbler(400, 340, 2.2, '#bfe3f5', False) + wave(350, 205) + wave(400, 190) + wave(450, 205) + rect(330, 460, 140, 56, W, 3) + L(400, 499, '10', 32) + L(400, 80, 'the smell of your home stream', 30))
put('setup.e2.2', ''.join(katori(x, 330, 1.7, '#e6f4fb') + q(x, 230, 70) for x in (140, 400, 660)) + L(400, 90, 'Which one is your home stream?', 31) + L(400, 480, '3 spoons of liquid in each', 28) + L(400, 520, 'one mixture, two plain water', 28))
put('setup.e2.3', table(60, 110, ('cup', 'try 1', 'try 2', 'try 3', 'right of 3'), ('10,000', '1,000', '100', '10'), (140, 120, 120, 120, 180), 80) + L(400, 70, 'weakest cup first', 28) + check(260, 560) + L(286, 569, 'right', 27, a='start') + X(460, 560, 13) + L(486, 569, 'wrong', 27, a='start'))
put('setup.e2.4', f'<rect width="800" height="600" fill="#cfe8b8"/>' + ''.join(path(d, 'none', w, c) for w, c in ((118, INK), (110, B)) for d in ('M820,300 L440,300 Q300,290 -20,110', 'M820,300 L440,300 Q300,310 -20,500')) + fish(590, 300, 1.1, '#c9ced8', True) + q(150, 210, 80, '#8a1f10') + q(150, 430, 80, '#8a1f10') + L(590, 420, 'Which way is home?', 29))
put('setup.a1.0', L(400, 60, 'Who spends most of life growing up?', 30) + person(90, 290, 1.1) + calf(250, 300, 1.05) + hen(420, 300, 1.1) + cicada(560, 280, 1.05) + mayfly(715, 290, .9) + ''.join(L(x, 430, t, 26) for x, t in ((90, 'human'), (255, 'elephant'), (420, 'hen'), (560, 'cicada'), (705, 'mayfly'))) + q(400, 540, 80))
put('setup.a1.1', strips(True, 50, 76) + ruler(70, 450, 20, 28) + L(350, 540, '20 cm long, 1 cm wide', 28))
put('setup.a1.2', L(400, 60, 'The human strip', 31) + rect(70, 250, 660, 60, W, 2) + ruler(70, 320, 20, 33) + ''.join(L(70 + k * 33, 392, str(k), 24) for k in (0, 5, 10, 15, 20)) + L(70, 190, 'life starts', 26, a='start') + L(730, 190, '70 years', 26, a='end') + thin(70, 205, 70, 250) + thin(730, 205, 730, 250) + L(400, 500, 'Where is 14 years?', 31))
put('setup.a1.3', ''.join(rect(60, 110 + i * 110, 560, 56, W, 2) + L(640, 148 + i * 110, t, 28, a='start') for i, t in enumerate(('hen', 'cicada', 'mayfly'))) + pencil(360, 500, B, -12, 1.5))
put('setup.a1.4', ''.join(g(rect(-220, -18, 440, 36, W, 2), x, y, 1, r) for x, y, r in ((300, 120, -14), (470, 150, 22), (380, 230, 6), (280, 250, 30), (500, 270, -20))) + ar(110, 440, 690, 440) + L(110, 495, 'smallest', 28) + L(110, 527, 'coloured part', 26) + L(690, 495, 'biggest', 28) + L(690, 527, 'coloured part', 26))
D = '#ecc98c'
b = plate(330, 430, 290, 100) + ''.join(path(f'M{330+k},300 q{k*.16:.0f},60 {k*.3:.0f},120', 'none', 20) + path(f'M{330+k},300 q{k*.16:.0f},60 {k*.3:.0f},120', 'none', 13, D) for k in (-150, -112, -74, -36, 36, 74, 112, 150)) + path('M150,310 Q150,90 330,90 Q510,90 510,310 Q420,335 330,310 Q240,335 150,310Z', D) + rect(308, 312, 44, 76, D, 12)
put('setup.a2.0', b + L(620, 180, 'bell', 29, a='start') + thin(505, 180, 610, 172) + L(590, 290, '8 tentacles', 27, a='start') + thin(500, 340, 580, 285) + L(590, 360, 'mouth tube', 27, a='start') + thin(354, 352, 580, 352), '#f6ead2')
put('setup.a2.2', plate(400, 460, 300, 100) + ''.join(path(f'M{400+k*.3:.0f},190 Q{400+k*.7:.0f},120 {400+k},95', 'none', 20) + path(f'M{400+k*.3:.0f},190 Q{400+k*.7:.0f},120 {400+k},95', 'none', 13, D) for k in (-100, -60, -20, 20, 60, 100)) + rect(365, 170, 70, 290, D, 26) + el(400, 455, 90, 30, D) + circ(345, 290, 27, D) + circ(457, 350, 27, D) + L(540, 120, 'tentacles', 27, a='start') + thin(500, 110, 532, 112) + L(520, 290, 'small lump', 27, a='start') + thin(484, 342, 530, 300) + L(210, 300, 'small lump', 27) + L(600, 360, 'stuck down', 27, a='start') + thin(482, 448, 592, 356), '#f6ead2')
def ring5(num=True):
    p = [(400 + 250 * math.sin(k * 2 * math.pi / 5), 320 - 200 * math.cos(k * 2 * math.pi / 5)) for k in range(5)]; b = ''
    for k, (x, y) in enumerate(p):
        x2, y2 = p[(k + 1) % 5]; a = math.hypot(x2 - x, y2 - y); ux, uy = (x2 - x) / a, (y2 - y) / a
        b += ar(x + ux * 100, y + uy * 62, x2 - ux * 100, y2 - uy * 62)
    return b + ''.join(rect(x - 85, y - 40, 170, 80, W, 10) + L(x - 66, y - 10, str(k + 1), 25) for k, (x, y) in enumerate(p))
put('setup.a2.3', ring5() + L(400, 345, 'a step backwards?', 28, R))
put('ws.ws-core.9', ring5())
chana = lambda x, y, s=1: g(path('M-13,-4 Q-10,-15 2,-14 L12,-20 Q12,-10 15,-4 Q17,14 0,14 Q-17,14 -13,-4Z', '#d9a860', 3) + path('M0,-10 Q-5,0 0,10', 'none', 2.5), x, y, s)
put('setup.a3.0', circ(290, 260, 120, D) + ruler(170, 410, 3, 80) + L(290, 500, 'ball of dough, 3 cm', 28) + chana(600, 300, 1.9) + L(600, 500, 'one dry chana', 28))
put('setup.a3.2', el(210, 300, 120, 95, D) + L(210, 450, 'the rest of the dough', 26) + chana(440, 300, 2) + L(440, 450, 'chana', 26) + ''.join(el(x, 300, 27, 24, D) for x in (560, 640, 720)) + L(640, 450, 'first small eggs', 26))
put('setup.a3.3', f'<rect x="400" width="400" height="600" fill="{B}"/>' + path('M60,420 Q200,520 340,420 Q320,380 200,384 Q80,380 60,420Z', BR) + bird(200, 320, 1.9) + L(200, 560, 'guards her nest', 28) + fish(560, 190, 1.2) + ''.join(dot(x, y, 5, O) for x, y in scatter(60, 480, 260, 290, 210, 22, 8)) + L(600, 560, 'eggs drift away', 28) + thin(400, 0, 400, 600) + L(400, 60, '') + L(200, 70, 'Which eggs for her?', 28) + L(600, 70, 'And for her?', 28))
put('setup.a4.0', L(150, 60, 'day one', 29) + L(620, 60, 'a quarter of life later', 29) + calf(140, 180, 1.2) + L(140, 290, '100 elephants', 27) + fish(150, 410, .9) + L(140, 480, '100 fish', 27) + ar(270, 180, 520, 180) + ar(270, 410, 520, 410) + q(640, 215, 110) + q(640, 445, 110))
AX = axes(130, 480, 770, 50) + ''.join(thin(124, 480 - v * 3.9, 136, 480 - v * 3.9) + L(112, 489 - v * 3.9, str(v), 23, a='end') for v in range(0, 101, 10)) + ''.join(thin(130 + k * 145, 474, 130 + k * 145, 486) + L(130 + k * 145, 514, t, 23) for k, t in enumerate(('start', 'quarter', 'half', '3 quarters', 'end'))) + L(440, 562, 'age, as a part of the longest life', 26) + L(160, 46, 'number still alive', 25, a='start')
put('setup.a4.1', AX)
put('setup.a4.2', AX + dashed([(275, 480), (275, 246)], R, 4) + dashed([(130, 246), (275, 246)], R, 4) + dot(275, 246, 11, R) + L(300, 400, '1: along to the age', 26, a='start') + L(300, 255, '2: up to the number', 26, a='start') + L(300, 290, '(here: quarter, 60)', 25, a='start'))
put('ws.ws-stretch.10', axes(110, 480, 760, 70) + ''.join(thin(104, 480 - v * 3.8, 116, 480 - v * 3.8) + L(94, 489 - v * 3.8, str(v), 24, a='end') for v in range(0, 101, 20)) + L(140, 54, 'number still alive', 26, a='start') + L(110, 516, 'start', 25) + L(700, 516, 'end of life', 25) + L(420, 562, 'age', 27))
put('setup.a4.3', ''.join(rect(x - 80, 80, 160, 130, W, 8) + L(x, 168, t, 60) for x, t in ((140, 'A'), (400, 'B'), (660, 'C'))) + calf(130, 400, 1.2) + bird(400, 400, 1.2) + fish(670, 400, 1) + L(140, 510, 'elephants', 27) + L(400, 510, 'small birds', 27) + L(660, 510, 'fish', 27) + q(400, 300, 70))
strip = lambda x, y, w=360, h=42, r=0: g(rect(0, -h / 2, w, h, '#f6e3a0', 4), x, y, 1, r)
put('setup.a5.0', strip(200, 110) + strip(200, 190) + strip(200, 270) + ruler(200, 330, 6, 60) + L(380, 430, 'each about 6 cm long', 28) + L(380, 470, 'and as thick as a pencil', 28))
put('setup.a5.1', ''.join(tumbler(x, 270, 2, '#bfe3f5', False) + f'<g opacity=".9">{g(rect(-8, -60, 16, 130, "#f6e3a0", 3), x, 290, 1, 12)}</g>' + rect(x - 88, 395, 176, 50, W, 3) + L(x, 430, t, 26) + L(x, 490, u, 25) for x, t, u in ((140, 'plain', 'no salt'), (400, 'sea', '1 teaspoon'), (660, 'very salty', '4 teaspoons'))) + L(400, 90, 'one strip in each', 29))
put('setup.a5.2', circ(400, 280, 190, W) + path('M400,280 L400,100 A180,180 0 1 1 244,370 Z', '#cfeaf8', 3) + ''.join(thin(400 + 165 * math.sin(k * math.pi / 6), 280 - 165 * math.cos(k * math.pi / 6), 400 + 182 * math.sin(k * math.pi / 6), 280 - 182 * math.cos(k * math.pi / 6), INK, 5) for k in range(12)) + thin(400, 280, 400, 120, INK, 7) + L(470, 330, '40 minutes', 29) + L(400, 540, 'the blue part is how long to wait', 27))
put('setup.a5.3', path('M40,210 L190,210 L190,290 L40,290Z', '#b97a4c') + path('M150,196 q50,6 60,30 q-10,14 -50,10', '#b97a4c') + strip(190, 250, 400) + path('M600,262 Q612,340 560,430', 'none', 5, R, 'stroke-dasharray="12 10"') + q(650, 400, 80) + L(400, 130, 'Hold one end. How far does the other droop?', 27))
put('setup.a5.4', ''.join(dot(x, y, 7, W) for x, y in scatter(110, 30, 90, 740, 440, 42, 3) if not (230 < x < 570 and 210 < y < 390)) + fish(400, 300, 1.9, Y) + q(400, 170, 80, W) + L(400, 60, 'a fish in the salty sea', 30, W) + L(400, 570, 'white dots = salt', 27, W), '#2f7fb4')
def seed(x, y, s=1, hole=False, eggs=False): return g(el(0, 0, 70, 52, '#8aa84a') + el(52, 0, 7, 16, W) + (circ(-8, -8, 17, '#33261a') if hole else '') + (el(-26, -18, 9, 6, W) + el(2, -30, 9, 6, W) if eggs else ''), x, y, s)
def lens(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="12"/><circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".18"/>' + line([(x + r * .74, y + r * .74), (x + r * 1.3, y + r * 1.3)], 18)
put('setup.p1.1', seed(260, 250, 1.7, eggs=True) + lens(260, 250, 165) + L(250, 520, 'two eggs on one seed', 27) + katori(630, 330, 1.7) + ''.join(el(x, y, 11, 8, '#8aa84a', extra='style="stroke-width:2"') for x, y in scatter(20, 562, 296, 136, 20, 15, 4)) + L(630, 440, '20 seeds with eggs', 27))
put('setup.p1.2', circ(150, 250, 70, Y) + ''.join(thin(240, y, 330, 250 + (y - 250) * .5, '#f2a516', 6) for y in (200, 250, 300)) + seed(470, 250, 1.5) + lens(470, 250, 150) + q(470, 275, 70, W) + L(150, 380, 'light', 28) + L(420, 530, 'Is there a dark patch under the skin?', 28))
put('setup.p1.3', seed(210, 250, 1.9, hole=True) + L(210, 430, 'one round hole', 28) + table(450, 130, ('what', 'how many'), ('holes', 'adults'), (150, 160), 90))
put('setup.p1.4', rect(290, 90, 220, 130, W, 8) + rect(290, 290, 220, 130, W, 8) + thin(250, 255, 550, 255, INK, 8) + L(560, 165, 'holes today', 28, a='start') + L(560, 365, 'eggs on day 5', 28, a='start') + seed(130, 155, .9, hole=True) + seed(130, 355, .9, eggs=True))
put('setup.c1.0', rect(40, 480, 720, 50, '#c9ced8', 6) + L(400, 575, 'tray', 27) + books(330, 480, 250, 190) + katori(330, 222, 1.25, B) + path('M400,212 Q436,230 436,478', 'none', 20, B) + thin(590, 230, 590, 480, INK, 5) + thin(570, 230, 610, 230, INK, 5) + thin(570, 480, 610, 480, INK, 5) + L(620, 365, '12 cm', 31, a='start') + L(330, 130, 'top pool', 28))
put('setup.c1.1', rect(40, 500, 720, 40, '#c9ced8', 6) + books(230, 500, 240, 180) + books(500, 500, 160, 180) + katori(230, 250, 1.5, B) + katori(500, 330, 1.5, B) + path('M300,232 L400,250 L404,262 L300,246Z', '#e8ecf2') + path('M396,258 Q420,268 424,306', 'none', 12, B) + L(330, 200, 'foil spout', 26, a='start') + thin(150, 228, 90, 228, INK, 3) + thin(640, 228, 690, 228, INK, 4) + thin(600, 308, 690, 308, INK, 4) + dashed([(310, 228), (690, 228)], INK, 3) + ar(665, 236, 665, 304, R, 4) + L(700, 262, '3 cm', 28, a='start') + L(700, 294, 'at most', 24, a='start'))
put('setup.c1.2', rect(60, 40, 680, 500, W, 4) + katori(170, 130, 1, B) + L(170, 80, 'top pool', 26) + thin(90, 480, 710, 480, INK, 6) + L(560, 520, 'bottom', 26) + ar(640, 300, 640, 118, INK, 4) + ar(640, 300, 640, 474, INK, 4) + L(628, 310, '12 cm', 27, a='end') + q(400, 340, 110))
def homes(x, k):
    b = rect(x, 90, 240, 380, ('#e9cfa4', '#dff0c8', '#24486e')[k], 10)
    if k == 0: b += el(x + 120, 330, 95, 50, B) + ''.join(path(d, 'none', 4, '#9a7448') for d in (f'M{x+20},180 l50,40 l60,-20 l60,40', f'M{x+70},220 l-10,50', f'M{x+40},440 l60,-20 l70,24'))
    if k == 1: b += tree(x + 70, 430, 1.2) + tree(x + 175, 430, 1.1) + bird(x + 70, 180, .6) + bird(x + 170, 200, .6)
    if k == 2: b += path(f'M{x+4},400 q60,-26 116,0 q60,24 116,-6 l0,70 l-232,0z', '#8a7a68') + el(x + 70, 395, 26, 16, '#6a6a78') + el(x + 170, 405, 34, 20, '#6a6a78')
    return b
put('setup.c2.0', ''.join(homes(20 + k * 260, k) + L(140 + k * 260, 65, f'Home {k+1}', 29) + L(140 + k * 260, 510, t, 25) + L(140 + k * 260, 542, t2, 25) for k, (t, t2) in enumerate((('rain pool,', 'dry for 8 months'), ('forest with', 'hungry birds'), ('deep, cold', 'sea floor')))))
put('setup.c2.1', rect(60, 120, 680, 80, W, 3) + L(60, 100, 'life starts', 26, a='start') + L(740, 100, 'life ends', 26, a='end') + ''.join(L(70, 290 + k * 70, t, 28, a='start') + thin(330, 296 + k * 70, 730, 296 + k * 70, INK, 3) for k, t in enumerate(('eggs', 'care', 'young stage', 'breeding'))))
put('setup.c2.2', homes(20, 0) + homes(540, 1) + ar(290, 280, 510, 280, INK, 9) + q(400, 220, 90) + L(140, 520, 'your home', 28) + L(660, 520, 'another home', 28) + L(400, 350, 'move your', 27) + L(400, 382, 'animal', 27))

# ================= worksheets
put('ws.ws-core.13', smap() + circ(112, 130, 34, W) + L(112, 142, 'A', 36) + circ(700, 480, 34, W) + L(700, 492, 'B', 36) + L(390, 215, 'lake', 27, a='start') + L(360, 420, 'river', 27) + L(700, 560, 'sea', 29))
put('ws.ws-challenge.7', rs(0, False))
put('ws.ws-challenge.13', curve() + path('M130,110 Q140,455 200,466 L710,476', 'none', 8, R) + circ(215, 250, 30, W) + L(215, 262, 'A', 34) + thin(186, 260, 152, 280) + circ(520, 400, 30, W) + L(520, 412, 'B', 34) + thin(520, 430, 520, 466))

# ================= things needed
def sciss(x, y, s=1): return g(line([(-10, 30), (30, -50)], 8) + line([(10, 30), (-30, -50)], 8) + ''.join(f'<circle cx="{k}" cy="46" r="16" fill="none" stroke="{R}" stroke-width="8"/>' for k in (-20, 20)), x, y, s)
def jug(x, y): return path(f'M{x-34},{y-46} h66 l-6,92 h-54z', B) + path(f'M{x+30},{y-26} q36,6 24,50 h-26')
def note(x, y): return rect(x - 36, y - 46, 72, 92, '#4a7cc4', 5) + rect(x - 26, y - 38, 54, 76, W, 2) + ''.join(thin(x - 18, y + k, x + 20, y + k, '#8f8f98', 3) for k in (-20, 0, 20))
I = {'paper': lambda x, y: paper(x - 34, y - 46, 68, 92), 'squared paper': lambda x, y: paper(x - 42, y - 46, 84, 92) + ''.join(thin(x - 42 + k * 12, y - 46, x - 42 + k * 12, y + 46, '#7cc4ee', 1.5) + thin(x - 42, y - 46 + k * 13, x + 42, y - 46 + k * 13, '#7cc4ee', 1.5) for k in range(1, 7)),
 'pencil': lambda x, y: pencil(x, y), 'colour pencil': lambda x, y: pencil(x, y, B), 'colour pencils': lambda x, y: pencil(x, y - 34, R, -12) + pencil(x, y - 8, G, -12) + pencil(x, y + 18, B, -12), 'ruler': lambda x, y: ruler(x - 66, y - 22, 11, 12), 'scissors': lambda x, y: sciss(x, y - 8, .78),
 'dough': lambda x, y: circ(x, y, 40, D), 'plate': lambda x, y: plate(x, y, 66, 30), '2 plates': lambda x, y: plate(x, y - 20, 62, 26) + plate(x, y + 20, 62, 26), 'toothpick': lambda x, y: line([(x - 46, y + 18), (x + 46, y - 18)], 5, 'stroke="#a9794a"'), 'one chana': lambda x, y: chana(x, y, 1.6), 'notebook': note,
 'potato': potato, 'knife': lambda x, y: path(f'M{x-20},{y-8} L{x+62},{y-8} Q{x+56},{y+14} {x-20},{y+12}Z', '#e8ecf2') + rect(x - 64, y - 10, 46, 22, BR, 6), 'chopping board': lambda x, y: rect(x - 60, y - 34, 120, 68, '#e0b982', 10) + circ(x + 44, y, 7, W), '3 tumblers': lambda x, y: ''.join(tumbler(x + k, y, .7) for k in (-50, 0, 50)), 'salt': lambda x, y: path(f'M{x-50},{y+22} Q{x},{y-64} {x+50},{y+22}Z', W) + el(x, y + 24, 62, 14, '#e8ecf2'),
 'teaspoon': lambda x, y: spoon(x, y), 'paper slips': lambda x, y: g(rect(-44, -14, 88, 28, W, 2), x, y - 16, 1, -8) + g(rect(-44, -14, 88, 28, W, 2), x, y + 18, 1, 6), 'cloth': lambda x, y: path(f'M{x-54},{y-34} q54,16 108,0 q-10,34 0,68 q-54,-14 -108,0 q10,-34 0,-68Z', '#f4b6c6'), 'peeler': lambda x, y: g(rect(-58, -10, 62, 20, R, 8) + path('M4,-12 h48 q10,12 0,24 h-48', 'none', 5), x, y, 1, -15),
 'rajma': lambda x, y: plate(x, y + 8, 66, 30) + beans(14, x - 32, y - 6, 64, 26, 15, 3, .8), 'bath towel': lambda x, y: towel(x - 60, y - 42, 120, 84), 'tumbler': lambda x, y: tumbler(x, y, .95), 'timer': lambda x, y: timer(x, y, '0:10', .85),
 'strong smell': lambda x, y: rect(x - 24, y - 24, 48, 70, '#8a5a30', 8) + rect(x - 12, y - 50, 24, 26, Y, 4) + rect(x - 18, y, 36, 24, W, 2), '3 katoris': lambda x, y: ''.join(katori(x + k, y, .52) for k in (-62, 0, 62)), '4 cups': lambda x, y: ''.join(tumbler(x + k, y, .55, None, False) for k in (-60, -20, 20, 60)), 'jug of water': jug,
 'beetles, seeds': lambda x, y: seed(x - 20, y, .8, hole=True) + el(x + 50, y + 4, 15, 11, '#7a4a28') + circ(x + 67, y + 4, 6, '#7a4a28'), '60 clean seeds': lambda x, y: plate(x, y + 8, 66, 30) + ''.join(el(a, c, 7, 5, '#8aa84a', extra='style="stroke-width:1.5"') for a, c in scatter(26, x - 36, y - 6, 72, 28, 11, 5)), 'clear jar': lambda x, y: rect(x - 34, y - 34, 68, 82, '#f4fbff', 10) + rect(x - 30, y - 50, 60, 18, '#c9ced8', 4), 'katori': lambda x, y: katori(x, y), 'thin cloth': lambda x, y: path(f'M{x-54},{y-34} q54,16 108,0 q-10,34 0,68 q-54,-14 -108,0 q10,-34 0,-68Z', '#f4b6c6'), 'rubber bands': lambda x, y: ''.join(f'<ellipse cx="{x+k}" cy="{y}" rx="34" ry="24" fill="none" stroke="{R}" stroke-width="6"/>' for k in (-20, 20)), 'hand lens': lambda x, y: lens(x - 12, y - 12, 32).replace('stroke-width="12"', 'stroke-width="7"').replace('18', '10'),
 'books or boxes': lambda x, y: books(x, y + 46, 92, 110), 'katoris': lambda x, y: katori(x, y + 14, .8) + katori(x, y - 10, .8), 'foil': lambda x, y: poly([(x - 50, y + 34), (x - 36, y - 36), (x + 54, y - 30), (x + 42, y + 38)], '#dfe5ee') + thin(x - 20, y - 10, x + 30, y - 16, W, 6), 'big tray': lambda x, y: rect(x - 64, y - 36, 128, 72, '#c9ced8', 10) + rect(x - 48, y - 22, 96, 44, '#e8ecf2', 6)}
def things(k, *names):
    c = 4 if len(names) > 6 else 3; r = math.ceil(len(names) / c); b = rect(20, 20, 760, 560, '#f3dcb4', 16)
    for i, t in enumerate(names):
        row = names[i // c * c:i // c * c + c]; x = 400 + (i % c - (len(row) - 1) / 2) * 740 / c; y = 300 + (i // c - (r - 1) / 2) * 540 / r
        b += I[t](round(x), round(y - 16)) + L(x, y + 66, t, 25 if c == 3 else 23)
    put('flow.' + k, b)
things('a1', 'paper', 'ruler', 'pencil', 'scissors', 'colour pencil')
things('a2', 'dough', 'plate', 'toothpick', 'paper', 'pencil')
things('a3', 'dough', '2 plates', 'one chana', 'notebook', 'pencil')
things('a4', 'squared paper', 'colour pencils', 'pencil')
things('a5', 'potato', 'knife', 'peeler', 'chopping board', '3 tumblers', 'salt', 'teaspoon', 'ruler', 'paper slips', 'pencil', 'cloth')
things('e1', 'rajma', 'bath towel', 'tumbler', 'timer', 'notebook', 'pencil', 'ruler')
things('e2', 'strong smell', '3 katoris', '4 cups', 'teaspoon', 'jug of water', 'paper slips', 'pencil', 'notebook')
things('p1', 'beetles, seeds', '60 clean seeds', 'clear jar', 'katori', 'thin cloth', 'rubber bands', 'hand lens', 'notebook', 'pencil')
things('c1', 'books or boxes', 'katoris', 'foil', 'jug of water', 'tumbler', 'ruler', 'big tray')
things('c2', 'paper', 'pencil', 'colour pencils')
print(n, 'drawn')

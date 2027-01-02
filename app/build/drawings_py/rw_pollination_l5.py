"""Drawings for the lesson on pollination, L5: python3 app/build/drawings_py/rw_pollination_l5.py <out dir>   (one <key>.svg each)"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big

D, out = sys.argv[1], {}
BG, PINK, RED, DRED, GREEN, DGREEN, LGREEN, YEL, GOLD, WHITE, PURPLE, BLUE, BROWN, SKIN, STEEL, TAN = '#f7e7c0', '#f29cb7', '#e8483b', '#b3261e', '#7fb54a', '#4f8f2f', '#cfe8a8', '#ffd23f', '#e0a020', '#fffdf5', '#7c5cbf', '#3b82c4', '#8a5a2e', '#c68642', '#c9ced8', '#dcb878'
def put(k, *b): out[k] = f'<rect width="800" height="600" fill="{BG}"/>' + ''.join(b)
def t(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def lab(x, y, s, px, py, size=27, side='l'):  # a label with a line to the thing: side l = text starts at x, r = text ends at x
    a = 'start' if side == 'l' else 'end'
    return thin(x - 8 if side == 'l' else x + 8, y - 9, px, py, INK, 2.5) + dot(px, py, 4.5) + t(x, y, s, size, a=a)
def arr(x1, y1, x2, y2, col=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 9 + w * 1.6
    bx, by = x2 - h * .8 * math.cos(a), y2 - h * .8 * math.sin(a)
    p = [(x2, y2)] + [(x2 - h * math.cos(a + s * .5), y2 - h * math.sin(a + s * .5)) for s in (1, -1)]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def arc(x1, y1, cx, cy, x2, y2, col=RED, w=6):
    a = math.atan2(y2 - cy, x2 - cx)
    return path(f'M{x1},{y1} Q{cx},{cy} {x2 - 12 * math.cos(a):.0f},{y2 - 12 * math.sin(a):.0f}', w=w, col=col) + arr(x2 - 14 * math.cos(a), y2 - 14 * math.sin(a), x2, y2, col, w)
def grain(x, y, r=11, kind='spiky', f=YEL):
    b = ''
    if kind == 'spiky': b = ''.join(thin(x + r * .8 * math.cos(a), y + r * .8 * math.sin(a), x + r * 1.45 * math.cos(a), y + r * 1.45 * math.sin(a), INK, max(1.5, r / 12)) for a in [i * math.pi / 6 for i in range(12)])
    return b + circ(x, y, r, f)
def petal(x, y, L, wd, rot, f): return f'<path class="o" d="M0,0 C{-wd},{-L * .45} {-wd * .8},{-L} 0,{-L} C{wd * .8},{-L} {wd},{-L * .45} 0,0Z" fill="{f}" transform="translate({x} {y}) rotate({rot})"/>'
def bee(x, y, s=1, pollen=True):
    b = el(-4, -30, 15, 24, '#dff1fb', -20) + el(20, -30, 15, 24, '#dff1fb', 20) + el(0, 0, 40, 25, YEL)
    b += ''.join(path(f'M{a},{-c} L{a},{c}', w=8, col=INK) for a, c in ((-8, 23), (8, 23), (24, 18))) + circ(-42, 0, 15, INK) + circ(-47, -3, 3.5, '#fff')
    b += ''.join(thin(a, 24, a - 4, 38, INK, 4) for a in (-16, 2, 18)) + thin(-50, -12, -62, -26, INK, 3)
    if pollen: b += ''.join(f'<circle cx="{a}" cy="{c}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>' for a, c in ((-18, 33), (0, 34), (16, 33), (-26, 22)))
    return g(b, x, y, s)
def stamen(x, y, x2, y2, r=13): return thin(x, y, x2, y2, INK, 9) + thin(x, y, x2, y2, WHITE, 5) + el(x2, y2, r, r * .68, YEL, math.degrees(math.atan2(y2 - y, x2 - x)) + 90)
def half(x, y, s=1, st=True, ca=True, col=PINK, ov=True, sep=True, wide=1):  # a flower cut in half; (x, y) is the bottom of the ovary
    b = petal(-22, -62, 250, 78, -38 * wide, col) + petal(22, -62, 250, 78, 38 * wide, col)
    if sep: b += petal(-26, -40, 120, 24, -78, GREEN) + petal(26, -40, 120, 24, 78, GREEN)
    if st: b += stamen(-26, -70, -66, -205) + stamen(26, -70, 66, -205)
    if ca: b += rect(-9, -222, 18, 150, LGREEN, 4) + el(0, -228, 24, 14, RED) + el(0, -44, 42, 48, GREEN) + el(0, -44, 31, 37, '#eef6d8') + (''.join(el(a, c, 9, 7, WHITE) for a, c in ((-14, -58), (14, -58), (-14, -32), (14, -32))) if ov else '')
    else: b += el(0, -50, 34, 24, GREEN)
    return g(thin(0, 0, 0, 80, INK, 14) + thin(0, 0, 0, 80, DGREEN, 9) + b, x, y, s)
def flower(x, y, r, f=PINK, mid=YEL, n=5, rot=0): return ''.join(petal(x, y, r, r * .45, rot + i * 360 / n, f) for i in range(n)) + circ(x, y, r * .26, mid)
def panel(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 14)
def head(s): return t(400, 48, s, 32)
def hib(x, y, s=1):  # hibiscus column, side view, pointing up
    b = petal(-10, 0, 270, 110, -40, RED) + petal(10, 0, 270, 110, 40, RED) + petal(-40, 30, 110, 26, -62, GREEN) + petal(40, 30, 110, 26, 62, GREEN)
    b += el(0, 30, 34, 40, GREEN) + el(0, 30, 24, 30, '#eef6d8') + ''.join(el(a, c, 7, 5, WHITE) for a, c in ((-11, 18), (11, 18), (-11, 38), (11, 38)))
    b += rect(-16, -240, 32, 234, DRED, 8) + rect(-4, -262, 8, 264, '#fbd9d4', 2)
    for i, c in enumerate(range(-225, -70, 26)):
        for d in (-1, 1): b += thin(d * 16, c, d * 42, c - 12, DRED, 4) + circ(d * 46, c - 14, 8, YEL)
    b += ''.join(thin(0, -258, a, -284 - c, DRED, 4) + circ(a, -290 - c, 10, '#ff6b5e') for a, c in ((-36, 0), (-19, 14), (0, 20), (19, 14), (36, 0)))
    return g(b, x, y, s)

# ---- cards
put('expl.0.0', head('A hibiscus cut in half'), hib(275, 440, 1.02), lab(545, 130, '5 stigmas', 314, 144), lab(545, 205, 'petals', 440, 265), lab(545, 285, 'stamens', 325, 272), lab(545, 365, 'style, in the tube', 276, 390), lab(545, 440, 'sepals', 390, 448), lab(545, 510, 'ovary with ovules', 290, 485), t(400, 575, 'stigmas + style + ovary = the carpels', 27))
def pump(x, y, male):
    b = petal(-10, -70, 230, 90, -34, '#ffb92e') + petal(10, -70, 230, 90, 34, '#ffb92e')
    b += (rect(-9, -150, 18, 80, '#ffe9a8', 4) + el(0, -165, 20, 42, YEL)) if male else (rect(-10, -150, 20, 82, LGREEN, 4) + el(-18, -160, 18, 14, '#ff9d2e') + el(18, -160, 18, 14, '#ff9d2e') + circ(0, -30, 46, GREEN) + circ(0, -30, 34, '#eef6d8') + ''.join(el(a, c, 8, 6, WHITE) for a, c in ((-14, -42), (14, -42), (-14, -18), (14, -18), (0, -30))))
    return g(thin(0, 16 if not male else -66, 0, 80, INK, 14) + thin(0, 16 if not male else -66, 0, 80, DGREEN, 9) + b, x, y)
put('expl.1', head('Two kinds of flowers on one pumpkin vine'), panel(25, 80, 365, 495), panel(410, 80, 365, 495), pump(207, 410, True), pump(592, 410, False), t(207, 125, 'male flower', 30), t(592, 125, 'female flower', 30), lab(275, 490, 'anthers', 212, 260, 25), t(95, 535, 'no ovary', 25), lab(640, 530, 'ovary', 612, 395, 25), lab(520, 490, 'stigma', 572, 256, 25, 'r'))
def maize(x, y, s=1, tassel=True, cob=True):
    b = thin(0, 0, 0, -330, INK, 18) + thin(0, 0, 0, -330, GREEN, 12)
    for c, d in ((-40, 1), (-90, -1), (-215, 1), (-255, -1)): b += path(f'M0,{c} Q{d * 70},{c - 90} {d * 150},{c - 10} Q{d * 70},{c - 50} 0,{c - 2}Z', GREEN)
    if tassel: b += ''.join(path(f'M0,-325 Q{a * .5},-380 {a},-425', w=6, col=BROWN) + ''.join(el(a * k, -325 - 100 * k, 5, 8, GOLD) for k in (.45, .65, .85, 1)) for a in (-60, -30, 0, 30, 60))
    if cob: b += path('M8,-120 Q70,-150 62,-235 Q20,-215 8,-120Z', LGREEN) + ''.join(path(f'M60,-232 Q{80 + i * 6},{-268 + i * 8} {98 + i * 5},{-250 + i * 14}', w=3, col='#d9a441') for i in range(5))
    return g(b, x, y, s)
put('expl.1.0', head('One maize plant, two kinds of flowers'), rect(0, 540, 800, 60, TAN, 0), maize(270, 540, 1.08), lab(470, 120, 'tassel: male flowers,', 325, 100), t(470, 152, 'they make pollen', a='start'), lab(470, 275, 'silks', 370, 272), lab(470, 365, 'young cob:', 325, 350), t(470, 397, 'female flowers', a='start'))
put('expl.2', head('A stamen'), path('M330,560 L330,250', w=30, col=INK) + path('M330,560 L330,250', w=23, col=WHITE), el(285, 195, 58, 92, YEL, 8), el(375, 195, 58, 92, YEL, -8), path('M392,130 Q410,195 388,262 Q372,195 392,130Z', BROWN), ''.join(grain(a, c, 9) for a, c in ((392, 165), (390, 200), (389, 235), (432, 215), (455, 255), (440, 300), (475, 320), (425, 345), (470, 375), (440, 410))), lab(530, 140, 'anther (two halves)', 405, 150, 26), lab(530, 215, 'it has split open', 394, 215, 26), lab(530, 345, 'pollen grains', 484, 322), lab(530, 480, 'filament: the stalk', 335, 480, 26))
put('expl.2.0', head('Pollen grains, drawn very large'), circ(145, 290, 88, YEL), circ(400, 290, 78, YEL), grain(400, 290, 78), circ(655, 290, 88, YEL), ''.join(path(d, w=3, col='#9a6b00') for d in ('M590,240 L720,240', 'M568,290 L742,290', 'M590,340 L720,340', 'M610,220 L610,360', 'M655,203 L655,377', 'M700,220 L700,360')), t(145, 455, 'smooth', 30), t(400, 455, 'spiky', 30), t(655, 455, 'net pattern', 30), t(400, 540, 'Real grains are smaller than a full stop.', 27))
def pod_carpel(n=8, filled=(), x=0, y=0):
    b = path('M90,300 Q120,215 300,215 L470,215 Q560,215 590,235 L700,120 L716,134 L615,262 Q560,385 440,385 L300,385 Q120,385 90,300Z', GREEN) + path('M125,300 Q150,245 300,243 L470,243 Q560,245 580,272 Q545,357 440,357 L300,357 Q150,357 125,300Z', '#eef6d8')
    for i in range(n):
        a = 170 + i * 54; b += thin(a, 246, a, 272, DGREEN, 4) + el(a, 288, 16, 19, WHITE)
    return g(b, x, y)
put('expl.3', head("A pea flower's carpel, cut open"), pod_carpel(x=-20, y=45), el(686, 172, 24, 15, RED, 45), lab(560, 125, 'stigma', 672, 166, 27, 'r'), lab(700, 300, 'style', 648, 232), lab(430, 185, 'ovary', 350, 268, 27), lab(330, 520, 'ovules, each on a short stalk', 312, 340, 27), t(400, 575, 'A real one is only about as long as a grain of rice.', 24))
OV = lambda x, y, s=1, mid='': g(path('M-120,-40 Q-130,-175 0,-180 Q130,-175 120,-20 Q110,110 26,150 L10,120 L-10,120 L-26,150 Q-115,110 -120,-40Z', '#f6e3ef') + el(0, -20, 82, 122, WHITE) + mid, x, y, s)
EGG = lambda x, y, r=24: circ(x, y, r, PURPLE) + dot(x, y, r * .35, '#fff')
put('expl.3.0', head('Inside one ovule'), path('M240,150 Q300,110 340,150', w=26, col=INK) + path('M240,150 Q300,110 340,150', w=18, col=GREEN), OV(390, 320, 1.15, EGG(0, 60, 26)), lab(590, 215, 'coat of the ovule', 518, 250, 26), lab(590, 390, 'egg cell', 414, 390), lab(590, 510, 'tiny opening', 396, 486, 26), lab(200, 250, 'stalk', 262, 138, 27, 'r'))
def slice_(x, y, R, n, f, fin, star=False):
    b = ''
    if star: b = poly([(x + (R if i % 2 == 0 else R * .86) * math.sin(i * math.pi / n), y - (R if i % 2 == 0 else R * .86) * math.cos(i * math.pi / n)) for i in range(2 * n)], f)
    else: b = circ(x, y, R, f) + circ(x, y, R * .9, LGREEN)
    for i in range(n):
        a = i * 2 * math.pi / n; cx, cy = x + R * .5 * math.sin(a), y - R * .5 * math.cos(a)
        b += el(round(cx), round(cy), R * (.2 if n > 3 else .3), R * .3, fin, math.degrees(a)) + el(round(x + R * .33 * math.sin(a)), round(y - R * .33 * math.cos(a)), 11, 9, WHITE, math.degrees(a))
        b += t(round(x + R * .62 * math.sin(a)), round(y - R * .62 * math.cos(a)) + 10, str(i + 1), 28)
    return b
put('expl.4', head('Count the chambers'), slice_(210, 290, 165, 5, GREEN, '#eef6d8', True), slice_(590, 290, 165, 3, DGREEN, '#f4fbe4'), t(210, 505, 'bhindi cut across', 29), t(210, 542, '5 chambers = 5 carpels', 26), t(590, 505, 'cucumber cut across', 29), t(590, 542, '3 chambers = 3 carpels', 26))
put('expl.5', head('A bee carries pollen to the next flower'), half(185, 500, .8), half(615, 500, .8), arc(245, 328, 400, 90, 602, 306), bee(415, 165, 1.25), lab(345, 385, 'anther', 238, 342), lab(490, 425, 'stigma', 606, 322, 27, 'r'), t(400, 470, 'two flowers of', 26), t(400, 502, 'the same kind', 26), ''.join(grain(a, c, 7) for a, c in ((601, 310), (616, 307), (629, 311))))
put('expl.5.0', head('The wind carries maize pollen'), rect(0, 540, 800, 60, TAN, 0), maize(150, 540), maize(600, 540), ''.join(dot(a, c, 4.5, GOLD) + f'<circle cx="{a}" cy="{c}" r="4.5" fill="none" stroke="{INK}" stroke-width="1"/>' for a, c in ((230, 130), (262, 165), (300, 140), (330, 200), (370, 170), (290, 230), (400, 240), (440, 205), (350, 290), (470, 290), (420, 340), (380, 410), (500, 370), (455, 440), (320, 380), (510, 250), (540, 480), (400, 500), (300, 470), (693, 288), (702, 306), (470, 530), (350, 530))), arr(240, 85, 420, 85, BLUE, 7), t(330, 72, '', 24), t(440, 95, 'wind', 27, BLUE, 'start'), lab(290, 570, 'most of it lands on the ground', 352, 532, 25), lab(690, 410, 'silks', 698, 308, 26))
def mini(x, y, s=.62, col=PINK): return half(x, y, s, col=col)
put('expl.6', t(400, 44, 'Where does the pollen come from?', 31), panel(15, 75, 245, 505), panel(277, 75, 245, 505), panel(539, 75, 246, 505),
    mini(137, 360, .48), arc(170, 256, 172, 205, 141, 238, w=5), t(137, 470, 'same flower', 26), t(137, 520, 'self-pollination', 27, DRED),
    thin(400, 440, 400, 400, DGREEN, 10), path('M345,345 Q350,400 400,410 Q450,400 456,345', w=10, col=DGREEN), mini(345, 330, .3), mini(456, 330, .3), arc(366, 264, 410, 190, 455, 250, w=5), t(400, 470, 'same plant', 26), t(400, 520, 'self-pollination', 27, DRED),
    thin(605, 420, 605, 340, DGREEN, 9), thin(722, 420, 722, 340, DGREEN, 9), mini(605, 330, .3), mini(720, 330, .3, '#ffbf6b'), arc(626, 264, 675, 190, 719, 250, w=5), t(662, 470, 'two plants', 26), t(662, 520, 'cross-pollination', 27, BLUE))
put('expl.7', panel(15, 70, 380, 515), panel(405, 70, 380, 515), t(205, 48, 'Visited by animals', 31), t(595, 48, 'Uses the wind', 31), half(205, 470, .85), bee(335, 215, .8), el(178, 413, 12, 8, '#8fd3ff'), el(232, 413, 12, 8, '#8fd3ff'), lab(30, 110, 'bright petals', 80, 290, 25, 'l') .replace('x1="22"', 'x1="80"'), lab(225, 570, 'nectar', 234, 414, 25), lab(222, 145, 'sticky stigma', 208, 272, 24), t(95, 570, 'spiky pollen', 25), grain(95, 520, 14),
    thin(595, 560, 595, 330, DGREEN, 10), path('M560,345 Q595,260 630,345 Q595,375 560,345Z', GREEN), ''.join(path(f'M595,320 Q{595 + d * 40},{250} {595 + d * 70},{195}', w=4, col=DRED) + ''.join(thin(595 + d * (30 + k * 10), 268 - k * 18, 595 + d * (30 + k * 10) + e, 250 - k * 18, DRED, 3) for k in range(5) for e in (-16, 16)) for d in (-1, 1)), ''.join(path(f'M{595 + a * .3},345 Q{595 + a},{350} {595 + a},{420}', w=3, col=INK) + el(595 + a, 436, 9, 20, YEL) for a in (-75, -42, 42, 75)), ''.join(dot(a, c, 4.5, GOLD) for a, c in ((700, 400), (725, 430), (745, 385), (715, 470), (755, 455), (735, 500), (690, 480), (765, 420))), lab(500, 130, 'feathery stigmas', 535, 200, 25), t(500, 565, 'hanging anthers', 23) + thin(520, 540, 552, 455, INK, 2.5) + dot(552, 455, 4.5) .replace('text-anchor="end"', 'text-anchor="end"'), t(715, 350, 'light', 25), t(715, 545, 'pollen', 25), t(470, 300, 'no petals,', 25), t(470, 330, 'no nectar', 25))
cells = ''.join(rect(a, c, 52, 128, '#d9efb6', 16) for a in (250, 308, 440, 498) for c in (230, 364, 498))
put('expl.8.0', head('The tube pushes between the cells'), rect(235, 215, 330, 400, '#b9dc86', 10), cells, el(400, 205, 190, 42, '#f5867c'), path('M400,160 Q404,260 398,330 Q394,400 402,505', w=34, col=INK) + path('M400,160 Q404,260 398,330 Q394,400 402,500', w=26, col=YEL), grain(400, 130, 42), circ(401, 455, 8, BLUE), circ(401, 482, 8, BLUE), lab(600, 130, 'pollen grain', 450, 130), lab(600, 215, 'stigma', 570, 208), lab(600, 330, 'pollen tube', 408, 330), lab(600, 430, 'cells of the style', 540, 430, 25), lab(600, 500, '2 male cells', 405, 472), )
def fert(y=0): return OV(330, 290 + y, 1.25, circ(0, -40, 30, '#dfe7ff') + EGG(-4, 62, 27)) + path(f'M330,{600 + y} L330,{425 + y}', w=34, col=INK) + path(f'M330,{600 + y} L330,{422 + y}', w=26, col=YEL)
put('expl.9', head('Fertilisation: two cells join'), g(''.join([OV(330, 285, 1.3, EGG(0, 40, 30)), path('M330,610 L330,430', w=34, col=INK) + path('M330,610 L330,428', w=26, col=YEL), circ(345, 392, 12, BLUE), arr(343, 380, 338, 366, BLUE, 4), circ(330, 470, 12, BLUE), lab(580, 200, 'ovule', 470, 215), lab(580, 335, 'egg cell', 358, 336), lab(580, 405, 'male cell, joining', 358, 393, 27), lab(580, 475, 'second male cell', 343, 471, 27), lab(580, 560, 'tip of the tube', 346, 545, 27), t(20, 500, 'Very small:', 26, a='start'), t(20, 534, 'all this fits on', 26, a='start'), t(20, 568, 'a pinhead.', 26, a='start')]), 45, 62, 0.9))
put('expl.9.0', head('One cell grows into a young plant'), EGG(95, 270, 46), el(270, 245, 34, 30, PURPLE), el(270, 300, 34, 30, PURPLE), ''.join(circ(430 + a, 270 + c, 20, PURPLE) for a, c in ((-34, -18), (0, -36), (34, -18), (-34, 18), (0, 0), (34, 18), (0, 36))), path('M665,355 Q650,300 668,262', w=34, col=INK) + path('M665,355 Q650,300 668,262', w=26, col='#cfe8a8'), el(634, 222, 26, 52, GREEN, -25), el(708, 222, 26, 52, GREEN, 25), arr(155, 272, 215, 272), arr(318, 272, 366, 272), arr(498, 272, 580, 272), t(95, 400, 'fertilised', 26), t(95, 432, 'egg cell', 26), t(270, 400, '2 cells', 26), t(430, 400, 'many cells', 26), '', t(668, 440, 'embryo', 30), lab(712, 372, 'root', 670, 350, 26), t(668, 145, 'first leaves', 26), t(400, 560, 'Each cell divides into two, again and again.', 27))
def pea_(x, y, s, n, full=True, cap=True):
    L = 40 + n * 24; b = path(f'M{-L},0 Q0,{-46} {L},0 Q0,{46} {-L},0Z', GREEN)
    if full: b += path(f'M{-L + 24},0 Q0,{-32} {L - 24},0 Q0,{32} {-L + 24},0Z', '#dff0bb') + ''.join(circ(-L + 64 + i * (2 * L - 128) / (n - 1), 0, 15, '#8cc63f') for i in range(n))
    if cap: b += petal(-L + 6, 0, 40, 10, 50, DGREEN) + petal(-L + 6, 0, 40, 10, 130, DGREEN) + thin(-L, 0, -L - 24, 0, DGREEN, 8)
    return g(b + thin(L - 2, 0, L + 22, -8, BROWN, 4), x, y, s)
put('expl.10', head('From a pea flower to a pea pod'), panel(15, 85, 375, 235), panel(410, 85, 375, 235), panel(15, 340, 375, 235), panel(410, 340, 375, 235), t(45, 122, '1', 30), t(440, 122, '2', 30), t(45, 377, '3', 30), t(440, 377, '4', 30),
    petal(200, 250, 130, 70, -50, '#f7b7cf'), petal(200, 250, 140, 90, 0, '#f29cb7'), petal(200, 250, 130, 70, 50, '#f7b7cf'), el(200, 228, 22, 32, '#fff'), petal(200, 255, 46, 10, -110, GREEN), petal(200, 255, 46, 10, 110, GREEN), thin(200, 258, 200, 275, DGREEN, 8), t(200, 308, 'open flower', 25),
    g(pea_(0, 0, .55, 3, False), 590, 185), petal(520, 250, 50, 22, 70, '#e9a5b8'), petal(650, 262, 50, 22, -60, '#e9a5b8'), t(600, 308, 'petals fall, tiny pod shows', 25), pea_(200, 445, .95, 4, False), t(200, 555, 'the pod grows', 25), pea_(595, 440, .9, 5), '', t(470, 520, 'sepals', 24), thin(475, 498, 468, 458, INK, 2.5), t(725, 520, 'dry style', 24), thin(725, 498, 745, 440, INK, 2.5) , t(597, 558, 'full pod', 25))
def tomato(x, y, r): return el(x, y, r, r * .86, '#e5402f') + ''.join(petal(x, y - r * .7, r * .6, 11, a, DGREEN) for a in (-100, -50, 0, 50, 100))
put('expl.10.0', head('What is left of the flower'), tomato(150, 215, 82), lab(262, 120, 'sepals', 176, 150, 26), t(150, 325, 'tomato', 27), path('M555,160 Q470,230 490,290 Q520,345 580,310 Q650,270 615,165 Q590,140 555,160Z', '#5b2a82'), petal(585, 160, 54, 14, -110, DGREEN), petal(585, 160, 54, 14, 110, DGREEN), petal(585, 160, 50, 14, 170, DGREEN), thin(585, 160, 592, 110, DGREEN, 11), lab(665, 120, 'sepals', 622, 168, 26), t(680, 325, 'brinjal', 27), pea_(185, 455, .95, 5), t(330, 400, 'dry style', 26) + thin(345, 412, 352, 440, INK, 2.5), t(185, 545, 'pea pod', 27),
    path('M450,455 Q470,395 590,400 Q690,410 712,455 Q690,500 590,510 Q470,515 450,455Z', YEL), ''.join(circ(485 + i * 32, 425 + j * 30, 12, '#ffe27a') for i in range(6) for j in range(3)), ''.join(path(f'M708,455 Q{735},{435 + i * 9} {772},{420 + i * 14}', w=3, col=BROWN) for i in range(6)), t(715, 575, 'dry styles', 26) + thin(745, 551, 750, 480, INK, 2.5), t(545, 550, 'maize cob', 27))
def cob():
    b = path('M70,210 Q90,140 250,135 L480,150 Q560,165 570,210 Q560,255 480,270 L250,285 Q90,280 70,210Z', '#f3e3a6')
    got = {(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (1, 1), (2, 1), (3, 1), (5, 1), (0, 2), (1, 2), (2, 2), (4, 2)}
    for i in range(8):
        for j in range(3):
            a, c = 130 + i * 56, 170 + j * 40
            b += circ(a, c, 18, YEL) if (i, j) in got else circ(a, c, 6, '#fff')
    return b
def silk(a, c, ex, ey, got): return path(f'M{a},{c} Q{(a + 600) / 2},{c - 6} 590,{(c + ey) / 2} T{ex},{ey}', w=4, col='#c2792a' if got else '#9d9d9d') + (grain(ex, ey, 13) if got else '')
put('expl.11', head('One silk for each place on the cob'), g(cob(), 0, 80), silk(354, 250, 730, 170, True), silk(410, 290, 735, 265, True), silk(466, 330, 730, 360, False), silk(522, 290, 740, 310, False), lab(540, 120, 'silk with a pollen grain', 716, 162, 25, 'r'), lab(700, 480, 'silks with no pollen', 727, 364, 25, 'r'), lab(140, 440, 'full kernel', 186, 336, 26), t(330, 545, 'bare place: an ovule that did not grow', 25) + thin(298, 520, 298, 338, INK, 2.5) + dot(298, 334, 4.5))
def coin(x, y, h, r=30): return circ(x, y, r, '#f0b93a' if h else '#c9ced8') + t(x, y + r * .36, 'H' if h else 'T', r)
H = 'HTHHTTHTHHTHTTHTHHTH'
put('expl.12', head('Toss a coin twice, or toss it 20 times'), panel(25, 90, 230, 450), panel(275, 90, 500, 450), coin(140, 220, True, 46), coin(140, 340, True, 46), t(140, 440, '2 tosses:', 27), t(140, 475, 'both heads', 27), ''.join(coin(335 + (i % 5) * 95, 150 + (i // 5) * 78, c == 'H', 31) for i, c in enumerate(H)), t(525, 470, f'20 tosses: {H.count("H")} heads, {H.count("T")} tails', 28), t(525, 510, '(made-up results)', 24), t(400, 578, 'H = heads, T = tails', 26))
put('expl.13', head('Two male cells, two jobs'), g(''.join([OV(330, 285, 1.3, el(0, -62, 52, 46, '#dfe7ff') + dot(0, -62, 10, INK) + EGG(0, 60, 24)), path('M330,610 L330,430', w=34, col=INK) + path('M330,610 L330,436', w=26, col=YEL), circ(352, 400, 11, BLUE), '', circ(286, 330, 11, BLUE), arr(284, 318, 300, 262, BLUE, 5), path('M335,440 Q350,420 352,412', w=4, col=BLUE), path('M322,440 Q280,400 285,342', w=4, col=BLUE), lab(560, 205, 'this joining grows', 385, 205, 26), t(560, 237, 'into the food store', 26, a='start'), lab(560, 365, 'this joining grows', 352, 365, 26), t(560, 397, 'into the embryo', 26, a='start'), lab(210, 470, 'male cells', 282, 340, 26, 'r'), lab(560, 530, 'pollen tube', 346, 530, 26)]), 45, 62, 0.9))
put('expl.13.0', head('The food store, cut open'), el(210, 290, 72, 165, WHITE, 0), path('M150,385 Q200,370 200,448 Q165,430 150,385Z', GOLD), t(95, 130, 'food store', 26) + thin(110, 142, 180, 230, INK, 2.5) + dot(180, 230, 4.5), t(85, 510, 'embryo', 26) + thin(95, 484, 172, 408, INK, 2.5) + dot(172, 408, 4.5), t(210, 510, '', 27), t(215, 560, 'a grain of rice, very large', 26), circ(570, 290, 165, BROWN), circ(570, 290, 148, '#fffef8'), circ(570, 290, 100, '#e8f4fb'), t(570, 510, 'food store: the white flesh', 26) + thin(570, 486, 570, 420, INK, 2.5) + dot(570, 418, 4.5), t(570, 560, 'a coconut, cut in half', 26))
def straw(full):
    if full: b = path('M0,-120 Q130,-130 120,-20 Q90,110 0,160 Q-90,110 -120,-20 Q-130,-130 0,-120Z', '#e63946')
    else: b = path('M0,-120 Q130,-130 120,-20 Q90,110 0,160 Q-20,90 -42,20 Q-58,-90 0,-120Z', '#e63946')
    for a, c in ((20, -80), (70, -75), (30, -30), (85, -25), (20, 25), (65, 30), (15, 80), (45, 85)): b += el(a, c, 6, 9, YEL)
    if full: b += ''.join(el(-a, c, 6, 9, YEL) for a, c in ((20, -80), (70, -75), (30, -30), (85, -25), (20, 25), (65, 30), (15, 80), (45, 85)))
    return b + ''.join(petal(0, -118, 62, 13, a, DGREEN) for a in (-90, -45, 0, 45, 90))
put('expl.14', head('Two strawberries'), g(straw(True), 205, 325, 1.05), g(straw(False), 560, 325, 1.05), t(205, 535, 'all its seeds left on', 27), t(575, 535, 'seeds picked off one side', 27), lab(330, 105, 'a small dry fruit with a seed in it', 280, 245, 25) , t(415, 395, 'this side', 25) + t(415, 425, 'stayed small', 25) + thin(465, 372, 508, 345, INK, 2.5))
put('expl.15', t(400, 44, 'Three ways to keep out your own pollen', 31), panel(15, 75, 245, 505), panel(277, 75, 245, 505), panel(539, 75, 246, 505),
    g(petal(-6, 0, 230, 90, -38, RED) + petal(6, 0, 230, 90, 38, RED) + rect(-10, -200, 20, 200, DRED, 6) + ''.join(thin(d * 8, c, d * 30, c - 8, DRED, 4) + circ(d * 32, c - 9, 7, YEL) for c in (-150, -125, -100, -75) for d in (-1, 1)) + ''.join(circ(a, -214, 8, '#ff6b5e') for a in (-22, -11, 0, 11, 22)), 137, 385, .72), t(137, 120, 'hibiscus', 28), t(137, 465, 'stigmas stand', 25), t(137, 497, 'beyond the', 25), t(137, 529, 'anthers', 25),
    t(400, 120, 'custard apple', 28), t(400, 165, 'first', 26, BLUE), ''.join(petal(400, 225, 62, 20, a, '#dfe8a0') for a in (0, 120, 240)), circ(400, 225, 17, RED), t(400, 300, 'stigmas ready', 25), t(400, 345, 'later', 26, BLUE), ''.join(petal(400, 405, 62, 20, a, '#dfe8a0') for a in (0, 120, 240)), circ(400, 405, 15, '#a08a7a'), ''.join(grain(400 + 30 * math.cos(a), 405 + 30 * math.sin(a), 6) for a in (.3, 1.4, 2.5, 3.6, 4.7, 5.8)), t(400, 490, 'stigmas dry,', 25), t(400, 522, 'pollen comes out', 25),
    t(662, 120, 'cabbage', 28), rect(630, 250, 64, 190, LGREEN, 6), el(662, 245, 62, 26, '#9fce6a'), grain(630, 215, 15), grain(694, 215, 15, f=BLUE), path('M694,232 Q684,300 680,400', w=8, col=BLUE), thin(614, 178, 634, 198, DRED, 6) + thin(634, 178, 614, 198, DRED, 6), t(662, 478, 'own pollen (yellow)', 24) + t(662, 506, 'is stopped, other', 24) + t(662, 534, 'pollen grows a tube', 24))
def mari(x, y, R):
    b = ''
    for r, n in ((R, 22), (R * .78, 18), (R * .56, 14), (R * .34, 9)): b += ''.join(petal(x, y, r, r * .16 + 4, i * 360 / n + r, '#ff9a2e' if r > R * .6 else '#ffad4a') for i in range(n))
    return b
def piece(x, y, s=1, rot=0): return g(path('M-14,0 Q-50,-90 -44,-150 Q0,-180 44,-150 Q50,-90 14,0 L8,50 L-8,50Z', '#ff9a2e') + rect(-7, 50, 14, 92, '#f3efdc', 5), x, y, s, rot)
put('expl.16', head('A marigold, pulled apart'), mari(250, 310, 190), piece(520, 210, .8, 14), piece(620, 250, .8, -8), piece(710, 205, .8, 10), '', '', t(615, 430, 'Each piece has a', 27), t(615, 465, 'pale ovary at its', 27), t(615, 500, 'lower end, so each', 27), t(615, 535, 'is a whole flower.', 27), '', t(250, 560, 'the whole head', 28))
def bigpiece(names): return path('M290,350 Q190,200 215,95 Q310,40 405,95 Q430,200 330,350 L322,420 L298,420Z', '#ff9a2e') + path('M270,90 Q275,200 300,330 M350,90 Q345,200 320,330', w=3, col='#d9741a') + path('M322,395 Q380,330 400,250 M400,250 Q392,215 368,205 M400,250 Q420,222 442,222', w=7, col='#b8860b') + rect(296, 420, 28, 140, '#f6f1dc', 9) + ''.join(x for x in names)
put('expl.16.0', bigpiece([lab(520, 130, 'orange flap', 395, 140, 28), lab(520, 240, 'forked tip: 2 stigmas', 440, 224, 26), lab(520, 330, 'style', 378, 330, 28), lab(520, 500, 'ovary, with 1 ovule', 322, 495, 28)]))
def banana(x, y, R): return circ(x, y, R, '#f2cf4a') + circ(x, y, R * .86, '#fff8dc') + ''.join(thin(x, y, x + R * .7 * math.sin(a), y - R * .7 * math.cos(a), '#d8c48a', 4) for a in (0, 2.094, 4.189)) + ''.join(dot(x + R * .22 * math.sin(a), y - R * .22 * math.cos(a), 4.5, '#4a3420') for a in (.5, 1.1, 1.7, 2.6, 3.2, 3.8, 4.7, 5.3, 5.9))
put('expl.17', head('Three unusual fruits'), banana(140, 260, 105), lab(70, 420, 'ovules, never grew', 150, 280, 24).replace('x1="62"', 'x1="145"').replace('y1="411"', 'y1="396"'), t(140, 530, 'banana', 30), path('M400,175 Q330,130 300,200 Q270,300 350,375 Q400,400 450,375 Q530,300 500,200 Q470,130 400,175Z', RED) + path('M400,192 Q340,155 315,210 Q292,295 358,360 Q400,380 442,360 Q508,295 485,210 Q460,155 400,192Z', '#fff6d6'), el(400, 275, 44, 54, '#e7e2a6'), el(385, 275, 9, 17, BROWN, 10), el(415, 275, 9, 17, BROWN, -10), thin(400, 180, 408, 130, BROWN, 8), t(400, 452, 'core = the ovary', 24) + thin(400, 428, 400, 322, INK, 2.5) + dot(400, 322, 4.5), t(400, 530, 'apple', 30),
    path('M600,160 Q590,300 630,340 Q670,360 710,340 Q750,300 735,160 Q670,130 600,160Z', '#f59e0b'), path('M640,345 Q630,420 680,425 Q725,410 705,372 Q690,385 690,350 Q665,335 640,345Z', '#9aa08a'), t(672, 110, 'swollen stalk', 25) + thin(672, 122, 672, 190, INK, 2.5) + dot(672, 190, 4.5) , t(672, 458, 'the nut is the fruit', 24), t(672, 530, 'cashew', 30))
put('expl.18', head('The ovule calls the pollen tube'), g(''.join([OV(480, 255, 1.3, EGG(0, 45, 25) + circ(-27, 90, 17, '#57b894') + circ(25, 90, 17, '#57b894')), path('M120,600 Q150,500 260,520 Q400,545 455,490', w=32, col=INK) + path('M120,600 Q150,500 260,520 Q400,545 452,492', w=24, col=YEL), ''.join(dot(a, c, 5, DRED) for a, c in ((470, 430), (490, 445), (455, 455), (505, 465), (475, 470), (440, 480), (520, 480), (490, 500), (430, 505), (470, 520), (510, 510), (540, 500), (415, 480), (530, 530), (450, 545))), lab(230, 250, 'egg cell', 456, 312, 27, 'r'), lab(230, 340, '2 helper cells', 438, 370, 26, 'r'), lab(600, 555, 'LURE proteins', 530, 530, 27), lab(230, 440, 'pollen tube, bending', 300, 520, 25, 'r') .replace('x="230"', 'x="275"') .replace('x1="238"', 'x1="250"').replace('y1="431"', 'y1="450"')]), 30, 72, 0.9))
put('expl.19', head('From sunlight to a flying bee'), circ(110, 170, 52, YEL), ''.join(thin(110 + 64 * math.cos(a), 170 + 64 * math.sin(a), 110 + 84 * math.cos(a), 170 + 84 * math.sin(a), GOLD, 6) for a in [i * math.pi / 4 for i in range(8)]), t(110, 300, 'the Sun', 27), el(330, 330, 88, 40, GREEN, -25), thin(262, 362, 398, 298, DGREEN, 4), t(330, 425, 'leaf makes sugar', 26), flower(540, 250, 82), el(540, 250, 13, 18, '#8fd3ff'), t(560, 378, 'sugar in the nectar', 26), bee(680, 490, 1.2), t(560, 560, 'bee flies, carrying pollen', 26, a='middle'), arr(190, 215, 262, 285), arr(405, 300, 462, 272), arr(600, 395, 648, 440))
def bird(x, y, s=1): return g(path('M-70,10 Q-40,-45 20,-40 Q60,-34 62,0 Q40,40 -20,34 Q-50,30 -130,60 L-70,10Z', '#7a5a44') + el(-5, 12, 40, 18, '#eee0d0', 8) + circ(58, -36, 27, '#2b2230') + poly([(45, -58), (58, -88), (70, -58)], '#2b2230') + poly([(82, -42), (108, -34), (82, -28)], INK) + circ(66, -40, 5, '#fff') + el(-62, 40, 15, 9, RED, 20) + thin(0, 36, 0, 62, INK, 4) + thin(16, 36, 16, 62, INK, 4), x, y, s)
def goat(x, y, s=1):
    b = ''.join(rect(a, 30, 13, 66, '#e9e2d2', 4) for a in (-62, -36, 30, 54)) + el(0, 0, 86, 44, '#f4eee0') + path('M62,-20 L92,-70 L122,-58 L92,10Z', '#f4eee0') + el(114, -72, 32, 20, '#f4eee0', 15) + path('M98,-90 Q96,-118 74,-122 M112,-92 Q112,-120 92,-128', w=6, col=BROWN) + el(90, -74, 16, 7, '#e9e2d2', -20) + dot(118, -78, 4) + path('M138,-58 Q134,-44 130,-36', w=4, col=INK) + thin(-84, -12, -104, -28, INK, 6)
    return g(b + ''.join(circ(a, c, 7, GOLD) + ''.join(thin(a, c, a + 13 * math.cos(k), c + 13 * math.sin(k), BROWN, 2.5) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.25)) for a, c in ((-40, -12), (-5, 8), (34, -14), (-55, 14))), x, y, s)
put('expl.20', head('Animals carry pollen, and seeds'), panel(15, 80, 245, 490), panel(277, 80, 245, 490), panel(539, 80, 246, 490), flower(137, 340, 90), bee(150, 235, 1.1), t(137, 480, 'A bee carries', 26), t(137, 512, 'pollen', 26), path('M285,375 Q400,350 515,385', w=12, col=BROWN), el(310, 340, 34, 17, GREEN, -40), el(500, 350, 30, 15, GREEN, 30), bird(385, 305, .82), circ(484, 300, 15, RED), circ(450, 398, 14, RED), circ(340, 392, 14, RED), t(400, 480, 'A bulbul eats figs', 26), t(400, 512, 'and carries seeds', 26), goat(645, 330, .88), t(662, 480, 'Hooked seeds ride', 26), t(662, 512, "in a goat's fur", 26))
put('expl.21', head('Many tubes, only four ovules'), path('M310,170 L345,400 L455,400 L490,170Z', '#f9c9d6'), el(400, 165, 105, 30, '#f5867c'), ''.join(path(f'M{310 + i * 20},150 Q{345 + i * 11},{280} {352 + i * 10.5},{y}', w=5, col=c) for i, (y, c) in enumerate(((330, GOLD), (440, BLUE), (300, GOLD), (455, BLUE), (360, BLUE), (455, GOLD), (290, BLUE), (440, BLUE), (350, GOLD), (310, GOLD)))), ''.join(grain(310 + i * 20, 142, 9, 'round', c) for i, c in enumerate((GOLD, BLUE, GOLD, BLUE, BLUE, GOLD, BLUE, BLUE, GOLD, GOLD))), path('M345,400 Q230,430 240,500 Q260,590 400,590 Q540,590 560,500 Q570,430 455,400Z', GREEN), el(400, 500, 130, 68, '#eef6d8'), ''.join(el(a, 490, 20, 25, WHITE) for a in (328, 376, 424, 472)), path('M362,435 L332,470 M383,450 L378,468 M405,450 L422,468 M426,435 L468,470', w=5, col=INK), lab(560, 120, '10 pollen grains', 500, 140, 26), t(560, 152, 'from two plants', 25, a='start'), lab(560, 290, '10 tubes racing', 440, 290, 26), t(560, 322, 'down one style', 25, a='start'), lab(590, 490, '4 ovules', 492, 492, 27))
put('expl.22', panel(15, 70, 380, 510), panel(405, 70, 380, 510), t(205, 48, 'Pine: open', 31), t(595, 48, 'Flowering plant: sealed', 30), path('M80,455 Q100,210 205,180 Q310,210 330,455 Q205,490 80,455Z', BROWN), el(155, 390, 32, 46, WHITE, 8), el(255, 390, 32, 46, WHITE, -8), grain(120, 452, 9, 'round'), grain(290, 452, 9, 'round'), t(205, 520, 'ovules lie on a', 26), t(205, 552, 'scale of the cone', 26), '', t(205, 300, 'scale', 26, '#fff'),
    rect(582, 165, 26, 180, LGREEN, 4), el(595, 160, 42, 18, RED), grain(595, 134, 10, 'round'), el(595, 400, 92, 86, GREEN), el(595, 400, 72, 66, '#eef6d8'), el(560, 395, 17, 24, WHITE), el(595, 410, 17, 24, WHITE), el(630, 395, 17, 24, WHITE), t(595, 520, 'ovules shut inside', 26), t(595, 552, 'the ovary', 26), lab(660, 130, 'pollen', 606, 134, 26), lab(650, 250, 'style', 604, 250, 26))

# ---- opening answer
put('intro.0', head('Two ovules, one pollen tube'), rect(340, 190, 50, 190, LGREEN, 6), el(365, 185, 62, 28, RED), path('M365,160 Q364,300 366,370 Q360,430 318,452', w=12, col=INK) + path('M365,160 Q364,300 366,370 Q360,430 320,450', w=7, col=YEL), grain(365, 148, 17), el(365, 460, 140, 110, GREEN), el(365, 460, 116, 88, '#eef6d8'), path('M365,372 Q360,430 318,452', w=12, col=INK) + path('M365,368 Q360,430 320,450', w=7, col=YEL), el(300, 470, 32, 40, WHITE), el(430, 470, 20, 25, WHITE), lab(560, 140, 'pollen grain', 386, 148), lab(560, 270, 'pollen tube', 370, 270), lab(560, 400, 'no tube reached', 440, 455, 26), t(560, 432, 'this ovule', 26, a='start'), lab(185, 320, 'this ovule can', 286, 445, 26, 'r'), t(185, 352, 'become a seed', 26, a='end'))

# ---- flashcards
put('term.2', head('Five hibiscus petals'), ''.join(petal(400, 480, 340, 110, a, RED) for a in (-64, 64, -32, 32, 0)), t(400, 560, 'one flower has five', 27))
put('term.11', head('A pea ovary, cut open'), pod_carpel(x=-20, y=30), lab(300, 500, 'ovules in a row', 312, 325, 29), lab(560, 150, 'ovary', 500, 262, 29))
put('term.12', head('Both parts in one flower'), half(280, 490, 1.15), lab(570, 200, 'stamen:', 360, 256, 28), t(570, 234, 'makes pollen', 27, a='start'), lab(570, 420, 'carpel:', 300, 430, 28), t(570, 454, 'has the ovules', 27, a='start'))
put('term.13', head('Each flower has only one part'), panel(25, 80, 365, 495), panel(410, 80, 365, 495), pump(207, 420, True), pump(592, 420, False), t(207, 130, 'only stamens', 30), t(592, 130, 'only a carpel', 30), t(207, 550, 'male pumpkin flower', 26), t(592, 550, 'female pumpkin flower', 26))
put('term.20', head('Two cells are about to join'), g(''.join([OV(320, 285, 1.3, EGG(0, 40, 30)), path('M320,610 L320,430', w=34, col=INK) + path('M320,610 L320,428', w=26, col=YEL), circ(330, 390, 13, BLUE), lab(570, 210, 'ovule', 460, 225, 29), lab(570, 325, 'egg cell', 348, 326, 29), lab(570, 400, 'male cell', 344, 391, 29), lab(570, 530, 'pollen tube', 336, 530, 29)]), 45, 62, 0.9))
put('term.21', head('Inside a soaked chana'), g(path('M0,-120 Q150,-140 170,10 Q160,150 0,150 Q-40,140 -30,60 Q-60,20 -30,-20 Q-50,-90 0,-120Z', '#e9c987'), 420, 320, 1.25), path('M372,250 Q330,285 350,345 Q362,385 395,392', w=34, col=INK) + path('M372,250 Q330,285 350,345 Q362,385 395,392', w=25, col='#f7f0c8'), poly([(386, 405), (414, 394), (392, 376)], '#f7f0c8'), el(384, 246, 22, 13, '#cfe38a', -30), lab(220, 200, 'tiny shoot', 372, 240, 28, 'r'), lab(220, 420, 'tiny root', 392, 396, 28, 'r'), t(510, 340, 'one seed leaf', 26), t(510, 372, '(full of food)', 26))

# ---- steps
def board(x, y, w, h): return rect(x, y, w, h, TAN, 12)
def tab(cols, rows, x, y, w, rh, first=None, size=25, widths=None):
    widths = widths or [w / len(cols)] * len(cols); b = rect(x, y, w, rh * (len(rows) + 1), WHITE, 6) + f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="#efe0b8"/>' + rect(x, y, w, rh * (len(rows) + 1), 'none', 6)
    cx = x
    for i, c in enumerate(cols):
        b += t(cx + widths[i] / 2, y + rh / 2 + 9, c, size) + (thin(cx, y, cx, y + rh * (len(rows) + 1), INK, 3) if i else '')
        for j, r in enumerate(rows):
            if r[i]: b += t(cx + widths[i] / 2, y + rh * (j + 1.5) + 9, r[i], size)
        cx += widths[i]
    return b + ''.join(thin(x, y + rh * (j + 1), x + w, y + rh * (j + 1), INK, 3) for j in range(len(rows)))
pencil = lambda x, y, r=35: g(rect(-60, -9, 110, 18, YEL, 3) + poly([(50, -9), (78, 0), (50, 9)], '#f3dcb0') + rect(-76, -9, 18, 18, PINK, 3), x, y, 1, r)
def column(s=1):
    b = rect(-20, -330, 40, 400, DRED, 12)
    for c in range(-300, -40, 38):
        for d in (-1, 1): b += thin(d * 20, c, d * 62, c - 16, DRED, 6) + circ(d * 70, c - 19, 13, YEL)
    return b + ''.join(path(f'M0,-325 Q{a * .5},-365 {a},{-385 - c}', w=6, col=DRED) + circ(a, -392 - c, 17, '#ff6b5e') for a, c in ((-66, 0), (-34, 24), (0, 34), (34, 24), (66, 0)))
put('setup.a1.2', g(column(), 300, 500, 1.02), lab(520, 130, 'round pads', 370, 105, 29), lab(520, 290, 'yellow head', 388, 258, 29), lab(520, 380, 'short stalk', 342, 302, 29), t(520, 480, 'Dab a yellow head', 27, a='start'), t(520, 514, 'on dark cloth.', 27, a='start'))
put('setup.a1.3', head('A grown-up cuts here'), board(90, 210, 620, 330), el(330, 375, 78, 100, GREEN), rect(318, 215, 24, 66, '#fbd9d4', 4), dashed([(200, 375), (470, 375)], DRED, 6), g(path('M0,-16 L-170,-16 Q-196,2 -160,16 L0,16Z', STEEL) + rect(0, -18, 110, 36, BROWN, 8), 610, 330, .85, -8), lab(150, 180, 'style', 318, 235, 27, 'r'), t(330, 520, 'ovary (much larger than real)', 26))
put('setup.a1.4', head('One row for each ring'), tab(['Ring', 'Part', 'How many', 'What it does'], [['1 (outer)', '', '', ''], ['2', '', '', ''], ['3', '', '', ''], ['4 (middle)', '', '', '']], 40, 110, 720, 78, widths=[160, 170, 150, 240]), pencil(640, 545, 20))
put('setup.a3.2', head('How many grains long is the silk?'), path('M70,300 Q230,270 400,300 T740,300', w=9, col=INK) + path('M70,300 Q230,270 400,300 T740,300', w=5, col='#e0b25a'), thin(70, 400, 740, 400, INK, 4), thin(70, 385, 70, 415, INK, 4), thin(740, 385, 740, 415, INK, 4), t(405, 445, 'the silk: 20 centimetres', 30), circ(150, 165, 62, WHITE), circ(150, 165, 26, YEL), thin(128, 205, 172, 205, INK, 3), thin(76, 292, 110, 214, INK, 3), dot(72, 299, 5, GOLD), t(235, 155, 'one pollen grain, seen', 27, a='start'), t(235, 189, 'very large: 0.1 mm wide', 27, a='start'), t(400, 540, '? grains side by side', 32, DRED))
def bigcob(x, y): return path('M-190,-80 L90,-80 Q200,-50 215,0 Q200,50 90,80 L-190,80 Q-225,0 -190,-80Z', '#f3cf55')
put('setup.a5.2', head('Count the kernels'), g(path('M-230,-105 L120,-105 Q290,-70 310,0 Q290,70 120,105 L-230,105 Q-275,0 -230,-105Z', '#f0c948') + ''.join(circ(-215 + i * 40, -84 + j * 42, 18, '#ffe27a') for i in range(11) for j in range(5) if not (i > 9 and j in (0, 4))), 400, 290), arr(190, 440, 680, 440), t(435, 485, 'kernels in one row', 29), arc(95, 185, 30, 290, 95, 400), t(120, 130, 'rows, all the', 27), t(120, 162, 'way round', 27), t(435, 555, 'rows × kernels in one row = ?', 30, DRED))
put('setup.a6.2', bigpiece([lab(520, 130, 'orange flap', 395, 140, 28), lab(520, 240, 'forked thread', 440, 224, 28), lab(520, 500, 'thin pale stick', 322, 495, 28)]))
def tree(x, y, s=1): return g(rect(-13, -250, 26, 250, '#b08a5a', 6) + ''.join(path(f'M0,-250 Q{a * .5},{-320} {a},{c}', w=6, col=DGREEN) + el(a, c, 46, 25, GREEN, d) for a, c, d in ((-120, -270, -10), (120, -270, 10), (-95, -345, 25), (95, -345, -25), (0, -380, 0))) + ''.join(el(a, -238, 9, 13, '#fff3c4') for a in (-32, 32, -18, 18)), x, y, s)
put('setup.c2.2', rect(0, 0, 800, 470, '#d9eefa', 0), rect(0, 470, 800, 130, TAN, 0), tree(400, 480), t(600, 300, 'a female', 28, a='start'), t(600, 334, 'papaya tree', 28, a='start'), thin(590, 310, 445, 250, INK, 2.5), t(400, 550, 'no other papaya tree for many kilometres', 28))
put('setup.e1.3', head('Add up all 20 pods'), tab(['What to add up', 'Total'], [['full seeds', ''], ['ovules (seeds + empty places)', ''], ['pods with no empty place', ''], ['empty places: stalk end', ''], ['empty places: middle', ''], ['empty places: tip', '']], 60, 80, 680, 60, widths=[500, 180]), t(400, 556, 'share = full seeds ÷ ovules', 32, DRED))
put('setup.e1.4', rect(110, 40, 580, 520, WHITE, 10), ''.join(circ(110, 90 + i * 75, 9, BG) for i in range(7)), ''.join(t(160, y, s, 32, c, 'start') + thin(160, y + 50, 640, y + 50, '#b9b3a4', 3) + thin(160, y + 95, 640, y + 95, '#b9b3a4', 3) for y, s, c in ((105, 'I thought…', BLUE), (270, 'I found…', DGREEN), (435, 'My idea why…', DRED))), pencil(600, 130, 40))
def kid(x, y, s=1):
    b = rect(-34, 40, 30, 120, '#3c6e9e', 8) + rect(4, 40, 30, 120, '#3c6e9e', 8) + el(-20, 166, 24, 12, BROWN) + el(20, 166, 24, 12, BROWN) + path('M-48,-80 L48,-80 L56,50 L-56,50Z', '#f2a33c') + path('M-44,-66 Q-70,-20 -12,-12', w=22, col=INK) + path('M-44,-66 Q-70,-20 -12,-12', w=16, col=SKIN) + path('M44,-66 Q70,-20 12,-12', w=22, col=INK) + path('M44,-66 Q70,-20 12,-12', w=16, col=SKIN)
    b += circ(0, -125, 42, SKIN) + path('M-43,-128 Q-44,-176 0,-172 Q44,-176 43,-128 Q20,-152 0,-150 Q-20,-152 -43,-128Z', '#2b2230') + path('M-24,-122 q9,7 18,0 M6,-122 q9,7 18,0', w=4, col=INK) + path('M-10,-102 q10,7 20,0', w=3, col=INK)
    return g(b, x, y, s)
bowl = lambda x, y, rx: el(x, y, rx, rx * .34, STEEL) + el(x, y - 3, rx * .84, rx * .25, '#f7d6df')
seed = lambda a, c, r=6: el(a, c, r * 1.3, r, DGREEN, 20)
put('setup.e2.1', path('M60,430 L740,430 L790,590 L10,590Z', '#bcd9ee'), kid(400, 290, 1.02), poly([(378, 262), (422, 262), (416, 308), (384, 308)], STEEL), arr(330, 345, 175, 345, DRED, 6), arr(470, 345, 625, 345, DRED, 6), ''.join(seed(a, c) for a, c in ((345, 380), (300, 400), (255, 385), (205, 410), (230, 450), (280, 470), (330, 490), (455, 380), (500, 405), (545, 385), (600, 410), (570, 450), (520, 470), (470, 495), (620, 520), (650, 500), (680, 515), (300, 560), (350, 540), (500, 560), (440, 545))), circ(400, 520, 13, YEL), bowl(150, 520, 40), bowl(650, 515, 105), t(90, 585, 'katori', 26), t(685, 582, 'wide bowl', 26), lab(480, 582, 'coin', 404, 530, 26), t(130, 100, 'eyes shut', 29), thin(208, 95, 362, 160, INK, 2.5), t(640, 300, 'swing side to side', 28), t(655, 140, 'tumbler at the', 27), t(655, 172, 'height of the chest', 27), thin(518, 168, 428, 275, INK, 2.5))
put('setup.e2.2', head('Be a bee: carry 10 seeds'), rect(0, 440, 800, 160, '#bcd9ee', 0), bowl(560, 470, 120), t(560, 560, 'katori', 29), path('M60,90 Q200,110 300,190 Q380,235 430,262 Q452,285 425,296 Q380,290 350,275 Q375,310 352,322 Q280,300 230,250 Q140,200 40,190Z', SKIN), rect(-10, 75, 90, 130, '#f2a33c', 8), ''.join(seed(a, c, 8) for a, c in ((400, 318), (424, 322), (448, 306), (412, 340), (438, 340), (462, 326), (390, 338), (426, 358), (450, 356), (474, 346))), arc(490, 300, 560, 320, 562, 420), lab(570, 200, '10 moong seeds', 466, 312, 28))
put('setup.e2.3', head('Write down and add up'), tab(['Run', 'Katori', 'Wide bowl'], [['1', '', ''], ['2', '', ''], ['3', '', ''], ['Total', '', '']], 90, 90, 620, 76, size=29), t(400, 520, "wide bowl's total ÷ katori's total = ?", 30, DRED), pencil(650, 560, 15))
def net(x, y, w, h):
    return f'<rect class="o" x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="22" fill="#ffffff" fill-opacity=".55"/>' + ''.join(thin(x - w / 2 + i * w / 6, y - h + 8, x - w / 2 + i * w / 6, y - 6, '#8f8f98', 1.6) for i in range(1, 6)) + ''.join(thin(x - w / 2, y - h + j * h / 6, x + w / 2, y - h + j * h / 6, '#8f8f98', 1.6) for j in range(1, 6)) + thin(x - 20, y, x + 20, y, BROWN, 8)
put('setup.p1.1', head('Day 3: look, but leave the bags on'), path('M400,600 L400,420 Q300,400 215,330 M400,450 Q500,420 590,330', w=12, col=DGREEN), flower(200, 250, 88, WHITE, YEL), bee(330, 185, 1), flower(600, 270, 58, WHITE, YEL), net(600, 350, 190, 200), circ(232, 345, 11, RED), circ(563, 368, 11, BLUE), lab(90, 440, 'red thread', 224, 350, 26) .replace('x1="82"', 'x1="170"').replace('y1="431"', 'y1="415"'), lab(620, 440, 'blue thread', 570, 376, 26), t(600, 130, 'net bag', 27), t(330, 125, 'who comes?', 27), t(200, 540, 'open flower', 28), t(620, 540, 'bagged flower', 28))
def stalk(x, y): return thin(x, 430, x, y, DGREEN, 12)
put('setup.p1.3', head('Day 10: which one do you see?'), *[panel(a, 85, 245, 490) for a in (15, 277, 539)], stalk(137, 290), el(137, 245, 32, 56, GREEN), petal(137, 290, 44, 12, -80, DGREEN), petal(137, 290, 44, 12, 80, DGREEN), stalk(400, 290), el(400, 278, 12, 17, GREEN), petal(400, 292, 44, 12, -60, DGREEN), petal(400, 292, 44, 12, 60, DGREEN), petal(400, 270, 46, 16, -25, '#cbb58a'), petal(400, 270, 46, 16, 20, '#cbb58a'), stalk(662, 310), thin(648, 310, 676, 310, BROWN, 7), g(petal(0, 0, 46, 16, -25, '#cbb58a') + petal(0, 0, 46, 16, 20, '#cbb58a') + el(0, 4, 12, 15, GREEN), 715, 415, 1, 110), t(137, 500, 'swelling', 29), t(400, 500, 'no change', 29), t(662, 500, 'fallen off', 29))
put('setup.p1.4', head('Day 15: count the fruits'), tab(['Group', 'Flowers', 'Fruits'], [['bagged (blue thread)', '5', ''], ['open (red thread)', '5', '']], 60, 140, 680, 100, size=29, widths=[340, 160, 180]), pencil(640, 500, 20))

# ---- things needed
def things(k, items):
    n = len(items); cols = 3 if n <= 6 else 4; rows = math.ceil(n / cols); cw, ch = 740 / cols, 540 / rows; b = rect(20, 20, 760, 560, '#f3e6c4', 16)
    for i, (d, s) in enumerate(items):
        x, y = 30 + cw * (i % cols + .5), 30 + ch * (i // cols + .5); b += g(d, x, y - 22, 1) + t(x, y + ch / 2 - 16, s, 24)
    put(k, b)
SEEDS = ''.join(seed(a, c, 8) for a, c in ((-45, -20), (-15, -35), (20, -25), (48, -8), (-35, 10), (0, 0), (30, 18), (-10, 32), (-52, 35), (50, 38)))
SHEET = path('M-75,-45 L75,-45 L75,45 L-75,45Z', '#9cc7e6') + ''.join(thin(-75, a, 75, a, '#fff', 4) for a in (-20, 5, 30))
TAPE = circ(0, 0, 42, '#cfe6f5') + circ(0, 0, 20, '#f3e6c4') + rect(8, 32, 62, 14, '#cfe6f5', 2)
SCIS = thin(-34, -55, 18, 22, INK, 14) + thin(34, -55, -18, 22, INK, 14) + thin(-34, -55, 18, 22, STEEL, 9) + thin(34, -55, -18, 22, STEEL, 9) + ''.join(circ(a, 38, 19, RED) + circ(a, 38, 9, '#f3e6c4') for a in (-24, 24))
PAPER = rect(-42, -58, 84, 116, WHITE, 3) + ''.join(thin(-30, a, 30, a, '#b9b3a4', 3) for a in (-34, -12, 10, 32))
NOTE = rect(-48, -58, 88, 112, BLUE, 6) + rect(-28, -40, 50, 24, WHITE, 3)
RULER = rect(-90, -18, 180, 36, YEL, 4) + ''.join(thin(-80 + i * 16, -18, -80 + i * 16, -2 if i % 2 else 6, INK, 2) for i in range(11))
PLANT = poly([(-38, 10), (38, 10), (28, 62), (-28, 62)], '#c8643c') + thin(0, 10, 0, -50, DGREEN, 7) + el(-24, -20, 24, 11, GREEN, 25) + el(24, -28, 24, 11, GREEN, -25) + ''.join(el(a, c, 7, 11, '#eaf3c0') for a, c in ((-14, -62), (4, -68), (22, -58), (-34, -42), (38, -48)))
things('flow.c1', [(PAPER, 'one sheet of paper'), (TAPE, 'sticky tape, 30 cm'), (SCIS, 'scissors'), (g(bowl(0, 0, 50), 0, 0), 'katori'), (SHEET, 'bedsheet'), (SEEDS, '100 moong seeds')])
things('flow.e2', [(SEEDS, '100 moong seeds'), (bowl(0, 0, 34), 'katori, 7 cm'), (bowl(0, 0, 88), 'bowl, 21 cm'), (SHEET, 'bedsheet'), (rect(-62, -30, 56, 56, PINK, 4) + rect(8, -24, 56, 56, '#ffbf6b', 4), '2 bits of cloth'), (RULER, 'ruler'), (circ(0, 0, 24, YEL) + circ(0, 0, 17, '#ffe48a'), 'coin')])
things('flow.p1', [(PLANT, 'plant with 10 buds'), (''.join(g(net(0, 45, 76, 90), a, 0) for a in (0,)), '5 net bags'), (path('M-70,-20 q20,-20 40,0 t40,0 t40,0', w=7, col=RED) + path('M-70,25 q20,-20 40,0 t40,0 t40,0', w=7, col=BLUE), 'thread, 2 colours'), (NOTE, 'notebook'), (g(pencil(0, 0, -30), 0, 0), 'pencil')])

# ---- worksheet: a flower to label, numbers only
def num(x, y, n, px, py): return thin(x, y, px, py, INK, 3) + dot(px, py, 5) + circ(x, y, 24, WHITE) + t(x, y + 10, str(n), 29)
put('ws.ws-core.5', half(400, 480, 1.5), num(180, 110, 1, 230, 210), num(520, 60, 2, 412, 138), num(640, 330, 3, 408, 260), num(690, 60, 4, 502, 170), num(700, 200, 5, 474, 265), num(640, 430, 6, 452, 425), num(620, 540, 7, 424, 436), num(150, 500, 8, 275, 412))

os.makedirs(D, exist_ok=True)
for k, v in out.items(): open(f'{D}/{k}.svg', 'w').write(wrap(v))
print(len(out))

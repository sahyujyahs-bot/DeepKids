"""Drawings for sci.body.how-babies-grow.L3: python3 app/build/drawings_py/rw_babies_l3.py <out dir>   writes <key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el, INK
from l45_h4 import rect, path, dashed
from l5_two_strands import big

O = {}
RED, BLUE, GREEN, YEL, PINK, CELL, NUC = '#d8402f', '#2f6fb5', '#5f9e3e', '#f4c542', '#f2a7ad', '#f7e0a0', '#e9a35c'
SK, SK2, WAT, WALL, PLA, HAIR, WOOD, PAPER, DOUGH = '#c98f63', '#a86f48', '#cfe9f7', '#e58a86', '#a8323a', '#2b2130', '#dba860', '#fffdf5', '#f0d9ac'
def put(k, b): O[k] = wrap(b)
def g(b, x, y, s=1, r=0, fx=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({s * fx} {s})">{b}</g>'
def arr(x1, y1, x2, y2, col=RED, w=7, h=20):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = [(x2, y2)] + [(bx + s * h * .6 * math.sin(a), by - s * h * .6 * math.cos(a)) for s in (1, -1)]
    return f'<line x1="{x1}" y1="{y1}" x2="{bx}" y2="{by}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{col}"/>'
def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>' + dot(x2, y2, 6)
def limb(pts, w, f): return line(pts, w + 8) + line(pts, w, f'stroke="{f}"')
def cell(x, y, r, f=CELL, n=NUC): return circ(x, y, r, f) + circ(x, y, r * .36, n)
def tube(d, f=PINK, w=16): return path(d, 'none', w + 8) + path(d, 'none', w, f)
def baby(x, y, s=1, r=0, fx=1, cord=''):
    """A curled baby facing left: head at 0,0, belly near -14,92."""
    b = cord + path('M22 34 C98 42 116 130 62 158 C22 168 -22 142 -17 100 C-14 72 -6 50 4 40Z', SK)
    b += limb([(56, 132), (-26, 108), (6, 160), (-18, 166)], 26, SK) + circ(0, 0, 50, SK)
    b += path('M-8 -49 C30 -58 56 -24 48 14 C34 -4 20 -30 -8 -49Z', HAIR) + el(18, 8, 8, 12, SK2)
    b += path('M-38 2 Q-30 10 -20 3', 'none', 4) + path('M-34 26 Q-26 30 -20 25', 'none', 4) + limb([(26, 68), (-2, 94), (-28, 56)], 18, SK)
    return g(b, x, y, s, r, fx)
def embryo(x, y, s=1): return g(path('M-6 -46 C-50 -48 -58 4 -28 12 C-22 40 -4 58 26 58 C48 58 56 40 46 30 C38 44 18 40 16 18 C40 2 34 -44 -6 -46Z', SK) + dot(-30, -14, 6) + circ(-2, 22, 9, RED), x, y, s)
def head(x, y, r, hair='short', sk=SK):
    b = ''
    if hair == 'bun': b += circ(x, y - r * 1.15, r * .4, HAIR)
    if hair == 'long': b += rect(x - r * 1.08, y - r * .5, r * 2.16, r * 2.1, HAIR, r * .5)
    b += circ(x, y, r, sk) + path(f'M{x - r} {y - r * .1} A{r} {r} 0 0 1 {x + r} {y - r * .1} Q{x} {y - r * .75} {x - r} {y - r * .1}Z', '#b9b4bd' if hair == 'grey' else HAIR)
    return b + dot(x - r * .36, y + r * .12, r * .1) + dot(x + r * .36, y + r * .12, r * .1) + path(f'M{x - r * .32} {y + r * .48} Q{x} {y + r * .74} {x + r * .32} {y + r * .48}', 'none', 4)
def person(x, y, r, col, hair='short', h=3.2): return path(f'M{x - r * 1.25} {y + r * h} V{y + r * 1.75} Q{x - r * 1.2} {y + r} {x} {y + r} Q{x + r * 1.2} {y + r} {x + r * 1.25} {y + r * 1.75} V{y + r * h}Z', col) + head(x, y, r, hair)
def table(y=420): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{WOOD}"/>'
def jar(x, y, w, h, water=False, egg=None, lid=True):
    b = rect(x, y, w, h, '#edf5f7', 18) + (rect(x + 4, y + 4, w - 8, h - 8, '#a9d8f0', 15, 'style="stroke-width:0"') if water else '')
    if egg is not None: b += el(x + w / 2, y + h - egg, 36, 47, '#f0d2a8')
    return b + (rect(x - 6, y - 26, w + 12, 28, GREEN, 6) if lid else '')
def grid(k, title, cols, rows, ws):
    b = big(400, 75, title, 34); x0, y0, hh = 400 - sum(ws) / 2, 125, 400 / (len(rows) + 1)
    for r, row in enumerate([cols] + [[x] + [''] * (len(cols) - 1) for x in rows]):
        x = x0
        for w, t in zip(ws, row):
            b += rect(x, y0 + r * hh, w, hh, '#f6e3b4' if r == 0 or x == x0 else PAPER, 0)
            ls = t.split('|'); b += ''.join(big(x + w / 2, y0 + r * hh + hh / 2 + 9 + (i - (len(ls) - 1) / 2) * 30, s, 24) for i, s in enumerate(ls)); x += w
    put(k, b)
def cer(k, mid):
    b = big(400, 90, 'Say three things', 36)
    for i, (t, s, c) in enumerate((('1', 'What I think', '#f6d98a'), ('2', mid, '#bfe3c0'), ('3', 'Why it happened', '#bcdcf2'))):
        b += rect(130, 135 + i * 140, 540, 110, c, 18) + circ(195, 190 + i * 140, 34, PAPER) + big(195, 201 + i * 140, t, 32) + big(260, 201 + i * 140, s, 34, INK, 'start')
    put(k, b)
def book(x, y, t, pic):
    return path(f'M{x} {y} Q{x - 65} {y - 24} {x - 130} {y - 4} V{y + 126} Q{x - 65} {y + 106} {x} {y + 130}Z', PAPER) + path(f'M{x} {y} Q{x + 65} {y - 24} {x + 130} {y - 4} V{y + 126} Q{x + 65} {y + 106} {x} {y + 130}Z', PAPER) + big(x - 65, y + 50, t, 27) + big(x - 65, y + 82, 'page', 27) + pic
HEARTP = 'M0 24 C-46 -8 -26 -42 0 -18 C26 -42 46 -8 0 24Z'
def heart(x, y, s=1, f=RED): return g(path(HEARTP, f), x, y, s)
def hcell(x, y, s=1): return g(path('M-90 -22 L-60 -36 L60 -36 L92 -14 L80 30 L-50 36 L-92 20Z', '#e2695c') + ''.join(line([(a, -34), (a - 4, 33)], 3) for a in (-50, -25, 28, 54)) + circ(0, 0, 14, '#7d2430'), x, y, s)
def scell(x, y, s=1): return g(''.join(poly([(a - 34, b - 12), (a, b - 28), (a + 34, b - 12), (a + 34, b + 14), (a, b + 28), (a - 34, b + 14)], '#f0c29a') + dot(a, b, 9, '#b06a3c') for a, b in ((-34, -30), (36, -30), (0, 14), (70, 14), (-70, 14))), x, y, s)
def egg_sperm(x, y, s=1): return g(cell(0, 0, 95, '#f9d3d8', RED) + path('M-150 -60 Q-185 -95 -215 -70 T-270 -75', 'none', 7) + el(-136, -48, 20, 13, '#dce9f7', 35), x, y, s)
def dough(x, y, r, f=DOUGH): return circ(x, y, r, f)
def womb(x, y, s, body): return g(path('M-130 -150 C-60 -215 60 -215 130 -150 C185 -80 160 80 60 185 L34 215 L-34 215 L-60 185 C-160 80 -185 -80 -130 -150Z', WALL) + path('M-108 -132 C-50 -188 50 -188 108 -132 C152 -70 130 70 44 168 L-44 168 C-130 70 -152 -70 -108 -132Z', WAT) + body, x, y, s)

put('hook', big(400, 60, 'Drawn very, very big', 32) + dot(270, 300, 180) + cell(610, 300, 48) + big(270, 530, 'the full stop on a page', 28) + big(610, 410, 'you, as one cell', 28))
put('expl.0', egg_sperm(290, 250) + arr(420, 250, 520, 250) + cell(640, 250, 95) + big(290, 400, 'egg cell', 30) + big(95, 260, 'sperm cell', 28) + big(640, 400, 'one new cell', 30) + big(400, 500, 'Two cells join and become one.', 32) + big(400, 550, 'Not to scale: a real sperm cell is far smaller.', 25))
th = ''.join(path(f'M{300 + i * 26} {190 + i * 14} q40 -50 70 0 t60 20 t50 -30 t30 60', 'none', 7, c) for i, c in enumerate((BLUE, RED, BLUE, RED))) + ''.join(path(f'M{310 + i * 30} {330 - i * 10} q30 40 70 0 t50 -10 t40 30', 'none', 7, c) for i, c in enumerate((RED, BLUE)))
put('expl.0.0', big(400, 52, 'Inside the first cell', 34) + circ(400, 285, 205, CELL) + circ(400, 270, 145, '#fbeecb') + g(th, 72, 52, .8) + lead(160, 180, 312, 204) + big(95, 170, 'DNA', 34) + big(400, 530, 'Half the threads came with the egg cell (blue),', 27) + big(400, 566, 'half with the sperm cell (red).', 27))
put('expl.0.1', big(400, 70, 'One millimetre on your ruler, drawn very big', 31) + rect(40, 330, 720, 150, YEL, 4) + line([(80, 330), (80, 420)], 6) + line([(720, 330), (720, 420)], 6) + ''.join(cell(112 + i * 64, 290, 31) for i in range(10)) + arr(330, 400, 92, 400, INK, 4) + arr(470, 400, 708, 400, INK, 4) + big(400, 411, '1 mm', 34) + big(400, 190, 'Ten first cells, side by side', 31) + big(400, 550, '1 mm is the gap between two small lines.', 27))
def ball(x, y, n, R=78):
    b = circ(x, y, R + 8, '#fbeecb')
    if n == 1: return b + cell(x, y, R)
    if n == 2: return b + ''.join(el(x + d * 39, y, 37, 62, CELL) + dot(x + d * 39, y, 13, NUC) for d in (-1, 1))
    if n == 4: return b + ''.join(cell(x + a * 33, y + c * 33, 32) for a in (-1, 1) for c in (-1, 1))
    if n == 8: return b + cell(x, y, 25) + ''.join(cell(x + 51 * math.cos(i * 2 * math.pi / 7), y + 51 * math.sin(i * 2 * math.pi / 7), 23) for i in range(7))
    return b + ''.join(circ(x + q * 21 + (p % 2) * 10.5, y + p * 19, 11, CELL) for p in range(-3, 4) for q in range(-3, 4) if math.hypot(q * 21 + (p % 2) * 10.5, p * 19) < 72)
put('expl.1', ''.join(ball(108 + i * 195, 260, n) + big(108 + i * 195, 400, str(n), 42) for i, n in enumerate((1, 2, 4, 8))) + ''.join(arr(199 + i * 195, 130, 217 + i * 195 + 20, 130) for i in range(3)) + big(400, 70, 'Every cell splits into two', 34) + big(400, 490, 'The whole ball stays the same size,', 29) + big(400, 530, 'so the cells get smaller.', 29))
v = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]; b = big(400, 60, 'How many cells after each round?', 33)
for i, n in enumerate(v):
    x, y = (60, 95 + i * 78) if i < 6 else (430, 95 + (i - 6) * 78)
    b += rect(x, y, 320, 64, '#f6e3b4' if i == 10 else PAPER, 10) + big(x + 20, y + 42, 'start' if i == 0 else f'round {i}', 27, INK, 'start') + big(x + 300, y + 43, f'{n:,}', 32, RED, 'end')
put('expl.1.0', b + big(590, 535, 'twice as many each time', 26))
b = big(210, 55, 'About the first 5 days', 29) + big(600, 55, 'After that', 29) + line([(410, 80), (410, 560)], 3)
for i, (n, t) in enumerate(((2, 'after 1 day'), (8, 'after 3 days'), (40, 'after 5 days'))): b += ball(125, 145 + i * 160, n, 56 if n != 40 else 78).replace('', '') if n != 40 else g(ball(0, 0, 40), 125, 145 + i * 160, .74); b += big(210, 155 + i * 160, t, 26, INK, 'start')
b += path('M440 560 V430 Q520 405 560 440 Q600 475 660 430 Q720 405 780 430 V560Z', WALL) + g(ball(0, 0, 40), 600, 405, .74) + big(610, 535, 'wall of the womb', 27) + path('M440 320 V250 Q480 225 510 250 Q540 300 610 300 Q680 300 710 250 Q740 225 780 250 V320Z', WALL) + g(ball(0, 0, 40), 610, 205, 1.05)
put('expl.1.1', b + big(610, 105, 'now it grows', 27) + arr(480, 400, 480, 335) + big(210, 585, 'ball the same size', 26))
put('expl.2', cell(400, 290, 62) + big(400, 395, 'a cell that has', 24) + big(400, 423, 'not changed yet', 24) + arr(335, 245, 255, 195) + arr(465, 245, 545, 195) + arr(335, 340, 255, 400) + arr(465, 340, 545, 400) + hcell(145, 150, 1.1) + big(145, 232, 'heart muscle cell', 27)
    + limb([(660, 130), (775, 185)], 8, '#9a86d6') + ''.join(limb([(640, 120), p], 6, '#9a86d6') for p in ((590, 75), (650, 55), (590, 150), (700, 80))) + cell(640, 120, 30, '#b9a8ea', '#5b4aa0') + big(655, 232, 'nerve cell', 27) + circ(145, 440, 62, '#d8402f') + dot(145, 440, 28, '#a82c20') + big(145, 540, 'red blood cell', 27) + scell(650, 440, 1.1) + big(650, 540, 'skin cells', 27))
put('expl.2.0', big(400, 55, 'The same DNA, like the same book twice', 31) + book(210, 130, 'heart', heart(275, 195, 1.1)) + book(590, 130, 'skin', scell(655, 195, .5)) + arr(210, 285, 210, 360) + arr(590, 285, 590, 360) + hcell(210, 430, 1.2) + scell(590, 430, 1.2) + big(210, 530, 'becomes a heart cell', 28) + big(590, 530, 'becomes a skin cell', 28))
gr = '<linearGradient id="hg"><stop offset="0" stop-color="#6c3a93"/><stop offset="1" stop-color="#f3e6f8"/></linearGradient>'
put('expl.3', gr + big(400, 50, 'A hand that has just begun to grow', 32) + path('M330 540 V430 C230 400 200 330 215 250 C220 200 255 200 268 235 C275 165 318 160 332 215 C342 145 390 145 402 210 C415 155 460 160 468 225 C480 240 500 290 520 300 C560 270 600 300 575 335 C545 385 500 420 470 440 V540Z', 'url(#hg)') + big(20, 280, 'little finger', 27, INK, 'start') + big(20, 312, 'side: a lot of', 27, INK, 'start') + big(20, 344, 'the chemical', 27, INK, 'start') + big(610, 260, 'thumb side:', 27, INK, 'start') + big(610, 292, 'hardly any', 27, INK, 'start') + arr(250, 120, 560, 120, '#6c3a93') + big(405, 105, 'the chemical spreads', 26))
torso = path('M330 20 C325 90 320 130 300 190 C170 230 120 330 160 430 C180 490 260 520 300 540 L290 620 L600 620 C620 520 560 430 560 330 C560 220 600 120 590 20Z', '#edc19c')
put('expl.4', torso + path('M440 20 L440 120 C520 110 530 200 470 215 C430 225 400 205 405 180', '#f2dca6') + rect(426, 10, 24, 115, '#f2dca6', 4) + g('', 0, 0) + el(330, 365, 150, 138, WALL) + el(330, 365, 128, 116, WAT) + baby(322, 415, .8, 168) + lead(655, 170, 480, 170) + big(662, 162, 'stomach:', 26, INK, 'start') + big(662, 192, 'food', 26, INK, 'start') + lead(655, 380, 470, 380) + big(662, 372, 'womb:', 26, INK, 'start') + big(662, 402, 'baby', 26, INK, 'start') + big(20, 50, 'A pregnant', 26, INK, 'start') + big(20, 80, "woman's body,", 26, INK, 'start') + big(20, 110, 'from the side', 26, INK, 'start'))
put('expl.4.0', womb(150, 410, .18, '') + womb(530, 300, .95, baby(20, 70, 1.05, 180)) + big(150, 500, 'no baby:', 28) + big(150, 535, 'like a small pear', 28) + big(530, 560, 'at nine months', 28) + big(200, 60, 'The same womb,', 30) + big(200, 98, 'same scale', 30))
cd = tube('M-14 92 C-90 130 -150 60 -110 -10 C-80 -60 -100 -110 -125 -120')
put('expl.4.1', womb(400, 300, 1.25, path('M112 -128 C160 -60 146 20 110 76 C84 30 76 -60 112 -128Z', PLA) + tube('M92 -30 C40 -70 -20 -90 -40 -50 C-60 -10 -20 10 6 -20') + baby(-5, 75, .98, 180)) + big(20, 150, 'womb', 30, INK, 'start') + lead(105, 142, 218, 165) + big(20, 300, 'warm water', 30, INK, 'start') + lead(185, 292, 262, 250) + big(640, 300, 'placenta', 30, INK, 'start') + lead(635, 292, 545, 280) + big(590, 110, 'cord', 30, INK, 'start') + lead(585, 105, 430, 195))
def wallpic(rows): return rect(40, 90, 290, 400, '#f5b5ad', 6) + rect(330, 90, 60, 400, '#f6e3b4', 0) + rect(390, 90, 370, 400, '#d9a9d3', 6) + big(185, 65, "mother's blood", 29) + big(575, 65, "baby's blood", 29) + big(360, 530, 'very thin wall', 28) + lead(360, 505, 360, 470) + rows
put('expl.5', wallpic(arr(250, 180, 480, 180, GREEN) + arr(250, 300, 480, 300, BLUE) + arr(480, 420, 250, 420, '#6b5a4a') + big(145, 190, 'food', 31) + big(145, 310, 'oxygen', 31) + big(600, 430, 'waste', 31) + big(600, 190, 'to the baby', 28) + big(600, 310, 'to the baby', 28) + big(145, 430, 'to the mother', 27)) + big(400, 580, 'The two bloods stay on their own sides.', 27))
b = big(400, 45, 'How food and oxygen reach the baby', 31)
for i, (t1, t2, x, y) in enumerate((('The mother eats', 'and breathes.', 205, 90), ('Her blood carries', 'it to the placenta.', 595, 90), ('In the placenta it', 'passes a thin wall.', 205, 330), ('The cord brings it', 'to the baby.', 595, 330))):
    b += rect(x - 185, y - 20, 370, 225, PAPER, 14) + circ(x - 155, y + 10, 21, YEL) + big(x - 155, y + 19, str(i + 1), 26) + big(x, y + 155, t1, 25) + big(x, y + 187, t2, 25)
b += head(185, 145, 40, 'bun') + el(285, 175, 42, 14, '#c9ced8') + el(285, 165, 32, 12, '#f2d27a') + line([(530, 120), (560, 150), (620, 140), (660, 170)], 20) + line([(530, 120), (560, 150), (620, 140), (660, 170)], 12, f'stroke="{RED}"') + el(695, 165, 38, 52, PLA)
b += rect(125, 350, 70, 100, '#f5b5ad', 4) + rect(195, 350, 16, 100, '#f6e3b4', 0) + rect(211, 350, 80, 100, '#d9a9d3', 4) + arr(150, 400, 265, 400, GREEN) + el(510, 405, 28, 48, PLA) + tube('M530 405 C570 360 600 440 640 410', PINK, 12) + baby(665, 375, .47)
put('expl.5.0', b)
put('expl.6', wallpic(''.join(big(60, 150 + i * 62, t, 25, INK, 'start') + arr(265, 142 + i * 62, 480, 142 + i * 62, c, 6) for i, (t, c) in enumerate((('tiny bits of food', GREEN), ('oxygen', BLUE), ('some medicines', '#b0791c'), ('some germs', '#7a5ab0')))) + dashed([(50, 372), (320, 372)]) + el(110, 448, 42, 24, '#d9d3cb') + circ(150, 432, 19, '#d9d3cb') + el(147, 408, 6, 18, '#d9d3cb') + el(162, 410, 6, 18, '#d9d3cb', 15) + big(190, 437, 'a rabbit', 23, INK, 'start') + big(190, 465, 'she sees', 23, INK, 'start')) + big(575, 437, 'does not go through', 27, RED) + big(400, 580, 'Only what is in her blood can go across.', 27))
b = big(400, 50, 'The water shares out the push', 33) + el(450, 310, 265, 215, WALL) + el(450, 310, 235, 186, WAT) + baby(430, 260, 1.05) + rect(20, 285, 130, 50, WOOD, 4) + arr(100, 255, 182, 285, RED, 12, 28) + big(85, 400, 'edge of', 26) + big(85, 430, 'a table', 26) + big(85, 215, 'one push', 26, RED)
for a in range(0, 360, 45): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); b += arr(450 + 205 * c, 310 + 160 * s, 450 + 160 * c, 310 + 125 * s, BLUE, 5, 14)
put('expl.7', b + big(450, 568, 'many tiny pushes from all sides', 28, BLUE))
b = big(400, 55, 'The 40 weeks, as doctors count them', 32); X = lambda w: 50 + w * 17.5
for i, (a, c, f, t, u) in enumerate(((0, 13, '#f6d98a', 'The body', 'parts form'), (13, 27, '#bfe3c0', 'The baby moves', 'and hears'), (27, 40, '#bcdcf2', 'The baby gets', 'much bigger'))): b += rect(X(a), 300, X(c) - X(a), 90, f, 0) + big((X(a) + X(c)) / 2, 338, t, 25) + big((X(a) + X(c)) / 2, 368, u, 25)
for w, t, y in ((6, 'heart beats', 230), (12, 'fingers, toes', 150), (16, 'fingerprints', 230), (24, 'hears sounds', 150), (40, 'birth', 230)): b += line([(X(w), 300), (X(w), y + 42)], 4) + big(min(X(w), 712) + (28 if w == 16 else 0), y, t, 25) + big(min(X(w), 712) + (28 if w == 16 else 0), y + 30, f'week {w}', 24, RED)
b += embryo(140, 480, .35) + baby(390, 455, .5) + baby(640, 440, .85) + ''.join(big(X(w), 420, str(w), 24) for w in (0, 13, 27, 40))
put('expl.8', b + big(300, 585, 'The babies are not drawn to scale.', 24))
def lying(x, y, L): h = L * .25; return limb([(x + L * .6, y - 4), (x + L * .8, y - L * .05), (x + L * .97, y)], L * .07, SK) + el(x + L * .43, y - L * .04, L * .22, L * .09, SK) + limb([(x + L * .32, y - L * .04), (x + L * .5, y + L * .02)], L * .045, SK) + circ(x + h / 2, y - L * .03, h / 2, SK) + dot(x + h * .45, y - L * .06, L * .008 + 1.5)
b = big(400, 50, 'How long the baby is (same scale)', 32)
for i, (w, L) in enumerate(((8, 2), (12, 6), (20, 25), (40, 50))):
    y = (135, 220, 335, 500)[i]; b += big(20, y, f'{w} weeks', 25, INK, 'start')
    b += g(baby(0, 0), 178 if L > 4 else 158, y - 14, L * 11.5 / 215) if L < 10 else lying(150, y, L * 11.5)
    b += line([(150, y + 32 + L * .5), (150 + L * 11.5, y + 32 + L * .5)], 5, f'stroke="{RED}"') + big(165 + L * 11.5 if L < 50 else 437, y + 40 + L * .5 + (28 if L == 50 else 0), f'{L} cm', 27, RED, 'start' if L < 50 else 'middle')
put('expl.8.0', b)
X = lambda w: 50 + w * 17.5
put('expl.8.1', big(400, 70, 'Why 40 weeks and also 38?', 34) + rect(X(0), 150, 700, 90, '#f6d98a', 6) + big(400, 205, "doctors' count: 40 weeks", 30) + rect(X(2), 310, 665, 90, '#bfe3c0', 6) + big(418, 365, 'the baby really grows: 38 weeks', 30) + dashed([(X(2), 240), (X(2), 310)]) + dashed([(X(40), 240), (X(40), 310)]) + cell(X(2), 445, 26) + big(X(2) + 45, 455, 'the first cell is made', 27, INK, 'start') + big(X(40), 455, 'birth', 27, INK, 'end') + big(400, 545, 'Doctors begin counting 2 weeks earlier.', 28))
b = path('M500 190 C480 250 470 260 440 300 C340 330 330 470 430 520 L440 620 L690 620 L680 300 C675 250 640 220 620 190Z', '#6fb3c9') + rect(540, 150, 50, 60, SK, 8) + circ(560, 105, 62, SK) + path('M500 90 C510 30 620 20 632 100 C640 150 620 175 605 180 C610 130 560 80 500 90Z', HAIR) + circ(640, 75, 24, HAIR) + dot(522, 105, 6) + path('M505 138 Q515 146 528 140', 'none', 4) + el(460, 410, 92, 98, WALL) + el(460, 410, 76, 82, WAT) + baby(458, 445, .62, 175) + arr(550, 195, 490, 315, RED, 9, 24)
b += person(95, 250, 52, GREEN) + ''.join(path(f'M{170 + i * 45} {245 - i * 12} Q{190 + i * 48} {270} {170 + i * 45} {295 + i * 12}', 'none', 6, BLUE) for i in range(3)) + arr(290, 290, 372, 345, BLUE, 6)
put('expl.9', b + big(210, 60, "The mother's voice goes", 26, RED) + big(210, 92, 'straight down her body.', 26, RED) + big(190, 480, 'Other voices come', 26, BLUE) + big(190, 512, 'through the air first.', 26, BLUE))
b = womb(400, 285, 1.1, baby(0, 70, 1.05, 180)) + ''.join(arr(x1, y1, x2, y2, RED, 9, 24) for x1, y1, x2, y2 in ((160, 190, 225, 205), (640, 190, 575, 205), (400, 30, 400, 72), (190, 370, 260, 350), (610, 370, 540, 350))) + arr(400, 500, 400, 580, BLUE, 12, 28)
put('expl.10.0', b + big(15, 130, 'The muscle', 27, RED, 'start') + big(15, 162, 'squeezes', 27, RED, 'start') + big(440, 545, 'the baby', 27, BLUE, 'start') + big(440, 577, 'moves down', 27, BLUE, 'start'))
b = big(400, 50, "A newborn's head, from above", 32) + el(400, 320, 185, 235, '#f3e9d6') + path('M400 86 V225 L345 265 L400 345 L455 265 L400 225', '#e3a08c') + line([(400, 345), (400, 470)], 9) + path('M345 265 Q280 250 222 265', 'none', 9) + path('M455 265 Q520 250 578 265', 'none', 9) + path('M400 470 Q330 490 285 502', 'none', 9) + path('M400 470 Q470 490 515 502', 'none', 9)
put('expl.10.1', b + big(20, 200, 'soft spot', 29, INK, 'start') + lead(150, 192, 385, 285) + big(600, 390, 'skull bone', 29, INK, 'start') + lead(595, 382, 500, 360) + big(20, 430, 'gap between', 27, INK, 'start') + big(20, 462, 'two bones', 27, INK, 'start') + lead(185, 430, 400, 410))
def chest(x, lung, lab): return path(f'M{x - 130} 470 V230 Q{x - 120} 170 {x - 40} 165 V130 H{x + 40} V165 Q{x + 120} 170 {x + 130} 230 V470Z', SK) + line([(x, 130), (x, 215)], 16) + line([(x, 130), (x, 215)], 8, 'stroke="#f6eee2"') + path(f'M{x - 14} 215 C{x - 70} 190 {x - 100} 290 {x - 88} 350 Q{x - 45} 345 {x - 14} 320Z', lung) + path(f'M{x + 14} 215 C{x + 70} 190 {x + 100} 290 {x + 88} 350 Q{x + 45} 345 {x + 14} 320Z', lung) + big(x, 60, lab, 31)
put('expl.11', chest(210, '#8fc4e6', 'Before birth') + tube('M210 425 C160 470 260 500 200 560') + circ(210, 422, 13, PINK) + chest(590, '#fbd5d8', 'After birth') + arr(590, 78, 590, 128, BLUE, 8) + circ(590, 422, 13, SK2) + line([(400, 90), (400, 560)], 3) + big(245, 525, 'the cord', 25, INK, 'start') + big(245, 555, 'brings', 25, INK, 'start') + big(245, 585, 'oxygen', 25, INK, 'start') + big(210, 385, 'fluid in the lungs', 25) + big(590, 385, 'air in the lungs', 25) + big(590, 515, 'oxygen now comes', 25) + big(590, 545, 'from the air', 25))
def belly(x, t, u, b): return circ(x, 270, 118, SK) + b + big(x, 440, t, 26) + big(x, 472, u, 26)
put('expl.11.0', big(400, 65, 'From the cord to the belly button', 33) + belly(135, 'The cord is clamped', 'and cut.', tube('M135 275 C150 220 165 200 175 165', PINK, 20) + rect(128, 205, 74, 20, YEL, 5) + line([(160, 175), (192, 160)], 5)) + belly(400, 'The short piece', 'dries up.', tube('M400 275 C404 255 410 245 414 228', '#6b4a34', 14)) + belly(665, 'It falls off: this is', 'the belly button.', el(665, 275, 17, 13, SK2) + path('M655 272 Q665 284 676 272', 'none', 4)) + arr(262, 270, 274, 270) + arr(526, 270, 538, 270) + big(400, 550, 'This takes about one to two weeks.', 27))
fam = ((205, 165, 'two parents, one baby', [(-75, 0, 36, BLUE, 'short'), (5, 0, 36, RED, 'bun'), (80, 30, 22, YEL, 'short')]), (595, 165, 'grandparents', [(-75, 0, 36, GREEN, 'grey'), (5, 0, 36, '#8a6bb8', 'grey'), (80, 20, 27, YEL, 'long')]), (205, 425, 'one parent', [(-70, 0, 36, '#8a6bb8', 'long'), (10, 20, 27, GREEN, 'short'), (75, 32, 22, RED, 'short')]), (595, 425, 'adopted child', [(-75, 0, 36, RED, 'long'), (5, 20, 27, BLUE, 'long'), (80, 0, 36, GREEN, 'short')]))
b = big(400, 45, 'Four families, and there are many more kinds', 29)
for x, y, t, ps in fam: b += rect(x - 185, y - 90, 370, 245, PAPER, 16) + ''.join(person(x + a, y + c, r, f, h, (95 - c) / r) for a, c, r, f, h in ps) + big(x, y + 138, t, 27)
put('expl.12', b)
put('expl.13.0', big(400, 55, 'What a newborn can see well', 32) + baby(150, 250, 1.1, 0, -1) + head(390, 250, 62, 'bun') + arr(290, 360, 208, 360, INK, 4) + arr(310, 360, 385, 360, INK, 4) + big(300, 400, '20 to 30 cm', 28) + '<defs><filter id="bl"><feGaussianBlur stdDeviation="9"/></filter></defs><g filter="url(#bl)">' + head(660, 230, 42) + '</g>' + big(660, 320, 'far away:', 27) + big(660, 352, 'only blurry', 27) + big(400, 520, 'That is about how far your face is', 28) + big(400, 556, 'when you hold a baby in your arms.', 28))
def pie(x, y, r, f, c): a = f * 2 * math.pi; return circ(x, y, r, '#efe3cf') + path(f'M{x} {y} L{x} {y - r} A{r} {r} 0 0 1 {x + r * math.sin(a):.1f} {y - r * math.cos(a):.1f}Z', c)
put('expl.14.0', big(400, 55, 'Brain size at birth', 34) + pie(210, 265, 145, .25, RED) + pie(590, 265, 145, .4, BLUE) + big(210, 455, 'human: about a quarter', 27) + big(590, 455, 'chimpanzee: two fifths', 27) + big(400, 520, 'Whole circle: the size in a grown-up.', 27) + big(400, 556, 'Coloured part: the size at birth.', 27))

# game steps
def track(marks=()):
    b = ''
    for i in range(40):
        r, c = divmod(i, 10); c = 9 - c if r % 2 else c; x, y = 60 + c * 68, 70 + r * 84; n = i + 1
        b += rect(x, y, 60, 56, '#bfe3c0' if n in (1,) else YEL if n == 40 else '#f9d9a0' if n in (6, 8, 12, 16, 20, 24, 28, 32, 36) else PAPER, 8) + big(x + 30, y + 38, str(n), 26)
    return b + ''.join(arr(60 + c * 68 + 30, 126 + r * 84, 60 + c * 68 + 30, 154 + r * 84, RED, 4, 12) for r, c in ((0, 9), (1, 0), (2, 9)))
pile = lambda x, t, c: rect(x + 8, 438, 110, 130, '#d8d2c6', 8) + rect(x, 430, 110, 130, c, 8) + big(x + 55, 505, t, 24, '#fff')
die = lambda x, y: rect(x, y, 64, 64, '#fff', 12) + ''.join(dot(x + 32 + a, y + 32 + c, 6) for a, c in ((-16, -16), (16, -16), (0, 0), (-16, 16), (16, 16)))
put('setup.g1.0', track() + big(90, 52, 'start', 26) + ''.join(circ(72 + i * 15, 122, 7, c) for i, c in enumerate((RED, BLUE, GREEN, '#8a6bb8'))) + big(150, 412, 'orange = STAR square', 24) + pile(70, 'GROW', GREEN) + pile(220, 'WONDER', '#7a5ab0') + die(385, 460) + big(417, 560, 'die', 25) + ''.join(heart(530 + (i % 4) * 58, 445 + (i // 4) * 42, .5) for i in range(12)) + big(617, 580, '12 hearts', 25))
put('setup.g1.1', ''.join(rect(40 + i * 120, 90, 110, 110, '#f9d9a0' if n == 6 else PAPER, 12) + big(95 + i * 120, 160, str(n), 42) for i, n in enumerate((4, 5, 6, 7))) + big(335, 60, 'STAR', 27, RED) + limb([(335, 330), (335, 232)], 26, SK) + big(335, 375, 'Read this square', 28) + person(640, 250, 70, BLUE, 'long', 4) + limb([(560, 410), (600, 460), (665, 425)], 28, SK) + big(560, 585, 'Feel your own heart beat', 28))
put('setup.g1.2', person(190, 150, 62, '#f08a3c', 'long') + person(610, 150, 62, GREEN) + table(330) + ''.join(rect(170 + i * 66, 400, 60, 60, '#f9d9a0' if i == 3 else PAPER, 8) + big(200 + i * 66, 440, str(21 + i), 25) for i in range(7)) + circ(332, 385, 18, RED) + arr(215, 375, 300, 375) + limb([(135, 300), (190, 360)], 22, SK) + die(70, 480) + path('M520 60 h-250 v70 h200 l40 30 l-5 -30 h15Z', PAPER) + big(395, 105, 'Square 23: ...', 27) + big(190, 560, 'you roll and move', 27, INK, 'start') + big(610, 380, 'another player', 25))
put('setup.g1.3', ''.join(rect(60 + i * 130, 90, 118, 110, YEL if i == 4 else PAPER, 12) + big(119 + i * 130, 160, str(36 + i), 42) for i in range(5)) + circ(640, 80, 22, RED) + big(700, 245, 'born!', 30) + big(400, 320, 'Who has the most hearts?', 32) + ''.join(big(150, 400 + r * 75, f'player {r + 1}', 27) + line([(240, 415 + r * 75), (660, 415 + r * 75)], 3) + ''.join(heart(290 + i * 70, 388 + r * 75, .65) for i in range(n)) for r, n in enumerate((2, 2, 2))))
put('setup.g2.2', big(400, 70, 'One long line of all 12 cards', 33) + ''.join(rect(34 + i * 62, 210, 54, 100, PAPER, 8) + big(61 + i * 62, 270, '?', 34) for i in range(12)) + arr(60, 370, 740, 370) + big(40, 430, 'fewest days', 30, INK, 'start') + big(760, 430, 'most days', 30, INK, 'end'))

# experiments
put('setup.e1.0', table(430) + jar(70, 180, 150, 250) + jar(270, 180, 150, 250) + el(520, 385, 36, 47, '#f0d2a8') + el(620, 385, 36, 47, '#f0d2a8') + big(245, 90, 'two jars, the same size', 29) + big(620, 300, 'two raw eggs', 29) + big(400, 530, 'What will happen to each egg?', 32))
put('setup.e1.1', table(450) + jar(120, 170, 180, 280, False, 54) + jar(500, 170, 180, 280, True, 54, False) + rect(494, 110, 192, 28, GREEN, 6) + arr(590, 142, 590, 164, RED, 5, 12) + big(210, 110, 'only an egg', 30) + big(590, 75, 'water to the very top', 30) + big(400, 540, 'Close both lids tight.', 32))
put('setup.e1.2', rect(200, 480, 400, 26, '#c9ced8', 6) + jar(310, 160, 180, 280, False) + rect(310, 260, 180, 90, '#e9ddc8', 0) + big(400, 315, 'jar', 30) + limb([(170, 420), (240, 340), (305, 320)], 40, SK) + limb([(630, 420), (560, 340), (495, 320)], 40, SK) + arr(360, 90, 220, 90, RED, 9, 24) + arr(440, 90, 580, 90, RED, 9, 24) + big(400, 560, '5 times, side to side, for each jar', 31))
grid('setup.e1.3', 'What happened to each egg?', ['Jar', 'after 5|gentle shakes', 'after 5|harder shakes', 'Cracked?'], ['empty jar', 'full of water'], [180, 190, 190, 170])
cer('setup.e1.4', 'What I saw')
put('flow.e1', table(450) + jar(130, 150, 180, 300, False, 54) + jar(490, 150, 180, 300, True, 54) + big(220, 95, 'empty', 32) + big(580, 95, 'full of water', 32) + big(400, 540, 'Which egg is safer?', 34))
put('setup.e2.0', table(470) + rect(190, 440, 420, 40, '#f0f4f2', 8) + ''.join(line([(x, 444), (x, 476)], 5, f'stroke="{GREEN}"') for x in (230, 250, 550, 570)) + path('M380 130 L370 200 C260 250 250 430 330 440 H470 C550 430 540 250 430 200 L420 130 L450 80 L400 100 L350 80Z', '#a9d8f0') + line([(366, 190), (434, 190)], 14, f'stroke="{RED}"') + lead(560, 180, 442, 190) + big(570, 190, 'rubber band', 28, INK, 'start') + lead(620, 320, 510, 330) + big(630, 330, 'water', 28, INK, 'start') + lead(170, 400, 225, 448) + big(60, 395, 'towel', 28, INK, 'start') + big(400, 560, 'Check that no water drips out.', 30))
def wbag(x, y, s=1, r=0): return g(path('M-20 -140 L-30 -70 C-140 -20 -150 160 -70 170 H70 C150 160 140 -20 30 -70 L20 -140 L50 -190 L0 -170 L-50 -190Z', '#a9d8f0') + line([(-34, -80), (34, -80)], 14, f'stroke="{RED}"') + line([(-84, 30), (-88, 90)], 8, 'stroke="#ffffff"'), x, y, s, r)
def note(x, y, s=1, c=BLUE): return g(line([(14, 0), (14, -62), (40, -46)], 8, f'stroke="{c}"') + el(0, 2, 18, 13, c), x, y, s)
def listen(x, y, r, both=False):  # a child with the bag of water pressed on one ear; both: the other ear is covered
    b = person(x, y, r, '#f39a3a') + wbag(x + r * 1.95, y + 6, r / 105) + limb([(x + r * 1.1, y + r * 2.3), (x + r * 2.9, y + r * 2), (x + r * 2.75, y + r * .7)], 30, SK) + circ(x + r * 2.7, y + r * .55, 22, SK)
    return b + (limb([(x - r * 1.1, y + r * 2.3), (x - r * 2, y + r * 1.6), (x - r * 1.15, y + r * .3)], 30, SK) + el(x - r * 1.03, y + 2, 20, 32, SK) if both else '')
put('flow.e2', listen(240, 260, 95) + note(640, 260, 1.5) + note(715, 190, 1.1, RED) + big(500, 540, 'bag of water', 30) + big(675, 330, 'a hum', 30))
put('setup.e2.1', person(620, 170, 62, '#5b8fd6', 'bun', 6) + listen(250, 270, 90, True) + note(510, 125, .9) + note(500, 60, .7, RED) + big(400, 592, 'Hum low, then high, both equally loud.', 30) + big(742, 120, 'one step', 26) + big(742, 151, 'behind', 26))
grid('setup.e2.2', 'How did each hum sound?', ['Hum', 'without the bag', 'through the bag'], ['low hum', 'high hum'], [180, 260, 260])
cer('setup.e2.3', 'What I heard')
bot = lambda x, y, s=1: g(path('M-45 0 V-130 Q-45 -165 -18 -175 V-200 H18 V-175 Q45 -165 45 -130 V0Z', '#edf5f7') + rect(-41, -130, 82, 126, '#a9d8f0', 4, 'style="stroke-width:0"') + rect(-22, -222, 44, 24, RED, 4), x, y, s)
put('setup.e3.0', table(430) + path('M90 250 H210 L200 430 H100Z', '#c9ced8') + path('M210 280 C270 280 260 380 206 380', 'none', 12) + ''.join(bot(380 + i * 145, 430, 1.1) for i in range(3)) + dashed([(310, 287), (740, 287)], RED) + big(150, 205, 'one jug of', 27) + big(150, 236, 'warm water', 27) + big(525, 150, 'all filled to the same line', 28) + big(400, 530, 'Warm on the wrist, never hot', 31))
put('setup.e3.3', big(400, 80, 'Which bottle goes where?', 34) + ''.join(rect(90 + i * 225, 160, 170, 260, PAPER, 16) + big(175 + i * 225, 315, '?', 90) for i in range(3)) + big(175, 475, 'warmest', 31) + big(625, 475, 'coolest', 31) + arr(270, 465, 530, 465))

# activities
put('setup.a1.0', table(400) + el(400, 440, 300, 70, '#dfe4ea') + el(400, 430, 250, 52, '#eef1f4') + dough(400, 335, 105) + big(400, 130, 'One ball: the pretend first cell', 33))
put('setup.a1.1', dough(130, 290, 84) + arr(232, 290, 292, 290) + ''.join(dough(385, y, 66) for y in (210, 365)) + arr(472, 290, 532, 290) + ''.join(dough(x, y, 50) for x in (610, 720) for y in (230, 345)) + big(400, 80, 'Split every ball into two', 34) + big(400, 530, 'Then split them all again, and once more.', 29))
put('setup.a1.2', table(380) + rect(60, 200, 430, 330, '#e9c98f', 14) + ''.join(dough(125 + c * 100, 250 + r * 76, 28) for r in range(4) for c in range(4)) + rect(560, 210, 190, 260, PAPER, 8) + big(655, 255, 'How many?', 25) + ''.join(line([(590, 300 + i * 34), (720, 300 + i * 34)], 3) for i in range(5)) + big(400, 90, 'Lay them out, and look at your numbers', 31))
put('setup.a1.3', table(470) + ''.join(dough(75 + (i % 3) * 64, 250 + (i // 3) * 70, 28, '#f0b92e') for i in range(5)) + ''.join(el(345 + (i % 3) * 66, 250 + (i // 3) * 70, 32, 13, DOUGH) for i in range(5)) + ''.join(dough(610 + (i % 3) * 64, 250 + (i // 3) * 70, 28) for i in range(6)) + big(140, 420, '5 in turmeric', 28) + big(405, 420, '5 pressed flat', 28) + big(675, 420, '6 plain', 28) + big(400, 110, 'Make them different', 34))
X = lambda c: 60 + c * 13.4
b = big(400, 60, 'Measure every line from 0', 33) + rect(50, 300, 690, 90, PAPER, 4) + line([(X(0), 300), (X(0), 390)], 6, f'stroke="{RED}"') + big(X(0), 425, '0', 28)
for (w, c), dy in zip(((8, 2), (12, 6), (20, 25), (30, 40), (40, 50)), (1, 0, 0, 0, 0)): b += line([(X(c), 300), (X(c), 390)], 6, f'stroke="{RED}"') + (line([(X(c), 390), (X(c) + 2, 455)], 3) if dy else '') + big(X(c) + (12 if c < 7 else 0), 425 + dy * 62, f'{c} cm', 24) + big(X(c) + (12 if c < 7 else 0) + (18 if dy else 0), 453 + dy * 62, f'{w} weeks', 23)
b += circ(X(2), 272, 13, '#7a4aa0') + el(X(6), 262, 26, 19, YEL) + path(f'M{X(25) - 95} 215 Q{X(25)} 310 {X(25) + 95} 215 Q{X(25)} 265 {X(25) - 95} 215Z', YEL) + el(X(40), 235, 105, 52, '#ef8f3c') + big(X(2) - 10, 175, 'grape', 24) + line([(X(2), 185), (X(2), 255)], 3) + big(X(6) + 15, 225, 'lemon', 24) + big(X(25), 205, 'banana', 24) + big(X(40), 165, 'papaya', 24)
put('setup.a2.1', b + big(400, 575, 'The fruits are not exactly as long as the baby.', 25))
put('setup.a2.2', big(400, 80, 'How big is the space between two lines?', 31) + rect(50, 200, 700, 110, PAPER, 4) + ''.join(line([(x, 200), (x, 310)], 6, f'stroke="{RED}"') for x in (70, 105, 160, 420, 620, 735)) + rect(420, 335, 330, 80, YEL, 4) + ''.join(line([(420 + i * 13.3, 335), (420 + i * 13.3, 335 + (30 if i % 5 == 0 else 17))], 3) for i in range(1, 25)) + big(585, 403, 'ruler', 26) + arr(510, 185, 425, 185, INK, 4, 14) + arr(530, 185, 615, 185, INK, 4, 14) + big(520, 165, '? cm', 30) + big(400, 510, 'Measure each space and write it down.', 30))
def prints(kind, x, y, s=1, skip=None):
    b = el(0, 0, 88, 118, PAPER)
    clip = f'<clipPath id="c{int(x)}{int(y)}{kind}"><ellipse cx="0" cy="0" rx="82" ry="112"/></clipPath>'
    ls = []
    if kind == 'whorl': ls = [f'M{-r * .8} 0 a{r * .8} {r} 0 1 0 {r * 1.6} 0 a{r * .8} {r} 0 1 0 {-r * 1.6} 0' for r in range(7, 62, 11)] + [f'M-95 {70 + i * 13} Q0 {62 + i * 22} 95 {70 + i * 13}' for i in range(1, 4)] + [f'M-95 {-10 - i * 8} Q0 {-105 - i * 22} 95 {-10 - i * 8}' for i in range(3)]
    if kind == 'loop': ls = [f'M-95 {62 - r * .5} C-50 {40 - r * .4} {-20 - r} {-20 - r} {14} {-22 - r} C{30 + r} {-18 - r} {24 + r} {30 + r * .5} -60 {110 + r}' for r in range(0, 62, 11)] + [f'M-95 {74 + i * 1} C-50 50 -10 0 12 -8 C20 10 -10 60 -60 98' for i in range(1)] + [f'M{40 + i * 14} 112 Q{75 + i * 6} 70 95 {40 + i * 20}' for i in range(3)]
    if kind == 'arch': ls = [f'M-95 {y0} C-40 {y0} -28 {y0 - h} 0 {y0 - h} C28 {y0 - h} 40 {y0} 95 {y0}' for y0, h in ((110, 12), (95, 26), (80, 42), (65, 54), (50, 62), (35, 64), (20, 62), (3, 58), (-15, 50), (-35, 40), (-58, 30))]
    c = ''.join(f'<path d="{p}" fill="none" stroke="#3a3f6b" stroke-width="5" {"stroke-dasharray=" + chr(34) + skip + chr(34) if skip and i == 3 else ""}/>' for i, p in enumerate(ls))
    return g(b + clip + f'<g clip-path="url(#c{int(x)}{int(y)}{kind})">{c}</g>', x, y, s)
put('setup.a3.1', big(400, 75, 'Follow the lines with your eyes', 33) + ''.join(prints(k, 145 + i * 255, 270, 1.2) + big(145 + i * 255, 460, k, 33) + big(145 + i * 255, 498, t, 24) + big(145 + i * 255, 528, u, 24) for i, (k, t, u) in enumerate((('loop', 'in and out on', 'the same side'), ('whorl', 'round and round', 'in the middle'), ('arch', 'in on one side,', 'out on the other')))))
put('setup.a3.2', big(400, 70, 'Look for a place where a line stops', 32) + rect(90, 130, 620, 350, PAPER, 10) + prints('whorl', 250, 290, 1.25) + prints('whorl', 551, 290, 1.25, '60 14 90 12') + circ(551, 290, 128, 'none') + limb([(645, 385), (725, 470)], 18, WOOD) + big(400, 545, 'Is it in the same place on the other print?', 29))
put('setup.a4.2', rect(170, 60, 460, 480, PAPER, 10) + ''.join(circ(195, 110 + i * 62, 7, '#c9ced8') for i in range(7)) + big(400, 120, 'Three things I found out', 29) + ''.join(circ(250, 200 + i * 115, 27, YEL) + big(250, 211 + i * 115, str(i + 1), 30) + line([(300, 205 + i * 115), (590, 205 + i * 115)], 3) + line([(300, 245 + i * 115), (590, 245 + i * 115)], 3) for i in range(3)))
btl = lambda x, y, h: path(f'M{x - 75} {y} V{y - h} Q{x - 72} {y - h - 65} {x - 24} {y - h - 95} V{y - h - 135} H{x + 24} V{y - h - 95} Q{x + 72} {y - h - 65} {x + 75} {y - h} V{y}Z', '#dff0f7')
put('setup.a5.0', table(480) + btl(330, 480, 230) + rect(302, 88, 56, 28, BLUE, 5) + dashed([(200, 275), (470, 275)], RED, 6) + big(490, 285, 'cut here', 30, RED, 'start') + line([(560, 380), (660, 450)], 12, 'stroke="#8f95a3"') + line([(660, 380), (560, 450)], 12, 'stroke="#8f95a3"') + circ(545, 462, 20, 'none') + circ(675, 462, 20, 'none') + circ(735, 340, 34, YEL) + circ(735, 340, 15, '#fff6e0') + big(735, 410, 'tape', 26) + big(400, 560, 'A grown-up cuts and tapes the sharp edge.', 29))
b = table(500) + rect(250, 130, 300, 370, '#eef7fa', 10) + path('M400 185 C300 190 275 260 280 340 C285 450 330 480 400 480 C470 480 515 450 520 340 C525 260 500 190 400 185Z', '#a9d8f0') + path('M385 150 L400 185 L415 150Z', '#a9d8f0') + line([(385, 183), (415, 183)], 10, f'stroke="{RED}"') + path('M400 370 C440 420 480 400 497 340', 'none', 7) + el(503, 325, 14, 42, RED) + circ(370, 290, 34, '#f0c29a') + dot(358, 288, 4) + dot(380, 288, 4) + rect(345, 325, 52, 80, '#f2a7c0', 18)
put('setup.a5.2', b + ''.join(rect(x, y, 150, 50, PAPER, 6) + (lead(x + 150, y + 25, x2, y2) if x < 300 else lead(x, y + 25, x2, y2)) for x, y, x2, y2 in ((30, 180, 300, 240), (30, 300, 360, 350), (30, 420, 300, 400), (620, 220, 515, 310), (620, 400, 465, 395))) + big(400, 80, 'Write these on five labels:', 29) + big(400, 560, 'womb, water, baby, cord, placenta', 31))
put('setup.a6.2', person(340, 170, 78, BLUE, 'long', 5) + path('M230 430 Q330 510 520 420', 'none', 46) + path('M230 430 Q330 510 520 420', 'none', 38, SK) + rect(300, 370, 170, 70, '#f7f0dc', 30) + circ(490, 375, 42, '#f0c29a') + dot(478, 368, 4) + dot(500, 364, 4) + path('M482 388 Q490 395 500 387', 'none', 4) + line([(405, 200), (478, 325)], 24) + line([(405, 200), (478, 325)], 16, f'stroke="{YEL}"') + lead(600, 240, 452, 255) + big(610, 250, 'ruler', 30, INK, 'start') + big(610, 380, 'doll', 30, INK, 'start') + lead(600, 372, 535, 375) + big(600, 130, 'How far is it?', 32))
SX = lambda w, a, n: 60 + (w - a) * 680 / n
OFF = {2: -18, 3: 22, 16: -24, 20: 20}
def scroll(k, a, n, items, t):
    b = big(400, 65, t, 31) + rect(40, 130, 720, 340, PAPER, 6) + line([(60, 400), (740, 400)], 5)
    for w in range(a, a + n + 1): b += line([(SX(w, a, n), 385), (SX(w, a, n), 415)], 3)
    for w, s1, s2, pic in items: b += big(SX(w, a, n), 447, str(w), 27, RED) + line([(SX(w, a, n) + OFF.get(w, 0), 320), (SX(w, a, n), 382)], 3) + g(pic, SX(w, a, n) + OFF.get(w, 0), 210) + big(SX(w, a, n) + OFF.get(w, 0), 282, s1, 23) + big(SX(w, a, n) + OFF.get(w, 0), 308, s2, 23)
    put(k, b + big(400, 530, 'The numbers are the weeks, one mark every 5 cm.', 27))
hand = rect(-20, -5, 40, 38, SK, 10) + ''.join(limb([(-15 + i * 10, 0), (-19 + i * 13, -30)], 3, SK) for i in range(4))
scroll('setup.p1.0', 1, 12, ((2, 'one', 'cell', cell(0, 0, 24)), (3, 'ball of', 'cells', g(ball(0, 0, 40), 0, 0, .36)), (6, 'heart', 'beats', heart(0, 8, .9)), (8, 'like a', 'grape', circ(0, 0, 24, '#7a4aa0')), (12, 'fingers', 'and toes', hand)), 'Day 1: weeks 1 to 12')
scroll('setup.p1.1', 13, 16, ((16, 'finger-', 'prints', prints('whorl', 0, 0, .33)), (18, 'first', 'kicks', limb([(-20, -22), (5, 0), (-10, 25), (14, 28)], 12, SK)), (20, 'like a', 'banana', path('M-38 -18 Q0 40 38 -18 Q0 8 -38 -18Z', YEL)), (24, 'hears', 'sounds', el(0, 0, 18, 28, SK) + path('M-6 -10 Q10 0 -4 12', 'none', 4)), (28, 'eyes', 'open', el(0, 0, 34, 18, '#fff') + dot(0, 0, 12))), 'Day 2: weeks 13 to 28')

# flashcards
put('term.3', egg_sperm(290, 290) + arr(425, 290, 515, 290) + cell(640, 290, 95) + big(290, 440, 'egg cell', 29) + big(90, 310, 'sperm cell', 27) + big(640, 440, 'one new cell', 29))
rice = lambda x, y, s=1: g(el(0, 0, 60, 17, '#fffdf0', -12), x, y, s)
put('term.4', big(400, 70, 'At six weeks', 34) + rice(160, 240) + embryo(160, 380, .95) + big(160, 310, 'grain of rice', 26) + big(160, 480, 'embryo', 26) + circ(560, 300, 195, WAT) + embryo(560, 290, 2.6) + big(560, 540, 'seen much bigger', 27) + dashed([(215, 360), (372, 250)]) + dashed([(215, 410), (395, 400)]) + big(735, 110, 'heart', 27) + lead(715, 125, 562, 345))
put('term.12', path('M0 400 C100 210 330 210 430 400 V600 H0Z', SK) + el(215, 440, 130, 105, WAT) + baby(230, 410, .75) + limb([(330, 110), (262, 225)], 30, '#e6e9ee') + el(252, 242, 32, 17, '#e6e9ee', -58) + ''.join(path(f'M{215 - i * 12} {290 + i * 22} Q{240} {312 + i * 24} {275 + i * 10} {290 + i * 22}', 'none', 5, BLUE) for i in range(3)) + rect(480, 120, 290, 270, INK, 14) + path('M625 135 L745 345 Q625 385 505 345Z', '#4a4f66') + f'<g opacity=".8" style="filter:grayscale(1) brightness(1.3)">{baby(625, 250, .5)}</g>' + big(160, 90, 'smooth tool', 28) + big(625, 440, 'the picture of the baby', 27) + big(215, 580, "the mother's belly", 27))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, s in O.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(s)
    print(len(O))

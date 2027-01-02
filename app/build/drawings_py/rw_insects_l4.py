"""Drawings for the Insects L4 lesson (colonies, pollination, recycling). python3 app/build/drawings_py/rw_insects_l4.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, ant, butterfly, leaf
from l45_h4 import rect, path, dashed
from l5_two_strands import big
SKIN, SOIL, SKY, WAX, YEL, GREEN, STEEL, RED = '#b5764a', '#a9794a', '#d4ecf7', '#f2b01e', '#f7c81e', '#5fae4a', '#cfd6e0', '#d7372b'
out = {}
def B(x, y, s, size=27, a='middle', col=INK): return big(x, y, s, size, col, a)
def lab(x, y, s, x1, y1, x2, y2, size=27, a='middle'): return line([(x1, y1), (x2, y2)], 3) + B(x, y, s, size, a)
def red(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1); p = [(x2, y2)] + [(x2 - 20 * math.cos(a + k), y2 - 20 * math.sin(a + k)) for k in (.45, -.45)]
    return line([(x1, y1), (x2 - 12 * math.cos(a), y2 - 12 * math.sin(a))], 5, f'stroke="{RED}"') + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{RED}"/>'
def tick(x, y): return line([(x - 20, y), (x - 5, y + 18), (x + 26, y - 22)], 10, 'stroke="#2f8a3a"')
def cross(x, y): return line([(x - 20, y - 20), (x + 20, y + 20)], 10, f'stroke="{RED}"') + line([(x - 20, y + 20), (x + 20, y - 20)], 10, f'stroke="{RED}"')
def flip(b, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) scale({-s} {s}) rotate({rot})">{b}</g>'

def bee(kind='worker', pollen=False, basket=False):
    L = {'worker': 42, 'queen': 78, 'drone': 44}[kind]; h = {'worker': 24, 'queen': 24, 'drone': 30}[kind]
    b = ''.join(line([(x, 18), (x + d, 38), (x + d * 1.6, 52)], 4) for x, d in ((-14, -12), (4, -2), (18, 10)))
    b += el(-22 - L, 4, L, h, '#f4b93a')
    for k in (-.45, 0, .45): b += line([(-22 - L + k * L, 4 - h * .88), (-22 - L + k * L, 4 + h * .88)], 8)
    b += el(2, 0, 27, 24, '#a8702c') + el(-36, -38, 40, 14, '#e4f2fb', 18) + el(-22, -32, 26, 10, '#e4f2fb', 30)
    b += circ(40, 4, 17, '#5a3a22') + (el(44, -2, 11, 13, '#1f2440') if kind == 'drone' else dot(46, 0, 5, '#fff'))
    b += line([(46, -11), (60, -28), (72, -26)], 3.5) + line([(40, -12), (48, -32), (60, -36)], 3.5)
    if basket: b += el(-24, 42, 15, 12, YEL)
    if pollen: b += ''.join(dot(x, y, 4.5, YEL) + f'<circle cx="{x}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.5"/>' for x, y in ((-8, -18), (6, -20), (16, -14), (-2, -8), (10, -4)))
    return b
def antS(load=''):
    b = ''.join(line([(x, 4), (x + d, -10), (x + d * 2, 20)], 3.5) for x, d in ((-6, -9), (4, 2), (12, 10)))
    b += el(-32, 0, 22, 13, '#5a3a2e') + el(4, 0, 14, 8, '#5a3a2e') + circ(28, -3, 11, '#5a3a2e')
    return b + line([(34, -11), (42, -24), (54, -20)], 3) + line([(32, -13), (36, -27), (46, -28)], 3) + (circ(46, 2, 8, '#e3b873') if load else '')
def fly(c='#3ba55a'):
    b = ''.join(line([(x, 12), (x + d, 30), (x + d * 1.6, 42)], 3.5) for x, d in ((-12, -10), (4, 0), (16, 8)))
    return b + el(-26, 2, 34, 20, c) + el(8, 0, 20, 18, c) + circ(32, 0, 14, c) + circ(37, -2, 7, RED) + el(-20, -22, 34, 11, '#e4f2fb', 14)
def hexes(x, y, r, rows, cols, f=WAX, larva=False):
    b = ''; w = math.sqrt(3) * r
    for i in range(rows):
        for j in range(cols):
            cx, cy = x + j * w + (w / 2 if i % 2 else 0), y + i * r * 1.5
            b += poly([(round(cx + r * math.sin(math.radians(60 * k)), 1), round(cy - r * math.cos(math.radians(60 * k)), 1)) for k in range(6)], f)
            if larva: b += path(f'M{cx - r * .3},{cy + r * .25} A{r * .38},{r * .38} 0 1 1 {cx + r * .3},{cy + r * .25}', 'none', r * .55) + path(f'M{cx - r * .3},{cy + r * .25} A{r * .38},{r * .38} 0 1 1 {cx + r * .3},{cy + r * .25}', 'none', r * .32, '#fffdf5')
    return b
def bloom(x, y, r, f, n=5, c='#e8903b'):
    return ''.join(el(x + r * .62 * math.cos(math.radians(360 / n * k - 90)), y + r * .62 * math.sin(math.radians(360 / n * k - 90)), r * .36 if n > 6 else r * .42, r * .5, f, 360 / n * k) for k in range(n)) + circ(x, y, r * .3, c)
def sunfl(x, y, r=70): return bloom(x, y, r, '#f7c81e', 12, '#6b4a2a')
def pumpkin(x, y, r, f='#ef8a2e'): return rect(x - 7, y - r * .8 - 22, 14, 28, '#4f8a3a', 4) + el(x - r * .55, y, r * .55, r * .78, f) + el(x + r * .55, y, r * .55, r * .78, f) + el(x, y, r * .5, r * .82, f)
def pcut(x, y, fem, s=1, petals='#f9c42c'):  # a pumpkin flower cut open from the side; y is where the petals begin
    b = line([(0, 250), (0, 150 if fem else 0)], 16, 'stroke="#4f8a3a"') + (el(0, 88, 58, 74, '#7cbf52') if fem else '')
    b += path('M-26,16 C-60,-60 -110,-110 -150,-190 L-90,-170 L-60,-215 L0,-175 L60,-215 L90,-170 L150,-190 C110,-110 60,-60 26,16 Z', petals)
    b += path('M-18,4 C-40,-60 -70,-100 -84,-140 C-40,-115 40,-115 84,-140 C70,-100 40,-60 18,4 Z', '#ffe08a')
    if fem: b += rect(-9, -60, 18, 68, '#a9c95a', 4) + el(-26, -76, 20, 24, '#e8903b', -20) + el(26, -76, 20, 24, '#e8903b', 20) + el(0, -84, 20, 26, '#f0a04a')
    else: b += rect(-8, -40, 16, 48, '#dfe8a8', 4) + el(0, -74, 24, 44, '#e9a51e') + ''.join(dot(px, py, 5, '#fff2a0') for px, py in ((-10, -100), (8, -92), (-6, -76), (10, -66), (-10, -54), (4, -46)))
    return g(b, x, y, s)
def grains(pts, r=5): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL}" stroke="{INK}" stroke-width="2"/>' for x, y in pts)

# --- cards
NUM = lambda x, y, n, r=21: circ(x, y, r, '#fff') + B(x, y + 9, str(n), 26)
def numant(x, y, s, r=21):
    b = g(ant(), x, y, s)
    for n, (lx, sg) in enumerate([(-78, -1), (-30, -1), (25, -1), (-78, 1), (-30, 1), (25, 1)], 1): b += NUM(x + lx * s, y + sg * 90 * s, n, r)
    return b
out['expl.0'] = wrap(numant(420, 290, 1.9) + lab(125, 120, 'two antennae', 120, 132, 148, 210) + lab(110, 510, 'head', 125, 480, 222, 335)
    + lab(405, 560, 'middle part', 408, 530, 408, 335) + lab(660, 130, 'back part', 650, 142, 605, 222))
def spider(x, y, s=1):
    b = ''
    for n, a in enumerate((-62, -25, 15, 50)):
        for sg in (-1, 1):
            c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
            b += line([(sg * 24, d * 18), (sg * (24 + 52 * c), d * 70 - 22), (sg * (24 + 92 * c), d * 120)], 5) + NUM(sg * (24 + 100 * c), d * 132, n + 1 + (4 if sg > 0 else 0), 18 / s)
    return g(b + el(0, 44, 42, 50, '#5a4a52') + circ(0, -8, 28, '#5a4a52'), x, y, s)
out['expl.0.0'] = wrap(numant(215, 280, 1.05, 19) + spider(590, 270, 1.15) + line([(400, 80), (400, 500)], 3) + B(200, 490, 'ant: 6 legs', 32) + B(200, 535, 'and two antennae', 26) + B(600, 490, 'spider: 8 legs', 32) + B(600, 535, 'and no antennae', 26))
out['expl.1'] = wrap(hexes(75, 445, 38, 2, 10, larva=True) + g(bee('queen'), 430, 265, 1.35) + B(410, 362, 'queen, the mother', 28)
    + ''.join(g(bee(), x, y, .75) for x, y in ((95, 110), (245, 110), (95, 215), (110, 320), (660, 255), (660, 345)))
    + B(190, 45, 'workers, her daughters', 28) + g(bee('drone'), 540, 115, .95) + g(bee('drone'), 710, 115, .95) + B(620, 45, 'drones, the males', 28) + B(400, 570, 'larvae in wax cells, the young', 28))
def nest(x, y, r, n, q): return el(x, y, r * 1.25, r, '#8a6238') + el(x, y, r * 1.08, r * .84, '#f0d7a0') + g(bee('queen'), x + 26, y + 6, .72) * q + ''.join(g(bee(), x + a * r, y + b * r, .42) for a, b in n)
ALL = [(-.5, -.45), (0, -.58), (.5, -.45), (-.5, .48), (0, .6), (.5, .48)]
out['expl.3'] = wrap(nest(165, 285, 115, ALL, 1) + B(165, 130, 'an old nest,', 27) + B(165, 162, 'too crowded', 27) + arrow(315, 240, 375, 195) + arrow(320, 335, 410, 420)
    + g(bee('queen'), 590, 120, .95) + ''.join(g(bee(), 470 + 95 * i, y, .5) for i, y in ((-.25, 60), (-.2, 180), (.75, 45), (2.5, 60), (2.75, 120), (2.3, 180))) + B(590, 225, 'The old queen leaves', 26) + B(590, 257, 'with about half the workers.', 26)
    + el(590, 405, 145, 90, '#8a6238') + el(590, 405, 126, 74, '#f0d7a0') + hexes(545, 405, 24, 1, 3, larva=True) + ''.join(g(bee(), x, y, .42) for x, y in ((540, 365), (640, 362), (540, 447), (650, 447))) + B(590, 535, 'The others stay, and feed', 26) + B(590, 567, 'some larvae to become queens.', 26))
out['expl.3.0'] = wrap(B(400, 55, 'Each short bar is one worker’s life.', 28) + ''.join(rect(70 + 125 * i, 100 + 48 * i, 125, 34, '#f4b93a', 6) for i in range(5)) + B(230, 125, '6 weeks', 25, 'start')
    + rect(70, 380, 630, 52, '#8fc46a', 6) + B(385, 416, 'the colony', 30) + red(700, 406, 765, 406) + line([(70, 470), (720, 470)], 4) + ''.join(line([(70 + 125 * i, 460), (70 + 125 * i, 482)], 4) + B(70 + 125 * i, 515, str(6 * i), 26) for i in range(6)) + B(400, 560, 'weeks', 28))
def termite():
    b = ''.join(line([(x, sg * 14), (x + d, sg * 48), (x + d * 1.5, sg * 66)]) for sg in (-1, 1) for x, d in ((-52, -18), (-30, 0), (-8, 18)))
    b += el(70, 0, 92, 34, '#f3e2b8') + el(-28, 0, 40, 27, '#f3e2b8') + el(-88, 0, 30, 27, '#e0a95a')
    return b + ''.join(circ(-114 - 13 * i, sg * (12 + 5 * i), 6, '#e0a95a') for sg in (-1, 1) for i in range(6))
out['expl.5'] = wrap(g(ant(), 390, 155, 1.25) + B(690, 165, 'ant', 34) + lab(545, 50, 'very thin waist', 480, 62, 418, 142, 26) + lab(110, 50, 'bent antennae', 120, 62, 185, 108, 26) + line([(40, 300), (760, 300)], 3)
    + g(termite(), 380, 440, 1.25) + B(690, 450, 'termite', 34) + lab(500, 350, 'no thin waist', 462, 360, 404, 412, 26) + lab(25, 565, 'straight antennae, like beads', 160, 538, 185, 490, 26, 'start'))
def cutflower(x, y, label=True):
    b = line([(x, y + 130), (x, 600)], 16, 'stroke="#4f8a3a"') + path(f'M{x - 20},{y + 60} C{x - 90},{y} {x - 190},{y - 60} {x - 230},{y - 190} C{x - 130},{y - 170} {x - 50},{y - 80} {x - 14},{y + 30} Z', '#f3a0b8') + path(f'M{x + 20},{y + 60} C{x + 90},{y} {x + 190},{y - 60} {x + 230},{y - 190} C{x + 130},{y - 170} {x + 50},{y - 80} {x + 14},{y + 30} Z', '#f3a0b8')
    b += path(f'M{x - 52},{y + 140} C{x - 66},{y + 70} {x - 30},{y + 40} {x - 14},{y + 30} L{x + 14},{y + 30} C{x + 30},{y + 40} {x + 66},{y + 70} {x + 52},{y + 140} Z', '#8fc46a') + rect(x - 13, y - 150, 26, 200, '#d8e6a0', 4) + el(x, y - 158, 34, 15, '#e8c84a')
    for sg in (-1, 1): b += line([(x + sg * 22, y + 40), (x + sg * 62, y - 60)], 6) + el(x + sg * 66, y - 78, 15, 28, '#e9a51e', sg * 14)
    return b
out['expl.6'] = wrap(cutflower(400, 340) + circ(400, 430, 24, '#fff1c9') + dot(400, 430, 8, '#e8743b') + line([(400, 176), (400, 404)], 7, f'stroke="{RED}"') + grains([(400, 170)], 9) + grains([(330, 245), (342, 258), (328, 268), (458, 246), (470, 262)])
    + lab(660, 90, 'stigma, sticky', 560, 92, 440, 174) + lab(145, 90, 'a grain of pollen', 200, 102, 388, 165) + lab(90, 320, 'anther', 140, 312, 318, 268) + lab(680, 400, 'pollen tube', 595, 392, 406, 340) + lab(670, 500, 'egg cell', 605, 490, 426, 434))
out['expl.7'] = wrap(pcut(200, 330, False) + pcut(600, 330, True) + B(200, 50, 'pollen flower', 30) + B(600, 50, 'fruit flower', 30)
    + lab(85, 440, 'anther', 90, 415, 180, 270) + lab(390, 440, 'stigma', 420, 415, 568, 262) + lab(400, 545, 'small green ball', 510, 530, 548, 450))
out['intro.0'] = wrap(bloom(190, 350, 125, '#f9c42c') + rect(590, 440, 24, 50, '#4f8a3a', 4) + bloom(600, 340, 125, '#f9c42c') + circ(600, 500, 44, '#7cbf52')
    + dashed([(215, 300), (290, 170), (400, 130), (500, 180), (575, 290)]) + g(bee(pollen=True), 410, 120, 1.25) + grains([(182, 340), (200, 352), (190, 362), (208, 336), (596, 336), (608, 346)], 6) + B(190, 555, '1. pollen sticks to her', 27) + B(590, 580, '2. some of it rubs off here', 27))
def row(y, ok):
    b = B(95, y - 20, 'Pollen', 27) + B(95, y + 14, 'came' if ok else 'never came', 27)
    b += circ(275, y, 34, '#7cbf52') + leaf(275, y - 48, 40, 14, 0, '#f9c42c') + arrow(330, y, 400, y)
    b += (pumpkin(470, y + 6, 46, '#8fc46a') + arrow(540, y, 590, y) + pumpkin(680, y + 6, 78)) if ok else (circ(460, y, 32, '#e6cf4e') + arrow(520, y, 590, y) + line([(600, y + 75), (780, y + 75)], 4) + circ(680, y + 48, 27, '#c9a93a'))
    return b
out['expl.7.0'] = wrap(row(150, True) + line([(30, 290), (770, 290)], 3) + row(410, False) + B(275, 540, 'after the flower', 25) + B(468, 540, 'a few days', 25) + B(690, 540, 'later', 25))
out['expl.8'] = wrap(cutflower(330, 340) + ''.join(el(330 + sg * 27, 388, 10, 8, '#bfe6f5') for sg in (-1, 1)) + g(bee(pollen=True), 245, 205, .95, 65) + lab(650, 110, 'stigma', 595, 112, 368, 178) + lab(660, 260, 'anther', 605, 255, 418, 262) + lab(650, 420, 'nectar, a sweet drink', 495, 412, 372, 390) + lab(95, 90, 'bee', 120, 100, 195, 145))
def fl2(x, bee_eye):
    b = bloom(x, 270, 150, '#f7d046', 5, '#7a3a1a' if bee_eye else '#f0b82e')
    return b + (''.join(el(x + 52 * math.cos(math.radians(72 * k - 90)), 270 + 52 * math.sin(math.radians(72 * k - 90)), 26, 34, '#7a3a1a', 72 * k) for k in range(5)) + circ(x, 270, 44, '#7a3a1a') if bee_eye else '')
out['expl.8.0'] = wrap(fl2(205, False) + fl2(595, True) + B(205, 490, 'what we see', 30) + B(595, 490, 'the part that looks', 28) + B(595, 524, 'different to a bee', 28))
out['expl.9.0'] = wrap(g(bee(pollen=True, basket=True), 430, 300, 3.1) + lab(600, 70, 'loose grains on her back:', 560, 112, 455, 232, 28) + B(600, 102, 'they can rub off', 28) + lab(215, 530, 'pollen in her leg basket:', 250, 500, 330, 455, 28) + B(215, 564, 'she takes this home', 28))
out['expl.10'] = wrap(rect(175, 380, 12, 220, '#4f8a3a', 2) + rect(613, 380, 12, 220, '#4f8a3a', 2) + sunfl(181, 320, 105) + bloom(619, 320, 92, '#ef7a1e', 12, '#d9540f') + g(bee(pollen=True), 410, 130, 1.3) + B(400, 50, 'She carries sunflower pollen.', 29)
    + red(330, 170, 262, 230) + red(480, 170, 545, 235) + tick(300, 400) + cross(500, 400) + rect(20, 455, 330, 100, '#fff', 12) + B(185, 497, 'sunflower:', 27) + B(185, 532, 'the pollen works', 27) + rect(450, 455, 330, 100, '#fff', 12) + B(615, 497, 'marigold:', 27) + B(615, 532, 'the pollen is wasted', 27))
def tube(x, sh):
    b = path('M-46,-150 C-50,-60 -40,60 -14,120 L14,120 C40,60 50,-60 46,-150 Z', '#f6cf3a') + el(0, 120, 12, 6, INK) + grains([(a, b2) for a, b2 in ((-18, -40), (0, -60), (16, -30), (-8, -15), (10, 5), (-10, 20), (4, 40), (-4, 62), (20, -70), (-24, -75), (6, 84))], 6)
    if sh: b += ''.join(path(f'M{sg * d},-110 q{sg * 16},30 0,60 q{-sg * 16},30 0,60', 'none', 4, RED) for sg in (-1, 1) for d in (70, 95)) + grains([(-20, 155), (4, 165), (24, 158), (-8, 190), (18, 200), (-28, 205)], 6)
    return g(b, x, 290, 1)
out['expl.12'] = wrap(B(400, 45, 'One anther of a brinjal flower, much larger', 28) + tube(200, False) + tube(600, True) + line([(400, 90), (400, 540)], 3) + B(200, 530, 'still: pollen stays in', 28) + B(600, 530, 'shaken: pollen comes out', 28) + lab(330, 455, 'hole', 300, 445, 218, 413, 26))
def katori(f, r=52): return el(0, -14, r, 15, '#aeb8c6') + el(0, -16, r * .82, 11, f) + path(f'M{-r},-14 C{-r},34 {r},34 {r},-14 C{r * .8},4 {-r * .8},4 {-r},-14 Z', STEEL)
def heap(f, r=44): return path(f'M{-r},12 Q0,-58 {r},12 Z', f) + katori('none', r + 8).replace(el(0, -14, r + 8, 15, '#aeb8c6'), '').replace(el(0, -16, (r + 8) * .82, 11, 'none'), '')
def banana(): return path('M-50,-18 C-30,26 24,34 54,-4 L48,-16 C20,8 -14,2 -38,-28 Z', '#f6d23c')
def mango(): return el(0, 0, 46, 34, '#f5a42a', -20) + line([(34, -24), (46, -40)], 5)
def potato(): return el(0, 0, 50, 34, '#c79a62', 8) + dot(-16, -6, 4) + dot(16, 8, 4) + dot(6, -14, 3)
def apple(): return circ(0, 4, 36, '#d8432f') + line([(0, -30), (6, -48)], 5) + leaf(22, -44, 16, 7, -15)
def maize(): return el(0, 0, 54, 20, '#f6cf3a') + ''.join(line([(x, -15), (x, 15)], 2) for x in range(-36, 37, 12)) + poly([(-62, 0), (-30, -22), (-38, 0), (-30, 22)], GREEN)
def wheat(): return line([(0, 50), (0, -50)], 4) + ''.join(el(sg * 12, -40 + 18 * i, 7, 13, '#dcae4a', sg * 30) for i in range(4) for sg in (-1, 1))
FOOD = {'mango': mango(), 'pumpkin': pumpkin(0, 8, 38), 'cardamom': ''.join(el(x, y, 9, 20, '#8fbf62', r) for x, y, r in ((-26, 0, 20), (0, -4, -10), (26, 2, 30))), 'mustard': heap('#4a2f22'), 'apple': apple(), 'coffee': heap('#5a3a26'),
    'rice': heap('#fffdf5'), 'wheat': wheat(), 'maize': maize(), 'banana': banana(), 'potato': potato(), 'sugarcane': rect(-52, -14, 104, 28, '#a9b85a', 6) + ''.join(line([(x, -14), (x, 14)], 4) for x in (-20, 14)),
    'atta': heap('#ecd9ae'), 'ragi': heap('#8a5a48'), 'jaggery': rect(-36, -26, 72, 50, '#a8641e', 6), 'coriander': heap('#c9a765')}
def grid(items, cols, x0=0, y0=0, w=800, h=600, size=25, s=1, dy=78):
    rows = math.ceil(len(items) / cols); b = ''
    for i, (d, l) in enumerate(items):
        x, y = x0 + w / cols * (i % cols + .5), y0 + h / rows * (i // cols + .5) - 20
        b += g(d, x, y, s) + ''.join(B(x, y + dy * s + 28 * k, t, size) for k, t in enumerate(l.split('|')))
    return b
out['expl.13'] = wrap(rect(20, 20, 370, 560, '#fdeec0', 18) + rect(410, 20, 370, 560, '#e3efe0', 18) + B(205, 72, 'Insects help', 32) + B(595, 72, 'No insect needed', 32)
    + grid([(FOOD[k], k) for k in ('mango', 'pumpkin', 'cardamom', 'mustard', 'apple', 'coffee')], 2, 20, 90, 370, 480, 27) + grid([(FOOD[k], k) for k in ('rice', 'wheat', 'maize', 'banana', 'potato', 'sugarcane')], 2, 410, 90, 370, 480, 27))
out['expl.13.0'] = wrap(line([(400, 40), (400, 560)], 3) + B(200, 60, 'one rice flower, very large', 27)
    + path('M200,430 C60,400 60,200 150,120 C130,230 150,340 200,430 Z', '#a9c95a') + path('M200,430 C340,400 340,200 250,120 C270,230 250,340 200,430 Z', '#a9c95a') + el(200, 385, 22, 30, '#dfe8a8')
    + line([(195, 362), (172, 325)], 6) + line([(205, 362), (228, 325)], 6) + el(168, 318, 12, 18, '#fff', -25) + el(232, 318, 12, 18, '#fff', 25) + line([(186, 365), (178, 240)], 4) + line([(214, 365), (222, 240)], 4) + el(178, 205, 11, 36, '#e9a51e') + el(222, 205, 11, 36, '#e9a51e')
    + grains([(172, 262), (186, 280), (168, 300), (226, 264), (214, 284), (232, 300)]) + lab(75, 105, 'anther', 90, 118, 166, 195, 26) + lab(330, 480, 'stigma', 312, 455, 242, 332, 26) + B(200, 545, 'Pollen falls on the stigma.', 27)
    + B(600, 60, 'a maize plant', 27) + rect(592, 190, 16, 300, '#5c9a3f', 2) + ''.join(line([(600, 190), (600 + d, 110)], 6, 'stroke="#c99a2e"') for d in (-45, -22, 0, 22, 45)) + path('M600,420 Q510,330 440,380 Q520,360 600,440 Z', GREEN) + path('M600,300 Q700,210 770,250 Q690,250 600,325 Z', GREEN)
    + el(640, 380, 20, 50, '#8fc46a', 25) + ''.join(path(f'M658,338 q{10 + 7 * k},-30 {26 + 6 * k},{-14 + 11 * k}', 'none', 4, '#b5483a') for k in range(4)) + grains([(660, 130), (690, 160), (672, 190), (712, 210), (700, 250), (692, 290)]) + B(735, 140, 'wind', 27) + arrow(700, 88, 770, 88) + lab(735, 455, 'cob', 712, 440, 662, 400, 26) + B(600, 545, 'Wind blows it to the cob.', 27))
out['expl.14'] = wrap(B(400, 60, '115 main kinds of crop', 30) + rect(60, 85, 680, 90, '#dfe8d4', 6) + rect(60, 85, 514, 90, '#f4b93a', 6) + B(317, 140, '87 do better with animals', 29) + B(657, 140, '28 don’t', 28)
    + B(400, 300, 'The weight of all that food', 30) + rect(60, 325, 680, 90, '#dfe8d4', 6) + rect(60, 325, 238, 90, '#f4b93a', 6) + B(179, 380, 'about 1/3', 29) + B(520, 380, 'the rest, mostly grains', 29) + rect(90, 490, 34, 34, '#f4b93a', 4) + B(140, 517, 'crops that do better when animals bring pollen', 26, 'start'))
def panel(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 14)
def moth(): return el(-30, -8, 34, 20, '#a89274', -15) + el(30, -8, 34, 20, '#a89274', 15) + el(0, 2, 8, 26, '#6b5842')
out['expl.15.0'] = wrap(panel(40, 40, 300, 180) + leaf(125, 125, 60, 26, 15, '#b07a35') + g(moth(), 250, 125, 1) + B(190, 200, '1. a dead leaf, a moth', 25)
    + panel(460, 40, 300, 180) + ''.join(g(antS(1), x, y, .8) for x, y in ((540, 90), (650, 120))) + ''.join(el(x, y, 9, 6, '#b07a35', r) for x, y, r in ((520, 140, 10), (560, 148, 50), (600, 142, 80), (715, 80, 30))) + B(610, 200, '2. insects cut them up', 25)
    + panel(460, 340, 300, 180, '#d8b88a') + ''.join(line([(490 + 45 * i, 400), (512 + 45 * i, 440), (500 + 45 * i, 470)], 3, 'stroke="#fff"') for i in range(6)) + ''.join(el(510 + 46 * i, 375 + (i % 2) * 22, 10, 6, '#7ab8d8') for i in range(6)) + B(610, 505, '3. fungi and bacteria', 25)
    + panel(40, 340, 300, 180) + rect(44, 440, 292, 30, SOIL, 2) + line([(190, 440), (190, 375)], 7, 'stroke="#4f8a3a"') + leaf(160, 385, 32, 13, 20) + leaf(222, 378, 32, 13, -20) + line([(190, 440), (172, 466)], 4) + line([(190, 440), (206, 466)], 4) + B(190, 505, '4. a plant takes it in', 25)
    + arrow(350, 130, 448, 130) + arrow(610, 230, 610, 328) + arrow(450, 430, 352, 430) + B(400, 570, 'The bacteria are drawn much too large.', 24))
def tr(x, n): return ''.join(dot(x + i * 20, 330, 4.5, '#7a4ab0') for i in range(n))
def pan3(ti): return ''.join(panel(15 + 262 * i, 90, 246, 380, '#f3e7cd') + ''.join(B(138 + 262 * i, 505 + 30 * k, t, 24) for k, t in enumerate(s.split('|'))) for i, s in enumerate(ti))
def hole(x): return el(x, 330, 20, 12, INK)
out['expl.16'] = wrap(B(400, 55, 'nest hole on the left, crumb on the right', 26) + pan3(['1. One ant finds|a crumb.', '2. She goes home,|leaving tiny drops|that smell.', '3. Others follow|the smell, and|add more drops.'])
    + ''.join(hole(50 + 262 * i) + circ(228 + 262 * i, 325, 13, '#e3b873') for i in range(3)) + g(antS(), 165, 315, .8) + tr(405, 5) + flip(antS(), 370, 312, .8) + tr(600, 7) + ''.join(g(antS(), x, 308, .55) for x in (610, 660, 712)) + ''.join(flip(antS(1), x, 352, .55) for x in (640, 700)))
def spray(x, y): return rect(x, y, 46, 76, '#8fb8d8', 8) + rect(x + 12, y - 22, 22, 24, '#4a6a8a', 4) + poly([(x + 34, y - 18), (x + 56, y - 24), (x + 56, y - 6)], '#4a6a8a') + ''.join(dot(x + 72 + 18 * i, y - 14 + j * (6 + 5 * i), 3.5, '#4a6a8a') for i in range(5) for j in (-1, 0, 1))
def plantf(x, y): return line([(x, y), (x, y - 150)], 9, 'stroke="#4f8a3a"') + leaf(x - 36, y - 50, 36, 14, 15) + leaf(x + 36, y - 75, 36, 14, -15) + bloom(x, y - 175, 48, '#f3a0b8') + poly([(x - 42, y), (x + 42, y), (x + 30, y + 62), (x - 30, y + 62)], '#c9683a')
out['expl.18'] = wrap(panel(20, 70, 370, 440) + panel(410, 70, 370, 440) + plantf(260, 400) + spray(60, 200) + g(bee(), 300, 130, .8) + cross(75, 120) + plantf(595, 400) + g(bee(), 500, 150, .75) + g(bee(), 705, 215, .7) + tick(740, 120) + B(205, 550, 'poison on open flowers', 28) + B(595, 550, 'no poison, and bees come', 28))
MON = 'JFMAMJJASOND'
def months(y, on, f): return ''.join(rect(52 + 58 * i, y, 58, 76, f[i % len(f)] if i in on else '#fff', 2) + B(81 + 58 * i, y + 106, MON[i], 25) for i in range(12))
out['expl.19'] = wrap(B(400, 70, 'One huge field with one crop', 30) + months(95, {1}, ['#f7c81e']) + B(400, 310, 'Many different plants', 30) + months(335, set(range(12)), ['#f3a0b8', '#f7c81e', '#b58ad8', '#ef8a2e']) + rect(150, 510, 34, 34, '#f7c81e', 4) + B(198, 537, 'coloured: something is in flower', 27, 'start'))
def crow(x, y, s=1): return g(el(0, 0, 36, 20, '#2b2b38', -12) + circ(36, -18, 15, '#2b2b38') + poly([(48, -24), (74, -16), (48, -10)], '#55555f') + poly([(-30, 2), (-74, 18), (-30, 16)], '#2b2b38') + dot(40, -21, 3.5, '#fff'), x, y, s)
def squirrel(x, y, s=1): return g(path('M-34,10 C-90,0 -80,-70 -40,-62 C-60,-40 -44,-16 -24,-6 Z', '#c9b08a') + el(0, 0, 36, 18, '#b0926a') + circ(38, -12, 14, '#b0926a') + line([(-26, -7), (24, -9)], 3, 'stroke="#fff"') + line([(-28, 2), (26, 0)], 3, 'stroke="#fff"') + el(32, -28, 5, 8, '#b0926a') + dot(43, -14, 3) + line([(-14, 16), (-18, 28)]) + line([(16, 16), (20, 28)]), x, y, s)
out['expl.19.0'] = wrap(f'<rect width="800" height="600" fill="{SKY}"/>' + rect(-10, 540, 820, 70, GREEN, 0) + rect(365, 330, 70, 220, '#8a6238', 6) + ''.join(el(x, y, rx, ry, '#4f9a45') for x, y, rx, ry in ((230, 220, 170, 120), (570, 220, 170, 120), (400, 130, 190, 110), (400, 260, 200, 110)))
    + line([(390, 340), (200, 290)], 16, 'stroke="#8a6238"') + line([(410, 340), (620, 285)], 16, 'stroke="#8a6238"') + ''.join(leaf(560 + dx, 190 + dy, 42, 20, r, '#7cc25a') for dx, dy, r in ((-20, -20, 30), (22, -18, -30), (-18, 18, -25), (22, 20, 25), (0, 0, 0))) + ''.join(g(antS().replace('#5a3a2e', '#c9482a'), x, y, .42) for x, y in ((540, 160), (600, 205), (545, 218)))
    + path('M190,150 Q250,205 310,150 Q250,170 190,150 Z', '#7a5230') + crow(250, 130, .9) + squirrel(300, 285, .9) + rect(505, 25, 285, 42, '#fff', 8) + B(648, 55, 'weaver ants’ leaf nest', 25) + line([(650, 67), (600, 150)], 3) + rect(20, 25, 180, 42, '#fff', 8) + B(110, 55, 'crow’s nest', 25) + line([(120, 67), (205, 145)], 3) + rect(20, 400, 180, 42, '#fff', 8) + B(110, 430, 'squirrel', 25) + line([(150, 400), (270, 310)], 3) + rect(505, 400, 200, 42, '#fff', 8) + B(605, 430, 'mango tree', 25) + line([(505, 425), (438, 440)], 3))
out['expl.20'] = wrap(B(400, 55, 'Weight of flying insects in the nets', 29) + line([(120, 480), (700, 480)], 5) + rect(190, 100, 150, 380, '#8fc46a', 4) + rect(470, 388, 150, 92, '#8fc46a', 4) + B(265, 300, '4 parts', 30) + B(545, 370, 'about 1 part', 30) + B(265, 525, 'at the start', 28) + B(545, 525, '27 years later', 28) + B(400, 572, '63 nature reserves in Germany', 26))
out['hook'] = wrap(f'<rect width="800" height="600" fill="{SKY}"/>' + path('M-10,520 C200,440 500,560 820,470', 'none', 16, '#4f8a3a') + leaf(130, 400, 110, 60, 15) + leaf(690, 385, 100, 60, -15) + leaf(250, 545, 100, 38, 5) + line([(400, 510), (400, 440)], 16, 'stroke="#4f8a3a"') + circ(400, 440, 34, '#7cbf52')
    + path('M372,418 C340,330 270,270 210,190 L300,215 L345,150 L400,205 L455,150 L500,215 L590,190 C530,270 460,330 428,418 Z', '#f9c42c') + g(bee(pollen=True), 372, 195, 1.5, 62) + path('M372,418 C350,345 320,300 290,262 C360,300 440,300 510,262 C480,300 450,345 428,418 Z', '#fbd65a'))

# --- things needed
PAPER = rect(-38, -50, 76, 100, '#fff', 3)
def pencil(): return g(rect(-52, -8, 90, 16, '#f6cf3a', 2) + poly([(38, -8), (60, 0), (38, 8)], '#ecd0a0') + rect(-62, -8, 12, 16, '#f3a0b8', 2), 0, 0, 1, -30)
def ruler(): return rect(-60, -14, 120, 28, '#f5dc92', 3) + ''.join(line([(x, -14), (x, -2)], 2) for x in range(-50, 55, 10))
def bud(f='#fff'): return line([(-46, 0), (46, 0)], 7) + line([(-44, 0), (44, 0)], 3, 'stroke="#fff"') + el(-50, 0, 15, 9, f) + el(50, 0, 15, 9, '#fff')
def pen(): return rect(-56, -9, 96, 18, '#3f7fc4', 9) + poly([(40, -8), (60, 0), (40, 8)], '#9aa4b4') + rect(-20, -9, 7, 18, '#28507c', 0)
def news(): return rect(-48, -40, 96, 80, '#e9e6dc', 3) + rect(-38, -30, 76, 12, '#9a9a9a', 1) + ''.join(line([(-38, y), (-4, y)], 3) + line([(6, y), (38, y)], 3) for y in (-6, 6, 18, 30))
def cloth(): return path('M-48,-30 Q-20,-44 4,-30 Q30,-18 50,-32 L44,34 Q16,46 -8,32 Q-30,22 -50,36 Z', '#9cc9c4')
def plate(r=56): return el(0, 4, r, r * .42, STEEL) + el(0, 2, r * .74, r * .28, '#eef1f5')
def tumbler(): return path('M-32,-52 L-24,50 Q0,60 24,50 L32,-52 Z', STEEL) + el(0, -52, 32, 10, '#8a95a5')
def raisins(): return el(-18, 4, 17, 12, '#6b3a2e', 15) + el(20, -4, 17, 12, '#6b3a2e', -20)
def tape(): return circ(0, 0, 38, '#f0dca0') + circ(0, 0, 20, '#fff6e0')
def comb(f='#3f7fc4'): return rect(-58, -24, 116, 20, f, 5) + ''.join(line([(x, -4), (x, 26)], 4) for x in range(-50, 54, 9))
def tissue(): return ''.join(rect(x, y, 12, 10, '#fff', 1) for x, y in ((-34, -12), (-8, -24), (16, -6), (-16, 10), (30, 14), (4, 18)))
def phone(t=''): return rect(-30, -52, 60, 104, '#2b2f45', 10) + rect(-23, -40, 46, 78, '#bfe0f2', 3) + t
def clock(): return circ(0, 0, 44, '#fff') + line([(0, 0), (0, -28)], 5) + line([(0, 0), (20, 10)], 5)
def mag(): return line([(22, 22), (50, 50)], 12) + circ(-4, -4, 34, '#dff1fb')
def biscuit(): return circ(-10, 0, 36, '#d9a55c') + ''.join(dot(x, y, 3) for x, y in ((-24, -10), (-4, -16), (-14, 8), (6, 4))) + ''.join(dot(36 + a, 20 + b, 4, '#a8762e') for a, b in ((0, 0), (12, 6), (4, 14), (18, -4)))
def book(): return rect(-40, -50, 80, 100, '#fff', 3) + rect(-46, -50, 14, 100, '#d7553b', 3) + ''.join(line([(-22, y), (30, y)], 2) for y in range(-30, 40, 16))
def cpens(): return ''.join(rect(-36 + 20 * i, -44, 12, 84, c, 3) for i, c in enumerate((RED, '#3f7fc4', GREEN, YEL)))
def need(items, cols, **k): return wrap(rect(20, 20, 760, 560, '#f3dfb4', 20) + grid(items, cols, 25, 25, 750, 550, **k))
out['flow.a1'] = need([(FOOD[k], n) for k, n in (('rice', 'rice'), ('atta', 'atta'), ('ragi', 'ragi'), ('jaggery', 'jaggery'), ('banana', 'banana'), ('potato', 'potato'), ('mustard', 'mustard'), ('coriander', 'coriander'), ('cardamom', 'cardamom'), ('pumpkin', 'pumpkin'), ('mango', 'mango'), ('coffee', 'coffee'))] + [(g(PAPER, -18, -4, .8) + g(PAPER, 22, 4, .8), '2 sheets'), (pencil(), 'pencil')], 5, size=24, s=.9)
out['flow.a2'] = need([(g(tumbler(), -36, 0) + g(tumbler(), 36, 0), '2 steel tumblers'), (raisins(), '2 raisins'), (''.join(g(bud(), 0, -36 + 24 * i) for i in range(4)), '4 cotton buds'), (heap(YEL), 'haldi'), (rect(-76, -14, 152, 28, '#fff', 2), 'white paper strip'), (tape(), 'sticky tape'), (news(), 'old newspaper')], 3)
out['flow.a3'] = need([(PAPER, 'plain paper'), (ruler(), 'ruler'), (pencil(), 'pencil'), (cpens(), 'colour pencils')], 2, s=1.3)
out['flow.a4'] = need([(comb(), 'plastic comb'), (heap(YEL), 'haldi, a pinch'), (tissue(), 'bits of tissue paper'), (plate(70), 'steel plate')], 2, s=1.3)
out['flow.c1'] = need([(rect(-36, -36, 72, 72, '#fff', 2), 'paper square'), (tape(), 'sticky tape'), (pencil(), 'pencil'), (heap(YEL), 'haldi'), (heap('#ecd9ae'), 'atta'), (plate(), 'steel plate'), (phone(), 'phone'), (f'<ellipse cx="0" cy="0" rx="44" ry="26" fill="none" stroke="{INK}" stroke-width="12"/><ellipse cx="0" cy="0" rx="44" ry="26" fill="none" stroke="#e0913a" stroke-width="6"/>', 'rubber band'), (tumbler(), 'steel tumbler'), (news(), 'old newspaper')], 4, size=24)
out['flow.e1'] = need([(heap(YEL), 'haldi in a katori'), (g(bud(), 0, -16) + g(bud(), 0, 16), '2 cotton buds'), (pen(), 'plastic pen'), (PAPER, 'white paper'), (ruler(), 'ruler'), (pencil(), 'pencil'), (news(), 'old newspaper'), (cloth(), 'dry cloth')], 3)
out['flow.e2'] = need([(rect(-58, -26, 50, 52, '#fff', 2) + rect(8, -26, 50, 52, '#fff', 2), '2 paper squares'), (biscuit(), 'biscuit crumbs'), (katori('#8a95a5'), 'katori'), (plate(64) + el(0, 2, 44, 16, '#9cd0ec'), 'plate with water'), (clock(), 'clock'), (pencil(), 'pencil'), (book(), 'notebook'), (mag(), 'magnifying glass|(if you have one)')], 3, size=24)
out['flow.p1'] = need([(book(), 'notebook'), (pencil(), 'pencil'), (rect(-62, -46, 124, 92, '#fff', 3), 'large paper'), (cpens(), 'colour pencils'), (circ(0, -28, 26, SKIN) + path('M-26,-30 C-28,-66 28,-66 26,-30 C12,-46 -12,-46 -26,-30 Z', '#e6e6e6') + path('M-46,52 C-46,10 46,10 46,52 Z', '#9a4a8a') + dot(-9, -28, 3) + dot(9, -28, 3) + line([(-8, -16), (0, -12), (8, -16)], 3), 'somebody older to ask')], 3)

# --- steps
TABLE = rect(-10, 470, 820, 140, '#e9c48d', 0)
def sheet2(x, t): return rect(x, 110, 350, 300, '#fffdf5', 6) + B(x + 175, 158, t, 28)
def hand(x, y, s=1, f=SKIN, rot=0):  # an arm from above, fingers pointing down; x, y is the finger tips
    b = rect(-34, -560, 68, 380, '#3f8fb0', 8) + rect(-26, -185, 52, 90, f, 10) + rect(-36, -110, 72, 62, f, 18) + ''.join(rect(-35 + 18 * i, -62, 16, 58 + (4 if i in (1, 2) else -4), f, 8) for i in range(4))
    return g(b, x, y, s, rot)
out['setup.a1.1'] = wrap(B(400, 60, 'Guess first', 34) + sheet2(35, 'Insects helped') + sheet2(415, 'No insect needed') + g(heap('#4a2f22'), 400, 480, 1.2) + rect(470, 455, 90, 50, SKIN, 20) + rect(550, 445, 260, 70, '#3f8fb0', 10) + red(345, 455, 255, 350) + red(430, 435, 520, 350) + B(215, 520, 'mustard seeds', 27))
def places(x): return ''.join(f'<rect x="{x + 22 + 104 * (i % 3)}" y="{180 + 78 * (i // 3)}" width="96" height="68" rx="8" fill="none" stroke="#a9a08c" stroke-width="3" stroke-dasharray="9 7"/>' for i in range(6))
out['setup.a1.2'] = wrap(B(400, 55, 'Check one food at a time', 32) + sheet2(35, 'Insects helped').replace('height="300"', 'height="240"') + sheet2(415, 'No insect needed').replace('height="300"', 'height="240"') + places(35) + places(415)
    + ''.join(rect(20 + 88 * (i % 6), 372 + 110 * (i // 6), 80, 100, '#fff', 8) + g(FOOD[k], 60 + 88 * (i % 6), 422 + 110 * (i // 6), .68) for i, k in enumerate(('rice', 'mustard', 'banana', 'coffee', 'potato', 'pumpkin', 'mango', 'atta', 'cardamom', 'jaggery', 'coriander', 'ragi')))
    + rect(575, 380, 200, 196, '#fff', 8) + B(675, 424, 'answers', 28) + ''.join(line([(600, y), (750, y)], 3) for y in (455, 485, 515, 545)))
def tcut(x, kind):  # a tumbler cut open to show the inside
    b = TABLE * 0 + path(f'M{x - 110},200 L{x - 84},500 L{x + 84},500 L{x + 110},200', '#e6ebf1', 8) + el(x, 484, 24, 15, '#6b3a2e')
    if kind == 1: b += ''.join(g(bud(YEL), x + dx, 195, .95, r) for dx, r in ((-82, 180 + 20), (82, -20))) + ''.join(g(bud(YEL), x + dx, 188, .8, r) for dx, r in ((-42, 180 + 60), (42, -60)))
    else: b += rect(x - 104, 214, 208, 74, '#fff', 2)
    return b
def fl1(x): return path(f'M{x - 110},200 L{x - 84},500 L{x + 84},500 L{x + 110},200', '#e6ebf1', 8) + el(x, 484, 24, 15, '#6b3a2e') + ''.join(line([(x + sg * 150, y0), (x + sg * 70, y1)], 8) + line([(x + sg * 148, y0), (x + sg * 72, y1)], 4, 'stroke="#fff"') + el(x + sg * 62, y1 + 5, 20, 12, YEL, sg * -25) for sg in (-1, 1) for y0, y1 in ((165, 205), (205, 245)))
def fl2t(x, h=''): return path(f'M{x - 110},200 L{x - 84},500 L{x + 84},500 L{x + 110},200', '#e6ebf1', 8) + el(x, 484, 24, 15, '#6b3a2e') + rect(x - 101, 216, 202, 74, '#fff', 2)
out['setup.a2.0'] = wrap(rect(-10, 504, 820, 110, '#e9c48d', 0) + fl1(210) + fl2t(590) + B(210, 50, 'flower 1', 32) + B(590, 50, 'flower 2', 32) + lab(210, 120, '4 cotton buds with haldi', 130, 132, 140, 190, 25) + lab(590, 120, 'strip of white paper', 590, 132, 590, 230, 25) + lab(400, 400, 'raisin', 368, 412, 240, 478, 26) + line([(430, 412), (562, 478)], 3) + B(400, 565, 'The front is cut away, so you can see inside.', 25))
out['setup.a2.1'] = wrap(rect(-10, 504, 820, 110, '#e9c48d', 0) + fl1(400) + hand(400, 455, .95) + red(470, 60, 470, 150) + B(570, 110, 'reach in', 28) + B(150, 400, 'flower 1', 32) + B(400, 565, 'Take the raisin, then look at your hand.', 27))
out['setup.a2.2'] = wrap(rect(-10, 504, 820, 110, '#e9c48d', 0) + fl2t(400) + hand(400, 455, .95) + red(470, 60, 470, 150) + B(575, 110, 'same hand', 28) + B(150, 400, 'flower 2', 32) + B(400, 565, 'Don’t wipe your hand first.', 27))
def strip(y, lines): return rect(20, y, 760, 230, '#fff', 4) + ''.join(rect(38 + 122 * i, y + 20, 112, 130, '#fffdf5', 3) + B(56 + 122 * i, y + 50, str(i + 1), 26) + (line([(42 + 122 * i, y + 175), (146 + 122 * i, y + 175)], 3) + line([(42 + 122 * i, y + 200), (120 + 122 * i, y + 200)], 3) if lines else '') for i in range(6))
out['setup.a3.2'] = wrap(B(400, 65, 'Look from box 1 to box 6', 32) + red(80, 105, 720, 105) + strip(135, True) + rect(20, 420, 760, 90, '#fff', 4) + B(45, 475, 'My question:', 28, 'start') + line([(230, 480), (740, 480)], 3) + g(pencil(), 700, 540, 1.3))
def combp(t, sub, q): return wrap(B(400, 60, t, 32) + rect(-10, 490, 820, 120, '#e9c48d', 0) + el(400, 460, 300, 70, STEEL) + el(400, 455, 240, 50, '#eef1f5') + path('M330,470 Q400,385 470,470 Z', YEL) + ''.join(rect(x, y, 14, 11, '#fff', 1) for x, y in ((230, 455), (270, 480), (290, 440), (510, 445), (540, 478), (570, 455)))
    + g(comb(), 400, 260, 2.2) + rect(520, 185, 290, 54, SKIN, 24) + line([(190, 335), (190, 420)], 4) + line([(178, 335), (202, 335)], 4) + line([(178, 420), (202, 420)], 4) + B(110, 385, '1 cm', 30) + B(640, 380, 'don’t touch', 27) + (B(400, 385, '?', 60, col=RED) if q else '') + B(400, 570, sub, 28))
out['setup.a4.0'] = combp('Before rubbing', 'Does anything move?', False)
out['setup.a4.2'] = combp('After rubbing', 'Look closely at the teeth. What is different?', False)
GR = 24
def carpenter():  # a carpenter bee on her back under the flower, holding on; her feet reach up to y = -100
    b = el(-70, 26, 88, 24, '#8fa3c4', 22, 'opacity=".75"') + el(-50, 50, 70, 20, '#8fa3c4', 38, 'opacity=".75"')
    b += ''.join(line([(x, -22), (x + d, -58), (x + d * .5 - x * .5, -98)], 8) for x, d in ((-28, -34), (0, -14), (26, 26)))
    b += el(-92, 2, 82, 50, '#1f2130') + ''.join(path(f'M{-120 + 34 * k},{-42 - 3 * k} q-14,44 0,88', 'none', 4, '#3f4560') for k in range(3)) + el(4, 0, 52, 46, '#2b2f45') + circ(74, -2, 36, '#1f2130') + el(86, -12, 11, 16, '#5a5f7d', -14) + line([(92, 22), (112, 46), (128, 40)], 5) + line([(80, 30), (92, 62), (108, 64)], 5)
    return b + path('M-130,-26 Q-100,-42 -66,-36', 'none', 6, '#7d86ad')
def brinjal(x, y):  # the flower hangs down: petals open like a star, the yellow anthers in a cone in the middle
    P = '#a678d0'
    b = path('M0,-110 C-6,-150 -40,-180 -90,-200', 'none', 18, INK) + path('M0,-110 C-6,-150 -40,-180 -90,-200', 'none', 10, '#6f9a4a')
    b += ''.join(path(d, P) for d in ('M-20,-70 C-90,-110 -190,-70 -215,10 C-150,20 -70,10 -16,-20Z', 'M20,-70 C90,-110 190,-70 215,10 C150,20 70,10 16,-20Z', 'M-30,-66 C-110,-60 -140,20 -120,90 C-70,70 -20,20 -6,-20Z', 'M30,-66 C110,-60 140,20 120,90 C70,70 20,20 6,-20Z'))
    b += ''.join(path(d, 'none', 3, '#7a4ea8') for d in ('M-40,-46 Q-120,-50 -196,2', 'M40,-46 Q120,-50 196,2', 'M-34,-34 Q-90,10 -112,74', 'M34,-34 Q90,10 112,74'))
    b += poly([(-46, -58), (-26, -112), (0, -120), (26, -112), (46, -58), (20, -72), (0, -52), (-20, -72)], '#6f9a4a')
    b += ''.join(el(dx, 22, 15, 62, '#f7c81e', r) for dx, r in ((-26, 10), (26, -10), (0, 0)))
    return g(b + line([(0, 80), (0, 104)], 5, 'stroke="#6f9a4a"'), x, y)
out['term.13'] = wrap(brinjal(400, 230) + g(carpenter(), 400, 412, 1.15) + grains([(352, 322), (444, 318), (372, 352), (428, 350), (334, 372), (456, 378), (392, 372), (414, 388), (350, 404), (300, 378), (322, 398), (476, 398)], 6)
    + ''.join(path(d, 'none', 5, RED) for d in ('M196,350 q-16,26 0,52', 'M172,340 q-22,36 0,74', 'M556,360 q16,26 0,52', 'M580,350 q22,36 0,74')) + B(120, 310, 'bzzz!', 30, col=RED) + B(660, 250, 'brinjal flower', 27) + B(400, 545, 'She holds on and buzzes. Pollen falls on her.', 29))
out['setup.e1.0'] = wrap(rect(-10, 490, 820, 120, '#e9c48d', 0) + g(bud(), 200, 180, 2.4) + B(200, 260, 'fuzzy: a cotton bud', 28) + g(pen(), 590, 180, 2.4) + B(590, 260, 'smooth: back end of a pen', 28) + lab(420, 90, 'this end', 438, 102, 458, 152, 26) + g(heap(YEL), 400, 420, 1.9) + B(400, 540, 'haldi is the pollen', 28))
out['setup.e1.1'] = wrap(rect(40, 30, 720, 420, '#fff', 4) + ''.join(B(95, 78 + 66 * r, 'Bud' if r < 3 else 'Pen', 28) + ''.join(rect(140 + 40 * i, 52 + 66 * r, 40, 36, '#fffdf5', 0) for i in range(15)) for r in range(6)) + line([(140, 452), (140, 480)], 3) + line([(180, 452), (180, 480)], 3) + line([(140, 470), (180, 470)], 3) + B(160, 512, '1 cm', 26) + B(480, 512, '15 boxes in each row', 28) + g(ruler(), 250, 555, 1.1) + g(pencil(), 560, 552, .9))
def rowb(y, n): return ''.join(rect(330 + 29 * i, y, 29, 34, '#fffdf5', 0) for i in range(n))
out['setup.e1.2'] = wrap(rect(20, 30, 270, 540, '#f3e7cd', 14) + rect(305, 30, 475, 540, '#f3e7cd', 14) + B(155, 80, 'dip once', 31) + g(heap(YEL), 155, 330, 1.9) + g(bud(YEL), 155, 185, 1.5, -90) + path('M110,180 q45,-34 90,0', 'none', 5, RED) + red(190, 172, 204, 186) + B(155, 455, 'press, turn once,', 26) + B(155, 489, 'knock on the rim', 26)
    + B(542, 80, 'then go from box to box', 29) + rect(318, 290, 450, 60, '#fff', 2) + rowb(303, 15) + g(bud(YEL), 345, 232, 1.35, -90) + red(390, 250, 740, 250) + B(342, 385, '1', 27) + B(400, 385, '2, 3 …', 27) + B(750, 385, '15', 27) + B(542, 455, 'Press and turn once in each.', 27) + B(542, 489, 'Don’t dip again.', 27))
def ttable(rows, cols, x, y, w, h, first): return ''.join(rect(x + (first if j else 0) + (j - 1) * w * (j > 0), y + i * h, w if j else first, h, '#fff', 0) for i in range(rows) for j in range(cols))
out['setup.e1.5'] = wrap(B(400, 75, 'Which carrier marked more boxes?', 32) + ttable(3, 5, 40, 120, 125, 100, 220) + ''.join(B(322 + 125 * i, 180, t, 26) for i, t in enumerate(('Try 1', 'Try 2', 'Try 3', 'Middle'))) + B(150, 180, 'Carrier', 26) + B(150, 280, 'Cotton bud', 28) + B(150, 380, 'Smooth pen', 28) + ''.join(B(322 + 125 * i, 285 + 100 * j, '?', 36, col=RED) for i in range(4) for j in range(2)) + B(400, 500, 'Now look at the cotton closely.', 28) + B(400, 536, 'Where is the haldi?', 28))
def crumbs(x, y, w, h): return rect(x, y, w, h, '#fff', 2) + ''.join(dot(x + w * (i % 5 + .5) / 5, y + h * (i // 5 + .5) / 4, 5, '#a8762e') for i in range(20))
ANTS = ''.join(g(antS(), x, 130, .75) for x in range(90, 760, 110))
out['setup.e2.0'] = wrap(f'<rect width="800" height="160" y="0" fill="#dbe7ea"/>' + line([(0, 160), (800, 160)], 4) + ANTS + B(400, 60, 'Find a line of small ants', 31) + circ(300, 370, 32, '#d9a55c') + g(el(0, 0, 32, 20, '#f6ecd0', 0), 500, 370) + B(300, 450, 'crumb', 28) + B(500, 450, 'sesame seed', 28) + B(400, 520, 'Each crumb is as small as a sesame seed.', 27) + B(400, 555, '(Both are drawn much larger here.)', 25))
def bset(x, y): return el(x, y + 110, 165, 48, STEEL) + el(x, y + 106, 142, 37, '#9cd0ec') + path(f'M{x - 78},{y + 108} C{x - 76},{y + 30} {x - 50},{y + 14} {x - 44},{y + 12} L{x + 44},{y + 12} C{x + 50},{y + 14} {x + 76},{y + 30} {x + 78},{y + 108} Z', '#b9c2cf') + poly([(x - 90, y + 14), (x + 90, y + 14), (x + 66, y - 42), (x - 66, y - 42)], '#fff') + ''.join(dot(x - 62 + 31 * (i % 5) + (1 - i // 5 * .6) * 0, y - 32 + 13 * (i // 5), 4.5, '#a8762e') for i in range(20))
out['setup.e2.1'] = wrap(ANTS.replace('translate(640', 'translate(1900').replace('translate(750', 'translate(1900') + line([(0, 160), (800, 160)], 4) + red(200, 250, 200, 180) + red(200, 210, 200, 275) + B(290, 235, '30 cm', 29) + crumbs(110, 290, 180, 150) + B(200, 490, 'paper A', 30) + B(200, 525, '20 crumbs', 26) + line([(400, 190), (400, 560)], 3) + bset(600, 310) + B(600, 510, 'paper B', 30) + B(600, 545, '20 crumbs, water all around', 25) + lab(600, 230, 'katori upside down', 448, 242, 532, 385, 25))
def notebook(x, y, w, h): return rect(x, y, w, h, '#fff', 4) + rect(x - 14, y, 18, h, '#d7553b', 3)
out['setup.e2.5'] = wrap(notebook(40, 60, 720, 420) + ttable(6, 3, 65, 90, 100, 60, 110) + B(120, 130, 'min', 25) + B(225, 130, 'ants', 25) + B(325, 130, 'crumbs', 24) + ''.join(B(120, 190 + 60 * i, str(5 * i), 26) + B(225, 190 + 60 * i, '?', 28, col=RED) + B(325, 190 + 60 * i, '?', 28, col=RED) for i in range(5))
    + line([(450, 100), (450, 400), (730, 400)], 5) + dot(450, 130, 9, RED) + B(590, 270, 'your line', 29) + B(590, 440, 'minutes', 26) + B(590, 80 + 40, 'crumbs left', 26) + B(400, 540, 'When did the crumbs go fastest?', 31))
def cardp(x, y): return ''.join(rect(x + 5 * i, y - 6 * i, 120, 160, '#fffdf5', 8) for i in range(5)) + ''.join(line([(x + 40, y + 30 + 24 * k), (x + 120, y + 30 + 24 * k)], 3) for k in range(3))
out['setup.g1.3'] = wrap(f'<rect width="800" height="600" fill="#dcb98a"/>' + ''.join(circ(x + 72, 130, 58, c) + B(x + 72, 232, t, 29) + cardp(x, 320) for x, c, t in ((70, '#f8e08a', 'Colony work'), (330, '#f3b6d0', 'Pollinating'), (590, '#bfe0b8', 'Recycling'))) + B(400, 555, 'One pile for each kind of work', 29))
def ptube(x, y, s=1, fill=True, rot=0): return g(rect(-22, -90, 44, 170, '#fff', 4) + (rect(-18, -5, 36, 82, YEL, 2) if fill else '') + rect(-26, 74, 52, 16, '#f0dca0', 2) + rect(-26, -96, 52, 16, '#f0dca0', 2) + dot(0, 82, 5), x, y, s, rot)
out['setup.c1.0'] = wrap(''.join(panel(20 + 385 * (i % 2), 15 + 290 * (i // 2), 375, 280, '#f3e7cd') for i in range(4))
    + g(rect(-95, -24, 190, 48, '#fff', 20) + rect(-20, -28, 46, 16, '#f0dca0', 2) + rect(95, -9, 60, 18, '#f6cf3a', 2) + rect(-130, -9, 36, 18, '#f6cf3a', 2), 205, 120) + B(207, 225, '1. Roll paper round a pencil,', 25) + B(207, 255, 'tape it, pull the pencil out.', 25)
    + g(rect(-24, -85, 48, 150, '#fff', 4) + rect(-30, 52, 60, 20, '#f0dca0', 2), 592, 120) + B(592, 225, '2. Fold one end shut', 25) + B(592, 255, 'and tape it.', 25)
    + g(rect(-24, -85, 48, 150, '#fff', 4) + rect(-20, -8, 40, 62, YEL, 2) + rect(-30, 52, 60, 20, '#f0dca0', 2), 207, 410) + B(207, 530, '3. Fill it half full', 25) + B(207, 560, 'with haldi and atta.', 25)
    + g(rect(-22, -85, 44, 150, '#fff', 4) + rect(-18, -8, 36, 62, YEL, 2) + rect(-28, 52, 56, 20, '#f0dca0', 2) + rect(-28, -95, 56, 20, '#f0dca0', 2) + dot(0, -85, 6), 500, 415) + lab(665, 385, 'one small hole', 575, 370, 512, 334, 24) + B(592, 530, '4. Tape the open end,', 25) + B(592, 560, 'and poke one small hole.', 25))
def threep(names, d): return wrap(B(400, 55, 'Ten seconds for each', 31) + pan3(names) + ''.join(d))
def pl(x): return el(x, 430, 90, 22, STEEL) + el(x, 428, 66, 14, '#eef1f5')
out['setup.c1.1'] = threep(['1. Flick', '2. Shake', '3. Knock'], [pl(138) + ptube(150, 250, .9) + rect(20, 222, 62, 26, SKIN, 12) + rect(70, 226, 50, 14, SKIN, 7) + red(70, 190, 112, 205), pl(400) + ptube(400, 250, .9) + red(460, 250, 460, 170) + red(460, 240, 460, 330), pl(662) + ptube(592, 335, .9, True, 0) + red(700, 330, 635, 330)])
out['setup.c1.2'] = threep(['4. On a phone|that vibrates', '5. On a rubber band|that you pluck', '6. At your throat|while you hum'], [pl(138) + g(phone(), 180, 255, 1.3) + ptube(110, 255, .85) + ''.join(path(f'M{x},215 q10,18 0,36 q-10,18 0,36', 'none', 4, RED) for x in (232, 246)),
    g(tumbler(), 365, 365, 1.5) + line([(308, 288), (422, 288)], 8, 'stroke="#e0913a"') + ptube(436, 245, .7) + pl(450).replace('rx="90"', 'rx="52"').replace('rx="66"', 'rx="36"') + red(365, 220, 365, 275),
    circ(640, 190, 52, SKIN) + path('M588,186 C584,112 696,112 692,186 C670,150 612,150 588,186 Z', '#2b2030') + dot(660, 190, 5) + el(670, 216, 9, 6, '#7a2f2a') + rect(618, 236, 44, 60, SKIN, 6) + path('M560,420 C560,310 600,290 640,290 C690,290 720,310 720,420 Z', '#9a4a8a') + ptube(686, 300, .62, True, 0) + pl(706).replace('rx="90"', 'rx="48"').replace('rx="66"', 'rx="32"') + ''.join(path(f'M{x},250 q8,12 0,24 q-8,12 0,24', 'none', 4, RED) for x in (600, 586))])

# --- worksheets and words
def openfl(x, f): return bloom(x, 300, 150, f) + rect(x - 7, 235, 14, 50, '#a9c95a', 3) + circ(x, 226, 17, '#e8c84a') + ''.join(line([(x + 20 * sg, 290), (x + 62 * sg, 262)], 5) + el(x + 70 * sg, 254, 11, 18, '#e9a51e', 40 * sg) for sg in (-1, 1))
out['ws.ws-core.14'] = wrap(openfl(180, '#f3a0b8') + openfl(620, '#f3a0b8') + B(180, 560, 'flower 1', 30) + B(620, 560, 'flower 2', 30) + lab(400, 110, 'stigma', 350, 115, 200, 218, 27) + line([(450, 115), (602, 218)], 3) + lab(400, 500, 'anther', 355, 480, 258, 276, 27) + line([(445, 480), (545, 276)], 3))
out['ws.ws-stretch.14'] = wrap(cutflower(400, 340) + ''.join(el(400 + sg * 27, 388, 10, 8, '#bfe6f5') for sg in (-1, 1)) + lab(620, 100, 'A', 598, 98, 438, 174, 40) + lab(660, 260, 'B', 634, 250, 488, 262, 40) + lab(640, 460, 'C', 612, 445, 440, 390, 40))
out['term.0'] = wrap(g(el(0, 60, 125, 115, '#8a5a40') + el(-62, 40, 26, 36, INK) + el(62, 40, 26, 36, INK) + path('M-34,160 Q-50,205 -8,212 Q-4,180 -10,168 Z', '#d2a070') + path('M34,160 Q50,205 8,212 Q4,180 10,168 Z', '#d2a070') + ''.join(line([(sg * 40, -48), (sg * 95, -150), (sg * 205, -120)], 11) for sg in (-1, 1)), 400, 310) + lab(400, 80, 'two antennae', 320, 92, 300, 150, 31) + line([(480, 92), (500, 150)], 3))
out['term.9'] = wrap(path('M-10,330 C200,300 330,300 470,300', 'none', 46, INK) + path('M-10,330 C200,300 330,300 470,300', 'none', 38, '#e2607a') + ''.join(line([(150 + 55 * i, 300), (160 + 55 * i, 300 + sg * 62)], 5) + el(162 + 55 * i, 300 + sg * 70, 15, 11, '#e9a51e') for i in range(5) for sg in (-1, 1)) + ''.join(line([(465, 300), (600, 300 + d)], 9, 'stroke="#c23a52"') + circ(615, 300 + d, 25, '#c9283f') for d in (-130, -66, 0, 66, 130)) + grains([(605, 290), (622, 232), (610, 370)], 7)
    + lab(220, 110, 'anthers, which make pollen', 230, 122, 264, 215, 28) + lab(610, 540, 'stigma: five sticky tips', 612, 512, 615, 462, 28) + B(400, 50, 'The end of the long tube in a hibiscus', 28))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

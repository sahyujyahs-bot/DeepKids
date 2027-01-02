"""Pictures of sci.seeds-and-life-cycles.seeds-and-germination.L5: python3 rw_germination_l5.py <out folder>"""
import math, os, sys
from insects_l3 import INK, wrap, circ, dot, line, poly, el, arrow
from l45_h4 import rect, path, dashed
from l5_two_strands import big
GREEN, CREAM, BLUE, STEEL, RED, MUD, LEAF = '#7fae3c', '#f4e3b2', '#bfe0f2', '#dfe4ec', '#c8452f', '#9a6b42', '#6fb04a'
P = {}


def chip(x, y, s, size=25, f='#fffdf5'):
    w = len(s) * size * .56 + 24
    return rect(x - w / 2, y - size * .95, w, size * 1.45, f, 8) + big(x, y, s, size)


def tube(d, w=12, f='#fffdf5'):
    st = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{d}" {st} stroke="{INK}" stroke-width="{w + 7}"/><path d="{d}" {st} stroke="{f}" stroke-width="{w}"/>'


def seed(x, y, s=1, f=GREEN, rot=0): return el(x, y, 20 * s, 14 * s, f, rot) + el(x, y + 9 * s, 6 * s, 2.5 * s, '#fffdf5', rot) * (s > 1.4)


def sprout(x, y, s=1, n=34, f=GREEN): return tube(f'M{x},{y + 8 * s} q{6 * s},{n * s * .5} {-4 * s},{n * s}', 7 * s) + seed(x, y, s, f)


def small(x, y, f=GREEN, r=9): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7}" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'


def lot(x, y, cols, rows, dx=26, dy=24, f=GREEN, r=9): return ''.join(small(x + i * dx, y + j * dy, f, r) for j in range(rows) for i in range(cols))


def rooted(x, y, r=9): return f'<path d="M{x},{y} q3,9 -2,17" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M{x},{y} q3,9 -2,17" stroke="#fffdf5" stroke-width="4" fill="none" stroke-linecap="round"/>' + small(x, y, GREEN, r)


def plate(x, y, r, cloth=BLUE):
    q = r * 1.18
    return circ(x, y, r, '#c9cfda') + circ(x, y, r * .86, STEEL) + (rect(x - q / 2, y - q / 2, q, q, cloth, 8) if cloth else '')


def group(x, y, r=95, cloth=BLUE): return plate(x, y, r, cloth) + lot(x - r * .44, y - r * .36, 5, 4, r * .22, r * .24, r=r * .085)


def bowl(x, y, w=150, water=None, n=(6, 3), h=62):
    b = lot(x - w * .26, y - 12, *n, dx=w * .52 / max(1, n[0] - 1), dy=9, r=8)
    return el(x, y, w / 2, 26, water or '#b8bfcc') + b + path(f'M{x - w / 2},{y} Q{x - w * .36},{y + h + 12} {x},{y + h + 12} Q{x + w * .36},{y + h + 12} {x + w / 2},{y} Q{x},{y + 50} {x - w / 2},{y} Z', STEEL)


def katori(x, y, w=170, water=None, cube=False):
    return el(x, y, w / 2, 24, water or '#b8bfcc') + (ice(x - 28, y - 46) if cube else '') + path(f'M{x - w / 2},{y} Q{x - w * .36},{y + 74} {x},{y + 74} Q{x + w * .36},{y + 74} {x + w / 2},{y} Q{x},{y + 46} {x - w / 2},{y} Z', STEEL)


def ice(x, y, s=58): return rect(x, y, s, s, '#dff2fb', 10) + line([(x + 12, y + 16), (x + 12, y + 34)], 3, 'stroke="#ffffff"')


def jar(x, y, w=110, h=200, water=0, f='#eef6f6', lid='#b8bfcc'):
    return rect(x, y, w, h, f, 16) + (f'<rect x="{x + 4}" y="{y + h - water}" width="{w - 8}" height="{water - 4}" rx="10" fill="#8cc5ea"/>' if water else '') + rect(x - 6, y - 24, w + 12, 28, lid, 8)


def ruler(x, y, cm, n, mark=True):
    b = rect(x - 14, y, cm * n + 40, 54, '#f6cf52', 6)
    for i in range(n * 10 + 1): b += line([(x + i * cm / 10, y + 2), (x + i * cm / 10, y + (24 if i % 10 == 0 else 12))], 2.5)
    return b + ''.join(big(x + i * cm, y + 47, str(i), 23) for i in range(n + 1))


def flake(x, y, r=26):
    return ''.join(line([(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], 5, 'stroke="#3f86c9"') for a in (0, math.pi / 3, 2 * math.pi / 3))


def clock(x, y, r=46): return circ(x, y, r, '#fffdf5') + line([(x, y), (x, y - r * .65)], 5) + line([(x, y), (x + r * .45, y)], 5) + dot(x, y, 5)


def leaves(x, y, s=1): return path(f'M{x},{y} q{-50 * s},{-34 * s} {-62 * s},{4 * s} q{30 * s},{24 * s} {62 * s},{-4 * s} Z', LEAF) + path(f'M{x},{y} q{50 * s},{-34 * s} {62 * s},{4 * s} q{-30 * s},{24 * s} {-62 * s},{-4 * s} Z', LEAF)


# inside a seed
def opened(num):
    b = ''
    for x in (250, 560): b += el(x, 340, 138, 170, '#c89a58') + el(x, 340, 122, 154, CREAM)
    b += tube('M250,238 Q262,190 318,150', 22) + tube('M250,238 Q244,262 250,284', 12, '#cfe08a') + path('M250,284 q-34,14 -30,52 q28,-8 30,-52 Z', LEAF) + path('M250,284 q34,14 30,52 q-28,-8 -30,-52 Z', LEAF)
    at = [((690, 300), (690, 120), 'seed coat', 1), ((560, 380), (560, 560), 'cotyledon (food)', 2), ((322, 146), (400, 84), 'radicle (first root)', 3), ((246, 312), (110, 560), 'plumule (first shoot)', 4)]
    for (x, y), (lx, ly), s, n in at:
        up = ly > y
        b += line([(x, y), (lx if n != 4 else 190, ly - 38 if up else ly + 14)], 3) + dot(x, y, 6)
        if num: b += rect(lx - 95 if n != 4 else 95, ly - 36, 190, 46, '#fffdf5', 6) + big(lx - 76 if n != 4 else 114, ly - 4, f'{n}.', 27)
        else: b += big(lx if n != 4 else 190, ly, s, 27)
    return b


P['expl.0'] = opened(False)
P['ws.ws-core.2'] = opened(True)
# what a seed needs
b = seed(400, 365, 3.4)
for x, c in ((150, BLUE), (400, '#e9f3ee'), (650, '#fbd9b8')): b += rect(x - 115, 40, 230, 190, c, 18)
b += ''.join(path(f'M{x},{y} q-20,34 0,42 q20,-8 0,-42 Z', '#4aa3df') for x, y in ((110, 95), (150, 120), (192, 92)))
b += ''.join(circ(x, y, 13, '#e8743b') + circ(x + 20, y, 13, '#e8743b') for x, y in ((320, 110), (400, 130), (455, 95)))
b += rect(638, 56, 24, 92, '#fffdf5', 12) + circ(650, 152, 20, RED) + f'<rect x="645" y="88" width="10" height="60" fill="{RED}"/>'
b += big(150, 215, 'water', 30) + big(400, 190, 'oxygen', 30) + big(400, 218, 'from the air', 24) + big(650, 220, 'warmth', 30)
b += arrow(190, 245, 318, 330) + arrow(400, 245, 400, 305) + arrow(610, 245, 482, 330)
b += big(400, 480, 'All three together, and the seed can wake', 30) + big(400, 535, 'Most seeds don\'t need light or soil to germinate', 26)
P['expl.2'] = b
# a fair test
b = ''
for x, c, t, u in ((140, BLUE, 'control group', 'wet, light, warm'), (400, '#f3ead2', 'one thing changed:', 'dry cloth'), (660, BLUE, 'one thing changed:', 'no light')):
    b += group(x, 270, 112, c) + big(x, 440, t, 26) + big(x, 478, u, 26, '#b2451f')
b += path('M540,398 L540,145 L780,145 L780,398 Z', '#4d4660', extra='opacity=".82"') + big(660, 188, 'dark box', 26, '#ffffff')
b += big(400, 90, 'Same seeds, same number, same shelf', 30) + line([(270, 150), (270, 500)], 2.5) + line([(530, 120), (530, 500)], 2.5)
P['expl.3'] = b
b = rect(250, 50, 300, 430, '#e7edf5', 20) + rect(275, 75, 250, 380, '#9fb6cf', 10) + line([(275, 350), (525, 350)], 5) + group(400, 245, 92) + flake(320, 120, 24)
b += chip(130, 200, 'cold', 30, BLUE) + arrow(185, 200, 290, 225) + chip(670, 200, 'dark', 30, '#cfc9dd') + arrow(612, 200, 508, 225) + big(400, 550, 'Two things changed. Which one made the difference?', 29)
P['expl.3.0'] = b
# percentages
b = rect(60, 110, 290, 290, BLUE, 12) + sprout(150, 240, 1.3) + seed(260, 245, 1.3, '#a88c5a') + big(205, 80, 'test with 2 seeds', 28) + big(205, 450, '1 dead: 1 of 2 grow', 26) + big(205, 500, '50 percent', 34, RED)
b += rect(440, 110, 300, 290, BLUE, 12) + big(590, 80, 'test with 20 seeds', 28) + big(590, 450, '1 dead: 19 of 20 grow', 26) + big(590, 500, '95 percent', 34, '#2c7a4b')
b += ''.join((small(486 + i * 52, 150 + j * 66, '#a88c5a', 13) if (i, j) == (3, 1) else rooted(486 + i * 52, 150 + j * 66, 13)) for i in range(5) for j in range(4))
P['expl.4'] = b
b = rect(60, 90, 440, 400, BLUE, 12) + ''.join((small(110 + i * 85, 140 + j * 95, '#a88c5a', 20) if (i, j) in ((2, 1), (3, 2)) else sprout(110 + i * 85, 140 + j * 95, 1, 30)) for i in range(5) for j in range(4))
b += big(650, 190, '20 seeds', 30) + big(650, 240, 'each is 5 percent', 26) + big(650, 320, '18 with a root', 30) + big(650, 380, '18 x 5 = 90', 32, '#2c7a4b') + big(650, 430, '90 percent', 34, '#2c7a4b') + big(280, 550, '2 without a root', 26)
P['expl.4.0'] = b
# water
b = big(400, 70, 'How much of the weight is water? (blue)', 32)
for x, n, t in ((150, 1, 'dry moong'), (400, 6, 'you'), (650, 9, 'long sprouts')):
    b += ''.join(rect(x - 60, 440 - i * 34, 120, 34, '#4aa3df' if i < n else CREAM, 2) for i in range(10)) + big(x, 520, t, 29) + big(x, 558, f'about {n} of 10', 25, '#2f6fae')
P['expl.5'] = b


# cells
def parts(pts, s=1): return ''.join((poly([(round(x + 15 * s * math.cos(a * math.pi / 3)), round(y + 15 * s * math.sin(a * math.pi / 3))) for a in range(6)], '#f2a541') if i % 2 else el(x, y, 20 * s, 13 * s, '#a78bd0', 30 * i)) for i, (x, y) in enumerate(pts))


WET = [(130, 230), (215, 205), (290, 260), (150, 330), (235, 300), (280, 370), (190, 395)]
DRY = [(x, y) for y, xs in ((232, (560, 600, 640)), (266, (535, 575, 618, 662)), (300, (530, 572, 615, 660)), (334, (540, 582, 625, 664)), (368, (562, 602, 642))) for x in xs]
b = circ(205, 300, 155, BLUE) + parts(WET) + ''.join(arrow(x, y, x + dx, y + dy) for x, y, dx, dy in ((110, 262, 2, 62), (322, 275, -14, 62), (232, 325, 32, 42), (175, 190, -52, 2))) + circ(600, 300, 112, '#e9c46a') + parts(DRY, .95)
b += big(205, 100, 'cell with water', 30) + big(600, 100, 'cell of a dry seed', 30) + big(205, 500, 'the parts can move', 27) + big(600, 460, 'set hard: the parts', 27) + big(600, 494, 'are held still', 27)
b += parts([(150, 562), (395, 562)]) + big(185, 571, 'protein', 25, a='start') + big(425, 571, 'sugar', 25, a='start') + big(700, 571, 'not to scale', 23)
P['expl.6'] = b


def spike(x, y, rot, n=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({n})">' + poly([(-62, 0), (-36, -13), (36, -13), (62, 0), (36, 13), (-36, 13)], '#ffffff') + line([(-34, 0), (34, 0)], 2, 'stroke="#8cc5ea"') + '</g>'


b = rect(20, 20, 760, 480, '#dcebf5', 18) + flake(400, 80) + circ(205, 290, 145, '#8cc5ea') + parts([(170, 240), (235, 330), (165, 335)]) + spike(95, 210, 35) + spike(320, 220, -40) + spike(215, 420, 80) + spike(225, 265, 10, .9)
b += circ(600, 290, 105, '#e9c46a') + parts([(x, y - 10) for x, y in DRY], .9) + big(205, 110, 'soaked seed', 30) + big(600, 110, 'dry seed', 30)
b += big(400, 250, 'ice', 27) + big(400, 282, 'crystal', 27) + line([(398, 228), (350, 205)], 3) + big(600, 455, 'no ice, nothing torn', 27) + line([(90, 325), (60, 440)], 3) + big(112, 475, 'membrane', 25) + line([(688, 232), (715, 190)], 3) + big(705, 180, 'membrane', 25)
b += big(400, 550, 'Cells in the freezer, much larger than life', 27)
P['expl.7'] = b
# dormant lotus
b = f'<rect width="800" height="250" fill="#bfe0f2"/><rect y="250" width="800" height="350" fill="{MUD}"/>' + line([(0, 250), (800, 250)], 4)
b += el(210, 410, 78, 56, '#4a3626') + el(580, 430, 78, 56, '#4a3626') + poly([(618, 392), (648, 404), (630, 432)], CREAM) + tube('M632,402 Q672,330 640,220 Q632,170 650,130', 12, '#8cc46a') + el(640, 112, 46, 18, LEAF, -12)
b += ''.join(arrow(x, 285, x2, 340) for x, x2 in ((150, 172), (210, 210), (270, 248))) + big(210, 200, 'water', 30, '#2f6fae') + chip(210, 520, 'closed: no water gets in', 24) + chip(590, 540, 'cut open: water got in', 24) + big(540, 110, 'shoot', 28)
P['expl.9'] = b
# soil seed bank
b = f'<rect width="800" height="210" fill="#dff0f7"/><rect y="210" width="800" height="390" fill="{MUD}"/>' + line([(0, 210), (800, 210)], 4)
for x in (150, 300, 690): b += seed(x, 232, .8, '#d9a860') + tube(f'M{x},{222} q6,-40 0,-76', 7, '#8cc46a') + leaves(x, 148, .7)
for i, (x, y) in enumerate(((60, 300), (130, 360), (215, 320), (240, 420), (380, 300), (90, 470), (200, 500), (390, 480), (470, 380), (540, 300), (610, 430), (700, 350), (740, 490), (560, 510), (330, 550), (660, 555))): b += small(x, y, ('#d9a860', '#e9dcc0', '#3b3330', '#c8452f')[i % 4], 11)
b += chip(490, 120, 'near the top: these woke') + chip(440, 440, 'deeper: alive and waiting')
P['expl.10'] = b


# seed bank steps
def packet(x, y, w=70, h=92): return rect(x - w / 2, y - h / 2, w, h, '#c9cfda', 5) + line([(x - w / 2 + 6, y - h / 2 + 14), (x + w / 2 - 6, y - h / 2 + 14)], 3) + rect(x - w * .3, y - 12, w * .6, 32, '#fffdf5', 3)


b = ''
ic = [line([(138, 210), (150, 120)], 5) + ''.join(small(150 + dx, 90 + dy, '#d9a860', 12) for dx, dy in ((-16, 30), (14, 26), (-12, 8), (14, 4), (0, -12))) + rect(178, 130, 44, 56, '#fffdf5', 3) + line([(186, 148), (214, 148)], 3) + line([(186, 164), (210, 164)], 3),
      plate(400, 145, 66) + ''.join(rooted(372 + i * 28, 122 + j * 34, 9) for i in range(3) for j in range(2)),
      rect(580, 150, 140, 16, '#c89a58', 4) + lot(596, 138, 5, 1, 27) + ''.join(path(f'M{x},118 q10,-14 0,-26 q-10,-14 0,-26', w=4, col='#e8743b') for x in (610, 650, 690)),
      packet(150, 400), rect(330, 330, 140, 140, '#e7edf5', 10) + packet(372, 405, 46, 66) + packet(430, 405, 46, 66) + flake(400, 350, 14),
      plate(650, 400, 66) + ''.join((rooted if (i, j) != (1, 1) else small)(622 + i * 28, 378 + j * 34) for i in range(3) for j in range(2))]
for n, (t, c) in enumerate(zip(('collect, write', 'clean and test', 'dry for weeks', 'seal', 'freeze', 'test again'), ic)):
    x, y = 150 + 250 * (n % 3), 30 + 265 * (n // 3)
    b += rect(x - 115, y, 230, 245, '#fffdf5', 12) + c + big(x, y + 228, f'{n + 1}. {t}', 25)
P['expl.11'] = b
# regrowing
b = packet(130, 200, 90, 120) + big(130, 300, 'stored seeds', 26) + arrow(195, 190, 285, 165) + plate(370, 165, 80) + ''.join((small(338 + i * 21, 135 + j * 28, '#a88c5a', 8) if (i + j) % 3 == 0 else rooted(338 + i * 21, 135 + j * 28, 8)) for i in range(4) for j in range(3)) + big(370, 285, 'test a sample', 26)
b += arrow(460, 165, 560, 175) + big(675, 175, 'fewer than 85', 27, RED) + big(675, 208, 'of 100 grow?', 27, RED) + arrow(650, 240, 640, 320)
b += rect(520, 480, 230, 40, MUD, 6) + ''.join(tube(f'M{x},480 L{x},370', 6, '#8cc46a') + leaves(x, 420, .5) + ''.join(small(x + dx, 360 - dy, '#e9b949', 8) for dx, dy in ((-8, 0), (8, 6), (-6, 16), (6, 22))) for x in (565, 635, 705)) + big(635, 560, 'sow some of them', 26)
b += arrow(505, 440, 395, 440) + lot(265, 410, 5, 4, 22, 20, '#e9b949') + big(310, 530, 'collect fresh seeds', 26) + arrow(215, 400, 150, 325)
P['expl.12'] = b
# freezer or field
b = rect(20, 30, 370, 470, '#dcebf5', 14) + ''.join(line([(40, y), (370, y)], 6) + ''.join(packet(x, y - 50, 56, 84) for x in (78, 141, 204, 267, 330)) for y in (200, 320, 440)) + flake(205, 75, 24) + big(205, 550, 'frozen packets', 30)
b += rect(410, 30, 370, 470, '#dff0f7', 14) + f'<rect x="412" y="380" width="366" height="118" rx="12" fill="{MUD}"/>'
for x in range(462, 740, 54): b += tube(f'M{x},440 L{x},240', 7, '#8cc46a') + path(f'M{x},340 q34,-34 44,-4', w=6, col='#5f9a3c') + path(f'M{x},300 q-34,-34 -40,-4', w=6, col='#5f9a3c') + el(x, 200, 13, 50, '#d9a441')
b += circ(720, 85, 30, '#f6c744') + big(595, 550, 'sown every year', 30) + chip(595, 470, 'millet field')
P['expl.13'] = b
# seasons
b, M = '', 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
for i, m in enumerate(M):
    a0, a1, a = [math.radians(-105 + 30 * (i + k)) for k in (0, 1, .5)]
    c = '#f3b04a' if i in (2, 3, 4) else '#7cc08a' if i in (5, 6, 7, 8) else '#9dc4ea'
    p = [(round(290 + r * math.cos(t), 1), round(300 + r * math.sin(t), 1)) for r, t in ((250, a0), (250, a1), (130, a1), (130, a0))]
    b += path(f'M{p[0][0]},{p[0][1]} A250,250 0 0 1 {p[1][0]},{p[1][1]} L{p[2][0]},{p[2][1]} A130,130 0 0 0 {p[3][0]},{p[3][1]} Z', c) + big(round(290 + 192 * math.cos(a)), round(309 + 192 * math.sin(a)), m, 26)
b += big(290, 290, 'a year', 28) + big(290, 325, 'of crops', 28)
for y, c, t, u, v in ((120, '#7cc08a', 'kharif', 'rice, maize', 'sown: monsoon'), (280, '#9dc4ea', 'rabi', 'wheat, chana', 'sown: cool months'), (440, '#f3b04a', 'zaid', 'watermelon', 'sown: hot months')): b += rect(570, y - 26, 34, 34, c, 6) + big(616, y, t, 30, a='start') + big(570, y + 42, u, 25, a='start') + big(570, y + 76, v, 24, a='start')
P['expl.14'] = b
# how long
X = lambda y: 80 + y * .31
b = big(400, 80, 'How long these seeds waited', 32) + arrow(80, 360, 760, 360) + ''.join(line([(X(y), 350), (X(y), 372)], 4) + big(X(y), 405, t, 25) for y, t in ((0, '0'), (500, '500'), (1000, '1,000'), (1500, '1,500'), (2000, '2,000'))) + big(400, 450, 'years', 27)
for y, c, s, h, t, u, dx in ((141, '#8b6a45', .5, 250, 'moth mullein', 'more than 140', 20), (1300, '#4a3626', 1.3, 210, 'lotus', 'about 1,300', 0), (2000, '#a8703a', 1.4, 250, 'date palm', 'about 2,000', -25)): b += line([(X(y), h + 30), (X(y), 356)], 3) + dot(X(y), 360, 8, RED) + el(X(y), h + 15, 26 * s, 17 * s, c) + big(X(y) + dx, h - 52, t, 27) + big(X(y) + dx, h - 22, u, 25)
P['expl.15'] = b
b = ''.join(rect(x - 130, 130, 260, 260, '#fffdf5', 20) + seed(x, 260, 3.4) for x in (200, 600)) + big(400, 285, '?', 90) + big(200, 450, 'dry moong', 30) + big(600, 450, 'boiled, then dried', 30) + big(400, 530, 'Both do nothing. Is one of them alive?', 30)
P['expl.16'] = b
b = '<rect width="800" height="600" fill="#1f2440"/>' + ''.join(dot(x, y, 3, '#fff') for x, y in ((60, 70), (180, 130), (90, 260), (330, 60), (700, 90), (620, 300), (740, 220), (500, 40))) + path('M0,600 L0,500 Q400,390 800,500 L800,600 Z', '#4aa3df') + path('M150,520 q80,-50 190,-30 q-40,60 -130,60 Z', LEAF) + path('M520,500 q90,-20 150,20 q-60,40 -120,20 Z', LEAF)
b += ''.join(rect(x, 150, 120, 74, '#3f6fb0', 4) + ''.join(line([(x + k, 152), (x + k, 222)], 2) for k in (30, 60, 90)) for x in (90, 590)) + line([(210, 187), (590, 187)], 14, 'stroke="#c9cfda"') + rect(290, 140, 220, 94, '#dfe4ec', 26) + rect(330, 240, 140, 52, '#fffdf5', 6) + lot(350, 256, 5, 2, 25, 20, '#8b6a45', 7)
b += big(400, 335, 'tray of seeds on the outside', 28, '#ffffff') + big(400, 105, 'space station', 28, '#ffffff') + big(400, 570, 'the Earth, far below', 28)
P['expl.17'] = b
# opening pictures
b = ''
for x, t, u in ((140, 'in a dry lake bed', 'about 1,300 years'), (400, 'coat cut', 'the same seed'), (660, 'in water', 'within about 4 days')): b += rect(x - 122, 110, 244, 300, '#fffdf5', 14) + big(x, 455, t, 27) + big(x, 492, u, 25, '#b2451f')
b += f'<rect x="20" y="250" width="240" height="158" rx="12" fill="{MUD}"/>' + line([(20, 250), (260, 250)], 4) + line([(70, 252), (82, 290), (70, 320)], 3) + line([(200, 252), (190, 285)], 3) + el(140, 335, 52, 36, '#4a3626') + el(400, 270, 72, 50, '#4a3626') + poly([(440, 228), (468, 245), (458, 286)], CREAM) + el(660, 330, 104, 50, STEEL) + el(660, 326, 90, 38, BLUE) + el(645, 325, 44, 27, '#4a3626') + tube('M684,314 Q724,270 702,200', 10, '#8cc46a') + path('M702,206 q-28,-36 -4,-62 q26,26 4,62 Z', LEAF) + arrow(264, 260, 276, 260) + arrow(524, 260, 536, 260)
P['hook'] = b + big(400, 65, 'One lotus seed', 32)


def freezer(t='?'): return rect(130, 60, 540, 400, '#e7edf5', 22) + rect(160, 90, 480, 340, '#9fcbe6', 12) + flake(400, 150, 30) + line([(162, 380), (638, 380)], 5) + bowl(275, 300) + bowl(525, 300, water='#8cc5ea') + (big(275, 255, t, 54) + big(525, 255, t, 54) if t else '')


P['summary'] = freezer() + big(275, 500, 'dry moong', 30) + big(525, 500, 'soaked moong', 30) + big(400, 560, 'Who will still sprout after a night in here?', 30)
b = ''.join(plate(x, 260, 125) + lot(x - 56, 215, 5, 4, 28, 30, r=10) + big(x, 440, t, 29) for x, t in ((210, 'in the light'), (590, 'in the dark'))) + path('M455,398 L455,118 L725,118 L725,398 Z', '#4d4660', extra='opacity=".8"') + big(590, 165, 'box on top', 27, '#ffffff') + big(400, 75, 'Change one variable: light', 31) + big(400, 500, 'Measure another: how many have a root', 28) + big(400, 550, 'Keep the rest the same: seeds, water, shelf', 28)
P['term.7'] = b
b = rect(60, 60, 680, 400, '#dfe9f2', 16) + ''.join(f'<g transform="translate({x} {y}) rotate({r})">' + poly([(0, 0), (-18, -34), (-10, -h), (0, -h - 26), (10, -h), (18, -34)], '#ffffff') + line([(0, -14), (0, -h)], 2.5, 'stroke="#8cc5ea"') + '</g>' for x, y, r, h in ((130, 458, -8, 120), (190, 458, 14, 190), (265, 458, -12, 150), (335, 458, 8, 240), (420, 458, -6, 170), (495, 458, 16, 220), (570, 458, -10, 140), (640, 458, 6, 200), (690, 458, 18, 110))) + big(400, 510, 'frost on the wall of a freezer', 29) + big(400, 555, 'made of ice crystals, drawn larger', 26)
P['term.12'] = b


# Freezer Test
def four(rows):
    b = ''
    for n, (l, t, u, c) in enumerate(rows):
        x, y = 20 + 390 * (n % 2), 80 + 245 * (n // 2)
        b += rect(x, y, 370, 225, c, 14) + chip(x + 42, y + 48, l, 32) + big(x + 215, y + 44, t, 28) + lot(x + 105, y + 80, 10, 2, 22, 22, r=8) + big(x + 185, y + 170, u[0], 26) + big(x + 185, y + 203, u[1], 26)
    return b


P['setup.e1.0'] = big(400, 50, 'Four groups of 20 moong', 32) + four([('A', 'dry', ('night on the shelf,', 'then a wet cloth'), '#fbf0d2'), ('B', 'dry', ('night in the freezer,', 'then a wet cloth'), '#dcebf5'), ('C', 'soaked', ('night on the shelf,', 'then a wet cloth'), '#fbf0d2'), ('D', 'soaked', ('night in the freezer,', 'then a wet cloth'), '#dcebf5')])
b = bowl(140, 300) + bowl(340, 300) + chip(140, 430, 'A', 32) + chip(340, 430, 'B', 32) + big(240, 490, '20 dry seeds in each', 27) + bowl(610, 280, 290, '#8cc5ea', (10, 4), 110) + chip(610, 445, 'C and D', 32) + big(610, 500, '40 seeds under water', 27) + big(610, 538, 'for 8 hours', 27) + clock(610, 130) + big(240, 200, 'stay dry', 29)
P['setup.e1.1'] = b


def table(x, y, cols, rows, cw, rh, mark=None, first=70):
    b = ''.join(rect(x + (first + cw * (i - 1) if i else 0), y + j * rh, cw if i else first, rh, '#fdeab0' if i == mark else '#fffdf5', 1) for i in range(len(cols)) for j in range(len(rows) + 1))
    b += ''.join(big(x + (first + cw * (i - .5) if i else first / 2), y + rh * .64, c, 24) for i, c in enumerate(cols))
    return b + ''.join(big(x + first / 2, y + rh * (j + 1.64), r, 26) for j, r in enumerate(rows))


DAYS = ['', 'day 3', 'day 4', 'day 5']
P['setup.e1.4'] = rect(30, 110, 330, 330, BLUE, 12) + sprout(120, 230, 2, 36) + seed(270, 235, 2) + big(120, 380, 'count', 28, '#2c7a4b') + big(120, 410, 'this one', 28, '#2c7a4b') + big(270, 380, 'not yet', 28) + table(400, 130, DAYS, list('ABCD'), 100, 62, 1) + big(195, 490, 'a white root, even a small one', 25)
P['setup.e1.5'] = table(160, 110, DAYS, list('ABCD'), 130, 72, 2, 90) + big(400, 70, 'How many of 20 have a root?', 31) + big(400, 530, 'today: fill in the yellow column', 28)


def axes(cols, t, x0=130, w=600):
    b = line([(x0, 90), (x0, 470), (x0 + w, 470)], 5)
    for k in range(5): b += line([(x0 - 8, 470 - k * 90), (x0, 470 - k * 90)], 4) + dashed([(x0 + 6, 470 - k * 90), (x0 + w, 470 - k * 90)], '#c9bfa6', 2) * (k > 0) + big(x0 - 16, 478 - k * 90, str(k * 25), 25, a='end')
    return b + ''.join(big(x0 + w * (i + .5) / len(cols), 508, c, 28) for i, c in enumerate(cols)) + big(x0 + w / 2, 560, t, 27) + big(x0 + 10, 62, 'percent with a root', 27, a='start')


P['setup.e1.6'] = axes(list('ABCD'), 'one bar for each group')
# No Going Back
b = big(400, 50, 'Three groups of 20 moong', 32)
for n, (l, a, c) in enumerate((('A', [], '#fbf0d2'), ('B', ['soak 6 hours', 'dry'], '#e7f1da'), ('C', ['soak 6 hours', 'grow a root', 'dry'], '#dcebf5'))):
    y = 80 + n * 150
    b += rect(20, y, 760, 132, c, 14) + chip(58, y + 76, l, 32)
    xs = [110 + 165 * i + 76 for i in range(len(a))]
    for i, (x, t) in enumerate(zip(xs, a)): b += (sprout(x, y + 38, 1.2, 20) if t == 'grow a root' or (l == 'C' and t == 'dry') else seed(x, y + 42, 1.2)) + big(x, y + 108, t, 25) + arrow(x + 50, y + 44, x + (92 if i < len(a) - 1 else 264 if l == 'B' else 92), y + 44)
    if not a: b += seed(186, y + 42, 1.2) + big(186, y + 108, 'never wet', 25) + arrow(248, y + 44, 590, y + 44)
    b += big(692, y + 62, 'wet cloth', 27) + big(692, y + 100, 'day 4: ?', 27, RED)
P['setup.e2.0'] = b
P['setup.e2.5'] = ruler(190, 300, 170, 3) + tube('M190,262 Q360,300 535,262', 16) + seed(560, 250, 2.6) + dashed([(530, 180), (530, 300)], RED, 4) + big(400, 90, 'Measure the root from the tip to the seed', 30) + big(400, 430, '2 centimetres or more, white and firm:', 29) + big(400, 472, 'count this seed', 30, '#2c7a4b') + big(400, 540, 'the small lines are millimetres', 24)
P['setup.e2.6'] = ''.join(rect(x - 115, 120, 230, 230, '#fffdf5', 10) + chip(x, 90, t, 32) + line([(x - 80, 430), (x + 20, 430)], 4) + big(x + 30, 432, 'percent', 25, a='start') for x, t in ((140, 'A'), (400, 'B'), (660, 'C'))) + big(400, 530, 'one drawing and one number for each group', 28)


# Five jars
def five(y=180, s=1):
    b = ''
    for i, (t, u) in enumerate((('dry', 'cloth'), ('wet', 'cloth'), ('wet, in', 'a fridge'), ('wet, in a', 'dark box'), ('water', 'and oil'))):
        x = 22 + i * 155
        if i == 2: b += rect(x - 12, y - 62, 154, 290, '#b9cfe2', 12) + flake(x + 65, y - 42, 12)
        b += jar(x + 12, y, 106, 200, 130 if i == 4 else 0) + (f'<rect x="{x + 16}" y="{y + 56}" width="98" height="18" fill="#f6c744"/>' if i == 4 else rect(x + 22, y + 172, 86, 18, BLUE if i else '#f3ead2', 4)) + lot(x + 29, y + 150, 5, 2, 18, 13, r=7)
        if i == 3: b += rect(x, y - 34, 130, 250, '#4d4660', 8, 'opacity=".72"')
        b += chip(x + 65, y + 262, str(i + 1), 28) + big(x + 65, y + 312, t, 25) + big(x + 65, y + 342, u, 25)
    return b


P['setup.a1.0'] = five() + big(400, 75, '10 moong in each jar', 32)
b = jar(345, 190, 110, 180) + rect(357, 345, 86, 16, BLUE, 4) + lot(364, 322, 5, 2, 18, 13, r=7) + big(400, 410, 'jar 2', 29) + big(400, 300, '?', 60)
for x, y, n in ((120, 130, 1), (680, 130, 3), (120, 440, 4), (680, 440, 5)): b += rect(x - 75, y - 50, 150, 90, '#fffdf5', 12) + big(x, y + 8, f'jar {n}', 32) + arrow(325 if x < 400 else 475, 230 if y < 300 else 330, 205 if x < 400 else 595, 150 if y < 300 else 420)
P['setup.a1.1'] = b + big(400, 560, 'What is different from jar 2?', 31)
P['setup.a1.2'] = rect(80, 70, 260, 400, '#dfe4ec', 20) + line([(80, 200), (340, 200)], 5) + line([(112, 110), (112, 170)], 9) + line([(112, 230), (112, 320)], 9) + big(225, 320, 'jar 3', 30) + big(225, 355, 'is inside', 27) + rect(470, 400, 260, 20, '#c89a58', 4) + jar(545, 210, 110, 190) + rect(557, 372, 86, 16, BLUE, 4) + lot(564, 350, 5, 2, 18, 13, r=7) + circ(700, 110, 36, '#f6c744') + big(600, 465, 'jar 2 on the shelf', 28) + big(405, 300, '?', 70) + big(400, 550, 'What is different with the door shut?', 30)
P['setup.a1.3'] = ''.join(seed(85 + i * 70, 260, 1.4, GREEN if i else '#f6c744') for i in range(10)) + big(85, 190, '10 percent', 25, '#b2451f', 'middle') + line([(85, 202), (85, 234)], 3) + path('M62,310 L62,330 L738,330 L738,310', w=4) + big(400, 375, '10 seeds = 100 percent', 32) + big(400, 470, 'number with a root x 10 = percentage', 30)
# Rag doll
P['setup.a2.0'] = rect(90, 130, 220, 290, '#e9b949', 10) + rect(115, 220, 170, 90, '#fffdf5', 6) + big(200, 275, 'seeds', 32) + line([(90, 165), (310, 165)], 3) + arrow(330, 290, 420, 290) + lot(450, 210, 10, 5, 30, 32, r=11) + big(585, 430, '50 seeds', 32) + big(200, 465, 'oldest packet', 28) + big(400, 550, 'How many of them are still alive?', 31)
b = rect(30, 50, 330, 200, BLUE, 6) + lot(66, 74, 10, 5, 29, 17, r=8) + dashed([(30, 156), (360, 156)]) + big(195, 288, '1. five rows of 10, upper half', 24) + rect(450, 50, 310, 104, '#a9d3ea', 6) + arrow(605, 250, 605, 165) + big(605, 288, '2. fold the lower half up', 24)
b += rect(450, 156, 310, 90, 'none', 6, 'stroke-dasharray="8 7"') + tube('M90,420 L310,420', 54, '#a9d3ea') + line([(120, 390), (120, 450)], 6, 'stroke="#c8452f"') + line([(282, 390), (282, 450)], 6, 'stroke="#c8452f"') + big(195, 545, '3. roll loosely, tie both ends', 24)
b += tube('M605,350 L605,450', 50, '#a9d3ea') + poly([(540, 400), (670, 400), (656, 505), (554, 505)], '#dfe4ec') + el(605, 322, 92, 14, '#c9cfda') + big(605, 545, '4. stand in a tumbler, cover', 24)
P['setup.a2.1'] = b
b = ''.join(rect(x - 120, 100, 240, 300, BLUE, 12) + big(x, 450, t, 30) + big(x, 490, u, 24) for x, t, u in ((140, 'strong', 'firm, white, 2 cm'), (400, 'weak', 'short, brown, mould'), (660, 'not woken', 'no root')))
P['setup.a2.2'] = b + tube('M140,180 Q160,270 130,350', 13) + seed(140, 170, 2) + tube('M400,205 Q408,225 396,240', 11, '#a8703a') + seed(400, 190, 2) + seed(660, 200, 2) + big(400, 60, 'Three heaps', 32)
P['setup.a2.3'] = ''.join(rect(x, 170, 300, 130, c, 8) for x, c in ((80, '#cfe3b4'), (420, '#f4ead0'))) + lot(108, 195, 10, 5, 27, 20, r=7) + lot(448, 195, 10, 5, 27, 20, '#e9dcc0', r=7) + big(230, 345, 'your 50 seeds', 28) + big(570, 345, 'another 50', 28) + big(400, 245, '+', 40) + big(400, 420, '50 + 50 = 100', 33) + big(400, 490, 'strong seedlings x 2 = percentage', 30)


# Chana
def chana(x, y, s=1): return path(f'M{x - 50 * s},{y} q0,{-44 * s} {46 * s},{-44 * s} q{34 * s},0 {46 * s},{26 * s} l{24 * s},{14 * s} q{-16 * s},{10 * s} {-24 * s},{16 * s} q{-12 * s},{30 * s} {-46 * s},{30 * s} q{-46 * s},0 {-46 * s},{-42 * s} Z', '#e6c98d')


P['setup.a3.0'] = chana(137, 180, 1.55) + ruler(60, 262, 170, 2, 0) + line([(217, 168), (265, 110)], 3) + big(290, 98, 'beak', 29) + big(235, 375, 'the small lines are millimetres', 24) + el(630, 300, 120, 40, '#8cc5ea') + ''.join(chana(x, y, .38) for x, y in ((570, 290), (610, 305), (650, 290), (690, 302), (600, 322), (640, 326), (676, 320))) + path('M510,300 Q530,430 630,430 Q730,430 750,300 Q720,345 630,345 Q540,345 510,300 Z', STEEL) + big(630, 475, '7 chana soak', 28) + big(630, 510, 'all night', 28) + big(230, 440, '1 stays dry', 28)
b = chana(130, 260, 1.5) + big(140, 400, 'soaked', 28) + arrow(225, 260, 285, 260) + chana(385, 260, 1.5) + path('M310,300 Q300,350 340,372 Q400,372 430,330 Q380,350 310,300 Z', '#c89a58') + big(385, 420, 'rub the skin off', 28) + arrow(480, 260, 535, 260) + el(588, 260, 44, 66, CREAM) + el(724, 260, 44, 66, CREAM) + big(655, 380, 'open the', 28) + big(655, 414, 'two halves', 28) + big(655, 275, '?', 54)
P['setup.a3.1'] = b + big(400, 530, 'What is at the pointed end?', 31)
b = rect(60, 50, 680, 480, '#fffdf5', 10)
for x, t in ((230, 'day 2'), (570, 'day 4')): b += big(x, 100, t, 31) + rect(x - 140, 120, 280, 230, '#f7f3e6', 8) + big(x, 245, 'draw here', 26, '#8a8299')
b += big(400, 400, 'How long was the chana, or the root?', 27) + ''.join(big(150 + i * 165, 450, f'day {i + 1}', 26) + line([(105 + i * 165, 500), (195 + i * 165, 500)], 3) for i in range(4))
P['setup.a3.3'] = b
# Scoop and Guess
RJ, CH = '#a5372c', '#ecd8a0'
b = ''.join(el(x, 170, 105, 34, '#b8bfcc') + lot(x - 62, 152, 6, 3, 25, 14, c, 10) + path(f'M{x - 105},170 Q{x - 80},270 {x},270 Q{x + 80},270 {x + 105},170 Q{x},235 {x - 105},170 Z', STEEL) + big(x, 310, t, 26) + big(x, 342, u, 25) for x, c, t, u in ((130, RJ, '45 rajma', 'living seeds'), (370, CH, '25 chana', 'dead seeds')))
b += rect(530, 130, 200, 140, '#c9cfda', 14) + rect(520, 108, 220, 34, '#dfe4ec', 8) + big(630, 310, 'dabba with a lid', 26) + el(600, 400, 34, 22, STEEL, 20) + line([(630, 412), (740, 450)], 9) + big(670, 510, 'spoon', 26) + ''.join(rect(50 + i * 88, 400, 74, 100, '#c9b7e0', 8) for i in range(5)) + big(265, 545, '5 mix cards, face down', 26)
P['setup.g1.0'] = b
b = big(400, 70, 'How many guesses got a point?', 31)
for y, n, c in ((140, 5, 1), (250, 10, 2), (390, 25, 3)):
    k = {5: (5, 1), 10: (10, 1), 25: (13, 2)}[n]
    b += big(95, y + 30, f'{n} seeds', 28) + ''.join(small(210 + i * 30, y + 20 + j * 28, CH if (i * 3 + j) % 5 == 2 else RJ, 11) for j in range(k[1]) for i in range(k[0]) if j * k[0] + i < n) + rect(630, y - 12, 120, 64, '#fffdf5', 8) + big(690, y + 31, 'points', 23, '#8a8299')
P['setup.g1.2'] = b


# Three Jars
def pjar(x, y, water, s): return jar(x, y, 120, 190, 34 if water else 0) + line([(x + 60, y), (x + 60, y + 60)], 3) + path(f'M{x + 60},{y + 60} q-44,20 -34,58 q34,18 68,0 q10,-38 -34,-58 Z', '#fffdf5') + lot(x + 42, y + 92, 3, 2, 18, 14, r=6) + big(x + 60, y + 228, s, 25)


P['setup.p1.0'] = rect(40, 50, 230, 440, '#e7edf5', 18) + rect(60, 70, 190, 400, '#b9cfe2', 10) + line([(62, 383), (248, 383)], 5) + big(155, 530, 'in the fridge', 27) + pjar(95, 190, 0, 'Dry fridge') + rect(320, 380, 440, 18, '#c89a58', 4) + pjar(375, 190, 0, '') + pjar(585, 190, 1, '') + big(435, 440, 'Dry shelf', 27) + big(645, 440, 'Damp shelf', 27) + big(540, 530, 'on a shelf, out of the sun', 27) + big(600, 80, '3 tablespoons of water,', 25) + big(600, 112, 'below the pouch', 25) + line([(742, 125), (742, 362), (700, 366)], 3)
P['setup.p1.1'] = group(260, 270, 185) + big(260, 510, '20 seeds from the packet', 28) + big(600, 210, 'How many', 30) + big(600, 250, 'have a root', 30) + big(600, 290, 'on day 4?', 30) + big(600, 370, 'That number is', 27) + big(600, 404, 'the start', 27)
P['setup.p1.3'] = table(40, 130, ['jar', 'start', 'week 1', 'week 2', 'week 3'], ['Dry shelf', 'Dry fridge', 'Damp shelf'], 130, 80, 2, 190) + big(400, 80, 'Percent with a root', 31) + big(400, 520, 'day 11: fill in the yellow column', 28)
b = big(400, 80, 'The same test three times', 32) + line([(60, 300), (740, 300)], 5)
for x, d, c in ((110, 8, 1), (195, 11, 0), (335, 15, 1), (420, 18, 0), (565, 22, 1), (650, 25, 0)): b += circ(x, 300, 34, '#cfe3b4' if c else '#fdeab0') + big(x, 310, str(d), 29) + big(x, 375, 'start' if c else 'count', 25)
P['setup.p1.4'] = b + ''.join(big(x, 220, f'week {n}', 28) for x, n in ((152, 1), (377, 2), (607, 3))) + big(400, 470, 'numbers are days; 20 seeds from each jar', 27) + big(400, 520, 'count the roots 3 days later', 27)
P['setup.p1.5'] = axes(['start', 'week 1', 'week 2', 'week 3'], 'a line for each jar, in its own colour')
# The Power Cut
P['setup.c1.0'] = katori(400, 300, 260, cube=True) + ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#e0562f" stroke-width="8" stroke-linecap="round"/>' + poly([(x2, y2), (round(x2 - 24 * math.cos(a - .5)), round(y2 - 24 * math.sin(a - .5))), (round(x2 - 24 * math.cos(a + .5)), round(y2 - 24 * math.sin(a + .5)))], '#e0562f') for x1, y1, x2, y2 in ((120, 180, 250, 240), (400, 90, 400, 215), (680, 180, 550, 240), (400, 500, 400, 400), (130, 400, 250, 350), (670, 400, 550, 350)) for a in [math.atan2(y2 - y1, x2 - x1)]) + big(400, 560, 'red arrows: heat from the warm room', 29)
P['setup.c1.1'] = katori(200, 330, 200, cube=True) + big(200, 460, 'bare cube', 30) + rect(440, 220, 290, 190, '#d9b98a', 12) + big(585, 330, '?', 80) + big(585, 460, 'your holder, with a cube', 27) + clock(400, 120, 52) + big(400, 530, 'start together, wait 90 minutes', 29)


def spoon(x, y): return el(x, y, 20, 13, '#fffdf5') + line([(x + 20, y), (x + 62, y)], 5)


P['setup.c1.2'] = ''.join(katori(150, y, 170, '#8cc5ea') + big(150, y + 112, t, 27) + ''.join(spoon(310 + i * 92, y + 20 + j * 46) for i in range(5) for j in range(2)) for y, t in ((120, 'bare cube'), (350, 'your holder'))) + big(400, 545, 'How many teaspoons of water from each?', 30)
P['setup.c1.3'] = rect(290, 200, 260, 190, '#d9b98a', 12) + big(420, 310, 'your holder', 29) + ''.join(chip(x, y, t, 26) for x, y, t in ((140, 120, 'more paper?'), (650, 120, 'a cooler place?'), (140, 470, 'another box?'), (650, 470, 'a tighter lid?'))) + arrow(190, 145, 280, 205) + arrow(630, 145, 560, 205) + arrow(190, 430, 280, 385) + arrow(630, 430, 560, 385) + big(400, 555, 'Choose one change, and only one', 31)


# things to bring
def things(items):
    n = len(items); cols = 4 if n > 6 else 3; rows = math.ceil(n / cols); b = rect(15, 15, 770, 570, '#f0dcb0', 20); w, h = 770 / cols, 570 / rows
    for i, (f, t) in enumerate(items):
        k = n - i // cols * cols
        x, y = 15 + w * (i % cols + .5) + (w * (cols - k) / 2 if k < cols else 0), 15 + h * (i // cols + .5)
        b += f'<g transform="translate({x:.0f} {y - 22:.0f}) scale({.95 if rows < 3 else .78})">{f}</g>' + ''.join(big(x, y + h / 2 - 42 + 26 * j, s, 23) for j, s in enumerate(t.split('|')))
    return b


moong, chan = lot(-45, -30, 5, 4, 22, 20), ''.join(chana(-40 + 34 * (i % 4), -18 + 40 * (i // 4), .36) for i in range(8))
bw = el(0, -12, 62, 18, '#b8bfcc') + path('M-62,-12 Q-44,46 0,46 Q44,46 62,-12 Q0,26 -62,-12 Z', STEEL)
pl, clo = circ(0, 0, 56, '#c9cfda') + circ(0, 0, 44, STEEL), path('M-58,-38 q28,12 58,0 q30,-12 58,0 l0,76 q-28,-12 -58,0 q-30,12 -58,0 Z', '#8fc0df')
pen = poly([(-52, 22), (-38, 6), (44, -40), (56, -22), (-30, 26)], '#f6c744') + line([(-52, 22), (-34, 16)], 4)
mark, labels = rect(-54, -14, 84, 28, '#3b3a52', 6) + rect(26, -14, 30, 28, '#e8743b', 6), rect(-56, -34, 50, 32, '#fffdf5', 4) + rect(6, -34, 50, 32, '#fffdf5', 4) + rect(-56, 8, 50, 32, '#fffdf5', 4) + rect(6, 8, 50, 32, '#fffdf5', 4)
rul = rect(-70, -16, 140, 34, '#f6cf52', 4) + ''.join(line([(-60 + i * 12, -14), (-60 + i * 12, -2 + 6 * (i % 5 == 0))], 2.5) for i in range(11))
cup, note = poly([(-34, -50), (34, -50), (26, 46), (-26, 46)], STEEL) + el(0, -50, 34, 9, '#8cc5ea'), rect(-40, -52, 80, 100, '#4f86c0', 6) + rect(-24, -34, 48, 28, '#fffdf5', 3)
fri, fan = rect(-42, -60, 84, 116, '#e7edf5', 8) + line([(-42, -22), (42, -22)], 4) + flake(0, -42, 11), circ(0, 0, 10, INK) + el(-36, 0, 32, 12, '#d9b98a') + el(36, 0, 32, 12, '#d9b98a') + line([(0, -50), (0, -8)], 6)
thr, lens = rect(-24, -38, 48, 76, '#e0562f', 4) + rect(-34, -48, 68, 14, '#d9b98a', 3) + rect(-34, 34, 68, 14, '#d9b98a', 3), circ(-10, -12, 36, '#dff2fb') + line([(16, 16), (48, 48)], 12)
jr, sp, grd = jar(-34, -32, 68, 84), el(-26, 14, 26, 18, STEEL, -35) + line([(-6, 0), (52, -40)], 8), rect(-50, -48, 100, 96, '#fffdf5', 2) + ''.join(line([(-50 + 20 * i, -48), (-50 + 20 * i, 48)], 1.5) + line([(-50, -48 + 19 * i), (50, -48 + 19 * i)], 1.5) for i in range(1, 5))
P['flow.e1'] = things([(moong, '80 moong'), (bw, '4 bowls'), (pl, '8 plates'), (clo, '4 cloths'), (cup, 'water'), (mark, 'marker'), (labels, 'labels'), (fri, 'freezer')])
P['flow.e2'] = things([(moong, '65 moong'), (bw, '2 bowls'), (pl, '8 plates'), (clo, '3 cloths'), (rul, 'ruler'), (mark, 'marker'), (labels, 'labels'), (fan, 'fan, or a breeze')])
P['flow.a2'] = things([(moong, '50 old seeds'), (clo, 'cotton cloth'), (thr, 'thread'), (cup, 'tumbler'), (pl, 'plate'), (rul, 'ruler'), (note, 'notebook'), (pen, 'pencil')])
P['flow.a3'] = things([(chan, '8 chana'), (bw, 'bowl, water'), (pl, 'plate, lid'), (clo, 'cloth'), (rul, 'ruler'), (note, 'notebook'), (pen, 'pencil'), (lens, 'hand lens')])
P['flow.p1'] = things([(moong, '230 moong'), (jr, '3 jars'), (clo, 'cloths'), (thr, 'thread'), (sp, 'water, spoon'), (pl, 'plates'), (mark, 'marker, labels'), (grd, 'squared paper')])
# story
b = '<rect width="800" height="600" fill="#f2dfb8"/>' + poly([(0, 190), (400, 20), (800, 190), (800, 150), (400, -20), (0, 150)], '#8b6a45') + line([(60, 180), (740, 180)], 16, 'stroke="#6b4a30"') + line([(400, 185), (400, 240)], 6) + path('M345,262 Q290,360 400,390 Q510,360 455,262 Z', '#b5573a') + el(400, 258, 62, 16, '#8a3f2a') + line([(0, 430), (800, 430)], 5, 'stroke="#7aa5bd"') + '<rect y="432" width="800" height="90" fill="#d8dcd2"/><rect y="520" width="800" height="80" fill="#b89a6a"/>' + ''.join(el(x, 548, 46, 9, '#ffffff') for x in (120, 290, 470, 650))
P['story.0'] = b + chip(190, 410, 'the sea came up to here') + chip(625, 320, 'pot of seed paddy') + big(400, 588, 'salt left on the floor', 26)
dead = {(i * 37 + 11) % 100 for i in range(29)}
P['story.5'] = rect(150, 60, 500, 440, '#d9c08c', 6) + ''.join((lambda x, y, k: small(x, y, '#c9a24e', 11) if k else f'<path d="M{x - 9},{y} q-10,4 -12,13" stroke="#fffdf5" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M{x + 9},{y} q7,-4 8,-15" stroke="#4f8f2f" stroke-width="5" fill="none" stroke-linecap="round"/>' + small(x, y, '#e0bd66', 11))(182 + 48 * (n % 10), 92 + 42 * (n // 10), n in dead) for n in range(100)) + big(400, 560, '100 grains on the cloth, seventh day', 29)
b = '<rect width="800" height="600" fill="#dff0f7"/><rect y="330" width="800" height="270" fill="#b89a6a"/>' + ''.join(path(f'M{x},335 q-6,-90 {8 - (x % 5) * 4},-170', w=6, col='#5f9a3c') + el(x + 14, 168, 8, 30, '#d9a441', -25) for x in range(20, 800, 32)) + path('M260,250 Q130,420 290,540 L510,540 Q670,420 540,250 Z', '#b5573a') + el(400, 246, 142, 30, '#8f8468')
P['story.6'] = b + big(400, 375, 'last year', 34, '#1f1a18') + big(400, 430, '71 of 100', 44, '#1f1a18') + rect(590, 530, 90, 20, '#2b2624', 6) + big(635, 585, 'charcoal', 24) + chip(400, 230, 'lid sealed with mud', 24)
# worksheets
P['ws.ws-stretch.12'] = flake(400, 70) + circ(210, 300, 165, '#fffdf5') + circ(600, 300, 115, '#fffdf5') + big(210, 530, 'soaked cell', 31) + big(600, 530, 'dry cell', 31)
P['ws.ws-challenge.13'] = axes(['0', '1', '2', '3', '4'], 'weeks').replace('percent with a root', 'percent germinated')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in P.items(): open(f'{sys.argv[1]}/{k}.svg', 'w').write(wrap(v))
    print(len(P))

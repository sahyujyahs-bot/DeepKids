"""Pictures for the lesson Sorting animals L2. python3 rw_sorting_l2.py <out>   writes <key>.svg"""
import math, os, re, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
sys.argv[1] = tempfile.mkdtemp()  # the files imported below write their own pictures when loaded
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, butterfly, caterpillar
from l45_h4 import rect, path, dashed, thin, clock
from l5_two_strands import big, TEAL
import card_h366 as K, card_h342 as K2, card_h349 as K3, l45_h20 as K4, l45_h134 as K5, card_h356 as K6, l45_h142 as K7
CREAM, PAPER, RED, GREEN, ORANGE, BLUE, FLOOR, SKIN = '#efe4cd', '#fffaf0', '#d93a2b', '#4c9a3c', '#f2a03a', '#3f7fc4', '#e5d0ad', '#b87a4b'

def put(key, body, bg=CREAM): open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def topant(c='#3a2b2b'):  # seen from above, head to the left, 360 wide
    b = ''.join(line([(-20 + k * 30, sg * 20), (-50 + k * 55, sg * 75), (-70 + k * 75, sg * 125)], 9) for k in range(3) for sg in (-1, 1))
    b += ''.join(line([(-130, sg * 15), (-165, sg * 50), (-215, sg * 45)], 7) for sg in (-1, 1))
    return b + el(100, 0, 78, 50, c) + el(10, 0, 48, 28, c) + el(-95, 0, 48, 40, c)
# name: picture, width, middle x, middle y
AN = {'cow': (K.cow(), 517, 32, 25), 'crab': (K.crab(), 520, 0, 5), 'frog': (K.frog(), 423, -22, 35), 'worm': (K.earthworm(), 560, -3, 3),
      'tortoise': (K.tortoise(), 533, 43, 5), 'gecko': (K.gecko(), 550, -32, -10), 'spider': (K.spider(), 367, 0, 17), 'snail': (K.snail(), 517, -5, -13),
      'tiger': (K2.tiger(), 367, 0, 8), 'goat': (K3.goat(0, 0), 190, 12, -2), 'hen': (K5.hen(0, 0), 173, 7, 0), 'crow': (K4.crow(), 210, 2, 7),
      'mosquito': (K6.mosquito(), 297, -25, 5), 'snake': (K7.snake(0, 0), 130, 8, 5), 'ant': (topant(), 390, -18, 0), 'fish': (K.fish('#c9a66a', '#a87f45'), 470, -35, 0),
      'parrot': (K.bird('#55b04a', None, RED, '#3b8f3a', '#3b8f3a'), 420, -10, 25), 'moth': (re.sub('fill="#(?!%s)[0-9a-f]{6}' % INK[1:], 'fill="#b39a78', butterfly(0, 0)), 150, 0, 0)}
def A(n, x, y, w):
    b, bw, mx, my = AN[n]; s = w / bw
    return f'<g transform="translate({x - mx * s:.1f} {y - my * s:.1f}) scale({s:.3f})">{b}</g>'
def child(x, y, s=1, c=ORANGE):  # head and shoulders, about 130 wide
    return g(path('M-62,92 Q-60,34 0,34 Q60,34 62,92Z', c) + rect(-13, 20, 26, 26, SKIN, 6) + circ(44, -38, 17, '#2a2230') + circ(0, -10, 42, SKIN)
             + path('M-43,-14 Q-44,-58 0,-58 Q44,-58 43,-14 Q0,-44 -43,-14Z', '#2a2230') + dot(-14, -8, 4.5) + dot(14, -8, 4.5) + path('M-14,10 Q0,22 14,10', w=4), x, y, s)
def box(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 14)
def card(n, x, y, s=1, lab=None):  # an animal card, 100 by 130
    inner = child(0, -20, .5) if n == 'you' else A(n, 0, -12, 78) if n else big(0, 14, '?', 60)
    return g(rect(-50, -65, 100, 130, PAPER, 10) + inner + (big(0, 52, lab or n, 24) if n else ''), x, y, s)
def plate(x, y, rx, ry): return el(x, y, rx, ry, '#c3c9d4') + el(x, y, rx * .8, ry * .74, '#dfe4ec')
def tag(x, y, s, f=PAPER, size=26, pad=18):
    w = len(s) * size * .56 + pad * 2
    return rect(x - w / 2, y - 24, w, 48, f, 10) + big(x, y + 9, s, size)
def tick(x, y, s=1): return g(circ(0, 0, 26, GREEN) + path('M-12,0 L-3,11 L14,-11', w=7, col='#fff'), x, y, s)
def cross(x, y, s=1): return g(circ(0, 0, 26, RED) + path('M-10,-10 L10,10 M10,-10 L-10,10', w=7, col='#fff'), x, y, s)
def banana(x, y, s=1): return g(el(0, 0, 46, 34, '#f6cf4a') + el(0, 0, 34, 24, '#fdeeb0') + ''.join(dot(a, b, 3, '#8a6a3a') for a, b in ((-8, -4), (4, 6), (9, -6))), x, y, s)
def rice(x, y, s=1): return g(''.join(el(a, b, 15, 6, '#fff', r) for a, b, r in ((-24, -10, 20), (4, -16, -30), (26, -2, 50), (-10, 12, -10), (16, 18, 15))), x, y, s)
def fly(x, y, w=80): return A('mosquito', x, y, w)
def pencil(x, y, s=1, rot=0): return g(rect(-70, -9, 120, 18, '#f2b632', 2) + poly([(50, -9), (78, 0), (50, 9)], '#f3dcb8') + rect(-88, -9, 20, 18, '#e98a8a', 4), x, y, s, rot)
def grass(x, y, s=1): return g(''.join(path(f'M{k * 12},20 Q{k * 12 + (k % 3 - 1) * 8},-10 {k * 14},-34', w=7, col=GREEN) for k in range(-4, 5)), x, y, s)
def circles(dx=0, f1='#9fc4e8', f2='#f6c08a'):
    return f'<circle cx="290" cy="310" r="220" fill="{f1}" fill-opacity=".65" stroke="{INK}" stroke-width="5"/><circle cx="510" cy="310" r="220" fill="{f2}" fill-opacity=".65" stroke="{INK}" stroke-width="5"/>'
def slip(x, y, s='', w=150): return rect(x - w / 2, y - 24, w, 48, PAPER, 4) + (big(x, y + 9, s, 25) if s else '')

# ---- opening
pile = [('cow', 135, 170, -6), ('hen', 308, 160, 5), ('gecko', 482, 172, -4), ('snail', 658, 165, 6), ('ant', 140, 430, 6), ('you', 312, 420, -5), ('frog', 488, 435, 5), ('crow', 660, 425, -5)]
put('intro', rect(30, 30, 740, 540, '#8fc0e0', 24) + ''.join(g(card(n, 0, 0, 1.45), x, y, 1, r) for n, x, y, r in pile), FLOOR)
put('hook', ''.join(box(40, 25 + k * 190, 720, 170) + big(165, 120 + k * 190, t, 32) + A('hen', 380, 110 + k * 190, 150) + big(500, 122 + k * 190, '+', 44) + b
    for k, (t, b) in enumerate((('first time', A('parrot', 630, 110, 170)), ('second time', child(630, 295, .85)), ('third time', A('ant', 630, 490, 160))))))
put('summary', box(40, 40, 720, 520) + A('hen', 400, 310, 220) + A('parrot', 160, 160, 170) + child(640, 160, 1) + A('ant', 160, 460, 170) + A('cow', 640, 460, 180)
    + big(280, 235, '?', 60) + big(525, 235, '?', 60) + big(280, 420, '?', 60) + big(525, 420, '?', 60))
# ---- cards
put('expl.0', tag(400, 60, 'Rule: has feathers', '#ffe08a', 34, 26) + box(30, 120, 355, 450) + box(415, 120, 355, 450) + tick(85, 165) + big(190, 177, 'yes', 36) + cross(470, 165) + big(570, 177, 'no', 36)
    + A('crow', 205, 300, 200) + A('hen', 210, 475, 160) + A('cow', 590, 260, 190) + A('ant', 505, 465, 130) + child(680, 455, .9))
def hairs(x, y, r):
    s = f'<clipPath id="h{x}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>' + circ(x, y, r, '#d9a273')
    return s + f'<g clip-path="url(#h{x})">' + ''.join(path(f'M{x - r + i * 24 + (j % 2) * 12},{y - r + j * 34 + 34} q6,-20 20,-30', w=4, col='#4a2c1a') for i in range(11) for j in range(8)) + '</g>' + circ(x, y, r, 'none')
def scales(x, y, r):
    s = f'<clipPath id="s{x}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#s{x})">' + rect(x - r, y - r, 2 * r, 2 * r, '#b98f52', 0)
    return s + ''.join(circ(x - r + i * 40 + (j % 2) * 20, y + r - j * 26, 23, '#e2c084') for j in range(11) for i in range(8)) + '</g>' + circ(x, y, r, 'none')
def feather(x, y, r):
    return circ(x, y, r, PAPER) + g(path('M0,-95 C50,-60 48,40 0,70 C-48,40 -50,-60 0,-95Z', '#4a4d60') + thin(0, -90, 0, 100, '#e8e4da', 6) + ''.join(thin(0, k, sg * 32, k - 18, '#8a8ea0', 3) for k in range(-50, 60, 16) for sg in (-1, 1)), x, y, r / 115, 25)
put('expl.1', ''.join(big(x, 65, t, 36) for x, t in ((140, 'hair or fur'), (400, 'feathers'), (660, 'scales'))) + hairs(140, 210, 115) + feather(400, 210, 115) + scales(660, 210, 115)
    + A('cow', 140, 425, 190) + A('crow', 400, 425, 190) + A('fish', 660, 425, 210) + ''.join(big(x, 545, t, 30) for x, t in ((140, 'cow'), (400, 'crow'), (660, 'rohu fish'))))
bones = '#fffdf5'
def bone(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 20) + thin(x1, y1, x2, y2, bones, 13)
kid = ''.join(thin(*p, INK, 58) for p in ((0, -60, 0, 60), (-20, -50, -105, 30), (20, -50, 105, 30), (-18, 60, -35, 210), (18, 60, 35, 210))) + circ(0, -130, 56, SKIN)
kid += ''.join(thin(*p, SKIN, 50) for p in ((0, -60, 0, 60), (-20, -50, -105, 30), (20, -50, 105, 30), (-18, 60, -35, 210), (18, 60, 35, 210)))
kid += bone(0, -70, 0, 60) + bone(-22, -50, -62, -12) + bone(-68, -6, -102, 28) + bone(22, -50, 62, -12) + bone(68, -6, 102, 28) + bone(-18, 66, -26, 132) + bone(-27, 142, -35, 206) + bone(18, 66, 26, 132) + bone(27, 142, 35, 206) + el(0, -138, 34, 32, bones) + dot(-12, -138, 6) + dot(12, -138, 6) + ''.join(bone(-24, k, 24, k) for k in (-38, -14))
put('expl.2', box(25, 25, 365, 550) + box(410, 25, 365, 550) + big(207, 75, 'you', 36) + big(592, 75, 'an ant', 36) + g(kid, 207, 300, .84) + big(207, 555, 'bones inside', 32)
    + A('ant', 592, 290, 330).replace('#3a2b2b', '#8a5a3c') + big(592, 555, 'hard case outside', 32) + arrow(650, 505, 675, 350) + big(592, 455, '', 24))
five = [('hair or fur', 'cow'), ('feathers', 'crow'), ('scales', 'gecko'), ('hard shell or case', 'snail'), ('bare, wet skin', 'frog')]
pos = [(145, 155), (400, 155), (655, 155), (265, 440), (535, 440)]
put('expl.2.2', ''.join(box(x - 120, y - 130, 240, 265) + A(n, x, y - 25, 170) + big(x, y + 110, t, 27 if len(t) < 16 else 25) for (t, n), (x, y) in zip(five, pos)))
def num(x, y, n, f='#ffe08a'): return circ(x, y, 19, f) + big(x, y + 9, str(n), 25)
def legs8():  # a spider from above, every leg numbered
    b, nn = '', ''
    for k in range(4):
        for sg in (-1, 1):
            ex, ey = sg * (112 if k in (1, 2) else 92), (-95, -35, 35, 95)[k]
            b += line([(sg * 20, -8 + k * 8), (sg * 62, ey * .9 - 14), (ex, ey)], 8); nn += num(ex + sg * 12, ey + (-14 if k < 2 else 14), k + 1 + (4 if sg > 0 else 0))
    return b + el(0, 42, 42, 50, '#6b4226') + circ(0, -14, 27, '#6b4226') + nn
def legs10():
    b, nn = '', ''
    for sg in (-1, 1):
        b += line([(sg * 60, -25), (sg * 105, -60), (sg * 92, -108)], 17, 'stroke="#d8503a"') + path(f'M{sg * 92},-95 q{sg * -34},-32 {sg * -8},-66 l{sg * 8},30 l{sg * 16},-26 q{sg * 24},32 {sg * -2},62Z', '#e8603f')
        nn += num(sg * 118, -80, 1 if sg < 0 else 6)
        for k in range(4):
            ey = -8 + k * 42; b += line([(sg * 55, -2 + k * 12), (sg * 92, ey - 14), (sg * 112, ey + 10)], 9); nn += num(sg * 122, ey + 14, k + 2 + (5 if sg > 0 else 0))
    return b + el(0, 10, 76, 50, '#e8603f') + thin(-16, -36, -16, -58, INK, 5) + thin(16, -36, 16, -58, INK, 5) + dot(-16, -60, 8) + dot(16, -60, 8) + nn
antn = g(topant(), 0, 0, .62, 90) + ''.join(num(sg * 88, -46 + k * 47, k + 1 + (3 if sg > 0 else 0)) for k in range(3) for sg in (-1, 1))
put('expl.3.0', ''.join(box(x - 127, 30, 254, 540) for x in (140, 400, 660)) + g(antn, 140, 280, .95) + g(legs8(), 400, 280, .76) + g(legs10(), 660, 290, .74)
    + ''.join(big(x, 85, t, 34) + big(x, 530, n, 34) for x, t, n in ((140, 'ant', '6 legs'), (400, 'spider', '8 legs'), (660, 'crab', '10 legs'))))
def eats(x, head, a, aw, food, lab): return box(x - 125, 30, 250, 540) + big(x, 82, head, 30) + A(a, x, 220, aw) + plate(x, 410, 108, 48) + food + big(x, 530, lab, 25)
put('expl.4', eats(140, 'plant-eater', 'cow', 200, grass(140, 418, 1.1), 'cow: grass') + eats(400, 'meat-eater', 'gecko', 210, A('moth', 400, 410, 80), 'gecko: moths')
    + eats(660, 'eats both', 'crow', 200, rice(625, 408, .95) + A('moth', 700, 410, 62), 'crow: rice, moths'))
put('expl.5', box(30, 30, 740, 540) + A('crow', 270, 280, 400) + big(625, 110, 'feathers', 34) + big(625, 150, 'you can see them', 25) + arrow(530, 105, 300, 235)
    + big(625, 340, '2 legs', 34) + big(625, 380, 'you can count them', 25) + arrow(555, 335, 300, 365) + big(400, 470, 'food?', 40, RED) + big(400, 525, 'you have to watch the crow eating', 30))
def table(x, y, cols, rows, rh=70, size=28, hsize=26):
    W = sum(cols); b = rect(x, y, W, rh * len(rows), PAPER, 4) + rect(x, y, W, rh, '#ffe08a', 4)
    for r, row in enumerate(rows):
        if r: b += thin(x, y + r * rh, x + W, y + r * rh, INK, 3)
        cx = x
        for c, t in zip(cols, row):
            if t: b += big(cx + c / 2, y + r * rh + rh / 2 + 10, t, hsize if r == 0 else size) if isinstance(t, str) else t[0](cx + c / 2, y + r * rh + rh / 2)
            cx += c
    cx = x
    for c in cols[:-1]: cx += c; b += thin(cx, y, cx, y + rh * len(rows), INK, 3)
    return b
put('expl.5.0', big(400, 65, 'What did the crow eat?', 36) + table(70, 100, [250, 410], [['Day', 'Food'], ['Monday', 'rice'], ['Tuesday', 'bread'], ['Wednesday', 'moth'], ['Thursday', 'nothing seen']], 88, 32, 30))
def three(x, t, pics): return box(x - 125, 300, 250, 275) + pics + big(x, 555, t, 28)
put('expl.6', box(290, 15, 220, 200) + A('hen', 400, 110, 190) + arrow(300, 220, 160, 290) + arrow(400, 222, 400, 288) + arrow(500, 220, 640, 290)
    + three(140, 'feathers', A('crow', 140, 365, 125) + A('parrot', 140, 465, 130)) + three(400, '2 legs', A('crow', 400, 365, 125) + child(400, 460, .62)) + three(660, 'eats both', A('crow', 615, 365, 115) + A('ant', 715, 435, 90) + child(615, 460, .62)))
put('expl.7', box(25, 60, 365, 480) + box(410, 60, 365, 480) + A('ant', 207, 290, 300) + A('spider', 592, 290, 300) + big(207, 500, 'ant', 36) + big(592, 500, 'spider', 36))
put('expl.7.0', circles() + big(185, 62, 'ant', 36) + big(615, 62, 'spider', 36) + ''.join(big(178, y, t, 27) for y, t in ((240, '6 legs'), (310, '2 feelers'), (380, 'eats both')))
    + ''.join(big(612, y, t, 25) for y, t in ((240, '8 legs'), (310, 'no feelers'), (380, 'eats animals'))) + big(400, 185, 'both', 32, RED) + ''.join(big(400, y, t, 26) for y, t in ((260, 'hard'), (292, 'outer case'), (365, 'more than'), (397, '4 legs'))))
# ---- words
put('term.10', A('crow', 420, 320, 380) + tag(650, 130, 'a beak', size=30) + arrow(645, 160, 605, 265) + tag(220, 130, 'feathers', size=30) + arrow(260, 160, 360, 280) + tag(250, 530, '2 legs', size=30) + arrow(325, 515, 390, 430))
put('term.11', ''.join(box(x - 122, 90, 244, 420) for x in (140, 400, 660)) + A('cow', 140, 270, 205) + A('tiger', 400, 270, 205) + child(660, 265, 1.25) + big(140, 460, 'cow', 34) + big(400, 460, 'tiger', 34) + big(660, 460, 'you', 34))
put('term.12', box(150, 30, 500, 540) + g(antn, 400, 300, 1.55) + big(400, 550, '6 legs, hard outer case', 30))
# ---- steps
mat = rect(30, 30, 740, 540, '#8fc0e0', 20)
put('setup.g1.2', mat + card('gecko', 210, 290, 2.5) + arrow(365, 290, 435, 290) + g(rect(-50, -65, 100, 130, PAPER, 10), 590, 290, 2.5)
    + ''.join(big(590, y, t, 29) for y, t in ((190, 'Tiny scales.'), (265, '4 legs.'), (340, 'Meat-eater:'), (378, 'moths, flies'))) + big(210, 520, 'front', 32) + big(590, 520, 'back', 32), FLOOR)
rules = [('feathers', 140, 110), ('no legs', 400, 90), ('scales', 660, 110), ('2 legs', 140, 300), ('4 legs', 660, 300), ('plant-eater', 140, 490), ('eats both', 400, 510), ('meat-eater', 660, 490)]
put('setup.g1.3', mat + card('hen', 400, 300, 1.9) + ''.join(rect(x - 90, y - 38, 180, 76, '#dccdf0', 10) + big(x, y + 10, t, 28) for t, x, y in rules), FLOOR)
put('setup.g2.1', mat + ''.join(rect(x - 125, y - 50, 250, 100, '#fff3c4', 10) + big(x, y - 6, a, 26) + big(x, y + 28, b, 26) for a, b, x, y in (('Do you', 'have legs?', 190, 130), ('Do you', 'eat plants?', 190, 265), ('Do you', 'have scales?', 190, 400)))
    + child(590, 380, 1.5, BLUE) + box(440, 90, 130, 80) + big(505, 142, 'yes', 36) + big(605, 142, 'or', 30) + box(640, 90, 100, 80) + big(690, 142, 'no', 36) + big(590, 555, 'hides the card', 28), FLOOR)
qs = ['hair or fur?', 'feathers?', 'scales?', 'hard shell?', 'legs?', 'over 4 legs?', 'eats plants?', 'eats animals?', 'eats both?']
put('setup.g2.2', mat + ''.join(rect(60 + k % 3 * 235, 75 + k // 3 * 160, 210, 130, '#fff3c4', 10) + big(165 + k % 3 * 235, 150 + k // 3 * 160, q, 27) for k, q in enumerate(qs)), FLOOR)
trail = ''.join(A('ant', 70 + k * 95, 150 + (k % 2) * 6, 62) for k in range(8))
foods = banana(200, 400, 1.3) + rice(400, 400, 1.3) + fly(600, 400, 110)
put('setup.e1.1', rect(0, 0, 800, 75, '#b9a07a', 0) + big(400, 48, 'the wall, seen from above', 28) + trail + big(400, 215, 'the line of ants', 27) + rect(70, 300, 660, 200, '#fff', 4) + foods
    + ''.join(dashed([(x, 232), (x, 342)], RED, 4) for x in (200, 400, 600)) + big(400, 555, 'all three just as far from the ants', 30, RED).replace(RED, INK), FLOOR)
def face(x, y, m): a = math.radians(m * 6); return circ(x, y, 75, '#fff') + ''.join(dot(x + 62 * math.sin(math.radians(k * 30)), y - 62 * math.cos(math.radians(k * 30)), 4) for k in range(12)) + thin(x, y, x + 52 * math.sin(a), y - 52 * math.cos(a), RED, 7) + dot(x, y, 7)
put('setup.e1.2', face(260, 110, 5) + face(540, 110, 10) + big(260, 225, '5 minutes', 30) + big(540, 225, '10 minutes', 30)
    + table(60, 260, [280, 200, 200], [['Food', 'after 5 min', 'after 10 min'], ['banana', '', ''], ['rice', '', ''], ['dead insect', '', '']], 80, 30, 27))
put('setup.e1.3', rect(0, 470, 800, 130, '#b9a07a', 0) + rect(420, 60, 40, 130, '#aeb6c4', 8) + rect(300, 60, 160, 36, '#aeb6c4', 14) + rect(300, 70, 34, 60, '#aeb6c4', 8) + path('M308,132 L326,132 L334,330 L300,330Z', '#9fd3ee')
    + rect(130, 290, 150, 56, SKIN, 28) + rect(352, 290, 150, 56, SKIN, 28) + rect(232, 275, 95, 78, SKIN, 30) + rect(312, 285, 95, 78, SKIN, 30) + ''.join(circ(x, y, 12, '#fff') for x, y in ((280, 280), (310, 262), (345, 275), (372, 300), (300, 360), (350, 365))) + path('M150,400 L500,400 L460,520 L190,520Z', '#dfe4ec') + big(325, 470, 'wash your hands', 28)
    + path('M590,330 L740,330 L722,540 L608,540Z', '#6f9f6a') + big(665, 450, 'bin', 32) + g(rect(-45, -30, 90, 60, '#fff', 3) + banana(-5, 0, .6), 665, 285, 1, 14))
def plates(labels, pp, rx, ry): return ''.join(plate(x, y, rx, ry) + tag(x, y - ry - 18, t, '#ffe08a', 24, 12) for t, (x, y) in zip(labels, pp))
stack = ''.join(g(rect(-50, -65, 100, 130, PAPER, 10), 395 + k * 5, 500 - k * 5, 1, -4 + 2 * k) for k in range(4))
p5 = [(140, 150), (400, 150), (660, 150), (150, 370), (650, 370)]
put('setup.a1.0', plates([f[0] for f in five[:3]] + ['hard shell or case', 'bare skin'], p5, 115, 62) + stack + card('hen', 420, 440, 1.2), FLOOR)
put('setup.a1.1', plates(['no legs', '2 legs', '4 legs', '6 legs', '8 legs'], p5, 115, 62) + stack + card('hen', 420, 440, 1.2), FLOOR)
put('setup.a1.2', plates(['eats plants', 'eats animals', 'eats both'], p5[:3], 115, 62) + stack + g(rect(-50, -65, 100, 130, PAPER, 10), 420, 430, 1.9) + big(420, 375, 'the back', 28) + big(420, 425, 'says what', 28) + big(420, 475, 'they eat', 28), FLOOR)
put('flow.a1', mat + ''.join(g(card(n, 0, 0, 1.2), x, y, 1, r) for n, x, y, r in (('hen', 400, 150, 0), ('ant', 170, 140, -6), ('snail', 630, 140, 6))) + ''.join(plate(x, y, 105, 54) for x, y in ((170, 340), (400, 340), (630, 340), (285, 490), (515, 490))), FLOOR)
put('setup.a2.1', circles() + g(card('crow', 0, 0, 1), 165, 215) + g(card('hen', 0, 0, 1), 635, 215) + slip(178, 360) + slip(400, 310) + slip(622, 360) + big(188, 420, 'only crow', 26) + big(400, 375, 'both', 26) + big(612, 420, 'only hen', 26) + pencil(400, 560, .9), FLOOR)
put('setup.a2.2', circles() + g(card('you', 0, 0, 1.3), 185, 310) + g(card('cow', 0, 0, 1.3), 615, 310) + big(400, 325, 'both', 30), FLOOR)
def cloth(x, f): return g(path('M-90,-60 Q-40,-85 0,-60 T90,-60 L90,60 Q40,85 0,60 T-90,60Z', f) + ''.join(thin(-90 + k * 22, 62 + (k % 2) * 4, -90 + k * 22, 84, f, 5) for k in range(9)), x, 150)
put('flow.a2', cloth(200, '#3fb0a5') + cloth(560, '#f09ab2') + big(380, 285, '2 dupattas or strings', 30) + ''.join(card(n, 90 + k * 125, 410, 1) for k, n in enumerate(('crow', 'hen', 'cow', 'you'))) + ''.join(slip(660 + k * 8, 390 + k * 14, '', 130) for k in range(4)) + pencil(660, 500, .8) + big(277, 545, '4 cards', 30) + big(660, 555, 'slips and pencil', 28), FLOOR)
cols = [130, 400, 150]
put('setup.a3.1', table(60, 70, cols, [['Day', 'What the crow ate', 'P or A']] + [[str(k), '', ''] for k in range(1, 5)], 90, 34, 30) + pencil(640, 555, 1, -12), FLOOR)
put('setup.a3.2', box(30, 60, 355, 480) + box(415, 60, 355, 480) + big(207, 150, 'P', 80, GREEN) + big(592, 150, 'A', 80, RED) + banana(140, 290, 1.3) + rice(285, 290, 1.3) + A('moth', 515, 290, 130) + fly(675, 290, 130)
    + big(207, 440, 'from a plant', 32) + big(592, 440, 'from an animal', 32))
gc = [200, 220, 120, 180]
hd = ['animal', 'covering', 'legs', 'food']
put('setup.p1.0', table(40, 50, gc, [hd, ['me', '', '', '']] + [['', '', '', '']] * 5, 70, 30, 30) + pencil(640, 565, 1, -10), FLOOR)
put('setup.p1.1', table(40, 50, gc, [hd, ['me', '', '', 'P or A?'], ['crow', '', '', ''], ['gecko', '', '', ''], ['housefly', '', '', ''], ['pigeon', '', '', ''], ['ant', '', '', '']], 70, 30, 30) + pencil(640, 565, 1, -10), FLOOR)
put('flow.p1', rect(120, 70, 560, 330, PAPER, 4) + big(400, 245, 'a big sheet of paper', 32) + rect(130, 450, 330, 44, '#f2d27a', 4) + ''.join(thin(145 + k * 15, 450, 145 + k * 15, 466 if k % 5 else 474, INK, 3) for k in range(21)) + big(295, 545, 'ruler', 30) + pencil(600, 472, 1.1) + big(600, 545, 'pencil', 30), FLOOR)
put('setup.c1.2', ''.join(plate(x, 250, 118, 62) for x in (140, 400, 660)) + ''.join(big(x, 360, t, 30) for x, t in ((140, 'tray 1'), (400, 'tray 2'), (660, 'tray 3'))) + big(660, 275, '?', 70, RED) + big(140, 262, 'food', 30) + big(400, 262, 'food', 30) + big(400, 480, 'Do you need all three?', 34), FLOOR)
def plain(b, kinds='fill|stroke'): return re.sub(r'((?:' + kinds + r')(?:="|:))#(?!%s)[0-9a-fA-F]{6}' % INK[1:], r'\1#ffffff', b)
put('ws.ws-core.2', ''.join(rect(25 + k % 3 * 255, 20 + k // 3 * 285, 240, 270, '#fff', 12) + plain(A(n, 145 + k % 3 * 255, 135 + k // 3 * 285, 190 if n != 'hen' else 150), 'fill' if n == 'hen' else 'fill|stroke') + big(145 + k % 3 * 255, 268 + k // 3 * 285, n, 28) for k, n in enumerate(('cow', 'goat', 'tiger', 'gecko', 'crow', 'hen'))), '#fff')

def shikra():  # a small hawk, sitting, facing right, about 200 wide and 340 tall
    bars = ''.join(path(f'M{-14 + k % 2 * 4},{-34 + k * 17} q18,9 36,0 t36,0', w=5, col='#b5623a') for k in range(8))
    b = poly([(-62, 70), (-104, 168), (-72, 178), (-22, 92)], '#8b96a6') + ''.join(thin(-70 - k * 11, 100 + k * 24, -40 - k * 13, 110 + k * 24, '#4b5563', 7) for k in range(3))
    b += ''.join(thin(x, 92, x, 132, '#f2c230', 11) + path(f'M{x - 14},140 L{x},130 L{x + 16},140', w=7, col='#d9a21c') for x in (4, 38))
    b += f'<clipPath id="shk"><ellipse cx="18" cy="22" rx="62" ry="88"/></clipPath>' + el(18, 22, 62, 88, '#fbf1e4') + f'<g clip-path="url(#shk)">{bars}</g>' + f'<ellipse class="o" cx="18" cy="22" rx="62" ry="88" fill="none"/>'
    b += path('M0,-70 C-62,-62 -78,0 -74,60 C-72,92 -66,112 -58,126 C-34,96 -14,60 -8,10 C-6,-20 -6,-46 0,-70Z', '#7f8b9c') + path('M-58,20 Q-44,60 -56,104 M-40,10 Q-28,46 -38,82', w=3.5, col='#4b5563')
    b += path('M-26,-88 C-30,-140 54,-150 64,-104 C68,-74 44,-54 16,-54 C-8,-54 -24,-66 -26,-88Z', '#8b96a6')
    b += path('M60,-116 C92,-118 104,-96 96,-68 C90,-80 78,-86 62,-86Z', '#3a3f4a') + path('M54,-116 L70,-116 L70,-87 L56,-86Z', '#f2c230', 3) + circ(34, -106, 11, '#f0702a') + dot(35, -106, 5.5)
    return b + path('M16,-122 L48,-114', w=6)
AN['shikra'] = (shikra(), 200, 0, 15)
put('setup.c1.0', big(400, 66, 'What does each one eat?', 38) + ''.join(A(n, x, y, w) + tag(x, 312 if y < 300 else 548, t, size=28) for n, t, x, y, w in
    (('cow', 'cow', 145, 180, 190), ('shikra', 'shikra (hawk)', 400, 175, 128), ('tortoise', 'star tortoise', 655, 190, 180), ('crow', 'crow', 250, 430, 170), ('parrot', 'parrot', 550, 430, 190))))

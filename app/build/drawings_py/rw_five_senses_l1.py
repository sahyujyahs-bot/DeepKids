# Drawings for sci.senses.five-senses.L1: python3 rw_five_senses_l1.py <out folder>
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, circ, dot, el, line, poly, wrap
from l45_h4 import dashed, path, rect
from l5_two_strands import big

O = sys.argv[1]
os.makedirs(O, exist_ok=True)
SKIN, HAIR, KID, MUM, RED, WOOD, ORG, LEAF = '#b9794b', '#2d2340', '#f29a38', '#2f9e93', '#d8392b', '#d9a05b', '#f28c28', '#5fae4a'
WALL, FLOOR, SKY = '#f5ead2', '#e3cfa6', '#cfe8f5'


def save(k, b): open(f'{O}/{k}.svg', 'w').write(wrap(b))
def tr(b, x, y, s=1, rot=0, sx=None): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s if sx is None else sx} {s})">{b}</g>'
def room(y=430, wall=WALL, floor=FLOOR): return f'<rect width="800" height="600" fill="{wall}"/><rect y="{y}" width="800" height="{600 - y}" fill="{floor}"/>' + line([(0, y), (800, y)], 3)
def plain(c=WALL): return f'<rect width="800" height="600" fill="{c}"/>'
def lab(x, y, s, size=28):
    w = len(s) * size * .56 + 28
    return f'<rect x="{x - w / 2}" y="{y - size * .9}" width="{w}" height="{size * 1.45}" rx="9" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + big(x, y + size * .15, s, size)
def limb(p, w, f):
    q = ' '.join(f'{a},{b}' for a, b in p)
    return ''.join(f'<polyline points="{q}" fill="none" stroke="{c}" stroke-width="{z}" stroke-linecap="round" stroke-linejoin="round"/>' for c, z in ((INK, w + 7), (f, w)))
def red(x1, y1, x2, y2, c=RED, w=6):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    t = [(x2 + 20 * math.cos(a + d), y2 + 20 * math.sin(a + d)) for d in (2.6, -2.6)]
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - 10 * math.cos(a)}" y2="{y2 - 10 * math.sin(a)}" stroke="{c}" stroke-width="{w}"/><polygon points="{x2},{y2} {t[0][0]},{t[0][1]} {t[1][0]},{t[1][1]}" fill="{c}"/>'
def bits(n, x0, y0, x1, y1, spread, seed=1, r=5, c=ORG):
    R = random.Random(seed)
    b = ''
    for k in range(n):
        t = (k + .5) / n
        b += f'<circle cx="{x0 + (x1 - x0) * t + R.uniform(-9, 9):.0f}" cy="{y0 + (y1 - y0) * t + R.uniform(-spread, spread):.0f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    return b


def face(eyes='open', mouth='smile', bun=True, hair=HAIR):
    b = (circ(40, -30, 18, hair) if bun else '') + circ(0, 0, 46, SKIN) + f'<path class="o" d="M-46,-4 C-50,-60 50,-60 46,-4 C34,-26 -20,-34 -46,-4Z" fill="{hair}"/>'
    if eyes == 'open': b += dot(-17, 4, 5) + dot(17, 4, 5)
    elif eyes == 'shut': b += path('M-25,3 Q-17,12 -9,3', w=3.5) + path('M9,3 Q17,12 25,3', w=3.5)
    else: b += f'<rect class="o" x="-47" y="-9" width="94" height="22" rx="6" fill="#e98aa8"/>'
    b += path('M0,8 q5,8 -2,10', w=3)
    return b + (path('M-14,25 Q0,37 14,25', w=3.5) if mouth == 'smile' else path('M-10,28 L10,28', w=3.5) if mouth == 'flat' else el(0, 28, 10, 8, '#8c2f39'))


def person(x, y, s=1, cloth=KID, la=(-70, -150), ra=(70, -150), legs=((-22, 0), (22, 0)), long=False, **f):
    """Stands with the feet at (x, y); la and ra are where the hands are, from the feet."""
    b = ''.join(limb([(lx * .7, -120), (lx, -8)], 22, '#6f5a9a') + el(lx + (-5 if lx < 0 else 5), ly - 4, 19, 10, SKIN) for lx, ly in legs)
    arms = ''
    for hx, hy, sx in ((la[0], la[1], -36), (*(ra or (0, 0)), 36)):
        if (sx > 0 and not ra): continue
        sh = (sx, -232)
        el_ = ((sx + hx) / 2 + (14 if hx > sx else -14), (-232 + hy) / 2 + 14)
        arms += limb([sh, el_, (hx, hy)], 17, SKIN) + limb([sh, ((sx + el_[0]) / 2, (-232 + el_[1]) / 2)], 23, cloth) + circ(hx, hy, 13, SKIN)
    hem = -50 if long else -105
    b += rect(-11, -262, 22, 24, SKIN, 4) + f'<path class="o" d="M-42,-240 Q0,-256 42,-240 L{52 if long else 46},{hem} L{-52 if long else -46},{hem} Z" fill="{cloth}"/>'
    return tr(b + arms + tr(face(**f), 0, -300), x, y, s)


def sitting(x, y, s=1, cloth=KID, la=(-52, -40), ra=(52, -40), **f):
    """Sits cross-legged on the floor at (x, y)."""
    b = limb([(-30, -22), (-78, -14), (-10, -6)], 24, '#6f5a9a') + limb([(30, -22), (78, -14), (10, -6)], 24, '#6f5a9a')
    b += rect(-11, -182, 22, 24, SKIN, 4) + f'<path class="o" d="M-42,-160 Q0,-176 42,-160 L46,-24 L-46,-24 Z" fill="{cloth}"/>'
    for hx, hy, sx in ((la[0], la[1], -36), (ra[0], ra[1], 36)):
        e = ((sx + hx) / 2 + (14 if hx > sx else -14), (-152 + hy) / 2 + 14)
        b += limb([(sx, -152), e, (hx, hy)], 17, SKIN) + limb([(sx, -152), ((sx + e[0]) / 2, (-152 + e[1]) / 2)], 23, cloth) + circ(hx, hy, 13, SKIN)
    return tr(b + tr(face(**f), 0, -220), x, y, s)


def chair(x, y): return rect(x - 75, y - 190, 150, 130, '#8d6cc4', 16) + rect(x - 90, y - 80, 180, 50, '#8d6cc4', 12) + rect(x - 75, y - 30, 14, 30, INK, 2) + rect(x + 61, y - 30, 14, 30, INK, 2)
def table(x, y, w=190, h=110): return rect(x - w / 2 + 8, y + 10, 14, h, WOOD, 2) + rect(x + w / 2 - 22, y + 10, 14, h, WOOD, 2) + rect(x - w / 2, y, w, 18, WOOD, 4)
def plate(x, y, rx=70): return el(x, y, rx, rx * .2, '#dfe6ee')
def orange(x, y, r=26): return circ(x, y, r, ORG) + path(f'M{x},{y - r} q6,-10 16,-10', w=4, col='#3f8f3a')
def peeled(x, y, s=1):
    b = circ(0, 0, 26, '#ffb655') + ''.join(line([(0, -24), (d, 24)], 2.5) for d in (-14, 0, 14))
    return tr(path('M-62,26 Q-50,6 -34,24 Z', ORG) + path('M34,24 Q50,4 64,26 Z', ORG) + b, x, y, s)
def leaf(x, y, s=1, rot=0): return tr(f'<path class="o" d="M-40,0 Q0,-30 40,0 Q0,30 -40,0Z" fill="{LEAF}"/>' + line([(-40, 0), (40, 0)], 2.5), x, y, s, rot)
def tumbler(x, y, s=1): return tr(line([(8, -92), (-4, -50)], 7, 'stroke="#8b97a5"') + el(10, -96, 8, 13, '#c5ced8') + poly([(-26, -62), (26, -62), (21, 0), (-21, 0)], '#c5ced8'), x, y, s)
def torch(x, y, s=1, rot=0, on=False): return tr((poly([(62, -22), (230, -95), (230, 95), (62, 22)], '#ffe88a') if on else '') + rect(-50, -14, 80, 28, '#56617a', 6) + poly([(30, -14), (60, -26), (60, 26), (30, 14)], '#aab4c4'), x, y, s, rot)
def hand(x, y, s=1, rot=0, sx=None):
    b = ''.join(limb([(a, -20), (c, e)], 20, SKIN) for a, c, e in ((-32, -44, -88), (-11, -14, -106), (11, 15, -104), (32, 44, -82))) + limb([(40, 30), (76, -12)], 21, SKIN)
    b += f'<rect x="-44" y="-40" width="88" height="92" rx="24" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>' + f'<rect x="-34" y="-46" width="68" height="24" fill="{SKIN}"/>'
    return tr(b, x, y, s, rot, sx)
def i_eye(x, y, s=1): return tr('<path class="o" d="M-46,0 Q0,-44 46,0 Q0,44 -46,0Z" fill="#fff"/>' + circ(0, 0, 19, '#7a4a2a') + dot(0, 0, 9) + dot(6, -6, 4, '#fff'), x, y, s)
def i_ear(x, y, s=1): return tr(f'<path class="o" d="M-18,44 C-34,20 -34,-46 8,-46 C42,-44 36,4 18,16 C6,26 8,48 -18,44Z" fill="{SKIN}"/>' + path('M-14,-8 C-10,-34 22,-30 16,-6 C12,8 -2,4 -2,20', w=3.5), x, y, s)
def i_nose(x, y, s=1): return tr(f'<path class="o" d="M-8,-46 C-10,-10 -34,14 -32,28 C-28,42 -14,38 0,38 C14,38 28,42 32,28 C34,14 10,-10 8,-46Z" fill="{SKIN}"/>' + el(-13, 28, 7, 5, INK) + el(13, 28, 7, 5, INK), x, y, s)
def i_tongue(x, y, s=1): return tr('<path class="o" d="M-48,-14 Q-20,-36 0,-24 Q20,-36 48,-14 Q0,26 -48,-14Z" fill="#b8434d"/><path class="o" d="M-24,-8 L24,-8 L22,26 Q0,54 -22,26Z" fill="#ef8b99"/>' + line([(0, -4), (0, 24)], 3), x, y, s)
def icon(k, x, y, r=52, s=.8): return circ(x, y, r, '#fff') + {'eye': i_eye, 'ear': i_ear, 'nose': i_nose, 'tongue': i_tongue}.get(k, lambda a, b, c: hand(a, b + 12, c * .48))(x, y, s)
def dosa(x, y, s=1): return tr(el(0, 24, 190, 54, '#dfe6ee') + '<path class="o" d="M-150,16 Q-130,-64 0,-66 Q130,-64 150,16 Q0,44 -150,16Z" fill="#eab04f"/>' + ''.join(path(f'M{a},{b} q28,-12 58,0', w=5, col='#c07f2c') for a, b in ((-96, -12), (-20, -34), (46, -8), (-40, 8))), x, y, s)
def ant(x, y, s=1, sx=None):
    b = ''.join(line([(a, 6), (a + d, -18), (a + 2 * d, 36)], 4) for a, d in ((-14, -12), (0, 3), (12, 14)))
    b += el(-50, -2, 36, 22, '#3a2b2b') + el(0, 0, 20, 13, '#3a2b2b') + circ(36, -8, 19, '#3a2b2b') + dot(43, -12, 4, '#fff') + line([(46, -22), (62, -44), (82, -26)], 4) + line([(50, -18), (74, -34), (92, -12)], 4)
    return tr(b, x, y, s, 0, sx)
def dog(x, y, s=1):
    c = '#b9824a'
    b = ''.join(limb([(a, -60), (a + d, 0)], 17, c) for a, d in ((-72, -8), (-46, 6), (52, -6), (76, 8))) + limb([(-88, -96), (-122, -142)], 11, c) + el(0, -84, 98, 36, c)
    b += limb([(82, -88), (128, -46)], 34, c) + el(146, -34, 42, 25, c, 24) + circ(182, -14, 9, INK) + el(122, -44, 14, 29, '#7c5229', 24) + dot(154, -44, 5)
    return tr(b, x, y, s)


def profile(hair=True):
    """A head seen from the side, facing left, about 400 wide and 560 high."""
    b = f'<path class="o" d="M345,560 C352,440 398,350 390,230 C380,110 290,50 200,55 C110,60 70,130 72,210 L66,236 C58,262 18,310 14,332 C12,350 40,357 60,354 C46,366 44,382 58,392 L66,397 C50,406 52,424 66,430 C54,452 62,492 104,494 C140,496 170,492 185,480 L196,560 Z" fill="{SKIN}"/>'
    if hair: b += f'<path class="o" d="M345,500 C360,430 398,350 390,230 C380,110 290,40 200,48 C130,52 88,96 74,160 C130,150 200,130 250,170 C300,210 300,330 292,400 C296,450 310,490 345,500Z" fill="{HAIR}"/>'
    return b + i_eye(104, 226, .42)
NOSE_IN = '<path class="o" d="M34,346 C56,300 84,266 130,258 C190,252 228,296 230,350 L236,500 L208,500 L204,360 L60,352 Z" fill="#fbe3df"/>'
MOUTH_IN = '<path class="o" d="M66,396 C100,372 170,366 207,376 L209,452 C160,458 100,440 66,396Z" fill="#8c2f39"/><path class="o" d="M84,408 C120,388 176,392 206,420 L208,450 C160,456 108,442 84,408Z" fill="#ef8b99"/>'
CATCH = ''.join(line([(a, b), (a, b + 15)], 4, 'stroke="#2f6fb3"') + dot(a, b + 17, 6, '#2f6fb3') for a, b in ((112, 264), (130, 259), (148, 258), (166, 261), (184, 268)))

# ------------------------------------------------ the question and the cards
kad = lambda x, y, s=1: tr('<path class="o" d="M-62,0 L62,0 Q50,46 0,48 Q-50,46 -62,0Z" fill="#454b57"/>' + line([(-62, 4), (-88, -6)], 9) + line([(62, 4), (88, -6)], 9) + ''.join(leaf(a, -4, .3, r) for a, r in ((-30, 20), (0, -20), (30, 10))), x, y, s)
b = room() + rect(430, 90, 330, 342, '#fdf6df', 2) + person(560, 470, .95, MUM, la=(-60, -140), ra=(84, -165), long=True) + rect(600, 372, 150, 130, '#c9b08a', 4) + kad(676, 322, .9) + rect(590, 360, 170, 16, WOOD, 3)
b += big(320, 250, '?', 90, RED) + rect(418, 80, 14, 355, '#a9743f', 2)
save('hook', b + person(180, 540, 1.05, eyes='shut') + lab(690, 128, 'kitchen') + lab(190, 128, 'next room'))

five = [('eye', 150, 110, 'golden, round'), ('ear', 400, 90, 'crunch!'), ('nose', 680, 110, 'ghee'), ('tongue', 150, 440, 'salty'), ('hand', 650, 440, 'hot')]
b = plain() + '<path class="o" d="M110,300 Q400,170 690,300 Q400,440 110,300Z" fill="#5a9e48"/>' + line([(110, 300), (690, 300)], 3) + dosa(400, 292, 1)
save('expl.0', b + ''.join(icon(k, x, y) + lab(x, y + 88, t, 28) for k, x, y, t in five))


def facehand(nums):
    b = plain() + circ(145, 300, 30, SKIN) + circ(455, 300, 30, SKIN) + circ(300, 290, 160, SKIN) + f'<path class="o" d="M140,280 C130,70 470,70 460,280 C410,190 250,170 140,280Z" fill="{HAIR}"/>'
    b += i_eye(240, 280, .62) + i_eye(360, 280, .62) + path('M300,290 C298,316 282,330 290,338 Q300,344 314,338', w=4.5) + i_tongue(300, 395, .95) + hand(640, 430, 1.15)
    L = [(90, 130, 226, 268, 'eyes'), (560, 190, 478, 290, 'ears'), (80, 420, 284, 334, 'nose'), (150, 530, 288, 426, 'tongue'), (640, 560, 640, 470, 'skin')]
    for n, (x, y, tx, ty, t) in enumerate(L):
        b += red(x, y, tx, ty) + (circ(x, y, 30, '#fff') + big(x, y + 12, str(n + 1), 34) if nums else lab(x, y, t, 32))
    return b
save('expl.0.0', facehand(False))
save('ws.ws-core.0', facehand(True))
b = room(470) + person(400, 560, 1.45, la=(-130, -185), ra=(75, -140))
b += ant(245, 282, .42) + ant(432, 487, .0) + ant(440, 455, .42) + ant(372, 540, .42) + lab(120, 300, 'arm') + lab(590, 440, 'leg') + lab(215, 560, 'toes') + red(535, 445, 480, 450) + red(265, 555, 325, 548) + red(165, 296, 198, 290)
save('expl.0.1', b)

b = plain() + tr(profile(False), 220, 20, 1) + f'<path class="o" d="M345,500 C360,430 398,350 390,230 C380,110 290,40 200,48 C130,52 88,96 74,160" fill="none" transform="translate(220 20)" style="stroke-width:14"/>'
b += '<path class="o" d="M340,200 C330,130 400,100 450,105 C540,105 590,160 580,230 C572,280 520,290 480,275 C430,290 340,270 340,200Z" fill="#f3b6bd"/>' + path('M370,190 q30,-40 60,0 t60,0 t60,0 M390,240 q30,-30 60,0 t60,-4', w=4)
b += tr(i_ear(0, 0, .8), 500, 370, 1, 0, -1)
NB = '#2f6fb3'
for p in ([(336, 246), (372, 236)], [(282, 360), (350, 300), (392, 272)], [(300, 424), (400, 380), (440, 282)], [(496, 330), (486, 282)], [(690, 470), (600, 470), (540, 420), (540, 282)]): b += line(p, 7, f'stroke="{NB}"') + dot(*p[0], 9, NB)
b += hand(700, 480, .75, -12)
b += lab(460, 60, 'brain', 32) + big(90, 110, 'The blue lines', 27) + big(90, 145, 'are nerves', 27) + lab(190, 250, 'eye') + lab(140, 352, 'nose') + lab(170, 440, 'tongue') + lab(640, 350, 'ear') + lab(700, 575, 'skin')
save('expl.1', b.replace('x="90" y="110"', 'x="125" y="110"').replace('x="90" y="145"', 'x="125" y="145"'))

SUN = lambda x, y, r=48: ''.join(tr(line([(0, -r - 10), (0, -r - 28)], 6, 'stroke="#e59a1c"'), x, y, 1, a) for a in range(0, 360, 30)) + circ(x, y, r, '#ffd24a')
kite = lambda x, y, s=1: tr(poly([(0, -60), (48, 0), (0, 64), (-48, 0)], RED) + line([(0, -60), (0, 64)], 3) + line([(-48, 0), (48, 0)], 3) + poly([(0, 64), (-14, 90), (14, 90)], RED), x, y, s)
b = f'<rect width="800" height="600" fill="{SKY}"/><rect y="490" width="800" height="110" fill="#a8cf86"/>' + SUN(110, 110) + kite(600, 160, 1.1) + red(185, 118, 538, 155, '#e59a1c', 8) + red(570, 215, 262, 290, '#e59a1c', 8) + person(215, 560, .95)
save('expl.2', b + lab(110, 215, 'Sun') + lab(700, 90, 'kite') + lab(390, 95, 'light') + lab(490, 300, 'light bounces off'))
b = plain() + tr(line([(0, -90), (0, -60)], 7) + '<path class="o" d="M-70,40 C-46,20 -52,-60 0,-62 C52,-60 46,20 70,40Z" fill="#e0b23c"/>' + circ(0, 54, 14, '#b98a22'), 150, 300, 1.2)
b += ''.join(path(f'M{x},{300 - h} Q{x + h * .5},300 {x},{300 + h}', w=6, col=NB) for x, h in ((270, 50), (330, 64), (390, 78), (450, 92))) + person(630, 560, 1.15, eyes='shut')
save('expl.2.0', b + red(510, 200, 575, 208) + lab(150, 440, 'bell') + lab(360, 440, 'sound') + lab(450, 200, 'ear'))

b = room(470) + table(210, 420, 260, 130) + plate(210, 414, 92) + peeled(210, 384, 1.1) + limb([(0, 300), (70, 330), (128, 372)], 30, MUM) + hand(140, 380, .5, 95)
b += path('M255,362 q34,-8 46,24 q-10,18 -34,10', ORG) + bits(26, 260, 345, 560, 258, 40, 7, 6) + person(600, 560, 1.15, eyes='shut')
save('expl.3', b + lab(210, 290, 'orange peel') + lab(350, 180, 'tiny bits in the air'))
b = plain() + tr(profile() + NOSE_IN + MOUTH_IN + CATCH, 250, 10, 1.05) + bits(9, 60, 410, 270, 385, 24, 5, 7) + bits(5, 300, 350, 352, 312, 9, 6, 7) + ''.join(circ(250 + 1.05 * a, 10 + 1.05 * c, 7, ORG) for a, c in ((112, 290), (148, 284), (184, 294)))
save('expl.3.0', b + lab(125, 200, 'smell catchers') + red(228, 210, 352, 284) + lab(120, 480, 'tiny bits') + red(120, 455, 120, 425))

b = room(470) + table(110, 400, 170, 120) + plate(110, 394, 62) + peeled(110, 368, .9) + bits(50, 110, 300, 290, 300, 90, 9, 6) + bits(16, 300, 290, 520, 290, 110, 10, 6) + bits(6, 540, 280, 760, 280, 110, 11, 6)
b += person(310, 560, .85, eyes='shut') + person(690, 560, .85, eyes='shut')
save('expl.4', b + lab(250, 90, 'close: many bits') + lab(630, 90, 'far: few bits'))
fan = tr(rect(-8, 60, 16, 150, '#8b97a5', 3) + el(0, 214, 60, 14, '#8b97a5') + circ(0, 0, 76, '#eef3f8') + ''.join(tr(el(0, -36, 19, 32, '#7fb2d9'), 0, 0, 1, a) for a in (0, 120, 240)) + circ(0, 0, 13, INK), 90, 300)
b = room(470) + fan + table(290, 420, 150, 110) + plate(290, 414, 56) + peeled(290, 388, .85) + bits(22, 300, 345, 610, 262, 24, 12, 6) + person(660, 560, .98, eyes='shut')
b += ''.join(line([(185, y), (250, y)], 5, f'stroke="{NB}"') for y in (250, 290, 330)) + red(330, 210, 540, 200, NB)
save('expl.4.0', b + lab(90, 170, 'fan') + lab(430, 165, 'moving air'))

MANG = lambda x, y, s=1: tr('<path class="o" d="M-44,10 C-50,-40 10,-62 40,-34 C64,-8 40,46 0,48 C-28,48 -42,34 -44,10Z" fill="#f4b731"/>' + line([(22, -44), (28, -60)], 5) + leaf(48, -64, .5, -15), x, y, s)
b = plain() + line([(400, 0), (400, 600)], 4) + rect(20, 150, 130, 400, '#c9955c', 2) + person(95, 560, .9) + table(310, 430, 130, 110) + MANG(310, 384, .85) + lab(200, 70, 'Is it sweet?', 32)
b += circ(600, 330, 150, SKIN) + f'<path class="o" d="M450,320 C440,130 760,130 750,320 C700,240 560,220 450,320Z" fill="{HAIR}"/>' + i_eye(545, 320, .5) + i_eye(655, 320, .5) + path('M600,335 q14,22 -6,28', w=4) + i_tongue(600, 410, 1.15) + poly([(584, 418), (618, 414), (622, 442), (588, 446)], '#f4b731')
save('expl.5', b + lab(600, 70, 'Yes, it is sweet!', 32) + lab(600, 540, 'mango on the tongue'))
b = plain() + el(400, 420, 250, 110, '#a9b3bd') + path('M250,370 Q380,320 520,350', w=5, col='#cfd7de') + tr(limb([(0, 30), (0, 420)], 46, SKIN) + hand(0, 0, 1.25), 470, 300, 1, 148)
save('expl.5.0', b + lab(150, 240, 'skin') + red(190, 245, 408, 268) + lab(400, 570, 'smooth stone', 32))

b = plain('#efe0c0') + el(690, 330, 74, 44, '#8a4f1d') + el(672, 316, 20, 9, '#c98a4a') + ''.join(dot(x, 380 + (k % 2) * 8, 4, ORG) for k, x in enumerate(range(30, 620, 18)))
save('expl.6', b + ant(110, 340, .95) + ant(310, 340, .95) + ant(520, 340, .95) + lab(680, 245, 'jaggery') + lab(290, 460, 'a trail of smell on the floor') + red(290, 432, 290, 398))
b = plain() + el(120, 380, 190, 120, '#3a2b2b') + circ(380, 320, 118, '#3a2b2b') + el(428, 300, 20, 26, '#e9e2d8') + dot(434, 300, 9) + limb([(420, 220), (510, 110), (640, 200)], 10, '#5b4440') + limb([(460, 250), (580, 180), (700, 290)], 10, '#5b4440')
b += path('M478,370 q40,10 30,44 q-30,2 -48,-20', '#5b4440') + bits(14, 560, 150, 780, 260, 60, 14, 7, '#8a4f1d')
save('expl.6.0', b + lab(300, 90, 'two feelers', 32) + red(395, 98, 492, 122) + red(330, 112, 556, 192) + lab(600, 450, 'tiny bits of jaggery') + red(660, 422, 715, 310) + lab(300, 540, "the ant's head") + red(330, 512, 370, 432))

def lane(y, orange_):
    b = line([(150, y - 30), (150, y + 50)], 8, 'stroke="#fff"') + person(110, y + 40, .58, eyes='shut')
    b += ''.join(el(210 + k * 60, y + 24 + (k % 2) * 14, 17, 8, '#bfa673') for k in range(6)) + table(660, y - 30, 150, 70) + plate(660, y - 36, 56)
    return b + (peeled(660, y - 58, .8) if orange_ else '')
b = plain(FLOOR) + line([(0, 300), (800, 300)], 4) + lane(220, False) + lane(520, True)
save('expl.7', b + lab(400, 60, 'Round 1: an empty plate') + lab(400, 355, 'Round 2: a peeled orange') + lab(340, 180, 'the same start line', 25) + red(215, 195, 162, 222) + lab(340, 480, 'the same start line', 25) + red(215, 495, 162, 522))

b = f'<rect width="800" height="600" fill="{SKY}"/><rect y="330" width="800" height="270" fill="#c9b79a"/>' + ''.join(tr(el(0, 0, 15, 34, '#a08a68') + el(0, 42, 11, 12, '#a08a68'), 470 + k * 62, 470 + (k % 2) * 46, .8, 80) for k in range(6)) + dog(230, 490, 1.15)
save('expl.8', b + bits(12, 450, 445, 770, 440, 14, 15, 5) + lab(620, 390, 'footsteps') + lab(555, 570, 'tiny bits that a person left', 27))
b = plain() + '<path class="o" d="M800,210 C660,170 420,140 250,260 C210,290 210,330 250,350 L800,470Z" fill="#7d9a4f"/><path class="o" d="M232,306 C330,300 430,300 560,330 L560,348 C430,330 330,330 236,330Z" fill="#f2b9b4"/>' + circ(390, 232, 22, '#f6d34a') + el(390, 232, 6, 17, INK) + dot(262, 276, 6)
b += path('M420,328 C320,320 250,316 150,318 M150,318 L96,290 M150,318 L96,346', w=9, col=RED) + bits(12, 30, 250, 170, 380, 50, 16, 7, '#8a6fc0') + el(474, 300, 30, 12, '#8a6fc0')
save('expl.8.1', b + lab(150, 440, 'forked tongue') + red(140, 412, 140, 345) + lab(560, 90, 'the special place for smells') + red(560, 118, 486, 284) + lab(110, 190, 'tiny bits'))

def mim(x, y, folded):
    b = line([(0, 220), (0, -130)], 8, 'stroke="#7a9a52"')
    for k in range(7):
        yy = 90 - k * 36
        for s in (-1, 1): b += tr(el(s * 42, 0, 42, 12, LEAF, 0) if not folded else el(s * 13, -26, 10, 36, '#4c8f3e', s * 14), 0, yy, 1, (-12 * s) if not folded else 0)
    return tr(b, x, y)
b = plain() + line([(400, 0), (400, 600)], 4) + mim(200, 320, False) + mim(560, 320, True) + tr(limb([(0, 40), (0, 190)], 46, SKIN) + limb([(0, 30), (0, -60)], 26, SKIN), 655, 290, 1, 35 - 90)
save('expl.9', b + lab(200, 70, 'before a touch', 32) + lab(600, 70, 'after a touch', 32))
b = f'<rect width="800" height="600" fill="{SKY}"/><rect y="450" width="800" height="150" fill="#9a6b42"/>' + limb([(620, 450), (620, 180)], 10, '#5d9a48') + ''.join(leaf(620 + s * 46, y, 1.1, s * -18) for s, y in ((-1, 220), (1, 250), (-1, 300), (1, 330), (-1, 375))) + circ(666, 400, 26, RED) + circ(600, 160, 22, RED)
b += path('M200,452 C196,360 190,300 250,270 C300,250 340,270 380,300', w=13, col=INK) + path('M200,452 C196,360 190,300 250,270 C300,250 340,270 380,300', w=7, col='#e2c04a') + bits(16, 560, 290, 400, 280, 50, 18, 6, '#8a6fc0') + dashed([(200, 440), (200, 200)], '#7b7468', 4)
save('expl.9.1', b + lab(160, 150, 'young dodder') + lab(620, 90, 'tomato plant') + lab(440, 410, 'smell of the tomato plant', 26) + red(440, 384, 465, 335))

b = room(470) + person(400, 590, 1.5, la=(-95, -180), ra=None, eyes='shut') + limb([(454, 246), (530, 330), (424, 216)], 26, SKIN) + limb([(454, 246), (500, 296)], 34, KID) + circ(422, 212, 19, SKIN) + limb([(416, 202), (403, 176)], 11, SKIN)
save('expl.10', b + lab(150, 120, 'eyes shut') + lab(665, 180, 'one finger on') + lab(665, 225, 'the nose'))
b = room(470) + rect(560, 250, 20, 290, WOOD, 3) + rect(560, 400, 140, 20, WOOD, 3) + rect(680, 400, 20, 140, WOOD, 3) + rect(560, 250, 16, 60, WOOD, 3) + person(400, 560, 1.25, la=(-120, -260), ra=(138, -236), legs=((6, 0), (62, -70)))
b += red(215, 160, 340, 190) + lab(190, 90, 'deep inside the ear:') + lab(190, 135, 'sense of balance')
save('expl.10.0', b)

b = f'<rect width="800" height="600" fill="{SKY}"/><path class="o" d="M-10,520 L520,520 L520,470 L810,470 L810,610 L-10,610Z" fill="#c9b79a"/>' + person(230, 522, 1.25, '#4d7fc0', la=(-80, -150), ra=(92, -175), bun=False, eyes='shut') + line([(345, 304), (515, 512)], 12) + line([(345, 304), (515, 512)], 7, 'stroke="#fff"')
save('expl.11', b + lab(520, 290, 'long white cane') + red(480, 312, 440, 395) + lab(650, 400, 'a step') + red(630, 424, 545, 462))
b = plain('#e6d3ad') + rect(70, 90, 660, 420, '#fffdf4', 10)
R = random.Random(3)
for r in range(4):
    for c in range(9):
        for u in range(3):
            for v in range(2):
                if R.random() < .55: b += f'<circle cx="{125 + c * 68 + v * 22}" cy="{140 + r * 96 + u * 22}" r="7.5" fill="#efe6cf" stroke="{INK}" stroke-width="2.5"/>'
b += tr(limb([(0, 60), (0, 260)], 60, SKIN) + limb([(0, 50), (0, -60)], 32, SKIN) + path('M-9,-66 Q0,-76 9,-66 L9,-50 L-9,-50Z', '#f0cdb4', 2), 470, 400, 1, -12)
save('expl.11.0', b + lab(210, 560, 'raised dots') + red(210, 534, 210, 440) + lab(660, 560, 'finger') + red(640, 534, 500, 440))
b = plain() + tr(profile() + NOSE_IN + MOUTH_IN + CATCH, 230, 10, 1.05) + dot(365, 418, 11, '#8a9a3c') + dot(390, 412, 11, '#8a9a3c')
b += path('M405,415 C456,420 470,380 462,345 C450,305 430,298 410,300', w=7, col='#fff') + path('M405,415 C456,420 470,380 462,345 C450,305 430,300 420,300', w=5, col=RED) + poly([(402, 300), (424, 290), (424, 312)], RED)
save('expl.12', b + lab(120, 440, 'food') + red(160, 438, 350, 422) + lab(125, 220, 'smell catchers') + red(228, 230, 342, 286) + lab(690, 560, 'the way up') + red(640, 535, 478, 396))

b = room(470) + table(190, 420, 240, 130) + plate(190, 414, 92) + ''.join(el(190 + a, 398 - c, 24, 13, '#f4cf52') for a, c in ((-44, 0), (0, 0), (44, 0), (-22, 16), (22, 16), (0, 32))) + bits(22, 200, 340, 545, 258, 30, 20, 6, '#f4cf52') + person(590, 560, 1.15, eyes='shut')
save('term.2', b + lab(330, 190, 'tiny bits in the air'))

# ------------------------------------------------ steps
kid, mum = (lambda x, y, s=.95, **k: person(x, y, s, **k)), (lambda x, y, s=1.12, **k: person(x, y, s, MUM, long=True, **k))
start = lambda x: line([(x, 480), (x - 30, 580)], 10, 'stroke="#fff"')
tab = lambda x=660, y=420: table(x, y, 170, 120) + plate(x, y - 6, 62)
LN = room(440) + start(150)
save('flow.e1', LN + tab() + orange(660, 384) + kid(130, 560, eyes='cover') + lab(400, 110, 'How many steps', 36) + lab(400, 165, 'before you smell it?', 36))
save('setup.e1.0', LN + tab() + orange(660, 384) + ''.join(el(200 + k * 62, 530 + (k % 2) * 18, 20, 9, '#bfa673') + big(200 + k * 62, 500, str(k + 1), 28) for k in range(6)) + lab(170, 410, 'start line') + red(160, 432, 148, 476))
save('setup.e1.1', LN + tab() + orange(660, 384) + kid(150, 560, ra=(20, -268), mouth='flat') + big(250, 190, '?', 90, RED))
save('setup.e1.2', LN + tab() + orange(660, 384) + mum(480, 560, ra=(104, -168)) + line([(595, 372), (622, 402)], 8, 'stroke="#8b97a5"') + el(626, 406, 12, 8, '#c5ced8', 40) + kid(150, 560) + lab(640, 290, 'tap, tap'))
screen = rect(570, 270, 180, 150, '#8d6cc4', 6) + big(660, 365, '?', 70, '#fff')
save('setup.e1.3', LN + table(660, 420, 170, 120) + screen + kid(310, 560, eyes='cover', legs=((-30, 0), (34, 0))) + mum(475, 560) + lab(200, 120, 'one small step,') + lab(200, 165, 'then three sniffs') + ''.join(el(200 + k * 50, 575 + (k % 2) * 10, 16, 7, '#bfa673') for k in range(2)))
save('setup.e1.4', room(440) + start(130) + sitting(150, 560, 1, eyes='cover') + rect(390, 110, 400, 450, '#fdf6df', 2) + rect(378, 100, 16, 470, '#a9743f', 2) + mum(590, 545, .95, la=(-36, -165), ra=(48, -165)) + orange(590, 388, 24) + table(590, 455, 300, 95) + plate(590, 450, 74) + lab(700, 150, 'kitchen') + lab(190, 150, 'start line'))
save('setup.e1.5', LN + tab() + peeled(660, 392, .9) + mum(330, 560, eyes='cover', legs=((-30, 0), (34, 0))) + kid(200, 570, .85, la=(-58, -210)) + lab(200, 130, '1, 2, 3 …', 34))
save('setup.e1.6', room(440) + table(400, 400, 420, 140) + plate(430, 394, 130) + path('M330,386 Q350,350 392,366 Q400,388 372,392Z', ORG) + ''.join(path(f'M{x},384 q20,-36 44,0 Z', '#ffb655') for x in (420, 470, 510)) + person(190, 560, 1.15, ra=(128, -165)) + lab(350, 300, 'peel') + lab(540, 300, 'pieces to eat'))
b = plain('#efe0c0') + rect(170, 40, 420, 520, '#fffdf4', 8)
for k, (n, t) in enumerate((('eye', 'seeing'), ('ear', 'hearing'), ('nose', 'smelling'), ('tongue', 'tasting'), ('hand', 'touching'))):
    y = 100 + k * 98
    b += icon(n, 235, y, 40, .6) + big(300, y + 10, t, 32, INK, 'start') + rect(500, y - 26, 52, 52, '#fff', 6)
pencil = lambda x, y, r: tr(rect(0, -11, 120, 22, '#f0c23c', 3) + poly([(0, -11), (0, 11), (-26, 0)], '#f3d9b1') + dot(-22, 0, 4), x, y, 1, r)
save('setup.e1.7', b + pencil(620, 470, 30))
save('ws.ws-core.3', plain(FLOOR) + line([(130, 200), (130, 500)], 10, 'stroke="#fff"') + table(680, 320, 170, 120) + plate(680, 314, 62) + peeled(680, 290, .9) + ''.join(el(190 + k * 66, 400 + (k % 2) * 20, 20, 9, '#bfa673') for k in range(6)) + lab(130, 160, 'start line') + lab(680, 220, 'orange'))

save('setup.a1.1', room(440) + mum(250, 560, 1.2, ra=(70, -280), mouth='o') + person(560, 560, 1.1, la=(-95, -270)) + lab(300, 90, 'Touch the part that …', 32))
b = room(450, '#3b3d5c', '#4a4564') + rect(560, 70, 190, 190, '#ffe88a', 8) + el(655, 165, 84, 84, '#fff6cf') + sitting(310, 540, 1.05, MUM, ra=(110, -90)) + torch(455, 425, .8, -38)
b += poly([(486, 388), (502, 408), (750, 260), (560, 90)], '#ffe88a').replace('class="o"', 'opacity=".45"') + sitting(110, 560, .9)
save('setup.a2.2', b + lab(655, 300, 'light on the wall', 26))
save('setup.a3.0', room(450) + person(250, 560, 1.15, la=(-22, -180), ra=(34, -180), eyes='cover') + el(257, 352, 46, 32, '#8f5c2c') + ''.join(line([(225 + k * 16, 330), (222 + k * 18, 374)], 2.5) for k in range(5)) + person(560, 560, 1.2, MUM, long=True, la=(-84, -170)) + circ(458, 344, 26, '#fff') + lab(210, 90, 'coconut scrubber') + lab(540, 90, 'next: a cotton ball'))
comb = lambda x, y: rect(x - 50, y - 14, 100, 14, '#56617a', 3) + ''.join(line([(x - 46 + k * 10, y), (x - 46 + k * 10, y + 22)], 4) for k in range(10))
b = plain('#cfe0c8') + el(200, 250, 170, 140, '#fffdf4') + el(600, 250, 170, 140, '#fffdf4') + lab(200, 70, 'rough', 36) + lab(600, 70, 'smooth', 36)
b += el(140, 500, 44, 32, '#8f5c2c') + line([(115, 480), (122, 520)], 2.5) + line([(140, 470), (140, 530)], 2.5) + line([(165, 480), (160, 520)], 2.5) + line([(225, 530), (290, 475)], 9, 'stroke="#8b97a5"') + el(298, 468, 20, 13, '#c5ced8', -40) + circ(375, 500, 32, '#fff') + comb(480, 495) + path('M560,470 Q600,560 690,500 Q700,490 690,482 Q620,510 580,462Z', '#f4cf52')
save('setup.a3.1', b + lab(400, 410, 'Where does each one go?', 30))
box = lambda x, y, f='#dfe6ee', s=1: tr(rect(-36, -60, 72, 70, f, 8) + rect(-40, -78, 80, 20, '#aab4c4', 5), x, y, s)
b = plain('#cfe0c8')
for x, t, f in ((140, 'rice', '#fffdf4'), (400, 'salt', '#ffffff'), (660, 'rajma', '#9b2f2a')):
    b += f'<path class="o" d="M{x - 80},140 L{x + 80},140 Q{x + 64},226 {x},228 Q{x - 64},226 {x - 80},140Z" fill="#c5ced8"/>' + el(x, 140, 80, 20, f) + (''.join(el(x + a, 138 + c, 13, 8, '#9b2f2a') for a, c in ((-40, 0), (-14, -6), (14, 5), (40, -2))) if t == 'rajma' else ''.join(dot(x + a, 134 + (a % 3) * 5, 2.5 if t == 'rice' else 1.5) for a in range(-60, 62, 8)))
    b += lab(x, 90, t, 32) + red(x - 20, 245, x - 48, 330) + red(x + 20, 245, x + 48, 330) + box(x - 50, 430) + box(x + 50, 430)
save('setup.a4.0', b + lab(400, 520, 'two boxes from each bowl, then close them', 29))
b = room(440) + person(330, 560, 1.15, la=(-84, -290), ra=(84, -290)) + box(222, 240, s=.75) + box(438, 240, s=.75) + ''.join(box(530 + k * 78, 560, s=.85) for k in range(4)).replace('x="0"', 'x="0"')
save('setup.a4.1', b + lab(330, 90, 'shake and listen', 32))
b = plain('#cfe0c8')
for x in (260, 540): b += rect(x - 100, 230, 200, 190, '#dfe6ee', 14) + el(x, 236, 100, 30, '#56617a') + tr(rect(-90, -16, 180, 32, '#aab4c4', 8), x, 480, 1, -6)
save('setup.a4.2', b + lab(400, 130, 'Is the same thing in both?', 34) + lab(400, 560, 'lids off', 28))

card = lambda x, y, f, s=1, r=0: tr(rect(-50, -66, 100, 132, '#fffdf4', 8) + f, x, y, s, r)
save('setup.g1.2', room(440) + person(180, 560, 1, ra=(92, -240)) + card(290, 300, big(0, 20, '?', 60), .9) + person(530, 545, 1.2, MUM, la=(-110, -260), ra=(110, -260), legs=((-6, 0), (60, -66))) + ''.join(card(390 + k * 92, 560, tr(icon(n, 0, 0, 40, .55), 0, 0), .5) for k, n in enumerate(('eye', 'ear', 'nose', 'tongue', 'hand'))) + lab(250, 90, 'You are the caller now', 30))
b = plain('#efe0c0') + rect(210, 40, 360, 520, '#fffdf4', 8)
for k in range(6): b += big(250, 110 + k * 80, f'Sound {k + 1}', 32, INK, 'start') + rect(470, 76 + k * 80, 50, 50, '#fff', 6)
save('setup.g2.2', b + pencil(620, 440, 30))


def book(l, lc, r, rc):
    b = plain('#efe0c0') + poly([(60, 90), (400, 120), (400, 530), (60, 500)], '#fffdf4') + poly([(740, 90), (400, 120), (400, 530), (740, 500)], '#fffdf4')
    return b + big(230, 165, l, 36) + big(570, 165, r, 36) + lc + rc
ruled = lambda x, y: line([(x - 110, y), (x + 110, y)], 3)
tape = lambda x, y, r=0: tr('<rect x="-36" y="-12" width="72" height="24" fill="#f6d77a" opacity=".85"/>', x, y, 1, r)
bell = tr('<path class="o" d="M-60,40 C-40,20 -46,-56 0,-58 C46,-56 40,20 60,40Z" fill="#e0b23c"/>' + circ(0, 52, 12, '#b98a22'), 230, 300)
lf = leaf(570, 300, 1.7, -20) + tape(570, 300, 70) + big(570, 450, 'curry leaf', 30) + ruled(570, 462)
save('setup.p1.2', book('Ears', bell + big(230, 450, 'tring!', 30) + ruled(230, 462), 'Nose', lf))
LEM = el(230, 300, 78, 56, '#f6dc4a') + poly([(305, 288), (328, 300), (305, 314)], '#f6dc4a')
save('setup.p1.3', book('Tongue', LEM + big(230, 450, 'lemon: sour', 30) + ruled(230, 462), 'Skin', ruled(570, 462)))
CL = rect(500, 240, 140, 130, '#7fb2d9', 2) + ''.join(line([(500, y), (640, y)], 3, 'stroke="#fff"') for y in (270, 305, 340)) + tape(500, 245, -45) + tape(640, 245, 45)
save('setup.p1.4', book('Tongue', LEM + big(230, 450, 'lemon: sour', 30) + ruled(230, 462), 'Skin', CL + big(570, 450, 'soft cloth', 30) + ruled(570, 462)))

door = rect(590, 130, 150, 350, '#b9824a', 4) + circ(612, 310, 8, '#f0c23c')
nb = chair(190, 540) + sitting(190, 480, 1, '#8f4fa0', la=(-30, -70), ra=(30, -70), hair='#b9b4bd') + rect(140, 370, 100, 54, '#fff', 4) + line([(190, 370), (190, 424)], 3)
ring = limb([(430, 330), (516, 292)], 20, SKIN) + rect(520, 262, 44, 60, '#fff', 6) + circ(542, 292, 12, RED) + lab(510, 210, 'doorbell')
save('flow.c1', room(480) + door + nb + ring + big(330, 190, '?', 100, RED))
b = plain('#efe0c0') + tr(path('M110,140 q40,-50 80,0 t80,0 t-60,60 t-100,-20', w=7, col='#8a6a3a'), 0, -25) + path('M330,110 C420,60 440,220 540,130 L556,160 C450,260 400,110 342,150Z', '#e98aa8') + torch(670, 150, 1.3, -10) + rect(110, 330, 230, 170, '#fffdf4', 4) + ''.join(tr(rect(0, -9, 100, 18, c, 3) + poly([(0, -9), (0, 9), (-20, 0)], c), 460 + k * 50, 430, 1, -50) for k, c in enumerate((RED, LEAF, NB)))
save('setup.c1.1', b + lab(190, 260, 'string') + lab(440, 260, 'ribbon') + lab(670, 260, 'torch') + lab(225, 545, 'paper') + lab(540, 545, 'crayons'))
save('setup.c1.2', room(480) + door + chair(190, 540) + sitting(190, 480, 1, MUM, la=(-54, -222), ra=(54, -222)) + person(520, 540, .95) + lab(190, 120, 'playing the neighbour', 26) + lab(560, 90, 'you, at the door', 26))
save('setup.c1.3', plain('#efe0c0') + rect(150, 70, 470, 420, '#fffdf4', 6) + big(385, 130, 'My doorbell', 34) + rect(200, 190, 90, 190, '#e9d3ae', 3) + rect(440, 300, 110, 80, '#d9cbee', 8) + line([(300, 280), (430, 330)], 4) + big(366, 285, '?', 50, RED) + big(245, 420, 'door', 28) + big(495, 420, 'chair', 28) + pencil(600, 400, 35) + lab(385, 545, 'What will you change?', 32))

b = plain() + dosa(400, 300, 1.05)
for t, x, y, tx, ty in (('eyes', 130, 110, 300, 262), ('ears', 400, 90, 400, 225), ('nose', 670, 110, 500, 262), ('tongue', 190, 510, 330, 335), ('skin', 610, 510, 470, 335)): b += line([(x, y + (38 if y < 300 else -38)), (tx, ty)], 3) + rect(x - 95, y - 38, 190, 76, '#fff', 8) + big(x, y - 50 if y < 300 else y + 68, t, 28)
save('ws.ws-stretch.7', b)

# ---------- story: down the stairs, a hand on the rail and a hand on Ammu's shoulder
def noseline(x, y): return ''.join(f'<path d="M{x + k * 30},{y} q-22,-30 0,-60 t0,-60" fill="none" stroke="#e0a03a" stroke-width="6" stroke-linecap="round"/>' for k in range(3))
b = plain('#ecd9b4') + rect(560, 60, 190, 210, '#cfe8f5', 4) + '<clipPath id="win"><rect x="562" y="62" width="186" height="206"/></clipPath><g clip-path="url(#win)">' + limb([(690, 280), (676, 200), (690, 130)], 12, '#8a5a35') + ''.join(tr('<path class="o" d="M0,0 Q50,-46 104,10 Q56,-14 0,0Z" fill="#5fae4a"/>', 690, 130, sy, 0, sx) for sx, sy in ((1, 1), (-1, 1), (.8, 2.2), (-.8, 2.2), (.9, -.9), (-.9, -.9))) + '</g>' + line([(655, 60), (655, 270)], 5) + line([(560, 165), (750, 165)], 5)
b += ''.join(f'<rect class="o" x="{-10 + 110 * k}" y="{330 + 50 * k}" width="{830 - 110 * k}" height="320" fill="{c}"/>' for k, c in enumerate(('#b9a27c', '#c4ad87', '#b9a27c', '#c4ad87', '#b9a27c', '#c4ad87')))
b += ''.join(limb([(x, 250 + (x - 200) * .4545), (x, 330 + 50 * int((x + 10) // 110))], 8, '#8a5a35') for x in (45, 155, 265, 375, 485, 595, 705)) + limb([(-20, 150), (820, 532)], 16, '#8a5a35')
ammu = person(420, 480, .72, '#d9799a', la=(-52, -130), ra=(54, -130), bun=True)
sari = '<path class="o" d="M-42,-240 Q0,-256 42,-240 L54,-16 L-54,-16Z" fill="#f2e3b3"/><path class="o" d="M42,-240 L-46,-130 L-50,-70 L-20,-96 L46,-196Z" fill="#f7ecc8"/><path d="M40,-234 L-46,-122" stroke="#c8402f" stroke-width="7"/>' + rect(-54, -28, 108, 14, '#c8402f', 2)
glasses = ''.join(f'<circle cx="{x}" cy="-296" r="14" fill="none" stroke="{INK}" stroke-width="4"/>' for x in (-17, 17)) + line([(-4, -297), (4, -297)], 4)
granny = person(262, 430, .98, '#c8402f', la=(-68, -182), ra=(122, -130), long=True, bun=True, hair='#c5c5cc').replace('L52,-50 L-52,-50 Z" fill="#c8402f"/>', 'L52,-50 L-52,-50 Z" fill="#c8402f"/>' + sari + rect(-11, -262, 22, 24, SKIN, 4))
granny = granny[:-4] + glasses + '</g>'
save('story.2', b + ammu + granny + noseline(640, 470) + bits(16, 720, 540, 560, 330, 30))

# ---------- game cards (saved as jpg in app/content/media/cards)
import math
save('card.g1-1-15', path('M352,128 C450,82 610,170 618,326 C622,452 510,534 400,510 C330,494 296,462 256,438 C218,414 186,398 190,368 C194,346 214,330 218,292 C226,206 276,150 352,128Z', '#f6b02e') + '<path d="M420,120 C540,130 606,220 608,326 C610,400 570,460 520,486 C560,380 540,210 420,120Z" fill="#e5653a" opacity=".75"/>' + path('M262,250 C274,212 296,188 326,174', 'none', 15, '#fde6a0')
     + line([(352, 130), (340, 74)], 13, 'stroke="#6b4a2a"') + tr(f'<path class="o" d="M0,0 C50,-60 170,-60 230,-10 C160,40 60,40 0,0Z" fill="{LEAF}"/>' + line([(0, 0), (190, -12)], 4), 346, 92, 1, -4))
def kh(t): return 98 * math.sin(math.pi * t) ** .75  # half as tall as the karela at t, 0 to 1 from tip to tip
def kx(t): return 70 + 640 * t
N = 120
top = [(kx(k / N), 300 + 40 * math.sin(math.pi * k / N) - kh(k / N) - 9 * abs(math.sin(k / N * math.pi * 17)) * (0 < k < N)) for k in range(N + 1)]
bot = [(kx(k / N), 300 + 40 * math.sin(math.pi * k / N) + kh(k / N) + 9 * abs(math.sin(k / N * math.pi * 17)) * (0 < k < N)) for k in range(N, -1, -1)]
b = poly([(round(a, 1), round(c, 1)) for a, c in top + bot], '#5f9f38')
for j, q in enumerate((-.68, -.3, .1, .5, .82)):
    for k in range(3, 32):
        t = k / 34 + (j % 2) / 68
        b += f'<ellipse cx="{kx(t):.0f}" cy="{300 + 40 * math.sin(math.pi * t) + q * kh(t):.0f}" rx="{5 + kh(t) * .055:.1f}" ry="{2 + kh(t) * .1:.1f}" fill="{"#86c552" if j % 2 else "#78b748"}" stroke="#37682a" stroke-width="2.5"/>'
save('card.g1-1-13', path('M706,300 C730,290 744,262 738,232', 'none', 16) + path('M706,300 C730,290 744,262 738,232', 'none', 9, '#5f9f38') + b)

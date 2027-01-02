"""Pictures for sci.body.heart-blood-breath.L3: python3 app/build/drawings_py/rw_heart_l3.py <out dir> writes <key>.svg"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK, el, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed, thin, tube, wl, clock
from l5_two_strands import big
BR, DK, WALL, SKIN, SK2, HAIR, LUNG = '#e2382e', '#8f2740', '#e0897c', '#b97a4e', '#8a5734', '#2b2440', '#f2a7b5'
OX, CO, CR, BL = '#2f7fc4', '#77767f', '#fff8e6', '#5b8fd6'
out = {}
def put(k, b, bg=CR): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def arr(x1, y1, x2, y2, col=INK, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = [(x2, y2), (bx - h * .6 * math.sin(a), by + h * .6 * math.cos(a)), (bx + h * .6 * math.sin(a), by - h * .6 * math.cos(a))]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def lab(x, y, s, x2, y2, a='middle', size=26, dx=0, dy=0): return thin(x + dx, y + dy, x2, y2) + big(x, y, s, size, a=a)
def heart(x, y, s=1, sq=0, rooms=True):
    k = .86 if sq else 1
    b = path('M-130,-55 C-150,-130 -45,-150 0,-108 C45,-150 150,-130 138,-45 C130,45 80,130 35,165 C-40,135 -120,50 -130,-55Z', WALL)
    if rooms:
        c = .58 if sq else .86
        b += el(-66, -76, 46, 27, DK) + el(68, -76, 42, 25, BR)
        b += g(path('M-52,-60 C-10,-70 30,-60 45,-40 C40,20 30,80 20,110 C-10,85 -50,20 -52,-60Z', DK), -62, 20, c)
        b += g(path('M-38,-62 C-10,-70 25,-68 36,-50 C34,0 10,60 -16,92 C-32,50 -40,0 -38,-62Z', BR), 66, 26, c)
    else: b += path('M-95,-70 C-85,-100 -60,-105 -45,-95', 'none', 8, '#f6c3ba')
    return g(b, x, y, s * k)
def lungs(x, y, s=1, sy=1):
    p = 'M-22,-90 C-60,-130 -118,-40 -122,70 C-120,110 -60,100 -24,78Z'
    one = path(p, LUNG)
    return f'<g transform="translate({x} {y}) scale({s} {s*sy})">' + one + f'<g transform="scale(-1 1)">{one}</g></g>'
def torso(x, y, s=1, head=True, skin=SKIN, hair=HAIR, body='#fbe3c8'):
    b = path('M-40,-130 L40,-130 L44,-96 C130,-90 180,-60 190,10 L190,330 L-190,330 L-190,10 C-180,-60 -130,-90 -44,-96Z', body)
    if head: b += circ(0, -210, 86, skin) + path('M-88,-215 C-90,-310 90,-310 88,-215 C50,-262 -40,-262 -88,-215Z', hair) + dot(-30, -205, 7) + dot(30, -205, 7) + path('M-24,-168 Q0,-150 24,-168', 'none', 5)
    return g(b, x, y, s)
def head(x, y, r, skin=SKIN, hair=HAIR, closed=False, side=0):
    b = circ(0, 0, 50, skin) + path('M-52,-2 C-54,-62 54,-62 52,-2 C30,-30 -25,-30 -52,-2Z', hair)
    b += ''.join(path(f'M{e-8},6 Q{e},13 {e+8},6', 'none', 4) for e in (-18, 18)) if closed else dot(-18 + side, 6, 5) + dot(18 + side, 6, 5)
    return g(b + path(f'M{-12+side},26 Q{side},35 {12+side},26', 'none', 4), x, y, r / 50)
def sitkid(x, y, s=1, arms='wrist', shirt='#f29a3b', closed=False):
    b = tube('M-20,90 L-100,120 L10,135', 34, '#4a5a9a') + tube('M20,90 L100,120 L-10,135', 34, '#4a5a9a')
    b += path('M-50,-20 C-52,-50 52,-50 50,-20 L54,100 L-54,100Z', shirt) + rect(-14, -62, 28, 26, SKIN, 6) + head(0, -100, 52, closed=closed)
    if arms == 'wrist': b += tube('M-48,-15 L-80,40 L30,50', 20, SKIN) + tube('M48,-15 L92,25 L40,22', 20, SKIN) + tube('M40,18 L12,40', 9, SKIN) + tube('M44,26 L20,46', 9, SKIN)
    else: b += tube('M-48,-15 L-84,50 L-70,95', 20, SKIN) + tube('M48,-15 L82,40 L12,55', 20, SKIN) + el(0, 55, 24, 15, SKIN)
    return g(b, x, y, s)
def clk(x, y, r, a=180, lab_=''):
    d = math.radians(a); e = f'M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if a>180 else 0} 1 {x+r*math.sin(d):.1f},{y-r*math.cos(d):.1f}Z' if a < 360 else ''
    b = circ(x, y, r, '#fff') + (path(e, '#ffe08a', 2) if e else '')
    b += ''.join(thin(x + r * .84 * math.sin(t), y - r * .84 * math.cos(t), x + r * .96 * math.sin(t), y - r * .96 * math.cos(t)) for t in [k * math.pi / 6 for k in range(12)])
    return b + thin(x, y, x, y - r * .75, '#d8352b', 5) + dot(x, y, 6) + big(x, y + r + 38, lab_, 27)
def wrist(x, y, s=1):
    a = rect(-260, -62, 330, 120, SKIN, 30) + rect(20, -76, 190, 146, SKIN, 50)
    a += ''.join(rect(180, yy, L, 32, SKIN, 16) for yy, L in ((-72, 120), (-38, 140), (-4, 130), (30, 100)))
    a += g(rect(0, -20, 130, 40, SKIN, 20), 70, -66, 1, -28) + path('M90,-30 Q130,0 120,50', 'none', 3) + path('M20,-50 Q34,0 20,46', 'none', 3)
    h = rect(-130, -250, 110, 130, '#5b8fd6', 14) + rect(-126, -170, 104, 90, SK2, 30)
    h += g(rect(-16, 0, 32, 110, SK2, 16), -76, -105, 1, -32) + g(rect(-16, 0, 32, 112, SK2, 16), -44, -112, 1, -32) + g(rect(-13, 0, 26, 56, SK2, 13), -118, -100, 1, 14)
    return g(a + h, x, y, s)
def bottle(x, y, pull=0, full=False):
    t = 52 + pull
    b = path('M-34,-190 L34,-190 L34,-140 C100,-110 110,-90 110,-50 L110,150 L-110,150 L-110,-50 C-110,-90 -100,-110 -34,-140Z', '#e3f3fb')
    b += path('M-24,-188 L24,-188 L20,-110 C34,-70 30,-20 8,-8 L-6,-10 C-26,-30 -34,-70 -20,-110Z', '#f27fa6')
    b += rect(-44, -206, 88, 20, '#f27fa6', 8) + rect(-40, -182, 80, 12, '#d8352b', 5)
    return g(b + path(f'M-112,148 L112,148 Q60,{150+pull} 14,{156+pull} L-14,{156+pull} Q-60,{150+pull} -112,148Z', BL) + circ(0, 172 + pull, 15, BL) + path(f'M-6,{185+pull} L-12,{206+pull} L12,{206+pull} L6,{185+pull}', BL), x, y)
def coin(x, y, r=26): return circ(x, y, r, '#f2c14e') + circ(x, y, r * .7, '#f6d57a')
def rbc(x, y, s=1, f=BR): return g(el(0, 0, 30, 24, f) + el(0, 0, 13, 9, '#b0251d' if f == BR else '#6b1a2e'), x, y, s)
def wbc(x, y, s=1): return g(circ(0, 0, 44, '#fdfbff') + el(-8, -4, 20, 24, '#9a7bd0') + el(12, 6, 15, 17, '#9a7bd0'), x, y, s)
def plt(x, y, s=1): return g(el(0, 0, 13, 8, '#d9a7c7', 20), x, y, s)
def tag(x, y, s, col, r=27): return circ(x, y, r, '#fff').replace('fill="#fff"', f'fill="{col}"') + big(x, y + 8, s, 22, '#fff')
# cards
b = big(210, 50, 'soft: it fills', 32) + big(600, 50, 'it squeezes', 32)
b += tube('M20,250 L130,250', 30, DK) + tube('M400,250 L290,250', 30, BR) + heart(210, 320, 1.0) + arr(18, 250, 76, 250, '#fff', 6) + arr(402, 250, 344, 250, '#fff', 6)
b += tube('M565,230 L565,110', 30, DK) + tube('M640,230 L640,110', 30, BR) + heart(602, 325, 1.05, 1) + arr(565, 215, 565, 120, '#fff', 6) + arr(640, 215, 640, 120, '#fff', 6)
b += arr(428, 330, 482, 330) + arr(778, 330, 724, 330) + big(210, 545, 'blood flows in', 28) + big(600, 545, 'blood is pushed out', 28)
put('expl.0.0', b)
def chest(k, t):
    b = torso(400, 330, .95) + lungs(400, 372, 1.0) + g(heart(0, 0, .62, rooms=False), 418, 372, 1, -8)
    return b + t
put('expl.0.1', chest(0, big(118, 250, "child's", 28) + big(118, 284, 'right side', 28) + big(690, 250, "child's", 28) + big(690, 284, 'left side', 28) + big(704, 400, 'heart', 30) + thin(660, 392, 500, 372) + big(96, 470, 'lung', 30) + thin(128, 460, 300, 430) + big(704, 520, 'lower tip', 28) + thin(640, 512, 452, 474)))
put('hook', chest(1, tube('M600,560 L640,500 L520,452', 44, SKIN) + el(478, 430, 66, 34, SKIN, 14) + ''.join(tube(f'M450,{y} L400,{y-14}', 13, SKIN) for y in (412, 430, 448)) + big(150, 200, 'Can you feel it?', 30)))
cells = ''.join(circ(x, y, 33, '#fbe3a6') + dot(x, y, 10, '#c9963a') for x, y in ((330, 270), (400, 270), (470, 270), (330, 400), (400, 400), (470, 400)))
net = ''.join(tube(d, 9, '#c02f35') for d in ('M210,300 C290,180 510,180 590,300', 'M210,320 C300,225 500,225 590,320', 'M210,335 L590,335', 'M210,350 C300,445 500,445 590,350', 'M210,370 C290,490 510,490 590,370'))
b = cells + net + tube('M20,335 L170,335 L214,335', 78, BR) + tube('M588,335 L630,335 L780,335', 66, DK) + arr(40, 335, 170, 335, '#fff') + arr(630, 335, 760, 335, '#fff')
b += big(112, 262, 'artery', 30) + big(112, 420, 'from the heart', 26) + big(690, 262, 'vein', 30) + big(690, 420, 'back to the heart', 26)
b += big(400, 130, 'capillaries', 30) + thin(400, 142, 400, 200) + big(400, 560, 'cells of your body', 28) + thin(400, 530, 400, 436)
put('expl.1.0', b)
import random
random.seed(4); pts = []
for _ in range(6000):
    x, y = random.uniform(150, 650), random.uniform(55, 545)
    if (x - 400) ** 2 + (y - 300) ** 2 < 232 ** 2 and all((x - a) ** 2 + (y - c) ** 2 > 42 ** 2 for a, c in pts) and (x - 470) ** 2 + (y - 220) ** 2 > 74 ** 2: pts.append((x, y))
b = circ(400, 300, 268, '#f8eab8') + ''.join(plt(x, y, .9) if k in (5, 30, 52, 60) else rbc(x, y, .72) for k, (x, y) in enumerate(pts)) + wbc(470, 220, .98)
put('expl.2.0', b)
def row(y, pic, n, j): return pic + big(230, y - 6, n, 32, a='start') + big(230, y + 32, j, 27, a='start')
put('expl.2.1', row(90, rbc(120, 90, 1.6), 'red blood cell', 'carries oxygen') + row(230, wbc(120, 230, 1.25), 'white blood cell', 'fights germs') + row(370, plt(90, 355, 1.5) + plt(135, 385, 1.5) + plt(140, 345, 1.3), 'platelets', 'stick together and close a cut') + row(510, rect(70, 455, 100, 110, '#f8e08a', 14), 'plasma', 'watery; carries food and waste'))
def cellpic():
    b = el(400, 300, 175, 185, '#fbe3a6') + big(400, 290, 'one cell', 32) + big(400, 326, '(far too small to see)', 23)
    b += poly([(75, 150), (115, 128), (155, 150), (155, 194), (115, 216), (75, 194)], '#f6c744') + big(115, 258, 'sugar from food', 26) + arr(170, 180, 270, 220) + circ(100, 400, 24, OX) + circ(136, 400, 24, OX) + big(118, 464, 'oxygen', 28) + arr(172, 395, 262, 360)
    b += poly([(690, 70), (652, 130), (684, 130), (660, 185), (726, 114), (692, 114), (718, 70)], '#ffd84a') + big(690, 226, 'energy', 30) + arr(545, 190, 640, 140)
    b += circ(690, 310, 24, OX) + circ(664, 292, 13, '#fff') + circ(716, 292, 13, '#fff') + big(690, 372, 'water', 28) + arr(580, 305, 650, 310) + circ(656, 462, 20, OX) + circ(724, 462, 20, OX) + circ(690, 462, 21, INK) + big(672, 526, 'carbon dioxide', 28) + arr(545, 410, 628, 452)
    return b
put('expl.3.0', cellpic()); put('term.18', cellpic())
def breath(inn):
    b = torso(400, 300, 1.02, head=False) + g(circ(0, 0, 74, SKIN) + path('M-76,-4 C-80,-94 80,-94 76,-4 C40,-46 -30,-46 -76,-4Z', HAIR) + dot(-26, 6, 6) + dot(26, 6, 6) + path('M-6,18 Q0,26 6,18', 'none', 4), 400, 105)
    b += rect(386, 180, 28, 130, '#cfe0ee', 8) + tube('M400,300 L350,345', 15, '#cfe0ee') + tube('M400,300 L450,345', 15, '#cfe0ee')
    b = b.replace('<!--', '') + (lungs(400, 400, 1.18, 1.0) if inn else lungs(400, 372, .98, .82))
    b += tube('M400,300 L352,345', 13, '#cfe0ee') + tube('M400,300 L448,345', 13, '#cfe0ee')
    d = 'M222,530 Q400,505 578,530' if inn else 'M222,530 Q400,385 578,530'
    b += path(d, 'none', 20) + path(d, 'none', 13, '#c9463a')
    b += (arr(520, 60, 420, 128, OX) if inn else arr(420, 128, 520, 60, CO)) + big(620, 62, 'air comes in' if inn else 'air goes out', 29)
    b += big(104, 340, 'lungs', 30) + thin(146, 334, 300 if inn else 312, 380) + big(104, 220, 'windpipe', 30) + thin(170, 214, 384, 232)
    b += big(104, 470, 'diaphragm', 28) + big(104, 502, 'moves down' if inn else 'moves up', 25) + thin(182, 480, 238, 522) + (arr(690, 440, 690, 530) if inn else arr(690, 530, 690, 440))
    return b
put('expl.4.0', breath(True)); put('expl.4.1', breath(False))
def branch(x, y, a, L, w, n):
    x2, y2 = x + L * math.sin(a), y + L * math.cos(a)
    if n == 0: return ''.join(circ(x + 15 * math.cos(t) , y + 13 + 15 * math.sin(t), 13, LUNG) for t in (0, 1.26, 2.5, 3.8, 5.0))
    return tube(f'M{x:.0f},{y:.0f} L{x2:.0f},{y2:.0f}', w, '#cfe0ee') + branch(x2, y2, a - .5 * (.72 if n < 3 else .9), L * .74, w * .68, n - 1) + branch(x2, y2, a + .5 * (.72 if n < 3 else .9), L * .74, w * .68, n - 1)
b = tube('M400,20 L400,150', 44, '#cfe0ee') + branch(400, 150, -.95, 130, 28, 4) + branch(400, 150, .95, 130, 28, 4)
b += big(560, 70, 'windpipe', 30) + thin(486, 62, 426, 70) + big(400, 560, 'bunches of air sacs at the ends of the tubes', 29)
put('expl.5.0', b)
b = tube('M330,-20 L330,90', 60, '#cfe0ee') + circ(330, 260, 190, '#eef7fd') + rect(303, 40, 54, 60, '#cfe0ee', 0).replace('class="o"', '') + big(300, 190, 'air in the', 29) + big(300, 224, 'air sac', 29)
b += path('M30,480 Q330,560 590,380 Q640,300 620,60', 'none', 90) + path('M30,480 Q330,560 590,380 Q640,300 620,60', 'none', 82, '#f3c0b8')
b += rbc(110, 496, .95, DK) + rbc(230, 512, .95, DK) + rbc(620, 250, .95) + rbc(624, 130, .95)
b += circ(400, 330, 15, OX) + arr(415, 345, 492, 428, OX) + circ(355, 480, 15, CO) + arr(345, 466, 290, 350, CO)
b += big(540, 510, 'oxygen', 29, OX) + big(540, 540, 'into the blood', 25, OX)
b += big(262, 306, 'carbon dioxide', 26, '#55545c') + big(262, 334, 'into the air', 24, '#55545c') + big(732, 190, 'blood in a', 24) + big(732, 220, 'capillary', 24)
put('expl.5.1', b)
b = tube('M330,210 L330,70', 34, DK) + tube('M470,210 L470,70', 34, BR) + heart(400, 330, 1.55)
b += big(112, 54, 'right side', 30) + big(690, 54, 'left side', 30) + lab(100, 200, 'atrium', 285, 215, dx=52, dy=-8, size=29) + lab(700, 200, 'atrium', 515, 215, dx=-52, dy=-8, size=29) + lab(100, 400, 'ventricle', 290, 345, dx=66, dy=-12, size=29) + lab(700, 400, 'ventricle', 515, 360, dx=-66, dy=-12, size=29)
b += big(690, 500, 'thicker wall', 27) + thin(606, 492, 548, 440) + big(150, 560, 'wall down the middle', 27) + thin(290, 545, 400, 360)
put('expl.6.0', b)
def loops(nar=False):
    b = tube('M335,260 L260,230 L260,110 L330,110', 34 if not nar else 30, DK) + tube('M470,110 L540,110 L540,230 L465,260', 34, BR) + lungs(400, 128, .92, .8)
    b += tube('M465,370 L570,400 L570,530 L480,530', 34, BR) + tube('M320,530 L230,530 L230,400 L335,370', 34, DK) + rect(310, 470, 180, 110, SKIN, 26) + big(400, 534, 'body', 32)
    b += heart(400, 318, .82) + rect(352, 102, 96, 42, CR, 12).replace('class="o"', '') + big(400, 132, 'lungs', 29)
    b += arr(260, 215, 260, 140, '#fff', 6) + arr(540, 135, 540, 210, '#fff', 6) + arr(570, 420, 570, 500, '#fff', 6) + arr(230, 510, 230, 430, '#fff', 6)
    return b
n = lambda x, y, k: circ(x, y, 24, '#ffd84a') + big(x, y + 10, k, 29)
put('expl.6.1', loops() + n(200, 180, '1') + n(600, 170, '2') + n(632, 465, '3') + n(168, 465, '4') + big(92, 300, 'dark red:', 25, DK) + big(92, 330, 'less oxygen', 25, DK) + big(700, 300, 'bright red:', 25, BR) + big(700, 330, 'more oxygen', 25, BR))
b = loops(True) + rect(226, 168, 22, 30, CR, 0).replace('class="o"', '') + rect(272, 168, 22, 30, CR, 0).replace('class="o"', '') + path('M238,165 Q256,183 238,201', 'none', 4) + path('M282,165 Q264,183 282,201', 'none', 4)
put('story.3', b + big(100, 150, 'very narrow', 27) + big(100, 180, 'way out', 27) + thin(170, 166, 236, 180) + big(690, 180, 'little blood', 26) + big(690, 210, 'gets new oxygen', 26))
b = ''
for k, (y, x) in enumerate(((140, 220), (300, 400), (460, 580))):
    b += path(f'M70,{y-34} L{x-90},{y-34} Q{x},{y-78} {x+90},{y-34} L740,{y-34} L740,{y+34} L{x+90},{y+34} Q{x},{y+78} {x-90},{y+34} L70,{y+34}Z', BR) + arr(x - 40, y, x + 45, y, '#fff')
b += big(400, 48, 'the bulge moves along the artery', 30) + big(160, 222, 'heart on this side', 25) + big(640, 222, 'hand on this side', 25) + big(400, 570, 'an artery, cut open from the side', 27)
put('expl.7.0', b)
w = wrist(360, 390, 1.12) + big(620, 180, 'thumb side', 29) + thin(600, 192, 470, 268)
put('expl.7.1', w + big(360, 560, 'two fingers, not your thumb', 30)); put('term.7', wrist(360, 390, 1.12)); put('setup.e1.0', wrist(360, 390, 1.12) + big(620, 180, 'thumb side', 29) + thin(600, 192, 470, 268))
def bx(x, y, w, h, L, f): return rect(x, y, w, h, f, 18) + ''.join(big(x + w / 2, y + h / 2 + 10 + (i - (len(L) - 1) / 2) * 34, s, 25) for i, s in enumerate(L))
b = bx(40, 50, 330, 120, ['You run. Leg muscles', 'work much harder.'], '#ffd9a0') + bx(430, 50, 330, 120, ['They need more oxygen', 'and make more CO₂.'], '#cfe7f7') + bx(430, 240, 330, 120, ['Your brain notices', 'and sends messages.'], '#e5d8f5') + bx(40, 430, 330, 130, ['Your heart beats', 'faster and harder.'], '#f9c6bd') + bx(430, 430, 330, 130, ['You breathe faster', 'and deeper.'], '#f9d3dc')
b += arr(374, 110, 424, 110) + arr(595, 174, 595, 234) + arr(595, 364, 595, 424) + arr(430, 330, 300, 424) + big(200, 300, 'CO₂ means', 25) + big(200, 332, 'carbon dioxide', 25)
put('expl.8.0', b)
def hw(x, t, n, each, s): return big(x, 54, t, 29) + heart(x, 215, s, rooms=False) + big(x, 395, f'{n} beats in a minute', 28) + big(x, 436, f'{each} ml with each beat', 28) + big(x, 490, '5 litres in a minute', 30, '#b3261e')
put('expl.9.0', hw(205, 'usual heart', 70, 'about 70', .72) + hw(595, 'heart used to running', 50, 'about 100', .86) + thin(400, 40, 400, 520) + big(400, 570, '70 × 70 and 50 × 100 are both about 5,000 ml', 27))
def valve(x, op):
    b = rect(x - 110, 90, 220, 400, '#f6c3ba', 30) + rect(x - 150, 275, 62, 30, WALL, 6) + rect(x + 88, 275, 62, 30, WALL, 6)
    b += (tube(f'M{x-90},290 Q{x-60},320 {x-62},390', 12, '#f6e2b0') + tube(f'M{x+90},290 Q{x+60},320 {x+62},390', 12, '#f6e2b0') + arr(x, 130, x, 440, BR, 14)) if op else (tube(f'M{x-90},290 Q{x-50},300 {x},345', 12, '#f6e2b0') + tube(f'M{x+90},290 Q{x+50},300 {x},345', 12, '#f6e2b0') + arr(x - 45, 470, x - 45, 360, BR, 12) + arr(x + 45, 470, x + 45, 360, BR, 12))
    return b
put('expl.10.0', valve(210, 1) + valve(590, 0) + big(210, 56, 'open', 32) + big(590, 56, 'shut', 32) + big(210, 545, 'blood goes through', 28) + big(590, 545, "blood can't go back", 28) + big(400, 220, 'flap', 27) + thin(376, 228, 292, 320) + thin(424, 228, 530, 302))
def tree(x, y, s=1): return g(rect(-20, 40, 40, 150, '#8a5a34', 6) + circ(-60, 0, 66, '#5fae4a') + circ(60, 0, 66, '#5fae4a') + circ(0, -56, 74, '#6fbf4a'), x, y, s)
b = rect(-10, 410, 480, 200, '#c9d99a', 0) + rect(470, 430, 340, 180, '#6db6dd', 0) + tree(620, 190, 1.05) .replace('translate(620 190)', 'translate(590 200)') + rect(470, 400, 340, 34, '#c9d99a', 0) + ''.join(el(x, y, 13, 8, '#3f9a5a', 20) for x, y in ((510, 460), (560, 485), (620, 462), (680, 488), (735, 462)))
b += head(130, 270, 52) + path('M80,330 L180,330 L190,470 L70,470Z', '#f29a3b')
b += arr(220, 250, 470, 170, CO, 10) + big(290, 120, 'carbon dioxide', 29, '#55545c') + arr(470, 300, 220, 340, OX, 10) + big(350, 385, 'oxygen', 29, OX)
b += big(590, 55, 'trees and other plants', 27) + big(200, 560, 'people and other animals', 27) + big(640, 548, 'algae in the sea', 27)
put('expl.11.0', b)
b = heart(360, 320, 1.6)
b += ''.join(path(f'M{258+r*math.cos(a0):.0f},{190+r*math.sin(a0):.0f} A{r},{r} 0 0 0 {258+r*math.cos(a1):.0f},{190+r*math.sin(a1):.0f}', 'none', 7, '#ffd000') for r, a0, a1 in ((50, 1.9, .2), (110, 1.6, .25), (180, 1.45, .35), (250, 1.25, .5))) + circ(248, 182, 17, '#ffd000')
b += big(120, 70, 'pacemaker', 30) + thin(140, 82, 238, 168) + big(700, 290, 'the signal', 28) + big(700, 324, 'spreads down', 28) + thin(624, 282, 490, 305)
put('expl.12.0', b)
b = rect(40, 200, 720, 80, '#c98d60', 0) + rect(40, 280, 720, 240, '#e9b48e', 0) + el(560, 400, 110, 46, '#6b1a2e') + big(560, 410, 'vein', 29, '#fff')
b += arr(150, 60, 190, 235, BL) + arr(195, 235, 245, 90, BL) + arr(250, 60, 290, 375, BR) + arr(295, 375, 350, 90, BR)
b += arr(470, 60, 505, 235, BL) + arr(510, 235, 555, 90, BL) + arr(600, 60, 585, 350, BR)
b += big(700, 150, 'red light is', 26) + big(700, 182, 'soaked up', 26) + thin(660, 190, 592, 300) + big(120, 262, 'skin', 27) + big(220, 50, 'light goes in', 26).replace('220', '230') + big(250, 560, 'no vein: red comes back', 25) + big(610, 560, 'vein: less red comes back', 25)
put('expl.13.0', b)
b = big(400, 50, 'heartbeats in one minute', 32)
for k, (nm, v, t) in enumerate((('hummingbird', 1000, '1,000'), ('mouse', 500, '500'), ('child', 90, '90'), ('elephant', 30, '30'), ('blue whale', 2, '2'))):
    y = 95 + k * 92; L = max(2, v * .44); b += big(210, y + 40, nm, 28, a='end') + f'<rect x="230" y="{y}" width="{L}" height="56" fill="{BR}"/>' + big(230 + L + 14, y + 40, t, 29, a='start')
put('expl.15.0', b + big(400, 578, 'rounded numbers; the whale was diving', 25))
b = torso(400, 350, 1.0) + el(400, 92, 62, 38, '#f4b3bd') + path('M350,92 Q375,70 400,92 T450,92', 'none', 4) + heart(412, 400, .5, rooms=False) + arr(372, 330, 372, 142, '#d98a00', 9) + arr(428, 142, 428, 320, '#7a4fc0', 9)
b += big(640, 82, 'brain', 32) + thin(596, 74, 466, 90) + big(680, 430, 'heart', 32) + thin(636, 420, 480, 405) + big(110, 250, 'heart to brain', 28, '#a86800') + big(690, 250, 'brain to heart', 28, '#5f38a3')
put('expl.16.0', b)
# flashcards
put('term.0', rect(70, 190, 230, 210, SKIN, 60) + ''.join(rect(66, 196 + k * 50, 150, 46, SKIN, 22) for k in range(4)) + rect(150, 380, 100, 190, SKIN, 20) + g(rect(-20, -60, 46, 130, SKIN, 22), 250, 240, 1, 20) + tube('M510,190 L510,110', 30, DK) + tube('M585,190 L585,110', 30, BR) + heart(550, 300, .95, rooms=False) + big(190, 120, 'your fist', 31) + big(550, 520, 'your heart', 31))
b = path('M60,220 L740,220 L740,380 L60,380Z', DK) + tube('M270,224 Q300,250 400,292', 10, '#f6e2b0') + tube('M270,376 Q300,350 400,308', 10, '#f6e2b0') + tube('M540,224 Q570,250 670,292', 10, '#f6e2b0') + tube('M540,376 Q570,350 670,308', 10, '#f6e2b0') + arr(90, 300, 250, 300, '#fff', 9) + arr(410, 300, 530, 300, '#fff', 9)
put('term.5', b + big(400, 90, 'flaps let blood through', 30) + big(400, 126, 'towards the heart only', 30) + thin(400, 140, 340, 262) + big(640, 450, 'to the heart', 30) + arr(560, 490, 720, 490))
def face(x, y, s=1): return g(circ(0, 0, 90, SKIN) + path('M-92,-10 C-90,-110 90,-120 86,-30 C40,-60 -10,-60 -30,20 C-60,40 -85,30 -92,-10Z', HAIR) + path('M84,-14 Q118,14 84,22', SKIN) + dot(50, -12, 8) + path('M50,46 Q66,52 76,42', 'none', 5), x, y, s)
def pot(x, y): return path(f'M{x-80},{y} L{x+80},{y} L{x+60},{y+120} L{x-60},{y+120}Z', '#c96b3d') + tube(f'M{x},{y} L{x},{y-180}', 8, '#4f8f3a') + ''.join(el(x + dx, y - dy, 52, 20, '#5fae4a', r) for dx, dy, r in ((-50, 60, 30), (50, 60, -30), (-50, 120, 30), (50, 120, -30), (-38, 180, 50), (38, 180, -50)))
o = lambda x, y: circ(x - 13, y, 17, OX) + circ(x + 13, y, 17, OX)
co = lambda x, y: circ(x - 24, y, 15, OX) + circ(x + 24, y, 15, OX) + circ(x, y, 16, INK)
put('term.14', face(150, 250, 1.1) + pot(620, 420) + o(500, 250) + o(420, 262) + o(340, 268) + arr(520, 310, 300, 310, OX) + big(400, 200, 'oxygen', 31, OX))
put('term.15', face(150, 250, 1.1) + pot(620, 420) + co(310, 292) + co(400, 284) + co(490, 276) + arr(300, 345, 520, 345, CO) + big(400, 220, 'carbon dioxide', 30, '#55545c'))
# story
W_, H_ = '#f0c9a8', '#8b7a6a'
def baby(x, y, s=1, lip='#6b7fb8', skin='#d9b8b0'): return g(el(70, 40, 120, 52, '#dfe9f2') + circ(-60, 20, 44, skin) + path('M-98,6 C-90,-36 -30,-36 -24,6 C-46,-14 -76,-14 -98,6Z', '#7a5a40') + path('M-78,20 Q-72,25 -66,20', 'none', 4) + path('M-52,20 Q-46,25 -40,20', 'none', 4) + path('M-68,40 Q-59,45 -50,40', 'none', 7, lip), x, y, s)
b = rect(0, 470, 800, 140, '#b9a98a', 0) + rect(470, 60, 200, 190, '#dcecf7', 6) + thin(570, 60, 570, 250) + thin(470, 155, 670, 155)
b += path('M110,600 C100,360 150,290 250,285 C340,290 370,360 380,600Z', '#fff') + head(250, 205, 72, W_, H_, True) + path('M176,205 C170,150 190,125 250,125 C310,125 330,150 324,205 L330,235 C318,225 312,200 306,190 C270,170 220,170 194,190 C188,210 184,225 170,235Z', H_)
b += rect(400, 420, 360, 70, '#fff', 12) + ''.join(thin(x, 490, x, 570, INK, 8) for x in (420, 740)) + baby(0, 0, 1.1).replace('translate(0 0)', 'translate(610 378) scale(-1 1)') + tube('M330,340 L400,380 L470,360', 42, '#fff') + el(500, 358, 36, 17, W_) + ''.join(tube(f'M516,{y} L552,{y+6}', 10, W_) for y in (350, 360, 370))
put('story.2', b, '#efe3cc')
V = '#7a4a2c'
def doc(x, y, skin, coat, hair, s=1, mask=False): return g(path('M-80,330 C-88,40 -70,-10 0,-14 C70,-10 88,40 80,330Z', coat) + head(0, -70, 52, skin, hair) + (path('M-46,-62 Q0,-72 46,-62 Q40,-18 0,-16 Q-40,-18 -46,-62Z', '#e9f5f0') if mask else ''), x, y, s)
b = rect(0, 500, 800, 110, '#a9b7b2', 0) + rect(60, 470, 150, 24, '#a9743f', 4) + thin(80, 494, 70, 590, INK, 9) + thin(190, 494, 200, 590, INK, 9) + doc(135, 180, V, '#dff0e8', '#2a2020', .92, True) + doc(290, 250, W_, '#8fc7b2', '#8fc7b2', 1.0, True) + doc(690, 250, W_, '#8fc7b2', H_, 1.0, True)
b += rect(330, 420, 310, 36, '#eef3f6', 8) + thin(360, 456, 360, 590, INK, 9) + thin(610, 456, 610, 590, INK, 9) + baby(530, 372, 1.0, '#6b7fb8').replace('translate(530 372)', 'translate(500 376) scale(-1 1)') + tube('M330,310 L420,380', 30, '#8fc7b2') + el(434, 388, 20, 13, '#fdf6ee')
b += ''.join(big(x, y, a, 25) + big(x, y + 30, c, 25) for x, y, a, c in ((135, 320, 'Vivien', 'Thomas'), (288, 480, 'Alfred', 'Blalock'), (690, 390, 'Helen', 'Taussig'))) + big(520, 300, 'Eileen', 25)
put('story.5', b, '#e6ece6')
# activities
put('setup.e1.1', sitkid(260, 320, 1.5) + clk(590, 250, 130, 180, '30 seconds'))
def chart(names): return line([(150, 60), (150, 470), (760, 470)], 6) + ''.join(rect(215 + 185 * k, 400, 130, 70, '#fff', 4, 'stroke-dasharray="9 8"') + ''.join(big(280 + 185 * k, 510 + 30 * i, s, 25) for i, s in enumerate(t)) for k, t in enumerate(names))
put('setup.e1.4', chart((('sitting', 'still'), ('just after', 'jumping'), ('after', 'the rest'))) + coin(330, 130, 36) + big(385, 141, '= 10 heartbeats', 30, a='start') + big(450, 300, 'How tall will each bar be?', 29))
three = ''.join(rect(90, 50 + 178 * k, 620, 150, '#fff', 16) + big(120, 92 + 178 * k, s, 31, a='start') + thin(120, 130 + 178 * k, 670, 130 + 178 * k, '#9aa', 3) + thin(120, 168 + 178 * k, 670, 168 + 178 * k, '#9aa', 3) for k, s in enumerate(('1. What I think now', '2. What I saw or counted', '3. Why I think it happened')))
for k in ('e1.5', 'e2.4', 'e3.4'): put(f'setup.{k}', three)
def side(x, y, s=1, mouth=True): return g(path('M-110,330 C-120,160 -80,120 0,115 C70,120 90,170 92,330Z', '#f29a3b') + circ(0, 0, 90, SKIN) + path('M-92,-10 C-90,-110 90,-120 86,-30 C40,-60 -10,-60 -30,20 C-60,40 -85,30 -92,-10Z', HAIR) + path('M84,-14 Q118,14 84,22', SKIN) + dot(50, -12, 8) + el(78, 46, 12, 15, '#7a2b2b'), x, y, s)
put('setup.e2.0', side(200, 260) + arr(300, 306, 420, 306, OX) + arr(300, 335, 420, 345, OX) + g(el(0, 0, 40, 170, '#c3cad4') + el(-8, 0, 26, 145, '#dbe1e8'), 480, 300) + tube('M640,600 L600,430 L510,400', 44, SKIN) + big(640, 130, 'cold steel plate', 29) + thin(600, 145, 510, 210))
put('setup.e2.3', side(330, 240, .95) + arr(590, 190, 450, 235, OX, 10) + big(660, 165, 'room air', 29) + big(660, 197, 'goes in', 29) + arr(440, 300, 590, 370, CO, 10) + big(650, 410, 'air comes out', 29) + big(650, 480, '?', 70, '#d8352b'))
b = rect(250, 330, 420, 260, '#a9d5ee', 20) + line([(250, 290), (270, 590), (650, 590), (670, 290)], 6) + path('M390,60 L530,60 Q545,60 545,80 L545,400 Q540,440 490,450 L490,490 L430,490 L430,450 Q380,440 375,400 L375,80 Q375,60 390,60Z', '#cfe9f7') + rect(375, 60, 170, 70, '#fdfefe', 14) + rect(392, 76, 36, 330, '#fff', 3) + ''.join(thin(392, y, 412, y) for y in range(100, 400, 30))
b += tube('M120,250 C190,260 210,560 330,560 C440,570 458,540 458,470', 15, '#b9bec9') + ''.join(circ(470 + dx, y, 9, '#fff') for dx, y in ((-8, 420), (8, 350), (-4, 280), (10, 210))) + side(50, 200, .72).replace('', '') + arr(560, 130, 548, 130) + thin(560, 130, 620, 130) + big(700, 100, 'read the line', 26) + big(700, 130, 'where the', 26) + big(700, 160, 'air ends', 26)
put('setup.e3.2', b)
put('setup.e3.3', line([(60, 480), (740, 480)], 6) + ''.join(rect(95 + 230 * k, 500, 150, 60, '#fff', 8) + big(170 + 230 * k, 540, f'person {k+1}', 26) + el(170 + 230 * k, 466, 44, 12, '#f2c14e') for k in range(3)) + coin(260, 130, 40) + big(320, 141, '= 100 ml of air', 32, a='start') + big(400, 300, 'How high will each tower be?', 29))
put('setup.a1.3', torso(400, 330, .95, body='#7fb0e0') + ''.join(circ(x, y, 32, '#fff') + big(x, y + 13, '?', 36) for x, y in ((320, 320), (400, 360), (480, 400), (400, 500))))
b = bottle(330, 300).split('<path class="o" d="M-24')[0] + '</g>'
b = g(path('M-34,-190 L34,-190 L34,-140 C100,-110 110,-90 110,-50 L110,90 L-110,90 L-110,-50 C-110,-90 -100,-110 -34,-140Z', '#e3f3fb') + rect(-114, 76, 228, 26, '#ffd84a', 4) + f'<path class="o" d="M-110,140 L110,140 L104,240 L-104,240Z" fill="#eef4f8" stroke-dasharray="10 8"/>', 330, 270)
b += g(tube('M0,0 L90,26', 10, '#9aa3b2') + tube('M0,26 L90,0', 10, '#9aa3b2') + circ(112, -8, 20, 'none') + circ(112, 34, 20, 'none'), 455, 370) + big(640, 330, 'a grown-up cuts', 28) + big(640, 220, 'tape over the', 28) + big(640, 252, 'sharp edge', 28) + thin(560, 240, 446, 352) + big(330, 560, 'the lowest third comes off', 29)
put('setup.a2.0', b)
m = bottle(300, 250)
put('setup.a2.1', m + big(590, 120, 'first balloon,', 28) + big(590, 152, 'not blown up', 28) + thin(498, 140, 322, 160) + big(600, 300, 'bottle', 28) + thin(552, 292, 412, 292) + big(600, 430, 'second balloon,', 28) + big(600, 462, 'stretched, knot down', 28) + thin(490, 430, 322, 424) + big(120, 60, 'rubber band', 27) + thin(190, 66, 258, 72))
mv = bottle(300, 240) + tube('M70,560 L210,500 L286,436', 40, SKIN) + arr(420, 430, 420, 530) + arr(470, 530, 470, 430) + big(620, 490, 'down and up', 29) + big(620, 130, 'watch this', 29) + big(620, 162, 'balloon', 29) + thin(550, 140, 326, 170)
put('setup.a2.2', mv); put('flow.a2', mv)
put('setup.a2.3', sitkid(210, 320, 1.5, 'belly') + g(bottle(0, 0), 580, 250) + arr(700, 400, 700, 500) + arr(740, 500, 740, 400))
put('setup.a3.1', circ(200, 250, 90, '#d5e84a') + tube('M60,520 L120,360', 50, SKIN) + ''.join(tube(f'M{120+k*6},{230+k*32} L{200+k*4},{236+k*32}', 24, SKIN) for k in range(4)) + big(200, 450, '60 squeezes', 31).replace('200', '235') + big(235, 490, 'in one minute', 28) + heart(580, 250, .9, rooms=False) + big(580, 450, 'over 100,000', 31) + big(580, 490, 'in one day', 28) + big(400, 80, 'Why does only one get tired?', 30))
put('setup.a5.0', sitkid(260, 320, 1.5) + clk(590, 250, 130, 180, '30 seconds')); put('setup.a5.2', sitkid(260, 320, 1.5) + clk(590, 250, 130, 180, '30 seconds again'))
put('setup.a5.1', sitkid(240, 330, 1.5, 'belly', closed=True) + rect(450, 120, 300, 130, '#cfe7f7', 20) + big(600, 170, 'in: 1 2 3 4', 32) + big(600, 216, 'through the nose', 26) + rect(450, 300, 300, 130, '#e5d8f5', 20) + big(600, 350, 'out: 1 2 3 4 5 6', 32) + big(600, 396, 'through the mouth', 26) + big(600, 500, 'ten times', 31))
random.seed(2); bp = [(300 + 200 * ((k % 7) + .5) / 7 + (k // 7 % 2) * 8 - 4, 548 - (k // 7) * 26) for k in range(49)]
def jar(beans=True):
    b = path('M285,210 L515,210 L515,545 Q515,570 490,570 L310,570 Q285,570 285,545Z', '#faf0a8') + line([(285, 150), (285, 545)], 5) + line([(515, 150), (515, 545)], 5) + el(400, 150, 115, 16, 'none')
    b += ''.join(el(x, y, 15, 10, '#8f1f24', (i * 37) % 90 - 45) for i, (x, y) in enumerate(bp)) + circ(430, 372, 15, '#f3e3bd') + ''.join(el(305 + (k * 47) % 190, 400 + (k * 61) % 140, 6, 4, '#fff6e0') for k in range(10))
    return b
b = jar() + big(125, 130, 'kidney beans,', 26) + big(125, 160, 'nearly half full', 26) + ''.join(el(70 + k * 36, 190 + (k % 2) * 16, 16, 10, '#8f1f24', 20 * k) for k in range(4)) + arr(200, 200, 300, 260) + big(125, 390, '1 chickpea', 26) + circ(125, 340, 17, '#f3e3bd') + arr(152, 330, 278, 240) + big(670, 130, 'about 10', 26) + big(670, 160, 'sesame seeds', 26) + ''.join(el(630 + k % 5 * 20, 185 + k // 5 * 18, 7, 4, '#fff6e0') for k in range(10)) + arr(610, 205, 505, 250) + big(665, 380, 'pale yellow water', 26) + big(665, 412, 'nearly to the top', 26) + arr(620, 345, 524, 245)
put('setup.a6.0', b)
q = lambda x, y: circ(x, y, 27, '#fff') + big(x, y + 12, '?', 33)
put('setup.a6.1', jar() + thin(150, 490, 325, 496) + q(140, 490) + thin(150, 300, 320, 280) + q(140, 300) + thin(660, 360, 446, 372) + q(660, 360) + thin(660, 500, 494, 462) + q(660, 500) + '')
put('setup.a6.2', jar() + tube('M500,40 L420,420', 14, '#aab3c2') + el(414, 440, 24, 36, '#aab3c2', 12) + path('M330,110 Q400,70 470,104', 'none', 7) + arr(462, 98, 488, 116) + big(150, 200, 'stir, then', 29) + big(150, 236, 'take the', 29) + big(150, 272, 'spoon out', 29) + clk(660, 260, 80, 360, '1 minute'))
def sqr(x, t, f): return rect(x, 60, 300, 130, f, 16) + big(x + 150, 138, t, 32)
ot = lambda x, y: tag(x, y, 'O', OX, 30)
ct = lambda x, y: circ(x, y, 30, '#c9c8d0') + big(x, y + 8, 'CO2', 22)
put('setup.g1.1', sqr(60, 'LUNGS', '#9cc9f0') + sqr(440, 'BRAIN', '#f6b98a') + big(210, 250, 'put down all', 28) + ct(210, 300) + big(210, 390, 'take O until you have 4', 27) + ''.join(ot(120 + 60 * k, 440) for k in range(4)) + big(590, 250, 'give 1', 28) + ot(590, 300) + big(590, 390, 'take 1', 28) + ct(590, 440) + big(590, 530, 'write down 1 point', 28))
def runner(x, c, skin): return g(tube('M-10,110 L-30,190 L-60,200', 24, '#4a5a9a') + tube('M15,110 L50,150 L20,190', 24, '#4a5a9a') + tube('M-35,20 L-80,60 L-50,90', 18, skin) + tube('M35,20 L80,50 L90,0', 18, skin) + path('M-42,0 C-42,-20 42,-20 42,0 L40,120 L-40,120Z', c) + head(0, -62, 46, skin), x, 260, 1.15)
put('setup.g1.3', runner(170, '#f29a3b', SKIN) + runner(400, '#4aa68a', SK2) + clk(640, 240, 105, 120, '20 seconds'))
put('setup.g1.4', rect(150, 50, 500, 500, '#fff', 14) + big(280, 110, 'player', 30) + big(510, 110, 'points', 30) + ''.join(thin(170, y, 630, y, '#9aa', 3) for y in (135, 235, 335, 435)) + thin(400, 70, 400, 530, '#9aa', 3) + ''.join(rbc(280, 185 + 100 * k, 1.1) for k in range(4)))
put('setup.g2.2', rect(90, 40, 620, 520, '#fff', 14) + big(270, 95, 'card', 30) + big(560, 95, 'balls', 30) + ''.join(thin(110, 120 + 86 * k, 690, 120 + 86 * k, '#9aa', 3) + big(150, 175 + 86 * k, str(k + 1), 30) + rect(510, 134 + 86 * k, 100, 56, CR, 8) for k in range(5)))
put('setup.p1.0', wrist(235, 320, .8) + clk(660, 160, 90, 180, '30 seconds') + rect(520, 400, 250, 170, '#fff', 10) + big(645, 440, 'name    age', 25) + big(645, 480, 'resting pulse', 25) + ''.join(thin(540, y, 750, y, '#9aa', 3) for y in (500, 530, 555)))
def bowl(x, y, w): return path(f'M{x-120},{y} L{x+120},{y} Q{x+90},{y+110} {x},{y+110} Q{x-90},{y+110} {x-120},{y}Z', '#c3cad4') + el(x, y, 120, 22, '#8fcdee' if w else '#e6eaf0')
put('setup.c1.1', bowl(190, 380, 1) + bowl(610, 380, 0) + arr(330, 370, 470, 370) + big(400, 340, '?', 60, '#d8352b') + rect(250, 60, 300, 190, '#fff', 12) + big(400, 105, 'squeezes', 29) + ''.join(thin(300 + 30 * k, 140, 300 + 30 * k, 210, INK, 6) for k in range(3)) + big(190, 545, '1 cup of water', 28) + big(610, 545, 'empty', 28))
b = path('M150,230 L470,230 L470,350 L150,350Z', '#f8c9d4') + el(470, 290, 26, 60, '#fff') + path('M478,222 Q560,250 590,330 Q560,340 530,338 Q520,280 478,232Z', '#e8593b') + rect(420, 210, 76, 26, '#ffd84a', 4)
put('setup.c1.2', b + big(290, 300, 'straw', 30) + big(440, 120, 'tape on one side only', 29) + thin(450, 134, 456, 206) + big(640, 420, 'piece of balloon', 29) + thin(620, 392, 575, 320) + arr(170, 430, 400, 430, OX) + big(280, 480, 'water goes this way', 27))
put('setup.c1.3', rect(90, 40, 620, 520, '#fff', 14) + big(400, 95, 'My own pump', 32) + rect(130, 120, 540, 270, CR, 10) + big(400, 265, 'draw it here', 28, '#77767f') + big(150, 460, 'first try: ____ squeezes', 29, a='start') + big(150, 515, 'second try: ____ squeezes', 29, a='start'))
# worksheets: nothing named, for the child to fill in
b = torso(400, 330, .95) + lungs(400, 372, 1.05) + tube('M352,322 L400,276 L448,322', 20, '#dfe9f2') + tube('M400,234 L400,272', 24, '#dfe9f2') + g(heart(0, 0, .42, rooms=False), 414, 396, 1, -8) + path('M226,530 Q400,420 574,530 Q400,462 226,530Z', '#c9744f')
def blank(x1, y1, x2, y2, left): return thin(x1, y1, x2, y2) + dot(x2, y2, 6) + rect(20 if left else 610, y1 - 32, 170, 62, '#fff', 8)
put('ws.ws-core.8', b + blank(610, 200, 402, 250, False) + blank(190, 350, 310, 376, True) + blank(610, 372, 430, 396, False) + blank(190, 520, 300, 492, True))
P = 'M368,150 L368,172 C330,180 296,186 276,214 L186,372 Q176,402 200,404 Q216,402 224,386 L312,256 L322,380 L306,560 Q310,580 334,578 L362,574 L400,400 L438,574 L466,578 Q490,580 494,560 L478,380 L488,256 L576,386 Q584,402 600,404 Q624,402 614,372 L524,214 C504,186 470,180 432,172 L432,150Z'
put('ws.ws-core.7', path(P, '#fff') + circ(400, 94, 62, '#fff') + heart(408, 262, .28, rooms=False))
put('ws.ws-stretch.13', tube('M400,300 C220,230 220,90 400,90 C580,90 580,230 400,300', 34, '#fff') + tube('M400,300 C200,380 200,520 400,520 C600,520 600,380 400,300', 34, '#fff') + heart(400, 300, .5, rooms=False) + rect(310, 58, 180, 64, '#fff', 10) + rect(310, 488, 180, 64, '#fff', 10))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(v)

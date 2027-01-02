"""Drawings for the lesson "Air around us" (level 3). python3 rw_air-around-us_l3.py <out dir> writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, leaf
from l45_h4 import rect, path, dashed, thin, sun, sc
from l5_two_strands import big
from importlib import import_module
L1 = import_module('rw_air-around-us_l1')
tube, arr, carr, air, q, head, kid, side, hand, notebook, bucket, table, grid, WIND, AIR, RED, PAPER, SKIN, SKIN2, OR, BL, PU, HAIR, WOOD = (getattr(L1, n) for n in 'tube arr carr air q head kid side hand notebook bucket table grid WIND AIR RED PAPER SKIN SKIN2 OR BL PU HAIR WOOD'.split())
PINK, WATER, GLASS, STEEL, MUD, GREEN, O2, N2, CO2, BROWN = '#f190ae', '#8cc8ee', '#eaf4fa', '#c6ccd8', '#8a6242', '#62a84c', '#3f9b46', '#6ea8e6', '#6b6b78', '#c98a3a'
out = {}
def put(k, b, bg='#f3ead6'): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def lab(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 4)
half = thin(400, 20, 400, 580, INK, 4)

def bottle(x, y, s=1, f=GLASS, n=18, skip=0, cap=False, seed=2):
    """a clear bottle standing on y, x its middle, 330 high"""
    o = 'M-28,-330 L-28,-290 Q-85,-262 -85,-205 L-85,-18 Q-85,0 -65,0 L65,0 Q85,0 85,-18 L85,-205 Q85,-262 28,-290 L28,-330'
    b = path(o + ('Z' if f != GLASS else ''), f) + (air([(-66, -60 - 130, 132, 170, n)], seed) if n else '') + (rect(-32, -350, 64, 24, RED, 6) if cap else '')
    return sc(b, x, y, s)
def balloon(kind):
    lip = rect(-36, -346, 72, 20, PINK, 9)
    if kind == 'small': return path('M-20,-328 L-18,-280 Q-34,-250 -22,-222 Q0,-200 22,-222 Q34,-250 18,-280 L20,-328Z', PINK) + lip
    return path('M-20,-328 L-20,-290 Q-76,-250 -76,-170 Q-74,-60 0,-22 Q74,-60 76,-170 Q76,-250 20,-290 L20,-328Z', PINK) + lip
def chana(x, y, w, h, r, f=BROWN, seed=3):
    """round grains packed in rows, standing on y"""
    b = ''; rows = int((h - 2 * r) / (r * 1.74)) + 1
    for j in range(rows):
        off = r if j % 2 else 0; n = int((w - off) / (2 * r))
        x0 = x + (w - n * 2 * r) / 2 + (r / 2 if j % 2 else -r / 2) * (1 if n * 2 * r + r <= w else 0)
        b += ''.join(f'<circle cx="{x0 + r + 2 * r * i:.1f}" cy="{y - r - j * r * 1.74:.1f}" r="{r - .8:.1f}" fill="{f}" stroke="{INK}" stroke-width="{3 if r > 12 else 1.5}"/>' for i in range(n))
    return b
def glass(x, y, w, h, body='', tape=None):
    return body + path(f'M{x},{y - h} L{x},{y} L{x + w},{y} L{x + w},{y - h}', 'none', 6) + (rect(x - 6, tape - 8, w + 12, 16, '#f6c744', 3) if tape else '')
def water(x, y, w, h): return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{WATER}"/>'
def bubbles(pts, r=8): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' for x, y in pts)
def syringe(x, y, to, liquid=False, n=8, seed=4, s=1, nums=True):
    """lying, tip at the left; to = the number the plunger stands at, 0 to 10; the tube is 300 long"""
    px = to * 30
    b = (f'<rect x="0" y="-45" width="{px}" height="90" fill="{WATER if liquid else "#fff"}"/>' if px else '') + path('M0,-45 L-30,-14 L-74,-14 L-74,14 L-30,14 L0,45', WATER if liquid else '#fff')
    b += (air([(12, -32, px - 34, 64, n)], seed, 8) if n and not liquid else '') + rect(px - 4, -45, 18, 90, '#4d4660', 2) + rect(px + 14, -12, 360 - px + 60, 24, '#5b8fd6', 4) + rect(414, -46, 18, 92, '#5b8fd6', 6) + path('M0,-45 L340,-45 M0,45 L340,45', w=5) + rect(334, -64, 14, 128, '#fff', 4)
    if nums: b += ''.join(thin(i * 30, 45, i * 30, 30 if i % 5 else 18, INK, 3) for i in range(1, 11)) + ''.join(big(i * 30, 82, str(i), 30) for i in (5, 10)) + big(300 + 52, 82, 'ml', 26)
    return sc(b, x, y, s)
def tip_finger(x, y, s=1): return hand(x, y, 0, s)
def straw(x, y1, y2, wy=None, col='#f0b63c'):
    return rect(x - 13, y1, 26, y2 - y1, '#fff', 4) + (f'<rect x="{x - 9}" y="{wy}" width="18" height="{y2 - wy - 3}" fill="{col}"/>' if wy else '')
def down_finger(x, y, s=1): return g(hand(0, 0), x, y, s, 90)
def scale(x, y, txt=''): return rect(x - 130, y - 62, 260, 62, '#3fa79a', 12) + rect(x - 110, y - 76, 220, 16, STEEL, 6) + rect(x - 56, y - 48, 112, 34, '#dff3d6', 5) + big(x, y - 22, txt, 26)
def books(x, y, n, w=190):
    return ''.join(rect(x - w / 2 + (4 if i % 2 else -4), y - 30 * (i + 1), w, 30, (RED, BL, GREEN, OR, PU)[i % 5], 4) + thin(x - w / 2 + 20, y - 30 * i - 15, x + w / 2 - 20, y - 30 * i - 15, '#fff', 3) for i in range(n))
def tree(x, y, s=1): return sc(rect(-12, -110, 24, 110, '#8a5a34', 3) + circ(-36, -130, 42, GREEN) + circ(36, -130, 42, GREEN) + circ(0, -170, 48, GREEN), x, y, s)
def pot(x, y, s=1, lower=True):
    return sc(path('M0,-90 Q-6,-170 0,-230', w=7, col='#4f7f3c') + ''.join(g(leaf(0, 0, 44, 20, 0, GREEN), a, b, 1, r) for a, b, r in ((-42, -140, 25), (42, -150, -25), (-36, -200, 30), (38, -212, -30), (0, -250, -90))) + path('M-62,-90 L62,-90 L46,0 L-46,0Z', '#c9633f') + rect(-70, -104, 140, 24, '#d97a52', 5), x, y, s)
def bigarr(x1, y1, x2, y2, col, w=12): return arr(x1, y1, x2, y2, col, w)

# the opening
put('hook', table(520) + bottle(560, 520, 1.25, n=0) + sc(balloon('small'), 560, 520, 1.25) + side(215, 290, 1.1, SKIN2, mouth='o', top='#3fa79a') + arr(345, 340, 480, 140, WIND) + q(735, 330) + big(360, 575, 'why doesn’t the balloon grow?', 34))


# the word cards
def hab(x, y, s, n=14, flame=True):
    b = path('M-34,66 Q-150,-20 -130,-130 Q-110,-250 0,-250 Q110,-250 130,-130 Q150,-20 34,66Z', '#fbe3b0') + path('M-34,66 Q-70,-40 -46,-246 M34,66 Q70,-40 46,-246', w=4, col=RED) + air([(-95, -210, 190, 200, n)], 6)
    return sc(b + thin(-32, 68, -32, 130) + thin(32, 68, 32, 130) + (path('M-14,112 Q-20,86 0,70 Q20,86 14,112Z', '#f28c28') if flame else '') + rect(-38, 128, 76, 50, '#a9794a', 6), x, y, s)
put('term.5', hab(300, 320, 1.1) + arr(300, 200, 400, 150, RED) + arr(300, 200, 200, 150, RED) + big(590, 150, 'warm air', 34) + big(590, 192, 'takes up', 34) + big(590, 234, 'more space', 34) + big(440, 440, 'flame', 32) + lab(395, 432, 322, 428) + big(450, 520, 'basket', 32) + lab(395, 510, 346, 492), '#dbeefb')
def pie(x, y, r):
    a = math.radians(-90 + 360 * .21); b = math.radians(-90 + 360 * .22); P = lambda t: f'{x + r * math.cos(t):.1f},{y + r * math.sin(t):.1f}'
    return circ(x, y, r, N2) + path(f'M{x},{y} L{x},{y - r} A{r},{r} 0 0 1 {P(a)}Z', '#8fd08a') + path(f'M{x},{y} L{P(a)} A{r},{r} 0 0 1 {P(b)}Z', OR, 2)
put('term.9', pie(330, 310, 220) + big(290, 390, 'nitrogen', 42) + big(290, 436, 'about four-fifths', 28) + big(404, 222, 'oxygen', 30) + big(660, 300, 'a little of', 28) + big(660, 334, 'other gases', 28) + lab(580, 306, 552, 300))
def stoma(x, y, r=0, s=1): return g(el(0, 0, 54, 30, '#4f9a3f') + el(0, 0, 34, 11, '#23401c'), x, y, s, r)
def stomapic(t): return (path('M40,470 Q20,270 200,130 Q320,260 262,440 Q170,530 40,470Z', '#7dbb62') + path('M80,470 Q135,320 196,150', w=5) + ''.join(path(f'M{a},{b} Q{a + 40},{b - 40} {a + 86},{b - 50}', w=3) for a, b in ((100, 410), (120, 350), (142, 290))) + path('M64,490 L30,550', w=10, col='#4f7f3c')
    + circ(160, 370, 24, 'none') + thin(168, 347, 462, 116, INK, 4) + thin(174, 390, 470, 469, INK, 4) + circ(580, 290, 210, '#a5d68a') + ''.join(stoma(x, y, r) for x, y, r in ((510, 210, 20), (650, 250, -25), (530, 380, -10), (665, 395, 30))) + t)
put('term.12', stomapic(big(160, 90, 'underside of a leaf', 30) + big(590, 306, 'one stoma', 28) + lab(590, 318, 548, 364) + big(580, 560, 'seen through a microscope', 30)))

# card 1
put('expl.0', table(540) + bottle(330, 540, 1.45, n=34) + sc(balloon('small'), 330, 540, 1.45) + big(620, 130, 'small balloon', 32) + lab(505, 122, 365, 180) + big(620, 340, 'blue dots: the air', 32, WIND) + big(620, 382, 'that fills the bottle', 32, WIND) + big(615, 60, 'its mouth closes the neck', 28) + lab(440, 52, 390, 52))
put('expl.0.0', table(540) + bottle(300, 540, 1.45, n=0) + sc(balloon('big'), 300, 540, 1.45) + dot(423, 500, 8, INK) + arr(300, 4, 300, 36, WIND, 6) + arr(440, 500, 540, 500, WIND) + air([(560, 450, 130, 76, 9)], 5) + big(630, 585, 'air goes out', 32, WIND) + big(590, 340, 'small hole', 32) + lab(540, 352, 432, 488) + big(400, 24, 'breath goes in', 26, WIND) + big(540, 160, 'big balloon', 32) + lab(446, 156, 400, 210))
# card 2
def closeup(x, y, w, h, r, f, wet=False):
    cid = f'c{x}'; b = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{WATER if wet else "#fff"}"/>'
    for j in range(-1, int(h / (r * 1.9)) + 2):
        for i in range(-1, int(w / (r * 2.1)) + 2):
            cx, cy = x + i * r * 2.1 + (r if j % 2 else 0), y + j * r * 1.9
            b += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="4"/>'
    return b + f'</g><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="6" rx="6"/>'
put('expl.1', closeup(40, 110, 470, 440, 78, BROWN) + big(275, 70, 'chana in a glass, very close', 32) + ''.join(arr(560, y, a, b, WIND, 5) for y, a, b in ((250, 456, 166), (330, 372, 308), (410, 456, 458))) + big(670, 325, 'gaps', 36, WIND) + big(670, 365, 'full of air', 36, WIND))
out['expl.1'] = out['expl.1'].replace('<line x1="560"', '<line x1="575"')
def cg(x, wet): return glass(x, 500, 220, 340, (water(x, 500, 220, 300) if wet else f'<rect x="{x}" y="160" width="220" height="340" fill="#fff"/>') + chana(x + 2, 500, 216, 300, 21))
put('expl.1.0', table(503) + cg(90, False) + cg(490, True) + bubbles([(540, 176), (600, 150), (650, 180), (570, 190), (622, 116), (560, 128)], 9) + arr(335, 330, 465, 330) + big(400, 300, 'pour water', 28) + big(200, 70, 'air in the gaps', 32) + big(600, 50, 'bubbles of air leave', 32, WIND) + big(600, 560, 'water in the gaps', 32) + big(200, 560, 'only chana and air', 30))
# card 3 and the water thief
def thief(x, y, s, fill=None, n=0, thumb=False, holes=True):
    c = f't{x}'; shape = 'M-22,-250 L-22,-120 Q-120,-100 -120,10 Q-120,80 -70,96 L70,96 Q120,80 120,10 Q120,-100 22,-120 L22,-250'
    b = f'<clipPath id="{c}"><path d="{shape}Z"/></clipPath><path d="{shape}Z" fill="{"#fff" if fill is not None or n else "#d9a066"}"/>' + (f'<rect x="-130" y="{fill}" width="260" height="{110 - fill}" fill="{WATER}" clip-path="url(#{c})"/>' if fill is not None else '')
    b += (air([(-90, -70, 180, 130, n)], 5) if n else '') + path(shape, w=6) + path('M-70,96 L70,96', w=6) + ''.join(f'<rect x="{i * 22 - 5}" y="90" width="10" height="12" fill="#f3ead6" stroke="{INK}" stroke-width="2"/>' for i in range(-3, 4)) + el(0, -250, 22, 7, '#8a5a34')
    return sc(b + (path('M22,-200 Q100,-190 92,-110', w=9) if s > 1 else ''), x, y, s)
put('expl.2', thief(330, 380, 1.35) + big(625, 70, 'narrow neck, open', 32) + big(625, 108, 'at the top', 32) + lab(450, 62, 368, 48) + big(630, 400, 'hollow jar', 32) + big(630, 440, 'made of metal', 32) + lab(530, 396, 440, 396) + big(590, 570, 'many small holes', 32) + lab(450, 560, 400, 524) + big(150, 90, 'a water thief', 36))
def pool(x): return f'<rect x="{x}" y="300" width="350" height="230" fill="{WATER}"/>' + path(f'M{x},260 L{x},530 L{x + 350},530 L{x + 350},260', w=6)
put('expl.2.0', half + pool(25) + pool(425) + thief(200, 400, .95, fill=-106) + thief(600, 400, .95, fill=74, n=20) + down_finger(600, 158, .8) + big(95, 80, 'top open', 32) + arr(200, 150, 200, 60, WIND) + big(300, 110, 'air goes', 28, WIND) + big(300, 142, 'out', 28, WIND) + big(715, 60, 'thumb', 32) + big(715, 96, 'on top', 32) + big(200, 575, 'water comes in', 32) + big(600, 575, 'the air stays in', 32))
# card 4
put('expl.3', syringe(230, 170, 10, n=8, nums=False) + syringe(230, 440, 5, n=8, seed=9, nums=False) + tip_finger(156, 170, .7) + tip_finger(156, 440, .7) + big(440, 60, 'before: 8 particles in a long space', 32) + big(440, 330, 'after the push: the same 8, closer together', 32) + arr(780, 440, 682, 440) + big(330, 560, 'the finger closes the tip', 30) + lab(190, 530, 150, 472))
random.seed(5)
def packed(cx, cy, R, r, col): return ''.join(dot(round(cx + i * r * 2.06 + (r if j % 2 else 0) + random.uniform(-2, 2)), round(cy + j * r * 1.84 + random.uniform(-2, 2)), r, col) for j in range(-9, 10) for i in range(-9, 10) if math.hypot(i * r * 2.06 + (r if j % 2 else 0), j * r * 1.84) < R - r - 4)
put('expl.3.0', circ(205, 300, 170, '#fff') + air([(95, 190, 220, 220, 9)], 8, 13) + circ(595, 300, 170, '#fff') + packed(595, 300, 170, 13, '#2f7fd0') + big(205, 80, 'air', 42) + big(595, 80, 'water', 42) + big(205, 530, 'particles far apart,', 30) + big(205, 568, 'empty space between', 30) + big(595, 530, 'particles right next', 30) + big(595, 568, 'to each other', 30))
# card 5
put('expl.4', hab(320, 320, 1.2, n=16) + arr(345, 418, 430, 470, RED) + big(600, 470, 'some warm air', 32, RED) + big(600, 510, 'goes out here', 32, RED) + big(620, 120, 'blue dots: air', 32, WIND) + big(110, 480, 'flame', 32) + lab(165, 470, 298, 438), '#dbeefb')
put('expl.4.0', half + hab(200, 320, 1.05, n=24, flame=False) + hab(600, 320, 1.05, n=13) + big(200, 560, 'cool air: 24 dots', 32) + big(600, 560, 'warm air: 13 dots', 32), '#dbeefb')
# card 6
clip = path('M0,0 L70,0 Q92,0 92,22 Q92,44 70,44 L6,44 Q-22,44 -22,16 Q-22,-14 6,-14 L62,-14', w=6, col='#5d6580')
put('expl.5', table(480) + bottle(170, 480, .95, WATER, 0, cap=True) + bottle(440, 480, .95, n=20, cap=True) + sc(clip, 640, 420) + big(170, 90, '1 litre of water', 30) + big(440, 90, '1 litre of air', 30) + big(680, 360, 'a paper clip', 30) + big(170, 540, 'about 1,000 grams', 30) + big(440, 540, 'about 1.2 grams', 30) + big(680, 540, 'about 1 gram', 30))
def cube(x, y, a, f='#e6f2fb', n=1):
    """a box seen from the front; x, y its lower left corner, a the side; n boxes each way"""
    d = a * .45; b = path(f'M{x},{y} L{x},{y - a} L{x + d},{y - a - d * .7} L{x + a + d},{y - a - d * .7} L{x + a + d},{y - d * .7} L{x + a},{y}Z', f) + path(f'M{x},{y - a} L{x + a},{y - a} L{x + a},{y} M{x + a},{y - a} L{x + a + d},{y - a - d * .7}')
    for i in range(1, n):
        k = i * a / n; e = i * d / n
        b += thin(x + k, y, x + k, y - a) + thin(x + k, y - a, x + k + d, y - a - d * .7) + thin(x, y - k, x + a, y - k) + thin(x + a, y - k, x + a + d, y - k - d * .7) + thin(x + e, y - a - e * .7, x + a + e, y - a - e * .7) + thin(x + a + e, y - e * .7, x + a + e, y - a - e * .7)
    return b
put('expl.5.0', table(510) + cube(150, 510, 250) + air([(172, 285, 205, 200, 24)], 4) + kid(680, 258, [[(-46, 34), (-60, 90), (-54, 140)], [(46, 34), (60, 90), (54, 140)]], s=.95) + big(275, 560, '1 metre', 32) + big(76, 390, '1 metre', 32) + big(540, 496, '1 metre', 32) + big(300, 110, 'the air in this box weighs', 32, WIND) + big(300, 150, 'about 1.2 kilograms', 32, WIND))
put('expl.5.1', cube(120, 500, 255, n=3) + big(248, 550, '3 metres', 34) + big(62, 350, '3', 34) + big(62, 388, 'metres', 28) + big(516, 492, '3 metres', 34) + big(655, 150, '3 × 3 × 3', 36) + big(655, 196, '= 27 boxes', 36) + big(650, 290, '27 × 1.2 kg', 34, WIND) + big(650, 332, '= about 32 kg', 32, WIND) + big(650, 372, 'of air', 32, WIND))
# card 7
put('expl.6', kid(400, 230, [[(-46, 34), (-60, 90), (-54, 140)], [(46, 34), (60, 90), (54, 140)]], s=1.1) + ''.join(arr(*a, WIND, 9) for a in ((400, 20, 400, 110), (160, 140, 310, 170), (640, 140, 490, 170), (130, 310, 300, 310), (670, 310, 500, 310), (160, 490, 330, 450), (640, 490, 470, 450))) + arr(376, 330, 348, 330, RED, 6) + arr(424, 330, 452, 330, RED, 6) + arr(400, 300, 400, 268, RED, 6) + big(620, 70, 'blue: the air pushes', 30, WIND) + big(620, 106, 'from every side', 30, WIND) + big(160, 550, 'red: the body', 30, RED) + big(160, 584, 'pushes back', 30, RED))
put('expl.6.0', rect(290, 20, 90, 420, '#cfe6fa', 2) + air([(302, 40, 66, 380, 34)], 3) + poly([(290, 440), (380, 440), (400, 456), (310, 456)], RED) + path('M60,470 Q200,440 420,446 Q560,450 640,420 Q680,420 660,450 L560,500 Q420,560 60,560Z', SKIN) + big(570, 110, 'all the air above', 32, WIND) + big(570, 150, 'the red square', 32, WIND) + big(570, 200, 'weighs about 1 kg', 32, WIND) + big(590, 330, 'a square of', 30) + big(590, 366, '1 cm by 1 cm', 30) + lab(490, 360, 404, 440) + big(330, 530, 'hand', 30), '#eef6fc')
# card 8
cells = ''.join(dot(70 + 50 * (i % 10), 92 + 50 * (i // 10), 19, N2 if i < 78 else '#58b05a' if i < 99 else OR) for i in range(100))
put('expl.7', rect(38, 60, 514, 514, PAPER, 10) + cells + big(300, 42, '100 particles of dry air', 32) + dot(600, 180, 19, N2) + big(630, 176, '78', 36, INK, 'start') + big(630, 212, 'nitrogen', 32, INK, 'start') + dot(600, 300, 19, '#58b05a') + big(630, 296, '21', 36, INK, 'start') + big(630, 332, 'oxygen', 32, INK, 'start') + dot(600, 420, 19, OR) + big(630, 416, '1', 36, INK, 'start') + big(630, 452, 'argon', 32, INK, 'start'))
def tumbler(x, y, s=1): return sc(path('M-80,-230 L80,-230 L64,0 L-64,0Z', STEEL) + el(0, -230, 80, 16, '#8f9ab0') + path('M-50,-190 L-42,-30', w=8, col='#fff'), x, y, s)
random.seed(2)
put('expl.7.0', table(500) + tumbler(380, 500, 1.3) + ''.join(path(f'M{x},{y - 14} Q{x + 12},{y + 4} {x},{y + 10} Q{x - 12},{y + 4} {x},{y - 14}Z', WATER, 2.5) for x, y in ((330, 330), (360, 290), (410, 320), (440, 380), (350, 400), (395, 430), (320, 440), (430, 270), (385, 360), (345, 465), (425, 465))) + air([(60, 120, 170, 330, 14), (540, 120, 200, 260, 14)], 7) + arr(200, 320, 286, 340, WIND) + arr(560, 320, 474, 340, WIND) + big(140, 80, 'water vapour,', 30, WIND) + big(640, 80, 'you can’t see it', 30, WIND) + big(400, 560, 'cold steel tumbler with drops on the outside', 32))
# card 9
def body(extra='', o2=True):
    b = path('M230,600 L230,420 Q230,330 330,318 L470,318 Q570,330 570,420 L570,600Z', '#f0b58a') + path('M356,330 L356,250 L444,250 L444,330', '#f0b58a') + circ(400, 160, 112, '#f0b58a') + f'<path d="M289,150 A112,112 0 0 1 511,150 Q400,90 289,150Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>' + dot(362, 160, 7) + dot(438, 160, 7) + path('M392,178 Q400,200 408,178', w=4) + path('M376,214 q24,12 48,0', w=5)
    b += path('M400,196 L400,390', w=22, col='#7fb7e0') + path('M400,385 L350,425 M400,385 L450,425', w=18, col='#7fb7e0')
    return b + path('M382,395 Q300,360 282,470 Q270,560 300,572 Q370,570 384,530Z', '#ef8f95') + path('M418,395 Q500,360 518,470 Q530,560 500,572 Q430,570 416,530Z', '#ef8f95') + path('M400,385 L338,450 M400,385 L462,450', w=14, col='#7fb7e0') + extra
put('expl.8', body() + big(655, 190, 'nose', 32) + lab(610, 184, 414, 190) + big(680, 320, 'windpipe', 32) + lab(600, 312, 410, 300) + big(690, 480, 'lungs', 32) + lab(640, 472, 522, 480) + arr(160, 250, 372, 198, WIND, 9) + big(110, 290, 'air goes in', 32, WIND))
put('expl.8.0', circ(250, 290, 190, '#fbd7d9') + circ(250, 290, 176, '#fff') + ''.join(dot(x, y, 12, '#58b05a') for x, y in ((180, 200), (250, 170), (190, 290), (270, 260), (230, 380), (310, 210), (150, 360))) + ''.join(dot(x, y, 12, CO2) for x, y in ((320, 400), (270, 430), (170, 440))) + rect(226, 20, 48, 86, '#fff') + f'<rect x="230" y="60" width="40" height="70" fill="#fff"/>'
    + path('M560,20 Q380,160 400,300 Q420,440 560,590 L700,590 Q540,440 520,300 Q500,160 680,20Z', '#d85a5a') + ''.join(dot(x, y, 12, '#58b05a') for x, y in ((470, 190), (490, 130), (450, 250))) + ''.join(dot(x, y, 12, CO2) for x, y in ((470, 420), (510, 480), (550, 540))) + arr(340, 250, 440, 250, O2, 9) + arr(462, 370, 346, 370, CO2, 9) + big(250, 540, 'tiny air bag', 32) + big(648, 300, 'blood', 36) + dot(610, 380, 12, '#58b05a') + big(634, 390, 'oxygen', 28, INK, 'start') + dot(610, 430, 12, CO2) + big(634, 440, 'carbon', 28, INK, 'start') + big(634, 470, 'dioxide', 28, INK, 'start') + big(110, 50, 'very thin', 30) + big(110, 84, 'wall', 30) + lab(120, 96, 128, 142))
def strip(y, o, c):
    b = ''; n = 100 - o - c
    for i in range(100): b += dot(60 + 28 * (i % 25), y + 28 * (i // 25), 11, N2 if i < n else '#58b05a' if i < n + o else CO2)
    return b
put('expl.8.1', big(400, 60, 'breathed in: 100 particles', 34) + strip(95, 21, 0) + big(400, 270, 'breathed out: 100 particles', 34) + strip(305, 16, 4) + dot(60, 470, 14, '#58b05a') + big(90, 480, 'oxygen: 21 in, 16 out', 30, INK, 'start') + dot(60, 520, 14, CO2) + big(90, 530, 'carbon dioxide: almost none in, 4 out', 30, INK, 'start') + dot(60, 570, 14, N2) + big(90, 580, 'nitrogen and argon: the same', 30, INK, 'start'))
# card 10
put('expl.9.0', stomapic(big(160, 90, 'underside of a leaf', 30) + big(590, 306, 'a hole', 28) + lab(590, 318, 548, 362) + big(580, 560, 'very much bigger', 30)))
def leafbig(): return path('M180,400 Q210,180 470,150 Q640,150 690,210 Q640,360 480,410 Q320,450 180,400Z', GREEN) + path('M180,400 Q400,330 686,212', w=6, col='#3f7f35') + path('M180,400 L90,520', w=16, col='#3f7f35')
put('expl.9.1', sun(90, 90, 46) + leafbig() + ''.join(arr(140 + 50 * i, 130 - 14 * i, 250 + 70 * i, 230 - 24 * i, '#e0a11a', 7) for i in range(3)) + big(235, 50, 'light', 32, '#a8700a') + arr(440, 560, 440, 434, CO2, 12) + big(440, 592, 'carbon dioxide in', 30, CO2) + arr(600, 380, 690, 470, O2, 12) + big(660, 510, 'oxygen out', 32, O2) + arr(50, 590, 116, 506, '#2f7fd0', 12) + big(195, 570, 'water in', 30, '#2f7fd0') + big(430, 300, 'sugar', 40, '#fff'))
# card 11
put('expl.10', f'<rect x="400" width="400" height="600" fill="#26325c"/>' + sun(66, 66, 34) + path('M740,40 A44,44 0 1 0 770,110 A36,36 0 0 1 740,40Z', '#fff3c4') + pot(240, 490, 1.15) + pot(645, 490, 1.15) + arr(318, 210, 384, 120, O2, 18) + arr(56, 350, 168, 335, O2, 6) + big(290, 56, 'a lot of', 30, O2) + big(290, 88, 'oxygen out', 30, O2) + big(84, 400, 'a little', 27, O2) + big(84, 432, 'oxygen in', 27, O2) + arr(460, 350, 572, 335, '#8fe08a', 6) + big(484, 400, 'a little', 27, '#8fe08a') + big(484, 432, 'oxygen in', 27, '#8fe08a') + big(200, 560, 'by day', 36) + big(600, 560, 'by night', 36, '#fff'))
def soil(x, wet):
    cid = f's{x}'; b = f'<clipPath id="{cid}"><rect x="{x}" y="130" width="340" height="360"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="130" width="340" height="360" fill="{WATER if wet else "#fff"}"/>'; random.seed(6)
    for j in range(7):
        for i in range(7): b += f'<ellipse cx="{x + i * 62 + (30 if j % 2 else 0) + random.uniform(-4, 4):.0f}" cy="{135 + j * 60 + random.uniform(-4, 4):.0f}" rx="{random.uniform(24, 29):.0f}" ry="{random.uniform(22, 27):.0f}" fill="{MUD}" stroke="{INK}" stroke-width="3"/>'
    return b + path(f'M{x + 170},120 Q{x + 160},250 {x + 180},330 Q{x + 190},400 {x + 160},480', w=20, col='#f3e3c0') + path(f'M{x + 166},230 Q{x + 100},270 {x + 70},350 M{x + 180},320 Q{x + 240},350 {x + 270},420', w=12, col='#f3e3c0') + f'</g><rect x="{x}" y="130" width="340" height="360" fill="none" stroke="{INK}" stroke-width="5"/>'
put('expl.10.0', soil(35, False) + soil(425, True) + big(205, 60, 'air in the gaps', 34) + big(205, 100, '(white)', 28) + big(595, 60, 'water in every gap', 34) + big(595, 100, '(blue)', 28) + big(205, 540, 'the roots get oxygen', 30) + big(595, 540, 'the roots get hardly any', 30) + big(400, 585, 'brown: grains of soil. Cream: roots', 26))
# card 12 and the lotus steps
def lotus(flower=True):
    b = f'<rect y="230" width="800" height="200" fill="{WATER}"/><rect y="430" width="800" height="170" fill="{MUD}"/>' + thin(0, 230, 800, 230, '#2f7fd0', 4)
    b += path('M330,112 Q322,300 340,500', w=34) + path('M330,112 Q322,300 340,500', w=26, col='#8cc46e') + path('M326,120 Q318,300 335,496 M337,120 Q329,300 346,496', w=5, col='#fff')
    b += path('M190,110 Q330,70 470,110 Q400,150 330,140 Q250,150 190,110Z', GREEN) + el(340, 510, 200, 34, '#ead9ae') + ''.join(path(f'M170,{y} L510,{y}', w=7, col='#fff') for y in (500, 520)) + ''.join(path(f'M{x},542 q{-8},22 -2,44', w=5, col='#f3e3c0') for x in (210, 290, 380, 470))
    return b if not flower else b + path('M560,500 Q556,300 566,120', w=12, col='#6a9c50') + ''.join(g(path('M0,0 Q-26,-46 0,-92 Q26,-46 0,0Z', PINK), 566, 130, 1, r) for r in (-60, 60, -30, 30, 0))
put('expl.11.0', lotus() + ''.join(arr(*a, '#1d5fa8', 7) for a in ((250, 30, 268, 92), (330, 30, 330, 84), (410, 30, 392, 92), (380, 180, 380, 290), (380, 330, 382, 450))) + big(90, 60, 'air goes in', 30, '#1d5fa8') + big(90, 94, 'at the leaf', 30, '#1d5fa8') + big(130, 290, 'hollow tubes', 30) + big(130, 322, 'in the stalk', 30) + lab(225, 300, 316, 300) + big(650, 484, 'stem in', 30, '#fff') + big(650, 518, 'the mud', 30, '#fff') + lab(590, 500, 540, 508) + big(700, 340, 'water', 30), '#eef6fc')
def mang():
    b = f'<rect y="0" width="800" height="380" fill="#dbeefb"/><rect x="560" y="360" width="240" height="60" fill="{WATER}"/>' + path('M-5,390 Q300,370 600,400 L805,430 L805,605 L-5,605Z', MUD)
    b += path('M250,400 Q262,250 240,180', w=36, col='#7a5535') + ''.join(circ(x, y, r, '#4f8f45') for x, y, r in ((150, 150, 70), (240, 100, 84), (340, 150, 72), (240, 190, 64))) + path('M60,490 Q250,450 440,490 T780,500', w=18, col='#c9a06c') + path('M250,392 Q250,440 250,470', w=26, col='#c9a06c')
    random.seed(8)
    for x in range(60, 620, 42):
        h = random.uniform(50, 85); top = 392 - h * .9 + (x - 300) * .02
        if abs(x - 250) > 30: b += path(f'M{x - 7},478 L{x - 6},{top + 12:.0f} Q{x},{top - 4:.0f} {x + 6},{top + 12:.0f} L{x + 7},478Z', '#c9a06c', 3)
    return b
put('expl.11.1', mang() + big(620, 230, 'breathing roots', 32) + lab(600, 244, 528, 322) + big(700, 350, 'sea, far out', 28) + big(400, 575, 'roots in the mud, with hardly any air', 30, '#fff') + arr(420, 260, 436, 318, '#1d5fa8', 6) + big(430, 250, 'air', 30, '#1d5fa8'))
put('spot.4', mang() + big(600, 200, 'mangrove tree with', 32) + big(600, 240, 'breathing roots', 32) + big(400, 575, 'mud, when the sea is low', 30, '#fff'))
put('setup.a5.2', lotus() + big(130, 50, 'leaf in the air', 30) + lab(180, 62, 224, 92) + big(120, 300, 'stalk', 32) + lab(165, 292, 316, 292) + big(660, 484, 'thick stem', 30, '#fff') + lab(580, 486, 536, 502) + big(660, 560, 'roots', 30, '#fff') + lab(615, 554, 478, 566) + big(700, 340, 'water', 30) + big(90, 470, 'mud', 32, '#fff'), '#eef6fc')
def blank(x, y, n): return rect(x, y, 200, 44, '#fff', 4) + big(x - 24, y + 34, str(n), 34)
put('ws.ws-challenge.12', lotus(False) + blank(595, 40, 1) + lab(555, 62, 466, 104) + blank(50, 180, 2) + lab(250, 200, 313, 200) + blank(50, 330, 3) + lab(250, 352, 327, 352) + blank(595, 480, 4) + lab(558, 502, 540, 506), '#eef6fc')
# card 13
def ear(x, y, s=1): return sc(path('M0,-80 Q70,-90 70,-20 Q66,30 30,50 Q24,90 -4,80 Q-20,60 -16,0 Q-24,-60 0,-80Z', SKIN) + path('M14,-50 Q50,-50 46,-14 Q40,16 14,22', w=5), x, y, s)
put('expl.12', table(510) + tumbler(190, 510, 1.1) + tube([(330, 110), (282, 250)], 12, STEEL) + el(276, 268, 18, 28, STEEL, 20) + ''.join(path(f'M{300 + 75 * i},{330 - 60 - 12 * i} Q{330 + 75 * i},{340} {300 + 75 * i},{410 + 12 * i}', w=7, col=WIND) for i in range(5)) + ear(700, 340, 1.1) + big(540, 130, 'the shaking goes', 30, WIND) + big(540, 166, 'through the air', 30, WIND) + big(190, 565, 'steel tumbler', 32) + big(320, 90, 'spoon', 32) + big(710, 480, 'ear', 32))
put('expl.12.0', table(500, '#9cbf78') + ''.join(circ(x, y, r, '#8d93a6') for x, y, r in ((90, 110, 50), (150, 80, 60), (215, 110, 50))) + poly([(150, 150), (110, 260), (150, 260), (116, 400), (206, 226), (162, 226), (196, 150)], '#ffd84d') + rect(620, 380, 130, 120, '#f0b58a', 3) + poly([(600, 380), (685, 310), (770, 380)], RED) + rect(665, 430, 40, 70, '#8a5a34', 2) + arr(240, 300, 600, 300, '#e0a11a', 12) + big(420, 274, 'light: almost at once', 30) + carr('M240,430 q24,-26 48,0 t48,0 t48,0 t48,0 t48,0 t48,0 t48,0', (586, 434), 20, WIND, 7) + big(420, 380, 'sound: about 3 seconds', 30, WIND) + big(420, 578, 'about 1 kilometre', 32) + thin(160, 530, 680, 530) + thin(160, 518, 160, 542) + thin(680, 518, 680, 542), '#dfe6f0')
# card 14
def win(x, y, op=True): return rect(x, y, 110, 150, '#bfe3f5', 4) + thin(x + 55, y, x + 55, y + 150) + (poly([(x, y), (x - 44, y - 26), (x - 44, y + 176), (x, y + 150)], '#dff0fa') + poly([(x + 110, y), (x + 154, y - 26), (x + 154, y + 176), (x + 110, y + 150)], '#dff0fa') if op else '')
put('expl.13', rect(40, 60, 720, 450, '#fbf1d3', 6) + table(510) + win(110, 180) + win(580, 180) + kid(400, 300, [[(-46, 34), (-60, 90), (-54, 130)], [(46, 34), (60, 90), (54, 130)]], s=.78) + arr(180, 400, 320, 400, '#1f6fb5', 12) + arr(480, 400, 620, 400, CO2, 12) + big(200, 450, 'fresh air comes in', 30, '#1f6fb5') + big(600, 450, 'old air goes out', 30, CO2) + big(400, 110, 'two open windows', 32))
put('expl.13.0', rect(40, 90, 440, 420, '#fbf1d3', 6) + table(510) + win(80, 160, False) + path('M190,470 L330,470 L310,510 L210,510Z', '#8a5a34') + ''.join(circ(x, y, 15, INK) for x, y in ((220, 460), (250, 452), (282, 452), (306, 462))) + path('M220,444 Q214,400 244,370 Q246,400 262,404 Q270,384 288,366 Q318,414 304,444Z', '#f28c28') + thin(170, 340, 350, 520, RED, 14) + thin(350, 340, 170, 520, RED, 14) + big(260, 60, 'closed room', 32) + rect(440, 250, 50, 260, '#8a5a34', 3) + kid(620, 300, [[(-46, 34), (-20, 90), (10, 110)], [(46, 34), (90, 70), (110, 30)]], legs='walk', s=.78, mouth='flat') + arr(560, 198, 720, 198, O2, 12) + big(640, 160, 'go outside', 34, O2) + big(260, 565, 'never burn coal or wood in here', 30, RED))
# card 15
def pan(n): return 18 + n * 260
def sea(x, top, f): return f'<rect x="{x + 2}" y="{top}" width="240" height="{490 - top}" fill="{f}"/>'
put('expl.14', rect(pan(0), 90, 244, 400, '#f0a45e', 4) + sea(pan(0), 330, '#4f7f86') + ''.join(el(pan(0) + x, y, 34, 9, '#6fae4a') for x, y in ((60, 360), (140, 390), (190, 350), (90, 430), (180, 450))) + rect(pan(1), 90, 244, 400, '#cfd9df', 4) + sea(pan(1), 330, '#5f9fc0') + ''.join(rect(pan(1) + 30, 220 + i * 26, 110 + i * 14, 26, ('#a8463a', '#7c808c')[i % 2], 2) for i in range(6)) + rect(pan(2), 90, 244, 400, '#9fd0f2', 4) + sea(pan(2), 380, '#4a9fd6') + path(f'M{pan(2) + 2},400 Q{pan(2) + 90},320 {pan(2) + 170},400Z', '#9cbf78') + tree(pan(2) + 70, 372, .8) + tree(pan(2) + 130, 384, .6)
    + big(140, 60, 'very long ago', 30) + big(400, 60, 'later', 30) + big(660, 60, 'today', 30) + big(140, 530, 'almost no oxygen', 27) + big(140, 562, 'in the air', 27) + big(400, 530, 'oxygen makes', 27) + big(400, 562, 'iron rust', 27) + big(660, 530, 'about one-fifth', 27) + big(660, 562, 'is oxygen', 27) + big(140, 480, 'green: tiny beings', 24, '#fff'))
rock = 'M120,200 Q200,110 400,120 Q620,110 690,230 Q720,360 640,450 Q420,520 200,460 Q90,360 120,200Z'
put('expl.14.0', f'<clipPath id="rk"><path d="{rock}"/></clipPath><g clip-path="url(#rk)">' + ''.join(path(f'M80,{100 + i * 42} Q260,{70 + i * 42} 400,{104 + i * 42} T740,{96 + i * 42} L740,{140 + i * 42} Q560,{170 + i * 42} 400,{146 + i * 42} T80,{142 + i * 42}Z', ('#a8463a', '#7c808c')[i % 2], 2) for i in range(10)) + '</g>' + path(rock, w=6) + big(160, 70, 'red: rusty iron', 32, '#a8463a') + lab(190, 84, 240, 186) + big(620, 70, 'grey: other layers', 32) + lab(600, 84, 560, 196) + big(400, 560, 'a striped rock from a very old sea', 32))

# the story
put('story.2', table(540) + glass(230, 540, 330, 400, f'<rect x="230" y="140" width="330" height="400" fill="#fff"/>' + water(230, 540, 330, 400)[:-2].replace(f'y="140"', 'y="330"').replace('height="400"', 'height="210"') + '/>' + ''.join(g(el(0, 0, 30, 10, '#fff8e6'), 262 + (i % 5) * 66 + (22 if (i // 5) % 2 else 0), 522 - (i // 5) * 31, 1, (17 * i) % 60 - 30) for i in range(60) if 262 + (i % 5) * 66 + (22 if (i // 5) % 2 else 0) < 536)) + bubbles([(300, 300), (350, 246), (420, 284), (470, 220), (380, 180), (500, 300)], 9) + path('M560,40 L640,20 L660,90 L575,104Z', STEEL) + path('M562,50 Q520,70 512,150', w=12, col=WATER) + big(670, 300, 'bubbles', 32) + lab(600, 292, 514, 300) + big(670, 430, 'rice', 32) + lab(630, 422, 540, 430) + big(120, 420, 'water', 32) + lab(170, 412, 244, 412))
girl = lambda x, y, s=.9, a=None: kid(x, y, a or [[(-46, 34), (-60, 90), (-54, 130)], [(46, 34), (60, 90), (54, 130)]], skin=SKIN2, top='#3fa79a', legs='stand', s=s)
def boy(x, y, s, mouth=''): return side(x, y, s, SKIN2, mouth=mouth, top='#5b8fd6').replace(circ(-98, 30, 30, HAIR), '')
put('story.3', table(520) + bottle(440, 520, 1.15, n=18) + sc(balloon('small'), 440, 520, 1.15) + boy(180, 200, 1.05, 'o') + arr(300, 236, 392, 150, WIND) + girl(670, 250, 1.05) + big(180, 588, 'Arjun', 32) + big(670, 588, 'Kavya', 32))
put('story.4', table(520) + bottle(440, 520, 1.15, n=0) + sc(balloon('big'), 440, 520, 1.15) + boy(160, 190, 1.05) + tube([(200, 380), (236, 480), (290, 488)], 36, '#5b8fd6') + tube([(310, 488), (338, 488)], 12, SKIN2) + circ(302, 488, 19, SKIN2) + girl(670, 250, 1.05) + big(160, 588, 'finger on the hole', 32) + big(670, 588, 'Kavya', 32))
put('story.5', table(480) + path('M250,250 Q150,300 170,390 Q190,480 330,480 Q470,480 490,390 Q510,300 410,250Z', '#d9a441') + rect(228, 222, 204, 34, '#e6b95a', 10) + el(330, 222, 92, 16, '#fff8e6') + ''.join(path(f'M{x},480 Q{x + 6},250 {x + d},40', w=24) + path(f'M{x},480 Q{x + 6},250 {x + d},40', w=16, col='#8a5f8a') + path(f'M{x + d},44 q-50,-10 -90,40 M{x + d},44 q50,-10 90,40', w=7, col=GREEN) for x, d in ((600, 10), (660, 30))) + big(330, 545, 'the pot for the pongal', 32) + big(650, 545, 'sugarcane', 32))

# covers of the activities: the things and a question, never the result
def cover(b, t): return table(500) + b + big(400, 560, t, 34)
put('intro', table(470) + bottle(110, 470, .85, n=0) + glass(215, 470, 130, 190, chana(217, 470, 126, 180, 13)) + kid(490, 262, [[(-46, 34), (-60, 90), (-54, 130)], [(46, 34), (60, 90), (54, 130)]], s=.78) + pot(690, 470, .95) + big(400, 60, 'where is the air?', 44) + ''.join(q(x, 145, 56) for x in (110, 280, 490, 690)) + ''.join(big(x, 540, s, 32) for x, s in ((110, 'bottle'), (280, 'chana'), (490, 'you'), (690, 'plant'))))
put('flow.a1', cover(bottle(300, 500, 1.1, n=0) + g(path('M-20,-90 L-16,-50 Q-50,0 -30,50 Q0,84 30,50 Q50,0 16,-50 L20,-90Z', PINK) + rect(-28, -100, 56, 16, PINK, 7), 540, 380, 1, 60) + q(600, 200), 'can it grow in the bottle?'))
def straws(x, y, top, wy=None): return straw(x, top, y, wy)
def cup(x, y, w=220, h=260, wh=180, col='#f6d36b'): return glass(x, y, w, h, water(x, y, w, wh).replace(WATER, col))
put('flow.a2', cover(cup(190, 500) + g(straw(0, -150, 150), 560, 400, 1, 50) + q(600, 200), 'can one finger hold water?'))
spool = ''.join(el(0, -20 + 10 * i, 50, 14, '#e8a0a0') for i in range(6))
def ruler(x, y, w, n, s=1): return rect(x, y, w, 56, '#f8dc86', 4) + ''.join(thin(x + 20 + i * (w - 40) / n, y, x + 20 + i * (w - 40) / n, y + (24 if i % 5 == 0 else 14), INK, 3) for i in range(n + 1))
put('flow.a3', cover(kid(250, 190, [[(-46, 34), (-120, 50), (-170, 40)], [(46, 34), (120, 50), (170, 40)]], s=1.12, mouth='flat') + path('M196,264 Q250,284 304,264', w=8, col=RED) + sc(spool, 560, 330) + ruler(470, 420, 290, 15), 'how much bigger is a breath?'))
soda = lambda x, y, s=1, cap=True: bottle(x, y, s, '#dff0fa', 0, cap=cap) + sc(f'<rect x="-82" y="-230" width="164" height="60" fill="#fff" stroke="{INK}" stroke-width="3"/>' + big(0, -190, 'soda', 34), x, y, s)
put('flow.a4', cover(soda(230, 500, 1.1) + scale(560, 500, '? g') + q(560, 360), 'does a gas weigh something?'))
put('flow.a5', cover(rect(90, 340, 330, 110, '#ead9ae', 50) + el(410, 395, 30, 54, '#f6e9c8') + ''.join(thin(x, 342, x, 448, '#b89a5e', 4) for x in (200,)) + path('M500,400 L760,400 L720,500 L540,500Z', '#8fa0b8') + el(630, 400, 130, 26, WATER) + q(400, 240), 'what is inside a lotus stem?'))
def things(dy=0):
    sp = rect(60, 130 + dy, 130, 90, '#f2d050', 14) + ''.join(dot(x, y + dy, 7, '#b8922a') for x, y in ((90, 160), (130, 190), (160, 155), (100, 200), (150, 205)))
    return sp + path(f'M250,{220 + dy} L250,{160 + dy} Q235,{130 + dy} 270,{126 + dy} L350,{126 + dy} Q385,{130 + dy} 370,{160 + dy} L370,{220 + dy}Z', '#e6b06a') + path(f'M430,{220 + dy} Q440,{130 + dy} 500,{130 + dy} Q560,{140 + dy} 570,{220 + dy}Z', '#6a4428') + rect(620, 140 + dy, 130, 80, '#c0573b', 4)
def things2(y): return rect(90, y - 70, 130, 70, '#3fa79a', 8) + thin(96, y - 46, 214, y - 46) + thin(96, y - 24, 214, y - 24) + el(330, y - 30, 40, 24, STEEL) + tube([(372, y - 30), (470, y - 30)], 8, STEEL) + el(600, y - 34, 70, 38, '#8f8f98')
names = ''.join(big(x, 262, t, 26) for x, t in ((125, 'sponge'), (310, 'bread'), (500, 'dry soil'), (685, 'brick'))) + ''.join(big(x, 412, t, 26) for x, t in ((155, 'cloth'), (380, 'spoon'), (600, 'stone')))
put('flow.a6', rect(30, 90, 740, 350, PAPER, 14) + things() + things2(370) + names + big(400, 62, 'air inside, or no air inside?', 36) + path('M230,480 L570,480 L510,580 L290,580Z', '#8fa0b8') + el(400, 480, 170, 24, WATER))
bag = lambda x, y, w=270: path(f'M{x - w / 2},{y} Q{x - w / 2 - 8},{y - 20} {x - w / 2 + 10},{y - 22} L{x + w / 2 - 10},{y - 22} Q{x + w / 2 + 8},{y - 20} {x + w / 2},{y}Z', '#e4eef5')
def c1things(): return bag(220, 480) + big(220, 430, 'strong bag', 28) + g(straw(0, -90, 90, None), 470, 455, 1, 80) + big(470, 410, 'straw', 28) + books(660, 490, 4, 180) + big(660, 350, 'books', 28) + circ(410, 320, 40, '#f6c744') + circ(410, 320, 22, '#f3ead6') + big(410, 262, 'tape', 28)
put('flow.c1', table(490) + c1things() + q(170, 300) + big(400, 560, 'can your breath lift the books?', 34))
put('setup.c1.0', table(490) + c1things() + big(400, 80, 'how could you do it?', 36) + big(400, 130, 'think of two ways', 32))
put('setup.c1.2', rect(70, 90, 660, 420, PAPER, 12) + big(400, 150, 'How many books?', 36) + big(110, 250, 'before my change:', 32, INK, 'start') + rect(480, 210, 180, 60, '#fff', 6) + big(110, 350, 'what I changed:', 32, INK, 'start') + thin(400, 356, 680, 356) + big(110, 450, 'after my change:', 32, INK, 'start') + rect(480, 410, 180, 60, '#fff', 6))
put('flow.c2', cover(bottle(260, 500, 1.1, WATER, 0, cap=True) + bucket(560, 430, 1.3) + q(600, 210), 'how fast can you empty it?'))
put('setup.c2.1', rect(330, 70, 440, 470, PAPER, 12) + big(450, 125, 'my way', 32) + big(670, 125, 'seconds', 32) + thin(330, 150, 770, 150) + thin(580, 70, 580, 540) + ''.join(thin(330, 150 + 97 * i, 770, 150 + 97 * i) for i in (1, 2, 3)) + big(450, 210, 'straight down', 28) + ''.join(big(450, 210 + 97 * i, '?', 40, RED) for i in (1, 2, 3)) + bottle(160, 320, .78, WATER, 0, cap=True) + bucket(160, 490, .9))
put('setup.c2.2', ''.join(rect(70, 110 + 110 * i, 170 + 140 * i, 64, c, 8) + rect(260 + 140 * i, 114 + 110 * i, 110, 56, '#fff', 6) + big(394 + 140 * i, 152 + 110 * i, 's', 30) for i, c in enumerate((GREEN, '#f6c744', OR))) + big(400, 62, 'shortest time first', 34) + big(400, 480, 'write your own seconds', 30) + big(400, 540, 'in the white boxes', 30))
def e1glass(x, kind, tape=True, y=500, h=300, w=190):
    if kind == 'water': b = water(x, y, w, h - 60)
    else: b = chana(x + 3, y - 2, w - 6, h - 62, *{'chana': (18, BROWN), 'moong': (9, '#6b9a3a'), 'mustard': (4.6, '#4a3020')}[kind])
    return glass(x, y, w, h, f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#fff"/>' + b, y - h + 60 if tape else None)
put('flow.e1', cover(e1glass(160, 'chana') + e1glass(460, 'water') + big(255, 180, 'full?', 40) + q(710, 380), 'how much water still goes in?'))
def heap(x, y, r, f):
    b = ''; n = int(150 / (2 * r)); j = 0
    while n > 0:
        b += ''.join(f'<circle cx="{x + (i - (n - 1) / 2) * 2 * r:.1f}" cy="{y - r - j * r * 1.7:.1f}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{3 if r > 12 else 1.5}"/>' for i in range(n)); n -= 1 if r > 12 else 2; j += 1
    return b
put('setup.e1.1', heap(150, 190, 17, BROWN) + heap(400, 190, 9, '#6b9a3a') + heap(650, 190, 4.5, '#4a3020') + big(150, 232, 'chana', 32) + big(400, 232, 'moong', 32) + big(650, 232, 'mustard seeds', 32) + grid(40, 270, [190, 190, 190, 150], 74, ['grain', 'my guess', 'drop in cm', 'bubbles?'], ['chana', 'moong', 'mustard'], 28))
put('setup.e1.4', grid(40, 120, [190, 190, 190, 150], 100, ['grain', 'my guess', 'drop in cm', 'bubbles?'], ['chana', 'moong', 'mustard'], 30) + big(400, 70, 'are your three numbers close?', 34))
put('setup.e1.2', table(540) + thin(400, 20, 400, 600, INK, 4) + e1glass(60, 'chana', y=520, h=250, w=170) + big(145, 582, 'glass A', 28) + g(glass(0, 0, 150, 220, water(0, 0, 150, 212), -160), 337, 155, 1, -110) + path('M134,232 Q122,260 122,318', w=10, col='#5fb0e0') + big(315, 250, '1. pour', 32) + big(315, 400, 'stop at', 28) + big(315, 434, 'the tape', 28) + lab(290, 376, 240, 338)
    + glass(450, 530, 170, 300, f'<rect x="450" y="230" width="170" height="300" fill="#fff"/>', 290) + rect(650, 272, 60, 250, '#f8dc86', 4) + ''.join(thin(650, 290 + 30 * i, 672, 290 + 30 * i, INK, 3) + big(692, 299 + 30 * i, str(i), 24) for i in range(0, 8)) + big(600, 70, '2. measure from', 30) + big(600, 108, 'the tape down', 30) + big(600, 146, 'to the water', 30) + big(535, 582, 'glass B', 28) + big(535, 440, '?', 90, RED))
put('flow.e2', big(400, 70, 'which one can you push in further?', 36) + syringe(190, 200, 10, n=16) + syringe(190, 420, 10, True) + big(60, 150, 'air', 34) + big(66, 366, 'water', 34) + arr(790, 200, 650, 200) + arr(790, 420, 650, 420) + q(400, 590, 80))
def esy(liquid): return syringe(230, 300, 10, liquid, n=16) + tip_finger(156, 300, .95) + g(hand(0, 0), 664, 300, .8, 180) + big(110, 180, 'finger on', 30) + big(110, 214, 'the tip', 30) + big(700, 190, 'push', 34) + arr(740, 222, 650, 222) + big(400, 110, 'full of ' + ('water' if liquid else 'air'), 36) + big(400, 500, 'what number do you get to?', 34)
put('setup.e2.1', esy(False)); put('setup.e2.2', esy(True))
still = [[(-46, 34), (-54, 90), (-48, 130)], [(46, 34), (54, 90), (48, 130)]]
put('setup.e2.3', big(400, 50, 'air: far apart', 34) + ''.join(kid(x, 130, still, SKIN if i % 2 else SKIN2, c, s=.55) for i, (x, c) in enumerate(((90, OR), (300, '#3fa79a'), (510, BL), (715, '#e8a0a0')))) + thin(20, 300, 780, 300, INK, 4) + big(400, 350, 'water: shoulder to shoulder', 34) + ''.join(kid(x, 430, still, SKIN if i % 2 else SKIN2, c, s=.55) for i, (x, c) in enumerate(((298, OR), (366, '#3fa79a'), (434, BL), (502, '#e8a0a0')))))
# the other steps
def room(): return path('M180,150 L620,150 L620,420 L180,420Z', '#fbf1d3') + poly([(180, 420), (620, 420), (740, 540), (60, 540)], '#dcc194') + poly([(180, 150), (60, 60), (60, 540), (180, 420)], '#f3e3bd') + rect(440, 210, 110, 110, '#bfe3f5', 4) + thin(495, 210, 495, 320)
put('setup.p1.0', room() + arr(400, 520, 90, 520) + arr(400, 520, 710, 520) + arr(210, 290, 210, 170) + arr(210, 290, 210, 410) + arr(700, 470, 648, 418) + arr(700, 470, 760, 530) + big(400, 580, 'length', 36) + big(290, 300, 'height', 36) + big(738, 430, 'width', 32))
put('flow.p1', room() + air([(200, 170, 220, 230, 24), (450, 340, 150, 60, 6)], 5) + scale(660, 590, '? kg') + big(400, 40, 'how heavy is the air in a room?', 34))
put('setup.a2.0', table(500) + cup(290, 500, 220, 260, 190) + straw(400, 150, 490, 314) + down_finger(400, 146, .9) + big(610, 130, 'finger tight on top', 30) + lab(490, 122, 424, 134) + arr(620, 400, 620, 250) + big(700, 330, 'then lift', 30) + big(400, 560, 'what will the water do?', 34))
put('setup.a2.1', table(500) + cup(290, 500, 220, 220, 180) + straw(400, 110, 280) + down_finger(400, 106, .75) + big(615, 80, 'finger on top first', 30) + lab(492, 76, 420, 92) + arr(620, 220, 620, 380) + big(712, 310, 'then push', 30) + big(712, 344, 'down', 30) + big(400, 560, 'how high does the water go inside?', 34))
put('setup.a2.2', thief(330, 330, 1.2) + big(600, 60, 'opening for the thumb', 30) + lab(440, 52, 362, 32) + big(600, 500, 'small holes', 32) + lab(510, 490, 420, 456) + big(400, 575, 'thumb on top, then into water: what happens?', 31))
put('setup.a3.2', kid(400, 190, [[(-46, 34), (-112, 84), (-38, 112)], [(46, 34), (112, 84), (38, 112)]], s=1.2) + big(660, 310, 'hands on', 32) + big(660, 348, 'your ribs', 32) + lab(585, 318, 462, 324) + big(400, 590, 'breathe in and out, slowly', 32))
put('setup.a6.2', rect(60, 90, 680, 440, PAPER, 12) + thin(400, 90, 400, 530) + thin(60, 170, 740, 170) + big(230, 142, 'Bubbles came out', 32) + big(570, 142, 'No bubbles', 32) + ''.join(thin(90, 230 + 60 * i, 370, 230 + 60 * i, '#9fb3c6') + thin(430, 230 + 60 * i, 710, 230 + 60 * i, '#9fb3c6') for i in range(5)))
pile = lambda x, y, f, n: ''.join(rect(x - 4 * i, y - 4 * i, 170, 220, f, 12) for i in range(n))
put('setup.g1.0', pile(120, 150, '#3fa79a', 5) + pile(500, 150, '#f2c14e', 3) + big(190, 250, 'things', 34, '#fff') + big(575, 250, 'challenges', 30) + big(200, 430, '24 cards', 34) + big(580, 430, '8 cards', 34) + big(400, 530, 'make two piles', 36))
ball = circ(210, 300, 100, '#fff') + poly([(210, 262), (246, 288), (232, 330), (188, 330), (174, 288)], INK) + ''.join(thin(210 + a, 300 + b, 210 + c, 300 + d, INK, 4) for a, b, c, d in ((0, -38, 0, -98), (36, -12, 94, -30), (22, 30, 60, 78), (-22, 30, -60, 78), (-36, -12, -94, -30)))
put('setup.g1.2', rect(70, 110, 280, 380, PAPER, 16) + ball + big(210, 450, 'a football', 32) + big(580, 200, 'air inside?', 38) + big(580, 300, 'where?', 38) + big(580, 400, 'how can we test it?', 34))
put('setup.g1.3', table(0) + rect(60, 110, 420, 360, PAPER, 14) + big(270, 300, 'no air inside', 40) + pile(560, 180, '#3fa79a', 6) + big(640, 460, 'all the cards', 30) + big(400, 550, 'which cards belong here?', 34))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

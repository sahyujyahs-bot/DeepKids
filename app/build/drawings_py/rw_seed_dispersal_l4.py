"""Drawings for How seeds travel, L4.  python3 app/build/drawings_py/rw_seed_dispersal_l4.py <out dir>"""
import math, os, random, sys
OUT = sys.argv[1]; sys.argv = [sys.argv[0], '/tmp/_sd4_unused']; os.makedirs(sys.argv[1], exist_ok=True); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, circ, dot, el, g, leaf, line, poly, wrap
from l45_h4 import clock, dashed, drop, path, rect, sun, thin
from l5_two_strands import big
random.seed(4)
SKY, GR, SOIL, WOOD, LF, DK, RED, BLUE, SEED, SAND, SEA = '#d3ecf8', '#a3cc74', '#a9794a', '#8a5a36', '#6bb04f', '#3f8a3c', '#a63a2e', '#2f7fc1', '#8a5427', '#ecd9a6', '#7cc4ee'
def put(k, b): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
def ar(x1, y1, x2, y2, c=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); h = 13 + w
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = [(x2, y2)] + [(bx + s * h * .55 * math.sin(a), by - s * h * .55 * math.cos(a)) for s in (1, -1)]
    return thin(x1, y1, bx, by, c, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{c}"/>'
def lab(x, y, s, x2, y2, size=26, a='middle', lx=None, ly=None): return thin(x if lx is None else lx, y + 10 if ly is None else ly, x2, y2, INK, 3) + big(x, y, s, size, INK, a)
def box(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 4)
def band(y, f, h=600): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{f}"/>' + thin(0, y, 800, y, INK, 4)
def sky(f=SKY): return f'<rect width="800" height="600" fill="{f}"/>'
def tree(x, y, s=1, f=LF, fruit=None):
    b = rect(-16, -150, 32, 150, WOOD, 3) + el(-62, -185, 70, 55, f) + el(62, -185, 70, 55, f) + el(0, -235, 85, 65, f) + f'<ellipse cx="0" cy="-190" rx="80" ry="45" fill="{f}"/>'
    if fruit: b += ''.join(el(a, c, 9, 12, fruit) for a, c in ((-90, -175), (-40, -215), (-20, -160), (30, -235), (50, -165), (95, -190), (5, -265)))
    return g(b, x, y, s)
def sprout(x, y, s=1, f=LF, h=45):
    return g(path(f'M0,0 L0,{-h}', 'none', 6, '#4f8f35') + leaf(-17, -h - 4, 18, 9, 25, f) + leaf(17, -h - 4, 18, 9, -25, f), x, y, s)
def mango(x, y, s=1): return g(el(0, 0, 17, 22, '#f2b233', 20), x, y, s)
def rajma(x, y, s=1, r=0): return g('<path class="o" d="M-15,-3 C-14,-13 12,-14 16,-3 C18,9 6,11 0,6 C-6,11 -17,9 -15,-3Z" fill="#a63a2e"/>', x, y, s, r)
def bulbul(x, y, s=1, fly=False, fruit=True):
    b = path('M52,8 L112,34 L104,48 L44,26Z', '#6b4a3a') + el(0, 0, 60, 32, '#b99a78', 10) + el(38, 20, 15, 9, '#d8402f', 20)
    b += path('M-20,-8 Q20,-70 58,-60 Q40,-20 20,6Z', '#7b5a42') if fly else path('M-20,-8 Q20,-14 50,14 Q16,20 -14,10Z', '#7b5a42')
    b += circ(-58, -24, 25, '#2a2733') + poly([(-62, -46), (-44, -72), (-38, -42)], '#2a2733') + el(-50, -12, 12, 8, '#fff') + poly([(-82, -26), (-106, -18), (-81, -14)], '#3b3b46') + dot(-64, -28, 5, '#fff') + dot(-65, -28, 2.5)
    if fruit: b += circ(-112, -14, 12, '#d8402f')
    if not fly: b += thin(-6, 30, -6, 50, INK, 4) + thin(10, 30, 10, 50, INK, 4)
    return g(b, x, y, s)
def hand(x, y, s=1, r=0, f='#a9714b'):  # a closed hand coming from above, fingertips at 0,0
    return g(f'<path class="o" d="M-16,0 C-34,-30 -46,-58 -42,-92 L-46,-190 L40,-190 L42,-96 C48,-60 30,-30 14,-2 C8,-16 6,-22 0,-24 C-6,-20 -10,-10 -16,0Z" fill="{f}"/>' + thin(-4, -26, -14, -64, INK, 3) + thin(14, -34, 10, -68, INK, 3), x, y, s, r)
def clip(x, y, s=1, r=0): return g(path('M-10,-22 L-10,20 A10,10 0 0 0 10,20 L10,-26 A8,8 0 0 0 -5,-26 L-5,14 A5,5 0 0 0 5,14 L5,-14', 'none', 4, '#68707f'), x, y, s, r)
def winged(x, y, s=1):
    return g(poly([(-20, 0), (20, 0), (20, 100), (-20, 100)], '#fff') + poly([(-20, 0), (0, 0), (-50, -66), (-76, -46)], '#fff') + poly([(20, 0), (0, 0), (50, -66), (76, -46)], '#e9e4d4') + thin(-20, 78, 20, 78, INK, 2) + clip(0, 92, .9), x, y, s)
def ball(x, y, s=1): return g(poly([(-34, 4), (-24, -26), (4, -36), (30, -20), (36, 10), (14, 34), (-18, 30)], '#fff') + line([(-18, -10), (2, -4), (16, -18)], 2.5) + line([(-10, 16), (8, 8), (20, 18)], 2.5) + clip(0, 34, .7), x, y, s)
def bowl(x, y, w=300, h=150): return f'<path class="o" d="M{x-w/2},{y} Q{x-w/2+10},{y+h} {x},{y+h} Q{x+w/2-10},{y+h} {x+w/2},{y}Z" fill="#e6eaf0"/>' + el(x, y, w / 2, 26, SEA)
def table(cols, rows, x=40, y=110, w0=210, w=170, h=80, size=24, hh=80):
    b = ''
    for j, c in enumerate(cols):
        b += box(x + w0 + j * w, y, w, hh, '#fbe3a6') + ''.join(big(x + w0 + j * w + w / 2, y + hh / 2 + 9 + (n - (len(c) - 1) / 2) * 27, s, size) for n, s in enumerate(c))
    for i, r in enumerate(rows):
        yy = y + hh + i * h; b += box(x, yy, w0, h, '#fbe3a6') + ''.join(big(x + w0 / 2, yy + h / 2 + 9 + (n - (len(r) - 1) / 2) * 27, s, size) for n, s in enumerate(r)) + ''.join(box(x + w0 + j * w, yy, w, h) for j in range(len(cols)))
    return b
def ring(cx, cy, rx, ry): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#fff" stroke-width="8"/>'
def cross(cx, cy, s=26): return thin(cx - s, cy, cx + s, cy, '#fff', 9) + thin(cx, cy - s * .7, cx, cy + s * .7, '#fff', 9)
TILE = '#b56a45'

# intro
b = sky() + band(430, GR) + tree(330, 440, 1.55, DK, '#f2b233')
for _ in range(34): b += mango(random.gauss(330, 115), random.uniform(462, 560), .8)
b += g(el(0, 0, 16, 28, '#5a4636') + circ(0, -32, 14, '#7a5b40') + poly([(-12, -42), (-8, -58), (-2, -44)], '#7a5b40') + poly([(12, -42), (8, -58), (2, -44)], '#7a5b40') + path('M-12,-12 Q-60,-64 -118,-30 Q-96,-20 -90,-2 Q-68,-12 -58,8 Q-36,-8 -14,14Z', '#4a3a34') + path('M12,-12 Q60,-64 118,-30 Q96,-20 90,-2 Q68,-12 58,8 Q36,-8 14,14Z', '#4a3a34') + mango(0, 44, 1), 655, 190, 1) + big(655, 300, 'a fruit bat', 26)
put('hook', b)
put('spot.2', sky() + band(430, GR) + tree(250, 440, 1.4, DK, '#f2b233') + ''.join(mango(x, y, .8) for x, y in ((130, 480), (165, 520), (190, 470), (215, 505), (250, 545), (275, 480), (300, 520), (330, 475), (360, 530), (150, 555), (400, 490), (520, 520), (690, 500))) + big(250, 590, 'many', 28) + big(610, 570, 'only a few', 28))

# 0 chana
def half(x, s, germ): return g(f'<path class="o" d="M-90,10 C-100,-60 -40,-92 20,-84 C84,-76 108,-20 92,34 C76,86 0,98 -44,74 C-70,62 -86,44 -90,10Z" fill="#c08a4a"/><path class="o" d="M-76,10 C-84,-48 -34,-78 20,-70 C72,-64 94,-16 79,30 C65,72 0,84 -38,62 C-60,52 -73,38 -76,10Z" fill="#f4dfa0"/>' + (path('M-70,-8 C-60,-44 -34,-52 -14,-44 L-18,-34 C-34,-38 -48,-26 -56,-2Z', '#8cc85a', 3) if germ else ''), x, 310, s)
put('expl.0.0', big(400, 62, 'A chana seed, opened', 34) + half(230, 1.5, True) + half(570, 1.5, False) + lab(150, 150, 'tiny young plant', 168, 242, ly=160) + lab(570, 150, 'food store', 560, 250, ly=160) + big(400, 520, 'seed coat', 26) + thin(318, 502, 282, 448, INK, 3) + thin(482, 502, 522, 442, INK, 3) + big(400, 575, 'much bigger than real', 24))
# 1 bars
b = big(400, 50, 'How many mangoes lie on the ground?', 32) + thin(110, 480, 760, 480, INK, 5) + thin(110, 110, 110, 480, INK, 5)
for x, n, s in ((200, 60, 'under the'), (360, 25, '5 metres'), (520, 4, '10 metres'), (680, 0, '50 metres')):
    if n: b += rect(x - 50, 480 - n * 5.2, 100, n * 5.2, '#f2b233', 2)
    b += big(x, 480 - n * 5.2 - 14, str(n), 30) + big(x, 514, s, 24) + big(x, 542, 'branches' if n == 60 else 'away', 24)
put('expl.1.0', b + big(400, 588, 'Made-up numbers, to show the pattern', 24))
# 2 roots
b = sky() + band(300, SOIL) + rect(360, 40, 80, 270, WOOD, 3) + big(540, 40, "the parent's trunk", 26, INK, 'start') + thin(532, 32, 442, 70, INK, 3)
for d in ('M380,300 C330,360 200,350 60,420', 'M390,300 C360,400 250,430 130,540', 'M400,300 C400,400 380,480 390,585', 'M412,300 C440,400 540,440 660,545', 'M422,300 C480,360 620,350 750,425', 'M250,362 C210,400 190,440 180,500', 'M560,362 C600,400 610,440 600,500'): b += path(d, 'none', 17, INK) + path(d, 'none', 11, '#e2c08c')
for x in (70, 130, 190, 250, 310, 490, 550, 610, 670, 730): b += path(f'M{x},302 l-5,26 M{x},302 l6,22', 'none', 4, '#fff6e0') + sprout(x, 300, .9, '#b9cf74')
put('expl.2.0', b + big(190, 220, 'many seedlings', 26) + big(530, 578, "the parent's roots", 26) + thin(600, 552, 575, 462, INK, 3))
# 3
def beetle(x, y, s=1): return g(''.join(line([(a, 12), (a - 8, 34)], 4) for a in (-24, 0, 24)) + el(0, 0, 44, 26, '#3b2b2b') + circ(-46, 4, 17, '#57403a') + line([(-56, -8), (-76, -24)], 3) + thin(-6, -25, 4, 24, '#8a6a5a', 3) + dot(-52, 0, 3.5, '#fff'), x, y, s)
b = sky('#eef6e4') + band(380, GR) + g(rect(-45, -400, 90, 400, WOOD, 3), 70, 385) + big(130, 60, "the parent's trunk", 26, INK, 'start') + thin(125, 52, 95, 90, INK, 3)
b += ''.join(rajma(x, y, 1.3, r) for x, y, r in ((180, 410, 0), (215, 420, 30), (250, 408, -20), (200, 440, 60), (240, 448, 10), (275, 436, -40), (165, 445, 20), (222, 396, 80))) + beetle(355, 405, 1.2) + rajma(690, 432, 1.3, 20) + leaf(700, 408, 46, 20, -14)
put('expl.3.0', b + big(290, 520, 'found first', 30) + big(690, 520, 'missed', 30) + lab(345, 290, 'beetle', 355, 368, 28))
b = f'<rect width="800" height="600" fill="#cfe0a8"/>'; cols = ['#3f8a3c', '#6bb04f', '#8fb84a', '#2f7566', '#a8b85a', '#5b9a7a']; n = 0
for r in range(6):
    for c in range(8):
        x, y = 55 + c * 100 + (r % 2) * 40 - 10, 60 + r * 92; red = (r, c) in ((0, 1), (1, 6), (3, 3), (5, 0), (5, 6))
        b += circ(x, y, 40 + (n * 7) % 11, '#d8503c' if red else cols[(n * 5 + r) % 6]); n += 1
put('expl.3.1', b + rect(130, 548, 540, 48, '#fff6e0', 8) + big(400, 581, 'red: trees of one kind, standing far apart', 26))
b = big(400, 50, 'Far from the parent, fewer are found', 32) + band(430, GR) + tree(150, 440, 1.25, DK) + ''.join(sprout(x, 440, .8, '#b9b45a') for x in (250, 285, 320, 355)) + beetle(300, 462, .6) + sprout(660, 440, 1.7, LF, 55)
put('expl.3', b + big(300, 525, 'close together: beetles', 25) + big(300, 555, 'and mould find them', 25) + big(660, 540, 'alone: missed', 25))
# 4
b = ''
for i, (a, c) in enumerate((('a tree fell:', 'sunny gap'), ('after a flood:', 'new sandbank'), ('a landslide:', 'bare soil'))):
    x = 18 + i * 260; cx = x + 122; p = rect(x, 90, 244, 360, SKY, 0)
    if i == 0: p += rect(x, 360, 244, 90, GR, 0) + tree(x + 56, 370, .4, DK) + tree(x + 188, 370, .4, DK) + g(rect(-60, -12, 120, 24, WOOD, 4) + el(70, 0, 30, 24, '#9a9a52'), cx - 10, 410) + sun(cx + 10, 140, 24)
    if i == 1: p += rect(x, 240, 244, 210, SEA, 0) + el(cx, 350, 88, 42, SAND) + ''.join(path(f'M{x+a_},{y_} q14,-9 28,0 t28,0', 'none', 4, '#fff') for a_, y_ in ((20, 275), (150, 285), (30, 430), (160, 425)))
    if i == 2: p += path(f'M{x},{450} L{x},{330} L{x+150},{150} L{x+244},{230} L{x+244},450Z', DK) + path(f'M{x+120},{190} L{x+176},{176} L{x+200},448 L{x+40},448Z', '#b07a4a') + ''.join(circ(x + a_, y_, 9, '#8d6a4a') for a_, y_ in ((70, 430), (100, 420), (150, 435), (120, 440)))
    b += p + big(cx, 492, a, 26) + big(cx, 524, c, 26)
put('expl.4.0', big(400, 56, 'Where empty ground can open up', 34) + b)
def gull(x, y, s=1): return g(path('M0,0 Q-30,-46 -86,-34 Q-50,-14 -14,14Z', '#e9edf2') + path('M0,0 Q30,-46 86,-34 Q50,-14 14,14Z', '#e9edf2') + el(0, 8, 30, 13, '#fff') + circ(-30, 2, 11, '#fff') + poly([(-40, 0), (-56, 6), (-40, 8)], '#f0b03c') + dot(-33, 0, 2.5), x, y, s)
put('expl.4.1', sky() + band(400, SEA) + path('M120,430 C200,390 250,250 340,190 L380,210 L430,185 C520,260 600,390 690,430Z', '#3c3b42') + path('M430,430 C520,400 610,410 690,430Z', '#6b6660') + sprout(600, 418, .8) + gull(180, 130, 1) + gull(620, 110, .8) + big(400, 60, 'The new island Surtsey', 32) + big(390, 340, 'black rock and ash', 26, '#fff') + lab(640, 300, 'first plant', 606, 372, 26) + big(400, 530, 'sea', 28))
put('expl.4', f'<rect width="800" height="600" fill="{GR}"/>' + f'<path d="M0,140 C200,90 560,120 800,60 L800,500 C560,560 240,500 0,560Z" fill="{SEA}" stroke="{INK}" stroke-width="4"/>' + path('M170,330 C260,240 520,230 640,300 C560,390 290,410 170,330Z', SAND) + sprout(330, 335, .8) + sprout(460, 320, 1) + sprout(530, 345, .7) + big(400, 440, 'new sandbank in the river', 28) + big(400, 50, 'The first plants to arrive', 30))
# 5
def patch(x, f): return f
b = sky() + big(400, 50, 'Street trees in Montpellier', 32)
for x0, far in ((0, 0), (400, 1)):
    b += rect(x0 + 2, 400, 396, 200, '#b9bcc4', 0) + rect(x0 + 50, 400, 150, 90, SOIL, 0) + rect(x0 + 62, 90, 34, 315, WOOD, 3) + path(f'M{x0+150},400 L{x0+150},270', 'none', 6, '#4f8f35') + leaf(x0 + 132, 372, 22, 9, 20) + leaf(x0 + 168, 352, 22, 9, -20) + circ(x0 + 150, 262, 20, '#f2c93a')
b += el(190, 378, 8, 15, SEED) + ar(190, 290, 190, 350) + dashed([(580, 250), (640, 220), (700, 300), (712, 372)]) + g(el(0, 14, 5, 11, SEED) + ''.join(thin(0, 3, a, -22, '#fff', 3) for a in (-18, -9, 0, 9, 18)), 712, 374)
put('expl.5.0', b + big(125, 530, 'soil', 26) + big(300, 455, 'pavement', 26) + big(200, 575, 'heavy seed: lands in soil', 26) + big(525, 530, 'soil', 26) + big(706, 455, 'pavement', 26) + big(600, 575, 'light seed: on pavement', 26))
# 7
def tuft(x, y, s=1, c='#fff'):
    return g(''.join(thin(0, 0, 70 * math.sin(a), -70 * math.cos(a), '#8a94a6', 5) + thin(0, 0, 70 * math.sin(a), -70 * math.cos(a), c, 3) for a in [math.radians(k) for k in range(-80, 81, 16)]) + el(0, 30, 10, 30, SEED), x, y, s)
b = sky() + big(400, 50, 'The same wind, two seeds', 34) + band(500, GR) + dashed([(130, 130), (160, 230), (185, 350), (205, 480)]) + el(130, 130, 9, 20, SEED) + el(207, 488, 9, 16, SEED, 60)
b += dashed([(130, 130), (270, 180), (420, 270), (560, 380), (690, 470)], '#2f7fc1') + tuft(415, 262, .6) + tuft(700, 468, .6)
put('expl.7', b + ''.join(ar(20, y, 95, y, BLUE, 5) for y in (220, 260, 300)) + big(62, 345, 'wind', 26, BLUE) + big(215, 550, 'no hairs: near', 27) + big(640, 550, 'fine hairs: far', 27))
put('expl.7.1', big(400, 54, 'One tridax seed', 34) + tuft(400, 300, 2.4) + lab(690, 190, 'pappus', 545, 226, 28, lx=628, ly=188) + big(690, 226, '(fine hairs)', 24) + big(190, 410, 'the seed', 28) + thin(250, 400, 374, 380, INK, 3) + thin(460, 310, 460, 438, INK, 4) + thin(450, 310, 470, 310, INK, 4) + thin(450, 438, 470, 438, INK, 4) + big(480, 384, 'about 2 millimetres', 26, INK, 'start') + big(400, 565, 'much bigger than real', 24))
b = sky() + big(400, 50, 'Air around a dandelion seed', 34) + g(''.join(thin(0, 0, 150 * math.sin(a), -150 * math.cos(a) * .55 - 20, '#fff', 4) for a in [math.radians(k) for k in range(-80, 81, 10)]) + thin(0, 0, 0, 130, '#a9794a', 5) + el(0, 160, 13, 32, SEED), 400, 330)
b += ''.join(ar(400 + d, 560 if abs(d) < 60 else 500, 400 + d, 380 - (abs(d) < 60) * 0, BLUE, 5) for d in (-200, 200)) + ''.join(ar(400 + d, 420, 400 + d, 352, BLUE, 5) for d in (-100, -55, 55, 100))
for sg in (-1, 1): b += path(f'M{400+sg*40},165 a{34},26 0 1 {1 if sg>0 else 0} {sg*2},26', 'none', 6, '#d8503c') + ar(400 + sg * 46, 190, 400 + sg * 38, 192, '#d8503c', 4)
put('expl.7.2', b + big(630, 150, 'ring of', 26) + big(630, 180, 'swirling air', 26) + thin(560, 160, 490, 176, INK, 3) + big(650, 560, 'air moving past', 26, BLUE) + big(140, 300, 'hairs', 26) + thin(172, 292, 262, 282, INK, 3) + big(300, 520, 'seed', 26) + thin(330, 510, 386, 494, INK, 3))
# 8
b = sky() + band(330, SEA) + el(400, 320, 250, 165, '#a9794a') + ''.join(thin(400 + 246 * math.cos(a) * .97, 320 + 160 * math.sin(a) * .97, 400 + 172 * math.cos(a), 320 + 112 * math.sin(a), '#dcb27a', 4) for a in [k * math.pi / 24 for k in range(48)]) + el(400, 320, 158, 104, '#4a2f1e') + el(400, 320, 142, 90, '#fff') + el(400, 320, 96, 52, '#cfeaf8')
b += lab(130, 110, 'husk: threads and air', 235, 240, 27, 'start', 190, 120) + lab(620, 130, 'hard shell', 520, 250, 27, ly=140) + big(400, 328, 'coconut water', 25) + big(150, 560, 'white flesh', 27) + thin(215, 535, 310, 380, INK, 3) + big(650, 560, 'the sea', 28)
put('expl.8.0', b + big(400, 50, 'A coconut cut in half', 34))
put('expl.8', sky() + sun(690, 90, 36) + band(300, SEA) + path('M500,600 C540,470 640,420 800,410 L800,600Z', SAND) + ''.join(path(f'M{x},{y} q20,-12 40,0 t40,0', 'none', 5, '#fff') for x, y in ((60, 360), (400, 350), (90, 500), (330, 540), (620, 340))) + g(el(0, 0, 105, 70, '#b98a4e') + path('M-98,-20 Q0,-50 98,-20', 'none', 3) + path('M-100,14 Q0,40 100,14', 'none', 3) + el(-96, 0, 14, 22, '#7a5a34'), 260, 390) + f'<path d="M150,420 Q260,470 370,420 L370,470 L150,470Z" fill="{SEA}"/>' + ''.join(path(f'M{x},{y} q-6,-60 4,-110', 'none', 10, '#a9794a') + ''.join(path(f'M{x+4},{y-110} q{a},-36 {a*1.9},{c}', 'none', 9, DK) for a, c in ((-34, 20), (34, 20), (-22, -34), (22, -34), (-38, -6), (38, -6))) for x, y in ((650, 480), (740, 470))) + big(260, 250, 'a coconut in the husk, floating', 28) + big(660, 560, 'beach', 28))
b = big(400, 50, 'How a young mangrove travels', 34)
def rod(x, y, r=0, s=1): return g(path('M-7,0 L7,0 L10,110 L0,140 L-10,110Z', '#5fae4a') + leaf(-14, -12, 18, 7, 40) + leaf(14, -12, 18, 7, -40), x, y, s, r)
for i, t in enumerate((('1 hangs on', 'the parent'), ('2 drops', ''), ('3 floats', 'away'), ('4 roots', 'in the mud'))):
    x = 15 + i * 195; cx = x + 92; p = rect(x, 90, 185, 390, SKY, 0)
    if i < 3: p += rect(x, 390, 185, 90, SEA, 0)
    if i == 0: p += path(f'M{x},130 Q{cx},120 {x+185},150', 'none', 12, WOOD) + leaf(cx - 50, 115, 30, 13, -20) + leaf(cx + 50, 120, 30, 13, 20) + rod(cx, 165)
    if i == 1: p += rod(cx, 215) + ar(cx + 45, 220, cx + 45, 330)
    if i == 2: p += rod(cx + 50, 392, 90) + ar(cx - 40, 340, cx + 50, 340)
    if i == 3: p += rect(x, 350, 185, 130, '#8d6a4a', 0) + rod(cx, 240) + ''.join(path(f'M{cx},{372} q{a},20 {a*1.6},54', 'none', 5, '#f4dfc0') for a in (-30, -12, 12, 30)) + rect(x, 318, 185, 32, SEA, 0) + f'<rect x="{cx-9}" y="316" width="18" height="36" fill="#5fae4a"/>'
    b += p + big(cx, 520, t[0], 26) + big(cx, 550, t[1], 26)
put('expl.8.1', b + big(400, 590, 'not to scale', 23))
# 9
put('expl.9', sky('#eaf5df') + path('M0,470 Q400,420 800,480', 'none', 22, WOOD) + ''.join(leaf(x, y, 50, 20, r) for x, y, r in ((90, 420, -30), (690, 420, 30), (740, 510, 10), (60, 520, 10))) + ''.join(circ(x, y, 15, '#d8402f') + thin(x, y - 15, x + 4, y - 36, WOOD, 4) for x, y in ((600, 510), (640, 516), (150, 500))) + bulbul(430, 350, 2) + big(400, 60, 'A bulbul with a small red fruit', 34))
b = ''
W4 = ('1 eats the fruit', '2 flies away', '3 leaves a dropping', '4 a seed sprouts')
for i, t in enumerate(W4):
    x, y = 15 + (i % 2) * 392, 14 + (i // 2) * 293; p = rect(x, y, 378, 238, SKY, 0)
    if i == 0: p += path(f'M{x},{y+190} L{x+378},{y+176}', 'none', 14, WOOD) + bulbul(x + 200, y + 125, .95) + circ(x + 50, y + 210, 12, '#d8402f') + leaf(x + 320, y + 160, 34, 14, -20)
    if i == 1: p += bulbul(x + 210, y + 120, .95, True, False) + ar(x + 80, y + 190, x + 30, y + 190) + ar(x + 250, y + 200, x + 140, y + 200)
    if i > 1: p += rect(x, y + 168, 378, 70, '#c26b4a', 0) + thin(x, y + 200, x + 378, y + 200, INK, 3) + ''.join(thin(x + a, y + 168, x + a, y + 200, INK, 3) for a in (60, 160, 260, 340))
    if i == 2: p += bulbul(x + 200, y + 110, .95, False, False) + el(x + 300, y + 162, 24, 9, '#fff') + dot(x + 294, y + 161, 5, SEED) + dot(x + 306, y + 163, 5, SEED)
    if i == 3: p += sprout(x + 300, y + 168, 1.3) + el(x + 270, y + 164, 14, 5, '#fff')
    b += p + big(x + 189, y + 272, t, 28)
put('expl.9.0', b)
# 10
b = big(400, 54, 'The seed is as big as an egg', 34) + g('<path class="o" d="M0,-175 C50,-170 60,-90 92,-20 C130,70 80,160 0,160 C-80,160 -130,70 -92,-20 C-60,-90 -50,-170 0,-175Z" fill="#3f6b35"/><path class="o" d="M0,-155 C38,-150 46,-80 76,-14 C108,66 66,144 0,144 C-66,144 -108,66 -76,-14 C-46,-80 -38,-150 0,-155Z" fill="#e3e58a"/>' + circ(0, 60, 58, '#8a5427'), 250, 320, 1.15) + '<path class="o" d="M590,266 C636,266 654,340 654,372 C654,412 626,432 590,432 C554,432 526,412 526,372 C526,340 544,266 590,266Z" fill="#fbeedb"/>'
put('expl.10.0', b + big(250, 560, 'avocado, cut in half', 28) + big(590, 560, "a hen's egg", 28))
b = sky() + band(510, GR) + rect(610, 120, 44, 395, WOOD, 3) + el(640, 110, 130, 75, DK) + el(540, 150, 60, 42, DK) + ''.join(el(x, y, 15, 21, '#4d7a3a') for x, y in ((520, 190), (565, 195), (700, 190), (740, 170)))
b += g('<path class="o" d="M-60,0 C-96,-40 -116,-150 -60,-240 C-34,-290 20,-320 50,-318 C88,-330 112,-300 104,-282 C96,-268 70,-262 58,-262 C66,-236 62,-210 64,-196 L132,-262 L150,-244 L82,-160 C84,-100 84,-50 78,0 L20,0 L8,-56 L-10,0Z" fill="#9a7350"/>' + path('M-70,-40 C-120,-30 -150,-10 -170,0 L-50,0Z', '#9a7350') + dot(74, -302, 5) + ''.join(thin(146, -252, 160 + k, -272 + k, INK, 4) for k in (-6, 2, 10)), 330, 512, 1.12)
b += g(circ(0, -150, 17, '#a9714b') + rect(-17, -132, 34, 62, '#e8743b', 8) + rect(-15, -72, 13, 72, '#3a5a8a', 3) + rect(3, -72, 13, 72, '#3a5a8a', 3) + thin(-20, -122, -28, -78, '#a9714b', 9) + thin(20, -122, 28, -78, '#a9714b', 9), 90, 512, .98)
put('expl.10.1', b + big(95, 560, 'a person', 26) + big(330, 560, 'giant ground sloth', 28) + big(400, 46, 'Was this the carrier?', 32))
# 11
put('expl.11', big(400, 54, 'One hook, caught in one loop', 34) + ''.join(path(f'M{x},600 C{x-60},430 {x+10},330 {x+60},330 C{x+110},330 {x+150},440 {x+100},600', 'none', 20, INK) + path(f'M{x},600 C{x-60},430 {x+10},330 {x+60},330 C{x+110},330 {x+150},440 {x+100},600', 'none', 13, '#e79ab0') for x in (110, 530)) + path('M330,600 C250,420 330,290 410,290 C500,290 530,430 440,600', 'none', 22, INK) + path('M330,600 C250,420 330,290 410,290 C500,290 530,430 440,600', 'none', 15, '#e79ab0') + path('M430,90 L424,270 C420,340 366,346 362,300 L360,282', 'none', 24, INK) + path('M430,90 L424,270 C420,340 366,346 362,300 L360,284', 'none', 15, '#b58a4a') + lab(540, 170, 'hook of the bur', 446, 180, 28, 'start', 530, 164) + lab(640, 300, 'loop of wool', 505, 380, 28, 'middle', 620, 312) + big(150, 250, 'much bigger', 24) + big(150, 280, 'than real', 24))
# 14
def pod(x, y, s=1, r=0): return g('<path class="o" d="M-170,0 C-120,-26 120,-26 170,0 C120,26 -120,26 -170,0Z" fill="#7a5a34"/>' + ''.join(el(a, 0, 15, 12, '#8d6a3e') for a in range(-120, 121, 40)), x, y, s, r)
def twist(x, y, s=1, r=0, f='#7a5a34'):
    b = ''
    for k in range(6): b += poly([(k * 42 + 30, -24), (k * 42 + 54, -24), (k * 42 + 66, 24), (k * 42 + 42, 24)], '#e0c48c')
    for k in range(7): b += poly([(k * 42, 24), (k * 42 + 24, 24), (k * 42 + 54, -24), (k * 42 + 30, -24)], f)
    return g(b, x, y, s, r)
def open_pod(cx, cy, s=1): return g(twist(0, 0, 1, -28) + twist(0, 0, 1, 24) + circ(0, 0, 12, '#4f8f35'), cx, cy, s)
def moong(x, y): return el(x, y, 11, 8, '#5f8f2f', 20)
put('expl.14', big(400, 54, 'A dry moong pod', 34) + pod(200, 290, .95) + ar(372, 290, 430, 290) + open_pod(470, 290, .95) + ''.join(moong(x, y) for x, y in ((560, 130), (640, 250), (700, 330), (560, 460), (750, 210), (500, 180), (470, 420))) + big(200, 510, 'closed, and pulling tight', 27) + big(600, 525, 'open: halves twist,', 27) + big(600, 556, 'seeds fly out', 27))
put('spot.4', big(400, 60, 'A dry pod that has split', 34) + open_pod(230, 300, 1.3) + ''.join(moong(x, y) for x, y in ((180, 470), (320, 500), (250, 520), (700, 480))))
def layer(x, y, sl, f):
    b = poly([(x, y), (x + 260, y), (x + 260, y + 80), (x, y + 80)], f)
    for k in range(1, 11): b += thin(x + k * 24 - (6 if sl > 0 else 20) + 6, y + 76, x + k * 24 - 20 + (20 if sl > 0 else 0) + 8 - (0 if sl > 0 else 2), y + 4, '#6b4a2a', 3)
    return b
def lay2(x, y, sl, f):
    b = poly([(x, y), (x + 260, y), (x + 260, y + 84), (x, y + 84)], f)
    for k in range(6): a = x + 12 + k * 40; b += thin(a if sl > 0 else a + 34, y + 76, a + 34 if sl > 0 else a, y + 8, '#6b4a2a', 4)
    return b
put('expl.14.0', big(400, 54, 'The two layers of a pod wall', 34) + lay2(40, 150, 1, '#e8cf94') + lay2(40, 290, -1, '#c9a468') + big(170, 410, 'the fibres lie in', 26) + big(170, 440, 'different directions', 26) + ar(330, 262, 430, 262) + big(380, 240, 'dries', 26) + twist(450, 250, 1.05) + big(620, 340, 'both layers joined:', 26) + big(620, 370, 'the wall twists', 26) + big(400, 560, 'not to scale', 24))
# 15
put('expl.15.0', big(400, 54, 'One scale of a pine cone, from the side', 32) + rect(110, 180, 30, 250, '#7a4a2a', 3) + rect(140, 180, 30, 250, '#c9955a', 3) + rect(80, 430, 120, 50, WOOD, 4) + path('M510,430 C506,330 560,240 660,200 L674,226 C590,262 542,340 544,430Z', '#7a4a2a') + path('M544,430 C542,340 590,262 674,226 L690,256 C620,286 578,350 580,430Z', '#c9955a') + rect(490, 430, 120, 50, WOOD, 4) + ''.join(drop(x, 130, .7) for x in (90, 140, 190)) + sun(620, 130, 26) + lab(290, 250, 'inner layer', 128, 290, 25, 'start', 230, 244).replace('x="290"', 'x="236"') + big(236, 350, 'outer layer', 25, INK, 'start') + thin(230, 342, 160, 340, INK, 3) + big(140, 530, 'damp: scale is shut', 27) + big(600, 530, 'dry: outer layer is shorter,', 26) + big(600, 560, 'so the scale bends out', 26))
# 17
b = ''
for i, t in enumerate((('today', 'old trees, no young ones'), ('in about 200 years?', 'other kinds stand here'))):
    x = 12 + i * 394; b += rect(x, 80, 382, 400, SKY, 0) + rect(x, 400, 382, 80, GR, 0) + big(x + 191, 56, t[0], 30) + big(x + 191, 525, t[1], 26)
    if i == 0: b += ''.join(tree(x + a, 412, s, DK, '#d8503c') for a, s in ((98, .7), (284, .7))) + ''.join(circ(x + a, 440 + (a % 3) * 8, 9, '#8a3a2c') for a in (40, 70, 100, 130, 240, 270, 300, 330))
    else: b += ''.join(tree(x + a, 412, s, c) for a, s, c in ((68, .48, '#9fc35a'), (150, .6, '#7fb8a0'), (240, .46, '#9fc35a'), (308, .54, '#7fb8a0'))) + rect(x + 196, 405, 40, 22, WOOD, 4)
put('expl.17.0', b + big(400, 575, 'dark trees with red fruit: the kind hornbills carry', 25))
# 18
put('expl.18.0', big(400, 56, 'How long for 1,000 kilometres?', 34) + rect(60, 140, 680, 60, '#d8503c', 4) + big(400, 120, 'acorns only fall and roll: about 2,000,000 years', 27) + big(400, 300, 'what really happened: less than 10,000 years', 27) + rect(60, 320, 4, 60, '#4f8f35', 0) + ar(200, 430, 74, 372) + big(214, 446, 'this thin line is 10,000 years', 27, INK, 'start') + big(400, 540, 'The bars are drawn to the same scale.', 25))
# experiments
F = f'<rect width="800" height="600" fill="{TILE}"/>'
put('setup.e1.0', F + cross(400, 275) + ring(400, 275, 108, 102) + ring(400, 275, 270, 255) + thin(400, 275, 508, 275, '#ffd84a', 6) + thin(400, 275, 209, 455, '#ffd84a', 6) + big(456, 258, '2', 32) + big(276, 360, '5', 32) + rect(150, 556, 500, 42, '#fff6e0', 6) + big(400, 586, 'yellow thread: 2 and 5 hand-spans', 26))
put('setup.e1.2', F + rajma(210, 300, 2.4, 20) + rajma(560, 300, 2.4, -20) + line([(210, 300), (560, 300)], 5, 'stroke="#ffd84a"') + hand(210, 286, .9, -8) + hand(560, 286, .9, 8) + rect(150, 430, 500, 100, '#fff6e0', 8) + big(400, 470, 'thread: 1 hand-span long', 28) + big(400, 508, 'Is another seed closer than this?', 27))
put('setup.e1.3', big(400, 56, 'Your table', 36) + table([('inner', 'ring'), ('between', 'the rings'), ('outside',)], [('hard floor:', 'fallen'), ('hard floor:', 'left'), ('cloth:', 'fallen'), ('cloth:', 'left')], 40, 90, 210, 170, 96))
put('setup.e1.4', F + ring(400, 290, 280, 260) + rect(276, 110, 248, 360, '#8fb0e8', 6) + thin(276, 130, 524, 130, INK, 2) + thin(276, 120, 524, 120, INK, 2) + cross(400, 290) + ring(400, 290, 112, 104) + rect(20, 20, 236, 76, '#fff6e0', 6) + big(138, 50, 'bedsheet, folded', 25) + big(138, 82, 'in four', 25) + thin(256, 70, 300, 150, INK, 3) + rect(560, 530, 230, 60, '#fff6e0', 6) + big(675, 568, 'ring on the floor', 25) + thin(640, 530, 610, 460, INK, 3))
put('setup.e2.0', big(140, 60, 'cut 6 cm', 28) + rect(100, 120, 80, 240, '#fff', 2) + thin(140, 120, 140, 240, '#d8503c', 5) + thin(100, 320, 180, 320, INK, 3) + big(140, 400, 'strip: 4 cm wide,', 24) + big(140, 430, '12 cm long', 24) + ar(210, 240, 280, 240) + big(400, 60, 'fold and clip', 28) + winged(400, 200, 1.5) + big(400, 420, 'one wing to the front,', 24) + big(400, 450, 'one to the back', 24) + big(660, 60, 'paper ball', 28) + ball(660, 240, 1.5) + big(660, 420, 'the other strip', 24) + big(660, 450, 'with a clip inside', 24) + big(400, 550, 'Same paper, same clip, same weight', 30))
def girl(x, y, s=1): return g(rect(-46, 40, 92, 130, '#3a78b8', 16) + rect(-34, 165, 28, 90, '#4a4f66', 4) + rect(6, 165, 28, 90, '#4a4f66', 4) + path('M34,56 L62,-46', 'none', 27, INK) + path('M34,56 L62,-46', 'none', 20, '#a9714b') + circ(62, -56, 15, '#a9714b') + path('M-36,58 L-66,130', 'none', 27, INK) + path('M-36,58 L-66,130', 'none', 20, '#a9714b') + circ(0, 0, 42, '#a9714b') + path('M-44,2 C-50,-60 50,-60 44,2 C30,-22 -20,-26 -44,2Z', '#2a2733') + dot(-12, 4, 4) + dot(16, 4, 4) + path('M-8,20 Q4,28 16,20', 'none', 3) + circ(-40, -28, 16, '#2a2733'), x, y, s)
def phone(x, y, t='0.00'): return rect(x, y, 130, 220, '#2a2f45', 16) + rect(x + 12, y + 22, 106, 168, '#e6f3fb', 4) + big(x + 65, y + 100, t, 32) + big(x + 65, y + 134, 'seconds', 23)
put('setup.e2.1', band(540, '#d9b98a') + girl(300, 255, 1.12) + winged(372, 84, .8) + thin(460, 130, 460, 536, INK, 3) + ar(460, 200, 460, 534, INK, 4) + big(480, 330, 'the same', 26, INK, 'start') + big(480, 360, 'height', 26, INK, 'start') + phone(630, 200) + big(400, 584, 'Stand on the floor, never on a chair', 27))
b = big(400, 56, 'Your five times, in order', 34)
for j, t in enumerate(('winged seed', 'paper ball')):
    y = 170 + j * 190; b += big(400, y - 24, t, 28) + ''.join(rect(110 + k * 120, y, 100, 80, '#fff', 6) for k in range(5)) + f'<ellipse cx="400" cy="{y+40}" rx="68" ry="56" fill="none" stroke="#d8503c" stroke-width="6"/>'
put('setup.e2.2', b + big(160, 560, 'shortest', 26) + big(400, 560, 'middle', 26, '#b23a28') + big(640, 560, 'longest', 26))
# activities
def tape(x, y, f): return rect(x, y, 260, 90, f, 6)
put('setup.a1.0', big(400, 56, 'Look very closely', 34) + tape(70, 300, '#3b4460') + tape(470, 300, '#c3cbdc') + big(200, 430, 'rough side', 28) + big(600, 430, 'soft side', 28) + g(circ(0, 0, 80, '#e6f3fb') + path('M56,56 L130,130', 'none', 20, INK), 190, 210) + big(190, 222, '?', 60) + big(400, 530, 'What do you see through the lens?', 30))
def strip(x, y, f='#fff'): return rect(x, y, 260, 44, f, 2) + ''.join(thin(x + 14, y + a, x + 246, y + a, '#b9b9b9', 3) for a in (12, 22, 32))
def plate(): return el(400, 360, 360, 150, '#eef1f6') + el(400, 360, 290, 112, '#fff')
put('setup.a2.0', big(400, 56, 'Two dry strips of newspaper', 34) + plate() + strip(270, 290) + strip(270, 380) + g(bowl(0, 0, 130, 70), 690, 130) + big(690, 250, 'water', 26) + big(130, 180, '2 cm wide,', 26) + big(130, 212, '10 cm long', 26) + thin(190, 220, 290, 284, INK, 3))
put('setup.a2.1', big(400, 50, 'Wet only the top of one strip', 34) + plate() + strip(270, 300) + f'<rect x="272" y="302" width="130" height="40" fill="{BLUE}" opacity=".35"/>' + strip(270, 400) + hand(402, 312, .95, 12) + big(110, 190, 'first strip', 26) + thin(150, 202, 268, 306, INK, 3) + big(640, 540, 'keep this one dry', 27) + thin(600, 512, 530, 446, INK, 3) + ar(560, 190, 640, 190, BLUE) + big(600, 166, 'this way', 25, BLUE))
put('setup.a2.2', big(400, 52, 'Draw your strip, then think about the pod', 30) + rect(60, 90, 680, 250, '#fff', 8) + thin(400, 90, 400, 340, INK, 4) + big(230, 130, 'before', 28) + big(570, 130, 'after', 28) + pod(400, 440, 1.1) + big(400, 520, 'a dry pod, still closed', 27) + big(400, 566, 'What makes it open?', 30))
def thing(k, x, y):
    return {'coir': g(el(0, 0, 54, 30, '#a9794a') + ''.join(path(f'M{a},-26 q{c},24 {-c},50', 'none', 3, '#e2c08c') for a, c in ((-34, 10), (-16, -9), (4, 12), (24, -10), (38, 8))), x, y), 'rajma': rajma(x, y, 1.9), 'chana': g(el(0, 0, 21, 18, '#c08a4a') + poly([(16, -8), (30, -12), (20, 4)], '#c08a4a'), x, y), 'sesame': ''.join(el(x + a, y + c, 8, 5, '#f4e6c0', r) for a, c, r in ((-20, -4, 20), (0, 8, -30), (18, -6, 50), (4, -14, 0))), 'mustard': ''.join(circ(x + a, y + c, 6, '#5a3a22') for a, c in ((-18, 0), (-2, -10), (4, 8), (20, -2))), 'shell': g(path('M-44,-14 Q0,10 44,-14 Q36,24 0,30 Q-36,24 -44,-14Z', '#5a3a22') + path('M-38,-12 Q0,9 38,-12', 'none', 5, '#fff'), x, y)}[k]
N6 = ('coir', 'rajma', 'chana', 'sesame', 'mustard', 'shell')
put('setup.a3.0', band(150, '#d9b98a') + big(400, 56, 'Lay everything out and guess', 34) + bowl(240, 270, 400, 210) + big(240, 545, 'large bowl of water', 27) + ''.join(thing(k, 540 + (i % 2) * 160, 210 + (i // 2) * 130) + big(540 + (i % 2) * 160, 266 + (i // 2) * 130, {'shell': 'coconut shell'}.get(k, k), 24) for i, k in enumerate(N6)))
put('setup.a3.1', band(420, '#d9b98a') + bowl(300, 320, 420, 210) + rajma(300, 262, 1.9) + hand(300, 246, 1, 0) + clock(640, 210, 80, 1 / 6) + big(640, 340, 'Look again', 28) + big(640, 374, 'after 10 minutes', 28) + big(300, 580, 'one thing at a time', 28))
put('setup.a3.2', big(400, 48, 'Your table', 34) + table([('my', 'guess'), ('at once',), ('after', '10 minutes')], [({'shell': 'coconut shell'}.get(k, k),) for k in N6], 40, 70, 210, 170, 71, 24, 76))
# project
def seeds(pts, r=9): return ''.join(el(x, y, r, r * .8, '#6b9a35', (int(x) * 7) % 180) for x, y in pts)
cup = []
for k in range(30): a = k * 2.39996; cup.append((190 + 13.5 * math.sqrt(k + .5) * math.cos(a), 290 + 13.5 * math.sqrt(k + .5) * math.sin(a)))
put('setup.p1.1', big(400, 50, 'Seen from above', 32) + circ(190, 290, 92, '#f2f2f2') + circ(190, 290, 80, '#7a5334') + seeds(cup, 7.5) + rect(350, 100, 420, 370, '#dfe4ec', 14) + rect(366, 116, 388, 338, '#7a5334', 6) + seeds([(405 + c * 62, 150 + r * 66) for r in range(5) for c in range(6)], 7.5) + big(190, 440, 'small cup:', 27) + big(190, 472, '30, close together', 27) + big(560, 510, 'wide tray: 30, far apart', 27) + big(560, 545, '(3 centimetres between them)', 24))
sill = lambda: sky() + rect(40, 30, 720, 340, '#eef8fd', 4) + thin(400, 30, 400, 370, INK, 8) + sun(200, 120, 34) + band(430, '#e0c090')
def cupside(x, y): return path(f'M{x-50},{y-80} L{x+50},{y-80} L{x+40},{y} L{x-40},{y}Z', '#e8743b') + el(x, y - 80, 50, 11, '#7a5334')
def trayside(x, y): return path(f'M{x-170},{y-44} L{x+170},{y-44} L{x+155},{y} L{x-155},{y}Z', '#c9d2e0') + el(x, y - 44, 170, 12, '#7a5334')
put('setup.p1.2', sill() + cupside(160, 480) + trayside(540, 480) + g(path('M0,0 C10,-22 60,-22 70,-4 C60,14 14,16 0,0Z', '#c9d2e0') + thin(70, -4, 190, -40, '#8790a0', 10), 130, 340) + drop(150, 372, .7) + drop(170, 384, .7) + big(160, 525, 'cup', 27) + big(540, 525, 'tray', 27) + big(400, 575, 'Mould is white or grey fuzz. Look, but never touch.', 27))
put('setup.p1.3', sky() + band(440, SOIL) + path('M330,445 L330,200', 'none', 12, '#4f8f35') + leaf(286, 192, 46, 18, 20) + leaf(374, 192, 46, 18, -20) + rect(450, 120, 64, 322, '#ffd84a', 2) + ''.join(thin(450, 440 - k * 9, 450 + (30 if k % 10 == 0 else 20 if k % 5 == 0 else 12), 440 - k * 9, INK, 3 if k % 10 == 0 else 2) for k in range(0, 36)) + ''.join(big(497, 450 - k * 90 - (4 if k == 0 else 0), str(k * 10), 23) for k in range(4)) + dashed([(330, 182), (450, 182)]) + big(540, 190, 'read the', 27, INK, 'start') + big(540, 222, 'millimetres here', 27, INK, 'start') + big(540, 424, 'zero at the soil', 27, INK, 'start') + big(400, 540, 'the tallest seedling', 28) + big(400, 50, 'How to measure', 34))
put('setup.p1.4', big(400, 56, 'Your table', 34) + table([('day 4',), ('day 5',), ('day 6',)], [('cup:', 'how many'), ('cup:', 'how tall'), ('tray:', 'how many'), ('tray:', 'how tall')], 40, 100, 210, 170, 92) + big(400, 580, 'Count the living seedlings. Measure the tallest.', 25))
b = big(400, 46, 'Your graph', 34) + thin(150, 90, 150, 470, INK, 5) + thin(150, 470, 600, 470, INK, 5) + ''.join(big(x, 505, f'day {d}', 26) + dashed([(x, 100), (x, 466)], '#c9c2ae', 3) for x, d in ((230, 4), (370, 5), (510, 6))) + ''.join(big(135, 479 - k * 88, str(k * 25), 25, INK, 'end') + dashed([(154, 470 - k * 88), (600, 470 - k * 88)], '#c9c2ae', 3) for k in range(5))
put('setup.p1.5', b + big(30, 76, 'height in millimetres', 25, INK, 'start') + thin(640, 200, 700, 200, '#d8503c', 8) + big(670, 240, 'cup', 26) + thin(640, 310, 700, 310, BLUE, 8) + big(670, 350, 'tray', 26) + big(400, 565, 'Put your own dots and join them', 27))
# challenge
def sock(x, y, s=1): return g(path('M-50,-120 L40,-120 L40,20 Q100,40 120,80 Q120,120 70,120 L0,110 Q-50,90 -50,30Z', '#e79ab0') + rect(-54, -140, 98, 34, '#c9708c', 4), x, y, s)
b = clip(400, 180, 2.6) + big(400, 56, 'A paperclip with nothing on it', 34) + big(400, 290, 'Who will carry it?', 30)
b += ''.join(path(f'M70,{y} q40,-20 80,0 t80,0', 'none', 7, BLUE) for y in (380, 410, 440)) + bowl(400, 390, 210, 90) + sock(640, 430, .62)
put('setup.ch1.0', b + big(150, 540, 'wind: time the fall', 25) + big(405, 540, 'water: does it float?', 25) + big(660, 540, 'fur: shake the sock', 25))
# game
put('setup.g1.0', f'<rect width="800" height="600" fill="#dbe9c8"/>' + ''.join(rect(25 + (i % 4) * 193, 90 + (i // 4) * 230, 172, 205, '#fff', 12) + big(111 + (i % 4) * 193, 155 + (i // 4) * 230, a, 24) + big(111 + (i % 4) * 193, 184 + (i // 4) * 230, c, 24) + big(111 + (i % 4) * 193, 255 + (i // 4) * 230, n, 27, '#b23a28') for i, (a, c, n) in enumerate((('Wind', '', '3 steps'), ('Water', '', '5 steps'), ('Animal who', 'eats fruit', '4 steps'), ('Fur, feathers', 'or cloth', '3 steps'), ('Ants', '', '1 step'), ('Animal who', 'hides seeds', '2 steps'), ('Bursting', 'pod', '1 step'), ('People', '', '6 steps')))) + big(400, 56, '8 carrier cards, face up', 34))
put('setup.g1.1', f'<rect width="800" height="600" fill="#dbe9c8"/>' + rect(60, 130, 250, 300, '#fff', 14) + big(185, 250, 'Wind', 36) + big(185, 350, '3 steps', 30, '#b23a28') + rect(340, 130, 250, 300, '#fff8e0', 14) + ''.join(big(465, 220 + k * 34, t, 25) for k, t in enumerate(('A flat seed on a', 'tuft of white silky', 'hair, from a pod', 'that has split'))) + ar(690, 400, 604, 330) + big(690, 440, 'read', 26) + big(690, 470, 'the back', 26) + big(185, 475, 'carrier card', 27) + big(465, 475, 'seed card', 27) + big(400, 60, 'Say why they fit', 34))
back = lambda x, y, f='#6b9ad0': rect(x, y, 70, 96, f, 8)
front = lambda x, y: rect(x, y, 70, 96, '#fff8e0', 8) + el(x + 35, y + 48, 12, 17, SEED)
put('setup.g1.2', f'<rect width="800" height="600" fill="#dbe9c8"/>' + big(400, 44, 'The table', 34) + ''.join(rect(178 + (i % 4) * 114, 190 + (i // 4) * 112, 98, 98, '#fff', 8) for i in range(8)) + big(400, 440, '8 carriers', 27) + ''.join(front(285 + k * 80, 66) for k in range(3)) + ''.join(front(285 + k * 80, 460) for k in range(3)) + big(640, 120, 'player 2', 26) + big(640, 515, 'player 1', 26) + front(44, 244) + front(52, 236) + front(60, 228) + big(92, 370, 'pile', 27) + front(676, 232) + big(711, 360, 'eaten', 27) + big(711, 390, 'pile', 27) + big(400, 590, 'Seed cards lie front side up.', 25))
# spotted
put('spot.0', f'<rect width="800" height="600" fill="#c9785a"/>' + ''.join(rect(-60 + c * 150 + (r % 2) * 75, r * 75, 144, 69, ['#c26b4a', '#b9603f', '#cb7755'][(r * 3 + c) % 3], 3) for r in range(8) for c in range(7)) + path('M410,600 L396,520 L420,440 L398,370 L412,350 L434,440 L412,520 L432,600Z', '#2a2733') + path('M405,400 C400,320 410,250 400,160', 'none', 9, '#4f8f35') + ''.join(g('<path class="o" d="M0,0 C-44,-10 -48,-62 -8,-62 Q0,-62 0,-50 Q0,-62 8,-62 C48,-62 44,-10 0,0Z" fill="#6bb04f" transform="scale(1,-1)"/>' + thin(0, 0, 0, 84, '#4f8f35', 4) + poly([(-9, 52), (9, 52), (0, 92)], '#6bb04f'), x, y, 1, r) for x, y, r in ((402, 290, 60), (402, 260, -60), (403, 210, 50), (401, 190, -50), (400, 165, 180))) + rect(250, 20, 300, 48, '#fff6e0', 6) + big(400, 54, 'a small peepal', 28))
put('spot.3', sky() + band(440, GR) + path('M0,130 Q400,190 800,130', 'none', 6, INK) + rect(60, 90, 24, 360, '#8790a0', 2) + rect(716, 90, 24, 360, '#8790a0', 2) + ''.join(bulbul(x, y, .5, False, False) for x, y in ((270, 130), (420, 134), (570, 128))) + ''.join(sprout(x, 450, s) for x, s in ((230, .8), (290, 1.1), (350, .7), (410, 1.2), (470, .9), (530, 1.1), (600, .8))) + big(400, 540, 'Who brought these seeds?', 30))
# flashcards
put('term.14', big(400, 56, 'Orchid seeds', 34) + ''.join(dot(150 + random.gauss(0, 42), 290 + random.gauss(0, 42), 2.2, SEED) for _ in range(160)) + big(150, 470, 'real size: like dust', 26) + ar(290, 300, 380, 300) + circ(570, 300, 170, '#fff') + el(570, 300, 130, 46, '#f0dfb4', -20) + ''.join(thin(570 + a - 14, 300 - a * .36 - 36, 570 + a + 14, 300 - a * .36 + 36, '#b59a62', 2) for a in range(-90, 91, 30)) + el(570, 300, 30, 20, SEED, -20) + big(570, 515, 'one seed, much bigger', 26) + big(570, 545, 'thin papery coat around', 24))
b = big(400, 56, 'A fungus feeds an orchid seed', 34) + ''.join(path(d, 'none', 12, INK) + path(d, 'none', 7, '#fff') for d in ('M40,170 C180,190 260,260 360,300', 'M40,430 C160,420 260,350 370,330', 'M760,150 C640,190 540,240 440,300', 'M770,440 C640,430 540,360 440,330', 'M380,560 C370,480 420,420 405,360', 'M180,190 C200,130 240,110 260,90', 'M620,390 C660,440 660,500 690,540')) + el(402, 316, 70, 46, '#b58a4a')
put('term.16', b + big(402, 325, 'seed', 28) + big(170, 300, 'fungus threads', 27) + thin(200, 312, 215, 358, INK, 3) + ar(590, 250, 505, 292, '#d8503c', 7) + big(640, 290, 'food', 28, '#b23a28'))
put('term.24', f'<rect width="800" height="600" fill="{SKY}"/>' + rect(-10, 360, 820, 250, '#c26b4a', 0) + ''.join(thin(0, y, 800, y, INK, 3) for y in (430, 500, 570)) + ''.join(thin(x + (k % 2) * 60, 360 + k * 70, x + (k % 2) * 60, 430 + k * 70, INK, 3) for k in range(4) for x in range(40, 800, 130)) + bulbul(300, 262, 1.7, False, False) + el(560, 352, 70, 22, '#f6f6f6') + ''.join(el(x, y, 10, 7, SEED) for x, y in ((530, 350), (560, 356), (590, 348), (572, 342))) + lab(600, 190, 'dropping with seeds', 566, 328, 28))
put('term.28', big(400, 54, 'Big fruit, and the carrier is gone', 34) + g('<path class="o" d="M0,-175 C50,-170 60,-90 92,-20 C130,70 80,160 0,160 C-80,160 -130,70 -92,-20 C-60,-90 -50,-170 0,-175Z" fill="#3f6b35"/><path class="o" d="M0,-155 C38,-150 46,-80 76,-14 C108,66 66,144 0,144 C-66,144 -108,66 -76,-14 C-46,-80 -38,-150 0,-155Z" fill="#e3e58a"/>' + circ(0, 60, 58, '#8a5427'), 210, 310, 1) + '<path d="M500,490 C464,450 444,340 500,250 C526,200 580,170 610,172 C648,160 672,190 664,208 C656,222 630,228 618,228 C626,254 622,280 624,294 L692,228 L710,246 L642,330 C644,390 644,440 638,490 L580,490 L568,434 L550,490Z" fill="#e3ddd0" stroke="#6b6b78" stroke-width="4" stroke-dasharray="10 9"/>' + big(210, 540, 'avocado', 28) + big(580, 540, 'giant sloth (extinct)', 28))

# ---- redrawn in January: the question and the things, never the result
def spoon(x, y, s=1, r=0): return g(rect(-9, -10, 18, 170, '#cfd5df', 8) + el(0, -62, 42, 60, '#cfd5df') + el(0, -60, 28, 44, '#e8ecf2'), x, y, s, r)
def strip_(x, y, f, w=170, h=56, r=0): return g(rect(-w / 2, -h / 2, w, h, f, 5), x, y, 1, r)
def paper_(x, y, w=110, h=140, r=5): return g(rect(-w / 2, -h / 2, w, h, '#fff', 4) + ''.join(thin(-w / 2 + 14, k, w / 2 - 14, k, '#b9c4d6', 3) for k in range(-int(h / 2) + 26, int(h / 2) - 8, 24)), x, y, 1, r)
def pencil_(x, y, s=1, r=-20): return g(rect(-70, -9, 120, 18, '#f6c744', 2) + poly([(50, -9), (80, 0), (50, 9)], '#f0d2a0') + rect(-86, -9, 18, 18, '#f29ab2', 3), x, y, s, r)
ROUGH, SOFT, WOODEN = '#3b4460', '#c3cbdc', '#ecd2a0'
TBL = f'<rect width="800" height="600" fill="{WOODEN}"/>'
b = TBL + big(400, 58, 'What does a bur hold on to?', 34) + strip_(150, 150, ROUGH) + big(150, 218, 'rough side', 28) + strip_(150, 275, SOFT) + big(150, 343, 'soft side', 28)
b += g(path('M52,52 L104,104', 'none', 24, INK) + circ(0, 0, 74, '#8a8f9c') + circ(0, 0, 62, '#eaf5fb') + path('M-36,-20 Q-26,-42 -4,-46', 'none', 6, '#fff'), 380, 170, 1.1) + big(395, 343, 'hand lens', 28) + sock(590, 210, .8) + big(625, 343, 'woollen sock', 28)
b += spoon(130, 462, .8, 75) + big(165, 540, 'steel spoon', 28) + paper_(430, 450) + big(430, 556, 'paper', 28) + pencil_(630, 460, 1.2) + big(630, 540, 'pencil', 28)
put('flow.a1', b)
b = TBL + big(400, 58, 'Press the rough side on, then pull', 34) + sock(190, 290, 1.3) + spoon(590, 290, 1.4)
b += strip_(190, 230, ROUGH, 96, 56) + strip_(590, 205, ROUGH, 96, 56) + ar(244, 218, 334, 168, '#d8503c', 9) + ar(644, 192, 734, 142, '#d8503c', 9) + big(330, 148, 'pull', 30, '#b23a28') + big(722, 124, 'pull', 30, '#b23a28')
b += big(440, 330, 'rough side', 28) + thin(390, 300, 244, 245, INK, 3) + thin(480, 300, 540, 226, INK, 3)
put('setup.a1.1', b + big(200, 500, 'on a woollen sock', 30) + big(590, 568, 'on a steel spoon', 30) + big(200, 560, 'Does it hold?', 30, '#b23a28'))
def model(x, y, s=1, r=0): return g(rect(-46, -24, 92, 48, '#f7efdc', 20) + thin(-20, -24, -20, 24, '#2f7fc1', 5) + thin(20, -24, 20, 24, '#2f7fc1', 5) + clip(0, 0, .8, 90), x, y, s, r)
b = f'<rect width="800" height="600" fill="#eaf5fb"/>' + band(500, WOODEN) + g(bowl(0, 0, 470, 200), 400, 335)
b += model(290, 255, 1.15) + hand(290, 228, .9, 8) + clip(520, 262, 1.3) + hand(520, 228, .9, -8) + ar(290, 290, 290, 330, '#d8503c', 7) + ar(520, 306, 520, 340, '#d8503c', 7)
b += big(130, 250, 'your model', 28) + big(130, 284, 'seed', 28) + big(672, 250, 'paperclip', 28) + big(672, 284, 'with nothing on', 25) + big(400, 455, '?', 80, '#b23a28')
put('setup.ch1.1', b + big(400, 565, 'Drop both into the same bowl of water. Who floats?', 29))
b = TBL + sock(390, 300, 1.55) + model(372, 250, .85, -12) + clip(440, 384, 1.1, 70) + hand(385, 112, .74, 0)
b += ''.join(path(f'M{400 + m * (160 + k * 32)},{180 - k * 8} q{m * 24},50 0,{100 + k * 16}', 'none', 8, '#d8503c') for m in (-1, 1) for k in (0, 1))
b += lab(130, 380, 'your model seed', 332, 262, 28, lx=170, ly=350) + lab(672, 420, 'paperclip', 462, 388, 28, lx=604, ly=412)
put('setup.ch1.2', b + big(400, 565, 'Shake three times. What holds on, and what falls off?', 28))
def coir(x, y): return g(el(0, 0, 76, 42, '#a9744a') + ''.join(path(f'M{-60 + k * 15},{-20 + (k * 7) % 18} q10,{10 + k % 3 * 5} 26,{6 - k % 4 * 4}', 'none', 3, '#6e4526') for k in range(8)) + ''.join(path(f'M{70 * math.cos(a):.0f},{38 * math.sin(a):.0f} l{22 * math.cos(a + .3):.0f},{18 * math.sin(a + .3):.0f}', 'none', 3, '#6e4526') for a in [k * .52 for k in range(12)]), x, y)
def chana(x, y, s=1): return g('<path class="o" d="M-22,8 C-26,-14 -6,-26 12,-20 C20,-26 30,-18 24,-10 C32,8 14,24 -4,22 C-14,22 -20,16 -22,8Z" fill="#c98f4a"/>' + path('M-4,-16 Q4,0 -2,18', 'none', 2.5, '#8a5a2a'), x, y, s)
def pinch(x, y, c, r, n, seed): q = random.Random(seed); return ''.join(f'<ellipse cx="{x + q.gauss(0, 24):.0f}" cy="{y + q.gauss(0, 11):.0f}" rx="{r}" ry="{r * (.62 if r > 6 else 1):.1f}" fill="{c}" stroke="{INK}" stroke-width="1.5" transform="rotate({q.randint(-40, 40)} {x} {y})"/>' for _ in range(n))
def shell_(x, y): return g(path('M-66,-22 C-60,34 54,44 72,-10 L52,-30 L30,-16 L4,-34 L-22,-18 L-44,-34Z', '#5f3d22') + path('M-52,-16 C-44,18 40,26 58,-8 L50,-18 L30,-6 L4,-22 L-22,-8 L-42,-22Z', '#8a6038', 3), x, y)
b = TBL + big(400, 56, 'Which of these could a river carry?', 33) + g(bowl(0, 0, 250, 110), 150, 130) + big(150, 285, 'bowl of water', 27)
for x, y, t, a in ((400, 180, 'coir', coir(400, 180)), (650, 180, 'coconut shell', shell_(650, 190)), (100, 350, 'rajma', rajma(100, 360, 2.2)), (290, 350, 'chana', chana(290, 360, 1.4)), (490, 350, 'sesame', pinch(490, 360, '#f3e6c4', 7, 34, 2)), (690, 350, 'mustard', pinch(690, 360, '#4a3026', 5, 40, 5))): b += a + big(x, y + (105 if y < 300 else 75), t, 28)
put('flow.a3', b + paper_(160, 510, 90, 110) + big(250, 520, 'paper', 26, INK, 'start') + pencil_(440, 510, .9) + big(440, 560, 'pencil', 26) + circ(640, 505, 48, '#fff') + line([(640, 472), (640, 505), (662, 518)], 5) + ''.join(dot(640 + 39 * math.sin(k * math.pi / 6), 505 - 39 * math.cos(k * math.pi / 6), 2.5) for k in range(12)) + big(702, 514, 'clock', 26, INK, 'start'))
b = f'<rect width="800" height="600" fill="#dff0f8"/>' + band(430, GR) + path('M-10,432 L-10,170 C120,130 260,170 350,250 C400,300 430,370 440,432Z', '#fbfeff') + ''.join(path(d, 'none', 4, '#a9cfe4') for d in ('M60,200 L90,300 L70,420', 'M190,200 L210,310 L190,425', 'M300,260 L310,350 L340,428')) + ''.join(drop(x, y, .7, BLUE) for x, y in ((430, 330), (455, 385)))
b += tree(560, 432, .62) + tree(700, 432, .8) + ''.join(path(f'M{x},432 l-8,-18 M{x},432 l0,-24 M{x},432 l8,-18', 'none', 4, DK) for x in (478, 505, 620, 640, 765)) + big(150, 108, 'ice covered the land', 29) + big(630, 112, 'then plants', 29) + big(630, 146, 'came back', 29)
put('term.42', b + big(400, 50, 'The end of the last ice age', 34) + box(190, 480, 420, 66, '#fbe3a6') + big(400, 524, 'about 11,700 years ago', 31))
# the last page of the story: a great hornbill over the ridge, painted
def old_tree(x, y, s, c, sd):
    q = random.Random(sd); cr = ''.join(f'<ellipse cx="{q.gauss(0, 46):.0f}" cy="{-190 + q.gauss(0, 26):.0f}" rx="{q.randint(26, 44)}" ry="{q.randint(18, 30)}" fill="{c}"/>' for _ in range(16))
    return g(f'<path d="M-15,10 C-8,-60 -12,-110 -46,-176 L-36,-180 C-14,-140 -4,-130 0,-118 C4,-140 20,-160 40,-184 L48,-178 C18,-130 10,-60 16,10Z" fill="#2b1c1c"/>' + cr, x, y, s)
WG = 'M10,-6 C-10,-70 -60,-150 -150,-196 L-162,-176 L-178,-178 L-180,-156 L-198,-152 L-192,-132 L-206,-122 L-192,-106 L-200,-94 C-160,-50 -110,0 -60,16Z'
BK_ = '#17151c'
horn = f'<path d="M-96,10 C-150,16 -196,30 -236,24 L-238,52 C-190,62 -140,54 -90,42Z" fill="#f7f1e2" stroke="{BK_}" stroke-width="2"/><path d="M-196,28 L-176,26 L-172,55 L-192,57Z" fill="{BK_}"/>'
horn += f'<g transform="translate(30 0) scale(.8 .92) rotate(14)" opacity=".92"><path d="{WG}" fill="#3a3440"/><path d="M-26,-62 C-70,-60 -130,-80 -168,-102 L-176,-88 C-130,-52 -80,-34 -36,-36Z" fill="#d9cdb6"/></g>'
horn += f'<path d="M-110,24 C-70,-16 10,-22 62,-10 L72,24 C30,60 -60,62 -110,24Z" fill="{BK_}"/><path d="M-104,34 C-80,56 -50,60 -30,54 L-60,38Z" fill="#f7f1e2"/><path d="M44,-16 C74,-34 104,-44 126,-40 L132,-4 C108,10 84,26 62,30 C46,18 40,0 44,-16Z" fill="#f3e2b0" stroke="{BK_}" stroke-width="2"/>'
horn += f'<path d="{WG}" fill="{BK_}"/><path d="M-22,-64 C-70,-60 -130,-80 -172,-106 L-178,-90 C-130,-50 -80,-32 -34,-36Z" fill="#f7f1e2"/><path d="M-150,-196 L-162,-176 L-178,-178 L-180,-156 L-198,-152 L-192,-132 L-206,-122 L-196,-110 C-182,-124 -160,-150 -140,-188Z" fill="#f7f1e2"/><path d="M-10,-30 C-40,-90 -90,-140 -140,-168 M-30,-20 C-70,-60 -120,-90 -160,-130" fill="none" stroke="#4a4452" stroke-width="3"/>'
horn += f'<path d="M116,-42 C134,-50 156,-44 160,-28 L156,-4 C142,4 126,2 118,-6Z" fill="{BK_}"/><path d="M152,-38 C196,-44 236,-26 262,10 C232,-6 190,-8 154,-6Z" fill="#f6b81f" stroke="#8a4a10" stroke-width="2.5"/><path d="M154,-16 C196,-18 230,-10 258,8" fill="none" stroke="#a5600f" stroke-width="3"/><path d="M128,-44 C134,-66 176,-72 206,-50 L196,-38 C176,-44 156,-42 142,-40Z" fill="#f9c93a" stroke="#8a4a10" stroke-width="2.5"/><circle cx="143" cy="-27" r="5.5" fill="#c8301f" stroke="#fff" stroke-width="1.5"/>'
b = '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8774a"/><stop offset=".45" stop-color="#f7a75a"/><stop offset=".75" stop-color="#fbd58e"/></linearGradient><filter id="wc" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" result="d"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .2  0 0 0 0 .1  0 0 0 0 .1  1 0 0 0 -.47" result="c"/><feComposite in="c" in2="d" operator="in" result="e"/><feMerge><feMergeNode in="d"/><feMergeNode in="e"/></feMerge></filter><filter id="wb" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4"/></filter></defs>'
b += '<g filter="url(#wc)"><rect x="-20" y="-20" width="840" height="640" fill="url(#dusk)"/><circle cx="600" cy="360" r="62" fill="#fff0b8"/><path d="M-20,120 C100,90 220,130 340,104 C300,140 120,150 -20,146Z M480,70 C600,50 700,80 820,60 L820,84 C700,104 560,96 480,70Z" fill="#fcd9a8" opacity=".7"/><path d="M-20,420 C120,350 260,400 400,366 C540,330 660,390 820,350 L820,620 L-20,620Z" fill="#b98a8f"/><path d="M-20,470 C140,410 300,450 460,418 C600,396 700,430 820,404 L820,620 L-20,620Z" fill="#7f6a78"/></g>'
b += '<g filter="url(#wc)">' + ''.join(old_tree(x, y, k, c, i) for i, (x, y, k, c) in enumerate(((40, 490, .84, '#2f4a35'), (150, 474, .98, '#37543a'), (270, 462, .8, '#2a4331'), (385, 456, 1.02, '#33503a'), (505, 458, .86, '#3a5a3c'), (630, 466, 1, '#2c4634'), (752, 482, .9, '#35523a')))) + '<path d="M-20,500 C120,462 280,446 420,446 C580,446 700,466 820,496 L820,620 L-20,620Z" fill="#27382b"/><path d="M-20,548 C160,510 420,500 820,548 L820,620 L-20,620Z" fill="#1d2b22"/></g>'
put('story.3', b + '<g filter="url(#wb)">' + g(horn, 400, 236, .98, -4) + '</g>')

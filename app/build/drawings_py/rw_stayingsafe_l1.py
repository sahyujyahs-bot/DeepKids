"""Drawings for sci.basic-needs.staying-safe.L1: python3 rw_stayingsafe_l1.py <out folder>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CREAM, SKIN, RED, BLUE, GREY, WATER, STEEL = '#f4ead6', '#b9774c', '#d0392b', '#2f6fc4', '#7a7f8c', '#8fc8ee', '#c9ced9'
PINK, WOOD, PAPER, GREEN, MILK = '#e0709c', '#c98f4e', '#fffdf5', '#3f9a5a', '#fffaf0'
def put(key, body, bg=CREAM): open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def limbs(ds, w, col):
    f = lambda d, k, c: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round" stroke-linejoin="round"/>'
    return ''.join(f(d, w + 7, INK) for d in ds) + ''.join(f(d, w, col) for d in ds)
def arr(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); q = lambda t, r: (x2 - r * math.cos(a + t), y2 - r * math.sin(a + t))
    bx, by = x2 - 14 * math.cos(a), y2 - 14 * math.sin(a); p, r = q(.45, 24), q(-.45, 24)
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {p[0]:.0f},{p[1]:.0f} {r[0]:.0f},{r[1]:.0f}" fill="{col}"/>'
def tumbler(x, y, s=1, fill=None):
    b = path('M-42,-70 L42,-70 L32,70 L-32,70 Z', STEEL)
    if fill: b = path('M-42,-70 L42,-70 L32,70 L-32,70 Z', '#eef6fb') + path('M-38,-28 L38,-28 L32,70 L-32,70 Z', fill)
    return g(b + el(0, -70, 42, 9, '#eef1f6'), x, y, s)
def sheet(x, y, w, h, lines=0, top=''): return rect(x, y, w, h, '#fffdf5', 4) + ''.join(thin(x + 24, y + 80 + k * 46, x + w - 24, y + 80 + k * 46, '#b9b2a2') for k in range(lines)) + (big(x + w / 2, y + 42, top, 26) if top else '')
def pencil(x, y, rot=0, s=1): return g(rect(-70, -11, 110, 22, '#f6c744', 2) + poly([(40, -11), (40, 11), (72, 0)], '#f2d8b0') + rect(-90, -11, 20, 22, '#e88a9a', 3), x, y, s, rot)
def Q(x, y, s=90): return big(x, y, '?', s, RED)
def window(x, y, w=150, h=180, open_=False): return rect(x, y, w, h, '#bfe3f5', 2) + thin(x + w / 2, y, x + w / 2, y + h, w=5) + ''.join(thin(x + w * k / 6, y, x + w * k / 6, y + h, '#7a7f8c', 3) for k in (1, 2, 4, 5))
def person(x, y, s=1, shirt='#f29a38', arms=None, pants='#6a5a94', mouth='smile', sit=False, bun=True, legs=True, back=False):
    arms = arms or [(-58, 140), (58, 140)]; b = ''
    if sit: b += limbs(['M-22,150 Q-90,160 -60,190 L30,192', 'M22,150 Q90,160 60,190 L-30,192'], 26, pants)
    elif legs: b += limbs(['M-20,150 L-22,262', 'M20,150 L22,262'], 26, pants) + el(-30, 274, 24, 11, '#3a3340') + el(30, 274, 24, 11, '#3a3340')
    b += rect(-11, 26, 22, 24, SKIN, 4) + path('M-44,62 Q-40,42 -14,42 L14,42 Q40,42 44,62 L40,160 L-40,160 Z', shirt)
    for n, (hx, hy) in enumerate(arms):
        sx = -36 if n == 0 else 36; mx, my = (sx + hx) / 2 + (-8 if n == 0 else 8), (62 + hy) / 2 + 10
        b += limbs([f'M{sx},62 Q{mx:.0f},{my:.0f} {hx},{hy}'], 18, shirt) + circ(hx, hy, 12, SKIN)
    if bun: b += circ(26, -40, 15, '#2b2233')
    b += circ(0, 0, 36, SKIN) + path('M-37,0 Q-42,-44 0,-44 Q42,-44 37,0 Q24,-24 0,-22 Q-24,-24 -37,0 Z', '#2b2233') + dot(-12, 2, 4) + dot(12, 2, 4)
    b += {'smile': path('M-11,15 Q0,24 11,15', w=3), 'shut': path('M-8,18 L8,18', w=3), 'o': el(0, 18, 6, 8, '#6b2b2b')}[mouth]
    return g(b, x, y, s)
def glass(x, y, s=1, col=WATER, w=0): # a clear tumbler, the middle at x, y
    return g(path('M-42,-70 L42,-70 L32,70 L-32,70 Z', '#eef6fb') + path('M-39,-36 L39,-36 L32,70 L-32,70 Z', col) + el(0, -36, 39, 7, '#bfe3f5' if col == WATER else col) + el(0, -70, 42, 9, '#f8fcff'), x, y, s)
def label(x, y, t, w=54): return rect(x - w / 2, y, w, 44, PAPER, 4) + big(x, y + 33, t, 32)
def bubble(x, y, w, t, tx, ty, size=34): return poly([(x + w * .35, y + 60), (x + w * .55, y + 60), (tx, ty)], '#fff') + rect(x, y, w, 74, '#fff', 30) + thin(x + w * .35 + 5, y + 73, x + w * .55 - 5, y + 73, '#fff', 8) + big(x + w / 2, y + 48, t, size)
def steelplate(x, y, rx=90, wet=False): return el(x, y, rx, rx * .28, STEEL) + el(x, y - 3, rx * .78, rx * .2, WATER if wet else '#e9edf3')
def counter(y): return rect(-10, y, 820, 22, '#e0aa5a', 0) + rect(-10, y + 22, 820, 620 - y, '#c98f4e', 0)
def scissors(x, y, s=1, rnd=True, rot=0):
    tip = 'M-10,20 L-40,-120 Q-38,-146 -20,-140 L14,10 Z' if rnd else 'M-10,20 L-44,-150 L14,10 Z'
    tip2 = 'M10,20 L40,-120 Q38,-146 20,-140 L-14,10 Z' if rnd else 'M10,20 L44,-150 L-14,10 Z'
    return g(path(tip, STEEL) + path(tip2, STEEL) + dot(0, -14, 6) + ''.join(f'<ellipse cx="{x0}" cy="64" rx="28" ry="38" fill="none" stroke="{INK}" stroke-width="19"/><ellipse cx="{x0}" cy="64" rx="28" ry="38" fill="none" stroke="{c}" stroke-width="11"/>' for x0, c in ((-30, RED), (30, RED))), x, y, s, rot)
def bottle(x, y, s=1, full=True): # a small plastic bottle standing on y
    return g(path('M-28,0 L-28,-84 Q-28,-104 -12,-110 L12,-110 Q28,-104 28,-84 L28,0 Z', '#f1f6fa') + (path('M-26,-2 L-26,-84 Q-24,-98 -12,-102 L12,-102 Q24,-98 26,-84 L26,-2 Z', WATER) if full else '') + rect(-13, -130, 26, 22, BLUE, 4), x, y, s)
def box(x, y, s=1): return g(rect(-110, -330, 220, 330, '#c98f4e', 4) + rect(-94, -314, 188, 298, '#8a5d33', 2) + rect(-94, -172, 188, 14, '#e6c793', 2), x, y, s)
def tape(x, y, s=1): return g(circ(0, 0, 44, '#f0cf73') + circ(0, 0, 22, CREAM) + path('M30,32 L78,50 L86,32 L42,12 Z', '#f0cf73'), x, y, s)
def book(x, y, s=1): return g(rect(-70, -34, 140, 34, GREEN, 4) + rect(-62, -27, 132, 20, PAPER, 2), x, y, s)
def teddy(x, y, s=1, f='#b57a48'): return g(el(-26, 88, 20, 13, f) + el(26, 88, 20, 13, f) + el(0, 52, 38, 42, f) + el(0, 56, 22, 26, '#f3dcc0') + el(-42, 42, 13, 22, f, 30) + el(42, 42, 13, 22, f, -30) + circ(-26, -28, 13, f) + circ(26, -28, 13, f) + circ(0, 0, 35, f) + dot(-12, -4, 4) + dot(12, -4, 4) + el(0, 12, 13, 9, '#f3dcc0') + dot(0, 9, 4), x, y, s)
def chair(x, y, s=1): return g(rect(-48, -190, 14, 190, WOOD, 3) + rect(-48, -190, 96, 50, '#e3b063', 6) + rect(34, -190, 14, 100, WOOD, 3) + rect(-56, -98, 120, 18, '#e3b063', 4) + rect(-56, -84, 14, 84, WOOD, 3) + rect(48, -84, 14, 84, WOOD, 3), x, y, s)
def fingerhand(x, y, s=1): # a hand from the right, the tip of one finger at x, y
    return g(limbs(['M40,40 L150,60'], 52, SKIN) + limbs(['M8,0 L60,22', 'M30,46 L70,46', 'M36,66 L76,62'], 17, SKIN) + f'<ellipse cx="86" cy="46" rx="42" ry="32" fill="{SKIN}"/>' + limbs(['M150,60 L260,78'], 62, '#f29a38'), x, y, s)
def bus(x, y, s=1, flip=False): # front on the right, wheels on y
    b = path('M-190,-24 L-190,-150 Q-190,-166 -174,-166 L170,-166 Q186,-166 190,-146 L196,-24 Z', RED) + ''.join(rect(-176 + k * 62, -148, 52, 50, '#cfeaf7', 5) for k in range(5)) + path('M142,-148 L176,-148 L184,-84 L142,-84 Z', '#cfeaf7') + rect(-190, -74, 384, 12, '#f0c14a', 0) + circ(-120, -18, 26, '#3a3340') + circ(-120, -18, 11, STEEL) + circ(120, -18, 26, '#3a3340') + circ(120, -18, 11, STEEL)
    return g(b, x, y, s)
def road(y, h=90): return rect(-10, y, 820, h, '#6f7077', 0)

# opening
def tablet(x, y, s=1): return g(el(0, 6, 26, 13, '#c9587f') + el(0, 0, 26, 13, '#f19bb8'), x, y, s)
two = lambda x, y, s=1: tumbler(x, y, s) + tumbler(x + 150 * s, y, s)
hookpic = rect(-10, 250, 820, 24, '#e0aa5a', 0) + rect(60, 274, 680, 226, '#c98f4e', 2) + thin(400, 274, 400, 500) + circ(370, 380, 7, STEEL) + circ(430, 380, 7, STEEL) + rect(-10, 500, 820, 110, '#e3d5b8', 0) + two(310, 172, 1.1) + tablet(450, 556, 1.1)
put('hook', hookpic + big(310, 62, 'hot?', 34) + big(475, 62, 'cold?', 34) + big(610, 566, 'sweet? tablet?', 30))
put('summary', rect(-10, 360, 820, 24, '#e0aa5a', 0) + rect(-10, 384, 820, 230, '#c98f4e', 0) + two(300, 250, 1.5) + big(300, 110, '?', 70, RED) + big(525, 110, '?', 70, RED))
put('intro.0', rect(470, 330, 340, 22, '#e0aa5a', 0) + rect(480, 352, 330, 260, '#c98f4e', 0) + rect(-10, 560, 820, 50, '#e3d5b8', 0) + person(170, 300, 1) + person(400, 230, 1.2, PINK, [(-50, 130), (62, 120)], '#4a5a8a') + two(590, 260, 1) + bubble(30, 60, 220, 'Is it hot?', 165, 250))

# 1 sharp
def skin(x, w, dip, sharp): # a block of skin from the side, pushed in on top
    d = f'M{x},330 L{x + w / 2 - dip},330 ' + (f'L{x + w / 2},352 ' if sharp else f'Q{x + w / 2},366 ') + f'{"L" if sharp else ""}{x + w / 2 + dip},330 L{x + w},330 L{x + w},440 L{x},440 Z'
    return path(d, '#d79a72')
put('expl.1.0', skin(50, 310, 100, False) + el(205, 306, 92, 40, STEEL) + limbs(['M205,262 L205,160'], 16, STEEL) + skin(440, 310, 10, True) + rect(577, 130, 36, 150, '#f6c744', 2) + poly([(577, 280), (613, 280), (595, 350)], '#f2d8b0') + poly([(589, 326), (601, 326), (595, 350)], INK)
    + arr(90, 150, 90, 240, RED, 10) + arr(480, 150, 480, 240, RED, 10) + big(112, 128, 'your push', 26, RED) + big(480, 128, 'same push', 26, RED) + big(205, 410, 'skin', 28) + big(595, 410, 'skin', 28) + big(205, 500, 'back of a spoon:', 30) + big(205, 538, 'a wide part of the skin', 28) + big(595, 500, 'pencil tip:', 30) + big(595, 538, 'one tiny spot', 28))
# 2 heat
def heat(x1, x2, y): return path(f'M{x1},{y} q{(x2-x1)/8:.0f},-16 {(x2-x1)/4:.0f},0 t{(x2-x1)/4:.0f},0 t{(x2-x1)/4:.0f},0', w=7, col=RED) + arr(x2 - (x2 - x1) * .25, y, x2, y, RED, 7)
put('expl.2.0', path('M180,120 L480,120 L450,480 L210,480 Z', STEEL) + path('M206,150 L454,150 L428,456 L232,456 Z', MILK) + path('M206,120 L454,120 L454,150 L206,150 Z', CREAM) + big(304, 304, 'hot milk', 30)
    + limbs([f'M492,{y} L600,{y}' for y in (230, 271, 312, 353)], 34, SKIN) + path('M830,222 L590,210 Q556,212 556,240 L556,344 Q556,374 590,374 L830,366 Z', SKIN) + big(670, 306, 'your hand', 32) + ''.join(heat(390, 530, y) for y in (232, 272, 350)) + big(250, 80, 'steel', 30) + thin(222, 88, 194, 132, INK, 3) + big(330, 560, 'red arrows = heat', 30, RED))
put('expl.2.1', rect(360, 0, 40, 90, GREY, 2) + path('M320,80 L440,80 Q470,80 470,110 L470,150 L424,150 L424,126 L320,126 Z', STEEL) + rect(430, 150, 34, 380, WATER, 2) + limbs(['M0,360 L250,360'], 110, '#f29a38') + limbs(['M250,360 L420,352'], 90, SKIN) + limbs(['M430,322 L560,316', 'M440,346 L584,344', 'M440,372 L570,374', 'M430,396 L540,402', 'M350,320 L420,262'], 24, SKIN) + f'<ellipse cx="410" cy="356" rx="66" ry="52" fill="{SKIN}"/>' + el(446, 350, 26, 20, '#e2604e') + path('M430,150 L464,150 L464,330 Q446,346 430,330 Z', WATER) + path('M120,520 Q400,470 690,520 L640,600 L170,600 Z', '#e9edf3') + big(620, 220, 'cool water', 32, BLUE) + big(200, 250, 'burnt skin', 30, RED) + thin(276, 256, 424, 344, RED, 4))
# 3 falling
def pot(x, y, s=1): return g(path('M-34,-90 L34,-90 L28,-72 Q66,-50 60,-16 Q50,0 0,0 Q-50,0 -60,-16 Q-66,-50 -28,-72 Z', '#c8643c'), x, y, s)
put('expl.3.0', rect(-10, 530, 820, 80, '#e3d5b8', 0) + rect(60, 410, 250, 18, WOOD, 3) + rect(70, 428, 16, 102, WOOD, 0) + rect(470, 130, 250, 18, WOOD, 3) + rect(480, 148, 16, 382, WOOD, 0) + pot(160, 410, .9) + pot(570, 130, .9) + arr(260, 440, 260, 520, RED, 10) + arr(660, 160, 660, 520, RED, 10) + big(190, 290, 'low shelf', 32) + big(570, 348, 'high', 32) + big(570, 386, 'shelf', 32) + big(190, 572, 'small hit', 28) + big(640, 572, 'hard hit', 30, RED))
# 4 look alike
def tum2(x, y): return glass(x, y, 1.15, '#f2a23a')
put('expl.4.0', rect(30, 40, 740, 230, PAPER, 14) + rect(30, 310, 740, 250, PAPER, 14) + tablet(250, 150, 2.2) + tablet(550, 150, 2.2) + Q(400, 180) + big(400, 246, 'Which one is the sweet?', 30) + tum2(250, 414) + tum2(550, 414) + Q(400, 440) + big(400, 540, 'Which one is the drink?', 30))
# 5 grip
def foot(x, y): return g(path('M-120,-190 L-50,-190 L-44,-90 Q30,-70 100,-40 Q128,-20 112,0 L-116,0 Q-136,-30 -124,-90 Z', SKIN), x, y)
def tiles(x, y, w): return rect(x, y, w, 46, '#dfe8ec', 0) + ''.join(thin(x + k * w / 4, y, x + k * w / 4, y + 46, INK, 3) for k in (1, 2, 3))
put('expl.5.0', big(200, 70, 'dry floor', 34) + big(600, 70, 'wet floor', 34) + foot(215, 380) + tiles(40, 380, 320) + foot(600, 364) + tiles(440, 380, 320) + rect(440, 365, 320, 15, '#4f9fdc', 0) + big(200, 480, 'foot and tiles touch:', 28) + big(200, 516, 'they grip', 28) + big(600, 480, 'water in between:', 28, BLUE) + big(600, 516, 'the foot slides', 28) + arr(640, 250, 760, 250, RED, 10))
# 6 deep water
put('expl.6', '<rect width="800" height="600" fill="#e8f1f5"/>' + rect(-10, 520, 820, 90, '#cfdde2', 0) + person(560, 190, 1.25, PINK, [(-118, 130), (56, 150)], '#4a5a8a') + person(390, 300, .95, '#f29a38', [(-92, 130), (52, 130)]) + path('M70,400 L330,400 L306,530 L94,530 Z', '#4aa3a2') + el(200, 400, 130, 22, WATER) + el(290, 396, 12, 6, '#dff3fb') + path('M150,392 L200,392 L190,404 L160,404 Z', '#f0c14a') + poly([(174, 390), (174, 356), (200, 390)], '#fff'), )
put('expl.6.0', rect(-10, 500, 820, 110, '#a9c978', 0) + path('M50,330 L170,330 L154,460 L66,460 Z', BLUE) + el(110, 330, 60, 13, WATER) + path('M52,326 Q110,220 168,326', w=6) + path('M230,350 L420,350 L400,460 L250,460 Z', '#4aa3a2') + el(325, 350, 95, 16, WATER) + rect(490, 210, 240, 250, '#9aa0ab', 6) + f'<rect x="506" y="260" width="208" height="186" fill="{WATER}"/>' + el(400, 545, 300, 34, WATER) + big(110, 196, 'bucket', 32) + big(325, 320, 'tub', 32) + big(610, 190, 'water tank, cut open', 28) + big(400, 556, 'pond', 32))
# 7 the road
put('expl.7.0', road(330, 130) + g(f'<g opacity=".35">{bus(0, 0, 1)}</g>', 180, 400, .8) + bus(600, 400, .8) + line([(335, 300), (335, 480)], 6, f'stroke="{RED}"') + line([(757, 300), (757, 480)], 6, f'stroke="{RED}"') + arr(345, 500, 750, 500, RED, 9) + big(545, 545, 'the bus is still rolling', 32, RED) + big(300, 190, 'brake pressed', 28) + big(300, 222, 'here', 28) + arr(322, 236, 334, 292, INK, 4) + big(690, 190, 'bus stops', 28) + big(690, 222, 'here', 28) + arr(718, 236, 752, 292, INK, 4))
put('expl.7.1', road(470, 140) + bus(270, 490, 1.3) + circ(472, 322, 15, SKIN) + path('M456,320 Q458,302 474,304 Q490,306 488,320 Z', '#2b2233') + dashed([(490, 322), (790, 452)], RED, 5) + person(572, 404, .3) + big(540, 200, 'The driver looks', 30, RED) + big(540, 236, 'along this line', 30, RED) + arr(600, 250, 620, 366, RED, 4) + big(600, 560, 'child, below the line', 28, '#fff') + thin(575, 532, 573, 496, '#fff', 4))
# 8 lost
def stall(x, y, f): return rect(x, y, 84, 44, f, 4)
def kidtop(x, y, f='#f29a38'): return circ(x, y, 15, f) + circ(x, y, 8, '#2b2233')
def fair(x0): return rect(x0, 90, 350, 350, '#ead3a5', 10) + stall(x0 + 30, 200, GREEN) + stall(x0 + 226, 200, GREEN) + stall(x0 + 133, 310, GREEN)
L, R = 35, 415
put('expl.8.0', fair(L) + fair(R) + big(210, 60, 'both walk', 34) + big(590, 60, 'the child stays', 34)
    + dashed([(L + 175, 150), (L + 20, 170), (L + 20, 410), (L + 240, 410)], '#d9731a', 6) + arr(L + 230, 410, L + 262, 410, '#d9731a', 6) + dashed([(L + 320, 390), (L + 334, 260), (L + 334, 120), (L + 120, 110)], PINK, 6) + arr(L + 130, 110, L + 90, 110, PINK, 6) + kidtop(L + 175, 150) + circ(L + 320, 400, 20, PINK) + circ(L + 320, 400, 10, '#2b2233')
    + dashed([(R + 320, 390), (R + 334, 260), (R + 334, 150), (R + 220, 150)], PINK, 6) + arr(R + 230, 150, R + 200, 150, PINK, 6) + kidtop(R + 175, 150) + circ(R + 320, 400, 20, PINK) + circ(R + 320, 400, 10, '#2b2233')
    + kidtop(150, 490) + big(178, 500, 'child', 28, INK, 'start') + circ(300, 490, 20, PINK) + circ(300, 490, 10, '#2b2233') + big(332, 500, 'grown-up', 28, INK, 'start') + rect(510, 472, 50, 32, GREEN, 4) + big(572, 500, 'stall', 28, INK, 'start') + big(400, 560, 'a fair, seen from above', 28))
# 10 no
put('expl.10', rect(-10, 540, 820, 70, '#e3d5b8', 0) + person(330, 250, 1.1, '#f29a38', [(-52, 140), (96, 64)], mouth='shut') + limbs([f'M{432 + k * 10},318 L{428 + k * 15},{286 - (k in (1, 2)) * 8}' for k in range(4)] + ['M428,326 L412,308'], 8, SKIN) + circ(446, 326, 18, SKIN) + bubble(470, 110, 240, 'No, stop.', 392, 236, 38))
# 14
put('expl.14.0', scissors(230, 300, 1.35) + scissors(570, 300, 1.35, False) + big(230, 490, 'round tips', 32) + big(230, 528, "children's scissors", 28) + big(570, 490, 'pointed tips', 32) + big(570, 528, 'for grown-ups', 28))

# things you need
put('flow.e1', counter(330) + ''.join(glass(x, 250, 1.1) + label(x, 346, t) for x, t in ((180, 'A'), (330, 'B'), (480, 'C'))) + ''.join(steelplate(x, 480, 90) + label(x, 520, t) for x, t in ((180, 'A'), (400, 'B'), (620, 'C'))) + limbs(['M600,300 L690,250'], 9, GREY) + el(592, 306, 30, 17, STEEL, -28) + Q(330, 140, 80))
hs = lambda x, y, s=.62: g(limbs(['M0,70 L0,40'], 50, SKIN) + limbs(['M-32,20 L-40,-52', 'M-10,10 L-13,-76', 'M12,10 L14,-74', 'M33,20 L42,-50', 'M-30,60 Q-64,36 -80,4'], 18, SKIN) + f'<ellipse cx="0" cy="34" rx="42" ry="40" fill="{SKIN}"/>', x, y, s)
def sign(x, y, n, s=1): return g(rect(-95, -120, 190, 240, PAPER, 4) + (hs(6, 10, 1) if n == 1 else hs(-38, 10, .62) + hs(50, 10, .62) if n == 2 else person(0, -58, .55, BLUE, None, '#4a5a8a', bun=False)), x, y, s)
def bits(x, y, n, dx=78): return ''.join(rect(x + (k % 6) * dx, y + (k // 6) * 66, 62, 50, PAPER, 3) for k in range(n))
put('flow.a1', sign(150, 170, 1) + sign(400, 170, 2) + sign(650, 170, 3) + bits(60, 370, 12) + pencil(640, 400, -20) + g(rect(-60, -13, 100, 26, GREEN, 3) + poly([(40, -13), (40, 13), (68, 0)], GREEN), 640, 480, 1, -20) + big(290, 545, '12 small pieces of paper', 30))
put('flow.a4', ''.join(teddy(110 + k * 130, 180, 1.05, f) for k, f in enumerate(('#b57a48', '#e9e4da', '#f0a0bd', '#8fb4e0'))) + chair(260, 530, 1) + chair(400, 530, 1) + poly([(580, 470), (690, 450), (710, 510), (600, 530)], '#f6d84a') + big(645, 570, 'paper "peel"', 28) + big(680, 200, '4 toys', 30) + big(330, 572, '2 chairs', 30))
put('flow.p1', sheet(60, 90, 500, 130) + ''.join(rect(78 + k * 67, 122, 60, 66, '#fff', 3) + big(108 + k * 67, 166, str(k + 1), 30) for k in range(7)) + pencil(680, 150, -30) + path('M90,380 L390,380 L420,500 L60,500 Z', STEEL) + path('M116,396 L364,396 L384,484 L96,484 Z', '#e9edf3') + path('M510,390 L700,372 L730,480 L530,500 Z', '#f0a04a') + path('M516,420 L712,404', w=3) + big(310, 262, 'chart with 7 boxes', 30) + big(240, 550, 'tray', 30) + big(625, 550, 'cloth', 30))
put('flow.ch1', box(170, 500, 1.05) + bottle(370, 300, 1.25, True) + bottle(480, 300, 1.25, False) + big(370, 340, 'full', 28) + big(482, 340, 'empty', 28) + tape(640, 200, 1.1) + big(640, 290, 'tape', 28) + book(400, 450, 1.1) + big(400, 490, 'book', 28) + sheet(540, 360, 180, 130) + pencil(630, 430, -20, .9) + big(630, 530, 'paper and pencil', 28) + big(170, 555, 'box with a shelf', 28))

# steps
tbl = lambda x, y: rect(x, y, 300, 190, PAPER, 4) + thin(x + 90, y, x + 90, y + 190) + ''.join(thin(x, y + k * 47, x + 300, y + k * 47) for k in (1, 2, 3)) + big(x + 195, y + 35, 'my guess', 25) + ''.join(big(x + 45, y + 35 + k * 47, t, 27) for k, t in ((1, 'A'), (2, 'B'), (3, 'C')))
put('setup.e1.1', person(400, 130, 1.1, legs=False) + counter(340) + ''.join(glass(x, 256, 1.1) + label(x, 346, t) for x, t in ((120, 'A'), (255, 'B'), (545, 'C'))) + tbl(250, 400))
put('setup.e1.3', window(140, 20, 520, 250) + counter(300) + ''.join(steelplate(x, 360, 100, True) + label(x, 410, t) for x, t in ((150, 'A'), (400, 'B'), (650, 'C'))) + limbs(['M560,540 L690,500'], 10, GREY) + el(545, 545, 34, 19, STEEL, -16) + big(300, 550, 'one spoonful on each', 30, '#fff'))
put('setup.e1.4', counter(430) + tumbler(230, 320, 1.55) + tumbler(480, 320, 1.55) + fingerhand(540, 320, 1) + big(355, 130, 'Which one is warm?', 36))
put('setup.e1.5', window(40, 40, 200, 220) + person(330, 170, 1.15, '#f29a38', [(-96, 96), (-36, 104)], legs=False) + g(el(0, 0, 90, 16, STEEL), 214, 288, 1, -14) + counter(400) + steelplate(470, 440, 80) + label(470, 480, 'B') + steelplate(660, 440, 80) + label(660, 480, 'C') + label(200, 480, 'A') + Q(540, 200))
put('setup.a1.2', rect(-10, 430, 820, 180, '#e3d5b8', 0) + person(230, 230, 1.15, '#f29a38', [(-52, 150), (74, 130)], sit=True) + rect(450, 250, 260, 290, PAPER, 4) + person(520, 330, .6, BLUE, None, '#4a5a8a', bun=False) + ''.join(rect(590 + (k % 2) * 56, 290 + (k // 2) * 76, 46, 40, '#ffe9a8', 3) for k in range(6)) + Q(430, 170))
put('setup.a2.0', scissors(210, 290, 1.35) + big(210, 500, 'round tips', 32) + path('M470,210 L710,210 L710,450 L470,450 Z', '#3f4450') + ''.join(thin(472, y, 708, y, '#5d6475', 5) for y in (270, 330, 390)) + el(590, 210, 120, 20, '#3f4450') + el(590, 190, 74, 15, '#5d6475') + rect(572, 164, 36, 18, '#5d6475', 5) + big(590, 500, 'a lid on a water tank', 32))
put('setup.a4.2', rect(-10, 400, 820, 210, '#e3d5b8', 0) + person(250, 210, 1.15, '#f29a38', [(-60, 168), (72, 186)], sit=True) + poly([(270, 450), (520, 450), (550, 560), (240, 560)], PAPER) + g(rect(-50, -11, 84, 22, RED, 3) + poly([(34, -11), (34, 11), (58, 0)], RED), 352, 434, 1, 50) + ''.join(teddy(610 + (k % 2) * 115, 330 + (k // 2) * 140, .7, f) for k, f in enumerate(('#b57a48', '#e9e4da', '#f0a0bd', '#8fb4e0'))) + Q(385, 170))
stove = rect(560, 300, 250, 22, '#e0aa5a', 0) + rect(570, 322, 240, 290, '#c98f4e', 0) + rect(600, 272, 180, 28, '#4a4f5c', 4) + path('M630,206 L750,206 L744,262 L636,262 Z', STEEL) + limbs(['M750,220 L790,214'], 9, '#3a3340') + path('M655,190 q-10,-20 0,-38 M690,190 q-10,-20 0,-38 M725,190 q-10,-20 0,-38', w=4, col=GREY)
put('setup.p1.2', rect(-10, 552, 820, 60, '#e3d5b8', 0) + stove + person(480, 210, 1.25, PINK, [(-56, 150), (126, 42)], '#4a5a8a') + person(140, 300, .95) + bubble(30, 90, 220, 'Is it hot?', 140, 250))
put('setup.ch1.3', counter(420) + box(210, 424, 1.0) + bottle(210, 404, 1, True) + bottle(210, 250, .95, False) + poly([(390, 400), (560, 400), (590, 432), (420, 432)], '#e6c793') + big(490, 480, 'card', 28, '#fff') + tape(480, 300) + big(490, 375, 'tape', 28) + book(680, 420, 1.1) + big(680, 480, 'book', 28, '#fff') + Q(630, 200))
put('setup.ch1.4', sheet(160, 90, 420, 420) + pencil(620, 260, 100) + ''.join(g(rect(-50, -11, 84, 22, f, 3) + poly([(34, -11), (34, 11), (58, 0)], f), x, 300, 1, 90) for x, f in ((680, RED), (730, BLUE))))

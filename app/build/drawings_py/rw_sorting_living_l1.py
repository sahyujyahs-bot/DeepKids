# python3 rw_sorting_living_l1.py <out>: pictures of the lesson "Sorting living things" (L1)
import math, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from insects_l3 import INK, circ, dot, el, g, line, poly, wrap
from l45_h4 import path, rect
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SKIN, HAIR, GR, DG, RED, PAPER = '#b9794f', '#2b2340', '#5fae4a', '#3b8a3a', '#d8412f', '#fffdf5'
def save(k, b): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
def th(x1, y1, x2, y2, w=4, c=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def bent(pts, w=5, c=INK): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def arrow(x1, y1, x2, y2, c=RED, w=5):
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d: (x2 - 20 * math.cos(a + d), y2 - 20 * math.sin(a + d))
    return th(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), w, c) + f'<polygon points="{x2},{y2} {q(.5)[0]},{q(.5)[1]} {q(-.5)[0]},{q(-.5)[1]}" fill="{c}"/>'
def tube(d, w, c): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 7}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
# ---- animals, each about 160 wide, feet near y=60
def crow(bent_feather=False, body='#2a2d3a', neck='#8b8f9c', spots=False, eye='#fff'):
    b = th(-4, 24, -8, 60) + th(12, 22, 12, 60) + th(-18, 60, 2, 60) + th(2, 60, 24, 60)
    b += poly([(-38, 4), (-96, 16), (-92, 34), (-30, 22)], body) + el(0, 2, 50, 28, body, -14) + el(34, -20, 20, 22, neck, 20) + circ(46, -34, 20, body)
    b += poly([(62, -42), (94, -30), (62, -24)], '#4a4d57' if body != '#9a6b43' else '#b9b58f') + circ(50, -38, 5, eye) + dot(51, -38, 2.5) + el(-10, 4, 32, 15, '#3d4152' if not spots else '#85582f', -10)
    if spots: b += ''.join(dot(x, y, 3.6, '#fff') for x, y in [(-80, 22), (-62, 18), (-45, 14), (-28, 2), (-12, 0), (4, 2), (-18, 12), (0, 12), (22, 6), (30, -12), (38, -24), (20, -8), (14, 18), (-8, 22), (44, -48)])
    if bent_feather: b += path('M-20,-12 Q-40,-36 -24,-56 Q-8,-38 -6,-18Z', '#3d4152')
    return b
def koel(f=False): return crow(body='#9a6b43' if f else '#20222e', neck='#9a6b43' if f else '#20222e', spots=f, eye='#d8412f')
def hen():
    y = '#e8a92f'; b = th(-6, 30, -8, 60, 5, y) + th(14, 30, 14, 60, 5, y) + th(-20, 60, 4, 60, 5, y) + th(6, 60, 26, 60, 5, y)
    b += path('M-36,0 Q-86,-28 -78,-62 Q-50,-52 -22,-20Z', '#7a3b1d') + el(0, 6, 50, 34, '#c8763a') + path('M14,-10 Q28,-50 40,-58 L60,-40 Q52,-4 40,16Z', '#c8763a')
    b += circ(50, -50, 17, '#c8763a') + circ(40, -70, 7, RED) + circ(51, -74, 7, RED) + circ(61, -69, 6, RED) + poly([(65, -56), (84, -47), (65, -42)], '#f0c04a') + el(66, -33, 5, 9, RED) + dot(54, -53, 3.5) + el(-8, 6, 28, 17, '#a85c28', -8)
    return b
def peacock():
    b = path('M-10,-10 Q-70,-22 -170,40 Q-176,62 -150,62 Q-60,50 8,24Z', '#3f9a5a')
    b += ''.join(circ(x, y, 9, '#d9a33a') + dot(x, y, 4.5, '#2448a8') for x, y in [(-152, 47), (-126, 36), (-122, 52), (-98, 24), (-92, 42), (-68, 12), (-60, 30), (-36, 8)])
    b += th(6, 24, 4, 62) + th(22, 22, 22, 62) + th(-6, 62, 12, 62) + th(14, 62, 34, 62)
    b += el(10, 4, 38, 25, '#2c5fc4', -16) + path('M24,-8 Q34,-50 42,-66 L60,-58 Q58,-20 44,12Z', '#2c5fc4') + circ(52, -66, 14, '#2c5fc4') + poly([(64, -70), (82, -62), (64, -58)], '#8a8f9c') + circ(55, -69, 4, '#fff') + dot(56, -69, 2)
    return b + ''.join(th(48, -79, 48 + d, -98, 2.5) + dot(48 + d, -99, 4, '#2c5fc4') for d in (-12, 0, 12))
def ostrich():
    b = th(-10, 10, -14, 62, 7, '#d9a08a') + th(10, 10, 12, 62, 7, '#d9a08a') + th(-14, 62, 2, 62, 7, '#d9a08a') + th(12, 62, 28, 62, 7, '#d9a08a')
    b += el(-48, -8, 18, 14, '#fff', 20) + el(-2, -4, 46, 28, '#2a2d3a') + el(-14, -2, 26, 14, '#454a5c') + tube('M34,-10 Q46,-50 40,-84', 9, '#d9a08a') + el(46, -90, 15, 10, '#d9a08a') + poly([(58, -94), (76, -88), (58, -84)], '#c9a06a') + dot(48, -92, 3)
    return b
def bat():
    w = 'M0,-14 Q-34,-58 -96,-44 Q-112,-10 -104,22 Q-84,4 -70,22 Q-54,6 -42,26 Q-26,8 0,16Z'; f = lambda k: f'<g transform="scale({k} 1)">' + path(w, '#8a6a63') + th(-20, -16, -96, -42, 3) + th(-40, -36, -70, 20, 2.5) + th(-40, -36, -42, 22, 2.5) + '</g>'
    b = th(-8, 34, -10, 48) + th(8, 34, 10, 48) + f(1) + f(-1) + el(0, 8, 20, 30, '#a8683c') + poly([(-15, -28), (-20, -56), (-2, -38)], '#7a4a2c') + poly([(15, -28), (20, -56), (2, -38)], '#7a4a2c') + circ(0, -26, 17, '#a8683c')
    return b + dot(-6, -29, 3.2) + dot(6, -29, 3.2) + el(0, -19, 4, 3, INK) + ''.join(th(x, y, x + 1, y + 7, 2, '#6b3c1c') for x, y in [(-10, 0), (-2, -2), (6, 0), (-12, 12), (-4, 12), (4, 14), (11, 10), (-6, 24), (4, 25)])
def butterfly():
    f = lambda k: f'<g transform="scale({k} 1)">' + el(-42, -24, 42, 28, '#f28c28', 32) + el(-32, 22, 30, 21, '#f2b23a', -30) + dot(-56, -32, 6) + dot(-36, 26, 5) + '</g>'
    return bent([(-4, -34), (-14, -58)], 3) + bent([(4, -34), (14, -58)], 3) + f(1) + f(-1) + el(0, 0, 7, 36, '#5b3c2a')
def ant(num=False, wl=5):
    y = [(-4, -14), (10, -2), (24, 10)]; b = ''; n = 1
    for k, (x0, dx) in enumerate([(22, 30), (6, 0), (-10, -30)]):
        for sg in (-1, 1):
            b += bent([(x0, 8 * sg), (x0 + dx * .6, 34 * sg), (x0 + dx, 60 * sg)], wl)
            if num: b += big(x0 + dx * 1.25, 60 * sg + (28 if sg > 0 else -12), str(k + 1 if sg < 0 else 6 - k), 26, RED)
    b += bent([(58, -8), (76, -24), (92, -22)], 3) + bent([(58, 8), (76, 24), (92, 22)], 3) + el(-46, 0, 34, 20, '#7a3b24') + el(4, 0, 24, 13, '#8f4a2e') + circ(46, 0, 17, '#7a3b24')
    return b + dot(53, -9, 3) + dot(53, 9, 3)
def spider(num=False, wl=5):
    b = ''; L = [(26, 62, 42), (14, 26, 62), (2, -18, 66), (-8, -62, 50)]
    for k, (x0, x1, y1) in enumerate(L):
        for sg in (-1, 1):
            b += bent([(x0, 10 * sg), ((x0 + x1) / 2 + 4, y1 * .75 * sg), (x1, y1 * 1.05 * sg)], wl)
            if num: b += big(x1 * 1.15 + 2, y1 * 1.05 * sg + (30 if sg > 0 else -12), str(k + 1 if sg < 0 else 8 - k), 26, RED)
    return b + el(-34, 0, 32, 26, '#6b5a4a') + circ(14, 0, 20, '#7d6a57') + dot(26, -6, 3.2) + dot(26, 6, 3.2) + dot(-40, -8, 4, '#c9b08a') + dot(-40, 8, 4, '#c9b08a')
def snake():
    d = 'M-88,34 Q-66,-26 -36,14 T18,10 T58,-26'
    return tube(d, 20, '#8f9a3a') + f'<path d="{d}" fill="none" stroke="#5d6524" stroke-width="9" stroke-dasharray="8 9"/>' + bent([(84, -36), (100, -42)], 3, RED) + el(70, -32, 18, 12, '#8f9a3a', -15) + dot(74, -37, 3.2)
def worm(): return tube('M-82,22 Q-50,-24 -12,12 T76,0', 15, '#d98a86') + f'<path d="M-82,22 Q-50,-24 -12,12 T76,0" fill="none" stroke="#b9635f" stroke-width="14" stroke-dasharray="2.5 11"/>' + el(28, 20, 13, 11, '#c46a68')
def fish():
    b = poly([(-52, 0), (-92, -30), (-84, 0), (-92, 30)], '#c97a3a') + path('M-20,-28 Q0,-56 26,-28Z', '#c97a3a') + el(0, 0, 60, 32, '#e8a05a') + path('M-6,26 Q-2,46 -24,46 L-20,24Z', '#c97a3a')
    b += ''.join(f'<path d="M{x},{y} q9,8 0,16" fill="none" stroke="{INK}" stroke-width="2"/>' for x, y in [(-36, -8), (-20, -20), (-20, 0), (-4, -24), (-4, -8), (-4, 8), (12, -18), (12, 2)])
    return b + f'<path d="M32,-22 Q22,0 32,22" fill="none" stroke="{INK}" stroke-width="3"/>' + circ(44, -8, 5, '#fff') + dot(45, -8, 2.5)
def frog():
    c = '#7fb648'; b = path('M-52,36 Q-84,-6 -40,-2 Q-16,8 -30,40Z', c) + bent([(-46, 38), (-66, 52), (-34, 54)], 9, INK) + bent([(-46, 38), (-66, 52), (-34, 54)], 4, c)
    b += path('M-50,26 Q-44,-26 8,-38 Q62,-44 66,-16 Q58,30 10,38 Q-30,42 -50,26Z', c) + tube('M28,24 L32,52 L48,54', 8, c) + tube('M8,30 L8,54 L22,56', 8, c) + circ(34, -40, 12, c) + circ(36, -42, 6, '#fff') + dot(37, -42, 3.4)
    return b + tube('M-24,30 L-40,54 L-14,56', 8, c) + f'<path d="M44,-12 Q58,-12 64,-18" fill="none" stroke="{INK}" stroke-width="3"/>' + dot(-16, -6, 4, '#4f7f28') + dot(2, 8, 4, '#4f7f28') + dot(-30, 10, 4, '#4f7f28')
def gecko():
    c = '#cfae7c'; b = tube('M-30,0 Q-66,18 -92,-8', 9, c)
    for x, dx in ((26, 20), (-20, -16)):
        for sg in (-1, 1): b += tube(f'M{x},{8 * sg} L{x + dx * .4},{30 * sg} L{x + dx},{44 * sg}', 7, c) + ''.join(th(x + dx, 44 * sg, x + dx + a, (44 + 11) * sg, 4) for a in (-8, 0, 8))
    return b + el(2, 0, 42, 17, c) + el(58, 0, 24, 15, c) + dot(64, -11, 4) + dot(64, 11, 4) + ''.join(dot(x, y, 2.6, '#8f7144') for x, y in [(-26, -4), (-14, 6), (-4, -7), (8, 5), (18, -6), (28, 4), (42, 0)])
def cow():
    w = '#f6efe2'; p = '#a8683c'; b = bent([(-62, -24), (-80, 0), (-78, 26)], 4) + el(-78, 30, 6, 9, INK)
    b += ''.join(rect(x, 14, 13, 46, c, 4) + rect(x, 52, 13, 9, '#4a4038', 2) for x, c in ((-54, w), (-32, '#e0d6c4'), (14, '#e0d6c4'), (34, w))) + el(-20, 22, 13, 9, '#eab4a8') + rect(-62, -32, 114, 54, w, 24) + el(-28, -12, 20, 13, p) + el(14, 4, 15, 10, p)
    return b + bent([(56, -60), (50, -76), (60, -80)], 6, '#b9a98a') + bent([(78, -60), (86, -76), (76, -80)], 6, '#b9a98a') + el(46, -50, 13, 7, w, 20) + el(90, -50, 13, 7, w, -20) + path('M50,-62 Q68,-70 84,-62 Q86,-36 78,-22 Q68,-14 58,-22 Q50,-40 50,-62Z', w) + el(68, -24, 13, 9, '#eab4a8') + dot(60, -46, 3.4) + dot(76, -46, 3.4) + dot(64, -24, 2) + dot(72, -24, 2)
def elephant():
    c, d = '#a3a8b4', '#8d93a1'; b = bent([(-62, -22), (-76, 4)], 5) + ''.join(rect(x, 6, 21, 54, k, 5) for x, k in ((-56, c), (-32, d), (2, d), (22, c))) + el(-12, -14, 54, 38, c)
    return b + tube('M66,-22 Q86,10 74,40 Q72,52 84,50', 13, c) + circ(50, -32, 28, c) + bent([(62, -10), (80, -2)], 7, INK) + bent([(62, -10), (80, -2)], 4, '#fffbe8') + el(28, -28, 21, 27, d) + dot(58, -38, 3.6) + ''.join(th(44 + a, -58, 42 + a * 1.2, -68, 2) for a in (0, 6, 12))
def child_bust(): return person(0, 62, .5)
A = dict(crow=crow, hen=hen, peacock=peacock, ostrich=ostrich, bat=bat, butterfly=butterfly, ant=ant, spider=spider, snake=snake, earthworm=worm, fish=fish, frog=frog, gecko=gecko, cow=cow, elephant=elephant, you=child_bust, child=child_bust)
def an(n, x, y, s=1): return g(A[n](), x, y, s)
def named(n, x, y, s=1, dy=100, size=28, t=None): return an(n, x + (38 * s if n == 'peacock' else 0), y, s) + big(x, y + dy, t or n, size)
def card(n, x, y, w=120, h=130, rot=0, name=True):
    s = w / 235 if n != 'peacock' else w / 290; b = rect(-w / 2, -h / 2, w, h, PAPER, 10) + an(n, 16 * s * 2 if n == 'peacock' else 0, -h * .1, s)
    return g(b + (big(0, h / 2 - 12, 'You' if n == 'you' else n, 23) if name else ''), x, y, 1, rot)
def tag(x, y, s, w=None, size=30, f=PAPER): w = w or len(s) * size * .56 + 40; return rect(x - w / 2, y - 32, w, 48, f, 10) + big(x, y + 3, s, size)
def ring(x, y, rx, ry, f='#eef6e4'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{DG}" stroke-width="6"/>'
# ---- people: feet at (x, y)
def person(x, y, s=1, shirt='#e8743b', low='#3f5f9a', arms=((-52, -92), (52, -92)), hair='plait', eyes='open', dress=False, smile=True):
    b = ''
    if dress: b += th(-16, -20, -16, 0, 16, SKIN) + th(16, -20, 16, 0, 16, SKIN) + path('M-32,-168 L32,-168 L48,-14 L-48,-14Z', shirt)
    else: b += rect(-28, -92, 24, 84, low, 5) + rect(4, -92, 24, 84, low, 5) + rect(-34, -168, 68, 84, shirt, 14)
    b += el(-18, -2, 18, 8, '#4a4038') + el(18, -2, 18, 8, '#4a4038')
    if hair == 'plait': b += tube('M30,-206 Q46,-170 38,-140', 11, HAIR)
    if hair == 'bun': b += circ(0, -252, 16, HAIR if not dress else '#7d7a86')
    for (ax, ay), sx in zip(arms, (-30, 30)): b += tube(f'M{sx},-154 L{ax},{ay}', 14, shirt) + circ(ax, ay, 11, SKIN)
    hc = '#9a98a4' if hair == 'bun' else HAIR
    b += rect(-9, -178, 18, 16, SKIN, 3) + circ(0, -206, 36, SKIN) + path('M-37,-206 Q-40,-246 0,-246 Q40,-246 37,-206 Q26,-226 0,-226 Q-26,-226 -37,-206Z', hc)
    b += (dot(-13, -204, 4) + dot(13, -204, 4)) if eyes == 'open' else ''.join(f'<path d="M{k - 8},-204 q8,7 16,0" fill="none" stroke="{INK}" stroke-width="3.5"/>' for k in (-13, 13))
    return g(b + f'<path d="M-11,-188 q11,{9 if smile else 0} 22,0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>', x, y, s)
def hand(x, y, s=1, rot=0, sleeve='#e8743b'):  # a pointing hand, finger tip at (0,0), arm to the right
    return g(rect(112, -24, 90, 50, sleeve, 8) + rect(96, -18, 26, 38, SKIN, 6) + tube('M10,0 L60,0', 13, SKIN) + rect(44, -12, 62, 44, SKIN, 16) + ''.join(th(50, 6 + k * 9, 74, 6 + k * 9, 2.5) for k in range(3)), x, y, s, rot)
def grip(x, y, s=1, rot=0, sleeve='#e8743b'):  # finger and thumb holding something at (0,0), arm to the right
    return g(rect(104, -26, 90, 54, sleeve, 8) + rect(88, -20, 26, 42, SKIN, 6) + rect(38, -24, 62, 52, SKIN, 20) + tube('M6,-8 L50,-12', 12, SKIN) + tube('M6,9 L50,14', 12, SKIN), x, y, s, rot)
# ---- leaves, tip up, stalk down, about 120 tall
def veins(h, w, c='#2f6b2c', n=4): return th(0, 62, 0, -h + 8, 3, c) + ''.join(th(0, 40 - k * (h + 30) / n, sg * w * (1 - .16 * k), 22 - k * (h + 30) / n, 2, c) for k in range(n) for sg in (-1, 1))
def curry(f=DG, h=66, w=24): return th(0, 48, 0, 74, 5, '#4f7f28') + path(f'M0,54 C{-w * 1.5},24 {-w * 1.2},-28 0,{-h} C{w * 1.2},-28 {w * 1.5},24 0,54Z', f) + veins(h, w * .7)
def tulsi(f='#6fb04a', h=58, w=34):
    L, n = [], 7
    for k in range(n + 1):
        t = k / n; y = 50 - t * (50 + h); ww = w * math.sin(math.pi * (t ** .72 * .9 + .08)) ** .8 * 1.05; L += [(ww, y), (ww + 4, y - 9)] if 0 < k < n else [(ww if k == 0 else 2, y)]
    return th(0, 46, 0, 74, 5, '#7a5a7a') + poly([(round(a), round(b)) for a, b in L] + [(-round(a), round(b)) for a, b in reversed(L)], f) + veins(h, w * .65)
def palak(): return th(0, 30, 0, 78, 8, '#a8cf7a') + path('M0,36 Q-16,58 -42,44 Q-54,18 -36,-4 Q-46,-40 0,-64 Q46,-40 36,-4 Q54,18 42,44 Q16,58 0,36Z', '#3f9a4a') + veins(64, 26, '#a8cf7a')
def betel(): return th(0, 30, 0, 76, 5, '#4f7f28') + path('M0,34 Q-26,60 -50,34 Q-64,-4 -32,-30 Q-10,-44 0,-68 Q10,-44 32,-30 Q64,-4 50,34 Q26,60 0,34Z', '#4aa055') + veins(64, 32)
def coriander():
    lobe = lambda x, y, r: g(path('M0,22 Q-34,14 -30,-8 L-20,-4 L-16,-26 L-6,-14 L0,-32 L6,-14 L16,-26 L20,-4 L30,-8 Q34,14 0,22Z', '#63b548'), x, y, 1, r)
    return bent([(0, 76), (0, -10)], 5, '#4f7f28') + bent([(0, 40), (-32, 8)], 4, '#4f7f28') + bent([(0, 40), (32, 8)], 4, '#4f7f28') + lobe(-38, -4, -35) + lobe(38, -4, 35) + lobe(0, -34, 0)
def sprig(n=4):
    b = tube('M0,120 Q6,0 0,-120', 4, '#6f8f3a')
    for k in range(n): b += g(curry(), -44, 70 - k * 52, .62, -62) + g(curry('#459a44'), 44, 58 - k * 52, .62, 62)
    return b + g(curry(), 0, -152, .62)
def spoon(): return el(0, -70, 27, 40, '#d5dae4') + el(0, -72, 17, 28, '#eef1f6') + path('M-7,-32 L7,-32 L11,100 Q0,112 -11,100Z', '#d5dae4')
def plate(x, y, rx=150, ry=54): return el(x, y, rx, ry, '#d7dce6') + el(x, y - 5, rx - 26, ry - 18, '#eef0f5')
def box(x, y, c, w=170, lab=''): return rect(x - w / 2, y, w, 110, c, 8) + rect(x - 52, y + 20, 104, 76, PAPER, 6) + lab
def wing(): return path('M-40,14 Q-30,-34 30,-30 Q52,-26 40,-10 Q44,0 28,4 Q30,16 12,16 Q8,28 -12,24 Q-28,30 -40,14Z', '#8fa6d9') + th(-26, 8, 22, -14, 3) + th(-14, 15, 18, 0, 3)
def wings(): return g(wing(), 34, 0, .7, -8) + f'<g transform="translate(-34 0) scale(-.7 .7) rotate(-8)">{wing()}</g>'
def legs(n=2, sp=26): return ''.join(th((k - (n - 1) / 2) * sp, -26, (k - (n - 1) / 2) * sp, 20, 8, '#8a5a34') + th((k - (n - 1) / 2) * sp, 22, (k - (n - 1) / 2) * sp + 9, 22, 7, '#8a5a34') for k in range(n))
TABLE = rect(-10, 430, 820, 190, '#e3bd84', 0)
FLOOR = rect(-10, 380, 820, 240, '#ecd9ad', 0)
def yesno(x, y, t, w=150): return rect(x - w / 2, y - 40, w, 80, '#cfeab8' if t == 'YES' else '#f4c2b8', 10) + big(x, y + 13, t, 38)
def pile(x, y, top='crow', n=4): return ''.join(rect(x - 60 + k * 5, y - 65 - k * 5, 120, 130, '#3f7f8f', 10) for k in range(n, 0, -1)) + card(top, x, y)

# ---- opening
save('hook', named('crow', 120, 400, 1.15) + named('hen', 335, 400, 1.15) + named('peacock', 610, 400, 1.15) + an('bat', 420, 150, 1.25) + big(590, 165, 'bat', 28))
save('intro', g(spoon(), 130, 290, 1.5) + g(spoon(), 240, 290, 1.5) + big(185, 510, 'two spoons') + g(tulsi(), 540, 300, 1.8) + g(tulsi('#67a845', 60, 32), 700, 300, 1.8) + big(625, 510, 'two leaves, one plant') + big(385, 330, '?', 110, RED))
save('summary', ring(300, 330, 280, 220) + an('crow', 200, 220, 1) + an('hen', 410, 225, 1) + an('peacock', 340, 430, 1.1) + an('bat', 690, 320, .95) + big(690, 410, 'Why not here?', 26, RED))
# ---- cards
def sort4(rule, yes, no): return tag(400, 60, 'Rule: ' + rule, size=34, f='#ffe9a8') + rect(30, 110, 360, 460, '#e6f3d8', 16) + rect(410, 110, 360, 460, '#fae1da', 16) + big(210, 158, 'YES', 36, DG) + big(590, 158, 'NO', 36, RED) + ''.join(named(n, x, y, 1.05, 98) for x, ns in ((210, yes), (590, no)) for n, y in zip(ns, (255, 455)))
save('expl.0', sort4('has wings', ['crow', 'butterfly'], ['cow', 'frog']))
save('expl.0.0', sort4('has four legs', ['cow', 'frog'], ['crow', 'butterfly']))
save('expl.1', an('crow', 200, 270, 1.6) + big(200, 430, 'crow', 32) + big(200, 490, '2 legs', 44, RED) + an('cow', 580, 270, 1.8) + big(580, 430, 'cow', 32) + big(580, 490, '4 legs', 44, RED))
save('expl.1.0', g(ant(True, 4), 200, 270, 1.75) + g(spider(True, 4), 600, 270, 1.75) + big(200, 520, 'ant: 6 legs', 36) + big(600, 520, 'spider: 8 legs', 36) + big(400, 575, 'not to scale', 23))
save('expl.1.1', named('snake', 150, 260, 1.25, 110) + named('earthworm', 410, 260, 1.15, 110) + named('fish', 660, 260, 1.2, 110) + big(400, 480, 'no legs', 44, RED))
def round_(x, body, n, a): return f'<clipPath id="c{x}"><circle cx="{x}" cy="240" r="112"/></clipPath><g clip-path="url(#c{x})">{body}</g><circle cx="{x}" cy="240" r="112" fill="none" stroke="{INK}" stroke-width="5"/>' + big(x, 405, n, 36) + g(A[a](), x, 480, .62)
hr = rect(20, 120, 250, 240, '#a8683c', 0) + ''.join(th(25 + k * 11 + j % 2 * 5, 120 + j * 22, 20 + k * 11 + j % 2 * 5, 148 + j * 22, 3, '#6b3c1c') for k in range(22) for j in range(11))
fe = rect(280, 120, 250, 240, '#2a2d3a', 0) + ''.join(g(path('M0,-34 Q26,-8 0,40 Q-26,-8 0,-34Z', '#4d5266') + th(0, -28, 0, 36, 2.5, '#c9cede'), 300 + k * 40 + j % 2 * 20, 130 + j * 38) for j in range(7) for k in range(6))
sc = rect(540, 120, 250, 240, '#6b7030', 0) + ''.join(path(f'M{550 + k * 36 + j % 2 * 18},{130 + j * 25} q18,-16 36,0 q-4,24 -18,30 q-14,-6 -18,-30Z', '#9fa84a') for j in range(9) for k in range(-1, 7))
save('expl.2', big(400, 62, 'Very close up', 32) + round_(140, hr, 'hair', 'cow') + round_(400, fe, 'feathers', 'crow') + round_(660, sc, 'scales', 'snake') + ''.join(big(x, 560, t, 26) for x, t in ((140, 'cow'), (400, 'crow'), (660, 'snake'))))
ba = ''.join(th(x, 300 - (x - 200) * .12, x + 50, (300 - (x - 200) * .12) + sg * (70 * math.sin(math.pi * min(1, max(.15, (x - 170) / 440))) + 10), 2.5, '#8d93a8') for x in range(215, 600, 16) for sg in (-1, 1))
save('expl.2.0', path('M205,300 Q290,170 520,190 Q650,200 690,240 Q620,330 470,350 Q300,370 205,300Z', '#4d5266') + ba + th(80, 314, 665, 244, 9, '#e9e2cf') + big(210, 480, 'stiff stick in the middle', 30) + arrow(170, 445, 130, 325) + big(590, 480, 'soft, flat part', 30) + arrow(590, 445, 560, 335) + arrow(560, 120, 480, 205) + big(560, 105, 'soft, flat part', 30))
save('expl.3', tag(400, 60, 'Rule: has wings', size=34, f='#ffe9a8') + ring(400, 340, 360, 220) + named('crow', 190, 320, 1.1, 100) + named('bat', 410, 320, 1, 100) + named('butterfly', 620, 320, 1.1, 100))
save('expl.3.0', tag(400, 60, 'Rule: can fly', size=34, f='#ffe9a8') + ring(290, 340, 270, 220) + named('crow', 170, 240, .95, 86) + named('butterfly', 400, 240, .9, 86) + named('bat', 290, 420, .95, 84) + named('ostrich', 680, 340, 1.3, 120) + big(680, 510, 'left out', 30, RED))
save('expl.3.1', tag(400, 60, 'Rule: has feathers', size=34, f='#ffe9a8') + ring(290, 345, 275, 225) + named('crow', 170, 235, .9, 84) + named('hen', 400, 235, .9, 84) + named('ostrich', 170, 410, .8, 78) + named('peacock', 375, 410, .95, 84) + named('bat', 690, 230, .8, 76) + named('butterfly', 690, 420, .95, 90))
bub = lambda x, t, c: el(x, 100, 74, 50, '#fff') + circ(x + (26 if x < 400 else -26), 158, 9, '#fff') + big(x, 114, t, 36, c)
save('expl.4', person(150, 560, 1.25, arms=((-52, -92), (74, -130))) + person(650, 560, 1.25, '#3fa39a', '#7a5a9a', ((-74, -130), (52, -92)), 'short') + bub(130, 'YES', DG) + bub(670, 'NO', RED) + tag(400, 200, 'is pretty', 200, 34, '#ffe9a8') + card('frog', 400, 350, 210, 220))
def palm(x, y): return rect(x - 46, y + 84, 92, 130, '#e8743b', 10) + tube(f'M{x - 58},{y + 30} L{x - 104},{y - 24}', 24, '#d9a47c') + ''.join(tube(f'M{x + d},{y - 50} L{x + d * 1.25},{y - 50 - h}', 24, '#d9a47c') for d, h in ((-46, 76), (-15, 100), (16, 94), (46, 64))) + rect(x - 64, y - 70, 128, 168, '#d9a47c', 36)
save('expl.4.0', tag(400, 50, 'Rule: bigger than my palm', size=32, f='#ffe9a8') + palm(200, 320) + g(tulsi(), 200, 322, .85) + palm(600, 320) + g(betel(), 600, 290, 2.3) + big(330, 470, 'NO', 44, RED) + big(735, 510, 'YES', 44, DG))
save('expl.5', tag(400, 60, 'Rule: has 2 legs', size=34, f='#ffe9a8') + ring(400, 345, 360, 225) + person(210, 455, 1.05) + big(210, 492, 'child', 28) + named('crow', 410, 380, 1.15, 105) + named('hen', 610, 380, 1.15, 105))
save('expl.5.0', tag(400, 60, 'Rule: has hair', size=34, f='#ffe9a8') + ring(400, 345, 360, 225) + person(210, 455, 1.05) + big(210, 492, 'child', 28) + named('cow', 410, 380, 1.15, 105) + named('bat', 630, 340, 1, 95))
def grill(y): return rect(0, y, 800, 18, '#77808f', 4) + ''.join(rect(x, y + 18, 14, 300, '#77808f', 2) for x in range(50, 800, 115))
save('expl.6', rect(0, 0, 800, 600, '#dfe9f2', 0) + grill(440) + g(crow(), 220, 320, 2) + g(crow(True), 590, 342, 1.62) + big(220, 130, 'bigger', 32, RED) + big(590, 180, 'one bent feather', 32, RED) + arrow(570, 195, 560, 245))
pl = tube('M400,540 Q392,330 400,150', 9, '#7a5a7a') + ''.join(g(tulsi(), 400 + sg * d, y, s, sg * 62) for y, d, s in ((420, 82, 1.1), (330, 78, 1.05), (240, 66, .9)) for sg in (-1, 1)) + g(tulsi('#8fce5f'), 400, 110, .85)
save('expl.6.0', rect(0, 0, 800, 600, '#eef5fb', 0) + circ(690, 90, 46, '#ffd24a') + ''.join(th(690 + 58 * math.cos(a), 90 + 58 * math.sin(a), 690 + 80 * math.cos(a), 90 + 80 * math.sin(a), 5, '#f0a92a') for a in [k * .785 for k in range(8)]) + big(690, 205, 'the Sun', 26) + poly([(330, 530), (470, 530), (455, 595), (345, 595)], '#b5613a') + pl + big(200, 92, 'this leaf is in the sun', 28) + arrow(345, 84, 376, 88) + big(635, 530, 'this leaf is in the shade', 26) + arrow(570, 500, 520, 440))
def step(k, x, t, b): return rect(x - 92, 130, 184, 300, PAPER, 14) + circ(x, 130, 28, '#ffe9a8') + big(x, 141, str(k), 32) + b + ''.join(big(x, 470 + 32 * i, l, 28) for i, l in enumerate(t.split('|')))
save('expl.7', step(1, 110, 'Guess,|and say why', person(110, 410, .8) + big(165, 215, '?', 50, RED)) + step(2, 303, 'Look|closely', g(curry(), 292, 290, 1.5) + f'<circle cx="310" cy="235" r="42" fill="#dff0fa" fill-opacity=".5" stroke="{INK}" stroke-width="6"/>' + th(340, 266, 372, 306, 12, '#8a5a34')) + step(3, 497, 'Compare', g(tulsi(), 455, 285, 1.1) + g(tulsi('#67a845', 66, 30), 540, 285, 1.1)) + step(4, 690, 'Say what|you found', person(690, 410, .8, arms=((-52, -92), (60, -180))) ))
save('expl.8', tag(400, 52, 'Rule: smells strong when I rub it', size=30, f='#ffe9a8') + plate(235, 320, 220, 160) + plate(630, 320, 150, 160) + g(tulsi(), 135, 295, .95) + g(curry(), 235, 320, .95) + g(coriander(), 335, 290, .8) + big(135, 388, 'tulsi', 24) + big(235, 420, 'curry leaf', 24) + big(338, 380, 'coriander', 24) + g(palak(), 630, 300, 1.1) + big(630, 420, 'palak', 24) + big(235, 535, 'YES', 40, DG) + big(630, 535, 'NO', 40, RED))
save('expl.9', rect(0, 0, 800, 600, '#eaf3e0', 0) + tube('M-20,400 Q400,360 820,410', 22, '#8a5a34') + g(koel(), 210, 285, 1.6) + g(koel(True), 590, 285, 1.6) + big(210, 480, 'male koel', 32) + big(590, 480, 'female koel', 32) + big(400, 560, 'both are koels', 30))
cat = ''.join(circ(-52 + k * 22, -6 if k % 2 else 0, 17, '#8fc04a') for k in range(5)) + circ(60, -4, 19, '#5b3c2a') + dot(66, -8, 3.5, '#fff') + ''.join(th(-50 + k * 22, 15, -50 + k * 22, 25, 4) for k in range(6))
save('expl.10', g(path('M-60,24 Q0,-44 70,-4 Q20,44 -60,24Z', GR) + ''.join(circ(x, y, 5, '#fff6c8') for x, y in ((-6, -4), (8, -10), (10, 4), (24, -2))), 400, 110, 1.3) + big(400, 190, 'eggs on a leaf') + g(cat, 660, 300, 1.35) + big(660, 380, 'caterpillar') + tube('M330,425 L470,425', 9, '#8a5a34') + el(400, 478, 24, 46, '#9fae4a') + ''.join(th(380, y, 420, y, 2.5) for y in (462, 478, 494)) + big(400, 566, 'still, in a hard case') + an('butterfly', 140, 290, 1.3) + big(140, 395, 'butterfly') + arrow(500, 130, 610, 230) + arrow(620, 405, 510, 480) + arrow(290, 480, 190, 415) + arrow(180, 200, 290, 130))
save('expl.11', tube('M400,420 L400,330 M400,340 L140,220 M400,340 L400,210 M400,340 L650,220', 12, '#8a5a34') + named('crow', 130, 130, 1, -95) + named('hen', 400, 130, 1, -98) + named('peacock', 670, 140, .95, -115) + g(th(-4, 20, -12, 62, 8) + th(20, 20, 26, 62, 8) + tube('M-30,6 Q-80,0 -120,-14', 14, '#a8683c') + el(4, 0, 48, 24, '#a8683c', -12) + tube('M40,-14 Q60,-30 62,-44', 14, '#a8683c') + el(74, -52, 26, 13, '#a8683c') + dot(74, -56, 3.5) + tube('M30,8 L50,22 L64,14', 6, '#a8683c') + ''.join(path(f'M{x},{y} q-16,-6 -22,8 q14,4 22,-8Z', '#d9a35a') for x, y in ((-60, -4), (-84, -8), (-30, -12), (-8, -14), (14, -14), (34, 18), (46, 30), (-16, 6), (8, 2), (-104, -12))), 400, 480, 1.1) + big(400, 585, 'an animal with feathers, very long ago', 28))
# ---- flashcards
save('term.1', tag(400, 60, 'has feathers', size=34, f='#ffe9a8') + ring(400, 340, 360, 220) + an('crow', 190, 330, 1.2) + an('hen', 395, 330, 1.2) + an('peacock', 660, 340, 1))
save('term.2', g(hen(), 420, 330, 2.6) + big(150, 130, 'feathers', 38) + arrow(200, 150, 330, 270) + big(700, 110, 'beak', 38) + arrow(690, 130, 645, 190) + big(640, 540, 'two legs', 38) + arrow(560, 525, 475, 465))
save('term.3', g(rect(-150, -170, 300, 340, PAPER, 16) + big(0, -100, 'has wings', 40) + g(wings(), 0, -10, 1.7) + big(0, 125, 'YES or NO', 32, DG), 210, 280) + g(rect(-150, -170, 300, 340, PAPER, 16) + big(0, -100, 'is pretty', 40) + big(0, 60, '?', 130, RED), 590, 280) + big(210, 510, 'everyone can check') + big(590, 510, 'people don\'t agree'))
# ---- things needed
LV = [('curry leaves', lambda: sprig(3), .55), ('tulsi', tulsi, 1), ('palak', palak, 1), ('coriander', coriander, 1)]
def pair(x, y, f, n, s=1): return g(f(), x - 64, y, s) + g(f(), x + 64, y, s) + big(x, y + 105, n, 26)
save('flow.a1', ''.join(g(f(), 110 + 190 * k, 150, s * 1.1) + big(110 + 190 * k, 265, n, 26) for k, (n, f, s) in enumerate(LV)) + plate(220, 420, 170, 70) + plate(580, 420, 170, 70) + big(400, 550, 'two steel plates'))
save('flow.a2', pile(220, 290) + big(220, 420, '16 animal cards') + path('M430,210 L720,210 L740,390 L410,390Z', '#3fa39a') + ''.join(th(424 - k * 6, 240 + k * 45, 726 + k * 5, 240 + k * 45, 5, '#fff') for k in range(3)) + big(575, 440, 'a towel'))
save('flow.a3', pair(210, 140, curry, 'curry leaf', 1.1) + pair(590, 140, tulsi, 'tulsi', 1.1) + pair(210, 400, palak, 'palak', 1) + pair(590, 400, coriander, 'coriander', .9) + big(400, 570, 'two leaves of each kind'))
save('flow.c1', pile(130, 170) + big(130, 290, 'animal cards') + box(325, 120, '#e88a7a', 155) + box(505, 120, '#7fa8dc', 155) + box(685, 120, '#8fc77a', 155) + big(520, 275, 'three boxes') + g(rect(-90, -60, 180, 120, '#fff', 3), 170, 430, 1, -6) + big(170, 540, 'paper') + ''.join(rect(330, 380 + k * 32, 130, 22, c, 6) + poly([(460, 380 + k * 32), (482, 391 + k * 32), (460, 402 + k * 32)], c) for k, c in enumerate((RED, '#3f6fd0', '#f0b92a'))) + big(400, 540, 'crayons') + circ(640, 425, 52, '#e9dca8') + circ(640, 425, 26, '#fff6e0') + big(640, 540, 'tape'))
save('flow.e1', g(spoon(), 80, 150, 1) + g(spoon(), 145, 150, 1) + big(112, 300, 'two spoons', 26) + g(sprig(), 320, 155, .72) + big(320, 300, 'curry leaves', 26) + g(palak(), 500, 150, 1) + big(500, 300, 'palak', 26) + g(betel(), 680, 150, 1) + big(680, 300, 'betel leaf', 26) + rect(40, 350, 150, 180, '#fff', 3) + big(115, 570, 'white paper', 26) + g(rect(-80, -10, 140, 20, '#f2c23a', 3) + poly([(60, -10), (88, 0), (60, 10)], '#e9c9a0'), 320, 440, 1, -35) + big(320, 570, 'pencil', 26) + rect(455, 355, 90, 170, '#2a2d3a', 14) + rect(463, 375, 74, 128, '#bfe0f0', 4) + big(500, 570, 'phone', 26) + circ(670, 415, 50, '#dff0fa') + th(706, 452, 740, 505, 16, '#8a5a34') + big(680, 570, 'magnifying glass', 26))
save('flow.p1', path('M60,110 L230,130 L400,110 L400,330 L230,350 L60,330Z', '#fff') + th(230, 130, 230, 350, 4) + big(230, 400, 'paper, folded into a book', 26) + ''.join(rect(470, 130 + k * 50, 180, 28, c, 7) + poly([(650, 130 + k * 50), (680, 144 + k * 50), (650, 158 + k * 50)], c) for k, c in enumerate((RED, '#3f6fd0', '#f0b92a', GR))) + big(575, 400, 'crayons', 26) + g(betel(), 130, 490, .9) + big(220, 570, 'a leaf', 26) + rect(385, 445, 56, 95, '#fff', 8) + poly([(398, 445), (428, 445), (413, 418)], RED) + big(413, 580, 'glue', 26) + card('bat', 640, 480, 110, 115) + big(640, 578, 'animal cards', 26))
# ---- steps
save('setup.a1.0', TABLE + g(palak(), 300, 330, 1.25, -40) + g(betel(), 480, 320, 1.15, 50) + g(coriander(), 400, 290, 1.25) + g(sprig(3), 290, 420, .75, 70) + g(tulsi(), 500, 420, 1.3, -60) + g(curry(), 400, 440, 1.2, 20) + big(210, 200, 'palak') + big(400, 170, 'coriander') + big(610, 210, 'betel leaf') + big(200, 545, 'curry leaves') + big(590, 545, 'tulsi'))
save('setup.a1.1', g(palak(), 340, 130, .85, -30) + g(betel(), 460, 130, .85, 30) + g(coriander(), 400, 110, .85) + g(tulsi(), 400, 180, .8, 70) + arrow(330, 245, 240, 350) + arrow(470, 245, 560, 350) + plate(210, 440, 180, 80) + plate(590, 440, 180, 80) + big(400, 560, 'Which plate for each leaf?'))
save('setup.a1.2', person(400, 590, 1.5, arms=((-58, -110), (66, -190)), ) + rect(-10, 440, 820, 170, '#e3bd84', 0) + g(betel(), 514, 260, 1) + plate(180, 500, 160, 52) + plate(620, 500, 160, 52) + g(betel(), 130, 480, .7, -40) + g(palak(), 215, 480, .7, 30) + g(tulsi(), 580, 480, .7, -50) + g(curry(), 650, 480, .7, 40) + big(655, 120, 'My rule is …', 34, RED))
tow = path('M330,440 L760,440 L790,560 L300,560Z', '#3fa39a') + th(318, 490, 772, 490, 4, '#fff') + th(308, 530, 782, 530, 4, '#fff')
save('setup.a2.0', FLOOR + tow + person(80, 540, 1.1) + person(215, 540, 1.45, '#7a5ab0', dress=True, hair='plait') + card('spider', 390, 300, 110, 115) + card('hen', 520, 300, 110, 115) + card('cow', 650, 300, 110, 115) + big(545, 200, 'has 2 legs?', 36, RED))
save('setup.a2.1', FLOOR + tow + person(545, 520, 1.25) + person(150, 560, 1.5, '#7a5ab0', dress=True) + rect(245, 60, 440, 80, '#fff', 18) + poly([(262, 138), (300, 138), (232, 172)], '#fff') + big(465, 112, 'Everyone with hair or fur!', 31) + card('fish', 300, 300, 110, 115) + card('bat', 680, 300, 110, 115) + card('frog', 420, 300, 110, 115) + big(545, 590, 'the towel is the group', 26))
save('setup.a2.2', person(270, 570, 1.9, arms=((-58, -84), (100, -150))) + card('crow', 560, 270, 230, 240) + big(400, 60, 'Are we exactly the same?', 34, RED))
row4 = lambda y, s=.8: ''.join(g(f(), 210 + 128 * k, y, s * z) for k, (n, f, z) in enumerate([('', curry, 1), ('', tulsi, 1), ('', palak, 1), ('', coriander, 1)]))
save('setup.a3.0', person(400, 570, 1.6, arms=((-58, -90), (40, -166)), eyes='closed') + rect(-10, 430, 820, 180, '#e3bd84', 0) + g(tulsi(), 494, 290, .7, 30) + row4(510) + big(630, 200, 'feel', 36, RED) + big(630, 250, 'smell', 36, RED))
save('setup.a3.1', person(200, 590, 1.3, arms=((-52, -92), (110, -140))) + person(560, 590, 1.8, '#7a5ab0', dress=True, arms=((-100, -115), (56, -95)), eyes='closed') + rect(-10, 470, 820, 140, '#e3bd84', 0) + row4(530, .6) + g(curry(), 362, 362, .8, 80) + big(560, 90, 'eyes closed', 30, RED))
bx = lambda y, labs=('', '', ''): ''.join(box(x, y, c, 180, l) for x, c, l in zip((160, 400, 640), ('#e88a7a', '#7fa8dc', '#8fc77a'), labs))
save('setup.c1.0', person(130, 470, 1.25) + bx(430) + card('crow', 330, 230, 110, 115, -8) + card('snake', 460, 250, 110, 115, 5) + card('cow', 590, 220, 110, 115, -4) + card('bat', 710, 255, 110, 115, 8) + big(240, 180, '?', 70, RED))
save('setup.c1.1', TABLE + bx(140) + rect(250, 340, 240, 170, PAPER, 10) + hand(420, 450, 1, 14) + g(rect(-4, -11, 90, 22, RED, 4) + poly([(-4, -11), (-28, 0), (-4, 11)], RED), 410, 432, 1, -40) + bent([(300, 440), (325, 420), (350, 445), (378, 448)], 5, RED) + big(400, 70, 'a label with no words') + card('butterfly', 130, 500, 110, 115, -6))
save('setup.c1.2', person(300, 490, .95, '#f0b92a', hair='short', arms=((-120, -70), (40, -92))) + person(640, 510, 1.5) + card('crow', 180, 395, 90, 95, -10, False) + bx(430, (g(wings(), 160, 488, .6), g(legs(4, 17), 400, 490, .9), g(snake(), 640, 488, .45))) + big(250, 220, 'looks at the labels') + big(600, 70, 'watches, doesn\'t help'))
save('setup.e1.0', g(spoon(), 130, 290, 1.5) + g(spoon(), 240, 290, 1.5) + big(185, 510, 'two spoons, one set') + g(sprig(), 590, 310, 1.15) + big(590, 510, 'leaves from one plant') + big(390, 320, '?', 110, RED))
import random
random.seed(4); lv8 = ''.join(g(curry(('#3b8a3a', '#459a44', '#4f9f3f')[k % 3], 56 + (k * 7) % 18, 21 + (k * 5) % 9), 210 + 115 * (k % 4), 170 + 190 * (k // 4), 1.15, (k * 11) % 16 - 8) for k in range(8))
save('setup.e1.1', TABLE + rect(120, 50, 530, 450, '#fff', 4) + lv8 + hand(585, 420, 1, 20) + big(400, 560, 'Which two look most alike?'))
save('setup.e1.2', rect(20, 90, 370, 420, '#fff', 6) + rect(410, 90, 370, 420, '#fff', 6) + big(205, 60, '1. Lay one on the other', 29) + big(595, 60, '2. Trace round each leaf', 29) + g(curry(), 190, 390, 1.35) + g(curry('#459a44', 64, 24), 190, 205, 1.35) + grip(205, 285, .8, 12) + arrow(85, 200, 85, 380) + g(curry(), 540, 290, 1.8) + bent([(540, 395), (506, 350), (496, 290), (510, 220), (538, 158)], 4, '#777') + g(rect(6, -9, 110, 18, '#f2c23a', 3) + poly([(6, -9), (-18, 0), (6, 9)], '#e9c9a0'), 556, 156, 1, -28) + grip(600, 130, .75, -14))
save('setup.e1.3', rect(40, 70, 720, 400, '#fff', 6) + g(curry(), 160, 270, 1.9) + g(palak(), 400, 260, 1.9) + g(betel(), 640, 265, 1.8) + big(160, 530, 'curry leaf') + big(400, 530, 'palak') + big(640, 530, 'betel leaf'))
save('setup.e1.4', person(210, 590, 1.6) + rect(-10, 450, 820, 160, '#e3bd84', 0) + rect(390, 130, 340, 240, '#fff', 6) + big(560, 190, 'My guess', 38) + ''.join(th(430, y, 690, y, 3, '#b9bcc8') for y in (235, 280, 325)) + g(curry(), 460, 510, .9, 60) + g(curry('#459a44'), 620, 510, .9, 60))
save('setup.g1.0', FLOOR + yesno(160, 440, 'YES', 200) + yesno(640, 440, 'NO', 200) + pile(400, 420) + big(400, 560, '16 cards in one pile') + big(400, 220, 'Say the name of each animal.'))
held = lambda t, w: tag(0, 0, t, w, 32, '#ffe9a8')
save('setup.g1.1', FLOOR + person(150, 440, 1.5, '#7a5ab0', dress=True, arms=((-50, -96), (82, -190))) + g(held('has wings', 200), 330, 150) + person(640, 420, 1.2, arms=((-70, -130), (52, -92))) + card('gecko', 530, 260, 110, 115) + yesno(290, 520, 'YES', 190) + yesno(540, 520, 'NO', 190) + arrow(500, 335, 350, 460) + arrow(530, 335, 540, 460))
save('setup.g1.2', FLOOR + person(150, 440, 1.5, '#7a5ab0', dress=True, arms=((-50, -96), (70, -190))) + g(held('has fur or hair', 280), 360, 150) + person(650, 420, 1.2, arms=((-70, -130), (52, -92))) + card('you', 535, 265, 120, 130) + yesno(290, 520, 'YES', 190) + yesno(540, 520, 'NO', 190) + big(430, 330, '?', 70, RED))
save('setup.g1.3', ''.join(card(n, x, 290, 230, 260) for n, x in (('bat', 140), ('crow', 400), ('butterfly', 660))) + big(400, 90, 'All three have wings.') + big(400, 520, 'What is different?', 34, RED))
def groups(a=(), b=()): return ''.join(rect(330, y, 440, 190, c, 14) + big(550, y + 34, t, 28) + ''.join(card(n, 410 + 140 * k, y + 112, 125, 130) for k, n in enumerate(ns)) for y, t, c, ns in ((90, 'group 1', '#e6f3d8', a), (320, 'group 2', '#fae1da', b)))
secret = lambda x, y: g(rect(-45, -58, 90, 116, '#3f7f8f', 8) + big(0, 20, '?', 60, '#fff'), x, y)
save('setup.g2.0', person(160, 560, 1.7, '#7a5ab0', dress=True, arms=((-28, -120), (28, -120))) + secret(160, 350) + groups(('crow', 'hen', 'peacock'), ('bat', 'cow', 'snake')))
save('setup.g2.1', person(150, 410, 1.35, arms=((-26, -115), (26, -115))) + secret(150, 250) + groups() + ''.join(card(n, 75 + 125 * k, 510 if k < 2 else 560, 100, 110) for k, n in enumerate(('ant', 'frog'))) + big(550, 180 + 20, 'fits my rule') + big(550, 430, 'doesn\'t fit my rule') + big(550, 560, 'Choose 6 animals in all.'))
save('setup.g2.2', ''.join(g(rect(-110, -130, 220, 260, PAPER, 14) + big(0, 90, t, 34) + b, x, 320) for x, t, b in ((140, 'has wings', g(wings(), 0, -30, 1.5)), (400, 'has 4 legs', g(legs(4), 0, -30, 1.7)), (660, 'has a beak', g(circ(-14, 0, 46, '#2a2d3a') + poly([(24, -22), (92, 2), (24, 20)], '#e8a92f') + circ(-4, -12, 9, '#fff') + dot(-2, -12, 5), -18, -30, 1)))) + big(400, 110, 'Which was the hardest to guess?', 34, RED))
def book(l, r, x=400, y=70, w=340, h=440): return rect(x - w, y, w, h, '#fff', 8) + rect(x, y, w, h, '#fff', 8) + th(x - w + 30, y + 130, x - 30, y + 130, 3, '#b9bcc8') + th(x + 30, y + 130, x + w - 30, y + 130, 3, '#b9bcc8') + l + r
save('setup.p1.0', book(g(wings(), 230, 120, 1.1) + big(230, 180, 'has wings'), g(legs(), 570, 115, 1) + big(570, 180, 'has two legs')) + g(rect(0, -14, 130, 28, RED, 6) + poly([(0, -14), (-28, 0), (0, 14)], RED), 520, 400, 1, -30) + big(400, 560, 'one rule at the top of each page'))
save('setup.p1.1', rect(180, 30, 440, 540, '#fff', 8) + g(wings(), 400, 80, 1.1) + big(400, 145, 'has wings') + th(210, 165, 590, 165, 3, '#b9bcc8') + an('crow', 310, 260, .95) + card('butterfly', 490, 270, 120, 130, 4, False) + bent([(300, 470), (296, 440), (318, 424), (345, 432), (372, 420)], 5, '#77808f') + g(rect(-4, -11, 90, 22, '#77808f', 4) + poly([(-4, -11), (-28, 0), (-4, 11)], '#77808f'), 396, 408, 1, -40) + hand(412, 424, 1, 12))
save('setup.p1.2', FLOOR + person(230, 560, 1.4, arms=((-26, -104), (72, -120))) + person(610, 580, 1.75, '#8a5ab0', dress=True, hair='bun') + g(book(g(wings(), -45, 32, .5) + g(crow(), -45, 84, .4), g(legs(), 45, 32, .5) + g(hen(), 45, 86, .4), 0, 0, 95, 130).replace('x2="-30"', 'x2="-10"'), 350, 300))
# ---- worksheets
def grid(ns, cols, s, y0, dy, sub=92): w = 800 / cols; return ''.join(named(n, w * (k % cols + .5), y0 + dy * (k // cols), s, sub, 28) for k, n in enumerate(ns))
white = lambda b: re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{3,6})"', lambda m: m[0] if m[2] in (INK, '#fff') else (f'{m[1]}="#fff"' if m[1] == 'fill' else f'{m[1]}="{INK}"' if 'x1' in m[0] else m[0]), b)
def lineart(ns):
    b = grid(ns, 3, 1.15, 170, 270, 108); t = re.sub(r'fill="#(?!fff"|fff6e0|1f2440)[0-9a-fA-F]{3,6}"', 'fill="#fff"', b)
    return re.sub(r'stroke="#(?!1f2440)[0-9a-fA-F]{3,6}"', 'stroke="#fff"', t)
save('ws.ws-core.0', rect(0, 0, 800, 600, '#fff', 0) + lineart(['crow', 'butterfly', 'bat', 'spider', 'snake', 'cow']))
save('ws.ws-core.1', ''.join(named(n, 170, 75 + 140 * k, .68, 66, 26) + dot(310, 75 + 140 * k, 7) + dot(600, 75 + 140 * k, 7) + big(660, 92 + 140 * k, d, 50) for k, (n, d) in enumerate(zip(('ant', 'spider', 'cow', 'crow'), '2468'))))
save('ws.ws-core.3', grid(['crow', 'peacock', 'bat', 'hen'], 2, 1.3, 150, 280, 118))
save('ws.ws-core.6', rect(-10, 400, 820, 220, '#dcc79a', 0) + an('hen', 200, 375, 1.2) + an('cow', 530, 330, 2) + big(200, 510, 'hen', 32) + big(530, 510, 'cow', 32))
save('ws.ws-core.9', ''.join(an(n, 200 + 400 * (k % 2), 130 + 290 * (k // 2), 1.25) + th(90 + 400 * (k % 2), 262 + 290 * (k // 2), 310 + 400 * (k % 2), 262 + 290 * (k // 2), 3) for k, n in enumerate(('fish', 'crow', 'cow', 'snake'))))
save('ws.ws-stretch.0', grid(['cow', 'child', 'bat', 'elephant', 'fish', 'frog', 'earthworm', 'hen'], 4, .88, 180, 250, 95))
save('ws.ws-stretch.8', f'<circle cx="290" cy="245" r="190" fill="#cfe0f5" fill-opacity=".6" stroke="{INK}" stroke-width="5"/><circle cx="510" cy="245" r="190" fill="#fbe0a8" fill-opacity=".6" stroke="{INK}" stroke-width="5"/>' + big(205, 245, 'has wings', 32) + big(600, 245, 'has 2 legs', 32) + big(400, 235, 'has', 26) + big(400, 268, 'both', 26) + an('crow', 170, 520, .9) + an('butterfly', 400, 520, .9) + person(620, 590, .55) + big(700, 530, 'you', 28))
save('ws.ws-stretch.9', ring(400, 300, 350, 250) + an('ant', 230, 200, 1.1) + an('ant', 540, 170, 1.1) + an('ant', 400, 320, 1.1) + an('butterfly', 210, 380, 1.15) + an('butterfly', 590, 380, 1.15))
# ---- story and around you
rain = ''.join(th(x, y, x - 10, y + 32, 3, '#dbe6f0') for x, y in [(random.randint(10, 790), random.randint(5, 560)) for _ in range(60)])
save('story.4', rect(0, 0, 800, 600, '#a9b6c6', 0) + rain + grill(440) + g(crow(), 220, 320, 2) + g(crow(True), 590, 342, 1.62))
def pigeon(): return g(crow(body='#8f9bb0', neck='#5f9a86'), 0, 0)
save('spot.2', rect(0, 0, 800, 600, '#dfe9f2', 0) + rect(0, 400, 800, 22, '#8a5a34', 4) + ''.join(rect(x, 422, 16, 200, '#8a5a34', 2) for x in range(40, 800, 110)) + g(crow(), 150, 312, 1.4) + g(crow(), 360, 312, 1.4) + ''.join(g(pigeon(), x, 342, .95) for x in (505, 605, 705)) + big(235, 180, 'crows', 32) + big(610, 220, 'pigeons', 32))

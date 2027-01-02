# Pictures for sci.body.inside-a-tooth.L4: python3 rw_tooth_l4.py <out>
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow, curve
from l45_h4 import rect, path, thin, dashed
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
EN, DE, PU, GUM, BONE, OFF, RED, BLUE, GREEN = '#d3e9fb', '#f3d98a', '#ef8fa0', '#f2a0aa', '#e9dcb4', '#f1eee6', '#d94a38', '#4aa3df', '#7ab648'
ACID = '#e8743b'; P = {}
def sv(k, *b): P[k] = ''.join(b)
def t(x, y, s, size=26, a='middle', col=INK): return big(x, y, s, size, col, a)
def tl(x, y, ls, size=26, a='middle', col=INK): return ''.join(t(x, y + i * (size + 6), s, size, a, col) for i, s in enumerate(ls))
def lab(x, y, s, tx, ty, a='start', size=26):  # a name with a line to the thing
    side = (a == 'start' and tx < x) or (a == 'end' and tx > x)
    p = (x + (-10 if a == 'start' else 10), y - 9) if side else (x + {'start': 40, 'end': -40, 'middle': 0}[a], y + 10 if ty > y else y - 28)
    return thin(*p, tx, ty) + dot(tx, ty, 6) + t(x, y, s, size, a)
def ar(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); q = 20; h = lambda d: (round(x2 - q * math.cos(a + d), 1), round(y2 - q * math.sin(a + d), 1))
    return thin(x1, y1, round(x2 - 12 * math.cos(a), 1), round(y2 - 12 * math.sin(a), 1), col, w) + f'<polygon points="{x2},{y2} {h(.5)[0]},{h(.5)[1]} {h(-.5)[0]},{h(-.5)[1]}" fill="{col}"/>'
MO = 'M-85,130 C-115,90 -110,20 -80,5 C-60,-8 -40,0 -25,14 C-10,26 10,26 25,14 C40,0 60,-8 80,5 C110,20 115,90 85,130 '
RO = 'C95,190 85,280 62,330 C50,345 38,330 36,300 C34,250 22,215 0,210 C-22,215 -34,250 -36,300 C-38,330 -50,345 -62,330 C-85,280 -95,190 -85,130Z'
ENP = MO + 'C90,90 82,45 66,36 C45,28 35,40 20,50 C8,56 -8,56 -20,50 C-35,40 -45,28 -66,36 C-82,45 -90,90 -85,130Z'
PUP = 'M-40,100 C-34,78 -18,92 0,94 C18,92 34,78 40,100 C46,140 50,200 55,328 L47,328 C42,240 30,185 0,180 C-30,185 -42,240 -47,328 L-55,328 C-50,200 -46,140 -40,100Z'
def cut(x, y, s=1, hi='edp', pulp=PU, extra=''):  # a back tooth cut in half; hi: the layers in colour
    return g(path(MO + RO, DE if 'd' in hi else OFF) + path(ENP, EN if 'e' in hi else OFF) + path(PUP, pulp if 'p' in hi else OFF) + extra, x, y, s)
def whole(x, y, s=1, root=True, crown='#fffef8', extra=''):
    return g((path('M85,130 ' + RO + ' C-60,140 60,140 85,130Z', '#f4e6bd') if root else '') + path(MO + 'C60,142 -60,142 -85,130Z', crown) + extra, x, y, s)
FR = 'M-70,200 C-85,120 -80,20 -65,5 C-30,-5 30,-5 65,5 C80,20 85,120 70,200 '
def front(x, y, s=1, rl=260, crown='#fffef8'):
    return g(path(f'M-70,200 C-60,{200+rl*.4} -30,{200+rl*.92} 0,{200+rl} C30,{200+rl*.92} 60,{200+rl*.4} 70,200Z', '#f4e6bd') + path(FR + 'C40,215 -40,215 -70,200Z', crown), x, y, s)
def jaw(y, h=200): return rect(-10, y + 34, 820, h, BONE, 0) + rect(-10, y, 820, 34, GUM, 0)
def bac(x, y, s=1, f='#8a5cc2', rod=True, rot=0): return el(x, y, 20 * s if rod else 12 * s, 12 * s, f, rot)
def crowd(x0, y0, x1, y1, n, seed=3, cols=('#8a5cc2', '#3a9d7a', '#d9622b', '#c9467b'), s=1):
    r = random.Random(seed); pts = []; b = ''; k = 0
    while len(pts) < n and k < 4000:
        k += 1; x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        if all(math.hypot(x - a, y - c) > 36 * s for a, c in pts): pts.append((x, y)); b += bac(round(x), round(y), s, cols[len(pts) % len(cols)], len(pts) % 2, r.randint(-60, 60))
    return b
def toffee(x, y, s=1, c='#c9562f'): return g(poly([(-34, 0), (-64, -22), (-64, 22)], '#f6c744') + poly([(34, 0), (64, -22), (64, 22)], '#f6c744') + rect(-38, -24, 76, 48, c, 12), x, y, s)
def drop(x, y, s=1, f=ACID): return g(path('M0,-26 C14,-4 18,4 18,12 A18,18 0 0 1 -18,12 C-18,4 -14,-4 0,-26Z', f), x, y, s)
def rods(x, y, n, h, f=EN, w=34, gaps=0, seed=1):
    r = random.Random(seed); b = ''
    for i in range(n):
        b += rect(x + i * w, y, w - 4, h, f, 8)
    for _ in range(gaps):
        i = r.randrange(n); b += f'<rect x="{x+i*w-2}" y="{y+r.randint(0,int(h*.75))}" width="{w}" height="{r.randint(16,34)}" fill="#fff6df"/>'
    return b
def brush(x, y, s=1, rot=0, n=7):  # bristles point down
    return g(rect(-150, -14, 220, 22, BLUE, 11) + rect(60, -18, 92, 30, BLUE, 10) + ''.join(thin(70 + i * 12, 14, 70 + i * 12, 48, '#2f6f9f', 6) for i in range(n)), x, y, s, rot)
def clock(x, y, r, h, m): 
    a = math.radians(h * 30 + m / 2 - 90); c = math.radians(m * 6 - 90)
    return circ(x, y, r, '#fffef8') + ''.join(dot(x + r * .84 * math.cos(math.radians(i * 30)), y + r * .84 * math.sin(math.radians(i * 30)), 3) for i in range(12)) + thin(x, y, x + r * .48 * math.cos(a), y + r * .48 * math.sin(a), INK, 7) + thin(x, y, x + r * .74 * math.cos(c), y + r * .74 * math.sin(c), INK, 4)
def cup(x, y, w=120, h=150, f='#d8eefb', lvl=.6):
    a = lambda q: w / 2 - 12 * q
    return poly([(x - a(1 - lvl), y + h * (1 - lvl)), (x + a(1 - lvl), y + h * (1 - lvl)), (x + a(1), y + h), (x - a(1), y + h)], f) + path(f'M{x-w/2},{y} L{x-a(1)},{y+h} L{x+a(1)},{y+h} L{x+w/2},{y}')
def shell(x, y, s=1, f='#f3dfc4'): return g(path('M-24,8 L-16,-16 L4,-20 L24,-8 L20,14 L-4,18Z', f), x, y, s)
def q(x, y, size=80): return t(x, y, '?', size, col='#d9622b')
def paper(x, y, w, h, b='', f='#fffef8'): return rect(x, y, w, h, f, 4) + b
def strip(x, y, n, w, h, on=(), f=RED): return ''.join(rect(round(x + i * w, 1), y, w, h, f if i in on else '#fffef8', 0) for i in range(n))
def spoon(x, y, s=1, rot=0): return g(rect(20, -6, 170, 12, '#c3cad6', 6) + el(0, 0, 36, 24, '#d5dbe6'), x, y, s, rot)
def fork(x, y, s=1, paste=True, rot=0):
    return g(''.join(rect(-38 + i * 21, -90, 13, 90, '#d5dbe6', 5) for i in range(4)) + rect(-40, -6, 80, 34, '#d5dbe6', 12) + rect(-8, 24, 16, 120, '#d5dbe6', 7) + (path('M-46,-80 C-20,-96 20,-96 46,-80 L44,-16 C20,-4 -20,-4 -44,-16Z', '#d9b45a') + ''.join(thin(-32 + i * 21, -74, -32 + i * 21, -30, '#a5813a', 2) for i in range(4)) if paste else ''), x, y, s, rot)
def twig(x, y, s=1, rot=0): return g(rect(-90, -11, 170, 22, '#9a6a3a', 9) + ''.join(thin(78, -8 + i * 3, 116, -18 + i * 6, '#d9b67a', 3) for i in range(7)), x, y, s, rot)
# --- opening
sv('hook', el(210, 420, 150, 40, '#c3cad6'), path('M60,420 C70,520 350,520 360,420Z', '#d5dbe6'), ''.join(circ(110 + i * 40, 402 - (i % 2) * 14, 21, '#d9a441') for i in range(6)), t(210, 545, 'roasted chana, hard'), toffee(590, 430, 1.7), t(590, 545, 'a toffee, soft'), whole(400, 60, .85, True, extra=path('M-22,8 C-26,34 -8,46 6,40 C22,32 20,18 16,16Z', '#6b4630')), lab(560, 90, 'a hole', 402, 88), q(690, 250, 130))
def enam(x, hole=0): return rect(x, 330, 170, 150, EN, 0) + (path(f'M{x+50},328 L{x+70},400 L{x+105},410 L{x+122},328Z', '#6b4630') if hole else '')
B4 = [(20, '1. sugar comes'), (215, '2. bacteria eat'), (410, '3. acid comes out'), (605, '4. after months')]
sv('intro.0', ''.join(rect(x, 150, 175, 340, '#fffef8', 6) for x, _ in B4), ''.join(rect(x, 270, 175, 80, '#f3ecc0', 0) + rect(x, 350, 175, 140, EN, 0) for x, _ in B4), ''.join(rect(50 + i * 45, 205 + (i % 2) * 24, 24, 24, '#fff', 3) for i in range(3)), ''.join(bac(x + 45 + i * 45, 308, 1, '#8a5cc2', i % 2) for x, _ in B4[:3] for i in range(3)), ''.join(rect(238 + i * 50, 276, 16, 16, '#fff', 2) for i in range(3)), ''.join(drop(455 + i * 43, 375, .8) for i in range(3)), path('M640,350 L655,420 L715,430 L735,350Z', '#6b4630'), bac(680, 400, 1), ''.join(t(x + 87, 125, s, 23) for x, s in B4), t(108, 188, 'sugar', 24), t(497, 430, 'acid', 24, col='#a8431a'), t(692, 250, 'a hole', 24), t(108, 405, 'enamel', 24), t(108, 318, '', 24), t(400, 560, 'yellow layer: plaque, where the bacteria (purple) live', 25))
# --- cards
sv('expl.0.0', jaw(250, 320), whole(400, 110, 1.05), ''.join([path('M308,262 C303,330 318,420 343,470', w=4)]), lab(590, 160, 'crown', 470, 170), lab(590, 276, 'gum', 560, 268, size=26), lab(590, 400, 'root', 470, 380), lab(210, 530, 'jaw bone', 250, 470, 'end'))
sv('expl.0.1', front(400, 60, 1, 260), rect(250, 60, 4, 200, INK, 0), rect(250, 264, 4, 256, INK, 0), thin(235, 60, 270, 60), thin(235, 262, 330, 262), thin(235, 520, 400, 520), tl(225, 150, ['crown', '1 cm'], 30, 'end'), tl(225, 380, ['root', '1.3 cm'], 30, 'end'), t(640, 170, 'you see this', 26), t(640, 390, 'this is hidden', 26))
C4 = [(BLUE, 'incisors: 4', 'cut'), (RED, 'canines: 2', 'grip and tear'), ('#f0a92e', 'premolars: 4', 'crush'), (GREEN, 'molars: 6', 'grind')]
def arch(cx, cy, rx, ry, cols, r, down=1, nums=False):  # cols from the middle to the back
    b = ''; n = len(cols)
    for sd in (-1, 1):
        for i, c in enumerate(cols):
            a = math.radians(7 + i * (80 / (n - .5))); x, y = cx + sd * rx * math.sin(a), cy - down * ry * math.cos(a)
            b += g(rect(-r[i] * .55, -r[i] * .5, r[i] * 1.1, r[i], c, 10), round(x, 1), round(y, 1), 1, sd * down * math.degrees(a)) + (t(round(x - sd * 56 * math.sin(a), 1), round(y + 9 + down * 52 * math.cos(a), 1), str(i + 1), 24) if nums else '')
    return b
sv('expl.1.0', arch(260, 440, 205, 340, [BLUE, BLUE, RED, '#f0a92e', '#f0a92e', GREEN, GREEN, GREEN], [50, 44, 48, 54, 54, 68, 68, 62]), t(260, 290, 'your tongue', 24), t(260, 320, 'is here', 24), ''.join(rect(530, 120 + i * 100, 40, 40, c, 8) + t(585, 142 + i * 100, a, 27, 'start') + t(585, 172 + i * 100, b, 24, 'start') for i, (c, a, b) in enumerate(C4)))
def side(x, kind):
    top = {'i': 'M-38,0 L38,0', 'c': 'M-38,40 L0,-20 L38,40', 'p': 'M-46,30 L-24,-8 L0,18 L24,-8 L46,30', 'm': 'M-70,30 L-46,-6 L-22,20 L0,-2 L22,20 L46,-6 L70,30'}[kind]; w = {'i': 38, 'c': 38, 'p': 46, 'm': 70}[kind]
    return g(path(f'{top} L{w-8},150 C{w-16},250 14,300 0,310 C-14,300 {-w+16},250 {-w+8},150Z' if kind != 'm' else f'{top} L60,150 C64,230 50,290 40,300 C26,290 20,210 0,200 C-20,210 -26,290 -40,300 C-50,290 -64,230 -60,150Z', '#fffef8') + path(f'M{-w+8},150 C-20,162 20,162 {w-8},150', w=3), x, 130)
sv('expl.1.1', ''.join(side(x, k) + tl(x, 490, [a, b], 25) for x, k, a, b in [(105, 'i', 'incisor', 'thin edge'), (290, 'c', 'canine', 'one point'), (475, 'p', 'premolar', 'two bumps'), (670, 'm', 'molar', 'four or more')]), t(670, 554, 'bumps', 25))
def top(x, y, s=1, g1='#7d6a45', w=9, extra=''): return g(rect(-150, -130, 300, 260, '#fffef8', 70) + path('M0,-118 C-8,-40 10,30 0,118', w=w, col=g1) + path('M-138,0 C-60,14 60,-14 138,0', w=w, col=g1) + ''.join(el(a, b, 46, 36, '#f3f0e6') for a, b in ((-72, -62), (72, -66), (-72, 62), (72, 60))) + extra, x, y, s)
sv('expl.1.2', top(330, 300, 1.35), lab(590, 150, 'bump', 440, 200), lab(590, 330, 'groove', 490, 292), t(330, 545, 'food and germs stay in the grooves', 26))
def milk(x, gy, mr, ay, rl=150):
    b = rect(x - 115, gy, 230, 330, BONE, 0) + rect(x - 115, gy - 4, 230, 34, GUM, 0)
    b += g(path(f'M-38,90 C-34,{90+mr*.5} -18,{90+mr} 0,{90+mr} C18,{90+mr} 34,{90+mr*.5} 38,90Z', '#f4e6bd') + path('M-38,90 C-46,50 -42,6 -32,2 L32,2 C42,6 46,50 38,90Z', '#fffef8'), x, gy - 88)
    return b + front(x, ay, .58, rl, '#fff3c9')
sv('expl.2.0', milk(140, 190, 120, 332, 90), milk(400, 190, 62, 275, 130), milk(660, 190, 14, 228), ''.join(t(x, 70, s, 26) for x, s in ((140, 'about 5 years'), (400, 'about 6'), (660, 'about 7'))), t(400, 566, 'white: milk tooth.  yellow: adult tooth, coming up', 26))
sv('expl.3.0', arch(400, 110, 210, 300, ['#fffef8'] * 5 + [GREEN], [44, 46, 50, 60, 66, 80], -1, True), t(400, 130, 'tongue', 26), t(400, 480, 'middle', 26), ar(392, 512, 270, 512), ar(408, 512, 530, 512), t(400, 560, 'count to each side: number 6 is an adult tooth', 27))
def rowt(y, lost):
    b = rect(60, y + 60, 680, 150, BONE, 0) + rect(60, y + 52, 680, 26, GUM, 0)
    for x, r in ((270, 24 if lost else 0), (530, -24 if lost else 0)): b += g(whole(0, 0, .55), x, y - 20, 1, r)
    if not lost: b += whole(400, y - 14, .42)
    return b + g(path('M-44,40 C-56,10 -40,-22 0,-20 C40,-22 56,10 44,40Z', '#fff3c9'), 400, y + 165) 
sv('expl.3.1', rowt(100, 0), rowt(385, 1), t(400, 48, 'the milk tooth keeps the space open', 27), t(400, 345, 'milk tooth lost too early: the neighbours lean in', 27), t(400, 180, '', 24), t(190, 290, 'adult tooth', 24), thin(262, 282, 352, 272), t(190, 575, 'adult tooth', 24), thin(262, 567, 352, 557))
sv('expl.4.0', cut(330, 90, 1.3, 'e'), lab(560, 130, 'enamel,', 420, 130), t(560, 162, 'thick on top', 26, 'start'), lab(560, 260, 'thin near the gum', 447, 225), lab(560, 400, 'no enamel', 440, 380), t(560, 432, 'on the root', 26, 'start'))
sv('expl.4.1', cut(140, 190, .7, 'e'), circ(185, 205, 20, 'none'), thin(200, 192, 330, 130), thin(200, 218, 330, 470), rods(345, 120, 12, 360), ''.join(thin(345, y, 745, y, '#9fc4e2', 2) for y in ()), t(545, 535, 'rods of crystals, packed side by side', 26))
def bud(x, cells):
    b = g(path('M-70,120 C-100,60 -90,0 -60,-6 C-30,-10 -20,8 0,8 C20,8 30,-10 60,-6 C90,0 100,60 70,120Z', DE) + path('M-70,120 C-100,60 -90,0 -60,-6 C-30,-10 -20,8 0,8 C20,8 30,-10 60,-6 C90,0 100,60 70,120 C74,70 64,34 50,30 C30,26 20,44 0,44 C-20,44 -30,26 -50,30 C-64,34 -74,70 -70,120Z', EN), x, 250, 1.3)
    if cells: b += ''.join(circ(round(x + cx * 1.3), round(250 + cy * 1.3), 13, '#8a5cc2') for cx, cy in ((-104, 100), (-110, 76), (-110, 50), (-104, 24), (-92, 1), (-74, -18), (-51, -24), (-28, -14), (-8, -8), (14, -8), (34, -16), (56, -24), (78, -16), (94, 2), (105, 25), (110, 50), (109, 76), (103, 100)))
    return b
sv('expl.4.2', rect(20, 170, 360, 330, GUM), bud(200, 1), rect(420, 360, 360, 140, GUM), bud(600, 0), t(200, 60, 'still inside the gum', 27), t(600, 60, 'after the tooth comes up', 27), lab(100, 130, 'builder cells', 132, 222, 'start', 25), lab(560, 150, 'cells gone', 600, 262, 'start', 25), t(200, 468, 'enamel (blue) is being made', 24), t(600, 468, 'no cells to add more', 24))
sv('expl.5.0', cut(330, 90, 1.3, 'd'), lab(560, 130, 'enamel', 420, 128), lab(560, 300, 'dentine', 412, 230), tl(560, 332, ['pale yellow,', 'most of the tooth'], 24, 'start'))
sv('expl.5.1', rect(60, 110, 100, 400, PU, 0), rect(160, 110, 480, 400, DE, 0), rect(640, 110, 100, 400, EN, 0), ''.join(rect(160, 145 + i * 82, 480, 30, '#cfeaf5', 0) + path(f'M140,{160+i*82} C260,{154+i*82} 330,{166+i*82} 400,{160+i*82}', w=8, col='#8a5cc2') + el(128, 160 + i * 82, 28, 22, '#8a5cc2') for i in range(5)), t(110, 90, 'pulp', 26), t(400, 90, 'dentine', 26), t(690, 90, 'enamel', 26), t(400, 548, 'blue: liquid in the tubes', 25), t(400, 582, 'purple: a living cell with a thin arm in each tube', 25))
sv('expl.5.2', rect(150, 380, 400, 230, BONE, 0), rect(150, 350, 400, 34, GUM, 0), cut(350, 90, 1.15), ''.join(drop(215, 190 + i * 45, .9, BLUE) for i in range(3)), ar(232, 285, 262, 285, BLUE), tl(110, 160, ['cold', 'water'], 27), lab(590, 130, 'enamel', 448, 238), t(590, 162, 'stops here', 26, 'start'), lab(590, 300, 'bare dentine', 448, 292), lab(590, 420, 'the gum has', 530, 368), t(590, 452, 'moved back', 26, 'start'))
def vess(x, y, s): return g(path('M-51,345 C-46,240 -40,170 -22,120', w=6, col=RED) + path('M-60,345 C-55,300 -52,240 -46,200', w=0.01, col=RED) + path('M51,345 C46,240 40,170 22,120', w=6, col='#d9a400'), x, y, s)
sv('expl.6.0', cut(330, 70, 1.3, 'p'), vess(330, 70, 1.3), lab(560, 190, 'pulp', 335, 215), lab(560, 300, 'nerve (yellow)', 378, 300), lab(560, 400, 'root canal', 397, 420), lab(560, 520, 'opening at the tip', 398, 508), lab(170, 300, 'blood tube', 282, 300, 'end'), )
SW = 'M-52,86 C-40,60 -18,72 0,76 C18,72 40,60 52,86 C60,140 60,210 60,328 L44,328 C42,240 30,200 0,196 C-30,200 -42,240 -44,328 L-60,328 C-60,210 -60,140 -52,86Z'
sv('expl.6.1', path('M110,540 L110,250 C100,120 300,120 290,250 L290,540', '#c98a5e'), el(200, 250, 62, 70, '#e8806a'), ''.join(ar(*a, RED) for a in ((130, 250, 70, 250), (270, 250, 330, 250), (200, 170, 200, 108))), t(200, 60, 'a swollen finger', 27), g(path(MO + RO, DE) + path(ENP, EN) + path(SW, '#e0503f'), 590, 130, 1.1), ''.join(ar(*a, INK, 5) for a in ((575, 270, 537, 270), (605, 270, 643, 270), (590, 245, 590, 214))), t(590, 60, 'a swollen pulp', 27), t(200, 585, 'the skin stretches', 25), t(590, 585, "hard walls, they can't stretch", 25))
sv('expl.7.0', rect(60, 90, 250, 420, '#f4e6bd', 0), rect(490, 90, 250, 420, BONE, 0), ''.join(path(f'M310,{112+i*34} C370,{126+i*34} 430,{126+i*34} 490,{104+i*34}', w=6, col='#c0476b') for i in range(12)), t(180, 300, 'root', 32), t(620, 300, 'jaw bone', 32), lab(400, 60, 'fibres', 400, 122, 'middle'), t(400, 560, 'about a quarter of a millimetre', 26), ar(390, 530, 312, 530), ar(410, 530, 488, 530))
sv('expl.7.1', rect(120, 250, 560, 320, BONE), g(path('M-95,120 C-100,260 -60,370 0,380 C60,370 100,260 95,120Z', '#f3b9a8'), 400, 160), front(400, 90, .95, 260), rect(372, 170, 56, 44, '#c3cad6', 6), thin(120, 192, 680, 192, '#5a6473', 6), ar(470, 120, 580, 120, BLUE, 9), t(650, 128, 'push', 28), tl(600, 400, ['bone taken', 'away here'], 25), tl(205, 400, ['new bone', 'built here'], 25), lab(130, 140, 'wire', 200, 190, 'start'), t(400, 595, '', 24))
def bone(x, y, s=1): return g(path('M-150,-30 C-190,-70 -230,-20 -200,0 C-230,20 -190,70 -150,30 L-8,30 L4,8 L-10,-8 L4,-30Z', '#f6ecd0') + path('M150,-30 C190,-70 230,-20 200,0 C230,20 190,70 150,30 L18,30 L28,8 L14,-8 L26,-30Z', '#f6ecd0') + thin(-140, 0, -14, 0, RED, 5) + thin(140, 0, 30, 0, RED, 5) + ''.join(circ(a, b, 10, '#8a5cc2') for a, b in ((-20, -18), (8, -14), (4, 20), (-22, 16), (34, -18), (36, 18), (-70, 14), (80, 14), (-100, -16), (110, -16))), x, y, s)
sv('expl.8.0', bone(205, 260, .85), t(205, 120, 'a broken bone', 28), lab(25, 400, 'cells (purple)', 145, 274, 'start', 25), lab(235, 400, 'blood tube (red)', 290, 262, 'start', 25), g(path(MO + RO, DE) + path(ENP, EN) + path(PUP, PU) + poly([(50, -14), (112, -14), (112, 46), (84, 30)], '#fff6df').replace('class="o"', '') + path('M52,-2 L84,30 L104,46', w=5), 610, 180, .95), t(610, 120, 'a chipped tooth', 28), t(205, 540, 'cells build new bone', 26), t(610, 560, 'no cells in the enamel', 26))
sv('expl.9.0', jaw(320, 300), whole(400, 90, 1.3, extra=path('M-96,92 C-60,112 60,112 96,92 L86,132 C50,142 -50,142 -86,132Z', '#d9c36a') + path('M-26,12 C-10,28 10,28 26,12 C12,40 -12,40 -26,12Z', '#d9c36a')), rect(230, 340, 340, 250, 'none', 0).replace('class="o"', 'opacity="0"'), lab(590, 120, 'in the groove', 412, 122), lab(590, 250, 'near the gum', 500, 235), lab(130, 345, 'gum', 170, 337, 'end'))
sv('expl.9.1', rect(-10, 430, 820, 180, EN, 0), rect(-10, 400, 820, 30, '#bfe3d6', 0), path('M40,400 C60,180 200,120 400,120 C600,120 740,180 760,400Z', '#f3ecc0'), crowd(110, 190, 690, 375, 46), lab(330, 70, 'slime', 330, 140, 'end'), lab(480, 70, 'bacteria of many kinds', 455, 190), t(400, 422, 'thin coat from saliva', 22 + 2), t(400, 520, 'enamel', 32))
BB = el(0, 0, 110, 66, '#b79ae0')
def sug(x, y): return rect(x - 17, y - 17, 34, 34, '#fff', 4)
sv('expl.10.0', ''.join(t(x, 110, s, 27) for x, s in ((135, '1. sugar comes'), (400, '2. they take it in'), (665, '3. acid goes out'))), *(g(BB, x, 300) for x in (135, 400, 665)), sug(70, 180), sug(135, 170), sug(200, 180), sug(355, 300), sug(405, 290), sug(450, 312), ''.join(drop(600 + i * 65, 430, 1.1) for i in range(3)), ar(600, 352, 600, 395, ACID), ar(665, 368, 665, 395, ACID), ar(730, 352, 730, 395, ACID), ar(135, 195, 135, 232), t(135, 420, 'one bacterium', 25), t(665, 500, 'acid', 28, col='#a8431a'), t(160, 555, 'white squares: sugar', 25), rect(-10, 1, 1, 1, 'none'))
sv('expl.10.1', rods(50, 150, 9, 330), rods(440, 150, 9, 330, gaps=30, seed=5), ''.join(drop(480 + i * 75, 105, .9) for i in range(4)), t(200, 75, 'before', 30), t(590, 62, 'acid', 28, col='#a8431a'), t(200, 540, 'crystals packed tight', 26), t(590, 540, 'mineral gone from the gaps', 26))
def scale(y, marks):
    cs = ['#d94a38', '#e0622f', '#e8823b', '#eea045', '#f2bd55', '#f5d774', '#f6ebaf', '#fffef8', '#e1efe2', '#c6e0d3', '#a8d0c9', '#8bbcc4', '#74a3bb', '#6489ad', '#5870a0']
    b = ''.join(rect(40 + i * 48, y, 48, 70, c, 0) + t(64 + i * 48, y + 104, str(i), 25) for i, c in enumerate(cs))
    return b + ''.join(thin(64 + p * 48, y - 4, 64 + p * 48, yy + 8) + t(64 + p * 48, yy, s, 25) for p, yy, s in marks)
sv('expl.11.0', scale(290, [(2, 240, 'lemon'), (4.2, 180, 'curd'), (7, 240, 'plain water'), (10, 180, 'soapy water')]), thin(64 + 5.5 * 48, 290, 64 + 5.5 * 48, 440, RED, 5), t(330, 470, 'below 5.5, enamel loses mineral', 26, col='#b3331f'), ar(300, 90, 60, 90, ACID, 7), t(180, 65, 'stronger acid', 26), t(400, 550, 'pH scale', 30))
sv('expl.12.0', thin(130, 90, 130, 470, INK, 4), thin(130, 470, 740, 470, INK, 4), rect(132, 130, 606, 130, '#f8cfc4', 0).replace('class="o"', ''), dashed([(130, 260), (740, 260)], RED, 4), path('M130,420 L190,420 C215,400 225,160 260,160 C330,160 420,250 480,275 C560,330 620,410 730,418', w=7, col='#1d5fa0'), ''.join(t(190 + i * 135, 505, s, 25) for i, s in enumerate(('0', '15', '30', '45', '60'))), t(460, 550, 'minutes after the sugar rinse', 26), t(455, 120, 'here enamel loses mineral', 26, col='#b3331f'), tl(68, 190, ['more', 'acid'], 25), tl(68, 400, ['less', 'acid'], 25), t(400, 50, 'about half an hour above the line', 26), ar(335, 300, 218, 300), ar(351, 300, 468, 300))
HR = ['1:00', '2:00', '3:00', '4:00', '5:00', '6:00']
def aft(y, on): return strip(60, y, 10, 68, 70, on) + ''.join(t(60 + i * 136, y + 104, h, 24) for i, h in enumerate(HR))
sv('expl.12.1', t(60, 105, 'Asha: five sweets together at 1:30', 27, 'start'), ''.join(toffee(133 + i * 11, 152 - 0 * i, .5) for i in range(1)), t(185, 160, 'x 5', 26, 'start'), aft(185, (1,)), t(60, 375, 'Farhan: one sweet every hour', 27, 'start'), ''.join(toffee(60 + 68 * i + 20, 412, .5) for i in (1, 3, 5, 7, 9)), aft(440, (1, 3, 5, 7, 9)))
sv('expl.13.0', rect(-10, 380, 400, 230, EN, 0), rect(410, 380, 400, 230, EN, 0), thin(400, 60, 400, 600), t(195, 70, 'after something sweet', 27), t(605, 70, 'between meals', 27), ''.join(drop(80 + i * 110, 180, 1.2) for i in range(3)), t(190, 250, 'acid', 26), ''.join(rect(95 + i * 90, 290, 24, 24, '#fffef8', 3) + ar(107 + i * 90, 430, 107 + i * 90, 325, RED) for i in range(3)), ''.join(drop(500 + i * 110, 180, 1.4, '#9ad4ec') for i in range(3)), t(605, 250, 'saliva', 26), ''.join(rect(506 + i * 90, 290, 24, 24, '#fffef8', 3) + ar(518 + i * 90, 325, 518 + i * 90, 430, '#1d5fa0') for i in range(3)), t(190, 500, 'mineral goes out', 27), t(605, 500, 'mineral comes back', 27), t(190, 560, 'enamel', 25), t(605, 560, 'enamel', 25))
def week(y, out, inn, name):
    return t(40, y, name, 26, 'start') + ''.join(ar(70 + i * 102, y + 130, 70 + i * 102, y + 130 - o * 22, RED, 8) + ar(105 + i * 102, y + 130 - n * 22, 105 + i * 102, y + 130, '#1d5fa0', 8) + t(88 + i * 102, y + 165, f'day {i+1}', 23) for i, (o, n) in enumerate(zip(out, inn)))
sv('expl.13.1', week(80, [4] * 7, [4] * 7, 'as much comes back as goes out: the tooth stays whole'), week(330, [5] * 7, [3] * 7, 'more goes out each day: a hole begins'), t(400, 570, 'red: mineral out.  blue: mineral back', 26))
def sk(x): return rect(x, 200, 340, 240, '#d99a70', 0)
sv('expl.14.0', sk(30), ''.join(circ(50 + i * 34, 225 + j * 40, 14, '#f0c19c') for i in range(10) for j in range(6) if not (abs(50 + i * 34 - 200) < 46 - j * 9)), path('M150,198 L200,330 L250,198Z', '#fff6df'), ''.join(circ(a, b, 14, '#c0476b') for a, b in ((180, 232), (200, 290), (214, 250), (192, 262), (222, 222))), rods(430, 200, 10, 240), path('M545,196 L565,320 L620,330 L645,196Z', '#fff6df'), t(200, 130, 'a cut in skin', 28), t(600, 130, 'a hole in enamel', 28), t(200, 500, 'new cells fill the cut', 26), t(600, 500, 'no cells to fill it', 26), t(200, 545, 'dark red: new skin cells', 24))
H1 = path('M-50,0 C-54,50 -30,80 0,78 C30,76 44,50 36,2 C20,26 -12,22 -25,14Z', '#6b4630')
sv('expl.14.1', ''.join(cut(x, 150, .95, extra=e) for x, e in ((140, H1 + bac(-14, 46, .6) + bac(12, 56, .6, '#3a9d7a', False) + bac(8, 34, .5, '#d9622b')), (400, H1.replace('#6b4630', '#fff6df')), (660, H1.replace('#6b4630', '#9aa3b2')))), ''.join(t(x, 95, s, 26) for x, s in ((140, '1. a hole'), (400, '2. cleaned'), (660, '3. filled'))), tl(140, 530, ['bacteria live', 'in the hole'], 25), tl(400, 530, ['soft part', 'taken out'], 25), tl(660, 530, ['a patch of', 'hard material'], 25))
S4 = [path('M-103,60 C-112,80 -104,112 -94,118 C-86,104 -88,76 -92,62Z', '#ffffff', 5, '#b08a2e'), path('M-22,10 L-12,40 L10,40 L20,12Z', '#6b4630'), path('M-30,8 L-46,72 C-20,92 24,92 46,70 L26,10Z', '#6b4630'), path('M-34,6 L-50,72 L-26,120 L26,120 L48,70 L30,8Z', '#6b4630')]
STG = ['1. white spot', '2. small hole', '3. in dentine', '4. in the pulp']
sv('expl.15.0', ''.join(cut(103 + i * 198, 150, .8, extra=e, pulp='#e0503f' if i == 3 else PU) + t(103 + i * 198, 480, STG[i], 25) for i, e in enumerate(S4)), ''.join(t(103 + i * 198, 530, s, 24, col='#b3331f' if i > 1 else INK) for i, s in enumerate(("doesn't hurt", 'little or no pain', 'cold can hurt', 'throbs'))), t(103, 110, 'can be undone', 24))
sv('expl.16.0', rods(50, 200, 9, 280, gaps=24, seed=8), rods(440, 200, 9, 280, '#b9dfc4', gaps=5, seed=2), ''.join(drop(x + i * 75, 150, .9) for x in (85, 475) for i in range(4)), t(200, 70, 'without fluoride', 28), t(590, 70, 'with fluoride', 28), t(395, 112, 'the same acid', 25, col='#a8431a'), t(200, 535, 'many gaps', 27), t(590, 535, 'few gaps', 27))
sv('expl.16.1', brush(360, 260, 1.9, 180), circ(160, 148, 24, '#8fd6c0'), circ(160, 440, 24, '#7ab648'), lab(300, 120, 'toothpaste', 186, 142), lab(300, 448, 'a pea', 186, 440))
sv('expl.17.0', rect(-10, 250, 820, 360, '#c9a06a', 0), rect(-10, 330, 820, 180, '#a5a097', 0), rect(-10, 510, 820, 100, '#8ccbe8', 0), ''.join(ar(80 + i * 70, 60, 70 + i * 70, 130, BLUE, 5) for i in range(5)), ''.join(ar(130 + i * 120, 350, 130 + i * 120, 500, BLUE, 6) for i in range(3)), ''.join(dot(50 + (i * 97) % 340, 350 + (i * 53) % 145, 9, '#b3331f') for i in range(16)), ''.join(dot(60 + i * 62, 538, 9, '#b3331f') for i in range(12)), rect(636, 120, 30, 440, '#5f7f9a', 4), rect(620, 110, 62, 70, '#5f7f9a', 8), path('M620,150 L575,150 L575,185', w=16, col='#5f7f9a'), path('M682,130 C730,110 750,170 760,220', w=12, col='#5f7f9a'), drop(575, 220, .8, BLUE), t(230, 45, 'rain', 27), t(400, 300, 'soil', 27), t(515, 425, 'rock with fluoride', 27), t(300, 592, 'water under the ground', 25), t(600, 85, 'hand pump', 26), t(330, 222, 'red dots: fluoride', 26, col='#b3331f'))
def jar(x, body): return rect(x - 95, 170, 190, 280, '#d8eefb', 14) + body
FD = lambda x, n, y0, y1: ''.join(dot(x - 70 + (i * 53) % 145, y0 + (i * 37) % (y1 - y0), 8, '#b3331f') for i in range(n))
sv('expl.17.1', jar(140, FD(140, 14, 195, 430)), jar(400, ''.join(el(345 + (i * 47) % 115, 205 + (i * 61) % 215, 20, 13, '#fffef8') for i in range(9)) + FD(400, 12, 205, 420)), jar(660, rect(567, 400, 186, 48, '#f1eee6', 8) + FD(660, 9, 408, 440) + FD(660, 2, 220, 380)), t(140, 130, '1. well water', 26), t(400, 130, '2. stir', 26), t(660, 130, '3. wait', 26), tl(140, 490, ['red dots:', 'fluoride'], 25), tl(400, 490, ['alum and lime', 'make a white fluff'], 25), tl(660, 490, ['it sinks with', 'the fluoride'], 25))
PL = path('M-96,92 C-60,112 60,112 96,92 L86,132 C50,142 -50,142 -86,132Z', '#d9c36a') + path('M-26,12 C-10,28 10,28 26,12 C12,40 -12,40 -26,12Z', '#d9c36a')
def three(x, pl): return whole(x, 190, .95, extra=pl) + rect(x - 120, 318, 240, 40, GUM, 10) + rect(x - 120, 352, 240, 180, BONE, 0)
sv('expl.18.0', three(200, PL.replace('#d9c36a', '#e0cd80')), three(600, ''), ''.join(drop(120 + i * 80, 135, 1, BLUE) for i in range(3)), brush(520, 150, .9), t(200, 70, 'after a rinse', 28), t(600, 70, 'after brushing', 28), t(200, 575, 'most plaque (yellow) stays', 26), t(600, 575, 'plaque rubbed off', 26))
sv('expl.18.1', rect(180, 318, 440, 42, GUM, 12), rect(180, 354, 440, 236, BONE, 0), whole(400, 150, 1.25), rect(200, 372, 400, 0, BONE), t(400, 70, 'top, where you chew', 28), ar(400, 84, 400, 156, '#1d5fa0', 8), ar(130, 230, 262, 230, '#1d5fa0', 8), ar(670, 230, 538, 230, '#1d5fa0', 8), tl(85, 290, ['outside,', 'cheek side'], 26), tl(712, 290, ['inside,', 'tongue side'], 26))
sv('expl.19.0', g(rect(-90, -13, 180, 26, '#9a6a3a', 9), 140, 300), twig(385, 300, 1.05), front(690, 210, .8, 150), twig(590, 262, .7, 0), t(140, 200, '1. a fresh twig', 26), t(395, 200, '2. chew one end', 26), t(655, 170, '3. rub', 26), t(395, 390, 'it splits into fibres', 25), tl(140, 390, ['as thick as', 'a pencil'], 25), t(640, 520, 'rub gently near the gum', 25))
def mix(x, cols, seed): return circ(x, 300, 130, '#f3ecc0') + ''.join(bac(round(x + r * math.cos(a)), round(300 + r * math.sin(a)), .95, c, i % 2, i * 40) for i, (c, r, a) in enumerate((cols[i % len(cols)], (0 if i == 0 else 48 if i < 6 else 96), i * 1.2566 if i < 6 else (i - 6) * .5712) for i in range(17)))
MX = ['#3a9d7a', '#8a5cc2', BLUE, '#c9467b', '#f0a92e']
sv('expl.20.0', mix(200, MX, 1), circ(200, 300, 26, 'none').replace('stroke', 'stroke') + bac(200, 300, 1.2, RED), lab(200, 120, 'one kind to blame', 200, 284, 'middle', 27), g(mix(0, MX, 2), 510, 165, .62), g(mix(0, [RED, ACID, RED], 3), 690, 165, .62), ar(560, 470, 640, 470), tl(600, 520, ['sugar comes', 'very often'], 25), t(600, 120, 'the whole crowd changes', 27), thin(390, 90, 390, 560), tl(200, 490, ['idea 1: find this kind', 'and get rid of them'], 25))
def xr(x, hole=''): return g(path(MO + RO, '#dfe4ec') + path(ENP, '#ffffff') + path(PUP, '#7d8797') + hole, x, 130, .95).replace('#1f2440', '#1f2440')
sv('expl.21.0', rect(-10, -10, 820, 620, '#1b2230', 0), xr(115), xr(310, path('M104,70 L104,112 L74,100 L72,80Z', '#1b2230')), xr(505, path('M-104,70 L-104,112 L-74,100 L-72,80Z', '#1b2230')), xr(695), t(408, 60, 'dark patch: a hole', 30, col='#ffffff'), ar(408, 76, 408, 180, '#f6c744', 7), t(400, 540, 'white: enamel, which stops most of the rays', 26, col='#ffffff'))
sv('expl.21.1', top(205, 290, 1.05), top(595, 290, 1.05, '#9fd0ea', 24), t(205, 100, 'before', 30), t(595, 100, 'after', 30), t(205, 500, 'open grooves', 27), tl(595, 500, ['a thin plastic coat (blue)', 'in the grooves'], 26))
def st(x, y, r, s=1, f='#fffef8'): return g(path('M-34,0 C-20,-60 0,-100 6,-112 C14,-90 30,-50 34,0Z', f), x, y, s, r)
sv('expl.22.0', path('M120,560 C100,420 140,330 230,300 C400,270 600,330 690,560Z', GUM), path('M240,560 C240,470 300,420 400,430 C480,440 540,490 560,560Z', '#cfd6dd'), st(185, 325, -14, 1), st(300, 300, 48, .85), st(410, 318, 66, .72), st(510, 358, 84, .6), st(590, 412, 100, .48), ar(650, 260, 330, 175, '#1d5fa0', 8), lab(60, 110, 'in use', 180, 225, 'start'), t(570, 130, 'waiting, they move forward', 26), t(400, 530, 'jaw', 28), t(230, 400, 'gum', 26))
sv('expl.22.1', rect(70, 330, 710, 260, '#d9cf9f', 14), path('M345,360 C350,240 380,130 400,90 C420,130 450,240 455,360 L455,470 L345,470Z', '#fffef8'), path('M368,540 C370,440 390,390 400,370 C410,390 430,440 432,540Z', '#ffe9a8'), lab(540, 180, 'old tooth', 425, 200), lab(540, 440, 'new tooth under it', 420, 440), t(220, 440, 'jaw', 28), ar(310, 530, 310, 420, '#1d5fa0', 8))
sv('expl.23.0', path('M470,120 C300,60 170,180 170,400 L170,470 L232,400 C236,250 320,170 455,200Z', DE), path('M470,120 C300,60 170,180 170,400 L170,470 L192,446 L196,400 C198,200 320,100 466,146Z', EN), path('M400,90 C540,60 700,130 700,300 C660,330 480,330 380,240 C420,220 440,160 400,90Z', BONE, extra='opacity=".55"'), ar(560, 250, 470, 175, GREEN, 9), t(600, 370, 'new tooth is added here', 25), thin(560, 345, 490, 200), t(300, 520, 'the tip wears away here', 25), thin(290, 495, 195, 458), lab(60, 130, 'enamel', 250, 168, 'start', 26), lab(290, 330, 'dentine', 212, 330, 'start', 26), t(600, 180, 'jaw', 27))
def mol(x, y, w, h, n): return rect(x, y, w, h, '#f6ecd0', 10) + ''.join(rect(x + 8 + i * (w - 16) / n, y + 4, (w - 16) / n - 6, 30, '#d9c08a', 5) for i in range(n))
sv('expl.23.1', path('M60,330 C60,290 120,290 170,290 L640,270 C720,100 770,130 770,260 C770,420 690,500 560,510 L180,480 C100,470 60,400 60,330Z', BONE), mol(160, 250, 90, 90, 3), mol(262, 232, 230, 190, 7), mol(506, 262, 190, 170, 6), t(205, 215, 'worn out', 25), t(377, 200, 'in use', 27), lab(560, 130, 'new one', 600, 285, 'middle', 27), ar(560, 465, 300, 455, '#1d5fa0', 9), t(430, 560, 'they move slowly forward', 27), t(90, 260, 'front', 25))
sv('expl.24.0', path('M70,180 C160,110 700,90 790,120 L790,250 L330,250 L110,250 C70,240 60,210 70,180Z', '#c98a5e'), path('M110,400 C90,440 130,500 200,500 L790,500 L790,390Z', '#c98a5e'), rect(110, 236, 140, 32, '#8f7f86', 14), ''.join(poly([(112 + i * 34, 400), (122 + i * 34, 330), (142 + i * 34, 330), (146 + i * 34, 400)], '#fffef8') for i in range(4)), ''.join(rect(470 + i * 72, 246, 64, 56, '#fffef8', 8) + rect(470 + i * 72, 348, 64, 56, '#fffef8', 8) for i in range(4)), t(180, 222, 'hard pad', 27), t(260, 455, 'lower front teeth', 26), t(620, 455, 'back teeth', 26), t(620, 205, 'back teeth', 26), t(350, 340, 'gap', 26))
CR = lambda f: path('M110,360 L20,420 L60,330 L180,280 C240,180 420,170 500,230 C520,150 620,130 650,200 L760,235 L650,250 C640,320 590,350 540,380 C440,470 240,470 110,360Z', f) + dot(615, 195, 8, '#fff') + thin(300, 440, 290, 530, INK, 7) + thin(390, 435, 385, 530, INK, 7)
sv('expl.24.1', CR('#5b6275'), path('M650,228 C580,240 540,290 470,310 C430,322 400,330 372,345', w=10, col='#f6c744'), el(340, 360, 58, 44, '#e0705f'), lab(560, 480, 'gizzard,', 372, 380), t(560, 512, 'grinds the food', 26, 'start'), lab(560, 100, 'beak, no teeth', 700, 228), lab(300, 130, 'way of the food', 500, 298, 'middle'))
def den(k): return path('M-90,120 C-70,0 -20,-90 30,-130 C40,-60 80,20 90,120Z', EN) + path('M-66,120 C-52,20 -14,-50 20,-90 C28,-30 56,40 66,120Z', DE) + path('M-28,120 C-22,70 0,20 10,0 C18,40 26,80 28,120Z', PU)
sv('expl.25.0', rect(40, 400, 300, 90, '#8d99a8', 6), g(den(0), 190, 290, .95), rect(460, 400, 300, 90, GUM, 6), g(den(0), 610, 270, 1.15), t(190, 530, 'scale on the skin', 27), t(610, 530, 'tooth in the mouth', 27), t(400, 90, 'the same three parts', 28), thin(402, 176, 240, 200), thin(402, 176, 560, 200) , t(400, 165, 'hard cap', 25), t(400, 265, 'dentine', 25), thin(345, 268, 222, 300), thin(455, 268, 565, 300), t(400, 365, 'pulp', 25), thin(365, 358, 200, 370), thin(435, 358, 606, 360))
sv('expl.25.1', path('M90,300 C140,180 420,160 620,270 L740,190 L720,300 L740,410 L620,330 C420,430 140,420 90,300Z', '#9fb4c4'), dot(170, 275, 9), path('M90,304 C130,312 170,312 200,318', w=4), circ(112, 300, 42, 'none'), circ(260, 312, 42, 'none'), ''.join(poly([(236 + i * 18, 322), (243 + i * 18, 302), (250 + i * 18, 322)], '#fffef8') for i in range(3)), t(150, 120, 'idea 1: skin at the mouth', 27, 'start'), thin(200, 132, 120, 258), t(200, 510, 'idea 2: deep in the throat', 27, 'start'), thin(300, 482, 266, 354))
sv('expl.27.0', path('M200,520 C130,400 150,130 250,90 C330,70 360,130 400,130 C440,130 470,70 550,90 C650,130 670,400 600,520 C620,400 590,240 520,210 C470,195 440,235 400,235 C360,235 330,195 280,210 C210,240 180,400 200,520Z', '#eef6ff'), path('M200,520 C180,400 210,240 280,210 C330,195 360,235 400,235 C440,235 470,195 520,210 C590,240 620,400 600,520Z', DE), *(path(f'M{200-d*.28},{520-d*1.6} C{178-d*.26},{400-d} {208-d*.3},{238-d} {280-d*.3},{210-d} C330,{195-d} 360,{235-d} 400,{235-d} C440,{235-d} 470,{195-d} {520+d*.3},{210-d} C{592+d*.3},{238-d} {622+d*.26},{400-d} {600+d*.28},{520-d*1.6}', w=(8 if d == 40 else 2), col=('#7a4a1e' if d == 40 else '#b79a6a')) for d in (10, 20, 30, 40, 50, 60, 70, 80, 90)), t(400, 380, 'dentine', 28), lab(660, 80, 'enamel', 588, 128, 'start', 26), lab(40, 570, 'birth line, a little darker', 176, 380, 'start', 26), t(650, 545, 'thin lines: one a day', 25))
# --- flashcards
sv('summary', cut(230, 110, 1.15), lab(440, 140, 'enamel', 318, 135), lab(440, 215, 'dentine', 302, 225), lab(440, 290, 'pulp', 240, 250), toffee(640, 400, 1.2), brush(620, 500, .9))
sv('term.1', jaw(250, 320), whole(400, 110, 1.05), lab(590, 400, 'root', 470, 380), t(160, 440, 'jaw bone', 27), t(160, 278, 'gum', 24))
sv('term.2', rect(60, 200, 680, 340, BONE), path('M290,198 C300,330 320,440 345,470 C360,480 368,440 372,400 C380,330 420,330 428,400 C432,440 440,480 455,470 C480,440 500,330 510,198Z', '#8a6a44'), lab(590, 130, 'socket, empty', 470, 260), t(160, 480, 'jaw bone', 28))
sv('term.6', side(220, 'p'), g(rect(-75, -60, 150, 120, '#fffef8', 50) + path('M0,-45 L0,45', w=7, col='#7d6a45') + el(-38, 0, 24, 34, '#f3f0e6') + el(38, 0, 24, 34, '#f3f0e6'), 560, 250, 1.3), t(220, 500, 'from the side', 27), t(560, 440, 'from the top,', 27), t(560, 474, 'with two bumps', 27))
sv('term.8', ''.join(front(150 + i * 100, 190, .45, 170) for i in range(2)), ''.join(front(470 + i * 150, 150, .78, 260, '#fff6d8') for i in range(2)), t(200, 470, 'milk teeth', 29), t(545, 555, 'adult teeth', 29), tl(200, 510, ['smaller, whiter'], 25))
sv('term.10', arch(330, 440, 220, 360, ['#fffef8'] * 7 + [GREEN], [50, 44, 48, 54, 54, 68, 68, 64]), t(330, 300, 'upper teeth', 27), lab(612, 420, 'wisdom tooth', 560, 385), t(330, 560, 'the last one on each side, top and bottom', 26))
for k, h, s, tx, ty in ((11, 'e', 'enamel', 400, 110), (15, 'd', 'dentine', 395, 225), (16, 'p', 'pulp', 315, 215)): sv(f'term.{k}', cut(310, 80, 1.3, h), lab(560, 200, s, tx, ty, size=34))
sv('term.12', rect(60, 290, 170, 60, '#fffef8', 8), poly([(330, 350), (320, 280), (380, 245), (450, 270), (460, 340), (390, 365)], '#f2c9c2'), whole(630, 170, .8), t(145, 420, 'chalk', 28), t(390, 420, 'rock salt', 28), t(630, 500, 'a tooth', 28))
sv('term.19', P['expl.9.0'].replace('in the groove', 'plaque').replace('near the gum', 'plaque'))
sv('term.20', path('M120,300 C220,150 580,150 680,300 C580,480 220,480 120,300Z', '#8f2f38'), ''.join(rect(235 + i * 56, 205 - 0 * i, 48, 52, '#fffef8', 9) for i in range(6)), path('M190,345 C250,436 550,436 610,345 C560,375 240,375 190,345Z', '#9ad4ec'), el(400, 350, 130, 48, '#e8808a'), path('M120,300 C220,150 580,150 680,300 C580,480 220,480 120,300Z', 'none', 14, '#c9706a'), lab(640, 530, 'saliva', 560, 385, 'start', 30), t(400, 359, 'tongue', 26))
sv('term.23', scale(260, [(2, 210, 'lemon'), (7, 210, 'plain water'), (10, 150, 'soapy water')]), t(160, 430, 'acid', 32, col='#a8431a'), t(600, 430, 'not acid', 32), t(400, 540, 'the lower the number, the stronger the acid', 26))
sv('term.25', cut(310, 80, 1.3, extra=S4[2]), lab(560, 170, 'cavity', 315, 150, size=34))
sv('term.26', cut(330, 80, 1.3, extra=S4[0]), lab(105, 110, 'white spot', 202, 190, 'middle', 28), t(600, 300, 'the first sign', 30))
sv('term.38', cut(310, 80, 1.3, 'p'), lab(560, 370, 'root canal', 375, 390, size=32))
sv('term.39', path('M330,90 C520,50 700,150 720,330 L720,620 L470,620 C460,520 440,470 400,440 C330,420 300,480 290,560 C284,600 230,600 226,560 C220,420 250,330 250,250 C250,150 280,105 330,90Z', '#9aa0a6'), path('M560,150 C680,150 720,280 660,400 C600,380 540,300 560,150Z', '#b4b9be'), dot(400, 175, 9), path('M400,330 C330,350 200,390 110,330 C200,350 300,330 385,290Z', '#fffdf0'), dashed([(392, 292), (455, 240), (475, 262), (402, 328)]), lab(60, 250, 'tusk', 170, 352, 'start', 30), lab(215, 110, 'part hidden', 440, 265, 'end', 27), t(215, 142, 'in the skull', 27, 'end'))
sv('term.44', CR('#5b6275'), el(340, 360, 58, 44, '#e0705f'), lab(560, 480, 'gizzard', 372, 380, size=32))
sv('term.46', P['expl.6.1'].split('<path class="o" d="M110')[0], g(path(MO + RO, DE) + path(ENP, EN) + path(SW, '#e0503f'), 300, 90, 1.3), ''.join(ar(*a, INK, 6) for a in ((280, 260, 236, 260), (320, 260, 364, 260), (300, 230, 300, 192))), lab(530, 210, 'swollen pulp', 330, 290, size=29), tl(530, 330, ['it pushes on', 'the hard walls'], 27, 'start'))
sv('term.47', rect(90, 200, 620, 380, BONE), path('M290,198 C280,380 330,560 400,565 C470,560 520,380 510,198Z', '#fff6df'), front(400, 40, .95, 290), ''.join(thin(400 + sd * (68 - i * 4.5), 250 + i * 30, 400 + sd * (106 - i * 6.5), 240 + i * 30, '#c0476b', 5) for i in range(9) for sd in (-1, 1)), lab(600, 130, 'fibres', 480, 300, size=32), t(190, 530, 'jaw bone', 27), rect(0, 0, 0, 0, 'none'))
# --- things needed
I = {}
I['shell'] = path('M-50,0 L-34,-18 L-16,2 L2,-18 L20,2 L36,-18 L50,0 C50,70 -50,70 -50,0Z', '#f3dfc4')
I['cups'] = ''.join(g(cup(0, 0, 50, 64, '#fffef8', 0), -54 + i * 36, -30 + (i % 2) * 12) for i in range(4))
I['scups'] = ''.join(g(cup(0, 0, 44, 50, '#fffef8', 0), -62 + i * 31, -26 + (i % 2) * 12) for i in range(5))
I['sugar'] = path('M-50,10 C-30,-44 30,-44 50,10Z', '#fff') + path('M-60,10 L60,10 C50,50 -50,50 -60,10Z', '#c3cad6')
I['lemon'] = circ(0, 0, 44, '#f6d743') + circ(0, 0, 34, '#fdf3b0') + ''.join(thin(0, 0, 32 * math.cos(a * .785), 32 * math.sin(a * .785), '#d9b92e', 3) for a in range(8))
I['vinegar'] = rect(-28, -28, 56, 82, '#eef6fa', 10) + rect(-13, -56, 26, 30, '#3f5d8a', 5) + rect(-22, -4, 44, 30, '#fffef8', 3)
I['spoon'] = spoon(-58, 20, .75, -25)
I['labels'] = ''.join(rect(-60 + i * 22, -36 + i * 12, 50, 28, '#fffef8', 3) for i in range(4)) + g(rect(-45, -8, 80, 16, '#3a9d7a', 5) + rect(35, -5, 12, 10, INK, 2), 20, 40, 1, -12)
I['tray'] = rect(-64, 0, 128, 40, '#b98a52', 10) + el(0, -12, 50, 16, '#eef0f5')
I['pencil'] = g(poly([(-55, -10), (40, -10), (62, 0), (40, 10), (-55, 10)], '#f6c744') + poly([(50, -5), (62, 0), (50, 5)], INK), 0, 0, 1, -28)
I['paper'] = rect(-40, -52, 80, 104, '#fffef8', 3)
I['pp'] = g(I['paper'], -18, 0, .85) + g(I['pencil'], 30, 14, .7)
I['carrot'] = path('M-50,-14 C-20,-30 20,-16 62,6 C20,22 -20,26 -50,14Z', '#ef8a34') + ''.join(path(f'M-50,0 C-66,{a} -72,{a} -76,{a*1.6}', w=7, col='#5fae4a') for a in (-14, 0, 14))
I['tissue'] = rect(-48, -30, 96, 62, '#fffef8', 3) + thin(0, -28, 0, 30, '#c3cad6', 3)
I['water'] = cup(0, -48, 80, 96, '#9ad4ec', .7)
I['clock'] = clock(0, 0, 50, 4, 0)
I['mirror'] = rect(-7, 26, 14, 40, '#9a6a3a', 5) + el(0, -16, 38, 46, '#9a6a3a') + el(0, -16, 29, 37, '#d8eefb')
I['torch'] = g(rect(-54, -14, 78, 28, '#4d5a70', 6) + poly([(24, -14), (48, -26), (48, 26), (24, 14)], '#4d5a70') + poly([(50, -24), (72, -34), (72, 34), (50, 24)], '#f9e08a'), 0, 0, 1, -18)
I['pencils'] = ''.join(rect(-50, -40 + i * 22, 82, 16, c, 3) + poly([(32, -40 + i * 22), (54, -32 + i * 22), (32, -24 + i * 22)], '#f0dcb4') for i, c in enumerate(('#f6c744', RED, BLUE, GREEN)))
I['slice'] = circ(0, 0, 46, '#4f9a45') + circ(0, 0, 38, '#dff0c4') + ''.join(el(20 * math.cos(a), 20 * math.sin(a), 6, 4, '#f6f4d8', math.degrees(a)) for a in [i * 1.047 for i in range(6)])
I['besan'] = path('M-50,10 C-30,-44 30,-44 50,10Z', '#eccb62') + path('M-60,10 L60,10 C50,50 -50,50 -60,10Z', '#c3cad6')
I['forks'] = ''.join(fork(-54 + i * 36, -6, .36, False) for i in range(4))
I['brush'] = brush(0, 0, .42, -12); I['twig'] = twig(-8, 0, .6, -14)
I['cloth'] = path('M-50,-30 C-20,-44 20,-20 50,-34 L54,30 C20,40 -20,24 -52,36Z', BLUE)
I['fan'] = circ(0, -14, 44, '#eef4f8') + ''.join(g(el(0, -20, 11, 20, BLUE), 0, -14, 1, a) for a in (0, 120, 240)) + rect(-5, 30, 10, 20, '#4d5a70', 2) + rect(-28, 48, 56, 10, '#4d5a70', 4)
I['dough'] = circ(-32, -18, 26, '#f6c744') + circ(28, -18, 26, '#fffef8') + circ(-32, 32, 24, PU) + circ(28, 32, 24, GREEN)
I['thread'] = rect(-24, -40, 48, 12, '#b98a52', 3) + rect(-18, -28, 36, 52, '#fffef8', 0) + ''.join(thin(-17, -20 + i * 9, 17, -23 + i * 9, '#8a8fa0', 3) for i in range(5)) + rect(-24, 24, 48, 12, '#b98a52', 3) + path('M18,18 C50,30 30,50 64,52', w=3)
I['plate'] = el(0, 0, 62, 30, '#eef0f5') + el(0, 0, 42, 18, '#fffef8')
I['ruler'] = g(rect(-64, -14, 128, 28, '#f6dc7a', 3) + ''.join(thin(-56 + i * 12, -12, -56 + i * 12, -2 if i % 5 else 4) for i in range(10)), 0, 0, 1, -14)
I['pieces'] = ''.join(shell(-44 + (i % 3) * 44, -22 + (i // 3) * 46, .9) for i in range(6))
I['crayon'] = g(rect(-46, -14, 76, 28, '#8a5cc2', 4) + poly([(30, -12), (56, -4), (56, 4), (30, 12)], '#8a5cc2') + rect(-30, -14, 44, 28, '#b79ae0', 0), 0, 0, 1, -18)
I['jelly'] = rect(-38, -20, 76, 60, '#f4f0c8', 10) + rect(-42, -38, 84, 20, '#3f5d8a', 5)
I['glue'] = rect(-26, -18, 52, 74, '#fffef8', 9) + poly([(-16, -18), (16, -18), (6, -52), (-6, -52)], ACID)
I['towel'] = rect(-44, -36, 88, 72, '#fffef8', 2) + ''.join(dot(-30 + i * 15, -22 + j * 15, 2, '#aab2c0') for i in range(5) for j in range(4))
def need(k, its):
    c = 4 if len(its) > 4 or len(its) == 4 else len(its); rws = math.ceil(len(its) / c); b = ''; h = 560 / rws
    if len(its) in (5, 6): c, rws = 3, 2; h = 280
    for n, (i, l) in enumerate(its):
        r = n // c; inrow = min(c, len(its) - r * c); w = 800 / inrow; x = w * (n % c) + w / 2; y = 20 + h * r + h * .42; ls = l.split('|')
        b += g(I[i], round(x), round(y), 1.15 if rws < 3 else .95) + tl(round(x), round(y + 98 if rws < 3 else y + 78), ls, 23)
    sv('flow.' + k, b)
need('e1', [('shell', 'eggshell'), ('cups', '4 cups'), ('sugar', 'sugar'), ('lemon', 'half a lemon'), ('vinegar', 'white vinegar'), ('spoon', 'spoon'), ('labels', '4 labels, marker'), ('tray', 'tray and plate'), ('pp', 'paper, pencil')])
need('e2', [('carrot', 'a carrot'), ('tissue', 'a tissue'), ('water', 'a cup of water'), ('pp', 'paper, pencil'), ('clock', 'a clock')])
need('a1', [('mirror', 'small mirror'), ('torch', 'a torch'), ('paper', 'paper'), ('pencils', '4 coloured pencils'), ('slice', 'slice of cucumber')])
need('a3', [('besan', 'besan or atta'), ('forks', '4 forks'), ('water', 'water'), ('brush', 'old toothbrush'), ('twig', 'neem twig'), ('cloth', 'wet cloth'), ('fan', 'a fan')])
need('a4', [('dough', 'dough, 4 colours'), ('thread', 'strong thread'), ('plate', 'a plate'), ('pp', 'paper, pencil')])
need('a5', [('paper', 'A4 paper'), ('ruler', 'a ruler'), ('pencils', 'coloured pencils'), ('pencil', 'a pencil')])
need('ch1', [('pieces', 'pieces of eggshell'), ('vinegar', 'white vinegar'), ('scups', '5 small cups'), ('crayon', 'wax crayon'), ('jelly', 'petroleum jelly'), ('glue', 'school glue'), ('towel', 'paper towel'), ('spoon', 'spoon'), ('pp', 'paper, pencil')])
# --- steps
L4 = ('water', 'sugar water', 'lemon water', 'vinegar')
sv('setup.e1.0', el(400, 230, 340, 130, '#eef0f5'), ''.join(shell(x + dx, y + 10, 1.25) for x in (165, 322, 478, 635) for dx, y in ((-34, 205), (34, 205), (0, 262))), ''.join(cup(x, 380, 110, 110, '#fff', 0) + rect(x - 74, 510, 148, 42, '#fffef8', 4) + t(x, 539, s, 23) for x, s in zip((110, 303, 497, 690), L4)))
sv('setup.e1.2', cup(250, 130, 260, 330, '#e6f3f0', .75), shell(190, 430, 1.5), shell(252, 436, 1.5), shell(312, 430, 1.5), path('M470,300 C510,255 580,255 620,300 C580,345 510,345 470,300Z', '#fff') , circ(530, 300, 22, '#6b4630'), dashed([(462, 300), (360, 400)]), ''.join(shell(700, 120 + i * 180, 1.7) + t(700, 190 + i * 180, s, 26) for i, s in enumerate(('none', 'few', 'many'))), ''.join(circ(a, b, 5, '#fff') for a, b in ((680, 268), (712, 262), (722, 284))), ''.join(circ(665 + (i * 17) % 72, 428 + (i * 11) % 34, 5, '#fff') for i in range(18)), t(250, 520, 'look from the side', 27))
sv('setup.e1.3', el(300, 400, 220, 70, '#eef0f5'), shell(290, 395, 2), spoon(300, 372, 1.5, -28), clock(660, 180, 80, 1, 0), t(660, 300, 'after 1 hour', 28), t(300, 530, 'press gently, then put it back', 27))
sv('setup.e1.4', ''.join(cup(x, 300, 110, 130, '#eef4f4', .6) for x in (110, 250, 390, 530)), rect(40, 270, 560, 24, '#eef0f5', 12), t(320, 490, 'the plate stays on till tomorrow', 27), clock(690, 200, 72, 10, 0), t(690, 320, '24 hours', 28), t(690, 352, 'later', 28), spoon(640, 430, .8, 0))
sv('setup.e1.5', cup(190, 180, 220, 270, '#d8eefb', .7), shell(160, 420, 1.5), shell(220, 425, 1.5), sug(130, 330), sug(190, 300), sug(240, 350), t(190, 510, 'the sugar water cup', 27), path('M430,300 C500,180 720,180 780,300 C720,430 500,430 430,300Z', '#c9706a'), path('M455,300 C515,215 700,215 755,300 C700,395 515,395 455,300Z', '#8f2f38'), ''.join(rect(520 + i * 46, 228, 40, 44, '#fffef8', 8) for i in range(4)), t(605, 510, 'a mouth', 27), q(360, 320, 90))
def face(x, y, s=1, eat=''):
    return g(path('M-120,250 C-120,170 -60,150 0,150 C60,150 120,170 120,250Z', '#5b7f9a') + rect(-26, 100, 52, 64, '#a8683f', 10) + circ(0, 40, 86, '#b97748') + path('M-88,30 C-100,-70 100,-70 88,30 C60,-10 20,-20 0,-18 C-30,-20 -60,-10 -88,30Z', '#2b2320') + dot(-30, 42, 7) + dot(30, 42, 7) + path('M-20,82 C-8,94 8,94 20,82', w=5) + eat, x, y, s)
sv('setup.e2.0', face(400, 120, 1), rect(-10, 365, 820, 250, '#c99a62', 0), el(400, 470, 190, 62, '#eef0f5'), ''.join(rect(x, y, 42, 38, '#ef8a34', 5) for x, y in ((290, 440), (360, 430), (430, 436), (320, 484), (390, 486), (460, 480))), cup(680, 380, 90, 120, '#9ad4ec', .7), rect(70, 420, 120, 80, '#fffef8', 4), t(130, 545, 'tissue', 25), t(680, 545, 'water', 25), t(400, 570, '6 cubes', 27))
sv('setup.a1.0', path('M90,300 C170,140 530,140 610,300 C530,470 170,470 90,300Z', '#8f2f38', 14, '#c9706a'), arch(350, 345, 170, 110, ['#fffef8'] * 5, [46, 42, 44, 46, 46]), ar(340, 330, 200, 375, '#f6c744', 7), ar(360, 330, 500, 375, '#f6c744', 7), t(350, 300, '', 26), t(350, 90, 'start in the middle of the top row', 28), g(I['mirror'], 710, 160, 1.3), g(I['torch'], 690, 420, 1.3), t(350, 540, 'count to one side, then to the other', 27))
MC = ['#f6c744', '#f6c744', RED, BLUE, BLUE, GREEN]; MR = [40, 38, 40, 46, 48, 58]
sv('setup.a1.1', paper(40, 30, 440, 540), arch(260, 270, 170, 190, MC, MR), arch(260, 330, 170, 190, MC, MR, -1), t(260, 210, 'top', 26), t(260, 400, 'bottom', 26), ''.join(rect(515, 70 + i * 62, 36, 36, c, 6) + t(562, 97 + i * 62, s, 24, 'start') for i, (c, s) in enumerate((('#f6c744', 'flat, 2 a side'), (RED, 'pointed'), (BLUE, 'next two'), (GREEN, 'behind those')))), dot(533, 352, 9), t(562, 360, 'milk tooth', 24, 'start'), t(533, 422, 'x', 32), t(562, 420, 'gap', 24, 'start'), t(533, 484, '?', 32), t(562, 482, 'not sure', 24, 'start'))
sv('setup.a1.2', g(I['slice'], 210, 260, 2.6), circ(325, 190, 46, '#fff6df').replace('stroke', 'x'), paper(450, 110, 290, 300, t(595, 180, 'my map', 27) + t(595, 260, 'cut: ______', 27) + t(595, 330, 'grind: ______', 27)), g(I['pencil'], 700, 440, 1.3), t(210, 470, 'bite, then chew slowly', 27))
def nail(x, y, s=1, rot=0): return g(rect(-28, -30, 56, 190, '#b97748', 28) + rect(-19, -36, 38, 50, '#f3cdb4', 16), x, y, s, rot)
SC = ('0  smooth', '1  thin film', '2  furry', '3  thick, pasty')
def score(x, y): return paper(x, y, 240, 250, ''.join(t(x + 24, y + 56 + i * 52, s, 26, 'start') for i, s in enumerate(SC)))
sv('setup.a2.0', rect(40, 330, 430, 40, GUM, 8), rect(40, 364, 430, 190, BONE, 0), whole(240, 130, 1.35), rect(120, 372, 1, 1, BONE), nail(390, 300, 1, -50), score(520, 150), t(640, 450, 'your score', 27))
sv('setup.a2.1', whole(330, 190, 1.2, False), rect(190, 350, 290, 40, GUM, 10), ar(90, 270, 200, 270, '#1d5fa0', 8), ar(570, 270, 460, 270, '#1d5fa0', 8), ar(330, 90, 330, 175, '#1d5fa0', 8), t(85, 320, 'outside', 26), t(575, 320, 'inside', 26), t(330, 75, 'top', 27), tl(690, 110, ['2', 'minutes'], 32), brush(330, 480, 1.3))
sv('setup.a2.2', el(220, 330, 170, 120, '#eef0f5'), el(220, 330, 120, 82, '#fffef8'), spoon(150, 340, .8, -10), t(220, 510, 'after you have eaten', 27), score(500, 180), ar(400, 300, 485, 300), t(620, 490, 'same tooth, same way', 26))
TM = (('morning,', 'before brush'), ('after', 'brushing'), ('middle of', 'the day'), ('bedtime,', 'before brush'))
sv('setup.a2.3', thin(120, 80, 120, 450, INK, 4), thin(120, 450, 760, 450, INK, 4), ''.join(thin(120, 450 - i * 110, 760, 450 - i * 110, '#c3cad6', 2) + t(95, 459 - i * 110, str(i), 30) for i in range(4)), ''.join(thin(200 + i * 160, 100, 200 + i * 160, 450, '#dfe3ea', 2) + tl(200 + i * 160, 490, TM[i], 24) for i in range(4)), t(440, 60, 'score: 0 is smooth, 3 is thick', 27))
F4 = ('swish', 'cloth', 'brush', 'twig')
sv('setup.a3.0', ''.join(fork(85 + i * 150, 230, 1.15) + rect(30 + i * 150, 430, 110, 44, '#fffef8', 4) + t(85 + i * 150, 461, s, 26) for i, s in enumerate(F4)), g(I['fan'], 700, 240, 1.7), t(700, 400, '20 minutes', 27), t(330, 550, 'paste on the prongs and in the gaps', 27))
W4 = lambda: g(I['water'], 110, 250, 1.6) + g(I['cloth'], 295, 250, 1.4) + brush(505, 240, .6) + twig(690, 250, .7)
sv('setup.a3.1', W4(), ''.join(t(x, 400, s, 29) for x, s in zip((110, 295, 505, 695), F4)), t(400, 520, 'which fork will be the cleanest?', 28))
sv('setup.a3.2', W4(), ''.join(t(x, 380, s, 28) + t(x, 425, n, 26) for x, s, n in zip((110, 295, 505, 695), F4, ('30 seconds', '10 times', '10 times', '10 times'))), t(400, 530, "don't rinse the forks afterwards", 27))
sv('setup.a3.3', paper(40, 60, 720, 460), ''.join(fork(135 + i * 177, 230, 1.05, False) + thin(70 + i * 177, 430, 200 + i * 177, 430) for i in range(4)), t(135, 490, 'cleanest', 26), t(650, 490, 'most paste left', 26), ar(230, 482, 520, 482), t(400, 30, '', 24))
def dt(x, y, en=1, hole='', pulp=True, s=1): return g(path('M-85,120 C-105,40 -80,0 0,0 C80,0 105,40 85,120 C75,220 30,310 0,320 C-30,310 -75,220 -85,120Z', '#f6c744') + (path('M0,60 L0,312', w=16, col='#e8758a') if pulp else '') + (path('M-85,120 C-105,40 -80,0 0,0 C80,0 105,40 85,120 C40,134 -40,134 -85,120Z', '#fffef8') + rect(-98, 116, 196, 26, '#c0476b', 13) if en else '') + hole, x, y, s)
sv('setup.a4.0', dt(330, 90, 0, s=1.3), rect(160, 92, 4, 154, INK, 0), rect(160, 254, 4, 250, INK, 0), tl(140, 165, ['crown', '3 cm'], 27, 'end'), tl(140, 370, ['root', '5 cm'], 27, 'end'), lab(540, 250, 'pink string', 330, 280, size=27), t(540, 282, 'in a groove', 27, 'start'), lab(540, 420, 'yellow dough', 380, 400, size=27))
sv('setup.a4.1', dt(330, 90, 1, s=1.3, pulp=False), lab(540, 160, 'thin white dough', 400, 160, size=27), lab(540, 275, 'ring for the gum', 450, 258, size=27), lab(540, 410, 'root, no white', 380, 400, size=27))
sv('setup.a4.2', dt(400, 190, 1, s=1.1, pulp=False), thin(150, 150, 650, 150, INK, 5), nail(150, 170, 1.1), nail(650, 170, 1.1), ar(520, 200, 520, 480, '#1d5fa0', 8), t(400, 90, 'tight thread, about 30 cm', 28), t(620, 500, 'pull down', 27))
sv('setup.a4.3', dt(330, 200, 1, '', False, 1.1), nail(330, 190, 1, 180), circ(600, 380, 30, GREEN), t(600, 450, 'dough for later', 26), t(560, 140, 'press a hole', 28))
def st12(y): return strip(60, y, 12, 57, 56) + ''.join(t(60 + i * 114, y + 88, f'{h}:00', 23) for i, h in enumerate((12, 1, 2, 3, 4, 5, 6)))
AT = lambda h: 60 + 114 * h
sv('setup.a5.1', t(60, 90, 'Strip 1: all five at 3:00', 27, 'start'), toffee(AT(3), 126, .5) + t(AT(3) + 45, 135, 'x 5', 26, 'start'), st12(160), t(60, 350, 'Strip 2: one at a time', 27, 'start'), ''.join(toffee(AT(h), 396, .5) for h in (.5, 1.5, 2.5, 3.5, 4.5)), st12(430))
sv('setup.a5.2', t(60, 170, 'Strip 3: five sips', 28, 'start'), ''.join(drop(AT(2 + i * .25), 240, .6, BLUE) for i in range(5)), st12(280), t(400, 470, 'sips at 2:00, 2:15, 2:30, 2:45 and 3:00', 27))
sv('setup.a5.3', ''.join(t(50, 130 + i * 150, str(i + 1), 34) + strip(90, 95 + i * 150, 12, 40, 54) + t(590, 132 + i * 150, '____ minutes', 27, 'start') for i in range(3)), t(400, 560, 'which one has the most red, and why?', 27))
sv('setup.a6.0', paper(90, 50, 620, 500, ''.join(t(120, 120 + i * 150, s, 25, 'start') + thin(120, 175 + i * 150, 680, 175 + i * 150, '#aab2c0') for i, s in enumerate(('1. What did you do with a fallen tooth?', '2. Was someone asked to bring a new one?', '3. Did you say or wish anything?')))), g(I['pencil'], 690, 520, 1.2))
sv('setup.a6.1', rect(90, 130, 150, 290, '#2c3444', 20), rect(104, 160, 122, 220, '#bfe0f2', 6), path('M290,150 h210 a20,20 0 0 1 20,20 v70 a20,20 0 0 1 -20,20 h-170 l-50,30 l10,-34 v-86 a20,20 0 0 1 0,-20Z', '#fffef8'), tl(405, 195, ['why did', 'you do it?'], 26), paper(440, 310, 300, 230, t(460, 360, 'name: ________', 25, 'start') + t(460, 420, 'place: ________', 25, 'start') + t(460, 480, 'custom: ______', 25, 'start')))
sv('setup.a6.2', paper(30, 60, 740, 480), ''.join(thin(30 + i * 148, 60, 30 + i * 148, 540) for i in range(1, 5)), ''.join(tl(104 + i * 148, 105, s.split('|'), 23) for i, s in enumerate(('thrown', 'buried', 'animal|or fairy', 'kept', 'something|else'))), t(400, 585, 'write each custom in its group', 26))
def diary(mb): return paper(40, 50, 720, 480) + ''.join(thin(40 + i * 180, 50, 40 + i * 180, 530) for i in (1, 2, 3)) + ''.join(t(130 + i * 180, 95, f'Day {i+1}', 28) for i in range(4)) + thin(40, 115, 760, 115) + tl(56, 165, ['8:00', 'sweet milk'], 24, 'start') + tl(56, 265, ['4:30', 'biscuit'], 24, 'start') + (t(195, 165, 'M', 28, col='#1d5fa0') + t(195, 265, 'B', 28, col='#b3331f') if mb else '')
sv('setup.p1.0', diary(0), t(400, 575, 'write the time, and what it was', 26))
sv('setup.p1.1', diary(1), t(400, 575, 'M: with a meal.  B: between meals', 26))
sv('setup.p1.2', ''.join(t(60, 120 + i * 120, f'Day {i+1}', 26) + strip(110, 90 + i * 120, 28, 23.5, 46) for i in range(4)), ''.join(t(110 + 47 * h, 545, s, 24) for h, s in ((0, '7:00'), (5, '12:00'), (10, '5:00'), (14, '9:00'))), t(430, 585, '28 boxes, half an hour each', 25))
sv('setup.ch1.0', cup(230, 220, 190, 230, '#eef4e0', .45), shell(230, 130, 1.8), ar(230, 165, 230, 290, '#1d5fa0', 7), t(230, 75, 'no coat', 27), t(230, 500, '2 tablespoons of vinegar', 26), el(590, 360, 130, 46, '#eef0f5'), shell(590, 352, 2, '#fffef8'), g(I['glue'], 690, 200, 1.1), t(590, 450, 'glue, dries for', 26), t(590, 482, '30 minutes', 26))
sv('setup.ch1.1', ''.join(shell(x, 360, 2.6, f) + g(I[i], x, 190, 1.3) + t(x, 460, s, 28) for x, f, i, s in ((150, '#b79ae0', 'crayon', 'crayon'), (400, '#f0eab0', 'jelly', 'jelly or oil'), (650, '#fffef8', 'glue', 'glue'))), t(400, 550, 'both sides and all the edges', 27))
sv('setup.ch1.2', ''.join(cup(x, 130, 170, 200, '#eef4e0', .5) + shell(x, 300, 1.6, f) + t(x, 380, s, 27) for x, f, s in ((150, '#b79ae0', 'crayon'), (400, '#f0eab0', 'jelly or oil'), (650, '#fffef8', 'glue'))), t(400, 480, 'look after 2 minutes', 28), t(400, 525, 'and after 10 minutes', 28), t(400, 80, '2 tablespoons of vinegar in each', 27))
sv('setup.ch1.3', paper(120, 50, 560, 500, t(400, 110, 'my coat', 32) + ''.join(t(160, 190 + i * 85, s, 27, 'start') + thin(400, 196 + i * 85, 640, 196 + i * 85, '#aab2c0') for i, s in enumerate(('layer 1', 'layer 2', 'what I changed', 'what happened')))), g(I['pencil'], 660, 520, 1.2))
def crd(x, y, s='', f='#3f5d8a'): return rect(x, y, 100, 130, f, 10) + tl(x + 50, y + 62, s.split('|') if s else [], 23)
CD = lambda op={}: ''.join(crd(45 + i * 122, 70 + j * 160, *((op[(i, j)], '#fffef8') if (i, j) in op else ())) for i in range(6) for j in range(3))
sv('setup.g1.0', CD(), t(400, 580, '3 rows of 6 cards', 27))
sv('setup.g1.1', CD({(1, 0): 'animal|card', (4, 2): 'teeth|card'}), t(400, 580, 'do these two belong together?', 27))
sv('setup.g1.2', ''.join(crd(90 + i * 16, 230 - i * 10, '', '#fffef8') for i in range(6)), ''.join(crd(560 + i * 16, 230 - i * 10, '', '#fffef8') for i in range(4)), crd(350, 90, 'talk|card', '#f6dc7a'), t(180, 420, 'player 1', 27), t(640, 420, 'player 2', 27), t(180, 455, '3 pairs', 26), t(640, 455, '2 pairs', 26))
# word cards: Calcium, Acid
def bowl(x, y, f, c='#c9ced8'): return path(f'M{x-92},{y} Q{x-80},{y+92} {x},{y+94} Q{x+80},{y+92} {x+92},{y}Z', c) + el(x, y, 92, 24, f)
def grains(x, y, c, r=5): return ''.join(f'<ellipse cx="{x+(k*37)%140-70}" cy="{y+(k*17)%26-13}" rx="{r}" ry="{r*.75}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>' for k in range(26))
fish = lambda x, y: path(f'M{x-56},{y} Q{x},{y-34} {x+48},{y} Q{x},{y+34} {x-56},{y}Z', '#b9c9d6') + poly([(x + 44, y), (x + 76, y - 22), (x + 76, y + 22)], '#b9c9d6') + dot(x - 36, y - 5, 5)
green = lambda x, y, r: g(path('M0,70 L0,-10', 'none', 9, GREEN) + path('M0,24 C-52,10 -50,-66 0,-92 C50,-66 52,10 0,24Z', GREEN) + thin(0, 18, 0, -70, '#3f7a2c', 4), x, y, 1, r)
sv('term.14', t(400, 50, 'Foods with calcium', 32), path('M88,110 L192,110 L178,262 L102,262Z', '#eef6fa'), path('M92,140 L188,140 L178,262 L102,262Z', '#ffffff', 3), t(140, 306, 'milk'), bowl(400, 160, '#fffef8'), t(400, 306, 'curd'), bowl(655, 160, '#a5643c'), grains(655, 160, '#8a4a28'), t(655, 306, 'ragi'),
   bowl(140, 420, '#f6ecd0'), grains(140, 420, '#fffbe8'), t(140, 566, 'til (sesame)'), fish(385, 400), fish(415, 448), fish(380, 496), t(400, 566, 'small fish'), green(620, 440, -24), green(690, 440, 24), green(655, 430, 0), t(655, 566, 'green leaves'))
sv('term.22', t(400, 60, 'Sour foods have acids in them', 32), el(150, 300, 92, 68, '#ffe04a'), el(246, 300, 16, 14, '#ffe04a'), path('M62,290 Q50,300 62,312', 'none', 5), t(150, 440, 'lemon', 30), bowl(400, 265, '#fffef8'), path('M350,265 Q380,250 405,264 T455,262', 'none', 3, '#c9c3ae'), t(400, 440, 'curd', 30),
   path('M560,235 C590,190 625,232 650,222 C690,206 720,240 734,290 C746,338 714,352 700,318 C688,280 660,282 634,290 C596,300 548,282 560,235Z', '#9a6236'), path('M578,246 Q620,262 654,250 Q700,246 716,312', 'none', 3, '#6e4222'), t(650, 440, 'imli (tamarind)', 30))
for k, b in P.items(): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
print(len(P))

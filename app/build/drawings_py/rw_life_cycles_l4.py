"""Pictures for the lesson Animal life cycles compared (L4).
python3 app/build/drawings_py/rw_life_cycles_l4.py <out dir>   writes <key>.svg files"""
import ast, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow, curve, hopper, caterpillar, egg_soil
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big
OUT = sys.argv[1]
SEA, SAND, GREEN, SKIN, WOOD, PAPER = '#a9d8f0', '#ecd9a0', '#7fbf5a', '#c98a5e', '#dcc096', '#fffdf3'
GREY, RED, BLUE, PINK, YEL, ORG = '#9a9aa8', '#d9483b', '#4aa3df', '#f2b8b0', '#f6c744', '#e8873b'

def borrow(f, name):  # an animal drawn in an older script that can't simply be imported, because it writes files as it loads
    t = ast.parse(open(D + f + '.py').read())
    t.body = [n for n in t.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef)) or (isinstance(n, ast.Assign)
              and not any(isinstance(m, ast.Call) and getattr(m.func, 'id', '') in ('open', 'put') for m in ast.walk(n)))]
    ns = {'__name__': 'x', '__file__': D + f + '.py'}
    exec(compile(t, f, 'exec'), ns)
    return ns[name]
_frog, _eleph, _hen, _mouse, _dog = borrow('l45_h28', 'frog'), borrow('l45_h22', 'elephant'), borrow('rw_birds_l1', 'hen'), borrow('rw_cells_l5', 'mouse'), borrow('l45_h251', 'dog')
_cat, _tort, _shark, _tad, _spar = borrow('card_h342', 'cat'), borrow('rw_growing_old_l5', 'tortoise'), borrow('rw_sorting_l4', 'shark'), borrow('rw_sorting_l4', 'tadpole'), borrow('rw_birds_l1', 'sparrow')
_bat, _chick, _calf, _cow = borrow('l45_h252_l5', 'bat'), borrow('rw_animalbabies_l1', 'chick'), borrow('card_h345', 'calf'), borrow('l45_h20', 'cow')
frog = lambda x, y, s=1: g(_frog(0, 0).replace('M64,-8 Q80,-6 88,-12', 'M46,-6 Q58,0 70,-12'), x, y, s)
eleph = lambda x, y, s=1: g(_eleph(0, 0), x, y, s)
hen = lambda x, y, s=1: g(_hen(0, 0), x, y, s)
mouse = lambda x, y, s=1: g(_mouse(0, 0), x, y, s)
dog = lambda x, y, s=1: g(_dog(0, 0), x, y, s)
cow = lambda x, y, s=1: g(_cow(), x, y, s)
calf = lambda x, y, s=1: g(_calf(), x, y, s)
tad = lambda x, y, s=1: g(_tad(), x, y, s)
bg = lambda f: f'<rect width="800" height="600" fill="{f}"/>'
out = {}

def eggs(cx, cy, n=5, rows=3, r=20):
    return ''.join(circ(cx + (c - (n - 1) / 2) * r * 1.9 + (k % 2) * r * .9, cy + (k - (rows - 1) / 2) * r * 1.7, r, '#eef8fb') + dot(cx + (c - (n - 1) / 2) * r * 1.9 + (k % 2) * r * .9, cy + (k - (rows - 1) / 2) * r * 1.7, r * .34) for k in range(rows) for c in range(n))
def leaf(cx, cy, rx, ry, rot=0): return g(path(f'M{-rx},0 Q0,{-ry*1.5} {rx},0 Q0,{ry*1.5} {-rx},0Z', GREEN) + thin(-rx * .9, 0, rx * .9, 0, '#4c8a34', 3), cx, cy, 1, rot)
def nest(cx, cy, s=1):
    b = path('M-90,0 Q-80,70 0,72 Q80,70 90,0Z', '#b98a52')
    return g(b + ''.join(thin(-78 + k * 18, 8 + (k % 3) * 10, -58 + k * 18, 40, '#7d5a30', 3) for k in range(8)), cx, cy, s)
def bfly(s=1, x=0, y=0, rot=0):  # lime butterfly: black wings with cream spots and a red spot on each hind wing
    b = ''
    for m in (-1, 1):
        w = path('M6,-10 Q60,-90 120,-70 Q120,-10 30,8 Z', '#2b2b30') + path('M6,8 Q80,0 92,46 Q70,96 30,70 Z', '#2b2b30')
        for a, c, r in ((92, -56, 9), (70, -46, 10), (98, -34, 7), (48, -28, 9), (72, -20, 7), (44, 22, 9), (66, 32, 9), (76, 52, 6), (46, 56, 8)): w += dot(a, c, r, '#f6efc4')
        b += f'<g transform="scale({m} 1)">{w}{dot(26, 62, 7, RED)}</g>'
    b += el(0, 10, 9, 46, '#4a4138') + line([(-3, -34), (-22, -76)], 3) + line([(3, -34), (22, -76)], 3)
    return g(b, x, y, s, rot)
def cater(x, y, s=1):  # lime caterpillar, last stage: green with a pale band
    b = path('M-80,20 Q-84,-16 -40,-22 Q20,-30 62,-26 Q92,-20 88,20Z', '#7cbf4a') + path('M-20,-24 L-34,20 M26,-27 L14,20', w=6, col='#e9efc8')
    return g(b + dot(72, -8, 5) + ''.join(line([(k, 20), (k, 32)], 6) for k in (-62, -34, -8, 18, 50, 64, 78)), x, y, s)
def chrys(x, y, s=1, inside=''):
    b = path('M-26,80 Q-50,20 -30,-40 L-18,-72 L-6,-52 L8,-72 L22,-40 Q44,20 14,84Z', '#a8cf6a') + inside
    return g(line([(60, 120), (60, -130)], 12, 'stroke="#8a6238"') + line([(40, -20), (60, -46)], 3) + line([(4, 84), (58, 96)], 4) + b, x, y, s)
def die(x, y, n=5, s=60):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
    return rect(x - s / 2, y - s / 2, s, s, '#fff', 10) + ''.join(dot(x + a * s * .26, y + b * s * .26, s * .08) for a, b in P[n])
def plate(x, y, n=0, w=120):
    b = el(x, y, w, w * .42, '#dfe6ee') + el(x, y, w * .78, w * .3, '#f6f9fb')
    pos = [(0, 0), (-34, -8), (34, -8), (-20, 16), (22, 16)]
    return b + ''.join(el(x + a, y + c, 12, 9, '#c9934f', 20) for a, c in pos[:n])
def table(x, y, cols, rows, ws, hs, heads=(), side=(), size=24):
    b = rect(x, y, sum(ws), sum(hs), PAPER, 4); cx = x
    for i, w in enumerate(ws):
        if i: b += thin(cx, y, cx, y + sum(hs))
        if i < len(heads):
            for k, t in enumerate(heads[i].split('|')): b += big(cx + w / 2, y + 32 + k * 27, t, size)
        cx += w
    cy = y
    for j, h in enumerate(hs):
        if j: b += thin(x, cy, x + sum(ws), cy)
        if j and j - 1 < len(side):
            L = side[j - 1].split('|')
            for k, t in enumerate(L): b += big(x + 12, cy + h / 2 + 8 - (len(L) - 1) * 14 + k * 28, t, size, INK, 'start')
        cy += h
    return b
def ruler(x, y, cm, px, every=1, h=60):
    b = rect(x - 12, y, cm * px + 24, h, '#f3d27a', 6)
    for k in range(cm * 10 // every + 1):
        L = 26 if k * every % 10 == 0 else 18 if k * every % 5 == 0 else 11
        b += thin(x + k * every * px / 10, y, x + k * every * px / 10, y + L, INK, 2.5)
    return b
def qbox(x, y, w, h, s='?'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + big(x + w / 2, y + h / 2 + 14, s, 42, RED)
def card(x, y, w, h, t='', size=24, f=PAPER, rot=0): return g(rect(-w / 2, -h / 2, w, h, f, 8) + ''.join(big(0, 8 - (len(t.split('|')) - 1) * 14 + k * 28, s, size) for k, s in enumerate(t.split('|'))), x, y, 1, rot)
def bars(rows, x0, px, y0, dy, unit, cols, names=230):
    b = thin(x0, y0 - 24, x0, y0 + dy * len(rows) - 20, INK, 4)
    for k, (n, v, t) in enumerate(rows): b += big(x0 - 14, y0 + k * dy + 30, n, 26, INK, 'end') + rect(x0, y0 + k * dy, max(v * px, 4), 42, cols[k % len(cols)], 3) + big(x0 + max(v * px, 4) + 12, y0 + k * dy + 30, t, 26, INK, 'start')
    return b

# ---- cards
p = ''
for k, (x, y, f, t) in enumerate(((10, 10, SEA, 'Frog: jelly eggs in water'), (405, 10, '#dff0cf', 'Butterfly: eggs on a leaf'), (10, 305, '#fbe6b4', 'Crow: hard eggs in a nest'), (405, 305, '#f6d9cc', 'Cow: inside the mother'))):
    p += rect(x, y, 385, 285, f, 12) + big(x + 192, y + 264, t, 27)
p += frog(105, 110, 1.15) + eggs(270, 150, 4, 3, 20)
p += leaf(600, 150, 150, 60, -8) + ''.join(circ(540 + k * 36, 128 - k * 4, 9, '#fff3c4') for k in range(4)) + bfly(.55, 690, 70, 15)
p += nest(202, 435, 1.3) + ''.join(el(150 + k * 52, 420, 27, 36, '#a9d4cf') + dot(144 + k * 52, 410, 3) + dot(158 + k * 52, 426, 3) for k in range(3)) + nest(202, 435, 1.3).replace('M-90,0 Q-80,70', 'M-90,6 Q-80,70')
p += cow(585, 430, 1.05) + el(575, 440, 44, 28, '#fbd9d2') + g(calf(0, 0, .26), 575, 440)
out['expl.0.0'] = p

p = bg('#fff3ee') + big(400, 48, 'A puppy in the womb', 32) + el(400, 320, 290, 225, PINK) + el(400, 320, 262, 198, '#fde3dc')
p += path('M150,240 Q190,140 300,140 Q330,170 280,210 Q220,250 190,330 Q140,330 150,240Z', '#b8433c') + big(150, 110, 'placenta', 28) + thin(170, 120, 215, 185)
p += path('M262,218 Q330,260 330,330 Q340,370 400,372', w=12, col='#d98a7c') + big(290, 330, 'cord', 26)
p += el(470, 350, 105, 72, '#d9a86c', 15) + circ(540, 262, 50, '#d9a86c') + el(510, 262, 17, 34, '#a87440', 20) + el(584, 276, 22, 16, '#e8c397') + dot(600, 272, 6) + line([(546, 256), (562, 258)], 4) + el(540, 400, 20, 32, '#d9a86c', 40) + el(440, 416, 30, 17, '#d9a86c', -10) + path('M374,380 Q350,420 392,430', w=12, col='#d9a86c')
p += f'<path d="M300,205 Q380,185 462,215" fill="none" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)"/>' + big(430, 166, 'food and oxygen', 26, '#1f6fa8')
p += f'<path d="M390,455 Q270,460 222,345" fill="none" stroke="#8a5a2a" stroke-width="4" marker-end="url(#a)"/>' + big(330, 490, 'waste', 26, '#8a5a2a') + big(640, 566, 'wall of the womb', 26) + thin(640, 540, 612, 470)
out['expl.1.0'] = p
out['expl.1.1'] = big(400, 56, 'Days in the womb', 32) + bars((('mouse', 20, '20'), ('dog', 63, '63'), ('human', 270, '270'), ('elephant', 650, '650')), 190, .78, 110, 100, '', (ORG, YEL, GREEN, BLUE)) + big(400, 560, '650 days is almost two years', 26)

p = big(400, 56, 'Both are about 2 centimetres long', 32) + ruler(100, 400, 6, 100, 1, 90) + ''.join(big(100 + k * 100, 462, str(k), 28) for k in range(7)) + big(400, 540, 'centimetres', 28)
p += el(192, 340, 88, 52, '#f5efe0') + big(192, 260, 'platypus egg', 28)
p += g(path('M-95,20 Q-90,-40 -20,-44 Q40,-62 70,-44 Q102,-24 84,8 Q60,26 30,22 Q-20,56 -95,20Z', PINK) + dot(58, -18, 5, '#8a5a66') + el(20, 34, 13, 24, PINK, -30) + el(46, 26, 11, 20, PINK, -50) + el(-50, 36, 10, 14, PINK) + path('M-92,20 Q-112,36 -96,50', w=9, col='#d98a8a'), 510, 340, 1) + big(510, 260, 'newborn kangaroo', 28)
out['expl.2.0'] = p

p = big(400, 52, 'Inside an egg with a chick growing in it', 30)
p += path('M130,320 Q130,120 380,130 Q640,140 640,320 Q640,500 380,510 Q130,520 130,320Z', '#d9a574') + path('M146,320 Q146,136 380,146 Q624,156 624,320 Q624,484 380,494 Q146,504 146,320Z', '#f4f7ee')
p += path('M206,172 Q142,220 146,320 Q142,420 206,470 Q240,320 206,172Z', '#cfe8f5') + circ(420, 325, 112, YEL)
p += ''.join(path(x, w=3, col=RED) for x in ('M420,270 Q370,270 350,310', 'M420,270 Q480,270 500,310', 'M420,272 Q400,330 380,350', 'M420,272 Q440,330 470,360')) + path('M396,262 Q400,232 430,236 Q456,246 440,268 Q420,284 396,262Z', PINK) + dot(434, 250, 4)
p += big(90, 110, 'air', 28) + thin(106, 122, 180, 290) + big(690, 110, 'hard shell', 28) + thin(680, 122, 604, 190) + big(720, 330, 'egg white', 26) + thin(648, 324, 566, 324) + big(690, 520, 'yolk', 28) + thin(652, 500, 500, 380) + big(440, 105, 'tiny chick', 28) + thin(440, 114, 426, 236) + big(110, 560, 'wide end', 26) + big(670, 570, 'narrow end', 26)
out['expl.3.0'] = p
p = bg('#eaf3dc') + path('M250,560 Q90,420 170,240 Q200,170 250,140 L290,200 L330,150 L350,220 L400,180 L410,300 L470,330 L430,400 L480,440 L440,560Z', '#efd2ae')
p += path('M300,520 Q230,400 300,300 Q340,250 400,270 Q440,300 430,400 Q440,480 420,540Z', '#8a6a4a') + circ(400, 300, 92, YEL) + dot(432, 282, 12) + poly([(480, 270), (590, 306), (478, 338)], '#e8a03b') + poly([(556, 292), (566, 268), (582, 302)], '#fffdf3')
p += big(640, 180, 'egg tooth', 32) + thin(630, 192, 572, 272) + big(620, 420, 'beak', 30) + thin(604, 396, 540, 318) + big(140, 100, 'cracked shell', 30) + thin(190, 112, 262, 176)
out['expl.3.1'] = p

p = bg('#dff0cf') + f'<path d="M0,330 Q200,300 400,330 T800,330 L800,600 L0,600Z" fill="{SEA}" stroke="{INK}" stroke-width="4"/>' + big(90, 50, 'land', 30, '#3b7a2c') + big(90, 575, 'water', 30, '#1f6fa8')
p += eggs(210, 440, 4, 3, 19) + big(210, 520, 'jelly eggs', 28) + tad(610, 440, 1.3) + big(600, 530, 'tadpole, with gills', 28)
p += g(frog(0, 0, .8) + path('M-48,14 Q-90,8 -112,26', w=13, col=GREEN), 640, 210) + big(620, 296, 'young frog, tail shrinking', 26) + frog(200, 180, 1.5) + big(200, 286, 'adult, with lungs', 28)
p += curve('M300,450 Q380,480 450,455') + curve('M660,420 Q720,370 690,310') + curve('M540,190 Q440,130 330,160') + curve('M110,240 Q50,330 110,400')
out['expl.4.0'] = p

p = big(400, 56, 'Egg, larva, pupa, adult', 32)
p += leaf(180, 170, 120, 46, -6) + circ(180, 142, 13, '#fff3c4') + big(180, 262, '1. egg', 30) + leaf(600, 190, 150, 50, 4) + cater(600, 146, 1) + big(600, 274, '2. larva (caterpillar)', 30)
p += chrys(560, 430, .85) + big(600, 576, '3. pupa (chrysalis)', 30) + bfly(1.05, 190, 430) + big(190, 576, '4. adult', 30)
p += arrow(330, 160, 420, 160) + arrow(700, 290, 700, 370) + arrow(470, 440, 350, 440) + curve('M60,380 Q20,290 80,215')
out['expl.5.0'] = p
def pup(x, inside, t):
    return chrys(x, 290, 1.7, inside) + ''.join(big(x + 10, 530 + k * 32, s, 26) for k, s in enumerate(t.split('|')))
p = big(400, 52, 'What happens inside the pupa', 32)
p += pup(120, path('M-20,66 Q-36,10 -18,-36 Q6,-50 18,-34 Q30,20 8,66Z', '#7cbf4a') + path('M-26,20 L24,20 M-26,-8 L24,-8 M-22,44 L16,44', w=3), 'first: a|caterpillar\'s body')
p += pup(390, path('M-20,66 Q-36,10 -18,-36 Q6,-50 18,-34 Q30,20 8,66Z', '#f6e2a0') + ''.join(dot(-14 + (k * 17) % 30, -24 + (k * 23) % 80, 4, '#c9934f') for k in range(12)) + el(-15, 0, 8, 17, '#55524a') + el(14, 0, 8, 17, '#55524a') + path('M0,-34 L0,60', w=3, col='#7a4a7a'), 'later: much broken|down, wings start')
p += pup(660, path('M-24,60 Q-36,0 -12,-30 L-2,50Z', '#2b2b30') + path('M14,60 Q34,0 12,-30 L0,50Z', '#2b2b30') + el(0, 6, 7, 44, '#6a5a48') + circ(0, -40, 11, '#4a4138') + ''.join(dot(a, c, 4, '#f6efc4') for a, c in ((-18, 0), (-15, 24), (-20, 42), (18, 0), (15, 24), (16, 42))), 'last: a folded|butterfly')
p += arrow(225, 290, 290, 290) + arrow(495, 290, 560, 290)
out['expl.5.1'] = p

p = big(400, 56, 'Egg, nymph, adult', 32) + big(150, 570, 'the nymph moults several times', 26, INK, 'start')
p += egg_soil(150, 170) + big(150, 262, '1. eggs in the soil', 28) + g(hopper('none'), 590, 170, .7) + big(590, 262, '2. nymph, no wings', 28) + g(hopper('buds'), 590, 400, 1) + big(590, 516, '3. bigger nymph, wing flaps', 27) + g(hopper('full'), 200, 400, 1.2) + big(190, 516, '4. adult, full wings', 28)
p += arrow(270, 160, 440, 160) + arrow(590, 285, 590, 325) + arrow(450, 400, 370, 400)
out['expl.6.0'] = p

p = big(400, 52, 'How much growing is done before birth?', 32)
for y, n, a, b_, t1, t2 in ((170, 'calf', 283, 1, '283 days in the womb', 'stands on day 1'), (400, 'kitten', 65, 25, '65 days', 'walks well after about 25 days')):
    x = 60; p += big(60, y - 24, n, 32, INK, 'start') + rect(x, y, a * 2.3, 60, PINK, 3) + rect(x + a * 2.3, y, max(b_ * 2.3, 8), 60, GREEN, 3) + line([(x + a * 2.3, y - 20), (x + a * 2.3, y + 80)], 6)
    p += big(x + (a * 1.15 if a > 100 else 0), y + 40 if a > 100 else y + 96, t1, 26, INK, 'middle' if a > 100 else 'start') + (big(x + a * 2.3 + 10, y + 110, t2, 26, INK, 'end') if a > 100 else big(x + 180, y + 96, t2, 26, INK, 'start')) + big(x + a * 2.3, y - 28, 'birth', 26, RED)
p += rect(60, 540, 30, 26, PINK, 3) + big(100, 562, 'growing in the womb', 25, INK, 'start') + rect(430, 540, 30, 26, GREEN, 3) + big(470, 562, 'growing after birth', 25, INK, 'start')
out['expl.7.0'] = p

def many(x0, y0): return ''.join(dot(x0 + (k % 40) * 9, y0 + (k // 40) * 9, 3) for k in range(1000))
p = bg('#eef6fb') + rect(400, -10, 420, 620, '#eef3df', 0) + frog(200, 110, 1.3) + many(24, 210) + big(200, 490, '1,000 eggs', 34) + big(200, 530, 'no care', 30) + big(200, 575, 'each dot is one egg', 25) + eleph(570, 300, 1.1) + eleph(700, 385, .42) + big(600, 490, '1 calf', 34) + big(600, 530, 'years of care', 30)
out['expl.8.0'] = p
def row(y, n, x0=250): 
    return ''.join(g(circ(-7, -14, 6, GREEN) + circ(7, -14, 6, GREEN) + el(0, 0, 14, 10, GREEN), x0 + (k % 20) * 26, y + (k // 20) * 32, .85) for k in range(n))
p = big(400, 46, 'If each mother leaves…', 32)
for y, t, ns, f in ((70, '1 grown-up', (10, 5, 2), '#fbe3df'), (230, '2 grown-ups', (10, 10, 10), '#e6f4d8'), (390, '4 grown-ups', (10, 20, 40), '#fdf0c8')):
    p += rect(10, y, 780, 152 if y < 390 else 180, f, 8) + big(100, y + 86, t, 28)
    for k, n in enumerate(ns): p += row(y + 34 + k * 48, n) + big(226, y + 40 + k * 48, str(n), 26, INK, 'end')
out['expl.9.0'] = p

ages = (1, 1, 1, 2, 2, 3, 3, 4, 8, 15); x0, px, y0 = 90, 38, 84
p = big(400, 46, 'Years that ten imagined sparrows lived', 30)
for k, a in enumerate(ages): p += rect(x0, y0 + k * 44, a * px, 32, BLUE if a < 15 else ORG, 3) + big(x0 - 12, y0 + 26 + k * 44, str(a), 26, INK, 'end')
p += dashed([(x0 + 4 * px, 70), (x0 + 4 * px, 530)], RED, 5) + big(x0 + 4 * px + 12, 565, 'average: 40 years ÷ 10 = 4 years', 27, RED, 'start') + big(x0 + 15 * px, 470, 'maximum: 15 years', 27, '#b55a12', 'end')
out['expl.10.0'] = p
L = (('mouse', 2), ('hen', 8), ('dog', 12), ('parakeet', 20), ('elephant', 60), ('human', 75), ('tortoise', 150), ('whale', 200), ('shark', 270))
p = big(400, 44, 'How many years do they live?', 32); x0 = 180; px = 1.9
for k, (n, v) in enumerate(L): p += big(x0 - 14, 92 + k * 51, n, 26, INK, 'end') + rect(x0, 66 + k * 51, v * px, 36, (ORG, YEL, GREEN, BLUE)[k % 4], 3) + big(x0 + v * px + 10, 93 + k * 51, str(v), 26, INK, 'start')
p += thin(x0, 60, x0, 530, INK, 4) + thin(x0, 530, x0 + 300 * px, 530, INK, 4) + ''.join(thin(x0 + t * px, 530, x0 + t * px, 540) + big(x0 + t * px, 566, str(t), 25) for t in (0, 100, 200, 300)) + big(x0 + 150 * px, 594, 'years', 25)
out['expl.10.1'] = p

p = bg('#eaf3f8') + big(400, 48, "A shark's eye lens, cut in half", 32) + ''.join(circ(270, 320, r, f) for r, f in ((200, '#eef7fb'), (165, '#dceef7'), (130, '#c9e4f1'), (95, '#b6daec'), (58, RED)))
p += big(640, 190, 'outer layers:', 28) + big(640, 224, 'added as she grew', 28) + thin(500, 200, 415, 235) + big(650, 380, 'the middle:', 28, RED) + big(650, 414, 'made before birth,', 28, RED) + big(650, 448, 'never changes', 28, RED) + thin(496, 385, 318, 335, RED, 4)
out['expl.11.0'] = p
p = big(200, 56, 'quahog shell', 32) + big(600, 56, "plate of a tortoise's shell", 30)
p += path('M40,360 Q50,170 200,160 Q350,170 360,360 Q200,470 40,360Z', '#e6d3ae') + ''.join(path(f'M{200-16*k},{190+17*k} Q200,{200+24*k} {200+16*k},{190+17*k}', w=3, col='#8a6238') for k in range(1, 10))
p += big(200, 520, 'one line every year', 28) + poly([(600, 150), (735, 225), (735, 365), (600, 440), (465, 365), (465, 225)], '#a98a4e')
for s, w in ((.84, 4), (.77, 4), (.55, 4), (.34, 4)): p += f'<polyline points="{" ".join(f"{600+a*s:.0f},{295+c*s:.0f}" for a, c in ((0, -145), (135, -70), (135, 70), (0, 145), (-135, 70)))}" fill="none" stroke="#5f4a22" stroke-width="{w}"/>'
p += big(600, 486, 'rings at uneven times,', 28) + big(600, 520, 'some worn away', 28)
out['expl.11.1'] = p

p = big(400, 46, 'Four small animals', 32)
rat = lambda x, y, s: g(el(0, 0, 76, 34, '#e9b7a8') + el(-72, -2, 34, 26, '#e9b7a8') + dot(-84, -8, 3) + rect(-112, 2, 8, 14, '#fffdf3', 2) + line([(-40, 30), (-44, 44)], 8, 'stroke="#c98f86"') + line([(40, 30), (44, 44)], 8, 'stroke="#c98f86"') + line([(74, 6), (112, 14)], 6, 'stroke="#c98f86"'), x, y, s)
para = lambda x, y, s: g(path('M30,10 L120,90 L96,92 L10,40Z', '#4f9a3c') + el(0, 0, 50, 36, '#6fbf4a', 30) + circ(-36, -34, 26, '#6fbf4a') + path('M-60,-40 Q-82,-30 -66,-16 L-56,-26Z', RED) + dot(-42, -40, 4) + path('M-52,-14 Q-34,-6 -16,-18', w=5, col=RED), x, y, s)
for k, (pic, n, w, v, t) in enumerate(((lambda x, y: mouse(x - 8, y, .48), 'house mouse', '20 g', 2, 'about 2 years'), (lambda x, y: rat(x, y, .6), 'naked mole-rat', '35 g', 30, 'more than 30'), (lambda x, y: g(_bat(0, 0), x, y, .75), "Brandt's bat", '7 g', 41, '41 years'), (lambda x, y: para(x, y, .6), 'parakeet', '120 g', 20, 'about 20'))):
    y = 76 + k * 128; p += rect(10, y, 780, 118, PAPER, 8) + pic(90, y + 56) + big(182, y + 50, n, 26, INK, 'start') + big(182, y + 88, w, 26, '#5a6080', 'start') + rect(390, y + 38, v * 5.4, 42, (ORG, YEL, GREEN, BLUE)[k], 3) + big(390 + v * 5.4 + 10, y + 68, t, 26, INK, 'start')
out['expl.12.0'] = p

p = rect(15, 20, 375, 560, '#fdeede', 12) + rect(410, 20, 375, 560, '#e9eff5', 12) + mouse(195, 100, .9) + eleph(580, 105, .6)
for x, r in ((200, ('600 beats a minute', '525,000 minutes', '2 years', '630 million')), (598, ('30 beats a minute', '525,000 minutes', '60 years', '950 million'))):
    p += big(x, 220, r[0], 30) + big(x, 262, '×', 32) + big(x, 304, r[1], 30) + big(x, 346, '×', 32) + big(x, 388, r[2], 30) + thin(x - 130, 412, x + 130, 412, INK, 4) + big(x, 460, r[3], 36, RED) + big(x, 500, 'beats in a life', 28)
out['expl.13.0'] = p
out['expl.13.1'] = big(400, 56, 'Heartbeats in a whole life', 32) + bars((('mouse', .63, '0.63 billion'), ('dog', .63, '0.63 billion'), ('elephant', .95, '0.95 billion'), ('cat', 1.2, '1.2 billion'), ('human', 2.8, '2.8 billion')), 170, 155, 100, 86, '', (ORG, YEL, BLUE, '#c9a0dc', GREEN)) + big(400, 570, '1 billion = 1,000 million', 26)

p = bg('#dff1fb') + rect(-10, 190, 820, 420, SAND, 0)
for x, t, lv, a, b_, f in ((140, 'under 28°C', 60, 'nearly all', 'males', BLUE), (400, '29 to 30°C', 100, 'males and', 'females', YEL), (660, 'over 31°C', 140, 'nearly all', 'females', RED)):
    p += big(x, 50, t, 32) + big(x, 90, 'sand', 26) + path(f'M{x-62},190 Q{x-52},290 {x-92},340 Q{x-92},440 {x-10},440 Q{x+72},440 {x+72},340 Q{x+32},290 {x+42},190Z', '#c9a86a')
    p += ''.join(circ(x - 62 + c * 34 + (r % 2) * 14, 416 - r * 30, 16, '#fffdf3') for r in range(3) for c in range(4 - (r > 1)))
    p += rect(x + 86, 210, 22, 190, '#fff', 11) + f'<rect x="{x+91}" y="{396-lv}" width="12" height="{lv}" fill="{f}"/>' + circ(x + 97, 410, 20, f) + big(x, 500, a, 30) + big(x, 538, b_, 32)
out['expl.14.0'] = p
p = bg('#e3f3f8') + big(400, 50, 'A hydra, made much bigger', 32)
T = '#9ccf9a'
def tube(d, w): return path(d, w=w + 7) + path(d, w=w, col=T)
p += ''.join(tube(d, 9) for d in ('M392,210 Q340,130 270,140', 'M396,205 Q370,120 330,90', 'M402,205 Q410,130 440,90', 'M408,210 Q460,150 540,160', 'M388,216 Q310,200 260,230', 'M412,216 Q480,210 530,250')) + tube('M400,210 Q410,340 396,500', 40) + tube('M414,380 Q470,360 500,320', 24) + ''.join(tube(d, 6) for d in ('M500,320 Q500,290 480,275', 'M502,320 Q530,290 540,300', 'M500,318 Q520,280 515,265')) + el(396, 520, 40, 14, T)
p += big(140, 130, 'arms', 30) + thin(186, 124, 262, 140) + big(650, 350, 'a young hydra', 30) + big(650, 386, 'growing', 30) + thin(536, 342, 512, 336) + big(210, 400, 'stalk', 30) + thin(250, 392, 374, 380) + line([(120, 200), (120, 530)], 5) + line([(106, 200), (134, 200)], 5) + line([(106, 530), (134, 530)], 5) + big(120, 566, 'about 1 cm', 28)
out['expl.15.0'] = p

# ---- opening, summary, words
p = bg('#dff0cf') + rect(-10, 330, 400, 280, SEA, 0) + frog(150, 250, 1.5) + eggs(195, 460, 8, 6, 20) + line([(400, 0), (400, 600)], 5) + rect(403, 400, 410, 210, '#c9d99a', 0) + eleph(560, 300, 1.15) + eleph(712, 390, .42)
out['hook'] = p
slip = lambda x, y, r=0: g(rect(-60, -22, 120, 44, PAPER, 5), x, y, 1, r)
def ball(x, y, s=1): return g(circ(0, 0, 70, RED) + ''.join(path(d, w=4, col='#8f2a20') for d in ('M-60,-30 Q0,-70 60,-30', 'M-68,0 Q0,-44 68,0', 'M-60,34 Q0,-10 62,30', 'M-30,-60 Q30,0 -20,66')), x, y, s)
def scis(x, y, s=1, rot=0): return g(circ(-26, 60, 24, 'none') + circ(26, 60, 24, 'none') + path('M-16,38 L30,-80 M16,38 L-30,-80', w=9, col='#8a93a3') + dot(0, 0, 6), x, y, s, rot)
def tape(x, y, s=1): return g(circ(0, 0, 50, YEL) + circ(0, 0, 26, WOOD), x, y, s)
def pen(x, y, rot=0): return g(rect(-60, -9, 110, 18, BLUE, 4) + poly([(50, -9), (78, 0), (50, 9)], '#f4e2c0'), x, y, 1, rot)
def phone(x, y, t='15 s'): return rect(x - 50, y - 85, 100, 170, '#3a3f55', 14) + rect(x - 41, y - 68, 82, 130, '#dff1fb', 4) + big(x, y + 8, t, 28)
p = bg(WOOD) + ball(130, 150) + path('M180,200 Q280,260 360,170 Q400,130 470,160', w=6, col=RED) + ruler(330, 250, 10, 40, 1, 56) + ''.join(big(330 + k * 40, 298, str(k), 24) for k in range(0, 11, 5)) + scis(570, 120, .9, 30) + tape(700, 130) + ''.join(slip(90 + (k % 6) * 92 * 1.35, 420 + (k // 6) * 80, (-4, 3, -2, 5)[k % 4]) for k in range(12)) + pen(235, 310, -20)
out['summary'] = p
out['flow.a1'] = p + phone(85, 308, '')
p = big(400, 56, 'How long a life lasts', 32) + big(60, 150, 'house mouse: about 2 years', 30, INK, 'start') + rect(60, 170, 21, 56, ORG, 2) + mouse(210, 200, .6) + big(60, 330, 'Asian elephant: about 60 years', 30, INK, 'start') + rect(60, 350, 640, 56, BLUE, 2) + eleph(660, 250, .5)
p += thin(60, 450, 700, 450, INK, 4) + ''.join(thin(60 + k * 106.7, 450, 60 + k * 106.7, 462) + big(60 + k * 106.7, 494, str(k * 10), 26) for k in range(7)) + big(380, 540, 'years', 28)
out['term.0'] = p
p = bg('#eaf3dc') + chrys(200, 300, 2) + big(210, 575, 'pupa', 34) + chrys(540, 300, 1.5, path('M-14,60 L-4,-50 L6,60Z', '#fff6e0')) + bfly(1, 640, 180, 12) + big(600, 575, 'the butterfly has come out', 28)
out['term.16'] = p

# ---- activity 1
p = bg(WOOD) + big(400, 60, 'A string longer than your ruler', 32) + thin(60, 250, 740, 250, RED, 8) + ruler(60, 280, 30, 11, 5, 56) + big(60, 326, '0', 24) + big(390, 326, '30', 24)
p += f'<g opacity=".55">{ruler(390, 400, 30, 11, 5, 56)}</g>' + big(390, 446, '0', 24) + big(720, 446, '30', 24) + line([(390, 210), (390, 268)], 6) + big(390, 190, 'mark 30 here', 28) + curve('M225,350 Q260,440 360,430') + big(250, 520, 'then move the ruler to the mark', 28)
out['setup.a1.1'] = p
p = bg('#eaf1f6') + big(400, 50, 'Count the beats for 15 seconds', 32)
fing = lambda x1, y1, x2, y2, w=44, c=SKIN: path(f'M{x1},{y1} L{x2},{y2}', w=w + 8) + path(f'M{x1},{y1} L{x2},{y2}', w=w, col=c)
p += path('M800,290 L400,300 Q330,290 300,300 L300,440 Q340,460 400,440 L800,470Z', SKIN) + ''.join(fing(300, 322 + k * 36, (130, 105, 115, 150)[k], 312 + k * 42, 30) for k in range(4)) + path('M300,300 Q240,270 210,410 Q240,460 320,440 L400,436 L400,304Z', SKIN) + fing(330, 318, 250, 236, 34) + path('M270,310 Q330,330 340,300 L395,312 L395,430 L300,436Z', SKIN).replace('class="o"', '') 
S2 = '#8f5a38'
p += fing(520, 110, 470, 320, 40, S2) + fing(570, 110, 520, 322, 40, S2) + path('M455,332 Q470,346 484,334 M505,334 Q520,348 534,336', w=3) + phone(690, 190) + big(560, 540, 'two fingers on the wrist,', 28) + big(560, 574, 'on the side of the thumb', 28) + thin(520, 510, 498, 358)
out['setup.a1.3'] = p
p = bg(WOOD)
heart = lambda x, y, s: g(path('M0,40 C-70,-10 -40,-60 0,-25 C40,-60 70,-10 0,40Z', RED), x, y, s)
for y, pic, L_, t in ((60, mouse(110, 140, .7), 18, '600 beats a minute'), (320, eleph(95, 400, .5), 540, '30 beats a minute')):
    p += pic + thin(210, y + 60, 210 + L_, y + 60, RED, 9) + big(210, y + 34, ('2 years', '60 years')[y > 100], 28, INK, 'start') + heart(244, y + 130, .6) + big(282, y + 142, t, 28, INK, 'start') + qbox(570, y + 96, 190, 74) + big(665, y + 206, 'beats in a life', 25)
out['setup.a1.4'] = p

# ---- activity 2
H = ('', 'mammals', 'birds', 'insects', 'amphibians'); SD = ('Where does|life start?', 'How many|young?', 'How much|care?', 'Does the body|change a lot?')
tb = table(20, 60, 5, 5, (190, 145, 130, 130, 165), (60, 112, 112, 112, 112), H, SD)
out['setup.a2.1'] = bg(WOOD) + tb
p = bg(WOOD) + big(400, 70, 'Does this animal fit the pattern?', 32) + ''.join(card(130 + k * 180, 300, 150, 200, '', 24, PAPER, (-4, 3, -2, 4)[k]) for k in range(4))
p += g(poly([(0, -36), (10, -11), (36, -11), (15, 6), (22, 32), (0, 16), (-22, 32), (-15, 6), (-36, -11), (-10, -11)], YEL), 490, 300) + pen(640, 480, -150) + big(300, 500, 'a star: she doesn\'t fit', 28)
out['setup.a2.2'] = p
out['setup.a2.3'] = bg(WOOD) + tb + f'<rect x="18" y="232" width="764" height="224" fill="none" stroke="{RED}" stroke-width="8" rx="8"/>' + big(400, 40, 'Read these two rows together', 30, RED)

# ---- activity 3
def grains(x, y, n, dx=15, per=5, rot=20): return ''.join(el(x + (k % per) * dx, y + (k // per) * 13, 7, 3.6, '#fffdf3', rot + (k * 37) % 50) .replace('class="o"', 'stroke="#1f2440" stroke-width="2"') for k in range(n))
def spoon(x, y, s=1, rice=True): return g(rect(50, -9, 190, 18, '#c3cbd6', 9) + el(0, 0, 66, 40, '#c3cbd6') + (el(0, 0, 54, 30, '#f8f5ea') + grains(-34, -16, 18, 13, 6) if rice else el(0, 0, 54, 30, '#e3e8ee')), x, y, s)
p = bg(WOOD) + big(400, 70, 'How many grains are in here?', 34) + spoon(280, 290, 1.7) + rect(480, 410, 190, 110, PAPER, 6) + big(575, 482, '?', 54, RED) + pen(330, 490, -15) + big(190, 410, 'flat on top', 28)
out['setup.a3.0'] = p
p = bg(WOOD) + el(370, 330, 340, 220, '#dfe6ee') + el(370, 330, 290, 180, '#f8fafb') + big(370, 64, 'Piles of ten', 34)
for k in range(9): p += grains(160 + (k % 4) * 115, 230 + (k // 4) * 75, 10, 14, 5)
p += grains(300, 390, 7, 17, 4, 40) + big(480, 420, 'left over', 26) + g(spoon(0, 0, .8, False), 590, 540, 1)
out['setup.a3.1'] = p
def katori(x, y, s=1): return g(path('M-130,0 Q-120,130 0,134 Q120,130 130,0Z', '#b9c3d0') + el(0, 0, 130, 34, '#e3e8ee'), x, y, s)
p = bg(WOOD) + big(400, 64, 'How many spoons fill it?', 34) + katori(300, 380, 1.4) + spoon(430, 200, 1.2) + f'<path d="M390,262 Q350,300 320,350" fill="none" stroke="{INK}" stroke-width="6" marker-end="url(#a)"/>' + big(300, 480, 'katori', 30) + big(590, 290, '1 level teaspoon', 28)
out['setup.a3.2'] = p
rohu = g(path('M-120,0 Q-60,-62 40,-40 Q90,-22 110,0 Q90,24 40,40 Q-60,60 -120,0Z', '#b9a48c') + poly([(104, 0), (150, -40), (138, 0), (150, 40)], '#a06a4a') + poly([(-20, -50), (20, -84), (34, -44)], '#a06a4a') + poly([(-10, 46), (16, 74), (28, 42)], '#a06a4a') + dot(-88, -8, 6) + path('M-62,-34 Q-50,0 -62,34', w=3), 400, 180, .8)
sun = g(path('M-96,0 Q-90,-80 0,-84 Q72,-80 76,0 Q72,80 0,84 Q-90,80 -96,0Z', '#b6c0cc') + poly([(20, -74), (40, -160), (62, -56)], '#98a4b2') + poly([(20, 74), (40, 160), (62, 56)], '#98a4b2') + path('M76,-50 Q98,0 76,50', w=10, col='#98a4b2') + circ(-62, -16, 9, '#fff') + dot(-62, -16, 4) + el(-10, 4, 12, 20, '#98a4b2'), 665, 180, .78)
p = bg('#eaf3f8') + big(400, 40, 'Eggs, if one grain is one egg', 30) + frog(140, 180, 1.4) + rohu + sun
for x, n, e in ((140, 'frog', '1,000'), (400, 'rohu', '100,000'), (665, 'ocean sunfish', '300 million')): p += big(x, 350, n, 30) + big(x, 392, e, 30, '#1f6fa8') + qbox(x - 80, 420, 160, 80) + big(x, 540, 'katoris', 28)
out['setup.a3.3'] = p

# ---- activity 4
p = bg(WOOD) + rect(40, 30, 720, 540, PAPER, 10) + ''.join(thin(40 + 240 * k, 30, 40 + 240 * k, 570) for k in (1, 2))
p += g(el(0, 40, 26, 62, '#b98a52') + el(0, -38, 30, 26, '#b98a52') + circ(0, -76, 22, '#b98a52') + ''.join(line([(m * 24, -50 + k * 14), (m * 56, -66 + k * 26), (m * 62, -44 + k * 34)], 5) for m in (-1, 1) for k in range(3)) + path('M0,-56 L0,20', w=7), 160, 190)
p += path('M320,200 Q320,120 400,114 Q480,120 480,200 L462,222 L440,198 L418,226 L396,200 L370,228 L346,204Z', '#f3e6cc') + path('M570,200 Q560,110 650,112 Q730,120 716,200 Q700,262 640,250 Q590,240 606,190 Q624,150 664,164 Q690,182 668,206', '#d9b98a')
for k, t in enumerate(('insect skin', 'eggshell', 'snail shell')): p += big(160 + 240 * k, 330, t, 28) + big(70 + 240 * k, 395, 'Who?', 26, INK, 'start') + big(70 + 240 * k, 480, 'What stage?', 26, INK, 'start') + thin(70 + 240 * k, 435, 250 + 240 * k, 435) + thin(70 + 240 * k, 525, 250 + 240 * k, 525)
out['setup.a4.2'] = p

# ---- experiment
def round_table(t, n, pic, who, rule):
    return bg('#efe4cf') + plate(150, 210, n, 130) + pic + big(150, 300, f'{who}: {n}', 30) + die(150, 400, 5, 80) + big(150, 490, 'lives on', 28) + big(150, 526, rule, 28) + table(310, 130, 4, 4, (100, 110, 125, 125), (90, 84, 84, 84), ('round', 'start', 'after|danger 1', 'after|danger 2'), ('   1', '   2', '   3'), 24) + ''.join(big(465, 275 + k * 84, str(n), 28) for k in range(3))
out['setup.e1.3'] = round_table('', 5, hen(150, 105, .5), 'Hen', '3, 4, 5 or 6')
out['setup.e1.4'] = round_table('', 3, eleph(140, 90, .5), 'Elephant', '2, 3, 4, 5 or 6')
p = bg('#efe4cf') + big(400, 60, 'Build a stack for each family', 34)
for k, (t, pic) in enumerate((('Frog', frog(140, 480, 1.1)), ('Hen', hen(400, 476, .6)), ('Elephant', eleph(655, 470, .55)))): p += qbox(80 + 260 * k, 110, 120, 270) + rect(40 + 260 * k, 400, 200, 170, PAPER, 8) + pic + big(140 + 260 * k, 560, t, 28)
out['setup.e1.5'] = p

# ---- games
tok = lambda x, y, t, f: circ(x, y, 54, f) + big(x, y + 8, t, 23)
pile = lambda x, y, t: ''.join(rect(x - 95 + k * 5, y - 125 - k * 5, 190, 250, PAPER, 10) for k in range(5)) + ''.join(big(x + 20, y - 40 + k * 32, s, 25) for k, s in enumerate(t.split('|')))
p = bg(WOOD) + pile(385, 250, 'A goat kid|is born.') + big(400, 420, 'question side up', 28) + big(400, 560, 'Each player has one of each token', 30)
for x, t in ((120, 'player 1'), (680, 'player 2')): p += tok(x, 180, 'Ready', GREEN) + tok(x, 310, 'Helpless', ORG) + big(x, 410, t, 28)
out['setup.g1.0'] = p
p = bg(WOOD)
for x, t, f in ((140, 'Ready', GREEN), (380, 'Helpless', ORG)): p += rect(x - 95, 60, 190, 60, f, 10) + big(x, 100, t, 30) + ''.join(rect(x - 80 + k * 5, 170 - k * 5, 150, 200, PAPER, 10) for k in range(4))
p += rect(520, 60, 250, 420, PAPER, 6) + big(645, 110, 'Points', 30) + thin(520, 130, 770, 130) + ''.join(big(540, 190 + k * 80, f'player {k+1}', 26, INK, 'start') + thin(660, 196 + k * 80, 750, 196 + k * 80) for k in range(4)) + big(260, 470, 'two piles, as the cards are read', 26)
out['setup.g1.2'] = p
p = bg(WOOD) + pile(150, 290, 'How long|until the|chick|hatches?') + big(165, 470, 'question side up', 27) + rect(400, 165, 190, 250, '#dff0cf', 10) + big(495, 275, 'About', 28) + big(495, 312, '28 days.', 30) + f'<path d="M270,290 L380,290" stroke="{INK}" stroke-width="6" marker-end="url(#a)"/>' + big(495, 460, 'turn the first one over', 27) + line([(300, 100), (770, 100)], 5) + poly([(300, 100), (322, 88), (322, 112)], INK) + poly([(770, 100), (748, 88), (748, 112)], INK) + big(300, 70, 'shorter wait', 27, INK, 'start') + big(770, 70, 'longer wait', 27, INK, 'end')
out['setup.g2.0'] = p
p = bg(WOOD) + big(400, 60, 'A ruler, seen from close', 32) + rect(40, 150, 720, 150, PAPER, 4) + ruler(80, 300, 3, 210, 1, 120) + ''.join(big(80 + k * 210, 372, str(k), 30) for k in range(4)) + big(400, 405, 'centimetres', 26) + line([(80, 270), (101, 270)], 9, 'stroke="#d9483b"') + thin(80, 250, 80, 290, RED, 3) + thin(101, 250, 101, 290, RED, 3) + big(112, 232, '1 millimetre = 1 day', 30, RED, 'start') + pen(330, 500, -25) + big(560, 510, 'hen 21, human 270,', 28) + big(560, 546, 'elephant 650', 28)
out['setup.g2.2'] = p

# ---- project
def jar(x, y, lid=False, flies=0, worms=''):
    b = rect(x - 115, y - 170, 230, 340, '#e6f3f8', 26) + el(x - 20, y + 130, 62, 22, '#f6df8a') + el(x - 20, y + 124, 62, 22, '#fdf3c4') + ''.join(dot(x - 44 + k * 16, y + 122 + (k % 2) * 6, 3, '#8a6238') for k in range(4)) + poly([(x + 62, y + 150), (x + 76, y - 60), (x + 96, y - 60), (x + 88, y + 150)], '#fffdf3')
    for k in range(flies): b += g(el(0, 0, 10, 6, '#8a5a2a') + el(-4, -8, 9, 4, '#fff', 30) + dot(10, 0, 4, RED), x - 50 + k * 42, y - 70 + (k % 2) * 50)
    if lid: b += path(f'M{x-130},{y-120} Q{x-120},{y-190} {x},{y-192} Q{x+120},{y-190} {x+130},{y-120} L{x+112},{y-134} L{x-112},{y-134}Z', '#fdf6ea') + rect(x - 120, y - 152, 240, 14, RED, 7)
    return b
shelf = rect(-10, 500, 820, 110, WOOD, 0)
p = bg('#efe4cf') + shelf + jar(330, 330) + big(620, 130, 'no cover', 30) + thin(540, 124, 400, 156) + big(645, 330, 'dry paper', 30) + thin(560, 322, 418, 322) + big(645, 460, 'ripe banana', 30) + thin(540, 454, 374, 456) + big(400, 565, 'open for one night', 32)
out['setup.p1.0'] = p
out['flow.p1'] = bg('#efe4cf') + shelf + jar(400, 330) + big(660, 250, '?', 90, RED)
p = bg('#efe4cf') + shelf + jar(330, 330, True, 3) + big(630, 120, 'thin cloth', 30) + thin(555, 114, 440, 150) + big(655, 230, 'rubber band', 30) + thin(552, 222, 456, 188) + big(400, 565, 'count the flies', 32)
out['setup.p1.1'] = p
lens = lambda x, y, s=1: g(line([(46, 46), (110, 110)], 16, 'stroke="#8a6238"') + circ(0, 0, 62, '#f4fbfd'), x, y, s)
p = bg('#efe4cf') + shelf + jar(300, 330, True) + big(645, 200, '1. glass', 30) + thin(570, 192, 412, 240) + big(655, 290, '2. paper strip', 30) + thin(540, 284, 392, 310) + big(650, 380, '3. banana', 30) + thin(560, 374, 342, 448) + lens(640, 460, .9) + big(300, 565, 'look with the lens on day 5 and day 7', 30)
out['setup.p1.2'] = p
p = bg('#efe4cf') + shelf + jar(220, 330, True) + big(210, 330, '?', 90, RED) + rect(430, 130, 320, 330, PAPER, 8) + big(590, 180, 'How many flies?', 30) + big(450, 260, 'day 2', 28, INK, 'start') + rect(600, 225, 120, 54, '#fff', 4) + big(450, 360, 'last day', 28, INK, 'start') + rect(600, 325, 120, 54, '#fff', 4)
out['setup.p1.3'] = p

# ---- challenge
def beach(): return rect(60, 90, 680, 420, SAND, 4) + path('M60,90 L240,90 Q225,300 240,510 L60,510Z', SEA) + dashed([(300, 90), (290, 300), (300, 510)], RED, 6) + rect(620, 90, 120, 420, '#a9adb8', 0)
p = bg(WOOD) + beach() + big(145, 300, 'sea', 32) + big(310, 560, 'high-tide line', 30, RED) + thin(304, 534, 300, 512, RED, 4) + big(680, 300, 'road', 32) + circ(650, 150, 24, YEL) + big(520, 156, 'street light', 28) + dog(480, 360, .6) + big(480, 430, 'dog', 30) + big(400, 56, 'The beach from above', 32)
out['setup.c1.0'] = p
def tub(): return path('M100,220 L100,430 L700,430 L700,220', w=10, col='#3f7fb8') + poly([(105, 424), (105, 385), (695, 265), (695, 424)], SAND)
p = bg('#efe4cf') + tub() + rect(92, 318, 120, 12, RED, 3) + dashed([(212, 325), (396, 325)], RED, 4) + big(120, 200, 'sea end', 30) + big(680, 200, 'road end', 30) + big(300, 290, 'tape: high tide', 28, RED) + big(140, 490, '2 cm of sand', 28) + thin(140, 462, 140, 405) + big(640, 490, '8 cm of sand', 28) + thin(660, 462, 660, 340) + big(400, 560, 'The tub from the side', 30)
out['setup.c1.1'] = p
jug = lambda x, y, rot=0: g(path('M-50,-60 L-60,60 L50,60 L46,-60 L66,-76Z', '#dff1fb') + path('M-56,10 L-60,60 L50,60 L48,10Z', BLUE) + path('M-52,-40 Q-100,-40 -96,0 Q-92,36 -56,30', w=9, col='#8a93a3'), x, y, 1, rot)
p = bg('#efe4cf') + poly([(105, 384), (105, 325), (396, 325)], BLUE) + tub() + rect(92, 318, 60, 12, RED, 3) + jug(150, 130, 60) + path('M236,160 Q250,240 220,322', w=12, col=BLUE) + big(390, 100, 'water, up to the tape', 28) + g(rect(0, -20, 90, 40, '#3a3f55', 6) + poly([(0, -20), (-30, -34), (-30, 34), (0, 20)], YEL), 690, 190) + poly([(655, 175), (440, 210), (500, 300), (655, 222)], '#fbe58a').replace('class="o"', 'opacity=".7"') + big(680, 140, 'street light', 28) + big(140, 490, 'sea end', 30) + big(660, 490, 'road end', 30)
out['setup.c1.2'] = p
cup = lambda x, y: path(f'M{x-40},{y-50} L{x-28},{y+50} L{x+28},{y+50} L{x+40},{y-50}Z', '#fdf6ea') + el(x, y - 50, 40, 11, '#e9dcc4')
stick = lambda x, y, r: g(rect(-80, -6, 160, 12, '#a06a3a', 5), x, y, 1, r)
p = bg(WOOD) + rect(40, 110, 400, 330, PAPER, 6) + g(beach(), 52, 90, .46) + big(240, 400, 'my new plan: ?', 30, RED) + rect(500, 80, 110, 140, '#f0b8a0', 4) + big(555, 255, 'card', 28) + cup(700, 150) + big(700, 255, 'cups', 28) + stick(560, 350, 12) + stick(570, 375, -8) + big(560, 430, 'sticks', 28) + tape(710, 350, .9) + big(710, 430, 'tape', 28) + big(400, 540, 'Change one thing, then test again', 30)
out['setup.c1.3'] = p
p = bg(WOOD) + path('M60,90 L60,250 L420,250 L420,90', w=10, col='#3f7fb8') + poly([(65, 245), (65, 215), (415, 140), (415, 245)], SAND) + ''.join(el(500 + (k % 5) * 58, 90 + (k // 5) * 44, 17, 13, '#8f97a5') for k in range(20)) + rect(70, 340, 130, 170, '#f0b8a0', 4) + cup(290, 420) + cup(385, 430) + stick(500, 330, 5) + tape(495, 440, .9) + jug(690, 430) + g(rect(0, -16, 80, 32, '#3a3f55', 6) + poly([(0, -16), (-26, -28), (-26, 28), (0, 16)], YEL), 590, 550)
out['flow.c1'] = p

os.makedirs(OUT, exist_ok=True)
for k, b in out.items(): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
print(len(out))

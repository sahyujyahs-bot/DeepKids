"""Drawings for sci.animals.vertebrate-groups.L5: python3 app/build/drawings_py/rw_vertebrate_groups_l5.py <out>   writes <key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, g, arrow, curve, poly
from l45_h4 import dashed, clock, sun
from l5_two_strands import big, TEAL
from card_h357 import P, R, L, Q, drop
import card_h366 as A

out = {}
def put(k, b): out[k] = wrap(b)
B = big
RED, BLU, GRN, ORA, YEL, PNK, SKN, WAT, FUR = '#d7372b', '#4aa3df', '#3fae7a', '#f28c28', '#f6c744', '#e86aa6', '#a9693f', '#a8dcf0', '#8a5a3a'
SKY, MUD, PAP = '#dff1f7', '#c9a063', '#fffdf5'
def bg(c, y=0, h=600): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{c}"/>'
def title(s, size=32): return B(400, 50, s, size)
def rohu(c='#d8b46a', f='#d9744a'): return A.fish(c, f)
def murrel(): return (P('M-235,0 L-300,-48 Q-318,0 -300,48Z', '#5b5236') + P('M-170,-36 Q0,-92 120,-46 L120,-30 L-170,-20Z', '#5b5236') + P('M-170,36 Q-60,82 30,46 L30,30 L-170,20Z', '#5b5236')
    + P('M-240,-12 Q-60,-66 120,-50 Q210,-44 258,-6 Q250,36 120,52 Q-60,62 -240,14Z', '#7c7048') + Q('M128,-44 Q150,0 128,46', 4) + P('M110,6 Q60,20 74,58 Q112,48 122,20Z', '#8f8358') + A.eye(212, -18, 9) + Q('M256,0 Q226,12 204,8', 4))
def lungfish(c='#9a8a68'): return (P('M-60,-44 Q-230,-60 -310,0 Q-230,60 -60,44Z', '#7d6f52') + P('M-240,-10 Q-100,-54 110,-46 Q220,-40 250,4 Q210,44 110,46 Q-100,52 -240,10Z', c)
    + Q('M120,40 Q150,80 110,112', 12, '#7d6f52') + Q('M-90,44 Q-70,84 -110,108', 12, '#7d6f52') + Q('M140,-36 Q158,0 140,36', 4) + A.eye(206, -14, 8) + Q('M248,8 Q220,18 200,14', 4))
def bichir(): return (P('M-235,0 Q-330,-44 -312,0 Q-330,44 -235,0Z', '#6e7a3c') + ''.join(P(f'M{x},-38 l6,-30 l24,26Z', '#6e7a3c') for x in range(-190, 60, 42))
    + P('M-250,0 Q-180,-42 110,-44 Q220,-40 256,2 Q210,42 110,44 Q-180,42 -250,0Z', '#8c9a4e') + P('M120,30 Q90,80 130,92 Q160,70 150,34Z', '#6e7a3c') + Q('M140,-38 Q158,0 140,38', 4) + A.eye(210, -14, 8) + Q('M254,6 Q226,16 206,12', 4))
def lizard(): return A.gecko()
def small(body, x, y, s): return g(body, x, y, s)
WHO = {'rohu': (rohu, .17), 'carp': (rohu, .17), 'lungfish': (lungfish, .17), 'frog': (A.frog, .2), 'cow': (A.cow, .17), 'lizard': (lizard, .17), 'crocodile': (A.crocodile, .17), 'crow': (A.crow, .22),
       'platypus': (A.platypus, .17), 'bichir': (bichir, .17), 'sparrow': (A.sparrow, .22), 'pigeon': (lambda: A.bird('#8d98ac', '#a9b3c4', '#5a5a66', '#737e94'), .2), 'snake': (A.caecilian, .16)}
def who(n, x, y, k=1): f, s = WHO[n]; return g(f(), x, y, s * k)
# ---- family trees: a node is (time, [children]) and a leaf is (name shown, animal, y)
def tree(node, X, x1, w=7, col='#6b4a2a', lab=True, k=1.0, ends=None):
    def yy(n): return n[2] if isinstance(n[0], str) else sum(yy(c) for c in n[1]) / len(n[1])
    b = ''
    def draw(n, x0):
        nonlocal b
        y = yy(n)
        if isinstance(n[0], str):
            b += L(x0, y, x1, y, w, col) + who(n[1], x1 + 58 * k, y, k) + (B(x1 + 120 * k, y + 9, n[0], 25, a='start') if lab else '')
            return
        x = X(n[0]); b += L(x0, y, x, y, w, col)
        for c in n[1]: b += L(x, y, x, yy(c), w, col); draw(c, x)
        b += dot(x, y, 9, RED)
    draw(node, X(520)); return b
X = lambda t: 50 + (500 - t) / 500 * 480
def axis(y, ticks, x1=530):
    b = L(40, y, x1, y, 4) + poly([(x1 + 14, y), (x1, y - 9), (x1, y + 9)], INK)
    return b + ''.join(L(X(t), y - 8, X(t), y + 8, 4) + B(X(t), y + 34, s, 23) for t, s in ticks)
MAIN = (430, [('carp', 'carp', 95), (350, [('frog', 'frog', 178), (320, [('cow', 'cow', 262), (280, [('lizard', 'lizard', 342), (245, [('crocodile', 'crocodile', 412), ('crow', 'crow', 478)])])])])])

# ---------- intro, summary
def eggs(x, y, s=1): return g(el(-26, 0, 24, 18, '#f7f1e3') + el(26, 2, 24, 18, '#f7f1e3'), x, y, s)
put('hook', bg('#e9d6b4') + P('M0,600 L0,150 Q400,20 800,150 L800,600Z', '#b98a58') + P('M60,600 Q60,210 400,190 Q740,210 740,600Z', '#6e4a30') + g(A.platypus(), 400, 380, 1.15) + eggs(330, 520, 1.5)
    + R(60, 40, 190, 52, PAP) + B(155, 76, 'she has fur', 28) + arrow(190, 96, 300, 300) + R(300, 40, 210, 52, PAP) + B(405, 76, 'she makes milk', 26) + arrow(410, 96, 400, 410) + R(560, 470, 190, 52, PAP) + B(655, 506, 'she lays eggs', 26) + arrow(556, 500, 420, 520))
put('summary', bg('#b98a58') + P('M10,600 Q10,170 200,160 Q390,170 390,600Z', '#6e4a30') + g(A.platypus(), 200, 360, .62) + eggs(190, 450, 1.1) + f'<rect x="410" y="0" width="390" height="600" fill="{SKY}"/><rect x="410" y="250" width="390" height="350" fill="#7cc4ee"/>'
    + Q('M410,250 L800,250', 5) + g(murrel(), 590, 345, .58, -33) + Q('M665,246 q40,-14 80,0', 4) + Q('M640,236 q70,-26 130,0', 4) + L(405, 0, 405, 600, 8))

# ---------- cards
def person(x, y, c, hair=INK, s=1, r=26): return g(P('M-34,70 Q-34,24 0,24 Q34,24 34,70Z', c) + circ(0, 0, r, SKN) + P(f'M-{r},-2 Q-{r},-{r+6} 0,-{r+6} Q{r},-{r+6} {r},-2 Q0,-22 -{r},-2Z', hair) + dot(-9, 4, 3) + dot(9, 4, 3) + Q('M-8,13 q8,6 16,0', 3), x, y, s)
put('expl.0', title('Go back, and two families become one') + R(20, 90, 370, 480, PAP) + R(410, 90, 370, 480, PAP)
    + L(205, 220, 205, 260, 5) + L(110, 260, 300, 260, 5) + L(110, 260, 110, 300, 5) + L(300, 260, 300, 300, 5) + L(110, 395, 110, 430, 5) + L(300, 395, 300, 430, 5)
    + person(205, 140, '#c9a063', '#c9ced8') + B(308, 150, 'grandmother', 23) + person(110, 325, '#4aa3df') + person(300, 325, '#3fae7a') + B(205, 372, 'sisters', 24) + person(110, 455, '#f28c28') + person(300, 455, '#e86aa6') + B(110, 556, 'you', 26) + B(300, 556, 'your cousin', 26)
    + who('sparrow', 595, 160, 1.1).replace('#a9794a', '#9a8f7a') + B(595, 228, 'their ancestor, tens of', 24) + B(595, 256, 'millions of years ago', 24) + L(595, 270, 595, 300, 5) + L(500, 300, 690, 300, 5) + dashed([(500, 300), (500, 420)], w=5) + dashed([(690, 300), (690, 420)], w=5) + who('crow', 500, 470, 1.4) + who('sparrow', 690, 470, 1.4) + B(500, 556, 'crow', 26) + B(690, 556, 'sparrow', 26))
def fl(x, y, beak, col='#a9794a', s=.2): return g(A.bird(col, '#e8dcc6', '#6b6258', '#7a4a2a') .replace('M135,-62 L200,-42 L135,-30Z', {'mid': 'M135,-62 L200,-42 L135,-30Z', 'fat': 'M120,-100 L196,-40 L120,0Z', 'thin': 'M138,-54 L250,-42 L138,-38Z'}[beak]), x, y, s)
def panel(x, n, body): return R(x, 90, 246, 440, '#cfe3a8') + body + circ(x + 32, 122, 20, PAP) + B(x + 32, 132, str(n), 27)
riv = lambda x: f'<path d="M{x+105},92 q40,110 0,220 q-34,110 10,216 l40,0 q-44,-106 -6,-216 q36,-110 -4,-220Z" fill="#4aa3df"/>'
put('expl.0.0', title('How one flock becomes two') + panel(15, 1, ''.join(fl(70 + (k % 2) * 110, 205 + k // 2 * 110 + (k % 2) * 20, 'mid') for k in range(6))) + panel(277, 2, riv(277) + ''.join(fl(277 + (50 if k % 2 == 0 else 185), 205 + k // 2 * 120, 'mid', s=.17) for k in range(6)))
    + panel(539, 3, riv(539) + ''.join(fl(539 + 48, 205 + k * 120, 'fat', '#6a4630', .17) + fl(539 + 180, 205 + k * 120, 'thin', '#c9843c', .18) for k in range(3))) + B(138, 568, 'one flock', 26) + B(400, 568, 'a wide river', 26) + B(662, 568, 'two kinds of bird', 26))
put('expl.1', title('The family of animals with a backbone') + dashed([(X(300), 95), (X(200), 128)], '#6b4a2a', 5) + dashed([(X(250), 262), (X(160), 296)], '#6b4a2a', 5) + dashed([(X(180), 478), (X(66), 508)], '#6b4a2a', 5) + tree(MAIN, X, 530, k=1)
    + axis(524, ((500, '500'), (250, '250'), (0, 'today'))) + B(290, 586, 'million years ago', 23))
put('expl.1.0', title('The parts of a family tree') + L(60, 300, 260, 300, 9, '#6b4a2a') + L(260, 160, 260, 430, 9, '#6b4a2a') + L(260, 160, 640, 160, 9, '#6b4a2a') + f'<rect x="240" y="330" width="420" height="190" rx="20" fill="#cfe3a8"/>' + L(260, 300, 260, 430, 9, '#6b4a2a') + L(260, 430, 400, 430, 9, '#6b4a2a') + L(400, 370, 400, 490, 9, '#6b4a2a') + L(400, 370, 640, 370, 9, '#6b4a2a') + L(400, 490, 640, 490, 9, '#6b4a2a')
    + dashed([(360, 160), (500, 245)], '#6b4a2a', 7) + dot(260, 300, 15, RED) + dot(400, 430, 15, RED) + B(140, 380, 'a fork:', 26) + B(140, 410, 'one family', 24) + B(140, 438, 'becomes two', 24) + arrow(170, 350, 243, 312) + B(560, 275, 'a family who died out', 24) + B(530, 438, 'a branch', 28) + ''.join(dot(652, y, 13, TEAL) for y in (160, 370, 490)) + B(725, 255, 'alive', 26) + B(725, 285, 'today', 26) + B(60, 560, 'long ago', 26, a='start') + arrow(190, 552, 620, 552) + B(690, 560, 'today', 26))
ST = [('backbone', 'rohu', '500'), ('lungs', 'lungfish', 'over 400'), ('four limbs', 'frog', '365'), ('amnion', 'crocodile', '320'), ('fur and milk', 'platypus', 'over 200'), ('born alive', 'cow', '')]
b = title('Each step is something new')
for k, (n, a, t) in enumerate(ST):
    x, y = 14 + k * 129, 480 - k * 62
    b += R(x, y, 129, 575 - y, ('#f6e0a0', '#e8cf9c')[k % 2], 2) + who(a, x + 62, y - 42, 1.15) + B(x + 64, y + 38, n.split(' and ')[0] + (' and' if ' and ' in n else ''), 23)
    if ' and ' in n: b += B(x + 64, y + 64, 'milk', 23)
b += who('pigeon', 448, 190, 1.2) + B(430, 128, 'pigeon', 23) + B(20, 130, 'Everybody stands on', 25, a='start') + B(20, 162, 'the last step that', 25, a='start') + B(20, 194, 'she has.', 25, a='start')
put('expl.2', b)
put('expl.2.0', title('Where the babies grow') + R(20, 90, 370, 480, WAT) + ''.join(circ(110 + (k % 4) * 62 + (k // 4 % 2) * 26, 220 + k // 4 * 56, 31, '#eaf7fb') + el(110 + (k % 4) * 62 + (k // 4 % 2) * 26, 220 + k // 4 * 56, 13, 8, '#3a3f4a') for k in range(12)) + B(205, 140, "a frog's eggs", 27) + B(205, 460, 'jelly, no shell,', 25) + B(205, 490, 'no bag of water.', 25) + B(205, 530, 'They must stay wet.', 25)
    + R(410, 90, 370, 480, PAP) + B(595, 140, "a hen's egg", 27) + el(595, 330, 112, 148, '#fff6e0') + el(595, 300, 84, 92, '#bfe6f5') + el(595, 424, 54, 36, '#f6b83a') + el(590, 318, 40, 32, '#f6d33b') + circ(618, 272, 25, '#f6d33b') + poly([(641, 268), (662, 276), (641, 282)], ORA) + dot(624, 266, 4) + Q('M560,338 q-20,20 10,34', 4) + B(595, 515, 'the amnion, a bag of water', 24) + curve('M470,492 Q440,330 508,300') + B(595, 548, '(the yellow part is the yolk)', 23))
import random
random.seed(4)
dots = []
while len(dots) < 30:
    p = (random.randint(448, 742), random.randint(190, 452))
    if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 34 for q in dots): dots.append(p)
put('expl.3', title('Oxygen in one litre') + R(30, 150, 340, 340, '#7cc4ee') + R(425, 150, 340, 340, '#eef7fa') + dot(200, 320, 11, RED) + ''.join(dot(x, y, 11, RED) for x, y in dots) + B(200, 130, 'of water', 30) + B(595, 130, 'of air', 30) + B(200, 530, '9 milligrams', 28) + B(595, 530, '270 milligrams', 28) + dot(190, 568, 11, RED) + B(212, 577, 'each red dot is 9 milligrams of oxygen', 24, a='start'))
b = title('Warm water holds less oxygen')
for k, (t, v, n) in enumerate(((10, 11.3, 11), (20, 9.1, 9), (30, 7.6, 8))):
    x = 140 + k * 260
    b += P(f'M{x-85},130 L{x+85},130 L{x+68},430 L{x-68},430Z', PAP) + P(f'M{x-80},175 L{x+80},175 L{x+68},430 L{x-68},430Z', ('#8fcdf0', '#a8dcf0', '#c6e8f4')[k]) + ''.join(dot(x - 42 + (j % 3) * 42 + (j // 3 % 2) * 6, 215 + j // 3 * 52, 10, RED) for j in range(n)) + B(x, 475, f'{t} °C', 30) + B(x, 515, f'{v} milligrams', 27)
put('expl.3.0', b + dot(215, 560, 10, RED) + B(235, 569, 'each dot: about 1 milligram of oxygen', 24, a='start'))
def pond(y=250): return bg('#f6d8a8') + f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="#8fb9a0"/>' + Q(f'M0,{y} L800,{y}', 5) + P('M0,540 Q400,500 800,540 L800,600 L0,600Z', '#7a5a3a')
def leafy(x, y): return el(x, y, 26, 9, '#8a6a2a', 15) + L(x - 22, y - 5, x + 22, y + 6, 2)
put('expl.3.1', pond(210) + circ(690, 130, 42, '#f2803a') + ''.join(g(rohu(), 110 + k * 145, 285 + (k % 2) * 30, .36, -48) for k in range(5)) + ''.join(leafy(x, y) for x, y in ((120, 548), (260, 535), (430, 530), (580, 538), (700, 552))) + Q('M0,222 L800,222', 12, '#d7372b55') + B(40, 110, 'dawn, a warm shallow pond', 28, a='start') + B(40, 160, 'most oxygen: just here, next to the air', 25, a='start') + arrow(560, 156, 600, 204) + B(400, 480, 'rotting leaves use up oxygen', 26))
def lungs(w=1): return P('M90,-10 Q-60,-30 -150,-6 Q-60,18 90,2Z', PNK) + Q('M60,-4 L-120,-5', 3, '#a83a6a')
def windowed(f, inside): return f + P('M110,-26 Q-60,-38 -170,-20 L-170,22 Q-60,36 110,26Z', '#ffe9d8', 'stroke-dasharray="9 7"') + inside
put('expl.5', title('Two fish with lungs') + g(windowed(bichir(), lungs()), 400, 190, 1.15) + B(380, 300, 'bichir, from Africa', 27) + g(windowed(lungfish(), lungs()), 400, 410, 1.15) + B(400, 560, 'lungfish', 27) + B(70, 120, 'lungs', 27, RED) + Q('M108,128 Q180,150 290,176', 4, RED) + Q('M84,132 Q110,300 290,398', 4, RED))
X2 = lambda t: 60 + (460 - t) / 460 * 470
T5 = (430, [('bichir', 'bichir', 170), (415, [('lungfish', 'lungfish', 290), ('frog', 'frog', 420)])])
def tr5():
    b = ''
    for x0, x, y0, y in ((30, X2(430), 262, 262),): b += L(x0, y0, x, y, 8, '#6b4a2a')
    xa, xb = X2(430), X2(405)
    b += L(xa, 170, xa, 355, 8, '#6b4a2a') + L(xa, 170, 540, 170, 8, '#6b4a2a') + L(xa, 355, xb, 355, 8, '#6b4a2a') + L(xb, 290, xb, 420, 8, '#6b4a2a') + L(xb, 290, 540, 290, 8, '#6b4a2a') + L(xb, 420, 540, 420, 8, '#6b4a2a')
    return b + ''.join(who(n, 605, y, 1.15) + B(672, y + 9, n, 25, a='start') for n, y in (('bichir', 170), ('lungfish', 290), ('frog', 420)))
put('expl.5.0', title('Lungs came long before legs') + tr5() + dot(X2(430), 262, 16, RED) + B(210, 110, 'lungs were here already', 26, RED) + arrow(140, 122, 100, 242) + dot(X2(365), 420, 15, TEAL) + B(330, 474, 'legs with fingers', 26, TEAL) + arrow(216, 462, 168, 434) + L(40, 510, 535, 510, 4) + ''.join(L(X2(t), 502, X2(t), 518, 4) + B(X2(t), 546, s, 24) for t, s in ((430, '430'), (365, '365'), (200, '200'), (0, 'today'))) + B(300, 582, 'million years ago', 24))
def swim(): return el(-66, -12, 72, 20, '#dfe8ee') + el(52, -12, 46, 20, '#dfe8ee') + Q('M110,26 Q20,40 -120,28', 9, '#c98a6a')
put('expl.6', title('Inside a rohu') + g(rohu() + P('M100,-56 Q-60,-70 -165,-28 L-165,42 Q-60,70 100,54Z', '#ffe9d8', 'stroke-dasharray="9 7"') + swim(), 410, 300, 1.35) + B(400, 130, 'swim bladder, a balloon of gas in two parts', 27) + arrow(380, 142, 340, 260) + B(330, 500, 'the gut, where food goes', 27) + arrow(330, 472, 340, 352))
def gut(y): return Q(f'M60,{y} L350,{y}', 40, INK) + Q(f'M60,{y} L350,{y}', 32, '#f0b9a0') + B(205, y + 8, 'food tube', 23)
put('expl.6.0', title('The same pocket, two parts') + R(20, 90, 370, 400, PAP) + R(410, 90, 370, 400, PAP) + P('M180,290 Q170,350 120,370 Q60,400 120,430 Q220,450 300,420 Q340,390 260,370 Q215,350 212,290Z', PNK) + gut(260) + B(210, 407, 'lung', 28) + B(205, 150, 'lungfish, bichir, you', 26)
    + g(P('M175,230 Q170,210 120,210 Q70,200 90,170 Q200,140 310,170 Q330,200 260,210 Q212,210 208,230Z', '#dfe8ee') + gut(260), 390, 80) + B(595, 272, 'swim bladder', 25) + B(595, 150, 'rohu, sardine', 26) + B(205, 535, 'first a pocket below', 25) + B(595, 535, 'first a pocket above', 25))
# arm bones: one blue, two green and orange, small ones yellow, fingers pink
BN = lambda x1, y1, x2, y2, w, c: L(x1, y1, x2, y2, w + 8, INK) + L(x1, y1, x2, y2, w, c)
def wrist(x, y, n=6, dx=14, r=7): return ''.join(circ(x + (k % 3 - 1) * dx, y + k // 3 * 15, r, YEL) for k in range(n))
def human(): return BN(0, 0, 0, 105, 15, BLU) + BN(-12, 130, -14, 215, 10, GRN) + BN(14, 130, 16, 215, 10, ORA) + wrist(0, 240) + ''.join(BN(x * .7, 275, x * 1.2, 330 - abs(x - 4) * .5, 6, PNK) for x in (-40, -18, 2, 22, 42))
def frogleg(): return BN(0, 0, 0, 70, 15, BLU) + BN(-6, 95, -7, 165, 11, GRN) + BN(7, 95, 8, 165, 11, ORA) + wrist(0, 190) + ''.join(BN(x * .5, 225, x * 1.3, 300, 5, PNK) for x in (-36, -12, 12, 36))
def wing(): return BN(0, 0, 0, 80, 14, BLU) + BN(-10, 105, -12, 215, 8, GRN) + BN(12, 105, 14, 215, 11, ORA) + wrist(0, 236, 2, 14) + BN(0, 262, 0, 320, 8, PNK) + BN(-20, 262, -30, 288, 6, PNK) + BN(16, 262, 18, 290, 6, PNK)
def flipper(): return P('M-40,-6 Q-80,160 -50,300 Q-10,372 46,330 Q84,180 44,-6Z', '#9fb0c4') + BN(0, 15, 0, 55, 26, BLU) + BN(-18, 85, -20, 130, 18, GRN) + BN(18, 85, 20, 130, 18, ORA) + wrist(0, 160, 6, 18, 8) + ''.join(BN(x * .6, 198, x * 1.1, 300 - abs(x) * .6, 6, PNK) for x in (-32, -11, 11, 32))
b = title('The same bones in the same order')
for k, (f, n, m) in enumerate(((human, 'your arm', ''), (frogleg, "a frog's", 'front leg'), (wing, "a crow's", 'wing'), (flipper, "a whale's", 'flipper'))):
    x = 105 + k * 196; b += g(f(), x, 95, 1) + B(x, 468, n, 25) + B(x, 496, m, 25)
for k, (c, n) in enumerate(((BLU, 'one bone'), (GRN, 'two'), (ORA, 'bones'), (YEL, 'small bones'), (PNK, 'fingers'))): pass
b += circ(40, 548, 13, BLU) + B(60, 557, 'one bone', 24, a='start') + circ(212, 548, 13, GRN) + circ(240, 548, 13, ORA) + B(260, 557, 'two bones', 24, a='start') + circ(420, 548, 13, YEL) + B(440, 557, 'small bones', 24, a='start') + circ(622, 548, 13, PNK) + B(642, 557, 'fingers', 24, a='start')
put('expl.7', b + B(400, 597, 'not to scale', 23))
def fanfin(): return P('M-26,0 L-130,270 Q0,320 130,270 L26,0Z', '#f4c9a0') + ''.join(Q(f'M{x*.2},10 L{x},278', 4, '#a5522a') for x in range(-110, 120, 27)) + R(-32, -24, 64, 34, '#d8b46a')
def lobefin(): return P('M-44,-20 Q-90,120 -60,220 Q0,290 60,220 Q90,120 44,-20Z', '#b7c98a') + ''.join(Q(f'M{x*.7},225 L{x*1.5},305', 4, '#5b6a3c') for x in range(-70, 80, 20)) + BN(0, 0, 0, 65, 20, BLU) + BN(-16, 92, -24, 145, 14, GRN) + BN(18, 92, 26, 145, 14, ORA) + ''.join(circ(x, y, 9, YEL) for x, y in ((-32, 178), (-8, 184), (16, 184), (38, 176), (-18, 208), (8, 212), (30, 204)))
put('expl.7.0', title('Two kinds of fin') + g(fanfin(), 200, 130) + g(lobefin(), 590, 130) + B(200, 490, 'fan fin of a rohu', 27) + B(200, 522, 'thin rays with skin between', 24) + B(590, 490, 'fleshy fin of a', 27) + B(590, 522, 'lobe-finned fish', 27) + B(590, 556, 'bones and muscles inside', 24) + B(430, 170, 'one', 24) + B(430, 198, 'bone', 24) + arrow(462, 180, 568, 166) + B(430, 282, 'two', 24) + B(430, 310, 'bones', 24) + arrow(466, 290, 556, 256))
def tik(limbs=False):
    c, d = '#8a8a5a', '#6e6e44'
    b = P('M-210,0 Q-300,-46 -350,-20 Q-330,6 -350,40 Q-290,40 -210,24Z', d) + P('M-230,-4 Q-100,-62 90,-52 Q130,-50 150,-34 L150,34 Q60,58 -60,52 Q-170,44 -230,22Z', c)
    b += P('M140,-38 Q200,-58 262,-40 Q322,-14 326,4 Q300,26 220,30 Q170,34 140,32Z', c) + circ(226, -50, 15, c) + A.eye(226, -52, 8) + Q('M322,8 Q270,16 222,12', 4) + Q('M146,-34 Q156,0 146,32', 3)
    b += ''.join(Q(f'M{x},{y} q9,8 18,0', 3, d) for x in range(-190, 110, 32) for y in (-20, 2, 24) if not (x < -150 and y == -20))
    if limbs:
        for x in (70, -110): b += P(f'M{x-18},30 L{x-30},86 L{x-6},96 L{x+24},36Z', c) + ''.join(L(x - 20 + k * 5, 92, x - 40 + k * 12, 118, 7, INK) + L(x - 20 + k * 5, 92, x - 40 + k * 12, 118, 4, c) for k in range(8))
    else:
        b += P('M58,26 L40,82 L74,120 L100,112 L84,80 L104,32Z', c) + ''.join(L(78 + k * 4, 112, 62 + k * 13, 146, 4, d) for k in range(7)) + P('M-96,36 L-130,76 L-84,70 L-62,40Z', d) + ''.join(L(-120 + k * 9, 72, -136 + k * 11, 92, 3, d) for k in range(5))
    return b
def shallow(): return bg(SKY) + f'<rect x="0" y="300" width="800" height="300" fill="{WAT}"/>' + Q('M0,300 L800,300', 4, '#5aa9cf') + P('M0,470 Q300,440 800,480 L800,600 L0,600Z', MUD)
tk = shallow() + g(tik(), 390, 320, 1.05) + B(200, 200, 'scales', 27) + arrow(220, 212, 280, 282) + B(470, 170, 'neck', 27) + arrow(482, 182, 540, 272) + B(660, 180, 'flat head,', 26) + B(660, 210, 'eyes on top', 26) + arrow(650, 220, 634, 252) + B(670, 408, 'elbow and wrist', 25) + B(670, 438, 'inside the fin', 25) + arrow(570, 404, 486, 396) + B(250, 530, 'thin fin rays, no fingers', 26) + arrow(400, 516, 462, 476)
put('expl.8.0', tk + B(400, 60, 'Tiktaalik, 375 million years ago', 32)); put('term.11', shallow() + g(tik(), 400, 320, 1.12)); put('setup.a5.2', tk + B(400, 60, 'Tiktaalik, the real fossil', 32))
def fern(x, y, h): return Q(f'M{x},{y} L{x},{y-h}', 14, '#7a5a3a') + ''.join(Q(f'M{x},{y-h} q{dx},-50 {dx*2},{abs(dx)*.5-10}', 12, '#4f9a4a') for dx in (-55, -32, 0, 32, 55))
put('expl.9', bg(SKY) + ''.join(fern(x, 330, h) for x, h in ((70, 200), (190, 240), (590, 230), (775, 190))) + f'<rect x="0" y="330" width="800" height="70" fill="{MUD}"/>' + P('M0,400 Q300,370 800,430 L800,600 L0,600Z', '#8fcdf0') + g(tik(True), 310, 360, .8) + B(360, 510, 'an early animal with four limbs,', 26) + B(360, 542, 'about 365 million years ago', 26)
    + g(''.join(L(x, 6, x - 3, 20, 3) for x in range(-50, 56, 9)) + Q('M-52,0 L52,0', 22, INK) + Q('M-52,0 L52,0', 16, '#a5522a') + ''.join(L(x, -7, x, 7, 2) for x in range(-44, 50, 12)), 690, 352) + B(684, 306, 'millipede', 25) + title('The bank of a river'))
def pup(x, y, r=0, f=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({f} 1)">' + el(0, 0, 62, 32, '#d9a58c') + circ(56, -4, 25, '#d9a58c') + el(82, -2, 18, 9, '#b98a7a') + Q('M52,-12 q6,-5 12,0', 3) + L(-20, 26, -28, 42, 8, '#d9a58c') + L(20, 26, 28, 42, 8, '#d9a58c') + '</g>'
put('expl.10.0', bg('#6e4a30') + P('M0,0 L800,0 L800,290 Q400,390 0,290Z', FUR) + ''.join(Q(f'M{x},{y} q5,15 0,30', 4, '#5f3a22') for x in range(20, 800, 32) for y in (100, 155, 215, 270)) + el(400, 250, 150, 48, '#e8b8a0') + ''.join(dot(330 + k * 28, 245 + (k % 2) * 16, 5) for k in range(6)) + ''.join(drop(x, y, .8, PAP) for x, y in ((300, 325), (355, 342), (455, 342), (505, 325), (245, 312), (555, 312)))
    + pup(205, 400, -42) + pup(600, 400, 42, -1) + R(140, 22, 520, 50, PAP) + B(400, 57, "the mother's belly, seen close up", 28) + R(20, 98, 330, 46, PAP) + B(185, 130, 'small openings in the skin', 24) + arrow(320, 148, 356, 232) + R(300, 400, 200, 46, PAP) + B(400, 432, 'milk in the fur', 25) + arrow(400, 398, 372, 362) + R(200, 510, 400, 46, PAP) + B(400, 542, 'two babies, drinking', 26))
put('expl.11', title('Milk first, born alive later') + L(30, 330, 330, 330, 9, '#6b4a2a') + L(330, 180, 330, 460, 9, '#6b4a2a') + L(330, 180, 590, 180, 9, '#6b4a2a') + L(330, 460, 590, 460, 9, '#6b4a2a') + dot(330, 330, 14, RED) + circ(95, 330, 22, '#f7f1e3') + B(95, 385, 'eggs', 28) + g(drop(0, 0, 1.3, PAP), 215, 330) + B(215, 400, 'milk', 28) + circ(460, 460, 24, '#bfe6f5') + dot(460, 460, 9, INK) + B(460, 520, 'babies born alive', 27)
    + who('platypus', 660, 180, 1.5) + B(655, 240, 'platypus', 26) + B(460, 155, 'still lays eggs', 26) + who('cow', 650, 445, 1.3) + person(748, 425, '#3fae7a', s=.8) + B(690, 520, 'cow, you', 26) + B(345, 290, 'the family splits, 160 to 220', 24, a='start') + B(345, 320, 'million years ago', 24, a='start') + B(40, 575, 'long ago', 25, a='start') + arrow(170, 567, 620, 567) + B(690, 575, 'today', 25))
b = title('Three genes for egg yolk')
for k, (n, ok) in enumerate((('hen', 3), ('platypus', 1), ('human', 0))):
    y = 130 + k * 140; b += B(30, y + 52, n, 30, a='start') + R(190, y, 580, 84, PAP)
    for j in range(3):
        x = 215 + j * 185; b += R(x, y + 16, 160, 52, BLU if j < ok else '#d5d2c8') + ('' if j < ok else Q(f'M{x+70},{y+12} l18,20 l-20,14 l16,26', 6, PAP) + Q(f'M{x+70},{y+14} l18,18 l-20,14 l16,24', 2))
put('expl.12', b + R(215, 540, 50, 30, BLU) + B(278, 564, 'works', 26, a='start') + R(430, 540, 50, 30, '#d5d2c8') + B(493, 564, 'broken', 26, a='start'))
def prawn(s=1): return g(''.join(Q(f'M{x},10 l-5,18', 3) for x in (-20, -8, 4, 16)) + P('M36,0 Q20,-28 -14,-20 Q-48,-10 -54,24 Q-38,10 -20,12 Q12,16 36,0Z', '#f4a6a0') + Q('M34,-6 q30,-22 46,-6', 3) + dot(24, -8, 4), 0, 0, s)
put('expl.13', bg('#6fb3cf') + f'<rect x="0" y="470" width="800" height="130" fill="#7a5f3c"/>' + g(A.platypus().replace(A.eye(165, -22, 9), Q('M155,-22 q10,8 20,0', 5)), 270, 320, 1.1, 20) + P('M610,470 Q620,400 700,400 Q780,405 790,470Z', '#9a9a94') + g(prawn(1), 628, 452) + ''.join(f'<circle cx="610" cy="440" r="{r}" fill="none" stroke="#ffe27a" stroke-width="5" stroke-dasharray="14 10"/>' for r in (50, 78, 106)) + B(400, 60, 'eyes, ears and nose closed', 30) + B(600, 300, 'weak electric signals', 27) + B(620, 578, 'a prawn moves a muscle', 27) + B(210, 540, 'the bill feels the signals', 27))
def three(hl=True):
    X3 = lambda t: 50 + (330 - t) / 330 * 480
    b = (f'<rect x="{X3(245)-26}" y="270" width="610" height="210" rx="24" fill="#ffe9a8"/>' if hl else '')
    xa, xb = X3(280), X3(245)
    b += L(30, 265, xa, 265, 8, '#6b4a2a') + L(xa, 155, xa, 375, 8, '#6b4a2a') + L(xa, 155, 540, 155, 8, '#6b4a2a') + L(xa, 375, xb, 375, 8, '#6b4a2a') + L(xb, 315, xb, 435, 8, '#6b4a2a') + L(xb, 315, 540, 315, 8, '#6b4a2a') + L(xb, 435, 540, 435, 8, '#6b4a2a') + dot(xa, 265, 12, RED) + dot(xb, 375, 12, RED)
    return b + who('lizard', 620, 150, 1.5) + who('crocodile', 620, 310, 1.5) + who('crow', 620, 425, 1.5)
put('expl.14', title('Who is closest to whom?') + three() + B(655, 210, 'monitor lizard', 25) + B(640, 368, 'mugger crocodile', 25) + B(700, 462, 'crow', 25) + B(355, 365, 'split 240 to 250 million', 24) + B(355, 393, 'years ago', 24) + B(40, 560, 'long ago', 25, a='start') + arrow(170, 552, 600, 552) + B(680, 560, 'today', 25) + B(400, 515, 'The crocodile and the crow are the closest two.', 26))
def archy():
    b = Q('M-60,40 Q-190,50 -320,110', 12, INK) + ''.join(Q(f'M{-90-k*24},{44+k*7.5} l-34,-32', 9, '#4a6a8a') + Q(f'M{-90-k*24},{44+k*7.5} l-20,42', 9, '#4a6a8a') for k in range(10)) + Q('M-60,40 Q-190,50 -320,110', 7, '#e8dcc6')
    b += L(10, 90, -4, 180, 10) + L(50, 90, 54, 180, 10) + ''.join(L(x, 180, x + d, 194, 6) for x in (-4, 54) for d in (-16, 10, 26)) + el(10, 40, 92, 58, '#4a6a8a') + P('M70,20 Q110,-30 128,-64 L172,-46 Q150,10 92,66Z', '#4a6a8a') + P('M118,-66 Q138,-106 186,-92 Q240,-80 262,-62 Q232,-50 190,-48 Q150,-40 118,-66Z', '#7a6a4a') + A.eye(172, -76, 8) + Q('M258,-62 Q220,-62 190,-58', 3) + ''.join(P(f'M{x},-61 l4,9 l5,-9Z', PAP) for x in range(198, 250, 11))
    b += P('M50,16 Q0,-70 -60,-150 Q-104,-150 -150,-120 Q-170,-80 -160,-50 Q-120,0 -30,50Z', '#6f93b5') + ''.join(Q(f'M{-60-k*17},{-134+k*12} L{-30+k*4},{-20+k*8}', 4, '#3a5470') for k in range(6)) + ''.join(Q(f'M{-60+k*8},{-150+k*9} q14,-20 26,-12', 5) for k in range(3))
    return b
put('expl.14.0', g(archy(), 430, 330, 1.05) + title('Archaeopteryx') + B(150, 120, 'wings with feathers', 26) + arrow(170, 132, 280, 205) + B(480, 110, 'claws on the wing', 26) + arrow(440, 122, 400, 160) + B(690, 340, 'teeth', 27) + arrow(690, 312, 672, 276) + B(180, 560, 'a long tail with bones inside', 26) + arrow(150, 530, 160, 460))
put('expl.15', title("The old group 'reptiles'") + f'<rect x="440" y="80" width="330" height="352" rx="30" fill="#e6f0cf" stroke="{TEAL}" stroke-width="5" stroke-dasharray="14 9"/>' + L(30, 290, 110, 290, 8, '#6b4a2a') + L(110, 140, 110, 300, 8, '#6b4a2a') + L(110, 140, 460, 140, 8, '#6b4a2a') + L(110, 300, 270, 300, 8, '#6b4a2a').replace('110', '110')
    + L(270, 225, 270, 440, 8, '#6b4a2a') + L(110, 300, 110, 290, 8, '#6b4a2a') + L(270, 225, 460, 225, 8, '#6b4a2a') + L(270, 440, 330, 440, 8, '#6b4a2a') + L(330, 360, 330, 510, 8, '#6b4a2a') + L(330, 360, 460, 360, 8, '#6b4a2a') + L(330, 510, 460, 510, 8, '#6b4a2a') + ''.join(dot(x, y, 11, RED) for x, y in ((110, 290), (270, 300), (330, 440)))
    + who('lizard', 530, 128, 1.1) + B(600, 149, 'lizard, snake', 24, a='start') + g(A.tortoise(), 530, 222, .19) + B(600, 234, 'turtle', 24, a='start') + who('crocodile', 530, 350, 1.1) + B(605, 369, 'crocodile', 24, a='start') + who('crow', 530, 505, 1.2) + B(600, 519, 'crow, left out', 24, a='start') + B(120, 560, 'dashed line: the old group', 24, TEAL, a='start'))
def batwing(): return P('M20,60 L150,20 L250,90 Q420,20 700,70 Q640,160 660,250 Q560,220 520,330 Q430,270 360,340 Q290,240 200,260 Q90,230 20,160Z', '#c98a5a') + BN(40, 80, 150, 50, 14, BLU) + BN(165, 48, 262, 92, 10, ORA) + BN(160, 62, 220, 92, 5, GRN) + wrist(282, 98, 3, 10, 6) + BN(300, 88, 680, 76, 6, PNK) + BN(300, 100, 640, 240, 6, PNK) + BN(296, 110, 510, 312, 6, PNK) + BN(288, 114, 360, 318, 6, PNK) + BN(286, 82, 300, 48, 6, PNK)
def birdwing(): return ''.join(P(f'M{300+k*26},{96-k*1} Q{350+k*38},{190+k*3} {330+k*46},{300-k*18} Q{300+k*36},{200} {280+k*26},{100}Z', '#5a6a86') for k in range(9)) + ''.join(P(f'M{110+k*24},{104} Q{130+k*24},{190} {110+k*26},{240+k*5} Q{90+k*24},{180} {90+k*24},{104}Z', '#7d8cab') for k in range(8)) + BN(40, 80, 150, 104, 14, BLU) + BN(168, 92, 290, 74, 7, GRN) + BN(168, 110, 290, 92, 11, ORA) + wrist(312, 84, 2, 12, 7) + BN(336, 84, 430, 84, 9, PNK) + BN(326, 66, 352, 46, 6, PNK)
put('expl.16', g(batwing(), 40, 75, .68) + g(birdwing(), 40, 330, .7) + B(660, 150, 'bat', 34) + B(660, 186, 'four very long', 25) + B(660, 214, 'fingers hold up', 25) + B(660, 242, 'the skin', 25) + B(660, 400, 'bird', 34) + B(660, 436, 'short fingers,', 25) + B(660, 464, 'long feathers', 25) + circ(70, 578, 11, PNK) + B(90, 587, 'finger bones', 24, a='start') + title('Two kinds of wing'))
b = title('Born alive, four separate times')
SN = lambda: Q('M-120,30 Q-80,-40 -30,10 T60,0 T130,-20', 44, INK) + Q('M-120,30 Q-80,-40 -30,10 T60,0 T130,-20', 36, '#a9793c') + ''.join(el(x, y, 11, 8, '#5f3a1a') for x, y in ((-92, -6), (-44, 4), (-4, 18), (40, 8), (84, -16))) + A.eye(124, -28, 6)
for k, (f, s, n, kids) in enumerate(((SN, 1, 'viper', 4), (lambda: A.fish('#f2b45a', '#e8743b'), .5, 'guppy', 4), (lambda: A.shark('#8d98ac'), .52, 'shark', 2), (A.cow, .5, 'cow', 1))):
    x, y = 20 + (k % 2) * 390, 85 + k // 2 * 255
    b += R(x, y, 370, 240, PAP) + g(f(), x + 185, y + 75, s) + ''.join(g(f(), x + 185 + (j - (kids - 1) / 2) * (88 if kids > 2 else 130), y + 172, s * (.27 if kids > 2 else .4)) for j in range(kids)) + B(x + 20, y + 228, n, 27, a='start')
put('expl.16.0', b)
def spine(mark=True):
    pts = [(0, 0), (-8, 24), (-12, 48), (-8, 72), (4, 96), (16, 120), (26, 144), (32, 168), (34, 192), (30, 216), (22, 240), (12, 264), (4, 288), (2, 312), (8, 336)]
    b = ''.join(g(R(-17, -10, 34, 20, '#f4efe2', 5) + R(14, -5, 20, 10, '#f4efe2', 4), x, y) for x, y in pts)
    b += P('M-6,350 Q40,350 46,384 Q44,410 32,424 L20,414 Q14,380 -6,366Z', '#f4efe2')
    return b + ''.join(circ(x, y, r, RED if mark else '#f4efe2') for x, y, r in ((27, 434, 10), (20, 450, 8), (10, 462, 7)))
bodyside = P('M250,112 Q250,40 330,44 Q400,50 398,118 Q398,160 372,172 Q380,200 410,230 Q440,300 420,370 Q400,420 440,460 Q470,520 430,560 L250,560 Q262,480 262,420 Q232,330 250,240 Q262,200 290,180 Q286,168 262,160 Q262,148 252,142 Q236,138 236,130Z', '#d9a67c')
ts = bodyside + g(spine(), 350, 150, .84)
put('expl.17', ts + B(560, 220, 'backbone', 30) + arrow(480, 212, 400, 240) + B(630, 440, 'tailbone', 32, RED) + B(665, 478, '3 to 5 small bones,', 25) + B(665, 508, 'joined together', 25) + arrow(555, 444, 392, 528)); put('term.16', ts + B(600, 500, 'tailbone', 34, RED) + arrow(520, 496, 392, 530))
def skin(x, up):
    b = P(f'M{x},330 ' + (f'L{x+120},330 Q{x+170},326 {x+185},290 Q{x+200},326 {x+250},330 L{x+370},330' if up else f'L{x+370},330') + f' L{x+370},540 L{x},540Z', '#e8b894')
    b += (Q(f'M{x+185},470 L{x+185},110', 9) + P(f'M{x+187},446 Q{x+235},404 {x+246},332 L{x+268},332 Q{x+250},424 {x+187},468Z', RED)) if up else (Q(f'M{x+150},470 L{x+205},330 Q{x+260},230 {x+350},200', 9) + P(f'M{x+158},446 Q{x+250},424 {x+300},332 L{x+320},332 Q{x+272},444 {x+152},468Z', '#f0a090'))
    return b
put('expl.17.0', title('One hair, seen very close up') + skin(20, False) + skin(410, True) + B(205, 120, 'warm', 32) + B(500, 120, 'cold', 32) + B(110, 385, 'skin', 26) + B(290, 510, 'muscle, loose', 26) + B(672, 510, 'muscle, pulling', 26) + B(700, 230, 'a bump', 27) + arrow(668, 240, 614, 288) + B(300, 180, 'hair', 27) + B(400, 580, 'not to scale', 24))
put('expl.18', bg(WAT) + g(A.whale().replace(''.join(Q(f'M{x},-100 q{dx},-50 {dx*2},-70', 5, '#ffffffcc') for x, dx in ((60, -14), (60, 14), (60, 0))), ''), 420, 290, 1.2) + g(R(-26, -7, 52, 14, PAP, 7) + R(-12, 2, 14, 26, PAP, 6), 222, 312) + g(R(-26, -7, 52, 14, PAP, 7) + R(-12, 2, 14, 26, PAP, 6), 262, 334) + B(250, 510, 'two small hip bones inside,', 27) + B(250, 542, 'and no back legs', 27) + arrow(240, 480, 240, 368) + B(630, 510, 'flipper', 27) + arrow(576, 500, 462, 442) + title('Why does a whale have hips?'))
def indo(): return Q('M-130,-10 Q-230,0 -270,70', 20, INK) + Q('M-130,-10 Q-230,0 -270,70', 13, '#a9794a') + ''.join(L(x, 40, x + d, 170, 20) + L(x, 40, x + d, 168, 13, '#a9794a') + R(x + d - 10, 164, 20, 14, INK, 3) for x, d in ((-110, -8), (-70, 0), (70, 0), (105, 8))) + el(-10, 0, 140, 62, '#b98a58') + P('M90,-30 Q130,-80 150,-100 L196,-82 Q170,-30 120,26Z', '#b98a58') + P('M140,-110 Q180,-130 220,-104 L276,-78 Q276,-64 250,-62 L180,-66 Q146,-74 140,-110Z', '#b98a58') + el(152, -122, 12, 22, '#a9794a', -20) + A.eye(204, -98, 7) + dot(270, -74, 5)
put('expl.18.0', bg(SKY) + P('M0,300 Q200,250 400,290 T800,270 L800,420 L0,420Z', '#8fc26a') + g(indo(), 400, 300, 1.15) + f'<rect x="0" y="420" width="800" height="180" fill="#6fb3cf" opacity=".82"/>' + Q('M0,420 q40,-14 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', 5) + B(400, 530, 'about as big as a fox, with hooves', 28) + title('Indohyus, in what is now Kashmir'))
def row(s, ref, x, y, step=46, size=34):
    return ''.join((f'<circle cx="{x+k*step}" cy="{y-12}" r="21" fill="#ffe27a" stroke="{RED}" stroke-width="4"/>' if c != ref[k] else '') + B(x + k * step, y, c, size) for k, c in enumerate(s))
Hs, Cs, Ns = 'GATTACAGCTAG', 'GATTGCAGCTCG', 'GCTAACTGCAAC'
dif = lambda a, b: sum(p != q for p, q in zip(a, b))
b = title('Count the letters that are different')
for k, (n, s) in enumerate((('human', Hs), ('cow', Cs), ('hen', Ns))):
    b += B(30, 180 + k * 120, n, 30, a='start') + row(s, Hs, 165, 182 + k * 120) + (B(740, 184 + k * 120, str(dif(s, Hs)), 42, RED) if k else '')
put('expl.19', b + B(400, 520, 'ringed: different from the human letter above', 27) + B(400, 560, '(made-up letters)', 25)); print('hen diff', dif(Ns, Hs), 'cow', dif(Cs, Hs))
S0 = 'ATGCAG'
def col(x, ss): return ''.join(row(s, S0, x, 290 + k * 110, 42, 32) for k, s in enumerate(ss))
put('expl.19.0', title('Copying mistakes pile up') + row(S0, S0, 295, 140, 42, 32) + arrow(330, 165, 210, 235) + arrow(470, 165, 590, 235) + col(80, ('ATGCAG', 'ATTCAG', 'ATTCAC')) + col(510, ('ATGCAG', 'CTGCAG', 'CTGAAG')) + ''.join(arrow(x, 306 + k * 110, x, 346 + k * 110) for x in (185, 615) for k in range(2)) + B(400, 280, 'just apart', 24) + B(400, 390, 'later', 24) + B(400, 495, 'much later', 24) + B(185, 570, 'family 1', 27) + B(615, 570, 'family 2', 27))

# ---------- flashcards, spotted
put('term.2', L(80, 300, 240, 300, 9, '#6b4a2a') + L(240, 160, 240, 440, 9, '#6b4a2a') + L(240, 160, 540, 160, 9, '#6b4a2a') + L(240, 440, 540, 440, 9, '#6b4a2a') + circ(240, 300, 20, RED) + who('crow', 640, 150, 2.4) + who('crocodile', 650, 430, 2) + B(250, 540, 'the ancestor they share', 30) + arrow(120, 506, 224, 326))
put('term.3', tree((430, [('carp', 'carp', 80), (415, [('lungfish', 'lungfish', 170), (350, [('frog', 'frog', 265), (320, [('cow', 'cow', 360), (280, [('lizard', 'lizard', 450), ('crow', 'crow', 535)])])])])]), X, 530))
put('term.15', g(batwing(), 40, 30, .9) + g(birdwing(), 40, 320, .8) + B(730, 200, 'bat', 34) + B(720, 440, 'bird', 34))
def scales(x, y, n, w, h): return ''.join(R(x, y + k * h, w, h + 4, '#f2c14a', 8) for k in range(n))
put('spot.4', bg('#cfe3a8') + P('M280,0 L520,0 L500,110 L300,110Z', '#a5522a') + scales(350, 100, 9, 100, 34) + ''.join(g(scales(-26, 0, 6, 52, 30) + P('M-22,182 L22,182 L0,232Z', '#8a7a5a'), 400, 395, 1, r) for r in (-62, 0, 62)) + g(scales(-22, 0, 2, 44, 28) + P('M-18,56 L18,56 L0,90Z', '#8a7a5a'), 440, 390, .8, -140) + B(600, 200, 'hard scales', 30) + arrow(520, 200, 460, 214))
put('spot.6', bg('#e8cf9c') + g(rohu(), 400, 210, 1.1) + g(el(-66, 0, 72, 24, '#e6eef3') + el(52, 0, 46, 24, '#e6eef3') + Q('M-110,-8 q40,-10 80,-6', 5, PAP), 400, 430, 2) + B(400, 545, 'swim bladder', 32))
put('spot.3', out.get('x', '') or bg('#f6d8a8') + ''.join(R(0, 90 + k * 34, 800, 34, ('#c9b08a', '#b89c74')[k % 2], 0) for k in range(4)) + f'<rect x="0" y="226" width="800" height="374" fill="#7fb0a0"/>' + Q('M0,226 L800,226', 5) + ''.join(g(rohu('#a9a07a', '#8a6a4a'), 90 + (k % 6) * 125 + (k // 6) * 50, 300 + (k // 6) * 150, .3, -52) for k in range(12)) + circ(700, 52, 30, '#f2803a'))
put('spot.0', bg('#d9c29a') + P('M70,210 L730,210 L660,540 L140,540Z', '#4a7ab5') + P('M95,270 L705,270 L655,520 L145,520Z', WAT) + g(murrel(), 370, 450, .62) + g(murrel(), 480, 350, .55, -28) + el(400, 210, 332, 26, '#3a6294') + B(400, 120, 'a tub at a fish market', 32))
put('spot.7', bg('#2a3358') + ''.join(Q(f'M{(k*97)%800},{(k*53)%330} l-8,34', 4, '#8fa6cf') for k in range(40)) + el(400, 480, 360, 100, '#4a6a9a') + g(A.frog(), 330, 385, .9) + f'<ellipse class="o" cx="462" cy="410" rx="58" ry="48" fill="#dff0c0"/>' + ''.join(circ(590 + (k % 4) * 30, 470 + k // 4 * 28, 16, '#dfe8f4') + dot(590 + (k % 4) * 30, 470 + k // 4 * 28, 5) for k in range(8)) + B(630, 400, 'eggs in jelly', 28, '#fff6e0'))

# ---------- people and hands
def hand(x, y, rot, sl='#f28c28', s=1): return g(Q('M0,300 L0,96', 62, INK) + Q('M0,300 L0,96', 54, SKN) + R(-42, 190, 84, 150, sl, 12) + el(0, 62, 40, 46, SKN) + Q('M-8,30 L-10,-52', 30, INK) + Q('M-8,30 L-10,-52', 22, SKN) + el(-6, 50, 26, 26, SKN).replace('class="o"', '') + Q('M14,24 q20,6 20,30', 4) + Q('M4,34 q20,4 22,26', 4) + P('M-38,60 Q-62,30 -44,18 Q-28,24 -22,50Z', SKN), x, y, s, rot)
def pencil(x, y, rot=0, s=1, c=YEL): return g(poly([(0, 0), (-12, -34), (12, -34)], '#f4dcb0') + poly([(0, 0), (-5, -14), (5, -14)], INK) + R(-12, -150, 24, 116, c, 2) + R(-12, -170, 24, 22, '#e8a0a8', 4), x, y, s, rot)
def holdpencil(x, y, s=1): return g(pencil(0, 0, 35) + Q('M250,-20 L112,-62', 62, INK) + Q('M250,-20 L112,-62', 54, SKN) + el(88, -74, 42, 34, SKN, 20) + Q('M70,-100 q-22,4 -26,26', 20, INK) + Q('M70,-100 q-22,4 -26,26', 13, SKN), x, y, s)
def card(x, y, w, h, f=PAP): return R(x, y, w, h, f, 14)
def q(x, y, s=70): return B(x, y, '?', s, RED)
def beans(pts, c='#8a2f2a'): return ''.join(el(x, y, 14, 9, c, (k * 47) % 90) for k, (x, y) in enumerate(pts))
pile = lambda n, x, y, r=5: [(x + (k % r) * 31, y + (k // r) * 24) for k in range(n)]
WOOD = bg('#e3bd86')
put('setup.g1.0', WOOD + ''.join(card(300 + k * 4, 110 - k * 4, 200, 130) for k in range(4)) + B(412, 160, 'claim', 30) + B(412, 192, 'side up', 30) + el(400, 365, 150, 78, '#c9ced8') + el(400, 356, 120, 56, '#aeb5c2') + beans([(318 + (k % 6) * 32, 332 + k // 6 * 22) for k in range(18)]) + B(400, 475, 'bowl, 40 beans', 27) + beans(pile(20, 50, 330)) + B(112, 475, 'player 1', 27) + B(112, 505, '20 beans', 27) + beans(pile(20, 622, 330)) + B(686, 475, 'player 2', 27) + B(686, 505, '20 beans', 27))
put('setup.g1.1', WOOD + card(210, 60, 380, 170) + B(400, 130, 'Bats are close relatives of', 26) + B(400, 166, 'birds, because both fly.', 26) + B(400, 285, 'True or false?', 32) + ''.join(R(40 + k * 250, 330, 220, 190, PAP) + beans([(150 + k * 250 + (j - k / 2) * 46, 390) for j in range(k + 1)]) + B(150 + k * 250, 450, t, 27) + B(150 + k * 250, 482, u, 27) for k, (t, u) in enumerate((("I'm", 'guessing'), ("I'm", 'fairly sure'), ("I'm", 'very sure')))))
put('setup.g1.2', WOOD + ''.join(g(card(-95, -62, 190, 124, '#dff1e6') + ''.join(L(-70, y, 70 - (y > 10) * 40, y, 5, '#8aa89a') for y in (-28, -4, 20)), x, y, 1, r) for x, y, r in ((130, 430, -8), (350, 440, 4), (560, 430, -5))) + person(330, 230, '#4aa3df', s=1.5) + P('M420,90 Q420,50 470,50 L700,50 Q750,50 750,90 L750,190 Q750,230 700,230 L480,230 L400,260 L424,200Z', PAP) + B(585, 125, 'This one', 30) + B(585, 165, 'surprised me', 30) + B(585, 205, 'because …', 30))
put('setup.g2.0', WOOD + card(40, 90, 240, 330) + B(160, 130, 'front', 25, TEAL) + who('crow', 158, 240, 1.9) + B(160, 375, 'House crow', 30) + card(330, 60, 440, 480) + B(550, 100, 'back', 25, TEAL) + ''.join(B(360, 148 + k * 50, s, 25, a='start') for k, s in enumerate(('backbone', 'bony skeleton', 'fleshy fins with bones', 'four limbs', 'amnion', 'reptile and bird line', 'crocodiles and dinosaurs', 'birds'))) + ''.join(L(740, 142 + k * 50, 740, 172 + k * 50, 5, RED) + poly([(740, 184 + k * 50), (732, 168 + k * 50), (748, 168 + k * 50)], RED) for k in range(7)) + B(165, 480, 'Read from the top:', 26) + B(165, 512, 'oldest step first', 26))
def acard(x, y, f, s, n): return card(x, y, 220, 250) + g(f(), x + 110, y + 105, s) + B(x + 110, y + 220, n, 26)
put('setup.g2.1', WOOD + acard(40, 60, A.dolphin, .34, 'Dolphin') + acard(290, 60, lambda: A.shark('#6b7d8c', spots=True), .33, 'Whale shark') + acard(540, 60, A.fruit_bat, .36, 'Fruit bat') + hand(200, 470, 0) + hand(600, 470, 0, '#4aa3df') + B(400, 370, 'on three, point to two', 29))
put('setup.g2.2', WOOD + acard(40, 170, A.crocodile, .3, 'Crocodile') + acard(290, 170, A.gecko, .32, 'House gecko') + acard(540, 170, A.crow, .48, 'House crow') + q(400, 130, 90) + B(400, 500, 'Which two are the closest relatives?', 31))
def tum(x, y, w=130, h=200, lev=.82, c=WAT): t, bt = w / 2, w * .4; yy = y + h * (1 - lev); return P(f'M{x-t},{y} L{x+t},{y} L{x+bt},{y+h} L{x-bt},{y+h}Z', '#eef7fa') + P(f'M{x-t+(t-bt)*(1-lev)},{yy} L{x+t-(t-bt)*(1-lev)},{yy} L{x+bt},{y+h} L{x-bt},{y+h}Z', c)
SL = ('COLD', 'ROOM', 'BOILED')
slip = lambda x, y, s: R(x - 72, y, 144, 46, PAP) + B(x, y + 33, s, 26)
put('setup.e1.1', WOOD + ''.join(tum(150 + k * 250, 200) + slip(150 + k * 250, 420, s) + q(150 + k * 250, 165) for k, s in enumerate(SL)) + B(400, 540, 'most bubbles? fewest bubbles?', 32))
put('setup.e1.2', bg('#f4e3c0') + R(90, 30, 620, 350, '#cdeaf5') + L(400, 30, 400, 380, 10) + sun(210, 120, 40) + R(40, 440, 720, 40, '#b98a58') + ''.join(tum(190 + k * 210, 215) + slip(190 + k * 210, 418, s) for k, s in enumerate(SL)) + dashed([(90, 251), (710, 251)], RED, 5) + B(400, 540, 'the same height in all three', 30))
put('setup.e1.3', bg('#fff6e0') + tum(170, 130, 190, 280) + B(170, 460, 'look at the inside', 26) + P('M300,270 Q345,225 390,270 Q345,315 300,270Z', PAP) + circ(345, 270, 18, '#6b4a2a') + dot(345, 270, 8) + clock(590, 170, 90, 1 / 3) + B(590, 300, 'after 20, 40 and 60 minutes', 25) + R(420, 340, 350, 200, PAP) + ''.join(L(420, 340 + k * 50, 770, 340 + k * 50, 3) for k in range(1, 4)) + ''.join(L(x, 340, x, 540, 3) for x in (540, 617, 694)) + ''.join(B(578 + k * 77, 375, t, 24) for k, t in enumerate(('20', '40', '60'))) + ''.join(B(480, 425 + k * 50, s, 23) for k, s in enumerate(SL)))
put('setup.e1.4', pond(300) + sun(660, 120, 50) + g(rohu(), 370, 420, .8) + q(600, 420, 100) + B(300, 100, 'a shallow pond in May', 32) + B(300, 145, 'the water is warm', 28))
def plate(x, y, s=1, in_=''): return g(el(0, 0, 150, 52, '#c9ced8') + el(0, -3, 124, 38, '#e3e7ed') + in_, x, y, s)
WP = el(0, 0, 92, 26, '#8fcdf0'); CL = P('M-76,-6 L40,-26 L82,6 L-34,24Z', '#f4a6b8') + L(-52, 2, 60, -10, 3)
def steel(x, y, straw=True): return P(f'M{x-45},{y} L{x+45},{y} L{x+38},{y+120} L{x-38},{y+120}Z', '#c9ced8') + el(x, y, 45, 12, '#8d96a5') + (Q(f'M{x+5},{y+4} L{x+40},{y-90}', 14, INK) + Q(f'M{x+5},{y+2} L{x+40},{y-90}', 8, '#e8743b') if straw else '')
spoon = lambda x, y: L(x + 20, y, x + 130, y - 8, 10, '#8d96a5') + el(x, y, 30, 18, '#c9ced8')
put('setup.e2.0', WOOD + R(40, 90, 440, 300, '#8fc2a0') + plate(260, 240, 1.15) + B(260, 340, 'plate on a towel', 27) + g(CL, 600, 130, 1) + B(600, 190, 'clean cloth', 27) + steel(570, 300) + steel(700, 300, False) + B(635, 460, 'two tumblers, a straw', 27) + spoon(130, 470) + B(190, 530, 'tablespoon', 27))
put('setup.e2.1', WOOD + plate(150, 300, .76, WP) + plate(400, 300, .76, CL) + steel(650, 230) + B(150, 400, 'plate', 29) + B(400, 400, 'wet cloth', 29) + B(650, 400, 'straw', 29) + ''.join(q(x, 170) for x in (150, 400)) + q(600, 170) + B(400, 510, 'Which gives you the most in 20 seconds?', 31))
b = bg('#fff6e0') + title('Tablespoons of water')
cols = [30, 190, 300, 410, 590, 770]
b += R(30, 100, 740, 380, PAP, 4) + ''.join(L(x, 100, x, 480, 4) for x in cols[1:-1]) + ''.join(L(30, y, 770, y, 4) for y in (190, 287, 384))
b += ''.join(B((cols[k] + cols[k + 1]) / 2, 140 + 32 * j, w, 25) for k, ws in ((1, ('left,', 'try 1')), (2, ('left,', 'try 2')), (3, ('average', 'left')), (4, ('average', 'drunk'))) for j, w in enumerate(ws)) + ''.join(B(110, 248 + k * 97, s, 28) for k, s in enumerate(('plate', 'cloth', 'straw')))
put('setup.e2.5', b + B(400, 530, 'average left = try 1 + try 2, then halve it', 27) + B(400, 568, 'average drunk = 4 − average left', 27))
AN, FT = ('rohu', 'lungfish', 'frog', 'crocodile', 'pigeon', 'platypus', 'cow'), (('back-', 'bone'), ('lungs', ''), ('four', 'limbs'), ('amnion', ''), ('fur and', 'milk'), ('born', 'alive'))
def table(extra=0, last=False):
    w = 88 if last else 104; x0 = 158; n = 6 + last; h = 58
    b = R(14, 24, 144 + n * w, 80 + 7 * h, PAP, 2) + ''.join(L(x0 + k * w, 24, x0 + k * w, 104 + 7 * h, 3) for k in range(n)) + ''.join(L(14, 104 + k * h, 158 + n * w, 104 + k * h, 3) for k in range(7))
    b += ''.join(B(x0 + k * w + w / 2, 58 + (0 if f[1] else 14), f[0], 23) + B(x0 + k * w + w / 2, 86, f[1], 23) for k, f in enumerate(FT)) + ''.join(B(86, 142 + k * h, a, 24) for k, a in enumerate(AN))
    return b + (B(x0 + 6 * w + w / 2, 58, 'how', 23) + B(x0 + 6 * w + w / 2, 86, 'many?', 23) if last else '')
put('setup.a1.0', bg('#e3bd86') + table() + B(400, 560, 'Nothing is ticked yet.', 28))
put('setup.a1.1', bg('#e3bd86') + table() + Q('M192,132 l14,16 l30,-34', 8, TEAL) + f'<g transform="translate(240 150) scale(1 -1)">{holdpencil(0, 0)}</g>' + B(400, 560, 'A rohu has a backbone: one tick.', 28))
put('setup.a1.2', bg('#e3bd86') + table(last=True) + f'<rect x="160" y="106" width="524" height="400" fill="#f4e3c0" opacity=".9"/>' + q(430, 350, 150) + B(430, 430, 'your ticks', 28) + B(400, 560, 'What shape do all the ticks make?', 28))
put('setup.a1.3', bg('#e3bd86') + g(table(), 0, -14) + R(14, 496, 768, 62, '#ffe9a8', 2) + ''.join(L(158 + k * 104, 496, 158 + k * 104, 558, 3) for k in range(6)) + B(86, 536, 'me', 28) + holdpencil(210, 540, .7))
ARM = lambda: Q('M-360,0 L160,0', 128, INK) + Q('M-360,0 L160,0', 120, SKN) + P('M150,-60 Q230,-76 290,-50 L380,-54 Q398,-36 380,-26 L300,-20 L398,-16 Q414,2 396,12 L300,12 L388,24 Q398,42 380,48 L290,44 L340,62 Q344,80 322,80 Q220,84 150,60Z', SKN) + P('M180,-62 Q220,-120 262,-112 Q276,-96 250,-82 L232,-58Z', SKN)
put('setup.a2.0', bg('#fff6e0') + g(ARM(), 390, 330) + g(P('M-46,-26 L10,-44 L52,-22 L48,30 L-6,48 L-48,24Z', '#cdeaf5') + L(-46, -26, -4, -8, 3) + L(-4, -8, 52, -22, 3) + L(-4, -8, -6, 48, 3), 270, 310) + clock(640, 90, 66, 1 / 3) + B(480, 100, '20 seconds', 28) + B(270, 230, 'ice cube', 28) + B(330, 470, 'the inside of your forearm', 28))
put('setup.a2.1', bg('#fff6e0') + P('M250,600 L262,420 Q232,330 236,230 Q150,250 140,400 L96,390 Q100,190 250,160 L340,150 L460,150 L550,160 Q700,190 704,390 L660,400 Q650,250 564,230 Q568,330 538,420 L550,600Z', '#4aa3df') + R(355, 90, 90, 75, SKN, 10) + circ(400, 70, 62, INK) + ''.join(Q(f'M{x},385 L{x-sg*6},520', 54, INK) + Q(f'M{x},385 L{x-sg*6},520', 46, SKN) + el(x - sg * 6, 540, 28, 34, SKN) + R(x - 33, 350, 66, 44, '#4aa3df', 6) for x, sg in ((118, -1), (682, 1))) + dashed([(400, 165), (400, 530)], PAP, 9) + circ(400, 545, 24, PAP) + B(400, 556, '?', 32, RED) + B(322, 440, 'down to', 27, PAP) + B(322, 472, 'the end', 27, PAP) + Q('M322,486 Q326,530 368,542', 5, PAP))
put('setup.a2.2', bg('#fff6e0') + P('M320,600 L330,400 Q280,350 290,270 Q300,210 330,210 L322,90 Q324,64 344,64 Q364,66 366,90 L372,200 L376,62 Q380,36 400,36 Q420,38 422,62 L424,200 L436,80 Q440,56 460,58 Q478,62 478,86 L470,220 Q520,250 500,330 Q490,380 470,400 L484,600Z', SKN) + Q('M484,250 Q530,190 500,170 Q460,170 420,232', 34, INK) + Q('M484,250 Q530,190 500,170 Q460,170 420,232', 26, SKN) + Q('M306,300 Q300,240 400,246', 40, INK) + Q('M306,300 Q300,240 400,246', 32, SKN)
    + B(610, 180, 'little finger', 28, a='start') + arrow(604, 172, 524, 184) + B(40, 260, 'thumb', 28, a='start') + arrow(130, 252, 284, 268) + B(560, 470, 'look here, in the', 25, a='start') + B(560, 502, 'middle of the wrist', 25, a='start') + arrow(552, 470, 412, 450))
put('setup.a2.3', bg('#fff6e0') + el(238, 320, 36, 58, SKN) + el(562, 320, 36, 58, SKN) + el(400, 310, 160, 195, SKN) + P('M240,290 Q230,90 400,95 Q570,90 560,290 Q530,180 400,185 Q270,180 240,290Z', INK) + A.eye(335, 300, 16) + A.eye(465, 300, 16) + Q('M390,350 q10,12 20,0', 5) + Q('M345,410 q55,34 110,0', 6) + ''.join(Q(f'M{400+sg*(210+k*26)},{280-k*12} q{sg*22},{40+k*12} 0,{80+k*24}', 7, TEAL) for sg in (-1, 1) for k in range(2)) + B(400, 570, 'only the ears move', 30))
R5 = (('human', 'GATCCATGACTAGGA'), ('cow', 'GATCCATGACCGGGA'), ('hen', 'GATCCAATCTTAGGA'), ('frog', 'GAGATGTGATTAGGA'), ('carp', 'CCTCCGTGATTAATC'))
put('setup.a3.0', bg('#e3bd86') + R(14, 90, 772, 400, PAP, 4) + ''.join(B(26, 148 + k * 78, n, 25, a='start') + ''.join(R(122 + j * 43, 110 + k * 78, 43, 52, PAP, 0).replace('class="o"', f'stroke="#8fb9a0" stroke-width="3"') + B(143 + j * 43, 148 + k * 78, c, 29) for j, c in enumerate(s)) for k, (n, s) in enumerate(R5)) + B(400, 550, 'one letter in each square', 30))
print([dif(s, R5[0][1]) for _, s in R5])
put('setup.a3.1', bg('#e3bd86') + R(30, 130, 740, 290, PAP, 4) + ''.join(B(60, 218 + r * 120, n, 30, a='start') + ''.join(R(190 + j * 88, 170 + r * 120, 88, 76, PAP, 0) + B(234 + j * 88, 222 + r * 120, c, 42) for j, c in enumerate(s)) for r, (n, s) in enumerate((('human', 'ACGTAC'), ('animal', 'ACGAAC')))) + arrow(234, 236, 234, 292) + arrow(498, 236, 498, 292) + circ(498, 328, 38, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="7"') + B(234, 460, 'the same', 27) + B(498, 460, 'different: ring it', 27) + title('An example with other letters') + pencil(540, 320, 38, .9))
put('setup.a3.2', bg('#e3bd86') + ''.join(g(R(-85, -32, 170, 64, PAP) + B(0, 11, n, 31), x, y, 1, r) for n, x, y, r in (('frog', 150, 130, -8), ('human', 410, 190, 6), ('carp', 640, 120, 10), ('cow', 190, 290, 9), ('hen', 600, 300, -7))) + ''.join(L(x, y, x + 170, y + d, 14, INK) + L(x, y, x + 170, y + d, 8, '#a9794a') for x, y, d in ((90, 430, 10), (300, 400, 46), (510, 440, -16), (230, 500, 8), (480, 510, 4))) + B(400, 575, 'Who sits next to whom?', 30))
def tank(x, w, fish, stone): return R(x, 120, w, 320, '#eef7fa', 6) + f'<rect x="{x+4}" y="160" width="{w-8}" height="276" fill="{WAT}"/>' + L(x, 160, x + w, 160, 4) + fish + (R(x + w - 80, 412, 50, 24, '#8d96a5', 8) + ''.join(circ(x + w - 55 + (k % 2) * 14, 395 - k * 36, 8, PAP) for k in range(7)) if stone else '')
def betta(): return P('M-60,0 Q-170,-90 -190,-10 Q-170,80 -60,20Z', '#3a56b5') + P('M-40,-24 Q-30,-110 60,-70 L60,-24Z', '#3a56b5') + P('M-40,24 Q-50,120 50,90 L60,24Z', '#3a56b5') + el(20, 0, 92, 34, '#4a6ad0') + A.eye(88, -8, 8) + Q('M112,4 q-12,8 -20,4', 3)
def goldf(): return g(A.fish('#f28c28', '#f2a516'), 0, 0, .5)
put('setup.a4.0', WOOD + tank(40, 330, g(betta(), 220, 300, .78), False) + tank(430, 330, g(goldf(), 566, 300, .82), True) + B(205, 490, 'fighting fish', 29) + B(595, 490, 'goldfish', 29) + B(400, 555, 'Who will come up to the surface more often?', 29))
put('setup.a4.1', WOOD + R(60, 90, 430, 420, PAP) + L(275, 90, 275, 510, 4) + L(60, 170, 490, 170, 4) + B(167, 142, 'fish 1', 31) + B(382, 142, 'fish 2', 31) + clock(640, 220, 100, 5 / 60) + B(640, 365, '5 minutes', 29) + B(640, 397, 'for each fish', 27) + pencil(150, 400, 40) + B(275, 560, 'one mark for each trip to the surface', 27))
put('setup.a4.2', WOOD + tank(130, 540, g(goldf(), 340, 310, 1.2), True) + q(530, 250, 100) + B(560, 90, 'bubbles', 29) + arrow(575, 100, 612, 170) + B(400, 520, 'What are they for?', 32))
def three_cards(mid): return bg('#e3bd86') + card(20, 110, 235, 380) + card(545, 110, 235, 380) + mid + g(lungfish('#8f9a6a'), 137, 200, .33) + B(137, 300, 'fish', 32) + B(137, 350, '380 million', 26) + B(137, 380, 'years ago', 26) + g(tik(True), 660, 200, .31) + B(662, 300, 'animal with legs', 26) + B(662, 350, '365 million', 26) + B(662, 380, 'years ago', 26)
def fishcard(): return g(P('M-235,0 L-310,-60 L-290,0 L-310,60Z', '#6e7a5a') + P('M-240,-8 Q-60,-70 120,-50 Q210,-40 262,2 Q210,44 120,50 Q-60,64 -240,10Z', '#8f9a6a') + P('M90,40 Q50,90 80,112 Q120,90 122,46Z', '#6e7a5a') + P('M-90,46 Q-130,90 -100,104 Q-60,84 -56,48Z', '#6e7a5a') + P('M-140,-38 L-170,-90 L-80,-50Z', '#6e7a5a') + Q('M130,-46 Q152,0 130,46', 4) + A.eye(206, -12, 9) + Q('M258,6 Q230,18 206,14', 4), 137, 200, .34)
def tc(mid): return three_cards(mid).replace(g(lungfish('#8f9a6a'), 137, 200, .33), fishcard())
put('setup.a5.0', tc(f'<rect x="283" y="110" width="235" height="380" rx="14" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="14 10"/>' + q(400, 340, 120)))
put('setup.a5.1', bg('#e3bd86') + card(60, 50, 430, 500) + B(275, 100, 'the animal in between', 29) + R(90, 130, 370, 190, '#fff6e0', 4) + B(275, 235, 'draw her here', 27, '#8a8a7a') + B(275, 365, 'years ago: ……', 27) + B(275, 410, 'sort of place: ……', 27) + B(640, 110, 'choose:', 31) + ''.join(B(640, 165 + k * 50, s, 28) for k, s in enumerate(('skin', 'gills', 'lungs', 'fins or legs', 'neck', 'head', 'eyes'))) + pencil(390, 540, 42, .6))
FL = (500, 420, 375, 365, 320, 225, 150, 68, 66, 48, .3)
sx = lambda t: 740 - t * 1.38
put('setup.p1.0', bg('#f4e3c0') + Q('M50,230 L740,230', 8, RED) + dot(50, 230, 11) + dot(740, 230, 11) + R(640, 120, 150, 54, PAP) + B(715, 157, 'TODAY', 30) + L(740, 176, 740, 218, 4) + B(60, 190, '500 cm', 28) + R(50, 300, 690, 46, YEL, 4) + ''.join(L(50 + k * 13.8, 300, 50 + k * 13.8, 318 if k % 10 else 332, 3) for k in range(51)) + B(400, 400, 'measuring tape, starting at TODAY', 28) + arrow(660, 440, 200, 440) + B(400, 485, 'further back in time', 28) + B(400, 560, '1 centimetre = 1 million years', 32))
flag = lambda x, y, w, h, f=PAP: R(x - w / 2, y, w, h, f, 4) + R(x - 9, y - 26, 18, 46, '#b98a58', 3)
put('setup.p1.1', bg('#f4e3c0') + Q('M0,120 L800,120', 8, RED) + ''.join(flag(140 + k * 260, 122, 220, 330) + f + B(140 + k * 260, 320, a, 25) + B(140 + k * 260, 352, c, 25) + B(140 + k * 260, 410, str(t), 34, RED) + B(140 + k * 260, 438, 'million years', 23) for k, (f, a, c, t) in enumerate(((g(windowed(lungfish(), lungs()), 140, 230, .32), 'bony fish', 'with lungs', 420), (g(A.mouse(), 400, 225, .36), 'first', 'mammals', 225), (g(archy(), 665, 220, .32), 'Archaeopteryx,', 'an early bird', 150)))) + B(400, 530, 'and eight more flags', 29))
put('setup.p1.2', bg('#f4e3c0') + Q('M50,200 L740,200', 8, RED) + (lambda F: ''.join(L(sx(t), 200, sx(t), y, 3) for t, y, c, s in F) + ''.join(R(sx(t) - (33 if t > 1 else 44), y, 66 if t > 1 else 88, 46, c) + B(sx(t), y + 33, s, 24) for t, y, c, s in F))(((500, 230, PAP, '500'), (420, 230, PAP, '420'), (375, 290, PAP, '375'), (365, 350, PAP, '365'), (320, 230, PAP, '320'), (225, 230, PAP, '225'), (150, 230, PAP, '150'), (68, 230, PAP, '68'), (66, 290, PAP, '66'), (48, 350, PAP, '48'), (.3, 410, PAP, '3 mm'))) + B(740, 160, 'TODAY', 27).replace('text-anchor="middle"', 'text-anchor="middle"') + person(110, 470, '#3fae7a', s=1.1) + arrow(180, 480, 560, 480) + B(440, 560, 'walk towards TODAY and tell the story', 27))
salt = lambda x, y, rot=0, s=1: g(R(-85, -55, 170, 110, '#4aa3df', 8) + R(-60, -30, 120, 56, PAP, 6) + B(0, 10, 'salt 200 g', 22), x, y, s, rot)
def sticks(x, y, s=1): return g(''.join(L(0, 0, -110 + k * 20, 200, 6, '#8a5a2a') for k in range(12)) + R(-20, -14, 40, 42, '#d8d2c0', 5), x, y, s)
put('setup.c1.0', bg('#fff6e0') + R(0, 500, 800, 100, '#d9b27c', 0) + sticks(330, 300) + salt(430, 150, -14) + arrow(330, 220, 330, 272) + B(560, 330, 'tape round', 28, a='start') + B(560, 362, 'this end', 28, a='start') + arrow(550, 340, 362, 312) + B(560, 440, 'twelve sticks', 28, a='start') + arrow(552, 432, 444, 440) + B(400, 560, 'What will the sticks do?', 31))
def vstrip(x, y, w, h, n): return P(f'M{x},{y} L{x+w},{y} L{x+w},{y+h} L{x},{y+h}Z', '#d8a868') + P(f'M{x},{y} L{x+w},{y} L{x+w-14},{y-34} L{x+14},{y-34}Z', '#c08f50') + B(x + w / 2, y + h + 38, n, 27)
put('setup.c1.1', bg('#fff6e0') + vstrip(40, 260, 200, 62, 'upper bone') + vstrip(300, 260, 200, 62, 'lower part') + vstrip(560, 260, 200, 62, 'hand') + R(232, 250, 76, 78, '#f4efd8', 4) + R(492, 250, 76, 78, '#f4efd8', 4) + B(270, 150, 'tape: can bend', 27) + arrow(270, 162, 270, 240) + B(530, 150, 'tape: can bend', 27) + arrow(530, 162, 530, 240) + B(400, 480, 'each piece is folded along the middle', 29) + B(400, 520, 'into a V, so it does not bend by itself', 29))
put('setup.c1.2', bg('#fff6e0') + R(0, 460, 800, 140, '#d9b27c', 0) + g(R(0, -66, 260, 66, '#4aa3df', 8) + B(130, -24, '200 grams', 28), 190, 458, 1, -20) + q(450, 448, 72) + R(600, 280, 50, 182, YEL, 3) + ''.join(L(600, 460 - k * 17.6, 616 if k % 5 else 632, 460 - k * 17.6, 3) for k in range(11)) + B(672, 382, '5 cm', 30, a='start') + dashed([(420, 372), (660, 372)], RED, 5) + B(190, 530, 'back edge on the table', 27) + B(560, 530, 'your fin goes here', 27) + arrow(500, 504, 466, 462) + B(400, 120, 'front edge up for 10 seconds', 32))
put('setup.c1.3', bg('#fff6e0') + sticks(200, 150, 1.1) + g(Q('M0,0 L70,90', 54, INK) + Q('M0,0 L70,90', 46, '#d8a868') + Q('M70,90 L10,190', 50, INK) + Q('M70,90 L10,190', 42, '#c08f50') + Q('M10,200 L110,212', 40, INK) + Q('M10,200 L110,212', 32, '#d8a868') + circ(70, 90, 12, PAP) + circ(12, 196, 12, PAP), 540, 150) + B(200, 430, 'fan fin', 30) + B(590, 430, 'fin with joints', 30) + B(400, 510, 'Which one for steering in deep water?', 28) + B(400, 550, 'Which one for pushing yourself up?', 28))

# ---------- the things needed
def things(items):
    n = len(items); c = 3 if n > 4 else 2; r = (n + c - 1) // c; b = bg('#efd9a8'); cw = 800 / c; rh = 600 / r
    for k, (d, t) in enumerate(items):
        x, y = cw * (k % c) + cw / 2, rh * (k // c) + rh / 2 - 20; b += g(d, x, y, 1 if r < 3 else .78) + B(x, y + (110 if r < 3 else 84), t, 26 if r < 3 else 24)
    return b
sheet = R(-60, -75, 120, 150, PAP, 3); rul = R(-130, -22, 260, 44, YEL, 4) + ''.join(L(-120 + k * 20, -22, -120 + k * 20, -6 if k % 5 else 4, 3) for k in range(13)); pen = pencil(0, 85); cpen = pencil(0, 85, c=RED); note = R(-60, -75, 120, 150, BLU, 8) + R(-42, -55, 90, 110, PAP, 4) + ''.join(L(-30, y, 36, y, 3) for y in (-30, -5, 20))
ice = P('M-46,-26 L10,-44 L52,-22 L48,30 L-6,48 L-48,24Z', '#cdeaf5') + L(-46, -26, -4, -8, 3) + L(-4, -8, 52, -22, 3) + L(-4, -8, -6, 48, 3)
bot = lambda x: R(x - 28, -40, 56, 120, WAT, 12) + R(x - 12, -66, 24, 28, '#eef7fa', 4) + R(x - 16, -80, 32, 20, RED, 4)
put('flow.a1', things(((sheet, 'paper'), (rul, 'ruler'), (pen, 'pencil'), (cpen, 'colour pencil')))); put('flow.a2', things(((ice, 'ice cube'), (note, 'notebook'), (pen, 'pencil'))[:3]))
put('flow.e1', things(((''.join(tum(x, -50, 64, 110, 0.02, '#eef7fa') for x in (-80, 0, 80)), 'three glasses'), (bot(-40) + bot(40), 'two bottles of water'), (R(-70, -30, 140, 80, '#c9ced8', 8) + R(-78, -48, 156, 22, '#aeb5c2', 8) + circ(0, -56, 9, INK), 'pot with a lid'), (''.join(g(R(-62, -18, 124, 36, PAP, 3) + B(0, 9, s, 24), 0, -46 + k * 46) for k, s in enumerate(SL)), 'three slips'), (R(-50, -90, 100, 170, '#eef1f5', 8) + L(-50, -30, 50, -30, 4) + L(34, -70, 34, -46, 6) + L(34, -14, 34, 20, 6), 'fridge'), (clock(0, 0, 66, 1 / 3), 'clock'), (g(CL, 0, 0, 1), 'dry cloth'), (note, 'notebook'), (pen, 'pencil'))))
put('flow.p1', things(((circ(0, 0, 62, RED) + ''.join(Q(f'M-50,{y} Q0,{y+30} 50,{y}', 4) for y in (-30, -8, 14)) + Q('M50,36 q50,10 70,44', 7, RED), 'string, over 5 metres'), (R(-60, -60, 120, 120, YEL, 20) + R(50, 30, 90, 24, PAP, 2) + ''.join(L(64 + k * 14, 30, 64 + k * 14, 42, 3) for k in range(5)), 'measuring tape'), (sheet, 'paper for 11 flags'), (''.join(g(pencil(0, 75, c=c), x, 0) for x, c in ((-45, RED), (0, TEAL), (45, BLU))), 'colour pencils'), (''.join(R(-116 + k * 21, -45, 15, 90, '#b98a58', 3) + L(-116 + k * 21, -4, -101 + k * 21, -4, 4) for k in range(11)), '11 clothes pegs'))))
put('flow.c1', things((((''.join(L(-44 + k * 8, -80, -44 + k * 8, 80, 5, '#8a5a2a') for k in range(12))), '12 broom sticks'), (P('M-90,-50 L90,-50 L90,50 L-90,50Z', '#d8a868') + L(-30, -50, -30, 50, 3) + L(30, -50, 30, 50, 3), 'cardboard'), (el(-34, 0, 44, 32, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="10"') + circ(70, 0, 44, YEL) + circ(70, 0, 20, '#efd9a8'), 'rubber bands, tape'), (L(-50, 60, 40, -80, 14, '#8d96a5') + L(50, 60, -40, -80, 14, '#8d96a5') + circ(-56, 72, 24, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="10"') + circ(56, 72, 24, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="10"'), 'scissors'), (salt(0, 0), '200 gram packet'), (rul.replace('-130', '-115').replace('260', '230'), 'ruler'))))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out))

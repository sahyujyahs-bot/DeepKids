"""Pictures for sci.plants.photosynthesis.L5. Run: python3 rw_photosynthesis_l5.py <out folder>"""
import math, os, sys
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow, curve
from l45_h4 import rect, path, dashed, thin, sun, stars
from l5_two_strands import big, TEAL
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CREAM, GREEN, DK, PALE, RED, BLUE, YEL = '#fff6e0', '#6fb24a', '#3f8a35', '#dff0c8', '#d9483b', '#4a7fd6', '#ffd84d'
BROWN, SOIL, STEEL, IOD, BB, WHITE, AMAR = '#c98a3a', '#8b6239', '#c5cdd6', '#8a4b1c', '#23284f', '#fffdf5', '#a8283f'
def put(k, body, bg=CREAM): open(f'{OUT}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def t(x, y, s, size=25, col=INK, a='middle'):
    return ''.join(big(x, y + k * size * 1.2, l, size, col, a) for k, l in enumerate(s.split('|')))
def ar(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 11 + w * 1.4
    p = [(x2, y2)] + [(x2 - h * math.cos(a + s), y2 - h * math.sin(a + s)) for s in (.5, -.5)]
    bx, by = x2 - h * .8 * math.cos(a), y2 - h * .8 * math.sin(a)
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def lf(x, y, L=90, w=50, rot=0, f=GREEN, cut=False, mid=None):  # a leaf lying along x, tip on the right
    b = f'<path class="o" d="M{-L/2},0 C{-L/4},{-w*.7} {L/4},{-w*.6} {L/2},0 C{L/4},{w*.6} {-L/4},{w*.7} {-L/2},0Z" fill="{f}"/>'
    if mid: b += f'<path d="M{-L*.36},0 C{-L/5},{-w*.38} {L/6},{-w*.34} {L*.32},0 C{L/6},{w*.34} {-L/5},{w*.38} {-L*.36},0Z" fill="{mid}"/>'
    b += thin(-L / 2 - 16, 0, L * .3, 0, INK, 3)
    if cut:  # the tip is cut off straight
        top = [(round(-L / 2 + L * u / 20), -w * .46 * math.sin(math.pi * u / 20) ** .8) for u in range(17)]
        b = poly([(x_, round(y_, 1)) for x_, y_ in top] + [(x_, round(-y_, 1)) for x_, y_ in top[::-1]], f) + thin(-L / 2 - 16, 0, L * .3, 0, INK, 3)
    return g(b, x, y, 1, rot)
def plant(x, y, s=1, leaf=GREEN, pot='#c8703f', n=7):
    b = path('M0,0 L0,-150', w=8, col=DK)
    for k, (yy, r) in enumerate([(-45, -20), (-60, 200), (-85, -35), (-100, 215), (-125, -50), (-135, 232), (-160, -90)][:n]):
        a = math.radians(r); b += lf(50 * math.cos(a), yy + 50 * math.sin(a), 76, 42, r, leaf)
    return g(b + poly([(-48, 0), (48, 0), (36, 78), (-36, 78)], pot) + rect(-54, -10, 108, 22, pot, 4), x, y, s)
def glass(x, y, f, w=90, h=130, lvl=.7, st='#eef6fb'):
    q = h * (1 - lvl); e = 10
    return poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - e, y + h), (x - w / 2 + e, y + h)], st) + (poly([(x - w / 2 + e * q / h, y + q), (x + w / 2 - e * q / h, y + q), (x + w / 2 - e, y + h), (x - w / 2 + e, y + h)], f) if f else '')
def bowl(x, y, w, h, f): return f'<path class="o" d="M{x-w/2},{y} L{x+w/2},{y} Q{x+w*.42},{y+h} {x},{y+h} Q{x-w*.42},{y+h} {x-w/2},{y}Z" fill="{f}"/>'
def bottle(f, cap): return rect(-20, -52, 40, 18, cap, 4) + rect(-28, -34, 56, 88, f, 10) + rect(-20, -8, 40, 34, '#fff', 3)
def plate(x, y, r): return circ(x, y, r, '#fff') + circ(x, y, r * .74, '#f4f1ea')
def banana(f, spots=False):
    b = '<path class="o" d="M-62,-26 Q-20,52 58,10 L64,-2 L54,-4 Q0,16 -50,-34Z" fill="%s"/>' % f
    return b + (''.join(dot(x, y, 4, '#6b431d') for x, y in ((-30, 4), (-8, 18), (14, 16), (34, 12), (-18, 6))) if spots else '')
def sheet(w=70, h=90, f='#fff'): return rect(-w / 2, -h / 2, w, h, f, 3)
def torch(): return rect(-60, -16, 70, 32, '#555c70', 6) + poly([(10, -16), (40, -28), (40, 28), (10, 16)], '#7b6bd6')
def eye(x, y, s=1): return g('<path class="o" d="M-40,0 Q0,-34 40,0 Q0,34 -40,0Z" fill="#fff"/>' + circ(0, 0, 14, '#6b431d') + dot(0, 0, 6), x, y, s)
def spoon(): return thin(-44, 34, 14, -12, INK, 14) + thin(-44, 34, 14, -12, STEEL, 8) + el(26, -22, 26, 17, STEEL, -38)
def pencil(f=YEL): return g(rect(-50, -9, 84, 18, f, 2) + poly([(34, -9), (58, 0), (34, 9)], '#f2d6a8') + poly([(50, -3), (58, 0), (50, 3)], INK), 0, 0, 1, -35)
def kettle(): return path('M-34,-22 Q0,-66 34,-22', w=9, col=INK) + el(0, 12, 46, 36, STEEL) + poly([(38, 0), (66, -22), (70, -14), (44, 20)], STEEL)
def squares(w=90, n=6): return rect(-w / 2, -w / 2, w, w, '#fff', 2) + ''.join(thin(-w / 2, -w / 2 + k * w / n, w / 2, -w / 2 + k * w / n, '#7fb4dd', 2) + thin(-w / 2 + k * w / n, -w / 2, -w / 2 + k * w / n, w / 2, '#7fb4dd', 2) for k in range(1, n))
IC = dict(
    plant=lambda: plant(0, 0, .42), spirit=lambda: bottle('#dfeffa', '#4a5268'), iodine=lambda: bottle(IOD, '#3d6fb4'),
    tumbler=lambda: glass(0, -50, None, 74, 100, st=STEEL), bowl=lambda: bowl(0, -28, 124, 62, STEEL), tongs=lambda: thin(-38, 40, 26, -40, INK, 9) + thin(-16, 46, 34, -36, INK, 9) + dot(32, -42, 9),
    kettle=kettle, plate=lambda: plate(0, 0, 54), cup=lambda: path('M26,-16 q30,0 26,22 q-4,16 -30,14', w=6) + bowl(0, -28, 72, 58, '#fff'), rice=lambda: el(0, -18, 48, 24, '#fff') + bowl(0, -16, 108, 52, STEEL),
    scissors=lambda: thin(-26, -46, 16, 18, INK, 8) + thin(26, -46, -16, 18, INK, 8) + circ(-22, 34, 17, '#e88') + circ(22, 34, 17, '#e88'),
    box=lambda: rect(-48, -16, 96, 56, STEEL, 6) + rect(-54, -32, 108, 18, '#9fb0c0', 5), notebook=lambda: sheet(76, 92) + ''.join(thin(-26, y, 26, y, '#9fb4c8', 3) for y in (-24, -4, 16)) + g(pencil(), 30, 22, .7),
    vleaf=lambda: lf(8, 0, 110, 74, -20, WHITE, mid=GREEN), rleaf=lambda: lf(8, 0, 110, 70, -20, AMAR), rleaf4=lambda: ''.join(lf(x, y, 66, 40, -20, AMAR) for x, y in ((-28, -24), (38, -24), (-28, 24), (38, 24))),
    crayon=lambda: pencil(GREEN), pencil=pencil, paper=lambda: sheet(84, 100), slips=lambda: ''.join(g(rect(-34, -13, 68, 26, '#fff', 3), 0, y, 1, r) for y, r in ((-30, -6), (0, 4), (30, -3))),
    meal=lambda: plate(0, 0, 56) + el(-14, 4, 26, 18, '#fff') + circ(24, -14, 14, '#e8a13b') + circ(18, 20, 12, GREEN), bananas=lambda: g(banana('#7cb24a'), 0, -36, .8) + g(banana(YEL), 0, 2, .8) + g(banana('#e8b93a', True), 0, 40, .8),
    knife=lambda: rect(-58, -8, 44, 18, '#6b431d', 5) + path('M-14,-8 L60,-8 Q50,12 -14,10Z', STEEL), palak=lambda: ''.join(lf(x, y, 74, 46, r, DK) for x, y, r in ((-26, 16, -130), (0, -10, -90), (28, 16, -50), (-36, -16, -120), (38, -16, -60), (0, 12, -90))),
    torch=torch, glasses=lambda: glass(-28, -44, None, 50, 88) + glass(30, -44, None, 50, 88), spoon=spoon, cloth=lambda: path('M-44,-30 L44,-38 L50,34 Q20,26 0,38 Q-24,28 -48,36Z', '#fff'), colour=lambda: bottle('#58b05c', '#fff'),
    squares=squares, ruler=lambda: g(rect(-60, -14, 120, 28, '#f2dc9a', 2) + ''.join(thin(-50 + k * 20, -14, -50 + k * 20, -2, INK, 3) for k in range(6)), 0, 0, 1, -20), colours=lambda: ''.join(g(pencil(c), 0, y, .9) for c, y in ((RED, -26), (BLUE, 2), (GREEN, 30))),
    leaves=lambda: ''.join(lf(x, y, 64, 38, r, GREEN) for x, y, r in ((-30, -26, -20), (36, -26, 10), (-30, 8, 15), (36, 8, -20), (-26, 40, -5), (40, 40, 10))), papers=lambda: g(sheet(), -12, -6) + g(sheet(), 12, 8), black=lambda: sheet(80, 96, INK),
    clips=lambda: ''.join(g(path('M-8,16 L-8,-16 Q0,-28 8,-16 L8,20 Q2,30 -2,20 L-2,-8', w=5), x, 0, 1.2, r) for x, r in ((-26, -12), (4, 8), (34, -6))), stick=lambda: thin(0, -56, 0, 56, INK, 15) + thin(0, -56, 0, 56, '#d9a869', 9), dough=lambda: el(0, 8, 50, 34, '#ecd3a0'),
    tape=lambda: circ(0, 0, 42, '#cfe3ef') + circ(0, 0, 22, '#f0e0c0'), picks=lambda: ''.join(thin(-44 + k * 8, -36, -44 + k * 8, 36, '#c08a4a', 4) for k in range(12)), phone=lambda: rect(-28, -50, 56, 100, '#333a50', 8) + rect(-22, -40, 44, 74, '#bfe0f5', 2))
def need(key, *items):
    c = 5 if len(items) > 12 else 4 if len(items) > 6 else 2 if len(items) == 4 else 3; rw = math.ceil(len(items) / c); cw, ch = 760 / c, 570 / rw; b = rect(14, 12, 772, 576, '#f3e3bd', 20)
    for k, (i, l) in enumerate(items):
        x, y = 20 + cw * (k % c + .5), 14 + ch * (k // c + .5)
        b += g(IC[i](), x, y - 22 + (16 if i == 'plant' else 0), min(1, ch / 170) * (1.25 if rw < 3 else 1)) + t(x, y + (52 if rw > 2 else 78), l, 23)
    put('flow.' + key, b)
need('e1', ('plant', 'plant in a pot'), ('spirit', 'surgical|spirit'), ('iodine', 'iodine'), ('tumbler', 'small steel|tumbler'), ('bowl', 'big bowl'), ('tongs', 'tongs'), ('kettle', 'hot water'), ('plate', 'white plate'), ('cup', 'small cup'), ('scissors', 'scissors'), ('box', 'box with lid'), ('rice', 'cooked rice'), ('notebook', 'notebook|and pencil'))
need('e2', ('vleaf', 'green and|white leaf'), ('rleaf', 'red leaf'), ('spirit', 'surgical|spirit'), ('iodine', 'iodine'), ('tumbler', 'small steel|tumbler'), ('bowl', 'big bowl'), ('tongs', 'tongs'), ('kettle', 'hot water'), ('plate', 'white plate'), ('cup', 'small cup'), ('paper', 'paper'), ('pencil', 'pencil'), ('crayon', 'green|crayon'))
need('a1', ('meal', 'your meal'), ('paper', 'a big sheet|of paper'), ('slips', 'paper slips'), ('pencil', 'pencil'))
need('a2', ('bananas', 'raw, just ripe,|very ripe'), ('iodine', 'iodine'), ('plate', 'white plate'), ('knife', 'knife'), ('cup', 'small cup'), ('notebook', 'notebook'))
need('a3', ('palak', '6 palak leaves'), ('spirit', 'surgical|spirit'), ('torch', 'violet torch'), ('glasses', '2 clear|glasses'), ('spoon', 'spoon'), ('bowl', 'steel bowl'), ('cloth', 'cotton cloth'), ('colour', 'green colour|and water'))
need('a4', ('rleaf4', '4 red leaves'), ('cup', 'white cup'), ('tongs', 'tongs'), ('kettle', 'just-boiled|water'), ('plate', 'white plate'))
need('a5', ('plant', 'plant in a pot'), ('squares', '1 centimetre|squares'), ('pencil', 'pencil'), ('ruler', 'ruler'))
need('a6', ('paper', 'plain paper'), ('ruler', 'ruler'), ('pencil', 'pencil'), ('colours', 'colour pencils'))
need('p1', ('leaves', '6 soft leaves'), ('papers', '2 sheets of|thick paper'), ('spoon', 'steel spoon'), ('black', 'black paper'), ('clips', 'paper clips'))
need('c1', ('stick', 'stick, 30 cm'), ('dough', 'lump of dough'), ('paper', 'paper'), ('scissors', 'scissors'), ('tape', 'sticky tape'), ('picks', '12 toothpicks'), ('phone', 'phone camera'))

# ---- cards
def mol(x, y, r=34, f=GREEN, e=False): return circ(x, y, r, f) + (dot(x, y, 9, BLUE) if e else '')
b = t(400, 50, 'White light is all these colours mixed', 28) + lf(400, 400, 420, 240, 0, GREEN)
for x, c, n in ((200, BLUE, 'blue'), (330, RED, 'red')): b += ar(x, 130, x + 60, 350, c, 12) + t(x, 115, n, 27, c)
b += ar(470, 130, 420, 320, DK, 12) + t(475, 115, 'green', 27, DK) + ar(440, 322, 630, 150, DK, 12) + eye(700, 130, 1.2) + t(685, 245, 'much of the green|comes back to us', 24) + t(400, 560, 'most of the blue and the red stays in the leaf', 26)
put('expl.0', b)
b = t(400, 50, 'How much of each colour a leaf takes in', 28) + thin(110, 480, 720, 480, INK, 4)
for x, h, c, n in ((210, 320, BLUE, 'blue'), (410, 245, DK, 'green'), (610, 305, RED, 'red')):
    b += rect(x - 60, 130, 120, 350, '#fff', 4) + rect(x - 60, 480 - h, 120, h, c, 4) + t(x, 520, n, 27, c)
put('expl.0.0', b + t(400, 105, 'whole box = all the light of that colour', 24) + t(400, 568, 'coloured part = what the leaf takes in', 24))
def chloro(x, y, rx, ry): return el(x, y, rx, ry, '#cfe8b4') + el(x, y, rx - 14, ry - 14, '#eaf6dc')
def stack(x, y, n=6, w=54): return ''.join(el(x, y + k * 19, w, 10, GREEN) for k in range(n))
put('expl.1.0', t(400, 50, 'One chloroplast, cut open', 28) + chloro(400, 300, 300, 180) + stack(250, 250) + stack(400, 220, 8) + stack(550, 250) + t(400, 560, 'chlorophyll sits in these thin green skins', 26) + ar(270, 530, 255, 365, INK, 4) + t(620, 110, 'watery part', 25) + ar(600, 120, 480, 190, INK, 4))
b = t(400, 50, 'One chlorophyll molecule', 28)
N = [(300 + 62 * dx, 240 + 62 * dy) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
ring = [(300 + 145 * math.cos(k * math.pi / 8), 240 + 145 * math.sin(k * math.pi / 8)) for k in range(16)]
b += line(ring + ring[:1], 5) + ''.join(line([n, (300, 240)], 4) for n in N) + ''.join(line([ring[(i * 4 + o) % 16], N[j]], 4) for i, j in ((2, 0), (3, 1), (0, 2), (1, 3)) for o in (1, 3))
b += ''.join(circ(x, y, 11, '#7a7f8c') for x, y in ring) + ''.join(circ(x, y, 17, BLUE) for x, y in N) + circ(300, 240, 26, YEL) + t(300, 249, 'Mg', 24)
tail = [(ring[3][0], ring[3][1])] + [(385 + k * 32, 410 + (k % 2) * 24) for k in range(10)]
b += line(tail, 5) + ''.join(circ(x, y, 10, '#7a7f8c') for x, y in tail[1:]) + t(540, 490, 'long tail', 25) + circ(510, 130, 20, YEL) + t(545, 139, 'magnesium, just 1', 24, a='start') + circ(510, 190, 15, BLUE) + t(545, 199, 'nitrogen, 4', 24, a='start') + circ(510, 250, 11, '#7a7f8c') + t(545, 259, 'mostly carbon', 24, a='start')
put('expl.1.1', b + t(400, 565, 'simple drawing: most of the 137 atoms are left out', 24))
def level(x, hi): return thin(x - 110, 420, x + 110, 420, INK, 5) + thin(x - 110, 250, x + 110, 250, INK, 5) + dot(x, 250 if hi else 420, 17, BLUE)
b = t(400, 50, 'A chlorophyll molecule catches a photon', 28)
for x, h, n in ((210, 0, 'before'), (590, 1, 'just after')): b += el(x, 335, 165, 150, PALE) + level(x, h) + t(x, 535, n, 27)
b += f'<polyline points="{" ".join(f"{40+k*5},{130+k*3.2+10*math.sin(k*.9):.0f}" for k in range(34))}" fill="none" stroke="#e0a000" stroke-width="6"/>' + t(150, 110, 'photon', 26) + ar(590, 400, 590, 278, '#e0a000', 7) + t(400, 428, 'low|energy', 23) + t(400, 245, 'high|energy', 23)
put('expl.2', b + dot(300, 580, 11, BLUE) + t(322, 588, 'electron', 25, a='start'))
b = t(400, 50, 'Energy is passed along the team', 28) + sun(70, 110, 34)
P_ = [(190, 200), (270, 260), (350, 210), (430, 270), (400, 360)]
for k in range(22):
    a = k * 2.4; r = 60 + 46 * math.sqrt(k); x, y = 400 + r * 1.15 * math.cos(a), 330 + r * .72 * math.sin(a)
    if all((x - p) ** 2 + (y - q) ** 2 > 60 ** 2 for p, q in P_) and 110 < y < 490 and 60 < x < 740: b += circ(x, y, 25, '#a9d08a')
b += ''.join(mol(x, y, 27) for x, y in P_[:4]) + el(400, 385, 64, 42, '#2f6b2a') + t(400, 394, 'pair', 24, '#fff')
b += ar(110, 130, 168, 180, '#e0a000', 6) + ''.join(ar(x1 + (x2 - x1) * .28, y1 + (y2 - y1) * .28, x1 + (x2 - x1) * .8, y1 + (y2 - y1) * .8, '#e0a000', 7) for (x1, y1), (x2, y2) in zip(P_, P_[1:]))
put('expl.2.0', b + t(400, 545, 'green circle = one chlorophyll', 24) + t(400, 580, 'dark pair in the middle = reaction centre', 24))
b = t(400, 50, 'At the reaction centre', 28) + el(400, 260, 110, 74, '#2f6b2a') + t(400, 252, 'chlorophyll|pair', 25, '#fff')
b += ar(505, 220, 690, 160, BLUE, 7) + dot(600, 168, 14, BLUE) + t(640, 110, 'electron leaves,|used to make sugar', 24)
b += rect(50, 410, 170, 80, '#bfe3f5', 14) + t(135, 459, 'water', 27) + ar(205, 405, 305, 305, BLUE, 7) + dot(230, 340, 14, BLUE) + t(130, 300, 'new electron', 24) + ar(225, 455, 540, 455, '#58a', 7) + circ(580, 455, 26, '#f08a7a') + circ(618, 455, 26, '#f08a7a') + t(600, 520, 'oxygen, left over', 25)
put('expl.2.1', b)
def glow(x, y): return glass(x, y, '#3c8a3a', 190, 230, .8) + poly([(x - 84, y + 105), (x + 84, y + 85), (x + 84, y + 165), (x - 84, y + 145)], '#c02a2a')
jar = g(torch(), 130, 285, 1.7) + poly([(200, 262), (316, 262), (316, 308), (200, 308)], '#7b5cff') + glow(410, 160)
put('expl.3', t(400, 60, 'Violet light goes in, red light comes out', 28, '#fff') + jar + t(130, 380, 'violet torch', 26, '#fff') + t(410, 440, 'chlorophyll in spirit', 26, '#fff') + ''.join(ar(520, y, 620, y2, '#ff6b5a', 7) for y, y2 in ((250, 200), (285, 285), (320, 370))) + t(700, 280, 'dull red|light', 26, '#fff'), INK)
b = t(400, 48, 'Who does what in a chloroplast', 28) + rect(30, 90, 300, 400, '#d5ecbf', 18) + rect(470, 90, 300, 400, '#e6f3fb', 18) + t(180, 130, 'green skins', 26) + t(620, 130, 'watery part', 26)
b += stack(180, 260, 6, 90) + sun(80, 190, 20) + ar(110, 205, 150, 245, '#e0a000', 6) + t(180, 435, 'chlorophyll|catches light', 25)
b += ar(335, 230, 465, 230, '#e0a000', 8) + rect(372, 165, 56, 44, YEL, 8) + t(400, 265, 'full|carrier', 23) + ar(465, 380, 335, 380, INK, 6) + rect(372, 325, 56, 40, '#fff', 8) + t(400, 412, 'empty|carrier', 23)
b += el(620, 285, 78, 50, '#c9a5e0') + t(620, 294, 'enzymes', 25) + t(540, 190, 'carbon|dioxide', 24) + ar(555, 225, 580, 245, INK, 5) + ar(640, 338, 640, 385, INK, 5) + poly([(640 + 26 * math.cos(k * math.pi / 3), 415 + 26 * math.sin(k * math.pi / 3)) for k in range(6)], '#f5a04a') + t(640, 475, 'sugar', 25)
put('expl.4.0', b + t(400, 550, 'the yellow carriers bring the energy', 26))
def hexa(x, y, r=22, f='#f5a04a'): return poly([(round(x + r * math.cos(k * math.pi / 3)), round(y + r * math.sin(k * math.pi / 3))) for k in range(6)], f)
b = t(400, 48, 'Why not keep it all as sugar?', 28) + rect(60, 150, 290, 290, '#d8eefa', 60) + rect(500, 185, 220, 220, '#e9f6dc', 30)
b += ''.join(hexa(110 + (k % 5) * 47 + (k * 29) % 17, 205 + (k // 5) * 58 + (k * 37) % 23, 12) for k in range(20)) + ''.join(ar(x1, y1, x2, y2, BLUE, 7) for x1, y1, x2, y2 in ((15, 230, 75, 245), (15, 370, 75, 355), (205, 95, 205, 165), (395, 295, 340, 295)))
b += ''.join(el(x, y, 27, 18, '#fffaf0', r) for x, y, r in ((565, 250, 10), (640, 240, -20), (600, 310, 30), (665, 320, 0), (565, 360, -10))) + t(205, 490, 'sugar dissolves: water|comes in, the cell swells', 24) + t(610, 490, 'starch stays as grains:|no extra water comes in', 24) + t(420, 130, 'water', 24, BLUE) + t(610, 165, 'cell', 24)
put('expl.6', b)
b = t(400, 50, 'From glucose to starch', 28) + ''.join(hexa(x, y, 26) for x, y in ((80, 170), (160, 230), (70, 290), (170, 340), (90, 410))) + t(125, 490, 'single|glucose', 26) + ar(220, 290, 290, 290)
ch = [(330 + k * 46, 290 + 62 * math.sin(k * .8)) for k in range(10)]
put('expl.6.0', b + line(ch, 6) + ''.join(hexa(x, y, 24) for x, y in ch) + t(540, 430, 'a small piece of starch:|many glucose joined in a chain', 26))
b = t(400, 50, 'Iodine inside the coil', 28)
b += f'<polyline points="{" ".join(f"{70+k*3.3:.0f},{230+72*math.sin(k*.21):.0f}" for k in range(190))}" fill="none" stroke="#e8a95a" stroke-width="13" stroke-linejoin="round"/>' + ''.join(circ(105 + k * 42, 230, 15, BB) for k in range(14)) + t(400, 365, 'starch coil with iodine in a row: blue-black', 26)
b += ''.join(circ(x, y, 15, '#b8641e') for x, y in ((180, 430), (270, 480), (350, 425), (450, 475), (540, 430), (630, 480)))
put('expl.7.0', b + t(400, 555, 'loose iodine, no coil: brown', 26))
b = t(400, 50, 'Sugar goes to the white cells', 28)
for c in range(6):
    for r_ in range(3):
        x, y = 40 + c * 120, 110 + r_ * 125; gr = c < 3; b += rect(x, y, 114, 118, PALE if gr else WHITE, 14)
        if gr: b += ''.join(el(x + 30 + (k % 2) * 52, y + 30 + k * 19, 14, 8, GREEN, 20 * k) for k in range(4))
b += ''.join(ar(350, 170 + r_ * 125, 480 + 90 * (r_ % 2), 170 + r_ * 125, '#e0782a', 9) for r_ in range(3))
put('expl.8.0', b + t(215, 530, 'green cells|make sugar', 26) + t(590, 530, 'white cells|use it', 26) + t(405, 575, 'arrow = sugar', 24, '#b85a14'))
def moon(x, y, c=RED, s=1, pot=True):
    b = ''.join(el(0, -215, 62 - k * 20, 56, c) for k in range(3)) + poly([(-30, 0), (-34, -160), (34, -160), (30, 0)], DK) + thin(0, -158, 0, 0, INK, 3) + thin(-36, -162, 36, -162, INK, 7)
    return g(b + poly([(-80, 0), (80, 0), (60, 110), (-60, 110)], '#c8703f') + rect(-88, -14, 176, 28, '#c8703f', 4), x, y, s)
put('expl.10', t(400, 50, 'A moon cactus is two cacti joined together', 28) + moon(330, 430, s=1.15) + ar(330, 400, 330, 270, '#ffb04a', 9) + t(440, 190, 'red ball: no chlorophyll', 25, a='start') + t(440, 252, 'the two were joined here', 25, a='start') + thin(434, 246, 378, 246, INK, 3) + t(440, 340, 'green cactus: makes|food for both', 25, a='start') + t(290, 340, 'sugar goes up', 25, '#b85a14', 'end'))
b = t(400, 50, 'Dodder on a green plant', 28) + tuple(['']) [0] + thin(400, 90, 400, 560, INK, 62) + thin(400, 90, 400, 560, GREEN, 54) + lf(520, 150, 190, 100, -20) + lf(270, 470, 190, 100, 200)
for k in range(4):
    y = 200 + k * 75; b += f'<path d="M350,{y+28} Q400,{y+40} 450,{y-6}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M350,{y+28} Q400,{y+40} 450,{y-6}" fill="none" stroke="#f2c230" stroke-width="15" stroke-linecap="round"/>' + poly([(392, y + 30), (412, y + 28), (400, y + 56)], '#f2c230')
put('expl.10.0', b + t(190, 225, 'yellow dodder|threads', 26) + ar(265, 245, 340, 232, INK, 4) + t(640, 380, 'tiny suckers take|water and sugar', 26) + ar(530, 385, 418, 398, INK, 4) + t(650, 530, "green plant's|stem", 26) + ar(570, 535, 438, 535, INK, 4))
OR = '#e0782a'
b = f'<rect y="390" width="800" height="210" fill="{SOIL}"/>' + thin(400, 110, 400, 400, INK, 20) + thin(400, 110, 400, 400, DK, 13) + lf(270, 250, 220, 110, 165) + thin(400, 190, 540, 190, DK, 11) + circ(590, 200, 42, '#f0a030') + ''.join(el(400 + 26 * math.cos(a), 92 + 26 * math.sin(a), 18, 13, '#f08aa8', math.degrees(a)) for a in [k * 1.256 for k in range(5)]) + circ(400, 92, 12, YEL)
b += el(400, 470, 60, 88, '#d8b07a') + thin(350, 430, 250, 500, '#d8b07a', 9) + thin(450, 430, 560, 500, '#d8b07a', 9) + ar(300, 292, 386, 262, OR, 8) + ar(430, 290, 430, 400, OR, 8) + ar(432, 232, 432, 130, OR, 8) + ar(450, 215, 535, 215, OR, 8)
put('expl.11', b + t(170, 170, 'leaf makes sugar', 26) + t(600, 275, 'fruit', 26) + t(500, 95, 'flower', 26) + t(590, 440, 'root, in the dark', 26, '#fff') + t(620, 350, 'orange arrow = sucrose|moving in the phloem', 24, '#b85a14'), '#e4f3fb')
b = f'<rect width="400" height="600" fill="#d6eefa"/><rect x="400" width="400" height="600" fill="#1f2a55"/>' + sun(62, 62, 26) + circ(730, 80, 30, '#f5efd0') + dot(716, 74, 26, '#1f2a55') + lf(200, 300, 230, 130, 0) + lf(600, 300, 230, 130, 0, '#4e8a3c')
b += t(215, 60, 'in the light', 28) + t(580, 60, 'at night', 28, '#fff') + ar(100, 178, 160, 255, INK, 8) + t(110, 160, 'carbon dioxide', 25) + ar(245, 345, 310, 440, RED, 8) + t(300, 475, 'oxygen', 25, RED) + ar(490, 160, 560, 255, '#ff9a8a', 8) + t(500, 140, 'oxygen', 25, '#ff9a8a') + ar(645, 345, 710, 440, '#fff', 8) + t(670, 475, 'carbon dioxide', 25, '#fff')
put('expl.12', b + t(200, 540, 'both go on, but|photosynthesis is faster', 24) + t(600, 540, 'only respiration|goes on', 24, '#fff'))
def axes(x0=110, x1=740, y0=470, y1=110): return ar(x0, y0, x0, y1 - 10, INK, 5) + ar(x0, y0, x1 + 15, y0, INK, 5)
b = t(400, 50, 'Starch in a leaf, sunrise to sunrise', 28) + '<rect x="110" y="110" width="300" height="360" fill="#fff0b0"/><rect x="410" y="110" width="300" height="360" fill="#c4cbe6"/>' + axes() + f'<polyline points="110,455 200,385 300,270 410,160 710,452" fill="none" stroke="{DK}" stroke-width="9" stroke-linejoin="round"/>'
put('expl.13.0', b + t(140, 510, 'sunrise', 25) + t(410, 510, 'sunset', 25) + t(700, 510, 'sunrise', 25) + t(210, 150, 'day', 27) + t(620, 150, 'night', 27) + g(t(0, 0, 'starch in the leaf', 25), 75, 290, 1, -90) + t(400, 565, 'up through the day, steadily down at night', 25))
b = t(400, 48, 'A normal night, and one that came early', 28) + '<rect x="110" y="100" width="210" height="370" fill="#fff0b0"/><rect x="320" y="100" width="390" height="370" fill="#c4cbe6"/>' + axes() + thin(450, 110, 450, 330, '#8a93bd', 3) + f'<polyline points="110,345 320,240 450,175 710,452" fill="none" stroke="{DK}" stroke-width="8"/>' + f'<polyline points="320,240 710,452" fill="none" stroke="{OR}" stroke-width="8" stroke-dasharray="18 12"/>'
put('expl.14', b + t(300, 506, 'lights off|4 hours early', 23, '#b85a14') + t(465, 506, 'normal|sunset', 23, DK) + t(690, 506, 'dawn', 23) + t(600, 200, 'normal:|falls fast', 24, DK) + t(405, 375, 'early night:|falls slowly', 24, '#b85a14') + g(t(0, 0, 'starch in the leaf', 24), 75, 290, 1, -90) + t(400, 578, 'both are nearly zero at dawn', 25))
def paddy(x, y, s=1): return g(''.join(path(f'M0,0 Q{dx*.3},-60 {dx},{dy}', w=7, col=DK) for dx, dy in ((-50, -70), (-25, -100), (30, -95), (55, -60))) + ''.join(el(30 + k * 7, -98 + k * 11, 5, 8, '#e8b93a', -30) for k in range(5)), x, y, s)
def grass(x, y, s=1): return g(''.join(path(f'M{k*14-42},0 Q{k*14-42},-40 {k*18-58},-62', w=6, col=DK) for k in range(7)), x, y, s)
def cow(x, y, s=1): return g(''.join(rect(a, 20, 13, 48, '#b98256', 3) for a in (-48, -28, 22, 40)) + el(0, 0, 66, 36, '#c9926a') + el(72, -28, 26, 20, '#c9926a') + thin(64, -44, 56, -62, INK, 5) + thin(80, -46, 88, -62, INK, 5) + dot(78, -32, 4) + el(14, 34, 14, 9, '#f4b6b6'), x, y, s)
def fish(x, y, s=1, f='#8fb3c9'): return g(poly([(38, 0), (72, -24), (72, 24)], f) + el(0, 0, 50, 22, f) + dot(-28, -5, 4), x, y, s)
def kid(x, y, s=1, c='#e8734a'): return g(rect(-20, -2, 40, 52, c, 10) + circ(0, -30, 25, '#a86f48') + f'<path d="M-25,-32 Q0,-72 25,-32 Q0,-46 -25,-32Z" fill="{INK}"/>' + dot(-8, -28, 3) + dot(8, -28, 3) + path('M-8,-17 Q0,-11 8,-17', w=3), x, y, s)
b = sun(400, 50, 36) + ar(350, 80, 170, 125, '#e0a000', 7) + ar(400, 112, 400, 140, '#e0a000', 7) + ar(450, 80, 630, 125, '#e0a000', 7)
b += paddy(140, 240) + t(140, 275, 'paddy', 25) + grass(400, 225) + t(400, 262, 'grass', 25) + circ(660, 185, 48, '#cdeaf5') + ''.join(dot(x, y, 6, DK) for x, y in ((640, 170), (665, 160), (680, 190), (650, 200), (670, 210), (635, 192))) + t(660, 265, 'tiny sea algae', 25)
b += ar(140, 290, 140, 350) + g(IC['rice'](), 140, 395, .9) + t(140, 455, 'rice', 25) + ar(400, 275, 400, 305) + cow(390, 375, .85) + t(400, 455, 'cow', 25) + ar(660, 280, 660, 308) + circ(660, 345, 30, '#cdeaf5') + el(652, 342, 13, 7, '#f0a080', 20) + el(670, 352, 11, 6, '#f0a080', -30) + t(660, 402, 'tiny animals', 24) + ar(660, 412, 660, 435) + fish(655, 465, .8) + t(660, 515, 'fish', 25)
b += kid(400, 535, .8) + ar(190, 470, 350, 535) + ar(400, 463, 400, 486) + ar(600, 480, 450, 535) + t(230, 540, 'rice', 23) + t(465, 484, 'milk', 23) + t(480, 585, 'you', 25)
put('expl.15', b)
put('expl.15.0', t(400, 50, 'Who does the photosynthesis on Earth?', 28) + circ(400, 310, 205, '#9bcf73') + f'<path class="o" d="M400,105 A205,205 0 0 1 400,515Z" fill="#7fc0e8"/>' + t(300, 230, 'land', 30) + t(500, 230, 'sea', 30) + t(300, 275, 'mostly|plants', 25) + t(502, 275, 'mostly algae|and cyano-|bacteria', 25) + g(plant(0, 0, .75), 300, 440, .6) + ''.join(dot(470 + (k * 37) % 90, 385 + (k * 23) % 60, 6, DK) for k in range(12)) + t(400, 570, 'about half each', 27))
def vent(x, y): return ''.join(el(x + dx, y - 205 + dy, r, r * .75, '#8f95ad') for dx, dy, r in ((0, 0, 30), (18, -42, 38), (-6, -88, 46), (26, -140, 56))) + poly([(x - 90, y), (x - 34, y - 180), (x + 34, y - 180), (x + 90, y)], '#6b5144')
def worms(x, y, n=5, h=150): return ''.join(rect(x + k * 34 - 9, y - h + (k * 37) % 50, 20, h - (k * 37) % 50, '#f3eee2', 4) + el(x + k * 34 + 1, y - h + (k * 37) % 50 - 16, 13, 20, RED) for k in range(n))
sea = f'<rect y="470" width="800" height="130" fill="#4b3b33"/>'
put('expl.16', sea + vent(400, 480) + worms(90, 480) + worms(570, 480, 5, 170) + el(250, 482, 38, 20, '#f3eee2') + el(520, 486, 34, 18, '#f3eee2') + t(160, 290, 'giant tubeworms', 26, '#fff') + t(590, 120, 'hot water full|of chemicals', 26, '#fff') + t(400, 545, 'rock chimney', 26, '#fff') + t(250, 530, 'clam', 25, '#fff') + t(170, 60, 'no light from above', 26, '#fff'), '#0d1a3c')
b = t(400, 50, 'Inside a giant tubeworm', 28) + el(400, 155, 60, 54, RED) + rect(315, 200, 170, 330, '#f3eee2', 50) + rect(340, 235, 120, 265, '#f7d8d2', 40) + ''.join(el(370 + (k % 3) * 30, 268 + (k // 3) * 42, 13, 8, '#7a5bb0', 30 * k) for k in range(15))
b += t(160, 120, 'hydrogen sulphide|from the hot water', 24) + ar(283, 142, 336, 150) + t(640, 120, 'oxygen and carbon|dioxide from|the sea water', 24) + ar(535, 140, 466, 150) + t(150, 350, 'purple = bacteria|who make food', 24) + ar(260, 350, 350, 345, INK, 4) + ar(420, 400, 540, 400, OR, 8) + t(650, 395, 'food for|the worm', 25, '#b85a14') + t(620, 520, 'tube', 25) + ar(585, 512, 490, 490, INK, 4)
put('expl.16.0', b)
b = f'<rect y="90" width="800" height="510" fill="#9a8a78"/><rect y="90" width="800" height="26" fill="{GREEN}"/>' + rect(60, 42, 90, 50, '#d9d2c2', 4) + thin(105, 92, 105, 520, '#2a2622', 30) + thin(105, 520, 330, 520, '#2a2622', 30) + ar(40, 125, 40, 520, INK, 5) + t(178, 320, '2.8 kilo-|metres down', 24, a='start') + t(165, 76, 'gold mine', 26, a='start')
b += dashed([(330, 505), (420, 300)]) + dashed([(330, 535), (480, 500)]) + circ(580, 350, 165, '#b3a390') + f'<path class="o" d="M430,300 Q520,350 580,330 Q660,310 740,390 L735,425 Q650,355 580,385 Q510,400 420,340Z" fill="#7cc4ee"/>' + ''.join(el(x, y, 17, 7, '#7a5bb0', r) for x, y, r in ((500, 348, 10), (555, 362, -20), (620, 345, 30), (680, 365, 40), (590, 352, 5))) + t(580, 260, 'rock', 26) + t(580, 440, 'bacteria in water|in a crack', 24)
put('expl.17', b + t(580, 565, 'no light, no oxygen from plants', 25), '#cfeafa')
b = stars(46) + circ(400, 760, 480, '#3f7fc4') + f'<path class="o" d="M180,480 Q260,330 400,330 Q540,330 610,460 Q520,600 400,610 Q260,600 180,480Z" fill="{GREEN}"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="52" ry="26" fill="#ff3030" opacity=".7"/>' for x, y in ((300, 420), (400, 390), (500, 420), (350, 480), (460, 485)))
b += ''.join(ar(x, 400, x2, 210, '#ff7a6a', 5) for x, x2 in ((380, 545), (430, 570))) + g(rect(-30, -22, 60, 44, '#dfe4ee', 4) + rect(-120, -16, 84, 32, BLUE, 2) + rect(36, -16, 84, 32, BLUE, 2), 590, 160, 1, -20)
put('expl.18', b + t(590, 90, 'satellite', 26, '#fff') + t(240, 190, 'faint red light|from living leaves', 26, '#ffb0a5') + t(400, 560, 'land with plants', 26), '#10152f')
b = t(400, 48, 'About 200 years of finding out', 28) + thin(40, 300, 760, 300, INK, 6)
TL = [(95, '1817', 'chlorophyll|gets its name', glass(0, -50, GREEN, 60, 90)), (217, '1845', 'light is stored|as chemical|energy', sun(0, 0, 24)), (339, '1860s', 'iodine test|on leaves', lf(6, 0, 84, 52, -20, BB)), (461, '1915', 'prize for work|on magnesium|and pigments', circ(0, 0, 30, YEL) + t(0, 9, 'Mg', 25)), (583, '1924', "Bose's book on|photosynthesis", rect(-32, -42, 64, 84, '#4a7fd6', 4) + lf(4, 0, 44, 26, -40)), (705, '2013', 'how starch lasts|till dawn', circ(0, 0, 32, '#1f2a55') + dot(0, 0, 20, '#f5efd0') + dot(9, -5, 17, '#1f2a55'))]
for k, (x, yr, s, ic) in enumerate(TL):
    up = k % 2 == 0; b += circ(x, 300, 12, TEAL) + g(ic, x, 190 if up else 405, .85 if up else 1) + t(x, 275 if up else 345, yr, 26, TEAL) + t(x if x > 100 else 100, (88 if up else 480), s, 23)
put('expl.19', b)
# ---- intro, summary, terms, story, spotted
b = f'<rect y="380" width="800" height="220" fill="#39456f"/>' + stars(30).replace('600', '300') + circ(680, 90, 42, '#f5efd0') + thin(400, 330, 400, 130, DK, 12) + ''.join(lf(x, y, 120, 64, r, '#4e8a3c') for x, y, r in ((465, 270, -20), (335, 255, 200), (460, 200, -40), (340, 185, 220), (400, 110, -90)))
b += poly([(250, 330), (550, 330), (510, 570), (290, 570)], '#c8703f') + poly([(272, 350), (528, 350), (494, 550), (306, 550)], '#5a3d24') + ''.join(path(p, w=7, col='#e8d3a8') for p in ('M400,340 L400,520', 'M400,370 Q340,400 325,500', 'M400,370 Q460,400 475,500', 'M400,420 Q370,450 365,530', 'M400,420 Q430,450 435,530'))
put('hook', b + t(150, 190, 'no light|at night', 27, '#fff') + t(135, 450, 'roots: dark soil,|day and night', 25, '#fff') + thin(235, 455, 318, 455, '#fff', 3) + t(660, 480, 'pot cut open|to show inside', 24, '#fff'), '#1a2247')
put('summary', plate(400, 300, 235) + lf(315, 295, 180, 104, -85) + lf(485, 295, 180, 104, -85) + t(325, 428, 'sunrise', 27) + t(475, 428, 'sunset', 27) + t(400, 178, 'same?', 32))
put('term.16', jar + t(130, 380, 'violet light in', 27, '#fff') + t(410, 440, 'chlorophyll in spirit', 27, '#fff') + ''.join(ar(520, y, 620, y2, '#ff6b5a', 7) for y, y2 in ((250, 200), (285, 285), (320, 370))) + t(700, 280, 'red light|out', 27, '#fff'), INK)
put('term.18', sea + vent(400, 480) + worms(90, 480) + worms(570, 480, 5, 170) + t(400, 545, 'hot spring on the deep sea floor', 27, '#fff') + t(160, 290, 'tubeworms', 27, '#fff') + t(180, 90, 'no sunlight', 27, '#fff'), '#0d1a3c')
def seedling(x, y, f, s=1, seed=False, n=2, st=None):
    b = thin(0, 0, 0, -150, INK, 15) + thin(0, 0, 0, -150, st or f, 9) + ''.join(lf(52 * math.cos(math.radians(r)), yy + 52 * math.sin(math.radians(r)), 92, 50, r, f) for r, yy in ((-25, -140), (205, -140), (-35, -85), (215, -85), (-90, -150))[:n])
    return g(b + (''.join(path(f'M0,10 Q{d},40 {d*1.6},80', w=5, col='#a98a5a') for d in (-25, 0, 25)) + el(16, 10, 30, 20, '#7a5230', 20) + thin(0, 4, 30, 16, INK, 3) + thin(8, 18, 34, 6, INK, 3) if seed else ''), x, y, s)
def bag(x, y): return poly([(x - 75, y), (x + 75, y), (x + 62, y + 170), (x - 62, y + 170)], '#23263a') + el(x, y, 75, 15, '#6b4a2c')
put('story.2', f'<rect y="500" width="800" height="100" fill="#b98a55"/>' + seedling(250, 340, WHITE, 1.25) + bag(250, 340) + seedling(550, 340, GREEN, 1.25, st=DK) + bag(550, 340) + t(250, 560, 'Nilavu, all white', 27) + t(550, 560, 'a green seedling', 27), '#d3e8d2')
put('story.4', rect(50, 70, 700, 460, '#d9d9d2', 4) + ''.join(thin(80, y, 720, y, '#b8b8b0', 3) for y in range(105, 520, 26)) + seedling(250, 370, GREEN, 1.3, True, 5, DK) + seedling(550, 370, WHITE, 1.3, True, 3) + t(400, 565, 'each seed is brown, wrinkled and hollow', 27), '#b98a55')
put('spot.1', bowl(400, 230, 520, 250, '#8d97a5') + el(400, 230, 260, 62, '#f0899c') + ''.join(lf(x, y, 110, 52, r, '#7d8a48') for x, y, r in ((270, 228, 15), (380, 205, -12), (500, 232, 20), (395, 252, 0))) + t(400, 120, 'pink water, greener leaves', 29))
put('spot.3', ''.join(lf(x, y, 270, 165, r, WHITE, mid=GREEN) for x, y, r in ((240, 210, -25), (560, 200, 20), (400, 410, -5))) + t(400, 570, 'green and white leaves', 29))
yp = thin(400, 400, 400, 130, DK, 12) + ''.join(lf(x, y, 130, 70, r, f) for x, y, r, f in ((465, 355, 12, '#f0cf4a'), (335, 350, 168, '#f0cf4a'), (465, 260, -25, GREEN), (335, 250, 205, GREEN), (455, 175, -45, GREEN), (345, 170, 225, GREEN), (400, 100, -90, GREEN)))
put('spot.5', yp + poly([(310, 400), (490, 400), (465, 560), (335, 560)], '#c8703f') + t(620, 330, 'old leaves|turn yellow', 27) + t(620, 150, 'new leaves|stay green', 27))
def bunch(x, f, sp=False): return thin(x, 90, x, 170, '#6b431d', 16) + ''.join(g(banana(f, sp), x + dx, y, 1.5, r) for dx, y, r in ((-50, 210, 40), (10, 200, 60), (-40, 290, 40), (20, 290, 60), (-30, 370, 40), (30, 380, 60)))
put('spot.7', bunch(220, '#6fae45') + bunch(580, '#f5cf3a', True) + t(220, 520, 'raw: lots|of starch', 28) + t(580, 520, 'ripe: mostly|sugar', 28))
# ---- steps
def slip(x, y, s, w=130, f='#fff', size=24): return rect(x - w / 2, y - 22, w, 44, f, 4) + t(x, y + 8, s, size)
def steam(x, y): return ''.join(path(f'M{x+d},{y} q-10,-16 0,-32 q10,-16 0,-32', w=4, col='#9fb8c8') for d in (-30, 0, 30))
TAB = '#ecd9b0'
put('setup.e1.1', steam(260, 190) + rect(110, 215, 300, 130, STEEL, 12) + el(260, 218, 150, 30, '#bfe3f5') + rect(410, 240, 120, 22, '#4a4038', 8) + lf(215, 200, 100, 56, 20, GREEN, True) + lf(310, 200, 100, 56, 20, GREEN, True) + thin(270, 190, 370, 60, INK, 8) + thin(250, 185, 340, 50, INK, 8) + t(260, 400, 'tips cut off|1 minute in hot water', 25) + ar(440, 420, 540, 440) + g(IC['box'](), 640, 420, 1.5) + t(640, 520, 'then in a box|in the fridge', 25) + t(590, 110, 'a grown-up does this', 25), TAB)
SC = [('#d3a24e', '0'), ('#a79f83', '1'), ('#7d8ca3', '2'), ('#3d4f8a', '3'), ('#1b1f3d', '4')]
b = plate(300, 250, 225) + lf(215, 185, 130, 74, -15, '#e9ecc4', True) + lf(390, 185, 130, 74, -15, '#e9ecc4', True) + lf(215, 310, 130, 74, -15, '#e9ecc4') + lf(390, 310, 130, 74, -15, '#e9ecc4') + t(300, 130, 'cut tips', 24) + t(300, 385, 'whole tips', 24) + g(bottle(IOD, '#3d6fb4'), 640, 180, 1.4) + t(640, 290, 'iodine', 26)
for k, (c, n) in enumerate(SC): b += rect(100 + k * 124, 495, 112, 44, c, 4) + t(156 + k * 124, 575, n, 27)
put('setup.e1.4', b + t(640, 440, 'starch score', 26) + ar(640, 450, 640, 488, INK, 4), TAB)
def table(heads, rws, x0=40, w=720, y0=110, rh=80):
    n = len(heads); cw = w / n; b = ''.join(rect(x0 + k * cw, y0, cw, 84, '#cfe6dc', 0) + t(x0 + (k + .5) * cw, y0 + (38 if '|' in h else 52), h, 24) for k, h in enumerate(heads))
    return b + ''.join(rect(x0 + k * cw, y0 + 84 + r_ * rh, cw, rh, '#fff', 0) + (t(x0 + .5 * cw, y0 + 84 + r_ * rh + (34 if '|' in s else 48), s, 24) if k == 0 else '') for r_, s in enumerate(rws) for k in range(n))
put('setup.e1.5', t(400, 65, 'Your results', 29) + table(('leaf', 'when it|was picked', 'colour after|iodine', 'starch score|0 to 4'), ('dawn leaf 1', 'dawn leaf 2', 'dusk leaf 1', 'dusk leaf 2')))
put('setup.e2.3', t(400, 65, 'Your results', 29) + table(('part of|the leaf', 'colour before|the test', 'colour after|iodine', 'starch:|yes or no'), ('green part', 'white part', 'red leaf'), rh=100))
put('setup.e2.2', plate(260, 330, 210) + lf(265, 330, 260, 150, -12, '#eef0cf') + g(rect(-9, -60, 18, 90, IOD, 6) + circ(0, -74, 24, RED) + poly([(-9, 30), (9, 30), (0, 52)], IOD), 265, 130) + dot(265, 210, 9, IOD) + t(370, 110, 'brown iodine', 25, a='start') + g(sheet(230, 270) + lf(6, 0, 180, 112, -12, '#fff', mid=GREEN), 640, 340) + t(640, 520, 'your map', 26) + t(260, 578, 'pale leaf', 26), TAB)
ring = [('rice', 400, 150), ('sambar', 590, 210), ('egg', 620, 330), ('curd', 510, 430), ('fish', 290, 430), ('salt', 180, 330), ('water', 210, 210)]
put('setup.a1.0', rect(50, 40, 700, 520, '#fff', 6) + el(400, 295, 130, 80, '#f0ede4') + t(400, 303, 'your meal', 26) + ''.join(slip(x, y, s, 120, '#fff3c4', 26) for s, x, y in ring) + t(400, 530, 'one slip for each food', 26), TAB)
put('setup.a1.1', rect(30, 90, 740, 420, '#fff', 6) + slip(125, 260, 'milk', 120, '#fff3c4', 28) + cow(315, 185, .7) + slip(315, 260, 'cow', 120, size=28) + grass(505, 210) + slip(505, 260, 'grass', 120, size=28) + sun(680, 180, 28) + slip(680, 260, 'Sun', 110, size=28) + ar(192, 260, 248, 260) + ar(382, 260, 438, 260) + ar(572, 260, 618, 260) + t(220, 350, 'who did it|come from?', 25) + t(410, 420, 'what did the|cow eat?', 25) + t(595, 350, 'what does|grass eat? no one', 25), TAB)
b = rect(30, 30, 740, 540, '#fff', 6) + sun(690, 110, 30) + slip(690, 190, 'Sun', 100, size=27)
for k in range(4):
    y = 110 + k * 85; b += rect(80, y - 20, 110, 40, '#fff3c4', 4) + ''.join(rect(x, y - 20, 110, 40, '#fff', 4) for x in ((240, 400) if k != 2 else (400,))) + ar(195, y, 236 if k != 2 else 396, y, INK, 5) + (ar(355, y, 396, y, INK, 5) if k != 2 else '') + ar(515, y, 632, 185, INK, 5) + t(455, y + 9, '?', 27)
put('setup.a1.2', b + t(135, 75, 'food', 25) + t(455, 75, 'who is here?', 25) + ''.join(rect(x, 480, 110, 40, '#fff3c4', 4) for x in (80, 220)) + t(360, 508, 'no trail: put aside', 25, a='start'), TAB)
def slc(x, y, r=40, f='#f6ecc0', rim=YEL): return circ(x, y, r, rim) + circ(x, y, r - 7, f) + ''.join(dot(x + 9 * math.cos(a), y + 9 * math.sin(a), 2.5, '#8a6a3a') for a in (0, 2.1, 4.2))
RIMS = ('#7cb24a', YEL, '#d9a93a')
b = ''.join(g(banana(f, sp), 170 + k * 230, 110, 1.3) + t(170 + k * 230, 210, n, 26) + slc(170 + k * 230, 310, 46, rim=RIMS[k]) + slc(170 + k * 230, 470, 46, rim=RIMS[k]) for k, (f, sp, n) in enumerate((('#7cb24a', 0, 'raw'), (YEL, 0, 'just ripe'), ('#e8b93a', 1, 'very ripe'))))
put('setup.a2.0', rect(70, 248, 660, 124, '#fff', 60) + b + t(400, 405, 'on the plate, for iodine', 25) + t(400, 565, 'clean slices, to taste', 25), TAB)
put('setup.a2.1', plate(320, 360, 200) + ''.join(slc(220 + k * 100, 360, 44, rim=RIMS[k]) for k in range(3)) + g(spoon(), 320, 180, 2) + el(374, 138, 44, 27, IOD, -38) + ar(352, 205, 335, 290, IOD, 6) + bowl(640, 300, 150, 110, '#fff') + el(640, 300, 75, 16, IOD) + t(640, 460, '10 drops iodine|+ 50 drops water', 25) + t(560, 110, 'cover every slice', 26), TAB)
put('setup.a2.2', ''.join(circ(160 + k * 240, 200, 74, '#fff') + t(160 + k * 240, 190, f'{n}|slice', 25) + rect(60 + k * 240, 330, 200, 130, '#fff', 4) + t(160 + k * 240, 375, 'how sweet?|0, 1, 2 or 3', 25) for k, n in enumerate(('raw', 'just ripe', 'very ripe'))) + t(400, 80, 'put each tested slice here', 26) + t(400, 530, 'does sweetness go with darkness?', 27), TAB)
b = bowl(180, 250, 270, 150, STEEL) + el(180, 250, 135, 30, '#3c8a3a') + ''.join(lf(x, y, 44, 26, r, DK) for x, y, r in ((110, 246, 20), (170, 256, -30), (240, 244, 40))) + g(spoon(), 215, 185, 1.7, 180) + t(180, 455, 'crush 3 minutes', 26) + ar(340, 300, 430, 300)
b += glass(600, 290, '#3c8a3a', 150, 200, .45) + path('M505,290 Q600,345 695,290 L715,278 M505,290 L485,278', w=7, col='#8f8a7c') + el(600, 292, 92, 16, '#fff') + g(bowl(0, 0, 150, 84, STEEL), 560, 120, 1, 58) + path('M600,180 Q606,220 604,280', w=12, col='#3c8a3a') + t(700, 255, 'cloth', 25) + t(600, 535, 'green liquid', 26)
put('setup.a3.0', b, TAB)
put('setup.a3.1', glass(240, 190, '#3c8a3a', 170, 240, .8) + glass(560, 190, '#4f9a4a', 170, 240, .8) + t(240, 140, '?', 50) + t(560, 140, '?', 50) + t(240, 475, 'leaf liquid:|has chlorophyll', 26) + t(560, 475, 'green water:|only colour', 26), TAB)
put('setup.a3.2', g(torch(), 190, 290, 1.9) + glass(400, 180, '#3c8a3a', 180, 240, .8) + eye(400, 510, 1.2) + ar(400, 485, 400, 432, '#fff', 5) + t(170, 380, 'torch touching|the glass', 25, '#fff') + t(540, 520, 'look from here', 25, '#fff', 'start') + t(650, 300, 'nobody stands|in this direction', 25, '#fff') + t(400, 80, 'dark room', 28, '#fff'), INK)
put('setup.a4.0', plate(400, 300, 230) + ''.join(lf(x, y, 150, 88, -18, AMAR) for x, y in ((310, 230), (490, 230), (310, 365), (490, 365))) + t(400, 575, '4 red leaves', 27), TAB)
put('setup.a4.1', plate(180, 360, 130) + lf(185, 360, 150, 88, -18, AMAR) + t(180, 530, 'kept aside', 27) + bowl(540, 330, 220, 170, '#fff') + el(540, 330, 110, 24, '#dff1fa') + ''.join(lf(x, y, 84, 46, r, AMAR) for x, y, r in ((485, 325, 20), (545, 336, -12), (600, 324, 25))) + g(kettle(), 440, 130, 1.7, 25) + path('M560,150 Q578,220 570,310', w=10, col='#8cc6e6') + steam(660, 290) + t(540, 545, '3 leaves, 5 minutes', 27) + t(660, 90, 'a grown-up|pours', 26), TAB)
put('setup.a4.2', plate(230, 340, 200) + lf(160, 340, 140, 84, -60, AMAR) + dashed([(265, 290), (370, 290), (370, 400), (265, 400), (265, 290)]) + t(318, 340, 'put it|here', 25) + t(230, 575, 'left: the leaf you kept aside', 25) + bowl(620, 360, 200, 150, '#b9c0c9') + thin(560, 330, 640, 130, INK, 9) + thin(585, 335, 665, 140, INK, 9) + ar(520, 300, 420, 320) + t(620, 90, 'lift one leaf out', 26), TAB)
b = circ(400, 290, 190, '#c8703f') + circ(400, 290, 170, '#6b4a2c') + ''.join(lf(400 + r * math.cos(a), 290 + r * math.sin(a), 170, 92, math.degrees(a), f) for r, a, f in [(150, k * 1.05, DK) for k in range(6)] + [(95, .5 + k * 1.26, GREEN) for k in range(5)])
put('setup.a5.0', b + t(400, 575, 'the plant from directly above', 27) + t(100, 130, 'pot', 27) + ar(125, 135, 235, 190, INK, 4))
S0 = 62; X0, Y0 = 120, 70
import itertools
def inside(px, py): u = (px - 5) / 4.1; v = (py - 3.5) / 2.3; return u * u + v * v < 1
b = ''.join(thin(X0, Y0 + k * S0, X0 + 10 * S0 - 60 + 60, Y0 + k * S0, '#7fb4dd', 2) for k in range(8)) + ''.join(thin(X0 + k * S0, Y0, X0 + k * S0, Y0 + 7 * S0, '#7fb4dd', 2) for k in range(11))
for i, j in itertools.product(range(10), range(7)):
    n = sum(inside(i + a / 8 + .06, j + c / 8 + .06) for a in range(8) for c in range(8)) / 64
    if n >= .5: b += f'<rect x="{X0+i*S0+2}" y="{Y0+j*S0+2}" width="{S0-4}" height="{S0-4}" fill="#cfe8b4"/>' + t(X0 + (i + .5) * S0, Y0 + (j + .5) * S0 + 10, '1', 27, DK)
    elif n > .02: b += t(X0 + (i + .5) * S0, Y0 + (j + .5) * S0 + 10, '0', 27, RED)
put('setup.a5.1', rect(X0 - 40, 40, 700, 490, '#fff', 4) + b + f'<ellipse cx="{X0+5*S0}" cy="{Y0+3.5*S0}" rx="{4.1*S0}" ry="{2.3*S0}" fill="none" stroke="{INK}" stroke-width="6"/>' + t(400, 568, '1 = half or more inside, 0 = less than half', 26))
put('setup.a5.2', dashed([(190, 90), (610, 90), (610, 510), (190, 510), (190, 90)], INK, 5) + circ(400, 300, 208, '#8b6239') + ar(400, 300, 606, 300, '#fff', 6) + ar(400, 300, 194, 300, '#fff', 6) + t(400, 280, 'width', 30, '#fff') + t(400, 420, 'top of the pot', 27, '#fff') + t(400, 565, 'dashed square = width x width', 27))
def boxes(f=lambda k: ''): return ''.join(rect(50 + (k % 3) * 240, 60 + (k // 3) * 245, 220, 225, '#fff', 4) + thin(65 + (k % 3) * 240, 110 + (k // 3) * 245, 255 + (k % 3) * 240, 110 + (k // 3) * 245, '#9fb4c8', 3) + t(80 + (k % 3) * 240, 100 + (k // 3) * 245, str(k + 1), 28, TEAL) for k in range(6))
put('setup.a6.0', boxes() + sun(160, 200, 34) + dot(225, 235, 8, '#e0a000') + t(400, 580, 'title on each line', 26), TAB)
put('setup.a6.1', rect(130, 60, 540, 390, '#fff', 4) + t(180, 120, '4', 36, TEAL) + thin(215, 125, 630, 125, '#9fb4c8', 3) + lf(350, 270, 260, 150, -10) + el(530, 280, 26, 17, '#7a3b1c', 30) + t(350, 390, 'a real leaf', 25) + t(540, 345, 'a bean for|starch', 25) + thin(130, 500, 670, 500, '#9fb4c8', 3) + g(pencil(), 700, 470, 1.5) + t(380, 550, 'one sentence under the box', 26), TAB)
put('setup.a6.2', boxes() + g(rect(-17, -10, 34, 130, '#a86f48', 17), 400, 480, 1) + t(400, 42, 'Where is the energy now?', 29), TAB)
pr = lambda x, y, cov=True, s=1: g(sheet(170, 200) + el(-42, 0, 27, 52, '#86b85e') + (rect(0, -100, 85, 200, INK, 2) if cov else el(42, 0, 27, 52, '#86b85e')), x, y, s)
b = g(rect(-85, -110, 170, 220, '#fff', 4) + el(0, 20, 34, 62, '#dfe9cf') + g(spoon(), 24, -14, 1.6), 145, 210) + t(145, 380, 'rub hard with|a spoon', 25) + pr(400, 210) + t(400, 380, 'cover half with|black paper', 25)
b += rect(560, 60, 200, 210, '#bfe3f7', 4) + sun(605, 105, 20) + pr(675, 185, True, .62) + t(660, 305, 'sunny window', 25) + rect(560, 340, 200, 120, '#b98a55', 4) + rect(580, 375, 160, 65, '#a87945', 4) + pr(660, 372, True, .32) + t(660, 495, 'closed drawer', 25)
put('setup.p1.0', b + t(400, 565, 'make two prints, one for each place', 26), TAB)
q = lambda x, n: g(sheet(250, 290), x, 290) + thin(x, 145, x, 435, INK, 4) + t(x - 62, 190, 'open', 25) + t(x + 62, 190, 'covered', 25) + t(x - 62, 310, '?', 44) + t(x + 62, 310, '?', 44) + t(x, 490, n, 27)
put('setup.p1.1', g(sheet(300, 340), 360, 300) + el(285, 300, 46, 92, '#d5dcc0') + el(435, 300, 46, 92, '#d5dcc0') + t(285, 310, '?', 40) + t(435, 310, '?', 40) + poly([(510, 130), (690, 60), (700, 400), (510, 470)], INK) + t(600, 260, 'black|paper', 26, '#fff') + t(285, 520, 'open half', 26) + t(440, 520, 'covered half', 26) + t(300, 75, 'lift, look, put it back', 27), TAB)
put('setup.p1.2', q(220, 'from the window') + q(580, 'from the drawer') + t(400, 90, 'write the colour of each half', 27) + t(400, 560, 'which one changed the most?', 27), TAB)
def tower(x, y, L): return thin(x, y, x, y - 400, INK, 14) + thin(x, y, x, y - 400, '#d9a869', 8) + ''.join(thin(x, yy, x + s_ * st, yy - 8, '#c08a4a', 5) + lf(x + s_ * (st + 46), yy - 8, 92, 40, 0 if s_ > 0 else 180) for yy, s_, st in L) + el(x, y + 6, 70, 32, '#ecd3a0')
put('setup.c1.0', tower(200, 510, [(130 + k * 28, 1, 34) for k in range(12)]) + t(230, 580, '12 leaves in one row', 26) + lf(590, 260, 270, 180, 0) + ar(560, 385, 455, 385, INK, 4) + ar(600, 385, 725, 385, INK, 4) + t(590, 430, '6 centimetres long', 25) + ar(745, 250, 745, 190, INK, 4) + ar(745, 270, 745, 325, INK, 4) + t(660, 150, '4 centimetres wide', 25), TAB)
put('setup.c1.1', tower(300, 540, [(190 + k * 27, 1 if k % 2 else -1, 30 + k * 5) for k in range(12)]) + eye(300, 60, 1.1) + ar(300, 90, 300, 130, INK, 6) + t(370, 68, 'look straight down', 26, a='start') + t(630, 300, 'every leaf at a|different height', 25), TAB)
b = ''
for x, n, s_ in ((140, 'fully seen', '2'), (400, 'partly hidden', '1'), (660, 'hidden', '0')):
    yy = 210; b += (lf(x, yy, 180, 110, 0, DK) if s_ == '2' else lf(x + 10, yy + 45, 180, 110, 0, '#8fca6a') + lf(x - 10, yy - 10, 180, 110, 0, DK) if s_ == '1' else dashed([(x - 92, yy), (x - 40, yy - 62), (x + 40, yy - 62), (x + 92, yy)]) + lf(x, yy, 190, 116, 0, DK)) + t(x, 350, n, 26) + t(x, 400, s_ + ' points' if s_ != '1' else '1 point', 28, TEAL)
put('setup.c1.2', t(400, 80, 'Scoring a leaf, seen from above', 28) + b.replace(dashed([(568, 210), (620, 148), (700, 148), (752, 210)]), '') + t(660, 215, 'one below', 23, '#fff') + eye(180, 510, 1.1) + ar(235, 510, 330, 510) + t(350, 505, 'then score again, looking|from one side', 26, a='start'), TAB)
put('setup.g1.1', t(400, 70, 'Example: a glass of milk', 29) + sun(100, 230, 34) + grass(290, 260, 1.1) + cow(500, 220, .95) + kid(700, 215, 1.1) + ''.join(t(x, 330, n, 27) for x, n in ((100, 'Sun'), (290, 'grass'), (500, 'cow'), (700, 'me'))) + ar(155, 230, 215, 230) + ar(355, 230, 410, 230) + ar(600, 230, 650, 230) + ar(500, 420, 500, 350, TEAL, 6) + t(500, 465, '1 eater before me', 28, TEAL) + t(290, 400, 'makes food|from light', 25))
put('setup.g1.2', t(400, 80, 'Three heaps', 29) + ''.join(dashed([(x - 100, 150), (x + 100, 150), (x + 100, 400), (x - 100, 400), (x - 100, 150)], INK, 5) + t(x, 250, n, 27) for x, n in ((145, 'chain starts|at the Sun'), (400, 'no chain|at all'), (655, 'chain with|no sunlight'))) + t(400, 490, 'put each card in one of these', 27), TAB)
def nc(x, y, s=None): return g(rect(-60, -80, 120, 160, '#39456f' if not s else '#fff', 10) + (circ(0, 0, 26, '#f5efd0') + dot(10, -5, 22, '#39456f') if not s else t(0, -22, s, 25)), x, y)
def die(x, y, n=4): return rect(x - 34, y - 34, 68, 68, '#fff', 12) + ''.join(dot(x + a * 17, y + c * 17, 6) for a, c in ((-1, -1), (1, 1), (1, -1), (-1, 1))[:n])
def beans(x, y, n): return ''.join(el(x + (k % 5) * 24 - 48, y + (k // 5) * 20, 10, 7, '#7a3b1c', k * 40) for k in range(n))
put('setup.g2.0', nc(112, 200) + nc(120, 208) + nc(128, 216) + nc(290, 210, 'Night:|4 parts') + t(200, 340, '12 night cards|face down, 1 shown', 25) + bowl(190, 460, 200, 90, STEEL) + beans(190, 450, 10) + t(400, 520, 'beans', 27) + g(sheet(290, 300), 600, 220) + ''.join(thin(455, 130 + k * 40, 745, 130 + k * 40, INK, 3) for k in range(6)) + ''.join(t(478, 161 + k * 40, str(k + 1), 24) for k in range(6)) + thin(500, 70, 500, 370, INK, 3) + t(620, 112, 'points', 24) + t(600, 415, 'score sheet', 26) + die(620, 500) + t(700, 508, 'die', 26), TAB)
def num(x, n, s): return circ(x, 110, 28, TEAL) + t(x, 120, n, 28, '#fff') + t(x, 420, s, 26)
put('setup.g2.1', num(140, '1', 'roll 3 times,|take the beans') + num(400, '2', 'choose how many|for each part') + num(660, '3', 'only now turn|the night card') + die(90, 220) + die(190, 220, 3) + die(140, 310, 2) + beans(400, 220, 3) + t(400, 310, 'how many?', 27) + nc(660, 260) + ar(235, 250, 300, 250) + ar(500, 250, 570, 250) + t(400, 550, 'nights 1, 2, 3: the clock is broken', 27), TAB)
put('setup.g2.2', num(140, '1', 'roll 3 times,|take the beans') + num(400, '2', 'turn the|night card first') + num(660, '3', 'then choose how|many for each part') + die(90, 220) + die(190, 220, 3) + die(140, 310, 2) + nc(400, 260, 'Night:|4 parts') + beans(660, 220, 3) + t(660, 310, 'how many?', 27) + ar(235, 250, 320, 250) + ar(480, 250, 570, 250) + t(400, 550, 'nights 4, 5, 6: the clock works', 27), TAB)
b = ''.join(rect(90, 100 + k * 68, 330, 68, '#fff', 0) + t(130, 144 + k * 68, str(k + 1), 28) + thin(170, 100 + k * 68, 170, 168 + k * 68, INK, 3) for k in range(6))
put('setup.g2.3', t(130, 80, 'night', 25) + t(300, 80, 'points', 25) + b + path('M440,108 q30,0 30,92 q0,92 -30,92', w=6) + path('M440,312 q30,0 30,92 q0,92 -30,92', w=6) + t(495, 195, 'add these up|(broken clock)', 27, a='start') + t(495, 400, 'add these up|(working clock)', 27, a='start') + t(400, 565, 'which total is bigger?', 28), TAB)
b = t(400, 50, 'Making sugar is a climb uphill', 32) + path('M60,480 C240,470 330,440 390,330 C450,210 560,180 750,180', w=8) + rect(40, 498, 300, 62, '#bfe2f5', 8) + t(190, 538, 'carbon dioxide + water', 25) + rect(540, 104, 220, 60, '#fff', 8) + t(650, 142, 'sugar + oxygen', 26)
b += sun(110, 250, 32) + t(110, 340, 'sunlight|pushes up', 26) + ar(190, 440, 350, 310, '#e0961c', 11)
put('expl.5', b + dashed([(620, 200), (590, 290), (520, 390)], RED, 6) + ar(530, 376, 486, 430, RED, 6) + t(686, 380, 'energy comes|out when|we use it', 25))
# ---- story page 3: one black bag, one white seedling, a sunny yard
WH = '#fffefa'
def droop(x, y, d, s=1): return g(f'<path class="o" d="M0,0 C{d*30},-26 {d*64},-10 {d*66},70 C{d*36},62 {d*8},34 0,0Z" fill="{WH}"/>' + path(f'M{d*4},0 C{d*30},-8 {d*48},10 {d*56},48', w=3, col='#c9a9a4'), x, y, s)
sk, hr, fr = '#a86f48', '#1f1a22', '#e8a33a'
b = '<rect width="800" height="380" fill="#cfeaf6"/><rect y="380" width="800" height="220" fill="#e9c98c"/>' + thin(0, 380, 800, 380, INK, 3) + sun(690, 90, 46)
b += ''.join(rect(x - 10, 270, 20, 110, BROWN, 3) + circ(x, 220, r, GREEN) for x, r in ((70, 62), (160, 50))) + el(330, 556, 120, 14, '#cfa968')
b += ''.join(path(d, w=32, col=INK) + path(d, w=24, col=sk) for d in ('M300,440 L286,540', 'M350,440 L378,535')) + el(296, 550, 26, 11, '#7a4a2c') + el(390, 546, 26, 11, '#7a4a2c')
b += path('M285,150 C240,170 236,240 250,290', w=20, col=INK) + path('M285,150 C240,170 236,240 250,290', w=13, col=hr) + circ(250, 292, 9, RED)
b += path('M282,236 Q325,216 368,236 L392,460 L262,460Z', fr) + rect(310, 200, 30, 34, sk, 8) + circ(328, 150, 62, sk) + path('M266,150 C262,70 394,66 390,146 C370,112 300,104 266,150Z', hr)
b += dot(330, 152, 5) + dot(362, 152, 5) + path('M334,182 Q348,178 360,183', w=4) + thin(322, 138, 336, 134, INK, 4) + thin(356, 134, 370, 138, INK, 4)
b += path('M520,330 L520,214', w=17, col=INK) + path('M520,330 L520,214', w=10, col=WH) + droop(520, 216, 1) + droop(520, 216, -1) + droop(520, 250, 1, .8)
b += poly([(466, 330), (574, 330), (562, 450), (478, 450)], '#23232c') + el(520, 330, 54, 13, '#5b3a22')
b += ''.join(path(d, w=32, col=INK) + path(d, w=24, col=sk) for d in ('M300,262 Q380,400 474,404', 'M358,260 Q410,350 470,372')) + circ(482, 402, 17, sk) + circ(478, 370, 15, sk)
put('story.3', b + path('M276,262 Q290,226 322,232 L318,290 Q296,292 276,262Z', fr), '#cfeaf6')

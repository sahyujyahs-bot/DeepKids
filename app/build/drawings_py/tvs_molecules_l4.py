"""The pictures of sci.the-very-small.molecules.L4: the cards, every step of the activities, and a few more.
python3 app/build/drawings_py/tvs_molecules_l4.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: white = hydrogen, red = oxygen, dark = carbon, blue = nitrogen, a stick = one join."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el as oval
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
WHITE, RED, DARK, BLUE, STICK, WATER, AMB, GOLD = '#ffffff', '#e8593b', '#3a3f4d', '#4a7fd6', '#c08a52', '#bfe3f5', '#e8a317', '#e2b443'
COL = {'H': WHITE, 'O': RED, 'C': DARK, 'N': BLUE}
RAD = {'H': 24, 'O': 37, 'C': 40, 'N': 37}
PURP, GREEN, TABLE = '#7a5bc4', '#8cc47a', '#d9b98a'

def save(key, *b): open(f'{O}/{key}.svg', 'w').write(wrap(''.join(b)))
def at(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); h = 8 + w * 1.6; p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def dots(x1, y1, x2, y2, col, w=8): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="13 9"/>'
def ball(x, y, e, s=1, t=None, f=None):
    r = RAD.get(e, 34) * s; fs = max(r * .95, 1); t = e if t is None else t
    return circ(x, y, r, f or COL[e]) + (big(x, y + fs * .36, t, fs, WHITE if (f or COL[e]) not in (WHITE,) else INK) if t else '')
def stick(x1, y1, x2, y2, n=1, s=1, col=STICK):
    a = math.atan2(y2 - y1, x2 - x1); b = ''
    for k in range(n):
        o = (k - (n - 1) / 2) * 15 * s; dx, dy = -o * math.sin(a), o * math.cos(a)
        b += line([(x1 + dx, y1 + dy), (x2 + dx, y2 + dy)], 8 * s, f'stroke="{col}"')
    return b
def mol(x, y, atoms, bonds, s=1, letters=True):
    P = [(e, x + a * s, y + b * s) for e, a, b in atoms]
    return ''.join(stick(*P[i][1:], *P[j][1:], n, s) for i, j, n in bonds) + ''.join(ball(a, b, e, s, None if letters else '') for e, a, b in P)
def water(x, y, s=1, axis=90, letters=True, d=80):   # axis: the way the two hydrogens face; 104 degrees between them
    h = [('H', *at(0, 0, d, axis + k)) for k in (-52, 52)]
    return mol(x, y, [('O', 0, 0)] + h, [(0, 1, 1), (0, 2, 1)], s, letters)
def h2(x, y, s=1, l=True): return mol(x, y, [('H', -34, 0), ('H', 34, 0)], [(0, 1, 1)], s, l)
def o2(x, y, s=1, l=True): return mol(x, y, [('O', -50, 0), ('O', 50, 0)], [(0, 1, 2)], s, l)
def n2(x, y, s=1, l=True): return mol(x, y, [('N', -66, 0), ('N', 66, 0)], [(0, 1, 3)], s, l)
def co2(x, y, s=1): return mol(x, y, [('O', -108, 0), ('C', 0, 0), ('O', 108, 0)], [(0, 1, 2), (1, 2, 2)], s)
def ch4(x, y, s=1): return mol(x, y, [('C', 0, 0)] + [('H', *at(0, 0, 84, k)) for k in (-90, 0, 90, 180)], [(0, k, 1) for k in (1, 2, 3, 4)], s)
def nh3(x, y, s=1): return mol(x, y, [('N', 0, 0)] + [('H', *at(0, 0, 82, k)) for k in (30, 90, 150)], [(0, k, 1) for k in (1, 2, 3)], s)
def chain(x, y, seq, s=1, letters=True):   # a row of C and O balls with every hydrogen they need; '-' after an end O adds its hydrogen
    A, B, d = [], [], 98
    for k, e in enumerate(seq):
        A.append((e, k * d, 0))
        if k: B.append((k - 1, k, 1))
    for k, e in enumerate(seq):
        need = {'C': 4, 'O': 2}[e] - (k > 0) - (k < len(seq) - 1); dirs = ([180] if k == 0 else [0] if k == len(seq) - 1 else []) + [-90, 90]
        for a in dirs[:need]: A.append(('H', *map(sum, zip((k * d, 0), at(0, 0, 80, a))))); B.append((k, len(A) - 1, 1))
    return mol(x - d * (len(seq) - 1) / 2 * s, y, A, B, s, letters)
def dome(cx, y, w, h, f=WATER, op=''): return path(f'M{cx - w},{y} C{cx - w * .95},{y - h * 1.25} {cx + w * .95},{y - h * 1.25} {cx + w},{y} Z', f, extra=op)
def coin(cx, y, w=150): return rect(cx - w, y, 2 * w, 24, GOLD, 6)
def table(y=470): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{TABLE}"/>'
def flame(x, y, s=1, f='#ff9b2f', g='#ffd75e'):
    return path(f'M{x},{y} c{-70 * s},{-10 * s} {-70 * s},{-90 * s} {-20 * s},{-130 * s} c0,{35 * s} {20 * s},{35 * s} {25 * s},{-60 * s} c{60 * s},{50 * s} {85 * s},{170 * s} {-5 * s},{190 * s} z', f) + path(f'M{x},{y - 8 * s} c{-32 * s},0 {-32 * s},{-50 * s} {2 * s},{-90 * s} c{30 * s},{40 * s} {34 * s},{86 * s} {-2 * s},{90 * s} z', g, 2)
def cup(x, y, w, h, lvl=.6, f=WATER, lab=None, op=''):   # a see-through cup, y = its top
    t = w * .12; yy = y + h * (1 - lvl); k = t * (1 - lvl)
    b = f'<polygon points="{x + k},{yy} {x + w - k},{yy} {x + w - t},{y + h} {x + t},{y + h}" fill="{f}"/>' + path(f'M{x},{y} L{x + t},{y + h} H{x + w - t} L{x + w},{y}')
    return b + (big(x + w / 2, y + h * .8, lab, 25) if lab else '')
def dropper(x, y, drop=True):   # y = the tip
    b = oval(x, y - 190, 20, 32, RED) + rect(x - 12, y - 165, 24, 110, '#e6f1f7', 4) + rect(x - 9, y - 115, 18, 60, WATER, 2) + path(f'M{x - 12},{y - 55} L{x - 5},{y} H{x + 5} L{x + 12},{y - 55} Z', WATER)
    return b + (drip(x, y + 34) if drop else '')
def drip(x, y, s=1, f='#6bb8e6'): return path(f'M{x},{y - 20 * s} c{16 * s},{20 * s} {16 * s},{34 * s} 0,{34 * s} c{-16 * s},0 {-16 * s},{-14 * s} 0,{-34 * s} z', f, 3)
def bottle(x, y, s=1): return rect(x, y, 70 * s, 110 * s, GREEN, 12) + rect(x + 24 * s, y - 24 * s, 22 * s, 24 * s, WHITE, 3) + path(f'M{x + 35 * s},{y - 24 * s} v{-18 * s} h{-34 * s}', w=8) + big(x + 35 * s, y + 66 * s, 'soap', 24 * max(s, .96))
def finger(x, y, soap=False):   # a fingertip pointing down, its tip at x, y
    return path(f'M{x - 24},{y - 190} V{y - 26} q0,26 24,26 q24,0 24,-26 V{y - 190}', '#c98d63') + path(f'M{x - 12},{y - 22} q0,-24 12,-24 q12,0 12,24', '#f0c9a8', 3) + (circ(x, y + 2, 9, GREEN) if soap else '')
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 12)
def soap(x, y, a=0, s=1, L=110):   # round head at x, y; the tail goes off in direction a
    t = math.radians(a); n = 30; p = []
    for i in range(n + 1):
        u = 16 + L * i / n; v = 7 * math.sin(i / n * 6 * math.pi); p.append((round(x + s * (u * math.cos(t) - v * math.sin(t)), 1), round(y + s * (u * math.sin(t) + v * math.cos(t)), 1)))
    return line(p, 7 * s, 'stroke="#a06a35"') + circ(x, y, 17 * s, '#4aa3df')
def cloud(cx, cy, n, s, seed, c='#5b48b8', r=4):
    R = random.Random(seed); return ''.join(dot(round(cx + R.gauss(0, s), 1), round(cy + R.gauss(0, s), 1), r, c) for _ in range(n))
def sign(x, y, s, col): return circ(x, y, 21, col) + big(x, y + 12, s, 36, WHITE)
def minus(x, y): return sign(x, y, '−', '#3f6fbf')
def plus(x, y): return sign(x, y, '+', '#c2352b')
def plate(cx=400, cy=330, rx=270, ry=180, f=WATER): return oval(cx, cy, rx, ry, '#d6dae3') + oval(cx, cy, rx * .84, ry * .82, f)
def tablet(): return table(-10)
def pepper(n, seed, cx=400, cy=330, rx=200, ry=125, hole=0):
    R = random.Random(seed); b = ''; k = 0
    while k < n:
        a, d = R.uniform(0, 6.283), math.sqrt(R.random())
        if d < hole: continue
        b += dot(round(cx + rx * d * math.cos(a), 1), round(cy + ry * d * math.sin(a), 1), R.choice((4, 5, 6)), '#3b2f2a'); k += 1
    return b

# ---------- the opening ----------
save('hook', pan(20, 60, 240, 400), pan(280, 60, 240, 400), pan(540, 60, 240, 400),
     h2(140, 130, .9), flame(140, 395, 1.15, '#8fc3ee', '#dceffc'), big(140, 440, 'this gas burns', 25),
     o2(400, 130, .9), flame(400, 380, 1.1), rect(335, 378, 130, 18, '#8a5a34', 6), big(400, 440, 'fires need this gas', 24),
     water(660, 120, .9), flame(660, 385, .5), rect(600, 383, 120, 18, '#8a5a34', 6), ''.join(drip(x, y, 1.1) for x, y in ((610, 235), (648, 255), (690, 232), (720, 262), (628, 290), (705, 305))), big(660, 440, 'this puts a fire out', 24),
     big(140, 505, 'hydrogen', 30), big(400, 505, 'oxygen', 30), big(660, 505, 'the two joined', 30), big(660, 542, 'together: water', 30), big(270, 510, '+', 44), big(530, 510, '=', 44))
save('summary', table(430), coin(270, 406, 170), dome(270, 406, 158, 90), dropper(270, 232), water(620, 250, 1.45, letters=False), big(270, 510, 'water on a coin', 29), big(620, 510, 'water, made of clay', 29))
save('intro', table(430), coin(330, 406, 190), dome(330, 406, 178, 105), dropper(330, 238), path('M640,330 q50,-50 100,0 q-50,46 -100,0 z', WHITE), circ(684, 329, 20, '#6b4a33'), dashed([(630, 335), (525, 350)]), big(690, 290, 'eye level', 25), big(330, 500, 'the water is higher than the coin', 29))
def tube(x, lvl, name):
    return f'<rect x="{x}" y="120" width="90" height="280" fill="{WATER}"/><rect x="{x}" y="120" width="90" height="{lvl}" fill="#fff6e0"/>' + line([(x, 400), (x, 130), (x + 12, 112), (x + 78, 112), (x + 90, 130), (x + 90, 400)], 5) + line([(x, 120 + lvl), (x + 90, 120 + lvl)], 3) + line([(x + 45, 430), (x + 45, 330)], 9, 'stroke="#7b8190"') + ''.join(circ(x + 28 + 34 * (k % 2), 320 - k * 22 + 10, 6, WHITE) for k in range(3)) + big(x + 45, 92, name, 30)
save('intro.0', f'<rect class="o" x="170" y="350" width="460" height="110" fill="{WATER}" rx="10"/>', tube(230, 160, 'hydrogen'), tube(480, 80, 'oxygen'), line([(275, 430), (275, 515), (345, 515)], 5, 'stroke="#c2352b"'), line([(525, 430), (525, 515), (455, 515)], 5), rect(345, 492, 110, 46, AMB, 6), big(400, 524, 'battery', 25), big(130, 210, 'two parts', 26), big(130, 242, 'of gas', 26), big(665, 170, 'one part', 26), big(665, 202, 'of gas', 26), big(90, 415, 'water', 27), big(400, 580, 'water splits into two gases', 29))

# ---------- cards ----------
def lens(x, y, r): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#eaf6fc"/>'
b = cup(30, 190, 150, 220, .75) + lens(330, 300, 100) + lens(630, 300, 145) + dashed([(130, 290), (255, 232)]) + dashed([(130, 310), (262, 372)]) + dashed([(390, 290), (505, 222)]) + dashed([(390, 310), (515, 388)]) + circ(130, 300, 12, WHITE)
R = random.Random(4)
for x, y in ((280, 250), (330, 240), (380, 262), (262, 300), (315, 298), (372, 308), (290, 350), (340, 356), (385, 348)): b += water(x, y, .26, R.choice((20, 90, 160, 250, 310)), False)
save('expl.0.0', b, water(630, 265, 1.25), big(105, 460, 'water', 30), big(330, 460, 'many molecules', 30), big(630, 490, 'one water molecule', 30), big(400, 560, 'not to scale', 25))
save('expl.0.1', f'<text x="400" y="300" text-anchor="middle" style="font:700 190px sans-serif;fill:{INK}">H<tspan font-size="110" dy="40" fill="{RED}">2</tspan><tspan dy="-40">O</tspan></text>',
     arrow(200, 120, 265, 165, 5), big(170, 100, 'H is hydrogen', 30), arrow(610, 120, 550, 165, 5), big(630, 100, 'O is oxygen', 30), arrow(390, 430, 395, 360, 5), big(390, 475, 'this 2 belongs to the H:', 30), big(390, 515, 'two hydrogen atoms', 30))
save('expl.0.2', water(140, 170, 1), water(140, 400, 1), arrow(260, 290, 370, 290), h2(500, 150, 1.05), h2(500, 250, 1.05), o2(500, 410, 1.05), big(150, 540, 'two water molecules', 27), big(690, 210, 'hydrogen gas', 28), big(690, 420, 'oxygen gas', 28), big(580, 540, 'no water any more', 28))
save('expl.1.0', dropper(110, 320), drip(110, 375, 1.5), big(470, 160, 'molecules in one drop of water:', 30), big(470, 260, '1,700,000,000,', 52, RED), big(470, 325, '000,000,000,000', 52, RED), big(470, 420, '17, and then 20 zeros', 30))
save('expl.1.1', cup(60, 200, 150, 220, .8), ''.join(dot(random.Random(k).uniform(90, 180), random.Random(k + 99).uniform(260, 405), 4, BLUE) for k in range(60)), rect(380, 150, 380, 270, '#4aa3df', 10), ''.join(path(f'M392,{y} q22,-18 44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0 t44,0', w=3, col='#e7f6ff') for y in (200, 250, 300, 350, 395)), big(295, 320, '>', 90, RED), big(135, 470, 'molecules in', 27), big(135, 504, 'one tumbler', 27), big(570, 470, 'tumblers of water', 27), big(570, 504, 'in all the oceans', 27), big(400, 90, 'the left number is bigger', 31))
ring = lambda x, y, r, col='#9aa3b5': f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="7 8"/>'
E_ = lambda x, y, r=15: circ(x, y, r, '#3f6fbf') + big(x, y + r * .62, '−', r * 1.9, WHITE)
NUC = lambda x, y, r=26: circ(x, y, r, '#c2352b') + big(x, y + 13, '+', 38, WHITE)
GAP = lambda x, y, r=13: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{RED}" stroke-width="4" stroke-dasharray="5 5"/>'
save('expl.2.0', ring(330, 290, 170), NUC(330, 290, 34), E_(*at(330, 290, 170, -40), 20), arrow(590, 290, 375, 290, 4), big(680, 285, 'centre, plus', 28), arrow(600, 150, 492, 172, 4), big(690, 145, 'electron,', 28), big(690, 177, 'minus', 28), big(330, 520, 'one hydrogen atom', 32), big(330, 556, 'not to scale', 25))
save('expl.2.1', pan(20, 70, 340, 400), pan(390, 70, 390, 400), NUC(110, 260), E_(165, 190), NUC(270, 260), E_(215, 335), big(190, 440, 'two atoms, apart', 28),
     f'<ellipse cx="585" cy="260" rx="165" ry="95" fill="#cfe0f7"/>', NUC(490, 260), NUC(680, 260), E_(585, 232), E_(585, 288), arrow(520, 252, 560, 238, 4), arrow(520, 268, 560, 283, 4), arrow(650, 252, 610, 238, 4), arrow(650, 268, 610, 283, 4), big(585, 440, 'two atoms, sharing', 28), big(400, 530, 'both plus centres pull on the same two electrons', 29))
def shell(x, y, n, tot, col, name, r=74):
    b = ring(x, y, r)
    for k in range(tot): p = at(x, y, r, -90 + k * 360 / tot); b += E_(*p, 13) if k < n else GAP(*p)
    return b + circ(x, y, 24, col) + big(x, y + 10, name, 28, INK if col == WHITE else WHITE)
b = ''
for k, (e, n, t, nm, j) in enumerate((('H', 1, 2, 'hydrogen', '1 free place'), ('O', 6, 8, 'oxygen', '2 free places'), ('N', 5, 8, 'nitrogen', '3 free places'), ('C', 4, 8, 'carbon', '4 free places'))):
    x = 105 + k * 197; b += shell(x, 230, n, t, COL[e], e) + big(x, 375, nm, 28) + big(x, 412, j, 26, '#b3261e')
save('expl.3.0', big(400, 70, 'the outer ring of each atom', 32), b, E_(170, 500), big(290, 510, 'an electron', 27), GAP(480, 500, 15), big(600, 510, 'a free place', 27))
b = ''
for k, (e, dirs, nm) in enumerate((('H', (-90,), 'hydrogen'), ('O', (-142, -38), 'oxygen'), ('N', (-90, 30, 150), 'nitrogen'), ('C', (-90, 0, 90, 180), 'carbon'))):
    x = 105 + k * 197; b += ''.join(stick(x, 250, *at(x, 250, 80, d)) for d in dirs) + ball(x, 250, e, 1.1) + big(x, 400, nm, 29) + big(x, 440, f'{len(dirs)} stick' + 's' * (len(dirs) > 1), 29, '#b3261e')
save('expl.3.1', b, big(400, 90, 'how many joins each atom makes', 32))
save('expl.3.2', water(120, 190, .95), co2(385, 210, .9), ch4(675, 220, .95), big(120, 380, 'water', 30), big(385, 380, 'carbon dioxide', 30), big(675, 380, 'methane', 30), big(385, 300, 'two sticks: a double bond', 24), big(400, 480, 'Count the sticks on every ball.', 29), big(400, 520, 'H has 1, O has 2, C has 4.', 29))
save('expl.4.0', o2(210, 240, 1.3), dots(570, 215, 440, 325, '#8a5a34'), dots(570, 215, 700, 325, '#8a5a34'), mol(570, 280, [('O', 0, -55), ('O', -110, 40), ('O', 110, 40)], [], 1.2), big(210, 400, 'O₂: two atoms', 31), big(570, 430, 'O₃: three atoms', 31), big(210, 440, 'the oxygen we breathe', 27), big(570, 470, 'ozone, harms lungs', 27))
b = ''
for x, t in ((20, 'before'), (280, 'the bonds break'), (540, 'after')): b += pan(x, 60, 240, 400) + big(x + 120, 500, t, 29)
b += h2(140, 130) + h2(140, 220) + o2(140, 350) + ''.join(ball(x, y, 'H') for x, y in ((335, 120), (455, 140), (340, 240), (460, 270))) + ball(400, 185, 'O') + ball(390, 360, 'O') + water(660, 130) + water(660, 325) + big(270, 280, '›', 60, RED) + big(530, 280, '›', 60, RED)
save('expl.5.0', b, big(400, 555, '4 white balls and 2 red balls each time', 30))
def jar(x, coal): return rect(x, 130, 200, 230, '#eaf6fc', 30) + rect(x + 50, 105, 100, 30, '#8a5a34', 6) + coal + rect(x - 30, 362, 260, 20, '#7b8190', 6) + rect(x - 10, 384, 220, 60, '#d6dae3', 8) + rect(x + 45, 396, 110, 36, WHITE, 4) + big(x + 100, 423, 'same', 25, '#b3261e')
save('expl.5.1', jar(110, poly([(170, 330), (185, 285), (225, 270), (255, 300), (245, 335)], '#2b2b33')), jar(490, ''.join(co2(x, y, .32) for x, y in ((550, 190), (620, 240), (555, 290), (625, 325)))), arrow(345, 250, 440, 250), big(210, 500, 'charcoal and air', 29), big(590, 500, 'the charcoal has burnt', 29), big(400, 555, 'the closed jar weighs the same', 30))
save('expl.6.0', h2(110, 180), h2(110, 260), o2(110, 360), arrow(205, 270, 290, 270), flame(390, 390, 1.5, '#8fc3ee', '#dceffc'), arrow(490, 270, 575, 270), water(680, 150), water(680, 320), big(110, 460, 'hydrogen', 28), big(110, 495, 'and oxygen', 28), big(390, 460, 'burning: heat', 28), big(390, 495, 'comes out', 28), big(680, 460, 'water is what', 28), big(680, 495, 'is left', 28))
steam = lambda x, y, s=1: path(f'M{x},{y} q{-22 * s},{-26 * s} 0,{-52 * s} q{22 * s},{-26 * s} 0,{-52 * s}', w=6, col='#8aa4b8')
save('expl.6.1', rect(260, 450, 280, 26, '#8a5a34', 8), rect(300, 430, 200, 24, '#a06a35', 8), flame(400, 432, .95), ''.join(drip(x, y, 1.3) for x, y in ((340, 120), (400, 100), (460, 125), (370, 185), (435, 190))), steam(250, 420), steam(215, 360), steam(550, 420), steam(590, 360), steam(300, 330, .8), steam(505, 330, .8), big(400, 60, 'water', 30), big(110, 400, 'steam', 30), big(690, 200, 'air, with', 28), big(690, 234, 'its oxygen', 28), arrow(690, 260, 620, 320), line([(590, 305), (640, 345)], 8, 'stroke="#b3261e"'), line([(640, 305), (590, 345)], 8, 'stroke="#b3261e"'), big(400, 530, 'Water takes the heat away,', 29), big(400, 568, 'and the steam pushes the air aside.', 29))
save('expl.7.0', ball(220, 180, 'C', 1.3), ball(340, 180, 'C', 1.3), ball(560, 180, 'O', 1.3), ''.join(ball(150 + k * 100, 340, 'H', 1.3) for k in range(6)), big(280, 275, '2 carbon', 30), big(560, 275, '1 oxygen', 30), big(400, 425, '6 hydrogen', 30), big(400, 520, 'nine atoms, and two ways to join them', 31))
def iso(y0=0, names=True):
    return chain(203, 240 + y0, 'CCO', .88) + chain(600, 240 + y0, 'COC', .88) + (big(200, 420, 'ethanol', 33) + big(600, 420, 'dimethyl ether', 33) + big(200, 462, 'a liquid, in sanitiser', 27) + big(600, 462, 'a gas, in spray cans', 27) if names else '')
save('expl.7.1', iso(), big(200, 95, 'oxygen near the end', 28), big(600, 95, 'oxygen in the middle', 28))
def hand(x, y, m=1):   # the back of a hand; m = 1 thumb on the right, -1 on the left
    b = ''.join(rect(x + m * dx - 17, y - L, 34, L, '#c98d63', 17) for dx, L in ((-58, 150), (-20, 185), (18, 190), (54, 170)))
    return f'<g>{b}</g>' + path(f'M{x - m * 78},{y - 60} L{x + m * 74},{y - 60} L{x + m * 130},{y - 95} q{m * 24},{-4} {m * 16},{22} L{x + m * 70},{y + 50} L{x + m * 48},{y + 120} H{x - m * 48} L{x - m * 74},{y + 50} Z', '#c98d63')
save('expl.8.0', hand(200, 300, 1), hand(600, 300, -1), dashed([(400, 90), (400, 470)], INK, 5), big(400, 70, 'mirror', 29), big(200, 480, 'left hand', 30), big(600, 480, 'right hand', 30), big(400, 555, 'the same parts, and a glove for one won’t fit the other', 28))
def four(x, y, m):
    c = ((0, -110, AMB), (-m * 105, 50, PURP), (m * 105, 50, GREEN), (m * 10, 115, '#f08fb0'))
    return ''.join(stick(x, y, x + a, y + b, 1, 1.2) for a, b, _ in c) + circ(x, y, 40, DARK) + big(x, y + 12, 'C', 36, WHITE) + ''.join(circ(x + a, y + b, 31, f) for a, b, f in c)
save('expl.8.1', four(200, 250, 1), four(600, 250, -1), dashed([(400, 90), (400, 440)], INK, 5), big(400, 70, 'mirror', 29), big(200, 440, 'smells of spearmint', 29), big(600, 440, 'smells of caraway', 29), big(400, 520, 'Each coloured ball is a different group of atoms', 27), big(400, 556, 'joined to the carbon in the middle.', 27))
save('expl.9.0', ch4(120, 150, .85), chain(520, 150, 'CCC', .85), chain(320, 400, 'CCCC', .85), big(120, 275, 'methane', 29), big(520, 275, 'propane', 29), big(320, 530, 'butane', 29), big(660, 400, 'each carbon has', 26), big(660, 434, '4 sticks in all', 26))
b = ''.join(circ(70 + k * 47, 440 + 26 * math.sin(k * .9), 21, '#f0b75e') for k in range(15))
hexa = [at(220, 200, 82, -90 + k * 60) for k in range(6)]
save('expl.9.1', ''.join(stick(*hexa[k], *hexa[(k + 1) % 6]) for k in range(6)), ''.join(ball(x, y, 'C', .85) for x, y in hexa), big(520, 190, 'six carbons closed', 30), big(520, 226, 'into a ring', 30), b, big(400, 545, 'polythene: thousands of small units in one chain', 28))
def beads(P, r=19): return line(P, 6) + ''.join(circ(x, y, r, ('#e8a317', '#4aa3df', '#8cc47a', '#e8593b', '#7a5bc4')[(k * 7 + k // 3) % 5]) for k, (x, y) in enumerate(P))
fold_ = [(560, 400), (610, 380), (650, 345), (640, 295), (592, 285), (545, 300), (510, 265), (525, 215), (575, 200), (625, 220), (672, 240), (700, 285), (705, 335), (690, 385), (650, 420)]
save('expl.10.0', beads([(50 + k * 23.5, 300 + 40 * math.sin(k * .8)) for k in range(15)]), arrow(415, 300, 475, 300), beads(fold_), big(210, 440, 'a chain of amino acids', 28), big(600, 490, 'folded into a protein', 28), big(400, 555, 'each bead is one amino acid', 27))
def strand(ph, c, x0=60, x1=740, y=270, A=52):
    return [(x, y + A * math.sin(2 * math.pi * (x - x0) / 230 + ph), math.cos(2 * math.pi * (x - x0) / 230 + ph), c) for x in range(x0, x1 + 1, 10)]
segs = []
for ph, c in ((0, '#e8593b'), (2.094, '#e8a317'), (4.189, '#4aa37a')):
    s = strand(ph, c); segs += [(s[i][2], s[i], s[i + 1]) for i in range(len(s) - 1)]
b = ''
for z, p, q in sorted(segs, key=lambda t: t[0]): b += f'<line x1="{p[0]}" y1="{p[1]:.1f}" x2="{q[0]}" y2="{q[1]:.1f}" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><line x1="{p[0]}" y1="{p[1]:.1f}" x2="{q[0]}" y2="{q[1]:.1f}" stroke="{p[3]}" stroke-width="23" stroke-linecap="round"/>'
save('expl.10.1', b, big(400, 120, 'collagen', 36), big(400, 430, 'three chains wound together like a rope', 30))
def ang(x, y, r, a1, a2): p, q = at(x, y, r, a1), at(x, y, r, a2); return path(f'M{p[0]:.1f},{p[1]:.1f} A{r},{r} 0 0 1 {q[0]:.1f},{q[1]:.1f}', w=5, col='#b3261e')
save('expl.11.0', mol(210, 250, [('H', -110, 0), ('O', 0, 0), ('H', 110, 0)], [(0, 1, 1), (1, 2, 1)], 1.2), line([(185, 105), (235, 155)], 9, 'stroke="#b3261e"'), line([(235, 105), (185, 155)], 9, 'stroke="#b3261e"'), water(590, 200, 1.5, d=112), ang(590, 200, 88, 38, 142), big(590, 335, '104°', 32, '#b3261e'), big(210, 440, 'not straight', 31), big(590, 440, 'bent, like a wide V', 31), big(590, 480, 'a square corner is 90°', 26))
b = f'<ellipse cx="400" cy="230" rx="140" ry="130" fill="#cfe0f7"/>' + water(400, 230, 1.9, d=105)
for k in (38, 142):
    for o in (-7, 7): x, y = at(400, 230, 100, k + o); b += E_(x, y, 13)
save('expl.11.1', b, minus(400, 130), plus(158, 405), plus(642, 405), big(620, 130, 'a little minus', 29), big(400, 470, 'the hydrogen end is a little plus', 29), big(400, 545, 'the shared electrons stay closer to the oxygen', 29))
save('expl.11.2', mol(205, 250, [('H', -110, 0), ('O', 0, 0), ('H', 110, 0)], [(0, 1, 1), (1, 2, 1)], 1.1), plus(84, 190), plus(326, 190), minus(205, 176), water(600, 210, 1.3, d=90), minus(600, 128), plus(468, 335), plus(732, 335), big(205, 400, 'if it were straight:', 28), big(205, 436, 'plus on both sides', 28), big(600, 400, 'the real one: minus on', 28), big(600, 436, 'one side, plus on the other', 28))
w1 = water(250, 300, 1.25, 0, d=88); hx, hy = at(250, 300, 110, 52); w1x = at(250, 300, 110, -52)
save('expl.12.0', water(210, 300, 1.25, 52, d=88), water(545, 300, 1.25, 20, d=88), dots(354, 300, 498, 300, '#b3261e'), plus(320, 245), minus(500, 232), big(427, 350, 'pull', 32, '#b3261e'), big(400, 500, 'the plus side of one water molecule', 29), big(400, 538, 'pulls the minus side of the next', 29))
b = f'<rect x="0" y="190" width="800" height="410" fill="{WATER}"/>' + line([(0, 190), (800, 190)], 4)
for r in range(5):
    for c in range(9):
        x, y = 60 + c * 86 + (r % 2) * 20, 222 + r * 78; b += circ(x, y, 20, WHITE if (r, c) not in ((0, 2), (2, 6)) else AMB)
def rays(x, y, D): return ''.join(arrow(*at(x, y, 24, d), *at(x, y, 66, d), 6, '#b3261e') for d in D)
save('expl.12.1', b, rays(232, 222, (0, 45, 90, 135, 180)), rays(576, 378, range(0, 360, 45)), big(232, 90, 'at the top: no pull upwards,', 27), big(232, 124, 'only sideways and down', 27), rect(480, 480, 300, 76, '#fff6e0', 8), big(630, 512, 'inside: pulled the', 25), big(630, 543, 'same on all sides', 25), arrow(232, 138, 232, 192, 4), big(620, 90, 'each ball is one', 25), big(620, 120, 'water molecule', 25))
b = ''.join(circ(x, y, 15, WHITE) for x, y in ((190, 385), (245, 385), (300, 385), (355, 385), (410, 385), (465, 385), (520, 385), (575, 385), (620, 385), (280, 340), (340, 335), (400, 335), (460, 335), (520, 340)))
save('expl.12.2', table(450), coin(400, 424, 270), dome(400, 424, 255, 190), b, ''.join(arrow(*p, 7, '#b3261e') for p in ((340, 268, 385, 282), (460, 268, 415, 282), (225, 322, 262, 342), (575, 322, 538, 342))), big(400, 210, 'the skin pulls inwards', 31, '#b3261e'), big(400, 520, 'and keeps the water from falling off', 30))
save('expl.13.0', soap(190, 260, 0, 2, 220), arrow(190, 380, 190, 310, 5), big(190, 420, 'head:', 31), big(190, 458, 'pulled by water', 28), arrow(460, 380, 460, 300, 5), big(480, 420, 'tail:', 31), big(480, 458, 'not pulled by water,', 28), big(480, 494, 'mixes with oil', 28), big(400, 110, 'one soap molecule', 33))
b = f'<rect x="0" y="260" width="800" height="340" fill="{WATER}"/>' + line([(0, 260), (800, 260)], 4)
for c in range(9):
    for r in range(3): b += circ(62 + c * 86, 365 + r * 75, 20, WHITE)
for c in range(10): b += soap(25 + c * 86, 282, -90 + (c % 3 - 1) * 8, 1, 100)
save('expl.13.1', b, big(400, 80, 'tails stick out of the water', 30), rect(215, 540, 370, 48, '#fff6e0', 8), big(400, 573, 'white balls: water molecules', 25))
b = circ(400, 290, 92, '#f6cf55') + ''.join(soap(*at(400, 290, 145, k * 22.5), k * 22.5 + 180, 1, 62) for k in range(16))
save('expl.13.2', f'<rect width="800" height="600" fill="{WATER}"/>', b, circ(400, 290, 36, '#f6cf55').replace('class="o"', ''), big(400, 300, 'oil', 32), big(170, 170, 'heads stay', 28), big(170, 204, 'in the water', 28), big(640, 170, 'tails go', 28), big(640, 204, 'into the oil', 28), big(400, 530, 'the drop of oil floats away with the water', 30))
b = ''; R = random.Random(8)
for x, y in ((80, 130), (160, 110), (245, 130), (320, 120), (105, 205), (195, 195), (285, 205), (70, 280), (155, 280), (240, 285), (325, 280), (110, 360), (200, 365), (290, 355)): b += water(x, y, .42, R.uniform(0, 360), False)
P = [at(595, 245, 125, -90 + 60 * k) for k in range(6)]
for k in range(6):
    p, q = P[k], P[(k + 1) % 6]; d = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])); h = at(*p, 50, d); b += dashed([h, at(*q, 20, d + 180)], '#3f6fbf', 5) + water(*p, .55, d - 52, False)
save('expl.14.0', pan(20, 65, 360, 360, '#eaf6fc').replace('fill="#eaf6fc"', 'fill="#eaf6fc"'), b, big(595, 255, 'empty space', 27), big(200, 475, 'liquid water:', 29), big(200, 511, 'crowded and moving', 28), big(595, 475, 'ice: held in rings', 29), big(595, 511, 'with space in between', 28))
def fish(x, y, s=1, f='#e8894a'): return path(f'M{x},{y} q{40 * s},{-34 * s} {80 * s},0 l{28 * s},{-20 * s} v{40 * s} l{-28 * s},{-20 * s} q{-40 * s},{34 * s} {-80 * s},0 z', f) + dot(x + 18 * s, y - 4 * s, 4)
save('expl.14.1', poly([(0, 200), (150, 60), (280, 200), (430, 40), (600, 200), (720, 90), (800, 170), (800, 210), (0, 210)], '#c9cfdd'), f'<rect x="0" y="200" width="800" height="400" fill="#7fc0e6"/>', rect(-10, 200, 820, 70, '#eef8fd', 2), big(400, 247, 'ice, lighter than the water, on top', 29), fish(180, 400), fish(480, 440, 1.1, '#b9c94a'), fish(330, 330, .8), big(400, 545, 'about 4 °C at the bottom of a deep lake', 30))
b = ''
for r in range(5):
    for c in range(7): na = (r + c) % 2; b += circ(190 + c * 70, 110 + r * 70, 22 if na else 37, '#f0b27a' if na else '#8cc47a')
save('expl.15.0', b, circ(190, 500, 22, '#f0b27a'), big(310, 510, 'sodium (plus)', 28), circ(470, 502, 32, '#8cc47a'), big(632, 510, 'chlorine (minus)', 28), big(400, 562, 'the same pattern goes on in every direction', 28))
b = pan(20, 90, 240, 320) + pan(280, 90, 240, 320) + pan(540, 90, 240, 320)
for r in range(5):
    for c in range(4): b += circ(58 + c * 54 + (r % 2) * 0, 130 + r * 60, 23, '#d98a4e')
R = random.Random(5); b += ''.join(dot(R.uniform(35, 245), R.uniform(105, 395), 6, '#3f6fbf') for _ in range(26))
G = {(r, c): (325 + c * 50, 135 + r * 57) for r in range(5) for c in range(4)}
b += ''.join(stick(*G[r, c], *G[q], 1, .8, '#8a93a6') for r, c in G for q in ((r + 1, c), (r, c + 1)) if q in G) + ''.join(circ(*p, 15, DARK) for p in G.values())
b += ''.join(circ(x, y, 19, '#b99ae0') + arrow(*at(x, y, 23, a), *at(x, y, 54, a), 4, '#7b8190') for x, y, a in ((590, 140, 30), (710, 190, 100), (600, 260, 200), (690, 320, 290), (600, 360, 330)))
save('expl.15.1', b, big(140, 455, 'copper', 31), big(400, 455, 'diamond', 31), big(660, 455, 'argon gas', 31), big(140, 492, 'blue dots: electrons', 24), big(140, 522, 'that move about', 24), big(400, 492, 'every atom joined', 24), big(400, 522, 'to four others', 24), big(660, 492, 'single atoms', 24), big(400, 575, 'drawn flat, the real patterns go in all directions', 25))
save('expl.16.1', f'<text x="135" y="270" text-anchor="middle" style="font:700 92px sans-serif;fill:{INK}">H<tspan font-size="54" dy="18">2</tspan><tspan dy="-18">O</tspan></text>', water(400, 210, 1.2), circ(605, 285, 46, WHITE), circ(725, 285, 46, WHITE), circ(665, 215, 72, RED), big(135, 400, 'letters', 30), big(400, 400, 'balls and sticks', 30), big(665, 400, 'balls that overlap', 30), big(135, 440, 'what is in it', 25), big(400, 440, 'what is joined', 25), big(665, 440, 'the room it takes', 25), big(400, 530, 'three models of the same molecule', 30))
save('expl.16.0', water(400, 150, 1.3), rect(25, 320, 360, 250, '#e3f2dc', 12), rect(415, 320, 360, 250, '#fbe3dc', 12), big(205, 362, 'true', 32, TEAL), big(595, 362, 'left out or wrong', 32, '#b3261e'), *[big(205, 412 + k * 44, t, 26) for k, t in enumerate(('which atoms are in it', 'what is joined to what', 'the bent shape'))], *[big(595, 412 + k * 44, t, 26) for k, t in enumerate(('real atoms have no colour', 'a join isn’t a stick', 'it never stops moving'))])
save('expl.17.0', water(190, 230, 1.4, d=88), cloud(600, 220, 330, 42, 3), cloud(540, 290, 90, 26, 4), cloud(660, 290, 90, 26, 5), circ(600, 215, 12, RED), circ(515, 300, 9, WHITE), circ(685, 300, 9, WHITE), big(190, 430, 'drawn with two joins', 29), big(600, 430, 'one cloud of electrons', 29), big(600, 466, 'round three centres', 29), big(400, 540, 'the purple dots show where the electrons may be', 27))
save('expl.17.1', pan(20, 60, 365, 380), pan(415, 60, 365, 380), water(90, 210, .85, 52), water(290, 215, .85, 90), arrow(190, 155, 265, 155, 5, '#b3261e'), big(215, 120, 'one hydrogen', 24), big(200, 385, 'before', 30), mol(500, 210, [('O', 0, 0), ('H', *at(0, 0, 80, 104))], [(0, 1, 1)], .9), mol(680, 215, [('O', 0, 0), ('H', *at(0, 0, 80, 38)), ('H', *at(0, 0, 80, 142)), ('H', *at(0, 0, 80, -90))], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], .9), big(597, 385, 'after', 30), big(400, 500, 'for a moment one molecule has one hydrogen', 28), big(400, 536, 'and the other has three', 28))
b = rect(20, 220, 130, 80, '#7b8190', 10) + big(85, 270, 'X-rays', 27, WHITE) + line([(150, 260), (250, 260)], 7, f'stroke="{PURP}"') + poly([(255, 260), (290, 210), (335, 225), (345, 285), (300, 315)], '#cfe8f5') + rect(480, 110, 120, 300, '#1d1b2e', 8)
for a in (-2, -1, 0, 1, 2):
    for c in (-1, 0, 1): b += dot(540 + c * 34, 260 + a * 55, 8 - abs(a) - abs(c), '#fff6e0')
    b += line([(345, 260), (480, 260 + a * 55)], 3, f'stroke="{PURP}"')
save('expl.18.0', b, arrow(615, 260, 660, 260), water(730, 230, .65), big(300, 365, 'crystal', 28), big(540, 450, 'pattern', 28), big(540, 484, 'of spots', 28), big(725, 340, 'where the', 26), big(725, 372, 'atoms are', 26), big(400, 555, 'the spots, and a lot of sums, tell where the atoms are', 28))
hx6 = [at(210, 240, 110, -90 + k * 60) for k in range(6)]
save('expl.18.1', ''.join(stick(*hx6[k], *hx6[(k + 1) % 6], 1, 1.1) for k in range(6)), ''.join(ball(x, y, 'C') for x, y in hx6), stick(480, 250, 720, 250, 1, 1.1), ''.join(ball(x, 250, 'C') for x in (500, 568, 636, 704)), big(210, 430, 'from above', 31), big(600, 430, 'from the side', 31), big(400, 520, 'six carbon atoms in a ring, and the ring is flat', 29))
def gas(x, fn, t, n=3): return rect(x, 130, 120, 210, '#eaf6fc', 10) + ''.join(fn(x + 60, 175 + k * 62, .55 if fn is not water else .42, *(() if fn is not water else (90, False))) for k in range(n)) + big(x + 60, 380, t, 26)
save('expl.19.0', gas(20, lambda x, y, s: h2(x, y, s, False), 'hydrogen'), gas(155, lambda x, y, s: h2(x, y, s, False), 'hydrogen'), gas(315, lambda x, y, s: o2(x, y, s, False), 'oxygen'), gas(525, water, 'steam'), gas(660, water, 'steam'), big(295, 250, '+', 40), arrow(450, 240, 512, 240), big(400, 455, 'Every jar holds the same number of molecules.', 28), big(400, 495, 'Two jars and one jar make two jars of steam,', 28), big(400, 535, 'so each oxygen molecule must split in two.', 28))
Z = [(70, 420), (130, 360), (105, 300), (190, 270), (160, 200), (250, 230), (290, 170), (330, 260), (420, 290)]
R = random.Random(2); b = line(Z, 5, 'stroke="#b3261e"') + circ(460, 290, 48, '#8a5a34')
for k in range(14): a = k * 25.7 + R.uniform(-6, 6); p, q = at(460, 290, 150, a), at(460, 290, 92, a); b += circ(*p, 9, WHITE) + arrow(*at(460, 290, 136, a), *q, 3, '#4aa3df')
save('expl.19.1', b, big(460, 299, 'speck', 26, WHITE), big(190, 480, 'its zigzag path', 28, '#b3261e'), big(590, 480, 'water molecules hit it', 28), big(590, 512, 'from all sides', 28), big(400, 570, 'not to scale: a speck is far bigger than a molecule', 25))
b = ''
for x, sh in ((130, 't'), (400, 'r'), (670, 's')):
    notch = {'t': f'L{x - 35},330 L{x},385 L{x + 35},330', 'r': f'H{x - 35} A35,35 0 0 0 {x + 35},330', 's': f'H{x - 32} V380 H{x + 32} V330'}[sh]
    b += path(f'M{x - 90},330 {notch} H{x + 90} V430 H{x - 90} Z', '#f0c9a8')
save('expl.20.0', b, circ(400, 305, 33, GREEN).replace('305', '328'), circ(270, 170, 33, GREEN), circ(520, 130, 33, GREEN), arrow(290, 205, 368, 290, 4), big(400, 80, 'scent molecules in the air', 29), big(130, 475, 'no', 30), big(400, 475, 'fits', 30, TEAL), big(670, 475, 'no', 30), big(400, 545, 'three kinds of sensor in the nose', 29))
def leafp(x, y, s, bite=False):
    return path(f'M{x},{y} C{x - 90 * s},{y - 60 * s} {x - 60 * s},{y - 190 * s} {x},{y - 220 * s} C{x + 60 * s},{y - 190 * s} {x + 90 * s},{y - 60 * s} {x},{y} Z', '#6fb35a') + line([(x, y + 90 * s), (x, y - 190 * s)], 5) + (dot(x + 70 * s, y - 120 * s, 26 * s, '#fff6e0') + dot(x + 64 * s, y - 80 * s, 20 * s, '#fff6e0') if bite else '')
save('expl.20.1', table(470), leafp(180, 400, 1.15, True), leafp(620, 400, 1.15), ''.join(circ(250 - 8 - k * 19, 250 + 6 * (k % 2), 13, '#c9d94a') for k in range(5)).replace('fill="#c9d94a"', 'fill="#c9d94a"'), ''.join(circ(300 + k * 42, 230 - 34 * math.sin(k), 10, AMB) for k in range(6)), arrow(330, 130, 500, 130), big(410, 100, 'molecules in the air', 28), big(180, 530, 'chewed by a caterpillar', 27), big(620, 530, 'this plant gets ready', 27))
b = dome(570, 400, 190, 190); R = random.Random(6)
for r, n in ((375, 10), (335, 9), (295, 7)):
    for c in range(n): b += water(570 + (c - (n - 1) / 2) * 35, r, .2, R.uniform(0, 360), False)
save('expl.21.0', table(424), water(150, 250, 1.2), coin(570, 400, 200), b, big(150, 480, 'one molecule:', 29), big(150, 516, 'not wet, no skin', 27), big(570, 480, 'very many molecules:', 29), big(570, 516, 'wet, with a skin and a dome', 27))
save('expl.22.0', rect(-10, -10, 820, 440, '#1d2140', 0), ''.join(dot(random.Random(k).uniform(10, 790), random.Random(k + 50).uniform(10, 400), 2.5, '#fff6e0') for k in range(50)), f'<ellipse cx="220" cy="170" rx="190" ry="110" fill="#4a3f6b"/>', water(160, 150, .5, 30, False), co2(300, 210, .4), h2(270, 110, .5, False), ''.join(path(f'M{400 + k * 45},{170 + k * 22} q14,26 -4,56', w=5, col='#ffd75e') for k in range(4)), table(430), line([(672, 385), (640, 455), (704, 455), (672, 385)], 5), path('M610,300 Q625,400 735,395 Z', '#d6dae3'), line([(672, 347), (700, 312)], 4, 'stroke="#fff6e0"'), big(700, 290, 'radio dish', 25, '#fff6e0'), big(220, 320, 'a cold cloud of gas', 27, '#fff6e0'), big(520, 130, 'radio waves', 27, '#ffd75e'), big(400, 510, 'each kind of molecule sends out its own radio waves', 28), big(400, 546, 'as it spins', 28))
save('expl.22.1', pan(20, 60, 370, 400, '#1d2140'), pan(410, 60, 370, 400, '#1d2140'), circ(150, 330, 85, '#b0663c'), poly([(300, 120), (335, 130), (345, 165), (312, 180), (285, 155)], '#cfe8f5'), arrow(285, 180, 215, 255, 6, '#ffd75e'), circ(595, 270, 110, '#b0663c'), ''.join(drip(x, y, .9) for x, y in ((540, 230), (600, 200), (650, 250), (560, 300), (615, 290), (600, 345), (520, 275))), big(205, 505, 'water came later,', 28), big(205, 540, 'from farther out', 28), big(595, 505, 'water was in the rock', 28), big(595, 540, 'from the start', 28))

# ---------- steps ----------
save('setup.e1.0', table(440), cup(70, 220, 180, 220, .5, lab='plain'), cup(550, 220, 180, 220, .5, '#d5ecd0', 'soapy'), coin(400, 418, 80), bottle(440, 150, .9), big(400, 530, 'one clean, dry coin and two cups', 30))
save('setup.e1.1', table(470), coin(400, 446, 200), dome(400, 446, 90, 26), dropper(400, 372), line([(480, 372), (480, 440)], 4), line([(468, 372), (492, 372)], 4), line([(468, 440), (492, 440)], 4), big(570, 415, 'about 1 cm', 27), big(160, 300, 'count:', 30), big(160, 340, '1, 2, 3 …', 34, '#b3261e'), big(400, 550, 'one drop at a time, in the middle of the coin', 29))
save('setup.e1.2', table(470), cup(80, 250, 180, 220, .5, '#d5ecd0', 'soapy'), coin(520, 446, 170), dropper(520, 380), big(520, 130, 'same coin, same dropper, same height', 27), big(400, 550, 'the coin is washed and dried first', 29))
T = [(60, 110), (340, 110), (480, 110), (620, 110), (740, 110)]
save('setup.e1.3', rect(60, 90, 680, 240, WHITE, 4), *[line([(x, 90), (x, 330)], 3) for x in (270, 427, 584)], *[line([(60, y), (740, y)], 3) for y in (170, 250)], big(165, 140, 'drops held', 27), *[big(x, 140, t, 27) for x, t in ((348, 'try 1'), (505, 'try 2'), (662, 'try 3'))], big(165, 220, 'plain water', 27), big(165, 300, 'soapy water', 27), circ(190, 430, 24, WHITE), circ(240, 430, 24, WHITE), circ(290, 430, 24, WHITE), *[arrow(a, 430, c, 430, 5, '#b3261e') for a, c in ((196, 214), (284, 266))], big(560, 425, 'water molecules pull', 28), big(560, 460, 'on each other', 28), big(400, 550, 'Which row has the bigger numbers?', 30))
save('setup.e1.4', rect(110, 150, 580, 300, '#d6dae3', 40), rect(160, 190, 480, 220, '#eef1f6', 30), oval(400, 320, 34, 16, '#7b8190'), cup(200, 120, 110, 150, 0), cup(480, 120, 110, 150, 0), path('M400,60 v60 h-50 v36', w=16, col='#7b8190'), path('M350,165 V300', w=8, col='#6bb8e6'), big(400, 530, 'rinse the cups and the coin', 30))
save('setup.e2.0', table(430), *[''.join(stick(x, 260, *at(x, 260, 92, d)) for d in D) + ball(x, 260, e, 1.3) + big(x, 400, t, 28) + big(x, 480, n, 27) for x, e, D, t, n in ((140, 'H', (-90,), '1 stick', 'roll 6 balls'), (400, 'O', (-142, -38), '2 sticks', 'roll 1 ball'), (660, 'C', (-90, 0, 90, 180), '4 sticks', 'roll 2 balls'))], big(140, 90, 'hydrogen', 30), big(400, 90, 'oxygen', 30), big(660, 90, 'carbon', 30))
save('setup.e2.1', table(430), water(210, 210, 1.3), ch4(570, 240, 1.2), big(210, 490, 'water', 32), big(570, 490, 'methane', 32), big(400, 560, 'count the sticks on every ball', 28))
save('setup.e2.2', table(430), oval(400, 300, 330, 120, '#e6e9f0'), oval(400, 300, 270, 92, '#f7f8fb'), ball(300, 270, 'C', 1.1), ball(400, 265, 'C', 1.1), ball(500, 270, 'O', 1.1), *[ball(215 + k * 74, 340, 'H', 1.1) for k in range(6)], *[line([(600 + k * 14, 385), (650 + k * 14, 415)], 6, f'stroke="{STICK}"') for k in range(8)], big(400, 110, 'How can you join all nine?', 34), big(400, 510, '8 sticks, and no ball left over', 30))
save('setup.e2.3', table(430), iso(20, False), big(200, 490, 'ethanol', 32), big(600, 490, 'dimethyl ether', 32), big(200, 110, '9 balls, 8 sticks', 28), big(600, 110, '9 balls, 8 sticks', 28))
save('setup.e2.4', table(430), water(200, 210, 1.3), cloud(590, 190, 300, 44, 3), cloud(525, 265, 90, 26, 4), cloud(655, 265, 90, 26, 5), circ(590, 185, 11, RED), circ(510, 275, 9, WHITE), circ(670, 275, 9, WHITE), big(200, 490, 'the clay model', 30), big(590, 490, 'closer to the real one:', 28), big(590, 526, 'a cloud, always moving', 28))
save('setup.a1.0', tablet(), plate(), pepper(70, 3), big(400, 80, 'still water, and a little pepper', 31))
save('setup.a1.1', tablet(), plate(cy=380), pepper(70, 3, cy=380), finger(400, 385, True), bottle(660, 90, 1), arrow(470, 300, 420, 375, 4), big(200, 110, 'a tiny dot of soap', 29), big(200, 144, 'on your fingertip', 29))
b = plate(205, 330, 185, 130, '#eef1f6') + plate(600, 330, 180, 130) + pepper(40, 5, 600, 330, 130, 85)
save('setup.a1.2', tablet(), b, path('M205,70 v60', w=18, col='#7b8190'), path('M205,135 V320', w=9, col='#6bb8e6'), arrow(400, 200, 470, 200), big(205, 520, 'rinse the soap away', 29), big(600, 520, 'fresh water, fresh pepper', 28))
def bowl(cx=400, y=250, w=270): return path(f'M{cx - w},{y} H{cx + w} Q{cx + w * .8},{y + 210} {cx},{y + 215} Q{cx - w * .8},{y + 210} {cx - w},{y} Z', WATER)
def clip(x, y, s=1): return path(f'M{x - 60 * s},{y + 8 * s} h{100 * s} a{14 * s},{14 * s} 0 0 0 0,{-28 * s} h{-118 * s} a{20 * s},{20 * s} 0 0 0 0,{40 * s} h{104 * s}', w=6, col='#6b7280')
save('setup.a2.0', bowl(), rect(300, 236, 200, 12, WHITE, 3), clip(400, 222), line([(560, 90), (488, 228)], 9, 'stroke="#7b8190"'), big(620, 80, 'fork', 28), arrow(200, 150, 340, 215, 4), big(160, 135, 'steel clip', 28), arrow(112, 330, 306, 246, 4), big(62, 345, 'tissue', 28), big(400, 540, 'push only the tissue down', 30))
save('setup.a2.1', bowl(), clip(300, 250).replace('250', '250'), finger(610, 250, True), big(300, 120, 'clip', 28), arrow(300, 135, 300, 210, 4), big(718, 150, 'soap, far', 25), big(718, 182, 'from the clip', 25), big(400, 540, 'look from the side, then touch', 30))
def ruler(x, y0, y5): return rect(x, y5 - 90, 42, y0 - y5 + 90, '#f6d26b', 3) + ''.join(line([(x + 42, y0 - (y0 - y5) * k / 5), (x + 24, y0 - (y0 - y5) * k / 5)], 3) for k in range(7)) + big(x - 20, y5 + 9, '5', 26)
save('setup.a3.0', table(470), ruler(190, 468, 268), cup(290, 200, 220, 270, .75), line([(292, 268), (508, 268)], 6, 'stroke="#b3261e"'), big(630, 276, 'mark at 5 cm', 28, '#b3261e'), big(400, 540, 'water up to the mark', 30))
save('setup.a3.1', table(470), ruler(190, 468, 268), path('M290,200 L316,468 H484 L510,200 Z', '#dbe7ee'), line([(292, 268), (508, 268)], 6, 'stroke="#b3261e"'), big(400, 385, '?', 90), cup(590, 300, 170, 168, .7), big(675, 265, 'float a piece', 26), big(630, 200, 'the mark', 26, '#b3261e'), arrow(580, 210, 515, 262, 4, '#b3261e'), big(400, 540, 'where is the top of the ice now?', 30))
mag = lambda x, y, r=95: line([(x + r * .7, y + r * .7), (x + r * 1.5, y + r * 1.5)], 20, 'stroke="#8a5a34"') + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#dff1fa" fill-opacity=".55" style="stroke-width:9"/>'
def grains(cx, cy, n, sd, f=WHITE): R = random.Random(sd); return ''.join(dot(round(R.gauss(cx, 60), 1), round(R.gauss(cy, 22), 1), 4, f) for _ in range(n))
save('setup.a4.0', oval(380, 380, 320, 130, '#2b3050'), grains(380, 380, 90, 2), mag(430, 300), big(400, 90, 'a pinch of salt on a dark plate', 30), big(400, 565, 'look at one grain', 30))
save('setup.a4.1', oval(215, 260, 190, 90, '#2b3050'), oval(585, 260, 190, 90, '#2b3050'), grains(215, 260, 60, 2), grains(585, 260, 60, 9), big(215, 120, 'salt', 31), big(585, 120, 'sugar', 31), rect(115, 390, 200, 130, WHITE, 4), rect(485, 390, 200, 130, WHITE, 4), big(215, 470, 'draw a grain', 26), big(585, 470, 'draw a grain', 26))
b = ''
for r in range(4):
    for c in range(4): na = (r + c) % 2; b += circ(430 + c * 62, 190 + r * 62, 19 if na else 32, '#f0b27a' if na else '#8cc47a')
save('setup.a4.2', poly([(80, 230), (150, 180), (270, 180), (200, 230)], '#fbfcff') + poly([(80, 230), (200, 230), (200, 360), (80, 360)], WHITE) + poly([(200, 230), (270, 180), (270, 310), (200, 360)], '#d9dfec'), dashed([(200, 260), (395, 165)]), dashed([(200, 340), (395, 405)]), b, big(175, 420, 'one grain', 30), line([(620, 190), (690, 160)], 3), big(725, 135, 'sodium', 26), line([(622, 252), (690, 290)], 3), big(725, 322, 'chlorine', 26), big(523, 460, 'the atoms inside, in rows', 29), big(400, 540, 'not to scale: real atoms are far too small to see', 26))
save('setup.c1.0', table(470), cup(300, 210, 200, 260, .5), rect(286, 196, 228, 30, '#f3b6c2', 6), line([(300, 234), (500, 234)], 9, 'stroke="#c2352b"'), arrow(620, 190, 522, 205, 4), big(690, 185, 'cloth', 28), arrow(620, 260, 512, 238, 4), big(708, 275, 'rubber band', 25), big(150, 385, 'half full', 28), big(400, 540, 'pull the cloth tight', 30))
def holes(x, n, t):
    b = rect(x, 180, 200, 200, WHITE, 4); d = 200 / n
    return b + ''.join(line([(x + d * k, 180), (x + d * k, 380)], 5, 'stroke="#9a6a8a"') + line([(x, 180 + d * k), (x + 200, 180 + d * k)], 5, 'stroke="#9a6a8a"') for k in range(1, n)) + big(x + 100, 430, t, 28)
save('setup.c1.1', holes(40, 16, 'fine cloth'), holes(300, 8, 'muslin'), holes(560, 4, 'net'), big(400, 110, 'the threads and holes, seen close', 30), arrow(150, 490, 650, 490, 6), big(400, 545, 'test from small holes to big holes', 30))
save('setup.c1.2', table(470), cup(200, 230, 200, 240, .5), drip(300, 200, 1.1, GREEN), bottle(330, 60, 1), rect(480, 380, 200, 60, '#f3b6c2', 6), big(580, 350, 'the cloth that held', 27), big(400, 540, 'one drop of soap, then try again', 30))
save('setup.p1.0', h2(200, 130, 1.2), o2(570, 130, 1.2), n2(200, 330, 1.2), water(570, 300, 1.1), big(200, 220, 'hydrogen, H₂', 29), big(570, 220, 'oxygen, O₂', 29), big(200, 420, 'nitrogen, N₂', 29), big(570, 430, 'water, H₂O', 29), big(400, 530, 'the sticks on each ball: H 1, O 2, N 3', 28))
save('setup.p1.1', co2(180, 180, 1.1), ch4(580, 190, 1), nh3(390, 400, 1), big(180, 270, 'carbon dioxide, CO₂', 27), big(580, 335, 'methane, CH₄', 27), big(390, 545, 'ammonia, NH₃', 27))
save('setup.p1.2', chain(400, 190, 'CCC', 1.1), big(400, 345, 'propane, C₃H₈', 30), *[ball(140 + k * 75, 430, 'C', .8) for k in range(4)], *[ball(455 + k * 52 if k < 5 else 455 + (k - 5) * 52, 410 if k < 5 else 460, 'H', .8) for k in range(10)], big(400, 545, 'two shapes of butane: find them with these', 29))
b = table(420) + ''.join(rect(x, 350, 120, 64, WHITE, 4) + line([(x + 20, 372), (x + 100, 372)], 4) + line([(x + 20, 392), (x + 80, 392)], 4) for x in (40, 240, 440, 640))
save('setup.p1.3', b, water(100, 250, .8), ch4(300, 245, .7), co2(500, 270, .7), nh3(700, 230, .8), big(400, 100, 'the Molecule Museum', 36), big(400, 500, 'a card in front of each model', 30))
def card(x, y, w, h, t, c): return rect(x, y, w, h, WHITE, 8) + rect(x + 6, y + 6, w - 12, 12, c, 3) + big(x + w / 2, y + h * .68, t, 24)
save('setup.g1.0', *[card(25 + c * 127, 100 + r * 98, 114, 86, 'Formula' if (r * 5 + c * 3) % 2 else 'Clue', RED if (r * 5 + c * 3) % 2 else BLUE) for r in range(4) for c in range(6)], big(400, 60, '24 cards, fronts up', 32), big(400, 550, 'don’t look at the backs yet', 29))
save('setup.g1.1', rect(90, 130, 260, 180, WHITE, 12), rect(450, 130, 260, 180, WHITE, 12), big(220, 235, 'H₂O', 56), big(580, 200, 'one oxygen joined', 26), big(580, 235, 'to two hydrogens', 26), arrow(220, 330, 220, 390), arrow(580, 330, 580, 390), rect(120, 400, 200, 110, '#f6d26b', 12), rect(480, 400, 200, 110, '#f6d26b', 12), big(220, 468, 'Pair 1', 36), big(580, 468, 'Pair 1', 36), big(400, 85, 'say why, then turn both over', 31), big(400, 565, 'same number: keep them', 29, TEAL))
save('setup.g1.2', *[rect(60 + k * 12, 230 - k * 12, 200, 130, '#f6d26b', 10) for k in range(5)], big(200, 430, 'your pairs', 30), rect(430, 180, 140, 110, WHITE, 8), rect(600, 180, 140, 110, WHITE, 8), big(500, 245, 'O₃', 42), big(670, 245, 'clue', 30), big(585, 340, 'a pair you missed', 30), big(585, 380, 'say why they match', 28), big(400, 540, 'choose one and explain it', 30))
def clay(four_): return rect(40, 60, 720, 480, '#f0d9a8', 24) + ''.join(circ(x, y, r, f) for x, y, r, f in ((150, 180, 52, DARK), (290, 180, 48, RED), (420, 180, 34, WHITE)) + (((540, 180, 48, BLUE),) if four_ else ())) + big(290, 275, 'clay in ' + ('four' if four_ else 'three') + ' colours', 28) + ''.join(line([(110 + k * 24, 340), (130 + k * 24, 410)], 8, f'stroke="{STICK}"') for k in range(9)) + big(215, 465, 'half toothpicks', 28)
save('flow.e2', clay(False), oval(560, 380, 150, 62, '#d6dae3'), oval(560, 380, 105, 40, '#eef1f6'), big(560, 490, 'a plate', 28))
save('flow.p1', clay(True), rect(450, 330, 110, 80, WHITE, 5), rect(475, 350, 110, 80, WHITE, 5), line([(650, 330), (700, 430)], 12, f'stroke="{BLUE}"'), big(590, 480, 'cards and a pen', 28))

# ---------- flashcards, spotted, story, roots ----------
save('term.9', cloud(330, 290, 260, 75, 7), NUC(330, 290, 30), E_(450, 190, 22), arrow(590, 170, 480, 186, 4), big(680, 165, 'electron', 30), arrow(590, 310, 372, 295, 4), big(685, 320, 'centre', 30), big(400, 530, 'the dots show where the electron may be', 28))
save('term.13', plus(190, 180), minus(330, 180), arrow(216, 180, 244, 180, 5), arrow(304, 180, 276, 180, 5), big(560, 190, 'plus and minus pull', 29), plus(210, 310), plus(310, 310), arrow(184, 310, 130, 310, 5), arrow(336, 310, 390, 310, 5), big(590, 320, 'plus and plus push', 29), minus(210, 430), minus(310, 430), arrow(184, 430, 130, 430, 5), arrow(336, 430, 390, 430, 5), big(590, 440, 'minus and minus push', 29))
save('term.22', h2(150, 150), h2(150, 240), o2(150, 360), arrow(270, 260, 430, 260), water(590, 150), water(590, 340), big(150, 460, '2 hydrogen', 28), big(150, 494, 'and 1 oxygen', 28), big(590, 494, '2 water', 28), big(400, 560, 'the same atoms, joined in a new way', 29))
save('term.39', table(470), circ(250, 290, 130, '#d9e6f2'), circ(250, 290, 100, '#fff6e0'), *[arrow(*at(250, 290, 40, a), *at(250, 290, 92, a), 6, '#b3261e') for a in range(0, 360, 45)], big(570, 260, 'the air inside a tyre', 29), big(570, 298, 'pushes on every part', 29), big(570, 336, 'of its wall', 29), big(400, 540, 'pressure', 32))
save('term.42', ring(330, 290, 180), NUC(330, 290, 40), *[E_(*at(330, 290, 180, a), 18) for a in (-50, 130)], arrow(590, 290, 385, 290, 4), big(680, 299, 'nucleus', 32), big(330, 530, 'the centre of an atom, with plus charge', 29), big(330, 566, 'not to scale', 24))
save('spot.3', cup(100, 110, 440, 400, .75), rect(240, 195, 150, 150, '#f2fafe', 10), line([(120, 210), (240, 210)], 3), arrow(590, 150, 400, 202, 4), big(690, 145, 'a little above', 26), arrow(590, 330, 400, 295, 4), big(690, 330, 'most of it', 26), big(690, 362, 'under water', 26), big(400, 568, 'an ice cube in a glass', 29))
b = table(470) + rect(130, 360, 450, 90, '#c3c7cf', 4) + f'<rect x="138" y="375" width="434" height="68" fill="{WATER}"/>' + rect(330, 345, 26, 100, '#8a93a6', 2) + arrow(375, 325, 440, 325, 5, '#b3261e') + arrow(310, 325, 245, 325, 5, '#b3261e')
b += line([(480, 110), (480, 90), (680, 90), (680, 130)], 6) + line([(580, 90), (580, 60)], 6) + line([(500, 110), (500, 362)], 3) + circ(500, 366, 15, '#7a5bc4') + line([(480, 110), (500, 110)], 5) + line([(650, 130), (710, 130)], 5) + line([(650, 130), (665, 175), (695, 175), (710, 130)], 4)
save('story.2', b, big(230, 290, 'a strip slides along', 27), arrow(590, 300, 522, 350, 4), big(670, 285, 'a small button', 27), big(660, 225, 'weights', 26), big(400, 530, 'a tin pan full of water, as Agnes Pockels built it', 28))
save('roots.0', chain(203, 220, 'CCO', .88), chain(600, 220, 'COC', .88), big(200, 360, 'a liquid', 31), big(600, 360, 'a gas', 31), big(400, 90, 'the same nine atoms', 34), big(400, 470, 'Only the joining is different.', 31))
# ---------- flashcards and two game cards (card.12 and card.22 go to content/media/cards/molecules-L4-g1-0-12.jpg and -22.jpg) ----------
def ozone(x, y, s): return ''.join(dots(x, y, x + k * 95 * s, y + 75 * s, STICK, 9 * s) + dots(x + k * 8 * s, y - 14 * s, x + k * 103 * s, y + 61 * s, STICK, 9 * s) for k in (-1, 1)) + ''.join(ball(x + a * s, y + c * s, 'O', s) for a, c in ((-95, 75), (0, 0), (95, 75)))
save('term.12', co2(400, 290, 1.75), arrow(305, 150, 305, 262, 5), big(305, 130, 'double bond: two sticks', 30), big(400, 480, 'carbon dioxide', 32), big(400, 52, 'Double bond', 34))
save('term.20', big(400, 52, 'Ozone and oxygen', 34), ozone(250, 150, 1.25), big(250, 335, 'ozone, O3', 30), o2(600, 190, 1.25), big(600, 335, 'oxygen, O2', 30), rect(-10, 410, 820, 20, '#a9dcae', 0), big(400, 396, 'ozone layer, high up in the air', 25), oval(400, 640, 330, 130, '#4aa3df'), big(400, 575, 'Earth', 28, WHITE))
def nucl(x, y, heavy): return circ(x - (13 if heavy else 0), y, 14, '#d23c2a') + big(x - (13 if heavy else 0), y + 8, '+', 24, WHITE) + (circ(x + 13, y, 14, '#b9c3d3') if heavy else '')
def bigwater(x, y, heavy):
    P = [at(x, y, 150, 90 + k) for k in (-52, 52)]
    return ''.join(stick(x, y, *p, 1, 1.4) for p in P) + ball(x, y, 'O', 1.8) + ''.join(circ(*p, 44, WHITE) + nucl(*p, heavy) for p in P)
save('term.37', big(400, 52, 'Water and heavy water', 34), bigwater(200, 190, False), bigwater(600, 190, True), big(200, 395, 'water', 31), big(600, 395, 'heavy water', 31), nucl(160, 470, False), big(190, 479, 'proton', 26, INK, 'start'), circ(390, 470, 14, '#b9c3d3'), big(415, 479, 'neutron, makes it heavier', 26, INK, 'start'), big(400, 550, 'white balls: hydrogen, with the centre drawn inside', 26))
save('term.42', big(400, 52, 'The centre of an atom', 34), cloud(330, 300, 420, 72, 3), circ(330, 300, 17, '#d23c2a'), big(330, 309, '+', 27, WHITE), arrow(610, 300, 356, 300), big(690, 310, 'nucleus', 32), big(400, 560, 'dots: where the electrons may be. Not to scale.', 26))
save('card.12', ozone(400, 220, 2.1))
b = ''.join(line([(210, 130 + k * 170), (590, 130 + k * 170)], 9) + line([(230 + k * 170, 110), (230 + k * 170, 490)], 9) for k in range(3))
for r in range(3):
    for c in range(3): na = (r + c) % 2; b += circ(230 + c * 170, 130 + r * 170, 46 if na else 62, '#b48af0' if na else '#6ccf66') + big(230 + c * 170, 145 + r * 170, 'Na' if na else 'Cl', 42)
save('card.22', b)
# ---------- the story: Devika, nine, at the sink ----------
SK, HR = '#a9714b', '#2b1d17'
b = rect(-10, -10, 820, 620, '#f3e3c3', 0) + rect(70, 60, 170, 190, '#2b3050', 4) + circ(190, 110, 20, '#fff3c4') + ''.join(dot(x, y, 3, WHITE) for x, y in ((100, 90), (130, 150), (205, 190), (95, 215))) + line([(155, 60), (155, 250)], 6) + line([(70, 155), (240, 155)], 6)
b += path('M700,360 V190 q0,-45 -50,-45 q-45,0 -45,45 v20', w=20, col='#8a93a6') + rect(680, 240, 44, 16, '#6f788c', 4)
b += ''.join(path(f'M{400 + k * 56},150 C{400 + k * 92},200 {400 + k * 70},250 {400 + k * 84},315', w=20, col=HR) + circ(400 + k * 84, 318, 11, '#d23c2a') for k in (-1, 1))
b += path('M310,420 L325,300 Q400,255 475,300 L490,420 Z', '#f2b632') + rect(382, 235, 36, 45, SK, 8) + circ(400, 170, 76, SK) + path('M323,176 C315,60 485,60 477,176 C465,120 430,112 400,108 C370,112 335,120 323,176 Z', HR) + line([(400, 84), (400, 108)], 3, 'stroke="#a9714b"')
b += ''.join(circ(400 + k * 28, 184, 10, WHITE) + dot(400 + k * 28, 189, 6, INK) + path(f'M{400 + k * 28 - 12},162 q12,-9 24,0', w=4, col=HR) for k in (-1, 1)) + path('M395,203 q5,6 10,0', w=3) + circ(400, 222, 7, '#7a2f24')
b += rect(-10, 400, 820, 220, '#a8b0ba', 0) + oval(400, 480, 300, 95, '#b98a2e') + path('M100,480 C110,600 240,640 400,640 C560,640 690,600 700,480 Z', GOLD) + oval(400, 478, 300, 92, GOLD) + oval(400, 480, 268, 76, WATER) + oval(400, 480, 170, 46, '#eef9ff') + oval(400, 480, 120, 30, '#f8fdff')
R = random.Random(3)
for k in range(46): a = R.uniform(0, 6.283); q = R.uniform(1.06, 1.3); b += dot(round(400 + 180 * q * math.cos(a), 1), round(480 + 50 * q * math.sin(a), 1), 4, '#3b2a20')
b += ''.join(line([(400 + k * 82, 312), (400 + k * 150, 375), (400 + k * 170, 410)], 27, f'stroke="{SK}"') + circ(400 + k * 172, 414, 20, SK) for k in (-1, 1))
save('story.0', b)

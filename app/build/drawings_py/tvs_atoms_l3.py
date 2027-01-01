"""The pictures of sci.the-very-small.atoms.L3: the cards, the steps that had none and a few flashcards.
python3 app/build/drawings_py/tvs_atoms_l3.py <out dir>   writes <key>.svg (800 x 600); render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red = proton or plus, grey = neutron, purple dots = electrons, yellow = a particle that is fired."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big
O = sys.argv[1]
RED, GREY, PUR, YEL, BLUE, GRN, WHITE, SKIN = '#d9503f', '#a5aab8', '#5b48b8', '#f2b81d', '#2f6fb5', '#3f9a5a', '#ffffff', '#a8683f'
WOOD, STEEL, CARD, PAPER, WATER, FLOOR = '#e3b778', '#c9d1dc', '#cfa36b', '#fffdf5', '#bfe3f5', '#eadfc8'
def save(key, title, body, foot=None):
    t = big(400, 50, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 578, foot, 26 if len(foot) < 54 else 23, '#0d6b62') if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (round(x2 - 18 * math.cos(a + d), 1), round(y2 - 18 * math.sin(a + d), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def at(cx, cy, r, deg): return round(cx + r * math.cos(math.radians(deg)), 1), round(cy + r * math.sin(math.radians(deg)), 1)
def soft(x, y, r, c, op=.35): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}"/>'
def cloud(cx, cy, n, s, seed=1, r=4, c=PUR, most=2.6):
    R = random.Random(seed); b = ''
    for _ in range(n):
        d = min(R.gammavariate(3, s / 3), s * most); x, y = at(cx, cy, d * math.sqrt(1 - R.uniform(-1, 1) ** 2), R.uniform(0, 360)); b += dot(x, y, r, c)
    return b
def clump(cx, cy, kinds, r, plus=True):
    """balls packed together: kinds is a list of 'p' and 'n'"""
    pts = [(0, 0)] + [at(0, 0, 1.75 * r, k * 60 + 10) for k in range(6)] + [at(0, 0, 3.1 * r, k * 30 + 25) for k in range(12)]
    b = ''
    for k, t in reversed(list(enumerate(kinds))):
        x, y = pts[k]; b += circ(round(cx + x, 1), round(cy + y, 1), r, RED if t == 'p' else GREY)
        if t == 'p' and plus: b += big(round(cx + x, 1), round(cy + y + r * .42, 1), '+', r * 1.25, WHITE)
    return b
def ball(x, y, r, c, s='', col=INK, fs=None): return circ(x, y, r, c) + (big(x, y + (fs or r) * .36, s, fs or r, col) if s else '')
def water(x, y, s=1, rot=0, names=False):
    t = math.radians(rot); q = lambda dx, dy: (round(x + s * (dx * math.cos(t) - dy * math.sin(t)), 1), round(y + s * (dx * math.sin(t) + dy * math.cos(t)), 1))
    a, b = q(-30, 26), q(30, 26)
    return ball(*a, 18 * s, WHITE) + ball(*b, 18 * s, WHITE) + ball(x, y, 29 * s, RED)
def lens(x, y, r, body='', fill='#eef7ff', hx=1):
    return line([(x + hx * r * .7, y + r * .7), (x + hx * r * 1.25, y + r * 1.25)], 22, f'stroke="{CARD}"') + circ(x, y, r, fill) + body
def zoom(x, y, r, fx, fy, body='', fill='#eef7ff'): return dashed([(fx, fy), (x - r * .6 if fx < x else x + r * .6, y - r * .8 if fy < y else y + r * .8)]) + dashed([(fx, fy), (x - r * .9 if fx < x else x + r * .9, y + r * .44 if fy < y else y - r * .44)]) + circ(x, y, r, fill) + body
def hand(x, y, s=1, rot=0, flip=1):
    """an open hand, fingers to the right, seen from above; x,y is the middle of the palm"""
    b = ''.join(rect(20, -38 + k * 20, [62, 74, 70, 54][k], 18, SKIN, 9) for k in range(4)) + rect(-40, -42, 76, 84, SKIN, 24) + rect(-10, 30, 52, 20, SKIN, 10) + rect(-110, -30, 74, 60, BLUE, 8)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s} {s * flip})">{b}</g>'
def flat(x, y, s=1): # a hand pressing down, seen from the side
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(-190, -34, 90, 44, BLUE, 8) + rect(-110, -28, 90, 34, SKIN, 14) + rect(-50, -24, 130, 26, SKIN, 13) + '</g>'
def scissors(x, y, s=1, rot=0):
    b = line([(-90, -16), (0, 0), (90, 26)], 9, f'stroke="#7d8796"') + line([(-90, 16), (0, 0), (90, -26)], 9, f'stroke="#7d8796"')
    b += ''.join(f'<ellipse cx="118" cy="{v}" rx="34" ry="20" fill="none" stroke="{RED}" stroke-width="11"/>' for v in (-34, 34)) + dot(0, 0, 6)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def ruler(x, y, w, cm, h=50, mm=False, nums=True, fs=24):
    b = rect(x, y, w, h, '#f6d98b', 4); u = w / cm
    for k in range(cm * (10 if mm else 1) + 1):
        q = k / (10 if mm else 1); b += line([(round(x + q * u, 1), y), (round(x + q * u, 1), y + (20 if q == int(q) else 11))], 2)
    return b + (''.join(big(x + k * u + (10 if k == 0 else -12 if k == cm else 0), y + h - 7, k, fs) for k in range(0, cm + 1, 6 if cm > 12 else 1)) if nums else '')
def glass(x, y, w, h, f=WATER, lvl=.82, extra=''):
    t = y + h * (1 - lvl); k = w * .1; kk = k * (1 - lvl)
    return poly([(round(x + kk, 1), round(t, 1)), (round(x + w - kk, 1), round(t, 1)), (x + w - k, y + h), (x + k, y + h)], f) + extra + line([(x, y), (x + k, y + h), (x + w - k, y + h), (x + w, y)], 5)
def table(y=430, c=WOOD): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{c}"/>' + line([(0, y), (800, y)], 4)
def paper(x, y, w, h): return rect(x, y, w, h, PAPER, 4)
def battery(x, y): return rect(x - 22, y - 120, 44, 120, '#3d4a66', 6) + rect(x - 22, y - 120, 44, 34, '#d99a3a', 6) + rect(x - 9, y - 132, 18, 13, STEEL, 3) + f'<ellipse class="o" cx="{x}" cy="{y}" rx="52" ry="20" fill="#efdcb4"/>'
def flash(x, y, r=16, c=YEL): return poly([at(x, y, r if k % 2 else r * .42, k * 22.5) for k in range(16)], c)
def person(x, y, s=1, c=BLUE, hair=INK, look=1):
    b = rect(-44, 46, 88, 120, c, 24) + circ(0, 0, 44, SKIN) + path('M-45,-4 A45,45 0 0 1 45,-4 Q0,-30 -45,-4Z', hair) + dot(-14 + 6 * look, 2, 5) + dot(14 + 6 * look, 2, 5) + line([(-10 + 4 * look, 20), (10 + 4 * look, 20)], 4)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def leaf(x, y, s=1, rot=0, c=GRN): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path('M0,0 C20,-40 70,-40 100,0 C70,40 20,40 0,0Z', c) + line([(0, 0), (92, 0)], 3) + '</g>'
def star(x, y, r, n=12, c=YEL): return poly([at(x, y, r if k % 2 else r * .72, k * 180 / n) for k in range(2 * n)], c)
L = lambda x, y, s, fs=25, a='middle', c=INK: big(x, y, s, fs, c, a)

# ---------- opening
b = ''; x = 60
for k, w in enumerate([240, 150, 90, 50, 26]): b += paper(x, 300 - w * .6, w, w * 1.2) + (dashed([(x + w / 2, 300 - w * .6), (x + w / 2, 300 + w * .6)], RED, 4) if k < 4 else ''); x += w + 32
save('hook', 'Tear it in half, and in half again…', b + dot(x + 4, 300, 4) + L(x + 4, 262, '?', 60, c=RED), 'How long can you go on?')
# ---------- 0 everything is made of atoms
def mol(kind, cx, cy, r=82):
    R = random.Random(4); out = ''
    pal = {'steel': [('#8d99ab', 'iron')], 'mango': [('#4b4f5c', 'carbon'), (WHITE, 'hydrogen'), (RED, 'oxygen')], 'air': [('#7fa6e0', 'nitrogen'), (RED, 'oxygen')]}[kind]
    if kind == 'steel': out = ''.join(circ(cx - 48 + 32 * i + (16 if j % 2 else 0) - 8, cy - 48 + 30 * j, 15, pal[0][0]) for j in range(4) for i in range(4) if (i, j) not in [(0, 0), (3, 0)] or True)
    elif kind == 'mango':
        for k, (dx, dy, c) in enumerate([(-46, 0, 0), (-16, -14, 0), (16, 0, 0), (46, -14, 0), (-54, -28, 1), (-16, -44, 2), (20, 30, 2), (50, -42, 1), (-44, 30, 1), (62, 12, 1)]): out += circ(cx + dx, cy + dy, 15 if c != 1 else 10, pal[c][0])
    else: out = ''.join(circ(cx + dx - 11, cy + dy, 14, pal[c][0]) + circ(cx + dx + 11, cy + dy, 14, pal[c][0]) for dx, dy, c in [(-38, -34, 0), (30, -46, 0), (8, 4, 1), (-44, 36, 0), (46, 40, 0)])
    return circ(cx, cy, r, '#eef7ff') + out
b = poly([(70, 110), (210, 110), (192, 260), (88, 260)], STEEL) + L(140, 300, 'steel tumbler') + path('M400,112 C470,100 480,190 420,240 C370,280 320,220 340,160 C350,125 375,112 400,112Z', '#f4b62f') + line([(400, 112), (410, 92)], 6) + L(400, 300, 'mango') + rect(590, 110, 140, 150, '#f4fbff', 10, 'stroke-dasharray="10 8"') + L(660, 300, 'air')
for k, cx in (('steel', 140), ('mango', 400), ('air', 660)): b += arrow(cx, 312, cx, 342) + mol(k, cx, 432)
b += L(140, 542, 'mostly iron', 24) + L(400, 542, 'carbon, hydrogen', 24) + L(400, 570, 'and oxygen', 24) + L(660, 542, 'nitrogen', 24) + L(660, 570, 'and oxygen', 24)
save('expl.0.0', 'Look closer, and closer, and closer…', b)
def tile(x, y, s, c): return rect(x - 38, y - 38, 76, 76, c, 10) + L(x, y + 18, s, 50)
b = ''.join(tile(150 + 84 * i, 150, s, c) for i, (s, c) in enumerate([('C', '#ffd9a8'), ('A', '#bfe3c8'), ('T', '#c9d6f5')])) + ''.join(tile(482 + 84 * i, 150, s, c) for i, (s, c) in enumerate([('A', '#bfe3c8'), ('C', '#ffd9a8'), ('T', '#c9d6f5')]))
b += L(234, 226, 'an animal') + L(566, 226, 'what you do on a stage') + line([(60, 262), (740, 262)], 2)
def chain(pts, bonds): return ''.join(line([pts[i][:2], pts[j][:2]], 8) for i, j in bonds) + ''.join(ball(x, y, 27 if k != 'H' else 19, {'C': '#4b4f5c', 'H': WHITE, 'O': RED}[k], k, WHITE if k != 'H' else INK, 24) for x, y, k in pts)
b += chain([(150, 390, 'C'), (225, 390, 'C'), (300, 390, 'O'), (350, 350, 'H'), (150, 325, 'H'), (150, 455, 'H'), (90, 390, 'H'), (225, 325, 'H'), (225, 455, 'H')], [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5), (0, 6), (1, 7), (1, 8)])
b += chain([(500, 390, 'C'), (575, 390, 'O'), (650, 390, 'C'), (440, 390, 'H'), (500, 325, 'H'), (500, 455, 'H'), (710, 390, 'H'), (650, 325, 'H'), (650, 455, 'H')], [(0, 1), (1, 2), (0, 3), (0, 4), (0, 5), (2, 6), (2, 7), (2, 8)])
b += L(215, 505, 'alcohol, a liquid') + L(575, 505, 'a gas used in spray cans')
save('expl.0.1', 'The same pieces, put together in another way', b, 'Both have 2 carbon, 6 hydrogen and 1 oxygen atom.')
# ---------- 1 molecules
b = path('M130,140 C170,210 200,250 200,300 A70,70 0 0 1 60,300 C60,250 90,210 130,140Z', WATER) + L(130, 412, 'a drop of water')
R = random.Random(7); w = ''
for dx, dy, r in [(-60, -62, 20), (10, -78, 120), (64, -40, 60), (-82, 6, 200), (-16, -10, 0), (52, 22, 160), (-46, 66, 90), (20, 72, 30)]: w += water(375 + dx, 290 + dy, .62, r)
b += zoom(375, 290, 128, 150, 290, w) + L(375, 462, 'many water molecules')
b += line([(645, 250), (590, 330)], 10) + line([(645, 250), (700, 330)], 10) + ball(590, 340, 38, WHITE, 'H', fs=34) + ball(700, 340, 38, WHITE, 'H', fs=34) + ball(645, 250, 60, RED, 'O', WHITE, 48) + L(645, 170, 'oxygen') + L(645, 415, 'hydrogen') + L(645, 462, 'one molecule')
save('expl.1.0', 'Water is made of water molecules', b)
b = circ(205, 300, 165, '#eef7ff') + ''.join(water(205 + dx, 300 + dy, .85, r) for dx, dy, r in [(-80, -85, 20), (30, -105, 130), (95, -20, 60), (-105, 15, 200), (-10, -5, 0), (70, 75, 160), (-45, 95, 90)]) + L(205, 510, 'water: small groups')
b += rect(440, 140, 320, 320, '#eef7ff', 6) + ''.join(ball(480 + 60 * i, 180 + 60 * j, 28 if (i + j) % 2 else 20, '#a9d8a0' if (i + j) % 2 else '#f3c58a') for i in range(5) for j in range(5)) + L(600, 510, 'salt: rows and rows')
save('expl.1.1', 'In water there are molecules. In salt there are none.', b, 'Salt: small balls are sodium, big ones are chlorine.')
# ---------- 2 how small
b = ruler(60, 400, 560, 4, 90, True, fs=30) + L(110, 535, 'centimetres', 24) + line([(200, 392), (200, 360)], 4, f'stroke="{RED}"') + line([(214, 392), (214, 360)], 4, f'stroke="{RED}"') + L(112, 345, '1 millimetre', 28, c=RED)
b += zoom(540, 220, 140, 208, 356, ''.join(soft(425 + 23 * k + 11, 220, 13, PUR, .5) + dot(425 + 23 * k + 11, 220, 3) for k in range(10)), WHITE) + L(540, 172, 'a row of atoms') + L(540, 280, 'and on and on…', 24)
save('expl.2.0', 'How many atoms fit in 1 millimetre?', b, 'About 5 million, side by side.')
b = ''; y = 90
for n, w, s in [(0, 480, '24 cm'), (1, 240, '12 cm'), (2, 120, '6 cm'), (3, 60, '3 cm'), (4, 30, '1 and a half cm'), (8, 2.5, 'about 1 mm')]:
    if n == 8: b += L(70, y + 22, '…', 40); y += 48
    b += L(70, y + 36, f'{n}', 34, c=RED) + rect(120, y, w, 44, PAPER, 2) + L(120 + w + 22, y + 33, s, 27, 'start'); y += 68
save('expl.2.1', 'Number of cuts, and how long the piece is', b + L(560, 420, 'To get to one atom:', 28) + L(560, 462, '23 more cuts', 36, c=RED))
# ---------- 3 jiggling specks
R = random.Random(12); pts = [(330, 300)]
while len(pts) < 24:
    a = R.uniform(0, 6.28); d = R.uniform(25, 85); q = (round(pts[-1][0] + d * math.cos(a)), round(pts[-1][1] + d * math.sin(a)))
    if math.hypot(q[0] - 400, q[1] - 310) < 185: pts.append(q)
b = circ(400, 312, 225, '#eef7ff') + line(pts, 3, f'stroke="{BLUE}"') + ''.join(dot(x, y, 6) for x, y in pts) + circ(*pts[-1], 17, YEL) + L(96, 190, 'start') + arrow(130, 184, pts[0][0] - 12, pts[0][1] - 6, 3) + L(700, 190, 'the speck', 25) + L(700, 220, 'now', 25) + arrow(690, 230, pts[-1][0] + 20, pts[-1][1] + 2, 3)
save('expl.3.1', 'Where one speck went', b, 'One dot for every half minute')
b = circ(400, 310, 84, YEL) + L(400, 320, 'speck', 30)
def hit(deg, far, near): a, q = at(400, 310, far, deg), at(400, 310, near, deg); return water(a[0], a[1], .7, deg) + arrow(*at(400, 310, far - 34, deg), *q, 5, BLUE)
b += ''.join(hit(d, 205, 94) for d in (150, 168, 186, 204, 222)) + ''.join(hit(d, 205, 94) for d in (-22, 22)) + ''.join(water(x, y, .7, r) for x, y, r in [(90, 130, 40), (70, 440, 100), (700, 130, 10), (720, 470, 200), (330, 510, 70), (520, 500, 20), (430, 105, 160)])
b += f'<path d="M505,290 L590,290 L590,268 L640,310 L590,352 L590,330 L505,330Z" fill="{RED}"/>' + L(690, 318, 'moves', 27, c=RED)
save('expl.3.0', 'More bumps on the left than on the right', b, 'The small ones are water molecules. They are really far smaller.')
# ---------- 4 needle
b = ''.join(ball(70 + 66 * k, 470, 33, '#8fb7df') for k in range(11)) + path('M38,411 ' + ' '.join(f'L{x},{round(408 - 15 * math.cos((x - 70) / 66 * 2 * math.pi), 1)}' for x in range(38, 765, 4)), w=4, col=RED, extra='stroke-dasharray="9 7"')
b += poly([(340, 100), (460, 100), (404, 352), (396, 352)], STEEL) + ball(400, 366, 15, YEL) + L(600, 180, 'sharp needle') + arrow(520, 172, 452, 172, 4) + L(610, 290, 'one atom at the tip') + arrow(500, 300, 420, 358, 4) + arrow(160, 330, 290, 330, 6, RED) + L(170, 300, 'goes along', 25, c=RED) + L(400, 545, 'a row of atoms', 26)
save('expl.4.0', 'The needle feels every atom', b)
F = {'I': ['111', '010', '010', '010', '111'], 'B': ['1110', '1001', '1110', '1001', '1110'], 'M': ['10001', '11011', '10101', '10001', '10001']}
def ibm(x0, y0, u, r):
    b = ''; x = x0
    for k in 'IBM': b += ''.join(dot(x + i * u, y0 + j * u, r, YEL) for j, row in enumerate(F[k]) for i, c in enumerate(row) if c == '1'); x += u * (len(F[k][0]) + 1)
    return b
save('expl.4.1', 'Letters made of 35 atoms', rect(40, 90, 720, 420, '#262a52', 14) + ibm(85, 165, 48, 19), 'Count the dots: each one is an atom.')
# ---------- 5 who first
X = lambda ago: 740 - ago / 2700 * 670
b = line([(60, 330), (750, 330)], 6) + rect(round(X(2627)), 300, round(X(2227) - X(2627)), 60, '#f5b35c', 6) + L(X(2427) + 20, 238, 'Kanada, India', 28) + L(X(2427) + 20, 272, 'nobody knows when', 25)
b += circ(round(X(2400)), 330, 13, BLUE) + line([(round(X(2400)), 345), (round(X(2400)), 440)], 3) + L(X(2400) + 20, 470, 'Democritus, Greece', 28) + L(X(2400) + 20, 502, 'about 2,400 years ago', 25)
b += circ(round(X(219)), 330, 11, RED) + line([(round(X(219)), 320), (round(X(219)), 210)], 3) + L(X(219) - 30, 195, 'Dalton, 1808', 28) + circ(round(X(119)), 330, 11, GRN) + line([(round(X(119)), 342), (round(X(119)), 415)], 3) + L(X(119) - 30, 445, 'Perrin, 1908:', 28) + L(X(119) - 30, 476, 'the proof', 28) + L(740, 300, 'now', 25)
save('expl.5.0', 'How long it took from the idea to the proof', b)
# ---------- 6 inside
C12 = list('pnpnpnpnpnpn')
b = soft(300, 320, 225, PUR, .10) + cloud(300, 320, 620, 110, 3, 3.5, most=1.95) + clump(300, 320, C12, 19) + L(652, 150, 'electron cloud', 28) + L(652, 184, '6 electrons are', 24) + L(652, 212, 'somewhere in here', 24) + arrow(545, 168, 455, 215, 4)
b += L(652, 300, 'nucleus', 30) + arrow(585, 292, 372, 314, 4) + ball(570, 372, 19, RED, '+', WHITE, 26) + L(604, 381, '6 protons', 25, 'start') + ball(570, 428, 19, GREY) + L(604, 437, '6 neutrons', 25, 'start')
save('expl.6.0', 'A carbon atom', b, 'Not to scale: the nucleus is really far too small to see here.')
def pair(y, a, c, s, towards):
    f = lambda k: RED if k == '+' else PUR
    o = ball(300, y, 42, f(a), a, WHITE, 60) + ball(500, y, 42, f(c), c, WHITE, 60)
    return o + ((arrow(350, y, 390, y, 7) + arrow(450, y, 410, y, 7)) if towards else (arrow(250, y, 190, y, 7) + arrow(550, y, 610, y, 7))) + L(400, y + 76, s, 26)
save('expl.6.1', 'What charges do to each other', pair(140, '+', '–', 'plus and minus pull closer', True) + pair(300, '+', '+', 'plus and plus push away', False) + pair(460, '–', '–', 'minus and minus push away', False))
# ---------- 7 protons
b = clump(150, 220, ['p'], 30) + clump(390, 220, ['p'] * 6, 30) + clump(650, 220, ['p'] * 8, 30) + ''.join(L(x, 350, s, 30) + L(x, 386, t, 25) for x, s, t in [(150, 'hydrogen', '1 proton'), (390, 'carbon', '6 protons'), (650, 'oxygen', '8 protons')])
save('expl.7.0', 'Count the protons', b + rect(190, 425, 420, 100, '#ffe9a8', 16) + L(400, 488, 'gold: 79 protons', 38), 'Only the protons are drawn here, not the neutrons.')
# ---------- 8 gold
def rad(x, y): return rect(x - 60, y - 60, 120, 120, '#7d8796', 10) + rect(x + 46, y - 16, 20, 32, INK, 3) + L(x, y + 8, 'radium', 25, c=WHITE)
b = rad(95, 300) + rect(380, 130, 12, 340, YEL, 3) + rect(620, 130, 20, 340, '#262a52', 3)
for k, dy in enumerate((-90, -45, 0, 45, 90)): b += dashed([(168, 300 + dy * .15), (612, 300 + dy)], '#b88a10', 3) + ''.join(dot(168 + 444 * t, 300 + dy * (.15 + .85 * t), 8, YEL) + f'<circle cx="{168 + 444 * t}" cy="{300 + dy * (.15 + .85 * t)}" r="8" fill="none" stroke="{INK}" stroke-width="2"/>' for t in (.18 + .05 * k, .72 - .04 * k)) + flash(630, 300 + dy, 20, '#9be38b')
b += rect(672, 280, 90, 40, '#7d8796', 6) + L(95, 400, 'shoots out', 24) + L(95, 428, 'particles', 24) + L(386, 510, 'thin gold sheet', 26) + L(630, 510, 'screen with flashes', 26) + L(722, 354, 'microscope', 23)
save('expl.8.0', 'Firing tiny particles at gold', b, 'The yellow dots are alpha particles.')
b = ''
for c in range(3):
    for r in range(3 + (c + 1) % 2): y = 130 + 118 * r + (59 if c % 2 else 0); b += soft(260 + 140 * c, y, 56, YEL, .38) + dot(260 + 140 * c, y, 4, RED)
b += ''.join(arrow(60, y, 740, y, 4) for y in (104, 160, 218, 278, 335, 396, 452))
save('expl.8.1', 'Straight through, one atom after another', b, 'Each soft circle is an atom. The red dot is its tiny middle.')
# ---------- 9 nucleus
b = f'<circle class="o" cx="200" cy="300" r="140" fill="#f6b6a8"/>' + ''.join(ball(*at(200, 300, r, d), 13, PUR, '–', WHITE, 24) for r, d in [(40, 20), (85, 70), (95, 140), (50, 200), (100, 250), (90, 320), (104, 5)]) + ''.join(arrow(20, y, 385, y, 5) for y in (225, 300, 375)) + L(200, 130, 'a soft ball', 30) + L(200, 490, 'every particle goes through', 25)
b += f'<circle cx="600" cy="300" r="140" fill="none" stroke="#9aa3b5" stroke-width="3" stroke-dasharray="8 8"/>' + soft(600, 300, 140, PUR, .08) + circ(600, 300, 11, RED) + arrow(425, 215, 780, 215, 5) + arrow(425, 385, 780, 385, 5) + line([(425, 306), (584, 302)], 5, f'stroke="{RED}"') + arrow(584, 296, 440, 262, 5, RED) + L(600, 130, 'a tiny heavy nucleus', 30) + L(600, 490, 'now and then one comes back', 25) + L(655, 292, 'nucleus', 23)
save('expl.9.0', 'What they expected, and what they saw', b + line([(400, 100), (400, 510)], 2))
b = '<ellipse class="o" cx="400" cy="300" rx="330" ry="215" fill="#8fc76a"/>' + '<ellipse cx="400" cy="300" rx="290" ry="180" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="12 10"/>' + rect(385, 240, 30, 120, '#e8cf9a', 3) + dot(400, 300, 3, RED) + arrow(540, 210, 412, 294, 4) + L(590, 195, 'nucleus', 28) + L(248, 290, 'the atom:', 28) + L(248, 322, 'the whole ground', 25)
save('expl.9.1', 'If an atom were a cricket ground', b, 'The nucleus would be as big as a peppercorn on the pitch.')
# ---------- 10 solid
def rowat(y, up):
    o = ''
    for k in range(5):
        x = 440 + 68 * k; o += soft(x, y, 33, PUR, .25) + f'<circle cx="{x}" cy="{y}" r="33" fill="none" stroke="{PUR}" stroke-width="2"/>' + dot(x, y, 4, RED) + ''.join(L(x + d, y + (28 if up else -12), '–', 24, c=PUR) for d in (-14, 12))
    return o
b = table(470) + flat(230, 452, 1.1) + f'<clipPath id="c"><circle cx="576" cy="270" r="182"/></clipPath>' + dashed([(290, 462), (420, 360)]) + dashed([(290, 462), (560, 452)]) + circ(576, 270, 182, WHITE) + '<g clip-path="url(#c)">' + rowat(190, True) + rowat(350, False) + '</g>' + arrow(530, 262, 530, 236, 5, RED) + arrow(530, 278, 530, 304, 5, RED) + arrow(622, 262, 622, 236, 5, RED) + arrow(622, 278, 622, 304, 5, RED) + L(576, 138, 'hand', 26) + L(576, 425, 'table', 26)
save('expl.10.0', 'Minus pushes minus away', b + L(150, 380, 'your hand', 26), 'The red dot in each atom is its nucleus.')
# ---------- 11 cloud
def rings(cx, cy, s=1): return ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{190 * s}" ry="{66 * s}" fill="none" stroke="{INK}" stroke-width="4" transform="rotate({r} {cx} {cy})"/>' for r in (0, 60, 120)) + circ(cx, cy, 28 * s, RED) + ''.join(circ(*at(cx, cy, 190 * s, r), 15 * s, PUR) for r in (0, 60, 300 - 60))
save('expl.11.0', 'The picture from 1913', rings(400, 300) + line([(190, 110), (610, 490)], 12, f'stroke="{RED}"') + line([(610, 110), (190, 490)], 12, f'stroke="{RED}"'), 'Electrons do not go round on rings.')
b = ''.join(circ(x, 290, 122, PAPER) + cloud(x, 290, n, 46, 5, 4, most=2.5) + circ(x, 290, 7, RED) + L(x, 460, s, 28) for x, n, s in [(140, 1, 'found once'), (400, 30, 'found 30 times'), (660, 600, 'found 600 times')])
save('expl.11.1', 'Each dot: an electron was found here', b, 'The red dot in the middle is the nucleus.')
# ---------- 12 steps
def stairs(x, y, w, hs, c='#e8cf9a'):
    o = ''; h = 0
    for k, q in enumerate(hs): h += q; o += rect(x + k * w, y - h, w, h, c, 2)
    return o
b = poly([(40, 470), (350, 470), (350, 190)], '#e8cf9a') + ''.join(circ(x, round(470 - (x - 40) * 280 / 310 - 30), 20, GRN) for x in (110, 185, 290)) + L(195, 515, 'a ball can stop anywhere', 25)
b += stairs(450, 470, 100, [70, 100, 100]) + circ(500, 378, 21, PUR) + L(500, 386, '–', 28, c=WHITE) + f'<circle cx="538" cy="318" r="21" fill="{WHITE}" stroke="{PUR}" stroke-width="4" stroke-dasharray="6 5"/>' + line([(518, 298), (558, 338)], 6, f'stroke="{RED}"') + line([(558, 298), (518, 338)], 6, f'stroke="{RED}"') + L(600, 515, 'an electron: only on a step', 25) + L(510, 270, 'never here', 24, c=RED) + arrow(520, 278, 532, 292, 3, RED)
save('expl.12.0', 'A ramp and a staircase', b)
b = stairs(60, 470, 130, [80, 130]) + circ(120, 368, 21, PUR) + arrow(135, 340, 225, 245, 8, RED) + circ(255, 236, 21, PUR) + L(120, 290, 'heat', 30, c=RED) + L(190, 515, 'up one step', 28)
b += stairs(470, 470, 130, [80, 130]) + circ(665, 236, 21, PUR) + arrow(640, 250, 556, 346, 8) + circ(530, 368, 21, PUR) + flash(500, 220, 46) + L(500, 150, 'yellow light', 30) + L(600, 515, 'and down again', 28)
save('expl.12.1', 'An electron in a sodium atom', b + line([(400, 100), (400, 530)], 2))
# ---------- 14, 15, 16
b = ''
for x, s in ((140, 'a screen'), (400, 'a speck of dust'), (660, 'a bit of light')): b += rect(x - 118, 110, 236, 380, PAPER, 12) + L(x, 424, s, 27) + L(x, 466, 'observer', 27, c=RED)
b += rect(190, 170, 20, 190, '#262a52', 3) + ball(65, 265, 14, PUR) + arrow(86, 265, 170, 265, 5) + flash(200, 265, 24)
b += ball(310, 265, 14, PUR) + arrow(330, 265, 385, 265, 5) + path('M410,230 L450,215 L480,245 L475,295 L435,310 L405,285Z', '#a88455') + flash(405, 262, 20)
b += ball(690, 290, 14, PUR) + path('M565,190 q14,-16 24,6 q10,20 22,4 q12,-14 20,8 q8,20 18,10', w=6, col=YEL) + arrow(648, 232, 678, 274, 5, YEL) + arrow(706, 302, 752, 345, 5, PUR)
save('expl.14.0', 'All of these can measure an electron', b, 'The purple ball is the electron. Nobody is watching.')
b = rect(40, 110, 340, 380, PAPER, 12) + rect(420, 110, 340, 380, PAPER, 12) + circ(210, 290, 11, PUR) + ''.join(arrow(*at(210, 290, 20, d), *at(210, 290, l, d), 5, RED) for d, l in [(0, 130), (50, 70), (110, 110), (165, 60), (215, 120), (265, 75), (315, 105)])
b += ''.join(soft(590, 290, r, PUR, .09) for r in (30, 50, 70, 90, 110, 125)) + arrow(540, 290, 645, 290, 8, RED) + L(210, 158, 'place: exact', 28) + L(210, 462, 'speed: any of these', 24, c=RED) + L(590, 158, 'speed: exact', 28, c=RED) + L(590, 462, 'place: anywhere in here', 24)
save('expl.15.0', 'You can know one, but not both', b, 'A longer arrow means faster.')
b = ''
for x, s, t in ((140, 'no exact place', 'Bohr, Heisenberg'), (400, 'a place we', 'Bohm'), (660, 'all results', 'Everett')): b += rect(x - 122, 100, 244, 430, PAPER, 12) + L(x, 405, s, 25) + L(x, 500, t, 24, c=BLUE)
b += L(400, 437, "don't know", 25) + L(660, 437, 'really happen', 25) + cloud(140, 250, 260, 42, 6, 4) + L(140, 266, '?', 60, c=RED)
b += path('M290,260 ' + ' '.join(f'L{x},{round(260 - 45 * math.sin((x - 290) / 35), 1)}' for x in range(292, 511, 3)), w=6, col=BLUE) + circ(428, 292, 15, PUR)
b += line([(660, 350), (660, 270)], 8) + line([(660, 270), (600, 180)], 8) + line([(660, 270), (720, 180)], 8) + circ(600, 166, 15, PUR) + circ(720, 166, 15, PUR)
save('expl.16.0', 'Three ideas about the same electron', b)
# ---------- 18, 19 stars, loan
b = star(110, 210, 84) + clump(110, 210, list('pnpnpn'), 14, False) + L(110, 345, 'in a star, small', 23) + L(110, 373, 'nuclei join', 23)
b += star(310, 210, 92, 9, '#f08a3c') + star(310, 210, 52) + ''.join(arrow(*at(310, 210, 78, d), *at(310, 210, 112, d), 4, RED) for d in range(20, 380, 60)) + L(310, 345, 'the star bursts', 23)
R = random.Random(3); b += ''.join(soft(505 + dx, 210 + dy, r, '#8b7bc0', .3) for dx, dy, r in [(-30, -10, 50), (20, -25, 46), (35, 25, 44), (-15, 30, 46)]) + ''.join(dot(round(505 + R.gauss(0, 32)), round(210 + R.gauss(0, 28)), 3) for _ in range(46)) + L(505, 345, 'atoms in space', 23)
b += circ(695, 215, 78, '#5aa7d8') + path('M650,180 q30,-34 54,-6 q10,26 -16,34 q-20,26 -40,-2Z', GRN, 2) + person(695, 185, .42) + L(695, 345, 'the Earth,', 23) + L(695, 373, 'and you', 23)
b += ''.join(arrow(x, 430, x + 120, 430, 7, RED) for x in (145, 345, 545)) + L(400, 490, 'thousands of millions of years', 30)
save('expl.18.0', 'From a star to you', b, 'Not to scale')
CB = lambda x, y: circ(x, y, 15, INK)
b = L(400, 118, 'in the air', 27) + ''.join(soft(x, y, r, '#a9cfe8', .6) for x, y, r in [(350, 170, 40), (400, 160, 48), (450, 172, 40)]) + CB(400, 168)
b += line([(660, 400), (660, 250)], 7, f'stroke="{GRN}"') + leaf(660, 330, .8, -40) + leaf(660, 360, .8, 220) + ''.join(f'<ellipse class="o" cx="{660 + dx}" cy="{dy}" rx="8" ry="14" fill="#f2d98a"/>' for dx, dy in [(-12, 250), (12, 242), (-10, 222), (10, 214), (0, 194)]) + CB(694, 300) + L(660, 436, 'in a rice plant', 27)
b += person(400, 400, .78) + path('M330,520 q70,50 140,0Z', STEEL) + path('M345,520 q55,-34 110,0Z', WHITE) + CB(400, 510) + L(560, 528, 'in your food', 27)
b += person(130, 260, .9, '#c9638a', look=2) + ''.join(soft(x, y, r, '#a9cfe8', .7) for x, y, r in [(200, 272, 12), (226, 262, 18), (256, 248, 24)]) + CB(256, 248) + L(130, 436, 'breathed out', 27)
b += arrow(480, 190, 590, 235, 7, RED) + arrow(590, 455, 490, 490, 7, RED) + arrow(310, 490, 210, 455, 7, RED) + arrow(270, 215, 320, 190, 7, RED)
save('expl.19.0', 'The same carbon atom, going round', b)
# ---------- 20 cosmic
b = '<rect x="0" y="66" width="800" height="120" fill="#262a52"/><rect x="0" y="186" width="800" height="330" fill="#cfe6f5"/>' + L(110, 130, 'space', 28, c=WHITE) + L(85, 240, 'air', 28) + poly([(470, 516), (620, 340), (780, 516)], '#8c9a78') + rect(150, 420, 130, 96, '#f0cf9c', 4) + poly([(136, 420), (215, 360), (294, 420)], RED)
b += arrow(470, 76, 400, 212, 7, YEL) + flash(396, 222, 26) + L(590, 125, 'a fast particle', 27, c=WHITE)
for x2, y2 in [(90, 510), (215, 510), (310, 510), (450, 510), (540, 430), (620, 345), (700, 430)]: b += line([(396, 222), (x2, y2)], 3, f'stroke="{PUR}"')
b += f'<path d="M396,222 L372,566" stroke="{RED}" stroke-width="5" stroke-dasharray="10 7" fill="none"/>' + hand(420, 478, .62, 180) + L(618, 255, 'a shower of', 25) + L(618, 284, 'new particles', 25)
save('expl.20.0', 'Particles from space', b)
# ---------- 21 smallest
b = soft(100, 290, 88, PUR, .12) + cloud(100, 290, 260, 40, 2, 3, most=2.1) + circ(100, 290, 5, RED) + circ(300, 290, 88, PAPER) + clump(300, 290, C12, 17, False) + circ(500, 290, 88, '#f6b6a8') + ''.join(circ(x, y, 15, c) for x, y, c in [(470, 265, BLUE), (532, 270, BLUE), (500, 330, GRN)]) + circ(700, 290, 88, BLUE) + L(700, 318, '?', 90, c=WHITE)
b += ''.join(arrow(x, 290, x + 20, 290, 6, RED) for x in (190, 390, 590)) + ''.join(L(x, 425, s, 29) for x, s in [(100, 'atom'), (300, 'nucleus'), (500, 'proton'), (700, 'quark')])
save('expl.21.0', 'And what is inside that?', b, 'Each circle is a closer look into the one before.')
# ---------- roots, story, flashcards
b = rect(60, 120, 260, 90, PAPER, 3) + rect(380, 120, 130, 90, PAPER, 3) + rect(570, 120, 65, 90, PAPER, 3) + L(190, 250, 'paper', 27) + L(445, 250, 'paper', 27) + L(602, 250, 'paper', 27) + arrow(328, 165, 372, 165, 6, RED) + arrow(518, 165, 562, 165, 6, RED) + L(700, 175, '…', 50)
b += arrow(690, 220, 560, 330, 6, RED) + ''.join(ball(x, 400, 40, c, s, WHITE if s != 'H' else INK, 36) + L(x, 475, n, 25) for x, c, s, n in [(260, '#4b4f5c', 'C', 'carbon'), (400, WHITE, 'H', 'hydrogen'), (540, RED, 'O', 'oxygen')])
save('roots.0', 'Cut far enough, and it is not paper any more', b, 'The same three kinds of atom are in sugar and in you.')
save('story.1', '', '<rect width="800" height="600" fill="#15182f"/>' + circ(400, 300, 235, '#0b0d1c') + soft(470, 250, 40, '#8be07a', .25) + soft(470, 250, 22, '#8be07a', .5) + dot(470, 250, 10, '#d8ffce') + L(400, 572, 'one tiny flash on the screen, seen through the microscope', 25, c=WHITE))
b = circ(400, 290, 180, '#f6b6a8') + ''.join(circ(x, y, 26, c) + L(x, y + 62, s, 30) for x, y, c, s in [(330, 230, BLUE, 'up'), (470, 230, BLUE, 'up'), (400, 350, GRN, 'down')])
save('term.9', 'A proton has three quarks in it', b, 'Quarks are really far too small to draw.')
def balloon(x, y, c): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="72" ry="88" fill="{c}"/>' + poly([(x - 10, y + 100), (x + 10, y + 100), (x, y + 86)], c) + ''.join(L(x + dx, y + dy, '–', 40) for dx, dy in [(-30, -20), (24, -32), (-6, 22), (34, 30), (-36, 48)])
b = line([(300, 90), (500, 90)], 6) + line([(380, 90), (262, 250)], 3) + line([(420, 90), (538, 250)], 3) + balloon(245, 330, '#f29ab0') + balloon(555, 330, '#f29ab0') + arrow(370, 330, 332, 330, 7, RED) + arrow(430, 330, 468, 330, 7, RED)
save('term.10', 'Minus and minus push each other away', b, 'Both balloons were rubbed on hair.')
b = line([(300, 90), (500, 90)], 6) + line([(312, 90), (312, 250)], 3) + line([(488, 90), (488, 250)], 3) + balloon(312, 330, '#f29ab0') + balloon(488, 330, '#8fc7e8') + L(400, 480, 'Will they hang straight down?', 28)
save('setup.a4.1', 'Rub both balloons on dry hair', b, 'Then hang them close together by their threads.')
def die(x, y, n, s=92): P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[n]; return rect(x - s / 2, y - s / 2, s, s, WHITE, s * .17) + ''.join(dot(x + a * s * .27, y + c * s * .27, s * .09) for a, c in P)
b = L(110, 190, '7', 80, c=RED) + ''.join(die(210 + 180 * (k % 3) + d, 145 + 88 * (k // 3), n, 64) for k, p in enumerate([(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)]) for d, n in zip((0, 72), p)) + L(430, 330, 'six ways', 28) + L(110, 450, '12', 80, c=BLUE) + die(390, 425, 6, 64) + die(462, 425, 6, 64) + L(430, 510, 'only one way', 28)
save('term.16', 'Which total is more likely?', b + line([(60, 355), (740, 355)], 2))
b = rad(130, 300) + ''.join(dashed([(200, 300), (430, 300 + d)], '#b88a10', 3) + circ(430, 300 + d, 9, YEL) for d in (-110, -55, 0, 55, 110)) + zoom(620, 300, 105, 440, 300, clump(606, 290, list('pnnp'), 27), WHITE) + L(620, 450, '2 protons and', 26) + L(620, 482, '2 neutrons', 26)
save('term.21', 'Alpha particles from radium', b)
# ---------- steps: e1
b = table(150) + rect(100, 220, 600, 50, PAPER, 2) + L(400, 255, '24 cm long, 2 cm wide', 26) + ruler(100, 300, 600, 24, 56) + scissors(210, 450, .9) + paper(470, 400, 230, 110) + L(585, 440, 'My guess:', 27) + L(585, 484, '____ cuts', 30)
save('setup.e1.0', 'The strip, and your guess', b)
b = rect(60, 130, 340, 46, PAPER, 2) + path('M80,126 C100,86 360,86 384,110', w=5, col=RED) + arrow(374, 100, 392, 124, 5, RED) + L(600, 142, '1. Bring the ends', 27) + L(600, 174, 'together and fold.', 27) + rect(60, 250, 340, 46, PAPER, 2) + dashed([(230, 238), (230, 310)], RED, 5) + scissors(262, 346, .55, 75) + L(600, 268, '2. Cut along', 27) + L(600, 300, 'the fold.', 27)
b += line([(40, 420), (760, 420)], 2) + ''.join(rect(x, 452, w, 46, PAPER, 2) + L(x + w / 2, 532, s, 25) for x, w, s in [(60, 300, '12 cm'), (400, 150, '6 cm'), (590, 75, '3 cm')]) + L(718, 486, '…', 40)
save('setup.e1.1', 'Fold, cut, measure. Keep one half.', b)
b = ruler(60, 380, 680, 3, 90, True, fs=30) + rect(60, 290, 340, 80, PAPER, 2) + dashed([(230, 272), (230, 388)], RED, 5) + hand(150, 190, .8, 65) + scissors(316, 190, .62, -65) + L(590, 200, 'a grown-up cuts', 28) + L(590, 236, 'you count', 28) + arrow(650, 540, 332, 484, 3) + L(560, 560, 'the small lines are millimetres', 25, a='middle')
save('setup.e1.2', 'Now the pieces are tiny', b.replace(arrow(650, 540, 332, 484, 3), arrow(420, 535, 332, 420, 3)))
R = random.Random(9); th = rect(290, 200, 220, 190, PAPER, 2) + ''.join(path(f'M{290 + R.randint(0, 200)},{205 + R.randint(0, 175)} q{R.randint(10, 40)},{R.randint(-24, 24)} {R.randint(40, 80)},{R.randint(-16, 16)}', w=2, col='#b59c6a') for _ in range(34)) + ''.join(path(f'M508,{y} q{R.randint(10, 20)},{R.randint(-16, 16)} {R.randint(28, 46)},{R.randint(-12, 12)}', w=3, col='#8f7540') for y in range(208, 388, 13))
b = lens(400, 295, 190, f'<clipPath id="c"><circle cx="400" cy="295" r="186"/></clipPath><g clip-path="url(#c)">{th}</g>', WHITE) + L(680, 200, 'thin threads', 27) + arrow(660, 215, 560, 275, 4) + L(110, 300, 'paper', 27) + arrow(155, 292, 284, 292, 4)
save('setup.e1.3', 'Look at the cut edge', b)
b = ''.join(f'<g transform="rotate({r} 400 {y})">' + rect(130, y - 52, 540, 104, c, 8) + L(400, y + 11, s, 34) + '</g>' for y, s, c, r in [(160, 'I think …', '#ffe9a8', -2), (300, 'I saw …', '#cfe6f5', 1), (440, 'because …', '#d5ecd2', -1)])
save('setup.e1.4', 'Say three things', b)
# e2
def tum(x, y, s=1): return poly([(x - 34 * s, y - 110 * s), (x + 34 * s, y - 110 * s), (x + 28 * s, y), (x - 28 * s, y)], STEEL)
bowl = path('M300,440 C300,330 500,330 500,440Z', STEEL) + rect(375, 340, 50, 14, STEEL, 4)
b = table(380, FLOOR) + tum(150, 420) + tum(650, 420) + bowl + tum(90, 500) + tum(710, 500) + poly([(90, 230), (600, 120), (720, 170), (210, 290)], CARD) + hand(690, 120, .8, 160) + arrow(150, 300, 150, 190, 7, RED) + L(400, 490, 'It was a bowl!', 30)
save('setup.e2.2', 'Say your guess, then lift the card', b)
b = rect(190, 110, 420, 400, '#ecd3a8', 6, 'stroke-dasharray="12 9"') + ''.join(circ(x, y, 32, STEEL) for x in (230, 570) for y in (150, 470)) + circ(400, 310, 34, '#efdcb4') + circ(400, 310, 19, '#3d4a66') + circ(400, 310, 8, STEEL) + ''.join(circ(110, y, 17, c) for y, c in [(190, BLUE), (250, GRN), (310, YEL), (370, RED), (430, PUR)]) + ''.join(arrow(136, y, 182, y, 5) for y in (190, 250, 310, 370, 430)) + L(400, 264, 'battery in dough', 25) + L(692, 300, 'the card,', 24) + L(692, 330, 'see-through', 24) + L(82, 150, 'marbles', 24)
save('setup.e2.3', 'Seen from above', b, 'Where will the marbles come out?')
b = rad(100, 170) + rect(390, 90, 12, 160, YEL, 3) + rect(620, 90, 18, 160, '#262a52', 3) + ''.join(dashed([(172, 170 + d * .2), (612, 170 + d)], '#b88a10', 3) + dot(290, 170 + d * .47, 7, YEL) + flash(629, 170 + d, 14, '#9be38b') for d in (-50, 0, 50)) + L(396, 285, 'thin metal', 25) + L(630, 285, 'screen', 25) + L(240, 100, 'alpha particles', 24)
b += line([(40, 310), (760, 310)], 2) + ''.join(d + L(130, y + 9, '', 24) + L(200, y + 9, s, 27, 'start') for y, d, s in [(360, circ(120, 360, 18, BLUE), 'your marble is an alpha particle'), (430, rect(84, 416, 72, 28, CARD, 3), 'your card is the sheet of metal'), (500, rect(109, 472, 22, 56, '#3d4a66', 4), 'your battery is the nucleus of an atom')])
save('setup.e2.4', 'The real experiment', b)
# e3
paperb = poly([(90, 520), (710, 520), (640, 400), (160, 400)], WHITE)
steam = ''.join(path(f'M{x},170 q14,-16 0,-32 q-14,-16 0,-32', w=5, col='#9aa3b5') for x in (220, 250, 280))
two = lambda a='', c='': table(360) + paperb + glass(170, 200, 160, 250, '#cfe6f0', extra=a) + glass(470, 200, 160, 250, extra=c) + L(250, 490, 'hot', 32, c=RED) + L(550, 490, 'cold', 32, c=BLUE)
save('setup.e3.0', 'Filled just as high', two() + steam, 'A grown-up pours the hot water. Wait one minute.')
drp = lambda x: rect(x - 11, 96, 22, 50, '#f0a0a0', 8) + poly([(x - 8, 146), (x + 8, 146), (x, 176)], '#e9eef5') + path(f'M{x},188 C{x + 9},202 {x + 11},208 {x},216 C{x - 11},208 {x - 9},202 {x},188Z', RED)
save('setup.e3.1', 'One drop in each, at the same moment', two() + drp(250) + drp(550), "Don't stir! Look after 1, 3 and 5 minutes.")
b = glass(50, 120, 280, 360, '#cfe6f0') + arrow(190, 440, 190, 250, 9, RED) + path('M165,235 C150,215 95,215 95,260 L98,400', w=7, col=BLUE) + arrow(98, 380, 100, 430, 7, BLUE) + path('M215,235 C230,215 285,215 285,260 L282,400', w=7, col=BLUE) + arrow(282, 380, 280, 430, 7, BLUE) + L(190, 340, '', 24) + L(190, 515, 'warm water rises,', 25) + L(190, 543, 'cooler water sinks', 25)
b += circ(590, 300, 165, '#eef7ff') + ''.join(circ(590 + dx, 300 + dy, 13, '#c2406a') for dx, dy in [(0, 0), (-24, -10), (22, -16), (-10, 24), (20, 16), (2, -32)]) + ''.join(water(*at(590, 300, 118, d), .55, d) + arrow(*at(590, 300, 92, d), *at(590, 300, 56, d), 4, BLUE) for d in range(15, 375, 60)) + L(590, 515, 'water molecules bump', 25) + L(590, 543, 'the colour about', 25)
save('setup.e3.2', 'Two things move the colour', b)
# a1
R = random.Random(21); D50 = []
while len(D50) < 50:
    q = (round(R.gauss(0, 78), 1), round(R.gauss(0, 78), 1))
    if math.hypot(*q) < 205 and math.hypot(*q) > 15: D50.append(q)
sheet = lambda cx, cy, s: ''.join(dot(round(cx + x * s, 1), round(cy + y * s, 1), 5) for x, y in D50) + circ(cx, cy, 10, RED)
b = paper(150, 90, 500, 450) + ''.join(f'<circle cx="400" cy="315" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for r in (70, 135, 210)) + sheet(400, 315, 1) + L(75, 250, 'near', 26, c=BLUE) + arrow(108, 255, 352, 290, 3, BLUE) + L(725, 190, 'a bit', 26, c=BLUE) + L(725, 220, 'further', 26, c=BLUE) + arrow(690, 218, 512, 262, 3, BLUE) + L(75, 440, 'far', 26, c=BLUE) + arrow(104, 435, 222, 400, 3, BLUE)
save('setup.a1.2', 'Three rings to help you count', b, 'bangle, katori, plate')
b = paper(40, 110, 320, 340) + sheet(200, 280, .68) + L(200, 490, 'your dots', 30) + soft(600, 280, 165, PUR, .08) + cloud(600, 280, 420, 68, 8, 4, most=2.3) + circ(600, 280, 8, RED) + L(600, 490, 'an electron cloud', 30) + dashed([(212, 284), (588, 284)], RED, 4) + L(400, 534, 'the bindi stands for the nucleus', 25, c=RED)
save('setup.a1.3', 'Two pictures that look alike', b, 'Each dot is a place where an electron was found.')
# a2, a3, a5, a6
b = '<rect x="0" y="400" width="800" height="200" fill="#8fc76a"/>' + line([(0, 400), (800, 400)], 4) + flat(430, 384, 1.8) + ''.join(arrow(x, 480, x, 412, 7, RED) for x in (370, 430, 490, 550)) + L(460, 525, 'its electrons push back', 30)
save('setup.a2.3', 'Press your hand on the ground', b)
R = random.Random(5); cube = lambda x, y, s: poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], WHITE) + poly([(x, y), (x + s * .35, y - s * .3), (x + s * 1.35, y - s * .3), (x + s, y)], '#eef2f7') + poly([(x + s, y), (x + s * 1.35, y - s * .3), (x + s * 1.35, y + s * .7), (x + s, y + s)], '#dbe2ec')
b = lens(200, 290, 150, cube(110, 250, 52) + cube(210, 210, 64) + cube(190, 330, 46) + cube(262, 320, 40), '#5a6178') + L(200, 510, 'grains of salt', 28) + arrow(380, 290, 450, 290, 7, RED)
b += ''.join(ball(500 + 56 * i, 180 + 56 * j, 26 if (i + j) % 2 else 18, '#a9d8a0' if (i + j) % 2 else '#f3c58a') for i in range(5) for j in range(5)) + L(612, 480, 'sodium (small) and', 25) + L(612, 510, 'chlorine (big) in rows', 25)
save('setup.a3.2', 'Why are they little cubes?', b)
b = path('M70,360 C60,250 190,220 230,300 C200,290 130,300 120,380Z', '#f29a2e') + L(140, 440, 'orange peel', 28) + ''.join(dot(x, y, 7, '#e07b1a') for x, y in [(250, 290), (285, 270), (300, 305), (340, 260), (372, 300), (410, 262), (440, 305), (480, 280), (515, 306), (540, 284), (568, 302)]) + L(400, 225, 'molecules, too small to see', 25)
b += path('M800,140 C690,140 680,200 676,250 C668,290 600,300 604,326 C608,344 640,340 660,344 C664,380 660,420 700,440 L800,440Z', SKIN) + dot(720, 220, 8) + L(715, 500, 'your nose', 28)
save('setup.a5.2', 'What got into your nose?', b)
b = stairs(200, 500, 125, [80, 110, 110]) + line([(200, 300), (575, 80)], 8, f'stroke="{RED}"') + ''.join(line([(x, y), (x, y2)], 5) for x, y, y2 in [(215, 292, 420), (385, 192, 310), (510, 118, 200)]) + person(262, 248, .62, '#e98a2e') + line([(246, 340), (246, 418)], 13, f'stroke="{INK}"') + line([(276, 340), (276, 418)], 13, f'stroke="{INK}"')
b += arrow(298, 395, 350, 322, 8, RED) + L(118, 290, '“Heat!”', 30, c=RED) + L(118, 322, 'one step up', 24) + L(686, 420, '“Let go!”', 30) + L(686, 452, 'one step down', 24) + arrow(425, 290, 318, 372, 8, '#c98f00') + flash(425, 250, 26) + L(686, 484, '“Yellow!”', 28, c='#a87400')
save('setup.a6.1', 'You are the electron', b, 'Hold the rail, and jump only one step.')
b = ''
for x, h, c, s, t in ((60, 95, '#e0342b', 'strontium', 'red'), (305, 125, YEL, 'sodium', 'yellow'), (550, 165, '#27b3a4', 'copper', 'blue-green')): b += stairs(x, 440, 95, [60, h]) + circ(x + 142, 440 - 60 - h - 20, 18, PUR) + arrow(x + 120, 440 - 60 - h - 4, x + 62, 358, 7) + flash(x + 42, 200, 38, c) + L(x + 95, 480, s, 29) + L(x + 95, 514, t, 26)
save('setup.a6.2', 'Another atom, another step, another colour', b, 'The higher the drop, the bluer the light')
# c1, c2, p1, g1, g2
b = table(430) + person(200, 260, 1.05, '#c9638a', look=2) + person(600, 260, 1.05, GRN, look=-2) + rect(90, 84, 330, 84, WHITE, 20) + poly([(190, 166), (230, 166), (205, 198)], WHITE) + L(255, 136, 'Air is nothing!', 32) + glass(360, 340, 70, 88, '#f4fbff', 0) + f'<ellipse class="o" cx="480" cy="376" rx="36" ry="46" fill="#f29ab0"/>' + L(620, 140, 'How can you', 28) + L(620, 172, 'show it is there?', 28)
save('setup.c1.0', '', b)
b = rect(60, 110, 680, 300, '#262a52', 14) + ibm(110, 160, 36, 14) + poly([(690, 20), (760, 20), (648, 322), (640, 318)], STEEL) + L(400, 462, 'A needle moved one atom at a time.', 29)
save('setup.c2.0', '', b, 'Every dot is one atom. There are 35.')
b = lens(290, 290, 190, L(250, 365, 'A', 290) + line([(360, 160), (360, 365)], 5) + ''.join(line([(345, y), (375, y)], 5) for y in (160, 262, 365)), WHITE, -1) + L(645, 220, '1 mm: 5 million atoms', 26) + L(645, 324, '1 mm: 5 million atoms', 26) + line([(520, 380), (770, 380)], 4) + L(645, 420, '10 million atoms high', 29, c=RED) + dashed([(382, 211), (496, 211)]) + dashed([(382, 315), (496, 315)])
save('setup.c2.2', 'A letter 2 millimetres high', b)
def seedball(cx, cy, r=17): return ''.join(f'<ellipse class="o" cx="{round(cx + x, 1)}" cy="{round(cy + y, 1)}" rx="{r}" ry="{r * .8}" fill="{"#5a3420" if k % 2 else "#f1e2bd"}"/>' for k, (x, y) in enumerate([at(0, 0, 2.4 * r, d) for d in range(0, 360, 45)] + [at(0, 0, 1.1 * r, d) for d in (20, 110, 200, 290)]))
plate = lambda cx, cy, r: circ(cx, cy, r, PAPER) + f'<circle cx="{cx}" cy="{cy}" r="{r - 18}" fill="none" stroke="#cfc6ae" stroke-width="3"/>'
b = '<rect x="0" y="66" width="800" height="300" fill="#262a52"/>' + table(366) + path('M640,110 A55,55 0 1 0 690,190 A45,45 0 0 1 640,110Z', '#ffe9a8') + '<ellipse class="o" cx="380" cy="440" rx="190" ry="56" fill="#fffdf5"/>' + seedball(380, 405, 19) + L(380, 545, 'the nucleus is drying', 28)
save('setup.p1.2', 'Wait until tomorrow', b)
def cotton(cx, cy, R1, seed=4):
    R = random.Random(seed); o = ''
    for _ in range(90): d = abs(R.gauss(0, R1 * .48)); x, y = at(cx, cy, min(d + 30, R1), R.uniform(0, 360)); o += soft(x, y, R.randint(20, 32), '#c3cfe4', .32)
    return o
E6 = [(-80, -50), (60, -85), (110, 30), (-45, 90), (30, 75), (-130, 40)]
md = lambda cx, cy: plate(cx, cy, 205) + cotton(cx, cy, 165) + seedball(cx, cy, 15) + ''.join(rect(cx + x - 11, cy + y - 11, 22, 22, WHITE, 3) + dot(cx + x, cy + y, 6, PUR) for x, y in E6)
save('setup.p1.3', 'Cotton wool for the cloud', md(300, 310) + L(650, 200, 'thick near', 26) + L(650, 230, 'the middle', 26) + arrow(585, 225, 358, 290, 4) + L(650, 400, '6 pen dots on', 26) + L(650, 430, 'bits of paper', 26) + arrow(560, 405, 426, 345, 4))
save('setup.p1.4', 'Name the parts', md(400, 310) + ''.join(L(x, y, s, 27) + arrow(*p, *q, 4) for x, y, s, p, q in [(95, 160, 'nucleus', (130, 172), (350, 290)), (690, 170, 'proton', (660, 182), (432, 286)), (95, 470, 'neutron', (140, 455), (362, 330)), (680, 430, 'electron', (620, 422), (520, 346))]) + L(680, 462, 'cloud', 27), 'What is wrong in the model?')
def card(x, y, s, body, w=170, h=220): return rect(x - w / 2, y - h / 2, w, h, WHITE, 14) + body + L(x, y + h / 2 - 20, s, 25)
ele = '<ellipse class="o" cx="215" cy="270" rx="62" ry="42" fill="#9aa3b5"/>' + ''.join(rect(x, 296, 20, 44, '#9aa3b5', 4) for x in (172, 236)) + circ(278, 250, 30, '#9aa3b5') + path('M300,262 C318,290 306,320 318,334', w=12, col='#9aa3b5') + f'<ellipse class="o" cx="262" cy="252" rx="16" ry="24" fill="#b9c0cf"/>' + dot(290, 243, 4)
ant = ''.join(dot(x, 290, r) for x, r in [(556, 9), (574, 7), (592, 12)]) + ''.join(line([(572 + d, 290), (572 + d * 1.9, 306)], 2) + line([(572 + d, 290), (572 + d * 1.9, 274)], 2) for d in (-9, 0, 9))
save('setup.g1.0', 'Cut out the cards', card(235, 295, 'elephant', ele, 240, 260) + card(575, 295, 'ant', ant, 240, 260) + scissors(360, 490, .8), 'Which is bigger?')
b = card(160, 300, 'a coin', circ(160, 275, 52, STEEL) + L(160, 290, '₹1', 40), 210, 280) + card(400, 300, 'a mustard seed', circ(400, 275, 22, '#d99a2a'), 210, 280) + card(640, 300, 'hydrogen atom', cloud(640, 275, 150, 24, 2, 3) + circ(640, 275, 5, RED), 210, 280)
save('setup.g1.1', 'Practise with three cards', b, 'The pictures are not drawn to size. Which comes first?')
SP = {6: (1, 270), 7: (1, 40), 8: (1, 150), 4: (2, 300), 5: (2, 350), 9: (2, 110), 10: (2, 200), 2: (3, 270), 3: (3, 0), 11: (3, 90), 12: (3, 180)}
cnt = {2: 1, 3: 1, 4: 2, 5: 2, 6: 3, 7: 4, 8: 3, 9: 2, 10: 1, 11: 1, 12: 0}
b = '<rect width="800" height="600" fill="#f2dcb0"/>' + ''.join(f'<circle cx="400" cy="306" r="{r}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 9"/>' for r in (70, 132, 194)) + circ(400, 306, 15, RED)
for n, (k, d) in SP.items():
    x, y = at(400, 306, 8 + 62 * k, d); b += circ(x, y, 25, PAPER) + L(x, y + 9, n, 25) + ''.join(f'<ellipse class="o" cx="{round(x + math.cos(q) * 34, 1)}" cy="{round(y + math.sin(q) * 31, 1)}" rx="11" ry="8" fill="#5a3420"/>' for q in [m * 1.05 + .6 for m in range(cnt[n])])
save('setup.g2.2', 'After 20 rolls', b, 'Where are most of the seeds?')
b = '<rect width="800" height="600" fill="#262a52"/>' + poly([(190, 300), (620, 110), (620, 470)], '#ffe9a8') + rect(70, 262, 90, 50, '#7d8796', 8) + poly([(160, 256), (196, 240), (196, 334), (160, 318)], STEEL) + person(520, 240, .85, '#e98a2e', look=-2) + circ(330, 520, 24, WHITE) + path('M316,512 l12,14 l16,-18', w=3) + arrow(380, 520, 470, 520, 5, WHITE) + L(700, 250, 'found', 30, c=WHITE) + L(700, 284, 'here!', 30, c=WHITE) + L(190, 470, 'a torch or a paper ball', 26, c=WHITE)
save('setup.g2.3', '', b + big(400, 50, 'Who is doing the measuring?', 34, WHITE))
# ---------- cuts down to the atom, two flashcards and four game cards ----------
b = ''
for k, (n, w, c) in enumerate((('scissors stop', 8, RED), ('a hair', 12, '#c9975b'), ('a red blood cell', 15, '#d9503f'), ('a bacterium', 17, GRN), ('a virus', 21, BLUE), ('an atom', 31, PUR), ('an atom’s middle', 45, '#7d8796'))):
    y = 84 + 66 * k; b += L(262, y + 35, n, 28, 'end') + rect(280, y, w * 9.6, 48, c, 4) + L(280 + w * 9.6 + 14, y + 36, w, 32, 'start')
save('expl.2.2', 'How many cuts in half?', b, 'You start with a strip of 24 centimetres')
b = soft(330, 300, 190, PUR, .13) + cloud(330, 300, 420, 92, 5, most=1.95) + clump(330, 300, 'pnpnpn', 11, False) + line([(345, 292), (560, 200)], 4) + L(575, 198, 'nucleus', 32, 'start') + L(575, 232, 'in the middle', 25, 'start') + line([(440, 365), (560, 400)], 4) + L(575, 402, 'electrons', 32, 'start') + L(575, 436, 'around it', 25, 'start')
save('term.2', 'One atom', b, 'About 5 million in a row make 1 millimetre')
b = '<ellipse class="o" cx="400" cy="310" rx="330" ry="215" fill="#8fc46a"/><ellipse cx="400" cy="310" rx="295" ry="186" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="12 10"/>' + rect(374, 235, 52, 150, '#e6cf9a', 2) + dot(400, 310, 5) + line([(412, 306), (475, 275)], 4) + L(485, 250, 'a peppercorn:', 28, 'start') + L(485, 284, 'the nucleus', 28, 'start') + L(285, 408, 'the ground:', 28) + L(285, 441, 'the whole atom', 28)
save('term.5', 'If an atom were as big as a cricket ground', b)
save('card.g1.18', '', soft(400, 300, 250, PUR, .12) + cloud(400, 300, 700, 115, 9, 5, most=2.05) + ball(400, 300, 17, RED, '+', WHITE, 30))
save('card.g1.17', '', ball(290, 390, 82, WHITE, 'H', fs=64) + ball(510, 390, 82, WHITE, 'H', fs=64) + ball(400, 265, 130, RED, 'O', WHITE, 100))
save('card.g1.8', '', path('M150,210 C190,400 400,500 640,385 L668,352 C660,330 640,322 622,330 C470,372 300,330 205,190 L196,150 L168,148 Z', '#f6cf3d') + path('M172,205 C235,385 420,455 640,362', w=4, col='#b88d12') + poly([(150, 212), (205, 190), (196, 150), (168, 148)], '#8a6a2c') + path('M640,385 L668,352 L650,334 L628,352 Z', '#5a4326'))

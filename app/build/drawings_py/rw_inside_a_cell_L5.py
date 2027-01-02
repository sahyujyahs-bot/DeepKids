"""The pictures of sci.what-is-life.inside-a-cell.L5: cards, flashcards, steps, things needed, game cards, story.
python3 app/build/drawings_py/rw_inside_a_cell_L5.py <out dir>   writes <key>.svg; render with render_svg.js and add with add_drawing.py.
Everywhere: purple = nucleus, red line = DNA, dark dot = ribosome, orange = mitochondrion, pink = ER, gold = Golgi body,
yellow bubble = vesicle, red dot = protein, blue beaded tube = microtubule, green with a wall = bacterium."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin, tube
from l5_two_strands import big
O = sys.argv[1]
CELL, MEM, NUC, DNA, MITO, MIN = '#fdeccb', '#c98436', '#cdb9ea', '#c0392b', '#f4b183', '#c8602b'
BAC, WALL, ER, GOL, VES, PRO, RIB, MT = '#d9edc0', '#4f8f3a', '#f5bccb', '#f0c04e', '#ffe889', '#d23c2a', '#33406e', '#8fc1ee'
WATER, GREY, GREEN, ORANGE, RED, BLUE, WHITE = '#cfe8f7', '#8b93a7', '#3f9a5a', '#ee8a2c', '#b3261e', '#2f6fb5', '#ffffff'
def save(key, title, body, foot=None):
    t = big(400, 50, title, 34 if len(title) < 38 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 23, '#0f6b64') if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def L(x, y, s, size=26, col=INK, a='middle'): return ''.join(big(x, y + i * size * 1.15, t, size, col, a) for i, t in enumerate(s.split('|')))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([q(.55), (x2, y2), q(-.55)], w, st)
def bend(x1, y1, cx, cy, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - cy, x2 - cx); q = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return path(f'M{x1},{y1} Q{cx},{cy} {x2},{y2}', w=w, col=col) + line([q(.55), (x2, y2), q(-.55)], w, st)
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3)
def P(cx, cy, r, d): return cx + r * math.cos(math.radians(d)), cy + r * math.sin(math.radians(d))
def ring(cx, cy, r, f, col=MEM, w=8): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{col}" stroke-width="{w}"/>'
def rr(x, y, w, h, r, f, col=INK, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{col}" stroke-width="{sw}"/>'
def dnaring(cx, cy, r, w=4): return path('M' + ' L'.join(f'{cx + (r + r * .18 * math.sin(k * 1.25)) * math.cos(k * math.pi / 30):.1f},{cy + .62 * (r + r * .18 * math.sin(k * 1.25)) * math.sin(k * math.pi / 30):.1f}' for k in range(60)) + 'Z', w=w, col=DNA)
def bact(cx, cy, w, wall=True, dna=True, rot=0, rib=True):
    h = w * .5; b = rr(-w / 2, -h / 2, w, h, h / 2, BAC, WALL if wall else MEM, max(3, w * .035))
    if wall and w > 150: b += rr(-w / 2 + w * .035, -h / 2 + w * .035, w * .93, h - w * .07, h / 2 - w * .035, 'none', MEM, max(2, w * .012))
    if dna: b += dnaring(0, 0, w * .2, max(2, w * .016))
    if rib:
        R = random.Random(4)
        for k in range(9): a = k * 40 + 10; b += dot(round(w * .36 * math.cos(math.radians(a)), 1), round(h * .33 * math.sin(math.radians(a)), 1), max(1.6, w * .016), RIB)
    return g(b, cx, cy, 1, rot)
def nuc(cx, cy, r):
    b = ring(cx, cy, r, NUC, '#7d5fb2', max(3, r * .08))
    for k in range(3): y = cy - r * .4 + k * r * .4; b += path(f'M{cx - r * .55},{y} q{r * .28},{-r * .3} {r * .55},0 t{r * .55},0', w=max(2, r * .07), col=DNA)
    return b
def mito(cx, cy, w, rot=0, dna=False):
    h = w * .5; n = 7; x0 = -w * .4; s = w * .8 / n
    z = f'M{x0},0 ' + ' '.join(f'L{x0 + s * (k + .25):.1f},{(-1 if k % 2 else 1) * h * .3:.1f} L{x0 + s * (k + .75):.1f},{(-1 if k % 2 else 1) * h * .3:.1f}' for k in range(n)) + f' L{-x0},0'
    b = rr(-w / 2, -h / 2, w, h, h / 2, MITO, MIN, max(3, w * .03)) + path(z, w=max(2, w * .03), col=MIN)
    return g(b, cx, cy, 1, rot)
def ves(cx, cy, r, n=4, col=PRO, f=VES):
    b = ring(cx, cy, r, f, MEM, max(3, r * .13))
    for k in range(n): x, y = P(cx, cy, r * .42 if n > 1 else 0, k * 360 / n + 20); b += dot(round(x, 1), round(y, 1), max(2, r * .17), col)
    return b
def golgi(cx, cy, w, n=5, gap=30, th=15, rot=0):
    b = ''
    for k in range(n): y = (k - (n - 1) / 2) * gap; c = w * .5 * (1 - .07 * abs(k - (n - 1) / 2)); b += tube(f'M{-c},{y + 14} Q0,{y - 18} {c},{y + 14}', th, GOL)
    return g(b, cx, cy, 1, rot)
def erough(cx, cy, r0, n=3, gap=30, d0=-60, d1=60, th=14, rib=True):
    b = ''
    for k in range(n):
        r = r0 + k * gap; x1, y1 = P(cx, cy, r, d0); x2, y2 = P(cx, cy, r, d1); b += tube(f'M{x1:.0f},{y1:.0f} A{r},{r} 0 0 1 {x2:.0f},{y2:.0f}', th, ER)
        if rib:
            for d in range(d0 + 4, d1, max(5, int(900 / r))): x, y = P(cx, cy, r + th / 2 + 4, d); b += dot(round(x, 1), round(y, 1), 4.5, RIB)
    return b
def mt(x1, x2, y, r=11):
    n = round((x2 - x1 - 2 * r) / (r * 1.85)); st = (x2 - x1 - 2 * r) / n
    b = rr(x1, y - r * 1.9, x2 - x1, r * 3.8, 4, '#d6e8fa', INK, 2)
    for j in (-1, 1):
        b += ''.join(f'<circle cx="{x1 + r + k * st:.1f}" cy="{y + j * r * .92:.1f}" r="{r * .9:.1f}" fill="{MT}" stroke="{INK}" stroke-width="2"/>' for k in range(n + 1))
    return b
def kin(x, y, s=1, d=1, vr=46, stride=44, c1=GREEN, c2=ORANGE, load=True, lift=0):
    """a motor protein whose feet stand on y; d = direction; the front foot is c2"""
    X = lambda v: x + d * v * s; f1, f2 = (X(-stride / 2), y), (X(stride / 2), y - lift * s)
    b = line([(X(0), y - 62 * s), (f1[0], f1[1] - 12 * s)], 7 * s, f'stroke="{c1}"') + line([(X(0), y - 62 * s), (f2[0], f2[1] - 12 * s)], 7 * s, f'stroke="{c2}"')
    b += line([(X(0), y - 62 * s), (X(0), y - 118 * s)], 9 * s, 'stroke="#5d6b8f"')
    b += el(f1[0], f1[1] - 11 * s, 17 * s, 11 * s, c1) + el(f2[0], f2[1] - 11 * s, 17 * s, 11 * s, c2)
    return b + (ves(x, y - 118 * s - vr, vr) if load else '')
def fold(cx, cy, s=1, col='#e98b7c', n=7, seed=1):
    """a folded protein: one thick wandering line in a clump"""
    R = random.Random(seed); pts = [(cx + s * 34 * math.cos(a * 2.4) * (.45 + .55 * R.random()), cy + s * 30 * math.sin(a * 2.4) * (.45 + .55 * R.random())) for a in range(n + 4)]
    d = f'M{pts[0][0]:.0f},{pts[0][1]:.0f} ' + ' '.join(f'Q{pts[i][0]:.0f},{pts[i][1]:.0f} {(pts[i][0] + pts[i + 1][0]) / 2:.0f},{(pts[i][1] + pts[i + 1][1]) / 2:.0f}' for i in range(1, len(pts) - 1))
    return tube(d, 13 * s, col)
def beads(pts, lab=0, r=11, c='#e98b7c', lc='#ffd21f'): return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{lc if i < lab else c}" stroke="{INK}" stroke-width="3"/>' for i, (x, y) in enumerate(pts))
def wav(x, y, n, dx=20, amp=12): return [(x + i * dx, y + amp * math.sin(i * 1.1)) for i in range(n)]
def ribo(x, y, s=1, f='#6f7fb5'): return el(x, y - 16 * s, 46 * s, 32 * s, f) + el(x, y + 18 * s, 38 * s, 20 * s, '#9aa7d4')
def tag(x, y, t, col='#ffd21f', w=40): return rr(x - w / 2, y - 19, w, 38, 7, col) + big(x, y + 10, t, 27)
def cellmem(y, x1=40, x2=760, w=16): return f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="{w}" fill="{MEM}" stroke="{INK}" stroke-width="2"/>'
def mol(x, y, s=1, n=1):  # water (n=1) or hydrogen peroxide (n=2)
    if n == 1: return circ(x - 34 * s, y + 26 * s, 20 * s, WHITE) + circ(x + 34 * s, y + 26 * s, 20 * s, WHITE) + circ(x, y, 32 * s, PRO)
    return circ(x - 50 * s, y + 32 * s, 20 * s, WHITE) + circ(x + 50 * s, y - 32 * s, 20 * s, WHITE) + circ(x - 25 * s, y, 32 * s, PRO) + circ(x + 25 * s, y, 32 * s, PRO)
def o2(x, y, s=1): return circ(x - 24 * s, y, 32 * s, PRO) + circ(x + 24 * s, y, 32 * s, PRO)
def bigcell(cx, cy, r, parts=True):
    s = r / 200; b = ring(cx, cy, r, CELL, MEM, max(5, 9 * s)); nx, ny = cx - 45 * s, cy - 10 * s
    b += nuc(nx, ny, 62 * s)
    if parts:
        b += erough(nx, ny, 84 * s, 2, 22 * s, -55, 40, 10 * s, s > .7) + golgi(cx + 110 * s, cy + 45 * s, 74 * s, 4, 15 * s, 8 * s, 60)
        for x, y, a in ((-130, -90, 30), (-60, 130, -10), (50, -140, 15), (-140, 60, 80), (70, 140, 20)): b += mito(cx + x * s, cy + y * s, 42 * s, a)
    return b
def strip(x, y, s=54, hi=(), btn=None, lab=True, start=True):
    b = ''
    for k in range(13):
        v = abs(k - 6); xx = x + k * s; b += rr(xx, y, s, s, 0, '#ffe17a' if v in hi and v else WHITE, INK, 3)
        if v: b += big(xx + s / 2, y + s * .68, str(v), 27)
    b += L(x + 6.5 * s, y + s + 32, 'START', 24)
    if btn is not None: b += circ(x + (6.5 + btn) * s, y + s / 2, s * .33, '#58a4dd') + dot(x + (6.5 + btn) * s - 5, y + s / 2, 3) + dot(x + (6.5 + btn) * s + 5, y + s / 2, 3)
    return b
def coin(x, y, t, r=40): return circ(x, y, r, '#e3e6ee') + big(x, y + 9, t, 24)
def bean(x, y, w, rot=0): return g(f'<path class="o" d="M{-w / 2},0 C{-w / 2},{-w * .34} {w / 2},{-w * .34} {w / 2},0 C{w / 2},{w * .3} {w * .2},{w * .26} 0,{w * .14} C{-w * .2},{w * .26} {-w / 2},{w * .3} {-w / 2},0Z" fill="#8e2f33"/>', x, y, 1, rot)
def glass(x, y, w, h, lvl=.6, f=WATER): t = w * .1; yy = y + h * (1 - lvl); return f'<path d="M{x + t * (1 - lvl) * .9 + 2},{yy} L{x + w - t * (1 - lvl) * .9 - 2},{yy} L{x + w - t},{y + h} L{x + t},{y + h}Z" fill="{f}"/>' + path(f'M{x},{y} L{x + t},{y + h} L{x + w - t},{y + h} L{x + w},{y}', w=4, col=INK)
def block(x, y, s, f='#f3e3a0'): d = s * .28; top, side = ('#e9bba9', '#bf7f6a') if f == '#d9a08c' else ('#fbf0c0', '#dcc97e'); return poly([(x, y), (x + d, y - d), (x + s + d, y - d), (x + s, y)], top) + poly([(x + s, y), (x + s + d, y - d), (x + s + d, y + s - d), (x + s, y + s)], side) + rect(x, y, s, s, f, 0)
def clock(x, y, r, h, m=0):
    b = circ(x, y, r, WHITE)
    for k in range(12): a = k * 30; x1, y1 = P(x, y, r * .82, a); x2, y2 = P(x, y, r * .93, a); b += thin(x1, y1, x2, y2, INK, 3)
    x1, y1 = P(x, y, r * .5, h * 30 + m / 2 - 90); x2, y2 = P(x, y, r * .74, m * 6 - 90); return b + thin(x, y, x1, y1, INK, 7) + thin(x, y, x2, y2, INK, 4)
def ruler(x, y, cm, px, lab=True, h=46):
    b = rr(x - 12, y, cm * px + 24, h, 4, '#ffdf87', INK, 3)
    for k in range(cm * 10 + 1): b += thin(x + k * px / 10, y, x + k * px / 10, y + (20 if k % 10 == 0 else 14 if k % 5 == 0 else 9), INK, 2)
    return b + (''.join(big(x + k * px, y + h - 5, str(k), 20) for k in range(cm + 1)) if lab else '')
# ------------------------------------------------------------------ opening
def two():
    b = bigcell(520, 315, 215) + bact(140, 315, 150)
    for (x, y) in ((110, 290), (165, 335), (140, 350), (185, 300)): b += dot(x, y, 5, PRO)
    for a in (-75, 15, 95, 200):
        x1, y1 = P(480, 305, 75, a); x2, y2 = P(520, 315, 205, a); b += thin(x1, y1, x2, y2, BLUE, 6)
        mx, my = x1 + .72 * (x2 - x1), y1 + .72 * (y2 - y1); b += ves(mx, my, 15, 3)
    return b
save('hook', 'Both of them are alive', two() + L(140, 440, 'a bacterium') + L(140, 472, '(drawn larger than she is)', 20) + L(520, 560, 'a cell of yours'), None)
save('summary', '', two() + L(140, 440, 'a bacterium', 28) + L(520, 570, 'a cell of yours, with tracks', 28))
b = bigcell(530, 300, 200) + bact(180, 300, 40) + L(180, 360, 'a bacterium|2 micrometres long') + L(530, 535, 'a skin cell, 20 micrometres wide')
save('intro.0', 'The same scale for both', b)
b = ruler(200, 100, 4, 100, True, 60) + poly([(300, 162), (310, 162), (750, 235), (50, 235)], '#fdeccb') + rect(299, 101, 12, 20, RED, 0) + rect(50, 235, 700, 20, '#ffdf87', 0) + L(400, 290, 'one millimetre, much larger', 27)
b += ''.join(f'<circle cx="{57 + 14 * k}" cy="345" r="6.4" fill="{NUC}" stroke="{INK}" stroke-width="1.5"/>' for k in range(50)) + L(400, 395, '50 skin cells fit in it side by side')
b += ''.join(f'<rect x="{50 + 1.4 * k:.1f}" y="446" width="1" height="5" fill="{WALL}"/>' for k in range(500)) + L(400, 495, '500 bacteria fit in it, end to end')
save('intro', 'Smaller than a millimetre', b)
# ------------------------------------------------------------------ cards
b = ''.join(bact(x, y, 200, rot=a) for x, y, a in ((150, 170, 25), (400, 150, -12), (650, 190, 50), (190, 340, -60), (420, 320, 30), (640, 400, -20), (340, 480, 8)))
save('expl.0.0', 'Bacteria from a gut', b)
b = L(140, 120, 'DNA') + ''.join(thin(140 - 45 * math.cos(k * .55), 150 + k * 22, 140 + 45 * math.cos(k * .55), 150 + k * 22, '#e8a29a', 5) for k in range(15)) + path('M' + ' L'.join(f'{140 + 45 * math.cos(k * .11):.1f},{150 + k * 4.4:.1f}' for k in range(71)), w=7, col=DNA) + path('M' + ' L'.join(f'{140 - 45 * math.cos(k * .11):.1f},{150 + k * 4.4:.1f}' for k in range(71)), w=7, col=DNA)
b += L(140, 505, 'holds the recipe') + arrow(215, 300, 285, 300) + L(390, 120, 'ribosome') + ribo(390, 290, 1.5) + beads([(390, 365), (396, 390), (384, 414), (392, 438), (404, 460), (392, 482)]) + L(390, 528, 'joins the pieces') + arrow(490, 300, 560, 300) + L(670, 120, 'protein') + fold(670, 300, 2, n=9) + L(670, 505, 'folded into a shape')
save('expl.0.1', 'From the recipe to a protein', b)
b = bigcell(560, 300, 205, False)
for x, y, a in ((-140, -70, 30), (-60, 140, -10), (60, -150, 15), (-150, 60, 80), (110, 110, 20), (140, -40, 60), (40, 60, 0)): b += mito(560 + x, 300 + y, 41, a)
R = random.Random(7)
for k in range(70):
    a, d = R.uniform(0, 360), R.uniform(90, 185); x, y = P(560, 300, d, a)
    if math.hypot(x - 515, y - 290) > 72: b += dot(round(x), round(y), 2.2, RIB)
b += bact(130, 300, 41) + L(130, 370, 'a bacterium') + L(560, 545, 'a cell of yours') + L(315, 150, 'nucleus') + ptr(372, 155, 470, 250) + L(290, 480, 'mitochondria') + ptr(375, 465, 400, 372) + ptr(375, 478, 482, 444)
save('expl.0.2', 'The same scale for both', b)
def walk(seed, n=60):
    R = random.Random(seed); x, y = 400, 300; pts = [(x, y)]
    while len(pts) < n:
        a = R.uniform(0, 2 * math.pi); d = R.uniform(40, 85); nx, ny = x + d * math.cos(a), y + d * math.sin(a)
        if 70 < nx < 730 and 90 < ny < 500: x, y = nx, ny; pts.append((x, y))
    return pts
pts = max((walk(k) for k in range(300)), key=lambda p: (100 < math.dist(p[0], p[-1]) < 150) * (max(q[0] for q in p) - min(q[0] for q in p)))
save('expl.1.0', 'The way of one molecule', line([(round(a), round(c)) for a, c in pts], 4, f'stroke="{BLUE}"') + circ(*map(round, pts[0]), 14, GREEN) + circ(*map(round, pts[-1]), 14, PRO) + L(150, 540, 'green: start', 27, GREEN) + L(640, 540, 'red: now', 27, PRO))
R = random.Random(3); b = rr(50, 90, 700, 400, 10, WATER) + dashed([(400, 95), (400, 485)], GREY, 4)
def spread(n, x0, x1, y0, y1, md=36, seed=1):
    R = random.Random(seed); out = []; t = 0
    while len(out) < n and t < 9000:
        t += 1; p = (R.uniform(x0, x1), R.uniform(y0, y1))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > md for q in out): out.append(p)
    return out
for p in spread(50, 75, 335, 115, 465, 33, 5): b += dot(round(p[0]), round(p[1]), 9, '#8e44ad')
for p in spread(7, 480, 720, 115, 465, 70, 6): b += dot(round(p[0]), round(p[1]), 9, '#8e44ad')
for k in range(10): y = 122 + k * 30; b += arrow(372, y, 440, y, 4, GREEN)
for k in range(2): y = 434 + k * 30; b += arrow(430, y, 364, y, 4, ORANGE)
save('expl.1.1', 'Many on the left, few on the right', b + L(200, 535, 'ten go out', 27, GREEN) + L(600, 535, 'two come back', 27, ORANGE))
COINS = coin(300, 160, 'tails') + arrow(245, 160, 150, 160, 7, ORANGE) + coin(500, 160, 'heads') + arrow(555, 160, 650, 160, 7, GREEN)
save('expl.2.0', 'A button that wanders', COINS + strip(49, 300, 54, (3,), 0) + L(400, 480, 'The yellow squares are 3 away from START.', 27))
def tree(key, title):
    b = circ(110, 300, 62, '#dbeafb') + L(110, 309, 'START') + arrow(180, 300, 322, 300) + L(250, 275, '9 tosses', 25) + circ(400, 300, 62, '#ffe17a') + L(400, 294, 'square') + L(400, 322, '3', 30)
    b += arrow(455, 262, 602, 178) + L(480, 190, '9 more', 25) + circ(670, 150, 62, '#bfe5c5') + L(670, 144, 'square') + L(670, 172, '6', 30) + L(670, 245, 'there!', 25, GREEN)
    b += bend(400, 372, 270, 520, 120, 375, 6, ORANGE) + L(460, 440, '9 more, and|back to START', 25, ORANGE, 'start')
    save(key, title, b, 'Each of the two happens about half the time.')
tree('expl.2.1', 'On to the 6, or back to START')
b = thin(190, 500, 770, 500)
for k, (n, t, h) in enumerate(((3, 9, 9), (6, 36, 36))): x = 230 + k * 160; b += rect(x, 500 - h * 2.2, 90, h * 2.2, '#8fc1ee', 2) + L(x + 45, 485 - h * 2.2, str(t), 30) + L(x + 45, 535, f'{n} squares', 24)
b += f'<path class="o" d="M590,500 L590,100 L612,84 L635,100 L658,84 L680,100 L680,500Z" fill="#8fc1ee"/>' + L(635, 300, '900', 32) + L(635, 535, '30 squares', 24) + L(95, 290, 'tosses', 26) + L(500, 130, 'goes on|far above|the page', 23)
save('expl.2.2', 'How many tosses, on average?', b)
b = bact(170, 290, 60) + arrow(135, 240, 205, 240, 5, PRO) + L(170, 350, 'bacterium') + L(170, 430, 'about|one tenth|of a second', 28, PRO) + ring(540, 270, 165, CELL) + nuc(510, 320, 55) + arrow(380, 235, 700, 235, 6, PRO) + L(540, 480, 'a cell of yours') + L(540, 525, 'about ten seconds', 28, PRO)
save('expl.3.0', 'One small protein drifts across', b, 'The cells are not to scale here.')
R = random.Random(9); b = rr(40, 85, 720, 440, 8, CELL, MEM, 6)
b += ves(400, 300, 62, 7) + mito(200, 200, 170, 20) + mito(600, 430, 180, -25) + mito(620, 170, 150, 50) + tube('M60,420 Q200,360 330,430 T520,520', 14, ER) + mt(60, 300, 320, 7) + ''.join(thin(x, 90, x + 90, 520, '#b9a58a', 5) for x in (300, 480, 660))
for p in spread(70, 60, 740, 105, 505, 30, 8):
    if math.hypot(p[0] - 400, p[1] - 300) > 80: b += dot(round(p[0]), round(p[1]), 6, R.choice([PRO, RIB, '#8b6bb5']))
save('expl.3.1', 'It is crowded in a cell', b + ves(400, 300, 62, 7), 'How will the vesicle get through by bumps alone?')
b = f'<path class="o" d="M230,90 C330,80 360,120 350,190 C345,260 340,300 345,360 C350,430 335,470 340,500 L440,515 Q450,545 420,545 L270,545 C262,480 262,420 250,370 C232,300 215,240 205,190 C195,140 200,110 230,90Z" fill="#c98d5e"/>'
b += path('M285,110 C290,220 300,330 300,420 C300,480 310,520 400,530', w=6, col='#ffd21f') + circ(285, 110, 15, '#ffd21f') + dot(285, 110, 6, '#7d5fb2')
b += L(545, 118, 'here is her nucleus,|near the lower back', 25) + ptr(420, 115, 305, 110) + L(600, 300, 'one single cell,|about a metre long') + ptr(470, 300, 308, 320) + L(600, 490, 'her far end,|in the foot') + ptr(520, 500, 412, 528)
save('expl.3.2', 'A very long cell', b)
b = nuc(190, 300, 125) + erough(190, 300, 162, 4, 46, -42, 42, 22) + L(190, 475, 'nucleus') + L(650, 130, 'rough ER') + ptr(590, 138, 445, 175) + L(660, 470, 'ribosomes,|the small dots') + ptr(590, 450, 492, 380)
save('expl.4.0', 'The rough ER, next to the nucleus', b)
b = rr(0, 300, 800, 230, 0, ER, ER) + cellmem(290, -10, 372) + cellmem(290, 428, 810) + ribo(400, 215, 1.6) + beads([(400, 283), (400, 308), (404, 333), (396, 358), (408, 380), (424, 400), (446, 410), (470, 404)]) + fold(620, 420, 1.3, n=9) + arrow(505, 412, 555, 417) + L(150, 140, 'the water|of the cell') + L(150, 440, 'inside the bag') + L(590, 190, 'ribosome') + ptr(530, 185, 480, 195) + L(630, 505, 'folded', 25) + L(625, 275, 'membrane of the ER', 24)
save('expl.4.1', 'Straight into the bag', b)
def pod(x, k):  # a bag's edge that buds, in three steps
    b = ''
    if k == 0: b = path(f'M{x - 100},420 Q{x - 60},420 {x - 50},400 Q{x},330 {x + 50},400 Q{x + 60},420 {x + 100},420 L{x + 100},500 L{x - 100},500Z', ER, 6, MEM); pr = [(x - 12, 385), (x + 15, 380), (x, 410)]
    if k == 1: b = path(f'M{x - 100},420 L{x - 22},420 Q{x - 10},410 {x - 24},385 A44,44 0 1 1 {x + 24},385 Q{x + 10},410 {x + 22},420 L{x + 100},420 L{x + 100},500 L{x - 100},500Z', ER, 6, MEM); pr = [(x - 14, 345), (x + 14, 335), (x, 365)]
    if k == 2: b = path(f'M{x - 100},420 L{x + 100},420 L{x + 100},500 L{x - 100},500Z', ER, 6, MEM) + ring(x, 260, 46, ER, MEM, 6); pr = [(x - 14, 260), (x + 14, 250), (x, 280)]
    return b + ''.join(dot(p[0], p[1], 9, PRO) for p in pr) + dot(x - 60, 465, 9, PRO) + dot(x + 55, 475, 9, PRO)
b = ''.join(pod(140 + 260 * k, k) + L(140 + 260 * k, 140, str(k + 1), 34) for k in range(3)) + arrow(250, 360, 290, 360) + arrow(510, 360, 550, 360) + L(140, 540, 'it bulges') + L(400, 540, 'it closes') + L(660, 540, 'a vesicle comes off', 24)
save('expl.5.0', 'How a vesicle is made', b)
def sug(x, y, s=1): return dot(x, y, 8 * s, PRO) + dot(x + 11 * s, y - 9 * s, 5.5 * s, '#2e9e4f')
b = golgi(400, 300, 330, 5, 56, 34) + ves(105, 210, 42, 3) + arrow(155, 225, 215, 245)
b += ''.join(dot(300 + 90 * k, 184 + 0, 8, PRO) for k in range(3))
G5 = ''
for i in range(5):
    y = 300 + (i - 2) * 56
    for x in (-90, 0, 90): G5 += (sug(400 + x, y + 2 if x else y - 4) if i > 1 else dot(400 + x, y + 2 if x else y - 4, 8, PRO))
b = golgi(400, 300, 330, 5, 56, 34) + G5 + ves(100, 180, 40, 3) + arrow(150, 185, 215, 195) + L(110, 265, 'from the ER') + arrow(580, 420, 645, 435) + ring(695, 440, 42, VES, MEM, 5) + sug(682, 432) + sug(704, 452) + L(675, 520, 'to where they|have to go', 24) + L(685, 200, 'red: proteins|green: sugars', 24)
save('expl.5.1', 'Through the Golgi body', b)
def joiner(key, title, labs=('comes near', 'joins', 'is open to the outside'), foot=None):
    b = rr(0, 90, 800, 170, 0, WATER, WATER) + rr(0, 260, 800, 250, 0, CELL, CELL) + L(400, 125, 'outside the cell')
    m = lambda x1, x2: f'<path d="M{x1},260 L{x2},260" stroke="{MEM}" stroke-width="12" fill="none"/>'
    b += m(0, 345) + ves(140, 380, 50, 4) + arrow(140, 325, 140, 285, 5)
    b += path('M364,260 A56,56 0 1 0 436,260Z', VES, 12, MEM) + m(345, 455) + m(455, 600) + ''.join(dot(400 + x, 302 + y, 8, PRO) for x, y in ((-20, -8), (16, -14), (-4, 20), (24, 12)))
    b += path('M600,260 Q618,262 622,290 Q660,350 698,290 Q702,262 720,260', 'none', 12, MEM) + path('M608,254 Q622,268 626,290 Q660,340 694,290 Q698,268 712,254Z', WATER, 1, WATER) + m(720, 800) + ''.join(dot(x, y, 8, PRO) for x, y in ((640, 230), (672, 205), (656, 275), (700, 180), (622, 185)))
    for x, t in zip((140, 400, 660), labs): b += L(x, 485, t, 25 if len(t) < 15 else 23)
    save(key, title, b, foot)
joiner('expl.5.2', 'How the vesicle opens')
def num(x, y, n): return circ(x, y, 19, '#0f6b64') + big(x, y + 9, str(n), 26, WHITE)
b = rr(-30, 85, 700, 480, 40, CELL, MEM, 12) + nuc(110, 300, 75) + erough(110, 300, 105, 3, 34, -52, 52, 15) + ves(310, 250, 24, 3) + arrow(262, 262, 282, 255, 4) + arrow(340, 250, 375, 262, 4) + golgi(440, 300, 120, 5, 26, 13, 90) + ves(570, 300, 24, 3) + arrow(515, 300, 540, 300, 4) + arrow(598, 300, 645, 300, 4) + ''.join(dot(x, y, 7, PRO) for x, y in ((700, 285), (725, 310), (700, 330), (745, 275), (750, 330)))
b += num(150, 180, 1) + L(165, 130, 'ribosome and rough ER', 23) + num(310, 200, 2) + L(325, 435, 'vesicle', 23) + ptr(318, 412, 311, 280) + num(440, 190, 3) + L(450, 155, 'Golgi body', 23) + num(570, 250, 4) + L(575, 435, 'vesicle', 23) + ptr(573, 412, 571, 330) + num(725, 235, 5) + L(728, 380, 'out', 25) + L(110, 420, 'nucleus', 23)
save('expl.5.3', 'The whole way', b)
def helper(x, y, s=1): return path(f'M{x - 34 * s},{y} A34,34 0 0 1 {x + 34 * s},{y} L{x + 16 * s},{y} A16,16 0 0 0 {x - 16 * s},{y}Z'.replace('34,34', f'{34 * s},{34 * s}').replace('16,16', f'{16 * s},{16 * s}'), '#6db7e8', 4, INK)
b = rr(0, 440, 800, 100, 0, ER, ER) + cellmem(430, -10, 810) + L(400, 510, 'ER') + ribo(150, 200, 1.1) + beads([(150, 250), (152, 274), (150, 298)][::-1], 3) + helper(152, 322) + L(150, 130, 'ribosome') + L(300, 275, 'label', 26) + ptr(262, 272, 172, 274) + L(290, 345, 'helper', 26) + ptr(240, 340, 190, 325)
b += arrow(360, 300, 450, 300) + ribo(600, 262, 1.1) + beads([(600, 312), (602, 336), (600, 360)][::-1], 3) + helper(600, 384) + rr(566, 384, 68, 46, 4, '#3c6fa8') + L(716, 350, 'now it sits|on the ER', 24)
save('expl.6.0', 'A helper fits on the label', b)
def prt(x, y, t, seed=1, col='#e98b7c'): return fold(x, y, 1, col, seed=seed) + (ptr(x + 28, y - 18, x + 52, y - 34) + tag(x + 62, y - 46, t, w=36 if len(t) == 1 else 60) if t else '')
b = prt(120, 190, 'N', 1) + arrow(215, 180, 470, 170) + nuc(580, 165, 70) + L(715, 172, 'nucleus', 25) + prt(120, 330, 'M', 2, '#8fc98f') + arrow(215, 320, 470, 320) + mito(590, 320, 170) + L(590, 395, 'mitochondrion', 25) + prt(120, 475, '', 3, '#9db4e8') + L(330, 485, 'no label: she stays', 27) + L(620, 485, 'in the water of the cell', 24)
save('expl.6.1', 'The label decides', b)
b = L(400, 105, 'A protein who leaves the cell', 26) + beads(wav(90, 165, 9, 24), 3) + L(130, 215, 'cut off', 23) + line([(150, 130), (150, 200)], 5, f'stroke="{RED}"') + arrow(330, 165, 420, 165) + beads(wav(455, 165, 6, 24), 0) + L(675, 175, 'she stays', 27, RED) + thin(40, 270, 760, 270, '#c9b68c')
b += L(400, 320, 'A protein who stays in the cell', 26) + beads(wav(90, 390, 9, 24), 3, c='#9db4e8') + L(122, 440, 'joined on', 23) + arrow(330, 390, 420, 390) + rr(432, 375, 150, 110, 30, ER, MEM, 6) + beads(wav(460, 425, 5, 23), 3, c='#9db4e8') + L(690, 420, 'now she goes|to the ER', 26, GREEN)
save('expl.6.2', 'Testing the label', b, 'The yellow beads are the label.')
def pac(x, y, s=1, col='#6aa84f', a=0): return g(f'<path class="o" d="M0,0 L{34 * s},{-20 * s} A{40 * s},{40 * s} 0 1 0 {34 * s},{20 * s}Z" fill="{col}"/>', x, y, 1, a)
b = ring(300, 310, 215, '#fbe3a2', MEM, 10) + pac(190, 220, 1) + beads(wav(205, 218, 7, 24, 6), 0) + pac(190, 330, 1, '#b06fc4') + tube('M212,330 h34 m0,-14 v28 m20,-28 h60 m-60,14 h60 m-60,14 h60', 6, '#f5d76e') + pac(210, 430, 1, '#4f9bd0') + path('M235,430 q20,-22 40,0 t40,0 t40,0', w=8, col=DNA) + L(360, 185, 'protein', 24) + L(385, 300, 'fat', 24) + L(405, 405, 'DNA', 24)
b += arrow(530, 310, 590, 310) + beads([(640, 220), (690, 250), (730, 205)]) + ''.join(thin(x, y, x + 36, y, '#d5ae2e', 8) for x, y in ((625, 300), (690, 320), (640, 345))) + ''.join(thin(x, y, x + 16, y, DNA, 8) for x, y in ((640, 410), (680, 425), (720, 400))) + L(680, 480, 'small pieces|to use again', 24)
save('expl.7.0', 'Each enzyme cuts one kind of thing', b)
b = ring(270, 310, 205, '#fbe3a2', MEM, 10) + L(270, 170, 'sour inside', 29) + pac(215, 310, 1.3) + beads(wav(245, 308, 6, 26, 5)) + L(270, 420, 'the enzyme cuts', 26, GREEN) + L(630, 170, 'not sour outside', 29) + pac(570, 310, 1.3, '#b9c0b4') + beads(wav(640, 308, 5, 26, 5)) + L(620, 420, 'the enzyme has|almost stopped', 26, RED)
save('expl.7.1', 'Why the cell is safe', b)
b = mol(210, 290, 1.7) + L(210, 455, 'water') + mol(570, 290, 1.7, 2) + L(570, 455, 'hydrogen peroxide') + L(400, 130, 'red: oxygen, white: hydrogen', 27)
save('expl.8.0', 'Only one atom more', b)
b = ring(400, 315, 225, '#e7f0d6', MEM, 10) + mol(290, 235, .7, 2) + mol(290, 385, .7, 2) + arrow(360, 310, 430, 310) + mol(510, 205, .7) + mol(510, 300, .7) + o2(510, 410, .7) + L(130, 130, 'hydrogen|peroxide', 25) + ptr(150, 168, 245, 222) + L(690, 130, 'water', 25) + ptr(660, 140, 545, 205) + L(715, 450, 'oxygen', 25) + ptr(665, 440, 555, 415) + L(395, 350, 'catalase', 24)
PEROX = b
save('expl.8.1', 'Inside a peroxisome', b)
def fibcell(cx, cy, r, mode='all'):
    b = ring(cx, cy, r, '#14203a', '#14203a', 4)
    if mode: 
        for a in range(0, 360, 14): x1, y1 = P(cx, cy, r * .28, a); x2, y2 = P(cx, cy, r * .95, a + 8); b += path(f'M{x1:.0f},{y1:.0f} Q{(x1 + x2) / 2 + 12:.0f},{(y1 + y2) / 2 - 12:.0f} {x2:.0f},{y2:.0f}', w=3, col='#56d27a')
        for a in range(0, 360, 20): x1, y1 = P(cx, cy, r * .96, a); x2, y2 = P(cx, cy, r * .96, a + 60); b += thin(x1, y1, x2, y2, '#f06a5a', 2)
    return b + circ(cx, cy, r * .26, '#5b7df0')
glow = lambda x, t, c: f'<text x="{x}" y="552" font-family="sans-serif" font-weight="700" font-size="28" fill="{c}" text-anchor="middle">{t}</text>'
save('expl.9.0', '', rr(-5, -5, 810, 610, 0, '#0a1020') + fibcell(235, 270, 205) + fibcell(620, 290, 165) + glow(140, 'red: actin', '#ff8a7a') + glow(400, 'green: microtubules', '#56d27a') + glow(670, 'blue: nucleus', '#8fa6ff'))
b = path('M120,330 C110,210 260,170 400,190 C560,170 690,230 720,330 C700,430 560,470 400,460 C250,480 130,440 120,330Z', CELL, 12, MEM) + nuc(330, 330, 62)
for k in range(13): a = -62 + k * 10.3; x, y = P(575, 330, 128, a); b += thin(540 + 30 * math.cos(math.radians(a)), 330 + 60 * math.sin(math.radians(a)), x, y * .82 + 59, '#d2483a', 5)
b += arrow(735, 280, 785, 280, 7, GREEN) + arrow(735, 380, 785, 380, 7, GREEN) + L(520, 130, 'actin threads growing') + ptr(560, 145, 600, 270) + L(230, 530, 'the back') + L(660, 530, 'the front') + L(120, 130, 'cell membrane') + ptr(150, 145, 190, 205)
save('expl.9.1', 'A white blood cell crawls', b)
b = ''
for k in range(3):
    x = 40 + 242 * k; b += rr(x, 130, 236, 330, 16, CELL, MEM, 8)
    for j in range(5): y = 170 + j * 62; b += path(f'M{x + 4},{y} q58,{-26 if j % 2 else 26} 114,0 t114,0', w=8, col='#9a6a3a')
    b += nuc(x + 118, 295, 36)
for k in range(2):
    for j in range(5): b += rr(266 + 242 * k, 160 + j * 62, 24, 20, 5, '#5f4630')
b += L(230, 110, 'keratin rope') + ptr(215, 118, 190, 160) + L(590, 110, 'here two cells are fixed') + ptr(560, 120, 524, 158)
save('expl.9.2', 'Ropes from cell to cell', b, 'If you pull, the ropes hold all of them together.')
b = ring(260, 310, 205, CELL, MEM, 10)
for a in range(0, 360, 24): x1, y1 = P(275, 300, 20, a); x2, y2 = P(260, 310, 196, a); b += thin(x1, y1, x2, y2, BLUE, 5)
b += nuc(205, 340, 55) + L(600, 110, 'one tube, much larger') + g(mt(0, 260, 0, 24), 480, 230) + f'<ellipse cx="480" cy="230" rx="16" ry="45" fill="#35507c" stroke="{INK}" stroke-width="4"/>' + L(610, 330, 'hollow, built from|small round proteins|called tubulin', 25) + L(600, 470, 'nucleus', 25) + ptr(550, 462, 262, 355)
save('expl.9.3', 'Microtubules: the tracks', b)
b = mt(40, 760, 480, 15) + kin(400, 451, 1.6, 1, 78, 50) + L(590, 160, 'vesicle') + ptr(540, 158, 474, 172) + L(600, 295, 'tail') + ptr(570, 288, 412, 290) + L(620, 390, 'two feet') + ptr(560, 388, 470, 415) + L(190, 300, 'kinesin,|a motor protein') + ptr(270, 340, 380, 355) + L(400, 550, 'microtubule')
save('expl.10.0', 'Kinesin with her load', b)
b = ''
for k in range(3):
    y = 205 + k * 155; b += mt(150, 760, y + 16, 9) + L(75, y, str(k + 1), 36)
b += kin(330, 205, .95, 1, 20, 70, ORANGE, GREEN, False) + kin(377, 360, .95, 1, 20, 30, GREEN, ORANGE, False, 34) + kin(396, 515, .95, 1, 20, 70, GREEN, ORANGE, False) 
b += dashed([(363, 120), (363, 540)], GREY, 3) + bend(400, 300, 440, 280, 452, 330, 4, ORANGE) + L(600, 145, 'orange is behind', 24) + L(600, 300, 'orange swings past', 24) + L(600, 455, 'orange is in front', 24)
save('expl.10.1', 'One step', b)
b = L(400, 120, 'with a motor protein', 27, GREEN) + thin(70, 180, 730, 180, BLUE, 8) + kin(130, 176, .5, 1, 18) + arrow(200, 215, 720, 215, 6, GREEN) + L(400, 262, 'about 12 days', 32) + thin(40, 300, 760, 300, '#c9b68c')
R = random.Random(21); x, y = 110, 420; pts = [(x, y)]
for k in range(60): x = min(330, max(60, x + R.uniform(-45, 48))); y = min(480, max(360, y + R.uniform(-40, 40))); pts.append((round(x), round(y)))
b += L(400, 345, 'by drifting', 27, ORANGE) + line(pts, 3, f'stroke="{ORANGE}"') + ves(pts[-1][0], pts[-1][1], 17, 3) + L(560, 430, 'hundreds of years|or more', 32) 
save('expl.10.2', 'One metre along a nerve cell', b)
ic = lambda k, x, y: [lambda: path(f'M{x - 70},{y} q35,-30 70,0 t70,0', w=14, col=MEM), lambda: dnaring(x, y, 52, 7), lambda: ribo(x, y, .9), lambda: fold(x, y, 1.1), lambda: beads([(x - 45, y), (x - 20, y), (x + 5, y)], r=14, c='#f6c945') + path(f'M{x + 18},{y} l24,0', w=6, col=INK) + circ(x + 58, y, 20, '#8fd0c6')][k]()
b = ''.join(ic(k, *p) + L(p[0], p[1] + 75, t, 26) for k, (p, t) in enumerate((((140, 190), 'membrane'), ((400, 190), 'DNA'), ((660, 190), 'ribosomes'), ((260, 400), 'proteins'), ((540, 400), 'ATP'))))
save('expl.11.0', 'In every living cell', b)
b = bact(210, 290, 300) + L(120, 115, 'wall') + ptr(125, 125, 135, 210) + L(260, 115, 'membrane') + ptr(262, 125, 250, 224) + L(115, 440, 'ribosomes') + ptr(125, 418, 133, 325) + L(300, 440, 'DNA ring') + ptr(290, 418, 245, 325) + L(210, 510, 'a bacterium', 29)
b += bigcell(590, 290, 165) + L(590, 510, 'a cell of yours', 29) + L(455, 112, 'nucleus', 24) + ptr(470, 120, 530, 235) + L(715, 112, 'mitochondria', 24) + ptr(700, 120, 640, 172) + L(725, 480, 'Golgi body', 24) + ptr(725, 458, 692, 345)
save('expl.11.1', 'What each of them has', b)
def bigmito(cx, cy, w, labels=False):
    h = w * .5; b = rr(cx - w / 2, cy - h / 2, w, h, h / 2, '#fbd9bd', MIN, 9); n = 9; x0 = cx - w * .41; s = w * .82 / n
    z = f'M{x0},{cy} ' + ' '.join(f'C{x0 + s * (k + .05):.1f},{cy + (-1 if k % 2 else 1) * h * .4:.1f} {x0 + s * (k + .95):.1f},{cy + (-1 if k % 2 else 1) * h * .4:.1f} {x0 + s * (k + 1):.1f},{cy}' for k in range(n))
    ins = []
    top = f'M{x0},{cy} Q{x0},{cy - h * .4} {x0 + s * .6},{cy - h * .4} '; x = x0 + s * .6
    for k in range(7): top += f'L{x + s * .55:.1f},{cy - h * .4:.1f} L{x + s * .55:.1f},{cy + h * .18:.1f} Q{x + s * .78:.1f},{cy + h * .26:.1f} {x + s:.1f},{cy + h * .18:.1f} L{x + s:.1f},{cy - h * .4:.1f} '; x += s
    top += f'Q{cx + w * .42},{cy - h * .4} {cx + w * .43},{cy} Q{cx + w * .42},{cy + h * .4} {cx + w * .3},{cy + h * .4} L{cx - w * .3},{cy + h * .4} Q{x0},{cy + h * .4} {x0},{cy}Z'
    return b + path(top, MITO, 6, MIN)
b = bigmito(400, 310, 620) + L(190, 110, 'outer membrane') + ptr(200, 120, 215, 158) + L(560, 110, 'inner membrane, folded') + ptr(560, 120, 515, 205) + L(400, 535, 'ATP is made on the folds.', 28)
save('expl.12.0', 'A mitochondrion, cut open', b)
b = L(250, 110, 'mitochondrion', 27) + L(560, 110, 'bacterium', 27)
for i, t in enumerate(('a ring|of DNA', 'the same|kind of|ribosomes', 'splits|in two')):
    y = 185 + i * 140; b += L(75, y - 8, t, 23)
    if i == 0: b += rr(170, y - 45, 180, 90, 45, MITO, MIN, 6) + dnaring(260, y, 40, 5) + bact(560, y, 180, rib=False)
    if i == 1: b += rr(170, y - 45, 180, 90, 45, MITO, MIN, 6) + ribo(220, y, .55) + ribo(300, y, .55) + bact(560, y, 180, dna=False, rib=False) + ribo(520, y, .55) + ribo(600, y, .55)
    if i == 2: b += mito(210, y, 90) + mito(310, y, 90) + bact(514, y, 90) + bact(608, y, 90) + thin(260, y - 30, 260, y + 30, INK, 4) + thin(561, y - 30, 561, y + 30, INK, 4)
save('expl.12.1', 'Three clues', b)
b = ring(135, 290, 105, '#e3dff0', '#6d6a9c', 8) + dnaring(110, 250, 32, 4) + bact(215, 340, 62, rot=-20) + arrow(262, 290, 292, 290) + ring(410, 290, 105, '#e3dff0', '#6d6a9c', 8) + dnaring(385, 245, 32, 4) + bact(425, 325, 62, rot=-20) + arrow(528, 290, 558, 290) + ring(672, 290, 105, CELL, '#6d6a9c', 8) + nuc(650, 265, 34) + mito(700, 220, 46, 20) + mito(715, 330, 46, -30) + mito(640, 350, 46, 10) + L(135, 455, 'a bacterium|gets in') + L(410, 455, 'she stays') + L(672, 455, 'much later:|mitochondria')
save('expl.12.2', 'About two billion years ago', b)
def deb(key):
    b = L(400, 105, 'big cell first', 27) + ring(140, 205, 78, '#e3dff0', '#6d6a9c', 8) + ''.join(thin(140, 205, *P(140, 205, 72, a), BLUE, 3) for a in range(0, 360, 45)) + bact(245, 205, 46) + arrow(290, 205, 360, 205) + ring(460, 205, 78, '#e3dff0', '#6d6a9c', 8) + ''.join(thin(460, 205, *P(460, 205, 72, a), BLUE, 3) for a in range(0, 360, 45)) + bact(485, 225, 46) + L(660, 200, 'she swallows|a bacterium', 24)
    b += thin(40, 310, 760, 310, '#c9b68c') + L(400, 350, 'mitochondrion first', 27) + ring(140, 450, 42, '#e3dff0', '#6d6a9c', 7) + bact(140, 455, 44) + arrow(200, 450, 360, 450) + ring(460, 455, 78, '#e3dff0', '#6d6a9c', 8) + ''.join(thin(460, 455, *P(460, 455, 72, a), BLUE, 3) for a in range(0, 360, 45)) + bact(485, 475, 46) + L(660, 440, 'she grows big with|her partner inside', 24)
    save(key, 'Two ways it could have gone', b, 'Blue lines: the skeleton of the cell.')
deb('expl.13.0')
def tubes(key, title, foot):
    b = ''
    for k, (w, t) in enumerate(((210, 'it grows'), (470, 'it is long'), (250, 'it falls apart'))):
        y = 170 + k * 140; b += mt(60, 60 + w, y, 15) + L(690, y + 10, t, 26)
        if k == 0: b += ''.join(circ(x, yy, 13, MT) for x, yy in ((310, y - 20), (345, y + 18), (390, y - 8))) + arrow(385, y + 38, 300, y + 38, 4)
        if k == 2: b += ''.join(circ(x, yy, 13, MT) for x, yy in ((335, y - 30), (350, y + 24), (390, y - 6), (430, y + 34), (440, y - 36), (490, y + 4), (540, y - 24)))
    save(key, title, b, foot)
tubes('expl.14.0', 'One microtubule, three moments', 'All of this takes only some minutes.')
b = ring(210, 290, 165, CELL, MEM, 9) + ''.join(thin(*P(215, 285, 18, a), *P(210, 290, 156, a), BLUE, 5) for a in range(0, 360, 30)) + nuc(160, 320, 45) + L(210, 510, 'before') + f'<ellipse cx="590" cy="290" rx="180" ry="150" fill="{CELL}" stroke="{MEM}" stroke-width="9"/>'
for s in (-1, 1):
    for k in range(5): yy = 290 + (k - 2) * 38; b += path(f'M{590 + s * 150},290 Q{590 + s * 100},{yy} {590 + s * 52},{yy}', w=5, col=BLUE) + tube(f'M{590 + s * 48},{yy - 9} q{s * -8},9 0,18', 7, '#e58a80')
save('expl.14.1', 'The same pieces, built in two ways', b + L(590, 510, 'dividing') + L(590, 118, 'red: the two copies of the DNA', 23) )
def auto(key, title):
    b = mito(135, 290, 110, 15) + path('M75,370 A95,95 0 1 1 210,350', 'none', 20, '#8a6fb8') + path('M75,370 A95,95 0 1 1 210,350', 'none', 9, '#d9cbee') + arrow(250, 290, 290, 290) + ring(385, 300, 82, '#eee6f8', '#8a6fb8', 8) + mito(375, 300, 100, 15) + ring(480, 225, 42, '#fbe3a2', MEM, 7) + pac(470, 225, .5) + arrow(540, 290, 580, 290) + ring(680, 290, 85, '#fbe3a2', MEM, 8) + pac(650, 265, .6) + pac(690, 320, .6, '#b06fc4') + ''.join(dot(x, y, 7, MIN) for x, y in ((700, 250), (720, 285), (645, 320), (725, 335), (690, 285)))
    b += ''.join(dot(x, y, 7, MIN) for x, y in ((640, 400), (680, 415), (725, 398))) + L(135, 480, 'a membrane|closes round her', 24) + L(405, 480, 'the parcel joins|a lysosome', 24) + L(680, 480, 'small pieces|come out', 24)
    save(key, title, b)
auto('expl.15.0', 'Wrapped up and taken apart')
b = golgi(190, 290, 230, 5, 44, 24) + L(190, 460, 'Golgi body') + pac(390, 200, .8) + rr(412, 150, 26, 26, 3, '#2e9e4f') + thin(405, 185, 420, 176) + arrow(460, 195, 560, 195) + ring(665, 190, 80, '#fbe3a2', MEM, 8) + pac(665, 190, .7) + L(665, 305, 'lysosome', 25) + pac(390, 400, .8) + f'<path d="M650,345 L650,540" stroke="{MEM}" stroke-width="12"/>' + arrow(460, 400, 690, 400) + L(735, 450, 'out', 27) + L(385, 130, 'with the sugar', 24) + L(400, 480, 'without', 24)
save('expl.16.0', 'With the sugar, and without', b)
def coil(x, y0, y1, c, ph): return path('M' + ' L'.join(f'{x + 12 * math.sin(ph + k * .5):.1f},{y0 + (y1 - y0) * k / 24:.1f}' for k in range(25)), w=7, col=c)
b = cellmem(430, 0, 800, 18) + L(400, 510, 'the membrane') + ves(210, 290, 80, 6) + coil(210, 368, 430, BLUE, 0) + coil(210, 368, 430, GREEN, math.pi) + L(210, 160, 'they fit', 28, GREEN) + ves(590, 250, 80, 6) + line([(590, 330), (590, 370)], 8, f'stroke="{ORANGE}"') + line([(576, 370), (604, 370)], 8, f'stroke="{ORANGE}"') + line([(590, 430), (590, 400)], 8, f'stroke="{GREEN}"') + circ(590, 396, 9, GREEN) + L(590, 130, "they don't fit", 28, RED)
save('expl.17.0', 'Only the right ones fit', b)
b = ''
for k in range(4): y = 180 + k * 75; b += tube(f'M60,{y} L390,{y}', 30, ER) + ''.join(dot(75 + j * 30, y - 23, 7, RIB) + dot(90 + j * 30, y + 23, 7, RIB) for j in range(10))
b += tube('M390,180 C470,180 440,120 520,140 S600,220 690,160', 22, ER) + tube('M390,255 C480,255 470,220 560,255 S660,290 730,240', 22, ER) + tube('M390,330 C470,330 480,300 560,335 S660,380 730,330', 22, ER) + tube('M390,405 C470,405 480,450 560,425 S640,380 720,425', 22, ER) + L(220, 510, 'rough, with ribosomes') + L(600, 510, 'smooth')
save('expl.18.0', 'One membrane, two kinds of work', b)
b = mt(20, 780, 430, 13) + ves(400, 205, 92, 6) + kin(480, 405, 1, 1, 1, 46, GREEN, ORANGE, False) + line([(480, 287), (440, 285)], 9, 'stroke="#5d6b8f"') + kin(320, 405, 1, -1, 1, 46, '#8b5fbf', '#c69be8', False) + line([(320, 287), (360, 285)], 9, 'stroke="#5d6b8f"') + L(640, 330, 'kinesin', 28, GREEN) + arrow(560, 365, 720, 365, 7, GREEN) + L(150, 330, 'dynein', 28, '#7a4fb0') + arrow(240, 365, 80, 365, 7, '#7a4fb0') + L(130, 510, 'to the nucleus', 25) + L(650, 510, 'to the edge of the cell', 25)
save('expl.19.0', 'Who wins?', b)
b = bact(150, 230, 200) + L(150, 340, 'whole wall') + L(150, 372, 'she can grow', 23)
sp = f'<ellipse cx="400" cy="230" rx="115" ry="72" fill="{BAC}" stroke="{MEM}" stroke-width="5"/><ellipse cx="400" cy="230" rx="121" ry="78" fill="none" stroke="{WALL}" stroke-width="9" stroke-dasharray="58 34"/>' + dnaring(400, 230, 38, 4)
b += sp + L(400, 340, 'gaps in the wall') + L(400, 372, 'water gets in, she bursts', 23) + bigcell(665, 220, 95, True) + L(665, 340, 'your cell') + L(665, 372, 'no wall at all', 23) + arrow(305, 140, 330, 170, 5, BLUE) + arrow(495, 140, 470, 170, 5, BLUE) + L(400, 120, 'water', 24, BLUE) + L(400, 470, 'Penicillin stops the building of the wall,|so it can do nothing to your cells.', 26)
save('expl.20.0', 'The wall makes the difference', b)
def amo(x, y, s=1, f='#dfe7ef'): return g(f'<path class="o" d="M-80,-10 C-95,-60 -50,-80 -25,-55 C-10,-95 40,-85 35,-50 C80,-70 105,-20 75,5 C100,40 60,75 30,55 C10,90 -45,80 -45,50 C-85,60 -100,20 -80,-10Z" fill="{f}"/>', x, y, s) + nuc(x, y - 5, 22 * s)
b = amo(140, 270, 1.1, '#ecd9c4') + ''.join(bact(140 + x, 270 + y, 26) for x, y in ((-60, 0), (50, 20), (45, -35), (-30, 45), (-40, -40), (15, 48), (-5, -55))) + arrow(252, 270, 290, 270) + amo(400, 270, 1.1, '#cfe7cf') + ''.join(bact(400 + x, 270 + y, 26) for x, y in ((-60, 0), (50, 20), (45, -35), (-30, 45))) + arrow(512, 270, 550, 270) + amo(660, 270, 1, '#c9c9c9') + L(140, 420, '1966: bacteria|get in, and most|amoebas die', 25) + L(400, 420, 'later: those who|lived are well', 25) + L(660, 420, 'without their|bacteria they die', 25)
save('expl.21.0', 'Amoebas and their bacteria', b)
# ------------------------------------------------------------------ flashcards
save('term.0', 'How small is that?', rr(60, 130, 680, 350, 0, '#7a5230') + bact(250, 300, 10, rib=False, dna=False) + circ(250, 300, 24, 'none').replace('fill="none"', f'fill="none" stroke="{WHITE}"') + big(470, 260, 'a hair, 70 micrometres thick', 27, WHITE) + big(430, 385, 'a bacterium, 2 micrometres', 27, WHITE) + thin(270, 320, 300, 362, WHITE, 3), 'To scale.')
save('term.1', 'A molecule of water', mol(400, 250, 2.8) + L(400, 455, 'one oxygen atom (red)|and two hydrogen atoms (white)', 27))
b = ''
for k, n in enumerate((0, 1, 2)):
    x = 70 + k * 245; b += glass(x, 140, 175, 300, .85)
    pts = spread(24, x + 64, x + 112, 196, 240, 7, 2) if k == 0 else spread(24, x + 45, x + 130, 200, 330, 15, 3) if k == 1 else spread(24, x + 30, x + 145, 205, 425, 24, 4)
    b += ''.join(dot(round(a), round(c), 6, '#8e44ad') for a, c in pts) + L(x + 87, 490, ('at the start', 'later', 'much later')[k], 27)
save('term.2', 'Nobody stirs', b)
save('term.3', 'A protein', beads(wav(60, 300, 14, 25, 18)) + L(220, 420, 'a long chain', 28) + arrow(425, 300, 500, 300) + fold(630, 300, 2, n=9) + L(630, 420, 'folded into a shape', 28))
save('term.4', 'A ribosome at work', ribo(400, 250, 2.4) + beads([(400, 358), (412, 384), (400, 410), (384, 434), (396, 460), (420, 476), (446, 480), (472, 474), (498, 480)]) + L(620, 200, 'ribosome') + ptr(560, 205, 510, 220) + L(620, 430, 'the new chain') + ptr(535, 440, 475, 465))
b = circ(200, 290, 60, '#8fd0c6') + thin(260, 290, 300, 290, INK, 6) + beads([(330, 290), (395, 290), (484, 290)], r=32, c='#f6c945') + line([(440, 240), (440, 340)], 5, f'stroke="{RED}"') + arrow(530, 290, 600, 290, 6, ORANGE) + L(690, 280, 'energy|for work', 29, ORANGE) + L(330, 420, 'The last bit is split off.', 28)
save('term.5', 'ATP', b)
save('term.6', 'Parts with a job of their own', ring(400, 320, 220, CELL, MEM, 10) + nuc(350, 320, 80) + mito(500, 230, 110, 25) + mito(360, 480, 110, -5) + ring(530, 390, 36, '#fbe3a2', MEM, 6) + pac(526, 390, .45) + L(110, 200, 'nucleus') + ptr(165, 205, 285, 290) + L(690, 140, 'mitochondrion', 25) + ptr(660, 150, 540, 215) + L(700, 480, 'lysosome') + ptr(690, 455, 566, 405))
save('term.7', 'A mitochondrion, cut open', bigmito(400, 310, 560) + L(190, 125, 'outer membrane') + ptr(210, 135, 225, 172) + L(570, 125, 'folded inner membrane', 25) + ptr(570, 135, 505, 210))
save('term.8', 'No nucleus', bact(400, 300, 480) + L(160, 130, 'wall') + ptr(175, 140, 200, 240) + L(620, 130, 'membrane') + ptr(600, 140, 540, 196) + L(180, 480, 'ribosomes') + ptr(200, 458, 250, 358) + L(560, 480, 'a loose ring of DNA') + ptr(530, 458, 460, 350))
b = ring(250, 310, 190, CELL, MEM, 9) + nuc(250, 300, 72) + mito(150, 220, 70, 30) + mito(330, 420, 70, -20) + mito(370, 250, 70, 70) + L(250, 538, 'cells with a nucleus')
b += circ(540, 190, 26, '#b87a4b') + rect(512, 218, 56, 80, '#4f86c6', 12) + rect(516, 296, 20, 66, '#3b4a6b', 4) + rect(544, 296, 20, 66, '#3b4a6b', 4) + path('M700,360 Q690,270 705,200', w=12, col='#8b6b3e') + ''.join(path(f'M705,200 Q{705 + dx},{200 - 50} {705 + dx * 1.6},{200 + dy}', w=8, col='#3f9a5a') for dx, dy in ((-40, 20), (-45, -25), (40, 20), (45, -25), (-25, 50), (25, 50))) + rect(606, 440, 28, 62, '#f6ecd6', 6) + path('M560,445 Q620,360 680,445Z', '#b98a5b', 5, INK) + L(540, 400, 'you', 24) + L(705, 400, 'a palm', 24) + L(620, 535, 'a mushroom', 24)
save('term.9', 'Cells with a nucleus', b.replace(L(250, 538, 'cells with a nucleus'), ''))
b = nuc(140, 300, 95) + erough(140, 300, 122, 4, 38, -50, 50, 18) + tube('M395,200 C460,180 480,240 560,210 S660,170 720,210', 18, ER) + tube('M410,300 C470,280 500,330 570,300 S670,270 730,300', 18, ER) + tube('M395,400 C460,420 480,370 560,395 S660,430 720,395', 18, ER) + L(140, 440, 'nucleus') + L(300, 535, 'rough ER, with ribosomes', 25) + L(620, 480, 'smooth ER', 25)
save('term.10', 'The ER', b)
save('term.11', 'The Golgi body', golgi(400, 300, 340, 5, 56, 32) + ves(100, 190, 40, 3) + arrow(150, 195, 212, 200) + arrow(580, 410, 645, 420) + ves(695, 425, 40, 3) + L(110, 275, 'vesicles|come in', 25) + L(690, 510, 'vesicles|leave', 25))
b = ''.join(pod(140 + 260 * k, k) for k in range(3)) + arrow(250, 360, 290, 360) + arrow(510, 360, 550, 360) + L(660, 185, 'a vesicle')
save('term.12', 'A bubble comes off', b)
save('term.13', 'The label on a protein', beads([(120 + 30 * k, 280 + 40 * math.sin(k * .7)) for k in range(19)], 4, 15) + L(170, 180, 'label', 30) + ptr(172, 190, 165, 262) + L(480, 400, 'the rest of the chain', 27))
joiner('term.14', 'Secretion')
save('term.15', 'An enzyme cuts a chain', pac(210, 300, 3, '#6aa84f') + beads(wav(255, 300, 4, 32, 0), r=15) + beads(wav(430, 300, 7, 32, 0), r=15) + L(190, 460, 'enzyme') + L(530, 380, 'the chain,|cut in two'))
save('term.16', 'A lysosome', ring(400, 320, 205, '#fbe3a2', MEM, 10) + pac(310, 260, 1.1) + beads(wav(345, 258, 6, 26, 5)) + pac(310, 400, 1.1, '#b06fc4') + beads(wav(345, 398, 4, 26, 5), c='#f5d76e') + L(400, 180, 'sour inside', 27) + L(690, 210, 'enzymes') + ptr(635, 215, 328, 226))
auto('term.17', 'Autophagy')
save('term.18', 'A peroxisome', PEROX)
b = ring(400, 315, 225, CELL, MEM, 10) + ''.join(thin(*P(410, 300, 20, a), *P(400, 315, 214, a), BLUE, 5) for a in range(0, 360, 36)) + ''.join(path(f'M{P(400, 315, 205, a)[0]:.0f},{P(400, 315, 205, a)[1]:.0f} Q400,{315 + 60 * s} {P(400, 315, 205, a + 130)[0]:.0f},{P(400, 315, 205, a + 130)[1]:.0f}', w=6, col='#9a6a3a') for a, s in ((20, 1), (200, -1))) + ''.join(thin(*P(400, 315, 210, a), *P(400, 315, 210, a + 24), '#d2483a', 4) for a in range(0, 360, 12)) + nuc(345, 350, 55)
save('term.19', 'The skeleton of a cell', b + L(95, 170, 'red: actin', 25, '#b3261e') + L(95, 470, 'brown:|ropes', 25, '#7a4f26') + L(700, 170, 'blue:|micro-|tubules', 25, BLUE))
b = path('M-10,400 Q250,400 330,300 Q400,170 480,300 Q560,400 810,400 L810,540 L-10,540Z', CELL, 12, MEM) + ''.join(thin(x, 500, 400 + (x - 400) * .75, 255 + abs(x - 400) * .9, '#d2483a', 6) for x in range(350, 455, 17)) + arrow(400, 200, 400, 120, 7, GREEN) + L(620, 250, 'the membrane is|pushed out', 26) + L(560, 490, 'actin') + ptr(520, 480, 445, 440)
save('term.20', 'Thin threads that push', b)
save('term.21', 'A hollow tube', g(mt(0, 470, 0, 36), 130, 290) + f'<ellipse cx="130" cy="290" rx="24" ry="68" fill="#35507c" stroke="{INK}" stroke-width="4"/>' + ''.join(circ(x, y, 32, MT) for x, y in ((650, 235), (700, 330))) + arrow(725, 400, 625, 400, 5) + L(660, 460, 'new pieces join here', 24) + L(90, 440, 'hollow') + ptr(95, 415, 125, 350))
save('term.22', 'A protein who walks', mt(40, 760, 480, 15) + kin(400, 451, 1.6, 1, 78, 50) + arrow(570, 380, 720, 380, 8, GREEN) + L(600, 180, 'her load') + ptr(540, 178, 484, 185) + L(170, 330, 'motor protein') + ptr(230, 345, 375, 365))
b = path('M130,90 Q150,250 130,420 Q128,480 150,545', w=14, col='#c9a06a') + ''.join(path(f'M{x0},{y0} q{dx * .5},20 {dx},{dy}', w=8, col='#c9a06a') + circ(x0 + dx, y0 + dy, 20, '#e0b98a') for x0, y0, dx, dy in ((138, 180, 80, 30), (140, 260, -80, 30), (138, 340, 85, 30), (132, 410, -75, 30), (132, 470, 70, 20))) + L(190, 130, 'groundnut root', 25, INK, 'start') + thin(238, 370, 380, 250) + thin(238, 375, 380, 460) + rr(380, 170, 370, 330, 30, '#f2e2c6', '#9a7a4a', 9) + nuc(470, 260, 48) + ''.join(bact(x, y, 70, rot=r) for x, y, r in ((600, 230, 20), (690, 300, 70), (580, 330, -20), (450, 400, 10), (560, 440, 30), (670, 430, -30))) + L(565, 150, 'one of her cells', 25)
save('term.23', 'Bacteria living in a cell', b)
# ------------------------------------------------------------------ steps
save('setup.a1.0', 'The track', strip(49, 250, 54, (), 0) + thin(49, 205, 103, 205) + L(76, 190, '2 cm', 24) + L(400, 430, 'six squares on each side of START', 27))
save('setup.a1.1', 'The short trip, to a 3', COINS + strip(49, 300, 54, (3,), 0) + L(400, 480, 'Stop when you get to a yellow square.', 27))
tal = lambda x, y, n: ''.join(thin(x + (k % 5) * 14 + (k // 5) * 90, y, x + (k % 5) * 14 + (k // 5) * 90, y + 44, INK, 5) if k % 5 < 4 else thin(x - 10 + (k // 5) * 90, y + 36, x + 52 + (k // 5) * 90, y + 8, INK, 5) for k in range(n))
save('setup.a1.2', 'The long trip, to a 6', COINS + strip(49, 260, 54, (6,), 0) + L(190, 470, 'One mark|for every toss:', 25) + tal(330, 440, 12))
save('setup.a1.3', 'Now without the coin', strip(49, 300, 54, (6,), 0) + ''.join(bend(400 + 54 * k, 290, 427 + 54 * k, 235, 452 + 54 * k, 288, 5, GREEN) for k in range(6)) + L(560, 200, 'always the same way', 27, GREEN))
tree('setup.a1.4', 'Why it takes so long')
bangle = lambda x, y, r, film=True: (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r}" fill="#dff3fb" opacity=".9"/>' + path(f'M{x - r * .5},{y - r * .5} q{r * .4},{-r * .25} {r * .8},0', w=5, col='#b7a4e6') + path(f'M{x - r * .6},{y + r * .1} q{r * .5},{r * .3} {r},{r * .05}', w=5, col='#9fd8b4') if film else '') + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="20"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e0b23a" stroke-width="13"/>'
def pencil(x, y, l=200, rot=0): return g(rect(0, -13, l, 26, '#f6c12f', 3) + poly([(l, -13), (l + 36, 0), (l, 13)], '#f3dcb5') + poly([(l + 24, -4.5), (l + 36, 0), (l + 24, 4.5)], INK) + rect(-22, -13, 22, 26, '#e98b9b', 5), x, y, 1, rot)
def plate(x, y, rx=210, f='#e9eef5', liq=WATER): return el(x, y, rx, rx * .22, f) + (el(x, y - 4, rx * .8, rx * .15, liq) if liq else '')
save('setup.a2.0', 'A film across the bangle', plate(480, 480) + bangle(480, 250, 120) + pencil(40, 250, 180) + L(145, 320, 'a dry pencil') + L(480, 415, '') + L(690, 250, 'soap film') + ptr(630, 248, 560, 250))
save('setup.a2.1', 'This time the pencil is wet', plate(230, 470, 190) + pencil(110, 215, 190, 52) + L(230, 545, 'soap water') + bangle(560, 290, 125) + L(560, 480, 'a new film'))
def bub(x, y, r): return f'<path d="M{x - r},{y} A{r},{r} 0 0 1 {x + r},{y}Z" fill="#e6f6fc" stroke="#6fa9c9" stroke-width="5"/>' + path(f'M{x - r * .6},{y - r * .5} q{r * .15},{-r * .25} {r * .4},{-r * .3}', w=6, col=WHITE)
straw = lambda x, y, l, rot: g(rect(0, -9, l, 18, '#f3a9bd', 4) + ''.join(thin(k, -8, k + 10, 8, '#d85c83', 4) for k in range(12, int(l) - 10, 30)), x, y, 1, rot)
film = 'fill="#e6f6fc" stroke="#6fa9c9" stroke-width="5"'
pair = f'<path d="M118,440 A82,82 0 0 1 262,388 A82,82 0 0 1 406,440Z" {film}/>' + thin(262, 388, 262, 440, '#6fa9c9', 5) + path('M146,392 q12,-20 32,-26', w=6, col=WHITE) + path('M300,382 q12,-16 32,-18', w=6, col=WHITE)
heap = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" {film}/>' + path(f'M{x - r * .6},{y - r * .3} q{r * .1},{-r * .3} {r * .35},{-r * .35}', w=5, col=WHITE) for x, y, r in ((575, 330, 36), (648, 322, 42), (530, 392, 42), (604, 390, 44), (682, 392, 42)))
save('setup.a2.2', 'Two bubbles, and then a heap', plate(262, 444, 195) + pair + plate(606, 444, 180) + straw(760, 130, 270, 117) + heap + L(262, 250, 'a flat wall|between them') + ptr(262, 292, 262, 406) + L(540, 200, 'a heap of bubbles') + ptr(560, 212, 590, 292), 'Watch the walls. What happens when one breaks?')
news = lambda x, y, w, h: rect(x, y, w, h, '#f4f1e8', 2) + rect(x + w * .07, y + h * .06, w * .86, h * .12, '#56607a', 1) + ''.join(thin(x + w * .08, y + h * (.27 + k * .09), x + w * .46, y + h * (.27 + k * .09), '#a9adb8', 3) + thin(x + w * .54, y + h * (.27 + k * .09), x + w * .92, y + h * (.27 + k * .09), '#a9adb8', 3) for k in range(8))
tumb = lambda x, y, w, h: f'<path class="o" d="M{x},{y} L{x + w},{y} L{x + w * .88},{y + h} L{x + w * .12},{y + h}Z" fill="#c4cbd8"/>' + el(x + w / 2, y, w / 2, w * .12, '#eef1f6') + thin(x + w * .25, y + h * .2, x + w * .31, y + h * .85, WHITE, 7)
save('setup.a3.0', 'How big is the sheet?', news(150, 130, 300, 350) + arrow(150, 105, 450, 105, 5) + arrow(450, 105, 150, 105, 5) + L(300, 95, 'width', 25) + arrow(115, 130, 115, 480, 5) + arrow(115, 480, 115, 130, 5) + L(60, 310, 'length', 23) + tumb(590, 340, 90, 140) + L(635, 530, 'Will it all go in?', 26))
fan = 'M470,470 ' + ' '.join(f'L{490 + 20 * k},{400 if k % 2 == 0 else 470}' for k in range(10))
b = news(50, 150, 180, 230) + L(140, 430, 'the sheet') + arrow(245, 265, 285, 265) + rect(300, 245, 190, 42, '#f4f1e8', 2) + thin(308, 257, 482, 257, '#a9adb8', 3) + thin(308, 272, 482, 272, '#a9adb8', 3) + L(395, 345, 'a long strip') + arrow(505, 265, 545, 265)
zz = [(565 + 18 * k, 230 + (16 if k % 2 else 0)) for k in range(11)]
b += ''.join(poly([zz[k], zz[k + 1], (zz[k + 1][0], zz[k + 1][1] + 62), (zz[k][0], zz[k][1] + 62)], '#f4f1e8' if k % 2 else '#d8d5ca') for k in range(10)) + L(655, 355, 'to and fro,|like a fan') + L(400, 500, 'Then stand it up in the tumbler.', 28)
save('setup.a3.1', 'From a sheet to a fan', b)
save('setup.a3.2', 'How big is the wall?', tumb(130, 190, 170, 230) + bend(120, 250, 210, 330, 312, 250, 6, PRO) + L(215, 480, 'measure|once around') + arrow(95, 200, 95, 420, 5) + arrow(95, 420, 95, 200, 5) + L(50, 320, 'high', 23) + arrow(345, 300, 410, 300) + rect(440, 210, 300, 130, '#c4cbd8', 2) + L(590, 285, 'the wall, laid flat', 25) + L(590, 385, 'as long as once around', 24, PRO) + L(590, 185, 'as high as the tumbler', 23))
RW = '#b3283c'
save('setup.e1.0', "One drop, and nobody stirs", glass(280, 150, 240, 370, .82) + f'<path class="o" d="M400,92 C410,110 415,118 415,128 A15,15 0 0 1 385,128 C385,118 390,110 400,92Z" fill="{RW}"/>' + L(640, 130, 'one drop|of colour') + ptr(570, 125, 424, 122) + L(660, 350, 'still water') + ptr(590, 345, 500, 345))
bowl = lambda body: body + path('M110,230 L150,470 L650,470 L690,230', w=8, col=INK)
save('setup.e1.1', 'The three blocks in the colour', bowl(f'<path d="M118,275 L150,468 L650,468 L682,275Z" fill="{RW}" opacity=".55"/>' + ''.join(rect(185 + k * 155, 345, 120, 120, '#e7b9a0', 3) for k in range(3))) + L(400, 530, 'a finger wide between them') + thin(118, 275, 682, 275, RW, 4) + L(400, 190, 'The colour covers them.'))
b = ''.join(block(75 + k * 245, 300, 120, '#d9a08c') + L(150 + k * 245, 470, t, 30) for k, t in enumerate(('1 hour', '4 hours', '16 hours'))) + L(400, 150, 'How deep will the colour be|in each of them?', 28) 
save('setup.e1.2', 'Your guess', b)
b = rect(250, 130, 330, 330, RW, 4) + rect(268, 148, 294, 294, '#e8b7a0', 2) + rect(276, 156, 278, 278, '#f5e8ae', 2)
for x, y, x2, y2 in ((415, 95, 415, 128), (415, 495, 415, 462), (215, 295, 248, 295), (615, 295, 582, 295)): b += arrow(x, y, x2, y2, 6, BLUE)
save('setup.e1.3', 'Measure here, on all four sides', b + L(415, 300, 'pale middle') + L(120, 200, 'coloured|edge') + ptr(165, 205, 256, 215) + L(415, 540, 'The cut goes across, halfway up.', 26))
def cut(x, y): return block(x, y, 130, '#d9a08c') + dashed([(x - 20, y + 65), (x + 130, y + 65), (x + 185, y + 25)], RED, 5)
save('setup.e1.4', 'The second block', cut(150, 290) + clock(570, 300, 110, 4) + L(215, 490, 'cut it here,|as you did before') + L(570, 470, '4 hours after|they went in'))
save('setup.e1.5', 'The last block', cut(150, 290) + rect(480, 150, 220, 250, '#bfe3f5', 4) + circ(630, 220, 34, '#ffd84a') + thin(590, 150, 590, 400, INK, 6) + thin(480, 275, 700, 275, INK, 6) + L(590, 460, 'the next morning') + L(215, 490, 'cut it like the others'))
b = thin(130, 110, 130, 470, INK, 5) + thin(130, 470, 740, 470, INK, 5) + ''.join(thin(130 + h * 36, 462, 130 + h * 36, 480, INK, 4) + L(130 + h * 36, 508, str(h), 24) for h in (0, 1, 4, 8, 12, 16)) + ''.join(thin(122, 470 - m * 33, 138, 470 - m * 33, INK, 4) + L(100, 478 - m * 33, str(m), 24) for m in (2, 4, 6, 8, 10)) + L(430, 550, 'hours in the colour') + L(235, 100, 'depth in millimetres', 25) + L(440, 290, 'Put your three dots in here.', 27, '#0f6b64')
save('setup.e1.6', 'Your graph', b)
pan = lambda x, y, s=1: g(rect(-80, 0, 160, 70, '#6b7180', 10) + rect(80, 12, 90, 16, '#3c4152', 6) + el(0, 0, 80, 14, WATER), x, y, s)
grater = lambda x, y, s=1: g(f'<path class="o" d="M-40,-70 L40,-70 L55,70 L-55,70Z" fill="#c9cfdb"/>' + path('M-22,-70 Q0,-110 22,-70', w=8, col=INK) + ''.join(dot(-28 + 18 * i, -45 + 24 * j, 5) for i in range(4) for j in range(5)), x, y, s)
save('setup.e2.0', 'Three equal cubes', block(95, 290, 80) + L(145, 450, 'A: raw') + pan(400, 300) + block(365, 265, 55) + pan(400, 300).split('<ellipse')[0].replace('fill="#6b7180"', 'fill="#6b7180" opacity=".85"') + '</g>' + L(400, 450, 'B: boiled') + L(400, 482, 'for 10 minutes', 23) + block(600, 320, 60) + grater(710, 310, .9) + L(670, 450, 'C: grated'))
JAR = lambda x, lvl, t: glass(x, 250, 150, 190, lvl) + rr(x + 52, 310, 46, 40, 5, WHITE, INK, 3) + big(x + 75, 340, t, 28)
heap = lambda x, y, s=1: g('<path class="o" d="M-55,20 Q-40,-25 0,-30 Q45,-25 55,20Z" fill="#f3e3a0"/>' + ''.join(thin(a, c, a + 16, c + 6, '#c9b25c', 3) for a, c in ((-35, 2), (-12, -14), (10, -4), (26, 6), (-15, 8))), x, y, s)
botl = lambda x, y, s=1, f='#8a5a33', t='': g(rect(-26, -95, 52, 30, '#f2f2f2', 5) + f'<path class="o" d="M-24,-65 L24,-65 L24,-45 Q44,-35 44,-10 L44,80 L-44,80 L-44,-10 Q-44,-35 -24,-45Z" fill="{f}"/>' + rect(-36, 0, 72, 50, WHITE, 4), x, y, s)
b = JAR(60, 0, 'A') + JAR(260, 0, 'B') + JAR(460, 0, 'C') + block(105, 150, 50) + block(305, 150, 50, '#ead58a') + heap(535, 190) + botl(710, 340, 1.15) + L(135, 485, 'raw') + L(335, 485, 'boiled') + L(535, 485, 'grated') + L(705, 485, 'closed', 25)
save('setup.e2.1', 'What will each of them do?', b)
b = ''.join(JAR(60 + 200 * k, .25, t) for k, t in enumerate('ABC')) + block(105, 150, 50) + block(305, 150, 50, '#ead58a') + heap(535, 190) + ''.join(arrow(x, 212, x, 245, 5) for x in (135, 335, 535)) + g(ruler(0, 0, 4, 48, False, 34), 670, 440, 1, -90) + clock(725, 160, 45, 0, 5) + L(400, 510, 'All three go in at the same moment.')
save('setup.e2.2', 'Start the timer', b)
EN = 'M-90,-60 Q-90,-110 -30,-110 L70,-110 Q100,-110 100,-70 L60,-70 L60,-45 L15,-45 L15,45 L60,45 L60,70 L100,70 Q100,110 60,110 L-40,110 Q-90,110 -90,50Z'
b = L(95, 130, 'hydrogen|peroxide', 25) + mol(95, 240, .62, 2) + mol(95, 350, .62, 2) + arrow(150, 295, 205, 295) + g(f'<path class="o" d="{EN}" fill="#8fc98f"/>', 320, 295) + mol(382, 295, .62, 2) + L(320, 465, 'catalase') + arrow(465, 295, 530, 295)
b += mol(600, 215, .62) + mol(600, 300, .62) + o2(600, 390, .62) + L(705, 265, 'water') + L(705, 398, 'oxygen')
save('setup.e2.3', 'What catalase does', b)
save('setup.p1.0', 'What has which size?', ruler(60, 420, 10, 66) + el(258, 280, 198, 130, '#f4dc4a') + poly([(452, 262), (486, 280), (452, 298)], '#f4dc4a') + bean(560, 385, 132) + circ(672, 395, 16, '#3f3430') + dot(735, 410, 4, '#6b6b75') + L(258, 290, 'a lemon') + L(560, 320, 'a bean') + L(672, 352, 'peppercorn', 23) + L(725, 290, 'khus khus', 23) + ptr(742, 298, 736, 402) + L(400, 520, 'centimetres'))
def model(cx, cy, r, out=False):
    s = r / 10; b = news(cx - r - 40, cy - r - 25, 2 * r + 80, 2 * r + 50) + ring(cx, cy, r, '#fffbe9', INK, 5)
    for a in (-50, 20, 75, 160, 230): b += thin(*P(cx - s * 1.5, cy, s * 3.2, a), *P(cx, cy, r, a), '#c0392b', 3)
    b += el(cx - s * 1.5, cy, s * 3, s * 2.6, '#f4dc4a') + ''.join(path(f'M{cx + s * 1.8 + k * 16},{cy - s * 2.6} l8,{s * .8} l-8,{s * .8} l8,{s * .8} l-8,{s * .8} l8,{s * .8}', w=6, col='#8e99ad') for k in range(3))
    b += ''.join(path(f'M{cx + s * 4.6},{cy + s * 2.2 + k * 11} q{s * 1.2},-14 {s * 2.4},0', w=7, col='#8e99ad') for k in range(5))
    for x, y, a in ((-7, -3, 40), (-7, 3, 100), (-4, -7, 10), (-3.5, 6.5, 170), (1, -7.5, 0), (4.5, -5, 50), (7.5, -1.5, 90), (.5, 8, 10), (3.8, 6.8, 150), (-1, -4.8, 20), (-.5, 4.6, 0)): b += bean(cx + x * s, cy + y * s, 2 * s, a)
    for x, y in ((-8.3, 0), (-5.4, 5.2), (2.6, -5.4), (6.6, -4.2), (1.9, 5.6), (6.4, 5.2)): b += dot(cx + x * s, cy + y * s, s * .25, '#3f3430')
    for p in spread(22, -6, 6, -6, 6, 1.4, 12): b += dot(round(cx + p[0] * s, 1), round(cy + p[1] * s, 1), 2, '#7d8290')
    return b
save('setup.p1.1', 'The cell on the newspaper', model(330, 315, 215) + L(690, 160, 'lemon', 24) + ptr(650, 155, 340, 280) + L(700, 250, 'paper', 24) + ptr(660, 245, 410, 275) + L(700, 360, 'stack', 24) + ptr(665, 355, 480, 375) + L(690, 460, 'beans', 24) + ptr(650, 455, 425, 460))
save('setup.p1.2', 'And one bean outside', model(300, 315, 215) + bean(660, 300, 43) + L(675, 370, 'a bacterium,|at the same|scale', 25))
chair = lambda x, d=1: g(rect(-10, 0, 20, 260, '#b07a45', 3) + rect(-10 if d > 0 else -90, 130, 100, 18, '#c98f56', 3) + rect(70 if d > 0 else -88, 148, 18, 112, '#b07a45', 3) + rect(-14, 0, 28, 26, '#c98f56', 4), x, 250)
def line2(px, extra=''): return chair(110, -1) + chair(690) + thin(110, 262, 690, 262, '#7a2f8f', 4) + rect(px - 32, 252, 64, 20, '#f3a9bd', 5) + thin(px, 272, px, 300) + f'<path class="o" d="M{px - 34},300 L{px + 34},300 L{px + 24},352 L{px - 24},352Z" fill="#f4f1e8"/>' + extra
save('setup.c1.0', 'The level thread', line2(190) + arrow(130, 190, 670, 190, 4, GREY) + arrow(670, 190, 130, 190, 4, GREY) + L(400, 170, '2 metres') + L(330, 420, 'straw, and a parcel|of five groundnuts', 25))
save('setup.c1.1', 'How will it get across?', line2(290) + arrow(360, 325, 590, 325, 7, GREEN) + big(470, 210, '?', 80, '#0f6b64'))
save('setup.c1.2', 'First a plan', rect(190, 110, 420, 400, WHITE, 6) + ''.join(thin(200, 190 + 45 * k, 600, 190 + 45 * k, '#cfd8e6', 2) for k in range(7)) + L(400, 160, 'My second carrier', 28) + rect(270, 250, 70, 20, '#f3a9bd', 5) + thin(210, 260, 590, 260, '#7a2f8f', 3) + thin(305, 270, 305, 296) + f'<path class="o" d="M271,296 L339,296 L329,345 L281,345Z" fill="#f4f1e8"/>' + pencil(560, 470, 150, -140) + L(325, 485, 'How does it move?', 25))
card = lambda x, y, w, h, t, sz=24, f=WHITE: rr(x, y, w, h, 12, f, INK, 4) + L(x + w / 2, y + h / 2 + 8 - (t.count('|') * sz * .57), t, sz)
save('setup.g1.0', 'What you need', ''.join(rr(110 + 6 * k, 190 - 6 * k, 200, 250, 12, WHITE, INK, 3) for k in range(5)) + L(235, 300, '20 cards', 27) + card(430, 140, 300, 90, 'BACTERIUM', 30, BAC) + card(430, 260, 300, 90, 'YOUR CELL', 30, CELL) + card(430, 380, 300, 90, 'BOTH', 30, '#dbeafb'))
save('setup.g1.1', 'Which slip will you choose?', card(200, 110, 400, 190, 'She builds proteins|on ribosomes.', 30) + card(70, 380, 200, 100, '?', 50, '#dbeafb') + card(300, 380, 200, 100, '?', 50, '#dbeafb') + card(530, 380, 200, 100, '?', 50, '#dbeafb'), 'Three players, and one slip from each.')
save('setup.g1.2', 'Three piles', ''.join(card(45 + 245 * k, 120, 220, 70, t, 27, f) + ''.join(rr(65 + 245 * k + 5 * j, 250 - 5 * j, 160, 200, 10, WHITE, INK, 3) for j in range(4)) for k, (t, f) in enumerate((('BACTERIUM', BAC), ('YOUR CELL', CELL), ('BOTH', '#dbeafb')))), 'Which of these does a big cell need?')
PL = ['WATER OF|THE CELL', 'NUCLEUS', 'MITOCHON-|DRION', 'OUT OF|THE CELL', 'LYSOSOME', 'CELL|MEMBRANE', 'ER']
save('setup.g2.0', 'Seven places and a key', ''.join(card(20 + 196 * (k % 4) + (98 if k > 3 else 0), 320 + 110 * (k // 4), 180, 92, t, 23, '#dbeafb') for k, t in enumerate(PL)) + rr(220, 95, 360, 190, 10, '#fff3b8') + L(400, 135, 'THE LABEL KEY', 26) + ''.join(thin(250, 165 + 26 * k, 550, 165 + 26 * k, '#a89a5a', 4) for k in range(4)))
save('setup.g2.1', 'Read the label, then the key', card(60, 170, 300, 260, 'ACTIN|The thinnest fibres|are built from her.||No label.', 25) + rr(420, 170, 340, 260, 10, '#fff3b8') + L(590, 215, 'THE LABEL KEY', 25) + L(590, 275, 'No label:|look here!', 27, '#0f6b64') + ''.join(thin(450, 345 + 26 * k, 730, 345 + 26 * k, '#a89a5a', 4) for k in range(3)) + arrow(370, 300, 455, 285, 6, GREEN))
save('setup.g2.2', 'What if the L is gone?', card(190, 130, 420, 330, 'PROTEIN-CUTTING ENZYME|She works only in acid.||', 26) + tag(310, 370, 'E', w=70) + tag(450, 370, 'L', w=70) + f'<path class="o" d="M640,560 L560,430 L478,392 Q440,372 436,352 Q440,330 480,345 L600,385 L760,500 L760,560Z" fill="#c98d5e"/>' + path('M446,356 q10,-14 26,-4', w=4, col='#f0cdb0'))
# ------------------------------------------------------------------ things needed
bowl2 = lambda f: f'<path class="o" d="M-55,-20 Q-50,45 0,45 Q50,45 55,-20Z" fill="#c9cfdb"/>' + el(0, -20, 55, 12, f)
IC = {
 'strip': lambda: rect(-80, -14, 160, 28, WHITE, 2), 'coin': lambda: circ(0, 0, 32, '#d9dde6') + circ(0, 0, 22, '#eceef3'), 'button': lambda: circ(0, 0, 24, '#58a4dd') + dot(-6, 0, 3) + dot(6, 0, 3),
 'rule': lambda: g(ruler(-70, -18, 5, 28, False, 36), 0, 0), 'paper': lambda: rect(-45, -48, 70, 92, WHITE, 2) + pencil(-5, 30, 60, -50), 'soap': lambda: rect(-26, -20, 52, 68, '#8fd6a8', 8) + rect(-9, -46, 18, 26, '#3a8a5a', 3) + thin(-4, -48, 24, -48, INK, 6),
 'water': lambda: glass(-32, -45, 64, 90, .7), 'glass': lambda: glass(-32, -45, 64, 90, 0), 'sugar': lambda: bowl2(WHITE), 'plate': lambda: el(0, 0, 76, 26, '#e9eef5') + el(0, 0, 50, 15, WHITE), 'bangle': lambda: f'<circle r="36" fill="none" stroke="{INK}" stroke-width="14"/><circle r="36" fill="none" stroke="#e0b23a" stroke-width="8"/>',
 'straw': lambda: straw(-60, 20, 130, -20), 'pencil': lambda: pencil(-60, 20, 90, -20), 'cloth': lambda: f'<path class="o" d="M-50,-30 L45,-38 L55,30 L-44,38Z" fill="#9cc4e8"/>' + thin(-30, -12, 35, -18, WHITE, 4) + thin(-26, 12, 40, 6, WHITE, 4),
 'news': lambda: news(-38, -48, 76, 96), 'tumb': lambda: tumb(-32, -45, 64, 90), 'tape': lambda: circ(0, 0, 34, '#f3d35a') + circ(0, 0, 12, '#fff6e0') + rect(20, 18, 50, 16, '#f3d35a', 2) + ''.join(thin(26 + 9 * k, 18, 26 + 9 * k, 26, INK, 2) for k in range(5)),
 'potato': lambda: el(0, 0, 58, 38, '#c9a264', -12) + dot(-20, -8, 3) + dot(15, 6, 3) + dot(28, -14, 3), 'colour': lambda: g(botl(0, 0, .55, RW), 0, 5), 'bowl': lambda: bowl2('#dfe5ee'), 'knife': lambda: rect(-62, -34, 124, 68, '#c9cfdb', 8) + g(rect(-44, -7, 34, 14, '#5d4630', 4) + f'<path class="o" d="M-10,-8 L48,-4 Q50,8 -10,8Z" fill="#f4f6fa"/>', 0, 0),
 'spoon': lambda: g(el(-34, 0, 22, 14, '#dfe5ee') + rect(-14, -4, 74, 8, '#dfe5ee', 4), 0, 0, 1, -25), 'lens': lambda: thin(18, 18, 46, 46, '#6b4a3a', 12) + ring(0, 0, 28, '#e3f3fb', INK, 6), 'clock': lambda: clock(0, 0, 42, 3), 'perox': lambda: botl(0, 5, .6), 'glasses': lambda: ''.join(glass(-76 + 54 * k, -35, 46, 74, 0) for k in range(3)), 'pan': lambda: pan(-16, -16, .55), 'grater': lambda: grater(-20, 8, .6) + g(el(-22, 0, 16, 10, '#dfe5ee') + rect(-8, -3, 44, 6, '#dfe5ee', 3), 45, 10, 1, -80),
 'lemon': lambda: el(0, 0, 44, 32, '#f4dc4a') + poly([(42, -8), (56, 0), (42, 8)], '#f4dc4a'), 'beans': lambda: bean(-30, -12, 42, 20) + bean(22, -18, 42, -30) + bean(0, 20, 42, 60) + bean(44, 18, 42, 10), 'pepper': lambda: ''.join(dot(x, y, 9, '#3f3430') for x, y in ((-30, 0), (-8, -14), (14, 6), (34, -8), (-12, 16), (26, 22))), 'khus': lambda: ''.join(dot(round(p[0]), round(p[1]), 2.6, '#6b6b75') for p in spread(40, -40, 40, -22, 22, 7, 2)), 'salt': lambda: path('M-50,24 Q-10,-40 0,-32 Q20,-30 50,24Z', WHITE, 3, INK), 'thread': lambda: rect(-24, -38, 48, 12, '#d9b27a', 3) + rect(-18, -26, 36, 50, '#7a2f8f', 2) + rect(-24, 24, 48, 12, '#d9b27a', 3) + path('M18,10 q40,10 46,34', w=3, col='#7a2f8f'),
 'sciss': lambda: g(rect(-70, -40, 60, 14, WHITE, 1) + rect(-70, -18, 60, 14, WHITE, 1) + thin(0, 34, 40, -36, '#8b93a7', 8) + thin(36, 34, 0, -36, '#8b93a7', 8) + ring(-4, 42, 12, 'none', PRO, 6) + ring(42, 42, 12, 'none', PRO, 6), 0, -8, .8),
 'chairs': lambda: g(chair(0).replace('translate(0 250)', 'translate(0 0)'), -60, -45, .36) + g(chair(0).replace('translate(0 250)', 'translate(0 0)'), 20, -45, .36), 'nuts': lambda: ''.join(g(f'<path class="o" d="M-20,0 C-20,-13 -4,-12 0,-7 C4,-12 20,-13 20,0 C20,13 4,12 0,7 C-4,12 -20,13 -20,0Z" fill="#d6ab6b"/>', x, y, 1, r) for x, y, r in ((-36, -14, 20), (8, -24, -15), (44, -2, 50), (-14, 14, 0), (26, 26, -30))), 'sticky': lambda: circ(0, 0, 34, '#f3e0a0') + circ(0, 0, 18, '#fff6e0'), 'balloon': lambda: el(0, -12, 30, 36, '#e2533f') + poly([(-6, 24), (6, 24), (0, 16)], '#e2533f') + path('M0,26 q10,14 -4,26', w=3, col=INK), 'card': lambda: rect(-45, -34, 90, 68, '#d9b27a', 3), 'sq': lambda: rect(-28, -28, 56, 56, WHITE, 2), 'fan': lambda: g(f'<path class="o" d="M0,40 L-50,-10 A70,70 0 0 1 50,-10Z" fill="#8fc98f"/>' + ''.join(thin(0, 40, x, -24, INK, 2) for x in (-28, -10, 10, 28)) + thin(0, 36, 0, 56, INK, 7), 0, -8, .85)}
def needs(key, items):
    n = len(items); cols = 3 if n <= 6 else 4; rows = math.ceil(n / cols); b = ''; gy = 510 / rows
    for i, (k, t) in enumerate(items):
        row = i // cols; inrow = min(cols, n - row * cols); x = 400 + (i % cols - (inrow - 1) / 2) * 800 / cols; y = 60 + gy * row + gy * .36
        b += g(IC[k](), x, y, 1.25 if rows < 3 and cols == 3 else 1.05) + L(x, y + (92 if rows < 3 else 74), t, 24 if cols == 3 else 22)
    save(key, None, b)
IC['tapepen'] = lambda: g(IC['sticky'](), -30, 0) + pencil(10, 22, 62, -55)
needs('flow.a1', [('strip', 'strip of paper'), ('coin', 'coin'), ('button', 'button or bean'), ('rule', 'ruler'), ('paper', 'pencil and paper')])
needs('flow.a2', [('soap', 'dish-washing|liquid'), ('water', 'water'), ('sugar', 'sugar'), ('plate', 'wide plate'), ('bangle', 'bangle'), ('straw', 'straw'), ('pencil', 'pencil'), ('cloth', 'cloth')])
needs('flow.a3', [('news', 'newspaper sheet'), ('tumb', 'steel tumbler'), ('tape', 'tape or ruler'), ('paper', 'pencil and paper')])
needs('flow.c1', [('thread', 'thread'), ('chairs', 'two chairs'), ('straw', 'straw'), ('nuts', 'five groundnuts'), ('sq', 'small paper'), ('sticky', 'sticky tape')])
needs('flow.e1', [('potato', 'big potato'), ('colour', 'food colour'), ('bowl', 'flat bowl'), ('water', 'water'), ('glass', 'clear glass'), ('knife', 'knife, steel plate'), ('rule', 'ruler'), ('spoon', 'spoon'), ('cloth', 'old cloth'), ('lens', 'magnifying glass'), ('clock', 'clock'), ('paper', 'pencil and paper')])
needs('flow.e2', [('perox', 'hydrogen|peroxide, 3%'), ('potato', 'raw potato'), ('glasses', 'three glasses'), ('pan', 'small pan'), ('grater', 'grater and|tablespoon'), ('knife', 'knife'), ('plate', 'plate'), ('tapepen', 'sticky tape|and pen'), ('rule', 'ruler'), ('clock', 'clock')])
needs('flow.p1', [('news', 'newspaper'), ('plate', 'plate, 20 cm'), ('lemon', 'lemon'), ('beans', '12 beans'), ('pepper', 'peppercorns'), ('khus', 'khus khus'), ('salt', 'fine salt'), ('thread', 'thread'), ('sciss', 'paper, scissors'), ('rule', 'ruler'), ('pencil', 'pencil')])
# ------------------------------------------------------------------ game cards: each shows what the sentence talks about, not who has it
def cg(i, b): save(f'card.g1.{i}', None, b)
mem = ''.join(circ(50 + 50 * k, 240, 20, '#f4c46a') + thin(50 + 50 * k, 262, 50 + 50 * k, 296, MEM, 6) + circ(50 + 50 * k, 372, 20, '#f4c46a') + thin(50 + 50 * k, 316, 50 + 50 * k, 350, MEM, 6) for k in range(15))
cg(0, mem + L(400, 170, 'outside', 40) + L(400, 470, 'inside', 40)); cg(1, ribo(400, 230, 2.8) + beads([(400 + 34 * k, 380 + 30 * math.sin(k)) for k in range(9)], r=18)); cg(2, nuc(400, 300, 210)); cg(3, dnaring(400, 300, 260, 14))
cg(4, bigmito(400, 300, 640)); cg(5, circ(190, 300, 75, '#8fd0c6') + thin(265, 300, 310, 300, INK, 8) + beads([(360, 300), (450, 300), (540, 300)], r=45, c='#f6c945') + L(400, 480, 'ATP', 60))
cg(6, thin(200, 300, 600, 300, INK, 9) + thin(200, 250, 200, 350, INK, 9) + thin(600, 250, 600, 350, INK, 9) + L(400, 230, '2 micrometres', 54)); cg(7, thin(60, 300, 740, 300, INK, 9) + thin(60, 250, 60, 350, INK, 9) + thin(740, 250, 740, 350, INK, 9) + L(400, 230, '20 micrometres', 54))
cg(8, golgi(400, 300, 520, 5, 84, 48)); cg(9, mt(20, 780, 500, 20) + kin(400, 462, 2, 1, 100, 50)); cg(10, ''.join(rect(20 + 130 * (k % 6) - (65 if (k // 6) % 2 else 0), 150 + 76 * (k // 6), 124, 70, '#9ccb7c', 4) for k in range(24)) + rect(-10, 470, 820, 26, MEM, 0) + L(400, 110, 'the wall', 40) + L(400, 560, 'the membrane', 40))
cg(11, clock(400, 300, 220, 0, 20) + f'<path d="M400,300 L400,100 A200,200 0 0 1 {P(400, 300, 200, 30)[0]:.0f},{P(400, 300, 200, 30)[1]:.0f}Z" fill="#8fd0c6" opacity=".6"/>'); cg(12, ''.join(tube(f'M40,{y} q180,{d} 360,0 t360,0', 20, '#c98a5a') for y, d in ((160, 60), (260, -60), (360, 60), (460, -60))))
cg(13, ''.join(rr(40 + 90 * k, 230, 78, 130, 10, c) + big(79 + 90 * k, 315, t, 50) for k, (t, c) in enumerate(zip('ATGGCATC', ('#f7b894', '#9db4e8', '#8fd0c6', '#8fd0c6', '#f6c945', '#f7b894', '#9db4e8', '#f6c945')))))
cg(14, ring(250, 300, 130, '#e7f0d6', MEM, 12) + arrow(410, 300, 480, 300, 9) + ring(570, 300, 70, '#e7f0d6', MEM, 10) + ring(710, 300, 70, '#e7f0d6', MEM, 10)); cg(15, mem + ''.join(rr(x, 190, 70, 230, 24, '#8fd0c6') + beads([(x + 10, 470), (x + 35, 470), (x + 60, 470)], r=13, c='#f6c945') for x in (160, 380, 600)))
cg(16, path('M150,140 C330,60 560,120 600,230 C560,210 480,220 460,300 C470,390 560,400 600,370 C560,500 330,540 170,470 C60,380 60,220 150,140Z', '#eef0d2', 12, MEM) + circ(540, 300, 52, '#b9d7ef') + arrow(720, 300, 620, 300, 9)); cg(17, dnaring(200, 300, 90, 10) + arrow(330, 300, 470, 300, 9) + dnaring(600, 300, 90, 10))
cg(18, ring(400, 300, 220, '#fbe3a2', MEM, 12) + pac(310, 300, 2) + beads(wav(385, 300, 5, 40, 6), r=18) + L(400, 170, 'sour', 44)); cg(19, ''.join(mol(x, y, 1) for x, y in ((130, 150), (330, 120), (540, 170), (700, 300), (220, 330), (430, 320), (120, 480), (340, 500), (580, 450))))
# ------------------------------------------------------------------ story
b = rect(-10, -10, 820, 620, '#8a5a33', 0)
for k in range(36): x, y = 12 + 87 * (k % 9), 20 + 145 * (k // 9); b += rect(x, y, 80, 132, '#5d3a20', 4) + (rect(x + 18, y + 84, 44, 42, '#f4ead0', 5) + big(x + 40, y + 116, str(k + 1), 32) if k < 9 else '')
pin = lambda x, y, s, t='': ''.join(rect(x + k * s, y, s - 4, s - 4, WHITE, 2) + (big(x + k * s + s / 2 - 2, y + s * .72, t[k], s * .62) if t else '') for k in range(6))
b += g(rect(-210, -130, 420, 260, '#fbf3dd', 6) + f'<path d="M-175,-80 q20,-14 40,0 t40,0 t40,0 M-175,-40 q20,-14 40,0 t40,0 t40,0 t40,0" stroke="#7fa3d6" stroke-width="12" opacity=".55" fill="none"/>' + rect(130, -112, 60, 70, '#e9a3a0', 2) + pin(-60, 50, 42, '560003'), 400, 385, 1, -5)
open(f'{O}/story.3.svg', 'w').write(wrap(b))
b = rect(-10, -10, 820, 620, '#a9794a', 0) + g(rect(-330, -210, 660, 420, '#fdf8ea', 8) + rect(210, -185, 95, 110, '#d9776a', 3) + circ(257, -130, 26, '#f4d9a0') + big(-290, -60, 'To Paati', 44, '#2b4a8a', 'start') + big(-290, 5, 'The Blue House', 44, '#2b4a8a', 'start') + big(-290, 70, 'Near the Temple Tank', 44, '#2b4a8a', 'start') + pin(0, 130, 52), 400, 300, 1, -3)
open(f'{O}/story.4.svg', 'w').write(wrap(b))
# the hall at night: tube lights, the frame of numbered boxes, Amudha with the PIN code book, Thenmozhi at her envelope
from people_scene import person
b = rect(-10, -10, 820, 620, '#5f6f86', 0) + ''.join(thin(x, -5, x, 70, '#47566c', 5) for x in range(10, 800, 34)) + rect(-10, 68, 820, 12, '#39455a', 0)
b += ''.join(thin(x - 90, 80, x - 90, 104, INK, 4) + thin(x + 90, 80, x + 90, 104, INK, 4) + rect(x - 120, 104, 240, 18, '#fffbe2', 8) for x in (400, 670)) + rect(-10, 560, 820, 60, '#6b5a4c', 0)
for k in range(18): x, y = 436 + 39 * (k % 9), 160 + 62 * (k // 9); b += rect(x, y, 36, 58, '#5d3a20', 3) + (rect(x + 6, y + 34, 24, 21, '#f4ead0', 3) + big(x + 18, y + 51, str(k + 1), 18) if k < 9 else rect(x + 7, y + 34, 22, 20, '#fbf3dd', 1))
b += person(215, 232, 1.45, '#b5443c', ((-62, 118), (58, 118)), 'bun', grown=True, mouth='o', skirt='#3f8a5c') + person(560, 318, 1.2, '#4f7fb5', ((-62, 92), (22, 100)), 'plait', mouth='flat')
b += rect(-10, 452, 820, 170, '#b98352', 0) + f'<path class="o" d="M70,420 Q150,392 215,418 Q280,392 360,420 L376,482 Q290,456 215,480 Q140,456 54,482Z" fill="#fdf6e0"/>' + thin(215, 418, 215, 480, INK, 4) + path('M54,482 Q140,456 215,480 Q290,456 376,482 L376,496 Q290,470 215,494 Q140,470 54,496Z', '#8a4a3a') + ''.join(thin(x, y, x + 96, y - 4 if x < 200 else y + 4, '#a9a08c', 3) for x in (96, 240) for y in (430, 444, 458))
b += g(rect(-130, -58, 260, 116, '#fdf8ea', 5) + rect(84, -48, 34, 40, '#d9776a', 2) + big(-112, -18, 'SHILLONG', 22, '#2b4a8a', 'start') + thin(-112, -8, 0, -8, '#2b4a8a', 3) + thin(-112, -1, 0, -1, '#2b4a8a', 3) + pin(-4, 20, 20), 560, 520, 1, -2) + pencil(600, 436, 74, 103) + circ(588, 440, 12, '#b9774a')
open(f'{O}/story.5.svg', 'w').write(wrap(b))

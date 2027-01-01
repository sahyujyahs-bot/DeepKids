"""The pictures inside the cards and the steps of the DNA and RNA lesson (sci.genetics.dna-and-rna.L4), one for every thing
the text describes. python3 app/build/drawings_py/l4_dna_rna.py <out dir>   writes <key>.svg; render with render_svg.js
and add with app/build/add_drawing.py. Colours all through: A red, T blue, G green, C yellow, U purple; A and G are the big bases."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly, el, dot, INK
from l45_h4 import rect, path, wl, dashed, thin
from l5_two_strands import big
O = sys.argv[1]
COL = {'A': '#e8593b', 'T': '#4aa3df', 'G': '#7ab648', 'C': '#f6c744', 'U': '#b48ae0'}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
RNA = {'A': 'U', 'T': 'A', 'G': 'C', 'C': 'G'}
BIG = 'AG'
OLD, NEW, RED, GREEN, SKIN, PAPER, GREY = '#4d4660', '#b9c3d3', '#d23c2a', '#2e9e5b', '#f3c9a5', '#ffffff', '#c9ced8'
BEAD = ('#f2a516', '#7cc4ee', '#e58fb1', '#8fd0c6', '#c9a06a', '#b48ae0', '#9bd36a', '#f7b894')

def save(key, body): open(f'{O}/{key}.svg', 'w').write(wrap(body))
def blk(x, y, w, h, l, fs=28, show=True): return rect(x, y, w, h, COL[l], 6) + (big(x + w / 2, y + h / 2 + fs * .36, l, fs) if show else '')
def ar(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 20 * math.cos(a), y2 - 20 * math.sin(a); px, py = 11 * math.sin(a), -11 * math.cos(a)
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx + px:.0f},{by + py:.0f} {bx - px:.0f},{by - py:.0f}" fill="{col}"/>'
def tick(x, y, s=1): return f'<path d="M{x - 18 * s},{y} L{x - 5 * s},{y + 14 * s} L{x + 20 * s},{y - 16 * s}" fill="none" stroke="{GREEN}" stroke-width="{9 * s}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, s=1): return thin(x - 15 * s, y - 15 * s, x + 15 * s, y + 15 * s, RED, 9 * s) + thin(x - 15 * s, y + 15 * s, x + 15 * s, y - 15 * s, RED, 9 * s)
def ring(x, y, rx, ry=None): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry or rx}" fill="none" stroke="{RED}" stroke-width="6"/>'
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 5)
def bar(x1, y1, x2, y2, col=OLD, w=18): return thin(x1, y1, x2, y2, INK, w + 6) + thin(x1, y1, x2, y2, col, w)
def bead(x, y, k, r=20): return circ(x, y, r, BEAD[k % len(BEAD)])
def strand(pts, col=OLD, w=18): return line(pts, w + 6) + line(pts, w, f'stroke="{col}"')
def empty(x, y, w, h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'

def vlad(x, y, seq, dy=70, h=46, unit=24, lc=OLD, rc=OLD, left=True, right=True, fs=26):
    """An upright ladder: the left strand's inner edge at x, rungs going down from y. A big base is 3 units wide, a small one 2."""
    gap, b, n = 5 * unit + 4, '', len(seq)
    if left: b += bar(x - 12, y - 14, x - 12, y + (n - 1) * dy + h + 14, lc)
    if right: b += bar(x + gap + 12, y - 14, x + gap + 12, y + (n - 1) * dy + h + 14, rc)
    for k, l in enumerate(seq):
        w1, r = unit * (3 if l in BIG else 2), PAIR[l]; w2 = unit * (3 if r in BIG else 2)
        if left: b += blk(x, y + k * dy, w1, h, l, fs)
        if right: b += blk(x + gap - w2, y + k * dy, w2, h, r, fs)
    return b
def hstr(x, y, seq, dx=60, col=OLD, w=44, fs=28, hb=62, hs=46):
    """A strand lying flat: the backbone at y, the bases hanging below."""
    return bar(x - 16, y, x + (len(seq) - 1) * dx + w + 16, y, col) + ''.join(blk(x + k * dx, y + 12, w, hb if l in BIG else hs, l, fs) for k, l in enumerate(seq))

# ---------- the opening
def cell(x, y, r=70, f='#fde3c4'): return circ(x, y, r, f) + circ(x, y, r * .4, '#c9a6e0')
b = path('M40,560 L40,330 Q60,150 250,150 Q400,150 400,300 L400,560Z', SKIN) + path('M150,290 q40,-40 90,-10 q40,20 30,70 q-40,40 -100,20 q-40,-30 -20,-80Z', '#e8735e', 3, '#b5392b')
b += big(220, 110, 'a scraped knee', 28) + cell(540, 200, 62) + big(540, 110, 'one skin cell', 26) + ar(540, 275, 540, 345) + cell(475, 425, 58) + cell(605, 425, 58) + big(725, 455, '?', 90, RED) + big(540, 540, 'two skin cells', 26)
save('hook', b)

# ---------- card 0: cells and the nucleus
def hand0(x, y):
    b = rect(x - 60, y - 20, 120, 130, SKIN, 30)
    for dx, h in ((-46, 80), (-16, 105), (14, 110), (44, 88)): b += rect(dx + x - 13, y - 20 - h, 26, h + 30, SKIN, 13)
    return f'<g transform="translate({x - 58} {y + 50}) rotate(-55)">' + rect(-13, -70, 26, 80, SKIN, 13) + '</g>' + b
b = hand0(140, 330) + rect(128, 350, 24, 24, 'none', 2) + dashed([(152, 350), (300, 225)]) + dashed([(152, 374), (300, 415)])
b += circ(400, 320, 118, '#fbe9d2') + '<clipPath id="c0"><circle cx="400" cy="320" r="116"/></clipPath><g clip-path="url(#c0)">'
for r in range(-4, 5):
    for c in range(-4, 5):
        cx, cy = 400 + c * 47 + (23.5 if r % 2 else 0), 320 + r * 41
        b += poly([(cx + 27 * math.cos(math.radians(a)), cy + 27 * math.sin(math.radians(a))) for a in range(30, 390, 60)], '#f7b894' if (r, c) == (0, 1) else '#fde3c4') + dot(cx, cy, 7, '#8a5fb0')
b += '</g>' + dashed([(474, 300), (590, 245)]) + dashed([(474, 345), (590, 395)]) + cell(675, 320, 100)
b += big(140, 520, 'your hand', 26) + big(400, 520, 'a patch of skin,', 26) + big(400, 552, 'made bigger', 24) + big(675, 520, 'one cell,', 26) + big(675, 552, 'bigger still', 24)
save('expl.0.0', b)
b = el(310, 330, 270, 210, '#fde3c4') + circ(310, 330, 86, '#c9a6e0')
random.seed(3)
for k in range(16):
    a, r = random.uniform(0, 6.28), random.uniform(125, 185)
    b += el(310 + r * 1.2 * math.cos(a), 330 + r * .9 * math.sin(a), 13, 8, '#f2c14e', random.randint(0, 90))
b += ptr(610, 120, 490, 172) + big(675, 85, 'the thin skin', 26) + big(675, 117, 'of the cell', 26)
b += ptr(620, 310, 520, 300) + big(705, 300, 'watery', 26) + big(705, 332, 'jelly', 26)
b += ptr(620, 500, 360, 360) + big(690, 535, 'the nucleus', 26) + big(300, 70, 'One cell, cut open', 32)
save('expl.0.2', b)

# ---------- card 1: the thread, and what a molecule is
def fold(cx, cy, R, rows=11, col='#6a3fa0', w=5):
    pts = []
    for k in range(rows):
        yy = -R * .82 + k * (1.64 * R / (rows - 1)); half = math.sqrt(max(R * R * .9 - yy * yy, 0)) * .92
        pts += [(cx + (x if k % 2 == 0 else -x), cy + yy + 7 * math.sin(j * 1.7 + k)) for j, x in enumerate(-half + j * (2 * half / 14) for j in range(15))]
    return wl(pts, col, w)
b = circ(360, 330, 215, '#e9dbf5') + fold(360, 330, 215) + big(360, 70, 'The nucleus, opened', 32) + ptr(670, 210, 520, 260) + big(690, 150, 'DNA:', 26) + big(690, 182, 'long threads', 24) + ptr(655, 470, 560, 410) + big(690, 500, 'the skin of', 24) + big(690, 530, 'the nucleus', 24)
save('expl.1.0', b)
b = circ(150, 250, 56, '#e8593b') + circ(92, 320, 32, PAPER) + circ(208, 320, 32, PAPER) + big(150, 130, 'water', 30) + big(150, 450, '3 atoms', 28) + ptr(250, 190, 190, 222) + big(215, 175, 'oxygen', 23, a='start') + ptr(250, 380, 222, 345) + big(200, 410, 'hydrogen', 23, a='start')
b += thin(335, 80, 335, 560, GREY, 4)
random.seed(7); cols = ('#4d4660', '#4d4660', '#4aa3df', '#e8593b', PAPER, PAPER, '#f6c744')
for k in range(150):
    x = 380 + k * 2.9 + random.uniform(-6, 6); y = 300 + 45 * math.sin(k / 9) + random.uniform(-55, 55)
    if x < 792: b += circ(x, y, random.choice((11, 13, 15)), random.choice(cols))
b += big(570, 130, 'a tiny piece of DNA', 30) + big(570, 480, 'crores of atoms in a long line', 26) + big(570, 514, '(each ball is one atom)', 24) + ar(690, 555, 780, 555) + big(670, 564, 'and the line goes on', 23, a='end')
save('expl.1.1', b)

# ---------- card 2: a ladder, twisted
b = bar(310, 70, 310, 545, '#c9a06a', 22) + bar(490, 70, 490, 545, '#c9a06a', 22)
for k in range(8): b += bar(324, 105 + k * 58, 476, 105 + k * 58, '#e8d3a8', 14)
b += ptr(190, 210, 296, 240) + big(150, 200, 'side', 30) + ptr(610, 210, 504, 240) + big(650, 200, 'side', 30) + ptr(620, 410, 410, 395) + big(665, 420, 'rung', 30)
save('expl.2.0', b)
def helix(cx, y0, y1, amp, period, rungs=10, w=16):
    f = lambda y, s: cx + s * amp * math.sin(2 * math.pi * (y - y0) / period)
    b, step, y, k = '', period / rungs, y0 + period / rungs / 2, 0
    while y < y1:
        b += thin(f(y, 1), y, f(y, -1), y, list(COL.values())[k % 4], max(5, w * .55)); y += step; k += 1
    a1 = [(f(y, 1), y) for y in range(int(y0), int(y1) + 1, 4)]; a2 = [(f(y, -1), y) for y in range(int(y0), int(y1) + 1, 4)]
    return b + wl(a2, INK, w + 6) + wl(a2, '#c9a06a', w) + wl(a1, INK, w + 6) + wl(a1, '#8a6a3a', w)
b = helix(300, 50, 550, 105, 340) + thin(470, 50, 470, 390, INK, 4) + thin(450, 50, 490, 50, INK, 4) + thin(450, 390, 490, 390, INK, 4) + big(630, 210, 'one full turn:', 28) + big(630, 250, 'about 10 rungs', 28)
save('expl.2.1', b)

# ---------- card 3: sugar, phosphate, base
def sugar(x, y, r=34): return poly([(x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))) for a in range(0, 360, 72)], '#f3d9a4')
def phos(x, y, r=20): return circ(x, y, r, '#c9b6e8')
def chain(x, ys):
    b = thin(x, ys[0] - 40, x, ys[-1] + 84, INK, 8)
    for y in ys: b += sugar(x, y) + phos(x, y + 64)
    return b
YS = [100, 224, 348, 472]
b = chain(230, YS)
for y, t in ((100, 'sugar'), (164, 'phosphate'), (224, 'sugar'), (288, 'phosphate')): b += ptr(400, y, 256 if t == 'phosphate' else 268, y) + big(420, y + 10, t, 30, a='start')
b += big(560, 400, 'and the same two,', 26) + big(560, 434, 'again and again', 26)
save('expl.3.0', b)
b = chain(190, YS) + chain(610, YS)
for y, l in zip(YS, 'AGTC'):
    w1 = 70 * (3 if l in BIG else 2); w2 = 350 - w1
    b += rect(224, y - 24, w1 - 2, 48, COL[l], 6) + rect(576 - w2 + 2, y - 24, w2 - 2, 48, COL[PAIR[l]], 6)
b += big(400, 40, 'one rung is two bases', 28) + f'<path d="M228,66 v-12 h344 v12" fill="none" stroke="{INK}" stroke-width="4"/>'
b += ptr(130, 224, 158, 224) + big(122, 233, 'sugar', 24, a='end') + ptr(150, 288, 172, 288) + big(142, 296, 'phosphate', 23, a='end') + ptr(318, 280, 300, 250) + big(330, 306, 'base', 24) + ptr(492, 280, 510, 250) + big(480, 306, 'base', 24)
save('expl.3.1', b)

# ---------- card 4: four bases, and their order
b = ''
for k, (l, name) in enumerate((('A', 'adenine'), ('T', 'thymine'), ('G', 'guanine'), ('C', 'cytosine'))):
    w = 150 if l in BIG else 100; cx = 110 + k * 193
    b += blk(cx - w / 2, 200, w, 130, l, 70) + big(cx, 390, name, 30)
b += big(400, 110, 'The four bases of DNA', 34) + big(400, 500, 'A and G are bigger than T and C', 26)
save('expl.4.0', b)
b = hstr(105, 150, 'AATGCTGGA', 68, fs=30) + hstr(105, 390, 'GCTTACATG', 68, fs=30) + big(400, 100, 'one strand', 28) + big(400, 340, 'another strand', 28) + big(400, 545, 'the same sides, a different order of bases', 24)
save('expl.4.1', b)
b = ''
for k, (word, bases) in enumerate((('TAP', 'ATG'), ('PAT', 'GTA'), ('APT', 'TAG'))):
    x = 40 + k * 255
    for j, c in enumerate(word): b += rect(x + j * 72, 120, 64, 80, '#fbf3dc', 8) + big(x + j * 72 + 32, 176, c, 44)
    for j, c in enumerate(bases): b += blk(x + j * 72, 360, 64, 80, c, 44)
b += big(400, 70, 'three letters, three words', 30) + big(400, 310, 'three bases, three different orders', 30)
save('expl.4.2', b)

# ---------- card 5: the pairing rule
b = vlad(308, 85, 'ATGGC', 95, 62, 36, fs=36) + big(130, 300, 'A with T', 34, COL['A']) + big(670, 300, 'G with C', 34, '#4f8a2a')
save('expl.5.0', b)
def empties(x, y, seq, dy, h, unit):
    b, gap = '', 5 * unit + 4
    for k, l in enumerate(seq):
        w2 = unit * (3 if PAIR[l] in BIG else 2)
        b += empty(x + gap - w2, y + k * dy, w2, h) + big(x + gap - w2 / 2, y + k * dy + h / 2 + 10, '?', 28, '#8a8fa3')
    return b
b = vlad(90, 110, 'ATGGC', 84, 56, 30, right=False, fs=32) + empties(90, 110, 'ATGGC', 84, 56, 30) + ar(300, 320, 400, 320) + vlad(500, 110, 'ATGGC', 84, 56, 30, rc=NEW, fs=32) + big(170, 70, 'one strand', 28) + big(590, 70, 'the other, filled in', 28)
save('expl.5.1', b)

# ---------- card 6: why only these pairs
b = bar(238, 70, 238, 540) + bar(562, 70, 562, 540)
for y, (l, r, ok, t1, t2) in zip((110, 270, 430), (('A', 'T', 1, 'big + small', 'fits'), ('A', 'G', 0, 'big + big', 'too wide'), ('C', 'T', 0, 'small + small', 'a gap'))):
    w1, w2 = (180 if l in BIG else 120), (180 if r in BIG else 120); off = 16 if w1 + w2 > 300 else 0
    b += rect(250, y, w1, 70, COL[l], 6) + rect(550 - w2, y + off, w2, 70, COL[r], 6, 'opacity=".88"') + big(250 + 50, y + 47, l, 36) + big(550 - 50, y + 47 + off, r, 36)
    b += big(112, y + 45, t1, 24) + big(690, y + 30, t2, 28, GREEN if ok else RED) + (tick(690, y + 70) if ok else cross(690, y + 72))
save('expl.6.0', b)
def spot(x, y, s): return circ(x, y, 17, '#ffd84a' if s == '+' else '#9bd0f5') + big(x, y + 10, '+' if s == '+' else '–', 30)
def hb(y, l, r, ls, rs, x=120, gap=110, w1=190, w2=130):
    n = len(ls); h = 60 * n + 30
    b = rect(x, y, w1, h, COL[l], 8) + rect(x + w1 + gap, y, w2, h, COL[r], 8) + big(x + 60, y + h / 2 + 18, l, 52) + big(x + w1 + gap + w2 - 45, y + h / 2 + 18, r, 52)
    for k in range(n):
        yy = y + 45 + k * 60
        b += dashed([(x + w1 + 2, yy), (x + w1 + gap - 2, yy)], INK, 5) + spot(x + w1 - 24, yy, ls[k]) + spot(x + w1 + gap + 24, yy, rs[k])
    return b
b = hb(60, 'A', 'T', '+-', '-+') + big(680, 145, '2 bonds', 32) + hb(290, 'G', 'C', '-++', '+--') + big(680, 405, '3 bonds', 32) + big(400, 568, 'each dotted line: a plus spot pulling a minus spot', 24)
save('expl.6.1', b)
b = rect(110, 190, 210, 150, COL['A'], 8) + rect(480, 190, 150, 210, COL['C'], 8) + big(170, 285, 'A', 56) + big(585, 315, 'C', 56)
for yy, sg in ((235, '+'), (295, '-')): b += spot(292, yy, sg) + spot(508, yy, sg) + ar(392, yy, 335, yy, RED) + ar(408, yy, 465, yy, RED)
b += spot(508, 355, '-') + big(400, 110, 'A in front of C', 34) + cross(400, 440, 1.4) + big(400, 520, 'plus faces plus, minus faces minus:', 26) + big(400, 556, 'they push apart', 26)
save('expl.6.2', b)

# ---------- card 7: copying
def openlad(seq, nopen, cx=400, y=70, dy=78, h=50, unit=26, shift=105):
    gap = 5 * unit + 4; x = cx - gap / 2; n = len(seq); yo = y + nopen * dy - 14; xr = x + gap + 12; end = y + (n - 1) * dy + h + 14
    b = strand([(x - 12 - shift, y - 14), (x - 12 - shift, yo - 20), (x - 12, yo + 14), (x - 12, end)]) + strand([(xr + shift, y - 14), (xr + shift, yo - 20), (xr, yo + 14), (xr, end)])
    for k, l in enumerate(seq):
        s = shift if k < nopen else 0; r = PAIR[l]; w1, w2 = unit * (3 if l in BIG else 2), unit * (3 if r in BIG else 2); yy = y + k * dy - (12 if k < nopen else 0)
        b += blk(x - s, yy, w1, h, l, 28) + blk(x + gap - w2 + s, yy, w2, h, r, 28)
    return b
b = openlad('ATGGCA', 3) + big(110, 150, 'open', 30) + ptr(160, 150, 215, 170) + big(120, 400, 'still', 30) + big(120, 436, 'closed', 30) + ptr(180, 410, 315, 420)
save('expl.7.0', b)
def loose(x, y, l, rot=0):
    w = 78 if l in BIG else 52
    return f'<g transform="translate({x} {y}) rotate({rot})">' + thin(w, 0, w + 26, 0, INK, 6) + thin(w + 26, 0, w + 26, -44, INK, 6) + blk(0, -23, w, 46, l, 26) + sugar(w + 26, 0, 22) + phos(w + 26, -48, 14) + '</g>'
b = vlad(110, 90, 'AGTC', 118, 50, 26, right=False, fs=28)
b += loose(290, 115, 'T') + ar(282, 115, 200, 115, GREEN) + tick(420, 110) + big(600, 100, 'T fits A,', 26) + big(600, 134, 'and stays', 26)
b += loose(330, 270, 'G', -18) + ar(450, 235, 520, 210, RED) + cross(555, 200) + big(650, 250, 'G bumps into', 24) + big(650, 282, 'A, and drifts', 24) + big(650, 314, 'away', 24)
b += loose(300, 430, 'C', 12) + loose(520, 440, 'A', -8) + loose(400, 540, 'C', 4) + big(660, 540, 'loose pieces', 26)
save('expl.7.1', b)
b = vlad(110, 110, 'ATGGC', 80, 52, 26, lc=OLD, rc=NEW, fs=28) + vlad(540, 110, 'ATGGC', 80, 52, 26, lc=NEW, rc=OLD, fs=28)
for x, t in ((98, 'old'), (256, 'new'), (528, 'new'), (686, 'old')): b += big(x, 75, t, 28, OLD if t == 'old' else '#6d7a92')
b += big(400, 570, 'two ladders, the same as the first', 28)
save('expl.7.2', b)

# ---------- card 8: proteins
seq12 = [0, 1, 2, 0, 3, 4, 1, 5, 2, 6, 3, 0]
def chainpts(pts, r=15): return wl(pts, INK, 5) + ''.join(bead(x, y, seq12[k % 12], r) for k, (x, y) in enumerate(pts))
p1 = [(130, 80 + k * 34) for k in range(12)]
p2 = [(400 + 60 * math.sin(k * .9), 110 + k * 30) for k in range(12)]
p3 = [(670 + dx, 270 + dy) for dx, dy in ((0, 0), (30, -8), (50, 16), (38, 44), (8, 52), (-22, 40), (-40, 14), (-36, -20), (-14, -44), (18, -50), (50, -38), (72, -12))]
b = chainpts(p1) + ar(200, 270, 290, 270) + chainpts(p2) + ar(500, 270, 580, 270) + chainpts(p3, 17)
b += big(130, 535, 'a chain of', 26) + big(130, 567, 'amino acids', 26) + big(400, 535, 'the chain bends', 26) + big(670, 535, 'folded into', 26) + big(670, 567, 'a shape', 26)
save('expl.8.0', b)
b = thin(70, 160, 200, 390, '#2b2b2b', 12)
for s in (0, math.pi): b += wl([(170 + 18 * math.sin(t / 14 + s) + t * .12, 130 + t) for t in range(0, 260, 5)], '#c98a3a', 7)
b += big(135, 470, 'keratin:', 28) + big(135, 504, 'long fibres', 24) + big(135, 536, 'in hair', 24) + ptr(70, 100, 82, 180) + big(80, 85, 'a hair', 24)
for dx, dy, c in ((-36, -32, '#d9534f'), (36, -32, '#e8735e'), (-36, 32, '#e8735e'), (36, 32, '#d9534f')): b += circ(400 + dx, 260 + dy, 50, c) + dot(400 + dx, 260 + dy, 11, '#4aa3df')
b += big(400, 470, 'haemoglobin:', 28) + big(400, 504, 'carries oxygen', 24) + big(400, 536, 'in blood', 24) + ptr(400, 120, 368, 222) + big(400, 105, 'oxygen', 24)
b += path('M590,170 q70,-60 150,0 q40,60 -20,120 l-40,-70 l-40,70 q-90,-40 -50,-120Z', '#8fd0c6')
for k in range(5): b += poly([(660 + 13 * math.cos(math.radians(a)), 252 + k * 30 + 13 * math.sin(math.radians(a))) for a in range(0, 360, 60)], '#f6c744' if k == 1 else '#fbf3dc')
b += big(665, 470, 'amylase:', 28) + big(665, 504, 'cuts starch', 24) + big(665, 536, 'in spit', 24) + ptr(740, 400, 676, 375) + big(740, 430, 'starch', 23)
save('expl.8.1', b)

# ---------- card 9: messenger RNA
b = vlad(90, 150, 'ATGC', 90, 56, 28, fs=30) + big(162, 90, 'DNA', 36) + big(162, 545, 'two strands', 26)
b += bar(500, 136, 500, 490, '#8a5fb0') + ''.join(blk(512, 150 + k * 90, 84 if l in BIG else 56, 56, l, 30) for k, l in enumerate('AUGC')) + big(550, 90, 'RNA', 36) + big(550, 545, 'one strand', 26)
b += ring(206, 178, 44) + ring(540, 268, 48) + big(600, 278, 'U in place', 24, a='start') + big(600, 310, 'of T', 24, a='start')
save('expl.9.0', b)
dna, X0, DX = 'TACGGA', 225, 60
top = [(20, 268), (150, 268), (215, 120), (585, 120), (650, 268), (780, 268)]
bot = [(20, 303), (150, 303), (215, 450), (585, 450), (650, 303), (780, 303)]
b = strand(top) + strand(bot)
for x in (45, 85, 125, 675, 715, 755): b += thin(x, 277, x, 294, INK, 5)
for k, l in enumerate(dna):
    x = X0 + k * DX; h = 52 if l in BIG else 38; r = RNA[l]; hr = 52 if r in BIG else 38
    b += blk(x, 438 - h, 46, h, l, 24) + blk(x, 438 - h - 4 - hr, 46, hr, r, 24) + blk(x, 132, 46, 52 if PAIR[l] in BIG else 38, PAIR[l], 24)
b += bar(X0 - 10, 336, X0 + 5 * DX + 56, 336, '#8a5fb0', 12) + el(X0 + 6 * DX + 30, 360, 36, 46, '#8fd0c6') + big(690, 430, 'enzyme', 26) + ptr(670, 405, 630, 375)
b += big(90, 390, 'RNA', 28, '#6a3fa0') + ptr(130, 380, 208, 340) + big(400, 60, 'the ladder opens at one gene', 30) + big(90, 225, 'DNA', 28) + big(400, 540, 'the RNA is built on this strand of DNA', 24) + ptr(300, 512, 300, 455)
save('expl.9.1', b)
b = el(400, 290, 380, 245, '#fde3c4') + circ(280, 300, 170, '#e9dbf5') + f'<rect x="436" y="272" width="30" height="56" fill="#fde3c4"/>' + fold(270, 300, 150, 9)
b += wl([(350 + t, 300 + 14 * math.sin(t / 16)) for t in range(0, 310, 4)], '#8a5fb0', 9)
b += big(270, 100, 'nucleus', 28) + ptr(230, 548, 240, 410) + big(230, 582, 'DNA stays inside', 26) + ptr(480, 205, 452, 268) + big(500, 190, 'pore', 26) + big(610, 390, 'messenger', 26) + big(610, 422, 'RNA', 26) + ptr(610, 362, 600, 318)
save('expl.9.2', b)

# ---------- card 10: codons
b = ''
for y, (n, cnt, ok) in zip((140, 300, 460), ((1, '4', 0), (2, '16', 0), (3, '64', 1))):
    for j in range(n): b += blk(40 + j * 52, y - 30, 46, 60, 'AUG'[j], 28)
    b += big(330, y - 6, f'{n} at a time:', 28) + big(330, y + 30, f'4{" × 4" * (n - 1)} = {cnt}', 28) + big(600, y + 12, 'enough' if ok else 'not enough', 28, GREEN if ok else RED) + (tick(745, y) if ok else cross(745, y))
b += big(400, 55, 'The cell needs 21 names', 30)
save('expl.10.0', b)
def strip(x, y, codons, bw=30, gapc=10, fs=24):
    b, xs = '', []
    for k, c in enumerate(codons):
        x0 = x + k * (3 * bw + gapc); xs.append(x0 + 1.5 * bw)
        b += ''.join(blk(x0 + j * bw, y, bw, 52, l, fs) for j, l in enumerate(c)) + f'<path d="M{x0 + 3},{y + 62} v12 h{3 * bw - 6} v-12" fill="none" stroke="{INK}" stroke-width="4"/>'
    return b, xs
s, xs = strip(52, 90, 'AUG GGC AAA CCC GAA UGG UAA'.split())
b = s + wl([(xs[0], 250), (xs[5], 250)], INK, 5)
for k, name in enumerate(('methionine', 'glycine', 'lysine', 'proline', 'glutamic acid', 'tryptophan')):
    yy = 350 if k % 2 == 0 else 430
    b += thin(xs[k], 164, xs[k], 228, INK, 3) + thin(xs[k], 272, xs[k], yy - 28, INK, 3) + bead(xs[k], 250, k, 24) + big(xs[k] + (12 if k == 0 else 0), yy, name, 24)
b += thin(xs[6], 164, xs[6], 222, INK, 3) + big(xs[6] - 6, 262, 'STOP', 30, RED) + big(400, 50, 'messenger RNA, read in threes', 28) + big(400, 530, 'six amino acids, joined in this order', 26)
save('expl.10.1', b)

# ---------- card 11: how the code was found
def tube(x, y): return path(f'M{x - 45},{y} L{x - 45},{y + 170} Q{x - 45},{y + 220} {x},{y + 220} Q{x + 45},{y + 220} {x + 45},{y + 170} L{x + 45},{y}', '#eaf4fb') + f'<path d="M{x - 42},{y + 80} L{x - 42},{y + 170} Q{x - 42},{y + 217} {x},{y + 217} Q{x + 42},{y + 217} {x + 42},{y + 170} L{x + 42},{y + 80}Z" fill="#bfe0f2"/>'
s, xs = strip(40, 110, ['UUU', 'UUU', 'UUU'], 28, 8, 24)
b = s + ar(320, 150, 385, 215) + tube(420, 190) + ar(485, 300, 560, 300) + wl([(600, 300), (740, 300)], INK, 5) + ''.join(bead(600 + k * 70, 300, 0, 26) for k in range(3))
b += big(170, 70, 'RNA made only of U', 26) + big(400, 470, 'a test tube with the juice', 24) + big(400, 502, 'of broken bacteria', 24) + f'<path d="M580,340 v14 h180 v-14" fill="none" stroke="{INK}" stroke-width="4"/>' + big(660, 392, 'all three are', 24) + big(660, 424, 'phenylalanine', 24)
save('expl.11.0', b)
s, xs = strip(150, 110, ['UCU', 'CUC', 'UCU', 'CUC'], 38, 14, 28)
b = s + wl([(xs[0], 320), (xs[3], 320)], INK, 5)
for k, name in enumerate(('serine', 'leucine', 'serine', 'leucine')): b += thin(xs[k], 186, xs[k], 292, INK, 3) + bead(xs[k], 320, 1 + k % 2, 28) + big(xs[k], 390, name, 26)
b += big(400, 70, "Khorana's RNA: U, C, U, C, over and over", 28) + big(400, 480, 'two codons taking turns,', 26) + big(400, 514, 'two amino acids taking turns', 26)
save('expl.11.1', b)

# ---------- card 13: same DNA, different genes in use
def genes(x, on, names=('keratin gene', 'haemoglobin gene', 'another gene', 'one more gene')):
    b = ''
    for k, n in enumerate(names):
        lit = k == on
        b += rect(x, 250 + k * 78, 330, 60, '#ffd84a' if lit else '#d9dbe2', 10) + big(x + 14, 290 + k * 78, n, 24, INK if lit else '#6d7286', 'start') + (big(x + 316, 290 + k * 78, 'in use', 23, '#a0410d', 'end') if lit else '')
    return b
nerve = thin(250, 120, 370, 130, INK, 9) + thin(370, 130, 390, 110, INK, 6) + thin(370, 130, 392, 150, INK, 6)
for a, L in ((200, 90), (160, 80), (240, 70), (120, 60), (290, 75)): nerve += thin(210, 120, 210 + L * math.cos(math.radians(a)), 120 + L * math.sin(math.radians(a)), INK, 7)
nerve += circ(210, 120, 40, '#cfe3f7') + dot(210, 120, 12, '#8a5fb0')
b = nerve + big(215, 225, 'a nerve cell', 26) + genes(40, 2) + path('M470,95 L720,95 L750,130 L720,165 L470,165 L440,130Z', '#fde3c4') + el(595, 130, 34, 18, '#c9a6e0') + big(595, 225, 'a skin cell', 26) + genes(430, 0) + thin(400, 60, 400, 570, GREY, 4)
save('expl.13.0', b)
def dnabar(y): return rect(40, y, 720, 34, NEW, 6) + rect(170, y, 110, 34, '#f2a516', 0) + rect(280, y, 380, 34, '#9bd36a', 0) + big(225, y + 74, 'start', 24) + big(470, y + 74, 'the gene', 24)
enz = lambda x, y: el(x, y, 58, 40, '#8fd0c6') + big(x, y + 8, 'enzyme', 23)
b = dnabar(170) + rect(170, 122, 110, 50, '#e58fb1', 14) + ptr(330, 75, 250, 120) + big(420, 62, 'a protein in the way', 24) + enz(95, 120) + cross(95, 50, .8) + big(690, 120, 'off', 40, RED)
b += dnabar(420) + enz(330, 392) + wl([(350, 352), (370, 330), (420, 318), (470, 330), (520, 316), (560, 328)], '#8a5fb0', 9) + big(610, 320, 'RNA', 26, '#6a3fa0') + big(700, 390, 'on', 40, GREEN) + thin(40, 290, 760, 290, GREY, 4)
save('expl.13.1', b)

# ---------- cards 14, 15: mutations
def row(x, y, seq, dx=72, w=62, h=76, fs=40): return ''.join(blk(x + k * dx, y, w, h, l, fs) for k, l in enumerate(seq))
b = row(80, 150, 'ATCGGTACT') + row(80, 380, 'ATCGATACT') + ring(399, 188, 52) + ring(399, 418, 52) + big(400, 110, 'before', 30) + big(400, 340, 'after copying', 30) + big(400, 540, 'one base is different', 28)
save('expl.14.0', b)
def codon(x, y, c, mark=None): return ''.join(blk(x + j * 44, y, 40, 56, l, 28) for j, l in enumerate(c)) + (ring(x + mark * 44 + 20, y + 28, 24, 34) if mark is not None else '')
b = codon(40, 110, 'GGC') + ar(182, 138, 232, 138) + codon(240, 110, 'GGA', 2) + thin(105, 175, 180, 300, INK, 3) + thin(305, 175, 220, 300, INK, 3) + bead(200, 330, 1, 30) + big(200, 410, 'glycine', 26) + big(200, 500, 'no change', 26, GREEN) + big(200, 534, 'in the protein', 26, GREEN)
b += thin(400, 60, 400, 570, GREY, 4) + codon(430, 110, 'GAG') + ar(572, 138, 622, 138) + codon(630, 110, 'GUG', 1) + thin(495, 175, 495, 300, INK, 3) + thin(695, 175, 695, 300, INK, 3) + bead(495, 330, 4, 30) + bead(695, 330, 2, 30) + big(495, 400, 'glutamic', 24) + big(495, 430, 'acid', 24) + big(695, 410, 'valine', 26) + big(600, 500, 'one amino acid', 26, RED) + big(600, 534, 'is different', 26, RED)
save('expl.14.1', b)
b = row(80, 150, 'CCTGAGGAG') + row(80, 380, 'CCTGTGGAG') + ring(399, 188, 52) + ring(399, 418, 52) + big(400, 110, 'the usual order', 30) + big(400, 340, 'the changed order', 30) + big(400, 540, 'a stretch of the haemoglobin gene', 26)
save('expl.15.0', b)
b = el(200, 280, 130, 120, '#d9534f') + f'<ellipse cx="200" cy="280" rx="62" ry="54" fill="#e88a84"/>' + big(200, 470, 'round and soft', 28)
b += path('M440,170 Q610,200 640,410 Q560,290 440,270 Q410,220 440,170Z', '#d9534f') + big(540, 470, 'curved and stiff', 28)
b += path('M640,70 Q770,90 750,220 Q730,130 640,100Z', '#b9c3d3') + thin(640, 85, 585, 62, '#8a6a3a', 14) + big(690, 300, 'a sickle', 24) + ptr(700, 275, 735, 170)
save('expl.15.1', b)

# ---------- cards 18, 19: chromosomes, and how much DNA
b = helix(90, 70, 280, 40, 105, 5, 9) + big(90, 40, 'DNA', 26) + ar(160, 170, 230, 170)
for k in range(4):
    cx = 310 + k * 120; b += circ(cx, 170, 36, '#f3d9a4')
    b += ''.join(f'<ellipse cx="{cx}" cy="{yy}" rx="42" ry="9" fill="none" stroke="#6a3fa0" stroke-width="5"/>' for yy in (160, 180)) + (thin(cx + 42, 170, cx + 78, 170, '#6a3fa0', 5) if k < 3 else '')
b += big(490, 90, 'wound around spools of protein', 24) + ar(690, 235, 690, 305)
rope = [(520 + t * 5, 390 + 30 * math.sin(t * 1.1)) for t in range(0, 48)]
b += wl(rope, INK, 26) + wl(rope, '#8a5fb0', 18) + big(640, 480, 'coiled', 26) + ar(495, 390, 400, 390)
for (x1, y1, x2, y2) in ((180, 290, 320, 510), (320, 290, 180, 510)): b += thin(x1, y1, x2, y2, INK, 46) + thin(x1, y1, x2, y2, '#8a5fb0', 38)
b += circ(250, 400, 16, '#f6c744') + big(250, 555, 'a chromosome, just before', 23) + big(250, 584, 'the cell divides', 23)
save('expl.18.0', b)
b = thin(120, 530, 760, 530, INK, 5)
for x, hgt, name, n in ((230, 9, 'human', '1'), (430, 45, 'onion', '5'), (630, 450, 'Paris japonica', '50')):
    b += rect(x - 50, 530 - hgt, 100, hgt, '#f2a516' if n == '50' else '#8fd0c6', 2) + big(x, 530 - hgt - 14, n, 34) + big(x, 568, name, 26)
b += big(270, 130, 'DNA in one cell', 30) + big(270, 170, "(a human's counted as 1)", 24)
save('expl.19.0', b)

# ---------- card 21: transfer RNA and the ribosome
def trna(x, y, anti, k, s=1):
    """x, y: the middle of the three bases at the foot; the amino acid is the bead at the top."""
    d = f'M{x},{y - 20} L{x},{y - 150 * s} L{x + 70 * s},{y - 150 * s}'
    b, bw = path(d, 'none', 22 * s, '#5b7fae') + f'<path d="{d}" fill="none" stroke="#a9c4e6" stroke-width="{14 * s}" stroke-linecap="round" stroke-linejoin="round"/>', 30 * s
    for j, l in enumerate(anti): b += blk(x - 1.5 * bw + j * bw, y - 26 * s, bw, 44 * s, l, max(23, 24 * s))
    return b + bead(x + 94 * s, y - 150 * s, k, 24 * s)
b = trna(330, 470, 'CCG', 1, 1.9) + big(330, 545, 'three bases', 28) + big(640, 260, 'one amino acid:', 26) + big(640, 294, 'glycine', 26) + ptr(600, 228, 552, 200) + big(140, 300, 'a transfer', 26) + big(140, 334, 'RNA', 26) + ptr(215, 310, 318, 320)
save('expl.21.0', b)
s, xs = strip(70, 430, ['AUG', 'GGC', 'AAA', 'CCC', 'GAA'], 40, 14, 26)
X = xs[1]
b = el(X, 290, 185, 150, '#f7e2b8') + el(X, 510, 160, 44, '#e8c98a') + s + trna(X, 402, 'CCG', 1, 1.25)
b += wl([(X + 117, 215), (X + 50, 118)], INK, 5) + bead(X + 50, 118, 0, 26) + bead(X + 117, 215, 1, 30) + big(X + 50, 50, 'the chain so far', 24) + ptr(X + 50, 60, X + 50, 90) + big(X + 150, 90, 'methionine', 23, a='start') + ptr(X + 145, 90, X + 80, 110) + big(X + 215, 200, 'glycine', 23, a='start') + ptr(X + 210, 198, X + 150, 212)
b += trna(620, 350, 'UUU', 2, 1) + big(620, 395, 'waiting', 23) + big(745, 165, 'lysine', 23) + ar(600, 580, 730, 580) + big(585, 588, 'the ribosome moves along', 24, a='end') + big(X - 100, 270, 'ribosome', 24) + big(640, 540, 'messenger RNA', 24)
save('expl.21.1', b)

# ---------- cards 26, 28
b = hstr(40, 180, 'AUGCCU', 54, '#8a5fb0', fs=26) + big(200, 380, 'lying straight:', 26) + big(200, 414, 'holds information', 26) + big(200, 448, 'in the order of bases', 24) + thin(400, 60, 400, 570, GREY, 4)
b += path('M500,130 q90,-60 170,0 q50,70 -10,140 l-50,-80 l-50,80 q-100,-50 -60,-140Z', '#c9a6e0') + thin(610, 210, 610, 250, '#e8593b', 10) + thin(610, 274, 610, 320, '#e8593b', 10)
b += big(600, 380, 'folded up:', 26) + big(600, 414, 'does work,', 26) + big(600, 448, 'like an enzyme', 26) + ptr(720, 290, 622, 262) + big(735, 325, 'cut here', 23)
save('expl.26.0', b)
b = ''
for x, name, ys in ((230, 'tiger 1', (120, 170, 250, 300, 390, 440)), (570, 'tiger 2', (100, 200, 250, 340, 410, 470))):
    b += rect(x - 80, 70, 160, 440, '#f4f1ea', 6) + ''.join(rect(x - 60, y, 120, 16, OLD, 3) for y in ys) + big(x, 560, name, 30)
b += big(400, 270, 'each band', 24) + big(400, 302, 'is a stretch', 24) + big(400, 334, 'of DNA', 24)
save('expl.28.0', b)

# ================= the steps
SEQ = 'ATGCCATGACGT'
PART = ''.join(PAIR[c] for c in SEQ)
def sheet(x, y, left=SEQ, right=PART, rh=38, bw=96, lbox=True, rbox=True):
    """The paper ladder: 12 rows of two boxes; '.' is a box not coloured yet."""
    b = ''
    for k in range(len(left)):
        for on, xx, c in ((lbox, x, left[k]), (rbox, x + bw, right[k])):
            if on: b += rect(xx, y + k * rh, bw, rh, COL[c] if c != '.' else PAPER, 0) + (big(xx + bw / 2, y + k * rh + rh / 2 + 9, c, 24) if c != '.' else '')
    return b
def scissors(x, y): return f'<g transform="translate({x} {y})">' + thin(0, 0, 22, 90, GREY, 12) + thin(0, 0, -22, 90, GREY, 12) + f'<circle cx="30" cy="-34" r="22" fill="none" stroke="{RED}" stroke-width="10"/><circle cx="-30" cy="-34" r="22" fill="none" stroke="{RED}" stroke-width="10"/>' + thin(0, 0, 16, -16, RED, 10) + thin(0, 0, -16, -16, RED, 10) + dot(0, 0, 6) + '</g>'
def pencil(x, y, rot=0, f='#f2a516'): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, -9, 110, 18, f, 2) + poly([(0, -9), (-26, 0), (0, 9)], '#f3d9a4') + poly([(-26, 0), (-17, -3), (-17, 3)], INK) + '</g>'
b = sheet(300, 90) + big(150, 250, 'red A', 26, COL['A']) + big(150, 285, 'blue T', 26, '#2d7fc0') + big(150, 320, 'green G', 26, '#4f8a2a') + big(150, 355, 'yellow C', 26, '#b58a00') + big(650, 290, 'red with blue,', 24) + big(650, 324, 'green with', 24) + big(650, 358, 'yellow', 24) + big(396, 55, '12 rows, a line down the middle', 26)
save('setup.e1.0', b)
b = sheet(130, 60, rbox=False) + sheet(478, 60, lbox=False) + big(400, 320, '?', 130, RED) + big(400, 570, 'Is each half enough?', 28)
save('setup.e1.1', b)
b = sheet(204, 130, rh=36) + dashed([(300, 215), (300, 562)], PAPER, 5) + scissors(300, 120) + big(590, 300, 'a grown-up cuts', 26) + big(590, 334, 'along the', 26) + big(590, 368, 'middle line', 26)
save('setup.e1.2', b)
b = sheet(180, 75, rbox=False) + sheet(190, 75, right=PART[:3] + '.' * 9, lbox=False) + pencil(400, 208, -25) + big(100, 300, 'old', 28) + big(100, 334, 'strip', 28) + big(610, 380, 'new strip:', 26) + big(610, 414, 'colour each box', 26) + big(610, 448, 'with the partner', 26)
save('setup.e1.3', b)
b = sheet(70, 110, rh=36, bw=90) + sheet(550, 110, rh=36, bw=90)
for x, t in ((115, 'old'), (205, 'new'), (595, 'new'), (685, 'old')): b += big(x, 90, t, 28, OLD if t == 'old' else '#6d7a92')
b += big(400, 300, 'the same,', 26) + big(400, 334, 'row by row?', 26)
save('setup.e1.4', b)
b = sheet(110, 75, right=PART[:7] + 'G' + PART[8:]) + ring(254, 75 + 7 * 38 + 19, 58, 24) + big(335, 370, 'a wrong box', 26, RED, 'start') + circ(600, 170, 70, PAPER) + thin(600, 170, 600, 118, INK, 6) + thin(600, 170, 640, 196, INK, 6) + dot(600, 170, 7) + big(600, 280, '2 minutes', 28)
save('setup.e1.5', b)
b = rect(60, 110, 680, 330, PAPER, 6)
for x in (300, 410, 520, 630): b += thin(x, 110, x, 440, INK, 3)
for y in (220, 330): b += thin(60, y, 740, y, INK, 3)
for x, t in ((355, 'try 1'), (465, 'try 2'), (575, 'try 3'), (685, 'middle')): b += big(x, 175, t, 24)
b += big(180, 285, '10 seconds', 26) + big(180, 395, '60 seconds', 26) + big(400, 70, 'How sweet? 0 to 5', 30) + pencil(560, 520, -15)
save('setup.e2.3', b)
b = rect(250, 60, 300, 480, PAPER, 6) + ''.join(blk(300, 90 + k * 105, 90, 84, l, 50) for k, l in enumerate('AUGC')) + big(470, 330, '4', 90)
save('setup.a1.0', b)
b = ''
for r, f in enumerate('AUGC'):
    for c, s in enumerate('AUGC'): b += rect(150 + c * 130, 100 + r * 100, 116, 80, PAPER, 8) + blk(158 + c * 130, 112 + r * 100, 48, 56, f, 30) + blk(210 + c * 130, 112 + r * 100, 48, 56, s, 30)
b += big(400, 60, 'every group of two', 30) + big(400, 550, '4 × 4 = 16', 36)
save('setup.a1.1', b)
b = blk(348, 70, 50, 64, 'A', 34) + blk(402, 70, 50, 64, 'U', 34)
for k, l in enumerate('AUGC'):
    x = 40 + k * 190; b += thin(400, 140, x + 75, 330, INK, 4) + blk(x, 340, 48, 60, 'A', 30) + blk(x + 51, 340, 48, 60, 'U', 30) + blk(x + 102, 340, 48, 60, l, 30)
b += big(400, 480, 'one group of two gives 4 groups of three', 26) + big(400, 540, '16 × 4 = 64', 36)
save('setup.a1.2', b)
rna, dn = 'AUGGGCAAA', 'TACCCG...'
b = rect(60, 150, 680, 90, PAPER, 6) + rect(60, 300, 680, 90, PAPER, 6)
for k, l in enumerate(rna):
    x = 90 + k * 70; b += blk(x, 166, 56, 58, l, 32) + (blk(x, 316, 56, 58, dn[k], 32) if dn[k] != '.' else empty(x, 316, 56, 58))
b += big(400, 120, 'the messenger RNA', 28) + big(400, 440, 'the DNA strand this was built on', 28) + pencil(540, 372, -30) + big(400, 540, 'T under A, A under U, C under G, G under C', 24)
save('setup.a2.2', b)
slips = ('rice:|chromosomes', 'language', 'hydrangea|colour', 'height', 'handwriting', 'accent', 'turtle egg:|she or he', 'a song', 'leaf shape', 'queen or|worker bee', 'growth in|sun or shade', 'fingerprints')
b = ''
for k, s in enumerate(slips):
    x, y = 14 + (k % 4) * 195, 90 + (k // 4) * 160; parts = s.split('|')
    b += rect(x, y, 185, 120, PAPER, 4) + ''.join(big(x + 92, y + (70 if len(parts) == 1 else 52 + j * 34), p, 23) for j, p in enumerate(parts))
b += big(400, 55, 'twelve slips', 30)
save('setup.a3.0', b)
b = ''
for x, t in ((30, ('Mostly', 'DNA')), (285, ('Surroundings', 'and learning')), (540, ('Both', ''))):
    b += rect(x, 70, 230, 400, PAPER, 6) + big(x + 115, 115, t[0], 26) + big(x + 115, 147, t[1], 26) + big(x + 115, 300, 'how many', 24, '#8a8fa0') + big(x + 115, 332, 'slips?', 24, '#8a8fa0')
b += rect(330, 500, 140, 70, '#fbe2a0', 3) + big(400, 548, '?', 40, RED) + big(610, 545, 'the hardest one', 24)
save('setup.a3.2', b)
def torch(x, y): return rect(x, y - 22, 110, 44, '#3f5fa8', 10) + poly([(x + 110, y - 22), (x + 150, y - 42), (x + 150, y + 42), (x + 110, y + 22)], GREY)
def beam(x, y, x2, h): return f'<polygon points="{x},{y - 30} {x2},{y - h} {x2},{y + h} {x},{y + 30}" fill="#ffe9a0" opacity=".8"/>'
b = ''
for y, name in ((160, 'pencil'), (440, 'ring')):
    b += beam(200, y, 640, 110) + torch(50, y) + rect(640, y - 110, 130, 220, '#efe6d2', 4)
    if name == 'pencil': b += rect(395, y - 80, 16, 160, '#f2a516', 3) + f'<rect x="692" y="{y - 90}" width="26" height="180" fill="#6b7080"/>'
    else: b += f'<ellipse cx="403" cy="{y}" rx="16" ry="62" fill="none" stroke="#c98a3a" stroke-width="9"/><ellipse cx="705" cy="{y}" rx="24" ry="76" fill="none" stroke="#6b7080" stroke-width="14"/>'
    b += big(403, y + 118, name, 26) + big(540, y + 138, 'shadow', 24) + ptr(590, y + 128, 690, y + 60)
b += big(105, 90, 'torch', 26)
save('setup.a4.1', b)
b = beam(200, 190, 640, 110) + torch(50, 190) + rect(640, 50, 60, 280, '#efe6d2', 4) + big(670, 370, 'wall', 24) + circ(410, 190, 22, '#c98a3a') + big(410, 110, 'the shape', 24) + rect(300, 300, 220, 22, '#c9a06a', 4) + big(230, 330, 'card', 24, a='end')
b += el(410, 470, 46, 24, PAPER) + circ(410, 470, 13, INK) + big(410, 540, 'the one who guesses', 24) + dashed([(410, 446), (410, 324)]) + dashed([(450, 458), (655, 250)]) + big(600, 470, 'sees the shadow,', 24) + big(600, 502, 'not the shape', 24) + big(140, 50, 'seen from above', 26)
save('setup.a4.2', b)
def jar(x, y, w=150, h=210): return f'<rect x="{x - w / 2 + 3}" y="{y + 60}" width="{w - 6}" height="{h - 50}" fill="#bfe0f2"/>' + path(f'M{x - w / 2},{y} L{x - w / 2},{y + h} Q{x - w / 2},{y + h + 16} {x - w / 2 + 16},{y + h + 16} L{x + w / 2 - 16},{y + h + 16} Q{x + w / 2},{y + h + 16} {x + w / 2},{y + h} L{x + w / 2},{y}')
def leaf(x, y, rot, f='#5fae4a'): return f'<g transform="translate({x} {y}) rotate({rot})"><path class="o" d="M0,0 Q40,-36 90,0 Q40,36 0,0Z" fill="{f}"/></g>'
def cutting(x, y, roots=0, f='#5fae4a', top=230):
    b = thin(x, y, x, y - top, '#3f8a3a', 9) + leaf(x, y - top + 10, -30, f) + leaf(x, y - top + 60, 210, f) + leaf(x, y - top + 100, -20, f)
    for k in range(roots):
        s = (1 if k % 2 else -1) * (26 + k * 10); pts = [(x, y - 8 - k * 7), (x + s * .5, y + 18 + k * 4), (x + s, y + 46 + k * 8)]
        b += wl(pts, INK, 9) + wl(pts, PAPER, 5)
    return b
b = jar(400, 250, 200, 260) + cutting(400, 410, 4, top=330) + ptr(600, 470, 440, 450) + big(690, 450, 'small', 26) + big(690, 484, 'white roots', 26) + big(150, 350, 'water', 26) + ptr(200, 345, 320, 360)
save('setup.p1.2', b)
b = cutting(300, 330, 5, top=250) + rect(390, 322, 56, 230, '#f6d57a', 3) + ''.join(thin(390, 322 + k * 23, 414 - (8 if k % 2 else 0), 322 + k * 23, INK, 3) for k in range(1, 10)) + big(610, 400, 'measure the', 26) + big(610, 434, 'longest root', 26) + big(500, 540, 'ruler', 24) + ptr(465, 532, 448, 520)
save('setup.p1.3', b)
b = ''.join(f'<rect x="{x}" y="90" width="240" height="320" rx="8" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + big(x + 120, 260, 'draw your', 24, '#8a8fa0') + big(x + 120, 292, 'cutting here', 24, '#8a8fa0') for x in (80, 480)) + big(200, 50, 'bright window', 28) + big(600, 50, 'dim corner', 28) + thin(400, 40, 400, 570, GREY, 4)
for x in (50, 450):
    for k, t in enumerate(('roots:', 'new leaves:', 'colour:')): b += big(x, 460 + k * 44, t, 24, a='start') + thin(x + 155, 464 + k * 44, x + 300, 464 + k * 44, INK, 3)
save('setup.p1.4', b)
random.seed(5); s20 = ''.join(random.choice('ATGC') for _ in range(20))
def boxes(x, y, seq, bw=36, h=60): return ''.join(rect(x + k * bw, y, bw, h, COL[c], 0) for k, c in enumerate(seq))
b = boxes(40, 240, s20) + path('M10,150 L790,150 L790,390 L10,390Z M184,236 L184,304 L220,304 L220,236Z', '#c9a06a', extra='fill-rule="evenodd"') + big(400, 100, 'a card with a small window', 30) + ptr(300, 470, 204, 296) + big(400, 510, 'you see one box at a time', 26)
save('setup.ch1.2', b)
p = ''.join(PAIR[c] for c in s20); p2 = p[:13] + ('A' if p[13] != 'A' else 'G') + p[14:]
b = boxes(40, 150, p) + boxes(40, 330, p2) + ring(40 + 13 * 36 + 18, 270, 40, 150) + big(150, 120, 'copy 1', 28) + big(150, 440, 'copy 2', 28) + big(400, 530, 'where two copies differ, one is wrong', 26)
save('setup.ch1.3', b)
b = ''
for r in range(4):
    for c in range(6): b += rect(40 + c * 88, 60 + r * 100, 74, 86, '#8fb4e0', 8)
for k, t in enumerate(('A – T', 'T – A', 'G – C', 'C – G')): b += rect(600, 60 + k * 100, 170, 86, PAPER, 8) + big(685, 114 + k * 100, t, 30)
b += big(305, 510, '24 strand cards, face down', 26) + big(685, 510, 'reminders', 24)
save('setup.g1.0', b)
b = ''
for y, s in ((90, 'ATGC'), (360, 'TACG')): b += rect(140, y, 520, 150, PAPER, 10) + ''.join(blk(180 + k * 118, y + 35, 86, 80, l, 44) for k, l in enumerate(s))
for k in range(4): b += thin(223 + k * 118, 246, 223 + k * 118, 354, GREEN, 8)
b += tick(725, 300, 1.4) + big(400, 560, 'every base has its partner: a pair', 26)
save('setup.g1.1', b)
b = rect(90, 90, 620, 380, PAPER, 12) + big(130, 215, 'Strand:', 30, a='start') + big(130, 365, 'Copy:', 30, a='start') + ''.join(blk(300 + k * 96, 160, 76, 80, l, 44) for k, l in enumerate('GATC')) + ''.join(blk(300 + k * 96, 310, 76, 80, l, 44) for k, l in enumerate('CTAC')) + ring(626, 350, 58) + big(400, 540, 'C pairs with G, so this one is wrong', 26)
save('setup.g1.2', b)
s, xs = strip(52, 50, 'AUG GGC AAA CCC GAA UGG UAA'.split())
b = s + rect(150, 150, 500, 420, PAPER, 6)
for k, (c, n) in enumerate(zip('AUG GGC AAA CCC GAA UGG UAA'.split(), ('methionine', 'glycine', 'lysine', 'proline', 'glutamic acid', 'tryptophan', 'stop'))):
    y = 166 + k * 57; b += ''.join(blk(180 + j * 36, y, 34, 44, l, 24) for j, l in enumerate(c)) + big(330, y + 31, n, 26, RED if n == 'stop' else INK, 'start') + (bead(600, y + 22, k, 18) if n != 'stop' else '')
save('setup.a2.1', b)

# ---------- card 27: a virus and a cell
def virus(x, y, r=26, f='#7ab648'):
    return ''.join(thin(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)), x + (r + 13) * math.cos(math.radians(a)), y + (r + 13) * math.sin(math.radians(a)), INK, 5) for a in range(0, 360, 40)) + circ(x, y, r, f)
b = path('M-20,330 Q400,250 820,330 L820,620 L-20,620Z', '#fde3c4') + virus(400, 120, 34) + ar(400, 180, 400, 268) + big(470, 112, 'one virus lands', 26, a='start') + big(470, 146, 'on a cell', 26, a='start')
b += ''.join(virus(x, y, 22) for x, y in ((150, 420), (270, 480), (400, 400), (520, 490), (640, 420), (330, 380), (580, 370), (210, 350)))
b += big(400, 570, 'inside, the cell makes many new viruses', 26)
save('expl.27', b)

# ---------- word cards that show bases, in the same colours as the rest
save('term.5', hstr(150, 250, 'ATGCCA', 90, w=66, fs=40, hb=94, hs=70) + big(400, 470, 'one strand, with a base on every sugar', 28))
save('term.12', vlad(270, 250, 'A', 95, 96, 56, fs=52) + big(400, 130, 'one rung', 36) + big(400, 470, 'two bases that meet: a base pair', 30))
save('term.20', hstr(150, 250, 'AUGCCU', 90, '#8a5fb0', w=66, fs=40, hb=94, hs=70) + big(400, 470, 'RNA: one strand, with U in place of T', 28))
s, xs = strip(130, 230, ['AUG', 'GGC', 'AAA'], 56, 24, 40)
save('term.23', s + big(400, 150, 'messenger RNA', 30) + big(400, 470, 'each group of three is one codon', 30))
save('term.39', row(76, 250, 'ATGCAGTCA') + big(400, 170, 'the order of bases, read out', 30) + ar(90, 400, 710, 400) + big(400, 470, 'A, T, G, C, A, G, T, C, A', 34))
save('term.30', thin(0, 520, 800, 520, INK, 6) + cutting(260, 520, 0, '#5fae4a', 330) + cutting(560, 520, 0, '#b9d98a', 330) + big(260, 570, 'dark green leaves', 26) + big(560, 570, 'pale green leaves', 26) + big(400, 70, 'leaf colour is a trait', 32))

# ---------- pictures redrawn after the check
b = rect(50, 250, 700, 100, '#6fb7b0', 6) + f'<rect x="745" y="252" width="3" height="96" fill="{RED}"/>' + big(400, 110, 'The DNA of any two people, lined up', 30) + big(380, 430, 'the same in both:', 28) + big(380, 468, '996 to 999 bases in every 1,000', 28) + ptr(690, 190, 746, 246) + big(600, 170, 'different: the thin red line', 24)
save('expl.16', b)
b = big(400, 60, 'Where does a gene begin and end?', 30) + rect(40, 280, 720, 40, NEW, 6) + rect(640, 280, 34, 40, RED, 0)
b += f'<path d="M110,262 v-22 h230 v22" fill="none" stroke="{INK}" stroke-width="5"/>' + big(225, 215, 'gene A', 26) + f'<path d="M290,338 v22 h210 v-22" fill="none" stroke="{INK}" stroke-width="5"/>' + big(395, 400, 'gene B starts inside gene A', 24)
b += f'<path d="M657,272 Q560,120 350,225" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 7"/>' + poly([(350, 225), (372, 208), (370, 232)], INK) + big(640, 130, 'a switch for gene A,', 24) + big(640, 162, 'far away', 24) + big(400, 520, 'is the switch part of the gene?', 26)
save('expl.20', b)
b = big(400, 55, 'CRISPR cuts DNA at a chosen place', 30) + el(400, 300, 190, 150, '#f7e2b8') + bar(40, 250, 760, 250, NEW, 14) + bar(40, 350, 760, 350, NEW, 14) + ''.join(thin(x, 262, x, 338, GREY, 5) for x in range(70, 760, 46) if not 280 < x < 520)
b += bar(290, 318, 510, 318, '#8a5fb0', 10) + ''.join(thin(x, 324, x, 340, '#8a5fb0', 6) for x in range(300, 510, 23)) + thin(420, 205, 420, 395, RED, 7).replace('/>', ' stroke-dasharray="14 10"/>')
b += big(400, 128, 'the protein that cuts', 24) + ptr(170, 480, 330, 322) + big(170, 510, 'guide RNA: pairs with', 24) + big(170, 542, 'the DNA at one place', 24) + ptr(620, 480, 424, 380) + big(620, 510, 'both strands', 24) + big(620, 542, 'are cut here', 24)
save('expl.29', b)
def coil(x, y0, y1, amp=34, turns=8, col='#c98a3a', w=7): return wl([(x + amp * math.sin(t / 12 * 2 * math.pi), y0 + (y1 - y0) * t / (12 * turns)) for t in range(12 * turns + 1)], col, w)
b = beam(200, 300, 620, 170) + torch(50, 300) + rect(620, 90, 150, 420, '#efe6d2', 4) + coil(400, 190, 410) + wl([(695 + 40 * (1 if k % 2 else -1), 150 + k * 20) for k in range(16)], '#6b7080', 10)
b += big(105, 250, 'torch', 26) + big(400, 470, 'coil, held upright,', 24) + big(400, 502, 'with gaps between the turns', 24) + big(680, 60, 'the shadow', 24)
save('setup.a4.0', b)
b = torch(40, 120) + big(115, 200, 'torch', 24) + coil(330, 60, 220) + big(330, 270, 'coil', 24) + pencil(480, 140, 0) + big(520, 200, 'pencil', 24) + f'<ellipse cx="690" cy="130" rx="62" ry="62" fill="none" stroke="#c98a3a" stroke-width="12"/>' + big(690, 240, 'bangle or ring', 24)
b += rect(250, 330, 230, 200, PAPER, 4) + ''.join(thin(270, 370 + k * 34, 460, 370 + k * 34, GREY, 3) for k in range(5)) + pencil(560, 470, -20, '#4aa3df') + big(365, 575, 'paper and a pencil', 24)
save('flow.a4', b)
def bowl(x, y): return el(x, y - 6, 112, 42, PAPER) + ''.join(el(x - 80 + (k * 37) % 160, y - 22 + (k * 13) % 26, 12, 6, '#fffdf4') for k in range(22)) + path(f'M{x - 120},{y} Q{x - 110},{y + 110} {x},{y + 110} Q{x + 110},{y + 110} {x + 120},{y}Z', '#e58fb1')
b = bowl(210, 250) + big(210, 410, 'plain cooked rice', 24) + el(470, 200, 34, 22, GREY) + thin(500, 215, 590, 290, GREY, 12) + big(520, 340, 'spoon', 24) + rect(640, 130, 100, 170, '#bfe0f2', 6) + big(690, 340, 'water', 24)
b += circ(250, 500, 56, PAPER) + thin(250, 500, 250, 462, INK, 5) + thin(250, 500, 278, 512, INK, 5) + big(390, 510, 'timer', 24) + rect(520, 420, 200, 150, PAPER, 4) + ''.join(thin(540, 455 + k * 30, 700, 455 + k * 30, GREY, 3) for k in range(4)) + pencil(610, 400, -10)
save('flow.e2', b)
b = rect(400, 0, 400, 600, '#d8d3c4', 0) + rect(60, 60, 280, 250, '#cfe9f7', 4) + thin(200, 60, 200, 310, INK, 4) + thin(60, 185, 340, 185, INK, 4) + jar(200, 330, 130, 170) + cutting(200, 470, 0, top=250) + jar(600, 330, 130, 170) + cutting(600, 470, 0, top=250)
b += big(200, 570, 'by a bright window', 26) + big(600, 570, 'in a dim corner', 26)
save('flow.p1', b)
cols = ('Jar', 'Day', 'Longest root', 'Leaves', 'Colour'); xs5 = (60, 260, 360, 520, 630, 740)
b = rect(60, 110, 680, 400, PAPER, 4) + ''.join(thin(x, 110, x, 510, INK, 3) for x in xs5[1:-1]) + ''.join(thin(60 if k in (1, 6) else 260, 160 + (k - 1) * 35, 740, 160 + (k - 1) * 35, INK, 3) for k in range(1, 11)) + ''.join(big((xs5[k] + xs5[k + 1]) / 2, 146, c, 22) for k, c in enumerate(cols))
for j, name in enumerate(('bright window', 'dim corner')):
    b += big(160, 255 + j * 175, name, 24) + ''.join(big(310, 186 + j * 175 + k * 35, d, 22) for k, d in enumerate(('1', '4', '8', '11', '14')))
b += big(400, 70, 'One table for the two jars', 28)
save('setup.p1.1', b)
random.seed(8); s40 = ''.join(random.choice('ATGC') for _ in range(40))
b = boxes(40, 200, s40, 18, 70) + rect(40, 200, 720, 70, 'none', 0) + big(400, 150, 'one strip of 40 boxes, colours all mixed up', 26) + ''.join(empty(40 + k * 18, 340, 18, 70) for k in range(40)) + boxes(40, 340, ''.join(PAIR[c] for c in s40[:9]), 18, 70) + pencil(230, 330, -40) + big(400, 470, 'the second strip: the partner colours,', 26) + big(400, 504, 'as fast as you can', 26)
save('setup.ch1.0', b)
b = hand0(120, 330) + rect(108, 350, 24, 24, 'none', 2) + dashed([(132, 350), (250, 240)]) + dashed([(132, 374), (250, 400)]) + circ(340, 320, 100, PAPER) + ''.join(cell(x, y, 26) for x, y in ((300, 280), (365, 270), (390, 330), (325, 345), (290, 380), (360, 390)))
b += dashed([(416, 300), (530, 230)]) + dashed([(416, 350), (530, 410)]) + circ(630, 320, 120, '#fde3c4') + circ(630, 320, 84, '#e9dbf5') + helix(630, 250, 390, 26, 70, 6, 6) + big(120, 520, 'skin', 24) + big(340, 470, 'cells dividing', 24) + big(630, 490, 'in each cell,', 24) + big(630, 522, 'a twisted ladder', 24) + big(400, 60, 'Inside the cells of a scrape', 30)
save('intro', b)
b = el(400, 300, 330, 220, '#fde3c4') + circ(400, 300, 70, '#c9a6e0') + big(400, 310, 'nucleus', 22) + ''.join(f'<g transform="translate({x} {y}) rotate({r})">' + el(0, 0, 58, 28, '#f2a516') + wl([(-40 + k * 10, 12 * math.sin(k * 1.6)) for k in range(9)], INK, 3) + '</g>' for x, y, r in ((200, 220, -20), (590, 210, 25), (220, 400, 15), (580, 400, -25), (400, 140, 0)))
b += big(400, 560, 'mitochondria release the energy in food', 26) + big(400, 45, 'Parts inside a cell', 28)
save('term.38', b)
b = el(230, 280, 130, 120, '#d9534f') + f'<ellipse cx="230" cy="280" rx="62" ry="54" fill="#e88a84"/>' + big(230, 470, 'round and soft', 28) + path('M500,170 Q670,200 700,410 Q620,290 500,270 Q470,220 500,170Z', '#d9534f') + big(600, 470, 'curved and stiff', 28) + big(400, 70, 'Two red blood cells', 30)
save('term.33', b)

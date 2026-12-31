"""Redrawn DNA and RNA L5 pictures, term cards 18 to 35 (proofreading ... amino acid): every idea drawn and named.
python3 app/build/drawings_py/dna_l5_d.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, '/home/user/DeepKids/app/build/drawings_py'):
    if os.path.exists(os.path.join(p, 'l45_h112.py')): sys.path.insert(0, p)
from insects_l3 import wrap, el, circ, dot, line, poly, text, arrow, curve, INK
from l45_h4 import rect, path, thin, dashed, T, title, sc, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN
from l45_h112 import DNA, PUR, DARK, LIGHT, BASE, PAIR, bead, helix, bracket

out = {}
def put(key, body): out[f'{DNA}__{key}'] = wrap(body)

PALE = '#c9c6dc'
PAIR_RNA = {'A': 'U', 'T': 'A', 'G': 'C', 'C': 'G'}
def lab(x, y, s, a='middle'): return T(x, y, s, 's', a)
def num(x, y, n): return circ(x, y, 17, '#fff') + T(x, y + 7, str(n))
def bond(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="4" stroke-dasharray="4 5" stroke-linecap="round"/>'
def ring(x, y, r, col=RED, dash=True): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="5"' + (' stroke-dasharray="8 6"' if dash else '') + '/>'
def ellipse_ring(x, y, rx, ry, col=RED): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="5" stroke-dasharray="8 6"/>'
def ahead(x1, y1, x2, y2, col=INK, w=5, h=13):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; hx, hy = x2 - ux * h * 1.4, y2 - uy * h * 1.4
    return thin(x1, y1, hx, hy, col, w) + poly([(x2, y2), (hx - uy * h, hy + ux * h), (hx + uy * h, hy - ux * h)], col)
def fade(b, o=.3): return f'<g opacity="{o}">{b}</g>'
def blob(cx, cy, rx, ry, col=ORG): return el(cx, cy, rx, ry, col)
def scissors(x, y, s=1):
    b = thin(-26, 14, 36, -14, INK, 5) + thin(-26, -14, 36, 14, INK, 5) + circ(-34, 20, 9, '#fff') + circ(-34, -20, 9, '#fff')
    return sc(b, x, y, s)
def strand_h(x0, x1, y, regions):
    """a sideways ladder: regions = [(from, to, colour or None for the four letter colours)]"""
    b = thin(x0, y - 18, x1, y - 18, DARK, 10) + thin(x0, y + 18, x1, y + 18, DARK, 10)
    i = 0
    for r0, r1, col in regions:
        x = r0 + 10
        while x <= r1 - 6:
            k = 'ATGC'[i % 4]; i += 1
            b += thin(x, y - 14, x, y, col or BASE[k], 9) + thin(x, y, x, y + 14, col or BASE[PAIR[k]], 9)
            x += 18
    return b
def hexagon(cx, cy, r, f):
    return poly([(cx + r * math.cos(math.radians(30 + 60 * k)), cy + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)], f)
def xchrom(cx, cy, s=1, caps=False):
    b = ''
    for col, wd in ((INK, 60), ('#c9a8e8', 48)):
        for sx in (1, -1): b += f'<line x1="{cx - 75 * s}" y1="{cy - 120 * s * sx}" x2="{cx + 75 * s}" y2="{cy + 120 * s * sx}" stroke="{col}" stroke-width="{wd * s}" stroke-linecap="round"/>'
    if caps: b += ''.join(circ(cx + sx * 75 * s, cy + sy * 120 * s, 22 * s, YEL) for sx in (1, -1) for sy in (1, -1))
    return b
def chain_beads(pts, r=15, cols=None):
    cols = cols or (RED, BLUE, GREEN, YEL, PUR, ORG)
    return line(pts, 5, 'stroke="#4a4560"') + ''.join(circ(x, y, r, cols[i % len(cols)]) for i, (x, y) in enumerate(pts))

# 18 Proofreading
b = title('Proofreading: check each new letter')
TEM, NEW = 'CTAG', 'GATC'
for p, (c, h1, h2, cap1, cap2) in enumerate(((130, 'Wrong letter', 'goes in', 'C cannot join A', ''), (400, 'Polymerase cuts', 'it out', 'Wrong letter is lifted out', ''), (665, 'Right letter', 'goes in', 'T joins A', ''))):
    xs = [c - 78 + 52 * i for i in range(4)]
    b += num(c, 98, p + 1) + T(c, 140, h1) + T(c, 166, h2) + blob(c + 18, 372, 105, 104)
    b += T(c + 18, 466, 'Polymerase')
    for i, x in enumerate(xs): b += bead(x, 415, TEM[i], 18)
    n = 3 if p == 0 else 2 if p == 1 else 3
    for i in range(n if p != 1 else 2):
        ch = NEW[i] if not (p == 0 and i == 2) else 'C'
        b += bead(xs[i], 325, ch, 18) + bond(xs[i], 345, xs[i], 395)
    if p == 0:
        b += ring(xs[2], 325, 26) + T(xs[2] + 22, 372, '✕').replace('class="s"', 'class="s" style="fill:#e03b3b;font-size:34px"')
    if p == 1:
        b += ring(xs[2], 325, 22, RED) + bead(xs[2], 222, 'C', 18) + ring(xs[2], 222, 26) + arrow(xs[2], 300, xs[2], 254) + scissors(xs[2] + 54, 252, .8)
    if p == 2:
        b += bead(xs[2], 325, 'T', 18) + bond(xs[2], 345, xs[2], 395) + ring(xs[3], 325, 20, INK)
    b += T(c, 530, cap1)
put('term.18', b + T(400, 574, 'Slips fall from 1 in a lakh to 1 in a crore'))

# 19 Mutation
b = title('A mutation: one letter has changed')
for y0, nm, seq, bot in ((150, 'Before', 'ATGCCA', 'TACGGT'), (380, 'After', 'ATGACA', 'TACTGT')):
    b += lab(130, y0 + 50, nm).replace('class="s"', 'class="s" style="font-size:24px;font-weight:700"')
    for i, (u, v) in enumerate(zip(seq, bot)):
        x = 270 + i * 70; b += bead(x, y0, u, 20) + bond(x, y0 + 22, x, y0 + 78) + bead(x, y0 + 100, v, 20)
b += ellipse_ring(480, 150 + 50, 34, 78) + ellipse_ring(480, 380 + 50, 34, 78)
b += arrow(400, 292, 400, 338) + lab(430, 322, 'a copying slip stays', 'start') + T(410, 546, 'A change in the order of letters is a mutation') + lab(410, 578, 'Red ring: the letter that changed').replace('class="s"', 'class="s" style="fill:#c0392b"')
put('term.19', b + lab(400, 108, 'Each pair of letters is one rung of the ladder'))

# 20 Chromosome
b = title('A chromosome is DNA wound up small')
b += xchrom(105, 290, .6) + lab(105, 460, 'Chromosome') + lab(105, 488, 'A human cell has 46')
b += arrow(178, 290, 252, 290) + lab(214, 262, 'zoom in')
b += circ(360, 290, 100, '#fffdf5').replace('class="o"', 'class="o" stroke-dasharray="10 8"')
for (x, y) in ((310, 245), (360, 245), (410, 245), (310, 335), (360, 335), (410, 335), (335, 290), (385, 290)):
    b += circ(x, y, 22, '#a77bd6')
for yy in (245, 290, 335):
    xs = (310, 360, 410) if yy != 290 else (335, 385)
    for x in xs: b += path(f'M{x - 26},{yy - 8} Q{x},{yy + 20} {x + 26},{yy - 8}', 'none', 7, '#1f2440') + path(f'M{x - 26},{yy + 8} Q{x},{yy - 20} {x + 26},{yy + 8}', 'none', 7, '#1f2440')
b += lab(360, 440, 'DNA (dark thread)') + lab(360, 468, 'wound round') + lab(360, 496, 'purple proteins')
b += arrow(470, 290, 575, 290) + lab(522, 262, 'unwind')
b += helix(680, 130, 470, 50, 3, 12) + lab(680, 520, 'One very long') + lab(680, 548, 'DNA molecule')
put('term.20', b)

# 21 Telomere
b = title('A telomere is a cap on each tip')
b += xchrom(160, 270, .7, True) + lab(160, 440, 'Chromosome')
b += T(180, 118, 'Telomere: a cap') + T(180, 144, 'on each tip') + thin(112, 134, 106, 172, INK, 3)
b += lab(375, 280, 'is like') + thin(480, 270, 690, 270, '#e8c77a', 22) + thin(480, 270, 690, 270, '#c9a64d', 5) + rect(690, 256, 56, 28, '#4a4560', 8) + lab(590, 240, 'Shoelace') + lab(718, 318, 'Plastic tip') + thin(718, 290, 718, 302, INK, 3) + lab(590, 440, 'The tip protects the end')
for i, ch in enumerate('TTAGGG' * 3): b += bead(112 + i * 36 + 0, 515, ch, 15)
for g in range(3): b += bracket(112 + g * 216 - 16, 112 + g * 216 + 5 * 36 + 16, 535, (BLUE, RED, GREEN)[g]) + lab(112 + g * 216 + 90, 585, 'repeat')
b += lab(400, 478, 'The cap is the letters TTAGGG, repeated')
put('term.21', b)

# 22 Telomerase
b = title('Telomerase makes a telomere longer')
def strand_row(y, n_beads, label=False):
    s = rect(44, y - 28, 52, 56, DARK, 10) + (lab(10, y + 58, 'Chromosome', 'start') if label else '')
    for i in range(n_beads): s += bead(140 + 34 * i, y, 'TTAGGG'[i % 6], 15)
    return s
rows = (150, 325, 500)
caps = ('1  Telomere is short', '2  Telomerase adds letters', '3  Telomere is longer')
for y, c in zip(rows, caps): b += lab(140, y - 50, c, 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"')
b += blob(570, rows[0] + 15, 95, 58) + strand_row(rows[0], 6, True) + T(570, rows[0] + 22, 'Telomerase') + arrow(465, rows[0], 350, rows[0])
b += blob(480, rows[1] + 40, 105, 62) + strand_row(rows[1], 9) + ring(140 + 34 * 9, rows[1], 20, INK)
b += ''.join(ring(140 + 34 * k, rows[1], 20, GREEN, False) for k in (6, 7, 8))
b += T(480, rows[1] + 40, 'Telomerase') + lab(140, rows[1] + 56, 'New letters: green', 'start')
for i, ch in enumerate('CCCUAA'): b += bead(420 + i * 30, rows[1] + 84, ch, 13)
b += lab(620, rows[1] + 88, 'RNA pattern', 'start') + thin(610, rows[1] + 84, 598, rows[1] + 84, INK, 3)
b += strand_row(rows[2], 12) + bracket(140 + 34 * 6 - 16, 140 + 34 * 11 + 16, rows[2] + 24, GREEN) + lab(140 + 34 * 8.5, rows[2] + 74, 'New repeat added')
put('term.22', b)

# 23 PCR
def mini_ladder(cx, y, k):
    ch = 'ATGC'[k % 4]
    return thin(cx - 20, y, cx + 20, y, BASE[ch], 8) + thin(cx - 20, y, cx, y, BASE[ch], 8) + thin(cx, y, cx + 20, y, BASE[PAIR[ch]], 8) + thin(cx - 22, y - 9, cx + 22, y - 9, DARK, 5) + thin(cx - 22, y + 9, cx + 22, y + 9, DARK, 5)
b = title('PCR: every round doubles the copies')
for i, (n, nm) in enumerate(((1, 'Start'), (2, 'Round 1'), (4, 'Round 2'), (8, 'Round 3'))):
    cx = 100 + i * 200
    b += f'<path class="o" d="M{cx - 40},120 V{440 - 0} a40,40 0 0 0 80,0 V120" fill="#eef7fb"/>'
    for j in range(n): b += mini_ladder(cx, 455 - j * 34, j)
    b += lab(cx, 530, nm) + T(cx, 566, f'{n} piece' + ('s' if n > 1 else ' of DNA'), 't').replace('class="t"', 'class="t" style="font-size:24px"')
    if i < 3: b += arrow(cx + 56, 280, cx + 144, 280) + lab(cx + 100, 250, '×2') + lab(cx + 100, 318, 'heat,').replace('<text', '<text') + lab(cx + 100, 342, 'then cool')
put('term.23', b)

# 24 Gene
b = title('A gene is one short stretch of DNA')
b += strand_h(20, 780, 175, [(20, 290, PALE), (290, 520, None), (520, 780, PALE)]) + lab(150, 128, 'the rest of the DNA') + lab(650, 128, 'the rest of the DNA')
b += bracket(296, 514, 222, GREEN) + T(405, 280, 'One gene', 't')
b += arrow(430, 300, 530, 388) + lab(420, 346, 'tells how to make', 'end')
b += chain_beads([(480 + 16 * i, 440 + 22 * math.sin(i * .9)) for i in range(11)], 11)
b += lab(560, 520, 'One protein or') + lab(560, 546, 'one working RNA')
b += rect(40, 395, 110, 80, '#fffdf5', 6) + rect(150, 395, 110, 80, '#f6efd9', 6)
for y in (420, 443, 462): b += thin(54, y, 136, y, GREY, 4) + thin(164, y, 246, y, GREY, 4)
b += thin(164, 420, 246, 420, GREEN, 8) + lab(150, 508, 'Like one recipe in') + lab(150, 534, 'a long cookbook')
put('term.24', b)

# 25 Transcription
b = title('Transcription: DNA is copied into RNA')
b += path('M240,315 Q250,235 300,235 H540 Q590,235 600,315', 'none', 9, '#b9b5d0') + path('M200,345 Q215,420 270,420 H550 Q605,420 620,345', 'none', 9, DARK)
for x in range(60, 200, 22): b += thin(x, 322, x, 338, BASE['ATGC'[(x // 22) % 4]], 8)
for x in range(640, 760, 22): b += thin(x, 322, x, 338, BASE['ATGC'[(x // 22) % 4]], 8)
b += thin(40, 315, 215, 315, DARK, 9) + thin(40, 345, 200, 345, DARK, 9) + thin(615, 315, 760, 315, DARK, 9) + thin(620, 345, 760, 345, DARK, 9)
b += line([(300, 362), (272, 318), (262, 268), (250, 215), (215, 172), (150, 150)], 8, 'stroke="#a77bd6"') + bead(262, 290, 'G', 16) + bead(250, 232, 'C', 16)
b += blob(470, 365, 128, 88) + T(470, 307, 'RNA polymerase')
for i, ch in enumerate('TACG'): b += bead(300 + 60 * i, 420, ch, 16) + bond(300 + 60 * i, 380, 300 + 60 * i, 402) + bead(300 + 60 * i, 362, PAIR_RNA[ch], 16)
b += arrow(330, 175, 520, 175) + lab(425, 150, 'Polymerase moves this way') + lab(480, 218, 'Other DNA strand', 'middle')
b += lab(140, 118, 'New RNA strand') + lab(420, 472, 'Template strand (the one read)')
b += lab(95, 440, 'DNA zips') + lab(95, 466, 'shut again') + lab(700, 262, 'DNA still') + lab(700, 288, 'closed')
for cx, l1, l2, n in ((50, 'Opens a small', 'bubble', 1), (300, 'Letters match:', 'A–U and G–C', 2), (560, 'RNA strand', 'peels away', 3)):
    b += num(cx + 17, 535, n) + lab(cx + 45, 530, l1, 'start') + lab(cx + 45, 556, l2, 'start')
put('term.25', b)

# 26 RNA polymerase
b = title('RNA polymerase adds one letter at a time')
T26, R26 = 'TACGGA', 'AUGCCU'
for k, (n, r0) in enumerate(((2, 150), (3, 300), (4, 450))):
    sx = lambda i: 170 + 70 * i
    b += num(50, r0 + 30, k + 1) + blob(sx(n - 1), r0 + 30, 58, 62)
    for i in range(6): b += bead(sx(i), r0 + 60, T26[i], 16)
    for i in range(n): b += bead(sx(i), r0, R26[i], 16) + bond(sx(i), r0 + 18, sx(i), r0 + 42)
    b += ring(sx(n), r0, 20, INK) + bead(sx(n) + 80, r0, R26[n], 16) + ahead(sx(n) + 60, r0, sx(n) + 28, r0, INK, 4, 10)
    b += T(sx(n - 1), r0 - 42, 'RNA polymerase' if k == 0 else 'Polymerase')
b += lab(425, 157, 'Next letter arrives', 'start')
b += lab(500, 307, 'New RNA strand', 'start') + lab(570, 517, 'Template strand', 'start')
put('term.26', b + T(400, 584, 'No primer needed: the polymerase starts alone'))

# 27 Promoter
b = title('A promoter is where RNA polymerase starts')
b += strand_h(30, 770, 300, [(30, 200, PALE), (200, 330, '#f6b73c'), (330, 640, None), (640, 770, PALE)])
b += thin(208, 190, 208, 270, DARK, 6) + poly([(208, 190), (262, 204), (208, 218)], '#fff')
b += blob(350, 150, 92, 44) + T(350, 157, 'RNA polymerase') + ahead(310, 196, 290, 270)
b += ahead(380, 252, 620, 252) + lab(500, 232, 'then it moves along the gene')
b += bracket(204, 326, 335, '#c98a10') + T(265, 385, 'Promoter', 't') + lab(265, 412, 'the start line')
b += bracket(336, 636, 335, GREEN) + T(486, 385, 'Gene', 't')
b += rect(60, 450, 680, 70, '#e8c89a', 8) + rect(396, 450, 12, 70, '#fff', 0) + circ(330, 468, 12, '#f3d3a4') + thin(330, 480, 330, 503, INK, 6) + thin(330, 490, 355, 480, INK, 5) + thin(330, 503, 318, 518, INK, 5)
b += lab(402, 548, 'Start line') + lab(402, 578, 'Like the start line of a race')
put('term.27', b)

# 28 Repressor
b = title('A repressor keeps a gene switched off')
b += num(50, 90, 1) + lab(80, 97, 'No lactose: the gate is shut', 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"')
b += strand_h(30, 770, 235, [(30, 150, PALE), (150, 270, '#f6b73c'), (270, 340, '#e87a9f'), (340, 770, PALE)])
b += blob(140, 150, 66, 36) + T(140, 157, 'Polymerase')
b += blob(310, 188, 62, 36, PUR) + T(310, 195, 'Repressor') + thin(214, 176, 238, 200, '#e03b3b', 9) + thin(238, 176, 214, 200, '#e03b3b', 9) + lab(300, 128, 'blocked').replace('class="s"', 'class="s" style="fill:#c0392b"')
b += lab(210, 292, 'Promoter') + lab(540, 292, 'Gene is off: no RNA')
b += thin(40, 318, 760, 318, GREY, 3)
b += num(50, 352, 2) + lab(80, 359, 'Lactose arrives: the gate opens', 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"')
b += strand_h(30, 770, 535, [(30, 150, PALE), (150, 270, '#f6b73c'), (270, 340, '#e87a9f'), (340, 770, None)])
b += blob(210, 435, 66, 36, PUR) + T(210, 442, 'Repressor') + sc(hexagon(0, 0, 16, '#f4a261') + hexagon(34, 0, 16, SKY) + thin(16, 0, 18, 0, INK, 4), 308, 435) + lab(325, 482, 'Lactose')
b += ahead(210, 505, 210, 480, INK, 5, 10) + lab(210, 397, 'Repressor leaves')
b += blob(470, 480, 70, 36) + T(470, 487, 'Polymerase') + line([(540, 476), (580, 450), (630, 470), (680, 438), (730, 458)], 8, 'stroke="#a77bd6"') + lab(640, 415, 'RNA is made')
b += lab(210, 585, 'Promoter') + lab(540, 585, 'Gene is on')
put('term.28', b)

# 29 Lactose
b = title('Lactose: the sugar in milk')
b += path('M70,170 L190,170 L176,420 L84,420 Z', STEEL) + path('M72,196 L188,196 L180,266 L80,266 Z', '#fffdf5') + el(130, 196, 59, 11, '#fffdf5') + lab(130, 470, 'Milk') + lab(130, 498, '(in a steel tumbler)')
b += dashed([(200, 220), (400, 210)]) + dashed([(200, 380), (400, 400)])
b += circ(560, 305, 160, '#fffdf5') + hexagon(490, 305, 50, '#f4a261') + hexagon(630, 305, 50, SKY) + circ(560, 305, 14, RED) + thin(536, 305, 546, 305, INK, 5) + thin(574, 305, 584, 305, INK, 5)
b += lab(490, 392, 'Galactose') + lab(490, 418, 'ring') + lab(630, 392, 'Glucose') + lab(630, 418, 'ring') + lab(560, 235, 'a link joins them') + thin(560, 245, 560, 285, INK, 3)
b += T(560, 500, 'Lactose: two rings joined', 't') + lab(560, 535, 'magnified, not to scale')
put('term.29', b)

# 30 Nucleus
b = title('The nucleus is where the DNA is kept')
b += el(400, 325, 330, 225, '#fbd5d5') + circ(400, 325, 120, '#efe6fa').replace('class="o"', 'class="o" stroke-width="7"')
for k, (cx, cy, rot) in enumerate(((350, 280, 30), (440, 290, -25), (360, 370, -20), (450, 375, 35))):
    b += sc(f'<g transform="rotate({rot})">' + xchrom(0, 0, .26) + '</g>', cx, cy)
b += lab(120, 120, 'Cell') + thin(130, 134, 160, 200, INK, 3)
b += lab(590, 112, 'Nucleus', 'start').replace('class="s"', 'class="s" style="font-size:26px;font-weight:700"') + lab(590, 140, '(keeps the DNA)', 'start') + thin(600, 152, 500, 240, INK, 3)
b += lab(620, 395, 'DNA, in', 'start') + lab(620, 421, 'chromosomes', 'start') + thin(612, 400, 475, 372, INK, 3)
b += lab(215, 450, 'Rest of the cell') + lab(215, 476, '(cytoplasm)')
b += lab(400, 578, 'Animals, plants and fungi all have one')
put('term.30', b)

# 31-33 Splicing
PIECES = (('AUGGCU', 'Exon', BLUE), ('GUAAGU', 'Intron', PALE), ('GAAUUC', 'Exon', GREEN), ('GUCCAG', 'Intron', PALE), ('AAAUAA', 'Exon', ORG))
def piece(x, y, w, i, letters=True, h=46):
    lt, kind, col = PIECES[i]
    return rect(x, y, w, h, col, 8) + (T(x + w / 2, y + 31, lt) if letters else '')
def row(y, keep=None, drop=None, gap=8):
    b = ''
    for i in range(5):
        if (keep is None or i in keep) and (drop is None or i not in drop): b += piece(59 + i * 138, y, 130, i)
    return b
b = title('Splicing: cut out introns, join exons')
b += lab(59, 92, '1  New RNA copy', 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"') + row(104)
for i, nm in enumerate(('Exon', 'Intron', 'Exon', 'Intron', 'Exon')): b += lab(124 + i * 138, 176, nm)
b += lab(59, 224, '2  Scissors cut the introns out', 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"')
for i in (0, 2, 4): b += piece(59 + i * 138, 238, 130, i)
for i in (1, 3): b += fade(piece(59 + i * 138, 294, 130, i)) + lab(124 + i * 138, 366, 'cut out') + scissors(124 + i * 138 - 6, 262, .9)
b += lab(59, 418, '3  Exons joined: the finished message', 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"')
for k, i in enumerate((0, 2, 4)): b += piece(205 + k * 130, 432, 130, i)
b += bracket(205, 595, 486, INK) + lab(400, 540, 'joined end to end = the message')
put('term.31', b)

b = title('An intron is cut out and not used')
b += lab(59, 92, 'New RNA copy', 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"')
for i in range(5):
    p = piece(59 + i * 138, 110, 130, i)
    b += fade(p, .28) if i % 2 == 0 else p
for i in (1, 3): b += ring(59 + i * 138 + 65, 133, 0).replace('r="0"', 'r="0"') + f'<rect x="{59 + i * 138 - 6}" y="104" width="142" height="58" rx="12" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="8 6"/>' + T(124 + i * 138, 200, 'Intron', 't')
b += ahead(124 + 138, 226, 124 + 138, 316) + ahead(124 + 414, 226, 124 + 414, 316) + scissors(190, 270, 1) + scissors(466, 270, 1)
for i in (1, 3): b += piece(59 + i * 138, 330, 130, i) + lab(124 + i * 138, 408, 'Cut out,') + lab(124 + i * 138, 434, 'not used')
b += T(400, 520, 'The finished message keeps only the exons', 's')
put('term.32', b)

b = title('An exon stays in the finished message')
b += lab(59, 92, 'New RNA copy', 'start').replace('class="s"', 'class="s" style="font-size:23px;font-weight:700"')
for i in range(5):
    p = piece(59 + i * 138, 110, 130, i)
    b += p if i % 2 == 0 else fade(p, .28)
for k, i in enumerate((0, 2, 4)): b += T(124 + i * 138, 188, f'Exon {k + 1}', 's')
b += ahead(400, 205, 400, 290) + lab(430, 252, 'cut, then join', 'start')
for k, i in enumerate((0, 2, 4)): b += piece(205 + k * 130, 320, 130, i)
b += bracket(205, 595, 374, INK) + lab(400, 422, 'Exons joined = the finished message') + lab(400, 500, 'Exons are kept; introns are cut out')
put('term.33', b)

# 34 Protein
b = title('A protein is a chain folded into one shape')
b += num(40, 100, 1) + lab(70, 107, 'A long chain of amino acids', 'start') + chain_beads([(90 + 36 * i, 150) for i in range(19)], 14)
b += num(40, 215, 2) + lab(70, 222, 'The chain begins to fold', 'start') + chain_beads([(150 + 26 * i, 275 + 24 * math.sin(i * .9)) for i in range(20)], 13)
b += num(40, 340, 3) + lab(70, 347, 'It folds into one exact shape', 'start')
raw = [(400 + 100 * math.sin(3 * t + .4), 465 + 80 * math.sin(4 * t)) for t in (i * .004 for i in range(1570))]
pts = [raw[0]]
for p in raw:
    if math.dist(p, pts[-1]) >= 27: pts.append(p)
b += circ(400, 465, 118, '#f1ead2').replace('class="o"', 'class="o" stroke-dasharray="10 8"') + chain_beads(pts, 11)
b += T(620, 450, 'A protein:', 's') + lab(620, 476, 'it can now work') + lab(620, 502, 'in the cell')
b += lab(30, 440, 'Each bead is', 'start') + lab(30, 466, 'one amino acid', 'start') + ahead(190, 478, 285, 462, INK, 4, 10)
put('term.34', b)

# 35 Amino acid
b = title('Amino acids are the pieces of proteins')
b += lab(400, 95, '20 kinds of amino acid, each a different colour')
for i in range(20): b += circ(116 + (i % 10) * 62, 140 + (i // 10) * 50, 21, f'hsl({i * 18},72%,58%)')
b += arrow(400, 230, 400, 290) + lab(430, 266, 'joined one after another', 'start')
b += chain_beads([(110 + 40 * i, 335 + 18 * math.sin(i * .8)) for i in range(17)], 17, tuple(f'hsl({(i * 126) % 360},72%,58%)' for i in range(17)))
b += lab(400, 392, 'A chain of amino acids = a protein')
b += lab(400, 438, 'Our food gives us amino acids')
b += path('M90,500 A45,45 0 0 0 180,500 Z', '#e8b923') + thin(85, 500, 185, 500, INK, 5) + lab(135, 570, 'Dal')
b += path('M330,462 L400,462 L392,530 L338,530 Z', '#fffdf5') + path('M333,490 L397,490 L392,530 L338,530 Z', '#fff') + lab(365, 570, 'Milk')
b += el(570, 500, 30, 40, '#fff') + circ(570, 506, 14, '#f6b73c') + lab(570, 570, 'Egg')
put('term.35', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

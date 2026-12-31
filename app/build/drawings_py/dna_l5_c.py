"""Redrawn pictures for sci.genetics.dna-and-rna.L5, helper c: expl.16-20 and term.0-17.
python3 app/build/drawings_py/dna_l5_c.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
if not os.path.exists(os.path.join(HERE, 'l45_h112.py')): sys.path.insert(0, '/home/user/DeepKids/app/build/drawings_py')
from l45_h112 import *  # helpers, colours, BASE, PAIR, DNA, helix, bead, thread_beads ...
from insects_l3 import wrap, el, circ, dot, line, poly, text, arrow, curve, INK

out2 = {}
def P(key, body): out2[f'{DNA}__{key}'] = wrap(body)
def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#6b6b78" stroke-width="3" stroke-linecap="round"/>'
def num(x, y, n): return circ(x, y, 17, '#fff') + T(x, y + 7, str(n))
def dline(x1, y1, x2, y2, col=DARK, w=4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="3 7" stroke-linecap="round"/>'
def blob(cx, cy, rx, ry, col, name, dy=7): return el(cx, cy, rx, ry, col) + T(cx, cy + dy, name)
def row(x0, y, s, dx, r=20, bb=DARK, bw=9, cols=True):
    b = thin(x0 - dx * .5, y, x0 + dx * (len(s) - 1) + dx * .5, y, bb, bw)
    return b + ''.join(circ(x0 + i * dx, y, r, BASE[c]) + T(x0 + i * dx, y + 7, c) for i, c in enumerate(s))
def swatch(x, y, col, s, a='start'): return rect(x, y - 16, 28, 22, col, 5) + T(x + 38, y + 3, s, 's', a)
ENZ = '#e9a0b8'; PRIM = '#8a5bc2'; NEWC = '#9fd0ee'

def enzyme_shape(cx, cy, s=1, col=ENZ):
    return f'<g transform="translate({cx} {cy}) scale({s})"><path class="o" d="M-70,30 Q-80,-60 0,-65 Q80,-60 70,30 Q60,45 30,35 Q0,-10 -30,35 Q-60,45 -70,30Z" fill="{col}"/></g>'

# ---------- term.0 DNA
b = title('DNA: a twisted ladder') + helix(190, 100, 560)
b += lead(352, 150, 255, 157) + T(360, 148, 'Side rail (a strand)', 's', 'start')
b += lead(352, 238, 205, 231) + T(360, 246, 'Rung: two letters joined', 's', 'start')
b += lead(352, 330, 200, 330) + T(360, 338, 'It twists like a spiral', 's', 'start')
b += T(360, 440, 'Four kinds of letter:', 's', 'start')
for i, c in enumerate('ATGC'): b += bead(380 + i * 70, 490, c, 24)
b += T(360, 550, 'Found in every cell', 's', 'start')
P('term.0', b)

# ---------- term.1 RNA
b = title('RNA: one strand, with U') + T(60, 120, 'DNA: two strands, letters A T G C', 's', 'start')
b += row(110, 200, 'ATGCTAG', 90, 24) + row(110, 300, 'TACGATC', 90, 24)
for i in range(7): b += dline(110 + i * 90, 226, 110 + i * 90, 274, GREY, 4)
b += T(60, 395, 'RNA: one strand, letters A U G C', 's', 'start')
b += row(110, 470, 'AUGCUAG', 90, 24, PRIM)
b += T(400, 560, 'RNA has U where DNA has T', 't')
P('term.1', b)

# ---------- term.2 Base
b = title('Base = one letter of DNA')
for i, (k, nm) in enumerate((('A', 'Adenine'), ('T', 'Thymine'), ('G', 'Guanine'), ('C', 'Cytosine'))):
    x = 130 + i * 180; b += rect(x - 60, 100, 120, 140, BASE[k], 22) + T(x, 190, k, 't') + T(x, 275, nm)
b += T(400, 345, 'Letters pair up, joined in the middle:', 's')
for cx, a_, z in ((230, 'A', 'T'), (570, 'G', 'C')):
    b += circ(cx - 70, 430, 30, BASE[a_]) + T(cx - 70, 438, a_) + circ(cx + 70, 430, 30, BASE[z]) + T(cx + 70, 438, z)
    b += dline(cx - 38, 430, cx + 38, 430, DARK, 6) + T(cx, 510, f'{a_} joins {z}')
b += T(400, 570, 'One rung of the ladder = one pair', 's')
P('term.2', b)

# ---------- term.3 Strand
b = title('A strand: one rail of the ladder')
xs = [110 + i * 98 for i in range(7)]
b += thin(60, 230, 740, 230, DARK, 16)
for i, x in enumerate(xs):
    k = 'ATGCCAT'[i]
    b += circ(x, 230, 16, '#c9a8e8') + thin(x, 246, x, 296, BASE[k], 10) + bead(x, 320, k, 24)
b += T(260, 160, 'Rail (backbone)', 't') + lead(300, 172, 330, 214)
b += T(640, 160, 'Link: sugar + phosphate', 's') + lead(640, 172, 692, 212)
b += T(400, 385, 'Base (a letter) hangs from each link', 's')
b += bracket(110, 690, 420, DARK) + T(400, 480, 'One strand', 't') + T(400, 540, 'Two strands together make the DNA ladder', 's')
P('term.3', b)

# ---------- term.4 Double helix
def twist(cx, y0, y1, amp, turns, cols=(ORG, BLUE), rungs=0):
    n = 80; a = lambda t, s: (cx + s * amp * math.sin(2 * math.pi * turns * t), y0 + (y1 - y0) * t)
    b = ''
    if rungs:
        for i in range(rungs + 1):
            t = i / rungs; x1, y = a(t, 1); x2, _ = a(t, -1); b += thin(x1, y, x2, y, GREY, 5)
    for s, c in ((1, cols[0]), (-1, cols[1])): b += line([a(i / n, s) for i in range(n + 1)], 10, f'stroke="{c}"')
    return b
b = title('Double helix: two strands, twisted')
b += twist(190, 110, 450, 55, 2.5) + T(190, 500, 'Twisted rope') + T(190, 535, 'two cords wound together', 's')
b += T(400, 300, '=', 't') + twist(610, 110, 450, 55, 2.5, rungs=17) + T(610, 500, 'DNA double helix') + T(610, 535, 'two strands wound together', 's')
b += T(400, 580, 'Double = two strands. Helix = a spiral.', 's')
P('term.4', b)

# ---------- term.5 Semi-conservative copying
def lad(x, y0, y1, w, order, left=DARK, right=LIGHT, rungs=6):
    b = ''
    for i in range(rungs):
        y = y0 + (y1 - y0) * (i + .5) / rungs; k = order[i]
        b += thin(x, y, x + w / 2, y, BASE[k], 10) + thin(x + w / 2, y, x + w, y, BASE[PAIR[k]], 10)
    return b + rect(x - 7, y0, 14, y1 - y0, left, 7) + rect(x + w - 7, y0, 14, y1 - y0, right, 7)
OR = 'ATGCTA'; OR2 = ''.join(PAIR[c] for c in OR)
b = title('Copying keeps one old strand each')
b += lad(70, 130, 450, 60, OR, DARK, DARK) + T(100, 500, '1 Old ladder')
for x0, flip, od in ((250, 1, OR), (420, -1, OR2)):
    for i in range(6):
        y = 130 + 320 * (i + .5) / 6; k = od[i]; xe = x0 + 35 * flip
        b += thin(x0, y, xe, y, BASE[k], 10)
        if i >= 3: b += thin(xe, y, x0 + 55 * flip, y, BASE[PAIR[k]], 10)
    b += rect(x0 - 7, 130, 14, 320, DARK, 7) + rect(x0 + 55 * flip - 7, 130 + 160, 14, 160, LIGHT, 7)
b += T(335, 500, '2 Opens: new letters') + T(335, 528, 'join each old rail', 's')
b += arrow(150, 290, 205, 290) + arrow(470, 290, 515, 290)
b += lad(540, 130, 450, 60, OR, DARK, LIGHT) + lad(660, 130, 450, 60, OR2, LIGHT, DARK)
b += T(630, 500, '3 Two ladders') + T(630, 528, 'each: 1 old + 1 new', 's')
b += swatch(40, 580, DARK, 'old strand') + swatch(260, 580, LIGHT, 'new strand')
P('term.5', b)

# ---------- term.6 5' and 3' ends
def sarrow(x, y1, y2, col):
    d = 1 if y2 > y1 else -1
    return thin(x, y1, x, y2 - d * 26, col, 18) + poly([(x, y2), (x - 24, y2 - d * 36), (x + 24, y2 - d * 36)], col)
b = title('The two strands point opposite ways')
for i in range(7):
    y = 150 + i * 58; k = 'ATGCCGA'[i]
    b += thin(270, y, 400, y, BASE[k], 10) + thin(400, y, 530, y, BASE[PAIR[k]], 10)
b += sarrow(250, 500, 110, BLUE) + sarrow(550, 110, 500, ORG)
b += T(250, 90, THREE + ' end', 't') + T(250, 545, FIVE + ' end', 't') + T(550, 90, FIVE + ' end', 't') + T(550, 545, THREE + ' end', 't')
b += T(120, 300, 'Strand 1', 's') + T(120, 328, 'points up', 's') + T(680, 300, 'Strand 2', 's') + T(680, 328, 'points down', 's')
b += T(400, 585, 'Arrows point to the 3′ end, like two lanes of a road', 's')
P('term.6', b)

# ---------- fork pictures (7, 14, 15) built like expl.4
def fork(mode):
    b = rect(380, 430, 18, 130, DARK, 9) + rect(412, 430, 18, 130, DARK, 9) + ''.join(thin(398, y, 412, y, BASE['ATGC'[i % 4]], 6) for i, y in enumerate(range(447, 550, 30)))
    L0, L1, R0, R1 = (389, 432), (190, 130), (421, 432), (610, 130)
    for p0, p1 in ((L0, L1), (R0, R1)): b += thin(p0[0], p0[1], p1[0], p1[1], DARK, 18)
    return b, (L0, L1, R0, R1)
def leading(L0, L1, op=1):
    a, c = offset(L0, L1, -44)
    return f'<g opacity="{op}">' + strand_arrow(along(a, c, .08), along(a, c, .97), BLUE) + '</g>'
def lagging(R0, R1, op=1, nums=True):
    a, c = offset(R0, R1, 48); b = f'<g opacity="{op}">'
    for k, (t0, t1) in enumerate(((.10, .36), (.43, .68), (.75, .97))):
        m = along(a, c, (t0 + t1) / 2)
        b += strand_arrow(along(a, c, t1), along(a, c, t0), ORG) + (circ(m[0] + 38, m[1], 17, '#fff') + T(m[0] + 38, m[1] + 7, str(k + 1)) if nums else '')
    return b + '</g>'
zip_ = arrow(410, 410, 410, 292) + T(410, 244, 'The zip opens') + T(410, 270, 'this way')
f, (L0, L1, R0, R1) = fork(0)
b = title('Leading strand: one long run') + f + leading(L0, L1) + lagging(R0, R1, .25, False) + zip_
b += T(110, 470, 'Leading strand', 't') + T(110, 500, 'built in one run,', 's') + T(110, 526, 'same way as the zip', 's')
b += T(670, 360, 'Other new strand', 's') + T(670, 386, '(the lagging one)', 's') + swatch(500, 585, DARK, 'Old strand')
P('term.14', b)
b = title('Lagging strand: short pieces, backwards') + f + leading(L0, L1, .25) + lagging(R0, R1) + zip_
b += T(660, 470, 'Lagging strand', 't') + T(660, 500, 'each piece built backwards', 's') + T(660, 526, 'against the zip: 1, 2, 3', 's')
b += T(120, 360, 'Other new strand', 's') + T(120, 386, '(the leading one)', 's') + swatch(40, 585, DARK, 'Old strand')
P('term.15', b)
# term.7 replication: arms are small ladders (old dark + new light)
b = title('Replication: one ladder becomes two') + rect(380, 440, 18, 120, DARK, 9) + rect(412, 440, 18, 120, DARK, 9) + ''.join(thin(398, y, 412, y, BASE['ATGC'[i % 4]], 6) for i, y in enumerate(range(457, 550, 30)))
for sgn in (-1, 1):
    p0 = (389 if sgn < 0 else 421, 436); p1 = (389 + sgn * 190, 150); q0, q1 = offset(p0, p1, sgn * 40 * -1), offset(p0, p1, 0)
    a, c = offset(p0, p1, 44 * sgn)
    for k in range(1, 8):
        t = k / 8.5; x1, y1 = along(p0, p1, t); x2, y2 = along(a, c, t); b += thin(x1, y1, x2, y2, BASE['ATGC'[k % 4]], 6)
    b += thin(p0[0], p0[1], p1[0], p1[1], DARK, 14) + thin(a[0], a[1], c[0], c[1], NEWC, 14)
b += T(160, 108, 'Copy 1', 't') + T(640, 108, 'Copy 2', 't')
b += T(160, 136, 'old + new strand', 's') + T(640, 136, 'old + new strand', 's')
b += arrow(410, 412, 410, 300) + T(410, 262, 'The zip opens') + T(410, 288, 'this way', 's')
b += T(410, 590, 'Old ladder, not yet copied', 's') + swatch(40, 470, DARK, 'old strand') + swatch(40, 515, NEWC, 'new strand')
P('term.7', b)

# ---------- term.8 Origin
def hlad(x0, x1, y, bubbles, gap=44):
    b = ''; edges = [x0] + [e for c, w in bubbles for e in (c - w / 2, c + w / 2)] + [x1]
    for k in range(0, len(edges), 2):
        for s in (-1, 1): b += thin(edges[k], y + s * gap / 2, edges[k + 1], y + s * gap / 2, DARK, 8)
        for x in range(int(edges[k]) + 8, int(edges[k + 1]) - 4, 22): b += thin(x, y - gap / 2, x, y + gap / 2, BASE['ATGC'[(x // 22) % 4]], 5)
    for c, w in bubbles:
        for s in (-1, 1): b += path(f'M{c - w / 2},{y + s * gap / 2} Q{c},{y + s * (gap / 2 + 80)} {c + w / 2},{y + s * gap / 2}', 'none', 8, DARK)
    return b
b = title('Origin: where copying starts') + hlad(40, 760, 190, [(400, 150)])
b += dot(400, 190, 11, RED) + lead(400, 202, 400, 285) + T(400, 312, 'Origin (copying starts here)', 't')
b += arrow(340, 125, 250, 125) + arrow(460, 125, 550, 125) + T(400, 100, 'copying spreads both ways', 's')
b += hlad(40, 760, 470, [(130, 70), (290, 70), (450, 70), (610, 70)], 36)
b += T(400, 395, 'A human cell has many thousands of origins', 's') + T(400, 565, 'Many origins at once: copying finishes sooner', 's')
P('term.8', b)

# ---------- term.9 Enzyme
def chain(x0, y, n, dx=26, gapat=None, r=10):
    xs = [x0 + i * dx + (0 if gapat is None else (-10 if i < gapat else 10)) for i in range(n)]
    b = ''.join(thin(xs[i], y, xs[i + 1], y, DARK, 5) for i in range(n - 1) if not (gapat is not None and gapat in (i, i + 1)))
    return b + ''.join(circ(x, y, r, BLUE) for i, x in enumerate(xs) if i != gapat)
b = title('An enzyme: a shape with a pocket')
for i, x in enumerate((140, 400, 660)): b += num(x - 105, 120, i + 1)
b += enzyme_shape(140, 190, 1) + chain(30, 330, 9) + T(140, 420, 'An enzyme has', 's') + T(140, 446, 'a pocket', 's')
b += enzyme_shape(400, 255, 1) + chain(290, 305, 9) + T(400, 420, 'The chain', 's') + T(400, 446, 'fits the pocket', 's')
b += enzyme_shape(660, 255, 1) + chain(550, 305, 9, 26, 4) + T(660, 420, 'The chain is cut.', 's') + T(660, 446, 'Enzyme is unchanged', 's')
b += T(400, 520, 'An enzyme is not used up:', 't') + T(400, 556, 'it can cut the next chain too', 's')
P('term.9', b)

# ---------- term.10 Helicase
b = title('Helicase: the zip slider of DNA')
b += rect(190, 400, 18, 160, DARK, 9) + rect(222, 400, 18, 160, DARK, 9) + ''.join(thin(208, y, 222, y, BASE['ATGC'[i % 4]], 6) for i, y in enumerate(range(425, 550, 30)))
for p0, p1 in (((199, 402), (60, 130)), ((231, 402), (370, 130))): b += thin(p0[0], p0[1], p1[0], p1[1], DARK, 18)
b += blob(215, 395, 66, 38, PRIM, 'Helicase') + arrow(215, 335, 215, 250) + T(215, 215, 'moves this way', 's')
b += T(215, 590, 'Closed ladder', 's') + dashed([(285, 380), (420, 330)], GREY, 4)
b += rect(420, 100, 350, 440, '#fffdf5', 20) + T(595, 135, 'Zoom in', 't')
b += bead(500, 220, 'A', 28) + bead(690, 220, 'T', 28) + T(595, 290, 'Bond broken: pulled apart', 's') + thin(550, 214, 560, 226, RED, 5) + thin(560, 214, 550, 226, RED, 5)
b += bead(500, 410, 'A', 28) + bead(690, 410, 'T', 28) + dline(532, 410, 658, 410, DARK, 7) + T(595, 480, 'Weak bonds hold the pair', 's') + T(595, 508, 'until helicase arrives', 's')
b += arrow(595, 440 - 130, 595, 330 - 10) if False else ''
P('term.10', b)

# ---------- term.11 DNA polymerase
TEM = 'TACGGATCTAGC'; dx, x0 = 60, 70; nx = x0 + 7 * dx
b = title('DNA polymerase builds a new strand')
b += blob(470, 265, 100, 118, '#c9a8e8', '') + T(470, 125, 'DNA polymerase', 't')
b += row(x0, 200, TEM, dx, 20, DARK)
for i in range(7): b += dline(x0 + i * dx, 224, x0 + i * dx, 306, DARK, 4)
b += thin(x0 - 30, 330, x0 + 6 * dx + 25, 330, BLUE, 9) + ''.join(bead(x0 + i * dx, 330, PAIR[TEM[i]], 20) for i in range(7))
b += circ(nx, 330, 20, 'none').replace('class="o"', 'class="o" stroke-dasharray="6 6"') + dline(nx, 224, nx, 306, GREY, 4)
b += bead(nx, 480, PAIR[TEM[7]], 22) + curve(f'M{nx},452 L{nx},362') + num(nx + 55, 430, 1) + num(nx + 55, 330, 2)
b += T(70, 165, 'Old strand (the plan)', 's', 'start') + T(70, 395, 'New strand grows behind', 's', 'start')
b += arrow(600, 500, 740, 500) + num(570, 500, 3) + T(670, 540, 'polymerase moves on', 's')
b += T(190, 490, '1 Matching letter arrives', 's') + T(190, 520, '2 It joins the new strand', 's') + T(190, 550, '3 Polymerase slides on', 's')
P('term.11', b)

# ---------- term.12 Primase
b = title('Primase lays down a starter piece')
b += row(130, 250, 'TACGGATCT', 70, 22, DARK)
for i in range(4): b += dline(130 + i * 70, 276, 130 + i * 70, 344, DARK, 4)
b += thin(100, 370, 390, 370, RED, 10) + ''.join(bead(130 + i * 70, 370, ['A', 'U', 'G', 'C'][i], 22) for i in range(4))
b += blob(330, 440, 78, 44, PRIM, 'Primase') + lead(300, 398, 260, 392)
b += T(130, 175, 'Old strand', 't') + lead(130, 190, 130, 218)
b += T(110, 470, 'Short RNA starter', 's', 'start').replace('x="110"', 'x="40"') + T(40, 498, '(the primer)', 's', 'start')
b += T(400, 560, 'Polymerase cannot begin from nothing', 's') + T(400, 585, 'It needs a starter to build on', 's')
P('term.12', b)

# ---------- term.13 Primer
b = title('The primer starts every new strand')
TM = 'TACGGATCTA'
for y in (140, 300, 475): b += row(110, y, TM, 62, 20, DARK, 8)
b += T(400, 92, '1 Bare old strand: polymerase cannot start', 's') + blob(300, 200, 60, 24, '#c9a8e8', 'Polymerase', 7) + thin(460, 180, 500, 220, RED, 7) + thin(500, 180, 460, 220, RED, 7)
b += T(400, 255, '2 A short RNA primer is placed (red)', 's')
b += thin(86, 365, 368, 365, RED, 10) + ''.join(bead(110 + i * 62, 365, 'AUGC'[i], 20) for i in range(4)) + ''.join(dline(110 + i * 62, 326, 110 + i * 62, 339, DARK, 3) for i in range(4))
b += T(400, 430, '3 Polymerase builds new DNA after it (blue)', 's')
b += thin(86, 545, 368, 545, RED, 10) + thin(368, 545, 700, 545, BLUE, 10)
b += ''.join(bead(110 + i * 62, 545, 'AUGC'[i], 20) for i in range(4)) + ''.join(bead(110 + i * 62, 545, PAIR[TM[i]], 20) for i in range(4, 9))
b += T(400, 590, 'Red = RNA primer.  Blue = new DNA.', 's')
P('term.13', b)

# ---------- term.16 Okazaki fragment
b = title('Okazaki fragments: the short pieces') + thin(60, 250, 740, 250, DARK, 16) + T(110, 225, 'Old strand', 's', 'start')
b += arrow(150, 150, 650, 150) + T(400, 125, 'The zip opens this way', 's')
for k, (xa, xb) in enumerate(((90, 270), (300, 480), (510, 690))):
    b += thin(xb, 330, xa + 24, 330, ORG, 12) + poly([(xa, 330), (xa + 30, 314), (xa + 30, 346)], ORG) + rect(xb - 34, 318, 36, 24, RED, 5) + num((xa + xb) / 2, 395, k + 1)
b += T(285, 300, 'gap', 's') + T(495, 300, 'gap', 's')
b += bracket(300, 480, 430, INK) + T(390, 490, 'One Okazaki fragment', 't') + T(390, 518, '(100 to 200 letters in humans)', 's')
b += T(400, 555, 'Red end = RNA primer, where each piece starts', 's') + T(400, 583, 'Arrowheads: each piece is built backwards', 's')
P('term.16', b)

# ---------- term.17 Ligase
b = title('Ligase joins the pieces')
b += num(50, 130, 1) + thin(120, 160, 360, 160, ORG, 12) + poly([(90, 160), (120, 144), (120, 176)], ORG) + thin(430, 160, 690, 160, ORG, 12) + poly([(400, 160), (430, 144), (430, 176)], ORG)
b += blob(400, 270, 72, 40, PRIM, 'Ligase') + lead(400, 230, 400, 180) + T(400, 125, 'A gap between two pieces', 's') + T(400, 220, '', 's')
b += arrow(400, 320, 400, 375)
b += num(50, 440, 2) + thin(120, 470, 690, 470, ORG, 12) + poly([(90, 470), (120, 454), (120, 486)], ORG) + circ(400, 470, 12, PRIM)
b += T(400, 540, 'One unbroken strand', 't') + T(400, 575, 'The enzyme has stitched the pieces together', 's')
P('term.17', b)

# ---------- expl.16 central dogma
def box(x, nm, icon, col): return rect(x - 95, 150, 190, 200, col, 22) + icon + T(x, 332, nm, 't')
def dash_path(d, col): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round" marker-end="url(#a)"/>'
b = title('DNA, RNA and protein: which way?')
rn = [(320 + i * 16, 235 + 22 * math.sin(i * .7)) for i in range(11)]
b += box(130, 'DNA', helix(130, 165, 305, 34, 1.3, 6), '#e3d9f5') + box(400, 'RNA', line(rn, 6, f'stroke="{PRIM}"') + ''.join(circ(x, y, 8, BASE['AUGC'[i % 4]]) for i, (x, y) in enumerate(rn)), '#f6d4d9') + box(670, 'Protein', thread_beads([(620 + i * 20, 235 + 30 * math.sin(i * 1.1)) for i in range(6)]), '#d8efd8')
b += arrow(235, 250, 290, 250) + arrow(505, 250, 560, 250) + T(262, 225, 'copy', 's') + T(532, 225, 'build', 's')
b += curve('M90,148 C70,100 190,100 170,148') + T(130, 92, 'DNA copies DNA', 's')
b += dash_path('M370,358 C330,460 200,460 170,368', PRIM) + T(265, 478, 'Sometimes: RNA back', 's') + T(265, 505, 'to DNA', 's')
b += f'<path d="M640,358 C600,460 470,460 440,368" fill="none" stroke="{GREY}" stroke-width="5" stroke-linecap="round" marker-end="url(#a)"/>' + thin(515, 420, 555, 460, RED, 9) + thin(555, 420, 515, 460, RED, 9)
b += T(535, 488, 'Never: protein back', 's') + T(535, 515, 'to RNA or DNA', 's')
b += T(400, 570, 'Solid arrow: always.  Dotted: sometimes.  Crossed: never found.', 's')
P('expl.16', b)

# ---------- expl.17 how much of DNA does anything
b = title('How much of human DNA does a job?') + T(180, 112, 'Human DNA in 100 equal parts', 's')
for r_ in range(10):
    for c_ in range(10): b += rect(60 + c_ * 24, 130 + r_ * 24, 22, 22, BLUE if r_ * 10 + c_ < 2 else '#f9d9a8', 3)
b += '<text x="180" y="290" text-anchor="middle" style="font:700 130px sans-serif;fill:#e8593b;opacity:.45">?</text>'
b += swatch(60, 410, BLUE, '1 to 2 parts make protein') + swatch(60, 448, '#f9d9a8', 'The rest: scientists disagree')
b += T(60, 495, 'Some say most of it is useful.', 's', 'start') + T(60, 522, 'Others say only 5 to 15 parts.', 's', 'start')
b += T(420, 158, 'Human cell', 's', 'start') + rect(420, 175, 52, 36, '#d8c9f0', 6)
b += T(420, 275, 'Onion cell: about 5 times more', 's', 'start')
for i in range(5): b += rect(420 + i * 52, 292, 52, 36, '#d8c9f0', 6)
b += T(590, 400, 'If nearly all DNA were needed,', 's') + T(590, 428, 'why would an onion need', 's') + T(590, 456, '5 times more?', 's')
P('expl.17', b)

# ---------- expl.18 tags on DNA copied too
def tagrow(y, tags, newrow=False):
    return ''
SO, SN = 'ACGTCGAT', 'TGCAGCTA'
def duplex(y_old, y_new, tag_old, tag_new, x0=110, dx=70):
    b = row(x0, y_old, SO, dx, 20, DARK) + row(x0, y_new, SN, dx, 20, NEWC)
    for i in range(len(SO)): b += dline(x0 + i * dx, y_old + 24, x0 + i * dx, y_new - 24, GREY, 3)
    for i in tag_old: b += thin(x0 + i * dx, y_old - 22, x0 + i * dx, y_old - 56, INK, 3) + rect(x0 + i * dx, y_old - 58, 24, 18, PINK, 3)
    for i in tag_new: b += thin(x0 + i * dx, y_new + 22, x0 + i * dx, y_new + 56, INK, 3) + rect(x0 + i * dx, y_new + 40, 24, 18, PINK, 3)
    return b
b = title('Copying passes on the tags too')
b += T(400, 100, 'After copying: new strand has no tags yet', 's') + duplex(190, 280, (1, 4), ())
b += T(400, 350, 'Enzyme reads the old tags, adds matching tags', 's') + duplex(420, 500, (1, 4), (2,))
b += blob(400, 460, 56, 22, ENZ, 'Enzyme', 7) + arrow(470, 460, 525, 460)
b += swatch(20, 586, PINK, 'Tag on a C: switches the gene off', 'start')
P('expl.18', b)

# ---------- expl.19 bija
b = rect(20, 80, 760, 360, '#e8cf94', 24) + ''.join(thin(40, 120 + i * 50, 760, 120 + i * 50, '#c9ab68', 2) for i in range(7)) + circ(50, 260, 9, '#fff6e0')
b += title('Bija: the seed and its parts') + '<clipPath id="sd"><circle cx="190" cy="290" r="90"/></clipPath>'
b += circ(190, 290, 90, '#8a5a3b') + '<g clip-path="url(#sd)">' + f'<rect x="90" y="200" width="200" height="55" fill="{RED}"/><rect x="90" y="255" width="200" height="75" fill="{GREEN}"/><rect x="90" y="330" width="200" height="60" fill="{BLUE}"/></g>' + '<circle cx="190" cy="290" r="90" class="o n"/>'
b += T(190, 175, 'Bija (the seed)', 't') + T(190, 415, 'Each part of the seed', 's')
b += thin(420, 330, 720, 330, BROWN, 6) + thin(570, 330, 570, 225, '#5aa33a', 12) + el(520, 285, 42, 20, GREEN, -25) + el(625, 285, 42, 20, GREEN, 25) + circ(570, 205, 26, RED)
b += thin(570, 330, 570, 395, BLUE, 10) + thin(570, 355, 530, 385, BLUE, 7) + thin(570, 355, 610, 385, BLUE, 7)
for y0, y1, c in ((227, 205, RED), (292, 285, GREEN), (360, 365, BLUE)): b += f'<line x1="278" y1="{y0}" x2="{540 if c != RED else 538}" y2="{y1 if c != BLUE else 365}" stroke="{c}" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round"/>'
b += T(570, 150, 'matches a part that grows', 's') + T(690, 400, 'Soil', 's')
b += T(400, 478, 'Charaka Samhita, about 2000 years ago', 't')
b += T(400, 515, 'It also names food, surroundings and mind', 's') + T(400, 545, 'A guess from careful looking, not an experiment', 's')
P('expl.19', b)

# ---------- expl.20 minimal genome ring
b = title('The smallest made genome: 473 genes')
UNK = {2, 5, 9, 12, 14, 18, 21, 25, 27, 31, 34, 37, 40, 44, 47, 50, 53, 56, 58}
for k in range(60):
    a0 = math.radians(k * 6 - 90 + .5); a1 = math.radians(k * 6 - 90 + 5.5); ro, ri = 185, 120
    pts = [(400 + ro * math.cos(a0), 305 + ro * math.sin(a0)), (400 + ro * math.cos(a1), 305 + ro * math.sin(a1)), (400 + ri * math.cos(a1), 305 + ri * math.sin(a1)), (400 + ri * math.cos(a0), 305 + ri * math.sin(a0))]
    b += poly(pts, ORG if k in UNK else BLUE).replace('class="o"', 'class="o" style="stroke-width:2.5"')
b += T(400, 300, '473 genes', 't') + T(400, 332, 'in a ring', 's')
b += swatch(60, 535, BLUE, 'Job known') + swatch(260, 535, ORG, '149 genes: job unknown (about a third)')
b += T(400, 580, 'Each block stands for about 8 genes', 's')
P('expl.20', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out2.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out2), 'drawn')

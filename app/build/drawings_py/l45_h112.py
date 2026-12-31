"""Code-drawn diagrams for Science L5 units: DNA and RNA, orbits, lands and lives, where life lives, medicines, modern living.
python3 app/build/drawings_py/l45_h112.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, arrow, curve, INK
from l45_h4 import rect, path, thin, dashed, T, title, ground, sc, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

DNA, ORBIT, HAB, LIFE, MED, MOD = ('sci.genetics.dna-and-rna.L5', 'sci.gravity.orbits.L5', 'sci.habitats.lands-and-lives.L5',
                                   'sci.habitats.where-life-lives.L5', 'sci.health.diseases-and-medicines.L5',
                                   'sci.health.diseases-of-modern-living.L5')
PUR, DARK, LIGHT = '#a77bd6', '#4a4560', '#d9d6ea'
BASE = {'A': RED, 'T': BLUE, 'U': PUR, 'G': GREEN, 'C': YEL}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
FIVE, THREE = '5′', '3′'

def bead(x, y, ch, r=16): return circ(x, y, r, BASE[ch]) + T(x, y + 7, ch)
def helix(cx, y0, y1, amp=62, turns=2, rungs=14):
    n = 80; a = lambda t, s: (cx + s * amp * math.sin(2 * math.pi * turns * t), y0 + (y1 - y0) * t)
    b = ''
    for i in range(rungs + 1):
        t = i / rungs; x1, y = a(t, 1); x2, _ = a(t, -1); k = 'ATGC'[i % 4]
        b += f'<line x1="{x1:.0f}" y1="{y:.0f}" x2="{cx:.0f}" y2="{y:.0f}" stroke="{BASE[k]}" stroke-width="9" stroke-linecap="round"/>'
        b += f'<line x1="{cx:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y:.0f}" stroke="{BASE[PAIR[k]]}" stroke-width="9" stroke-linecap="round"/>'
    for s in (1, -1): b += line([a(i / n, s) for i in range(n + 1)], 7, 'stroke="#4a4560"')
    return b
def ladder(x, y0, y1, w=120, old=DARK, new=LIGHT, rungs=6, order='ATGCTA'):
    b = ''
    for i in range(rungs):
        y = y0 + (y1 - y0) * (i + .5) / rungs; k = order[i % len(order)]
        b += f'<line x1="{x}" y1="{y:.0f}" x2="{x + w / 2}" y2="{y:.0f}" stroke="{BASE[k]}" stroke-width="12"/><line x1="{x + w / 2}" y1="{y:.0f}" x2="{x + w}" y2="{y:.0f}" stroke="{BASE[PAIR[k]]}" stroke-width="12"/>'
    return b + rect(x - 8, y0, 16, y1 - y0, old, 8) + rect(x + w - 8, y0, 16, y1 - y0, new, 8)
def letters(x, y, s, dx, size=20, cols=False):
    return ''.join(f'<text x="{x + i * dx}" y="{y}" text-anchor="middle" style="font:700 {size}px sans-serif;fill:{BASE[c] if cols else INK}">{c}</text>' for i, c in enumerate(s))
def bracket(x0, x1, y, col=INK): return f'<path d="M{x0},{y} v10 H{x1} v-10" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
def strip(x, y, w, h=44): return rect(x, y, w, h, '#fffdf5', 6)
def tube(cx, top, h, w=70):
    return f'<path class="o" d="M{cx - w / 2},{top} V{top + h - w / 2} a{w / 2},{w / 2} 0 0 0 {w},0 V{top}" fill="#eef7fb"/>'
def pieces(cx, y, n):
    return ''.join(f'<line x1="{cx - 18 + (i % 2) * 2}" y1="{y - i * 12}" x2="{cx + 18}" y2="{y - i * 12}" stroke="{BASE["ATGC"[i % 4]]}" stroke-width="8" stroke-linecap="round"/>' for i in range(n))
def pieces(cx, n): return ''.join(f'<line x1="{cx - 20}" y1="{440 - i * 36}" x2="{cx + 20}" y2="{440 - i * 36}" stroke="{BASE["ATGC"[i % 4]]}" stroke-width="9" stroke-linecap="round"/>' for i in range(n))
def pcr_tubes(thermo):
    b = ''
    for i, n in enumerate((1, 2, 4, 8)):
        cx = 100 + i * 200 if thermo else 130 + i * 180
        b += tube(cx, 130, 350) + pieces(cx, n) + T(cx, 545, str(n), 't')
        if thermo and i < 3:
            tx = cx + 100; b += rect(tx - 9, 250, 18, 110, '#fff', 9) + circ(tx, 372, 17, RED) + thin(tx, 372, tx, 300, RED, 8)
            b += arrow(tx - 38, 330, tx - 38, 262) + arrow(tx + 38, 262, tx + 38, 330)
    return b
# --- DNA
put(DNA, 'term.0', title('DNA') + helix(400, 100, 560))
pts = [(60 + i * 40, 300 + 70 * math.sin(i * .6)) for i in range(19)]
put(DNA, 'term.1', title('RNA: one strand') + line(pts, 5, 'stroke="#4a4560"') + ''.join(bead(x, y, 'AUGC'[i % 4]) for i, (x, y) in enumerate(pts)))
b = title('The four letters of DNA')
for i, (k, nm) in enumerate((('A', 'Adenine'), ('T', 'Thymine'), ('G', 'Guanine'), ('C', 'Cytosine'))):
    x = 130 + i * 180; b += rect(x - 55, 190, 110, 150, BASE[k], 24) + T(x, 282, k, 't') + T(x, 400, nm)
put(DNA, 'term.2', b + T(310, 500, 'A pairs with T') + T(560, 500, 'G pairs with C'))
b = title('One rail, bases hanging off') + rect(240, 90, 22, 460, DARK, 11)
for i in range(6):
    y = 130 + i * 74; k = 'ATGCCA'[i]; b += thin(262, y, 340, y, BASE[k], 12) + bead(366, y, k, 22)
put(DNA, 'term.3', b)
b = title('Each new ladder: one old rail, one new')
for x in (190, 490): b += ladder(x, 110, 480, 120)
for x, s in ((190, 'old'), (310, 'new'), (490, 'old'), (610, 'new')): b += T(x, 530, s)
put(DNA, 'term.5', b)
b = title('The two rails run opposite ways') + ladder(300, 120, 500, 200, DARK, DARK, 7, 'ATGCCGA')
for k in range(4): b += arrow(235, 440 - k * 80, 235, 380 - k * 80) + arrow(565, 180 + k * 80, 565, 240 + k * 80)
b += T(235, 100, THREE) + T(235, 550, FIVE) + T(565, 100, FIVE) + T(565, 550, THREE)
put(DNA, 'term.6', b); put(DNA, 'expl.1', b)
def chromosome(cx, cy, s=1):
    b = ''
    for col, wd in ((INK, 62), ('#c9a8e8', 50)):
        for sx in (1, -1): b += f'<line x1="{cx - 75 * s}" y1="{cy - 120 * s * sx}" x2="{cx + 75 * s}" y2="{cy + 120 * s * sx}" stroke="{col}" stroke-width="{wd * s}" stroke-linecap="round"/>'
    return b + ''.join(circ(cx + sx * 75 * s, cy + sy * 120 * s, 20 * s, YEL) for sx in (1, -1) for sy in (1, -1))
put(DNA, 'term.21', title('Bright caps on the tips') + chromosome(400, 320))
b = title('Caps are TTAGGG repeats') + chromosome(190, 330, .9) + circ(590, 330, 150, '#fffdf5') + dashed([(270, 220), (480, 200)]) + dashed([(270, 250), (480, 450)])
for y in (260, 330, 400): b += ''.join(bead(500 + i * 38, y, c, 17) for i, c in enumerate('TTAGGG'))
put(DNA, 'expl.6', b)
put(DNA, 'term.23', title('Pieces of DNA double') + pcr_tubes(False)); put(DNA, 'expl.7', title('Heat up, cool down, copy') + pcr_tubes(True))
def thread_beads(pts): return line(pts, 5, 'stroke="#4a4560"') + ''.join(circ(x, y, 16, (RED, BLUE, GREEN, YEL, PUR, ORG)[i % 6]) for i, (x, y) in enumerate(pts))
put(DNA, 'term.35', title('Beads on a thread') + thread_beads([(80 + i * 40, 300 + 40 * math.sin(i * .5)) for i in range(18)]))
raw = [(400 + 150 * math.sin(3 * t + .4), 310 + 150 * math.sin(4 * t)) for t in (i * .004 for i in range(1570))]
pts = [raw[0]]
for p in raw:
    if math.dist(p, pts[-1]) >= 40: pts.append(p)
put(DNA, 'term.34', title('A bead chain folds into a ball') + circ(400, 310, 190, '#f1ead2').replace('class="o"', 'class="o" stroke-dasharray="10 8"') + thread_beads(pts))
def seq_strip(y, s, x0, dx, shift=0, size=22):
    b = strip(x0 - dx * .7, y - 32, dx * (len(s) + .4)) + letters(x0, y, s, dx, size, True)
    for g in range((len(s) - shift) // 3): b += bracket(x0 + (shift + g * 3) * dx - dx * .4, x0 + (shift + g * 3 + 2) * dx + dx * .4, y + 22, (BLUE, RED)[g % 2])
    return b
put(DNA, 'term.36', title('Read in threes') + seq_strip(250, 'AUGGCUGAAUUC', 100, 54) + T(400, 400, 'Each bracket is one codon'))
put(DNA, 'term.37', title('Same letters, different threes') + seq_strip(190, 'AUGGCUGAAUUC', 100, 54) + T(400, 300, 'Start at the first letter') + seq_strip(400, 'AUGGCUGAAUUC', 100, 54, 1) + T(400, 510, 'Start one letter later'))
put(DNA, 'term.38', title('The first AUG starts the chain') + strip(40, 268, 720) + letters(100, 300, 'CGAUGGCUGAAU', 54, 24, True)
    + path('M214,264 h88 a26,26 0 0 1 0,52 h-88 a26,26 0 0 1 0,-52z', 'none', 5, GREEN))
oct_ = poly([(316 + 52 * math.cos(math.radians(22.5 + 45 * k)), 170 + 52 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)], RED)
put(DNA, 'term.39', title('UAA means stop') + strip(40, 268, 720) + letters(100, 300, 'GCUUAAGCUGAA', 54, 24, True) + oct_ + T(316, 178, 'STOP') + thin(316, 222, 316, 262))
def trna(cx, cy, anti, bead_col=None):
    b = rect(cx - 90, cy - 120, 200, 34, '#c9a8e8', 17) + rect(cx - 90, cy - 120, 34, 200, '#c9a8e8', 17)
    b += ''.join(bead(cx - 73 + (i - 1) * 36, cy + 108, c, 17) for i, c in enumerate(anti))
    return b + (circ(cx + 128, cy - 103, 20, bead_col) if bead_col else '')
put(DNA, 'term.40', title('tRNA: three letters at one tip, a bead at the other') + trna(400, 300, 'UAC', ORG) + T(400, 470, 'Three letters') + T(570, 160, 'Amino acid', 's', 'start'))
def codon_scene(bead_col):
    return trna(430, 250, 'UAC', bead_col) + ''.join(bead(357 + (i - 1) * 36, 430, c, 17) for i, c in enumerate('AUG')) + rect(280, 454, 200, 12, DARK, 6) + T(260, 438, 'Codon', 's', 'end') + T(260, 380, 'Anticodon', 's', 'end') + (T(600, 150, 'Amino acid', 's', 'start') if bead_col else '')
put(DNA, 'term.41', title('Anticodon pairs with codon') + codon_scene(None)); put(DNA, 'expl.13', title('tRNA pairs with a codon and carries a bead') + codon_scene(ORG))
b = title('Copies keep one old strand each')
for i, (x, n) in enumerate(((150, 'Start'), (400, 'After 1 round'), (650, 'After 2 rounds'))):
    b += tube(x, 120, 340, 90) + T(x, 520, n)
bands = {150: ((420, DARK, 'heavy'),), 400: ((300, '#8b83b3', 'mixed'),), 650: ((300, '#8b83b3', 'mixed'), (200, LIGHT, 'light'))}
for x, bs in bands.items():
    for y, c, _ in bs: b += rect(x - 40, y, 80, 28, c, 8)
put(DNA, 'expl.0', b + ''.join(circ(150 + k * 250, 565, 11, c) + T(172 + k * 250, 573, t, 's', 'start') for k, (c, t) in enumerate(((DARK, 'Heavy'), ('#8b83b3', 'Mixed'), (LIGHT, 'Light')))))

def enzyme(x, y, r=22): return circ(x, y, r, ORG)
BUBBLES = ((170, 100), (400, 170), (640, 90))
b = title('Many bubbles open at once')
edges = [40] + [e for cx, w in BUBBLES for e in (cx - w / 2, cx + w / 2)] + [760]
for k in range(0, len(edges), 2):
    for y in (305, 335): b += thin(edges[k], y, edges[k + 1], y, DARK, 8)
for cx, w in BUBBLES:
    b += path(f'M{cx - w / 2},305 Q{cx},215 {cx + w / 2},305 M{cx - w / 2},335 Q{cx},425 {cx + w / 2},335', 'none', 8, DARK)
    b += enzyme(cx - w / 2, 320) + enzyme(cx + w / 2, 320) + arrow(cx - w / 2 - 30, 470, cx - w / 2 - 90, 470) + arrow(cx + w / 2 + 30, 470, cx + w / 2 + 90, 470)
put(DNA, 'expl.2', b + T(400, 560, 'Each bubble grows both ways'))
def offset(p0, p1, d):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * d, dx / L * d
    return (p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny)
def along(p0, p1, t): return (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t)
def strand_arrow(p, q, col):
    L = math.dist(p, q); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L; hx, hy = q[0] - ux * 24, q[1] - uy * 24
    return thin(p[0], p[1], hx, hy, col, 10) + poly([(q[0], q[1]), (hx - uy * 13, hy + ux * 13), (hx + uy * 13, hy - ux * 13)], col)
b = title('One new strand follows the zip, one goes back') + rect(380, 430, 18, 130, DARK, 9) + rect(412, 430, 18, 130, DARK, 9) + ''.join(thin(398, y, 412, y, BASE['ATGC'[i % 4]], 6) for i, y in enumerate(range(447, 550, 30)))
L0, L1, R0, R1 = (389, 432), (190, 130), (421, 432), (610, 130)
for p0, p1 in ((L0, L1), (R0, R1)): b += thin(p0[0], p0[1], p1[0], p1[1], DARK, 18)
a, c = offset(L0, L1, -44)
b += strand_arrow(along(a, c, .08), along(a, c, .97), BLUE)
a, c = offset(R0, R1, 48)
for k, (t0, t1) in enumerate(((.10, .36), (.43, .68), (.75, .97))):
    m = along(a, c, (t0 + t1) / 2)
    b += strand_arrow(along(a, c, t1), along(a, c, t0), ORG) + circ(m[0] + 38, m[1], 17, '#fff') + T(m[0] + 38, m[1] + 7, str(k + 1))
b += arrow(410, 410, 410, 292) + T(410, 244, 'The zip opens') + T(410, 270, 'this way') + T(410, 590, 'The ladder is still closed here')
b += T(170, 96, 'Leading strand', 't') + T(170, 124, 'one long run', 's') + T(640, 96, 'Lagging strand', 't') + T(640, 124, 'short pieces', 's')
b += T(150, 500, 'Built in the same') + T(150, 526, 'direction as the zip') + T(650, 500, 'Each piece is built') + T(650, 526, 'backwards: 1, 2, 3')
put(DNA, 'expl.4', b)
b = title('Proofreading: wrong letter out, right letter in') + rect(400, 270, 190, 210, '#f9d9a8', 60)
for i, c in enumerate('GACTGA'): b += bead(100 + i * 80, 430, c, 24)
for i, c in enumerate('CTGAC'): b += bead(100 + i * 80, 330, c, 24)
b += circ(500, 330, 24, 'none').replace('class="o"', 'class="o" stroke-dasharray="6 6"') + bead(640, 230, 'G', 24).replace(GREEN, RED, 1) + curve('M530,310 Q600,270 625,245')
b += bead(500, 180, 'T', 24) + curve('M500,212 L500,292') + T(640, 180, 'Snipped out') + T(500, 130, 'Right letter') + T(500, 530, 'Polymerase')
put(DNA, 'expl.5', b)
b = title('A bubble opens and RNA is made')
for y in list(range(90, 220, 32)) + list(range(400, 540, 32)): b += thin(300, y, 420, y, BASE['ATGC'[(y // 32) % 4]], 9)
b += path('M300,70 V215 Q240,305 300,395 V545', 'none', 9, DARK) + path('M420,70 V215 Q480,305 420,395 V545', 'none', 9, DARK)
rna = [(400 + i * 12, 320 + i * 7 + 14 * math.sin(i * .9)) for i in range(26)]
b += enzyme(360, 305, 48) + line(rna, 8, 'stroke="#a77bd6"') + T(560, 270, 'RNA strand', 's', 'start') + T(150, 305, 'Open bubble', 's', 'middle')
put(DNA, 'expl.8', b)
b = title('Cut out the grey, join the coloured')
cols = ((BLUE, '1'), (LIGHT, ''), (GREEN, '2'), (LIGHT, ''), (ORG, '3'))
for i, (c, n) in enumerate(cols): b += rect(60 + i * 140, 110, 130, 56, c, 8) + (T(125 + i * 140, 148, n) if n else '')
for x in (265, 545): b += thin(x - 30, 120, x + 30, 160, RED, 7) + thin(x - 30, 160, x + 30, 120, RED, 7)
b += T(400, 250, 'Cut the grey sections out') + T(400, 400, 'Two ways to join the coloured sections')
for y, order in ((430, ((BLUE, '1'), (GREEN, '2'), (ORG, '3'))), (510, ((BLUE, '1'), (ORG, '3'), (GREEN, '2')))):
    for i, (c, n) in enumerate(order): b += rect(190 + i * 140, y, 130, 56, c, 8) + T(255 + i * 140, y + 38, n)
put(DNA, 'expl.10', b)
SEQ = 'AUGGCUGAAUUCAAAGGUCUUACCGACUGGUAA'
SQ = (RED, BLUE, GREEN, YEL, PUR, ORG, PINK, SKY, '#8fd0a0', '#c98b5a')
def squares(x0, dx, y, n, shift=0): return ''.join(rect(x0 + (shift + k * 3 + 1) * dx - 25, y, 50, 50, SQ[k], 8) for k in range(n))
def pencil(x, y): return poly([(x, y), (x + 26, y - 9), (x + 150, y - 9), (x + 150, y + 9), (x + 26, y + 9)], YEL) + poly([(x, y), (x + 26, y - 9), (x + 26, y + 9)], '#f3d3a4') + circ(x + 2, y, 3, INK)
def ruler(x, y):
    return rect(x, y, 400, 46, '#f6e08a', 4) + ''.join(thin(x + 10 + i * 12, y, x + 10 + i * 12, y + (22 if i % 5 == 0 else 12), INK, 2) for i in range(32))
put(DNA, 'setup.e1.0', title('Write the letters with no gaps') + strip(30, 190, 740, 60) + letters(52, 232, SEQ, 22, 20, True) + pencil(120, 400) + ruler(380, 380))
put(DNA, 'setup.e1.1', title('Mark threes from the first letter') + seq_strip(260, SEQ, 52, 22, 0, 20))
put(DNA, 'setup.e1.2', title('One colour for each amino acid') + seq_strip(200, SEQ, 52, 22, 0, 20) + squares(52, 22, 300, 10) + T(52 + 31 * 22, 330, 'Stop'))
put(DNA, 'setup.e1.3', title('Shift by one letter and compare') + seq_strip(150, SEQ, 52, 22, 0, 20) + seq_strip(330, SEQ, 52, 22, 1, 20) + squares(52, 22, 420, 10, 1) + T(400, 520, 'Different threes, different amino acids'))
# --- Orbits
def earth(cx, cy, r):
    land = f'<ellipse cx="{cx - r * .3}" cy="{cy - r * .25}" rx="{r * .35}" ry="{r * .25}" fill="{GREEN}" transform="rotate(-20 {cx} {cy})"/><ellipse cx="{cx + r * .35}" cy="{cy + r * .3}" rx="{r * .3}" ry="{r * .2}" fill="{GREEN}"/><ellipse cx="{cx - r * .45}" cy="{cy + r * .45}" rx="{r * .18}" ry="{r * .12}" fill="{GREEN}"/>'
    return f'<clipPath id="ec"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>' + circ(cx, cy, r, BLUE) + f'<g clip-path="url(#ec)">{land}</g>' + f'<circle cx="{cx}" cy="{cy}" r="{r}" class="o n"/>'
def satellite(x, y, s=1, rot=0):
    b = rect(-14, -12, 28, 24, '#d9d6ea', 4) + ''.join(rect(sx, -9, 34, 18, '#2f5fa8', 2) for sx in (-52, 18)) + thin(-18, 0, -14, 0) + thin(14, 0, 18, 0)
    return sc(f'<g transform="rotate({rot})">{b}</g>', x, y, s)
def eorbit(cx, cy, rx, ry, rot=0, col=INK): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="4 10" stroke-linecap="round" transform="rotate({rot} {cx} {cy})"/>'
put(ORBIT, 'term.3', title('An orbit is a path round the Earth') + earth(400, 320, 100) + eorbit(400, 320, 250, 190) + satellite(400, 130, .9))
put(ORBIT, 'term.10', title('A very low orbit skims the Earth') + earth(400, 330, 200) + eorbit(400, 330, 222, 222) + satellite(400, 108, .8))
b = title('Sideways speed keeps it going round') + earth(400, 560, 220) + satellite(300, 260, 1.2) + arrow(380, 260, 640, 260) + T(520, 235, '7.8 km each second') + T(400, 470, 'Earth', 't')
put(ORBIT, 'term.4', b)
b = title('Gravity pulls both towards the Earth') + earth(400, 400, 110) + circ(170, 150, 36, ORG) + thin(170, 114, 180, 90, '#3f7d35', 8) + satellite(630, 150, 1)
b += arrow(205, 190, 330, 330) + arrow(610, 180, 480, 330) + T(170, 235, 'Mango', 's') + T(640, 235, 'Satellite', 's')
put(ORBIT, 'term.6', b)
b = title('Circle and stretched oval') + eorbit(200, 330, 140, 140) + circ(200, 330, 22, BLUE) + eorbit(560, 330, 190, 110) + circ(405, 330, 22, BLUE)
put(ORBIT, 'term.8', b + T(200, 520, 'Circle') + T(560, 520, 'Stretched oval (ellipse)'))
b = title('A stretched orbit') + eorbit(410, 320, 330, 190) + earth(140, 320, 42) + satellite(410, 130, .8) + dot(80, 320, 8, RED) + dot(740, 320, 8, RED)
put(ORBIT, 'term.15', b + thin(80, 328, 95, 425, GREY, 2) + thin(740, 328, 725, 425, GREY, 2) + T(95, 450, 'Near point') + T(725, 450, 'Far point'))
b = title('Everything goes round something (not to scale)') + eorbit(160, 320, 360, 360, 0, GREY) + circ(160, 320, 90, YEL) + T(160, 328, 'Sun', 't')
b += eorbit(520, 320, 100, 100) + eorbit(520, 320, 52, 52, 0, BLUE) + earth(520, 320, 28) + circ(520, 220, 14, '#d9d6ea') + satellite(520, 268, .32)
b += T(650, 250, 'Moon', 's', 'start') + thin(540, 222, 640, 245, GREY, 2) + T(650, 330, 'Satellite', 's', 'start') + thin(555, 290, 640, 322, GREY, 2) + T(520, 470, 'Earth')
put(ORBIT, 'expl.0', b)
b = title('Four orbits, four trip times') + earth(400, 320, 55)
for r, t in ((85, '92 minutes'), (135, '12 hours'), (185, '1 day'), (235, '27 days')):
    b += eorbit(400, 320, r, r) + circ(400, 320 + r, 6, ORG) + T(420, 328 + r, t, 's', 'start')
put(ORBIT, 'expl.3', b)
# --- Habitats and life
def sun(x, y, r=40):
    return ''.join(thin(x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a), x + (r + 24) * math.cos(a), y + (r + 24) * math.sin(a), ORG, 5) for a in (k * math.pi / 4 for k in range(8))) + circ(x, y, r, YEL)
def cloud(x, y, s=1, f='#cfd6e4'):
    return sc(circ(-30, 10, 26, f) + circ(0, -8, 34, f) + circ(34, 8, 28, f) + rect(-52, 10, 112, 28, f, 14).replace('class="o"', 'class="o" stroke="none"'), x, y, s)
def rain(x0, y0, n, dy=70): return ''.join(thin(x0 + i * 22, y0 + (i % 2) * 14, x0 + i * 22 - 8, y0 + 34 + (i % 2) * 14, BLUE, 5) for i in range(n))
def palm(x, y, s=1):
    b = path('M0,0 Q10,-60 -4,-130', 'none', 12, '#8b5a2b')
    for a in (-160, -120, -75, -30, 15):
        r = math.radians(a); b += path(f'M-4,-130 Q{70 * math.cos(r):.0f},{-130 + 60 * math.sin(r) - 30:.0f} {110 * math.cos(r):.0f},{-130 + 110 * math.sin(r) + 20:.0f}', 'none', 7, '#3f9a45')
    return sc(b, x, y, s)
def tree(x, y, leafy, s=1):
    b = rect(-12, -120, 24, 120, BROWN, 6)
    if leafy: return sc(b + circ(0, -170, 70, '#4f9a45') + circ(-50, -140, 45, '#5fae4a') + circ(50, -140, 45, '#5fae4a'), x, y, s)
    br = ''.join(thin(0, -110 - k * 6, dx, -170 - k * 20, BROWN, 8) for k, dx in enumerate((-70, 70, -40, 45, 0)))
    return sc(b + br, x, y, s)
b = title('Wet and dry sides of a mountain') + poly([(60, 520), (330, 170), (400, 170), (740, 520)], '#8aa05a') + poly([(260, 250), (330, 170), (400, 170), (440, 215)], '#f4f4f4')
b += cloud(200, 235, 1) + rain(140, 275, 6) + sun(640, 120, 36) + T(200, 560, 'Heavy rain') + T(600, 560, 'Dry and sunny')
put(HAB, 'term.3', b)
b = rect(20, 90, 370, 420, '#dff1fb', 14) + poly([(20, 500), (120, 250), (200, 380), (290, 220), (390, 500)], '#f4f4f4') + sun(310, 160, 28)
b += rect(410, 90, 370, 420, '#b9c3d4', 14) + cloud(560, 160, 1, '#8d96a6') + rain(470, 200, 12) + palm(520, 500, .9) + palm(670, 500, .8)
put(HAB, 'term.1', title('Two very different places') + b + T(205, 560, 'Clear and snowy') + T(595, 560, 'Heavy monsoon rain'))
b = rect(0, 0, 800, 600, '#4aa3df', 0) + el(400, 310, 300, 220, '#f6e9bf', 10) + el(400, 310, 255, 180, '#5fae4a', 10) + el(330, 290, 80, 55, '#4f9a45', 20) + el(480, 340, 90, 60, '#4f9a45', -10) + T(400, 590, 'An island from above', 't')
put(HAB, 'term.5', b)
b = title('Teak tree: summer and monsoon') + ground(480) + tree(200, 480, False, 1.6) + tree(600, 480, True, 1.6) + T(200, 560, 'Summer: bare') + T(600, 560, 'Monsoon: green')
put(HAB, 'term.9', b)
b = title('Pencil roots poke up through mud') + rect(-10, 300, 820, 300, '#7a5a3a', 0) + rect(360, 110, 80, 200, BROWN, 10) + path('M360,300 Q300,300 240,330 M440,300 Q500,300 560,330', 'none', 14, BROWN)
b += ''.join(thin(x, 300, x, 300 - 40 - (i * 37 % 55), '#5a3f26', 9) for i, x in enumerate(range(60, 760, 38)) if not 330 < x < 470)
put(HAB, 'term.10', b + T(400, 565, 'Wet mud', 's').replace('class="s"', 'class="s" fill="#fff6e0"'))
LAYERS = ('Broad-leaved forest', '#3f9a45'), ('Oak and rhododendron', '#6fae4f'), ('Fir trees', '#2f6f48'), ('Grass', '#c8d56a'), ('Snow', '#f4f4f4')
PEAK = '30,540 255,90 480,540'
b = title('Plants change with height') + f'<clipPath id="mt"><polygon points="{PEAK}"/></clipPath><g clip-path="url(#mt)">'
for k, (nm, col) in enumerate(LAYERS): b += rect(0, 540 - (k + 1) * 90, 520, 91, col, 0).replace('class="o"', '')
b += '</g>' + f'<polygon class="o" points="{PEAK}" fill="none"/>'
for k, (nm, col) in enumerate(LAYERS): b += thin(255, 495 - k * 90, 490, 495 - k * 90, GREY, 2) + T(500, 501 - k * 90, nm, 's', 'start')
put(HAB, 'expl.5', b + T(130, 575, 'Colder as you go up'))
# --- Where life lives
b = title('Slab pushes slab: mountains rise') + rect(60, 360, 340, 60, '#8b7a6a', 6) + rect(400, 360, 340, 60, '#a98f7a', 6) + rect(60, 420, 680, 120, '#e0872e', 0) + T(400, 490, 'Hot rock below', 's')
b += poly([(360, 360), (400, 260), (440, 360)], '#8b7a6a') + poly([(330, 360), (365, 300), (400, 360)], '#a98f7a') + poly([(400, 360), (435, 290), (470, 360)], '#8b7a6a') + arrow(120, 330, 250, 330) + arrow(680, 330, 550, 330)
put(LIFE, 'term.5', b)
def coast(sea_y, label, new=False):
    b = rect(0, 100, 380, 380, '#dff1fb', 10) + rect(0, sea_y, 380, 480 - sea_y, '#4aa3df', 0) + poly([(0, 480), (0, 250), (120, 250), (380, 480)], '#c9b17a')
    return b + (thin(210, 330, 301, 410, '#e8c030', 12) if new else '') + T(190, 520, label)
b = title('Sea high, sea low') + sc(coast(330, 'Sea high'), 10, 0) + sc(coast(410, 'Sea low: new dry land (yellow)', True), 410, 0)
put(LIFE, 'term.9', b)
b = title('Two chains, one bead different')
for r, y in enumerate((220, 340)):
    for i in range(14): b += circ(95 + i * 45, y, 17, BASE['ATGC'[(i * 3 + 1) % 4]] if not (r and i == 7) else PUR)
put(LIFE, 'term.18', b + circ(95 + 7 * 45, 340, 27, 'none').replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:5"') + T(400, 470, 'Same, except one bead'))
b = title('A coconut floats between shores') + rect(0, 300, 800, 300, BLUE, 0) + poly([(0, 300), (0, 230), (150, 300)], '#c9b17a') + poly([(800, 300), (800, 230), (650, 300)], '#c9b17a')
b += path('M60,360 Q130,320 200,360 T340,360 T480,360 T620,360 T760,360', 'none', 6, '#dff1fb') + circ(400, 318, 55, '#7a5a3a') + circ(385, 308, 8, '#4a3220') + circ(415, 308, 8, '#4a3220') + circ(400, 333, 8, '#4a3220')
put(LIFE, 'term.3', b)
b = title('A leaf printed in rock') + poly([(120, 480), (80, 230), (300, 130), (610, 160), (720, 330), (640, 500), (320, 520)], '#8f8f98') + el(400, 320, 170, 70, '#7a7a84', -20)
b += thin(250, 380, 560, 260, '#6a6a74', 5) + ''.join(thin(250 + t * 31, 380 - t * 12, 280 + t * 31 + 0, 340 - t * 12 - 0, '#6a6a74', 3) for t in range(1, 10)) 
put(LIFE, 'term.7', b)
# --- Medicines and modern living
def glass(cx, top, h, w, liquid, level=1.0, label=''):
    y = top + h * (1 - level)
    return f'<path d="M{cx - w / 2},{y} H{cx + w / 2} L{cx + w / 2 - 8},{top + h} H{cx - w / 2 + 8} Z" fill="{liquid}"/>' + f'<path class="o n" d="M{cx - w / 2},{top} L{cx - w / 2 + 8},{top + h} H{cx + w / 2 - 8} L{cx + w / 2},{top}"/>'
def clock(x, y, r=26): return circ(x, y, r, 'white') + thin(x, y, x, y - r + 8, INK, 4) + thin(x, y, x + r - 10, y, INK, 4)
def tablet_strip(x, y, n, w=44, done=0):
    b = rect(x, y, n * w + 10, 70, STEEL, 8)
    return b + ''.join(circ(x + 27 + i * w, y + 35, 15, '#fffdf5' if i >= done else STEEL) for i in range(n))
b = title('Three glasses, three strengths') + ''.join(glass(150 + i * 250, 170, 260, 130, c, .8) for i, c in enumerate(('#6b3a1a', '#b8844f', '#e6cfa6')))
b += clock(275, 300) + clock(525, 300) + T(150, 480, 'Dark') + T(400, 480, 'Paler') + T(650, 480, 'Very pale')
put(MED, 'term.12', b)
b = title('Too little, works, too much') + ''.join(glass(150 + i * 250, 130, 260, 130, c, .8) for i, c in enumerate(('#e6cfa6', '#b8844f', '#5a2f12')))
put(MED, 'expl.10', b + T(150, 470, 'Too little') + T(400, 470, 'Works') + T(650, 470, 'Too much'))
b = title('Measure to the line: 5 ml') + path('M300,160 L320,470 Q400,495 480,470 L500,160 Z', '#eef7fb') + path('M311,330 L489,330 L480,470 Q400,495 320,470 Z', '#e8a0c0', 0) + path('M300,160 L320,470 Q400,495 480,470 L500,160', 'none')
b += ''.join(thin(308, y, 350, y, INK, 4) for y in (200, 250, 400)) + T(520, 322, '5 ml', 's', 'start') + thin(310, 330, 515, 330, RED, 4)
put(MED, 'term.10', b)
b = title('Ten tablets, five days') + tablet_strip(70, 180, 10, 48) + ''.join(rect(480 + (i % 5) * 55 - 10, 330 + (i // 5) * 55, 50, 50, '#fffdf5', 4) + (circ(495 + (i % 5) * 55, 355 + (i // 5) * 55, 22, 'none').replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:5"') if i < 5 else '') + T(495 + (i % 5) * 55, 362 + (i // 5) * 55, str(i + 1)) for i in range(10))
put(MED, 'term.11', b)
def pill(x, y, f=PINK, w=70, rot=0): return f'<g transform="rotate({rot} {x} {y})">' + rect(x - w / 2, y - 22, w, 44, f, 22) + thin(x, y - 22, x, y + 22, INK, 3) + '</g>'
b = title('Two tablets that look the same') + pill(230, 300, '#fffdf5', 160) + pill(570, 300, '#fffdf5', 160) + T(230, 420, 'Medicine') + T(570, 420, 'Starch only')
put(MED, 'term.20', b)
b = title('Count each group') + rect(60, 130, 320, 380, '#fffdf5', 8) + rect(420, 130, 320, 380, '#fffdf5', 8) + T(220, 180, 'Group A') + T(580, 180, 'Group B')
for x0, n in ((100, 7), (460, 4)):
    for k in range(n): b += thin(x0 + (k % 5) * 18, 230 + (k // 5) * 60, x0 + (k % 5) * 18, 280 + (k // 5) * 60, INK, 5) if k % 5 < 4 else thin(x0 - 8, 280 + (k // 5) * 60, x0 + 64, 235 + (k // 5) * 60, INK, 5)
b += T(220, 470, 'Total: 7') + T(580, 470, 'Total: 4')
put(MED, 'term.22', b)
def stem(x, y, h, n):
    b = thin(x, y, x, y - h, '#3f9a45', 8)
    for k in range(n): b += el(x + (22 if k % 2 else -22), y - 40 - k * (h - 60) / max(n - 1, 1), 22, 10, '#5fae4a', -30 if k % 2 else 30)
    return b
b = title('Remedy and control') + glass(230, 200, 260, 190, '#dff1fb', .6) + glass(570, 200, 260, 190, '#dff1fb', .6)
for x, n in ((230, 4), (570, 4)): b += ''.join(stem(x + dx, 430, h, 3) for dx, h in ((-40, 170), (0, 210), (40, 150)))
put(MED, 'term.18', b + T(230, 520, 'Remedy') + T(570, 520, 'Control'))
b = title('A cold over ten days') + path('M120,500 H700 M120,500 V110', 'none', 5) + T(410, 560, 'Days') + T(55, 305, 'How bad', 's', 'middle')
pts = [(120 + i * 64.4, 500 - 330 * [0, .35, 1, .85, .6, .4, .25, .12, .05, 0][i]) for i in range(10)]
b += line(pts, 7, 'stroke="#e8593b"') + ''.join(dot(x, y, 7) for x, y in pts) + ''.join(T(x, 530, str(i + 1), 's') for i, (x, y) in enumerate(pts) if i % 2 == 0)
b += el(pts[2][0] + 60, pts[2][1] - 25, 26, 14, STEEL, -20) + thin(pts[2][0] + 80, pts[2][1] - 32, pts[2][0] + 150, pts[2][1] - 55, STEEL, 8) + T(pts[2][0] + 100, pts[2][1] - 70, 'Spoon of cough syrup'.replace('cough syrup', 'syrup'), 's')
put(MED, 'expl.12', b)
b = title('Medicine box: out of reach') + rect(0, 150, 800, 450, '#f3e2c0', 0) + rect(60, 330, 680, 26, BROWN, 4) + rect(260, 190, 280, 140, '#e8f2f8', 10)
b += rect(260, 190, 280, 30, '#6fb3d8', 10) + rect(285, 238, 90, 36, 'none', 4).replace('class="o"', 'class="o" stroke-dasharray="6 5"') + rect(395, 238, 40, 70, 'none', 4).replace('class="o"', 'class="o" stroke-dasharray="6 5"') + rect(450, 250, 70, 40, 'none', 4).replace('class="o"', 'class="o" stroke-dasharray="6 5"')
put(MED, 'term.8', b + T(400, 420, 'Closed, on a high shelf') + thin(150, 356, 150, 590, BROWN, 14) + thin(650, 356, 650, 590, BROWN, 14))
rods = ''.join(el(520 + dx, 280 + dy, 34, 14, '#7ab648', a) for dx, dy, a in ((0, 0, 20), (90, 60, -30), (20, 120, 70), (110, 160, 10), (-10, 210, -20)))
b = title('A strip of tablets and the germs it fights') + tablet_strip(50, 260, 5, 62) + rect(50, 330, 330, 18, RED, 9) + rods + T(215, 420, 'Red line on the back') + T(580, 545, 'Bacteria')
put(MED, 'term.9', b)
# --- modern living
def globin(cx, cy): return circ(cx, cy, 80, '#d9d6ea') + ''.join(circ(cx + 55 * math.cos(a), cy + 55 * math.sin(a), 14, '#b9b3da') for a in (k * math.pi / 3 for k in range(6))) + circ(cx, cy, 18, RED) + T(cx, cy + 6, 'Fe', 's').replace('class="s"', 'class="s" fill="#fff"')
b = title('Haemoglobin: four iron atoms') + ''.join(globin(x, y) for x, y in ((290, 220), (510, 220), (290, 420), (510, 420))) + T(400, 580, 'Iron (Fe) in red')
put(MOD, 'term.45', b)
pts = [(400 + (110 + 6 * i) * math.cos(i * .42), 310 + (110 + 6 * i) * .8 * math.sin(i * .42)) for i in range(36)]
put(MOD, 'term.46', title('A big molecule: many small balls joined') + line(pts, 5, 'stroke="#4a4560"') + ''.join(circ(x, y, 14, ('#4aa3df', '#a77bd6', '#7ab648')[i % 3]) for i, (x, y) in enumerate(pts)))
def cup(cx, cy, tea): return f'<path class="o" d="M{cx - 80},{cy - 70} L{cx - 60},{cy + 50} H{cx + 60} L{cx + 80},{cy - 70} Z" fill="white"/>' + el(cx, cy - 70, 80, 18, tea) + f'<path class="o n" d="M{cx + 78},{cy - 40} q55,5 -5,70"/>'
put(MOD, 'setup.e1.1', title('Two white cups on white paper') + rect(60, 150, 680, 380, 'white', 6) + cup(250, 330, '#2f1a0e') + cup(550, 330, '#9a5a2a') + T(250, 470, 'Iron pan tea') + T(550, 470, 'Steel vessel tea'))
def pan(cx, kind):
    if kind == 'kadai': return f'<path class="o" d="M{cx - 120},{250} Q{cx},{360} {cx + 120},{250} Z" fill="#3a3a44"/>' + el(cx, 250, 120, 18, '#9a5a2a') + thin(cx - 120, 250, cx - 150, 235, INK, 9) + thin(cx + 120, 250, cx + 150, 235, INK, 9)
    return rect(cx - 90, 220, 180, 130, STEEL, 10) + el(cx, 222, 90, 16, '#9a5a2a') + thin(cx + 90, 260, cx + 160, 250, INK, 10)
b = title('Same tea, two pans') + rect(80, 360, 640, 100, '#6a6a74', 10) + ''.join(el(x, 378, 70, 12, '#4a4a54') + ''.join(poly([(x + k * 24 - 8, 375), (x + k * 24, 340), (x + k * 24 + 8, 375)], ORG) for k in (-2, -1, 0, 1, 2)) for x in (240, 560))
put(MOD, 'setup.e1.0', b + pan(240, 'kadai') + pan(560, 'steel') + T(240, 520, 'Iron kadai') + T(560, 520, 'Steel vessel'))
b = title('Pulse count') + rect(80, 120, 640, 400, '#fffdf5', 6) + thin(80, 200, 720, 200, INK, 4) + thin(80, 300, 720, 300, INK, 4) + thin(80, 400, 720, 400, INK, 4) + thin(460, 120, 460, 520, INK, 4)
b += T(90, 170, 'When', 's', 'start') + T(480, 170, 'Beats', 's', 'start') + T(90, 260, 'At rest', 's', 'start') + T(90, 360, 'After the walk', 's', 'start') + T(90, 460, 'One minute later', 's', 'start')
put(MOD, 'setup.e2.2', b)
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

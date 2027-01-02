"""The pictures of sci.genetics.mutations.L5: cards, steps, flashcards.
python3 app/build/drawings_py/rw_mutations_l5.py <out dir>   writes <key>.svg; render with render_svg.js, add with add_drawing.py.
Everywhere: A red, T yellow, G green, C blue, U violet; an orange ring or an orange tile edge marks what changed."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, circ, dot, el, g, line, poly, wrap
from l45_h4 import dashed, path, rect
from l5_two_strands import TEAL, big
O = sys.argv[1]
COL = {'A': '#ee8273', 'T': '#f5cd45', 'G': '#7cc264', 'C': '#6aa9e6', 'U': '#b993d6', '?': '#d5d8e0', ' ': '#ffffff'}
ORG, GREY, PUR, RED, WHITE, SKIN, WOOD = '#e8711a', '#c9ced8', '#b49ae0', '#d23c2a', '#ffffff', '#c98f65', '#d9b98a'
BEAD = {'Glu': '#8fd0c6', 'Val': '#e8711a', 'Pro': '#d9c2f0', 'His': '#f3c58a', 'Leu': '#b9d98a', 'Thr': '#f2a9b8', 'Ala': '#8fd0c6'}
def save(key, title, body, foot=None):
    t = big(400, 50, title, 34 if len(title) < 38 else 28) if title else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + (big(400, 580, foot, 26 if len(foot) < 54 else 24, TEAL) if foot else '')))
def L(x, y, s, size=25, col=INK, a='start'): return big(x, y, s, size, col, a)
def M(x, y, s, size=25, col=INK): return big(x, y, s, size, col)
def arr(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def tile(x, y, ch, s=46, mark=False):
    b = rect(x - s / 2, y - s / 2, s, s, COL.get(ch, WHITE), 7)
    if mark: b += f'<rect x="{x - s / 2 - 5}" y="{y - s / 2 - 5}" width="{s + 10}" height="{s + 10}" rx="11" fill="none" stroke="{ORG}" stroke-width="7"/>'
    return b + (big(x, y + s * .23, ch, round(s * .64)) if ch.strip() else '')
def row(x, y, text, s=46, step=None, marks=(), gap3=0):
    step = step or s + 4; b = ''
    for i, ch in enumerate(text): b += tile(x + i * step + (i // 3) * gap3, y, ch, s, i in marks)
    return b
def pairs(x, y, top, bot, s=46, step=None, marks=(), bmarks=(), gap=26):
    step = step or s + 4; b = ''
    for i, (a, c) in enumerate(zip(top, bot)):
        if a != '_' and c != '_': b += line([(x + i * step, y + s / 2), (x + i * step, y + s / 2 + gap)], 5)
    for i, a in enumerate(top): b += tile(x + i * step, y, a, s, i in marks) if a != '_' else ''
    for i, a in enumerate(bot): b += tile(x + i * step, y + s + gap, a, s, i in bmarks) if a != '_' else ''
    return b
def bead(x, y, name, r=36, size=24): return circ(x, y, r, BEAD.get(name, '#f6e3a8')) + big(x, y + 8, name, size)
def enz(x, y, name, rx=75, ry=45, f=PUR, size=24): return el(x, y, rx, ry, f) + big(x, y + 8, name, size)
def face(x, y, r=30, f=SKIN, hair='#3a2a22'):
    return circ(x, y, r, f) + path(f'M{x - r},{y - 2} A{r},{r} 0 0 1 {x + r},{y - 2} Q{x},{y - r * .9} {x - r},{y - 2}Z', hair) + dot(x - r * .35, y + 4, 3.5) + dot(x + r * .35, y + 4, 3.5) + path(f'M{x - r * .35},{y + r * .45} Q{x},{y + r * .75} {x + r * .35},{y + r * .45}', w=3)
def person(x, y, shirt='#4aa3a0', s=1):
    return g(path('M-45,120 Q-45,40 0,40 Q45,40 45,120Z', shirt) + face(0, 0), x, y, s)
def hand(x, y, rot=0, s=1): # a pointing hand, the tip of the finger at x, y
    return g(path('M0,0 Q-10,2 -10,14 L-10,62 Q-34,66 -34,92 L-34,120 L34,120 L34,80 Q34,62 10,60 L10,14 Q10,2 0,0Z', SKIN), x, y, s, rot)
def pencil(x, y, rot=0, f='#f2c14e', s=1): return g(poly([(0, 0), (-9, -24), (9, -24)], '#f3e2c0') + rect(-9, -130, 18, 106, f, 2) + rect(-9, -146, 18, 16, '#ee9db0', 3) + dot(0, -4, 4), x, y, s, rot)
def timer(x, y, t, s=1): return g(rect(-46, -80, 92, 160, '#2b3350', 14) + rect(-37, -62, 74, 118, '#eaf4ff', 4) + big(0, 8, t, 30), x, y, s)
def strip(x, y, w, h=40, text='', size=23): return rect(x, y, w, h, WHITE, 3) + (big(x + w / 2, y + h * .5 + size * .35, text, size) if text else '')
def rice(x, y, h=150, stem='#5f9e43', grain='#e6c34a', leafc='#7cc264', grains=True, s=1, drop=False):
    b = path(f'M0,0 Q4,{-h * .6} 30,{-h}', w=6, col=stem) + path(f'M0,0 Q-20,{-h * .4} -46,{-h * .62}', w=6, col=leafc) + path(f'M0,0 Q14,{-h * .3} 44,{-h * .45}', w=6, col=leafc)
    pts = [(34, -h + 2), (44, -h + 12), (52, -h + 25), (58, -h + 39), (62, -h + 54), (24, -h + 14), (32, -h + 27), (39, -h + 41), (44, -h + 56)]
    if grains:
        b += path(f'M30,{-h} Q54,{-h + 10} 56,{-h + 66}', w=4, col=stem)
        for i, (px, py) in enumerate(pts): b += el(px, py, 5, 9, grain, -18) if not drop or i > 6 else ''
        if drop: b += ''.join(el(px, py, 5, 9, grain, r) for px, py, r in ((66, -52, 30), (48, -30, 70), (80, -4, 85), (30, 0, 95), (58, 2, 80), (98, 0, 95), (76, -24, 10)))
    return g(b, x, y, s)
def seedling(x, y, c='#5f9e43', s=1): return g(path('M0,0 Q-3,-34 -20,-58', w=7, col=c) + path('M0,0 Q0,-40 2,-70', w=7, col=c) + path('M0,0 Q5,-34 24,-54', w=7, col=c), x, y, s)
def sun(x, y, r=42): return ''.join(line([(x + math.cos(a) * (r + 10), y + math.sin(a) * (r + 10)), (x + math.cos(a) * (r + 26), y + math.sin(a) * (r + 26))], 5, 'stroke="#f2a516"') for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def virus(x, y, r=34, f='#e9a0a8', spike='ball', sc=None):
    b = ''
    for k in range(10):
        a = k * math.pi / 5; x1, y1, x2, y2 = x + r * math.cos(a), y + r * math.sin(a), x + (r + 13) * math.cos(a), y + (r + 13) * math.sin(a)
        b += line([(x1, y1), (x2, y2)], 4) + (circ(x2, y2, 5, sc or RED) if spike == 'ball' else rect(x2 - 6, y2 - 6, 12, 12, sc or '#3f7fc4', 1))
    return b + circ(x, y, r, f)
def cross(x, y, s=20, w=8): return line([(x - s, y - s), (x + s, y + s)], w, f'stroke="{RED}"') + line([(x - s, y + s), (x + s, y - s)], w, f'stroke="{RED}"')
def dish(x, y, r, n, seed=1, f='#fbeec2', c='#4d9a57'):
    R = random.Random(seed); b = circ(x, y, r, f); pts = []
    while len(pts) < n:
        a, d = R.uniform(0, 6.28), (r - 16) * math.sqrt(R.random()); p = (x + d * math.cos(a), y + d * math.sin(a))
        if all(math.dist(p, q) > 17 for q in pts): pts.append(p)
    return b + ''.join(circ(round(px), round(py), 6, c) for px, py in pts)
def rcell(x, y, s=1): return g(el(0, 0, 34, 28, '#e0463c') + f'<ellipse cx="0" cy="0" rx="15" ry="11" fill="#b72f2c"/>', x, y, s)
def scell(x, y, rot=0, s=1): return g(path('M-42,18 Q0,-42 42,18 Q0,-10 -42,18Z', '#b72f2c'), x, y, s, rot)
def blood(y, h=120): return f'<rect x="-10" y="{y}" width="820" height="{h}" fill="#fbd9d3"/>' + line([(-10, y), (810, y)], 6) + line([(-10, y + h), (810, y + h)], 6)
def panel(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 14)

# ---------- cards
save('expl.0.0', 'The two sides of the ladder', L(60, 200, 'one side') + pairs(250, 190, 'GAGCTACC', 'CTCGATGG', 54, 62, gap=70) + L(60, 325, 'other side') + M(400, 430, 'A with T', 30) + M(400, 475, 'G with C', 30))
b = ''
for i, (t, lab) in enumerate((('GAGCTA', 'before'), ('GTGCTA', 'copy 1'), ('GTGCTA', 'copy 2'), ('GTGCTA', 'copy 3'))):
    y = 120 + i * 125; b += L(70, y + 9, lab, 28) + row(260, y, t, 54, 62, (1,) if i else ()) + (arr(415, y + 38, 415, y + 84) if i < 3 else '')
save('expl.0.1', None, b + L(620, 250, 'A became T', 26, ORG))
b = row(75, 150, 'CACCTGACTCCTGAGGAG', 34, 37, gap3=8)
for i, n in enumerate('His Leu Thr Pro Glu Glu'.split()):
    x = 75 + 37 + i * (111 + 8); b += path(f'M{x - 48},180 L{x - 48},192 L{x + 48},192 L{x + 48},180', w=4) + arr(x, 200, x, 258, 5) + (line([(x + 36, 300), (x + 83, 300)], 6) if i < 5 else '') + bead(x, 300, n)
save('expl.1.0', 'Three letters name one bead', b + M(400, 390, 'His histidine, Leu leucine, Thr threonine', 25) + M(400, 428, 'Pro proline, Glu glutamic acid', 25), 'The beads are amino acids. Together they make a protein.')
chain = [(470, 250), (510, 205), (565, 190), (620, 205), (660, 245), (672, 300), (650, 350), (600, 375), (545, 368), (505, 335), (530, 295), (580, 275), (620, 300), (585, 325)]
cs = list(BEAD.values())
b = line([(70, 290), (350, 290)], 6) + ''.join(circ(70 + i * 40, 290, 18, cs[i % 7]) for i in range(8)) + arr(375, 290, 430, 290) + line(chain, 6) + ''.join(circ(x, y, 24, cs[i % 7]) for i, (x, y) in enumerate(chain)) + circ(578, 240, 15, '#eaf4ff') + line([(590, 228), (668, 150)], 4) + L(600, 138, 'oxygen')
save('expl.1.1', 'The chain folds into a shape', b + M(210, 360, 'the chain') + M(580, 450, 'the folded protein'), 'A real one has many more beads.')
b = ''
for i, (t, lab, m, st) in enumerate((('GAGGAG', 'before', (), 0), ('GAGGTG', 'swapped', (4,), 0), ('GAG_AG', 'lost', (), 0), ('GAGGAAG', 'added', (5,), 0))):
    y = 130 + i * 115; b += L(50, y + 10, lab, 29)
    for k, ch in enumerate(t):
        x = 260 + k * 62
        b += tile(x, y, ch, 54, k in m) if ch != '_' else f'<rect x="{x - 27}" y="{y - 27}" width="54" height="54" rx="7" fill="none" stroke="{ORG}" stroke-width="5" stroke-dasharray="8 7"/>'
save('expl.2.0', 'Three small changes', b)
b = ''
for y, t, m in ((150, 'THECATATETHERAT', (5,)), (330, 'THECAATETHERAT', ())):
    for i, ch in enumerate(t): x = 62 + i * 45 + (i // 3) * 12; b += rect(x - 21, y - 25, 42, 50, '#eaf4ff' if (i // 3) % 2 else '#fdf0c8', 6) + big(x, y + 11, ch, 31, INK) + (f'<rect x="{x - 26}" y="{y - 30}" width="52" height="60" rx="9" fill="none" stroke="{ORG}" stroke-width="6"/>' if i in m else '')
save('expl.2.1', None, b + M(400, 95, 'Read it three letters at a time') + M(330, 235, 'Take this T away', 26, ORG) + arr(330, 250, 330, 288, 5, ORG) + M(400, 420, 'From here on, every group is different.', 27))
SEG = {'A': '#8fd0c6', 'B': '#f2a9b8', 'C': '#f5cd45', 'D': '#b9d98a'}
def chrom(x, y, t, w=76):
    b = ''
    for i, ch in enumerate(t):
        fl = ch.islower(); b += rect(x + i * w, y, w, 48, SEG.get(ch.upper(), GREY), 4) + (g(big(0, 11, ch.upper(), 30), x + i * w + w / 2, y + 24, 1, 180) if fl else big(x + i * w + w / 2, y + 35, ch if ch in SEG else '', 30))
    return b
save('expl.3.0', 'Changes in long stretches', L(40, 133, 'before') + chrom(290, 100, 'ABCD') + L(40, 228, 'copied twice') + chrom(290, 195, 'ABBCD') + L(40, 323, 'turned around') + chrom(290, 290, 'AcbD') + L(40, 418, 'moved to') + L(40, 448, 'another one') + chrom(290, 400, 'ABD') + chrom(545, 400, 'xxC') + M(400, 505, 'The letters here stand for long stretches, not for single bases.', 24), None)
b = ''
for i, (n, k) in enumerate(((20, 2), (21, 3), (22, 2))):
    cx = 160 + i * 240
    for j in range(k): x = cx + (j - (k - 1) / 2) * 50; b += rect(x - 15, 170 + i * 12, 30, 130 - i * 15, '#b9a3e0' if j < 2 else ORG, 15) + rect(x - 15, 296 - i * 3, 30, 130 - i * 15, '#b9a3e0' if j < 2 else ORG, 15)
    b += M(cx, 480, f'number {n}', 28)
save('expl.3.1', 'Three copies of chromosome 21', b)
# copying
b = pairs(70, 200, 'GACTAG', 'CTGATC', 46, 52, gap=36) + M(200, 360, 'not opened yet')
old = 'GACTTACC'; new = 'CTG'
b = L(40, 130, 'old side', 26) + row(190, 125, 'GACATTGCATG', 46, 52) + ''.join(line([(190 + i * 52, 148), (190 + i * 52, 208)], 5) for i in range(7) if i != 3) + row(190, 231, 'CTGCAAC', 46, 52, (3,)) + L(40, 240, 'new side', 26) + enz(560, 250, 'DNA polymerase', 118, 52, size=26) + arr(690, 250, 760, 250) + M(346, 330, 'C across from A:', 26, ORG) + M(346, 362, 'this doesn\'t fit', 26, ORG) + M(400, 470, 'DNA polymerase moves to the right', 26) + M(400, 505, 'and adds one letter after the other.', 26)
save('expl.4.0', 'Building the new side', b)
b = ''
for i, (n, w, lab) in enumerate((('10,000', 560, 'wrong letters put in'), ('100', 80, 'left after the enzyme\'s own check'), ('1', 10, 'left after the second team'))):
    y = 130 + i * 145; b += rect(60, y, w, 56, [RED, ORG, '#f5cd45'][i], 6) + L(60 + w + 20, y + 41, n, 38) + L(60, y + 92, lab, 27)
save('expl.4.1', 'Of 100 crore copied letters', b, 'The bars are not to scale.')
b = L(40, 330, 'old side') + row(190, 325, 'GTGTGTGT', 46, 52) + L(40, 225, 'new side') + row(190, 222, 'CA', 46, 52) + tile(268, 138, 'C', 46, True) + tile(320, 138, 'A', 46, True) + line([(242, 196), (256, 166)], 5) + line([(294, 196), (326, 166)], 5) + row(294, 222, 'CACA', 46, 52)
b += ''.join(line([(190 + i * 52, 245), (190 + i * 52, 302)], 5) for i in range(6)) + L(370, 145, 'this CA sticks out', 26, ORG) + arr(500, 222, 600, 222) + M(400, 430, 'The new side goes on growing to the right', 26) + M(400, 464, 'and gets one CA too many.', 26)
save('expl.4.2', 'In repeats the sides can slide', b)
# damage
b = pairs(100, 250, 'GA_TCCGAUTGA', 'CTCAGGCTGACT', 46, 54, (8,), gap=40)
b += f'<rect x="{208 - 23}" y="227" width="46" height="46" rx="7" fill="none" stroke="{ORG}" stroke-width="5" stroke-dasharray="8 7"/>' + tile(208, 160, 'G', 46) + M(208, 115, 'fell off', 25, ORG)
b += L(470, 160, 'was a C, now a U', 25, ORG) + line([(532, 172), (532, 214)], 4, f'stroke="{ORG}"')
b += circ(370, 368, 11, '#fff') + circ(370, 386, 11, '#fff') + M(370, 430, 'a bit of oxygen', 25, ORG) + M(370, 460, 'sticks to this G', 25, ORG)
save('expl.5.0', 'Damage from inside the cell', b)
b = sun(110, 110) + ''.join(line([(180 + k * 26, 130 + k * 4), (300 + k * 30, 250)], 4, 'stroke="#8a5bd1"') for k in range(3)) + L(330, 170, 'ultraviolet light', 26, '#6d3fb8')
xs = [90 + i * 62 for i in range(11)]; ys = [300, 300, 300, 300, 282, 282, 300, 300, 300, 300, 300]
b += ''.join(line([(x, y + 20), (x, 400)], 5) if i not in (4, 5) else '' for i, (x, y) in enumerate(zip(xs, ys))) + ''.join(tile(x, y, ch, 50, i in (4, 5)) for i, (x, y, ch) in enumerate(zip(xs, ys, 'GACATTGCAGT'))) + row(90, 420, 'CTGTAACGTCA', 50, 62) + line([(364, 282), (374, 282)], 10, f'stroke="{ORG}"') + M(369, 500, 'these two T\'s are joined to each other', 26, ORG)
save('expl.5.1', 'Two T\'s joined by sunlight', b)
# repair
save('expl.6.0', 'Which letter was here?', pairs(190, 220, 'GAT?TAC', 'CTAGATG', 62, 70, (3,), gap=60) + L(28, 228, 'damaged', 26, ORG) + L(28, 350, 'whole', 26))
b = ''
for i, (t, mk, lab) in enumerate((('GAT?TAC', (3,), '1. found'), ('GA___AC', (), '2. cut out'), ('GATCTAC', (2, 3, 4), '3. filled in'), ('GATCTAC', (), '4. joined'))):
    x, y = (60 if i % 2 == 0 else 450), (120 if i < 2 else 375); b += M(x + 130, y - 42, lab, 27) + pairs(x, y, t, 'CTAGATG', 38, 43, mk, gap=24)
b += enz(190, 245, 'repair enzyme', 100, 30) + f'<rect x="519" y="101" width="124" height="38" rx="6" fill="none" stroke="{ORG}" stroke-width="5" stroke-dasharray="8 7"/>' + enz(190, 500, 'polymerase', 90, 30) + enz(580, 500, 'ligase', 62, 30, '#f5cd45')
save('expl.6.1', None, b)
b = ''
for i, (n, lab, lab2) in enumerate((('one letter', 'a single damaged base', ''), ('about 30 letters', 'a bulge, like two joined T\'s', ''), ('hundreds of letters', 'a pair that doesn\'t fit', 'right after copying'))):
    y = 125 + i * 150; w = (16, 150, 400)[i]; b += rect(70, y, 660, 20, '#8fd0c6', 4) + rect(70, y + 34, 660, 20, '#8fd0c6', 4) + f'<rect x="{400 - w / 2}" y="{y - 4}" width="{w}" height="28" fill="#fff6e0" stroke="{ORG}" stroke-width="5" stroke-dasharray="9 7"/>' + L(70, y - 18, lab + (', ' + lab2 if lab2 else ''), 25) + M(400, y + 92, 'cut out: ' + n, 25, ORG)
save('expl.6.2', 'Three repair teams', b, 'Not to scale.')
b = L(40, 105, 'the broken one') + pairs(65, 145, 'GATC___TGAC', 'CTAG___ACTG', 42, 50, gap=18) + ''.join(f'<rect x="{65 + i * 50 - 21}" y="{yy - 21}" width="42" height="42" rx="7" fill="none" stroke="{ORG}" stroke-width="4" stroke-dasharray="7 6"/>' for i in (4, 5, 6) for yy in (145, 205)) + L(40, 345, 'the sister copy') + pairs(65, 385, 'GATCAAGTGAC', 'CTAGTTCACTG', 42, 50, gap=18, marks=(4, 5, 6), bmarks=(4, 5, 6)) + arr(315, 345, 315, 245, 7, ORG) + L(335, 300, 'read here what is missing', 25, ORG)
save('expl.7.0', 'Reading the sister copy', b)
save('expl.7.1', 'Joining the two ends', L(40, 120, 'before the break') + pairs(65, 160, 'GATCAAGTGAC', 'CTAGTTCACTG', 42, 50, gap=18, marks=(4, 5, 6), bmarks=(4, 5, 6)) + arr(315, 270, 315, 335) + L(40, 385, 'joined again') + pairs(140, 425, 'GATCTGAC', 'CTAGACTG', 42, 50, gap=18) + line([(315, 395), (315, 515)], 5, f'stroke="{ORG}"'), 'Three pairs of letters are lost.')
b = ''
for i, (t, bt, lab, lab2) in enumerate((('GAUTG', 'CTGAC', 'damaged', 'C has become U'), ('GAUTG', 'CTAAC', 'copied once', 'A goes in across from U'), ('GATTG', 'CTAAC', 'copied again', 'T goes in across from A'))):
    y = 105 + i * 165; b += pairs(80, y, t, bt, 48, 56, (2,) , (2,), gap=20) + L(400, y + 20, lab, 29) + L(400, y + 58, lab2, 25, ORG) + (arr(192, y + 102, 192, y + 130) if i < 2 else '')
save('expl.8.0', None, b)
b = panel(25, 80, 355, 440) + panel(420, 80, 355, 440) + M(202, 125, 'a cell in the skin', 27) + M(597, 125, 'an egg cell', 27)
R = random.Random(4)
for r in range(7):
    for c in range(7): x, y = 70 + c * 44 + (r % 2) * 10, 180 + r * 44; b += circ(x, y, 19, ORG if (r, c) in ((3, 3), (3, 4), (2, 3), (4, 3)) else '#f0cfae') + dot(x, y, 5)
b += circ(490, 250, 40, ORG) + dot(490, 250, 9) + arr(540, 250, 590, 250) + g(path('M-38,120 Q-60,40 0,36 Q60,40 38,120Z', ORG) + circ(0, 0, 42, ORG) + dot(-14, 2, 4) + dot(14, 2, 4) + path('M-12,16 Q0,26 12,16', w=3) + path('M-42,64 L-70,40', w=18, col=ORG) + path('M42,64 L70,40', w=18, col=ORG), 675, 240, .95) + M(597, 430, 'every cell of the baby', 25) + M(597, 462, 'has the change', 25) + M(202, 505, 'a small patch', 25)
save('expl.8.2', None, b, 'Orange: cells with the change.')
# neutral
b = ''
for i in range(100): x, y = 65 + (i % 25) * 27, 150 + (i // 25) * 62; b += rect(x, y, 24, 40, ORG if i in (36, 71) else '#dfe2e8', 3)
for i in (3, 14, 22, 29, 41, 48, 57, 66, 83, 95): b += dot(77 + (i % 25) * 27, 170 + (i // 25) * 62, 9, RED)
save('expl.9.0', 'One long strip of DNA in 100 parts', b + rect(120, 440, 26, 34, ORG, 3) + L(160, 467, 'names beads of a protein') + dot(133, 510, 9, RED) + L(160, 518, 'a change that came up by chance'))
b = ''
for i, t in enumerate(('GCT', 'GCC', 'GCA', 'GCG')): y = 130 + i * 110; b += row(120, y, t, 60, 66, (2,)) + arr(310, y, 520, 290 + (y - 290) * .25, 5)
save('expl.9.1', 'Four ways to say alanine', b + bead(620, 290, 'Ala', 70, 40))
b = L(60, 145, 'one copy') + rect(60, 165, 260, 40, GREY, 6) + cross(190, 185, 26) + arr(340, 185, 430, 185) + L(450, 195, 'no protein') + L(60, 325, 'the other copy') + rect(60, 345, 260, 40, '#8fd0c6', 6) + arr(340, 365, 430, 365) + ''.join(circ(480 + (i % 5) * 52, 335 + (i // 5) * 52, 20, '#8fd0c6') for i in range(10)) + M(590, 455, 'enough protein', 26)
save('expl.9.2', 'Two copies of the same gene', b)
# sickle
b = ''
for y, t, bs, lab, m in ((140, 'CCTGAGGAG', 'Pro Glu Glu', 'most people', ()), (370, 'CCTGTGGAG', 'Pro Val Glu', 'with the change', (4,))):
    b += L(40, y + 10, lab) + row(290, y, t, 44, 49, m, 14)
    for i, n in enumerate(bs.split()): x = 339 + i * 161; b += (line([(x + 38, y + 90), (x + 123, y + 90)], 6) if i < 2 else '') + bead(x, y + 90, n, 38, 26)
save('expl.10.0', 'One letter, one bead', b, 'Glu is glutamic acid, and Val is valine.')
b = L(30, 110, 'round, soft cells') + blood(130, 110) + ''.join(rcell(80 + i * 105, 168 + (i % 2) * 36) for i in range(7)) + arr(640, 110, 750, 110) + L(30, 320, 'stiff, curved cells') + path('M-10,340 L400,340 Q480,345 520,372 L810,372 L810,428 L520,428 Q480,455 400,460 L-10,460Z', '#fbd9d3', 6) + ''.join(scell(x, y, r) for x, y, r in ((440, 385, 20), (500, 395, 95), (430, 420, -30), (360, 378, 60), (340, 418, 10), (270, 400, -20), (180, 378, 30), (90, 400, 80))) + rcell(200, 425) + L(560, 335, 'stuck here', 26, ORG) + line([(600, 345), (530, 385)], 5, f'stroke="{ORG}"')
save('expl.10.1', 'In the blood vessels', b, 'Vessel and cells are drawn very much bigger than they are.')
b = ''
for i, (n, a1, a2, a3) in enumerate((('none', 'healthy, but', 'not protected', 'from malaria'), ('one', 'usually well,', 'and protected', 'from malaria'), ('two', 'sickle cell', 'disease, needs', 'a doctor\'s care'))):
    x = 145 + i * 255; b += panel(x - 115, 75, 230, 450) + M(x, 115, f'{n} changed', 26) + person(x, 170, ('#4aa3a0', '#d98fb0', '#7a9fd9')[i])
    for k in (0, 1): b += rect(x - 80, 312 + k * 42, 160, 30, ORG if k >= 2 - i else GREY, 6)
    b += M(x, 430, a1, 25) + M(x, 463, a2, 25) + M(x, 496, a3, 25)
save('expl.11.0', None, b, 'The two bars are the two copies of the gene.')
def mosq(x, y, s=1): return g(el(0, 0, 30, 8, '#5a4636', 10) + circ(-34, -8, 9, '#5a4636') + line([(-42, -4), (-64, 12)], 4) + el(8, -18, 30, 9, '#e6f0fa', -20) + ''.join(line([(k * 12, 5), (k * 18 + 6, 28), (k * 22, 44)], 3) for k in (-1, 0, 1)), x, y, s)
b = panel(25, 80, 365, 440, '#e9f5e1') + panel(410, 80, 365, 440, '#f3ecdc') + M(207, 125, 'with malaria', 28) + M(592, 125, 'without malaria', 28) + mosq(110, 190) + mosq(290, 175, .9) + mosq(330, 250, .8) + person(190, 240, '#d98fb0') + person(592, 240, '#d98fb0') + rect(120, 380, 140, 24, GREY, 5) + rect(120, 412, 140, 24, ORG, 5) + rect(522, 380, 140, 24, GREY, 5) + rect(522, 412, 140, 24, ORG, 5) + M(207, 485, 'the change protects', 26) + M(592, 485, 'the change does nothing', 26)
save('expl.11.1', None, b, 'The same person, with one changed copy, in two places.')
# conditions
wheel = lambda x, y, s=1: g(path('M-20,-40 L-20,10 L34,10', w=8) + circ(0, 30, 40, 'none') + dot(0, 30, 6) + circ(42, 56, 13, WHITE) + path('M-16,-52 Q-20,-6 8,-4 L36,0 L36,36', w=16, col='#d98fb0') + face(-8, -92, 26), x, y, s)
b = panel(25, 80, 365, 440) + panel(410, 80, 365, 440) + M(207, 125, 'medical model', 28) + M(592, 125, 'social model', 28) + person(130, 240, '#eef3f8', 1.1) + path('M112,300 Q130,345 150,300', w=5) + person(290, 290, '#d98fb0', .85) + M(207, 455, 'How can we help', 25) + M(207, 487, 'the body?', 25)
b += rect(660, 190, 90, 190, '#d9b98a', 4) + rect(682, 240, 46, 140, '#8a5a3a', 3) + poly([(440, 400), (660, 380), (750, 380), (750, 400)], '#b9c3a5') + wheel(560, 318, .95) + M(592, 455, 'How can we change', 25) + M(592, 487, 'the building?', 25)
save('expl.12.0', None, b)
# cancer
b = ''
for i in range(5):
    x = 75 + i * 110; b += circ(x, 260, 42, '#f6dcc3') + circ(x, 260, 14, '#d8b2cf') + ''.join(dot(x - 24 + k * 16, 232, 8, RED) for k in range(min(i, 4))) + (arr(x + 46, 260, x + 66, 260, 5) if i < 4 else '')
for k, (dx, dy) in enumerate(((0, 0), (52, -34), (52, 34), (104, 0), (104, -66), (104, 66), (0, -68), (0, 68), (156, -34), (156, 34))): b += circ(590 + dx, 260 + dy, 29, '#f6dcc3') + ''.join(dot(590 + dx - 18 + q * 12, 260 + dy - 9, 5.5, RED) for q in range(4)) + circ(590 + dx, 260 + dy + 10, 8, '#d8b2cf')
save('expl.13.0', 'Several changes, one after the other', b + line([(60, 400), (560, 400)], 5) + arr(540, 400, 575, 400) + M(310, 440, 'many years', 28) + M(665, 420, 'these go on', 25) + M(665, 450, 'dividing', 25), 'Each red dot is a change in a gene that controls dividing.')
# rice grains
ground = lambda y, x=0, w=800: f'<rect x="{x}" y="{y}" width="{w}" height="{600 - y}" fill="#cdb38a"/>'
save('expl.14.0', None, ground(450) + rice(200, 452, 190, s=1.7, drop=True) + rice(560, 452, 190, s=1.7) + M(210, 65, 'wild rice', 30) + M(590, 65, 'with the change', 30) + M(210, 560, 'ripe grains fall', 27) + M(590, 560, 'ripe grains stay', 27))
def field(x, kind):
    b = panel(x, 95, 240, 370, '#dff0fb') + f'<rect x="{x + 3}" y="380" width="234" height="82" fill="#cdb38a"/>'
    for i in range(7):
        odd = {'a': (3,), 'b': (3,), 'c': (0, 1, 3, 4, 6)}[kind]; c = '#8a4fc0' if i in odd else '#5f9e43'
        if kind == 'b' and i not in odd: c = '#a08a5a'
        b += seedling(x + 30 + i * 30, 392, c, .9 if i % 2 else 1.05)
    if kind == 'b': b += f'<rect x="{x + 3}" y="250" width="234" height="135" fill="#5aa9dc" opacity=".55"/>' + path(f'M{x + 4},250 q20,-12 39,0 t39,0 t39,0 t39,0 t39,0 t39,0', w=4, col='#2f6fb5')
    return b
fl = field(20, 'a') + field(280, 'b') + field(540, 'c') + M(140, 145, 'before') + M(400, 145, 'the flood') + M(660, 145, 'a year later') + M(140, 505, 'one is different', 24) + M(400, 505, 'most of them die', 24) + M(660, 505, 'now many have it', 24)
save('expl.15.0', None, fl, 'Purple: plants who can live through a flood.')
b = M(400, 48, 'If the virus made the change', 27) + ''.join(dish(115 + i * 190, 150, 75, n, 5 + i) for i, n in enumerate((3, 4, 3, 2))) + M(400, 300, 'If the change came earlier, by chance', 27) + ''.join(dish(115 + i * 190, 402, 75, n, 15 + i) for i, n in enumerate((0, 1, 24, 2)))
save('expl.16.0', None, b + ''.join(M(115 + i * 190, 255, t, 24) + M(115 + i * 190, 507, u, 24) for i, (t, u) in enumerate((('3', 'none'), ('4', '1'), ('3', 'very many'), ('2', '2')))), 'Each green dot is a family that lived.')
pts = [(-50, -45), (5, -62), (55, -38), (-62, 8), (0, -5), (48, 18), (-35, 55), (18, 48), (84, -12)]
b = circ(140, 230, 105, '#fbeec2') + ''.join(circ(140 + x, 230 + y, 9, '#4d9a57') for x, y in pts) + circ(140 + 48, 230 + 18, 17, 'none') + arr(255, 230, 295, 230) + rect(330, 130, 130, 60, '#8a5a3a', 10) + rect(372, 75, 46, 58, '#8a5a3a', 8) + el(395, 235, 78, 34, '#7b3f8f') + ''.join(dot(395 + x * .8, 235 + y * .38, 5, '#cfe7c8') for x, y in pts) + arr(490, 230, 530, 230) + circ(660, 230, 105, '#f6dada') + circ(660 + 48, 230 + 18, 9, '#4d9a57') + circ(660 + 48, 230 + 18, 17, 'none')
save('expl.16.1', 'The velvet stamp', b + M(140, 380, 'first dish') + M(140, 412, 'nine families') + M(395, 320, 'velvet') + M(660, 380, 'dish with an antibiotic', 24) + M(660, 412, 'only one grows') + M(400, 500, 'The ring marks the same place on both dishes.', 26))
R = random.Random(8); b = rect(40, 250, 720, 70, '#dfe2e8', 8) + rect(300, 250, 150, 70, '#fdf0c8', 4) + M(375, 295, 'CACACACA', 24)
save('expl.17.0', 'Changes don\'t fall evenly', b + ''.join(dot(x, 232 - (i % 3) * 20, 9, RED) for i, x in enumerate(range(305, 450, 11))) + ''.join(dot(x, 232, 9, RED) for x in (80, 190, 255, 520, 610, 735)) + M(375, 365, 'a stretch of repeats', 26) + M(375, 160, 'many changes', 26, RED) + M(640, 190, 'few changes', 26, RED))
def bush(x, leaf, fruit): return g(circ(-60, 20, 75, leaf) + circ(60, 20, 75, leaf) + circ(0, -40, 85, leaf) + ''.join(circ(a, b2, 15, fruit) for a, b2 in ((-80, 10), (-40, 50), (-10, -60), (30, -10), (70, 40), (85, -10), (-40, -20), (20, 60))) + rect(-14, 90, 28, 70, '#8a5a3a', 4), x, y_, 1)
y_ = 260
save('expl.18.0', None, bush(205, '#a89a4e', '#8f7f3a') + bush(595, '#5fae4a', '#e0342b') + M(205, 90, 'two kinds of colour cells', 26) + M(595, 90, 'three kinds', 26) + M(205, 480, 'fruits hard to see', 26) + M(595, 480, 'fruits easy to see', 26))
def grain(x, y, spots=False, s=1): return g(path('M0,-70 Q60,-60 58,10 Q50,70 0,80 Q-50,70 -58,10 Q-60,-60 0,-70Z', '#f6e6a8') + (''.join(circ(a, c, r, '#6b3fa0') for a, c, r in ((-20, -20, 13), (22, 6, 18), (-14, 36, 9), (20, -38, 7), (-36, 10, 6), (8, 54, 6))) if spots else ''), x, y, s)
b = rect(60, 160, 170, 50, '#b993d6', 4) + rect(230, 160, 110, 50, ORG, 4) + rect(340, 160, 170, 50, '#b993d6', 4) + M(285, 130, 'the piece', 25, ORG) + M(285, 250, 'gene for purple, broken in two', 25) + arr(530, 185, 590, 185) + grain(680, 180) + M(680, 295, 'pale', 25)
b += rect(115, 420, 340, 50, '#b993d6', 4) + rect(400, 340, 110, 42, ORG, 4) + path('M285,415 Q300,340 385,358', w=5, col=ORG) + arr(375, 356, 394, 360, 5, ORG) + M(285, 510, 'the gene works again', 25) + arr(530, 445, 590, 445) + grain(680, 430, True) + M(680, 545, 'purple dots', 25)
save('expl.19.0', 'A piece of DNA jumps out', b)
b = virus(110, 300, 42)
for i in range(8):
    y = 72 + i * 66; b += line([(168, 300), (400, y)], 3, 'stroke="#9aa3b5"') + (virus(440, y, 14, '#e9a0a8') if i == 2 else virus(440, y, 14, '#a9d3a5', 'sq') if i == 7 else virus(440, y, 14, '#d5d8e0', 'ball', '#9aa3b5') + cross(440, y, 13, 6))
b += L(500, 130, 'doesn\'t work any more', 24) + L(500, 213, 'same as before', 24) + L(500, 380, 'doesn\'t work any more', 24) + L(500, 525, 'other spikes, still works', 24) + M(110, 395, 'one virus')
save('expl.20.0', None, b, None)
def tree(x, n, top, w, seed=0):
    b = ''; 
    for sg in (-1, 1):
        b += line([(x, top), (x + sg * w, 440)], 6)
        for k in range(n): f = (k + 1) / (n + 1); px, py = x + sg * w * f, top + (440 - top) * f; b += line([(px - 16, py - 5 * sg), (px + 16, py + 5 * sg)], 7, f'stroke="{RED}"')
        b += circ(x + sg * w, 455, 20, '#8fd0c6' if sg < 0 else '#f3c58a')
    return b + circ(x, top, 14, '#6b5a8a')
save('expl.21.0', 'Counting the changes', tree(200, 3, 150, 130) + tree(600, 1, 320, 60) + M(200, 125, 'parted long ago') + M(600, 295, 'parted later') + M(200, 520, '3 and 3: 6 differences', 26) + M(600, 520, '1 and 1: 2 differences', 26) + line([(400, 110), (400, 480)], 3, 'stroke="#c9ced8"'), 'Top: the common ancestor. Below: two kinds living today.')
b = ground(430, 0, 560) + ''.join(rice(60 + i * 80, 432, 130, grains=True, grain='#a8cf7a') if i != 3 else rice(60 + i * 80, 432, 130, stem='#c9a23a', leafc='#dcbc55') for i in range(6)) + M(290, 250, 'this one is ripe already', 25) + arr(300, 262, 318, 292, 5) + path('M610,330 Q590,430 630,460 L740,460 Q780,430 760,330Z', '#c8743a') + el(685, 330, 76, 20, '#e6c34a') + path('M604,372 Q685,392 766,372', w=6, col=RED) + M(685, 510, 'seeds kept apart', 25)
save('expl.22.0', 'Keeping the odd one', b)
def pod(x, y, bigp=False): return seedling(x, y, '#5f9e43', .8) + ''.join(el(x + dx, y + 8, 9 if bigp else 6, 14 if bigp else 9, '#d9b06a') for dx in (-12, 2, 15))
b = ''.join(panel(20 + i * 260, 95, 240, 370, '#f6f1e2') for i in range(3)) + rect(70, 130, 140, 34, '#8a93a8', 6) + ''.join(line([(85 + k * 28, 172), (85 + k * 28, 330)], 4, f'stroke="{ORG}"') for k in range(5)) + ''.join(el(60 + (i % 7) * 27, 360 + (i // 7) * 26, 10, 7, '#a06a3a') for i in range(21))
b += ''.join(pod(320 + (i % 3) * 80, 220 + (i // 3) * 95, i == 4) for i in range(9)) + circ(400, 300, 50, 'none').replace('class="o"', f'class="o" style="stroke:{ORG};stroke-width:6"') + ''.join(pod(580 + (i % 3) * 80, 220 + (i // 3) * 95, True) for i in range(9))
save('expl.23.0', None, b + M(140, 505, 'many seeds, rays', 24) + M(400, 505, 'one is useful', 24) + M(660, 505, 'sown again', 24), 'The circled one has bigger groundnuts.')
b = panel(25, 80, 365, 440) + panel(410, 80, 365, 440) + M(207, 122, 'body cells', 28) + M(592, 122, 'an embryo', 28) + person(110, 240, '#7a9fd9', 1.1) + ''.join(circ(250 + (i % 3) * 45, 250 + (i // 3) * 45, 19, ORG) for i in range(6)) + arr(225, 300, 172, 300, 5) + M(207, 440, 'The change stays', 25) + M(207, 472, 'in this person.', 25)
b += ''.join(circ(460 + dx, 260 + dy, 20, ORG) for dx, dy in ((0, 0), (32, 0), (0, 32), (32, 32))) + arr(520, 278, 552, 278, 5) + person(590, 240, ORG, .85) + arr(634, 278, 662, 278, 5) + person(705, 240, ORG, .75) + M(590, 385, 'child', 24) + M(700, 385, 'their child', 24) + M(592, 440, 'The change is', 25) + M(592, 472, 'passed on.', 25)
save('expl.24.0', None, b)
b = ''; P5 = (('GATTACAGGTT', ()), ('GATCACAGGCT', ()), ('GATTACAGACT', ()), ('GTTTACAGGCT', ()), ('GATTACTGGCA', ()))
for i, (t, m) in enumerate(P5): y = 115 + i * 92; b += face(60, y, 30, ('#c98f65', '#8d5a3a', '#e2b08a', '#a9744d', '#6b4430')[i], ('#3a2a22', '#1f1712', '#6b4a2a', '#2a1d16', '#15100c')[i]) + row(135, y, t, 50, 58, m)
save('expl.25.0', 'Five people, the same place', b)
b = ''
for i, (t, lab, m) in enumerate((('GATTACAG', 'first', ()), ('GATCACAG', 'copy', (3,)), ('GATCACAG', 'next copy', (3,)))): y = 150 + i * 150; b += L(40, y + 10, lab, 28) + row(240, y, t, 56, 64, m) + (arr(464, y + 42, 464, y + 104) if i < 2 else '')
save('intro.0', None, b)

# ---------- steps
S1 = 'TCA ATT CGA GGC AAA TTA GGC TCT CTT GTT TTT CCA CAA AAG TCG'.split(); S2 = 'CGG TCA GCG CTA TCG TGT ATA GCA AAT ACC ACT GTA TAC CCC CAA'.split()
def table(x0, y0, rh=29, cw=184, size=23):
    B, A = 'TCAG', "Phe Phe Leu Leu Ser Ser Ser Ser Tyr Tyr Stop Stop Cys Cys Stop Trp Leu Leu Leu Leu Pro Pro Pro Pro His His Gln Gln Arg Arg Arg Arg Ile Ile Ile Met Thr Thr Thr Thr Asn Asn Lys Lys Ser Ser Arg Arg Val Val Val Val Ala Ala Ala Ala Asp Asp Glu Glu Gly Gly Gly Gly".split(); b = ''
    for i, a in enumerate(B):
        x = x0 + i * (cw + 8); b += rect(x, y0, cw, rh * 16 + 46, WHITE, 8) + f'<rect x="{x + 3}" y="{y0 + 3}" width="{cw - 6}" height="34" fill="{COL[a]}"/>' + big(x + cw / 2, y0 + 30, a, 28)
        for j, c in enumerate(B):
            if j % 2: b += f'<rect x="{x + 3}" y="{y0 + 40 + j * 4 * rh}" width="{cw - 6}" height="{rh * 4}" fill="#f1f3f7"/>'
            for k, e in enumerate(B): n = A[16 * i + 4 * j + k]; b += big(x + 12, y0 + 62 + (j * 4 + k) * rh, a + c + e, size, INK, 'start') + big(x + cw - 12, y0 + 62 + (j * 4 + k) * rh, n, size, RED if n == 'Stop' else INK, 'end')
    return b
paper = lambda x, y, groups, w=740, size=25, n='': strip(x, y, w, 52, ' '.join(groups), size) + (big(x + w - 14, y + 20, n, 18) if n else '')
b = ''.join(strip(60, 110 + i * 92, 470, 44, '', 23) + big(85, 142 + i * 92, n, 24, INK, 'start') + (arr(295, 160 + i * 92, 295, 196 + i * 92) if i < 4 else '') for i, n in enumerate(('Start', '1', '2', '3', '4')))
save('setup.e1.0', None, b + M(295, 90, 'copy, then copy the copy') + M(660, 190, 'my guess', 28) + M(660, 240, 'not checked') + rect(615, 255, 90, 60, WHITE) + M(660, 370, 'checked') + rect(615, 385, 90, 60, WHITE), 'and so on, until you have strip 6')
b = rect(60, 80, 297 * 1.25, 210 * 1.05, WHITE, 2) + ''.join(dashed([(60, 80 + k * 31.5), (431, 80 + k * 31.5)], RED, 4) for k in range(1, 7)) + L(460, 150, 'one A4 sheet') + L(460, 185, 'gives 7 strips,') + L(460, 220, 'each 3 cm wide') + M(400, 365, 'The Start strip (it is one long strip)', 26) + ''.join(strip(110, 385 + i * 56, 580, 48, '  '.join(S1[i * 5:i * 5 + 5]), 29) for i in range(3))
save('setup.e1.1', None, b.replace('  ', '&#160;&#160;&#160;'))
b = strip(40, 110, 560, 52, 'TCA&#160; ATT&#160; CGA&#160; GGC&#160; AAA&#160; TTA ...', 27) + L(40, 95, 'the newest strip') + strip(40, 245, 560, 52) + big(60, 281, 'TCA&#160; ATT', 27, INK, 'start') + L(40, 230, 'the next copy') + pencil(215, 275, 112) + timer(700, 205, '60 s') + rect(40, 420, 560, 52, '#d9c9a8', 3) + L(40, 405, 'the old strip, face down')
save('setup.e1.2', None, b)
b = L(40, 105, 'the strip you copied from') + strip(40, 120, 560, 52, 'TCA&#160; ATT&#160; CGA&#160; GGC&#160; AAA&#160; TTA ...', 27) + L(260, 235, 'your new copy') + strip(40, 250, 560, 52, 'TCA&#160; ATT&#160; CGA&#160; GGC&#160; AAA&#160; TTA ...', 27) + hand(182, 308, 0, 1.1) + timer(700, 205, '30 s') + line([(182, 176), (182, 246)], 5, f'stroke="{ORG}"')
save('setup.e1.3', None, b, 'Same place on both strips, one group after the other.')
b = L(40, 95, 'Start') + strip(40, 110, 560, 52, 'TCA&#160; ATT&#160; CGA&#160; GGC&#160; AAA&#160; TTA ...', 27) + L(40, 200, 'strip 2') + strip(40, 215, 560, 52) + pencil(640, 270, 35, RED) + M(300, 325, 'different letters', 26) + ''.join(rect(90 + c * 140, 340 + r * 55, 140, 55, WHITE, 0) for r in range(3) for c in range(4))
b += ''.join(M(300 + c * 140, 376, n, 24) for c, n in enumerate(('strip 2', 'strip 4', 'strip 6'))) + M(160, 431, 'no check', 24) + M(160, 486, 'check', 24)
save('setup.e1.4', None, b)
save('setup.e1.5', None, table(18, 22))
b = ''.join(strip(110, 120 + i * 62, 580, 52, '&#160;&#160;&#160;'.join(S2[i * 5:i * 5 + 5]), 29) for i in range(3)) + pencil(250, 480, 40) + timer(560, 420, '60 s')
save('setup.e1.6', 'The second day: other letters', b)
def cloth(f, n=10, seed=3, x=60, y=90, w=420, h=420, taken=0):
    R = random.Random(seed); b = rect(x, y, w, h, f, 6); pts = []
    while len(pts) < 2 * n:
        p = (R.uniform(x + 30, x + w - 30), R.uniform(y + 30, y + h - 30))
        if all(math.dist(p, q) > 48 for q in pts): pts.append(p)
    for i, (px, py) in enumerate(pts): r = R.uniform(0, 180); b += f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{15 if i < n else 13}" ry="{6 if i < n else 9}" fill="{"#fffdf6" if i < n else "#2a2630"}" stroke="#8b8f9c" stroke-width="2.5" transform="rotate({r:.0f} {px:.0f} {py:.0f})"/>'
    return b
bowl = lambda x, y, f='#d5dbe6': path(f'M{x - 70},{y} Q{x - 60},{y + 70} {x},{y + 72} Q{x + 60},{y + 70} {x + 70},{y}Z', f) + el(x, y, 70, 14, '#eef1f6')
ell = lambda x, y, f: f'<ellipse cx="{x}" cy="{y}" rx="18" ry="9" fill="{f}" stroke="#8b8f9c" stroke-width="3"/>'
save('setup.a1.0', None, cloth('#ffffff') + ell(540, 200, '#fffdf6') + L(575, 208, '10 white rice') + ell(540, 260, '#2a2630') + L(575, 268, '10 black urad'))
save('setup.a1.1', None, cloth('#ffffff', 10, 3) + hand(388, 322, -50, 1) + bowl(660, 260) + path('M520,300 Q560,180 640,235', w=5) + arr(630, 226, 646, 240, 5) + M(660, 385, 'into the bowl') + M(660, 440, 'then look away,') + M(660, 472, 'and take the next'))
tb = lambda x, y, cw, ch, heads, rows: ''.join(rect(x + c * cw, y + r * ch, cw, ch, WHITE, 0) for r in range(len(rows) + 1) for c in range(len(heads))) + ''.join(M(x + (c + .5) * cw, y + ch * .65, h, 24) for c, h in enumerate(heads)) + ''.join(M(x + .5 * cw, y + (r + 1.65) * ch, t, 24) for r, t in enumerate(rows))
save('setup.a1.2', None, cloth('#3a3644', 10, 9) + M(645, 130, 'how many are left') + tb(510, 150, 92, 60, ('round', 'white', 'black'), ('1', '2', '3')))
def grid(x0, y0, s, red=True, dots=()):
    b = ''.join(rect(x0 + c * s, y0 + r * s, s, s, ORG if 0 else ('#e0463c' if red and (r, c) in ((2, 7), (5, 1), (8, 4)) else WHITE), 0) for r in range(10) for c in range(10))
    return b + ''.join(M(x0 + (k + .5) * s, y0 - 12, str(k), 23) + M(x0 - 20, y0 + (k + .68) * s, str(k), 23) for k in range(10)) + ''.join(dot(x0 + (c + .5) * s, y0 + (r + .5) * s, s * .2) for r, c in dots)
save('setup.a2.0', None, grid(200, 90, 45) + M(425, 45, 'columns') + g(M(0, 0, 'rows'), 145, 320, 1, -90))
pf = lambda x, y: rect(x - 17, y - 11, 34, 22, WHITE, 3)
b = bowl(140, 190) + ''.join(pf(140 + dx, 180 + dy) for dx, dy in ((-36, 2), (0, -6), (34, 3), (-14, -18), (18, -20))) + bowl(140, 420) + ''.join(pf(140 + dx, 410 + dy) for dx, dy in ((-36, 2), (0, -6), (34, 3), (-14, -18), (18, -20))) + M(140, 130, 'row') + M(140, 360, 'column') + rect(238, 190, 56, 50, WHITE, 4) + M(266, 226, '4', 32) + rect(238, 420, 56, 50, WHITE, 4) + M(266, 456, '6', 32) + grid(365, 105, 40, True, ((4, 6),)) + arr(300, 220, 328, 282, 5, ORG) + path('M270,474 Q280,548 560,548 Q625,548 625,515', w=5, col=ORG)
save('setup.a2.1', None, b)
save('setup.a2.2', 'How many dots?', tb(100, 150, 200, 80, ('', 'on red', 'on others'), ('my guess', 'first try', 'second try')) + pencil(720, 480, 20))
MS = 'ATGAAACTGGATCCTTGGACAGTCGAATAA'
def msg(y, t, marks=(), s=22, x0=30, step=24, bars=True): return ''.join(tile(x0 + i * step, y, ch, s + 1, i in marks) for i, ch in enumerate(t)) + (''.join(line([(x0 + (k * 3 + 2.5) * step, y - 24), (x0 + (k * 3 + 2.5) * step, y + 24)], 4) for k in range(len(t) // 3)) if bars else '')
save('setup.a3.0', None, msg(34, MS, s=23, x0=28, step=25.6) + table(18, 70))
b = ''
for i, (t, m, lab) in enumerate((('CTG GAT CCT TGG', None, 'before'), ('CTC GAT CCT TGG', 2, 'change 1'), ('CTG GCT CCT TGG', 5, 'change 2'), ('CTG GAT CCT TGA', 15, 'change 3'), ('CTG GGA TCC TTG', 4, 'change 4'))):
    y = 105 + i * 92; b += L(30, y + 9, lab, 27); x = 205
    for k, ch in enumerate(t):
        if ch == ' ': x += 16; continue
        b += tile(x, y, ch, 42, (m is not None and ((i == 1 and k == 2) or (i == 2 and k == 5) or (i == 3 and k == 14) or (i == 4 and k == 4)))); x += 46
save('setup.a3.1', 'Groups 3 to 6 of your strip', b, 'The groups before and after them stay on your strip too.')
save('setup.a3.2', 'Fill in your table', ''.join(rect(40 + x, 110 + r * 68, w, 68, WHITE, 0) for r in range(6) for x, w in ((0, 170), (170, 390), (560, 170))) + M(125, 153, 'strip') + M(405, 153, 'the beads') + M(685, 153, 'different') + ''.join(M(125, 221 + i * 68, t) for i, t in enumerate(('message', 'change 1', 'change 2', 'change 3', 'change 4'))))
T1 = 'TCA&#160; ATT&#160; CGA&#160; GGC&#160; AAA&#160; TTA ...'
b = L(40, 90, 'the true strip') + strip(40, 105, 560, 52, T1, 27) + ''.join(strip(40, 240 + i * 75, 560, 52, f'copy {i + 1}', 27) for i in range(3)) + rect(640, 300, 130, 90, '#f0dfb6', 4) + line([(640, 300), (705, 350), (770, 300)]) + M(705, 425, 'the secret') + M(320, 500, 'six slips in each copy')
save('setup.ch1.0', None, b)
b = person(150, 130, '#4aa3a0', 1.1) + strip(60, 280, 180, 40, 'TCA ATT ...', 24) + person(450, 130, '#d98fb0', 1.1) + strip(330, 380, 400, 50, 'TCA&#160; ATT&#160; CGA&#160; ...', 27) + hand(450, 436, 0, .9) + path('M215,110 Q260,60 320,90 Q340,120 300,140 L240,140 L220,160 L225,135 Q205,125 215,110', WHITE) + M(270, 117, 'T C A', 23) + timer(700, 180, '30 s') + M(150, 365, 'reads aloud') + L(520, 480, 'follows on the copy')
save('setup.ch1.1', None, b)
save('setup.ch1.2', 'How good is each way?', tb(70, 140, 220, 80, ('', 'slips there', 'slips found'), ('A: alone', 'B: reading', 'my own way')) + pencil(745, 480, 15))
WX = {'Flood': '#6aa9e6', 'Dry year': '#f5cd45', 'Pest attack': '#7cc264', 'Salty water': '#b9c3d3'}
def rcard(x, y, n, c, w1, w2, w=120, h=200): return rect(x, y, w, h, WHITE, 10) + rice(x + w / 2 - 14, y + 84, 66, grain=c, s=.9) + M(x + w / 2, y + 112, n, 23) + ''.join(rect(x + 6, y + 122 + k * 37, w - 12, 33, WX[q], 5) + big(x + w / 2, y + 145 + k * 37, q.split()[0], 23) for k, q in enumerate((w1, w2)))
V = [('Red', '#c2452f', 'Flood', 'Pest attack'), ('Black', '#2a2630', 'Flood', 'Salty water'), ('Tall', '#a8cf7a', 'Dry year', 'Pest attack'), ('Brown', '#9a6a3a', 'Dry year', 'Salty water'), ('Purple', '#8a4fc0', 'Flood', 'Dry year'), ('Gold', '#e6b82a', 'Pest attack', 'Salty water')]
save('setup.g1.0', None, ''.join(rcard(12 + i * 131, 60, *v) for i, v in enumerate(V)) + ''.join(rect(330 + k * 3, 330 - k * 3, 130, 170, '#4a5a8a', 10) for k in range(6)) + M(410, 420, '16', 40, WHITE) + M(410, 545, 'weather cards, face down'))
save('setup.g1.1', None, M(150, 120, 'one kind', 30) + rcard(90, 190, *V[1]) + line([(300, 100), (300, 480)], 4, 'stroke="#c9ced8"') + M(545, 120, 'mixed', 30) + ''.join(rcard(340 + i * 142, 190, *V[k]) for i, k in enumerate((0, 3, 4))) + M(150, 450, '1 card') + M(545, 450, '3 different cards'))
b = rect(315, 30, 170, 130, WX['Flood'], 12) + M(400, 85, 'Flood', 34) + path('M345,115 q14,-12 27,0 t27,0 t27,0 t27,0', w=5) + ''.join(rcard(175 + i * 165, 200, *V[k]) for i, k in enumerate((0, 3, 4))) + M(235, 450, '2 points', 28, TEAL) + M(400, 450, '0', 28) + M(565, 450, '2 points', 28, TEAL)
save('setup.g1.2', None, b, 'The mixed field brings 4 points this year.')
seed = lambda x, y, r=0: el(x, y, 10, 7, '#6a8f3a', r)
R = random.Random(5); pts = []
while len(pts) < 40:
    a, q = R.uniform(0, 6.28), 165 * math.sqrt(R.random()); p = (400 + q * math.cos(a), 290 + q * math.sin(a))
    if all(math.dist(p, z) > 24 for z in pts): pts.append(p)
save('setup.p1.0', None, circ(400, 290, 220, '#c9ced8') + circ(400, 290, 195, '#cfe9f7') + ''.join(seed(x, y, R.uniform(0, 180)) for x, y in pts), '40 seeds, with water two fingers high')
b = circ(400, 290, 265, '#c9ced8') + rect(195, 130, 410, 320, '#fdfdfb', 14) + ''.join(seed(238 + c * 36, 180 + r * 72, (r * c * 37) % 180) for r in range(4) for c in range(10)) + ''.join(M(95, 188 + r * 72, str(r * 10 + 1), 26) + M(705, 188 + r * 72, str(r * 10 + 10), 23) for r in range(4))
save('setup.p1.1', None, b)
def ruler(x, y, mm, w): b = rect(x, y, w, 70, '#f7df9a', 3); st = w / mm; return b + ''.join(line([(x + k * st, y), (x + k * st, y + (30 if k % 10 == 0 else 22 if k % 5 == 0 else 13))], 3) + (M(x + k * st, y + 58, str(k), 23) if k % 10 == 0 and 0 < k < mm else '') for k in range(1, mm))
spr = lambda x, y, n: path(f'M{x},{y} Q{x + n * .5},{y - 12} {x + n},{y}', w=22, col=INK) + path(f'M{x},{y} Q{x + n * .5},{y - 12} {x + n},{y}', w=15, col='#f4f1dc') + el(x - 24, y, 42, 30, '#6a8f3a')
save('setup.p1.2', None, spr(180, 240, 190) + ruler(180, 300, 32, 540) + line([(180, 190), (180, 300)], 4, f'stroke="{ORG}"') + M(180, 175, 'start here', 25, ORG) + line([(370, 250), (370, 300)], 4, f'stroke="{ORG}"') + M(430, 200, 'tip', 25, ORG) + line([(420, 208), (378, 232)], 4, f'stroke="{ORG}"') + M(450, 420, 'millimetres'))
save('setup.p1.3', None, spr(110, 130, 420) + ruler(110, 180, 40, 640) + tb(130, 310, 180, 54, ('seed', 'day 3', 'day 4'), ('1', '2', '3')))
save('setup.p1.4', 'One bar for each seed', line([(110, 110), (110, 470), (740, 470)], 6) + ''.join(line([(100, 470 - k * 110), (120, 470 - k * 110)], 4) + M(70, 479 - k * 110, str(k * 20), 24) for k in range(4)) + ''.join(M(140 + k * 60, 505, str(k + 1), 24) for k in range(10)) + M(420, 545, 'number of the seed, up to 40') + g(M(0, 0, 'millimetres'), 30, 290, 1, -90) + pencil(600, 320, 30))

# ---------- what you need
def flat(key, items):
    n = len(items); cols = 4 if n > 6 else 3 if n > 4 else n if n < 4 else 2; b = ''
    rows_ = -(-n // cols)
    for i, (f, lab) in enumerate(items): r = i // cols; k = min(cols, n - r * cols); x = 400 + (i % cols - (k - 1) / 2) * (780 / cols); y = 300 + (r - (rows_ - 1) / 2) * 260; b += f(x, y - 20) + M(x, y + 100, lab, 24)
    save(key, None, b)
heap = lambda c: lambda x, y: ''.join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="13" ry="7" fill="{c}" stroke="#6b6f7c" stroke-width="2.5" transform="rotate({(k * 47) % 180} {x + dx} {y + dy})"/>' for k, (dx, dy) in enumerate([((i % 5 - 2) * 26 + (i // 5) * 4, (i // 5 - 1.5) * 26) for i in range(20)]))
sheet = lambda f=WHITE, ln=True: lambda x, y: rect(x - 50, y - 65, 100, 130, f, 3) + (''.join(line([(x - 34, y - 40 + k * 22), (x + 34, y - 40 + k * 22)], 3, 'stroke="#b9c3d3"') for k in range(5)) if ln else '')
pen = lambda x, y: pencil(x + 30, y + 55, 40, s=.9)
clothi = lambda f: lambda x, y: rect(x - 62, y - 62, 124, 124, f, 4)
er = lambda x, y: rect(x - 45, y - 18, 90, 40, '#ee9db0', 7) + rect(x - 45, y - 18, 36, 40, '#6aa9e6', 7)
strips = lambda n: lambda x, y: ''.join(rect(x - 75 + k * 3, y - 50 + k * 16, 150, 13, WHITE, 2) for k in range(n))
flat('flow.a1', [(heap('#fffdf6'), '20 rice grains'), (heap('#2a2630'), '20 urad grains'), (clothi(WHITE), 'white cloth'), (clothi('#3a3644'), 'black cloth'), (lambda x, y: bowl(x, y - 25), 'bowl'), (pen, 'pencil'), (sheet(), 'paper')])
flat('flow.a3', [(strips(5), '5 paper strips'), (lambda x, y: rect(x - 70, y - 60, 140, 120, WHITE, 4) + ''.join(rect(x - 64 + k * 33, y - 54, 29, 108, COL['TCAG'[k]], 2) for k in range(4)), 'code table'), (pen, 'pencil'), (er, 'eraser')])
flat('flow.ch1', [(strips(4), '4 paper strips'), (pen, 'pencil'), (lambda x, y: timer(x, y, '30 s', .8), 'phone timer'), (lambda x, y: person(x, y - 30, '#4aa3a0', .9), 'a grown-up')])
flat('flow.e1', [(strips(7), '2 sheets, 14 strips'), (pen, 'pencil'), (er, 'eraser'), (lambda x, y: timer(x, y, '60 s', .8), 'phone timer'), (sheet(), 'paper for results'), (lambda x, y: person(x, y - 30, '#4aa3a0', .9), 'a grown-up')])
flat('flow.p1', [(lambda x, y: ''.join(seed(x + (i % 8 - 3.5) * 20, y + (i // 8 - 2) * 20, i * 41 % 180) for i in range(40)), '40 moong seeds'), (lambda x, y: bowl(x, y - 25), 'steel bowl'), (lambda x, y: circ(x, y, 66, '#c9ced8') + circ(x, y, 50, '#e3e7ee'), 'steel plate'), (sheet('#fdfdfb', False), 'tissue'), (clothi('#a9cbe8'), 'cloth'), (lambda x, y: rect(x - 85, y - 15, 170, 34, '#f7df9a', 3) + ''.join(line([(x - 75 + k * 15, y - 15), (x - 75 + k * 15, y)], 3) for k in range(11)), 'ruler'), (pen, 'pencil'), (sheet(), 'paper')])
# ---------- summary and flashcards
save('summary', None, ''.join(strip(90 + i * 22, 70 + i * 88, 560, 52, T1 if i == 0 else '', 27) + (arr(340 + i * 22, 126 + i * 88, 350 + i * 22, 152 + i * 88) if i < 5 else '') for i in range(6)) + pencil(330, 190, 100))
save('term.3', 'Sequence', row(130, 260, 'GATTACAG', 66, 77) + arr(110, 350, 690, 350) + M(400, 400, 'read one after the other', 28))
save('term.19', 'A change in a body cell', path('M-10,330 Q300,250 560,300 Q640,300 700,270 L740,300 Q690,350 760,370 L740,400 Q650,390 560,410 Q300,470 -10,470Z', SKIN) + circ(330, 365, 20, ORG) + line([(330, 345), (420, 210)], 4) + circ(470, 170, 95, '#f6dcc3') + ''.join(circ(470 + dx, 170 + dy, 17, ORG if k in (4, 5, 8) else '#f0cfae') for k, (dx, dy) in enumerate([((i % 4 - 1.5) * 38, (i // 4 - 1) * 42) for i in range(12)])), 'The patch stays in this arm.')
drop_ = lambda x, n, sd: path(f'M{x},110 Q{x + 150},300 {x + 120},380 Q{x + 90},460 {x},460 Q{x - 90},460 {x - 120},380 Q{x - 150},300 {x},110Z', '#fbd9d3') + ''.join(rcell(x + dx, y, .62) for dx, y in [(-60, 400), (0, 420), (60, 400), (-70, 350), (-22, 365), (28, 360), (75, 350), (-50, 300), (0, 310), (50, 300), (-20, 255), (25, 255)][::1 if n > 6 else 3])
save('term.29', 'Thalassaemia', drop_(210, 12, 1) + drop_(590, 4, 2) + M(210, 510, 'enough haemoglobin', 26) + M(590, 510, 'too little haemoglobin', 26))
save('term.39', 'One gene is copied', rect(290, 110, 220, 50, '#6aa9e6', 6) + arr(400, 175, 400, 225) + rect(120, 245, 220, 50, '#6aa9e6', 6) + rect(460, 245, 220, 50, '#6aa9e6', 6) + arr(400, 310, 400, 360) + rect(120, 380, 220, 50, '#6aa9e6', 6) + rect(460, 380, 220, 50, '#6aa9e6', 6) + ''.join(rect(490 + k * 60, 380, 22, 50, c, 0) for k, c in enumerate((ORG, '#f5cd45', '#7cc264'))) + M(230, 470, 'the old work') + M(570, 470, 'free to change'))
save('term.43', 'Three variants of a virus', virus(150, 280, 62) + virus(400, 280, 62, '#a9d3a5', 'sq') + virus(650, 280, 62, '#c6b3e6', 'ball', '#f5cd45') + M(400, 440, 'The spikes on the outside differ.', 27))
import shutil
for a, c in (('term.10', 'expl.4.0'), ('term.14', 'expl.6.1'), ('term.24', 'expl.1.1'), ('term.32', 'expl.13.0'), ('term.37', 'expl.15.0'), ('term.40', 'expl.19.0'), ('term.45', 'expl.21.0'), ('term.50', 'expl.25.0'), ('expl.18', 'term.39')): shutil.copy(f'{O}/{c}.svg', f'{O}/{a}.svg')
# ---------- a changed branch, the story, the last flashcards and three rice cards
from people_scene import person as figure
def leafy(pts, c, vein, n=5):  # a branch through pts with pairs of pointed leaves
    (x0, y0), (x1, y1) = pts; a = math.degrees(math.atan2(y1 - y0, x1 - x0)); b = line([(x0, y0), (x1, y1)], 15) + line([(x0, y0), (x1, y1)], 8, 'stroke="#8a6a3a"')
    lf = lambda x, y, r, z: g(path('M0,0 C20,-30 70,-30 104,0 C70,30 20,30 0,0Z', c) + line([(6, 0), (88, 0)], 4, f'stroke="{vein}"'), x, y, z, r)
    for i in range(n): u = .28 + .68 * i / (n - 1); x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; z = 1 - .07 * i; b += lf(x, y, a - 62, z) + lf(x, y, a + 62, z)
    return b + lf(x1, y1, a, .8)
b = rect(345, 480, 110, 80, '#b5653a', 6) + rect(330, 462, 140, 26, '#c9764a', 6) + line([(400, 465), (400, 330)], 24) + line([(400, 465), (400, 330)], 16, 'stroke="#8a6a3a"')
b += leafy([(400, 400), (215, 250)], '#4f9a45', '#a9d39a') + leafy([(400, 345), (400, 150)], '#4f9a45', '#a9d39a') + leafy([(400, 400), (585, 250)], '#f2dc6a', '#b99a2a')
save('expl.8.1', None, b + M(645, 450, 'this whole branch', 27, ORG) + M(645, 484, 'grew from one', 27, ORG) + M(645, 518, 'changed cell', 27, ORG) + arr(640, 420, 585, 345, 6, ORG) + M(150, 450, 'the other branches', 27) + M(150, 484, "don't have", 27) + M(150, 518, 'the change', 27))
PF = '#7a2f8f'
def clump(x, y, s=1, feet='#8fbf6a'):  # a young rice plant; feet: the colour of the base of the stems
    b = ''.join(path(f'M{d * .25},0 Q{d * .4},{-70 - h * .3} {d},{-h}', w=9, col='#4f9a45') for d, h in ((-62, 120), (-34, 160), (-10, 184), (14, 190), (38, 158), (64, 118)))
    return g(b + ''.join(path(f'M{d * .25},4 L{d * .34},-46', w=10, col=feet) for d in (-62, -34, -10, 14, 38, 64)), x, y, s)
b = '<rect width="800" height="600" fill="#cfe8f5"/><rect y="200" width="800" height="400" fill="#b9a26a"/>' + ''.join(clump(x + (30 if r % 2 else 0), 258 + 26 * r, .34) for r in range(2) for x in range(20, 800, 62))
b += ''.join(figure(x, y, .95, c, ((-34, 84), (34, 84)), h, skirt=k) for x, y, c, h, k in ((80, 250, '#4aa3a0', 'short', None), (200, 235, '#e0a03a', 'plait', '#8a4f2a'), (620, 235, '#d98fb0', 'plait', '#4a6a9a'), (735, 250, '#6a8fd0', 'short', None), (525, 245, '#c9603a', 'short', None)))
b += figure(330, 290, 1.35, '#8a3f6a', ((-44, 72), (66, -14)), 'plait', skirt='#3f5f8a') + clump(419, 290, .92, PF) + circ(419, 268, 13, '#b9774a')
b += ''.join(clump(x, 590, .62) for x in range(30, 800, 92) if not 260 < x < 400)
save('story.0', None, b)
pot = lambda x, y, s=1, f='#b5653a': g(path('M-44,-50 L44,-50 L36,-34 C70,-10 60,46 30,54 L-30,54 C-60,46 -70,-10 -36,-34Z', f) + rect(-48, -60, 96, 16, f, 6), x, y, s)
b = '<rect width="800" height="600" fill="#ecd9b4"/>' + rect(470, 60, 290, 400, '#4a3526', 4) + ''.join(rect(486, y, 258, 12, '#8a6038', 2) + ''.join(pot(x, y - 32, .55) for x in (530, 615, 700)) for y in (170, 270, 370)) + '<rect y="460" width="800" height="140" fill="#c9a878"/>' + el(250, 540, 220, 34, '#d9b25a')
b += circ(198, 150, 24, '#9a9aa2') + figure(230, 250, 1.55, '#d9a93a', ((-25, 22), (25, 22)), 'grey', legs='#d9a93a', grown=True) + path('M120,540 C110,420 160,390 230,390 C310,390 400,470 420,530 Q270,560 120,540Z', '#d9a93a') + path('M184,262 L214,254 L286,400 L246,412Z', '#b5482f')
b += clump(520, 440, 1.05, PF) + el(520, 444, 62, 9, '#5a4030') + ''.join(path(f'M{520 + d * .26},442 L{520 + d * .36},392', w=11, col=PF) for d in (-62, -34, -10, 14, 38, 64)) + g(path('M-70,0 L70,0 L52,96 L-52,96Z', '#b5653a') + rect(-78, -14, 156, 22, '#c9764a', 5), 520, 462)
b += ''.join(line(p, 29) + line(p, 22, 'stroke="#b9774a"') + circ(*p[-1], 16, '#b9774a') for p in ([(268, 285), (350, 385), (474, 418)], [(196, 300), (300, 420), (462, 442)]))
save('story.2', None, b)
def chainlump(x, y, c, s=1): return g(''.join(circ(round(44 * math.cos(k * .9) * (1 - k * .045), 1), round(44 * math.sin(k * .9) * (1 - k * .045), 1), 15, c) for k in range(15)) + circ(0, 0, 13, WHITE), x, y, s)
save('term.26', None, rcell(170, 290, 3.6) + M(170, 440, 'a red blood cell', 27) + line([(215, 245), (425, 125)], 4) + line([(215, 335), (425, 455)], 4) + circ(540, 290, 200, '#fbd9d3') + chainlump(480, 230, '#e8711a') + chainlump(600, 230, '#d95a4a') + chainlump(480, 345, '#d95a4a') + chainlump(600, 345, '#e8711a') + M(540, 525, 'one haemoglobin, much larger', 27) + M(540, 560, 'white dots: oxygen', 26))
def viruscut(x, y, r): return ''.join(line([(x + r * math.cos(a), y + r * math.sin(a)), (x + (r + 34) * math.cos(a), y + (r + 34) * math.sin(a))], 7) + circ(x + (r + 38) * math.cos(a), y + (r + 38) * math.sin(a), 13, '#e8711a') for a in [(k + .5) * math.pi / 6 for k in range(12)]) + circ(x, y, r, '#c6b3e6') + circ(x, y, r - 22, '#fffaf0') + path(f'M{x - 72},{y} ' + ' '.join(f'q12,{-46 if k % 2 else 46} 24,0' for k in range(6)), w=8, col='#3b82c4')
save('term.41', 'A virus, cut open', viruscut(260, 300, 125) + L(520, 190, 'spikes', 29) + arr(512, 184, 396, 185, 4) + L(520, 310, 'coat of protein', 29) + arr(512, 302, 392, 300, 4) + L(520, 430, 'RNA or DNA', 29, '#2a6aa8') + arr(512, 422, 330, 322, 4), 'Far too small to see, even with a school microscope.')
save('term.54', 'How small is a virus particle?', circ(260, 330, 190, '#f6dcc3') + circ(260, 330, 62, '#d9b9e6') + M(260, 440, 'a cell', 29) + dot(482, 250, 4, '#d23c2a') + arr(620, 200, 496, 244, 5) + M(640, 145, 'one virus particle', 29) + M(640, 180, 'is this dot', 27), 'Particle: a very small piece of something.')
save('term.51', 'All the DNA, every letter of it', circ(190, 300, 150, '#f6dcc3') + circ(190, 300, 92, '#e6d6f5') + ''.join(g(path('M-9,-22 Q0,0 -9,22 M9,-22 Q0,0 9,22', w=8, col=c), 190 + dx, 300 + dy, .9, r) for dx, dy, c, r in ((-45, -30, '#6a4fb0', 20), (0, -48, '#d95a4a', -15), (42, -22, '#3b82c4', 30), (-35, 30, '#4f9a45', -30), (12, 10, '#e8711a', 10), (40, 42, '#8a4fc0', -20))) + M(190, 490, 'the DNA in one cell', 27) + arr(355, 300, 425, 300) + rect(445, 160, 320, 260, WHITE, 6) + ''.join(L(465, 205 + k * 44, s, 29) for k, s in enumerate(('ATGCCATGATCGT', 'ACGGTACTTAGCA', 'GGATCCTAGATTC', 'CATTGACGGATAC', 'TTAGC ... '))) + M(605, 465, 'written out, from the', 27) + M(605, 499, 'first letter to the last', 27))
for k, c, tall in ((2, '#a8cf7a', 1), (3, '#9a6a3a', 0), (5, '#e6b82a', 0)):
    P = lambda u: (250 + 310 * u ** 1.25, 520 - (440 if tall else 370) * u ** .72); pts = [P(i / 30) for i in range(31)]; b = line(pts, 14) + line(pts, 8, 'stroke="#c2a84a"')
    for i in range(7): x, y = P(.42 + .09 * i); b += el(x - 16, y + 26, 13, 27, c, -25) + (el(x + 26, y + 34, 13, 27, c, 30) if i else '')
    b += path('M450,440 L710,440 C705,520 650,552 580,552 C510,552 455,520 450,440Z', '#e7dfca') + ''.join(el(478 + 23 * i, 436 - (8 if i % 2 else 0), 13, 7, c, 20 if i % 2 else -15) for i in range(10))
    save(f'card.{k}', None, b)

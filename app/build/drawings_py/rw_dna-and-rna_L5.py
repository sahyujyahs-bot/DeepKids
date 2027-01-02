"""The pictures of sci.genetics.dna-and-rna.L5: the cards, the steps, the flashcards and a few more.
python3 app/build/drawings_py/rw_dna-and-rna_L5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: A red, T blue, G green, C yellow, U purple; old strands dark, new strands green,
RNA starters red; enzymes are round and purple."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly
from l45_h4 import rect, path, dashed, thin
import l5_two_strands
from l5_two_strands import big, ladder, TEAL, ORANGE, OLD
O = sys.argv[1]
LET = {'A': '#f5a08c', 'T': '#9fd0f2', 'G': '#b9dc96', 'C': '#fbe08a', 'U': '#cdb8f0'}
l5_two_strands.BASES = tuple(LET[c] for c in 'ATGC')
RED, PUR, WHITE, GREY, NEW, YEL, GRN = '#c9372c', '#b79be0', '#ffffff', '#c9c9d4', '#2aa79a', '#f6c744', '#8fca6a'
AA = {'Met': '#8fd0c6', 'Ala': '#f5a08c', 'Glu': '#9fd0f2', 'Phe': '#fbe08a', 'Leu': '#cdb8f0', 'Ser': '#f9c08a', 'Trp': '#f4a6b8', 'Asn': '#b9dc96', 'Cys': '#f6c744', 'Lys': '#d9c3a5', 'Gly': '#c9ced8'}
done = {}
def save(keys, title, body, foot=None, good=True):
    t = big(400, 50, title, 33 if len(title) < 42 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 54 else 23, TEAL if good else RED) if foot else ''
    for k in keys.split(): done[k] = 1; open(f'{O}/{k}.svg', 'w').write(wrap(t + body + f))
def arr(x1, y1, x2, y2, col=INK, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = 12 + w * 1.6; p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d))
    ex, ey = x2 - h * .7 * math.cos(a), y2 - h * .7 * math.sin(a)
    return thin(x1, y1, ex, ey, col, w) + f'<polygon points="{x2},{y2} {p(.5)[0]:.1f},{p(.5)[1]:.1f} {p(-.5)[0]:.1f},{p(-.5)[1]:.1f}" fill="{col}"/>'
def tile(x, y, c, w=40, f=None, h=None, col=INK):
    h = h or w * 1.1
    return rect(x, y, w, h, f or LET.get(c, WHITE), 6) + big(x + w / 2, y + h / 2 + w * .22, c, w * .62, col)
def tiles(x, y, s, w=40, gap=0, every=0, f=None):
    b, i = '', 0
    for c in s:
        if c == '_': b += f'<rect x="{x + 3}" y="{y + 3}" width="{w - 6}" height="{w * 1.1 - 6}" rx="6" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="6 6"/>'
        elif c != ' ': b += tile(x, y, c, w, f)
        i += 1; x += w + (gap if every and i % every == 0 else 0)
    return b
def brace(x, y, w, label, col=INK, fs=27): return line([(x + 4, y), (x + 4, y + 12), (x + w - 4, y + 12), (x + w - 4, y)], 4, f'stroke="{col}"') + big(x + w / 2, y + 42, label, fs, col)
def bead(x, y, n, r=34, fs=23): return circ(x, y, r, AA.get(n, WHITE)) + big(x, y + fs * .36, n, fs)
def cross(x, y, s=24): return thin(x - s, y - s, x + s, y + s, RED, 9) + thin(x - s, y + s, x + s, y - s, RED, 9)
def tick(x, y, s=20): return line([(x - s, y), (x - s * .3, y + s * .8), (x + s, y - s)], 9, f'stroke="{TEAL}"')
def rail(x1, x2, y, col=OLD, w=14): return thin(x1, y, x2, y, col, w)
def enz(x, y, name, rx=70, ry=42, fs=24, f=PUR): return el(x, y, rx, ry, f) + ''.join(big(x, y + fs * .36 + (k - (len(name.split('|')) - 1) / 2) * fs * 1.05, s, fs) for k, s in enumerate(name.split('|')))
def lad(x, y, h, c1=OLD, c2=OLD, w=44, n=4):
    b = ''.join(thin(x, y + h * (k + .5) / n, x + w, y + h * (k + .5) / n, '#a9a4b5', 6) for k in range(n))
    return b + thin(x, y, x, y + h, c1, 12) + thin(x + w, y, x + w, y + h, c2, 12)
def key(x, y, c, t): return rect(x, y - 20, 34, 24, c, 5) + big(x + 46, y, t, 24, INK, 'start')
def fork(neck, y, top=40, x0=40, end=765, half=18): # two old strands that open towards the right; the closed part begins at neck
    b = path(f'M{x0},{y - top - half} L{neck - 50},{y - top - half} L{neck},{y - half} L{end},{y - half}', w=12, col=OLD) + path(f'M{x0},{y + top + half} L{neck - 50},{y + top + half} L{neck},{y + half} L{end},{y + half}', w=12, col=OLD)
    return ''.join(thin(x, y - half + 6, x, y + half - 6, '#a9a4b5', 6) for x in range(neck + 14, end - 4, 24)) + b
def trna(x, y, anti, aa, s=1, w=34): # letters at the bottom (their top edge at y), the amino acid at the end of the short arm
    b = path(f'M{x},{y} L{x},{y - 120 * s} L{x + 62 * s},{y - 120 * s}', w=30 * s, col=INK) + path(f'M{x},{y} L{x},{y - 120 * s} L{x + 62 * s},{y - 120 * s}', w=23 * s, col=PUR)
    b += tiles(x - w * 1.5, y, anti, w)
    return b + (bead(x + 88 * s, y - 120 * s, aa, 30 * s, max(23 * s, 20)) if aa else '')

# ---------- the opening
b = ''
for y, t, s, r, ok in ((90, 'The whole message', 'AUGGCUGAAUUC', 'works', 1), (255, '1 letter lost', 'AUG_CUGAAUUC', 'ruined', 0), (420, '3 letters lost', 'AUG___GAAUUC', 'works again', 1)):
    b += big(40, y, t, 28, INK, 'start') + tiles(40, y + 18, s, 42) + arr(560, y + 42, 610, y + 42) + (tick(700, y + 24) if ok else cross(700, y + 24, 18)) + big(700, y + 84, r, 28, TEAL if ok else RED)
save('hook', '', b, 'How can losing 3 be better than losing 1?', False)
b = fork(520, 300, 90) + rail(40, 420, 222, NEW) + rail(40, 420, 378, NEW)
for x, y in ((520, 300), (420, 222), (420, 378)): b += circ(x, y, 34, YEL) + big(x, y + 14, '?', 42)
save('intro', 'The DNA ladder opens and is copied', b + big(620, 240, 'Who opens it?', 28) + big(230, 300, 'Who builds the new sides?', 28) + key(200, 500, OLD, 'old side') + key(450, 500, NEW, 'new side'))
T1, T2 = 'ATGCCATG', 'TACGGTAC'
save('intro.0', 'A small piece of the DNA ladder', big(400, 130, 'one side', 27, OLD) + rail(80, 720, 160) + tiles(88, 168, T1, 78) + tiles(88, 262, T2, 78) + rail(80, 720, 358) + big(400, 400, 'the other side', 27, OLD) + tile(190, 450, 'A', 50) + tile(244, 450, 'T', 50) + big(245, 540, 'A pairs with T', 26) + tile(500, 450, 'G', 50) + tile(554, 450, 'C', 50) + big(555, 540, 'G pairs with C', 26))
b = big(30, 110, 'DNA: one gene', 26, INK, 'start') + tiles(260, 70, 'ATGGCTGAA', 46) + tiles(260, 122, 'TACCGACTT', 46) + arr(470, 185, 470, 235) + big(500, 220, 'copied into RNA', 25, TEAL, 'start')
b += big(30, 290, 'RNA: message', 26, INK, 'start') + tiles(260, 250, 'AUGGCUGAA', 46) + ''.join(brace(260 + 138 * k, 306, 138, '', TEAL) for k in range(3)) + ''.join(arr(329 + 138 * k, 330, 329 + 138 * k, 390, TEAL, 5) for k in range(3))
b += rail(329, 605, 440, INK, 6) + ''.join(bead(329 + 138 * k, 440, n, 42, 26) for k, n in enumerate(('Met', 'Ala', 'Glu'))) + big(30, 448, 'Protein', 26, INK, 'start')
save('intro.1', 'From a gene to a protein', b + big(467, 525, 'Each bead is one amino acid', 25), 'Every three letters stand for one amino acid')

# ---------- copying
def tube(x, y, h, w=90): return f'<path class="o" d="M{x},{y} L{x},{y + h - w / 2} A{w / 2},{w / 2} 0 0 0 {x + w},{y + h - w / 2} L{x + w},{y}" fill="#e6f2fb"/>'
def band(x, y, c, w=82): return rect(x + 4, y, w, 20, c, 4)
HEAVY, MID, LIGHT = '#4d4660', '#8d80b8', '#d6cdf0'
R = random.Random(4); b = tube(140, 110, 370) + tube(470, 110, 370)
for k in range(16): b += rect(150 + R.randint(0, 54), 130 + k * 19, 18, 9, (HEAVY, LIGHT)[k % 2], 3)
b += arr(270, 290, 430, 290) + big(350, 255, 'spin', 27) + big(350, 335, 'very fast', 27) + band(470, 250, LIGHT) + band(470, 360, HEAVY) + big(580, 270, 'light DNA', 27, INK, 'start') + big(580, 380, 'heavy DNA', 27, INK, 'start')
save('expl.0.1', 'How to tell heavy DNA from light DNA', b + big(185, 525, 'heavy and light mixed', 24) + big(515, 525, 'each at its own level', 24))
b = ''.join(dashed([(150, y), (780, y)], '#9a93ad') + big(140, y + 9, t, 25, INK, 'end') for y, t in ((210, 'light'), (290, 'middle'), (370, 'heavy')))
for x, t, bs in ((200, 'at the start', ((360, HEAVY),)), (415, 'after 1 copying', ((280, MID),)), (630, 'after 2 copyings', ((280, MID), (200, LIGHT)))):
    b += tube(x, 110, 350) + ''.join(band(x, y, c) for y, c in bs) + big(x + 45, 505, t, 24)
save('expl.0.2', 'What Meselson and Stahl saw', b)
b = lad(378, 90, 100) + arr(350, 200, 250, 240) + arr(450, 200, 550, 240) + lad(200, 255, 100, OLD, NEW) + lad(556, 255, 100, NEW, OLD)
for x in (222, 578): b += arr(x - 20, 365, x - 80, 400) + arr(x + 20, 365, x + 80, 400)
b += lad(110, 415, 100, OLD, NEW) + lad(290, 415, 100, NEW, NEW) + lad(466, 415, 100, NEW, NEW) + lad(646, 415, 100, NEW, OLD)
save('expl.0.3', 'Where do the two old sides go?', b + key(30, 110, OLD, 'old side') + key(30, 150, NEW, 'new side') + big(770, 145, 'start', 25, INK, 'end') + big(770, 285, 'after 1', 25, INK, 'end') + big(785, 475, 'after 2', 25, INK, 'end'))

save('term.7', 'Replication: one ladder becomes two', lad(150, 200, 180) + arr(260, 290, 380, 290) + lad(460, 200, 180, OLD, NEW) + lad(620, 200, 180, NEW, OLD) + key(200, 490, OLD, 'old side') + key(450, 490, NEW, 'new side'))

def kid(x, y, d, c): # a child seen from the side, facing d = 1 (right) or -1
    return rect(x - 20, y + 30, 40, 62, c, 14) + line([(x - 9, y + 92), (x - 9, y + 128)], 8) + line([(x + 9, y + 92), (x + 9, y + 128)], 8) + poly([(x + d * 22, y - 2), (x + d * 36, y + 8), (x + d * 20, y + 12)], '#c98d62') + circ(x, y + 4, 26, '#c98d62') + path(f'M{x - d * 26},{y + 8} A26,26 0 0 {1 if d > 0 else 0} {x + d * 20},{y - 14} L{x - d * 4},{y - 6} Z', '#33291f') + dot(x + d * 12, y + 4, 3.5)
b = rect(690, 90, 76, 160, '#a9794a', 4) + dot(704, 175, 6, YEL) + big(728, 285, 'door', 26) + ''.join(kid(150 + 100 * k, 115, 1, NEW) for k in range(5)) + big(80, 180, 'back', 28, TEAL) + big(630, 105, 'front', 28, TEAL)
b += rect(34, 360, 84, 100, '#bfe3f5', 4) + thin(76, 360, 76, 460) + thin(34, 410, 118, 410) + big(76, 500, 'window', 26) + ''.join(kid(260 + 100 * k, 365, -1, '#f0a070') for k in range(5)) + big(180, 355, 'front', 28, ORANGE) + big(725, 430, 'back', 28, ORANGE)
save('expl.1.0', 'Two lines of friends', b, 'One line faces the door, the other faces the window')
save('expl.1.1 term.6', '', ladder() + big(250, 64, "3' end", 27, TEAL) + big(550, 64, "5' end", 27, ORANGE) + big(250, 556, "5' end", 27, TEAL) + big(550, 556, "3' end", 27, ORANGE))
C = {1: (510, 300), 2: (455, 400), 3: (345, 400), 4: (290, 300), 5: (290, 190)}; ox, oy = 400, 235
b = line([(ox, oy), C[1], C[2], C[3], C[4], (ox, oy)], 9) + line([C[4], C[5]], 9) + circ(ox, oy, 25, '#f5a08c') + big(ox, oy + 10, 'O', 27)
b += line([C[1], (590, 300)], 9) + rect(590, 268, 130, 64, LET['G'], 8) + big(655, 309, 'letter', 27) + ''.join(circ(x, y, 29, WHITE) + big(x, y + 11, str(n), 32) for n, (x, y) in C.items())
b += arr(200, 130, 262, 172, TEAL) + big(190, 112, 'the link behind joins here', 25, TEAL) + arr(345, 510, 345, 440, ORANGE) + big(345, 545, 'the next link joins here: the front', 25, ORANGE)
save('expl.1.2', 'The sugar in one link of a strand', b + big(560, 480, 'O is an oxygen atom', 23))

b = fork(560, 300, 100) + rail(40, 400, 214, NEW) + rail(210, 400, 386, NEW) + enz(440, 216, 'DNA|polymerase', 84, 46) + enz(180, 384, 'DNA|polymerase', 84, 46) + enz(560, 300, 'helicase', 72, 50) + arr(650, 235, 750, 235) + big(700, 205, 'opens', 25)
save('expl.2.0 term.10', 'Helicase opens, DNA polymerase builds', b + key(200, 510, OLD, 'old side') + key(450, 510, NEW, 'new side'))

def copyrow(y, old, x=90, w=62): return rail(x - 20, x + w * len(old) + 20, y - 10) + tiles(x, y, old, w)
old = 'TACGGATCCA'; b = copyrow(190, old) + tiles(276, 264, 'CCTA', 62) + rail(276, 524, 344, NEW)
b += tile(560, 400, 'G', 62) + arr(590, 395, 562, 345, TEAL) + tick(660, 425) + big(590, 510, 'at the front: yes', 27, TEAL) + tile(150, 400, 'G', 62) + arr(186, 395, 235, 345, RED) + cross(255, 430, 20) + big(190, 510, 'at the back: no', 27, RED)
save('expl.3.0 term.11', 'Where can the next letter join?', b + big(400, 160, 'old strand', 25, OLD) + big(400, 382, 'new strand', 25, NEW), 'DNA polymerase adds letters only at the front')
pr = copyrow(200, old) + tiles(90, 274, 'AUG', 62) + rail(90, 276, 354, RED) + big(183, 395, 'primer', 29, RED) + big(400, 170, 'old strand', 25, OLD)
save('term.12', 'Primase makes the starter', pr + enz(340, 320, 'primase', 72, 44, 27) + arr(420, 320, 500, 320), 'The starter is a short piece of RNA')
save('term.13', 'A primer is a short starter of RNA', pr + tiles(276, 274, 'CCTA', 62) + rail(280, 524, 354, NEW) + big(400, 395, 'new DNA', 29, NEW) + arr(535, 310, 640, 310), 'DNA polymerase adds on to the primer')

b = fork(560, 300, 110) + arr(90, 205, 330, 205, TEAL, 12) + big(210, 250, 'front faces the zip', 27, TEAL) + arr(420, 395, 180, 395, ORANGE, 12) + big(300, 365, 'front faces away', 27, ORANGE) + arr(630, 225, 750, 225) + big(690, 195, 'the zip opens', 25)
save('expl.4.0', 'Which way can each new strand grow?', b, 'The arrowhead is the front, where letters are added')
b = ''
for k, neck in enumerate((330, 480, 630)):
    y = 150 + k * 165; b += circ(32, y, 22, YEL) + big(32, y + 10, str(k + 1), 28) + fork(neck, y, 34, 70, 765, 14) + arr(80, y - 25, neck - 55, y - 25, TEAL, 10)
    for j in range(k + 1):
        r = 330 - 60 + 150 * j; l = 90 if j == 0 else r - 138; b += arr(r - 22, y + 24, l, y + 24, ORANGE, 10) + thin(r, y + 24, r - 18, y + 24, RED, 12)
save('expl.4.1', 'The zip opens more, and a new piece starts', b + key(80, 565, NEW, 'one long piece') + key(330, 565, ORANGE, 'short pieces') + key(560, 565, RED, 'RNA starters'))
def pieces(y, starters, joined=False):
    b = rail(60, 740, y + 32)
    if joined: return b + arr(740, y, 60, y, ORANGE, 12)
    return b + ''.join(arr(x + 180, y, x, y, ORANGE, 12) + (thin(x + 196, y, x + 212, y, RED, 13) if starters else thin(x + 196, y, x + 212, y, NEW, 13)) for x in (70, 295, 520))
b = big(60, 120, '1. Each piece has a red RNA starter', 26, INK, 'start') + pieces(160, True) + big(60, 270, '2. The RNA is changed into DNA', 26, INK, 'start') + pieces(310, False) + big(60, 420, '3. Ligase joins the pieces', 26, INK, 'start') + pieces(480, True, True)
save('expl.4.2', 'From short pieces to one strand', b + enz(600, 440, 'ligase', 60, 30), 'The dark line is the old strand')
save('term.17', 'Ligase joins two pieces into one', rail(60, 740, 300) + arr(380, 250, 80, 250, ORANGE, 14) + arr(730, 250, 430, 250, ORANGE, 14) + enz(405, 190, 'ligase', 74, 42, 27) + big(400, 345, 'old strand', 25, OLD) + arr(400, 370, 400, 420) + rail(60, 740, 500) + arr(730, 455, 80, 455, ORANGE, 14))
b = ''
for y, n, t, c in ((85, 'ATGCT', '1. A wrong letter goes in', RED), (250, 'ATGC', '2. It is cut out', INK), (415, 'ATGCC', '3. The right one goes in', TEAL)):
    b += big(60, y + 14, t, 27, c, 'start') + tiles(60, y + 28, 'TACGGA', 52) + tiles(60, y + 88, n, 52) + big(400, y + 65, 'old strand', 24, OLD, 'start') + big(400, y + 122, 'new strand', 24, NEW, 'start')
b += f'<rect x="266" y="171" width="56" height="62" rx="6" fill="none" stroke="{RED}" stroke-width="7"/>' + tile(602, 330, 'T', 52) + arr(535, 358, 590, 358, RED) + big(640, 180, 'G and T', 26, RED) + big(640, 212, "don't fit", 26, RED)
save('expl.5.0 term.18', 'Proofreading', b)
b = big(60, 120, '1. The last two pieces, with their starters', 26, INK, 'start')
def endrow(y, k):
    b = rail(60, 700, y + 40); g = lambda x, c: thin(x, y, x + 26, y, c, 13)
    b += arr(350, y, 70, y, ORANGE, 12) + arr(660, y, 400, y, ORANGE, 12)
    return b + (g(364, RED) + g(672, RED) if k else g(364, NEW) + dashed([(672, y - 14), (704, y - 14), (704, y + 14), (672, y + 14), (672, y - 14)], RED, 4))
b += endrow(170, 1) + big(700, 255, 'end of the DNA', 24, OLD, 'end') + big(60, 340, '2. The starters are taken out', 26, INK, 'start') + endrow(390, 0) + arr(380, 485, 380, 412, TEAL) + big(330, 518, 'filled from the', 24, TEAL) + big(330, 546, 'piece next door', 24, TEAL) + arr(690, 485, 690, 412, RED) + big(640, 518, 'no piece next door,', 24, RED) + big(640, 546, 'so this gap stays', 24, RED)
save('expl.6.0', 'Why the end gets shorter', b)
b = f'<ellipse class="o" cx="620" cy="300" rx="150" ry="74" fill="{PUR}"/>' + rect(20, 190, 130, 62, GRN, 20) + big(85, 230, 'genes', 25) + tiles(150, 200, 'TTAGGGTTAGGGTTA', 42) + tiles(528, 250, 'CCCAAU', 42) + big(620, 330, 'RNA they carry', 24) + big(620, 358, 'telomerase', 26)
b += arr(700, 160, 700, 196, TEAL) + big(650, 145, 'new letters', 26, TEAL)
save('expl.6.3 term.22', 'Telomerase makes the cap longer', b + big(330, 300, 'the cap', 26), 'They copy from their own piece of RNA')
b = ''
for k, (t, d) in enumerate((('1. Heat', 'about 95 °C'), ('2. Cool', 'about 55 °C'), ('3. Build', 'about 72 °C'))):
    x = 30 + k * 255; b += rect(x, 90, 235, 400, WHITE, 14) + big(x + 118, 135, t, 30) + big(x + 118, 172, d, 26, RED)
    y1, y2 = 250, 360; b += rail(x + 25, x + 210, y1, OLD, 11) + rail(x + 25, x + 210, y2, OLD, 11)
    if k: b += (rail(x + 30, x + 62, y1 + 20, RED, 11) if k == 1 else rail(x + 30, x + 205, y1 + 20, NEW, 11) + rail(x + 30, x + 62, y1 + 20, RED, 11)) + (rail(x + 173, x + 205, y2 - 20, RED, 11) if k == 1 else rail(x + 30, x + 205, y2 - 20, NEW, 11) + rail(x + 173, x + 205, y2 - 20, RED, 11))
    b += ''.join(big(x + 118, 425 + 30 * i, s, 24) for i, s in enumerate((('the two strands', 'come apart'), ('the starters', 'stick'), ('the polymerase', 'adds letters'))[k]))
save('expl.7.0', 'One round of PCR', b + key(90, 545, OLD, 'old') + key(290, 545, RED, 'starter (DNA)') + key(590, 545, NEW, 'new'))

# ---------- a gene becomes a message
def trans(name='RNA|polymerase'):
    b = path('M30,200 L230,200 C270,200 270,130 310,130 L500,130 C540,130 540,200 580,200 L770,200', w=12, col=OLD) + path('M30,250 L230,250 C270,250 270,330 310,330 L500,330 C540,330 540,250 580,250 L770,250', w=12, col=OLD)
    b = el(405, 235, 165, 165, '#e9dff8') + ''.join(thin(x, 206, x, 244, '#a9a4b5', 6) for x in [*range(50, 230, 28), *range(590, 770, 28)]) + b
    b += tiles(315, 278, 'TACCG', 38) + tiles(315, 234, 'AUGGC', 38) + path('M314,255 C250,300 250,430 130,450', w=10, col=ORANGE) + big(130, 490, 'RNA', 28, ORANGE)
    return b + ''.join(big(405, 168 + 27 * i, s, 25) for i, s in enumerate(name.split('|'))) + arr(600, 320, 730, 320) + big(665, 355, 'moves along', 24) + big(690, 180, 'DNA', 26, OLD)
save('expl.8.0 term.25 term.26', 'One gene is copied into RNA', trans(), 'Behind them the ladder closes again')
b = ''
for r, (h, d, n) in enumerate((('', 'DNA', 'RNA'), ('Strands', 'two', 'one'), ('Letters', 'A, T, G, C', 'A, U, G, C'), ('Sugar', 'one oxygen less', 'one oxygen more'), ('Lasts', 'for years', 'minutes to hours'))):
    y = 90 + r * 90
    for x, w, t, f in ((30, 180, h, '#efe6cf'), (210, 280, d, '#bfe3f5' if not r else WHITE), (490, 280, n, '#cdb8f0' if not r else WHITE)): b += rect(x, y, w, 90, f, 2) + big(x + w / 2, y + 55, t, 32 if not r else 27)
save('expl.8.1', 'How RNA is different from DNA', b)
def gene(block, sugar=False, pol='RNA|polymerase'):
    b = rail(30, 770, 330, OLD, 14) + rect(200, 308, 130, 44, YEL, 6) + rect(400, 308, 300, 44, GRN, 6) + big(265, 390, 'promoter', 26) + big(550, 390, 'gene', 26)
    return b
save('expl.9.0 term.27', 'Where RNA polymerase begins', gene(0) + enz(265, 255, 'RNA|polymerase', 88, 48) + arr(365, 255, 500, 255), 'The promoter is just before the gene')
save('expl.9.1 term.28', 'No lactose: the gene is off', gene(1) + enz(110, 210, 'RNA|polymerase', 88, 48) + rect(315, 228, 110, 90, ORANGE, 12) + big(370, 215, 'repressor', 26, ORANGE) + arr(205, 250, 290, 270, GREY) + big(560, 260, 'not copied', 27, RED), 'The repressor blocks the way', False)
b = gene(1) + rect(250, 100, 110, 90, ORANGE, 12) + circ(305, 190, 22, WHITE) + arr(430, 145, 335, 185, INK, 4) + big(440, 145, 'lactose', 26, INK, 'start') + big(305, 90, 'repressor', 26, ORANGE) + enz(480, 262, 'RNA|polymerase', 88, 46) + arr(580, 262, 690, 262) + path('M420,290 C380,330 370,440 300,470', w=9, col=RED) + big(250, 500, 'RNA', 27, RED)
save('expl.9.2', 'Lactose has come: the gene is on', b, 'The repressor has let go, so the gene is copied')
b = rail(60, 740, 400, ORANGE, 12)
for x in (60, 300, 540): b += rail(x, x + 200, 360, '#4a90c4', 12) + ''.join(thin(x + i, 366, x + i, 394, '#a9a4b5', 5) for i in range(20, 200, 26))
for x in (260, 500): b += path(f'M{x},360 C{x - 120},120 {x + 160},120 {x + 40},360', w=12, col='#8f8f98') + big(x + 20, 150, 'loop', 27)
save('expl.10.0', 'The gene and the message side by side', b + big(400, 450, 'the finished message (RNA)', 26, ORANGE) + big(640, 335, 'gene (DNA)', 25, '#2d6d9e'), 'Nothing in the message matches the loops')
strip = [('exon 1', '#8cc4ee'), ('intron', GREY), ('exon 2', GRN), ('intron', GREY), ('exon 3', '#f6b26b')]
def parts(y, hi): return ''.join(rect(40 + k * 144, y, 144, 74, c if t.startswith(hi) else '#f3ecd9', 4) + big(112 + k * 144, y + 46, t, 27, INK if t.startswith(hi) else '#a79f8c') for k, (t, c) in enumerate(strip))
save('term.32', 'Introns: the parts that are cut out', parts(200, 'intron') + arr(256, 285, 256, 350, RED) + arr(544, 285, 544, 350, RED) + big(400, 395, 'cut out', 29, RED))
save('term.33', 'Exons: the parts that stay', parts(170, 'exon') + arr(400, 260, 400, 330) + ''.join(rect(184 + k * 144, 350, 144, 74, c, 4) + big(256 + k * 144, 396, t, 27) for k, (t, c) in enumerate(strip[::2])) + big(400, 470, 'joined in the finished message', 26))
save('term.24', 'A gene is one stretch of the DNA', rail(30, 770, 270) + rail(30, 770, 320) + ''.join(thin(x, 276, x, 314, '#a9a4b5', 6) for x in range(44, 770, 24)) + rail(250, 540, 270, GRN, 18) + rail(250, 540, 320, GRN, 18) + brace(245, 345, 300, 'one gene', TEAL, 30), 'The DNA goes on much further on both sides')

# ---------- the code
def coded(x, y, s, names, w=52, good=None):
    b = tiles(x, y, s, w)
    return b + ''.join(brace(x + 3 * w * k, y + w * 1.1 + 6, 3 * w, n, (INK if good is None else TEAL if good[k] else RED), 28) for k, n in enumerate(names))
save('expl.11.0', 'Read in threes', coded(103, 180, 'AUGGCUGAA', ('codon 1', 'codon 2', 'codon 3'), 66) + ''.join(arr(202 + 198 * k, 315, 202 + 198 * k, 370) + bead(202 + 198 * k, 420, n, 44, 27) for k, n in enumerate(('Met', 'Ala', 'Glu'))), 'Each codon stands for one amino acid')
b = big(60, 125, 'Start at the first letter', 27, INK, 'start') + coded(60, 145, 'AUGGCUGAA', ('Met', 'Ala', 'Glu'), 60) + big(60, 345, 'Start at the second letter', 27, INK, 'start') + tile(60, 365, 'A', 60, '#ece5d3', None, '#a79f8c') + coded(120, 365, 'UGGCUG', ('Trp', 'Leu'), 60) + tiles(480, 365, 'AA', 60, f='#ece5d3') + big(70, 470, 'skipped', 23) + big(540, 470, 'left over', 23)
save('expl.11.1', 'The same letters, a different start', b, 'Every codon has changed', False)
b = big(40, 100, 'The whole message', 26, INK, 'start') + coded(40, 115, 'AUGGCUGAAUUC', ('Met', 'Ala', 'Glu', 'Phe'), 46, (1, 1, 1, 1))
b += big(40, 255, 'The first G is lost', 26, INK, 'start') + coded(40, 270, 'AUGCUGAAUUC', ('Met', 'Leu', 'Asn'), 46, (1, 0, 0)) + big(40, 410, 'G, C and U are lost', 26, INK, 'start') + coded(40, 425, 'AUGGAAUUC', ('Met', 'Glu', 'Phe'), 46, (1, 1, 1))
save('expl.11.2', '', b + big(690, 300, 'everything after', 24, RED) + big(690, 330, 'the gap is wrong', 24, RED) + big(640, 455, 'only Ala is missing,', 24, TEAL) + big(640, 485, 'the rest is the same', 24, TEAL) + big(400, 50, 'One letter lost, and three letters lost', 30))
b = tile(60, 265, 'G', 70) + big(95, 130, '1st letter', 25) + big(95, 160, '4 choices', 25, TEAL) + big(350, 90, '2nd letter', 25) + big(350, 120, '4 choices each', 25, TEAL) + big(630, 90, '3rd letter', 25) + big(630, 120, '4 choices each', 25, TEAL)
for k, c in enumerate('UCAG'): b += thin(135, 303, 312, 173 + 92 * k, '#a9a4b5', 4) + tile(315, 145 + 92 * k, c, 58) + thin(376, 269, 592, 173 + 92 * k, '#a9a4b5', 4) + tile(595, 145 + 92 * k, c, 58) + big(665, 185 + 92 * k, 'GC' + c, 28, INK, 'start')
save('expl.12.0', '', b + big(400, 50, 'Choosing three letters, one by one', 32), '4 × 4 × 4 = 64 different codons')
b = tiles(130, 250, 'GCU', 64) + big(226, 360, 'Ala', 32, TEAL)
for k, c in enumerate('CAG'): b += arr(345, 285, 470, 160 + 130 * k) + tiles(490, 120 + 130 * k, 'GC' + c, 60) + big(720, 164 + 130 * k, 'Ala', 32, TEAL)
save('expl.12.2', 'A mistake in the last letter of GCU', b, 'Ala is short for alanine: it stays the same each time')
def phe(s, names): return tiles(64, 130, s, 56) + ''.join(brace(64 + 168 * k, 198, 168, '') for k in range(4)) + ''.join(arr(148 + 168 * k, 222, 148 + 168 * k, 300) for k in range(4)) + rail(148, 652, 350, INK, 6) + ''.join(bead(148 + 168 * k, 350, n, 46, 28) for k, n in enumerate(names))
save('expl.13.0', 'An RNA with only one letter', phe('UUUUUUUUUUUU', ['Phe'] * 4) + big(400, 455, 'Phe is short for phenylalanine', 27), 'So UUU means phenylalanine')
save('expl.13.1', 'An RNA with a pattern', phe('UCUCUCUCUCUC', ['Ser', 'Leu'] * 2) + big(400, 455, 'Ser is serine, Leu is leucine', 27), 'Two codons take turns, and so do two amino acids')
b = trna(360, 360, 'CGA', 'Ala', 1.7, 66) + tiles(261, 446, 'GCU', 66) + rail(120, 680, 530, ORANGE) + big(240, 400, 'anticodon', 27, INK, 'end') + big(240, 488, 'codon', 27, INK, 'end') + big(520, 565, 'the message', 26, ORANGE) + big(590, 165, 'amino acid', 27, INK, 'start') + big(280, 250, 'tRNA', 30, INK, 'end')
save('expl.14.0', 'A tRNA meets a codon', b)
b = rect(60, 110, 150, 150, WHITE, 14) + circ(135, 150, 13, INK) + circ(105, 205, 10, INK) + circ(165, 205, 10, INK) + big(135, 295, 'wall socket', 25)
b += rect(320, 120, 150, 130, '#c9ced8', 14) + ''.join(rect(290, y, 30, 12, YEL, 5) for y in (140, 180, 220)) + rect(436, 155, 12, 20, INK, 2) + rect(436, 195, 12, 20, INK, 2) + big(395, 295, 'adaptor', 25) + rect(600, 130, 110, 110, '#4d4660', 14) + rect(566, 158, 34, 12, YEL, 2) + rect(566, 200, 34, 12, YEL, 2) + path('M710,185 C750,185 740,240 780,240', w=9, col=OLD) + big(660, 295, 'plug', 25)
b += tiles(62, 400, 'GCU', 50) + big(137, 500, 'codon', 25) + trna(370, 420, 'CGA', None, .75, 44) + big(395, 510, 'tRNA', 25) + bead(655, 425, 'Ala', 44, 27) + big(655, 500, 'amino acid', 25)
save('expl.14.1', 'One side fits this, the other side fits that', b + ''.join(arr(x, y, x + 40, y, TEAL) for x, y in ((225, 190), (505, 190), (235, 425), (535, 425))))
MSG = 'AUGGCUGAAUUC'
def ribo(x, y, w, seats, lab=True): # x = left edge of the three seats, y = top of the message letters; seats: [(anticodon, [chain]) or None] * 3
    b = el(x + 4.5 * w, y - 78, 6.2 * w, 120, '#d5ecf8') + el(x + 4.5 * w, y + 1.1 * w + 26, 5.6 * w, 42, '#a9d4ec')
    return b
def seat(x, y, w, anti, chain, lift=0):
    m = x + 1.5 * w; b = path(f'M{m},{y - 1.1 * w - lift} L{m},{y - 1.1 * w - 62 - lift}', w=22, col=INK) + path(f'M{m},{y - 1.1 * w - lift} L{m},{y - 1.1 * w - 62 - lift}', w=15, col=PUR) + tiles(x + 2, y - 1.1 * w - 2 - lift, anti, w - 1.3)
    for k, n in enumerate(chain): b += bead(m, y - 1.1 * w - 84 - lift - 44 * k, n, 23, 20)
    return b
def scene(x0, y, w, at, seats, letters=MSG):
    b = ribo(x0 + at * 3 * w, y, w, seats) + rail(x0 - 14, x0 + len(letters) * w + 14, y + 1.1 * w + 8, ORANGE, 9) + tiles(x0, y, letters, w)
    return b + ''.join(seat(x0 + (at + k) * 3 * w, y, w, *s) for k, s in enumerate(seats) if s)
b = scene(120, 400, 46, 0, [('UAC', []), ('CGA', ['Ala', 'Met']), ('CUU', ['Glu'])])
save('expl.15.0 term.43', 'A ribosome on a message', b + ''.join(big(189 + 138 * k, 556, t, 24) for k, t in enumerate(('last seat', 'middle seat', 'front seat'))) + big(630, 200, 'big part', 26, INK, 'start') + arr(625, 205, 575, 245, INK, 4) + big(640, 500, 'small part', 26, INK, 'start') + arr(635, 495, 585, 480, INK, 4) + big(690, 385, 'the message', 25, ORANGE) + big(210, 190, 'the chain so far', 25, INK, 'end') + arr(218, 182, 300, 212, INK, 4))
b = ''
for k, (t1, t2, at, ss) in enumerate((('1. A loaded tRNA', 'takes the front seat.', 0, (('CGA', ('Ala', 'Met')), ('CUU', ('Glu',)))), ('2. The chain is joined', 'to the new amino acid.', 0, (('CGA', ()), ('CUU', ('Glu', 'Ala', 'Met')))), ('3. The ribosome moves', 'on by three letters.', 1, (('CGA', ()), ('CUU', ('Glu', 'Ala', 'Met')))))):
    y = 150 + k * 185; b += rect(28 + 92 * at, y - 95, 300, 150, '#d5ecf8', 40) + ''.join(rect(40 + 92 * j, y + 2, 90, 40, '#f6c9a8', 5) + big(85 + 92 * j, y + 32, c, 27) for j, c in enumerate(('AUG', 'GCU', 'GAA', 'UUC'))) + rail(36, 412, y + 49, ORANGE, 7)
    for j, (an, ch) in enumerate(ss):
        x = 132 + 92 * j; b += rail(x + 45, x + 45, y - 45, PUR, 16).replace(f'y2="{y - 45}"', f'y2="{y - 62}"') + rect(x, y - 40, 90, 38, '#dccaf5', 5) + big(x + 45, y - 11, an, 27) + ''.join(bead(x + 45 + (46 if j else -46) * i, y - 76, n, 24, 21) for i, n in reversed(list(enumerate(ch))))
    b += big(465, y - 30, t1, 26, INK, 'start') + big(465, y + 4, t2, 26, INK, 'start')
save('expl.15.1', '', b)
b = el(400, 320, 330, 215, '#d5ecf8') + circ(400, 320, 120, '#fffdf5')
for a in range(0, 360, 30): x, y = 400 + 165 * math.cos(math.radians(a)), 320 + 150 * math.sin(math.radians(a)); b += path(f'M{x - 30:.0f},{y:.0f} q15,-32 30,0 t30,0', w=10, col='#7a55c0')
for x, y in ((130, 230), (130, 410), (665, 230), (665, 410), (290, 510), (515, 512), (290, 135), (515, 135)): b += circ(x, y, 22, '#f28c28')
b += bead(355, 320, 'Ala', 38, 25) + bead(445, 320, 'Glu', 38, 25) + big(400, 400, 'joined here', 24)
save('expl.16.0', 'The place where amino acids are joined', b + path('M60,575 q15,-28 30,0 t30,0', w=9, col='#7a55c0') + big(135, 580, 'RNA of the ribosome', 25, INK, 'start') + circ(480, 572, 15, '#f28c28') + big(505, 580, 'protein, further away', 25, INK, 'start'))
b = el(400, 330, 320, 170, '#cfe8c6') + circ(230, 320, 62, WHITE) + bead(230, 320, 'Ala', 42, 27) + trna(545, 440, 'CGA', None, 1.1, 42) + arr(300, 320, 500, 320, TEAL) + big(400, 300, 'joined', 26, TEAL) + big(262, 412, 'a pocket for', 24) + big(262, 440, 'one amino acid', 24) + big(620, 385, 'tRNA', 26) + big(400, 195, 'loading enzyme', 29)
save('expl.17.0 term.42', 'The enzyme for alanine loads a tRNA', b, 'Every time the same amino acid, on the same tRNA')
def dogma():
    b = ''.join(rect(x, 210, 170, 100, c, 12) + big(x + 85, 273, t, 32) for x, c, t in ((40, '#bfe3f5', 'DNA'), (315, '#cdb8f0', 'RNA'), (590, '#b9dc96', 'protein'))) + arr(218, 260, 307, 260) + arr(493, 260, 582, 260)
    b += path('M85,205 C60,110 180,110 150,190', w=7, col=INK) + arr(152, 175, 148, 206) + big(210, 130, 'copied', 25, INK, 'start')
    b += path('M390,320 C380,420 140,420 128,330', w=7, col=TEAL) + arr(129, 345, 126, 316, TEAL) + big(260, 440, 'sometimes', 26, TEAL) + path('M675,320 C665,420 440,420 412,330', w=7, col=GREY) + cross(540, 393) + big(540, 462, 'never seen', 26, RED)
    return b
save('expl.18.0 term.44', 'Which way can the letters go?', dogma())
def flag(x, y, up=-1, c=RED): return thin(x, y, x, y + up * 34, INK, 4) + poly([(x, y + up * 34), (x + 26, y + up * 24), (x, y + up * 14)], c)
b = ''
for k, t in enumerate(('1. Tags on both strands', '2. After copying, the new strand has none', '3. An enzyme adds matching tags')):
    y = 130 + k * 165; b += big(60, y - 10, t, 26, INK, 'start') + rail(60, 740, y + 55, OLD, 12) + rail(60, 740, y + 90, OLD if k == 0 else NEW, 12)
    b += ''.join(flag(x, y + 50) + (flag(x, y + 92, .8) if k != 1 and (k == 0 or x < 500) else '') for x in (180, 380, 600))
    if k == 2: b += enz(620, y + 108, 'enzyme', 62, 26, 24)
save('expl.20.0', 'How tags are copied too', b + key(620, 112, RED, 'tag'))
SIX = (('the one who', 'gives the egg'), ('the one who', 'gives the sperm'), ('the food', ''), ('what suits', 'the child'), ('the mind', ''), ('the self', ''))
b = circ(400, 320, 88, '#f3d9a8') + big(400, 312, 'a new', 28) + big(400, 344, 'being', 28)
for k, (t, u) in enumerate(SIX):
    a = math.radians(-90 + 60 * k); x, y = 400 + 285 * math.cos(a), 320 + 195 * math.sin(a); v = (.22, .5) if abs(x - 400) < 5 else (.36, .6); b = arr(x + (400 - x) * v[0], y + (320 - y) * v[0], x + (400 - x) * v[1], y + (320 - y) * v[1], INK, 5) + b + rect(x - 105, y - 40, 210, 80, WHITE, 14) + big(x, y + (8 if not u else -6), t, 25) + big(x, y + 24, u, 25)
save('expl.21.0', 'What the Charaka Samhita counts', b)
def cell(x, y, r, c, ring, rc): return circ(x, y, r, c) + f'<circle cx="{x}" cy="{y}" r="{r * .5}" fill="none" stroke="{rc}" stroke-width="9"/>' if ring else circ(x, y, r, c)
b = f'<circle cx="130" cy="250" r="62" fill="none" stroke="{RED}" stroke-width="12"/>' + big(130, 360, 'DNA made', 25) + big(130, 390, 'by people', 25) + arr(215, 250, 300, 250) + cell(400, 250, 92, '#dff0d6', 0, 0) + big(400, 258, 'living cell', 25) + big(400, 375, 'of a closely', 25) + big(400, 405, 'related kind', 25) + arr(510, 250, 580, 250) + cell(680, 250, 88, '#dff0d6', 1, RED) + big(680, 375, 'the cell lived', 25) + big(680, 405, 'and divided', 25)
save('expl.22.0', 'New DNA in a living cell', b)

# ---------- flashcards
save('term.1', 'RNA: usually one strand', rail(70, 730, 220, ORANGE) + tiles(80, 230, 'AUGGCUGAAU', 64) + big(400, 370, 'U stands where DNA has T', 29))
save('term.19', 'A mutation: one letter has changed', big(80, 160, 'before', 28, INK, 'start') + tiles(80, 180, 'ATGCCATGCA', 64) + big(80, 350, 'after', 28, INK, 'start') + tiles(80, 370, 'ATGCTATGCA', 64) + circ(368, 406, 48, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="7"'))
def chrom(x, y, s, c=PUR): return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(thin(0, 0, a, d, INK, 62) for a, d in ((-62, -130), (62, -130), (-62, 130), (62, 130))) + ''.join(thin(0, 0, a, d, c, 50) for a, d in ((-62, -130), (62, -130), (-62, 130), (62, 130))) + '</g>'
coil = 'M310,420 q14,-50 28,0 ' + 't28,0 ' * 14
save('term.20', 'A chromosome is one long DNA, wound up', chrom(200, 310, 1.1) + path(coil, w=7, col='#7a55c0') + big(500, 480, 'the same thread, unwound', 27) + big(500, 250, 'A chromosome looks like', 25) + big(500, 282, 'an X just before a cell', 25) + big(500, 314, 'divides, as two copies.', 25))
save('term.30', 'The nucleus is where the DNA is kept', circ(330, 320, 205, '#f6e3c8') + circ(330, 320, 105, '#dccaf5') + path('M260,320 q18,-55 36,0 t36,0 t36,0 t36,0', w=8, col='#7a55c0') + big(330, 395, 'DNA', 25) + big(330, 170, 'cell', 28) + big(600, 300, 'nucleus', 29, INK, 'start') + arr(595, 295, 445, 310, INK, 5))
save('term.35', 'Amino acids are the links of a protein', rail(120, 680, 230, INK, 7) + ''.join(bead(120 + 112 * k, 230, n, 44, 27) for k, n in enumerate(('Met', 'Ala', 'Glu', 'Phe', 'Lys', 'Gly'))) + arr(456, 350, 456, 285) + big(456, 390, 'one amino acid', 28) + big(400, 470, 'Six links here. Most proteins have hundreds.', 26))
save('term.45', 'Reverse transcriptase copies RNA into DNA', rail(40, 400, 280, ORANGE) + tiles(56, 290, 'AUGGCU', 52) + big(200, 250, 'RNA goes in', 27, ORANGE) + enz(450, 320, 'reverse|transcriptase', 100, 62, 25) + arr(560, 320, 600, 320) + tiles(612, 292, 'TAC', 50) + big(690, 250, 'DNA', 27, TEAL) + big(690, 390, 'comes out', 27, TEAL))
b = ''.join(thin(330 + 118 * math.cos(a), 310 + 118 * math.sin(a), 330 + 165 * math.cos(a), 310 + 165 * math.sin(a), INK, 7) + circ(330 + 170 * math.cos(a), 310 + 170 * math.sin(a), 15, '#e8593b') for a in [k * math.pi / 6 for k in range(12)])
save('term.46', 'One kind of virus', b + circ(330, 310, 120, '#f3d9a8') + path('M260,310 q18,-60 36,0 t36,0 t36,0 t36,0', w=9, col='#7a55c0') + big(600, 260, 'coat of protein', 26, INK, 'start') + arr(595, 255, 450, 285, INK, 4) + big(600, 400, 'DNA or RNA', 26, INK, 'start') + arr(595, 392, 395, 325, INK, 4))
b = ''.join(chrom(70 + 60 * (k % 12), 130 + 95 * (k // 12), (.26 - .002 * k)) for k in range(46))
save('term.48', 'All the DNA of one human cell', b, '46 chromosomes: two full sets, 23 in each')
save('term.50', 'A methyl group on the letter C', rail(120, 560, 430) + tiles(140, 340, 'ACGT', 78, f=None) + line([(257, 338), (257, 240)], 7) + circ(257, 215, 32, '#8f8f98') + ''.join(line([(257, 215), (x, y)], 6) + circ(x, y, 20, WHITE) + big(x, y + 8, 'H', 22) for x, y in ((190, 180), (257, 145), (324, 180))) + circ(257, 215, 32, '#c9c9d4') + big(257, 225, 'C', 28) + big(400, 190, 'one carbon atom', 27, INK, 'start') + big(400, 224, 'and three hydrogen atoms', 27, INK, 'start') + big(590, 437, 'DNA strand', 25, OLD, 'start'))
save('term.51', 'Bija means seed', el(400, 300, 120, 80, '#8a5a34', -12) + path('M320,290 C370,250 430,250 480,275', w=5, col='#c08a5a') + f'<text x="400" y="470" text-anchor="middle" font-family="FreeSans, sans-serif" font-size="64" font-weight="700" fill="{INK}">बीज</text>')
b = rect(90, 200, 300, 60, WHITE, 16) + big(240, 240, 'chalk', 27) + ''.join(dot(R.randint(430, 700), R.randint(160, 400), R.choice((2.5, 3.5, 5)), '#8d8879') for _ in range(130))
save('term.54', 'Chalk, and the dust from it', b + big(565, 450, 'each speck is a particle', 28))

# ---------- the experiment and the activities
M33 = 'AUGGCUGAAUUCAAAGGUCUUACCGACUGGUAA'
def strip33(y, skip, w=22.5, x=28): # the whole strip, letters in white, skipped ones crossed, marks after every three
    b = rect(x - 8, y - 8, 33 * w + 16, 52, '#f3ecd9', 6) + ''.join(big(x + w * (k + .5), y + 27, c, 25, INK if k >= skip else '#b8b09c') for k, c in enumerate(M33))
    b += ''.join(thin(x + w * .2, y + 32, x + w * (skip - .2), y + 4, RED, 5) for _ in range(1) if skip)
    return b + ''.join(thin(x + w * k, y - 14, x + w * k, y + 50, TEAL, 4) for k in range(skip, 34, 3))
save('setup.e1.0', 'Nine letters with no gaps', tiles(85, 190, 'CATATERAT', 70, f=WHITE) + arr(120, 380, 120, 285, TEAL) + big(40, 420, 'first time:', 26, TEAL, 'start') + big(40, 452, 'start here', 26, TEAL, 'start') + arr(190, 340, 190, 285, RED) + big(215, 345, 'second time: start here', 26, RED, 'start'), 'Read three letters at a time')
b = big(60, 110, 'The strip, with a line after every three letters', 25, INK, 'start') + strip33(140, 0) + big(60, 260, 'How to look up AUG', 27, INK, 'start')
for i, (t, r) in enumerate((('1st letter A:', 'go to the rows that begin with A'), ('2nd letter U:', 'go to the column under U'), ('3rd letter G:', 'find AUG there. It says Met.'))): b += big(60, 310 + 48 * i, t, 26, TEAL, 'start') + big(240, 310 + 48 * i, r, 26, INK, 'start')
save('setup.e1.2', 'Start at the first letter', b + tiles(60, 440, 'AUG', 52) + arr(235, 468, 300, 468) + big(315, 478, 'Met', 32, TEAL, 'start') + tiles(450, 440, 'GCU', 52) + arr(625, 468, 690, 468) + big(715, 480, '?', 38, RED))
save('setup.e1.4', 'Start at the second letter', strip33(190, 1) + big(40, 300, 'Leave out the first letter.', 28, RED, 'start') + tiles(60, 370, 'UGG', 56) + arr(250, 400, 320, 400) + big(350, 414, '?', 40, RED) + tiles(450, 370, 'CUG', 56) + arr(640, 400, 700, 400) + big(735, 414, '?', 40, RED), 'Look up each group and write its name')
save('setup.e1.5', 'Start at the third letter', strip33(190, 2) + big(40, 300, 'Leave out the first two letters.', 28, RED, 'start') + tiles(250, 370, 'GGC', 56) + arr(440, 400, 510, 400) + big(545, 414, '?', 40, RED), 'Look up each group till you reach a stop')
b = ''
for r, row in enumerate((('Start at', 'Amino acids', 'Same as first'), ('1st letter', '', ''), ('2nd letter', '', ''), ('3rd letter', '', ''), ('1st, with 4', '', ''))):
    for k, t in enumerate(row): b += rect(40 + 240 * k, 90 + 88 * r, 240, 88, '#d5ecf8' if not r else WHITE, 3) + big(160 + 240 * k, 142 + 88 * r - (14 if r == 4 and not k else 0), t, 27) + (big(160, 524, 'letters changed', 24) if r == 4 and not k else '')
save('setup.e1.7', 'Your results table', b)
b = big(60, 90, 'Write what you get each time', 30, INK, 'start')
for y, t in ((130, 'B taken out'), (280, 'B, I and G taken out'), (430, 'I, G and C taken out')): b += big(60, y + 24, t, 27, TEAL, 'start') + ''.join(rect(40 + 38 * k + 12 * (k // 3), y + 40, 38, 48, WHITE, 5) for k in range(17 if y == 130 else 15))
save('setup.a1.5', '', b)
bx = lambda x, y, w, t, c: rect(x, y, w, 62, c, 5) + big(x + w / 2, y + 41, t, 25)
b = bx(30, 170, 110, 'RICE', '#8cc4ee') + bx(310, 170, 150, 'AND DAL', GRN) + bx(600, 170, 170, 'WITH GHEE', '#f6b26b') + bx(155, 290, 135, 'XQZVK', GREY) + bx(470, 290, 130, 'PLMNJ', GREY) + arr(222, 235, 222, 280, RED) + arr(535, 235, 535, 280, RED) + big(380, 420, 'Cut out the grey parts.', 28, RED) + big(380, 465, 'Tape the others together, in the same order.', 27, TEAL)
save('setup.a3.1', 'Cut and join', b)
b = bx(180, 170, 110, 'RICE', '#8cc4ee') + bx(290, 170, 150, 'AND DAL', GRN) + bx(440, 170, 170, 'WITH GHEE', '#f6b26b') + thin(290, 145, 290, 260, RED, 5) + thin(440, 145, 440, 260, RED, 5) + big(365, 135, 'cut, cut', 27, RED) + arr(365, 245, 365, 320, RED) + bx(290, 335, 150, 'AND DAL', GRN) + big(400, 470, 'Tape the other two together and read.', 28, TEAL)
save('setup.a3.2', 'Another cell leaves out the middle part too', b)
COD, ANT, NAM = [M33[i:i + 3] for i in range(0, 33, 3)], 'UAC CGA CUU AAG UUU CCA GAA UGG CUG ACC'.split(), 'Met Ala Glu Phe Lys Gly Leu Thr Asp Trp'.split()
card = lambda x, y, t, f, w=66, h=76, fs=24: rect(x, y, w, h, f, 6) + big(x + w / 2, y + h / 2 + 9, t, fs)
b = ''.join(card(22 + 69 * k, 110, c, '#d5ecf8', 64) for k, c in enumerate(COD)) + big(54, 222, 'codon 1', 23) + big(742, 222, 'stop', 23, RED)
for x, n, h in ((50, 'player 1', ('CGA', 'AAG', 'CAU')), (530, 'player 2', ('UAC', 'CCA', 'AGG'))): b += ''.join(card(x + 75 * k, 320, t, '#dccaf5', 70, 90, 25) for k, t in enumerate(h)) + big(x + 110, 450, n, 27)
b += ''.join(rect(355 + 5 * k, 312 + 5 * k, 74, 96, '#8f6cc4', 6) for k in range(5)) + big(400, 470, 'pile, face down', 25)
save('setup.g1.0', 'The message, three cards each, and a pile', b)
b = ''
for r in (0, 1):
    for k in range(6 if r == 0 else 5): i = r * 6 + k; x, y = 50 + 120 * k, 110 + 220 * r; b += card(x, y, COD[i], '#d5ecf8', 100, 70, 29) + (card(x, y + 82, ANT[i], '#dccaf5', 100, 70, 29) if i < 10 else big(x + 50, y + 125, 'stop', 29, RED))
save('setup.g1.2', 'Every codon has its tRNA', b, 'Read the amino acids on your cards, from first to last')
b = ''; P8 = ['#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#b794e0', '#f4a6b8', '#8fd0c6', '#c99462']
for q, c in enumerate('UCAG'):
    x, y = 140 + 370 * (q % 2), 105 + 240 * (q // 2); b += big(x + 92, y - 10, c, 27)
    for r in range(4):
        b += big(x - 22, y + 34 + 46 * r, 'UCAG'[r], 24)
        for k in range(4): b += rect(x + 46 * k, y + 46 * r, 46, 46, P8[R.randint(0, 7)] if q == 0 or (q == 1 and r < 2) else WHITE, 1)
save('setup.ch1.1', 'Fill every box with one of your 8 colours', b, 'These colours are random. Can you do better?')
def things(items):
    b = ''; n = len(items)
    for k, (t, d) in enumerate(items): x, y = 140 + 260 * (k % 3) if n > 2 else 220 + 360 * k, 190 + 270 * (k // 3) if n > 3 else 290; b += f'<g transform="translate({x} {y})">{d}</g>' + big(x, y + 105, t, 25)
    return b
pencil = '<g transform="rotate(-35)">' + rect(-70, -12, 110, 24, YEL, 2) + poly([(40, -12), (74, 0), (40, 12)], '#f3d9a8') + dot(70, 0, 5) + rect(-84, -12, 16, 24, '#f4a6b8', 3) + '</g>'
sheet = rect(-50, -68, 100, 136, WHITE, 3)
tape = circ(0, 0, 52, '#e9cf8f') + circ(0, 0, 24, '#fff6e0')
watch = circ(0, 8, 55, WHITE) + rect(-10, -66, 20, 18, GREY, 3) + line([(0, 8), (0, -28)], 5) + line([(0, 8), (24, 20)], 5)
pens = ''.join(f'<g transform="translate(0 {y}) rotate(-20)">' + rect(-60, -8, 92, 16, c, 2) + poly([(32, -8), (58, 0), (32, 8)], '#f3d9a8') + '</g>' for y, c in ((-36, '#e8593b'), (-12, '#4aa3df'), (12, '#7ab648'), (36, '#b794e0')))
ruler = rect(-85, -20, 170, 40, YEL, 3) + ''.join(thin(-75 + 15 * k, -18, -75 + 15 * k, -4 if k % 2 else 2, INK, 3) for k in range(11))
bits = ''.join(f'<g transform="rotate({a} {x} {y})">' + rect(x - 20, y - 20, 40, 40, WHITE, 3) + '</g>' for x, y, a in ((-60, -30, 8), (-5, -40, -6), (50, -25, 12), (-45, 30, -10), (12, 22, 5), (62, 34, -8)))
star = lambda x, y, r: poly([(round(x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5), 1), round(y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5), 1)) for k in range(10)], YEL)
shapes = circ(-38, -34, 24, '#e8593b') + rect(14, -58, 48, 48, '#4aa3df', 2) + poly([(-38, 12), (-64, 58), (-12, 58)], '#7ab648') + star(38, 38, 30)
save('flow.a1', 'What you need', things((('18 small pieces of paper', bits), ('a pencil', pencil))))
save('flow.a2', 'What you need', things((('4 sheets of paper', f'<g transform="translate(-12 -8)">{sheet}</g>' + f'<g transform="translate(10 6)">{sheet}</g>'), ('a pencil for each', pencil), ('a stopwatch', watch), ('tape or a glue stick', tape), ('blunt scissors', line([(-50, -50), (30, 30)], 9, 'stroke="#8f8f98"') + line([(50, -50), (-30, 30)], 9, 'stroke="#8f8f98"') + circ(-42, 44, 20, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="9"') + circ(42, 44, 20, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="9"')), ('2 to 4 people', ''.join(circ(x, -24, 20, '#c98d62') + rect(x - 22, 0, 44, 54, c, 12) for x, c in ((-54, '#2aa79a'), (0, '#f0a070'), (54, '#b794e0')))))))
save('flow.p1', 'What you need', things((('paper', sheet), ('a ruler', ruler), ('a pencil', pencil), ('4 coloured pencils', pens), ('or 4 shapes', shapes), ('a partner', circ(0, -24, 26, '#c98d62') + rect(-28, 6, 56, 62, '#2aa79a', 14)))))

# ---------- the story, and scripts you can't read
lamp = lambda x, y: path(f'M{x},{y} l0,70', w=12, col='#b8862b') + el(x, y + 74, 34, 11, '#d9a63a') + el(x, y, 44, 15, '#e7bb55') + el(x, y - 5, 26, 6, '#8a6420')
def leafb(x, y, n=7): return ''.join(rect(x + 3 * k, y - 11 * k, 440, 16, ('#e2c68c', '#d6b676')[k % 2], 5) for k in range(n)) + rect(x - 6, y + 14, 452, 18, '#8a5a34', 4) + rect(x + 12, y - 11 * n - 6, 452, 18, '#8a5a34', 4) + path(f'M{x + 120},{y + 34} L{x + 128},{y - 11 * n - 8} M{x + 330},{y + 34} L{x + 338},{y - 11 * n - 8}', w=8, col=RED)
b = poly([(90, 300), (150, 110), (690, 110), (720, 300)], '#7d8794') + poly([(120, 290), (168, 130), (672, 130), (694, 290)], '#5b6470') + rect(90, 300, 630, 210, '#9aa4b0', 8) + rect(370, 330, 70, 50, '#c9ced8', 6) + dot(405, 358, 7) + lamp(200, 225) + lamp(290, 210) + lamp(600, 225)
save('story.0', 'A bundle of palm leaves in an old trunk', b + leafb(180, 440, 6) + big(560, 560, 'two wooden boards, tied with string', 24))
def scratch(x, y, n, seed): # joined loops, no real script
    q = random.Random(seed); d = f'M{x},{y}'
    for k in range(n): u, h = x + 25 * k, q.randint(14, 24); d += f' C{u + 4},{y - h} {u + 18},{y - h} {u + 16},{y - 4} C{u + 10},{y + q.randint(4, 9)} {u + 22},{y + 8} {u + 25},{y}'
    return path(d, w=3.5, col='#4a3218')
b = rect(20, 190, 760, 190, '#e2c68c', 10) + ''.join(scratch(50, 235 + 52 * k, 24, k) for k in range(3)) + circ(262, 262, 9, '#fff6e0') + circ(540, 262, 9, '#fff6e0') + circ(718, 285, 42, 'none').replace('class="o"', f'stroke="{RED}" stroke-width="6"') + scratch(694, 294, 2, 9)
save('story.3', 'One leaf, and a correction in the margin', b + arr(718, 440, 718, 335, RED) + big(560, 475, 'a letter someone put right', 26, RED))
S = ('दस रुपये', 'দশ টাকা', 'பத்து ரூபாய்', 'ਦਸ ਰੁਪਏ', 'દસ રૂપિયા', 'പത്തു രൂപ', 'ଦଶ ଟଙ୍କା', 'دس روپے')
b = rect(60, 85, 680, 430, '#efe3c6', 10) + ''.join(f'<text x="{230 + 340 * (k % 2)}" y="{165 + 100 * (k // 2)}" text-anchor="middle" font-family="FreeSans, FreeSerif, Unifont" font-size="44" fill="{INK}">{t}</text>' for k, t in enumerate(S))
save('roots.0 spot.0', 'Ten rupees, in eight scripts', b, 'Which of these can you read?')
print(len(done))

# ---------- pictures with letters, in the same four colours as everywhere else (and as in L3)
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
def rungs(x, y, seq, dy, c1, c2, w): # an upright ladder: each rung is two letters in their colours
    b = ''.join(thin(x, y + dy * k, x + w / 2, y + dy * k, LET[c], 15) + thin(x + w / 2, y + dy * k, x + w, y + dy * k, LET[PAIR[c]], 15) for k, c in enumerate(seq)); e = y + dy * (len(seq) - 1) + 28
    return b + thin(x, y - 28, x, e, c1, 14) + thin(x + w, y - 28, x + w, e, c2, 14)
b, f = '', lambda y, s: 400 + s * 82 * math.sin((y - 90) / 54)
for k in range(17):
    y = 104 + k * 27; c = 'ATGCCAGTA'[k % 9]; m = 400
    if abs(f(y, 1) - f(y, -1)) > 30: b += thin(f(y, 1), y, m, y, LET[c], 12) + thin(m, y, f(y, -1), y, LET[PAIR[c]], 12)
for s1 in (-1, 1): b += line([(f(y, s1), y) for y in range(90, 556, 5)], 12, f'stroke="{OLD}"')
save('term.0', 'DNA', b + big(560, 290, 'the coloured', 25, INK, 'start') + big(560, 320, 'rungs are the', 25, INK, 'start') + big(560, 350, 'pairs of letters', 25, INK, 'start'))
save('term.2', 'The four letters of DNA', ''.join(tile(95 + 160 * k, 170, c, 130, h=150) + big(160 + 160 * k, 365, n, 27) for k, (c, n) in enumerate((('A', 'adenine'), ('T', 'thymine'), ('G', 'guanine'), ('C', 'cytosine')))) + big(240, 450, 'A pairs with T', 27) + big(560, 450, 'G pairs with C', 27))
save('term.3', 'One side of the ladder, with their letters', thin(300, 90, 300, 540, OLD, 18) + ''.join(thin(308, 124 + 76 * k, 400, 124 + 76 * k, INK, 9) + tile(396, 96 + 76 * k, c, 56) for k, c in enumerate('ATGCCA')) + big(270, 320, 'one strand', 27, INK, 'end'))
save('term.5', 'Each new ladder has one old side and one new side', ''.join(rungs(x, 130, 'ATCGTA', 62, a, d, 170) + big(x, 520, t1, 27) + big(x + 170, 520, t2, 27) for x, a, d, t1, t2 in ((130, OLD, NEW, 'old', 'new'), (500, NEW, OLD, 'new', 'old'))))
ROW = lambda y, seq, x=57, w=57: tiles(x, y, seq, w)
save('term.36', 'Read in threes', ROW(200, MSG) + ''.join(brace(57 + 171 * k, 272, 171, t, TEAL) for k, t in enumerate(('codon 1', 'codon 2', 'codon 3', 'codon 4'))), 'Each bracket is one codon')
save('term.37', 'Same letters, different threes', big(57, 120, 'Start at the first letter', 26, INK, 'start') + ROW(140, MSG) + ''.join(brace(57 + 171 * k, 212, 171, MSG[3 * k:3 * k + 3], TEAL) for k in range(4)) + big(57, 345, 'Start at the second letter', 26, INK, 'start') + ROW(365, MSG) + ''.join(brace(114 + 171 * k, 437, 171, MSG[3 * k + 1:3 * k + 4], RED) for k in range(3)))
save('term.38', 'The first AUG starts the chain', ROW(240, 'CGAUGGCUGAAU') + f'<rect x="163" y="228" width="187" height="88" rx="16" fill="none" stroke="{TEAL}" stroke-width="8"/>' + arr(256, 395, 256, 330, TEAL) + big(256, 430, 'start here', 29, TEAL) + arr(390, 360, 640, 360) + big(515, 400, 'and read on, in threes', 26))
save('term.39', 'UAA means stop', ROW(300, 'GCUUAAGCUGAA') + ''.join(brace(57 + 171 * k, 372, 171, t, c) for k, t, c in ((0, 'Ala', TEAL), (1, 'stop', RED))) + thin(313, 190, 313, 292, INK, 7) + poly([(313 + 58 * math.cos(math.radians(22.5 + 45 * k)), 140 + 58 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)], RED) + big(313, 150, 'STOP', 30, WHITE) + big(590, 440, 'not read any more', 26))
save('term.40', 'A tRNA', trna(360, 400, 'CGA', 'Ala', 1.7, 66) + big(240, 450, 'three letters', 27, INK, 'end') + big(590, 205, 'amino acid', 27, INK, 'start'), 'Three letters at one end, an amino acid at the other')
save('term.41', 'The anticodon pairs with the codon', trna(360, 330, 'UAC', None, 1.3, 70) + tiles(255, 420, 'AUG', 70) + rail(120, 680, 510, ORANGE) + big(235, 380, 'anticodon', 28, INK, 'end') + big(235, 470, 'codon', 28, INK, 'end') + big(520, 550, 'the message', 26, ORANGE))
b = chrom(190, 290, 1.1) + ''.join(circ(190 + a * 68, 290 + d * 143, 31, YEL) for a in (-1, 1) for d in (-1, 1)) + thin(290, 130, 400, 120, INK, 3) + thin(285, 165, 405, 400, INK, 3) + circ(570, 270, 200, WHITE)
save('expl.6.1', 'The caps are written TTAGGG, again and again', b + ''.join(tiles(435, 150 + 90 * k, 'TTAGGG', 45) for k in range(3)) + big(190, 510, 'a chromosome', 26) + big(570, 510, 'one strand of the cap', 26))
def spliced(y, seg): return ''.join(rect(40 + k * 144, y, 144, 74, c, 4) + big(112 + k * 144, y + 46, t, 27) for k, (t, c) in seg)
def snip(x, y): return thin(x, y, x - 17, y - 62, '#8f96a6', 9) + thin(x, y, x + 17, y - 62, '#8f96a6', 9) + ''.join(f'<ellipse cx="{x + d * 24}" cy="{y - 78}" rx="13" ry="19" fill="none" stroke="{RED}" stroke-width="8"/>' for d in (-1, 1)) + thin(x, y, x, y + 80, RED, 4)
b = spliced(200, list(enumerate(strip))) + ''.join(snip(184 + 144 * k, 200) for k in range(4)) + arr(400, 305, 400, 375) + big(430, 348, 'joined', 26, INK, 'start') + ''.join(rect(184 + k * 144, 395, 144, 74, c, 4) + big(256 + k * 144, 441, t, 27) for k, (t, c) in enumerate(strip[::2]))
save('term.31', 'Splicing: cut and join', b, 'The cuts are exactly where an intron meets an exon')
CODE = dict(zip((a + c + d for a in 'UCAG' for c in 'UCAG' for d in 'UCAG'), 'Phe Phe Leu Leu Ser Ser Ser Ser Tyr Tyr Stop Stop Cys Cys Stop Trp Leu Leu Leu Leu Pro Pro Pro Pro His His Gln Gln Arg Arg Arg Arg Ile Ile Ile Met Thr Thr Thr Thr Asn Asn Lys Lys Ser Ser Arg Arg Val Val Val Val Ala Ala Ala Ala Asp Asp Glu Glu Gly Gly Gly Gly'.split()))
TINT = dict(zip('Phe Leu Ser Tyr Cys Trp Pro His Gln Arg Ile Met Thr Asn Lys Val Ala Asp Glu Gly Stop'.split(), '#fbe08a #cdb8f0 #f9c08a #f4a6b8 #f6c744 #e9c7f2 #b8d8f5 #c9e8a8 #8fd0c6 #c9b5e8 #a8dfb8 #2f8f4e #e5b3d6 #b9dc96 #d9c3a5 #f0b0e8 #f5a08c #f3d3a0 #9fd0f2 #d3dbe2 #d9483b'.split()))
b = big(400, 34, '64 codons, 20 amino acids', 28) + big(400, 64, '2nd letter', 23, TEAL) + big(44, 72, '1st', 22, TEAL) + big(44, 96, 'letter', 22, TEAL) + big(752, 72, '3rd', 22, TEAL) + big(752, 96, 'letter', 22, TEAL)
for j, c in enumerate('UCAG'):
    b += big(167 + 156 * j, 96, c, 29) + big(44, 172 + 117 * j, c, 38)
    for i, a in enumerate('UCAG'):
        for m, d in enumerate('UCAG'):
            n = CODE[a + c + d]; y = 104 + 117 * i + 28 * m; b += rect(91 + 156 * j, y, 152, 27, TINT[n], 4) + big(167 + 156 * j, y + 21, f'{a}{c}{d} {n}', 20, WHITE if n in ('Stop', 'Met') else INK)
b += ''.join(big(740, 125 + 117 * i + 28 * m, d, 20) for i in range(4) for m, d in enumerate('UCAG'))
save('expl.12.1', '', b + rect(190, 573, 24, 18, TINT['Stop'], 3) + big(222, 589, 'stop', 21, INK, 'start') + rect(420, 573, 24, 18, TINT['Met'], 3) + big(452, 589, 'start, and also Met', 21, INK, 'start'))
def fork2(new): return ''.join(thin(x, 288, x, 300, LET[c], 10) + thin(x, 300, x, 312, LET[PAIR[c]], 10) for x, c in zip(range(540, 765, 32), 'ATCGTACG')) + path('M40,192 L470,192 L520,282 L765,282', w=12, col=OLD) + path('M40,408 L470,408 L520,318 L765,318', w=12, col=OLD) + big(650, 220, 'the ladder opens', 26) + arr(590, 245, 710, 245) + new
save('term.14', 'The leading strand', fork2(arr(50, 226, 440, 226, NEW, 12) + big(240, 280, 'one long piece', 28, TEAL)))
save('term.15', 'The lagging strand', fork2(''.join(arr(x + 110, 374, x, 374, ORANGE, 12) for x in (60, 200, 340)) + big(250, 335, 'many short pieces', 28, ORANGE)))
b = ''
for k, (y, t) in enumerate(((95, 'The old one stays whole'), (255, 'Old and new bits mixed'), (415, 'Half old, half new'))):
    b += big(50, y + 78, str(k + 1), 40, TEAL)
    if k == 1: b += ''.join(lad(x, y + 33 * i, 33, *((OLD, NEW), (NEW, OLD))[(i + d) % 2], 60, 1) for d, x in enumerate((120, 240)) for i in range(4))
    else: b += lad(120, y, 132, OLD, (OLD, NEW)[k // 2], 60) + lad(240, y, 132, NEW, (NEW, OLD)[k // 2], 60)
    b += big(350, y + 76, t, 29, INK, 'start')
save('expl.0.0', 'What are the two ladders made of after copying?', b + key(200, 585, OLD, 'old') + key(420, 585, NEW, 'new'))

"""Pictures for the DNA and RNA lesson (sci.genetics.dna-and-rna.L5): cards that needed one, and a picture for every step.
python3 app/build/drawings_py/l5_dna_lesson.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, el, INK
from l45_h4 import rect, thin
from l5_two_strands import big, old, arrow, ladder, TEAL, ORANGE, OLD, BASES

U, MSG = 'sci.genetics.dna-and-rna.L5', 'AUGGCUGAAUUCAAAGGUCUUACCGACUGGUAA'
WHITE, GREY, RED, NEW = '#ffffff', '#c9c9d1', '#d23c2a', '#0f9d8f'
PALE = ('#cfe4f2', '#f9e0a2')
TABLE = dict(zip([a + b + c for a in 'UCAG' for b in 'UCAG' for c in 'UCAG'],
    'Phe Phe Leu Leu Ser Ser Ser Ser Tyr Tyr Stop Stop Cys Cys Stop Trp Leu Leu Leu Leu Pro Pro Pro Pro His His Gln Gln Arg Arg Arg Arg '
    'Ile Ile Ile Met Thr Thr Thr Thr Asn Asn Lys Lys Ser Ser Arg Arg Val Val Val Val Ala Ala Ala Ala Asp Asp Glu Glu Gly Gly Gly Gly'.split()))
def box(x, y, w, h, f, s='', size=26, col=INK): return rect(x, y, w, h, f, 8) + (big(x + w / 2, y + h / 2 + size * .35, s, size, col) if s else '')
def rail(x, y, h, col): return thin(x, y, x, y + h, col, 13)
def pair(x, y, a, b, h=130):  # a short ladder: the colour of each side says old or new
    r = ''.join(thin(x, y + 18 + k * 31, x + 46, y + 18 + k * 31, BASES[k % 4], 7) for k in range(h // 32))
    side = lambda px, c: rail(px, y, h, c) if isinstance(c, str) else ''.join(rail(px, y + k * h / 4 + 3, h / 4 - 10, c[k % 2]) for k in range(4))
    return r + side(x, a) + side(x + 46, b)

def three_ways():
    b = big(400, 46, 'The old ladder is copied. What are the two new ones made of?', 25)
    for i, (n, w, p) in enumerate((('1', 'The old one stays whole', ((OLD, OLD), (NEW, NEW))), ('2', 'Old and new bits mixed', (((OLD, NEW), (NEW, OLD)), ((NEW, OLD), (OLD, NEW)))), ('3', 'Half old, half new', ((OLD, NEW), (NEW, OLD))))):
        y = 78 + i * 158
        b += big(60, y + 78, n, 44, TEAL) + pair(130, y, *p[0]) + pair(250, y, *p[1]) + big(350, y + 74, w, 32, INK, 'start')
    return b + box(210, 556, 34, 26, OLD) + big(256, 578, 'old', 26, INK, 'start') + box(400, 556, 34, 26, NEW) + big(446, 578, 'new', 26, INK, 'start')
def bubbles():
    b, y = big(400, 60, 'Copying starts at many places at once', 32), 270
    xs = ((60, 260), (300, 500), (540, 740))
    for s in (-1, 1):
        d = f'M10,{y + s * 16}'
        for a, z in xs: d += f' L{a},{y + s * 16} Q{(a + z) / 2},{y + s * 150} {z},{y + s * 16}'
        b += old(d + f' L790,{y + s * 16}')
    for a, z in xs: b += circ((a + z) / 2, y, 9, RED) + arrow((a + z) / 2 - 18, a + 32, y, TEAL) + arrow((a + z) / 2 + 18, z - 32, y, TEAL)
    return b + circ(200, 442, 11, RED) + big(226, 452, 'an origin, where copying starts', 28, INK, 'start') + big(400, 512, 'Each bubble opens both ways', 30, TEAL) + big(400, 556, 'until it meets the next one', 30, TEAL)
def starter():
    b = big(60, 130, 'old strand', 28, OLD, 'start') + rect(50, 150, 700, 26, OLD, 8)
    seq, up = 'TACGGATCCA', dict(zip('ATGCU', 'TACG?'))
    for k, c in enumerate(seq):
        x = 70 + k * 68
        b += thin(x + 24, 176, x + 24, 196, OLD, 8) + box(x, 194, 50, 50, WHITE, c, 30)
        if k < 7:
            n = {'T': 'A', 'A': 'U' if k < 3 else 'T', 'C': 'G', 'G': 'C'}[c]
            b += box(x, 256, 50, 50, '#f3a08f' if k < 3 else '#8fd0c6', n, 30)
    b += rect(66, 310, 194, 20, RED, 6) + rect(270, 310, 262, 20, TEAL, 6)
    b += el(570, 286, 52, 46, '#c9b3e6') + big(570, 372, 'DNA polymerase', 26, '#6b46a5') + arrow(640, 740, 286, INK)
    return b + big(160, 370, 'starter (RNA)', 26, RED) + big(390, 370, 'new DNA', 26, TEAL) + big(400, 480, 'The starter goes down first.', 31) + big(400, 526, 'Then letters are added at the front, one by one.', 31)
def splice():
    b, C = big(400, 60, 'The RNA copied from the gene', 30), ('#8cc4ee', '#a9d48a', '#f6b26b')
    x = 40
    for k, (w, f, s) in enumerate(((150, C[0], 'exon 1'), (135, GREY, 'intron'), (150, C[1], 'exon 2'), (135, GREY, 'intron'), (150, C[2], 'exon 3'))): b += box(x, 85, w, 72, f, s, 28); x += w
    b += big(400, 215, 'Cut out the introns and join the exons', 30, RED)
    for y, L, s in ((250, (0, 1, 2), 'one protein'), (390, (0, 2), 'another protein')):
        for i, k in enumerate(L): b += box(60 + i * 150, y, 150, 72, C[k], f'exon {k + 1}', 28)
        b += big(550, y + 46, s, 30, INK, 'start')
    return b + big(400, 540, 'Exons can be left out. They stay in order.', 30, TEAL)
def trna(x, y, name, letters, f, sw=None):
    b = rect(x - 14, y, 28, 130, '#c9b3e6', 12) + circ(x, y - 32, 44, f) + big(x, y - 22, name, 27)
    return b + ''.join(box(x - 60 + k * 40, y + 128, 40, 42, WHITE, c, 26) for k, c in enumerate(letters))
def swap():
    b = big(200, 60, 'Usual', 32) + big(600, 60, 'In the test', 32, RED)
    for x, n, f in ((200, 'Cys', '#f6c744'), (600, 'Ala', '#f3a08f')):
        b += trna(x, 160, n, 'ACA', f) + ''.join(box(x - 60 + k * 40, 340, 40, 42, PALE[0], c, 26) for k, c in enumerate('UGU')) + thin(x - 150, 390, x + 150, 390, OLD, 10)
        b += big(x, 432, 'UGU on the message', 26) + big(x, 500, n + ' goes into the protein', 28, INK if n == 'Cys' else RED)
    return b + thin(400, 40, 400, 520, GREY, 4) + big(400, 565, 'The letters match, so the ribosome uses it. It never looks at the top.', 23, TEAL)
def shorter():
    b = big(400, 60, 'A little of the cap is lost at every copying', 31)
    for k, (s, c) in enumerate((('at first', 6), ('later', 4), ('much later', 2))):
        y = 110 + k * 130
        b += box(230, y, 250, 72, '#c9b3e6', 'genes', 30) + ''.join(box(480 + i * 44, y, 44, 72, '#f6c744') for i in range(c)) + big(205, y + 46, s, 28, INK, 'end')
    return b + box(200, 522, 34, 34, '#f6c744') + big(248, 549, 'one TTAGGG after another', 28, INK, 'start')
def amount():
    b = big(400, 56, 'All of our DNA', 32) + rect(50, 80, 700, 74, '#d9d9e3', 8) + rect(50, 80, 12, 74, RED, 0) + rect(62, 80, 60, 74, '#f6c744', 0)
    b += big(50, 196, 'Red: spells out proteins, about 1 to 2 in 100', 27, RED, 'start') + big(50, 236, 'Yellow: may be needed too. People still argue how much.', 25, INK, 'start')
    b += big(400, 330, 'DNA in one cell', 32)
    for y, s, n, f in ((360, 'human', 1, '#8cc4ee'), (450, 'onion', 5, '#d9a5c9')): b += big(190, y + 46, s, 30, INK, 'end') + ''.join(box(210 + i * 106, y, 100, 66, f) for i in range(n))
    return b + big(400, 572, 'An onion has about five times as much', 28, TEAL)
def fork(long_):
    b = old('M40,170 L460,170 L570,290 L765,290') + old('M40,450 L460,450 L570,330 L765,330') + ''.join(thin(x, 297, x, 323, BASES[k % 4], 8) for k, x in enumerate(range(600, 760, 36)))
    b += arrow(610, 750, 215, INK) + big(660, 180, 'the zip opens', 28)
    if long_: return b + arrow(60, 470, 212, TEAL) + big(250, 266, 'one long piece', 32, TEAL)
    return b + ''.join(arrow(x + 115, x, 408, ORANGE) for x in (60, 200, 340)) + big(250, 366, 'many short pieces', 32, ORANGE)

def cod(m, st): return [m[i:i + 3] for i in range(st, len(m) - 2, 3)]
def strip(y, m, st, names=True, stop=True):  # the message in two lines, three letters to a box, the amino acid under each
    b, L = '', cod(m, st)
    for k, c in enumerate(L):
        x, yy = 22 + k % 6 * 127, y + k // 6 * 150
        s = TABLE[c]
        b += box(x, yy, 121, 56, PALE[k % 2], c, 34) + (big(x + 60, yy + 96, s, 32, RED if s == 'Stop' else TEAL) if names else '')
        if stop and s == 'Stop': break
    return b
def raw():
    b = big(400, 60, 'Write 33 letters with no gaps', 32)
    for k, c in enumerate(MSG): b += box(40 + k % 11 * 66, 110 + k // 11 * 110, 66, 72, WHITE, c, 38)
    return b + big(400, 500, 'One long strip. It is shown here in 3 lines', 27) + big(400, 536, 'so that you can read it.', 27)
def cats():
    def row(y, s, L, lab):
        b, x = big(400, y - 22, lab, 28, TEAL), 400 - (sum(map(len, L)) * 62 + (len(L) - 1) * 18) / 2
        for k, w in enumerate(L):
            for c in w: b += box(x, y, 60, 62, PALE[k % 2] if len(w) == 3 else WHITE, c, 34); x += 62
            x += 18
        return b
    return row(110, '', ['CATATERAT'], 'No gaps') + row(290, '', ['CAT', 'ATE', 'RAT'], 'Start at the first letter') + row(470, '', ['C', 'ATA', 'TER', 'AT'], 'Start one letter late')
def guess():
    b = big(400, 90, 'Start one letter late.', 34) + big(400, 140, 'How many of the ten stay the same?', 34)
    for k in range(10): b += box(70 + k % 5 * 135, 200 + k // 5 * 130, 118, 100, WHITE, '?', 52, TEAL)
    return b + big(400, 530, 'Write your guess down first', 32, RED)
def changed():
    m = list(MSG)
    for i, c in ((8, 'G'), (11, 'A'), (17, 'A'), (26, 'A')): m[i] = c
    m = ''.join(m); b = big(400, 60, 'Change the last letter of 4 groups', 32)
    for k, (o, n) in enumerate(((o, n) for o, n in zip(cod(MSG, 0), cod(m, 0)) if o != n)):
        y = 100 + k * 116
        b += box(120, y, 170, 80, PALE[0], o, 42) + arrow(320, 440, y + 40, INK) + box(470, y, 170, 80, PALE[1], n, 42) + big(80, y + 52, str((3, 4, 6, 9)[k]), 32, OLD)
    return b + big(400, 580, 'The number is the place of the group', 26, OLD)
def results():
    b, R = big(400, 60, 'Your results table', 32), (('Start at', 'Amino acids', 'Same as first'), ('1st letter', '10, then stop', '10'), ('2nd letter', '', ''), ('3rd letter', '', ''))
    for r, L in enumerate(R):
        for c, s in enumerate(L): b += box(30 + c * 248, 100 + r * 100, 244, 94, PALE[0] if not r else WHITE, s, 30)
    return b + big(400, 560, 'Then ask someone to check your work', 30, TEAL)

SIXTY = 'ATGCCGTAACGTTAGCTAGGCTATCGATCCGATTAGCCGATAGGCTAACGTCGATGCATC'
def sixty(cut, head, foot, who):
    n, b = 60 // cut, big(400, 56, head, 32)
    for k, c in enumerate(SIXTY):
        b += box(40 + k % 15 * 48, 90 + k // 15 * 88, 48, 58, ('#cfe4f2', '#f9e0a2', '#d7ecc8', '#f3cdd8')[k // n], c, 28)
    return b + big(400, 490, who, 30) + big(400, 550, foot, 30, TEAL)
SPL = (('RICE', 1), ('XQZVK', 0), ('AND DAL', 1), ('PLMNJ', 0), ('WITH GHEE', 1))
EX = ('#8cc4ee', '#a9d48a', '#f6b26b')
def words(y, L, xs=None):
    b, x = '', 400 - sum(len(s) * 21 + 24 for s, _ in L) / 2
    for s, f in L: w = len(s) * 21 + 24; b += box(x, y, w, 84, f, s, 27); x += w
    return b
def gene(): return big(400, 130, 'Write these five parts on one strip', 32) + words(210, [(s, EX[i // 2] if e else GREY) for i, (s, e) in enumerate(SPL)]) + big(400, 400, 'Coloured parts are exons. Grey parts are introns.', 28, TEAL)
def cutout():
    b, x = big(400, 80, 'Cut out the grey parts and join the rest', 32), 400 - sum(len(s) * 21 + 24 for s, _ in SPL) / 2
    for i, (s, e) in enumerate(SPL): w = len(s) * 21 + 24; b += box(x, 150 if e else 260, w, 84, EX[i // 2] if e else GREY, s, 27); x += w
    return b + words(430, [('RICE', EX[0]), ('AND DAL', EX[1]), ('WITH GHEE', EX[2])]) + big(400, 570, 'one message', 28, TEAL)
def second(): return big(400, 100, 'The first message', 30) + words(125, [('RICE', EX[0]), ('AND DAL', EX[1]), ('WITH GHEE', EX[2])]) + big(400, 330, 'Leave out the middle part', 30, RED) + words(355, [('RICE', EX[0]), ('WITH GHEE', EX[2])]) + big(400, 510, 'One gene, two messages', 32, TEAL)
def shape(k, x, y, r=22):
    if k == 0: return circ(x, y, r, '#e8593b')
    if k == 1: return rect(x - r, y - r, 2 * r, 2 * r, '#4aa3df', 4)
    if k == 2: return f'<polygon class="o" points="{x},{y - r} {x + r},{y + r} {x - r},{y + r}" fill="#7ab648"/>'
    import math
    return '<polygon class="o" points="' + ' '.join(f'{x + (r * 1.2 if i % 2 == 0 else r * .5) * math.sin(i * math.pi / 5):.1f},{y - (r * 1.2 if i % 2 == 0 else r * .5) * math.cos(i * math.pi / 5):.1f}' for i in range(10)) + '" fill="#f6c744"/>'
def grid(first, x, y, c, fill=None):
    b = first(x + c * 2, y - 26) if callable(first) else big(x + c * 2, y - 12, first, 32)
    return b + ''.join(rect(x + j * c, y + i * c, c, c, fill(i, j) if fill else WHITE, 0) for i in range(4) for j in range(4))
def grids(kind):
    b = big(400, 40, 'Four grids of 16 boxes: 64 boxes', 30)
    for k in range(4):
        x, y = (130, 510)[k % 2], (112, 372)[k // 2]
        b += grid((lambda a, c, k=k: shape(k, a, c, 17)) if kind else 'UCAG'[k], x, y, 48)
        for i in range(4):
            b += (shape(i, x - 26, y + 24 + i * 48, 13) if kind else big(x - 26, y + 34 + i * 48, 'UCAG'[i], 24))
    return b
def filled():
    L = 'E E E E A A A T T T O O N N I I'.split()
    b = big(400, 60, 'Write one meaning in every box', 32) + shape(0, 400, 118, 22)
    for k, c in enumerate(L): b += box(180 + k % 4 * 110, 150 + k // 4 * 88, 110, 88, PALE[0] if c in 'EAT' else WHITE, c, 40)
    return b + big(400, 550, 'Letters you use a lot, like E, get more boxes', 28, TEAL)
def message():
    b = big(400, 70, 'Three shapes make one letter', 32)
    for k, s in enumerate((0, 1, 2, 3, 0, 0, 2, 3, 1)): b += shape(s, 80 + k * 80, 200, 26)
    for k in range(3): b += thin(50 + k * 240, 250, 270 + k * 240, 250, TEAL, 8)
    b += big(400, 370, 'Your partner starts one shape late', 32, RED)
    for k, s in enumerate((0, 1, 2, 3, 0, 0, 2, 3, 1)): b += shape(s, 80 + k * 80, 450, 26)
    return b + ''.join(thin(130 + k * 240, 500, 350 + k * 240, 500, RED, 8) for k in range(2))
def coloured():
    C = ('#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#b58be0', '#f3a0c0', '#8fd0c6', '#c98f5a')
    b = big(400, 40, 'One way: a whole row in one colour', 30)
    for k in range(4):
        x, y = (130, 510)[k % 2], (102, 362)[k // 2]
        b += grid('UCAG'[k], x, y, 48, lambda i, j, k=k: C[(k * 2 + i // 2) % 8]) + ''.join(big(x - 26, y + 34 + i * 48, 'UCAG'[i], 24) for i in range(4))
    return b
def slips():
    b = big(400, 56, 'The nine slips of GCU', 32)
    for c, (h, L) in enumerate((('1st letter', 'UCU CCU ACU'), ('2nd letter', 'GUU GAU GGU'), ('3rd letter', 'GCC GCA GCG'))):
        b += big(140 + c * 260, 120, h, 30, TEAL)
        for r, s in enumerate(L.split()):
            b += box(50 + c * 260, 145 + r * 100, 180, 84, WHITE, '', 40)
            for i, l in enumerate(s): b += big(100 + c * 260 + i * 40, 202 + r * 100, l, 40, RED if i == c else INK)
    return b + big(400, 510, 'For each one, ask: is the colour', 30) + big(400, 550, 'the same as the colour of GCU?', 30)
def cards(n):
    L = cod(MSG, 0); b = big(400, 50, ('Message cards in a row, stop card last', 'Three tRNA cards each, the rest in a pile', 'Match the next message card')[n], 31)
    for k, c in enumerate(L):
        if n and k > 5: break
        b += box(22 + k % 6 * 127, 80 + k // 6 * 170, 115, 140 if not n else 100, '#f3a08f' if c == 'UAA' else PALE[0], c, 36)
    if n == 0: return b + big(400, 480, '11 cards, codon side up', 30, TEAL)
    if n == 1:
        for p, (x, H) in enumerate(((40, ('CGA', 'AAG', 'CAU')), (530, ('UAC', 'CCA', 'AGG')))): b += ''.join(box(x + i * 78, 260, 72, 110, '#d9c7f0', a, 26) for i, a in enumerate(H)) + big(x + 114, 420, f'player {p + 1}', 28)
        return b + ''.join(box(350 + i * 8, 260 - i * 8, 90, 120, '#8a6bb8') for i in range(4)) + big(400, 420, 'pile', 28)
    for i, (a, z) in enumerate(zip('GCU', 'CGA')): b += box(240 + i * 110, 240, 100, 84, PALE[0], a, 46) + thin(290 + i * 110, 330, 290 + i * 110, 364, TEAL, 8) + box(240 + i * 110, 370, 100, 84, '#d9c7f0', z, 46)
    return b + big(220, 292, 'message', 28, INK, 'end') + big(220, 422, 'your card', 28, INK, 'end') + big(400, 530, 'A pairs with U. G pairs with C.', 32, TEAL)

out = {
    'expl.0.0': three_ways(), 'expl.2': bubbles(), 'expl.3': starter(), 'expl.6.0': shorter(), 'expl.10': splice(), 'expl.14.0': swap(), 'expl.17': amount(),
    'term.6': ladder(), 'term.14': fork(True), 'term.15': fork(False),
    'setup.e1.0': cats(), 'setup.e1.1': raw(), 'setup.e1.2': big(400, 60, 'Read in threes from the first letter', 32) + strip(110, MSG, 0), 'setup.e1.3': guess(),
    'setup.e1.4': big(400, 60, 'Start at the second letter', 32) + strip(110, MSG, 1, names=False) + big(400, 420, 'The first letter, A, is left out.', 29, RED) + big(400, 470, 'Two letters are left over at the end.', 29), 'setup.e1.5': big(400, 60, 'Start at the third letter', 32) + strip(110, MSG, 2, names=False, stop=False) + big(400, 420, 'The first two letters, A and U, are left out.', 29, RED) + big(400, 470, 'One letter is left over at the end.', 29),
    'setup.e1.6': changed(), 'setup.e1.7': results(),
    'setup.a2.0': sixty(4, 'Write 60 letters, in four parts of 15', 'Each colour is one part', '15 + 15 + 15 + 15 = 60'), 'setup.a2.1': sixty(1, 'Round 1: one person', 'Stop the clock at the last letter', 'One person copies all 60'),
    'setup.a2.2': sixty(2, 'Round 2: two people', 'Tape the two halves, then stop the clock', 'Each person copies 30, together'), 'setup.a2.3': sixty(4, 'Round 3: four people', 'Tape the four parts, then stop the clock', 'Each person copies 15, together'),
    'setup.a3.0': gene(), 'setup.a3.1': cutout(), 'setup.a3.2': second(),
    'setup.p1.0': grids(True), 'setup.p1.1': filled(), 'setup.p1.2': message(),
    'setup.ch1.0': grids(False), 'setup.ch1.1': coloured(), 'setup.ch1.2': slips(),
    'setup.g1.0': cards(0), 'setup.g1.1': cards(1), 'setup.g1.2': cards(2),
}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{U}__{k}.svg'), 'w').write(wrap(v))

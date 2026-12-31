"""Redrawn pictures for DNA and RNA L5, cards expl.8 to expl.15 (gene to RNA, switches, splicing, threes, code table,
tRNA, loading enzymes, ribosome). Every part is named on the picture and the steps are numbered.
python3 app/build/drawings_py/dna_l5_b.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, poly, arrow, INK
from l45_h4 import rect, path, thin, T, title, RED, BLUE, GREEN, YEL, ORG, PINK
from l45_h112 import DNA, BASE, PUR, DARK, LIGHT, bracket

out = {}
def put(key, body): out[f'{DNA}__{key}'] = wrap(body)

PEACH, CREAM, TRNA = '#f9cf9a', '#fff6e0', '#c9a8e8'
# one colour for each amino acid, the same in every picture
AA = {'Met': ORG, 'Ala': PINK, 'Glu': '#5cc8c0', 'Phe': '#8fd0a0', 'Lys': '#9aa7e8', 'Trp': '#b7d36a', 'Leu': '#c98b5a'}

def tile(x, y, ch, w=36, h=36, fs=22):
    return rect(x - w / 2, y - h / 2, w, h, BASE[ch], 6) + f'<text x="{x}" y="{y + fs * .36:.0f}" text-anchor="middle" style="font:700 {fs}px sans-serif;fill:{INK}">{ch}</text>'
def num(x, y, n, r=17): return circ(x, y, r, '#fff') + f'<text x="{x}" y="{y + 8}" text-anchor="middle" style="font:700 22px sans-serif;fill:{INK}">{n}</text>'
def step(x, y, n, s, c='t'): return num(x, y - 9, n) + T(x + 28, y, s, c, 'start')
def smooth(pts):
    d = f'M{pts[0][0]:.0f},{pts[0][1]:.0f}'
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        d += f' C{p1[0] + (p2[0] - p0[0]) / 6:.0f},{p1[1] + (p2[1] - p0[1]) / 6:.0f} {p2[0] - (p3[0] - p1[0]) / 6:.0f},{p2[1] - (p3[1] - p1[1]) / 6:.0f} {p2[0]:.0f},{p2[1]:.0f}'
    return d
def stroke(d, col, w, extra=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def pipe(d, w, col): return stroke(d, INK, w + 8) + stroke(d, col, w)
def sarrow(x1, y1, x2, y2, w=5, h=16):
    L = math.dist((x1, y1), (x2, y2)); ux, uy = (x2 - x1) / L, (y2 - y1) / L; bx, by_ = x2 - ux * h, y2 - uy * h
    return thin(x1, y1, bx, by_, INK, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx - uy * h * .6:.0f},{by_ + ux * h * .6:.0f} {bx + uy * h * .6:.0f},{by_ - ux * h * .6:.0f}" fill="{INK}"/>'
def plain(x, y, s, fs=21): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 {fs}px sans-serif;fill:{INK}">{s}</text>'
def aa(x, y, k, r=20): return circ(x, y, r, AA[k])
def wavy(x0, y0, x1, y1, n=5, amp=10):
    L = math.dist((x0, y0), (x1, y1)); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    return [(x0 + ux * L * t - uy * amp * math.sin(t * n * math.pi), y0 + uy * L * t + ux * amp * math.sin(t * n * math.pi)) for t in (i / 40 for i in range(41))]

# --- expl.8: one gene is copied into RNA
TOP = 'CATGGCTGAATTCG'; BOT = 'GTACCGACTTAAGC'
X = lambda i: 64 + i * 48
UP = {4: 34, 5: 62, 6: 70, 7: 70, 8: 62, 9: 34}; DN = {4: 45, 5: 88, 6: 100, 7: 100, 8: 88, 9: 45}
ty = lambda i: 243 - UP.get(i, 0); by = lambda i: 285 + DN.get(i, 0)
b = title('A gene is copied into RNA (transcription)') + el(376, 296, 196, 172, PEACH)
b += stroke(smooth([(X(i), ty(i) - 21) for i in range(14)]), DARK, 10) + stroke(smooth([(X(i), by(i) + 21) for i in range(14)]), DARK, 10)
tail = [(258, 446), (212, 472), (164, 492), (116, 506), (68, 514)]
spine = smooth([(X(8), by(8) - 40), (X(7), by(7) - 40), (X(6), by(6) - 40), (310, 338), (282, 372), (270, 410)] + tail)
b += stroke(spine, CREAM, 14) + stroke(spine, PUR, 8)
for i in range(14):
    if i not in UP: b += thin(X(i), 258, X(i), 270, INK, 4)
    b += tile(X(i), ty(i), TOP[i]) + tile(X(i), by(i), BOT[i])
for i in (6, 7, 8): b += tile(X(i), by(i) - 40, 'UGA'[i - 6])
for (x, y), ch in zip(tail, 'CGGUA'): b += tile(x, y, ch)
b += rect(X(9) - 18, by(9) - 58, 36, 36, 'none', 6, 'stroke-dasharray="6 5"') + tile(430, 246, 'A') + sarrow(452, 256, X(9) - 22, by(9) - 52)
b += T(376, 106, 'RNA polymerase (an enzyme)', 't')
b += step(40, 170, 3, 'DNA closes', 's') + T(68, 196, 'again', 's', 'start')
b += step(590, 170, 1, 'DNA opens', 's') + T(618, 196, 'here', 's', 'start')
b += arrow(580, 372, 730, 372) + T(660, 410, 'Polymerase') + T(660, 436, 'moves this way')
b += step(440, 506, 2, 'RNA letters join one by one,', 's') + T(468, 532, 'each paired to a DNA letter', 's', 'start')
b += T(236, 556, 'New RNA strand', 't') + T(400, 588, 'RNA uses the letter U where DNA uses T')
put('expl.8', b)

# --- expl.9: a gene switch (the lactose genes of E. coli)
def hexa(x, y, r=17): return poly([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], YEL)
def gene_bar(y): return rect(40, y, 720, 30, DARK, 6) + rect(130, y, 140, 30, GREEN, 0) + rect(270, y, 420, 30, BLUE, 0)
def polym(x, y): return el(x, y, 66, 35, PEACH)
def repressor(x, y, rot=0): return f'<g transform="rotate({rot} {x} {y})">' + path(f'M{x - 44},{y + 26} V{y - 14} Q{x},{y - 50} {x + 44},{y - 14} V{y + 26} H{x + 16} V{y + 6} H{x - 16} V{y + 26} Z', '#e88aa6') + '</g>'
b = title('A gene has a switch') + step(40, 108, 1, 'No milk sugar: the gene stays off')
b += gene_bar(225) + polym(196, 190) + T(176, 148, 'RNA polymerase') + repressor(318, 199) + T(376, 176, 'Repressor (a protein)', 's', 'start') + T(376, 202, 'blocks the way', 's', 'start')
b += T(200, 286, 'Promoter') + T(480, 286, 'Gene for a milk-sugar enzyme')
b += step(40, 350, 2, 'Milk sugar arrives: the gene is copied')
b += gene_bar(480) + repressor(250, 420, -25) + hexa(250, 437) + hexa(56, 412) + hexa(96, 392) + T(86, 458, 'Milk sugar')
b += T(308, 440, 'Repressor falls off', 's', 'start')
rna = wavy(580, 476, 452, 566, 5, 9)
b += stroke(smooth(rna[::4]), CREAM, 14) + stroke(smooth(rna[::4]), PUR, 8) + polym(600, 446) + sarrow(672, 446, 748, 446, 6, 22) + T(600, 398, 'RNA polymerase moves along')
b += T(200, 540, 'Promoter') + T(642, 560, 'New RNA copy of the gene')
put('expl.9', b)

# --- expl.10: splicing
def scissors(x, y): return thin(x - 14, y - 26, x + 12, y + 14, INK, 5) + thin(x + 14, y - 26, x - 12, y + 14, INK, 5) + circ(x - 15, y + 26, 11, '#fff') + circ(x + 15, y + 26, 11, '#fff')
EX = {1: BLUE, 2: GREEN, 3: ORG}
def exon(x, y, n, w=120): return rect(x, y, w, 50, EX[n], 8) + plain(x + w / 2, y + 33, f'Exon {n}')
def intron(x, y, rot=0): return f'<g transform="rotate({rot} {x + 55} {y + 25})">' + rect(x, y, 110, 50, LIGHT, 8) + plain(x + 55, y + 33, 'Intron') + '</g>'
b = title('The RNA message is cut and joined (splicing)') + step(40, 104, 1, 'New RNA copy of a gene')
b += exon(110, 118, 1) + intron(230, 118) + exon(340, 118, 2) + intron(460, 118) + exon(570, 118, 3)
b += step(40, 220, 2, 'The introns are cut out')
b += exon(110, 246, 1) + exon(340, 246, 2) + exon(570, 246, 3) + intron(230, 316, -8) + intron(460, 316, 8) + scissors(285, 266) + scissors(515, 266)
b += step(40, 416, 3, 'The exons are joined. Two ways:')
b += exon(40, 432, 1, 100) + exon(140, 432, 2, 100) + exon(240, 432, 3, 100) + exon(480, 432, 1, 100) + exon(580, 432, 3, 100)
b += T(190, 512, 'All three: protein A') + T(580, 512, 'Exon 2 left out: protein B') + T(400, 574, 'One gene can give more than one protein', 't')
put('expl.10', b)

# --- expl.11: reading in threes
NAME = {'Met': 'Methionine', 'Ala': 'Alanine', 'Glu': 'Glutamic acid', 'Trp': 'Tryptophan', 'Leu': 'Leucine'}
def frame(y, shift, acids, codon_words):
    s = 'AUGGCUGAA'; x = lambda i: 136 + i * 66; b = ''
    for i, ch in enumerate(s): b += tile(x(i), y, ch, 56, 56, 30)
    for g, k in enumerate(acids):
        i0 = shift + g * 3; col = (BLUE, RED, GREEN)[g]; cx = x(i0 + 1)
        b += bracket(x(i0) - 28, x(i0 + 2) + 28, y + 36, col)
        if codon_words: b += T(cx, y + 76, f'Codon {g + 1}')
        yy = y + (112 if codon_words else 80)
        b += aa(cx - 5.7 * len(NAME[k]) - 14, yy - 7, k, 15) + T(cx + 12, yy, NAME[k])
    return b
b = title('The message is read in threes') + T(40, 108, 'Start at the first letter:', 't', 'start') + frame(152, 0, ('Met', 'Ala', 'Glu'), True)
b += T(40, 340, 'Start one letter late:', 't', 'start') + frame(384, 1, ('Trp', 'Leu'), False)
b += T(664, 464, 'left over') + T(400, 540, 'Each three letters (a codon) = one amino acid.') + T(400, 572, 'Same letters, different threes, different chain.')
put('expl.11', b)

# --- expl.12: the code table, drawn in the true places (rows 1st letter, columns 2nd, small boxes 3rd: U C A G)
ORDER = 'UCAG'; GX, GY, CW, CH = 96, 196, 104, 66
STOPC, STARTC, TRPC = INK, '#19b3a6', BLUE
def codon_col(c):
    if c in ('UAA', 'UAG', 'UGA'): return STOPC
    if c == 'AUG': return STARTC
    if c == 'UGG': return TRPC
    return ORG if c[:2] == 'GC' else '#fffdf5'
b = title('The code table: 64 codons, 20 amino acids')
b += ''.join(tile(150 + k * 44, 96, ch, 36, 36) for k, ch in enumerate(ORDER)) + T(322, 104, '4 letters, 3 at a time: 4 x 4 x 4 = 64 codons', 's', 'start')
b += T(GX + 2 * CW, 142, '2nd letter') + f'<text class="s" transform="translate(28 {GY + 2 * CH}) rotate(-90)" text-anchor="middle">1st letter</text>'
for r, a in enumerate(ORDER):
    b += tile(GX - 28, GY + r * CH + CH / 2, a, 34, 34) + tile(GX + r * CW + CW / 2, GY - 26, a, 34, 34)
    for c, s2 in enumerate(ORDER):
        b += rect(GX + c * CW, GY + r * CH, CW, CH, '#f1ead2', 4)
        for k, t3 in enumerate(ORDER): b += rect(GX + c * CW + 8 + k * 23, GY + r * CH + 10, 19, CH - 20, codon_col(a + s2 + t3), 3)
b += T(GX + 2 * CW, GY + 4 * CH + 34, '4 small boxes: 3rd letter U, C, A, G')
for i, (col, l1, l2) in enumerate(((STARTC, 'AUG: start', '(methionine)'), (ORG, 'GC + any letter:', 'alanine, 4 codons'), (TRPC, 'UGG: tryptophan,', 'only 1 codon'), (STOPC, 'UAA, UAG, UGA:', 'stop, 3 codons'))):
    y = 196 + i * 72
    b += rect(532, y, 30, 40, col, 4) + T(574, y + 18, l1, 's', 'start') + T(574, y + 44, l2, 's', 'start')
b += T(400, 560, '61 codons name the 20 amino acids. 3 codons mean stop.', 't')
put('expl.12', b)

# --- expl.13: tRNA, the adaptor
def trna_big(cx, top, bottom, arm, anti, k=None, w=34):
    d = f'M{cx},{bottom} V{top} H{cx + arm}'
    b = pipe(d, w, TRNA) + ''.join(tile(cx + (i - 1) * 54, bottom + 26, ch, 46, 46, 26) for i, ch in enumerate(anti))
    return b + (aa(cx + arm + 34, top, k, 32) if k else '')
MX = lambda i: 90 + i * 54
b = title('tRNA: one end reads a codon, one carries an amino acid')
b += rect(50, 462, 520, 62, '#fffdf5', 8) + ''.join(tile(MX(i), 493, ch, 46, 46, 26) for i, ch in enumerate('AUGGCUGAA'))
b += trna_big(MX(4), 170, 390, 150, 'CGA', 'Ala') + ''.join(thin(MX(i), 441, MX(i), 468, INK, 5) for i in (3, 4, 5))
b += bracket(MX(3) - 24, MX(5) + 24, 528) + T(MX(4), 572, 'Codon: 3 letters of the RNA message')
b += T(170, 250, 'tRNA', 't') + T(170, 280, 'a small folded RNA') + T(214, 408, 'Anticodon:', 's', 'end') + T(214, 434, '3 letters', 's', 'end')
b += T(402, 408, 'G pairs with C,', 's', 'start') + T(402, 434, 'U pairs with A', 's', 'start')
b += T(600, 110, 'Amino acid: alanine', 't') + thin(545, 145, 575, 122, INK, 3)
# a plug adaptor beside
b += rect(630, 330, 130, 100, '#fff', 14) + rect(662, 430, 14, 44, DARK, 4) + rect(714, 430, 14, 44, DARK, 4) + rect(668, 352, 12, 30, DARK, 4) + rect(710, 352, 12, 30, DARK, 4)
b += T(695, 512, 'A plug adaptor') + T(695, 538, 'also has two') + T(695, 564, 'different ends')
put('expl.13', b)

# --- expl.14: the loading enzymes
def trna_left(cx, y, k=None, arm=92):
    """stem down from (cx, y), arm pointing left; the amino acid joins at the arm's tip"""
    b = pipe(f'M{cx},{y + 80} V{y} H{cx - arm}', 22, TRNA) + ''.join(tile(cx + (i - 1) * 34, y + 104, ch, 30, 30, 20) for i, ch in enumerate('CGA'))
    return b + (aa(cx - arm - 32, y, k, 26) if k else '')
def loader(x, y):
    d = f'M{x + 40},{y} H{x + 170} Q{x + 210},{y} {x + 210},{y + 42} H{x + 96} V{y + 78} H{x + 210} Q{x + 210},{y + 120} {x + 170},{y + 120} H{x + 40} Q{x},{y + 120} {x},{y + 80} V{y + 40} Q{x},{y} {x + 40},{y} Z'
    return path(d, PEACH) + circ(x + 70, y + 60, 31, CREAM)
b = title('A loading enzyme joins amino acid and tRNA') + step(40, 106, 1, 'Three things meet')
b += aa(100, 190, 'Ala', 26) + T(100, 250, 'Amino acid:') + T(100, 276, 'alanine') + loader(250, 130) + T(355, 286, 'Loading enzyme', 't') + T(355, 314, 'for alanine only')
b += trna_left(700, 190) + T(622, 250, 'Empty', 's', 'end') + T(622, 276, 'tRNA', 's', 'end') + sarrow(140, 190, 232, 190, 6, 22) + sarrow(584, 190, 478, 190, 6, 22)
b += step(40, 356, 2, 'The enzyme joins them') + loader(50, 372) + aa(120, 432, 'Ala', 26) + trna_left(336, 432, None, 180)
b += step(450, 356, 3, 'Loaded tRNA leaves') + trna_left(690, 432, 'Ala') + sarrow(410, 480, 500, 480, 6, 22)
b += T(610, 500, 'carries', 's', 'end') + T(610, 526, 'alanine', 's', 'end')
b += T(400, 588, '20 loading enzymes: one for each amino acid')
put('expl.14', b)

# --- expl.15: the ribosome
MSG = ('AUG', 'GCU', 'GAA', 'UUC', 'AAA', 'GGU'); CX = lambda k: 76 + k * 104
def seat_trna(k, anti, top=262):
    return pipe(f'M{CX(k)},{406} V{top}', 20, TRNA) + ''.join(tile(CX(k) + (i - 1) * 31, 422, ch, 28, 28, 20) for i, ch in enumerate(anti))
b = title('The ribosome joins amino acids into a chain')
b += rect(232, 176, 320, 262, '#bfe3f5', 90) + rect(240, 470, 304, 66, '#9fd0ea', 30)
b += rect(20, 440, 664, 36, '#fffdf5', 6) + ''.join(tile(CX(k) + (i - 1) * 31, 458, ch, 28, 28, 20) for k, c in enumerate(MSG) for i, ch in enumerate(c))
b += seat_trna(2, 'CUU') + seat_trna(3, 'AAG') + seat_trna(4, 'UUU')
chain = [(388, 240, 'Phe'), (372, 204, 'Glu'), (396, 170, 'Ala'), (378, 134, 'Met')]
b += stroke(smooth([(x, y) for x, y, _ in chain]), INK, 5) + ''.join(aa(x, y, k, 19) for x, y, k in reversed(chain)) + aa(492, 240, 'Lys', 19)
b += stroke('M410,228 Q438,204 462,222', INK, 5) + sarrow(458, 219, 468, 228)
for k, n in ((2, 3), (3, 2), (4, 1)): b += num(CX(k), 506, n)
b += T(130, 150, 'Ribosome', 't') + thin(190, 160, 250, 200, INK, 3)
b += T(410, 112, 'Growing chain of', 's', 'start') + T(410, 138, 'amino acids', 's', 'start')
b += T(566, 190, 'Joined here by', 's', 'start') + T(566, 216, 'the RNA of the', 's', 'start') + T(566, 242, 'ribosome', 's', 'start') + thin(450, 204, 558, 196, INK, 3)
b += T(566, 316, 'Seat 1: a loaded', 's', 'start') + T(566, 342, 'tRNA comes in', 's', 'start') + sarrow(650, 380, 560, 380, 6, 22)
b += T(222, 300, 'Seat 3: empty', 's', 'end') + T(222, 326, 'tRNA leaves', 's', 'end') + sarrow(226, 380, 136, 380, 6, 22)
b += T(116, 560, 'RNA message') + T(400, 572, 'Seat 2 holds the chain') + sarrow(600, 520, 736, 520, 6, 22) + T(668, 560, 'Ribosome moves') + T(668, 586, 'one codon on')
put('expl.15', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

"""Redrawn DNA and RNA L5 word-card pictures term.36 to term.54: codon, reading frame, start and stop codon, tRNA,
anticodon, loading enzyme, ribosome, central dogma, reverse transcriptase, virus, microRNA, genome, epigenetic mark,
methyl group, bija, minimal cell, mitochondrion, particle.
python3 app/build/drawings_py/dna_l5_e.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h112 import (wrap, circ, line, poly, INK, rect, path, thin, dashed, T, title, RED, BLUE, GREEN,
                      YEL, GREY, ORG, PINK, SKY, BASE, PUR, DARK, LIGHT, bead, bracket, el, helix, dot, BROWN)

DNA = 'sci.genetics.dna-and-rna.L5'
out = {}
def put(key, body): out[f'{DNA}__{key}'] = wrap(body)

TRNA, MSG, CREAM = '#c9a8e8', '#e6dcf5', '#fffdf5'
AMINO = {'Met': ORG, 'Ala': GREEN, 'Glu': PINK, 'Trp': SKY, 'Leu': '#c98b5a'}
NAME = {'Met': 'Methionine', 'Ala': 'Alanine', 'Glu': 'Glutamic acid'}

def lines(x, y, rows, anchor='middle', dy=26): return ''.join(T(x, y + i * dy, r, 's', anchor) for i, r in enumerate(rows))
def num(x, y, n, r=17): return circ(x, y, r, CREAM) + T(x, y + 8, str(n))
def amino(x, y, a, r=28): return circ(x, y, r, AMINO[a]) + T(x, y + 7, a)
def head(x2, y2, a, col=INK, h=15):
    ex, ey = x2 - h * .8 * math.cos(a), y2 - h * .8 * math.sin(a); px, py = -math.sin(a) * h * .6, math.cos(a) * h * .6
    return f'<polygon points="{x2:.0f},{y2:.0f} {ex + px:.0f},{ey + py:.0f} {ex - px:.0f},{ey - py:.0f}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def arrow(x1, y1, x2, y2, col=INK, w=5, h=15):
    a = math.atan2(y2 - y1, x2 - x1)
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - h * .8 * math.cos(a):.0f}" y2="{y2 - h * .8 * math.sin(a):.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + head(x2, y2, a, col, h)
def cross(x, y, r=22): return thin(x - r, y - r, x + r, y + r, RED, 9) + thin(x - r, y + r, x + r, y - r, RED, 9)
def stopsign(x, y, r=40):
    pts = [(x + r * math.cos(math.radians(22.5 + 45 * k)), y + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    return poly(pts, RED) + f'<text x="{x}" y="{y + 8}" text-anchor="middle" style="font:700 21px sans-serif;fill:#fff">STOP</text>'
def rna_row(x0, y, s, dx, r=18, dim=()):
    b = rect(x0 - dx * .7, y - r - 8, (len(s) - 1) * dx + dx * 1.4, 2 * r + 16, MSG, r + 8)
    for i, c in enumerate(s):
        bb = bead(x0 + i * dx, y, c, r)
        b += f'<g opacity=".3">{bb}</g>' if i in dim else bb
    return b
def trna_shape(x0, y0, w=150, h=150, th=30, anti='CGA', amino_col=None, amino_txt='', br=17):
    """L-shaped tRNA: horizontal arm on top (amino acid at its right end), vertical arm down (anticodon at the bottom)"""
    b = rect(x0, y0, w, th, TRNA, th / 2) + rect(x0, y0, th, h, TRNA, th / 2)
    if amino_col: b += circ(x0 + w + 22, y0 + th / 2, 27, amino_col) + T(x0 + w + 22, y0 + th / 2 + 7, amino_txt)
    for i, c in enumerate(anti): b += bead(x0 + th / 2 + (i - 1) * (br * 2 + 2), y0 + h + br + 4, c, br)
    return b
def ribosome_blob(cx, cy, rx=135, ry=80):
    return el(cx, cy, rx, ry, '#f9d9a8') + T(cx, cy - 4, 'Ribosome') + T(cx, cy + 22, 'RNA and protein')
def squiggle(x, y, w=60, col=PUR, wd=6, amp=9):
    pts = [(x - w / 2 + i * 4, y + amp * math.sin(i * .7)) for i in range(int(w / 4) + 1)]
    return line(pts, wd, f'stroke="{col}"')
def chain(pts, names):
    b = line(pts, 5, 'stroke="#4a4560"')
    return b + ''.join(amino(x, y, a, 22) for (x, y), a in zip(pts, names))

# ---------- 36 Codon ----------
msg = 'AUGGCUGAA'; dx = 62; x0 = 400 - 4 * dx
b = title('A codon: three letters, one amino acid') + T(400, 102, 'Message (RNA)') + rna_row(x0, 152, msg, dx, 20)
for g, a in enumerate(('Met', 'Ala', 'Glu')):
    xa, xb = x0 + g * 3 * dx - 24, x0 + (g * 3 + 2) * dx + 24; cx = (xa + xb) / 2
    b += bracket(xa, xb, 186, (BLUE, RED, GREEN)[g]) + T(cx, 240, f'Codon {g + 1}') + arrow(cx, 256, cx, 322) + amino(cx, 352, a, 30) + T(cx, 410, NAME[a])
b += T(400, 490, 'One bracket = one codon = 3 letters') + T(400, 530, 'Each codon gives one amino acid')
put('term.36', b)

# ---------- 37 Reading frame ----------
def frame(y, s, shift, caption, cols, aas, dim=()):
    dx, x0 = 50, 400 - 4 * 50
    b = T(400, y - 50, caption) + rna_row(x0, y, s, dx, 17, dim)
    for g in range(len(aas)):
        xa, xb = x0 + (shift + g * 3) * dx - 21, x0 + (shift + g * 3 + 2) * dx + 21
        b += bracket(xa, xb, y + 26, cols[g]) + thin((xa + xb) / 2, y + 36, (xa + xb) / 2, y + 62, INK, 3) + amino((xa + xb) / 2, y + 92, aas[g])
    return b
msg = 'AUGGCUGAA'
b = title('Same letters, a different start') + frame(165, msg, 0, 'Frame 1: start at letter 1', (BLUE, RED, GREEN), ('Met', 'Ala', 'Glu'))
b += frame(375, msg, 1, 'Frame 2: start at letter 2', (BLUE, RED), ('Trp', 'Leu'), dim={0, 7, 8})
b += T(200, 478, 'skipped') + T(200 + 7.5 * 50, 478, 'left over')
b += T(400, 545, 'Every codon changes, so every amino acid changes') + T(400, 575, 'Met, Ala, Glu, Trp, Leu are amino acids')
put('term.37', b)

# ---------- 38 Start codon ----------
s = 'CGAUGGCUGAAU'; dx = 56; x0 = 108
b = title('The start codon AUG begins the chain') + rna_row(x0, 330, s, dx, 20, dim={0, 1})
b += el(x0 + 0.6 * dx, 222, 78, 42, '#f9d9a8') + T(x0 + 0.6 * dx, 229, 'Ribosome') + arrow(x0 + 0.6 * dx + 86, 222, x0 + 3 * dx - 6, 222)
b += T(400, 150, 'The ribosome slides along, looking for AUG')
b += rect(x0 + 2 * dx - 30, 298, 2 * dx + 60, 64, 'none', 30, f'style="stroke:{GREEN};stroke-width:6"')
b += T(x0 + 0.5 * dx, 398, 'Not read') + lines(x0 + 3 * dx, 410, ['Start codon: AUG', 'Reading begins here'], dy=28)
b += arrow(x0 + 3 * dx, 462, x0 + 3 * dx, 490) + amino(x0 + 3 * dx, 524, 'Met') + T(x0 + 3 * dx + 48, 532, 'first amino acid: Methionine', 's', 'start')
put('term.38', b)

# ---------- 39 Stop codon ----------
s = 'GCUUAA'; dx = 62; x0 = 245
b = title('A stop codon ends the chain') + rna_row(x0, 330, s, dx, 20)
b += bracket(x0 - 24, x0 + 2 * dx + 24, 362, BLUE) + bracket(x0 + 3 * dx - 24, x0 + 5 * dx + 24, 362, RED)
b += T(x0 + dx, 418, 'Codon') + T(x0 + 4 * dx, 418, 'Stop codon')
b += amino(x0 + dx, 228, 'Ala', 28) + arrow(x0 + dx, 294, x0 + dx, 264) + T(x0 + dx, 160, 'Amino acid added')
b += stopsign(x0 + 4 * dx, 228, 40) + T(x0 + 4 * dx, 150, 'No amino acid') + T(x0 + 4 * dx, 176, 'Chain ends here')
b += T(400, 480, 'The three stop codons') + ''.join(
    rect(188 + i * 150, 495, 124, 54, CREAM, 10) + ''.join(bead(188 + i * 150 + 26 + k * 36, 522, c, 15) for k, c in enumerate(w))
    for i, w in enumerate(('UAA', 'UAG', 'UGA')))
put('term.39', b)

# ---------- 40 tRNA ----------
b = title('tRNA: a small RNA shaped like an L')
b += trna_shape(290, 110, 190, 210, 36, 'UAC', ORG, '', 19)
b += lines(540, 118, ['Carries one', 'amino acid'], 'start') + thin(532, 124, 520, 128, GREY, 2)
b += lines(260, 200, ['tRNA'], 'end') + thin(266, 190, 284, 190, GREY, 2)
b += bracket(251, 349, 378, INK) + T(300, 424, 'Anticodon: 3 letters', 's') + T(300, 450, 'that read a codon', 's')
# plug adaptor
b += rect(130, 480, 90, 56, '#c9ced8', 8) + circ(160, 508, 7, INK) + circ(190, 508, 7, INK) + rect(220, 497, 36, 22, GREY, 2) + rect(256, 484, 40, 48, '#c9ced8', 6) + thin(296, 497, 326, 497, INK, 6) + thin(296, 519, 326, 519, INK, 6)
b += lines(350, 504, ['Like a plug adaptor:', 'one end reads, one end carries'], 'start', 28)
put('term.40', b)

# ---------- 41 Anticodon ----------
b = title('The anticodon pairs with the codon')
b += trna_shape(384, 92, 150, 135, 32, 'CGA', GREEN, 'Ala', 18)
b += T(584, 100, 'Alanine', 's', 'start')
codon = 'AUGGCUGAA'; dx = 40; x0 = 240; y = 350
b += rna_row(x0, y, codon, dx, 17)
for i, c in zip((3, 4, 5), 'GCU'):
    bx = x0 + i * dx; b += thin(bx, 273, bx, 331, BASE[c], 7)
b += T(x0 - 54, y + 8, '5′') + T(x0 + 8 * dx + 54, y + 8, '3′') + T(334, 262, '3′') + T(468, 262, '5′')
b += T(200, 232, 'Anticodon') + thin(262, 232, 318, 250, GREY, 2) + T(470, 170, 'tRNA', 's', 'start')
b += bracket(x0 + 3 * dx - 22, x0 + 5 * dx + 22, 372, INK) + T(400, 424, 'Codon GCU on the message')
b += lines(500, 232, ['Each letter joins', 'its partner'], 'start')
b += T(400, 495, 'In RNA: A pairs with U, G pairs with C')
put('term.41', b)

# ---------- 42 Loading enzyme ----------
ENZ = '#f6b98a'
b = title('A loading enzyme: right amino acid, right tRNA')
b += num(40, 118, 1) + T(70, 126, 'Enzyme joins a matching pair', 's', 'start')
b += circ(260, 300, 75, ENZ) + T(260, 295, 'Loading') + T(260, 321, 'enzyme')
b += trna_shape(70, 220, 118, 110, 28, 'CGA', None, '', 17)
b += lines(110, 410, ['tRNA with', 'anticodon CGA'])
b += amino(260, 170, 'Ala', 24) + T(296, 178, 'Alanine', 's', 'start') + arrow(260, 198, 260, 222)
b += arrow(350, 300, 420, 300)
b += num(440, 118, 2) + T(470, 126, 'Loaded tRNA', 's', 'start')
b += trna_shape(450, 220, 140, 130, 30, 'CGA', GREEN, 'Ala', 17)
b += lines(520, 430, ['tRNA now carries', 'alanine'])
b += circ(710, 340, 58, ENZ) + T(710, 335, 'Loading') + T(710, 361, 'enzyme') + T(710, 430, 'free again') 
b += T(400, 520, 'Twenty loading enzymes, one for each amino acid') + T(400, 552, 'Each one keeps the code true')
put('term.42', b)

# ---------- 43 Ribosome ----------
msg = 'AUGGCUGAAUUCAAA'
b = title('The ribosome builds a chain from the message')
b += ribosome_blob(400, 345, 135, 80)
b += rna_row(75, 450, msg, 46, 17)
# growing chain
cp = [(385, 262), (352, 222), (322, 180), (292, 140)]
b += chain(cp[::-1], ['Leu', 'Glu', 'Ala', 'Met'])
b += lines(240, 170, ['Growing chain', 'of amino acids'], 'end') + num(441, 224, 2) + T(470, 232, 'Joined on', 's', 'start')
tx = 590
b += rect(tx, 175, 80, 24, TRNA, 12) + rect(tx, 175, 24, 100, TRNA, 12) + circ(tx + 104, 187, 27, AMINO['Glu']) + T(tx + 104, 194, 'Glu')
b += ''.join(bead(tx + 12 + (i - 1) * 32, 297, c, 15) for i, c in enumerate('CUU'))
b += arrow(572, 312, 526, 330) + num(640, 340, 1) + lines(640, 380, ['tRNA brings', 'the next amino acid'])
b += T(120, 410, 'Message (RNA)', 's', 'start')
b += arrow(300, 545, 520, 545) + num(270, 545, 3) + T(540, 553, 'moves this way', 's', 'start')
put('term.43', b)

# ---------- 44 Central dogma ----------
b = title('Central dogma: how information flows')
b += helix(110, 150, 320, 38, 1.5, 8) + T(110, 366, 'DNA')
b += line([(320 + i * 10, 240 + 18 * math.sin(i * .55)) for i in range(17)], 7, f'stroke="{PUR}"') + T(400, 366, 'RNA')
prot = [(675 + 55 * math.cos(t) * (1 - t / 14), 240 + 55 * math.sin(t) * (1 - t / 14)) for t in [i * .75 for i in range(11)]]
b += line(prot, 5, 'stroke="#4a4560"') + ''.join(circ(x, y, 15, (RED, BLUE, GREEN, YEL, PUR, ORG)[i % 6]) for i, (x, y) in enumerate(prot)) + T(675, 366, 'Protein')
b += arrow(190, 255, 300, 255) + num(245, 150, 1) + T(245, 215, 'copied into') + arrow(495, 255, 575, 255) + num(535, 150, 2) + T(535, 215, 'built into')
b += path('M390,400 Q250,495 120,400', 'none', 5, GREEN, 'stroke-dasharray="2 10"') + head(116, 397, math.atan2(-95, -130), GREEN, 18) + lines(255, 525, ['Sometimes RNA is copied', 'back into DNA'])
b += path('M680,400 Q550,495 420,400', 'none', 5, RED, 'stroke-dasharray="2 10"') + cross(550, 448, 20) + lines(550, 525, ['Never from protein', 'back to RNA'])
put('term.44', b)

# ---------- 45 Reverse transcriptase ----------
b = title('Reverse transcriptase: RNA copied into DNA')
b += T(400, 100, 'The usual way: DNA is copied into RNA') + rect(150, 118, 150, 46, SKY, 12) + T(225, 150, 'DNA') + arrow(318, 141, 482, 141) + rect(500, 118, 150, 46, '#d3b6f0', 12) + T(575, 150, 'RNA')
b += thin(40, 205, 760, 205, GREY, 3) + T(400, 250, 'The reverse way: RNA is copied into DNA')
rna, dna = 'AUGCUAC', 'TACGATG'; x0, dx, yr, yd = 150, 66, 330, 410
b += rect(x0 - 40, yr - 28, 6 * dx + 80, 56, MSG, 28) + el(x0 + 4 * dx, 370, 56, 92, '#f6b98a')
b += ''.join(bead(x0 + i * dx, yr, c, 20) for i, c in enumerate(rna)) + ''.join(bead(x0 + i * dx, yd, c, 20) for i, c in enumerate(dna[:4]))
b += ''.join(thin(x0 + i * dx, yr + 22, x0 + i * dx, yd - 22, GREY, 4) for i in range(4))
b += bead(x0 + 4 * dx, 515, 'A', 20) + arrow(x0 + 4 * dx, 488, x0 + 4 * dx, 455) + T(x0 + 4 * dx, 565, 'next letter arrives')
b += T(98, yr + 8, 'RNA', 's', 'end') + T(98, yd + 8, 'New DNA', 's', 'end')
b += arrow(490, 395, 590, 395) + T(600, 403, 'copies this way', 's', 'start')
b += T(490, 462, 'Reverse transcriptase', 's', 'start') + thin(480, 450, 468, 438, GREY, 2)
put('term.45', b)

# ---------- 46 Virus ----------
def virus(x, y, r=46, inner=True, fill='#8fd0e0'):
    spikes = ''.join(thin(x + r * math.cos(a), y + r * math.sin(a), x + (r + 14) * math.cos(a), y + (r + 14) * math.sin(a), INK, 4)
                     + dot(x + (r + 16) * math.cos(a), y + (r + 16) * math.sin(a), 5, ORG) for a in (k * math.pi / 6 for k in range(12)))
    return spikes + circ(x, y, r, fill) + (squiggle(x, y, r * 1.1, PUR, 6, 8) if inner else '')
b = title('A virus is copied only inside a living cell')
b += rect(30, 440, 740, 120, '#d7f0d0', 40) + T(110, 548, 'Living cell')
for x, cap in ((200, ['1  Virus lands', 'on a cell']), (470, ['2  Genes go inside,', 'copies are made']), (690, ['3  New viruses', 'leave the cell'])):
    b += lines(x, 100, cap)
b += virus(200, 376) + lines(128, 280, ['Protein', 'coat'], 'end') + thin(134, 292, 170, 350, GREY, 2)
b += lines(272, 366, ['RNA or DNA', 'inside'], 'start') + thin(268, 368, 226, 376, GREY, 2)
b += virus(470, 330, 46, False, '#cfeaf1') + arrow(470, 402, 470, 436) + squiggle(470, 462, 60, PUR, 6, 8)
b += ''.join(squiggle(x, 515, 56, PUR, 6, 7) for x in (395, 470, 545))
b += virus(630, 370, 22) + virus(740, 370, 22) + virus(685, 290, 22) + arrow(630, 436, 630, 406) + arrow(740, 436, 740, 406)
put('term.46', b)

# ---------- 47 MicroRNA ----------
b = title('MicroRNA switches off a message')
b += T(400, 98, 'Without microRNA: the message is read') + T(175, 138, 'Message (RNA)') + rect(40, 150, 270, 40, MSG, 20)
b += arrow(325, 170, 400, 170) + el(480, 170, 70, 42, '#f9d9a8') + T(480, 177, 'Ribosome') + arrow(560, 170, 630, 170)
b += line([(660 + i * 42, 170) for i in range(3)], 5, 'stroke="#4a4560"') + ''.join(circ(660 + i * 42, 170, 17, c) for i, c in enumerate((ORG, GREEN, PINK))) + T(702, 222, 'Protein made')
b += thin(40, 262, 760, 262, GREY, 3) + T(400, 304, 'With microRNA: the message is switched off') + T(175, 344, 'Message (RNA)')
mr, mi = 'GCUGAAU', 'CGACUUA'
b += rect(45, 358, 265, 46, MSG, 23) + ''.join(bead(72 + i * 36.5, 381, c, 15) for i, c in enumerate(mr))
b += ''.join(thin(72 + i * 36.5, 398, 72 + i * 36.5, 438, GREY, 4) for i in range(7))
b += rect(45, 432, 265, 46, '#d3b6f0', 23) + ''.join(bead(72 + i * 36.5, 455, c, 15) for i, c in enumerate(mi))
b += lines(177, 515, ['microRNA pairs with', 'the message'])
b += arrow(325, 381, 400, 381) + f'<g opacity=".45">{el(480, 381, 70, 42, "#f9d9a8")}{T(480, 388, "Ribosome")}</g>' + cross(362, 381, 16)
b += f'<circle cx="700" cy="381" r="24" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="6 6"/>' + T(700, 440, 'No protein')
put('term.47', b)

# ---------- 48 Genome ----------
b = title('Genome: one complete set of DNA')
hs = [120 - i * 3.6 for i in range(22)] + [78]
for i, h in enumerate(hs): b += rect(400 + (i - 11) * 31 - 9, 300 - h, 18, h, TRNA, 9)
b += lines(175, 108, ['One chromosome', '(one long DNA)']) + thin(110, 134, 68, 176, GREY, 2)
b += bracket(48, 752, 330, INK) + T(400, 400, 'One whole set of DNA = one genome') + lines(400, 470, ['Human set: 23 chromosomes,', 'about 300 crore base pairs'], 'middle', 34)
put('term.48', b)

# ---------- 49 Epigenetic mark ----------
def dna_row(y, tags=()):
    bb = rect(80, y - 28, 410, 56, LIGHT, 28) + ''.join(bead(112 + i * 48, y, c, 20) for i, c in enumerate('GCCATGCA'))
    for i in tags: bb += thin(112 + i * 48, y + 22, 112 + i * 48, y + 52, INK, 4) + rect(112 + i * 48 - 14, y + 52, 28, 28, ORG, 6)
    return bb
b = title('An epigenetic mark is a tag on DNA')
b += T(60, 105, '1  No tag: the gene can be read', 's', 'start') + dna_row(165) + arrow(510, 165, 600, 165) + T(612, 173, 'Gene is read', 's', 'start')
b += T(60, 300, '2  A tag is added: same letters', 's', 'start') + dna_row(360, (1, 2, 6)) + arrow(510, 360, 600, 360) + cross(555, 360, 16) + lines(612, 352, ['Gene stays', 'switched off'], 'start')
b += T(256, 480, 'Chemical tags (marks)')
b += T(400, 555, 'The letters do not change, only tags are added')
put('term.49', b)

# ---------- 50 Methyl group ----------
CARB = '#b9bcc7'
b = title('A methyl group is a small tag')
b += ''.join(thin(400, 265, x, y, INK, 5) for x, y in ((330, 213), (400, 183), (470, 213)))
b += ''.join(circ(x, y, 20, '#fff') + T(x, y + 7, 'H') for x, y in ((330, 213), (400, 183), (470, 213)))
b += circ(400, 265, 34, CARB) + T(400, 272, 'C') + thin(400, 299, 400, 361, INK, 6)
b += f'<ellipse cx="400" cy="226" rx="102" ry="98" fill="none" stroke="{GREEN}" stroke-width="5" stroke-dasharray="10 8"/>'
b += rect(120, 440, 560, 30, DARK, 15) + ''.join(thin(x, 424, x, 442, DARK, 6) for x in (250, 400, 550))
b += bead(250, 395, 'G', 34) + bead(400, 395, 'C', 34) + bead(550, 395, 'A', 34)
b += lines(520, 205, ['Methyl group:', '1 carbon, 3 hydrogen'], 'start')
b += lines(292, 190, ['3 hydrogen', 'atoms'], 'end') + thin(298, 196, 308, 205, GREY, 2) + lines(292, 292, ['1 carbon', 'atom'], 'end') + thin(298, 285, 364, 270, GREY, 2)
b += lines(400, 512, ['It sits on the letter C', 'of a DNA strand (cytosine)'])
put('term.50', b)

# ---------- 51 Bija ----------
b = title('Bija: the Sanskrit word for seed')
b += '<text x="400" y="160" text-anchor="middle" style="font:700 84px \'FreeSans\',\'Noto Sans Devanagari\',sans-serif;fill:#1f2440">बीज</text>' + T(400, 205, 'bija')
b += dashed([(400, 250), (400, 470)], GREY, 3)
b += el(100, 340, 32, 22, BROWN, -20) + thin(82, 346, 118, 332, INK, 3) + T(100, 400, 'Plant seed') + arrow(160, 340, 235, 340)
b += el(320, 418, 56, 14, BROWN) + path('M320,415 Q324,360 318,312', 'none', 9, '#3f9a45') + el(288, 350, 32, 14, GREEN, -30) + el(352, 335, 32, 14, GREEN, 30) + el(318, 300, 13, 20, GREEN) + T(320, 466, 'New plant')
b += el(500, 345, 30, 38, '#fff3d6') + dot(490, 335, 4, BROWN) + dot(512, 352, 4, BROWN) + dot(498, 362, 4, BROWN) + lines(500, 410, ['Seed of a', 'being (an egg)']) + arrow(555, 345, 625, 345)
b += circ(710, 345, 40, YEL) + poly([(746, 342), (772, 350), (746, 358)], ORG) + dot(724, 332, 5) + thin(700, 385, 700, 400, ORG, 5) + thin(720, 385, 720, 400, ORG, 5) + T(712, 436, 'New being')
b += lines(400, 512, ['Charaka Samhita: bija also means', 'what a new being grows from'])
put('term.51', b)

# ---------- 52 Minimal cell ----------
def cellc(x, y, r, ring=True): return circ(x, y, r, '#e3f1d5') + (f'<circle cx="{x}" cy="{y}" r="{r * .5:.0f}" fill="none" stroke="{PUR}" stroke-width="7"/>' if ring else '')
b = title('Minimal cell: only 473 genes')
b += cellc(120, 185, 62) + arrow(205, 185, 262, 185) + circ(325, 185, 46, '#e3f1d5') + circ(375, 185, 46, '#e3f1d5') + arrow(445, 185, 500, 185)
b += cellc(565, 185, 44) + cellc(665, 185, 44)
b += lines(120, 282, ['Built by', 'people']) + T(350, 282, 'Grows and divides') + T(615, 282, 'Two cells')
b += T(400, 355, 'All 473 genes in the minimal cell') + path('M60,384 v-12 H740 v12', 'none', 4)
b += f'<clipPath id="bar"><rect x="60" y="395" width="680" height="50" rx="12"/></clipPath><g clip-path="url(#bar)"><rect x="60" y="395" width="466" height="50" fill="{GREEN}"/><rect x="526" y="395" width="214" height="50" fill="#d9d9de"/></g>'
b += rect(60, 395, 680, 50, 'none', 12) + T(633, 432, '?', 't') + thin(526, 395, 526, 445, INK, 4)
b += lines(293, 492, ['324 genes', 'have a known job']) + lines(633, 492, ['149 genes', 'no known job'])
put('term.52', b)

# ---------- 53 Mitochondrion ----------
b = title('The mitochondrion: where ATP is made')
b += el(180, 310, 140, 195, '#fdf6c8') + el(230, 395, 36, 18, '#f6b98a', 20) + el(100, 390, 32, 16, '#f6b98a', -30) + el(235, 285, 38, 20, '#f6b98a', -25) + T(180, 548, 'Cell')
b += dashed([(262, 262), (428, 215)], GREY, 3) + dashed([(262, 306), (428, 425)], GREY, 3)
b += el(590, 330, 165, 105, '#f6b98a') + el(590, 330, 140, 82, '#fbd9bd')
for x in (500, 560, 620): b += rect(x - 14, 248, 28, 70, '#f6b98a', 14)
for x in (530, 590, 650): b += rect(x - 14, 344, 28, 70, '#f6b98a', 14)
b += f'<ellipse cx="690" cy="330" rx="24" ry="20" fill="none" stroke="{PUR}" stroke-width="8"/>'
for x in (520, 590, 660): b += rect(x - 30, 140, 60, 34, YEL, 8) + T(x, 164, 'ATP') + arrow(x, 222, x, 184)
b += T(590, 112, 'ATP: energy, made here') + T(590, 478, 'Mitochondrion')
b += lines(640, 525, ['Its own small ring of DNA']) + thin(700, 505, 696, 352, GREY, 2)
put('term.53', b)

# ---------- 54 Particle ----------
b = title('A particle is a very small piece')
b += num(40, 150, 1) + el(130, 190, 72, 32, '#f6ecd0', -20) + T(130, 255, 'Grain of rice')
rnd = [(((k * 53) % 100) / 100, ((k * 37) % 100) / 100) for k in range(60)]
b += arrow(215, 190, 262, 190) + circ(350, 190, 86, '#fffdf5') + ''.join(dot(350 + (fx - .5) * 150, 190 + (fy - .5) * 150, 5, '#b9a06a') for fx, fy in rnd if (fx - .5) ** 2 + (fy - .5) ** 2 < .17)
b += lines(470, 180, ['Zoom in: crores of', 'tiny starch particles'], 'start')
b += num(40, 410, 2) + el(300, 445, 90, 58, PUR) + el(300, 505, 62, 30, TRNA)
b += ''.join(circ(x, y, 11, '#5cc0b0') for x, y in ((250, 425), (290, 405), (335, 420), (355, 455), (270, 470), (310, 495), (350, 508), (260, 510)))
b += lines(430, 410, ['A ribosome is a particle', 'made of two things:'], 'start')
b += circ(445, 472, 10, PUR) + T(466, 480, 'RNA part', 's', 'start') + circ(445, 510, 10, '#5cc0b0') + T(466, 518, 'Protein pieces', 's', 'start')
put('term.54', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

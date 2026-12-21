"""Code-drawn diagrams for Science units: DNA and RNA L4, reading genomes L4, orbits L4, weight and mass L4.
python3 app/build/drawings_py/l45_h31.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PURP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b6fc7'
BC = {'A': RED, 'T': YEL, 'G': GREEN, 'C': BLUE, 'U': ORG}
COMP = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
G1, G2, OR, WM = 'sci.genetics.dna-and-rna.L4', 'sci.genetics.reading-genomes.L4', 'sci.gravity.orbits.L4', 'sci.gravity.weight-and-mass.L4'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def x_mark(x, y, s=22): return thin(x - s, y - s, x + s, y + s, RED, 7) + thin(x - s, y + s, x + s, y - s, RED, 7)
def tick(x, y, s=1, col=GREEN): return f'<path d="M{x-18*s},{y} L{x-4*s},{y+16*s} L{x+22*s},{y-20*s}" fill="none" stroke="{col}" stroke-width="{8*s}" stroke-linecap="round" stroke-linejoin="round"/>'

# ---------- DNA bits ----------
def ladder(cx, y0, y1, amp=45, period=150, seq='ATGCGATCGTAC', step=22, strand=('#7b5ea7', '#7b5ea7')):
    b, n = '', 0
    y = y0 + 10
    while y < y1 - 5:
        s = seq[n % len(seq)]; n += 1
        d = amp * math.sin(2 * math.pi * (y - y0) / period)
        xa, xb = cx + d, cx - d
        xm = (xa + xb) / 2
        b += thin(xa, y, xm, y, BC[s], 9) + thin(xm, y, xb, y, BC[COMP[s]], 9)
        y += step
    for sg, col in ((1, strand[0]), (-1, strand[1])):
        pts = [(cx + sg * amp * math.sin(2 * math.pi * (yy - y0) / period), yy) for yy in range(int(y0), int(y1) + 1, 4)]
        b += wl(pts, INK, 11) + wl(pts, col, 6)
    return b
def tile(x, y, base, w=64, big=None, lab=True):
    big = base in 'AG' if big is None else big
    h = 54 if big else 34
    return rect(x - w / 2, y - h / 2, w, h, BC[base], 8) + (T(x, y + 9, base, 't') if lab else '')
def cell(cx, cy, rx=150, ry=120, f='#fbd3dd', nuc=True, nf='#cdb4e6', nr=48):
    return el(cx, cy, rx, ry, f) + (circ(cx, cy, nr, nf) if nuc else '')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def bead_chain(x0, y, n, step=34, r=14, cols=(RED, BLUE, GREEN, YEL, ORG, PURP), wave=0):
    b = wl([(x0 + i * step, y + wave * math.sin(i)) for i in range(n)], INK, 5)
    for i in range(n): b += circ(x0 + i * step, y + wave * math.sin(i), r, cols[i % len(cols)])
    return b
def strand(x0, y, n, step=44, seq='AUGGCUAC', back='#d9c3f0', w=20):
    b = rect(x0 - 22, y - w / 2, step * n, w, back, 10)
    for i in range(n):
        s = seq[i % len(seq)]
        b += rect(x0 + i * step - 17, y + w / 2 - 2, 34, 34, BC[s], 6) + T(x0 + i * step, y + w / 2 + 24, s, 's')
    return b
def sugar_chain(x0, y, n, step=60):
    b = thin(x0, y, x0 + step * (n - 1), y, INK, 5)
    for i in range(n): b += circ(x0 + i * step, y, 15, '#f4a6b8' if i % 2 == 0 else '#f6c744')
    return b

# 1 cells
put(G1, 'term.1', title('A cell and its nucleus') + cell(400, 320, 230, 190, '#fbd3dd', True, '#cdb4e6', 85) + circ(400, 320, 30, '#7b5ea7') + T(400, 560, 'nucleus in the middle', 's') + T(400, 110, 'cell', 's'))
put(G1, 'term.2', title('A water molecule') + circ(400, 300, 70, RED) + circ(290, 400, 42, '#fff') + circ(510, 400, 42, '#fff') + T(400, 312, 'O', 't') + T(290, 410, 'H', 't') + T(510, 410, 'H', 't') + T(400, 520, 'three atoms joined', 's'))
put(G1, 'term.4', title('DNA inside the nucleus') + cell(400, 310, 300, 230, '#fbd3dd', True, '#e6d9f5', 160) + ladder(400, 190, 430, 55, 160, 'ATGCCGTAGC', 24) + T(400, 575, 'a twisted ladder', 's'))
put(G1, 'term.5', title('One strand with blocks') + path('M60,300 C200,250 300,350 440,300 C580,250 650,330 740,290', 'none', 20, '#7b5ea7') + ''.join(rect(95 + i * 100 - 18 + (0), 330 + (-30 if i % 2 else -10) + (28 if i < 3 else 0) - 12, 36, 36, c, 6) for i, c in enumerate((RED, BLUE, GREEN, YEL, RED, GREEN)) if False) + ''.join(rect(90 + i * 105, [316, 304, 344, 332, 300, 330][i] + 26 * (0), 38, 38, c, 6) for i, c in enumerate((RED, BLUE, GREEN, YEL, RED, GREEN))) + T(400, 510, 'a backbone and coloured blocks', 's'))
put(G1, 'term.6', title('A rope ladder twisted') + ladder(400, 90, 520, 90, 220, 'GATCCGATTCAG', 26) + T(400, 575, 'rungs between two ropes', 's'))
put(G1, 'term.11', title('Four bases') + tile(160, 250, 'A', 120) + tile(330, 250, 'T', 120) + tile(500, 250, 'G', 120) + tile(670, 250, 'C', 120) + T(245, 380, 'A and G are bigger', 's') + T(585, 380, 'T and C are smaller', 's') + thin(120, 400, 370, 400, INK, 3) + thin(450, 400, 710, 400, INK, 3))
put(G1, 'term.12', title('A rung: two bases meet') + rect(130, 240, 270, 110, RED, 14) + rect(400, 250, 270, 90, YEL, 14) + T(265, 310, 'A', 't') + T(535, 310, 'T', 't') + thin(400, 270, 400, 320, INK, 4) + T(400, 450, 'two blocks joined in the middle', 's'))
put(G1, 'term.13', title('Matching strands') + ''.join(rect(90 + i * 80, 180, 56, 56, BC[s], 8) + T(118 + i * 80, 218, s, 't') + rect(90 + i * 80, 340, 56, 56, BC[COMP[s]], 8) + T(118 + i * 80, 378, COMP[s], 't') + thin(118 + i * 80, 240, 118 + i * 80, 336, INK, 3) for i, s in enumerate('ATGCGTA'[:7])) + rect(60, 150, 690, 20, '#7b5ea7', 8) + rect(60, 405, 690, 20, '#7b5ea7', 8) + T(400, 520, 'each block has its match', 's'))
put(G1, 'term.19', title('Beads on a string') + bead_chain(110, 300, 17, 36, 17, (RED, BLUE, GREEN, YEL, ORG, PURP, PINK), 12) + T(400, 450, 'different colours, one string', 's'))
put(G1, 'term.22', title('Two similar blocks') + tile(240, 300, 'U', 150, True) .replace('54', '54') + T(240, 400, 'U in RNA', 's') + tile(560, 300, 'T', 150, True) + T(560, 400, 'T in DNA', 's') + T(400, 310, '≈', 't'))
put(G1, 'term.26', title('A small clover molecule') + path('M400,470 L400,330', 'none', 12, '#7b5ea7') + el(300, 280, 70, 50, '#d9c3f0') + el(500, 280, 70, 50, '#d9c3f0') + el(400, 190, 55, 60, '#d9c3f0') + path('M370,330 L370,470 L430,470 L430,330', '#d9c3f0') + ''.join(circ(400 + dx, 505, 12, c) for dx, c in ((-24, BLUE), (0, RED), (24, GREEN))) + circ(400, 570, 22, ORG) + T(400, 120, 'carries one bead', 's'))
put(G1, 'term.32', title('One block does not match') + ladder(400, 100, 500, 55, 180, 'ATGCGATC', 28) + circ(400, 300, 38, 'none') .replace('fill="none"', 'fill="none" stroke="#e8593b" stroke-width="6"') + T(400, 570, 'a changed block in the ladder', 's'))
put(G1, 'term.33', title('Round and curved cells') + ''.join(el(210, 300, 100, 100, RED) + el(210, 300, 40, 40, '#c64a30')) + path('M520,200 C640,230 700,320 640,430 C620,360 580,300 520,200Z', RED) + path('M520,200 C600,300 580,380 640,430 C700,320 640,230 520,200Z', '#c64a30', None, None, '') + T(210, 450, 'round, soft', 's') + T(590, 500, 'curved sickle', 's'))
put(G1, 'term.37', title('A bacterium') + el(400, 300, 260, 130, '#9bd36b') + path('M300,300 C300,230 360,230 400,280 C440,330 500,340 500,290 C500,240 440,250 420,290 C390,350 320,360 300,300Z', 'none', 6, PURP) + T(400, 500, 'DNA in a loop, no nucleus', 's'))
put(G1, 'term.38', title('Parts inside a cell') + el(400, 310, 320, 220, '#fbd3dd') + ''.join(el(x, y, 55, 28, '#f28c28', r) + path(f'M{x-30},{y} q10,-14 20,0 q10,14 20,0', 'none', 3) for x, y, r in ((280, 250, -20), (500, 230, 25), (450, 400, 10), (260, 400, -30))) + circ(400, 320, 45, '#cdb4e6') + T(400, 565, 'bean-shaped parts do the work', 's'))
put(G1, 'term.10', title('Zooming in to a nanometre') + rect(60, 150, 680, 70, '#fff', 4) + ''.join(thin(60 + i * 68, 150, 60 + i * 68, 190 if i % 5 else 205, INK, 3) for i in range(11)) + T(60, 250, '1 mm', 's', 'start') + circ(400, 380, 30, '#cdb4e6') + path('M 240,230 L 300,330 M 560,230 L 500,330', 'none', 4) + el(400, 440, 15, 100, '#7b5ea7') .replace('ry="100"', 'ry="12"') + ''.join(circ(760 - 60, 430 + 0, 0, 'none') for _ in range(0)) + T(400, 540, 'smaller and smaller: nanometre', 's'))
put(G1, 'term.41', title('A tree of living beings') + path('M400,540 L400,330', 'none', 24, BROWN) + ''.join(path(f'M400,{y} Q{x1},{y-40} {x},{y2}', 'none', 14, BROWN) for y, x1, x, y2 in ((440, 300, 200, 330), (400, 500, 600, 300), (350, 380, 330, 220))) + ''.join(circ(x, y, 44, c) for x, y, c in ((200, 310, GREEN), (610, 290, ORG), (330, 200, PINK), (480, 190, SKY), (130, 420, YEL))) + T(400, 580, 'one root for all life', 's'))
put(G1, 'term.44', title('Crystals') + ground(440, '#d2b48c') + poly([(150, 440), (200, 330), (260, 330), (290, 440)], '#cfe8f5') + poly([(330, 440), (360, 300), (410, 270), (460, 300), (490, 440)], '#e6d9f5') + poly([(540, 440), (570, 360), (640, 350), (680, 440)], '#d6f0d0') + poly([(200, 330), (230, 290), (260, 330)], '#fff') + T(400, 520, 'each has its own shape', 's'))
# explanations
def two_bases_demo(x, y, a, b, ok=True):
    return tile(x - 50, y, a, 90) + tile(x + 50, y, b, 90)
put(G1, 'expl.2', title('One strand of DNA') + sugar_chain(90, 250, 11, 62) + ''.join(thin(90 + i * 62, 265, 90 + i * 62, 305, INK, 4) + tile(90 + i * 62, 330, s, 56) for i, s in enumerate('ATGCGTACGAT'[:11])) + T(400, 450, 'beads: sugar and phosphate', 's') + T(400, 500, 'tiles: the four bases A, T, G, C', 's'))
def jig(x, y, b, w=100):
    big = b in 'AG'
    h = 86 if big else 52
    return rect(x - w / 2, y - h / 2, w, h, BC[b], 10) + T(x, y + 9, b, 't')
put(G1, 'expl.3', title('Only these pairs fit') + jig(120, 190, 'A') + jig(230, 190, 'T') + T(175, 270, '2 links', 's') + jig(450, 190, 'G') + jig(560, 190, 'C') + T(505, 270, '3 links', 's') + thin(120 + 50, 190, 230 - 50, 190, INK, 3) + jig(250, 410, 'A') + jig(420, 410, 'C') + x_mark(335, 410) + T(335, 500, 'A and C do not fit', 's'))
put(G1, 'expl.4', title('The ladder unzips and copies') + path('M400,110 L400,200', 'none', 18, '#7b5ea7') + path('M400,200 L260,330', 'none', 14, '#7b5ea7') + path('M400,200 L540,330', 'none', 14, '#7b5ea7') + ''.join(thin(400, 120 + i * 17, 400 + (0), 120 + i * 17, BC['ATGC'[i % 4]], 8) for i in range(5)) + ''.join(tile(300 + k * 0, 0, 'A', 0, False, False) for k in range(0))
    + ''.join(rect(250 + i * 22 - 10, 330 + i * 0 - 10 - (0), 20, 20, c, 4) for i, c in enumerate((RED, BLUE)) if False)
    + ''.join(circ(318 + i * 24, 245 + i * 24 * 0.0 - 0 + 0, 0, 'none') for i in range(0))
    + ''.join(rect(320 - j * 20 - 8, 230 + j * 20 - 8, 16, 16, c, 3) for j, c in enumerate((GREEN, BLUE, RED))) + ''.join(rect(480 + j * 20 - 8, 230 + j * 20 - 8, 16, 16, c, 3) for j, c in enumerate((YEL, RED, GREEN)))
    + ladder(240, 340, 560, 22, 100, 'ATGCGATC', 20, ('#4b3a6b', '#cdb4e6')) + ladder(560, 340, 560, 22, 100, 'ATGCGATC', 20, ('#4b3a6b', '#cdb4e6'))
    + T(240, 585, 'old dark + new light', 's') + T(560, 585, 'old dark + new light', 's') + T(140, 160, 'new bases', 's', 'start').replace('x="140"', 'x="120"') + arrow(210, 170, 290, 225))

# ---------- more DNA, and reading genomes ----------
def die(x, y, n, s=1, f='#fff'):
    pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return sc(rect(-45, -45, 90, 90, f, 14) + ''.join(dot(px * 22, py * 22, 8) for px, py in pips), x, y, s)
def letters(x0, y, seq, step=56, hi=(), w=48):
    b = ''
    for i, s in enumerate(seq):
        b += rect(x0 + i * step - w / 2, y - 24, w, 48, BC[s], 8, 'stroke="#e8593b" style="stroke-width:7"' if i in hi else '') + T(x0 + i * step, y + 9, s, 't')
    return b
def spool(x, y, s=1): return sc(rect(-60, -70, 120, 30, '#c9a56b', 6) + rect(-60, 40, 120, 30, '#c9a56b', 6) + rect(-30, -40, 60, 80, '#e8d6a8', 4) + ''.join(thin(-30, -30 + k * 14, 30, -22 + k * 14, '#7b5ea7', 6) for k in range(5)), x, y, s)
def small_cell_ladder(x, y, s=1): return sc(cell(0, 0, 130, 105, '#fbd3dd', True, '#e6d9f5', 62) + ladder(0, -48, 48, 18, 60, 'ATGC', 12), x, y, s)

put(G2, 'term.0', title('DNA inside a cell') + small_cell_ladder(400, 300, 1.7) + T(400, 560, 'a twisted ladder in the nucleus', 's'))
put(G2, 'term.1', title('A cell') + el(400, 300, 250, 190, '#fbd3dd') + circ(400, 300, 62, '#7b5ea7') + T(400, 560, 'a small bag with a dark centre', 's'))
put(G2, 'term.2', title('A stretch of DNA') + path('M60,230 L740,230', 'none', 14, '#7b5ea7') + path('M60,400 L740,400', 'none', 14, '#7b5ea7') + ''.join(thin(110 + i * 90, 240, 110 + i * 90, 270, BC[s], 12) + thin(110 + i * 90, 270, 110 + i * 90, 390, INK, 2) + thin(110 + i * 90, 360, 110 + i * 90, 390, BC[COMP[s]], 12) + T(110 + i * 90, 205, s, 't') + T(110 + i * 90, 450, COMP[s], 't') for i, s in enumerate('GATTACAG'[:8])) + T(400, 540, 'four letters, four colours', 's'))
put(G2, 'term.4', title('A machine reads DNA') + rect(70, 200, 250, 200, STEEL, 16) + circ(120, 250, 14, RED) + circ(165, 250, 14, GREEN) + rect(110, 300, 170, 60, '#2a2f45', 8) + T(195, 340, 'READ', 's').replace('class="s"', 'class="s" fill="#fff"') + rect(320, 280, 430, 56, '#fff', 6) + ''.join(T(350 + i * 40, 320, s, 't') for i, s in enumerate('ATGCGATTCG'[:10])) + T(400, 520, 'a long strip of letters comes out', 's'))
put(G2, 'term.5', title('Spot the difference') + letters(110, 220, 'ACGTTGCA', 76, (), 60) + letters(110, 400, 'ACGTAGCA', 76, (4,), 60) + circ(414, 220, 0, 'none') + T(400, 540, 'one letter is different', 's') + T(60, 175, 'A', 's').replace('>A<', '><') )
put(G2, 'term.6', title('GATA: four blocks') + ''.join(rect(160 + i * 120, 240, 120, 110, BC[s], 4) + T(220 + i * 120, 312, s, 't') for i, s in enumerate('GATA')) + T(400, 450, 'a short repeating unit', 's'))
put(G2, 'term.7', title('8 blocks and 11 blocks') + ''.join(rect(60 + i * 62, 170, 58, 70, [RED, YEL, GREEN, BLUE][i % 4], 4) for i in range(8)) + T(400, 150, '8 repeats', 's') + ''.join(rect(60 + i * 62, 360, 58, 70, [RED, YEL, GREEN, BLUE][i % 4], 4) for i in range(11)) + T(400, 340, '11 repeats', 's'))
put(G2, 'term.13', title('A die with 3 on top') + die(400, 310, 3, 3.2) + T(400, 560, 'one roll, one number', 's'))
put(G2, 'term.14', title('Two dice') + ground(400, '#c9b17a') + die(280, 330, 4, 1.8) + die(520, 330, 2, 1.8) + curve_ if False else title('Two dice') + ground(400, '#c9b17a') + sc(die(0, 0, 4, 1.8), 270, 330, 1, -12) + sc(die(0, 0, 2, 1.8), 520, 335, 1, 14) + T(400, 520, 'each die has its own number', 's'))
put(G2, 'term.16', title('Copies double: 1, 2, 4, 8') + ''.join(rect(80, y, 60 * 2 ** i, 40, [RED, ORG, YEL, GREEN][i], 4) if False else ''.join(rect(80 + k * 70, y, 60, 40, [RED, ORG, YEL, GREEN][i], 4) for k in range(2 ** i)) + T(60, y + 30, str(2 ** i), 't', 'end') for i, y in enumerate((120, 220, 320, 420))) + T(400, 560, 'each copy makes two', 's'))
put(G2, 'term.18', title('A slab of jelly') + rect(130, 150, 540, 340, '#c9e6b0', 24) + ''.join(rect(160 + i * 105, 190, 70, 14, '#4b6b3a', 3) for i in range(5)) + ''.join(rect(160 + i * 105, y, 70, 14, '#4b6b3a', 3) for i, y in enumerate((240, 300, 280, 350, 330))) + ''.join(rect(160 + i * 105, y, 70, 14, '#4b6b3a', 3) for i, y in enumerate((380, 410, 450, 420, 440))) + T(400, 560, 'bands at different heights', 's'))
put(G2, 'term.22', title('A single hair on a leaf') + path('M150,420 C250,230 520,230 650,420 C520,470 280,470 150,420Z', GREEN) + thin(150, 420, 650, 420, '#3f7a2d', 4) + path('M300,390 C340,350 380,330 450,310', 'none', 5, '#6b4a3a') + T(400, 540, 'a hair holds a root of DNA', 's'))
put(G2, 'term.12', title('The two lists match') + rect(80, 150, 250, 330, '#fff', 12) + rect(470, 150, 250, 330, '#fff', 12) + ''.join(T(205, 210 + i * 60, p, 't') + T(595, 210 + i * 60, p, 't') for i, p in enumerate(('12, 14', '9, 11', '15, 15', '8, 10', '16, 18'))) + tick(400, 315, 1.8) + T(400, 560, 'same pairs on both', 's'))
put(G2, 'term.11', title('A row of boxes') + ''.join(rect(70 + i * 135, 230, 120, 140, '#fff', 10) + T(130 + i * 135, 318, p, 't') for i, p in enumerate(('12, 14', '9, 11', '15, 15', '8, 10', '16, 18')[:5])) + T(400, 460, 'each box: a pair of numbers', 's'))
put(G2, 'term.10', title('Thread wound on a spool') + spool(400, 300, 2) + T(400, 560, 'long thread, tightly packed', 's'))
put(G2, 'term.42', title('A closed door with a lock') + rect(250, 100, 300, 430, '#a9794a', 12) + rect(280, 130, 240, 170, '#8b5a2b', 6) + rect(280, 330, 240, 170, '#8b5a2b', 6) + circ(500, 330, 14, YEL) + rect(570, 300, 70, 70, YEL, 10) + path('M585,300 V275 a20,20 0 0 1 40,0 V300', 'none', 8) + dot(605, 332, 8) + T(400, 575, 'private: kept locked', 's'))
put(G2, 'term.44', title('A drop of water, zoomed in') + path('M250,230 C290,300 330,350 330,400 A80,80 0 0 1 170,400 C170,350 210,300 250,230Z', SKY) + path('M330,300 L520,200 M330,480 L520,540', 'none', 4) + circ(560, 370, 160, '#fff') + ''.join(circ(560 + dx, 370 + dy, 26, RED) + circ(560 + dx - 30, 370 + dy + 26, 14, '#fff') + circ(560 + dx + 30, 370 + dy + 26, 14, '#fff') for dx, dy in ((-60, -50), (60, -40), (0, 60))) + T(560, 575, 'small joined balls', 's'))
put(G2, 'term.9', title('A sperm cell beside an egg cell') + el(540, 300, 140, 140, '#fbd3dd') + circ(540, 300, 40, '#cdb4e6') + el(150, 300, 38, 28, '#cfe8f5') + path('M112,300 C70,260 30,340 -10,300', 'none', 5) .replace('M112,300 C70,260 30,340 -10,300', 'M112,300 C90,270 70,330 50,300') + T(150, 380, 'tiny, with a tail', 's') + T(540, 490, 'large egg', 's'))
put(G2, 'expl.0', title('DNA unrolls into a long ribbon') + ladder(110, 180, 420, 45, 120, 'ATGCGATC', 20) + path('M190,310 C260,290 300,330 360,300 L780,300', 'none', 20, '#d9c3f0') + ''.join(T(240 + i * 54, 310 + 8 + (0), s, 't') for i, s in enumerate('ATGCGATCC')) + T(400, 520, 'letters A, T, G, C run on and on', 's'))
put(G2, 'expl.1', title('Two long strips of letters') + ''.join(rect(40 + i * 28, 170, 26, 60, [RED, YEL, GREEN, BLUE][(i * 3 + 1) % 4], 3) + rect(40 + i * 28, 340, 26, 60, [RED, YEL, GREEN, BLUE][(i * 3 + 1) % 4] if i != 13 else PURP, 3) for i in range(26)) + circ(40 + 13 * 28 + 13, 370, 36, 'none').replace('fill="none"', 'fill="none" stroke="#e8593b" stroke-width="6"') + T(400, 290, 'one in a thousand differs', 's') + T(400, 500, 'almost the same, not quite', 's'))
put(G1, 'expl.10', title('Three letters, one bead') + strand(120, 160, 9, 70, 'AUGGCUUAC') + ''.join(path(f'M{98 + i * 210},230 v10 h{140} v-10', 'none', 4) for i in range(3)).replace('h140', 'h140') + ''.join(thin(168 + i * 210, 245, 168 + i * 210, 300, INK, 3) for i in range(3)) + ''.join(circ(168 + i * 210, 330, 30, c) for i, c in enumerate((BLUE, GREEN, ORG))) + wl([(168, 330), (378, 330), (588, 330)], INK, 5) + ''.join(circ(168 + i * 210, 330, 30, c) for i, c in enumerate((BLUE, GREEN, ORG))) + T(400, 450, 'each group of three picks one bead', 's') + T(400, 500, 'beads join into a chain', 's'))
put(G1, 'expl.16', title('One letter changes') + letters(150, 140, 'CCTGAGG', 80, ()) + letters(150, 250, 'CCTGTGG', 80, (4,)) + T(400, 330, 'one base swapped', 's') + sc(el(0, 0, 90, 90, RED) + el(0, 0, 36, 36, '#c64a30'), 230, 450, 0.8) + sc(path('M-20,-85 A85,85 0 0 1 -20,85 A52,85 0 0 0 -20,-85Z', RED), 570, 450, 1) + T(230, 565, 'round', 's') + T(570, 565, 'curved', 's'))

# ---------- gravity: orbits ----------
SPACE = '#1f2440'
def earth(x, y, r, spin=0):
    s = r / 100
    return sc(circ(0, 0, 100, '#4aa3df') + el(-30, -20, 38, 28, '#7ab648', -20) + el(35, 30, 30, 40, '#7ab648', 15) + el(30, -50, 22, 12, '#7ab648', 10), x, y, s)
def moon(x, y, r=30): return circ(x, y, r, '#d9d9df') + circ(x - r * .3, y - r * .2, r * .18, '#b5b5bf') + circ(x + r * .3, y + r * .3, r * .22, '#b5b5bf')
def sat(x, y, s=1, rot=0): return sc(rect(-14, -10, 28, 20, '#c9ced8', 3) + rect(-62, -7, 44, 14, BLUE, 2) + rect(18, -7, 44, 14, BLUE, 2), x, y, s, rot)
def station(x, y, s=1): return sc(rect(-70, -8, 140, 16, '#c9ced8', 3) + ''.join(rect(px, py, 26, 60, BLUE, 2) for px, py in ((-100, -75), (-100, 15), (74, -75), (74, 15))) + rect(-26, -24, 52, 48, '#f0f0f0', 6) + rect(-8, -18, 16, 36, '#c9ced8', 3), x, y, s)
def spaceT(s): return T(400, 52, s, 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"')
def sT(x, y, s, a='middle'): return T(x, y, s, 's', a).replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')

put(OR, 'term.3', title('1 kg pulls down with 9.8 N') + rect(300, 100, 200, 60, STEEL, 12) + thin(400, 160, 400, 190, INK, 6) + rect(330, 190, 140, 160, '#fff', 14) + circ(400, 270, 52, '#fff') + T(400, 258, '9.8', 't') + T(400, 288, 'N', 's') + path('M400,270 L430,248', 'none', 5, RED) + thin(400, 350, 400, 380, INK, 5) + path('M340,500 C335,420 465,420 460,500 C455,540 345,540 340,500Z', '#e8c27a') + T(400, 490, '1 kg', 't') + T(400, 575, 'a spring scale shows the pull', 's'))
put(OR, 'term.4', title('Gravity pulls toward the centre') + circ(400, 320, 150, '#c9743a') + circ(400, 320, 110, ORG) + circ(400, 320, 70, YEL) + circ(400, 320, 26, '#ffe58a') + ''.join(arrow(*(lambda p, q: (p[0], p[1], q[0], q[1]))(pol(400, 320, 245, a), pol(400, 320, 175, a))) for a in range(0, 360, 45)) + T(400, 575, 'arrows point inwards from all sides', 's'))
put(OR, 'term.6', title('Forwards and down together') + rect(40, 250, 330, 28, '#a9794a', 4) + rect(70, 278, 20, 280, '#a9794a', 4) + rect(320, 278, 20, 280, '#a9794a', 4) + ground(540) + path('M370,226 Q520,200 640,540', 'none', 4, INK, 'stroke-dasharray="9 8"') + circ(370, 236, 14, YEL) + arrow(400, 225, 490, 225) + arrow(560, 330, 570, 420) + T(520, 195, 'forwards', 's') + T(660, 400, 'down', 's') + circ(640, 528, 14, YEL))
put(OR, 'term.7', title('The Moon goes round the Earth') + earth(400, 320, 90) + ''.join('') + f'<ellipse cx="400" cy="320" rx="240" ry="200" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="9 8"/>' + moon(640, 320, 30) + T(400, 575, 'a closed curved path', 's'), SPACE)
put(OR, 'term.8', title('A satellite above the Earth') + circ(400, 780, 420, '#4aa3df') + el(300, 640, 70, 18, '#7ab648', -8) + el(560, 650, 90, 20, '#7ab648', 6) + sat(400, 220, 1.5) + T(400, 330, 'satellite', 's'), '#1f2440')
put(OR, 'term.9', title('The space station') + circ(400, 800, 420, '#4aa3df') + el(250, 680, 80, 16, '#7ab648', -6) + station(400, 250, 1.5) + T(400, 440, 'solar panels catch sunlight', 's'), '#1f2440')
put(OR, 'term.10', title('A thin blue band of air') + circ(400, 1000, 560, '#4aa3df') + f'<path d="M-40,445 A560,560 0 0 1 840,445 L840,432 A575,575 0 0 0 -40,432Z" fill="#7fd0f5"/>' + path('M-40,445 A560,560 0 0 1 840,445', 'none', 4) + stars(40) + T(400, 330, 'thin skin of air', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'), '#1f2440')
put(OR, 'term.15', title('A stretched oval, two dots') + f'<ellipse cx="400" cy="310" rx="300" ry="170" fill="#fff" class="o"/>' + circ(270, 310, 16, RED) + circ(530, 310, 16, BLUE) + T(270, 360, 'focus', 's') + T(530, 360, 'focus', 's') + T(400, 540, 'an ellipse has two focus points', 's'))
put(OR, 'term.16', title('Both circle a point') + earth(370, 300, 100) + circ(400, 300, 9, RED) + moon(630, 300, 30) + f'<circle cx="400" cy="300" r="34" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="6 6"/>' + f'<circle cx="400" cy="300" r="230" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8"/>' + T(400, 440, 'balance point', 's') + thin(400, 408, 400, 312, INK, 3) + T(400, 575, 'inside the Earth, near its edge', 's'))
put(OR, 'term.18', title('Light from Earth to the Moon') + earth(130, 320, 80) + moon(670, 320, 50) + thin(215, 320, 600, 320, '#ffe58a', 10) + T(400, 290, 'a thin beam of light', 's') + T(400, 575, 'it comes back in about 2.5 seconds', 's'), SPACE)
put(OR, 'term.22', title('Three balls pull on each other') + circ(250, 400, 60, RED) + circ(560, 380, 70, BLUE) + circ(420, 160, 50, YEL) + arrow(305, 380, 380, 380 - 0).replace('x2="380"', 'x2="480"') + arrow(500, 340, 450, 200) + arrow(300, 350, 380, 195) + arrow(480, 190, 600, 330) .replace('M', 'M') + T(400, 575, 'every ball pulls on the others', 's'))
def grid(cx, depth, spread=130, x0=80, x1=720, y0=250, y1=560, n=9):
    b = ''
    for i in range(n):
        y = y0 + (y1 - y0) * i / (n - 1)
        pts = [(x, y + depth * (0.4 + 0.6 * i / (n - 1)) * math.exp(-((x - cx) / spread) ** 2)) for x in range(x0, x1 + 1, 8)]
        b += wl(pts, '#7b8ab8', 3)
    for j in range(11):
        x = x0 + (x1 - x0) * j / 10
        pts = []
        for i in range(n * 4 + 1):
            yy = y0 + (y1 - y0) * i / (n * 4)
            pts.append((x, yy + depth * (0.4 + 0.6 * i / (n * 4)) * math.exp(-((x - cx) / spread) ** 2)))
        b += wl(pts, '#7b8ab8', 3)
    return b
put(OR, 'term.24', title('A heavy ball bends the grid') + grid(400, 90, 130, 80, 720, 100, 430) + circ(400, 330, 56, ORG) + circ(560, 270, 18, SKY) + path('M400,230 C500,190 600,260 540,300', 'none', 4, INK, 'stroke-dasharray="8 7"') + T(400, 585, 'a smaller ball circles in the dip', 's'))
put(OR, 'term.25', title('A big rock strikes the young Earth') + circ(480, 360, 170, '#e8593b') + circ(480, 360, 120, ORG) + circ(480, 360, 60, YEL) + ''.join(thin(480 + math.cos(a) * 180, 360 + math.sin(a) * 180, 480 + math.cos(a) * 215, 360 + math.sin(a) * 215, '#ffd84a', 6) for a in [k * math.pi / 8 for k in range(16)]) + circ(130, 160, 50, '#8b7a6a') + circ(110, 150, 12, '#6b5a4a') + path('M180,190 L300,260', 'none', 8, '#ffd84a', 'marker-end="url(#a)"') + stars(30), SPACE)
put(OR, 'term.27', title('A coral reef') + rect(0, 80, 800, 540, '#9fdcf0', 0) + ground(500, '#e8d6a8') + ''.join(path(f'M{x},500 L{x},{y} M{x},{y+40} L{x-30},{y-10} M{x},{y+70} L{x+32},{y+20}', 'none', 14, c) for x, y, c in ((120, 330, '#e8593b'), (260, 370, '#f28c28'), (520, 340, '#e86aa6'), (680, 380, '#9b6fc7'))) + ''.join(el(x, 490, 70, 40, c) + ''.join(circ(x - 40 + k * 20, 470 + (k % 2) * 14, 7, '#fff6e0') for k in range(5)) for x, c in ((400, '#f6c744'), (60, '#e86aa6'))) + ''.join(el(x, y, 22, 10, ORG) + path(f'M{x+20},{y} l16,-9 v18Z', ORG) for x, y in ((330, 200), (560, 220))), SKY)
put(OR, 'term.33', title('Three cannon shots') + rect(0, 460, 800, 150, '#c9b17a', 0) + poly([(60, 470), (230, 330), (310, 330), (410, 470)], '#8b8b98') + rect(220, 305, 80, 28, STEEL, 6) + circ(255, 335, 22, '#555') + path('M310,318 Q420,300 470,470', 'none', 4, RED) + path('M310,318 Q550,290 640,470', 'none', 4, ORG) + path('M310,318 Q700,280 790,480', 'none', 4, PURP) + T(460, 520, '1', 's') + T(620, 520, '2', 's') + T(745, 520, '3', 's') + T(400, 575, 'faster shots land farther away', 's'), SKY)
put(OR, 'term.35', title('A comet and its tail') + circ(220, 300, 70, YEL) + ''.join(thin(220 + math.cos(a) * 82, 300 + math.sin(a) * 82, 220 + math.cos(a) * 105, 300 + math.sin(a) * 105, '#ffd84a', 5) for a in [k * math.pi / 6 for k in range(12)]) + path('M160,520 C400,560 700,420 640,250', 'none', 3, '#fff6e0', 'stroke-dasharray="8 7"') + circ(640, 250, 16, '#fff6e0') + path('M640,250 C700,240 740,225 790,215 M640,262 C700,270 740,265 790,255', 'none', 10, '#9fdcf0') + stars(25), SPACE)
put(OR, 'term.37', title('A moong seed with a root') + ground(470, '#a9794a') + el(400, 440, 60, 36, '#7ab648', 0) + thin(340, 440, 460, 440, '#4a7a2c', 3) + path('M440,470 C450,520 430,550 470,570', 'none', 8, '#fff') + T(400, 330, 'seed', 's') + T(590, 540, 'white root grows down', 's'))
put(OR, 'expl.1', title('Both coins fall at the same rate') + rect(60, 210, 200, 24, '#a9794a', 4) + rect(80, 234, 20, 320, '#a9794a', 4) + ground(540) + ''.join(thin(60, y, 760, y, '#b0b0b8', 2) for y in (300, 380, 460)) + circ(300, 205, 14, YEL) + circ(300, 205, 0, YEL) + circ(262, 222, 0, YEL) + ''.join(circ(*p, 14, YEL) for p in ((262, 222),)) + ''.join(circ(x, y, 14, c) for x, y, c in ((262, 300, YEL), (262, 380, YEL), (262, 460, YEL), (330, 300, ORG), (430, 380, ORG), (560, 460, ORG))) + path('M262,222 L262,520', 'none', 3, INK, 'stroke-dasharray="8 7"') + path('M262,222 Q400,222 600,520', 'none', 3, INK, 'stroke-dasharray="8 7"') + T(660, 300, 'same height', 's') + T(400, 580, 'sideways motion does not change falling', 's'))
put(OR, 'expl.2', title('Faster and faster, farther and farther') + circ(400, 390, 140, '#4aa3df') + el(340, 340, 45, 20, '#7ab648', -10) + poly([(372, 258), (400, 214), (428, 258)], '#8b8b98') + f'<circle cx="400" cy="390" r="176" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8"/>' + ''.join(path(f'M400,214 Q{400 + (ex - 400) * .8:.0f},214 {ex:.0f},{ey:.0f}', 'none', 4, c) for (ex, ey), c in zip((pol(400, 390, 140, a) for a in (30, 60, 95, 140)), (RED, ORG, GREEN, PURP))) + ''.join(T(*p, str(i + 1), 's') for i, p in enumerate(((445, 195), (500, 255), (570, 335), (560, 480)))) + T(160, 210, '5: all the way round', 's', 'start') + T(400, 590, 'each shot is faster than the last', 's'))
put(OR, 'expl.3', title('The air is a thin skin') + circ(400, 1030, 640, '#7fd0f5') + circ(400, 1030, 615, '#4aa3df') + path('M-120,420 A640,640 0 0 1 920,420', 'none', 4) + station(400, 300, 0.9) + T(600, 380, 'air', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(400, 570, 'the station is close above it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'), '#1f2440')
put(OR, 'expl.8', title('The Moon dips below a straight line') + circ(220, 420, 70, '#4aa3df') + moon(620, 230, 30) + dashed([(250, 230), (780, 230)], INK, 3) + path('M250,245 Q440,235 780,300', 'none', 5, RED) + circ(740, 276, 0, RED) + T(620, 180, 'Moon', 's') + T(400, 150, 'straight line, no gravity', 's') + T(500, 330, 'real path, curving down', 's'), '#fff6e0')
put(OR, 'expl.9', title('Same pull, different distance') + ground(500, '#9cd07a') + rect(160, 310, 24, 190, '#a9794a', 4) + circ(172, 270, 70, '#4a9a3a') + circ(250, 330, 14, RED) + arrow(250, 350, 250, 470) + T(330, 410, '4.9 metres', 's') + circ(600, 150, 34, '#d9d9df') + T(600, 230, '1.4 millimetres', 's') + T(430, 205, '÷ 3,600', 't') + T(400, 575, 'in one second, each falls this far', 's'))
put(OR, 'expl.10', title('Fast when near, slow when far') + f'<ellipse cx="400" cy="310" rx="320" ry="190" fill="none" stroke="{INK}" stroke-width="4"/>' + earth(290, 310, 62) + moon(100, 310, 34) + moon(718, 310, 18) + arrow(100, 270, 100, 190) + arrow(718, 292, 718, 260) + T(400, 530, 'big and fast near, small and slow far', 's') + T(110, 380, 'near: fast', 's') + T(700, 360, 'far: slow', 's'))
put(OR, 'expl.12', title('A balance point inside the Earth') + circ(220, 300, 130, '#4aa3df') + el(190, 260, 45, 28, '#7ab648', -20) + moon(640, 300, 36) + thin(220, 300, 640, 300, INK, 3) + f'<circle cx="315" cy="300" r="95" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="7 6"/>' + thin(300, 285, 330, 315, RED, 7) + thin(300, 315, 330, 285, RED, 7) + circ(220, 300, 6, INK) + T(315, 440, 'cross: balance point', 's') + T(220, 480, "Earth's centre circles it", 's').replace('220', '260') + T(400, 560, 'drawn bigger than real', 's'))
put(OR, 'expl.13', title('A laser to a mirror on the Moon') + rect(40, 300, 140, 120, '#c9ced8', 10) + poly([(70, 300), (110, 250), (150, 300)], STEEL) + thin(110, 250, 110, 200, INK, 4) + T(110, 450, 'observatory', 's') + path('M120,290 L640,290', 'none', 8, '#e8593b') + circ(700, 300, 70, '#d9d9df') + rect(676, 280, 24, 28, '#fff', 3) + T(700, 410, 'mirror', 's') + rect(250, 480, 300, 40, '#fff', 4) + ''.join(thin(250 + i * 30, 480, 250 + i * 30, 500 if i % 2 else 510, INK, 3) for i in range(11)) + T(400, 560, 'it moves 3.8 cm farther each year', 's'), SPACE if False else CREAM)
put(OR, 'expl.14', title('Higher orbit, longer trip') + circ(400, 330, 40, '#4aa3df') + ''.join(f'<circle cx="400" cy="330" r="{r}" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 7"/>' + circ(400 + r, 330, 11, c) for r, c in ((70, RED), (150, ORG), (230, GREEN))) + T(400, 330 - 70 - 8, '93 minutes', 's') + T(400, 330 - 150 - 8, '24 hours', 's') + T(400, 330 - 230 - 8, '27 days', 's') + T(400, 590, 'not to scale', 's'))
put(OR, 'expl.15', title('The station sinks a little, then is lifted') + circ(400, 900, 560, '#4aa3df') + path('M60,330 C200,300 330,300 440,290 C520,300 640,230 740,200', 'none', 5, '#fff6e0', 'stroke-dasharray="9 8"') + station(380, 300, .8) + sat(640, 230, 0.4) + arrow(600, 280, 600, 230).replace('x1="600"', 'x1="680"') if False else title('The station sinks a little, then is lifted') + circ(400, 900, 560, '#4aa3df') + dashed([(60, 190), (200, 210), (360, 240), (520, 280), (740, 330)], '#fff6e0', 4) + station(380, 230, .8) + sc(rect(-18, -8, 36, 16, '#fff', 4) + path('M18,0 L34,0', 'none', 6, ORG), 475, 230, 1) + path('M740,330 L700,260', 'none', 6, '#ffe58a', 'marker-end="url(#a)"') + T(560, 150, 'air drags it down', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(560, 400, 'a cargo craft fires to lift it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') , '#1f2440')
put(OR, 'expl.16', title('A spot on the Sun-Earth line') + circ(100, 300, 70, '#ffd84a') + earth(520, 300, 40) + moon(580, 300, 10) + f'<circle cx="520" cy="300" r="60" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="5 5"/>' + circ(400, 300, 10, RED) + sc(rect(-8, -6, 16, 12, '#c9ced8', 2) + rect(-24, -3, 14, 6, BLUE, 1) + rect(10, -3, 14, 6, BLUE, 1), 400, 300, 1) + dashed([(170, 300), (480, 300)], INK, 3) + T(100, 400, 'Sun', 's') + T(520, 380, 'Earth', 's') + T(400, 250, 'spacecraft', 's') + T(400, 560, 'Moon orbit is small here', 's'))
def lissa(cx, cy, rx, ry, a, b, ph, n=300): return [(cx + rx * math.sin(a * t / 40 + ph), cy + ry * math.sin(b * t / 40)) for t in range(n)]
put(OR, 'expl.17', title('Three bodies tangle, two stay tidy') + wl(lissa(200, 300, 120, 160, 3, 5, 0.5), RED, 4) + wl(lissa(200, 300, 130, 150, 5, 4, 1.2), BLUE, 4) + wl(lissa(200, 300, 110, 170, 4, 7, 2.1), GREEN, 4) + f'<ellipse cx="600" cy="300" rx="150" ry="100" fill="none" stroke="{INK}" stroke-width="5"/>' + circ(560, 300, 24, ORG) + circ(740, 300, 12, BLUE) + T(200, 520, 'three: no tidy path', 's') + T(600, 520, 'two: one ellipse', 's'))
put(OR, 'expl.18', title('Space curved by the Earth') + ''.join(f'<circle cx="400" cy="320" r="{r}" fill="none" stroke="#7b8ab8" stroke-width="3"/>' for r in (100, 150, 200, 250)) + ''.join(thin(*pol(400, 320, 60, a), *pol(400, 320, 250, a), '#7b8ab8', 3) for a in range(0, 360, 30)) + circ(400, 320, 60, '#4aa3df') + moon(400 + 150 * math.sin(1), 320 - 150 * math.cos(1), 22) + T(400, 585, 'the Moon rolls along a curved line', 's'))
put(OR, 'expl.19', title('A body strikes the young Earth') + circ(300, 330, 150, '#e8593b') + circ(300, 330, 100, ORG) + circ(300, 330, 50, YEL) + circ(660, 150, 44, '#8b7a6a') + path('M620,170 L470,250', 'none', 8, '#ffd84a', 'marker-end="url(#a)"') + ''.join(circ(*p, r, '#ff9b3a') for p, r in (((470, 220), 12), ((540, 190), 9), ((560, 290), 14), ((620, 330), 10), ((600, 410), 12))) + path('M430,200 C560,150 700,250 690,420', 'none', 4, '#fff6e0', 'stroke-dasharray="7 7"') + stars(30), SPACE)
put(OR, 'expl.20', title('A reef at night under the Moon') + moon(620, 120, 44) + ground(500, '#6a5a4a') + ''.join(path(f'M{x},500 L{x},{y} M{x},{y+40} L{x-30},{y-10} M{x},{y+70} L{x+32},{y+20}', 'none', 14, c) for x, y, c in ((120, 340, '#a04a3a'), (260, 380, '#b06a2a'), (520, 350, '#a04a76'), (680, 390, '#6a4a97'))) + ''.join(circ(x, y, r, '#f4a6b8') for x, y, r in ((160, 290, 6), (190, 250, 8), (175, 210, 7), (340, 300, 7), (360, 250, 8), (590, 290, 7), (610, 230, 8), (560, 190, 6), (440, 330, 7), (460, 270, 7))), '#2a3f6a')

# ---------- weight and mass ----------
def mango(s=1): return sc(el(0, -30, 36, 30, '#f6a623', -15) + path('M-4,-58 q14,-16 26,-6 q-12,14 -26,6Z', GREEN) + el(-10, -40, 8, 5, '#fbd87a', -30), 0, 0, s)
def kgw(label='1 kg', s=1): return sc(poly([(-34, 0), (34, 0), (26, -42), (-26, -42)], '#5a5a66') + rect(-10, -58, 20, 18, '#5a5a66', 6) + T(0, -14, label, 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#5a5a66"'), 0, 0, s)
def bottle(fill=0.0, s=1, label=None):
    b = rect(-26, -110, 52, 100, '#e6f4fa', 12) + rect(-12, -134, 24, 28, '#e6f4fa', 4)
    if fill: b += f'<rect x="-22" y="{-14 - 92 * fill:.0f}" width="44" height="{92 * fill:.0f}" rx="8" fill="#7cc4ee"/>'
    return sc(b, 0, 0, s)
def balance(cx, by, tilt=0, L='', R='', drop=110, ptr=True):
    cy = by - 200
    t = math.radians(tilt); ex, ey = 150 * math.cos(t), 150 * math.sin(t)
    lx, ly, rx_, ry = cx - ex, cy + ey, cx + ex, cy - ey
    b = rect(cx - 80, by - 14, 160, 14, '#b8862f', 4) + rect(cx - 9, cy, 18, 186, '#d4a84a', 3)
    b += poly([(cx - 10, cy - 8), (cx + 10, cy - 8), (cx, cy - 36)], RED) if ptr else ''
    b += path(f'M{lx:.0f},{ly:.0f} L{rx_:.0f},{ry:.0f}', 'none', 12, '#d4a84a') + circ(cx, cy, 11, '#b8862f')
    for (x, y), cont in (((lx, ly), L), ((rx_, ry), R)):
        py = y + drop
        b += thin(x, y, x - 55, py, INK, 3) + thin(x, y, x + 55, py, INK, 3) + path(f'M{x-62:.0f},{py:.0f} L{x+62:.0f},{py:.0f} Q{x:.0f},{py+34:.0f} {x-62:.0f},{py:.0f}Z', '#d4a84a')
        b += sc(cont, x, py - 4)
    return b
def moon_sky(x, y, r=40): return circ(x, y, r, '#f4f0d8') + circ(x - 10, y - 8, 7, '#e0dcc0') + circ(x + 12, y + 12, 9, '#e0dcc0')
put(WM, 'intro', title('Mango against a weight') + balance(400, 560, 0, mango(1.1), kgw('300 g', .8)) + moon_sky(110, 130, 44) + stars(0), '#dcd9f5')
put(WM, 'term.0', title('A two-pan balance') + balance(400, 560, 0, mango(1.1), kgw('weight', .8)) + T(400, 590, 'level pointer: same mass', 's'))
def hang_scale(x, y, reading, contents, label=None, big=1):
    return sc(rect(-18, 0, 36, 24, STEEL, 6) + thin(0, -40, 0, 0, INK, 4) + rect(-52, 24, 104, 150, '#fff', 14) + circ(0, 85, 38, '#fff') + path('M0,85 L18,64', 'none', 5, RED) + T(0, 140, reading, 's') + thin(0, 174, 0, 205, INK, 4) + sc(contents, 0, 270), x, y, big)
tomatoes = ''.join(circ(dx, dy, 22, RED) for dx, dy in ((-24, -22), (24, -22), (0, -52))) + path('M-45,-6 Q0,34 45,-6', '#e8c27a', 4)
put(WM, 'term.1', title('A spring scale weighs tomatoes') + hang_scale(400, 130, '', tomatoes) + T(400, 575, 'the pointer moves along the dial', 's'))
put(WM, 'term.2', title('1 kg of water fills 1 litre') + kgw('1 kg', 2.2).replace('<g transform="translate(0 0) rotate(0) scale(2.2)">', '<g transform="translate(190 420) scale(2.2)">') + sc(bottle(0.9, 1.5), 560, 420) + T(375, 340, '=', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(560, 480, '1 litre of water', 's') + T(190, 480, '1 kilogram', 's') if False else title('1 kg of water fills 1 litre') + sc(kgw('1 kg', 1), 190, 430, 2.2) + sc(bottle(0.9, 1), 560, 450, 2) + T(375, 320, '=', 't').replace('class="t"', 'class="t" style="font-size:70px"') + T(190, 500, '1 kilogram', 's') + T(560, 500, '1 litre of water', 's'))
def ruler(x, y, w, marks, labels=None):
    b = rect(x, y, w, 36, '#fff', 3)
    for i in range(marks + 1): b += thin(x + i * w / marks, y, x + i * w / marks, y + (22 if i % 5 == 0 else 12), INK, 2)
    return b
def band(x, y, length, w=18): return path(f'M{x},{y} L{x},{y+length}', 'none', w, '#d94a6a') .replace('class="o"', 'class="o"')
put(WM, 'term.3', title('A rubber band gauge') + rect(300, 100, 110, 22, '#a9794a', 4) + path('M355,122 L355,300', 'none', 14, '#d94a6a') + circ(355, 320, 22, '#5a5a66') + rect(430, 140, 40, 400, '#fff', 3) + ''.join(thin(430, 180 + i * 110, 470 if True else 460, 180 + i * 110, INK, 3) + T(520 + 40, 188 + i * 110, f'{(i+1)*100} g', 's', 'start') for i in range(3)) + T(200, 575, 'more weight, longer band', 's').replace('200', '300'))
put(WM, 'term.4', title('At rest, and stretched') + rect(110, 100, 120, 20, '#a9794a', 4) + rect(480, 100, 120, 20, '#a9794a', 4) + path('M170,120 L170,230', 'none', 14, '#d94a6a') + path('M540,120 L540,380', 'none', 14, '#d94a6a') + circ(540, 400, 24, '#5a5a66') + circ(170, 250, 20, '#d0d0d8', ) + thin(300, 120, 300, 380, INK, 2) + thin(285, 230, 315, 230, INK, 4) + thin(285, 380, 315, 380, INK, 4) + arrow(300, 240, 300, 372) + T(170, 330, 'at rest', 's') + T(540, 480, 'stretched', 's') + T(360, 310, 'extra length', 's', 'start') .replace('360', '325'))
def spring(x, y0, y1, coils=9, w=22):
    pts = [(x, y0)]
    for i in range(coils * 2 + 1): pts.append((x + (w if i % 2 else -w), y0 + 12 + (y1 - y0 - 24) * i / (coils * 2)))
    pts.append((x, y1)); return wl(pts, INK, 8) + wl(pts, '#c9ced8', 4)
put(WM, 'term.5', title('Each weight stretches by the same step') + ''.join(rect(cx - 55, 90, 110, 18, '#a9794a', 4) + spring(cx, 108, 108 + 90 + n * 50) + ''.join(sc(kgw('', .5), cx, 108 + 90 + n * 50 + 38 + k * 28 * 0, 1) if False else '' for k in range(0)) + ''.join(rect(cx - 24, 108 + 90 + n * 50 + 4 + k * 26, 48, 22, '#5a5a66', 4) for k in range(n)) for cx, n in ((130, 1), (330, 2), (530, 3))) + T(130, 560, '1 weight', 's') + T(330, 560, '2 weights', 's') + T(530, 560, '3 weights', 's'))
put(WM, 'term.7', title('The pull on 1 kg, in newtons') + ''.join(rect(60, 120 + i * 120, 680, 96, '#fff', 12) + [earth, lambda x, y, r: moon(x, y, r * .5), lambda x, y, r: circ(x, y, r * .6, '#d9743a')][i](130, 168 + i * 120, 40 if i != 1 else 40 if False else 40) + T(250, 180 + i * 120, ['Earth', 'Moon', 'Mars'][i], 't', 'start') + T(700, 180 + i * 120, ['9.8 N', '1.6 N', '3.7 N'][i], 't', 'end') for i in range(3)))
put(WM, 'term.9', title('A hanging stone shows straight down') + rect(520, 100, 220, 450, '#c9743a', 0) + ''.join(thin(520, y, 740, y, '#8b4a28', 3) for y in range(150, 550, 50)) + ''.join(thin(x, y, x, y + 50, '#8b4a28', 3) for y, off in ((100, 0), (200, 55), (300, 0), (400, 55), (500, 0)) for x in range(int(520 + 55 + off - 55 * (1 if off else 0)), 740, 110) if False) + rect(300, 90, 100, 18, '#a9794a', 4) + thin(350, 108, 350, 400, INK, 4) + el(350, 420, 34, 28, '#8b8b98') + ground(550) + T(250, 300, 'thread', 's') + T(350, 490, 'stone', 's'))
put(WM, 'term.10', title('Low and wide, or tall and narrow') + ground(480) + rect(90, 360, 240, 120, '#c9743a', 16) + circ(210, 360, 0, 'none') + tick(210, 300, 2.2) + sc(rect(-50, -250, 100, 250, '#7cc4ee', 14) + rect(-22, -290, 44, 44, '#7cc4ee', 6), 560, 480, 1, 9) + T(210, 530, 'wide, low: steady', 's') + T(560, 560, 'tall, narrow: tips', 's'))
def car_body(): return rect(-90, -50, 180, 40, '#d94a4a', 12) + path('M-50,-50 L-30,-90 L30,-90 L55,-50Z', '#d94a4a') + circ(-50, -8, 22, '#2a2f45') + circ(50, -8, 22, '#2a2f45') + path('M-24,-52 L-18,-82 L0,-82 L0,-52Z', SKY, 3) + path('M8,-52 L8,-82 L26,-82 L42,-52Z', SKY, 3)
put(WM, 'term.18', title('A car on a weighbridge') + rect(80, 400, 640, 36, STEEL, 6) + rect(40, 420, 60, 140, '#c9b17a', 2) .replace('rx="2"', 'rx="2"') + sc(car_body(), 400, 396, 1.5) + rect(530, 130, 210, 110, '#2a2f45', 12) + T(635, 200, '1 tonne', 't').replace('class="t"', 'class="t" style="fill:#7fff9a;stroke:#2a2f45"') + T(400, 570, 'a car is about 1,000 kg', 's'))
put(WM, 'term.16', title('Inside the Earth') + circ(400, 320, 230, '#c9743a') + circ(400, 320, 190, '#f28c28') + circ(400, 320, 125, '#f6c744') + circ(400, 320, 55, '#ffe58a') + T(400, 105, 'crust', 's') + T(400, 150, 'mantle', 's') + T(400, 215, 'liquid outer core', 's') + T(400, 330, 'solid inner core', 's').replace('330', '328'))
put(WM, 'term.17', title('Earth and Moon balance') + circ(250, 300, 140, '#4aa3df') + el(210, 250, 55, 35, '#7ab648', -20) + moon(660, 300, 38) + thin(250, 300, 660, 300, INK, 3) + circ(330, 300, 9, RED) + T(330, 360, 'balance dot', 's') + T(400, 560, 'the dot is inside the Earth', 's') + sc('', 0, 0))
# explanations
put(WM, 'expl.0', title('Level on Earth, level on the Moon') + balance(200, 420, 0, mango(.8), kgw('300 g', .6), 70) .replace('', '') + balance(600, 420, 0, mango(.8), kgw('300 g', .6), 70) + earth(200, 520, 40) + moon(600, 520, 28) + T(200, 585, 'Earth', 's') + T(600, 585, 'Moon', 's'))
def bus(): return rect(-110, -100, 220, 80, '#f6c744', 14) + ''.join(rect(-95 + i * 46, -88, 36, 30, SKY, 4) for i in range(4)) + circ(-65, -14, 24, '#2a2f45') + circ(65, -14, 24, '#2a2f45')
put(WM, 'term.11', title('The line falls outside the wheels') + ground(500) + sc(bus(), 380, 500, 1.3, -22).replace('translate(380 500)', 'translate(380 500)') + dashed([(300, 280), (300, 520)], RED, 4) + circ(300, 280, 9, RED) + T(300, 575, 'down from the centre of gravity', 's') + T(560, 230, 'it tips over', 's'))
put(WM, 'term.13', title('Small iron, big cotton') + balance(400, 560, 5, circ(0, -26, 26, '#5a5a66'), circ(0, -70, 70, '#fffdf5') + circ(-20, -90, 40, '#fffdf5'), 110, False) .replace('scale(1)', 'scale(1)') + T(220, 585, 'iron', 's') + T(580, 585, 'cotton', 's') if False else title('Small iron, big cotton') + balance(400, 560, 6, circ(0, -26, 26, '#5a5a66'), circ(0, -48, 48, '#fffdf5') + circ(-30, -70, 30, '#fffdf5') + circ(30, -70, 30, '#fffdf5'), 110, False) + T(400, 590, 'the small iron ball is heavier', 's'))
put(WM, 'term.14', title('Same number before and after') + ''.join(rect(cx - 110, 400, 220, 40, '#c9ced8', 8) + rect(cx - 70, 440, 140, 90, '#2a2f45', 6) + T(cx, 495, '500 g', 't').replace('class="t"', 'class="t" style="fill:#7fff9a;stroke:#2a2f45"') + rect(cx - 70, 290, 140, 110, '#e6f4fa', 20) for cx in (210, 590)) + ''.join(rect(x, y, 30, 30, '#cfe8f5', 4) for x, y in ((170, 350), (210, 340), (240, 360))) + el(590, 375, 60, 20, '#9fdcf0') + T(210, 250, 'ice', 's') + T(590, 250, 'water, same bag', 's') + T(400, 345, '->', 't') + T(400, 580, 'melting does not change the mass', 's'))
put(WM, 'expl.1', title('The same mango, two pulls') + hang_scale(200, 110, '', mango(1.0), None, .9).replace('<text', '<text') + hang_scale(600, 110, '', mango(1.0), None, .9) + T(200, 125 + 0, '', 's') + T(200, 540, 'Earth: about 3 N', 't') + T(600, 540, 'Moon: about 0.5 N', 't') + earth(110, 480, 30) + moon(690, 480, 22) + T(400, 585, 'the mass is the same', 's'))
put(WM, 'expl.2', title('Spring: straight line. Rubber band: bends.') + thin(110, 520, 110, 110, INK, 4) + thin(110, 520, 720, 520, INK, 4) + T(420, 570, 'stretch', 's') + T(120, 100, 'load', 's', 'start') + thin(110, 520, 650, 150, BLUE, 7) + wl([(110, 520), (250, 440), (360, 360), (450, 280), (520, 190), (560, 120)], RED, 7) + T(600, 215, 'spring', 's', 'start') + T(560, 100, 'rubber band', 's', 'start'))
put(WM, 'expl.3', title('The pull on 1 kg, world by world') + ''.join(rect(40 + (i % 2) * 380, 90 + (i // 2) * 150, 340, 130, '#fff', 12) + T(60 + (i % 2) * 380, 140 + (i // 2) * 150, n, 't', 'start') + T(60 + (i % 2) * 380, 190 + (i // 2) * 150, v + ' N', 't', 'start') + g(path('M-30,-8 Q0,-40 30,-8Z', '#e8c27a'), 340 + (i % 2) * 380, 190 + (i // 2) * 150) for i, (n, v) in enumerate((('Moon', '1.6'), ('Mars', '3.7'), ('Venus', '8.9'), ('Earth', '9.8'), ('Saturn', '10.4'), ('Jupiter', '24.8')))) if False else title('The pull on 1 kg, world by world') + ''.join(rect(40 + (i % 2) * 380, 90 + (i // 2) * 150, 340, 130, '#fff', 12) + T(60 + (i % 2) * 380, 140 + (i // 2) * 150, n, 't', 'start') + T(60 + (i % 2) * 380, 190 + (i // 2) * 150, v + ' N', 't', 'start') + circ(300 + (i % 2) * 380, 155 + (i // 2) * 150, 32, c) for i, (n, v, c) in enumerate((('Moon', '1.6', '#d9d9df'), ('Mars', '3.7', '#d9743a'), ('Venus', '8.9', '#f0d58a'), ('Earth', '9.8', '#4aa3df'), ('Saturn', '10.4', '#e8c27a'), ('Jupiter', '24.8', '#d9a066')))))
put(WM, 'expl.5', title('Plumb lines cross at the balance point') + ''.join(
    sc(cl + f'<line x1="0" y1="-120" x2="0" y2="120" stroke="{INK}" stroke-width="2"/>' if False else cl, x, 340) for cl, x in ()) +
    sc(circ(0, 0, 90, '#e8c27a') + circ(0, 0, 50, CREAM) + thin(-90 + 0, 0, 90, 0, INK, 0) + dashed([(0, -125), (0, 90)], INK, 3) + dashed([(-70, -65), (70, 65)], RED, 3) + circ(0, 0, 7, RED) + circ(0, -90, 6, INK), 150, 320, 1.1) +
    sc(path('M-60,-30 Q-20,-70 50,-40 Q90,0 40,60 Q-10,90 -60,30 Q-90,0 -60,-30Z', '#e8c27a') + dashed([(0, -100), (0, 100)], INK, 3) + dashed([(-80, -50), (80, 50)], RED, 3) + circ(10, 8, 7, RED), 600, 320, 1.1) +
    T(150, 480, 'ring', 's') + T(600, 480, 'blob', 's') + T(375, 575, 'the dot can even be in empty space', 's').replace('375', '400'))
put(WM, 'expl.6', title('A bus that leans too far') + ground(500) + sc(bus(), 280, 500, 1.2, -20) + dashed([(240, 300), (240, 520)], RED, 4) + circ(240, 300, 8, RED) + sc(rect(-70, -70, 140, 70, '#7cc4ee', 8), 600, 500, 1, -20) + dashed([(600, 450), (600, 520)], RED, 4) + circ(600, 450, 7, RED) + T(240, 570, 'line outside wheels: tips', 's') + T(600, 570, 'line inside: safe', 's'))
put(WM, 'expl.7', title('Same push, different gain') + ground(430) + ''.join(sc(rect(-60, -50, 120, 50, '#a9794a', 6) + circ(-30, 4, 16, '#2a2f45') + circ(30, 4, 16, '#2a2f45') + (''.join(rect(-50 + k * 33, -88, 30, 38, '#e8c27a', 4) for k in range(3)) if full else '') + thin(-60, -40, -100, -80, INK, 6), x, y) for x, y, full in ((200, 360, False), (200, 500, True))) if False else title('Same push, different gain') + ground(540) + ''.join(sc(rect(-60, -50, 120, 50, '#a9794a', 6) + circ(-30, 4, 16, '#2a2f45') + circ(30, 4, 16, '#2a2f45') + (''.join(rect(-50 + k * 33, -88, 30, 38, '#e8c27a', 4) for k in range(3)) if full else ''), 300, y) for y, full in ((300, False), (480, True))) + ''.join(arrow(90, y - 20, 170, y - 20) for y in (300, 480)) + arrow(420, 280, 640, 280) + arrow(420, 460, 520, 460) + T(130, 250, 'same push', 's') + T(130, 430, 'same push', 's') + T(560, 240, 'long: speeds up a lot', 's') + T(500, 425, 'short: gains less', 's'))
put(WM, 'expl.8', title('Sealed: same. Open: it drops.') + ''.join(rect(cx - 90, 420, 180, 36, '#c9ced8', 8) + rect(cx - 60, 456, 120, 80, '#2a2f45', 6) for cx in (200, 600)) + sc(bottle(0.7, 1), 150, 420, 1.0) .replace('', '') + T(200, 505, '500 g', 't').replace('class="t"', 'class="t" style="fill:#7fff9a;stroke:#2a2f45"') + T(600, 505, '480 g', 't').replace('class="t"', 'class="t" style="fill:#7fff9a;stroke:#2a2f45"') + rect(540, 340, 120, 80, '#e6f4fa', 12) + rect(548, 380, 104, 36, '#7cc4ee', 6) + ''.join(circ(570 + k * 30, 320 - k * 6, 6, '#e6f4fa') for k in range(3)) + T(200, 290, 'sealed bottle', 's').replace('200', '200') + T(600, 290, 'open cup: gas escapes', 's') + T(400, 575, 'nothing is lost in the sealed bottle', 's'))
put(WM, 'story.3', title('Bottle against weight, level') + balance(400, 560, 0, kgw('1 kg', .7) + sc(bottle(0, .5), 55, 0), sc(bottle(1.0, .9), 0, 0), 110) + T(400, 590, 'the pointer is straight up', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

"""Code-drawn diagrams for Science units: DNA and RNA L4, reading genomes L4, weight and mass L4, falling L4,
orbits L4 (not the cannon), albinism L4.
python3 app/build/drawings_py/l45_h46.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, poly, text, g, arrow, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#a9794a'
BASE = {'A': RED, 'T': YEL, 'U': ORG, 'G': GREEN, 'C': BLUE}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
DNA, GEN, WM, FALL, ORB, ALB = ('sci.genetics.dna-and-rna.L4', 'sci.genetics.reading-genomes.L4', 'sci.gravity.weight-and-mass.L4',
                                 'sci.gravity.falling.L4', 'sci.gravity.orbits.L4', 'sci.genetics.albinism.L4')

def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def blk(x, y, w, h, letter):
    return rect(x, y, w, h, BASE[letter], 5) + (T(x + w / 2, y + h / 2 + 7, letter, 's') if h >= 30 else '')
def pent(cx, cy, r, f):
    return poly([(round(cx + r * math.cos(math.radians(-90 + 72 * k))), round(cy + r * math.sin(math.radians(-90 + 72 * k)))) for k in range(5)], f)
def tube(pts, w, col):
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def helix(x0, y0, L, amp, wlen, cols, step=22, c1=PINK, c2=SKY):
    b = ''
    for k, i in enumerate(range(10, L, step)):
        a = amp * math.sin(2 * math.pi * i / wlen)
        b += thin(x0 + i, y0 - a, x0 + i, y0 + a, cols[k % len(cols)], 7)
    pts = range(0, L + 1, 4)
    return b + tube([(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen)) for i in pts], 9, c1) + tube([(x0 + i, y0 - amp * math.sin(2 * math.pi * i / wlen)) for i in pts], 9, c2)
def strand(y0, amp, letters, x0=90, x1=710, band='#9b7fd1'):
    n = len(letters); pts = [(x0 + (x1 - x0) * i / 120, y0 + amp * math.sin(2 * math.pi * i / 120 * 1.5)) for i in range(121)]
    b = ''
    for k, ch in enumerate(letters):
        i = int((k + .5) / n * 120); x, y = pts[i]; sl = math.degrees(math.atan2(pts[min(i + 1, 120)][1] - pts[i - 1][1], pts[min(i + 1, 120)][0] - pts[i - 1][0]))
        b += g(blk(-17, 8, 34, 52, ch), round(x), round(y), 1, round(sl))
    return b + tube(pts, 16, band)
def codons(letters, x0, y, w=46):
    return ''.join(blk(x0 + k * (w + 6), y, w, 48, ch) for k, ch in enumerate(letters))
def bal(planet_f, pull):
    b = rect(-8, -20, 16, 230, '#c9ced8', 3) + rect(-70, 200, 140, 20, '#c9ced8', 4) + rect(-165, -32, 330, 16, '#c9ced8', 4) + circ(0, -24, 12, ORG)
    for s in (-1, 1):
        cx = s * 150
        b += thin(cx, -22, cx - 45, 70, INK, 3) + thin(cx, -22, cx + 45, 70, INK, 3) + path(f'M{cx-52},70 a52,30 0 0 0 104,0Z', '#f6c744') + rect(cx - 26, 30, 52, 40, GREY, 4) + T(cx, 59, '1 kg', 's')
        b += arrow(cx, 125, cx, 125 + pull)
    return b
def spring_scale(n, mango_f='#f6a623'):
    b = f'<path class="o n" d="M0,-150 L0,-130"/>' + circ(0, -160, 14, '#c9ced8') + rect(-34, -130, 68, 170, '#dfe6ee', 10) + rect(-24, -112, 48, 40, '#fff', 4) + T(0, -83, n, 's')
    for k in range(5): b += thin(-24, -58 + k * 20, -8, -58 + k * 20, INK, 3)
    b += thin(0, 40, 0, 62, INK, 5) + el(0, 112, 50, 46, mango_f) + path('M-2,68 q20,-22 36,-6 q-14,12 -36,6Z', GREEN)
    return b
def dome(cx, cy):
    return f'<path class="o" d="M{cx-110},{cy} Q{cx-110},{cy-120} {cx},{cy-120} Q{cx+110},{cy-120} {cx+110},{cy} Q{cx+55},{cy-26} {cx},{cy} Q{cx-55},{cy-26} {cx-110},{cy}Z" fill="{RED}"/>'

# ---------- DNA and RNA ----------
put(DNA, 'term.5', title('A long ribbon, with blocks along one side') + strand(240, 50, 'ATGCCGTAATGC', band=BLUE) + T(400, 530, 'backbone ribbon with bases', 's'))
put(DNA, 'term.7', title('Seen from the side: a spiral staircase') + helix(60, 300, 680, 90, 340, [RED, YEL, GREEN, BLUE, RED, GREEN, YEL, BLUE]) + T(400, 500, 'twisted ladder', 's'))
put(DNA, 'term.8', title('One building block') + thin(240, 300, 340, 300, INK, 5) + thin(460, 300, 540, 300, INK, 5) + circ(190, 300, 52, ORG) + T(190, 310, 'P', 't') + pent(400, 300, 70, BLUE) + rect(540, 240, 150, 120, GREEN, 10) + T(190, 400, 'phosphate', 's') + T(400, 420, 'sugar', 's') + T(615, 400, 'base', 's'))
put(DNA, 'term.9', title('The backbone: ring, link, ring, link') + thin(70, 300, 730, 300, INK, 6) + ''.join(circ(100 + k * 200, 300, 34, ORG) + pent(200 + k * 200, 300, 44, BLUE) for k in range(3)) + circ(700, 300, 34, ORG) + T(100, 380, 'phosphate', 's') + T(200, 430, 'sugar', 's'))
put(DNA, 'term.16', title('DNA wound round spools') + thin(40, 220, 760, 220, INK, 5) + ''.join(circ(110 + k * 145, 220, 42, SKY) + f'<circle cx="{110 + k * 145}" cy="220" r="54" fill="none" stroke="{RED}" stroke-width="8"/>' for k in range(5)) + T(110, 320, 'spool', 's') + T(400, 150, 'thread of DNA', 's')
    + arrow(400, 340, 400, 390) + rect(180, 410, 440, 120, '#fde8e3', 30) + tube([(210 + k * 20 * 1.0, 470 + (-34 if k % 2 else 34)) for k in range(21)], 10, RED) + T(400, 575, 'tight bundle', 's'))
put(DNA, 'term.17', title('One stretch of the ladder') + helix(40, 300, 720, 90, 360, [GREY], c1='#d9d9de', c2='#d9d9de') + rect(250, 190, 300, 220, 'none', 14, f'stroke-dasharray="10 8" style="stroke:{RED};stroke-width:6"') + T(400, 460, 'one stretch', 's'))
put(DNA, 'term.20', title('A single strand') + strand(270, 40, 'AUGCCGUAAUGC', band='#9b7fd1') + T(400, 530, 'one strand, not two', 's'))
put(DNA, 'term.23', title('Read in groups of three') + codons('AUGGCCUUUGGA', 60, 260) + ''.join(rect(52 + k * 156, 246, 158, 64, 'none', 14, f'style="stroke:{INK};stroke-width:4"') for k in range(4)) + T(400, 380, 'each group of three: a codon', 's') + T(400, 430, 'one codon, one bead', 's'))
put(DNA, 'term.24', title('Codon in, amino acid out')
    + ''.join(blk(110 + j * 50, 120 + k * 120, 46, 46, ch) for k, word in enumerate(('AUG', 'UUU', 'GGC')) for j, ch in enumerate(word))
    + ''.join(arrow(290, 143 + k * 120, 440, 143 + k * 120) for k in range(3)) + ''.join(circ(520 + 0, 143 + k * 120, 34, c) + T(600, 152 + k * 120, nm, 's', 'start') for k, (c, nm) in enumerate(((PINK, 'Met'), (SKY, 'Phe'), (YEL, 'Gly'))))
    + T(200, 100, 'codon', 's') + T(540, 100, 'amino acid', 's'))
put(DNA, 'term.26', title('A small clover that carries a bead')
    + circ(400, 100, 26, ORG) + rect(390, 120, 20, 120, PINK, 6) + circ(285, 270, 58, PINK) + circ(515, 270, 58, PINK) + circ(400, 390, 64, PINK) + f'<circle cx="400" cy="300" r="76" fill="{PINK}"/>'
    + blk(332, 410, 44, 44, 'A') + blk(378, 410, 44, 44, 'U') + blk(424, 410, 44, 44, 'G') + T(450, 105, 'bead', 's', 'start') + T(500, 500, 'matches a codon', 's', 'start'))
put(DNA, 'term.28', title('Some genes lit, some dark')
    + ''.join(rect(110 + c * 150, 110 + r * 130, 110, 100, '#2a2f45', 10) + circ(165 + c * 150, 150 + r * 130, 28, YEL if (r * 4 + c) in (0, 3, 5, 6, 9, 10) else '#555a73') + rect(135 + c * 150, 185 + r * 130, 60, 18, '#c9ced8', 6) for r in range(3) for c in range(4))
    + T(400, 560, 'lit: used now', 's'))
put(DNA, 'term.32', title('One block does not match')
    + ''.join(blk(80 + k * 72, 130, 64, 70, c) for k, c in enumerate('ATGCCGTA')) + ''.join(blk(80 + k * 72, 206, 64, 70, c) for k, c in enumerate('TACAGCAT'))
    + rect(290, 120, 76, 166, 'none', 12, f'style="stroke:{RED};stroke-width:7"') + T(400, 420, 'C should pair with G', 's') + T(400, 520, 'A pairs with T, C pairs with G', 's'))
put(DNA, 'term.33', title('Round and curved')
    + el(230, 300, 120, 120, RED) + el(230, 300, 60, 60, '#c9432b') + T(230, 470, 'round', 's')
    + path('M600,160 Q790,300 570,450 Q690,300 600,160Z', RED) + T(600, 500, 'curved', 's'))
put(DNA, 'term.40', title('Scissors at one place')
    + thin(480, 100, 480, 288, '#9b7fd1', 12) + thin(480, 312, 480, 500, '#9b7fd1', 12) + thin(620, 100, 620, 288, '#e0a6c8', 12) + thin(620, 312, 620, 500, '#e0a6c8', 12)
    + ''.join(thin(480, y, 620, y, c, 7) for y, c in ((130, RED), (180, GREEN), (230, BLUE), (370, YEL), (420, GREEN), (470, RED)))
    + g(thin(-35, -150, 45, 110, INK, 15) + thin(-35, -150, 45, 110, '#c9ced8', 9) + thin(35, -150, -45, 110, INK, 15) + thin(35, -150, -45, 110, '#c9ced8', 9) + circ(-45, 130, 24, RED) + circ(45, 130, 24, RED) + circ(0, 0, 7, INK), 330, 300, 1, 90)
    + T(550, 560, 'cut here', 's'))
put(DNA, 'expl.4', title('The ladder unzips; each half is copied')
    + ''.join(thin(370, y, 430, y, c, 7) for y, c in ((100, RED), (125, GREEN), (150, YEL), (175, BLUE))) + tube([(370, 90), (370, 200), (300, 250), (200, 320), (200, 520)], 9, INK) + tube([(430, 90), (430, 200), (500, 250), (600, 320), (600, 520)], 9, INK)
    + ''.join(blk(x, y, 28, 28, c) for x, y, c in ((335, 232, 'T'), (310, 285, 'A'), (255, 285, 'G'), (230, 330, 'C'))) + ''.join(blk(x, y, 28, 28, c) for x, y, c in ((440, 235, 'A'), (480, 285, 'C'), (505, 330, 'T')))
    + ''.join(thin(200, y, 260, y, c, 7) for y, c in ((350, RED), (385, GREEN), (420, YEL), (455, BLUE), (490, RED))) + tube([(260, 330), (260, 520)], 9, '#e8d9a8')
    + ''.join(thin(540, y, 600, y, c, 7) for y, c in ((350, YEL), (385, BLUE), (420, RED), (455, GREEN), (490, YEL))) + tube([(540, 330), (540, 520)], 9, '#e8d9a8')
    + T(200, 560, 'old', 's') + T(260, 590, 'new', 's') + T(540, 590, 'new', 's') + T(600, 560, 'old', 's'))

# ---------- reading genomes ----------
put(GEN, 'term.17', title('A piece that fits one place') + ''.join(blk(60 + k * 56, 400, 52, 70, c) for k, c in enumerate('ATGC')) + rect(284, 400, 168, 70, '#fff6e0', 5, 'stroke-dasharray="8 6"') + ''.join(blk(452 + k * 56, 400, 52, 70, c) for k, c in enumerate('GCAT'))
    + ''.join(blk(300 + k * 56, 150, 52, 70, c) for k, c in enumerate('TAC')) + arrow(384, 235, 384, 385) + T(384, 510, 'it fits only here', 's') + T(384, 120, 'small piece', 's'))
put(GEN, 'term.27', title('A short strip sticks to a longer one')
    + ''.join(blk(60 + k * 56, 270, 52, 56, c) for k, c in enumerate('ATGCCGTAGCTA')) + ''.join(blk(228 + k * 56, 332, 52, 56, PAIR[c]) for k, c in enumerate('CCGT')) + T(100, 250, 'long strip', 's', 'start') + T(228, 430, 'short strip', 's', 'start'))
put(GEN, 'expl.3', title('Count the repeats')
    + ''.join(f'<polyline points="60,{y} 740,{y}" fill="none" stroke="{INK}" stroke-width="6"/>' for y in (170, 410)) + T(60, 120, 'from the egg', 's', 'start') + T(60, 360, 'from the sperm', 's', 'start')
    + ''.join(rect(150 + k * 56, 135, 50, 70, YEL, 6) for k in range(8)) + ''.join(rect(110 + k * 56, 375, 50, 70, BLUE, 6) for k in range(11)) + T(400, 250, '8 repeats', 't') + T(400, 490, '11 repeats', 't'))

# ---------- weight and mass ----------
put(WM, 'term.3', title('A rubber band is a scale') + rect(110, 80, 90, 450, '#fff', 4) + ''.join(thin(110, y, 160, y, INK, 3) + T(215, y + 8, f'{n} g', 's', 'start') for y, n in ((200, 100), (300, 200), (400, 300)))
    + thin(320, 80, 520, 80, '#c9ced8', 12) + f'<ellipse class="o" cx="420" cy="195" rx="22" ry="108" fill="none" style="stroke:{ORG};stroke-width:9"/>' + rect(385, 300, 70, 70, GREY, 8) + T(420, 345, '200 g', 's')
    + dashed([(385, 300), (300, 300)], RED, 3) + T(560, 195, 'longer band,', 's', 'start') + T(560, 225, 'heavier pull', 's', 'start'))
put(WM, 'expl.0', title('The balance stays level on the Moon too')
    + g(bal(SKY, 80), 200, 230, .8) + g(bal(GREY, 14), 600, 230, .8) + circ(200, 520, 40, BLUE) + T(200, 590, 'Earth: big pull', 's') + circ(600, 520, 26, '#d9d9de') + T(600, 590, 'Moon: small pull', 's'))
put(WM, 'expl.1', title('Same mango, different pull')
    + g(spring_scale('3 N'), 220, 250, 1) + g(spring_scale('0.5 N'), 580, 250, 1) + circ(80, 520, 40, BLUE) + T(220, 590, 'Earth', 's') + circ(440, 520, 26, '#d9d9de') + T(580, 590, 'Moon', 's'))

# ---------- falling ----------
put(FALL, 'term.7', title('A faster ball makes a deeper dent')
    + ''.join(path(f'M{cx-110},400 L{cx-r},400 Q{cx},{400+d*1.6} {cx+r},400 L{cx+110},400 L{cx+110},500 L{cx-110},500Z', '#f1d9a4') + circ(cx, 400 + d * .55 - 18, 28, RED) for cx, r, d in ((210, 40, 40), (590, 62, 100)))
    + arrow(210, 160, 210, 280) + arrow(590, 130, 590, 340) + T(210, 130, 'slow', 's') + T(590, 110, 'fast', 's'))
put(FALL, 'term.9', title('Open and closed umbrella')
    + dome(230, 330) + thin(230, 210, 230, 450, INK, 8) + f'<path d="M230,450 q0,40 -40,34" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' + T(230, 540, 'open: air pushes a lot', 's')
    + path('M590,200 Q620,260 610,420 L570,420 Q560,260 590,200Z', RED) + thin(590,420,590,480,INK,8) + T(590, 540, 'closed', 's'))
put(FALL, 'term.10', title('3 rows of 3 is 9')
    + ''.join(circ(120 + c * 90, 170 + r * 90, 30, ORG) for r in range(3) for c in range(3)) + T(560, 300, '3 × 3 = 9', 't', 'start'))
put(FALL, 'term.8', title('Stored energy turns into movement energy')
    + f'<path d="M170,520 Q200,330 170,150" fill="none" stroke="#a67c52" stroke-width="18" stroke-linecap="round"/>' + ''.join(el(170 + 70 * math.cos(math.radians(a)), 140 + 40 * math.sin(math.radians(a)), 80, 18, '#4fa84a', a) for a in (-20, 30, 160, 210, 90)) + circ(170, 168, 24, BROWN)
    + circ(190, 345, 24, BROWN) + arrow(250, 225, 250, 285)
    + rect(420, 140, 280, 34, YEL, 4) + T(560, 210, 'high: all stored', 's') + rect(420, 320, 140, 34, YEL, 4) + rect(560, 320, 140, 34, RED, 4) + T(560, 390, 'halfway: stored + movement', 's') + rect(420, 460, 280, 34, RED, 4) + T(560, 530, 'low: all movement', 's'))
put(FALL, 'expl.0', title('Speed grows, steadily')
    + rect(120, 80, 40, 480, '#d9c6a0', 4) + ''.join(thin(160, y, 200, y, INK, 4) + T(205, y + 7, f'{m} m', 's', 'start') for y, m in ((100, 0), (146, 5), (286, 20), (520, 45)))
    + ''.join(circ(360, y, 22, RED) + T(420, y + 7, f'{t} s: {v} m/s', 's', 'start') for y, t, v in ((146, 1, 10), (286, 2, 20), (520, 3, 30))) + ''.join(arrow(360, y + 26, 360, y + 26 + L) for y, L in ((146, 22), (286, 46), (520, 40)) if y < 500))

# ---------- orbits ----------
put(ORB, 'expl.8', title('The Moon falls toward Earth, and misses')
    + circ(420, 700, 260, BLUE) + dashed([(150, 220), (700, 220)], INK, 4) + f'<path d="M150,220 Q400,220 650,330" fill="none" stroke="{RED}" stroke-width="5"/>' + circ(150, 220, 30, '#d9d9de')
    + thin(680, 222, 680, 322, INK, 4) + T(670, 262, 'falls a little', 's', 'end') + T(300, 170, 'straight line', 's') + T(400, 300, 'actual path', 's'))
def pull(a, b, r=48):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; nx, ny = -uy * 9, ux * 9
    p, q = (a[0] + ux * (r + 8), a[1] + uy * (r + 8)), (b[0] - ux * (r + 8), b[1] - uy * (r + 8))
    return arrow(p[0] + nx, p[1] + ny, p[0] + (q[0] - p[0]) * .45 + nx, p[1] + (q[1] - p[1]) * .45 + ny) + arrow(q[0] - nx, q[1] - ny, q[0] - (q[0] - p[0]) * .45 - nx, q[1] - (q[1] - p[1]) * .45 - ny)
put(ORB, 'term.22', title('Every pair pulls on each other') + pull((180, 200), (480, 200)) + pull((180, 200), (330, 450)) + pull((480, 200), (330, 450))
    + circ(180, 200, 48, ORG) + circ(480, 200, 48, BLUE) + circ(330, 450, 48, GREEN))

# ---------- albinism ----------
put(ALB, 'term.15', title('The retina lines the back of the eye')
    + circ(380, 310, 190, '#fff') + f'<path d="M270,128 A190,190 0 1 1 270,492" fill="none" stroke="{RED}" stroke-width="18"/>'
    + el(130, 310, 40, 100, SKY) + el(190, 310, 20, 70, '#fffdf5') + thin(570, 340, 700, 380, '#e0a6c8', 24)
    + T(570, 120, 'retina', 's', 'start') + T(100, 480, 'front', 's', 'start') + T(680, 440, 'nerve to brain', 's', 'end'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

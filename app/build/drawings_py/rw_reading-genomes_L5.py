"""The pictures of sci.genetics.reading-genomes.L5: cards, steps, flashcards and the rest.
python3 app/build/drawings_py/rw_reading-genomes_L5.py <out dir> <geo dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. <geo dir> holds ne_10m_admin_0_countries_ind.geojson (Natural Earth, public domain, India as India draws her). Everywhere: A red, T yellow, G green, C blue, the same colours as on the cards of the game."""
import json, math, os, random, sys
OUT, GEO = sys.argv[1:3]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, poly
from l45_h4 import rect, path, dashed, thin, sc
from l5_two_strands import big, TEAL
RED, BLUE, AMB, GRN, GREY, LG, WHITE, TAN = '#d23c2a', '#2f6fb5', '#e8a317', '#2e8b57', '#9aa3b5', '#dfe3ea', '#ffffff', '#ead9b0'
LET = {'A': '#d8352a', 'T': '#e8a317', 'G': '#35883c', 'C': '#67a5dc'}
SKIN = '#c68a5e'
def save(keys, title, body, foot=None, warn=False):
    t = big(400, 50, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 23, '#b3261e' if warn else TEAL) if foot else ''
    for k in keys.split(): open(f'{OUT}/{k}.svg', 'w').write(wrap(t + body + f))
def L(x, y, s, size=25, col=INK): return big(x, y, s, size, col, 'start')
def line(x1, y1, x2, y2, col=INK, w=4): return thin(x1, y1, x2, y2, col, w)
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d))
    return line(x1, y1, x2, y2, col, w) + line(*p(.55), x2, y2, col, w) + line(*p(-.55), x2, y2, col, w)
def tick(x, y, s=1, col='#1d8a4b'): return path(f'M{x-11*s},{y} L{x-3*s},{y+9*s} L{x+12*s},{y-11*s}', w=6 * s, col=col)
def cross(x, y, s=1): return line(x - 9 * s, y - 9 * s, x + 9 * s, y + 9 * s, RED, 6 * s) + line(x + 9 * s, y - 9 * s, x - 9 * s, y + 9 * s, RED, 6 * s)
def tile(x, y, s, c, f=None, mark=None):
    b = rect(x + 1, y + 1, s - 2, s - 2, f or LET.get(c, WHITE), 5)
    if c.strip(): b += big(x + s / 2, y + s * .72, c, s * .62, WHITE if c in 'AGC' and not f else INK)
    return b + (f'<rect x="{x-3}" y="{y-3}" width="{s+6}" height="{s+6}" rx="8" fill="none" stroke="{mark}" stroke-width="6"/>' if mark else '')
def strip(x, y, s, t, mark=(), col=INK):
    b = ''.join(tile(x + i * s, y, s, c, '#ffffff' if c == ' ' else None) for i, c in enumerate(t))
    return b + ''.join(tile(x + i * s, y, s, t[i], None, col) for i in mark)
def same(t, b, o): return [i for i in range(len(b)) if 0 <= o + i < len(t) and t[o + i] == b[i]]
def pair(x, y, s, t, b, o, gap=26, ticks=True):
    m = same(t, b, o)
    return strip(x, y, s, t) + strip(x + o * s, y + s + gap, s, b) + (''.join(tick(x + (o + i + .5) * s, y + s + gap / 2, .75) for i in m) if ticks else '')
def brace(x1, x2, y, s, col=INK, up=True, size=25):
    d = -12 if up else 12
    return path(f'M{x1},{y} L{x1},{y+d} L{x2},{y+d} L{x2},{y}', w=4, col=col) + big((x1 + x2) / 2, y + (-24 if up else 40), s, size, col)
def man(x, y, s=1, col=BLUE, skin=SKIN, hair='#2b2320', long=False):
    b = (rect(-25, -48, 50, 62, hair, 22) if long else '') + rect(-24, 2, 48, 66, col, 16) + line(-22, 18, -38, 52, skin, 10) + line(22, 18, 38, 52, skin, 10)
    b += line(-10, 70, -10, 112, INK, 11) + line(10, 70, 10, 112, INK, 11) + circ(0, -22, 23, skin) + f'<path d="M-23,-24 A23,23 0 0 1 23,-24 Q0,-36 -23,-24Z" fill="{hair}"/>' + dot(-8, -18, 3) + dot(8, -18, 3)
    return sc(b, x, y, s)
def chrom(x, y, h, col, w=12): return rect(x - w / 2, y - h / 2, w, h, col, w / 2) + rect(x - w / 2 + 1, y - h * .12, w - 2, 5, WHITE, 2)
HT = [100, 97, 80, 77, 73, 69, 64, 59, 56, 54, 55, 54, 46, 43, 41, 36, 33, 32, 24, 26, 19, 20, 62]
def sets(y, col, k=1.15, x0=70): return ''.join(chrom(x0 + i * 29, y - h * k / 2, h * k, col) for i, h in enumerate(HT))
def bowl(x, y, s=1): return sc(f'<path class="o" d="M-110,0 L110,0 Q100,90 40,96 L-40,96 Q-100,90 -110,0Z" fill="#c9ced8"/>', x, y, s)
def chit(x, y, c='', rot=0, s=46, f='#fffdf5'): return f'<g transform="rotate({rot} {x} {y})">' + rect(x - s / 2, y - s / 2, s, s * .8, f, 4) + (big(x, y + s * .14, c, s * .56) if c else '') + '</g>'
def paper(x, y, w, h, rows=0):
    return rect(x, y, w, h, '#fffdf5', 6) + ''.join(line(x + 16, y + 30 + i * (h - 40) / max(rows, 1), x + w - 16, y + 30 + i * (h - 40) / max(rows, 1), LG, 3) for i in range(rows))
def grid(x, y, w, h, s): return rect(x, y, w, h, '#fffdf5', 4) + ''.join(line(x + i * s, y, x + i * s, y + h, '#a9c9de', 2) for i in range(1, int(w / s))) + ''.join(line(x, y + i * s, x + w, y + i * s, '#a9c9de', 2) for i in range(1, int(h / s)))
def pencil(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-80, -10, 130, 20, AMB, 3) + poly([(50, -10), (84, 0), (50, 10)], '#f0d4a8') + poly([(74, -3), (84, 0), (74, 3)], INK) + rect(-96, -10, 18, 20, '#e57f9a', 3) + '</g>'
def ruler(x, y, w=240): return rect(x, y, w, 40, '#f5dd8a', 3) + ''.join(line(x + 10 + i * 10, y, x + 10 + i * 10, y + (18 if i % 5 == 0 else 10), INK, 2) for i in range(int((w - 20) / 10) + 1))
def scissors(x, y, s=1): return sc(line(-10, 10, 60, -46, '#8d95a5', 12) + line(-10, -10, 60, 46, '#8d95a5', 12) + dot(14, 0, 5) + ''.join(f'<ellipse cx="-34" cy="{c}" rx="26" ry="18" fill="none" stroke="{RED}" stroke-width="10"/>' for c in (-26, 26)), x, y, s)
def coin(x, y, t='', r=40): return circ(x, y, r, '#c9ced8') + circ(x, y, r * .78, '#dfe3ea') + (big(x, y + 9, t, 24) if t else '')
def hand(x, y, s=1): return sc(path('M-26,-70 L-26,0 Q-30,40 -10,46 L26,46 Q40,30 34,-10 L34,-70Z', SKIN, 4, INK) + ''.join(rect(-26 + i * 15, 36, 15, 44 - abs(i - 1.4) * 7, SKIN, 7) for i in range(4)) + f'<g transform="rotate(38 34 0)">' + rect(26, -8, 15, 44, SKIN, 7) + '</g>' + rect(-36, -112, 80, 46, TEAL, 6), x, y, s)
def box(x, y, w, h, s, f=WHITE, size=25):
    n = s.split('|'); return rect(x, y, w, h, f, 12) + ''.join(big(x + w / 2, y + h / 2 + size * .36 + (i - (len(n) - 1) / 2) * size * 1.25, t, size) for i, t in enumerate(n))
def scrap(x, y, t, rot=0, s=34):
    w = len(t) * s + 30; R = random.Random(t); z = lambda yy: ' '.join(f'L{x1},{yy + R.randint(-4, 4)}' for x1 in range(0, int(w), 14))
    return f'<g transform="translate({x} {y}) rotate({rot})"><path class="o" d="M0,0 {z(0)} L{w},2 L{w-8},{s/2} L{w},{s+18} L0,{s+18} L8,{s/2}Z" fill="#f4ecd2"/>' + strip(15, 9, s, t) + '</g>'
def dna(x, y, n=8, dx=52, h=110, seq='ATGCCGTA'):
    C = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}; b = ''
    for i in range(n):
        a = seq[i % len(seq)]; X = x + i * dx
        b += rect(X, y, 30, h / 2, LET[a], 4) + rect(X, y + h / 2, 30, h / 2, LET[C[a]], 4) + big(X + 15, y + h * .33, a, 24, WHITE if a != 'T' else INK) + big(X + 15, y + h * .83, C[a], 24, WHITE if C[a] != 'T' else INK)
    return rect(x - 20, y - 14, n * dx + 20, 16, GREY, 6) + rect(x - 20, y + h - 2, n * dx + 20, 16, GREY, 6) + b

class Map:
    """countries in a frame, India in her own colour; P(lon, lat) gives the place on the page"""
    def __init__(self, x, y, w, lon0, lon1, lat0, lat1):
        self.k = w / (lon1 - lon0); self.x, self.y, self.lon, self.lat = x, y, lon0, lat1; self.ky = self.k / math.cos(math.radians((lat0 + lat1) / 2)); self.w, self.h = w, (lat1 - lat0) * self.ky
        self.box = (lon0 - 3, lon1 + 3, lat0 - 3, lat1 + 3)
    def P(self, lon, lat): return round(self.x + (lon - self.lon) * self.k, 1), round(self.y + (self.lat - lat) * self.ky, 1)
    def draw(self, f):
        d = {True: '', False: ''}; a, b, c, e = self.box
        for ft in json.load(open(GEO + '/ne_10m_admin_0_countries_ind.geojson'))['features']:
            G0 = ft['geometry']
            for poly_ in (G0['coordinates'] if G0['type'] == 'MultiPolygon' else [G0['coordinates']]):
                r = poly_[0]; 
                if not any(a < p[0] < b and c < p[1] < e for p in r): continue
                q = [self.P(*p[:2]) for p in r]; q = [p for i, p in enumerate(q) if i == 0 or math.dist(p, q[i - 1]) > .01][::1 if len(r) < 400 else 3]
                d[ft['properties']['ADM0_A3'] == 'IND'] += 'M' + ' L'.join(f'{u},{v}' for u, v in q) + 'Z '
        return (f'<clipPath id="m"><rect x="{self.x}" y="{self.y}" width="{self.w}" height="{self.h:.0f}"/></clipPath>' + rect(self.x, self.y, self.w, round(self.h), '#bfe0f2', 0) + '<g clip-path="url(#m)">' + f'<path d="{d[False]}" fill="#ece3c8" stroke="#b5a88a" stroke-width="2"/><path d="{d[True]}" fill="{f}" stroke="{INK}" stroke-width="3"/></g>')

LONG = 'ATGCCGTAGCATTGAC'; R1, R2, R3 = LONG[:8], LONG[4:12], LONG[8:]
TOP, BOT = 'TGCATCGGATTACAGCTTGC', 'GGATCACAGCTT'
GT, GB = 'GTCAAAGATAACCA', 'GTCAAAATAACCA'

# ---- opening
b = ''
for x, y, t, r in [(60, 110, 'CATGG', -8), (300, 90, 'TTAGCA', 5), (560, 120, 'GGATC', 12), (90, 240, 'ACCTGA', 9), (360, 210, 'GCATTA', -6), (560, 270, 'CGATA', -14), (60, 360, 'TACGG', -4), (270, 340, 'AGCTTA', 7), (520, 400, 'GATTAC', 4), (130, 460, 'CCATGA', 3), (400, 470, 'TGGCA', -7)]: b += scrap(x, y, t, r)
save('hook', 'One heap of torn scraps', b, 'No page numbers, no spaces. Where does each one go?')
def zoom(dx=0):
    b = man(75, 210, 1.25, TEAL) + arrow(140, 250, 180, 250) + circ(275, 245, 82, '#fbe3d6') + circ(275, 245, 46, '#d9c7ef')
    b += ''.join(chrom(252 + i * 15, 245, 36 - i * 5, c, 9) for i, c in enumerate((RED, BLUE, RED, BLUE))) + arrow(368, 250, 408, 250)
    b += chrom(450, 245, 170, BLUE, 30) + arrow(492, 250, 530, 250) + dna(558, 190, 4, 56, 110, 'ATGC')
    return b + big(75, 395, 'you', 26) + big(275, 395, 'one cell', 26) + big(450, 395, 'one', 26) + big(450, 426, 'chromosome', 26) + big(660, 395, 'a tiny bit', 26) + big(660, 426, 'of the DNA', 26)
save('intro expl.0.0', 'Where your DNA is', zoom() + big(400, 500, 'The purple part of the cell is the nucleus. The sticks in it', 25) + big(400, 532, 'are chromosomes: long DNA threads, tightly packed.', 25), 'Not to scale')
save('summary', 'Slide, and count what matches', strip(60, 170, 34, TOP) + strip(60 + 3 * 34, 290, 34, BOT) + arrow(590, 306, 680, 306, 7, TEAL) + hand(330, 470, 1.1).replace('translate(330 470)', 'translate(330 470) rotate(180)'), None)

# ---- cards
b = sets(210, BLUE) + sets(400, RED) + L(60, 250, 'set 1: 23 chromosomes, from the egg', 26, BLUE) + L(60, 440, 'set 2: 23 chromosomes, from the sperm', 26, RED)
save('expl.0.1 term.0', 'Two sets in almost every cell', b + big(400, 500, 'One set is about 310 crore letters long.', 27) + big(400, 536, 'Each stick is one chromosome, drawn untangled.', 24), 'When people say "the human genome", they count one set')
b = strip(70, 130, 44, 'GATTACAGGCTTACG') + strip(70, 270, 44, 'GATTACAGTCTTACG') + rect(70 + 8 * 44 - 7, 118, 58, 208, 'none', 10, f'style="stroke:{RED};stroke-width:6"')
save('expl.0.2', 'The same place in your two sets', b + L(70, 115, 'set 1', 25) + L(70, 355, 'set 2', 25) + big(450, 400, 'Here one says G and the other says T.', 28, RED) + big(400, 445, 'Everywhere else on this stretch they agree.', 26), 'On average, about 1 place in 1,000 differs')
b = rect(50, 150, 700, 30, BLUE, 15) + big(400, 130, 'one chromosome: 6 crore letters', 27) + line(398, 186, 398, 250, RED, 5) + big(400, 285, 'One read is 300 letters.', 27, RED) + big(400, 320, 'Even this thin red line is far too wide for it.', 25)
b += strip(60, 380, 34, 'GATTACAGGCTTACGATCGAT') + big(400, 455, 'and so on, for 300 letters', 25)
save('expl.1.0', 'A read is a tiny part', b, '6 crore ÷ 300 = 2 lakh reads, just to cover it once')
def cuts(rows, y0=130, col=(BLUE, GRN, AMB), dy=62, lab=True):
    s = ''
    for r, cs in enumerate(rows):
        e = [0] + cs + [660]
        s += ''.join(rect(95 + a + 3, y0 + r * dy, c - a - 6, 34, col[r], 6) for a, c in zip(e, e[1:])) + (L(18, y0 + r * dy + 26, f'{r + 1}', 27) if lab else '')
    return s
A = [[150, 330, 500], [90, 250, 430, 580], [200, 370, 540]]
R = random.Random(5); heap = ''; P = []
for r, cs in enumerate(A):
    e = [0] + cs + [660]; P += [((BLUE, GRN, AMB)[r], c - a - 6) for a, c in zip(e, e[1:])]
R.shuffle(P); x, y = 50, 378
for c, w in P:
    if x + w > 760: x, y = 50, y + 46
    heap += f'<g transform="rotate({R.randint(-4, 4)} {x + w / 2} {y})">' + rect(x, y, w, 30, c, 6) + '</g>'; x += w + 10
save('expl.1.1', 'Three copies, broken at different places', L(95, 108, 'three copies of the same DNA', 25) + cuts(A) + arrow(400, 318, 400, 365, 7) + heap, 'Then all the pieces are mixed up')
T1 = strip(60, 130, 42, R1) + strip(60 + 4 * 42, 190, 42, R2)
b = T1 + f'<rect x="{56+4*42}" y="122" width="{4*42+8}" height="118" rx="10" fill="none" stroke="{RED}" stroke-width="6"/>' + big(590, 130, 'The last four letters', 25, RED) + big(590, 162, 'here are C G T A.', 25, RED) + big(400, 285, 'The next piece begins with C G T A, so they join:', 26) + strip(60 + 42, 330, 42, LONG[:12])
save('expl.2.0 term.6', 'Two pieces that share an end', b, 'The part they share is called the overlap')
b = L(50, 115, 'Copies broken at the same places:', 27) + cuts([[200, 430], [200, 430], [200, 430]], 135, dy=48, lab=False) + big(400, 318, 'No piece reaches into the next one, so nothing', 25) + big(400, 348, 'tells you which piece comes after which.', 25)
b += L(50, 405, 'Copies broken at different places:', 27) + cuts([[200, 430], [110, 330, 540], [270, 480]], 420, dy=44, lab=False)
save('expl.2.1', None, b.replace('<svg', '<svg') + big(400, 55, 'Why the breaks must be at different places', 32), 'Now pieces reach across each other\'s breaks')
st = strip(64, 130, 42, R1) + strip(64 + 4 * 42, 200, 42, R2) + strip(64 + 8 * 42, 270, 42, R3)
save('expl.2.2 term.5', 'Each overlap tells what comes next', st + arrow(400, 330, 400, 385, 7) + strip(64, 405, 42, LONG) + big(400, 490, 'three pieces of 8 letters, joined into one text of 16', 26), 'Joining the pieces like this is called assembly')
def stack():
    G = 'TTACGATCCGGATACTGACC'; s = 36; x0 = 40; b = ''
    rows = [(0, 12), (2, 14), (4, 16), (6, 18), (7, 19), (8, 20)]
    for r, (a, z) in enumerate(rows):
        t = list(G[a:z]); 
        if r == 3: t[9 - a] = 'T'
        b += strip(x0 + a * s, 125 + r * 52, s, ''.join(t))
    return b + f'<rect x="{x0+9*s-5}" y="112" width="{s+10}" height="322" rx="10" fill="none" stroke="{INK}" stroke-width="6"/>'
G = 'TTACGATCCGGATACTGACC'
save('expl.3.0 term.7', 'Six reads that cover the same place', stack() + big(400, 480, 'In the box, five reads say G and one says T.', 27) + big(400, 516, 'So this place has six-fold coverage.', 27), 'Which letter would you believe?')
def votes(x, y, g, t, s=46, per=10):
    return ''.join(tile(x + (i % per) * (s + 4), y + (i // per) * (s + 6), s, 'G' if i < g else 'T') for i in range(g + t))
save('expl.3.1', '30 reads of one place', votes(150, 110, 29, 1) + big(400, 320, '29 say G and 1 says T', 30) + big(400, 375, 'A mistake by the machine comes only now and then,', 26) + big(400, 410, 'so the single T is a mistake.', 26), 'The letter here is G')
mix = [i for i in range(30)]; random.Random(4).shuffle(mix)
save('expl.3.2', 'The same place in another person', ''.join(tile(150 + (i % 10) * 50, 110 + (i // 10) * 52, 46, 'G' if mix[i] < 16 else 'T') for i in range(30)) + big(400, 320, '16 say G and 14 say T', 30) + big(400, 375, 'So many mistakes, and all of them T?', 26) + big(400, 410, 'That can\'t be by chance.', 26), 'One set says G and the other set says T')
rep = 'GATAGATAGATA'; full = 'CCT' + rep + 'TGAC'
def under(x0, s, a, z, y, col): return rect(x0 + a * s, y, (z - a) * s - 3, 30, col, 5)
b = strip(40, 120, 38, full) + brace(40 + 3 * 38, 40 + 15 * 38, 172, 'a repeat: GATA, again and again', RED, False) + big(400, 275, 'A short read says G A T A G A T A. Where does it go?', 27)
b += ''.join(strip(40 + (3 + 4 * i) * 38, 300 + i * 56, 38, 'GATAGATA') for i in range(2)) + L(560, 330, 'here?', 28, RED).replace('560', '480') + L(640, 386, 'or here?', 28, RED)
save('expl.4.0', 'A short read from a repeat', b + big(400, 480, 'It matches perfectly in both places.', 28), 'In a real genome there can be hundreds of such places')
b = strip(40, 150, 38, full) + strip(40, 270, 38, 'CCT' + rep + 'TGA') + brace(40, 40 + 3 * 38, 322, 'found once', TEAL, False) + brace(40 + 15 * 38, 40 + 18 * 38, 322, 'found once', TEAL, False) + brace(40 + 3 * 38, 40 + 15 * 38, 322, 'the whole repeat', RED, False)
save('expl.4.1', 'A long read reaches past the repeat', L(40, 135, 'the genome', 25) + L(40, 255, 'one long read', 25) + b + big(400, 440, 'Both its ends are letters that come only once,', 27) + big(400, 476, 'so there is only one place where it fits.', 27), None)
def barp(y, p, lab, col): return rect(60, y, 680, 54, WHITE, 8) + rect(60, y, 6.8 * p, 54, col, 8) + L(60, y - 14, lab, 27)
save('expl.4.2', 'How much of the human genome was read', barp(150, 92, '2003, when it was called complete', BLUE) + big(360, 187, '92 letters in every 100', 26, WHITE) + big(713, 245, '8 missing', 25, RED) + barp(320, 100, '2022, with long reads', GRN) + big(400, 357, 'every letter, from end to end', 26, WHITE) + big(400, 440, 'The 2022 genome was finished without a Y chromosome.', 25) + big(400, 474, 'The Y was added in 2023.', 25), 'It took 19 years to close the gaps')
def bookc(x, y, f, lock=False): return path(f'M{x},{y} Q{x-45},{y-22} {x-90},{y} L{x-90},{y+95} Q{x-45},{y+75} {x},{y+95} Q{x+45},{y+75} {x+90},{y+95} L{x+90},{y} Q{x+45},{y-22} {x},{y}Z', f, 4, INK) + line(x, y, x, y + 95) + ''.join(line(x + d, y + 18 + i * 20, x + d + 60, y + 18 + i * 20, GREY, 4) for d in (-76, 16) for i in range(3)) + (rect(x - 26, y + 40, 52, 42, AMB, 6) + path(f'M{x-16},{y+40} v-16 a16,16 0 0 1 32,0 v16', w=7) if lock else '')
b = rect(30, 90, 355, 440, '#e5f0fa', 14) + rect(415, 90, 355, 440, '#fbe9dc', 14) + big(207, 135, 'The public project', 28) + big(592, 135, 'Celera, a company', 28) + bookc(207, 210, WHITE) + bookc(592, 210, WHITE, True)
for i, (p, q) in enumerate([('from 1990', 'from 1998'), ('laboratories in', 'paid for by people'), ('six countries', 'who buy shares'), ('on the internet', 'sells the use'), ('within a day, free', 'of the text')]): b += big(207, 360 + i * 36, p, 25) + big(592, 360 + i * 36, q, 25)
save('expl.5.0', 'Who would own the text?', b, 'In June 2000 both announced their first drafts together')
def trio(y, o, lab): 
    m = same(TOP, BOT, o); return pair(30, y, 31, TOP, BOT, o, 24) + circ(718, y + 42, 42, '#ffe9a8' if len(m) > 8 else WHITE) + big(718, y + 53, str(len(m)), 32)
save('expl.6.1', 'Slide the lower strip and count', trio(95, 0, '') + trio(215, 1, '') + trio(335, 6, '') + big(718, 447, 'of 12', 25) + big(400, 478, 'Only three of its places are drawn here.', 25) + big(400, 512, 'At the other places between 0 and 3 letters match.', 25), 'At one place, 11 of the 12 letters match')
b = ''.join(tile(150 + i * 130, 110, 90, c, None, INK if c == 'A' else None) for i, c in enumerate('ATGC')) + big(400, 255, 'Say the top letter is A. Only one of the four is an A.', 26)
b += big(400, 340, 'So by luck, 1 letter in 4 matches.', 30, TEAL) + strip(80, 380, 40, 'GATTACAGGCTTACGA') + big(400, 465, '16 letters: about 4 matches by luck', 27) + big(400, 500, '20 letters: about 5 matches by luck', 27)
save('expl.6.0', 'Why a quarter match by luck', b, None)
b = L(60, 110, 'At first the two strips match everywhere:', 25) + pair(60, 125, 46, GT, GT, 0, 22) + L(60, 290, 'Now one letter, the G, is lost from the lower strip:', 25) + pair(60, 305, 46, GT, GB, 0, 22)
save('expl.7.0', 'One letter is lost', b + arrow(60 + 6 * 46 + 23, 470, 60 + 6 * 46 + 23, 428, 6, RED) + big(400, 505, 'From here on, every letter sits one square too far left.', 26, RED), '8 of 13 match, and 2 of those only by luck')
gapd = GB[:6] + ' ' + GB[6:]
b = pair(60, 150, 46, GT, gapd, 0, 24) + tile(60 + 6 * 46, 150 + 46 + 24, 46, ' ', WHITE, RED) + arrow(359, 330, 359, 284, 6, RED) + big(400, 370, 'the gap: one square left empty', 28, RED)
save('expl.7.1 term.16', 'Open a gap', b + big(400, 430, 'Everything after it moves one square to the right,', 26) + big(400, 464, 'and the letters match again.', 26), '13 of 13 letters match')
b = pair(60, 200, 46, GT, gapd, 0, 24, False) + tile(60 + 6 * 46, 270, 46, ' ', WHITE, RED) + big(400, 130, 'If this is the standard, the lower strip has lost a G.', 26, BLUE) + arrow(200, 145, 200, 190, 6, BLUE) + arrow(200, 385, 200, 330, 6, GRN) + big(400, 415, 'If this is the standard, the upper strip has an extra G.', 26, GRN)
save('expl.7.2', 'Missing, or extra?', b + big(400, 490, 'The two strips alone can\'t tell you which one happened.', 26), None)
b = L(40, 115, 'the reference', 26) + strip(40, 128, 36, G) + L(40, 225, 'your reads, each laid where it fits', 26)
def rd(a, z, y, sub=None):
    t = list(G[a:z]); 
    if sub and a <= 12 < z: t[12 - a] = sub
    return strip(40 + a * 36, y, 36, ''.join(t))
b += rd(0, 9, 240) + rd(5, 14, 292, 'C') + rd(8, 17, 344, 'C') + rd(11, 20, 396, 'C') + f'<rect x="{40+12*36-5}" y="120" width="46" height="322" rx="10" fill="none" stroke="{INK}" stroke-width="6"/>'
save('expl.8.0 term.9', 'Your reads laid along the reference', b + big(400, 485, 'In the box the reference says T and all your reads say C.', 26), 'That place goes on the list of differences')
b = rect(60, 130, 476, 90, BLUE, 8) + rect(536, 130, 204, 90, AMB, 8) + big(298, 186, '70 letters in every 100', 28, WHITE) + big(638, 186, '30 in 100', 28) + man(298, 290, 1.1, BLUE) + ''.join(man(560 + (i % 7) * 30, 262 + (i // 7) * 62, .38, AMB) for i in range(19)) + big(298, 462, 'one man', 28) + big(650, 462, 'about 19 others', 28)
save('expl.8.1', 'Whose DNA is the reference?', b, 'About 20 people gave DNA. One man\'s was used far more than the rest.')
ref = 'TTACGATCCGGA'; 
b = L(60, 115, 'the reference', 26) + strip(60, 130, 40, ref[:6]) + strip(60 + 9 * 40, 130, 40, ref[6:]) + line(60 + 240, 150, 60 + 360, 150, GREY, 6) + L(60, 235, 'this person\'s DNA', 26) + strip(60, 250, 40, ref[:6]) + strip(300, 250, 40, 'CAG') + strip(420, 250, 40, ref[6:]) + rect(294, 244, 132, 52, 'none', 8, f'style="stroke:{RED};stroke-width:6"') + big(360, 335, 'a stretch the reference doesn\'t have', 25, RED) + L(60, 400, 'a read from that stretch', 26) + strip(60, 415, 40, 'CAG') + arrow(200, 435, 290, 435, 7) + L(310, 444, 'matches nothing, so it is left out', 26, RED)
save('expl.8.2', 'A read with nowhere to go', b + big(400, 510, 'Real stretches like this are hundreds or thousands of letters long.', 24), None)
b = strip(40, 250, 40, 'TTACGA') + strip(520, 250, 40, 'TCCGGA') + path('M285,270 C330,270 320,160 350,160', w=7) + path('M285,270 C330,270 320,390 350,390', w=7) + path('M475,160 C510,160 490,270 515,270', w=7) + path('M350,390 C420,390 480,390 515,270', w=7) + strip(352, 140, 40, 'CAG') + big(412, 120, 'some people have this', 26, TEAL) + big(425, 430, 'others go straight on', 26, TEAL)
save('expl.9.0 term.10', 'A text with two ways through it', b + big(400, 490, 'Now a read with C A G finds its place,', 27) + big(400, 524, 'and a read without it finds its place too.', 27), None)
b = rect(60, 150, 680, 80, BLUE, 8) + rect(60 + 680 * .678, 150, 680 * .322, 80, RED, 8) + L(60, 130, 'all the differences found: about 5 crore 59 lakh', 26) + big(290, 200, 'already known', 27, WHITE) + big(632, 190, 'seen for', 23, WHITE) + big(632, 217, 'the first time', 23, WHITE) + big(400, 290, 'About 1 crore 80 lakh of them were in no earlier collection.', 26, RED)
b += ''.join(man(75 + i * 65, 365, .62, (TEAL, AMB, RED, BLUE, GRN)[i % 5], long=i % 2 == 0) for i in range(11)) + big(400, 480, '1,029 people from all over India', 27)
save('expl.9.1', 'What IndiGen found', b, 'Counted in 2020')
def pore(y=150):
    b = rect(60, y + 90, 250, 60, TAN, 4) + rect(350, y + 90, 250, 60, TAN, 4) + path(f'M330,{y-40} C300,{y} 350,{y+40} 330,{y+90} L330,{y+150} C320,{y+190} 360,{y+215} 330,{y+250}', w=9, col=BLUE)
    for i, c in enumerate('GATC'): b += tile(313, y - 30 + i * 42, 34, c)
    return b
b = pore(140) + big(180, 270, 'a thin skin', 25) + line(345, 265, 400, 205, INK, 3) + L(408, 205, 'the hole', 26) + L(360, 130, 'one strand of DNA', 26) + arrow(270, 130, 270, 215, 6, TEAL)
b += path('M60,480 h60 v-45 h50 v70 h60 v-40 h50 v-50 h60 v60 h50 v20 h60 v-60 h60 v40 h60 v-30 h120', w=6, col=RED) + L(60, 560, 'the current goes up and down as the letters pass', 26, RED)
save('expl.10.1 term.11', 'Pulled through a hole, letter by letter', b.replace('translate(0 0)', ''), None)
b = ''
for i, (t, d) in enumerate([('late December 2019', 'doctors in Wuhan see a new illness'), ('early January 2020', 'laboratories read the virus\'s genome'), ('11 January 2020', 'the text is put online, free for all'), ('within days', 'others design tests and vaccines from it')]): b += circ(90, 130 + i * 105, 24, (RED, AMB, GRN, BLUE)[i]) + big(90, 140 + i * 105, str(i + 1), 26, WHITE) + (line(90, 156 + i * 105, 90, 210 + i * 105, INK, 4) if i < 3 else '') + L(135, 122 + i * 105, t, 28) + L(135, 156 + i * 105, d, 25, TEAL)
save('expl.11.0', 'From a sick person to a text for everyone', b, 'The virus\'s genome has only about 30,000 letters')
AA = {}; PH, PQ = 'GQAPGYSYTAANKNKG', 'GQAPGFTYTDANKNKG'
def prot(x, y, s, t, o): return ''.join(tile(x + i * s, y, s, c, '#ffb9a8' if c != o[i] else '#dbe7f3') for i, c in enumerate(t))
save('expl.12.0', 'The same protein in two kinds of animals', L(64, 130, 'in you', 27) + prot(64, 145, 42, PH, PQ) + L(64, 245, 'in a horse', 27) + prot(64, 260, 42, PQ, PH) + big(400, 360, 'Each letter stands for one small part of the protein.', 26) + big(400, 396, 'G is glycine, Y is tyrosine, K is lysine and so on.', 26) + big(400, 460, '16 parts out of 104 are drawn. 3 of them differ.', 27, RED), 'The protein is cytochrome c. It helps your cells use food.')
ug = 'CCTATTGATGCCGTTACAAGGATAACCGTA'
def row2(y, hl=False):
    b = strip(70, y, 44, ug[:15]) + strip(70, y + 60, 44, ug[15:])
    return b
b = L(70, 110, 'The genome, as it is:', 26) + row2(122) + L(70, 300, 'With the start and stop signals found:', 26) + row2(315) + rect(70 + 7 * 44 - 4, 311, 140, 52, 'none', 8, f'style="stroke:{GRN};stroke-width:7"') + rect(70 + 7 * 44 - 4, 371, 140, 52, 'none', 8, f'style="stroke:{INK};stroke-width:7"')
save('expl.13.0', 'Where does a gene begin?', b + big(400, 465, 'green box: ATG, a start.  Black box: TAA, a stop.', 25) + big(400, 510, 'Between them are 4 words of three letters.', 25), 'Real genes are thousands of letters long')
def hund(x, y, f, s=44): return ''.join(rect(x + (i % 10) * s, y + (i // 10) * s, s - 5, s - 5, f(i), 4) for i in range(100))
save('expl.13.1', '100 letters of the human genome', hund(60, 90, lambda i: RED if i in (47,) else ('#f0a79c' if i == 48 else LG)) + L(530, 200, 'Only 1 or 2', 28, RED) + L(530, 236, 'in every 100', 28, RED) + L(530, 272, 'are written', 28) + L(530, 308, 'out as', 28) + L(530, 344, 'protein.', 28), None)
R = random.Random(9); rr = set(R.sample(range(1000), 12))
b = ''.join(rect(50 + (i % 40) * 17.5, 85 + (i // 40) * 14.5, 14, 11, RED if i in rr else LG, 2).replace('class="o"', '') for i in range(1000))
save('expl.14.0', 'Count only the single letters', b + big(400, 490, '1,000 letters that sit one above the other.', 26) + big(400, 524, '12 of them differ.', 28, RED), 'That gives "99 per cent the same"')
save('expl.14.1', 'Count the missing stretches too', hund(60, 90, lambda i: RED if i == 23 else (INK if i in (64, 65, 66) else LG)) + L(525, 170, 'In 100 letters', 27) + L(525, 225, '1 is a', 27, RED) + L(525, 258, 'different letter', 27, RED) + L(525, 320, '3 are in one', 27) + L(525, 353, 'species only', 27), 'That gives "96 per cent the same"')
b = ''
for i, (n, w, c) in enumerate([('place 1', 30, BLUE), ('place 2', -22, RED), ('place 3', 16, BLUE), ('place 4', 26, BLUE), ('place 5', -14, RED)]):
    y = 120 + i * 52; b += L(60, y + 9, n, 26) + line(400, y - 22, 400, y + 24, GREY, 3) + (rect(400, y - 15, w * 3, 30, c, 4) if w > 0 else rect(400 + w * 3, y - 15, -w * 3, 30, c, 4))
b += L(60, 390, 'and thousands more, each with a small push', 26) + L(520, 120, 'up a little', 26, BLUE) + L(190, 120, '', 20) + L(520, 172, 'down a little', 26, RED) + rect(60, 430, 680, 90, '#ffe9a8', 10) + big(400, 485, 'All the pushes added up: the risk score', 28)
save('expl.15.0 term.20', 'Very many small pushes', b, 'Food, sleep, work and air push too, and they aren\'t in the score')
save('expl.15.1', 'Whose DNA is in these studies?', ''.join(man(130 + i * 135, 210, 1.3, BLUE if i < 4 else AMB) for i in range(5)) + brace(70, 595, 395, '4 of every 5: European ancestors', BLUE, False, 26) + big(670, 435, 'everybody', 26, '#a86a00') + big(670, 466, 'else', 26, '#a86a00'), 'Counted in 2019, from all the big studies up to then')
def crumbs(y, s=30):
    b = ''; x = 50
    for t in ('GATCA', 'TGGC', 'ACCTGA', 'CAT'): b += strip(x, y, s, t); x += len(t) * s + 34
    return b
b = L(50, 115, 'fresh DNA: pieces of thousands of letters', 27) + strip(50, 130, 33, 'GATCATGGCACCTGACATGGAT') + L(50, 200, 'and so on, far beyond the page', 24) + L(50, 290, 'old DNA: only 30 to 70 letters in a piece', 27) + rect(50, 310, 150, 32, AMB, 5) + rect(235, 310, 95, 32, AMB, 5) + rect(365, 310, 180, 32, AMB, 5) + rect(580, 310, 120, 32, AMB, 5) + L(50, 375, '48        30            57             38 letters', 25).replace('48        30            57             38 letters', '') + big(125, 378, '48', 26) + big(282, 378, '30', 26) + big(455, 378, '57', 26) + big(640, 378, '38', 26)
save('expl.16.0 term.22', 'Fresh DNA and old DNA', b + big(400, 460, 'Nobody cuts the old DNA.', 27) + big(400, 496, 'The strands break by themselves,', 26) + big(400, 530, 'over hundreds and thousands of years.', 26), None)
o = 'CAGGATTACC'; n = 'TAGGATTACC'
b = L(150, 120, 'when the being was alive', 26) + strip(150, 135, 50, o, (0,), INK) + arrow(400, 215, 400, 275, 7) + big(590, 255, 'water, and much time', 26, BLUE) + L(150, 320, 'what the machine reads today', 26) + strip(150, 335, 50, n, (0,), RED)
save('expl.16.1', 'A worn end', b + big(400, 445, 'The C at the end has been changed by water,', 26) + big(400, 479, 'and the machine reads it as a T.', 26), 'In one piece it proves nothing. In crores of pieces it does.')
b = hund(60, 90, lambda i: AMB if i < 3 else (BLUE if i < 10 else '#b9a98a')) + L(525, 130, '3 from the', 26, '#a86a00') + L(525, 162, 'person who died', 26, '#a86a00') + L(525, 222, '7 from people', 26, BLUE) + L(525, 254, 'who touched it', 26, BLUE) + L(525, 314, '90 from the', 26) + L(525, 346, 'bacteria in', 26) + L(525, 378, 'the soil', 26)
save('expl.16.2 term.23', '100 pieces of DNA from one old bone', b, 'A made-up example. Every bone is different.')
b = line(50, 300, 750, 300, INK, 6) + ''.join(line(700 - i * 30, 290, 700 - i * 30, 310, INK, 3) for i in range(21)) + big(700, 345, 'today', 26) + big(400, 345, '10 lakh years', 25) + big(125, 345, '20 lakh years', 25)
b += line(699, 300, 699, 200, RED, 4) + big(655, 150, 'the woman', 25, RED) + big(655, 180, 'of Rakhigarhi', 25, RED) + line(370, 300, 370, 215, BLUE, 4) + big(370, 170, 'mammoth teeth', 26, BLUE) + big(370, 200, 'in frozen ground', 25, BLUE) + line(100, 300, 100, 215, GRN, 4) + big(135, 170, 'frozen soil', 26, GRN) + big(135, 200, 'in Greenland', 25, GRN)
save('expl.17.0', 'How old is the oldest DNA we can read?', b + big(400, 420, 'Each small line is 1 lakh years.', 26) + big(400, 470, 'On this line the last dinosaurs would be at 660 lakh years.', 25) + big(400, 504, 'You would need 33 lines like this one, end to end, to get there.', 24), None)
def thermo(x, y, lvl, c): return rect(x - 14, y, 28, 190, WHITE, 14) + rect(x - 8, y + 180 - lvl, 16, lvl + 14, c, 6) + circ(x, y + 205, 26, c)
def bits(x, y, n, w, col): return ''.join(rect(x + (i % (260 // (w + 10))) * (w + 10), y + (i // (260 // (w + 10))) * 32, w, 20, col, 4) for i in range(n))
save('expl.17.1', 'What heat does', thermo(70, 120, 40, BLUE) + thermo(470, 120, 150, RED) + big(210, 110, 'frozen ground', 28, BLUE) + big(620, 110, 'hot, wet ground', 28, RED) + bits(115, 160, 10, 110, AMB) + bits(515, 160, 18, 20, AMB) + big(245, 400, 'after thousands of years', 25) + big(245, 432, 'pieces you can still read', 25) + big(620, 400, 'after the same time', 25) + big(620, 432, 'hardly anything is left', 25), 'The yellow bars are pieces of DNA')
f = Map(310, 85, 480, 25, 103, 4, 55)
def mapb():
    b = f.draw('#d8c0e6')
    b += ''.join(dot(*f.P(*p), 7, '#d2691e') for p in ((77, 11), (79, 13), (76, 15), (79, 17), (82, 18.5), (75, 19), (78, 21), (82, 22), (74.5, 23.5), (79, 25), (85, 24), (77, 28), (80.7, 7.5)))
    b += ''.join(dot(*f.P(*p), 7, BLUE) for p in ((48, 34), (52, 31), (55, 35), (58, 31), (61, 34), (63, 28), (66, 31), (68, 27), (71, 30), (72.5, 27), (70, 24), (75, 30)))
    g0 = [f.P(*p) for p in ((40, 49), (56, 49), (66, 41), (72, 35))] # the grasslands north of the two seas, Central Asia, the north-west
    b += line(*g0[0], *g0[1], GRN, 11) + line(*g0[1], *g0[2], GRN, 11) + arrow(*g0[2], *g0[3], 11, GRN)
    (x1, y1), (x2, y2) = f.P(101, 23), f.P(92, 25); b += ''.join(line(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, x1 + (x2 - x1) * (t + .16), y1 + (y2 - y1) * (t + .16), PUR2, 9) for t in (0, .28, .56)) + arrow(x1 + (x2 - x1) * .8, y1 + (y2 - y1) * .8, x2, y2, 9, PUR2)
    return b + big(f.P(35, 43)[0] + 4, f.P(35, 42.4)[1], 'Black Sea', 17) + big(f.P(51, 40)[0], f.P(51, 44.6)[1], 'Caspian', 17)
PUR2 = '#8a4fc0'
b = mapb()
for i, (t, u, v, c) in enumerate([('people who had lived', 'in South Asia since', 'long before farming', '#d2691e'), ('people related to those', 'who lived in Iran', 'long ago', BLUE), ('herders from the', 'grasslands north of the two', 'seas, after about 2000 BCE', GRN), ('ancestry from further', 'east, in some communities', 'only', PUR2)]): b += rect(8, 82 + i * 117, 292, 108, WHITE, 8) + dot(24, 104 + i * 117, 9, c) + L(40, 111 + i * 117, t, 21) + L(20, 142 + i * 117, u, 21) + L(20, 173 + i * 117, v, 21)
save('expl.18.0', 'Three older peoples, mixed over thousands of years', b, 'Dots: where old relatives lived. Arrows: who came later.')
b = ''
for i, (p, q, r) in enumerate([(50, 35, 15), (35, 45, 20), (62, 30, 8), (30, 45, 25), (45, 42, 13)]):
    x = 130
    for w, c in ((p, '#d2691e'), (q, BLUE), (r, GRN)): b += rect(x, 110 + i * 72, w * 5.9, 48, c, 4); x += w * 5.9
    b += L(40, 143 + i * 72, 'ABCDE'[i], 30)
save('expl.18.1 term.24', 'Five communities, five different mixtures', b + big(400, 500, 'Orange: long in South Asia.  Blue: related to old Iran.', 24) + big(400, 530, 'Green: herders from north of the Black Sea and the Caspian Sea.', 24), 'Made-up communities. The real shares differ like this.')
save('expl.18.1', 'Five communities, five different mixtures', b + big(400, 500, 'Orange: long in South Asia.  Blue: related to old Iran.', 24) + big(400, 530, 'Green: herders from north of the Black Sea and the Caspian Sea.', 24), 'Made-up communities. The real shares differ like this.')
def share(x, y, t, n, col): return man(x, y, .9, col, long=t in ('mother', 'aunt')) + big(x, y + 130, t, 26) + ''.join(rect(x - 64 + i * 16, y + 145, 14, 26, RED if i < n else LG, 3) for i in range(8))
save('expl.19.0', 'How much of your DNA your relatives share', share(110, 130, 'mother', 4, TEAL) + share(300, 130, 'brother', 4, BLUE) + share(490, 130, 'aunt', 2, GRN) + share(680, 130, 'cousin', 1, AMB) + big(400, 380, 'Red: the part that is the same piece as yours.', 26, RED) + big(400, 430, 'mother and brother about a half, an aunt about a quarter,', 25) + big(400, 462, 'a first cousin about an eighth', 25), 'These are averages (for your mother it is exactly a half)')
b = man(400, 130, .8, GREY) + man(470, 130, .8, GREY, long=True) + L(510, 110, 'the same', 25) + L(510, 140, 'great-great-', 25) + L(510, 170, 'grandparents', 25) + dashed([(390, 225), (190, 330)], INK, 5) + dashed([(480, 225), (620, 330)], INK, 5) + man(180, 365, .8, GRN, long=True) + man(630, 365, .8, RED)
save('expl.19.1', 'Found through a distant cousin', b + big(180, 485, 'put her DNA on a', 25) + big(180, 516, 'family-history website', 25) + big(630, 485, 'never gave his DNA', 25) + big(630, 516, 'to any website', 25), None)
def pie(cx, cy, r, parts):
    b = ''; a = -90
    for p, c in parts:
        z = a + p * 3.6; q = lambda d: (cx + r * math.cos(math.radians(d)), cy + r * math.sin(math.radians(d)))
        b += path(f'M{cx},{cy} L{q(a)[0]:.1f},{q(a)[1]:.1f} A{r},{r} 0 {1 if p > 50 else 0} 1 {q(z)[0]:.1f},{q(z)[1]:.1f}Z', c, 4, INK); a = z
    return b
b = big(205, 110, 'Company 1', 30) + big(595, 110, 'Company 2', 30) + pie(205, 235, 92, [(40, BLUE), (10, GRN), (50, AMB)]) + pie(595, 235, 92, [(28, BLUE), (22, RED), (50, AMB)])
for x, r in ((70, [('40%  its group P', BLUE), ('10%  its group Q', GRN), ('50%  its group R', AMB)]), (455, [('28%  its group K', BLUE), ('22%  its group L', RED), ('50%  its group M', AMB)])):
    for i, (t, c) in enumerate(r): b += rect(x, 358 + i * 42, 28, 28, c, 4) + L(x + 42, 382 + i * 42, t, 26)
save('expl.20.0', 'One person, two companies', b, 'Each company compares with its own groups, so the numbers differ')
def tree(labels=True):
    b = ''; R = [1, 2, 4, 8, 16]; 
    for r, n in enumerate(R):
        y = 480 - r * 95
        for i in range(n):
            x = 400 + (i - (n - 1) / 2) * (700 / max(n, 2) if r else 0)
            b += (line(x, y, 400 + (i // 2 - (n // 2 - 1) / 2) * (700 / max(n // 2, 2) if r > 1 else 0), y + 95, GREY, 3) if r else '')
    for r, n in enumerate(R):
        y = 480 - r * 95
        for i in range(n): b += circ(400 + (i - (n - 1) / 2) * (700 / max(n, 2) if r else 0), y, 18 if r else 24, TEAL if r == 0 else AMB)
    return b
save('expl.20.1 term.21', 'You and your ancestors', tree() + L(440, 490, 'you', 27) + L(620, 393, '2 parents', 25) + L(600, 265, '', 20), '4 steps back there are 16 people. 10 steps back, 1,024.')
# ---- flashcards
save('term.1', 'DNA', dna(90, 190, 12, 53, 150, 'ATGCCGTAGCAT') + big(400, 410, 'Two strands, joined by pairs of letters.', 27) + big(400, 446, 'A is always with T, and G with C.', 27), 'Drawn flat. Real DNA is twisted like a rope.')
b = circ(210, 300, 150, '#fbe3d6') + circ(210, 300, 82, '#d9c7ef') + ''.join(chrom(165 + (i % 6) * 18, 275 + (i // 6) * 52, 42 - i * 2, (RED, BLUE)[i % 2], 9) for i in range(12)) + arrow(300, 270, 420, 220, 6) + chrom(480, 220, 170, BLUE, 32) + path('M480,305 C480,370 540,330 560,380 S640,360 650,420 S720,410 740,450', w=7, col=BLUE)
save('term.2', 'Chromosomes', b + big(210, 490, 'one cell', 26) + L(510, 200, 'one chromosome', 26) + L(480, 490, 'the same thread, loose', 26).replace('480', '470'), 'Most human cells have 46 of them')
def machine(x, y): return rect(x, y, 230, 170, '#c9ced8', 14) + rect(x + 30, y + 25, 170, 75, '#22304f', 6) + ''.join(big(x + 55 + i * 30, y + 72, c, 26, LET[c] if c != 'C' else '#9fd0ff') for i, c in enumerate('GATCA')) + circ(x + 60, y + 135, 12, GRN) + circ(x + 100, y + 135, 12, AMB)
save('term.3', 'Sequencing', path('M30,300 C90,240 130,360 190,300 S250,290 285,300', w=10, col=BLUE) + machine(285, 210) + arrow(530, 300, 575, 300) + strip(585, 280, 40, 'GATCA') + big(150, 400, 'a piece of DNA', 26) + big(400, 420, 'a reading machine', 26) + big(685, 400, 'its letters', 26) + big(685, 432, 'in order', 26), None)
b = strip(40, 150, 36, G) + dashed([(40 + 6 * 36, 190), (40 + 6 * 36, 300)], INK, 4) + dashed([(40 + 14 * 36, 190), (40 + 14 * 36, 300)], INK, 4) + strip(40 + 6 * 36, 300, 36, G[6:14], (), INK)
save('term.4', 'One read', b + L(40, 135, 'a long piece of DNA', 26) + big(400, 385, 'one read: the letters that the machine', 26) + big(400, 418, 'gets in one go', 26), 'A real read has 150 letters, or many thousands')
save('term.8', 'A repeat', strip(80, 220, 40, 'GATAGATAGATAGATA') + ''.join(brace(83 + i * 160, 77 + (i + 1) * 160, 212, 'GATA', RED) for i in range(4)) + big(400, 340, 'the same few letters, again and again', 28), 'Other repeats are thousands of letters long')
b = line(90, 470, 740, 470) + line(90, 470, 90, 110) + ''.join(rect(110 + i * 62, 470 - h, 44, h, RED if i > 4 else GREY, 3) for i, h in enumerate((12, 10, 14, 10, 12, 30, 70, 140, 240, 320)))
save('term.12', 'An outbreak', b + L(110, 110, 'people who fell ill', 26) + big(420, 515, 'one bar for each week', 26) + L(130, 430, 'a few, as usual', 25) + L(330, 300, 'suddenly', 26, RED) + L(330, 330, 'many more', 26, RED), None)
v = ['ATGCCGTAGCATTG', 'ATGCCGTAGCATTG', 'ATGCCATAGCATTG', 'ATGCCGTAGCGTTG']
b = rect(90, 90, 620, 360, '#c9ced8', 16) + rect(115, 115, 570, 300, '#f7fbff', 6) + ''.join(strip(133, 135 + r * 68, 38, t, [i for i, c in enumerate(t) if c != v[0][i]], INK) for r, t in enumerate(v)) + rect(350, 450, 100, 40, '#c9ced8', 4) + rect(270, 488, 260, 24, '#c9ced8', 6)
save('term.13', 'Bioinformatics', b, 'The computer compares four texts and marks what differs')
save('term.14', 'An alignment', pair(40, 190, 36, TOP, BOT, 6, 30) + big(400, 350, 'the place where the most letters match', 28) + big(400, 390, 'here 11 of 12', 28, TEAL), None)
U1 = 'GATTACAGGCTTACGA'; R = random.Random(6)
U2 = next(u for u in iter(lambda: ''.join(R.choice('ATGC') for _ in U1), None) if len(same(U1, u, 0)) == 4)
m = same(U1, U2, 0)
save('term.15', 'Matches by chance', pair(80, 190, 40, U1, U2, 0, 30) + big(400, 360, f'{len(m)} of 16 match', 30, TEAL) + big(400, 405, 'These two strips have nothing to do with each other.', 26), None)
save('term.17', 'A gene', rect(40, 200, 720, 46, LG, 20) + rect(270, 200, 240, 46, RED, 6) + big(390, 180, 'one gene', 28, RED) + big(140, 290, 'no gene here', 25) + big(640, 290, 'no gene here', 25) + big(400, 370, 'The cell copies the red stretch', 27) + big(400, 405, 'when it needs that protein.', 27), 'One chromosome holds hundreds of genes or more')
b = ''; C = (RED, AMB, GRN, BLUE, '#8d62b5', TEAL)
for i in range(11): b += (line(70 + i * 34, 220, 104 + i * 34, 220, INK, 4) if i < 10 else '')
b += ''.join(circ(70 + i * 34, 220, 15, C[i * 7 % 6]) for i in range(11)) + arrow(440, 220, 510, 220, 7)
pts = [(560, 180), (595, 165), (630, 180), (640, 215), (610, 235), (575, 225), (570, 260), (600, 280), (640, 270), (670, 245), (675, 205)]
b += ''.join(line(*p, *q, INK, 4) for p, q in zip(pts, pts[1:])) + ''.join(circ(x, y, 15, C[i * 7 % 6]) for i, (x, y) in enumerate(pts))
save('term.18', 'A protein', b + big(240, 300, 'a chain of small parts', 26) + big(620, 340, 'folded into its shape', 26) + big(400, 430, 'There are 20 kinds of parts.', 27) + big(400, 466, 'A gene tells which one comes next.', 27), 'Real chains have hundreds of parts')
b = rect(0, 330, 800, 200, '#a9d8ea', 0) + ''.join(sc(f'<ellipse class="o" cx="0" cy="0" rx="42" ry="20" fill="{AMB}"/>' + poly([(-38, 0), (-66, -18), (-66, 18)], AMB) + dot(24, -5, 4), x, y, s) for x, y, s in ((120, 380, 1), (270, 430, .9), (230, 360, .8), (400, 390, 1.1), (520, 450, .9), (560, 370, .8), (680, 410, 1), (380, 480, .8), (140, 470, .9), (660, 490, .7)))
save('term.25', 'A population', b.replace('y="330"', 'y="310"').replace('height="200"', 'height="215"') + big(400, 190, 'All the fish of one kind', 30) + big(400, 230, 'who live in this pond', 30), None)
def bub(x, y, w, t, f=WHITE, tail=-1): return poly([(x + w / 2 + tail * 20, y + 60), (x + w / 2 + tail * 60, y + 100), (x + w / 2 + tail * 50, y + 60)], f) + rect(x, y, w, 70, f, 20) + big(x + w / 2, y + 45, t, 26)
save('term.26', 'Consent', man(190, 290, 1.5, TEAL, long=True) + man(610, 290, 1.5, AMB) + bub(50, 110, 350, 'May we read your DNA?', '#e5f0fa') + bub(450, 110, 320, 'Yes, or no thank you', '#ffe9a8', 1), 'Both answers must be all right')
save('term.29', 'A variant', L(80, 145, 'the reference', 26) + strip(80, 160, 42, LONG[:15]) + L(80, 265, 'another person', 26) + strip(80, 280, 42, LONG[:6] + 'C' + LONG[7:15], (6,), RED) + big(400, 400, 'a T there, a C here', 28, RED), 'Each is a variant when you look from the other one')
save('term.30', 'An estimate', rect(110, 130, 180, 260, '#e5f0fa', 24) + rect(125, 105, 150, 36, AMB, 8) + ''.join(dot(130 + (i * 37 % 145), 200 + (i * 53 % 175), 9, ('#8a5a3a', '#b9743f')[i % 2]) for i in range(110)) + L(340, 200, 'about 300 beans', 32) + line(350, 290, 730, 290, INK, 5) + line(350, 275, 350, 305) + line(730, 275, 730, 305) + dot(540, 290, 12, RED) + big(360, 345, '250', 27) + big(540, 345, '300', 27, RED) + big(725, 345, '350', 27) + L(340, 400, 'surely between these two', 26), 'You didn\'t count them, but you can say how sure you are')
b = ''.join(line(250 + 92 * math.cos(a), 270 + 92 * math.sin(a), 250 + 128 * math.cos(a), 270 + 128 * math.sin(a), INK, 5) + circ(250 + 132 * math.cos(a), 270 + 132 * math.sin(a), 11, RED) for a in [k * math.pi / 7 for k in range(14)]) + circ(250, 270, 95, '#bfe3dc') + circ(250, 270, 82, '#fffdf5') + path('M200,240 C230,200 270,300 300,240 S300,330 250,310 S190,330 205,280', w=8, col=BLUE)
save('term.31', 'A virus', b + L(440, 180, 'red: knobs that hold on', 26, RED) + L(440, 212, 'to a cell', 26, RED) + L(440, 272, 'green: the coat', 26, TEAL) + L(440, 332, 'blue: the genes, one', 26, BLUE) + L(440, 364, 'long thread', 26, BLUE), 'Hundreds of them in a row would be as wide as a hair')
R = random.Random(2); b = ''
for _ in range(620):
    d = min(abs(R.gauss(0, 78)), 185); a = R.uniform(0, 6.283); b += dot(round(300 + d * math.cos(a), 1), round(300 + d * math.sin(a), 1), 3.6, '#5b48b8')
save('term.32', 'An atom', b + circ(300, 300, 9, RED) + line(312, 292, 520, 200, INK, 3) + L(528, 200, 'nucleus, drawn', 26, RED) + L(528, 232, 'much too big', 26, RED) + L(528, 330, 'cloud: where the', 26, '#5b48b8') + L(528, 362, 'electrons may be', 26, '#5b48b8'), None)
# ---- things needed
tb = rect(0, 480, 800, 130, '#c9a06a', 0)
save('flow.e1', 'What you need', grid(60, 110, 250, 300, 25) + big(185, 445, 'squared paper, 4 sheets', 24) + pencil(470, 140, -8) + big(460, 195, 'a pencil', 25) + ruler(370, 225) + big(490, 300, 'a ruler', 25) + scissors(450, 380, 1) + big(450, 465, 'scissors', 25) + coin(680, 180, '₹2') + big(680, 260, 'a coin', 25) , 'A grown-up cuts with the scissors')
save('flow.a1', 'What you need', bowl(200, 180) + bowl(470, 180) + big(335, 320, 'two bowls or cups', 26) + ''.join(chit(90 + (i % 10) * 54, 385 + (i // 10) * 52, '', (i * 7) % 11 - 5) for i in range(20)) + big(335, 500, '20 small paper chits', 26) + paper(630, 120, 130, 170, 5) + pencil(690, 340, -30) + big(690, 430, 'paper, pencil', 25), None)
save('flow.a2', 'What you need', paper(70, 120, 220, 300, 9) + big(180, 460, 'a sheet of paper', 26) + pencil(440, 160, -12) + big(440, 230, 'a pencil', 26) + ''.join(rect(330 + (i % 5) * 88, 290 + (i // 5) * 75, 78, 56, '#fffdf5', 4) for i in range(5)) + big(545, 400, 'five slips of paper', 26), None)
save('flow.a3', 'What you need', ''.join(rect(50 + (i % 6) * 120, 110 + (i // 6) * 80, 104, 62, '#fffdf5', 4) for i in range(12)) + big(400, 300, 'twelve small slips of paper', 26) + box(50, 340, 190, 84, 'probably|old', '#ffe9a8') + box(262, 340, 190, 84, 'probably|modern', '#dbe7f3') + box(474, 340, 190, 84, 'can\'t tell', LG) + big(355, 465, 'three labels', 26) + pencil(705, 480, -60), None)
save('flow.a4', 'What you need', paper(110, 120, 260, 340) + big(240, 500, 'a sheet of paper', 26) + pencil(560, 170, -8) + big(560, 235, 'a pencil', 26) + ''.join(f'<g>{pencil(560, 300 + i * 38, -4).replace(AMB, c)}</g>' for i, c in enumerate((RED, BLUE, GRN))) + big(560, 440, 'coloured pencils', 26), None)
def deck(x, y, s=1): return ''.join(rect(x + i * 7, y - i * 7, 250 * s, 160 * s, '#fffdf5', 8) for i in range(5)) + strip(x + 42, y + 5, 15 * s, 'AGAATGTGGCAACT') + strip(x + 42, y + 60, 15 * s, 'TCTGGCAA')
save('flow.g1', 'What you need', deck(70, 170) + big(210, 385, '12 puzzle cards', 26) + grid(430, 110, 300, 225, 25) + big(580, 385, 'squared paper', 26) + pencil(400, 450, -4) + big(400, 510, 'a pencil each', 26), None)
def news(x, y, w, h, cols=4, rows=16):
    b = rect(x, y, w, h, '#f7f3e6', 3) + rect(x + 14, y + 12, w - 28, 26, INK, 2); cw = (w - 28) / cols
    return b + ''.join(line(x + 18 + c * cw, y + 56 + r * (h - 70) / rows, x + 8 + (c + 1) * cw, y + 56 + r * (h - 70) / rows, GREY, 4) for c in range(cols) for r in range(rows + 1))
def calc(x, y): return rect(x, y, 120, 170, '#4a5268', 10) + rect(x + 14, y + 14, 92, 36, '#cfe6c9', 4) + ''.join(rect(x + 14 + (i % 4) * 24, y + 62 + (i // 4) * 25, 19, 19, WHITE, 3) for i in range(16))
save('flow.p1', 'What you need', news(60, 110, 290, 340) + big(205, 490, 'one newspaper page', 26) + ruler(410, 130, 300) + big(560, 205, 'a ruler', 26) + paper(410, 240, 150, 190, 6) + pencil(490, 450, -14) + big(480, 510, 'notebook, pencil', 26) + calc(620, 250) + big(680, 460, 'calculator', 26), None)
def dark(x, y, s=130): return rect(x, y, s, s, '#2a2d3a', 3)
save('flow.ch1', 'What you need', rect(40, 105, 330, 200, '#c9ced8', 14) + dark(140, 140) + big(205, 340, 'dark paper on a tray', 25) + bowl(510, 160, .75) + f'<ellipse class="o" cx="510" cy="160" rx="76" ry="20" fill="#fffef8"/>' + big(510, 275, 'flour', 25) + box(640, 150, 120, 80, '', '#c9a06a') + big(700, 275, 'a small box', 25) + chit(700, 160, '', 4) + ''.join(rect(50 + i * 90, 380, 78, 100, '#dcecf5', 10, 'opacity="0.8"') for i in range(2)) + big(135, 520, 'two plastic bags', 25) + rect(270, 390, 120, 80, '#f2b8c6', 4) + big(330, 520, 'a cloth', 25) + ''.join(rect(450 + i * 26, 380, 14, 95, AMB, 3) for i in range(4)) + big(490, 520, 'chopsticks', 25) + paper(600, 370, 90, 110, 4) + pencil(735, 400, -75) + big(670, 520, 'paper, pencil', 25), None)
# ---- experiment
def coinrow(x, y, a, b_, c): return coin(x, y, a, 34) + coin(x + 76, y, b_, 34) + arrow(x + 124, y, x + 170, y, 6) + tile(x + 186, y - 28, 56, c)
b = coinrow(70, 140, 'H', 'H', 'A') + coinrow(440, 140, 'H', 'T', 'T') + coinrow(70, 240, 'T', 'H', 'G') + coinrow(440, 240, 'T', 'T', 'C') + big(400, 320, 'H is heads, T on a coin is tails. First toss, then second toss.', 24)
save('setup.e1.0', 'Two tosses give one letter', b + L(28, 380, 'strip A: 24 squares', 25) + ''.join(rect(28 + i * 31, 395, 31, 40, '#fffdf5', 0) + (big(43.5 + i * 31, 465, str(i + 1), 24) if i + 1 in (1, 5, 10, 15, 20, 24) else '') for i in range(24)), 'Write one letter in every square')
b = L(60, 120, 'strip A', 26) + ''.join(rect(60 + i * 28, 135, 28, 36, '#fffdf5', 0) for i in range(24)) + man(400, 250, 1.1, TEAL, long=True) + big(400, 410, 'The grown-up copies 16 letters in a row', 26) + big(400, 443, 'from somewhere in A, and changes two of them.', 26) + L(60, 510, 'strip B', 26) + ''.join(rect(170 + i * 28, 484, 28, 36, '#fffdf5', 0) for i in range(16))
save('setup.e1.1', 'A secret strip', b, 'You look away while it is made')
save('setup.e1.2', 'Your guess, before you slide', paper(150, 110, 500, 380) + L(190, 190, 'At the best place:', 28) + L(190, 245, 'I think ___ of 16 match.', 28) + L(190, 330, 'At the other places:', 28) + L(190, 385, 'I think about ___ of 16.', 28) + pencil(600, 455, -35), None)
def blanks(x, y, n, s, f='#fffdf5'): return ''.join(rect(x + i * s, y, s, 36, f, 0) for i in range(n))
b = ''
for k, o in enumerate((0, 1, 8)): b += L(40, 112 + k * 138, ('place 1: B starts under square 1', 'place 2: one square further', 'place 9: the last one')[k], 25) + blanks(40, 122 + k * 138, 24, 30) + blanks(40 + o * 30, 162 + k * 138, 16, 30, '#dbe7f3')
save('setup.e1.3', 'Slide strip B along strip A', b, 'At each of the 9 places, count the letters that are the same')
b = L(60, 120, 'a copy of strip B, with square 8 cut out', 26) + blanks(60, 135, 7, 40, '#dbe7f3') + rect(352, 205, 40, 36, '#ffd6cc', 0) + big(372, 232, '8', 24) + blanks(412, 135, 8, 40, '#dbe7f3') + scissors(345, 285, .6) + L(60, 365, 'first, push the two pieces together', 26) + blanks(60, 378, 7, 40, '#dbe7f3') + blanks(340, 378, 8, 40, '#dbe7f3') + L(60, 460, 'then leave one empty square between them', 26) + blanks(60, 473, 7, 40, '#dbe7f3') + blanks(380, 473, 8, 40, '#dbe7f3')
save('setup.e1.4', 'Cut one square out', b, 'Count the matches with A both times', False)
b = L(60, 130, 'strip A', 26) + blanks(60, 145, 24, 28) + L(60, 255, 'strip B, at its best place under A', 26) + blanks(60 + 4 * 28, 268, 16, 28, '#dbe7f3') + L(60, 375, 'strip C: a copy of B, with three more letters changed', 26) + blanks(60 + 4 * 28, 388, 16, 28, '#d5ecd9')
save('setup.e1.5', 'Two lists for the same strip B', b + big(400, 480, 'List 1: where B differs from A', 27) + big(400, 516, 'List 2: where B differs from C', 27), None)
# ---- activities
def bowls(t1=True): return bowl(200, 300, 1.25) + bowl(590, 300, 1.25) + ''.join(chit(95 + i * 24 + (i % 2) * 4, 280 - (i % 3) * 30, 'T' if i == 6 else 'G', (i * 13) % 20 - 10, 46, '#fffdf5') for i in range(10)) + ''.join(chit(485 + i * 24 + (i % 2) * 4, 280 - (i % 3) * 30, 'GT'[i % 2], (i * 13) % 20 - 10) for i in range(10))
save('setup.a1.0', 'Fill the two bowls', bowls() + big(200, 130, 'bowl 1', 30) + big(590, 130, 'bowl 2', 30) + big(200, 470, '9 chits with G, 1 with T', 26) + big(590, 470, '5 with G, 5 with T', 26), 'Fold them all the same way, so you can\'t feel the letter')
b = bowl(200, 350, 1.25) + chit(200, 335, '', 8) + chit(150, 335, '', -12) + chit(250, 338, '', 4) + hand(200, 190, 1.05) + paper(430, 120, 320, 340) + big(590, 165, 'bowl 1, place 1', 27) + ''.join(rect(452 + i % 5 * 56, 200 + i // 5 * 64, 50, 50, WHITE, 4) for i in range(10)) + big(590, 370, 'write one letter', 25) + big(590, 402, 'for each chit you draw', 25)
save('setup.a1.1', 'Draw, write, put it back, mix', b, 'Ten draws are ten reads of one place')
b = paper(90, 110, 620, 380) + big(400, 155, 'draws 1 to 5                draws 6 to 10', 26).replace('draws 1 to 5                draws 6 to 10', '') + big(300, 160, 'draws 1 to 5', 26) + big(560, 160, 'draws 6 to 10', 26) + ''.join(L(110, 217 + r * 48, f'place {r % 3 + 1}', 24) + ''.join(rect(200 + i * 46 + (24 if i > 4 else 0), 188 + r * 48, 40, 40, '#ffe9a8' if i < 5 else WHITE, 4) for i in range(10)) for r in range(6)) + line(95, 325, 700, 325, INK, 3)
save('setup.a1.2', 'Now look only at the first five', b, 'The top three rows are bowl 1, the lower three are bowl 2')
REF = 'ATG CCA GGT TAC AGC TTG CGA GAT ACT CTC GTA TCG'.split()
VOL = [r.split() for r in ('ATG CCA TAC TTG CGA GAT', 'ATG CCA GGT AGC TCC GTA', 'GGT TAC ACT TCC TAA CTC', 'ATG TCC TAA GGA CGA GTA', 'TCC TAA GGA CAC ATG ACT')]
def word(x, y, w, s=32): return strip(x, y, s, w)
save('setup.a2.0', 'The reference list: 12 short pieces', paper(90, 90, 620, 420) + ''.join(word(130 + (i % 3) * 200, 125 + (i // 3) * 95, w, 48) for i, w in enumerate(REF)), 'Write these twelve on a sheet of paper')
save('setup.a2.1', 'Six reads from each of five people', ''.join(rect(40, 85 + r * 94, 720, 82, '#fffdf5', 6) + L(56, 135 + r * 94, str(r + 1), 32) + ''.join(word(95 + i * 110, 110 + r * 94, w, 33) for i, w in enumerate(v)) for r, v in enumerate(VOL)), 'Look for each one on the reference list. Is it there?')
save('setup.a2.2', 'Make the list longer', paper(60, 90, 680, 410) + big(250, 140, 'the 12 from before', 26) + ''.join(word(85 + (i % 3) * 115, 165 + (i // 3) * 75, w, 34) for i, w in enumerate(REF)) + line(450, 110, 450, 480, LG, 4) + big(595, 140, 'what you add', 26, RED) + ''.join(rect(490, 165 + i * 75, 210, 36, '#eef3f8', 5) for i in range(4)) + big(595, 475, 'and so on', 24), 'Write each new piece only once')
RD = [(45, 'w'), (380, 'c'), (52, 'w'), (41, 'c'), (300, 'c'), (60, 'w'), (290, 'w'), (48, 'c'), (410, 'c'), (55, 'w'), (330, 'c'), (39, 'w')]
save('setup.a3.0', 'Twelve reads from one bone', ''.join(rect(30 + (i % 3) * 250, 85 + (i // 3) * 120, 238, 108, '#fffdf5', 6) + L(44 + (i % 3) * 250, 120 + (i // 3) * 120, f'{i + 1}', 30, RED) + L(95 + (i % 3) * 250, 128 + (i // 3) * 120, f'{n} letters', 26) + L(44 + (i % 3) * 250, 172 + (i // 3) * 120, 'ends worn' if e == 'w' else 'ends clean', 26) for i, (n, e) in enumerate(RD)), None)
save('setup.a3.1', 'Three labels on the table', box(40, 150, 225, 120, 'probably|old', '#ffe9a8', 30) + box(287, 150, 225, 120, 'probably|modern', '#dbe7f3', 30) + box(534, 150, 225, 120, 'can\'t tell', LG, 30) + ''.join(rect(190 + i * 12, 380 - i * 5, 220, 100, '#fffdf5', 6) for i in range(6)) + big(530, 420, '', 20) + arrow(480, 400, 520, 310, 6) + arrow(400, 340, 400, 295, 6) + arrow(240, 350, 190, 295, 6), 'Under which label does each slip go?')
save('setup.a3.2', 'Count the three piles', box(40, 130, 225, 90, 'probably|old', '#ffe9a8', 28) + box(287, 130, 225, 90, 'probably|modern', '#dbe7f3', 28) + box(534, 130, 225, 90, 'can\'t tell', LG, 28) + ''.join(rect(x, 250, 225, 110, WHITE, 8) + big(x + 112, 320, '?', 46, RED) for x in (40, 287, 534)) + big(400, 430, 'How many slips are in each pile?', 28) + big(400, 470, 'And what would you do with the last one?', 28), None)
def rings(names=None):
    b = ''.join(circ(290, 325, r, c) for r, c in ((235, '#eef1f5'), (185, '#dbe7f3'), (135, '#d5ecd9'), (85, '#ffe9a8'), (38, '#ffb9a8'))) + big(290, 334, 'Meena', 22)
    for y, s in ((274, 'a half'), (222, 'a quarter'), (172, 'an eighth'), (122, 'none')): b += big(290, y, s, 23)
    return b
save('setup.a4.0', 'Meena and four rings', rings() + L(545, 210, 'Each ring says', 26) + L(545, 243, 'how much of her', 26) + L(545, 276, 'DNA a person', 26) + L(545, 309, 'shares with her.', 26), None)
save('setup.a4.1', 'Where does each one go?', rings() + ''.join(rect(545, 110 + i * 78, 235, 60, '#fffdf5', 8) + big(662, 149 + i * 78, t, 24) for i, t in enumerate(('her mother', 'her brother', 'mother\'s father', 'father\'s sister', 'her cousin'))), None)
save('setup.a4.2', 'Who should be asked?', paper(110, 90, 580, 400) + ''.join(L(160, 155 + i * 56, t, 28) + rect(560, 128 + i * 56, 36, 36, WHITE, 4) for i, t in enumerate(('Meena', 'her mother', 'her brother', 'her mother\'s father', 'her father\'s sister', 'her cousin'))) + pencil(650, 470, -40), 'You decide. People don\'t agree about this.')
# ---- game
save('setup.g1.0', 'Cut out the 12 cards and shuffle them', deck(200, 200, 1.5).replace('', '') + scissors(660, 420, .9), 'Strips facing up, so nobody sees the answers on the back')
b = grid(40, 120, 720, 300, 50) + ''.join(big(65 + i * 50, 205, c, 32) for i, c in enumerate('AGAATGTGGCAACT')) + ''.join(big(65 + i * 50, 305, c, 32) for i, c in enumerate('TCTGGCAA'))
save('setup.g1.1', 'Copy the card onto squared paper', b + L(40, 105, 'one letter in each square', 26) + big(400, 470, 'Write the short strip on a slip of its own,', 26) + big(400, 504, 'then you can push it along.', 26), None)
b = strip(70, 130, 47, 'AGAATGTGGCAACT') + strip(70 + 47, 240, 47, 'TCTGGCAA') + arrow(520, 264, 620, 264, 7, TEAL) + big(400, 350, 'same letter above and below: 1 point', 28) + big(400, 395, 'different letters: 0 points', 28) + big(400, 440, 'opening a gap costs 1 point', 28, RED)
save('setup.g1.2', 'Slide, count and write your score', b, None)
# ---- project
b = news(50, 90, 430, 420, 4, 18) + rect(64, 176, 104, 18, 'none', 6, f'style="stroke:{RED};stroke-width:5"') + path('M185,146 L195,146 L195,500 L185,500', w=5, col=BLUE) + L(505, 180, '1. letters in', 27, RED) + L(505, 213, 'one line', 27, RED) + L(505, 290, '2. lines in', 27, BLUE) + L(505, 323, 'one column', 27, BLUE) + L(505, 400, '3. columns on', 27) + L(505, 433, 'the page', 27)
save('setup.p1.0', 'Three things to count', b, None)
save('setup.p1.1', 'From letters to books', paper(70, 90, 660, 410) + big(400, 155, '310 crore letters', 30) + big(400, 205, '÷ your letters on one page', 28) + line(200, 230, 600, 230) + big(400, 280, '= ______ pages', 30) + big(400, 345, '÷ 400 pages in one book', 28) + line(200, 370, 600, 370) + big(400, 420, '= ______ books', 30), None)
save('setup.p1.2', 'From pages to years', paper(70, 90, 660, 410) + big(400, 155, 'your pages × 15 minutes = ______ minutes', 28) + big(400, 225, '÷ 60 = ______ hours', 28) + big(400, 295, '÷ 8 hours of reading a day = ______ days', 28) + big(400, 365, '÷ 365 = ______ years', 28) + circ(400, 435, 42, WHITE) + line(400, 435, 400, 405) + line(400, 435, 422, 445), None)
# ---- challenge
tray = lambda: rect(40, 150, 720, 260, '#c9ced8', 20)
save('setup.ch1.0', 'The box, the chit and the dark square', tray() + dark(520, 205, 150) + box(110, 210, 150, 120, '', '#c9a06a') + chit(185, 255, '', 6, 60) + arrow(300, 270, 490, 270, 7, TEAL) + big(185, 375, 'chit in a box', 26) + big(595, 390, 'dark square', 26), 'The chit has to travel from the box to the square')
b = tray() + dark(520, 205, 150) + box(110, 210, 150, 120, '', '#c9a06a') + hand(400, 215, 1) + chit(400, 320, '', 6, 54) + bowl(660, 455, .6) + f'<ellipse class="o" cx="660" cy="455" rx="62" ry="15" fill="#fffef8"/>' + big(190, 470, 'bare hands, no care', 27)
save('setup.ch1.1', 'The first try, with no protection', b, 'Then count the white specks on the dark square')
save('setup.ch1.2', 'Your own design', paper(70, 90, 660, 400) + L(110, 150, 'My drawing and my plan:', 28) + rect(110, 175, 580, 200, WHITE, 6) + L(110, 425, 'try 1: ____ specks', 27) + L(110, 465, 'try 2: ____ specks', 27) + pencil(600, 440, -25), 'Plan it, try it twice and count')
# ---- roots, spotted, story
def palm(x, y, flip=1): return f'<g transform="translate({x} {y}) scale({flip} 1)">' + path('M-60,120 C-80,40 -74,0 -66,-30 L66,-30 C74,20 60,80 50,120Z', SKIN, 4, INK) + ''.join(rect(-66 + i * 34, -140 - (0, 24, 30, 10)[i], 30, 125 + (0, 24, 30, 10)[i], SKIN, 14) for i in range(4)) + '<g transform="rotate(-42 -62 40)">' + rect(-84, -44, 30, 100, SKIN, 14) + '</g>' + path('M-50,20 Q0,50 54,10', w=3, col='#8a5a3a') + path('M-46,56 Q-4,40 20,110', w=3, col='#8a5a3a') + '</g>'
save('roots.0', 'Two hands, two strips', palm(210, 240, -1) + palm(590, 240) + strip(40, 400, 34, 'GATTACAGG') + strip(454, 400, 34, 'GATTACAGT') + tile(40 + 8 * 34, 400, 34, 'G', None, INK) + tile(454 + 8 * 34, 400, 34, 'T', None, INK) + big(400, 490, 'Nearly everything is the same.', 28) + big(400, 526, 'The one difference needs both of them to be seen.', 25), None)
save('spot.0', 'How many letters are in one line?', news(60, 90, 430, 430, 4, 18) + rect(74, 176, 104, 18, 'none', 6, f'style="stroke:{RED};stroke-width:5"') + L(520, 200, 'count one line', 27, RED), None)
save('spot.2', 'A piece of a repeat could come from anywhere', strip(60, 0, 1, '') + ''.join(rect(50 + i * 35, 120, 18, 150, INK, 0) for i in range(20)) + rect(330, 370, 120, 90, 'none', 4) + ''.join(rect(338 + i * 35, 375, 18, 80, INK, 0) for i in range(3)) + big(390, 320, 'a grille or a striped cloth', 26) + L(480, 425, 'Where is this from?', 27, RED), None)
t3 = ('The crow sat on the wall', 'The crow sat in the wall', 'The crow sat on the wall')
save('spot.3', 'Three copies of one sentence', ''.join(rect(110, 110 + i * 120, 580, 90, '#fffdf5', 6) + L(150, 165 + i * 120, t, 32) for i, t in enumerate(t3)), 'Which word would you believe?')
f = Map(195, 75, 410, 67, 99, 6, 38); b = f.draw('#f4e3b2')
for lo, la, t, dx, a in ((76.76, 31.34, 'Bilaspur', 22, 'start'), (82.15, 22.08, 'Bilaspur', 22, 'start')): x, y = f.P(lo, la); b += circ(x, y, 10, RED) + rect(x + dx - 6, y - 17, 112, 36, '#fffdf5', 6) + big(x + dx, y + 9, t, 26, INK, a)
save('spot.5', 'Two cities, one name', b, 'One is in Himachal Pradesh, one in Chhattisgarh')
b = rect(50, 110, 480, 380, '#eef3f8', 4) + rect(530, 250, 130, 130, '#dfe3ea', 4) + line(530, 285, 530, 345, '#b9743f', 14) + line(660, 285, 660, 345, '#b9743f', 14) + big(595, 240, 'small room', 24) + L(672, 300, 'door 1', 24) + big(470, 320, 'door 2', 24) + rect(180, 180, 200, 90, TAN, 4) + big(280, 235, 'bench', 26) + line(150, 490, 350, 490, '#67a5dc', 14) + big(250, 470, 'glass window', 24) + circ(250, 535, 20, SKIN) + L(282, 543, 'Yazhini stands here', 25) + circ(280, 300, 20, WHITE) + L(308, 308, '', 20) + big(190, 345, 'Dr Selvarani', 25) + big(190, 375, 'in a white suit', 24)
save('story.0', 'The laboratory, seen from above', b, None)
save('story.2', 'What the screen showed first', rect(90, 90, 620, 400, '#c9ced8', 16) + rect(115, 115, 570, 350, '#22304f', 6) + ''.join(rect(140, 140 + i * 50, w, 28, '#67a5dc', 4) + big(140 + w + 42, 163 + i * 50, str(n), 25, WHITE) for i, (w, n) in enumerate(((330, 300), (440, 400), (385, 350), (341, 310), (462, 420), (363, 330)))), 'Each bar is one read, with its number of letters')

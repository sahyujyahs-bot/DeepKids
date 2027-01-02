"""The pictures of sci.genetics.dna-and-rna.L3: the cards, the flashcards, every step and the things needed.
python3 app/build/drawings_py/rw_dna_and_rna_L3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Colours all through: A salmon, T blue, C yellow, G green, U purple, as in the colouring activity and in L5."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly, g
from l45_h4 import rect, path, wl, dashed, thin, sun, drop
from l5_two_strands import big
from people_scene import person
O = sys.argv[1]
COL = {'A': '#f5a08c', 'T': '#9fd0f2', 'C': '#fbe08a', 'G': '#b9dc96', 'U': '#cdb8f0'}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
RAIL, RNA, RED, PAPER, SKIN, STEEL, WOOD, SKY, CELL, NUC, LEAF, PALE = '#4d4660', '#d98a3a', '#d23c2a', '#ffffff', '#c98d62', '#c9ced8', '#c9a06a', '#d4ecf8', '#fde3c4', '#dcc8ee', '#5fae4a', '#e9e6a8'
BEAD = ('#f2a516', '#7cc4ee', '#e58fb1', '#8fd0c6', '#c9a06a', '#b48ae0', '#9bd36a', '#f7b894')

def save(keys, body):
    for k in keys.split(): open(f'{O}/{k}.svg', 'w').write(wrap(body))
def ar(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 22 * math.cos(a), y2 - 22 * math.sin(a); px, py = 13 * math.sin(a), -13 * math.cos(a)
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx + px:.0f},{by + py:.0f} {bx - px:.0f},{by - py:.0f}" fill="{col}"/>'
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 6)
def head(s, size=32): return big(400, 56, s, size)
def foot(s, size=27): return big(400, 570, s, size)
def blk(x, y, w, h, l, fs=30): return rect(x, y, w, h, COL[l], 6) + big(x + w / 2, y + h / 2 + fs * .36, l, fs)
def word(x, y, s, w=52, h=60, gap=6, fs=32): return ''.join(blk(x + k * (w + gap), y, w, h, c, fs) for k, c in enumerate(s))
def rail(x1, y1, x2, y2, col=RAIL, w=16): return thin(x1, y1, x2, y2, INK, w + 6) + thin(x1, y1, x2, y2, col, w)
def bead(x, y, k, r=22): return circ(x, y, r, BEAD[k % 8])

# ---------- DNA
def helix(x0, x1, cy, amp, period, rungs=8, w=13):
    f = lambda x, s: cy + s * amp * math.sin(2 * math.pi * (x - x0) / period)
    b, step, x, k = '', period / rungs, x0 + period / rungs / 2, 0
    while x < x1:
        y1, y2, c = f(x, 1), f(x, -1), 'ATCG'[k * 3 % 4]; m = (y1 + y2) / 2
        b += thin(x, y1, x, m, COL[c], 9) + thin(x, m, x, y2, COL[PAIR[c]], 9); x += step; k += 1
    for s in (-1, 1):
        p = [(x, f(x, s)) for x in range(int(x0), int(x1) + 1, 4)]; b += wl(p, INK, w + 6) + wl(p, RAIL if s > 0 else '#8a83a5', w)
    return b
def hlad(x, y, seq, dx=70, w=52, h=70, fs=32):
    """A ladder lying flat: a rail on top, one below, a pair of letters for each rung."""
    n = len(seq); x2 = x + (n - 1) * dx + w
    return rail(x - 14, y, x2 + 14, y) + rail(x - 14, y + 2 * h + 32, x2 + 14, y + 2 * h + 32) + ''.join(blk(x + k * dx, y + 14, w, h, c, fs) + blk(x + k * dx, y + 18 + h, w, h, PAIR[c], fs) for k, c in enumerate(seq))
def strand(x, y, seq, dx=70, w=52, h=64, col=RNA, fs=32, under=True):
    n = len(seq); yy = y if under else y + h + 20
    return rail(x - 14, yy, x + (n - 1) * dx + w + 14, yy, col) + ''.join(blk(x + k * dx, y + (14 if under else 4), w, h, c, fs) for k, c in enumerate(seq))
def tangle(cx, cy, R, w=5, col='#6a3fa0'):
    p = []
    for k in range(11):
        yy = -R * .8 + k * .16 * R; hf = math.sqrt(R * R * .88 - yy * yy) * .92
        p += [(cx + (x if k % 2 == 0 else -x), cy + yy + R * .035 * math.sin(j * 1.7 + k)) for j, x in enumerate(-hf + j * hf / 7 for j in range(15))]
    return wl(p, col, w)
def nucleus(x, y, r, w=5): return circ(x, y, r, NUC) + tangle(x, y, r, w)
def ribo(x, y, s=1): return g(el(0, 34, 118, 48, '#8fd0c6') + el(0, -28, 96, 52, '#6fbcb0'), x, y, s)
def chain(pts, r=20, k0=0): return wl(pts, INK, 6) + ''.join(bead(x, y, k + k0, r) for k, (x, y) in enumerate(pts))
KNOT = [(0, 0), (34, -26), (66, 2), (40, 34), (4, 44), (-32, 22), (-38, -20), (-8, -44), (30, -62), (70, -46), (92, -12), (76, 34)]
def knot(x, y, s=1, k0=0): return g(chain(KNOT, 20, k0), x, y, s)

# ---------- seeds and seedlings
def moong(x, y, s=1, rot=0): return g(el(0, 0, 26, 19, '#6f9c3a') + thin(-7, -6, 8, -6, '#f4f4e0', 5), x, y, s, rot)
def methi(x, y, s=1, rot=0): return g(path('M-17,-12 Q0,-18 17,-11 L16,11 Q0,16 -16,12Z', '#c99a3c') + thin(-15, 8, 4, -12, '#7a5a1c', 3), x, y, s, rot)
def must(x, y, s=1): return g(circ(0, 0, 9, '#4a2e22'), x, y, s)
SEED = (moong, methi, must)
def stem(h, col='#dfeec0', w=10): return thin(0, 0, 0, -h, INK, w + 5) + thin(0, 0, 0, -h, col, w)
def root(n=34): return wl([(0, 0), (4, n * .4), (-3, n * .7), (2, n)], '#b99a6a', 6)
def lf(rx, ry, rot, x, y, f=LEAF): return g(el(rx, 0, rx, ry, f) + thin(4, 0, rx * 1.6, 0, '#3f7f33', 3), x, y, 1, rot)
def heart(rot, x, y): return g(path('M0,0 C14,-30 50,-40 58,-20 C60,-10 52,-4 46,0 C52,4 60,10 58,20 C50,40 14,30 0,0Z', LEAF) + thin(4, 0, 40, 0, '#3f7f33', 3), x, y, 1, rot)
def s_moong(x, y, s=1, h=150): return g(root() + stem(h, w=13) + lf(36, 13, -52, 0, -h) + lf(36, 13, -128, 0, -h) + el(-20, -h + 8, 14, 26, '#a9bf5a', 24) + el(20, -h + 8, 14, 26, '#a9bf5a', -24), x, y, s)
def s_methi(x, y, s=1, h=110): return g(root() + stem(h) + lf(27, 15, -24, 0, -h) + lf(27, 15, -156, 0, -h), x, y, s)
def s_must(x, y, s=1, h=95): return g(root() + stem(h, '#f0ead0') + heart(-22, 0, -h) + heart(-158, 0, -h), x, y, s)
def s_q(x, y, s=1, h=110): return g(root(24) + stem(h) + f'<circle cx="0" cy="{-h - 22}" r="27" fill="#fff" stroke="{INK}" stroke-width="4" stroke-dasharray="7 6"/>' + big(0, -h - 11, '?', 32, RED), x, y, s)
def s_any(x, y, s=1, h=110, f=LEAF, st='#dfeec0'): return g(root(24) + stem(h, st) + lf(30, 14, -30, 0, -h, f) + lf(30, 14, -150, 0, -h, f), x, y, s)

# ---------- things
def plate(x, y, rx=300, ry=100): return el(x, y, rx, ry, STEEL) + el(x, y - 8, rx * .86, ry * .8, '#f7fbff')
def tag(x, y, s, w=None, fs=24): w = w or len(s) * fs * .62 + 22; return rect(x - w / 2, y - 20, w, 40, PAPER, 6) + big(x, y + fs * .36, s, fs)
def rows(x, y, dx=62, dy=52, n=5, s=1, kinds=SEED): return ''.join(k(x + i * dx, y + r * dy, s) for r, k in enumerate(kinds) for i in range(n))
def spoon(x, y, rot=-35, s=1): return g(rect(20, -8, 150, 16, STEEL, 8) + el(0, 0, 34, 23, STEEL) + el(0, 0, 24, 14, '#8fd0f0'), x, y, s, rot)
def lens(x, y, r=46, rot=45): return g(rect(r, -10, 84, 20, WOOD, 8), x, y, 1, rot) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff1fb" fill-opacity=".55" stroke="{INK}" stroke-width="9"/>'
def ruler(x, y, n=8, u=24, vert=False):
    b = rect(0, 0, n * u + 16, 44, '#f6d57a', 3) + ''.join(thin(8 + k * u, 0, 8 + k * u, 18, INK, 3) for k in range(n + 1))
    return f'<g transform="translate({x} {y})' + (' rotate(-90)' if vert else '') + f'">{b}</g>'
def pencil(x, y, rot=-40, f='#f2a516', s=1): return g(rect(0, -9, 100, 18, f, 2) + poly([(0, -9), (-26, 0), (0, 9)], '#f4dcb0') + dot(-22, 0, 4), x, y, s, rot)
def sheet(x, y, w, h, n=0): return rect(x, y, w, h, PAPER, 4) + ''.join(thin(x + 16, y + 30 + k * 26, x + w - 16 - (k % 3) * 14, y + 30 + k * 26, '#9aa3b5', 4) for k in range(n))
def bowl(x, y, s=1, fill='#cfe9f7'): return g(path('M-80,-20 Q-70,60 0,60 Q70,60 80,-20Z', STEEL) + el(0, -20, 80, 24, fill), x, y, s)
def cup(x, y, s=1, f='#cfe9f7'): return g(path('M-34,-44 L34,-44 L27,46 L-27,46Z', STEEL) + el(0, -44, 34, 10, f), x, y, s)
def jug(x, y, s=1): return g(path('M40,-30 q46,0 40,40 q-6,30 -44,24', 'none', 12) + path('M-50,-60 L50,-60 L42,62 L-42,62Z', '#7cc4ee') + el(0, -60, 50, 13, PAPER), x, y, s)
def book(x, y, s=1, op=True): return g(path('M-90,-50 Q-45,-66 0,-48 Q45,-66 90,-50 L90,50 Q45,36 0,52 Q-45,36 -90,50Z', PAPER) + thin(0, -48, 0, 52, INK, 4) + ''.join(thin(a, k, a + 54, k, '#9aa3b5', 4) for a in (-74, 18) for k in (-28, -8, 12, 30)), x, y, s) if op else g(rect(-60, -46, 120, 92, '#8a5a3a', 6) + rect(-44, -46, 12, 92, '#6b4028', 0), x, y, s)
def cotton(x, y, s=1): return g(''.join(circ(a, b, r, PAPER) for a, b, r in ((-34, 8, 26), (34, 8, 26), (-12, -16, 28), (16, -14, 26))) + f'<ellipse cx="0" cy="8" rx="44" ry="22" fill="#fff"/>', x, y, s)
def tcup(x, y, s=1, soil=True): return g(path('M-48,-50 L48,-50 L36,54 L-36,54Z', '#f0c9a0') + (el(0, -50, 48, 12, '#7a5236') if soil else el(0, -50, 48, 12, '#d9b48a')), x, y, s)
def scissors(x, y, s=1): return g(thin(-4, 0, 26, -70, '#8f96a6', 12) + thin(4, 0, -26, -70, '#8f96a6', 12) + ''.join(f'<ellipse cx="{k}" cy="26" rx="17" ry="24" fill="none" stroke="{RED}" stroke-width="10"/>' for k in (-22, 22)), x, y, s)
def reel(x, y, s=1): return g(rect(-36, -52, 72, 14, WOOD, 4) + rect(-36, 38, 72, 14, WOOD, 4) + rect(-28, -38, 56, 76, '#8a5fb0', 4) + ''.join(thin(-26, k, 26, k + 5, '#6a3fa0', 3) for k in range(-30, 34, 10)) + wl([(28, 20), (50, 30), (60, 14), (76, 26)], '#8a5fb0', 5), x, y, s)
def tape(x, y, s=1): return g(circ(0, 0, 42, '#f6c744') + circ(0, 0, 16, PAPER) + rect(28, 24, 72, 20, '#f6d57a', 2) + ''.join(thin(k, 24, k, 34, INK, 3) for k in range(38, 98, 12)), x, y, s)
def chana(x, y, s=1): return g(path('M-20,2 Q-20,-20 2,-20 L16,-27 L15,-13 Q24,6 8,18 Q-16,24 -20,2Z', '#8a5632'), x, y, s)
def face(x, y, s=1, hair='#2a2230', shirt='#4aa3df', skin=SKIN, long_=False, grey=False):
    h = '#b9bcc6' if grey else hair
    b = (rect(-58, -40, 116, 120, h, 40) if long_ else '') + path('M-70,140 Q-70,72 0,72 Q70,72 70,140Z', shirt) + circ(0, 10, 54, skin) + path('M-56,8 Q-56,-58 0,-58 Q56,-58 56,8 Q30,-26 -6,-24 Q-38,-22 -56,8Z', h)
    return g(b + dot(-18, 10, 5) + dot(18, 10, 5) + path('M-16,32 Q0,46 16,32', 'none', 4), x, y, s)
def mirror(x, y, s=1): return g(rect(-9, 50, 18, 70, WOOD, 6) + el(0, 0, 48, 60, WOOD) + el(0, 0, 38, 50, '#dff1fb') + thin(-14, -20, 10, -34, PAPER, 6), x, y, s)
def grid(x, y, u, n=4, m=4, fill=''): return ''.join(f'<rect class="o" x="{x + c * u}" y="{y + r * u}" width="{u}" height="{u}" fill="{COL[fill[r * n + c]] if r * n + c < len(fill) else "#fff"}"/>' for r in range(m) for c in range(n))
def hand(x, y, s=1, rot=0): return g(''.join(rect(k, -150 - h, 34, 120 + h, SKIN, 17) for k, h in ((-76, 0), (-38, 20), (0, 16), (38, -8))) + g(rect(-17, -110, 34, 140, SKIN, 17), 66, 30, 1, 52) + rect(-78, -62, 152, 150, SKIN, 46) + f'<rect x="-72" y="-70" width="140" height="40" fill="{SKIN}"/>', x, y, s, rot)
def finger(x, y, s=1, rot=0): return g(rect(-22, 0, 44, 190, SKIN, 22) + path('M-12,8 Q0,-4 12,8 L12,30 Q0,38 -12,30Z', '#f0cdb4', 3), x, y, s, rot)
def window(x, y, w, h): return rect(x, y, w, h, WOOD, 6) + rect(x + 16, y + 16, w - 32, h - 32, SKY, 2) + sun(x + w * .25, y + h * .38, 30) + thin(x + w / 2, y + 16, x + w / 2, y + h - 16, WOOD, 12)
def need(key, things):
    """The things needed: each one drawn and named, in a grid."""
    n = len(things); c = 3; c = n if n < 4 else c; r = -(-n // c); W, H = 760 / c, 560 / r; b = ''
    for k, (f, *t) in enumerate(things):
        x, y = 20 + W * (k % c + .5), 20 + H * (k // c) + H * (.46 if r == 1 else .36); s = min(1.45, W / 185, H / 190)
        b += g(f, x, y, s) + ''.join(big(x, 20 + H * (k // c) + H * (.72 if r == 1 else .84) + j * 28, q, 24) for j, q in enumerate(t))
    save(key, b)
THREE = moong(-56, 0, 1.2) + methi(8, 0, 1.2) + must(56, 0, 1.2)
PP = sheet(-62, -48, 110, 96, 2) + pencil(14, 40, -50, s=.8)

# ---------- opening
b = window(440, 70, 320, 200) + plate(330, 400, 300, 120) + rows(185, 345, 66, 46) + tag(560, 345, 'moong') + tag(565, 391, 'methi') + tag(560, 437, 'mustard')
save('intro', b + spoon(120, 240, -35) + drop(120, 290, .7) + foot('the same cotton, the same water, the same light'))
b = helix(170, 630, 130, 46, 230) + big(400, 226, 'DNA', 32) + ''.join(ar(x, 300, x, 250, INK, 5) + s_q(x, 510, 1, 110) + k(x + 62, 500, 1.1) for x, k in ((170, moong), (390, methi), (610, must)))
save('summary', b + foot('What is inside each seed?'))
b = hand(330, 420, 1.25) + must(330, 400, 1.1) + ptr(560, 470, 345, 402) + big(560, 505, 'a mustard seed', 27) + ''.join(dashed(p, '#6f8f4a', 5) for p in ([(600, 390), (604, 130)], [(602, 330), (540, 290)], [(603, 290), (670, 250)], [(604, 220), (550, 180)]))
for x, y in ((604, 120), (584, 138), (624, 138), (594, 158), (616, 160)): b += circ(x, y, 11, '#f6d23a')
save('roots.0', b + el(520, 280, 34, 15, '#bfe0a8', 30) + el(692, 240, 34, 15, '#bfe0a8', -30) + el(532, 170, 30, 13, '#bfe0a8', 30) + big(660, 80, 'a mustard plant', 27))

# ---------- card 0
b = head('What do all three seeds get?') + plate(400, 420, 290, 110) + rows(272, 368, 64, 46) + drop(150, 170, 1.9) + big(150, 250, 'water', 28) + sun(400, 160, 44) + big(400, 250, 'light', 28) + cotton(650, 168, 1.1) + big(650, 250, 'cotton', 28)
save('expl.0.0', b + ar(185, 268, 250, 318) + ar(400, 268, 400, 312) + ar(615, 268, 550, 318) + foot('The same for every seed'))
b = rect(-10, 380, 820, 230, '#9a7048', 0) + thin(0, 380, 800, 380, INK, 5) + rail(210, 380, 210, 230, '#8a5a3a', 26) + ''.join(circ(x, y, r, LEAF) for x, y, r in ((140, 200, 56), (280, 200, 56), (210, 150, 70), (210, 220, 56)))
b += ''.join(path(f'M{x},{y} q14,18 2,40', 'none', 11, '#6b4028') for x, y in ((130, 225), (260, 240), (200, 250), (300, 195))) + path('M600,380 Q585,270 610,160', 'none', 26) + path('M600,380 Q585,270 610,160', 'none', 18, '#a9794a')
for a in (-170, -140, -100, -60, -30, 5): b += g(path('M0,0 Q60,-34 130,8 Q60,0 0,10Z', LEAF), 610, 158, 1, a)
b += circ(594, 176, 16, '#b7c24a') + circ(626, 178, 16, '#b7c24a') + el(210, 440, 22, 17, '#4a2418') + el(600, 448, 44, 34, '#8a5a3a')
save('expl.0.1', b + big(210, 496, 'a tamarind seed', 27) + big(600, 520, 'a coconut', 27) + big(400, 570, 'the same soil and the same rain', 28))

# ---------- cells and DNA
def cellcut(x, y, rx, ry, r): return el(x, y, rx, ry, CELL) + ''.join(el(x + rx * .76 * math.cos(a), y + ry * .76 * math.sin(a), 13, 8, '#f2c14e', a * 50) for a in [k * .63 for k in range(1, 9)]) + nucleus(x, y, r)
save('expl.1.1 term.4', head('One cell, cut open') + cellcut(310, 330, 260, 200, 90) + ptr(640, 150, 490, 190) + big(690, 110, 'the skin', 26) + big(690, 142, 'of the cell', 26) + ptr(630, 330, 400, 330) + big(705, 318, 'the', 26) + big(705, 350, 'nucleus', 26) + ptr(640, 480, 352, 370) + big(700, 500, 'DNA is', 26) + big(700, 532, 'in here', 26))
b = head('The nucleus, made much bigger') + circ(250, 320, 180, NUC) + tangle(250, 320, 180, 7) + wl([(418, 360), (470, 400), (520, 360), (570, 400), (620, 360), (670, 400), (740, 372)], '#6a3fa0', 7) + ptr(560, 200, 340, 260) + big(600, 150, 'DNA: very long,', 27) + big(600, 184, 'very thin threads', 27) + big(600, 460, 'a little of one,', 26) + big(600, 492, 'pulled out', 26)
save('expl.2.0 term.5', b)
b = head('Twist a ladder and you get the shape of DNA') + rail(130, 110, 130, 520, WOOD) + rail(260, 110, 260, 520, WOOD) + ''.join(rail(142, y, 248, y, '#e8d3a8', 11) for y in range(140, 520, 48))
b += ptr(62, 200, 120, 220) + big(56, 186, 'side', 26) + ptr(330, 290, 222, 284) + big(366, 300, 'rung', 26) + ar(330, 400, 440, 400) + g(helix(0, 430, 0, 74, 300, 10), 590, 100, 1, 90)
save('expl.2.1', b + big(590, 570, 'DNA', 30))
save('term.0', head('DNA') + helix(90, 710, 290, 90, 340, 10) + ptr(250, 470, 262, 336) + big(250, 510, 'a rung: one pair of letters', 27) + ptr(620, 150, 566, 202) + big(640, 135, 'a side', 27))
save('expl.3.0', head('DNA, untwisted and laid flat') + hlad(145, 140, 'ATCGTAGC', 66, 52, 76) + big(70, 244, 'rungs', 25) + blk(190, 430, 52, 64, 'A') + blk(246, 430, 52, 64, 'T') + blk(500, 430, 52, 64, 'C') + blk(556, 430, 52, 64, 'G') + big(244, 535, 'A goes with T', 28) + big(554, 535, 'C goes with G', 28))
b = big(200, 90, 'letters of a word', 28) + ''.join(rect(95 + k * 72, y, 64, 74, PAPER, 6) + big(127 + k * 72, y + 50, c, 40) for y, s in ((130, 'PAT'), (330, 'TAP')) for k, c in enumerate(s)) + big(600, 90, 'letters of DNA', 28) + word(495, 130, 'ATG', 64, 74, 8, 40) + word(495, 330, 'GTA', 64, 74, 8, 40) + thin(400, 70, 400, 480, '#9aa3b5', 4)
save('expl.3.1', b + big(200, 268, 'a light touch', 25) + big(200, 468, 'where water comes out', 25) + big(600, 268, 'one meaning', 25) + big(600, 468, 'another meaning', 25) + foot('The same three letters in another order'))

# ---------- proteins and genes
b = thin(400, 90, 400, 540, '#9aa3b5', 4) + thin(40, 312, 760, 312, '#9aa3b5', 4) + head('Four proteins at work')
b += face(140, 175, .85, long_=True) + big(290, 170, 'keratin', 27) + big(290, 204, 'makes hair', 24) + ''.join(el(x, y, 42, 24, '#d9483b', r) + el(x, y, 20, 9, '#b5392b', r) for x, y, r in ((470, 150, 12), (530, 210, -14), (470, 250, 6))) + big(665, 160, 'haemoglobin', 26) + big(665, 194, 'carries oxygen', 24) + big(665, 224, 'in blood', 24)
b += g(path('M-70,-10 Q0,-54 70,-10 Q0,64 -70,-10Z', '#b5392b') + path('M-52,-10 Q0,-30 52,-10 L46,0 Q0,-14 -46,0Z', PAPER), 130, 430, 1) + drop(196, 478, .7) + big(300, 410, 'a protein', 26) + big(300, 442, 'in your spit', 24) + big(304, 472, 'cuts up starch', 24) + g(lf(52, 27, -40, 0, 0), 430, 470) + big(660, 410, 'leaf proteins', 25) + big(665, 442, 'build the green', 24) + big(665, 472, 'colour', 24)
save('expl.4.0', b)
b = head('A protein is a chain, folded up') + chain([(80 + k * 58, 170) for k in range(12)]) + ptr(200, 255, 196, 196) + big(250, 288, 'one bead is one amino acid', 26) + ar(400, 310, 400, 375) + big(520, 350, 'the chain folds', 26) + knot(375, 460, 1.1)
save('expl.4.1 term.3', b + big(640, 470, 'the finished', 26) + big(640, 502, 'protein', 26))
b = head('One gene is a small part of a long DNA') + rect(40, 210, 720, 80, '#b9c3d3', 0) + rect(280, 210, 240, 80, '#f2a516', 0) + rail(30, 200, 770, 200) + rail(30, 300, 770, 300)
save('expl.5.0 term.1', b + big(400, 262, 'the keratin gene', 27) + big(150, 262, 'more DNA', 24) + big(650, 262, 'more DNA', 24) + ar(400, 325, 400, 380) + knot(375, 455, .95) + big(620, 450, 'keratin,', 27) + big(620, 484, 'the protein of hair', 27) + big(620, 516, 'and nails', 27))
b = head('Three letters stand for one amino acid')
for k, s in enumerate(('ATG', 'GCA', 'AAA')): b += word(80 + k * 226, 160, s, 56, 70) + path(f'M{84 + k * 226},248 q0,20 88,20 q88,0 88,-20', 'none', 5) + ar(172 + k * 226, 280, 172 + k * 226, 350, INK)
save('expl.5.1', b + chain([(172, 395), (398, 395), (624, 395)], 34) + big(400, 490, 'the first three beads of a chain', 28) + foot('So the order of the letters sets the order of the beads', 26))

# ---------- RNA
S, R = 'ATGGCA', 'AUGGCA'
b = head('The gene opens, and the cell builds the RNA') + strand(200, 110, S, 70, 52, 60, RAIL) + strand(200, 250, R, 70, 52, 60) + strand(200, 372, ''.join(PAIR[c] for c in S), 70, 52, 60, RAIL, under=False)
b += big(100, 150, 'side', 25) + big(100, 180, 'not copied', 25) + big(100, 290, 'the new', 25) + big(100, 320, 'RNA', 25) + big(100, 400, 'copied from', 25) + big(100, 430, 'this side', 25) + big(706, 300, 'the cell reads', 24) + big(706, 330, 'these letters', 24) + ar(700, 348, 622, 402)
save('expl.6.0', b + big(400, 530, 'Each RNA letter goes with the letter below it', 26) + big(400, 564, '(U goes with A, just as T does)', 25))
save('expl.6.1 term.2', head('The RNA says the same as the gene') + big(110, 196, 'gene', 30) + strand(200, 140, S, 80, 62, 76, RAIL, 38) + big(110, 406, 'RNA', 30) + strand(200, 350, R, 80, 62, 76, RNA, 38) + ar(311, 250, 311, 335) + big(480, 300, 'U in place of T', 30))
def cellwide(): return el(400, 320, 370, 230, CELL) + circ(235, 310, 130, NUC)
b = cellwide() + tangle(235, 310, 120, 5) + wl([(330, 300), (370, 316), (410, 296), (450, 316), (490, 298), (530, 312)], INK, 15) + wl([(330, 300), (370, 316), (410, 296), (450, 316), (490, 298), (530, 312)], RNA, 9) + ar(450, 350, 540, 350)
save('expl.6.2', head('The DNA stays, the RNA goes out') + b + ptr(150, 556, 205, 400) + big(150, 584, 'DNA, in the nucleus', 25) + big(470, 262, 'RNA', 28) + ribo(650, 330, .55) + big(645, 410, 'ribosome', 25))
b = head('A ribosome reads the RNA') + ribo(330, 335, 1.35) + ''.join(word(60 + k * 176, 352, s, 48, 54, 4, 28) for k, s in enumerate(('AUG', 'GCA', 'AAA', 'GUU'))) + rail(44, 418, 752, 418, RNA) + f'<rect x="230" y="342" width="164" height="74" rx="8" fill="none" stroke="{RED}" stroke-width="7"/>'
b += chain([(250, 190), (310, 240)], 28) + ar(420, 480, 560, 480) + big(310, 490, 'moves along', 27) + ptr(515, 190, 342, 236) + big(630, 140, 'the chain grows,', 26) + big(630, 172, 'one amino acid', 26) + big(630, 204, 'at a time', 26)
save('expl.7.0', b + big(620, 300, 'now it reads GCA', 26) + foot('Three letters at a time'))
b = ''.join(rect(20, y, 760, 126, PAPER, 14) for y in (20, 160, 300, 440)) + big(150, 92, 'DNA', 32) + helix(280, 560, 84, 34, 190) + big(670, 78, 'stays in', 24) + big(670, 108, 'the nucleus', 24) + big(150, 232, 'RNA', 32) + rail(280, 200, 560, 200, RNA) + word(292, 210, 'AUGGCA', 38, 46, 5, 24) + big(670, 218, 'a copy of', 24) + big(670, 248, 'one gene', 24)
b += big(150, 372, 'ribosome', 30) + ribo(420, 364, .75) + big(670, 358, 'reads', 24) + big(670, 388, 'the RNA', 24) + big(150, 512, 'protein', 30) + knot(405, 515, .7) + big(670, 498, 'does a job', 24) + big(670, 528, 'in the body', 24)
save('expl.7.1', b + ar(420, 132, 420, 166) + ar(420, 272, 420, 306) + ar(420, 412, 420, 446))

# ---------- one DNA, many cells; half from each parent
def genes(x, on, names=('green colour', 'taking in water', 'keeping alive', 'a flower')):
    return ''.join(rect(x, 210 + k * 70, 250, 60, '#ffe08a' if k in on else '#dfe3ea', 6) + big(x + 125, 249 + k * 70, s, 25, INK if k in on else '#6d7588') for k, s in enumerate(names))
b = head('The same four genes, in two cells of one plant', 30) + rect(40, 90, 340, 420, '#dff0cf', 30) + rect(420, 90, 340, 420, '#f3e6cf', 30) + big(210, 140, 'a leaf cell', 30) + big(590, 140, 'a root cell', 30) + genes(85, (0, 2)) + genes(465, (1, 2))
save('expl.8.0', b + rect(150, 532, 44, 36, '#ffe08a', 5) + big(206, 560, 'used here', 26, a='start') + rect(440, 532, 44, 36, '#dfe3ea', 5) + big(496, 560, 'there, but not used', 26, a='start'))
MA, FA = ('#e58fb1', '#b5392b'), ('#7cc4ee', '#2f6fb5')
def setbar(x, y, cols, w=150, h=30):
    n = len(cols); return ''.join(f'<rect x="{x + k * w / n:.1f}" y="{y}" width="{w / n + .5:.1f}" height="{h}" fill="{c}"/>' for k, c in enumerate(cols)) + rect(x, y, w, h, 'none', 5)
b = big(150, 52, 'mother', 28) + face(150, 125, .75, long_=True, shirt='#e58fb1') + big(650, 52, 'father', 28) + face(650, 125, .75, shirt='#4aa3df') + setbar(250, 110, MA[:1]) + setbar(250, 150, MA[1:]) + setbar(412, 110, FA[:1]) + setbar(412, 150, FA[1:])
b += big(400, 90, 'two sets of DNA each', 25) + ar(300, 250, 340, 320) + ar(500, 250, 460, 320) + setbar(170, 262, (MA[0], MA[1], MA[0], MA[0], MA[1], MA[1]), 120) + setbar(510, 262, (FA[1], FA[0], FA[0], FA[1], FA[1], FA[0]), 120) + big(120, 325, 'one set in the egg', 25) + big(660, 325, 'one set in the sperm', 25)
b += face(290, 420, .75, shirt='#f2a516', long_=True) + setbar(400, 395, (MA[0], MA[1], MA[0], MA[0], MA[1], MA[1])) + setbar(400, 435, (FA[1], FA[0], FA[0], FA[1], FA[1], FA[0])) + big(600, 420, 'half from her,', 25, a='start') + big(600, 452, 'half from him', 25, a='start')
save('expl.9.0 term.6', b + foot('The child has two sets too'))
b = head('Two sisters, two different mixes') + ''.join(face(x, 190, .9, long_=True, shirt=sh) + big(x, 350, n, 28) + setbar(x - 120, 375, m, 240, 40) + setbar(x - 120, 430, f, 240, 40) for x, sh, n, m, f in ((210, '#f2a516', 'one sister', (MA[0], MA[1], MA[0], MA[0], MA[1], MA[1]), (FA[1], FA[0], FA[0], FA[1], FA[1], FA[0])), (590, '#7ab648', 'the other', (MA[1], MA[1], MA[0], MA[1], MA[0], MA[0]), (FA[0], FA[0], FA[1], FA[1], FA[0], FA[1]))))
save('expl.9.1', b + big(400, 516, 'pink and red: from their mother', 26) + big(400, 552, 'light and dark blue: from their father', 26))
b = head('Moong seeds from one packet') + rect(40, 90, 340, 420, '#eaf6fd', 16) + rect(420, 90, 340, 420, '#5a5f78', 16) + sun(100, 150, 28) + ''.join(s_any(x, 450, 1, 95) for x in (140, 210, 280)) + ''.join(s_any(x, 450, .95, 250, PALE, '#f6f3dc') for x in (520, 590, 660)) + cotton(210, 462, 1.3) + cotton(590, 462, 1.3)
save('expl.10.0', b + big(210, 552, 'in the light: short and green', 24) + big(590, 552, 'in the dark: tall and pale', 24))
def sw(x, y, on): return rect(x, y, 96, 46, '#7ab648' if on else '#c9ced8', 23) + circ(x + (72 if on else 24), y + 23, 17, PAPER)
b = head('Light reaches a cell of a young leaf') + el(200, 340, 165, 150, '#f4f0c4') + circ(200, 340, 82, NUC) + sw(152, 318, 0) + el(600, 340, 165, 150, '#bfe0a0') + circ(600, 340, 82, NUC) + sw(552, 318, 1) + sun(470, 140, 32) + ar(500, 180, 540, 225) + ar(372, 340, 428, 340)
save('expl.11.0', b + big(200, 530, 'in the dark: gene not used', 25) + big(600, 530, 'in the light: gene used,', 25) + big(600, 562, 'green colour gets made', 25))
b = head('One chromosome') + rail(120, 180, 320, 180, '#8a5fb0', 12) + ''.join(circ(150 + k * 46, 180, 16, '#8fd0c6') + path(f'M{134 + k * 46},186 q16,20 32,0', 'none', 6, '#6a3fa0') for k in range(4)) + big(220, 260, 'DNA wound round', 26) + big(220, 292, 'tiny spools', 26) + ar(350, 200, 450, 240) + rail(560, 130, 560, 440, '#8a5fb0', 62) + ''.join(thin(536, y, 584, y + 14, '#6a3fa0', 6) for y in range(145, 440, 24)) + big(560, 510, 'wound again and again,', 26) + big(560, 542, 'into a short, thick piece', 26)
save('term.7', b)
b = head('A soaked rajma, opened') + el(250, 300, 120, 170, '#f3dcae', -8) + el(550, 300, 120, 170, '#f3dcae', 8) + path('M332,330 q-34,-20 -40,-64', 'none', 14, '#f9f3df') + lf(20, 9, -100, 292, 268, '#dfe6a0') + lf(20, 9, -60, 292, 268, '#dfe6a0') + ptr(330, 520, 312, 312) + big(400, 552, 'the tiny baby plant', 27) + big(215, 330, 'seed leaf', 27) + big(560, 330, 'seed leaf', 27)
save('term.8', b)

# ---------- story and spotted
def smith(x, y, s, rot=0): return g(rect(-60, -76, 120, 152, '#8a5a3a', 6) + rect(-44, -76, 12, 152, '#6b4028', 0) + rect(-22, -50, 68, 34, '#f0dcb8', 3), x, y, s, rot)
KAV, ARJ, PAA = dict(col='#f29ca8', hair='plait', skirt='#7a4f8f'), dict(col='#f4e3b5'), dict(col='#8a3b3b', hair='grey', skirt='#4f8f5a', grown=True)
b = rect(-10, -10, 820, 640, '#eadfc8', 0) + person(250, 150, 1.9, hands=((96, 62), (120, 40)), mouth='sad', **ARJ) + rect(-10, 410, 820, 220, '#a9a39b', 0) + rect(330, 440, 400, 130, '#6f7680', 30) + el(530, 470, 180, 26, '#cfe9f7') + path('M690,410 L690,250 Q690,210 650,210 L620,210 L620,250', 'none', 26) + path('M690,410 L690,250 Q690,210 650,210 L620,210 L620,250', 'none', 18, STEEL) + thin(620, 262, 620, 456, '#9fd0f2', 9)
b += g(el(0, 0, 130, 46, STEEL) + el(4, -6, 110, 36, '#f7fbff'), 480, 250, 1, 38) + cotton(530, 318, .9) + cotton(480, 258, .7)
b += ''.join(k(x, y, .75, r) for k, x, y, r in ((moong, 520, 296, 20), (methi, 560, 352, 40), (moong, 548, 400, 60), (methi, 500, 372, 10), (moong, 586, 440, 0), (methi, 470, 262, 30), (methi, 528, 446, 80), (moong, 462, 462, 15), (moong, 500, 330, 70), (methi, 590, 398, 15))) + ''.join(must(x, y, .9) for x, y in ((540, 372), (512, 408), (575, 418), (488, 300), (555, 470)))
save('story.2', b)
MIX = (s_moong, s_must, s_methi, s_must, s_moong, s_methi, s_moong, s_must, s_methi, s_methi, s_moong, s_must, s_methi, s_must, s_moong)
b = rect(-10, -10, 820, 640, '#eadfc8', 0) + window(40, 20, 240, 190) + person(620, 130, 1.7, hands=((-70, 130), (-20, 140)), **PAA) + person(190, 200, 1.6, hands=((20, 120), (66, 76)), **KAV) + person(405, 190, 1.5, hands=((-30, 110), (34, 110)), mouth='o', **ARJ) + rect(-10, 400, 820, 220, '#c9a06a', 0) + plate(400, 490, 385, 92)
b += ''.join(k(94 + (i % 8) * 87 + (i // 8) * 44, 480 + (i // 8) * 62, .72, 110) for i, k in enumerate(MIX)) + lens(330, 330, 44, 205)
save('story.3', b)
b = rect(-10, -10, 820, 640, '#eadfc8', 0) + rect(-10, 530, 820, 100, '#c9a06a', 0) + rect(40, 30, 340, 200, PAPER, 26) + rect(420, 30, 340, 200, PAPER, 26) + smith(120, 130, 1) + big(220, 140, '=', 44) + helix(250, 360, 105, 26, 110, 6, 8) + big(304, 184, 'DNA', 28) + sheet(450, 70, 90, 120, 4) + big(580, 140, '=', 44) + rail(620, 90, 740, 90, RNA, 10) + word(622, 98, 'AUGG', 26, 34, 4, 20) + big(680, 184, 'RNA', 28)
b += person(250, 330, 1.4, hands=((30, 70), (70, 66)), **KAV) + book(325, 420, .75) + person(540, 340, 1.4, hands=((-52, 50), (46, 74)), mouth='o', **ARJ)
save('story.4', b)
b = rect(-10, -10, 820, 640, '#eadfc8', 0) + rect(-10, 530, 820, 100, '#c9a06a', 0) + window(310, 40, 200, 170) + person(170, 200, 1.75, hands=((-40, 110), (64, 84)), **PAA) + person(620, 260, 1.6, hands=((-62, 10), (44, 76)), mouth='flat', **ARJ) + rect(300, 430, 190, 24, WOOD, 4) + rect(316, 454, 18, 110, WOOD, 2) + rect(456, 454, 18, 110, WOOD, 2) + el(396, 426, 88, 20, STEEL) + el(396, 421, 74, 14, '#f7fbff') + ''.join(k(345 + i * 25, 421, .36, 110) for i, k in enumerate(MIX[:5])) + smith(300, 330, .55, 8)
save('story.5', b)
b = g(stem(190, '#8fc06a', 8) + ''.join(lf(52, 34, a, 0, -190) for a in (-165, -90, -15)), 200, 500) + big(200, 560, 'methi', 32) + big(200, 110, 'one leaf, in three parts', 25) + thin(400, 80, 400, 540, '#9aa3b5', 4)
b += rail(600, 500, 600, 150, '#8fc06a', 5) + ''.join(rail(600, y, 600 + d * 120, y - 50, '#8fc06a', 4) + ''.join(el(600 + d * q, y - q * .42 + o, 14, 9, LEAF) for q in (45, 75, 105) for o in (-15, 15)) + el(600 + d * 130, y - 54, 14, 9, LEAF) for y in (440, 350, 260) for d in (-1, 1)) + el(600, 140, 10, 15, LEAF)
save('spot.0', b + big(600, 560, 'drumstick', 32) + big(600, 110, 'one leaf, in many tiny parts', 25))

# ---------- activity 1 to 5
need('flow.a1', [(THREE, 'moong, methi', 'and mustard'), (PP, 'white paper', 'and a pencil'), (lens(-16, -18, 34), 'a magnifying glass,', 'if you have one')])
b = sheet(90, 70, 620, 440) + ''.join(k(190, y, 1.7) + big(190, y + 52, n, 25) + ar(260, y, 360, y) + rect(390, y - 56, 260, 112, PAPER, 8) + big(520, y + 16, '?', 48, RED) for k, n, y in ((moong, 'moong', 150), (methi, 'methi', 290), (must, 'mustard', 430)))
save('setup.a1.1', b + pencil(690, 480, -60) + foot('Draw the leaf you think will grow'))
KEY = ''.join(blk(170 + k * 120, 110, 74, 74, c, 40) + big(207 + k * 120, 214, n, 25) for k, (c, n) in enumerate((('A', 'salmon'), ('T', 'blue'), ('C', 'yellow'), ('G', 'green'))))
need('flow.a2', [(rect(-62, -62, 124, 124, PAPER, 2) + grid(-48, -48, 24), 'squared paper'), (''.join(pencil(-30, -42 + k * 30, 0, f) for k, f in enumerate((COL['A'], COL['T'], COL['C'], COL['G']))), 'salmon, blue, yellow', 'and green pencils')])
save('setup.a2.0', head('The key') + KEY + ''.join(grid(100 + k * 210, 300, 44) + big(188 + k * 210, 516, f'grid {k + 1}', 27) for k in range(3)))
b = big(205, 80, 'the code for grid 1', 27) + ''.join(big(205, 160 + k * 70, s, 42) for k, s in enumerate(('A A T T', 'A A T T', 'C C G G', 'C C G G'))) + f'<rect x="90" y="115" width="230" height="62" rx="8" fill="none" stroke="{RED}" stroke-width="6"/>' + grid(420, 130, 78, fill='AAT') + ar(430, 100, 720, 100) + pencil(672, 160, -50, COL['T'])
save('setup.a2.1', b + foot('One square for each letter, left to right'))
save('setup.a2.2', head('Your three grids, side by side') + ''.join(grid(70 + k * 230, 150, 50) + big(170 + k * 230, 400, f'grid {k + 1}', 28) for k in range(3)) + big(400, 480, 'How many salmon squares in each one?', 30) + big(400, 525, 'Write the number under each grid.', 27))
need('flow.a3', [(book(0, 0, .7), 'a recipe book', 'or notebook'), (sheet(-34, -46, 66, 92, 3) + pencil(40, 30, -60, s=.7), 'a slip of paper', 'and a pencil'), (cup(0, 0, 1, PAPER), '1 cup of curd'), (''.join(cup(k, 0, .66) for k in (-54, 0, 54)), '3 cups of', 'cold water'), (''.join(lf(18, 8, a, x, y) for a, x, y in ((-20, -60, -20), (20, -58, 20), (-30, -14, 30)) ) + path('M30,20 q-10,-40 20,-36 q6,-20 24,-4 q20,10 4,34 q-20,20 -48,6Z', '#e6c58a') + dot(14, -34, 3) + dot(22, -30, 3) + dot(18, -42, 3), '6 curry leaves, salt,', 'a piece of ginger'), (jug(-24, 0, .8) + g(spoon(0, 0, 0, .6), 46, 30, 1, -80), 'a jug and', 'a spoon'), (cup(-26, 0, .9, '#fff') + cup(40, 0, .9, '#fff'), 'glasses'), (''.join(f'<ellipse cx="{k}" cy="{k // 3}" rx="44" ry="30" fill="none" stroke="#b5392b" stroke-width="6"/>' for k in (-10, 0, 10)) + wl([(44, 10), (66, 30), (80, 12)], '#b5392b', 6), '5 metres of string')])
b = rect(-10, 400, 820, 220, '#e3cfa8', 0) + rect(90, 260, 320, 130, '#7cc4ee', 14) + rect(90, 240, 90, 50, PAPER, 12) + book(280, 250, .9) + big(250, 440, 'the book stays here', 28) + sheet(520, 200, 180, 220) + big(610, 240, 'NEER MOR', 24) + ''.join(big(534, 278 + k * 32, s, 22, a='start') for k, s in enumerate(('1 cup curd', '3 cups water', 'salt ...'))) + pencil(660, 360, -55) + ar(390, 210, 505, 210)
save('setup.a3.0', head('Copy one recipe onto your slip') + b + big(610, 470, 'your slip', 28))
b = rect(-10, 420, 820, 200, WOOD, 0) + sheet(50, 210, 130, 180, 5) + big(115, 470, 'the slip', 27) + jug(400, 340, 1.25) + big(400, 470, 'the jug', 27) + cup(250, 360, 1, PAPER) + big(250, 470, 'curd', 27) + cup(560, 360, .9) + cup(640, 360, .9) + cup(720, 360, .9) + big(640, 470, '3 cups of water', 27) + ar(270, 270, 350, 250)
save('setup.a3.1', head('Make the drink from the slip') + b + big(400, 540, 'The book is not in the kitchen.', 28))
b = f'<ellipse cx="400" cy="310" rx="370" ry="215" fill="#fffaf0" stroke="#b5392b" stroke-width="9"/><circle cx="235" cy="310" r="125" fill="#fff" stroke="#b5392b" stroke-width="9"/>' + book(235, 300, .95) + sheet(440, 245, 76, 110, 3) + cup(640, 300, 1.25, PAPER) + ar(375, 300, 430, 300, INK) + ar(530, 300, 585, 300, INK)
save('setup.a3.2', b + big(235, 408, 'book', 26) + big(478, 392, 'slip', 26) + big(640, 395, 'drink', 26) + big(400, 60, 'the big loop of string: the cell', 28) + big(400, 568, 'the small loop: the nucleus', 28) + ptr(330, 542, 262, 434))
need('flow.a4', [(reel(-10, 0), 'a reel of thread'), (tape(-24, -4), 'a measuring tape', 'or a ruler'), (scissors(0, 14), 'scissors')])
b = rect(-10, 90, 820, 530, '#e3cfa8', 0) + rect(60, 200, 680, 60, '#f6d57a', 3) + ''.join(thin(60 + k * 34, 200, 60 + k * 34, 222 + (14 if k % 10 == 0 else 0), INK, 3) for k in range(21)) + big(84, 300, '0', 27) + big(400, 300, '1 metre', 27) + big(700, 300, '2 metres', 27) + wl([(62 + k * 17, 380 + 3 * math.sin(k)) for k in range(41)], '#8a5fb0', 6) + big(400, 440, 'the thread, pulled straight', 28) + scissors(742, 470, .8)
save('setup.a4.0', head('Cut 2 metres of thread') + b)
b = finger(250, 300, 1.5) + circ(250, 270, 30, '#8a5fb0') + ''.join(path(f'M{224 + k * 2},{262 + k * 8} q26,{-20 + k * 8} 50,4', 'none', 3, '#6a3fa0') for k in range(4)) + wl([(276, 284), (330, 320), (360, 290), (410, 330), (470, 300)], '#8a5fb0', 5) + path('M200,210 a70,60 0 0 1 104,0', 'none', 7, RED) + big(560, 200, 'Wind it round and round', 28) + big(560, 240, 'as small as you can', 28)
save('setup.a4.1', b)
need('flow.a5', [(rect(-64, -52, 128, 104, WOOD, 4) + rect(-50, -38, 100, 76, PAPER, 2) + face(-22, -6, .34, long_=True, grey=True) + face(24, -6, .34), 'family photos, or', 'the family itself'), (mirror(0, -24, .8), 'a mirror'), (PP, 'paper and a pencil')])
b = mirror(215, 250, 2.2) + face(215, 235, .78, shirt='#f2a516') + rect(480, 120, 250, 290, WOOD, 6) + rect(500, 140, 210, 250, PAPER, 2) + face(605, 250, 1, long_=True, grey=True, shirt='#7ab648') + big(215, 560, 'you, in the mirror', 28) + big(605, 460, 'a family photo', 28) + big(400, 70, 'hair, eyebrows, nose, ears, hands', 28)
save('setup.a5.0', b)
b = sheet(70, 110, 660, 400) + thin(290, 110, 290, 510, INK, 4) + thin(510, 110, 510, 510, INK, 4) + thin(70, 180, 730, 180, INK, 4) + big(180, 158, 'DNA', 30) + big(400, 158, 'MY LIFE', 30) + big(620, 158, 'BOTH', 30) + pencil(660, 470, -50)
save('setup.a5.1', head('Where does each feature go?') + b)

# ---------- experiment 1
need('flow.e1', [(''.join(moong(-50 + k * 25, (k % 2) * 16 - 8, .8) for k in range(5)), '5 moong'), (''.join(methi(-52 + k * 26, (k % 2) * 16 - 8, .8) for k in range(5)), '5 methi'), (''.join(must(-44 + k * 22, (k % 2) * 14 - 7, .9) for k in range(5)), '5 mustard'), (plate(0, 4, 76, 30), 'a steel plate'), (cotton(0, 0), 'cotton wool'), (spoon(-44, 20, -25, .55) + cup(46, 4, .8), 'a spoon and', 'a cup of water'), (''.join(rect(-50, -40 + k * 30, 64, 24, PAPER, 4) for k in range(3)) + pencil(36, 30, -60, s=.75), '3 paper labels', 'and a pencil'), (ruler(-62, -20, 8, 13), 'a ruler'), (lens(-16, -16, 30), 'a magnifying glass,', 'if you have one')])
save('setup.e1.0', hand(330, 420, 1.45) + moong(270, 400, 1.3) + methi(335, 372, 1.3) + must(388, 410, 1.3) + big(110, 330, 'moong', 30) + big(110, 420, 'methi', 30) + big(110, 510, 'mustard', 30) + ptr(165, 322, 250, 396) + ptr(160, 412, 318, 376) + ptr(180, 502, 380, 416) + big(620, 110, 'Make your guess', 30, RED))
b = plate(400, 330, 350, 190) + rows(190, 230, 78, 84, s=1.25) + tag(630, 230, 'moong') + tag(640, 314, 'methi') + tag(630, 398, 'mustard') + thin(190, 430, 268, 430, INK, 4) + thin(190, 421, 190, 439, INK, 4) + thin(268, 421, 268, 439, INK, 4)
save('setup.e1.1', head('Five of each kind, in rows, on wet cotton') + b + ptr(200, 540, 229, 432) + big(230, 568, 'a gap as wide as your finger', 25))
b = window(210, 70, 380, 250) + rect(-10, 400, 820, 220, WOOD, 0) + plate(400, 430, 220, 76) + rows(300, 396, 46, 32, s=.8)
save('setup.e1.2', b + foot('Bright light, but not in the hot afternoon sun'))
b = plate(400, 400, 330, 140) + rows(250, 340, 72, 56, s=1.1) + spoon(180, 190, -25, 1.2) + drop(170, 250, .9) + drop(190, 290, .7) + lens(500, 395, 62, 40)
save('setup.e1.3', head('Days 2 and 3: water, then look for a root') + b)
b = path('M-10,620 L-10,470 Q400,430 810,470 L810,620Z', '#f4f8fb') + s_q(330, 465, 1.3, 170) + ruler(440, 462, 12, 24, True) + big(560, 180, 'the top', 27) + dashed([(360, 214), (500, 214)], RED, 4) + big(640, 505, 'the cotton', 27) + lens(200, 200, 60, 125) + big(400, 560, 'Measure, then draw the first two leaves', 28)
save('setup.e1.4', head('Day 4') + b)
b = plate(400, 420, 370, 130) + ''.join(s_q(90 + j * 245 + k * 32, 440 - (k % 2) * 26, .62, 120) for j in range(3) for k in range(5)) + big(150, 250, 'moong', 27) + big(395, 250, 'methi', 27) + big(640, 250, 'mustard', 27)
save('setup.e1.5', head('First look inside one row, then at all three') + b + ar(290, 180, 505, 180) + ar(505, 180, 290, 180))
three = lambda a, b_, c: ''.join(rect(90, 110 + k * 145, 620, 120, PAPER, 18) + circ(150, 170 + k * 145, 30, f) + big(150, 181 + k * 145, str(k + 1), 30) + big(210, 182 + k * 145, s, 30, a='start') for k, (s, f) in enumerate(((a, '#f6c744'), (b_, '#8fd0c6'), (c, '#e58fb1'))))
save('setup.e1.6', head('Say or write three things') + three('What do I think now?', 'What did I see?', 'Why did it happen?'))

# ---------- experiment 2
HEAP = ''.join(chana(x, y, .62) for x, y in ((-44, 16), (-20, 20), (6, 18), (32, 20), (50, 14), (-30, -4), (-4, -4), (24, -4), (-14, -24), (12, -26)))
need('flow.e2', [(HEAP, 'kala chana from', 'one packet'), (bowl(-40, 0, .55) + bowl(48, 0, .55), 'two small bowls', 'of water'), (plate(0, 4, 78, 32) + cotton(0, -4, .7), 'a plate with', 'wet cotton'), (spoon(-50, 14, -20, .7), 'a spoon'), (ruler(-62, -20, 8, 13), 'a ruler'), (tag(0, -24, 'BIG') + tag(0, 26, 'SMALL'), '2 paper labels'), (lens(-16, -16, 30), 'a magnifying glass,', 'if you have one')])
b = ''.join(chana(150 + x * 1.1, 330 + y * 1.1, .8) for x, y in ((-60, 30), (-20, 40), (20, 34), (60, 30), (-40, 0), (0, 4), (40, 0), (-20, -30), (20, -30))) + sheet(330, 110, 420, 170) + sheet(330, 330, 420, 170) + ''.join(chana(390 + k * 72, 190, 1.4) + chana(390 + k * 72, 410, .8) for k in range(5)) + big(540, 262, 'the 5 biggest', 27) + big(540, 482, 'the 5 smallest', 27) + ar(240, 280, 320, 210) + ar(240, 350, 320, 410)
save('setup.e2.0', b + big(150, 440, 'one packet', 27))
b = bowl(220, 300, 2) + bowl(580, 300, 2) + ''.join(chana(160 + k * 30, 262 + (k % 2) * 14, .9) + chana(530 + k * 25, 264 + (k % 2) * 12, .55) for k in range(5)) + tag(220, 470, 'BIG', fs=28) + tag(580, 470, 'SMALL', fs=28)
save('setup.e2.1', head('Soak both for about 8 hours') + b)
b = plate(400, 330, 350, 180) + ''.join(chana(200 + k * 80, 265, 1.3) + chana(200 + k * 80, 385, .8) for k in range(5)) + tag(645, 265, 'BIG') + tag(645, 385, 'SMALL')
save('setup.e2.2', head('Two rows on one plate of wet cotton') + b + foot('by a window, out of the hot sun'))
save('setup.e2.3', head('Day 3: a spoon of water, then look for roots') + b + spoon(150, 160, -25, 1.1) + drop(140, 212, .8) + lens(440, 380, 62, 40))
b = ''.join(rect(50 + k * 240, 150, 220, 290, PAPER, 14) + big(160 + k * 240, 200, f'Day {k + 4}', 32) + spoon(130 + k * 240, 290, -25, .8) + drop(125 + k * 240, 350, .8) for k in range(3))
save('setup.e2.4', head('One spoon of water every day') + b + big(400, 510, 'The cotton is wet, and there is no puddle.', 27))
b = path('M-10,620 L-10,480 Q400,440 810,480 L810,620Z', '#f4f8fb') + ''.join(s_q(70 + k * 54, 475, .75, 190) for k in range(5)) + ''.join(s_q(500 + k * 54, 475, .75, 190) for k in range(5)) + ruler(352, 470, 11, 22, True) + tag(178, 545, 'BIG') + tag(608, 545, 'SMALL')
save('setup.e2.5', head('Day 7: measure all ten') + b + big(400, 130, 'from the cotton to the top of the shoot', 27))
b = rect(70, 120, 300, 360, PAPER, 10) + rect(430, 120, 300, 360, PAPER, 10) + big(220, 320, '?', 90, RED) + big(580, 320, '?', 90, RED) + big(220, 450, 'from a BIG seed', 26) + big(580, 450, 'from a SMALL seed', 26) + pencil(390, 560, -40)
save('setup.e2.6', head('Draw one leaf from each row') + b)

# ---------- project
TRIO = s_q(-44, 46, .5, 90) + s_q(0, 46, .5, 90) + s_q(44, 46, .5, 90)
need('flow.p1', [(TRIO, 'your seedlings'), (book(-8, 0, .66) + pencil(60, 20, -60, s=.7), 'a notebook', 'and a pencil'), (ruler(-62, -20, 8, 13), 'a ruler'), (el(0, 32, 84, 14, STEEL) + tcup(-54, 4, .52, False) + tcup(0, 4, .52, False) + tcup(54, 4, .52, False), '3 cups with a hole', 'below, on a plate'), (path('M-70,40 Q-40,-50 0,-46 Q44,-50 70,40Z', '#7a5236'), 'soil from', 'a flower pot'), (lens(-16, -16, 30), 'a magnifying glass,', 'if you have one')])
page = lambda x, y, w, h, n: sheet(x, y, w, h) + big(x + w / 2, y + 40, n, 26)
b = page(120, 90, 560, 430, 'Day 1, with the date') + ''.join(rect(150 + k * 175, 160, 150, 270, PAPER, 6) + big(225 + k * 175, 310, '?', 56, RED) + big(225 + k * 175, 470, n, 25) for k, n in enumerate(('moong', 'methi', 'mustard')))
save('setup.p1.0', b + pencil(690, 500, -60) + foot('Draw one of each and write how tall'))
b = path('M-10,620 L-10,480 Q400,440 810,480 L810,620Z', '#f4f8fb') + ''.join(s_q(x, 470, 1.1, 150) + ruler(x + 46, 466, 10, 20, True) for x in (150, 380, 610)) + big(400, 560, 'Has anything new come?', 28)
save('setup.p1.1', head('Day 3: measure again') + b)
b = ''.join(tcup(x, 400, 1.5) for x in (150, 400, 650)) + pencil(150, 330, -90, s=1.1) + s_q(400, 300, .95, 90) + ar(460, 250, 460, 320) + s_q(650, 335, .95, 90) + drop(735, 250, 1.1) + big(150, 540, '1. make a hole', 26) + big(400, 540, '2. root first', 26) + big(650, 540, '3. a little water', 26)
save('setup.p1.2', head('Day 5: into the soil') + b)
b = g(root(30) + stem(250, w=16) + lf(70, 30, -24, 0, -250) + lf(70, 30, -156, 0, -250), 340, 560) + lens(340, 270, 74, 40) + big(340, 282, '?', 48, RED) + ptr(560, 205, 400, 250) + big(640, 130, 'Look here,', 28) + big(640, 164, 'between the', 28) + big(640, 198, 'seed leaves', 28)
save('setup.p1.3', head('Day 7') + b)
b = ''.join(page(24 + k * 153, 170, 138, 230, f'Day {d}') + big(93 + k * 153, 320, '?', 52, RED) for k, d in enumerate((1, 3, 5, 7, 10)))
save('setup.p1.4', head('Day 10: all your pages, in order') + b + ar(60, 460, 740, 460))

# ---------- challenge and games
dots = lambda x, y, u, n=3: ''.join(dot(x + i * u, y + j * u, 7) for i in range(n) for j in range(n))
need('flow.c1', [(rect(-62, -62, 124, 124, PAPER, 2) + grid(-48, -48, 24), 'squared paper, or', 'a page of dots'), (pencil(-30, -30, 0) + pencil(-30, 2, 0, COL['C']) + pencil(-30, 34, 0, COL['A']), 'a pencil and', 'coloured pencils'), (face(0, -36, .6, shirt='#7ab648'), 'a partner')])
b = sheet(90, 130, 280, 320) + dots(150, 200, 80) + line([(150, 200), (230, 280), (310, 200)], 7) + pencil(330, 330, -50) + big(230, 500, 'your secret pattern', 27) + ar(400, 290, 480, 290) + book(620, 290, 1.5, False) + sheet(540, 330, 160, 60) + book(620, 280, 1.5, False) + big(620, 500, 'hidden under a book', 27)
save('setup.c1.0', head('Make a small pattern and hide it') + b)
b = sheet(60, 120, 320, 330) + big(220, 165, 'KEY', 30) + ''.join(blk(90, 186 + k * 62, 48, 50, c, 28) + big(160, 222 + k * 62, 'means ...', 27, a='start') for k, c in enumerate('ATCG')) + sheet(430, 120, 320, 150) + big(590, 165, 'CODE', 30) + big(590, 222, '...................', 34) + face(600, 375, .85, shirt='#7ab648') + ar(500, 290, 540, 325)
save('setup.c1.1', head('Give your partner only these two') + b + foot('The pattern stays hidden.'))
b = sheet(70, 130, 300, 330) + sheet(430, 130, 300, 330) + dots(140, 220, 80) + dots(500, 220, 80) + big(220, 512, 'yours', 28) + big(580, 512, "your partner's", 28) + big(400, 310, '?', 60, RED)
save('setup.c1.2', head('Put the two side by side') + b)
back = lambda x, y, w, h: rect(x, y, w, h, '#4fa39a', 8) + rect(x + 9, y + 9, w - 18, h - 18, 'none', 6)
b = sheet(50, 110, 400, 400) + big(250, 152, 'THE KEY', 29) + ''.join(big(72, 200 + k * 74, s, 24, a='start') + big(72, 230 + k * 74, t, 21, a='start') for k, (s, t) in enumerate((('Letter 1: body', 'A round, T long, C square, G triangle'), ('Letter 2: legs', 'A two, T four, C six, G none'), ('Letter 3: eyes', 'A one, T two, C three, G five'), ('Letter 4: extra', 'A wings, T tail, C horns, G spots')))) + ''.join(back(540 + k * 10, 180 - k * 8, 150, 200) for k in range(4))
save('setup.g1.0', b + big(630, 430, 'code cards,', 27) + big(630, 464, 'face down', 27))
b = word(60, 110, 'GTAC', 64, 74, 10, 40) + big(210, 226, 'one code card', 26) + sheet(420, 100, 330, 400) + poly([(585, 200), (500, 360), (670, 360)], '#8fd0c6') + pencil(640, 420, -50) + big(585, 540, 'the body is drawn', 26) + ''.join(blk(70, 270 + k * 66, 50, 50, c, 28) + big(136, 304 + k * 66, s, 26, a='start') for k, (c, s) in enumerate((('G', 'triangle body'), ('T', 'then the legs'), ('A', 'then the eyes'), ('C', 'then the extra'))))
save('setup.g1.1', head('Draw one letter at a time') + b)
b = ''.join(sheet(x, 110, 300, 330) + big(x + 150, 290, n, 27) + word(x + 52, 460, 'ATCG', 44, 50, 6, 28) for x, n in ((70, 'the first drawing'), (430, 'the second drawing')))
save('setup.g1.2', head('Same code, two drawings') + b + foot('What is the same? What is different?'))
save('setup.g2.0', ''.join(back(45 + c * 120, 40 + r * 128, 106, 116) for r in range(4) for c in range(6)) + foot('24 cards, face down, 4 rows of 6'))
b = rect(90, 110, 280, 370, PAPER, 14) + rect(430, 110, 280, 370, PAPER, 14) + big(230, 160, 'SEED', 30) + big(570, 160, 'PLANT', 30) + el(200, 270, 40, 32, '#4a2418', 12) + el(270, 310, 38, 30, '#4a2418', -18) + rail(570, 400, 570, 290, '#8a5a3a', 18) + ''.join(circ(x, y, r, LEAF) for x, y, r in ((520, 270, 38), (620, 270, 38), (570, 240, 48))) + big(230, 440, 'tamarind', 28) + big(570, 440, 'tamarind', 28)
save('setup.g2.1', head('A seed and the plant that grows from them', 30) + b + foot('A pair: keep both cards'))
save('setup.g2.2', head('Count your pairs') + ''.join(g(back(-50, -70, 100, 140), 130 + k * 130, 290, 1, 6) + g(back(-50, -70, 100, 140), 150 + k * 130, 300, 1, -4) + big(140 + k * 130, 440, str(k + 1), 32) for k in range(5)))

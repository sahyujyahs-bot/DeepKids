"""Code-drawn pictures for the lesson on the big groups of life, L5 (sci.classification.keys-and-kingdoms.L5).
python3 app/build/drawings_py/rw_keys_l5.py <out dir>   writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, circ, dot, el, line, poly, wrap
from l45_h4 import dashed, path, rect, thin
from l5_two_strands import TEAL, big

RED, BLUE, GREEN, YEL, GREY, PINK, SKY, STEEL, BROWN, PURP, WHITE, STRAW, WOOD = (
    '#d94a3a', '#2f7fbf', '#6fae45', '#f6c744', '#8f8f98', '#f4b9c6', '#cfe8f6', '#c9ced8', '#9a6a3f', '#9b7bc4', '#ffffff', '#f3dfae', '#d9b27c')
out = {}

def L(x, y, s, z=24, col=INK, a='middle'):  # a label of one or more lines, the first one at y
    return ''.join(big(x, y + i * (z + 4), t, z, col, a) for i, t in enumerate(s.split('\n')))
def ttl(s): return big(400, 50, s, 30)
def foot(s, y=572): return L(400, y, s, 24)
def ar(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="3" marker-end="url(#a)"/>'
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 2.5) + dot(x2, y2, 5)
def slip(x, y, w, h, s='', z=24, f=WHITE, r=4):
    n = s.count('\n') + 1
    return rect(x, y, w, h, f, r) + (L(x + w / 2, y + h / 2 + z * .36 - (n - 1) * (z + 4) / 2, s, z) if s else '')
def table(f=WOOD): return rect(-10, -10, 820, 620, f, 0)
def pencil(x, y, s=1, rot=-30, col=YEL):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-70, -9, 110, 18, col, 2) + poly([(40, -9), (40, 9), (68, 0)], '#f2d3a2') + rect(-84, -9, 14, 18, PINK, 3) + dot(65, 0, 3) + '</g>'
def g(x, y, s, body): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'

# ---- living beings; x, y is the middle of the foot
def mush(x, y, s=1, cap='#c98a55'):
    return g(x, y, s, path('M-11,0 L-9,-44 L9,-44 L11,0 Z', '#f6ead2') + path('M-42,-40 Q-40,-86 0,-88 Q40,-86 42,-40 Z', cap))
def tree_(x, y, s=1): return g(x, y, s, path('M-9,0 L-6,-60 L6,-60 L9,0 Z', BROWN) + circ(-24, -72, 26, GREEN) + circ(24, -72, 26, GREEN) + circ(0, -98, 30, GREEN))
def child(x, y, s=1, top=RED):
    return g(x, y, s, line([(-9, -28), (-9, 0)], 8) + line([(9, -28), (9, 0)], 8) + path('M-20,-26 L-14,-72 L14,-72 L20,-26 Z', top) + line([(-15, -66), (-30, -38)], 6, 'stroke="#8a5a3a"') + line([(15, -66), (30, -38)], 6, 'stroke="#8a5a3a"')
             + circ(0, -92, 20, '#a06b45') + path('M-21,-92 Q-22,-116 0,-116 Q22,-116 21,-92 Q0,-108 -21,-92 Z', '#2b2024') + dot(-7, -90, 2.6) + dot(7, -90, 2.6) + path('M-6,-82 Q0,-77 6,-82', w=2))
def fish(x, y, s=1, f='#5aa9d6'): return g(x, y, s, poly([(28, 0), (56, -20), (56, 20)], f) + el(0, 0, 36, 20, f) + dot(-20, -5, 3.5))
def brinjal(x, y, s=1): return g(x, y, s, el(0, 0, 22, 32, '#6b3f8f') + path('M-16,-26 Q0,-46 16,-26 Q0,-18 -16,-26 Z', GREEN) + line([(0, -38), (4, -52)], 5, 'stroke="#4c7a2c"'))
def goat(x, y, s=1):
    return g(x, y, s, ''.join(line([(a, -24), (a, 0)], 7) for a in (-28, -16, 18, 30)) + el(0, -38, 42, 20, '#d8c6ad') + path('M28,-46 L46,-78 L62,-70 L46,-36 Z', '#d8c6ad') + el(60, -72, 17, 10, '#d8c6ad', 20) + path('M48,-82 Q40,-98 30,-96', w=5) + dot(60, -75, 3) + line([(-40, -46), (-52, -56)], 5))
def banyan(x, y, s=1): return g(x, y, s, ''.join(line([(a, -70), (a, 0)], 5, 'stroke="#9a6a3f"') for a in (-60, -38, 40, 62)) + rect(-14, -74, 28, 74, BROWN, 3) + el(0, -92, 88, 36, GREEN))
def euglena(x, y, s=1): return g(x, y, s, path('M46,0 Q66,-16 80,0 T112,0', w=4) + path('M-58,0 Q-20,-30 46,-8 Q54,0 46,8 Q-20,30 -58,0 Z', '#9ccf6c') + ''.join(el(a, b, 8, 5, '#4f8f35') for a, b in ((-26, 2), (-6, -9), (-4, 9), (28, 3))) + circ(12, -1, 7, PURP) + dot(40, -3, 4, RED))
def bact(x, y, w=40, h=18, f='#a9d36f'): return f'<rect class="o" x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{h/2}" fill="{f}"/>'
def cow(x, y, s=1, f='#e9dcc8'): return g(x, y, s, ''.join(line([(a, -30), (a, 0)], 9) for a in (-46, -30, 28, 44)) + el(0, -52, 62, 28, f) + el(74, -70, 24, 16, f, 15) + path('M60,-84 Q56,-102 66,-104 M78,-86 Q84,-102 92,-98', w=5) + dot(76, -74, 3.5) + line([(-60, -62), (-72, -30)], 4))
def dolphin(x, y, s=1): return g(x, y, s, path('M-92,6 Q-70,-6 -58,-16 Q-10,-46 50,-12 L84,-30 L78,-4 L88,18 L52,4 Q0,26 -58,10 Z', '#9fb6c9') + path('M-6,-32 Q8,-60 26,-58 Q16,-40 22,-25 Z', '#9fb6c9') + path('M-30,14 Q-26,36 -8,42 Q-10,24 -6,15 Z', '#9fb6c9') + dot(-58, -4, 4))
def shark(x, y, s=1): return g(x, y, s, path('M-92,-4 Q-20,-44 52,-8 L82,-46 L78,-6 L90,24 L52,6 Q-20,30 -92,-4 Z', '#8a97a6') + path('M-14,-28 L10,-64 L18,-22 Z', '#8a97a6') + path('M-24,16 L-4,46 L4,14 Z', '#8a97a6') + ''.join(line([(a, -10), (a - 3, 8)], 3) for a in (-48, -40, -32)) + dot(-68, -10, 4))
def amoeba(x, y, s=1): return g(x, y, s, path('M-34,-8 Q-50,-30 -28,-28 Q-14,-26 -6,-36 Q10,-46 14,-24 Q40,-32 38,-8 Q34,4 44,16 Q40,32 18,20 Q4,38 -12,24 Q-36,34 -34,-8 Z', '#d6e39a') + circ(2, -2, 9, PURP))
def weed(x, y, s=1): return g(x, y, s, line([(0, 0), (-6, -40), (4, -84)], 6, 'stroke="#7a5a24"') + ''.join(el(a, b, 18, 7, '#a77d33', r) for a, b, r in ((-22, -20, 30), (18, -30, -30), (-22, -50, 30), (20, -60, -30), (-10, -80, 50), (18, -88, -50))) + circ(10, -14, 5, '#c89a45') + circ(-12, -38, 5, '#c89a45'))
def crab(x, y, s=1): return g(x, y, s, ''.join(line([(k * 24, -10 + j * 6), (k * 48, -18 + j * 14), (k * 54, 2 + j * 12)], 4) for k in (-1, 1) for j in (0, 1, 2)) + line([(-24, -22), (-44, -40)], 5) + line([(24, -22), (44, -40)], 5) + el(-48, -48, 13, 9, '#e07a4a', -40) + el(48, -48, 13, 9, '#e07a4a', 40) + el(0, -10, 34, 22, '#e07a4a') + dot(-9, -24, 4) + dot(9, -24, 4))
def elephant(x, y, s=1): return g(x, y, s, ''.join(rect(a, -26, 11, 26, '#a9adb8', 2) for a in (-30, -14, 8, 22)) + el(0, -42, 42, 26, '#a9adb8') + circ(40, -52, 19, '#a9adb8') + path('M52,-50 Q66,-30 56,-8', w=8, col='#a9adb8') + el(31, -52, 10, 15, '#bfc3cd') + dot(46, -56, 2.5))
def coral(x, y, s=1): return g(x, y, s, ''.join(line(p, 13, 'stroke="#e0806a"') for p in ([(0, 0), (0, -50)], [(0, -22), (-28, -48), (-30, -76)], [(0, -30), (26, -56), (30, -82)], [(0, -50), (-8, -84)], [(-28, -48), (-46, -62)])))
def fly(x, y, s=1): return g(x, y, s, el(-20, -12, 22, 15, '#f28c28', 30) + el(20, -12, 22, 15, '#f28c28', -30) + el(-15, 12, 15, 11, '#f6b04a', -30) + el(15, 12, 15, 11, '#f6b04a', 30) + el(0, 0, 4, 20, INK) + path('M-2,-18 Q-6,-32 -14,-34 M2,-18 Q6,-32 14,-34', w=2.5))
def moss(x, y, s=1): return g(x, y, s, ''.join(line([(a, 0), (a + b, -22 - c)], 5, 'stroke="#4f8f35"') for a, b, c in ((-40, -5, 4), (-28, 2, 12), (-16, -3, 6), (-4, 3, 14), (8, -2, 8), (20, 4, 12), (32, 2, 4))) + rect(-52, -4, 100, 14, '#b9a58c', 3))
def virus(x, y, r=18, f='#e88aa4'): return ''.join(line([(x + r * math.cos(t), y + r * math.sin(t)), (x + (r + 9) * math.cos(t), y + (r + 9) * math.sin(t))], 3) + dot(x + (r + 10) * math.cos(t), y + (r + 10) * math.sin(t), 3.5) for t in [k * math.pi / 4 for k in range(8)]) + circ(x, y, r, f)
def mito(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + el(0, 0, 30, 15, '#f2994a') + path('M-20,-4 Q-14,8 -8,-4 T4,-4 T16,-4', w=3) + '</g>'
def chloro(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + el(0, 0, 32, 18, '#5fae4a') + ''.join(rect(a, -6, 10, 12, '#2f7d32', 2) for a in (-20, -5, 10)) + '</g>'
def nuc(x, y, r): return circ(x, y, r, '#c9b3e6') + path(f'M{x-r*.5:.0f},{y} q{r*.25:.0f},{-r*.7:.0f} {r*.5:.0f},0 t{r*.5:.0f},0', w=4, col='#5b3a8a')
def loose(x, y, s=1): return g(x, y, s, path('M-50,0 C-60,-34 -20,-30 -16,-6 C-10,26 14,26 16,-4 C18,-34 56,-28 48,2 C40,28 -40,34 -50,0 Z', w=5, col='#5b3a8a'))

# ---- a family tree: node is a name or a pair of nodes; tips stand at the top
def tr(node, x0, x1, yt, step, w=8, col=BROWN, labs=None):
    tips = []
    def names(n): tips.append(n) if isinstance(n, str) else [names(k) for k in n]
    names(node); gap = (x1 - x0) / max(1, len(tips) - 1); pos = {n: (x0 + i * gap, yt) for i, n in enumerate(tips)}; segs = []; forks = []
    def go(n):
        if isinstance(n, str): return *pos[n], 0
        ks = [go(k) for k in n]; lev = max(k[2] for k in ks) + 1
        x = sum(k[0] for k in ks) / len(ks); y = yt + lev * step
        segs.extend([(x, y, k[0], k[1]) for k in ks]); forks.append((x, y)); return x, y, lev
    r = go(node); b = ''.join(line([(a, c), (e, f)], w, f'stroke="{col}"') for a, c, e, f in segs) + line([(r[0], r[1]), (r[0], r[1] + step * .5)], w, f'stroke="{col}"')
    return b, pos, forks, (r[0], r[1] + step * .5)
def row(x, y, s, ref=None, gap=44, z=30):
    b = ''
    for i, c in enumerate(s):
        if ref and ref[i] != c: b += rect(x + i * gap - 18, y - 29, 36, 39, YEL, 5)
        b += big(x + i * gap, y, c, z)
    return b
H, M, N = 'ACGTTAGCCATG', 'ACGTAAGCCGTG', 'ATGCTAACCGTT'
def nd(a, b): return sum(p != q for p, q in zip(a, b))
assert (nd(H, M), nd(H, N), nd(M, N)) == (2, 5, 5)

# ==== intro and cards
out['hook'] = child(400, 330, 1.9) + mush(150, 330, 1.5) + tree_(655, 330, 1.7) + L(150, 380, 'mushroom', 28) + L(400, 380, 'you', 28) + L(655, 380, 'neem tree', 28) + path('M170,410 Q280,480 385,410', w=5, col=TEAL) + path('M418,410 Q530,480 640,410', w=5, col=TEAL) + big(278, 482, '?', 44, TEAL) + big(530, 482, '?', 44, TEAL) + L(400, 548, 'Who is a closer relative of whom?', 30)
b, p, f, r = tr((('a', 'b'), ('c', 'd')), 130, 670, 190, 130)
out['expl.0'] = ttl('A family tree of four cousins') + b + ''.join(child(p[k][0], 190, .95, c) for k, c in zip('abcd', (RED, RED, BLUE, BLUE))) + ''.join(circ(x, y, 13, YEL) for x, y in f) + L(220, 388, 'their parent', 24) + L(580, 388, 'their parent', 24) + L(430, 470, 'grandparent of all four', 24, INK, 'start') + L(400, 560, 'Sisters and brothers meet at a parent,\ncousins further down.', 24)
out['expl.0'] = out['expl.0'].replace('their parent', 'a parent')
out['expl.0.0'] = ttl('Sorted by colour: all red') + el(400, 300, 340, 180, '#fbe3da') + circ(200, 300, 62, RED) + path('M200,240 L180,222 M200,240 L200,214 M200,240 L222,222', w=7, col='#4c7a2c') + L(200, 400, 'tomato') + circ(400, 300, 52, RED) + line([(400, 250), (400, 352)], 4) + ''.join(dot(a, c, 8) for a, c in ((378, 285), (422, 285), (376, 318), (424, 318))) + path('M370,258 Q400,222 430,258 Z', INK) + L(400, 400, 'ladybird') + ''.join(el(600 + 34 * math.cos(t), 292 + 34 * math.sin(t), 30, 22, RED, math.degrees(t)) for t in [k * 2 * math.pi / 5 - .6 for k in range(5)]) + line([(600, 292), (628, 240)], 7, f'stroke="{YEL}"') + L(600, 400, 'hibiscus')
b, p, f, r = tr((('m', 'f'), 'b'), 170, 620, 200, 120)
out['expl.0.1'] = ttl('How to read a family tree') + b + mush(170, 196, .95) + fish(395, 165, 1) + brinjal(620, 155, .95) + circ(*f[0], 14, YEL) + circ(*f[1], 14, YEL) + L(90, 236, 'mushroom', 24, INK, 'start').replace('x="90"', 'x="20"') + L(430, 222, 'fish', 24, INK, 'start') + L(645, 222, 'brinjal', 24, INK, 'start') + L(f[0][0] - 24, f[0][1] + 30, 'mushroom and fish\nmeet here', 24, TEAL, 'end') + L(f[1][0] + 30, f[1][1] + 14, 'the brinjal joins only here,\nfurther back in time', 24, TEAL, 'start') + ar(34, 575, 34, 445) + L(56, 490, 'later\n(today at\nthe top)', 23, INK, 'start')
out['expl.1.0'] = ttl('Two boxes, and someone who fits neither') + rect(40, 100, 330, 260, '#e7f1d8') + rect(430, 100, 330, 260, '#f8e3d2') + big(205, 140, 'Plants', 30) + big(595, 140, 'Animals', 30) + banyan(205, 306, 1.05) + goat(590, 300, 1.4) + L(205, 340, 'banyan: stays') + L(595, 340, 'goat: walks and eats') + euglena(385, 440, 1.7) + L(400, 520, 'Euglena: green, makes food from light, and swims.\n(Drawn thousands of times bigger than real.)', 24)
def acell(x, y, r, f=PINK): return circ(x, y, r, f) + nuc(x, y, r * .38) + mito(x - r * .6, y - r * .42, .55 * r / 100, 30) + mito(x + r * .55, y + r * .5, .55 * r / 100, -30) + mito(x - r * .3, y + r * .68, .55 * r / 100, 10)
def pcell(x, y, w, h): return rect(x - w / 2, y - h / 2, w, h, '#b98d4f', 14) + rect(x - w / 2 + 11, y - h / 2 + 11, w - 22, h - 22, '#e9f3cf', 10)
out['expl.2'] = ttl('Three cells, drawn to the same scale') + acell(170, 260, 118) + pcell(480, 260, 230, 230) + nuc(480, 250, 45) + mito(425, 185, .65, 20) + mito(545, 330, .65, -20) + chloro(415, 320, .75) + chloro(540, 185, .75) + bact(705, 260, 42, 18) + L(170, 420, 'a cow\'s cell') + L(480, 420, 'a coconut palm\'s cell') + L(700, 420, 'a curd\nbacterium') + L(330, 500, 'purple: the nucleus, with the genes inside', 24, '#5b3a8a') + L(330, 536, 'orange: mitochondria', 24, '#b3560f') + L(330, 572, 'green: the parts of a leaf that catch light', 24, '#2f7d32')
out['expl.2.0'] = ttl('One bacterium, drawn very large') + bact(400, 290, 520, 230, '#8fbf55') + bact(400, 290, 490, 200, '#dcefbf') + loose(400, 290, 1.7) + ''.join(dot(a, c, 5, '#b3560f') for a, c in ((210, 250), (230, 330), (270, 290), (560, 230), (590, 320), (540, 350), (300, 360), (280, 220), (500, 215), (480, 365))) + L(90, 110, 'wall', 26) + lead(110, 118, 190, 215) + L(400, 110, 'loose DNA, no bag round it', 26) + lead(400, 118, 400, 245) + L(560, 480, 'small dots: ribosomes', 26) + lead(560, 454, 540, 352) + L(190, 480, 'thin skin', 26) + lead(190, 454, 215, 372)
log = rect(50, 260, 700, 210, '#b9854f', 30) + el(715, 365, 38, 104, '#dcb07c') + el(715, 365, 20, 60, '#cf9e66')
def hyph(pts): return line(pts, 5, 'stroke="#fffdf5"')
web = ''.join(hyph(q) for q in ([(300, 262), (300, 320), (240, 370), (150, 390), (90, 440)], [(300, 320), (360, 380), (450, 400), (560, 440)], [(240, 370), (250, 440)], [(150, 390), (110, 340)], [(360, 380), (350, 450)], [(450, 400), (520, 340), (620, 320)], [(520, 340), (470, 300)], [(330, 350), (400, 310)], [(560, 440), (640, 420)], [(200, 380), (190, 310)]))
out['expl.3'] = ttl('A fungus living in a log (cut open)') + log + web + mush(300, 264, 1.5) + L(420, 150, 'mushroom: lets out spores', 24, INK, 'start') + lead(412, 144, 352, 172) + L(400, 520, 'white threads (hyphae): all through the wood, eating', 24) + lead(560, 496, 560, 440) + L(600, 240, 'wood', 24)
def tip(x, y): return path(f'M{x-60},{y} L{x-60},{y+150} M{x+0},{y}', w=1) + path(f'M{x-28},{y+190} L{x-28},{y+30} Q{x},{y-20} {x+28},{y+30} L{x+28},{y+190}', '#fffdf5')
def bits(x, y, pts, r=6, f='#7a4f22'): return ''.join(dot(x + a, y + c, r, f) for a, c in pts)
pt = ''
for i, (x, t) in enumerate(((140, '1. Juices go out'), (400, '2. Wood breaks up'), (660, '3. Thread soaks\nup the bits'))):
    pt += rect(x - 120, 100, 240, 350, '#c99a62', 10) + path(f'M{x-28},448 L{x-28},260 Q{x},205 {x+28},260 L{x+28},448', '#fffdf5') + L(x, 490, t, 24)
pt += ''.join(ar(a, c, e, h, BLUE) for a, c, e, h in ((140, 225, 140, 170), (115, 250, 70, 215), (165, 250, 210, 215))) + ''.join(rect(x - 90 + k * 64, 120, 54, 28, '#8a5a2b', 3) for x in (140,) for k in range(3))
pt += bits(400, 170, [(-80, -30), (-55, -10), (-30, -35), (-10, -15), (15, -38), (40, -12), (70, -30), (-70, 20), (-35, 22), (30, 18), (66, 14), (80, 50), (-84, 54)])
pt += bits(660, 170, [(-60, 60), (-30, 32), (0, 20), (32, 32), (62, 60)]) + ''.join(ar(a, c, e, h, TEAL) for a, c, e, h in ((605, 236, 640, 262), (715, 236, 680, 262), (660, 196, 660, 244))) + bits(660, 320, [(-8, 0), (9, 20), (-5, 45), (8, 70)])
out['expl.3.0'] = ttl('The tip of one thread, very much magnified') + pt + L(400, 572, 'blue arrows: digesting juice. brown dots: bits of wood', 23)
rows = [('neem tree', lambda y: tree_(110, y + 42, .72), 'cellulose', 'starch'), ('mushroom', lambda y: mush(110, y + 34, .9), 'chitin', 'glycogen'), ('crab', lambda y: crab(110, y + 24, .95), 'chitin', 'glycogen')]
b = ttl('What is it built of, and how is food stored?') + big(440, 120, 'tough stuff', 26) + big(660, 120, 'spare food', 26)
for i, (n, ic, a, c) in enumerate(rows):
    y = 200 + i * 130; b += rect(30, y - 62, 740, 120, '#fffaf0', 10) + ic(y) + big(260, y + 8, n, 26) + rect(360, y - 30, 160, 56, '#e7f1d8' if i == 0 else '#f9d9a8', 10) + big(440, y + 8, a, 26) + rect(580, y - 30, 160, 56, '#e7f1d8' if i == 0 else '#f9d9a8', 10) + big(660, y + 8, c, 26)
out['expl.4'] = b + L(400, 556, 'Same colour, same stuff.', 24)
def dropper(x, y): return rect(x - 9, y, 18, 60, '#e9eef2', 4) + el(x, y - 10, 14, 20, '#555a66') + poly([(x - 8, y + 60), (x + 8, y + 60), (x, y + 84)], '#e9eef2')
out['expl.4.0'] = ttl('One drop of iodine on each') + dropper(220, 100) + dropper(580, 100) + dot(220, 205, 8, '#9a5a1e') + dot(580, 205, 8, '#9a5a1e') + el(220, 330, 140, 84, '#c69a5a') + el(220, 326, 124, 70, '#f7ecc0') + el(220, 316, 42, 24, '#1d2347') + path('M500,420 Q510,372 540,368 L528,330 Q470,340 466,310 Q480,236 580,236 Q680,236 694,310 Q690,340 632,330 L620,368 Q650,372 660,420 Z', '#f6ead2') + el(580, 292, 40, 22, '#a8652a') + L(220, 470, 'cut potato: blue-black,\nso there is starch') + L(580, 470, 'slice of mushroom: stays\nbrown, so no starch')
out['expl.5'] = ttl('Sorted by family, not by who moves') + rect(20, 90, 240, 400, '#e7f1d8', 14) + rect(280, 90, 250, 400, '#f8e3d2', 14) + rect(550, 90, 230, 400, '#fffaf0', 14) + big(140, 130, 'Plants', 28) + big(405, 130, 'Animals', 28) + L(665, 130, 'Another branch', 26) + tree_(140, 310, 1.15) + L(140, 342, 'mango tree') + moss(140, 420, 1.1) + L(140, 466, 'moss') + coral(345, 260, 1) + L(345, 292, 'coral') + fly(465, 220, 1.2) + L(462, 292, 'butterfly') + child(405, 436, .95) + L(405, 472, 'you') + weed(665, 360, 2) + L(665, 410, 'Sargassum,\na brown seaweed') + L(400, 540, 'Sizes are not to scale.', 23)
out['expl.5.0'] = ttl('A plant cell and an animal cell') + pcell(210, 290, 300, 300) + nuc(215, 285, 48) + chloro(120, 215, .95) + chloro(300, 210, .95, 20) + chloro(125, 370, .95, -15) + chloro(300, 375, .95) + mito(210, 180, .85) + mito(215, 400, .85, 15) + acell(600, 290, 135) + L(210, 490, 'wall of cellulose (brown)\nand green chloroplasts') + L(600, 490, 'only a thin skin,\nno wall, nothing green') + L(400, 566, 'purple: nucleus. orange: mitochondria', 24, '#5b3a8a')
cols = {'A': '#e8593b', 'C': '#4aa3df', 'G': '#7ab648', 'T': '#f6c744'}
seq = 'ACGGTCATTGCA'
out['expl.6'] = ttl('A gene: a long thread with four kinds of links') + path('M0,250 Q60,230 90,250 L710,250 Q740,270 800,250', w=10, col='#4d4660') + ''.join(circ(97 + i * 55, 250, 22, cols[c]) + big(97 + i * 55, 330, c, 36) for i, c in enumerate(seq)) + L(400, 400, 'We write each kind of link as a letter.') + L(400, 450, 'These are 12 links. A real gene goes on like this\nfor hundreds or thousands of them.')
r1, r2 = 'ACGGTCATTG', 'ACGATCATTG'
out['expl.6.0'] = ttl('Copying the row, with one mistake') + L(60, 215, 'the row', 26, INK, 'start') + row(250, 215, r1, gap=52, z=36) + ''.join(ar(250 + i * 52, 235, 250 + i * 52, 300, GREY if i != 3 else RED) for i in range(10)) + L(60, 350, 'the copy', 26, INK, 'start') + row(250, 350, r2, r1, 52, 36) + L(406, 420, 'G was copied as A', 28, RED) + L(400, 510, 'The copy is copied in its turn, and the A goes along.')
p0, pa, pb = 'ACGTTAGC', 'ACATTAGT', 'GCGTCAGC'
out['expl.6.1'] = ttl('One group becomes two') + rect(215, 455, 370, 60, WHITE) + row(246, 496, p0) + L(400, 550, 'one group, one row of letters') + line([(400, 452), (400, 400), (210, 250)], 8, f'stroke="{BROWN}"') + line([(400, 400), (590, 250)], 8, f'stroke="{BROWN}"') + rect(20, 180, 365, 60, WHITE) + row(50, 221, pa, p0) + rect(415, 180, 365, 60, WHITE) + row(445, 221, pb, p0) + L(200, 130, 'group on the island') + L(600, 130, 'group that stayed') + ar(80, 440, 80, 280) + L(98, 370, 'time', 24, INK, 'start') + L(545, 400, 'yellow: letters that\nchanged on the way', 24, INK, 'start')
out['expl.7'] = ttl('The same gene in three beings (made-up letters)') + ''.join(ic + big(126, y + 10, n, 26, INK, 'start') for ic, y, n in ((child(75, 200, .8), 160, 'you'), (mush(75, 322, .85), 280, 'mushroom'), (tree_(75, 445, .7), 400, 'neem'))) + row(300, 172, H, gap=42) + row(300, 292, M, H, 42) + row(300, 412, N, H, 42) + L(400, 490, 'Yellow: not the same letter as in your row.') + L(400, 530, 'You and mushroom: 2. You and neem: 5.\nMushroom and neem: 5.')
b, p, f, r = tr((('h', 'm'), 'n'), 150, 630, 220, 125)
out['expl.7.0'] = ttl('The counts, drawn as a tree') + b + child(150, 216, .95) + mush(390, 214, 1) + tree_(630, 216, 1) + circ(*f[0], 14, YEL) + circ(*f[1], 14, YEL) + L(95, 250, 'you', 24, INK, 'end') + L(425, 250, 'mushroom', 24, INK, 'start') + L(660, 250, 'neem', 24, INK, 'start') + L(f[0][0] - 24, f[0][1] + 26, '2 letters differ:\njoin these first', 24, TEAL, 'end') + L(f[1][0] + 28, f[1][1] + 14, '5 letters differ:\njoin the neem lower down', 24, TEAL, 'start') + L(400, 572, 'Each yellow dot is an ancestor they shared.', 24)
out['expl.8'] = ttl('Who are closer relatives?') + shark(220, 190, 1.7) + L(220, 300, 'shark') + dolphin(580, 190, 1.7) + L(580, 300, 'dolphin') + cow(390, 500, 1.5) + L(390, 545, 'cow')
b, p, f, r = tr((('c', 'd'), 's'), 150, 640, 220, 120)
out['expl.8.0'] = ttl('What the genes say') + b + cow(145, 212, .95) + dolphin(395, 180, .95) + shark(640, 180, .95) + circ(*f[0], 14, YEL) + circ(*f[1], 14, YEL) + L(100, 252, 'cow', 24, INK, 'end') + L(425, 252, 'dolphin', 24, INK, 'start') + L(670, 252, 'shark', 24, INK, 'start') + L(f[0][0] - 24, f[0][1] + 30, 'cow and dolphin\nmeet here', 24, TEAL, 'end') + L(f[1][0] + 28, f[1][1] + 20, 'the shark joins\nonly here', 24, TEAL, 'start') + L(400, 572, 'A tree for these three only. Lengths are not to scale.', 23)
EU = (('Amoeba', ('Animals', 'Fungi')), ('Euglena', ('Plants', ('Malaria\nparasite', 'Brown\nsea-\nweeds'))))
PRO = ('Amoeba', 'Euglena', 'Malaria\nparasite', 'Brown\nsea-\nweeds')
def eut(x0, x1, yt, step, z=23, w=8):
    b, p, f, r = tr(EU, x0, x1, yt, step, w)
    return b, p, f, r
b, p, f, r = eut(64, 736, 226, 62)
def ring(x, y, rx, ry): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#eef4ff" stroke="{BLUE}" stroke-width="4" stroke-dasharray="9 7"/>'
def tips(p, y2, z=23): return ''.join((ring(x, y2 - 6, 54, 56) if n in PRO else rect(x - 48, y2 - 40, 96, 72, '#fbe7b2', 10)) + L(x, y2 + 4 - 13 * n.count('\n'), n, z) for n, (x, _) in p.items())
out['expl.9'] = ttl('Everyone whose cells have a nucleus') + b + tips(p, 168) + L(400, 555, 'Dotted rings: called protists. They sit on many branches.\n', 24) 
def cut(x, y): return line([(x - 24, y + 12), (x + 24, y - 12)], 7, f'stroke="{RED}"')
b1, p1, f1, r1_ = eut(50, 370, 190, 62, w=6); b2, p2, f2, r2_ = eut(430, 750, 190, 62, w=6)
def mid(p, n, fx, t=.35): x, y = p[n]; return x + (fx[0] - x) * t, y + (fx[1] - y) * t
fa = sorted(f2, key=lambda q: q[1])
out['expl.9.0'] = ttl('One cut, or many?') + b1 + b2 + ''.join(circ(x, y - 12, 13, YEL if n == 'Fungi' else WHITE) for n, (x, y) in p1.items()) + ''.join(circ(x, y - 12, 13, '#8fb7f0' if n in PRO else WHITE) for n, (x, y) in p2.items()) + L(p1['Fungi'][0], 150, 'fungi', 24) + L(590, 130, 'blue: protists', 24) + cut(*mid(p1, 'Fungi', (p1['Fungi'][0] - 27, 252), .5)) + cut(p2['Amoeba'][0] + 20, 250) + cut(p2['Euglena'][0] + 22, 250) + cut(*[(p2['Malaria\nparasite'][0] + p2['Brown\nsea-\nweeds'][0]) / 2 - 12, 278]) + L(210, 530, 'One red cut takes off all\nthe fungi and nobody else.') + L(590, 530, 'Even on this small tree,\nprotists need three cuts.')
D3 = ('Bacteria', ('Archaea', (('Animals', 'Fungi'), 'Plants')))
b, p, f, r = tr(D3, 100, 700, 230, 75, 10)
eub = rect(330, 110, 450, 130, '#fbe7d6', 14) + big(555, 145, 'Eukarya', 28)
out['expl.10'] = ttl('Three domains') + eub + b + ''.join(L(p[n][0], 208, n, 24) for n in ('Animals', 'Fungi', 'Plants')) + slip(25, 150, 150, 70, 'Bacteria', 28, '#dcefbf', 10) + slip(185, 150, 135, 70, 'Archaea', 26, '#cfe8f6', 10) + L(400, 590, '', 24) + L(560, 540, 'Archaea and Eukarya share a fork\nthat Bacteria are not on.', 24) 
ba, arc = 'ACGGTACCTGAT', 'GCGATCCTTGCA'
out['expl.10.0'] = ttl('Alike to look at, different letters') + circ(220, 200, 105, WHITE) + circ(580, 200, 105, WHITE) + ''.join(bact(c + a, 200 + e, 62, 26, '#b9c99a') for c in (220, 580) for a, e in ((-40, -36), (38, -14), (-26, 24), (34, 50))) + L(220, 340, 'bacteria') + L(580, 340, 'archaea') + big(50, 420, 'bacteria', 26, INK, 'start') + big(50, 490, 'archaea', 26, INK, 'start') + row(220, 420, ba, gap=46) + row(220, 490, arc, ba, 46) + L(400, 550, 'yellow: the letter is different')
out['expl.11'] = ttl('Who makes a salt pan pink?') + rect(0, 330, 800, 270, '#d9c39a', 0) + poly([(60, 560), (140, 350), (520, 350), (560, 560)], '#f2a9b8') + line([(300, 350), (290, 560)], 8, 'stroke="#c9ad7c"') + line([(104, 445), (540, 445)], 8, 'stroke="#c9ad7c"') + poly([(600, 540), (690, 430), (780, 540)], WHITE) + L(690, 575, 'heap of salt') + L(300, 592, 'pink water') + circ(560, 195, 125, WHITE) + ''.join(bact(560 + a, 195 + c, 44, 17, '#e58aa0') for a, c in ((-60, -50), (20, -70), (60, -10), (-20, 0), (-70, 40), (20, 60))) + circ(-30 + 530, 250, 0, RED) + circ(595, 235, 20, '#f08a3c') + lead(460, 275, 400, 395) + L(200, 130, 'one drop, magnified:\npink rods: archaea\norange: an alga', 24)
out['expl.12'] = ttl('The mitochondria in one of your cells') + circ(230, 300, 190, PINK) + nuc(215, 290, 66) + ''.join(mito(a, c, 1, r) for a, c, r in ((110, 210, -40), (330, 190, 30), (360, 320, 80), (130, 400, 30), (270, 430, -20), (80, 300, 90))) + L(215, 385, 'nucleus') + el(600, 300, 150, 92, '#f2994a') + el(600, 300, 128, 72, '#fbd0a0') + path('M495,300 Q515,240 530,290 T570,290 T610,290 T650,290 T700,290', w=5) + circ(600, 338, 18, 'none').replace('fill="none"', 'fill="none" style="stroke:#5b3a8a;stroke-width:6"') + lead(600, 455, 600, 358) + L(600, 482, 'their own ring of DNA', 24, '#5b3a8a') + L(600, 170, 'one mitochondrion,\ndrawn larger') + dashed([(385, 300), (455, 260)]) + dashed([(372, 348), (470, 350)])
b = ttl('How bacteria became mitochondria')
for i, (x, t) in enumerate(((140, '1. Two separate\ncells'), (400, '2. One lives inside\nthe other'), (660, '3. Very much later:\none cell'))):
    b += circ(x + (14 if i == 0 else 0), 290, 92 if i else 78, '#e6ecd0' if i < 2 else PINK) + L(x, 455, t, 24)
b += loose(166, 290, .7) + bact(50, 180, 62, 30, '#f2994a') + L(130, 140, 'bacterium', 24) + loose(385, 250, .7) + bact(430, 335, 62, 30, '#f2994a') + nuc(655, 270, 36) + mito(610, 340, .8, 20) + mito(705, 335, .8, -30) + mito(700, 225, .8, 30) + ar(244, 290, 298, 290) + ar(502, 290, 558, 290) + L(660, 150, 'mitochondria', 24) + lead(660, 158, 698, 218)
out['expl.12.0'] = b + L(400, 560, 'Sizes are not to scale.', 23)
def leafcell(num=False):
    b = pcell(400, 300, 420, 340) + nuc(390, 290, 62) + chloro(265, 205, 1.3, 15) + chloro(530, 220, 1.3, -20) + chloro(275, 400, 1.3, -10) + mito(520, 395, 1.1, 20) + mito(400, 180, 1, 5) + mito(390, 420, 1, -8)
    if num: return b + lead(105, 290, 335, 290) + circ(85, 290, 27, YEL) + big(85, 301, '1', 32) + lead(695, 395, 545, 395) + circ(715, 395, 27, YEL) + big(715, 406, '2', 32) + lead(695, 205, 560, 215) + circ(715, 205, 27, YEL) + big(715, 216, '3', 32)
    return b
out['expl.12.1'] = ttl('One neem leaf cell, three lines of ancestors') + leafcell() + L(95, 262, 'nucleus:\nthe cell\'s\nown line', 24) + lead(150, 290, 335, 290) + L(700, 440, 'mitochondria:\nfrom bacteria', 24) + lead(690, 412, 548, 398) + L(700, 130, 'chloroplasts:\nfrom cyano-\nbacteria', 24) + lead(660, 205, 565, 212) + L(400, 530, 'Each of the three has DNA of its own.', 26)
DB = (('Cyano-\nbacteria', 'Other\nbacteria'), ('Archaea', (('Animals', 'Fungi'), 'Plants')))
def join(labels=True, lines=True, dots=True):
    b, p, f, r = tr(DB, 80, 720, 190, 74, 9)
    fo = {tuple(map(round, q)) for q in f}; ys = sorted(f, key=lambda q: q[1]); eu = ys[2] if len(ys) > 2 else ys[-1]
    o = b + ''.join(L(x, y - 44 if '\n' in n else y - 18, n, 23) for n, (x, y) in p.items())
    return o, p, f, r
b, p, f, r = join()
fk = {round(y): (x, y) for x, y in f}
bac = [q for q in f if q[0] < 250][0]; euk = [q for q in f if q[0] > 450 and q[1] > 300][0]
def red(): return path(f'M{bac[0]+18:.0f},{(190+bac[1])/2:.0f} Q330,420 {euk[0]-20:.0f},{euk[1]+14:.0f}', w=8, col=RED)
def grn(): return path(f'M{p["Cyano-"+chr(10)+"bacteria"][0]+8:.0f},206 Q400,290 {p["Plants"][0]-34:.0f},262', w=8, col='#2f9e44')
dd = dashed([(118, 236), (170, 236)], BLUE, 5) + dashed([(204, 200), (334, 200)], BLUE, 5)
out['expl.13'] = ttl('A tree with lines running across it') + b + dd + red() + grn() + line([(30, 545), (90, 545)], 8, f'stroke="{RED}"') + L(100, 553, 'became mitochondria', 23, INK, 'start') + line([(400, 545), (460, 545)], 8, 'stroke="#2f9e44"') + L(470, 553, 'became chloroplasts', 23, INK, 'start') + dashed([(30, 582), (90, 582)], BLUE, 5) + L(100, 590, 'single genes passed to a neighbour', 23, INK, 'start')
ta, pa_, fa_, ra_ = tr(('Bacteria', ('Archaea', 'Eukarya')), 62, 272, 220, 110, 9); tb, pb_, fb_, rb_ = tr(('Bacteria', ('Other\narchaea', ('New\narchaea', 'Eukarya'))), 390, 732, 220, 75, 9)
out['expl.14'] = ttl('Where does our branch join?') + rect(8, 80, 318, 430, '#fffaf0') + rect(334, 80, 458, 430, '#fffaf0') + ta + tb + ''.join(L(x, 194, n, 23, RED if n == 'Eukarya' else INK) for n, (x, y) in pa_.items()) + ''.join(L(x, 194 - (28 if '\n' in n else 0), n, 23, RED if n == 'Eukarya' else INK) for n, (x, y) in pb_.items()) + big(167, 122, 'Three domains', 27) + big(562, 122, 'Two domains', 27) + L(167, 548, 'Eukarya beside\nthe archaea') + L(562, 548, 'Eukarya inside the archaea') + L(562, 582, 'Red: us, and everyone with a nucleus', 23, RED)
SIX = ('Bacteria', ('Archaea', ('Protists*', ('Plants', ('Fungi', 'Animals')))))
t6, p6, f6, r6 = tr(SIX, 130, 720, 400, 30, 7); xs = [130 + i * 118 for i in range(6)]
def br(i, j, y, s, f): return rect(xs[i] - 54, y, (xs[j] - xs[i]) + 108, 46, f, 8) + big((xs[i] + xs[j]) / 2, y + 32, s, 23)
out['expl.15'] = ttl('The same tree, cut up in two ways') + L(20, 98, '1969: five kingdoms', 24, INK, 'start') + br(0, 1, 112, 'Monera', '#f9d9a8') + br(2, 2, 112, 'Protists', '#f9d9a8') + br(3, 3, 112, 'Plants', '#f9d9a8') + br(4, 4, 112, 'Fungi', '#f9d9a8') + br(5, 5, 112, 'Animals', '#f9d9a8') + L(20, 212, '1990: three domains', 24, INK, 'start') + br(0, 0, 226, 'Bacteria', '#cfe8f6') + br(1, 1, 226, 'Archaea', '#cfe8f6') + br(2, 5, 226, 'Eukarya', '#cfe8f6') + t6 + ''.join(L(x, 384, n, 23) for n, (x, y) in p6.items()) + thin(20, 300, 780, 300, GREY, 2) + L(20, 336, 'The tree itself', 24, INK, 'start') + L(330, 560, '* Protists are really on several\nbranches, drawn as one here.', 23, INK, 'start')
b = ttl('Most branches are microbes'); cx, cy = 400, 520
for k in range(64):
    t = math.radians(-82 + k * 164 / 63); grp = 0 if k < 44 else 1 if k < 56 else 2; c = (GREEN, BLUE, RED)[grp]; gm = math.radians((-28, 40, 66)[grp] + (k - (21, 50, 60)[grp]) * .9)
    b += path(f'M{cx},{cy} L{cx+150*math.sin(gm):.0f},{cy-150*math.cos(gm):.0f} L{cx+300*math.sin(t):.0f},{cy-300*math.cos(t):.0f}', w=3.5, col=c)
out['expl.16'] = b + L(150, 130, 'green: bacteria', 26, '#4c7a2c') + L(600, 130, 'blue: archaea', 26, BLUE) + mush(725, 330, .5) + tree_(765, 400, .5) + elephant(732, 470, .55) + L(655, 500, '', 20) + L(560, 560, 'red: animals, plants, fungi and protists', 24, RED) + L(150, 560, 'the first cells', 24) + lead(240, 552, 390, 524)
xs2 = [50 + i * 20 for i in range(36)]
out['expl.16.0'] = ttl('3,500 million years of life on one line') + rect(50, 220, 700, 90, '#cfe3b0', 0) + rect(630, 220, 120, 90, '#f6b0a0', 0) + ''.join(thin(x, 220, x, 310, INK, 1.5) for x in xs2) + L(50, 190, 'first cells', 26, INK, 'start') + L(750, 190, 'today', 26, INK, 'end') + L(320, 370, 'only microbes, and a few simple\nbeings of more cells: 29 parts', 26) + L(680, 370, 'animals:\n6 parts', 26, RED) + ar(320, 342, 320, 314) + ar(690, 342, 690, 314) + L(400, 500, 'One part is 100 million years.', 26)
wt = [('plants', 450, GREEN), ('bacteria', 70, '#b5c94c'), ('fungi', 12, '#c98a55'), ('archaea', 7, BLUE), ('protists', 4, PURP), ('animals', 2, RED)]
out['expl.17'] = ttl('Billions of tonnes of carbon in each group') + ''.join(L(150, 138 + i * 72, n, 26, INK, 'end') + rect(165, 108 + i * 72, max(2, v), 44, c, 0) + big(180 + v, 140 + i * 72, str(v), 28, INK, 'start') for i, (n, v, c) in enumerate(wt)) + L(400, 572, 'The lengths are true: the bar for plants is 225 times as long as the one for animals.', 20).replace('font-size:20px', 'font-size:23px').replace('the one for animals', 'animals')
out['expl.17'] = out['expl.17'].replace('The lengths are true: the bar for plants is 225 times as long as animals.', 'Plants weigh 225 times as much as all animals.')
b, p, f, r = tr(('Bacteria', ('Archaea', 'Eukarya')), 250, 550, 250, 95, 10)
out['expl.18'] = ttl('Viruses are not on the tree') + b + ''.join(L(x, 226, n, 24) for n, (x, y) in p.items()) + ''.join(virus(a, c, 22, k) for a, c, k in ((90, 180, '#e88aa4'), (130, 360, '#b79ae0'), (80, 500, '#8fc3e8'), (700, 170, '#f2b45a'), (720, 340, '#e88aa4'), (660, 490, '#9fd08a'))) + L(400, 560, 'Viruses, in many kinds, drawn much too large', 24)
out['expl.18.0'] = ttl('Has ribosomes, has none') + bact(230, 290, 370, 200, '#dcefbf') + loose(230, 285, 1.2) + ''.join(dot(230 + a, 290 + c, 8, '#b3560f') for a, c in ((-130, -20), (-110, 40), (-80, -60), (-30, 70), (30, -75), (90, -55), (120, 20), (70, 66), (-60, 60), (130, -25))) + path('M560,290 m-10,0', w=1) + virus(620, 290, 62, '#f7c6d2') + path('M588,290 q10,-34 22,0 t22,0 t22,0', w=5, col='#5b3a8a') + L(230, 450, 'a bacterium: brown dots\nare ribosomes') + L(620, 450, 'a virus: genes in a coat,\nno ribosomes') + L(400, 555, 'Viruses are really much smaller than bacteria.', 24)
wall = lambda *q: ''.join(line(k, 12, f'stroke="{BROWN}"') for k in q)
def maze(sl): return rect(90, 90, 620, 400, '#f6efdc', 4) + sl + wall([(90, 90), (710, 90), (710, 490), (90, 490), (90, 90)], [(240, 90), (240, 360)], [(400, 490), (400, 220)], [(560, 90), (560, 360)], [(240, 220), (320, 220)], [(560, 360), (640, 360)])
def oats(x, y): return ''.join(el(x + a, y + c, 11, 6, '#e8d3a0', r) for a, c, r in ((-14, 0, 20), (10, -8, -30), (4, 10, 40), (-4, -12, 0), (20, 8, 60)))
pathy = line([(165, 420), (320, 420), (320, 300), (345, 160), (455, 160), (480, 300), (480, 420), (640, 425)], 22, 'stroke="#f2c21a"')
out['expl.19'] = ttl('After some hours in the maze') + maze(pathy) + oats(160, 420) + oats(645, 425) + L(160, 465, 'oats') + L(645, 465, 'oats') + L(400, 540, 'Yellow: the slime mould, one single cell.\nThe dead ends are empty again.', 24)
# ==== flashcards
out['term.2'] = out['expl.10']
out['term.13'] = ttl('A row of letters') + rect(40, 210, 720, 100, WHITE) + row(75, 272, 'ACGTTAGCCATGCAAT', gap=43, z=34) + L(400, 380, 'These are only 16 letters.\nA real gene has hundreds or thousands.', 26)
# ==== worksheets
b, p, f, r = tr(DB[1] and ('1', ('2', (('A', 'B'), 'C'))), 110, 690, 190, 72, 10)
out['ws.ws-stretch.10'] = b + ''.join(circ(p[n][0], 160, 30, YEL if n in '12' else '#cfe8f6') + big(p[n][0], 171, n, 32) for n in '12ABC') + rect(360, 70, 380, 130, 'none', 20).replace('fill="none"', 'fill="none" stroke-dasharray="10 8"') + circ(560, 70, 30, YEL) + big(560, 81, '3', 32) + L(400, 570, 'Time goes up. Each fork is an ancestor.', 24)
out['ws.ws-challenge.14'] = ttl('A leaf cell') + leafcell(True)
# ==== the story
def shell(x, y, lean=-14): return path(f'M{x-28},{y-28} Q{x-26},{y} {x},{y} Q{x+26},{y} {x+28},{y-28} Z', '#7a4f2a') + path(f'M{x},{y-28} Q{x},{y-60} {x+lean},{y-84}', w=5, col='#4f8f35') + el(x + lean - 16, y - 86, 17, 9, GREEN, 25) + el(x + lean + 14, y - 94, 17, 9, GREEN, -20)
def desk(x, y, w): return rect(x, y, w, 20, BROWN, 3) + rect(x + 14, y + 20, 14, 130, BROWN, 0) + rect(x + w - 28, y + 20, 14, 130, BROWN, 0)
def snail(x, y, s=1): return g(x, y, s, path('M-30,0 Q-34,-10 -20,-10 L24,-10 Q36,-12 34,-26 L42,-26 Q44,0 26,0 Z', '#c8ab83') + circ(-4, -22, 20, '#a8703e') + path('M-4,-22 m-10,0 a10,10 0 1 1 10,10', w=4) + line([(36, -26), (34, -38)], 3) + line([(42, -26), (46, -38)], 3))
out['story.3'] = rect(0, 0, 800, 600, '#e8dcc2', 0) + rect(0, 500, 800, 100, '#b79a72', 0) + rect(40, 60, 150, 170, '#d4ecf7', 2) + ''.join(line([(40 + k, 60), (40 + k, 230)], 6) for k in (30, 60, 90, 120)) + rect(215, 150, 190, 64, WHITE, 3) + big(310, 192, 'PLANTS', 32) + rect(520, 150, 200, 64, WHITE, 3) + big(620, 192, 'ANIMALS', 32) + desk(30, 400, 400) + ''.join(shell(75 + i * 62, 400) for i in range(6)) + desk(480, 400, 290) + rect(570, 290, 120, 110, '#e3f1f7', 12) + rect(566, 278, 128, 18, STEEL, 5) + snail(610, 394, .75) + snail(655, 360, .7)
def bag(x, y, w, h): return rect(x, y, w, h, '#f7f1de', 34) + ''.join(line([(x + 30 + (k * 53) % (w - 80), y + 24 + (k * 37) % (h - 50)), (x + 66 + (k * 53) % (w - 80), y + 14 + (k * 37) % (h - 50))], 4, 'stroke="#e3cf95"') for k in range(34))
def buttons(x, y): return line([(x - 24, y - 18), (x + 24, y + 18)], 4) + line([(x - 24, y + 18), (x + 24, y - 18)], 4) + ''.join(rect(x + a - 4, y + c, 8, 12, '#efe9dc', 3) + el(x + a, y + c, 11, 8, '#8d8c92') for a, c in ((-16, 2), (0, 8), (15, 0), (-7, -12), (9, -13)))
def cross(x, y): return line([(x - 24, y - 18), (x + 24, y + 18)], 4) + line([(x - 24, y + 18), (x + 24, y - 18)], 4)
out['story.5'] = rect(0, 0, 800, 600, '#6d5a48', 0) + rect(0, 490, 800, 110, '#a88a63', 0) + bag(120, 250, 560, 250) + ''.join(buttons(a, c) for a, c in ((210, 320), (350, 420), (430, 310), (540, 420), (610, 320))) + cross(260, 440) + cross(330, 300) + cross(640, 440) + path('M0,0 L800,0 L800,150 Q700,190 600,150 T400,150 T200,150 T0,150 Z', '#c0563f') + rect(0, 0, 800, 40, BROWN, 0) + rect(710, 420, 60, 80, STEEL, 4)
# ==== the steps
def head(s, z=30): return big(400, 52, s, z)
def nb(x, y, w, h, t, n=3, z=28): return rect(x, y, w, h, WHITE, 6) + line([(x + 46, y), (x + 46, y + h)], 3, f'stroke="{PINK}"') + L(x + 62, y + 48, t, z, INK, 'start') + ''.join(thin(x + 62, y + 48 + (i + 1) * (h - 70) / (n + .5), x + w - 24, y + 48 + (i + 1) * (h - 70) / (n + .5), '#a9b6c9', 2.5) for i in range(n))
def boxes(t, names, yy=130, hh=330):
    n = len(names); w = 700 / n; z = 28 if n < 4 else 24
    return rect(30, 70, 740, 470, WHITE, 6) + big(400, 116, t, 34) + ''.join(rect(50 + i * w + 5, yy + 10, w - 10, hh + 50, c, 8) + big(50 + i * w + w / 2, yy + 48, s, z) for i, (s, c) in enumerate(names))
TEN = ['plant in a pot', 'coriander', 'ant', 'gecko', 'me', 'curd bacteria', 'yeast in bread', 'mushroom', 'mould on a\nlemon', 'green film in\na saucer']
def ten(): return ''.join(slip(40 + (i % 3) * 245, 80 + (i // 3) * 118, 228, 94, s, 26) for i, s in enumerate(TEN))
out['setup.a1.0'] = table() + ten() + pencil(560, 500, 1.6)
AP = [('Plants', '#eef6e0'), ('Animals', '#fbeadd')]
out['setup.a1.1'] = table() + boxes('', AP, 80, 350).replace('<text', '<text') + ''.join(slip(300 + k * 8, 480 + k * 6, 190, 70, 'mushroom' if k == 3 else '', 26) for k in range(4)) 
out['setup.a1.2'] = table() + nb(110, 70, 580, 440, 'My questions', 6, 32) + pencil(620, 490, 1.5)
TW = ['human', 'gecko', 'sponge', 'coconut\npalm', 'moss', 'mushroom', 'yeast', 'amoeba', 'Euglena', 'brown\nseaweed', 'curd\nbacterium', 'methane-\nmaker']
out['setup.a2.0'] = table() + ''.join(slip(36 + (i % 4) * 186, 70 + (i // 4) * 165, 170, 124, s, 28) for i, s in enumerate(TW))
out['setup.a2.1'] = table() + boxes('1866', [('Plants', '#eef6e0'), ('Animals', '#fbeadd'), ('Protists', '#e6eefb')])
out['setup.a2.2'] = table() + boxes('1969', [('Monera', '#f4ecd8'), ('Protists', '#e6eefb'), ('Fungi', '#f3e2cf'), ('Plants', '#eef6e0'), ('Animals', '#fbeadd')])
out['setup.a2.3'] = table() + rect(30, 50, 740, 510, WHITE, 6) + big(400, 96, 'Today', 34) + rect(50, 120, 150, 420, '#eef6e0') + big(125, 160, 'Bacteria', 26) + rect(212, 120, 150, 420, '#dff0f8') + big(287, 160, 'Archaea', 26) + rect(374, 120, 378, 420, '#fdf3e4') + big(563, 160, 'Eukarya', 28) + ''.join(rect(388 + (i % 2) * 180, 180 + (i // 2) * 178, 170, 166, c, 20) + L(473 + (i % 2) * 180, 220 + (i // 2) * 178, s, 24) for i, (s, c) in enumerate((('Animals', '#fbeadd'), ('Fungi', '#f3e2cf'), ('Plants', '#eef6e0'), ('Other\nbranches', '#e6eefb'))))
def grid(x, y, ws, hs, heads, first=(), z=23, hh=44, f=WHITE):
    b = ''; cy = y
    for r in range(len(hs)):
        cx = x
        for c, w in enumerate(ws):
            s = heads[c] if r == 0 else (first[r - 1] if c == 0 and r - 1 < len(first) else '')
            b += f'<rect x="{cx}" y="{cy}" width="{w}" height="{hs[r]}" fill="{"#fbe7b2" if r == 0 else f}" stroke="{INK}" stroke-width="2.5"/>' + (L(cx + w / 2, cy + hs[r] / 2 + 8 - (14 if '\n' in s else 0), s, z) if s else ''); cx += w
        cy += hs[r]
    return b
out['setup.a2.4'] = grid(20, 20, [220, 105, 105, 105, 105, 120], [50] + [42] * 12, ['Who', '1735', '1866', '1969', 'Today', 'Moves'], [t.replace('-\n', '-').replace('\n', ' ') for t in TW])
KB = rect(190, 60, 420, 76, '#fbe7b2', 10) + big(400, 108, 'Do the cells have a nucleus?', 26) + ar(300, 138, 200, 228) + ar(500, 138, 600, 228) + big(215, 180, 'yes', 28, TEAL) + big(590, 180, 'no', 28, RED)
def eb(x, y, w=200, h=70): return f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fffdf5" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>' + big(x, y + 46, '?', 34, GREY)
out['setup.a3.0'] = table() + rect(40, 30, 720, 540, WHITE, 6) + KB + eb(195, 236) + eb(605, 236) + ''.join(ar(a, 308, c, 390) for a, c in ((160, 130), (230, 300), (570, 510), (640, 680))) + ''.join(eb(c, 398, 140, 60) for c in (130, 300, 510, 680))
def cardb(x, y, w, h, t, z=24): return rect(x + 8, y + 8, w, h, '#e9d9b6', 12) + rect(x, y, w, h, WHITE, 12) + L(x + w / 2, y + 44, t, z)
out['setup.a3.1'] = table() + rect(20, 30, 450, 540, WHITE, 6) + rect(165, 60, 160, 56, '#fbe7b2', 10) + big(245, 98, 'nucleus?', 26) + ar(200, 118, 150, 168) + ar(290, 118, 340, 168) + L(140, 146, 'yes', 24, TEAL) + L(350, 146, 'no', 24, RED) + eb(140, 176, 130, 62) + eb(350, 176, 130, 62) + L(245, 330, 'Your key: start at the top,\nfollow the lines') + cardb(500, 120, 270, 250, 'Clues on a card:\nnucleus?\none cell or many?\nwall?\nfood?', 26) + L(635, 430, 'Use only what\nthe card says.')
out['setup.a3.2'] = table() + ''.join(cardb(30 + i * 255, 70, 230, 290, n, 28) for i, n in enumerate(('Euglena', 'Brown\nseaweed', 'Lichen'))) + euglena(125, 260, 1.1) + weed(400, 335, 1.5) + rect(620, 190, 70, 150, BROWN, 4) + ''.join(el(a, c, rx, 13, '#b9c9ae') for a, c, rx in ((645, 220, 18), (668, 262, 16), (642, 305, 17))) + L(400, 440, 'Where does your key send each of them?', 28) + rect(330, 480, 110, 52, PINK, 10) + L(460, 514, 'eraser', 24, INK, 'start')
out['setup.a4.0'] = table() + ''.join(slip(x, y, 180, 70, s, 28) for x, y, s in ((40, 80, 'fungi'), (230, 190, 'animals'), (50, 280, 'archaea'), (240, 380, 'plants'), (40, 470, 'protists'), (250, 60, 'bacteria'))) + rect(470, 50, 300, 500, WHITE, 6) + ''.join(big(500, 120 + i * 72, f'{i+1}.', 30, INK, 'start') + thin(545, 122 + i * 72, 745, 122 + i * 72, '#a9b6c9', 3) for i in range(6)) + L(620, 84, 'heaviest first', 23)
def ruler(x, y, cm, px, h=46, every=5): return rect(x, y, cm * px, h, '#f4dd8f', 3) + ''.join(thin(x + i * px, y, x + i * px, y + (20 if i % every == 0 else 11), INK, 2) + (big(x + i * px, y + 41, str(i), 23) if i % every == 0 and 0 < i < cm else '') for i in range(cm + 1))
out['setup.a4.1'] = table() + rect(70, 210, 340, 44, WHITE, 0) + rect(390, 210, 270, 44, WHITE, 0) + rect(376, 200, 40, 64, '#f2e6b0aa', 2) + L(396, 180, 'tape') + ruler(70, 300, 30, 10.7) + L(230, 390, '30 cm ruler') + ar(360, 130, 74, 130) + ar(370, 130, 656, 130) + big(365, 110, '55 cm in all', 30) + L(400, 450, 'The strip is 3 cm wide.\n1 mm of it is 1 billion tonnes.', 26) + L(400, 545, 'Mark each group yourself, one after the other.', 24)
out['setup.a4.2'] = table() + rect(0, 150, 300, 110, WHITE, 0) + L(150, 310, 'the end of your strip') + circ(510, 240, 190, WHITE) + rect(430, 130, 110, 220, '#f9c9bd', 0) + thin(540, 130, 540, 350) + L(485, 390, '2 mm: animals', 24) + dashed([(262, 180), (330, 160)]) + dashed([(262, 230), (350, 335)]) + L(620, 250, 'blank', 23) + L(400, 490, 'Inside the round window the strip is magnified.', 24) + pencil(520, 90, 1.2, 130)
out['setup.a4.3'] = table() + rect(60, 80, 300, 420, WHITE, 6) + big(210, 130, 'My guess', 30) + ''.join(big(90, 185 + i * 54, f'{i+1}.', 28, INK, 'start') + thin(135, 187 + i * 54, 330, 187 + i * 54, '#a9b6c9', 3) for i in range(6)) + big(430, 300, '?', 70, RED) + rect(500, 220, 190, 100, WHITE, 0) + circ(690, 270, 62, WHITE) + circ(690, 270, 42, WHITE) + circ(690, 270, 22, WHITE) + L(620, 380, 'your strip')
def ptree(): return b_join
b_join, p, f, r = join()
def paper(): return rect(16, 62, 768, 490, WHITE, 6)
out['setup.a5.0'] = table() + paper() + b_join + L(90, 360, 'Bacteria\nbranch', 24, TEAL) + L(660, 400, 'Eukarya\nbranch', 24, TEAL)
out['setup.a5.1'] = table() + paper() + b_join + circ(bac[0] + 20, (190 + bac[1]) / 2, 14, RED) + circ(p['Cyano-\nbacteria'][0] + 8, 208, 14, '#2f9e44') + pencil(125, 470, 1.1, -20, RED) + pencil(460, 515, 1.1, -12, '#2f9e44') + L(660, 450, 'Dots: where the\nlines begin', 24)
out['setup.a5.2'] = table() + paper() + b_join + ''.join(f'<circle cx="{x}" cy="{y}" r="24" fill="#f6c744aa" stroke="{INK}" stroke-width="3"/>' + big(x, y + 10, '?', 28) for x, y in ((a, c + 26) for a, c in (p['Other\nbacteria'], p['Animals'], p['Plants']))) + L(120, 430, 'How many\nways down\nfrom each?', 24)
out['setup.a5.3'] = table() + paper() + b_join + L(60, 108, 'Name:', 28, INK, 'start') + thin(150, 112, 560, 112, '#a9b6c9', 3)
# e1
def chit(x, y, n, s=46): return rect(x, y, s, s, WHITE, 3) + big(x + s / 2, y + s * .7, str(n), 26)
def tumbler(x, y): return path(f'M{x-50},{y-120} L{x-36},{y} L{x+36},{y} L{x+50},{y-120} Z', STEEL) + el(x, y - 120, 50, 12, '#eef1f5')
out['setup.e1.0'] = table() + ''.join(chit(40 + (i % 6) * 56, 50 + (i // 6) * 60, i + 1) for i in range(12)) + tumbler(450, 180) + L(450, 215, 'tumbler') + ''.join(rect(40, 230 + i * 48, 300, 36, WHITE, 2) for i in range(7)) + L(190, 592, '7 slips') + grid(400, 260, [90, 140, 140], [66] + [40] * 6, ['Pair', 'Do they\nlook alike?', 'Letters\nthat differ'], ['1, 2', '1, 3', '1, 4', '2, 3', '2, 4', '3, 4'])
fst, cp = 'ACGTACGTACGT', 'ACGTGCGTCCGT'
out['setup.e1.1'] = table() + L(60, 90, 'First', 28, INK, 'start') + rect(50, 105, 700, 74, WHITE) + row(95, 154, fst, gap=56, z=38) + ''.join(big(95 + i * 56, 212, str(i + 1), 23, TEAL) for i in range(12)) + chit(296, 236, 5, 54) + chit(520, 236, 9, 54) + ar(323, 296, 323, 346) + ar(547, 296, 547, 346) + rect(50, 356, 700, 74, WHITE) + row(95, 405, cp, fst, 56, 38) + L(60, 462, 'its copy', 28, INK, 'start') + L(400, 540, 'These two chits are an example. Draw your own.', 24)
B4 = {1: ('TGGTGTGTACGT', 0), 2: ('ACACACGTCAGT', 0), 3: ('TGGTACCAACGT', 1), 4: ('ACACACGTACTG', 1)}
assert [nd(B4[a][0], B4[c][0]) for a, c in ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))] == [8, 4, 8, 8, 4, 8]
def still(x, y): return el(x, y - 30, 30, 26, '#d9c48a') + ''.join(line([(x + a, y - 8), (x + a * 1.7, y + 22)], 4) for a in (-14, 0, 14)) + dot(x - 9, y - 34, 3.5) + dot(x + 9, y - 34, 3.5)
def swim(x, y): return el(x, y - 14, 36, 24, '#d9c48a') + path(f'M{x+36},{y-14} q16,-18 30,0 t30,0', w=5) + dot(x - 18, y - 18, 3.5) + dot(x - 4, y - 18, 3.5)
def four(): return ''.join(rect(20 + (i % 2) * 390, 40 + (i // 2) * 265, 370, 240, WHITE, 8) + big(205 + (i % 2) * 390, 82 + (i // 2) * 265, f'Being {k}', 30) + row(40 + (i % 2) * 390, 136 + (i // 2) * 265, s, gap=30, z=28) + (swim if sw else still)(150 + (i % 2) * 390, 215 + (i // 2) * 265) + L(300 + (i % 2) * 390, 215 + (i // 2) * 265, 'swims' if sw else 'stands\nstill', 24) for i, (k, (s, sw)) in enumerate(B4.items()))
out['setup.e1.2'] = table() + four()
out['setup.e1.3'] = table() + rect(130, 130, 540, 90, WHITE) + row(190, 190, 'GATTCA', gap=84, z=48) + rect(130, 232, 540, 90, WHITE) + row(190, 292, 'GCTTAA', gap=84, z=48) + dot(274, 350, 12, RED) + dot(526, 350, 12, RED) + L(400, 420, '2 dots, so 2 letters differ', 30) + pencil(600, 490, 1.5)
out['setup.e1.4'] = table() + rect(40, 40, 720, 520, WHITE, 6) + line([(150, 190), (240, 320), (330, 190)], 8, f'stroke="{BROWN}"') + line([(470, 190), (560, 320), (650, 190)], 8, f'stroke="{BROWN}"') + line([(240, 320), (400, 470), (560, 320)], 8, f'stroke="{BROWN}"') + ''.join(eb(x, 115, 126, 70) for x in (150, 330, 470, 650)) + L(240, 262, '?', 30, TEAL) + L(560, 262, '?', 30, TEAL) + L(400, 528, 'In each fork, write how many letters differ.', 24)
out['setup.e1.5'] = table() + line([(400, 480), (210, 340)], 5) + line([(400, 480), (590, 340)], 5) + ''.join(line([(a, 320), (c, 160)], 5) for a, c in ((210, 110), (210, 303), (590, 497), (590, 690))) + slip(290, 450, 220, 76, 'First', 30) + slip(110, 290, 200, 76, 'A', 30) + slip(490, 290, 200, 76, 'B', 30) + ''.join(slip(c - 88, 110, 176, 76, '?', 30) for c in (110, 303, 497, 690)) + L(400, 76, 'Which being lies where?', 28)
out['setup.e1.6'] = table() + rect(90, 50, 620, 500, WHITE, 6) + ''.join(L(120, 105 + i * 160, s, 28, INK, 'start') + ''.join(thin(120, 145 + i * 160 + k * 40, 680, 145 + i * 160 + k * 40, '#a9b6c9', 2.5) for k in range(2)) for i, s in enumerate(('I thought', 'I saw', 'I think it happened because')))
# e2
def half(x, y, s=1): return g(x, y, s, path('M-80,0 A80,70 0 0 1 80,0 Z', '#e2b979') + ''.join(el(a, c, 9, 6, '#a9743c') for a, c in ((-38, -18), (-4, -44), (30, -22), (52, -12), (-12, -16))))
def pouch(x, y, t='', s=1): return g(x, y, s, rect(-105, -90, 210, 150, '#e8f4fa', 10) + line([(-105, -70), (105, -70)], 4, f'stroke="{BLUE}"') + (half(0, 44, .95) if t != 'empty' else ''))
def saucer(x, y, s=1, seed=True): return g(x, y, s, el(0, 0, 120, 40, STEEL) + el(0, -6, 92, 28, WHITE) + (''.join(el(-62 + (k % 7) * 20 + (k // 7) * 6, -18 + (k // 7) * 12, 6, 4, '#a8792f', k * 40) for k in range(20)) if seed else ''))
def spoon(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + el(0, 0, 34, 22, STEEL) + el(0, 0, 24, 14, '#9fd0ea') + rect(33, -6, 110, 12, STEEL, 5) + '</g>'
out['setup.e2.0'] = table() + el(210, 230, 190, 130, '#eef1f5') + half(210, 225, 1.15) + half(210, 335, 1.15) + spoon(120, 440, 1.1, -15) + L(200, 520, '1 teaspoon of water\non each half') + ''.join(rect(480, 80 + k * 230, 250, 170, '#e8f4fa', 10) + line([(480, 104 + k * 230), (730, 104 + k * 230)], 4, f'stroke="{BLUE}"') + big(605, 185 + k * 230, s, 34) for k, s in enumerate(('Light', 'Dark'))) + L(605, 560, 'two clear pouches', 24)
out['setup.e2.1'] = rect(-5, 0, 810, 600, '#f5ead2', 0) + rect(-5, 430, 810, 30, BROWN, 0) + pouch(115, 372, s=.9) + saucer(300, 408, .72) + rect(420, 180, 360, 250, '#c9a06a', 4) + rect(438, 198, 324, 232, '#4b3a2c', 0) + pouch(532, 380, s=.78) + saucer(690, 410, .58) + big(200, 250, 'Light', 30) + big(600, 160, 'Dark, under the box', 30) + L(200, 510, '20 seeds on wet cotton') + L(600, 510, 'the same, and the box\ntouches the shelf all round')
out['setup.e2.2'] = table() + rect(50, 50, 700, 500, WHITE, 6) + ''.join(L(80, 110 + i * 240, s, 28, INK, 'start') + ''.join(rect(90 + k * 215, 135 + i * 240, 30, 30, WHITE, 4) + big(132 + k * 215, 160 + i * 240, t, 26, INK, 'start') for k, t in enumerate(opt)) + L(80, 212 + i * 240, 'because', 26, INK, 'start') + thin(195, 214 + i * 240, 710, 214 + i * 240, '#a9b6c9', 3) for i, (s, opt) in enumerate((('Mould in the dark, compared to the light:', ('less', 'the same', 'more')), ('Seedlings in the dark:', ('the same', 'different')))))
out['setup.e2.3'] = table() + grid(20, 60, [80, 165, 165, 170, 170], [84, 90, 90, 90], ['Day', 'Mould,\nlight', 'Mould,\ndark', 'Seedlings,\nlight', 'Seedlings,\ndark'], ['3', '5', '7'], 26) + spoon(120, 500, 1.4, 0) + L(370, 510, 'the same water for both\nsaucers: keep the cotton wet', 24, INK, 'start')
out['setup.e2.4'] = rect(-5, 0, 810, 600, '#f5ead2', 0) + rect(-5, 440, 810, 30, BROWN, 0) + f'<g transform="rotate(-10 400 200)">' + rect(230, 90, 340, 170, '#c9a06a', 4) + line([(230, 175), (570, 175)], 4, f'stroke="{BROWN}"') + '</g>' + ar(400, 400, 400, 290) + L(430, 356, 'lift', 28, INK, 'start') + nb(590, 280, 170, 150, 'Day 5', 2, 26) + big(150, 340, '?', 60, GREY) + L(400, 530, 'Look, write, water, and put the box back.', 28)
ms = [[], [(-20, -8), (14, 12), (22, -18)], 'q', 'h', 'n']
def mld(x, y, k):
    b = circ(x, y, 58, '#e2b979')
    if k == 1: b += ''.join(dot(x + a, y + c, 5, '#5c7d74') for a, c in ms[1])
    if k == 2: b += path(f'M{x},{y} L{x},{y-56} A56,56 0 0 1 {x+56},{y} Z', '#7fa59a', 1)
    if k == 3: b += path(f'M{x},{y-56} A56,56 0 0 1 {x},{y+56} Z', '#7fa59a', 1)
    if k == 4: b += circ(x, y, 50, '#7fa59a')
    return b
out['setup.e2.5'] = head('How much of it is covered?') + ''.join(mld(88 + k * 156, 180, k) + L(88 + k * 156, 275, s, 23) for k, s in enumerate(('none', 'a few\nspecks', 'about a\nquarter', 'about\nhalf', 'nearly\nall'))) + ruler(80, 420, 20, 32, 60) + L(400, 530, 'Measure a seedling from the root end to the tip.', 26)
out['setup.e2.6'] = table() + rect(70, 50, 660, 500, WHITE, 6) + ''.join(L(100, 115 + i * 235, s, 27, INK, 'start') + ''.join(thin(100, 175 + i * 235 + k * 46, 700, 175 + i * 235 + k * 46, '#a9b6c9', 2.5) for k in range(3)) for i, s in enumerate(('Where did the mould get food in the dark?', 'Where did the seedlings get food in the dark?')))
# games
G7 = ['Bacteria', 'Archaea', 'Protists', 'Fungi', 'Plants', 'Animals', 'No single\nmat fits']
out['setup.g1.0'] = table() + ''.join(slip(30 + (i % 4) * 188, 60 + (i // 4) * 190, 172, 160, s, 28) for i, s in enumerate(G7)) + ''.join(rect(600 + k * 5, 260 + k * 5, 130, 150, '#fbe7b2', 8) for k in range(4)) + L(680, 350, 'clues\nup', 24) + ''.join(circ(150 + i * 80, 500, 26, c) for i, c in enumerate((RED, BLUE, YEL, GREEN))) + L(470, 510, 'one token each', 26, INK, 'start')
out['setup.g1.1'] = table() + cardb(40, 60, 250, 300, 'Clues...\n\nIs there a nucleus?\n\nHow do they\nget food?', 24) + big(520, 180, '1 ... 2 ... 3!', 60) + ''.join(slip(330 + i * 150, 330, 135, 120, s, 25) for i, s in enumerate(('Bacteria', 'Archaea', 'Protists'))) + ''.join(circ(390 + i * 120, 270, 24, c) for i, c in enumerate((RED, BLUE, YEL))) + L(400, 540, 'Everyone puts a token down at the same moment.', 26)
out['setup.g1.2'] = table() + grid(40, 70, [200, 130], [56] + [60] * 4, ['Name', 'Points']) + ''.join(cardb(420 + (i % 2) * 180, 70 + (i // 2) * 210, 150, 180, '?', 44) for i in range(3)) + L(570, 540, 'the cards that fooled you', 26)
def fing(x, y, n):
    return rect(x - 46, y - 70, 92, 84, '#b27a50', 22) + ''.join(rect(x - 42 + k * 23, y - (160 if k < n else 88), 22, (110 if k < n else 40), '#b27a50', 10) for k in range(4)) + rect(x - 60, y - 52, 74, 24, '#b27a50', 11) + rect(x - 34, y + 12, 68, 70, BLUE, 6)
out['setup.g2.0'] = table() + cardb(60, 150, 240, 270, 'A ...\nWho is the\ncloser relative:\n(A) ...\nor (B) ...?', 25) + fing(450, 330, 1) + fing(660, 330, 2) + big(450, 470, 'A', 46) + big(660, 470, 'B', 46)
out['setup.g2.1'] = table() + cardb(280, 60, 240, 210, 'Closer relative:\n\n(A) or (B)?', 28) + fing(140, 440, 1) + fing(660, 440, 2) + big(400, 400, '1, 2, 3!', 54) + L(400, 470, 'all at once', 28)
out['setup.g2.2'] = table() + rect(120, 70, 560, 430, WHITE, 6) + ''.join(L(150, 140 + i * 130, s, 28, INK, 'start') + thin(150, 196 + i * 130, 650, 196 + i * 130, '#a9b6c9', 3) for i, s in enumerate(('Name', 'Cards right, out of 16', 'The card that surprised me most')))
# project and challenges
def bowl(x, y, f=WHITE): return path(f'M{x-60},{y-50} Q{x-54},{y} {x},{y} Q{x+54},{y} {x+60},{y-50} Z', STEEL) + el(x, y - 50, 60, 15, f)
def loaf(x, y): return path(f'M{x-66},{y} L{x-66},{y-46} Q{x-70},{y-84} {x},{y-84} Q{x+70},{y-84} {x+66},{y-46} L{x+66},{y} Z', '#d69a52')
def bunch(x, y): return ''.join(line([(x, y), (x + a, y - 70)], 4, 'stroke="#4f8f35"') + circ(x + a, y - 78, 15, GREEN) for a in (-36, -12, 14, 38)) + rect(x - 12, y - 24, 24, 10, RED, 3)
out['setup.p1.0'] = rect(-5, 0, 810, 600, '#f5ead2', 0) + rect(20, 250, 760, 20, BROWN, 2) + bowl(110, 250) + loaf(290, 250) + mush(445, 250, .8, '#e6d9c4') + mush(520, 250, .95, '#e6d9c4') + bunch(670, 250) + L(110, 306, 'curd') + L(290, 306, 'bread') + L(482, 306, 'mushrooms') + L(670, 306, 'coriander') + grid(130, 350, [180, 180, 180], [52, 50, 50, 50], ['Who', 'Group', 'How I know'], z=26)
out['setup.p1.1'] = rect(-5, 0, 810, 600, '#e4eef2', 0) + rect(-5, 470, 810, 130, '#c9b58e', 0) + rect(0, 200, 330, 270, '#cfc3ae', 0) + ''.join(thin(0, 200 + k * 54, 330, 200 + k * 54, '#a99c84', 2) for k in range(1, 5)) + moss(90, 462, 1.1) + moss(210, 462, 1.1) + rect(420, 60, 110, 410, BROWN, 6) + ''.join(el(a, c, rx, ry, '#b9c9ae') for a, c, rx, ry in ((455, 140, 24, 18), (495, 210, 26, 20), (450, 290, 22, 24), (492, 370, 24, 18))) + el(680, 462, 84, 16, '#5f8f3c') + path('M630,452 L620,350 L740,350 L730,452 Z', '#c9693d') + tree_(680, 350, .9) + circ(330, 110, 44, '#ffffffcc') + line([(300, 142), (262, 186)], 13) + L(150, 506, 'moss') + L(475, 506, 'grey-green crusts') + L(680, 506, 'green film') + L(400, 565, 'Look closely, but do not touch.', 26)
G6 = ['Bacteria', 'Archaea', 'Protists', 'Fungi', 'Plants', 'Animals']
out['setup.p1.2'] = table() + grid(25, 50, [125] * 6, [60, 350], G6, z=26) + circ(70, 510, 15, GREEN) + L(95, 518, 'I saw them', 24, INK, 'start') + rect(275, 495, 30, 30, BLUE, 2) + L(315, 518, 'I saw what they did', 24, INK, 'start') + poly([(590, 526), (624, 526), (607, 494)], YEL) + L(632, 518, 'I read of them', 23, INK, 'start')
out['setup.c1.0'] = table() + rect(30, 50, 480, 490, WHITE, 6) + ''.join(rect(50 + (i % 2) * 225, 75 + (i // 2) * 150, 212, 130, c, 6) + big(156 + (i % 2) * 225, 150 + (i // 2) * 150, s, 30) for i, (s, c) in enumerate(zip(G6, ('#eef6e0', '#dff0f8', '#e6eefb', '#f3e2cf', '#e2f0cc', '#fbeadd')))) + ''.join(slip(560, 90 + i * 150, 190, 110, f'Discovery {i+1}', 28, '#fbe7b2') for i in range(3))
out['setup.c1.1'] = table() + ''.join(slip(30, 50 + i * 172, 400, 150, s, 25, '#fbe7b2') for i, s in enumerate(('1. a new cell with a nucleus,\nlike nobody we know', '2. some archaea who are closer\nto us than to other archaea', '3. a giant virus\nwith a thousand genes'))) + rect(470, 50, 300, 494, WHITE, 6) + L(620, 100, 'My new chart', 28) + pencil(640, 440, 1.5)
def reel(x, y): return rect(x - 34, y - 44, 68, 88, RED, 4) + rect(x - 44, y - 56, 88, 16, WOOD, 4) + rect(x - 44, y + 40, 88, 16, WOOD, 4) + ''.join(thin(x - 34, y - 28 + k * 14, x + 34, y - 24 + k * 14, '#8f2c20', 2) for k in range(5))
def tape(x, y): return circ(x, y, 52, '#f0cf6a') + circ(x, y, 30, '#fff6e0')
out['setup.c1.2'] = table() + rect(30, 50, 300, 270, WHITE, 6) + L(180, 195, 'blank sheet') + ''.join(slip(360 + (i % 2) * 130, 60 + (i // 2) * 80, 120, 62, '', 24) for i in range(6)) + L(485, 320, 'loose slips\nfor names') + reel(700, 130) + L(700, 215, 'thread') + tape(700, 290) + L(700, 372, 'tape') + grid(110, 400, [230, 110, 110, 110], [56, 76], ['Discovery', '1', '2', '3'], ['Changes'], 26)
out['setup.c2.0'] = table() + rect(150, 40, 500, 520, WHITE, 6) + big(400, 100, 'Life on Earth', 40) + big(400, 340, '?', 130, GREY) + L(400, 470, 'Who gets how much space?', 30)
out['setup.c2.1'] = table() + rect(80, 40, 640, 430, WHITE, 6) + L(110, 100, 'My rule:', 30, INK, 'start') + thin(240, 102, 690, 102, '#a9b6c9', 3) + ruler(80, 490, 30, 21.3, 50) + pencil(560, 330, 1.5) + L(330, 300, 'empty for now', 26, GREY)
out['setup.c2.2'] = table() + rect(60, 150, 260, 300, WHITE, 6) + circ(60, 300, 1, WHITE) + rect(44, 140, 292, 24, '#efe3c8', 10) + rect(44, 438, 292, 24, '#efe3c8', 10) + L(190, 310, 'your poster', 26) + rect(390, 130, 370, 340, WHITE, 6) + L(415, 200, 'Ask:\n\n1. Where is the human?\n\n2. Who looks most\n    important?', 28, INK, 'start')
# ==== covers of activities: the things needed
def things(items): return table() + rect(20, 20, 760, 560, '#f3dfae', 20) + ''.join(items)
out['flow.a2'] = things([''.join(rect(60 + (i % 3) * 78, 90 + (i // 3) * 42, 68, 32, WHITE, 2) for i in range(12)), L(170, 300, '12 slips'), ''.join(rect(400 + k * 46, 80 + k * 12, 150, 180, WHITE, 3) for k in range(4)), L(540, 340, '4 sheets, one for each map'), pencil(390, 450, 2), L(390, 540, 'pencil')])
out['flow.a3'] = things([''.join(rect(90 + k * 6, 110 + k * 6, 150, 190, WHITE, 10) for k in range(5)), L(180, 370, '24 cards from\nWhich Kingdom?'), rect(400, 70, 320, 260, WHITE, 3), L(560, 370, 'large sheet'), pencil(480, 460, 2), L(480, 545, 'pencil')])
out['flow.c2'] = things([rect(70, 80, 330, 270, WHITE, 3), L(235, 390, 'chart paper'), pencil(560, 130, 1.6), L(560, 200, 'pencil'), ruler(440, 240, 15, 20, 50), L(590, 325, 'ruler'), ''.join(pencil(520 + k * 20, 400 + k * 30, 1.2, -10, c) for k, c in enumerate((RED, GREEN, BLUE))), L(560, 520, 'colour pencils'), rect(70, 440, 340, 30, WHITE, 0), L(240, 510, 'strip from the Weight of Life')])
out['flow.e2'] = things([half(110, 120, .8), half(110, 195, .8), L(110, 232, 'chapati, cut in two', 23).replace('x="110"', 'x="140"'), rect(270, 70, 110, 130, '#e8f4fa', 8), rect(400, 70, 110, 130, '#e8f4fa', 8), L(390, 232, '2 clear pouches'), ''.join(el(600 + (k % 8) * 18, 100 + (k // 8) * 18, 7, 5, '#a8792f', k * 40) for k in range(40)), L(660, 232, '40 methi seeds'), saucer(160, 340, .8, False), saucer(160, 400, .8, False), L(160, 470, '2 saucers with\nwet cotton'), rect(310, 290, 190, 140, '#c9a06a', 4), L(405, 470, 'box'), spoon(600, 320, .9, 0), L(655, 372, 'teaspoon, water', 23), ruler(560, 400, 9, 20, 46), L(650, 480, 'ruler'), L(650, 540, 'and a notebook', 23)])

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(v))
    print(len(out), 'drawings')

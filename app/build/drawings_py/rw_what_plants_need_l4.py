"""Pictures for What plants need L4 (opening, cards, steps, flashcards).
python3 app/build/drawings_py/rw_what_plants_need_l4.py <out dir>   writes <key>.svg files."""
import math, os, random, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D = sys.argv[1]
sys.argv[1] = tempfile.mkdtemp()  # the helpers live in a script that draws its own pictures when loaded
from rw_inside_plants_l4 import (wrap, circ, dot, el, poly, INK, rect, path, dashed, thin, t, L, arr, G, sun, sq, leaf, pot, plant, guard, drop, tree, glass,
    tumbler, table, hand, paper, pencil, RED, BLUE, GREEN, LEAF, DARK, BROWN, GOLD, ORANGE, GREY, PINK)

out = {}
GRAIN, AIR, WET, ROOT, MUD, PAGE = ['#8b5a2b', '#9a6a3a', '#7a4d24', '#a97b4b'], '#fffdf5', '#6fb7e9', '#f7ecd2', '#8a6238', '#f6e6c4'
NIT, PHO, POTA, OXY = '#3b6fd4', '#d9412b', '#8a4fc0', '#e2574c'
def put(k, *b): out[k] = ''.join(b)
def grains(x, y, w, h, seed=1, sizes=(34, 27, 20, 14, 9), avoid=lambda a, b, r: False, film=True, tries=900, gap=5):
    """Round grains that don't overlap, in a box; film = the thin layer of water on each."""
    rn, g = random.Random(seed), []
    for r in sizes:
        for _ in range(tries):
            a, b = rn.uniform(x + r, x + w - r), rn.uniform(y + r, y + h - r)
            if avoid(a, b, r) or any((a - p) ** 2 + (b - q) ** 2 < (r + s + gap) ** 2 for p, q, s in g): continue
            g.append((a, b, r))
    return (''.join(dot(round(a), round(b), r + 4, WET) for a, b, r in g) if film else '') + ''.join(circ(round(a), round(b), r, GRAIN[i % 4]) for i, (a, b, r) in enumerate(g))
def soil(x, y, w, h, bg=AIR, **k): return sq(x, y, w, h, bg) + grains(x, y, w, h, **k) + f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" fill="none"/>'
def tt(s, y=52, size=31): return t(400, y, s, size)
def roots(x, y, s=1, col=ROOT, rich=True):
    ds = ['M0,0 C4,50 -4,110 2,170', 'M0,20 C-24,50 -60,70 -78,130', 'M0,24 C24,54 56,74 76,128', 'M0,60 C-20,84 -30,110 -36,150', 'M0,64 C18,90 30,112 38,152']
    return G(''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>' for d in ds) + ''.join(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>' for d in ds), x, y, s)
def atom(x, y, r, f, s, size=28): return circ(x, y, r, f) + t(x, y + size * .36, s, size, '#fff')
def sprout(x, y, h, f=LEAF, s=1): return path(f'M{x},{y} L{x},{y - h}', w=7, col=DARK) + leaf(x, y - h + 2, 52 * s, -25, f) + leaf(x, y - h + 2, 52 * s, 205, f)
def jar(x, y, w=150, h=200, lvl=.78, f='#d6ecf8'):
    wy = y - h * lvl
    return sq(x - w / 2, wy, w, y - wy, f) + thin(x - w / 2, wy, x + w / 2, wy, '#5f9fca', 4) + f'<path class="o" d="M{x - w / 2},{y - h} L{x - w / 2},{y - 12} Q{x - w / 2},{y} {x - w / 2 + 12},{y} L{x + w / 2 - 12},{y} Q{x + w / 2},{y} {x + w / 2},{y - 12} L{x + w / 2},{y - h}" fill="none"/>'
def bean(x, y, root=70): return path(f'M{x},{y + 8} C{x + 5},{y + root * .5} {x - 4},{y + root * .8} {x + 2},{y + root}', w=7, col='#fff') + path(f'M{x - 4},{y + 8} C{x + 1},{y + root * .5} {x - 8},{y + root * .8} {x + 2},{y + root}', w=2) + el(x, y, 24, 15, '#a3322a') + thin(x - 7, y - 3, x + 6, y - 5, '#fff', 3)
def jug(x, y, rot=0, lvl=.6, s=1): return G(path(f'M-50,{70 - 130 * lvl} L-46,68 L46,68 L50,{70 - 130 * lvl} Z', '#a9d6f5', 2, '#8fbfe0') + path('M-56,-66 L-46,70 L46,70 L54,-66 L-56,-66 L-74,-78') + path('M53,-40 C100,-46 100,30 49,28', w=8), x, y, s, rot)
def table_grid(x, y, w, cols, rows, head, rh=52, hs=23, rowhead=None, cw=None):
    cw = cw or [w / cols] * cols; xs = [x]
    for c in cw: xs.append(xs[-1] + c)
    b = paper(x, y, w, rh * (rows + 1)) + sq(x + 2, y + 2, w - 4, rh - 3, '#f3e3b4')
    b += ''.join(thin(x, y + rh * k, x + w, y + rh * k, INK, 2) for k in range(1, rows + 1)) + ''.join(thin(a, y, a, y + rh * (rows + 1), INK, 2) for a in xs[1:-1])
    b += ''.join(t((xs[i] + xs[i + 1]) / 2, y + rh * .65, s, hs) for i, s in enumerate(head))
    return b + ''.join(t((xs[0] + xs[1]) / 2, y + rh * (k + 1.65), s, hs) for k, s in enumerate(rowhead or []))
def ruler(x, y, h=200): return rect(x, y - h, 34, h, '#f5cf5a', 3) + ''.join(thin(x, y - k, x + (16 if k % 50 else 24), y - k, INK, 2) for k in range(10, h, 10))
def qm(x, y, s=90, col=RED): return t(x, y, '?', s, col)

# ---- opening
put('hook', sq(0, 430, 800, 170, '#d9cdb8'), ''.join(thin(0, k, 800, k, '#c3b59c', 3) for k in (478, 540)), G(plant(0, 0, True, 1, False).replace('#8aa84e', '#dccb55', 2), 480, 390, 1.55),
    poly([(370, 388), (590, 388), (560, 540), (400, 540)], '#3f72c4'), rect(358, 366, 244, 34, '#5688d8', 6),
    G(path('M-70,-50 L70,-50 L78,60 L-78,60 Z', '#4fa58c') + path('M70,30 L150,-40 L162,-28 L76,52 Z', '#4fa58c') + rect(140, -62, 46, 24, '#3d8a74', 6) + path('M-66,-40 C-130,-40 -130,40 -74,40', w=10), 185, 190, 1, 22),
    hand(40, 196, 1, 8), ''.join(drop(a, b, .7) for a, b in ((352, 250), (378, 290), (350, 330), (395, 340))), qm(700, 190, 130))
# ---- cards
k_ = lambda x, y, f, s, o=INK: circ(x, y, 15, f) + L(x + 26, y + 9, s, 26)
put('expl.0.0', tt('Soil, seen very close'), soil(40, 80, 720, 420, seed=4), k_(60, 550, GRAIN[0], 'grain of soil'), k_(310, 550, AIR, 'air in a gap'), k_(540, 550, WET, 'thin water layer'))
def block(x, n, seed):
    cells = [(a, b) for a in range(10) for b in range(10)]; random.Random(seed).shuffle(cells); gap = set(cells[:n])
    return ''.join(f'<rect x="{x + a * 32}" y="{110 + b * 32}" width="32" height="32" fill="{"#fffdf5" if (a, b) in gap else "#9a6a3a"}" stroke="{INK}" stroke-width="1.5"/>' for a, b in cells)
put('expl.0.1', tt('100 millilitres of soil, in 100 squares'), block(50, 45, 2), block(430, 33, 5), t(210, 475, 'loose: 45 are gaps'), t(590, 475, 'pressed: 33 are gaps'),
    sq(150, 520, 34, 34, GRAIN[1]), f'<rect class="o" x="150" y="520" width="34" height="34" fill="none"/>', L(196, 546, 'grains'), rect(430, 520, 34, 34, AIR, 0), L(476, 546, 'gaps'))
rt = lambda a, b, r: abs(a - 400) < 62 + r
put('expl.1.0', soil(0, 90, 800, 510, seed=9, avoid=rt), path('M345,90 L352,470 Q400,560 448,470 L455,90', ROOT), ''.join(rect(362 + (k % 2) * 40, 110 + (k // 2) * 62, 36, 54, '#fbf5e4', 8) + circ(380 + (k % 2) * 40, 138 + (k // 2) * 62, 7, '#b59ad0') for k in range(12)),
    sq(0, 0, 800, 90, '#eef6e6'), thin(0, 90, 800, 90, INK, 4), arr(400, 14, 400, 100, GOLD, 12), L(430, 56, 'sugar, from the leaves'), L(40, 56, 'a root, cut open', 26),
    rect(28, 262, 190, 46, '#fff', 8), t(123, 294, 'oxygen in', 26, BLUE), arr(222, 286, 352, 286, BLUE, 9), rect(560, 352, 232, 78, '#fff', 8), t(676, 384, 'carbon dioxide', 26, RED), t(676, 416, 'out', 26, RED), arr(450, 390, 552, 390, RED, 9))
put('expl.2.0', soil(30, 100, 350, 380, seed=6), soil(420, 100, 350, 380, bg=WET, seed=6), t(205, 70, 'watered and drained'), t(595, 70, 'waterlogged'), t(205, 525, 'air in the gaps'), t(595, 525, 'water in every gap'), t(595, 560, 'no air left'), t(205, 560, 'thin water on the grains', 25))
put('expl.3.0', sq(0, 0, 800, 250, '#e8f5fb'), sq(0, 250, 800, 150, '#a9d6f5'), sq(0, 400, 800, 200, MUD), thin(0, 250, 800, 250, '#5f9fca', 5), thin(0, 400, 800, 400, INK, 4),
    ''.join(path(d, LEAF) for d in ('M372,210 C300,150 250,90 190,70 C250,110 300,190 372,250Z', 'M428,210 C500,150 560,90 620,80 C560,120 500,190 428,250Z', 'M385,140 C370,90 372,50 350,20 C395,50 405,90 410,140Z')),
    path('M368,120 L368,440 L432,440 L432,120 Q400,90 368,120Z', LEAF), ''.join(path(d, w=34, col=INK) + path(d, w=28, col=ROOT) + path(d, w=10, col=AIR) for d in ('M390,430 C380,500 310,510 250,560', 'M410,430 C420,500 490,510 550,560')),
    path('M386,130 L386,440 L414,440 L414,130 Z', AIR), arr(400, 150, 400, 300, BLUE, 8), arr(400, 310, 400, 430, BLUE, 8), arr(370, 492, 300, 530, BLUE, 7), arr(430, 492, 500, 530, BLUE, 7),
    rect(548, 176, 180, 46, '#fff', 8), t(638, 208, 'air channel', 27), arr(546, 200, 418, 200, INK, 5), L(30, 330, 'water', 27), L(30, 450, 'mud', 27, '#fff'), L(580, 560, 'air reaches', 26, '#fff'), L(580, 590, 'the roots', 26, '#fff'), t(660, 50, 'rice, cut open', 27))
def mang(x, s=1): return G(path('M-16,0 C-10,-60 -12,-110 -6,-170 L10,-170 C10,-110 14,-60 20,0Z', WOODB) + ''.join(circ(a, b, r, '#4f9a4a') for a, b, r in ((-60, -190, 52), (62, -190, 52), (0, -230, 62))) + ''.join(dot(a, b, r - 2, '#4f9a4a') for a, b, r in ((-60, -190, 52), (62, -190, 52), (0, -200, 50), (0, -230, 62))), x, 320, s)
WOODB = '#8f6b45'; rn = random.Random(3)
mangrove = sq(0, 0, 800, 320, '#e8f5fb') + sq(0, 320, 800, 280, '#9b8062') + thin(0, 320, 800, 320, INK, 3) + mang(190, 1.05) + mang(560, .95) + ''.join((lambda a, b: path(f'M{a - 7},{b} L{a - 2},{b - 62} Q{a},{b - 70} {a + 3},{b - 62} L{a + 8},{b} Z', '#6f5336'))(30 + (k * 97) % 750 + rn.randint(-9, 9), 375 + (k // 8) * 48) for k in range(32))
put('expl.3.1', mangrove, rect(100, 548, 600, 44, '#fff', 8), t(400, 579, 'roots sticking up into the air'))
put('spot.4', mangrove)
rh = lambda a, b, r: a < 150 + r or (abs(b - 300) < 66 + r and a < 628 + r)
rs = random.Random(5); spots = [(c, n, rs.randint(0, 1)) for c, n in ((NIT, 9), (PHO, 5), (POTA, 7))]
free = [(190, 245), (250, 360), (320, 246), (392, 356), (462, 246), (525, 360), (585, 262), (600, 330), (226, 318 - 64), (420, 244), (300, 358), (480, 356), (560, 246), (350, 358)]
put('expl.4.0', soil(0, 80, 800, 440, seed=12, avoid=rh), sq(150, 232, 480, 30, WET, .75), sq(150, 340, 480, 30, WET, .75), sq(540, 232, 90, 138, WET, .75), path('M0,80 L140,80 L140,268 L520,268 Q560,300 520,332 L140,332 L140,520 L0,520Z', ROOT),
    ''.join(dot(a, b, 9, (NIT, PHO, POTA)[i % 3]) for i, (a, b) in enumerate(free)), arr(300, 246, 300, 292, INK, 5), arr(470, 354, 470, 308, INK, 5), t(68, 200, 'root', 27), t(330, 310, 'root hair', 27), tt('Minerals dissolved in the water'),
    ''.join(dot(x, 562, 12, c) + L(x + 20, 571, s, 26) for x, c, s in ((60, NIT, 'nitrogen'), (300, PHO, 'phosphorus'), (570, POTA, 'potassium'))))
dna = ''.join(thin(k * 20, 30 + 26 * math.sin(k * .7), k * 20, 30 - 26 * math.sin(k * .7), GREY, 4) for k in range(10)) + ''.join(f'<polyline points="{" ".join(f"{a},{30 + s * 26 * math.sin(a / 20 * .7):.0f}" for a in range(0, 186, 6))}" fill="none" stroke="{c}" stroke-width="7"/>' for s, c in ((1, RED), (-1, BLUE)))
def rowbox(y, c, s): return rect(20, y, 760, 176, '#fffdf6', 10) + circ(96, y + 72, 46, c) + t(96, y + 86, s[0], 40, '#fff') + t(110, y + 156, s[1:], 25)
put('expl.4.1', rowbox(14, NIT, 'Nnitrogen'), leaf(270, 96, 200, 0), L(520, 90, 'green leaves', 27), L(520, 126, 'and proteins', 27),
    rowbox(212, PHO, 'Pphosphorus'), G(dna, 220, 268, .8), roots(430, 226, .8), L(520, 288, 'DNA, energy,', 27), L(520, 324, 'roots, flowers', 27),
    rowbox(410, POTA, 'Kpotassium'), G(guard(True), 290, 490, .8), G(guard(False), 420, 490, .8), L(520, 486, 'opens and shuts', 27), L(520, 522, 'the leaf holes', 27), t(290, 580, 'open', 23), t(420, 580, 'shut', 23))
def chips(y, lab, items, r, f, x0=90, gap=118): return L(40, y - r - 16, lab, 27) + ''.join(circ(x0 + i * gap, y, r, f) + t(x0 + i * gap, y + r + 30, s, 23) for i, s in enumerate(items))
put('expl.5.0', tt('Fourteen minerals from the soil', 46), chips(152, 'a lot', ['nitrogen', 'phosphorus', 'potassium'], 36, GREEN, 100, 200), chips(312, 'medium', ['calcium', 'magnesium', 'sulphur'], 24, ORANGE, 100, 200),
    L(40, 414, 'a tiny bit', 27), ''.join(circ(100 + (i % 4) * 190, 446 + (i // 4) * 84, 12, RED) + t(100 + (i % 4) * 190, 482 + (i // 4) * 84, s, 23) for i, s in enumerate(['iron', 'manganese', 'zinc', 'copper', 'boron', 'molybdenum', 'chlorine', 'nickel'])))
def lp(x, top, low, vt=False):
    b = path(f'M{x},470 L{x},130', w=10, col=DARK)
    for y, f, n in ((400, low, 130), (290, low, 120), (180, top, 100)): b += leaf(x, y, n, -18, f) + leaf(x, y, n, 198, f)
    if vt: b += ''.join(G(thin(8, 0, 90, 0, GREEN, 7), x, 180, 1, r) for r in (-18, 198))
    return b
put('expl.6.0', sq(0, 470, 800, 130, MUD), lp(190, LEAF, '#ecdf7a'), lp(590, '#ecdf7a', LEAF, True), arr(250, 360, 226, 226, NIT, 8), arr(130, 360, 154, 226, NIT, 8), t(190, 60, 'nitrogen is short', 27), t(590, 60, 'iron is short', 27),
    t(190, 96, 'it moves to the new leaves', 24, NIT), t(590, 96, 'it stays in the old leaves', 24, RED), ''.join(dot(a, b, 7, RED) for a, b in ((650, 376), (686, 366), (530, 376), (494, 366), (640, 268), (676, 258), (540, 268), (504, 258))), t(190, 520, 'old leaves yellow', 26, '#fff'), t(590, 520, 'new leaves yellow,', 26, '#fff'), t(590, 556, 'veins green', 26, '#fff'))
def barrel(x, y, hs, lvl, w=300, names=('N', 'P', 'K', 'Ca', 'Fe'), spill=0, big_=30):
    n = len(hs); pw = w / n
    b = ''.join(rect(x + i * pw, y - h, pw, h, '#c98a4b', 2) for i, h in enumerate(hs)) + sq(x + 4, y - lvl, w - 8, lvl - 4, WET, .55) + thin(x + 4, y - lvl, x + w - 4, y - lvl, BLUE, 5)
    b += ''.join(rect(x - 5, y - q, w + 10, 15, '#6b6f7c', 3) for q in (40,)) + ''.join(t(x + (i + .5) * pw, y - h - 12, s, big_) for i, (s, h) in enumerate(zip(names, hs)))
    if spill is not None: b += path(f'M{x + spill * pw + 4},{y - lvl + 2} C{x + spill * pw - 26},{y - lvl} {x - 30 + spill * pw},{y - lvl + 60} {x - 32 + spill * pw},{y}', w=11, col=WET)
    return b
put('expl.7.0', tt('The water stops at the shortest plank'), barrel(180, 520, [170, 230, 380, 340, 290], 170, 440), t(400, 565, 'N is the shortest here', 28))
put('expl.7.1', t(200, 56, 'more potassium (K)', 28), t(600, 56, 'more nitrogen (N)', 28), barrel(60, 500, [150, 200, 380, 300, 260], 150, 300), barrel(460, 500, [330, 200, 320, 300, 260], 200, 300, spill=None), t(210, 550, 'the water is the same', 27), t(610, 550, 'the water rises to P', 27))
put('expl.8.0', sun(90, 80, 38), jar(400, 560, 260, 280, .82), rect(255, 268, 290, 24, WOODB, 4), path('M400,280 L400,90', w=10, col=DARK), leaf(400, 200, 140, -20), leaf(400, 210, 140, 200), leaf(400, 100, 110, -70), roots(400, 292, 1.25),
    ''.join(dot(290 + (k * 61) % 220, 350 + (k * 37) % 180, 7, (NIT, PHO, POTA)[k % 3]) for k in range(15)), arr(140, 110, 262, 168, '#f0a020', 8), arr(760, 110, 556, 150, GREY, 8), L(560, 84, 'carbon dioxide', 27), rect(560, 190, 220, 76, '#fff3c9', 8), t(670, 222, 'sugar is made', 26), t(670, 254, 'in the leaves', 26),
    L(560, 420, 'water with', 27), L(560, 454, 'minerals, no soil', 26), arr(556, 430, 500, 430, INK, 5), L(40, 190, 'light', 27))
put('expl.9.0', tt('100 parts of air'), ''.join(circ(150 + (k % 10) * 42, 105 + (k // 10) * 42, 16, NIT if k < 78 else OXY if k < 99 else GREY) for k in range(100)), circ(600, 170, 16, NIT), L(626, 180, '78 nitrogen', 26), circ(600, 280, 16, OXY), L(626, 290, '21 oxygen', 26), circ(600, 390, 16, GREY), L(626, 400, '1 other', 26), L(626, 430, 'gases', 26))
put('expl.9.1', ''.join(thin(105, y, 185, y, INK, 7) for y in (248, 270, 292)), atom(80, 270, 48, NIT, 'N'), atom(210, 270, 48, NIT, 'N'), ''.join(thin(410, 270, a, b, INK, 7) for a, b in ((410, 170), (325, 325), (495, 325))), atom(410, 165, 36, OXY, 'O'), atom(322, 328, 36, OXY, 'O'), atom(498, 328, 36, OXY, 'O'), atom(410, 270, 44, NIT, 'N'),
    ''.join(thin(680, 270, a, b, INK, 7) for a, b in ((680, 175), (680, 365), (588, 270), (772, 270))), ''.join(circ(a, b, 26, '#fff') + t(a, b + 9, 'H', 26) for a, b in ((680, 178), (680, 362), (592, 270), (766, 270))), atom(680, 270, 44, NIT, 'N'), t(145, 440, 'nitrogen gas', 27), t(410, 440, 'nitrate', 27), t(680, 440, 'ammonium', 27), t(145, 478, 'a tight pair', 25), t(145, 530, "roots can't use it", 25, RED), t(545, 530, 'roots can take these in', 25, GREEN), t(160, 70, 'N: nitrogen', 27), t(410, 70, 'O: oxygen', 27), t(660, 70, 'H: hydrogen', 27))
fix3 = ''.join(rect(x, 90, 240, 360, '#fffdf6', 10) for x in (20, 280, 540)) + el(140, 180, 90, 42, '#8c9bb0') + poly([(150, 215), (108, 300), (140, 300), (118, 380), (186, 275), (150, 275), (176, 215)], GOLD) \
    + path('M330,100 C360,200 420,300 470,445', w=22, col=INK) + path('M330,100 C360,200 420,300 470,445', w=15, col=ROOT) + circ(400, 260, 66, '#f1b0bd') + ''.join(el(a, b, 15, 7, '#9c4f8f', r) for a, b, r in ((370, 240, 20), (410, 225, -30), (432, 262, 60), (385, 285, -10), (420, 300, 15), (395, 258, 80))) \
    + rect(580, 280, 160, 130, GREY, 4) + rect(600, 190, 32, 90, GREY, 3) + rect(660, 220, 32, 60, GREY, 3) + ''.join(circ(616 + k * 16, 172 - k * 20, 12 + k * 4, '#f3f4f7') for k in range(3)) + ''.join(rect(600 + k * 46, 320, 26, 26, '#a9d6f5', 2) for k in range(3))
put('expl.9.2', tt('Three ways nitrogen gets fixed', 54), fix3, t(140, 495, 'lightning', 28), t(400, 495, 'bacteria', 28), t(660, 495, 'factories', 28), t(140, 535, 'a little', 25), t(400, 535, 'most, in nature', 25), t(660, 535, 'for fertiliser', 25))
put('term.15', tt('Three ways nitrogen gets fixed', 54), fix3, t(140, 495, 'lightning', 28), t(400, 495, 'bacteria', 28), t(660, 495, 'factory', 28))
put('expl.10.0', arr(150, 130, 268, 190, NIT, 9), arr(150, 320, 268, 260, GREY, 9), t(120, 100, 'nitrogen, from air', 24), t(110, 365, 'hydrogen', 25), rect(275, 130, 180, 200, '#b9c0cc', 40), t(365, 205, 'hot, and', 25), t(365, 238, 'squeezed', 25), t(365, 271, 'hard', 25), arr(460, 230, 560, 230, INK, 9), t(660, 210, 'ammonia', 28), t(660, 244, '(nitrogen with', 23), t(660, 272, 'hydrogen)', 23),
    arr(660, 290, 660, 365, INK, 9), path('M590,380 L730,380 L745,540 L575,540Z', '#fffdf6'), t(660, 470, 'urea', 30), arr(560, 470, 440, 470, INK, 9), sq(40, 500, 380, 60, MUD), ''.join(path(f'M{x},500 C{x - 4},460 {x - 14},440 {x - 24},420 M{x},500 L{x},410 M{x},500 C{x + 4},460 {x + 14},440 {x + 24},420', w=6, col=GREEN) for x in range(75, 410, 55)), t(230, 592, 'a field of rice', 26))
def bez(p, u): return [sum(c * q[i] for c, q in zip(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3), p)) for i in (0, 1)]
def nod(x, y, s, r=13):
    b = ''
    for p, us in ((((0, 20), (-24, 50), (-60, 70), (-78, 130)), (.35, .6, .85)), (((0, 24), (24, 54), (56, 74), (76, 128)), (.3, .55, .9)), (((0, 0), (4, 50), (-4, 110), (2, 170)), (.6, .85))):
        for k, u in enumerate(us): a, c = bez(p, u); b += circ(round(x + a * s + (11 if k % 2 else -11)), round(y + c * s), r, '#ecd3a4')
    return b
put('expl.11.0', sq(0, 220, 800, 380, MUD), path('M350,225 L350,70', w=10, col=DARK), leaf(350, 150, 105, -20), leaf(350, 160, 105, 200), leaf(350, 80, 90, -50), leaf(350, 84, 90, 230), roots(350, 222, 1.5), nod(350, 222, 1.5), circ(650, 400, 118, '#ecd3a4'), circ(650, 400, 84, '#ea7f95'), dashed([(462, 400), (532, 398)], '#fff', 4), t(650, 560, 'one nodule, cut open', 27, '#fff'), t(160, 560, 'nodules on the roots', 27, '#fff'), t(600, 120, 'groundnut plant', 29))
put('expl.11.1', sq(0, 0, 800, 600, '#c69a68'), sq(0, 74, 800, 92, INK), sq(0, 78, 800, 84, ROOT), circ(400, 350, 190, '#ecd3a4'), circ(400, 360, 146, '#ef9aab'), sq(330, 130, 140, 60, ROOT),
    ''.join(el(a, b, 24, 10, '#9c4f8f', r) for a, b, r in ((330, 400, 20), (400, 440, -30), (470, 400, 60), (340, 450, -10), (450, 455, 15), (400, 380, 70))), arr(360, 120, 360, 330, GOLD, 13), arr(440, 340, 440, 130, NIT, 13), L(40, 130, 'root', 29), rect(190, 252, 120, 44, '#fff', 8), t(250, 283, 'sugar', 27), rect(480, 252, 160, 44, '#fff', 8), t(560, 283, 'ammonia', 27), arr(700, 470, 548, 430, BLUE, 10), rect(600, 484, 190, 78, '#fff', 8), t(695, 515, 'nitrogen gas', 25), t(695, 547, 'from the gaps', 25), rect(30, 484, 150, 44, '#fff', 8), t(105, 515, 'bacteria', 26), arr(184, 500, 312, 455, INK, 5))
def crop(x, kind):
    if kind == 'rice': return ''.join(path(f'M{x + k},300 C{x + k - 4},240 {x + k - 14},210 {x + k - 26},180 M{x + k},300 L{x + k},160 M{x + k},300 C{x + k + 4},240 {x + k + 14},210 {x + k + 26},190', w=6, col=GREEN) + ''.join(el(x + k + 3, 160 - q * 11, 5, 8, '#e0b13c', 20) for q in range(3)) for k in (-60, 0, 60))
    return ''.join(path(f'M{x + k},300 L{x + k},190', w=7, col=DARK) + leaf(x + k, 240, 46, -25) + leaf(x + k, 240, 46, 205) + leaf(x + k, 195, 44, -70) + leaf(x + k, 195, 44, 250) for k in (-60, 0, 60)) + ''.join(roots(x + k, 300, .6) + ''.join(circ(x + k + a, 300 + b, 8, '#f4a3b5') for a, b in ((-28, 46), (-10, 62), (22, 44), (12, 74))) for k in (-60, 0, 60))
put('expl.12.0', sq(0, 300, 800, 170, MUD), ''.join(thin(x, 90, x, 590, INK, 4) for x in (267, 533)), crop(133, 'rice'), crop(400, 'dal'), crop(667, 'rice'), ''.join(roots(x + k, 300, .5) for x in (133, 667) for k in (-60, 0, 60)), arr(133, 440, 133, 345, NIT, 11), arr(305, 120, 340, 330, NIT, 9), arr(667, 440, 667, 345, NIT, 11),
    ''.join(dot(x, y, 8, NIT) for x, y in ((60, 430), (205, 420), (330, 430), (380, 445), (430, 430), (480, 445), (350, 455), (580, 430), (620, 448), (720, 430), (760, 446))), *[t(x, 60, s, 29) for x, s in ((133, 'rice'), (400, 'black gram'), (667, 'rice'))], t(133, 510, 'takes nitrogen', 25), t(133, 542, 'out of the soil', 25), t(400, 510, 'nitrogen comes', 25), t(400, 542, 'in from the air', 25), t(667, 510, 'uses some of', 25), t(667, 542, 'what is left', 25), t(310, 105, 'air', 24, NIT), '')
thr = ['M400,250 C300,230 200,210 90,240', 'M396,300 C300,310 220,360 110,350', 'M398,350 C320,400 230,450 150,520', 'M400,250 C500,220 620,200 720,240', 'M404,300 C500,310 590,360 700,350', 'M402,350 C480,410 560,450 660,530', 'M400,400 C390,470 360,520 330,570', 'M402,400 C420,470 450,520 480,570']
put('expl.13.0', sq(0, 60, 800, 540, MUD), path('M310,60 L318,420 Q400,520 482,420 L490,60Z', '#c9a67c', 2), path('M372,60 L376,390 Q400,440 424,390 L428,60Z', ROOT), ''.join(path(d, w=5, col='#fff') for d in thr), ''.join(dot(a, b, 11, PHO) for a, b in ((90, 228), (150, 300), (110, 362), (200, 470), (150, 532), (720, 228), (640, 290), (700, 362), (610, 470), (664, 540), (250, 160), (560, 150), (60, 450), (745, 450), (340, 562), (492, 560))),
    L(30, 44, 'root', 27), arr(100, 36, 368, 90, INK, 5), dot(480, 36, 11, PHO), L(500, 45, 'phosphorus', 27), rect(20, 100, 250, 44, '#fff', 8), t(145, 131, 'fungus threads', 26), arr(150, 148, 190, 216, '#fff', 5), rect(528, 84, 256, 44, '#fff', 8), t(656, 115, 'nothing left here', 26), arr(540, 130, 470, 180, '#fff', 5))
put('expl.13.1', circ(180, 290, 130, ROOT), t(180, 300, 'plant root', 31), circ(620, 290, 130, '#efe9f5'), ''.join(path(f'M{620 + 130 * math.cos(a):.0f},{290 + 130 * math.sin(a):.0f} q{30 * math.cos(a):.0f},{30 * math.sin(a) + 14:.0f} {64 * math.cos(a):.0f},{50 * math.sin(a):.0f}', w=6, col='#8d7fa6') for a in (-1.2, -.6, 0, .6, 1.2)), t(620, 300, 'fungus', 31), arr(320, 235, 482, 235, GOLD, 16), t(400, 200, 'sugar', 30), arr(480, 345, 318, 345, PHO, 16), t(400, 398, 'phosphorus', 28), t(400, 432, 'and water', 28), tt('What each one gives', 70))
def osm(x, n, inwards, lab, l2):
    rs = random.Random(7); b = sq(x, 90, 360, 380, '#cfe8fa') + rect(x + 110, 90, 140, 300, ROOT, 20) + ''.join(dot(x + 126 + (k * 53) % 108, 120 + (k * 71) % 250, 6, '#7a5a9c') for k in range(9)) + f'<rect class="o" x="{x}" y="90" width="360" height="380" fill="none"/>'
    b += ''.join(dot(rs.choice([x + rs.randint(14, 96), x + rs.randint(264, 346)]), rs.randint(106, 455), 6, '#7a5a9c') for _ in range(n))
    for y in (170, 260, 340): b += (arr(x + 40, y, x + 140, y, BLUE, 11) + arr(x + 320, y, x + 220, y, BLUE, 11)) if inwards else (arr(x + 140, y, x + 40, y, BLUE, 11) + arr(x + 220, y, x + 320, y, BLUE, 11))
    return b + t(x + 180, 430, 'soil water', 25) + t(x + 180, 145, 'root', 26) + t(x + 180, 520, lab, 27) + t(x + 180, 555, l2, 27)
put('expl.15.0', osm(20, 6, True, 'a little fertiliser:', 'water goes in'), osm(420, 90, False, 'far too much:', 'water goes out'), dot(200, 50, 8, '#7a5a9c'), L(216, 59, 'salt', 26), arr(400, 50, 470, 50, BLUE, 11), L(486, 59, 'water', 26))
put('expl.15.1', sq(0, 0, 800, 600, '#dbe7ef'), el(200, 70, 110, 38, '#8c9bb0'), ''.join(thin(120 + k * 36, 115, 108 + k * 36, 175, BLUE, 5) for k in range(6)), path('M0,300 L380,300 L470,420 L470,600 L0,600Z', MUD), path('M464,410 L800,410 L800,600 L464,600Z', '#8fbf6a'), thin(466, 412, 800, 412, '#4f9a3a', 14), ''.join(path(f'M{x},300 C{x - 4},260 {x - 14},240 {x - 24},220 M{x},300 L{x},210 M{x},300 C{x + 4},260 {x + 14},240 {x + 24},220', w=6, col=GREEN) for x in range(45, 370, 55)),
    ''.join(dot(a, b, 6, '#fff') for a, b in ((60, 320), (120, 335), (190, 318), (250, 332), (320, 320), (370, 318), (405, 350), (432, 386), (460, 405))), path('M340,285 C400,300 440,350 462,392', w=9, col=BLUE), ''.join(G(el(0, 0, 40, 18, '#d99a4a') + poly([(34, 0), (62, -18), (62, 18)], '#d99a4a') + dot(-22, -4, 4), a, b, 1, -12) for a, b in ((570, 480), (690, 530))), t(190, 420, 'fertiliser on a field', 26, '#fff'), t(630, 380, 'pond full of algae', 27), L(330, 130, 'rain', 27), dot(60, 480, 7, '#fff'), L(78, 489, 'fertiliser', 25, '#fff'))
put('expl.18', sq(0, 60, 800, 540, MUD), sq(440, 330, 360, 270, '#4f3826'), el(300, 250, 105, 66, '#b9bcc6'), t(300, 260, 'stone', 27), ''.join(path(d, w=q, col=c) for q, c in ((20, INK), (14, ROOT)) for d in ('M330,60 C330,110 320,150 340,172 C400,178 428,220 424,270 C420,330 470,370 490,440',)),
    ''.join(path(d, w=q, col=c) for q, c in ((11, INK), (6, ROOT)) for d in ('M452,372 C500,380 560,370 620,400', 'M466,400 C520,420 560,440 590,490', 'M480,425 C520,460 540,500 550,550', 'M488,438 C480,480 470,520 480,560', 'M440,350 C500,345 560,340 640,345')), t(400, 42, 'a root finding the way', 30), t(160, 400, 'poor soil', 27, '#fff'), t(690, 480, 'more minerals', 26, '#fff'), t(690, 514, 'more branches', 26, '#fff'), L(440, 180, 'the root goes', 26, '#fff'), L(440, 212, 'round the stone', 26, '#fff'))
ear = lambda x, y, rot, n: G(''.join(el(s * 9, -k * 17, 7, 13, '#e0b13c', s * 20) for k in range(n) for s in (-1, 1)), x, y, 1, rot)
put('expl.19', sq(0, 470, 800, 130, MUD), ''.join(path(f'M{x},470 C{x + 4},330 {x + 20},210 {x + 110},230', w=7, col='#b9a040') + ear(x + 110, 232, 115, 6) for x in (25, 95, 165)), ''.join(path(f'M{x},470 L{x},330', w=12, col='#8fa63c') + leaf(x, 440, 60, -50, '#8fbf5a') + leaf(x, 440, 60, 230, '#8fbf5a') + ear(x, 322, 0, 9) for x in (510, 600, 690)), t(190, 110, 'old tall wheat', 28), t(190, 144, 'with fertiliser', 26), t(600, 110, 'new short wheat', 28), t(190, 520, 'falls over', 27, '#fff'), t(600, 520, 'carries heavy grain', 27, '#fff'), thin(400, 90, 400, 590, INK, 4))
# ---- flashcards
put('term.0', out['expl.4.0']); put('term.17', out['expl.7.0'])
put('term.11', sq(40, 300, 720, 150, '#cfe8fa'), rect(40, 285, 720, 26, '#f3f4f7', 4), ''.join(roots(x, 300, .7) + ''.join(leaf(x, 288, 80, r, '#7cc450', .42) for r in (-150, -30, -120, -60, -90)) for x in (130, 265, 400, 535, 670)), f'<path class="o" d="M40,311 L40,450 L760,450 L760,311" fill="none"/>', ''.join(dot(60 + (k * 83) % 680, 330 + (k * 31) % 110, 6, (NIT, PHO, POTA)[k % 3]) for k in range(26)), t(400, 510, 'water with minerals in it, and no soil', 28), t(400, 90, 'lettuce in a water farm', 30))
def pod(y, f, n, s, r=20): return path(f'M90,{y} C130,{y - 46} 420,{y - 46} 470,{y} C420,{y + 46} 130,{y + 46} 90,{y}Z', f) + ''.join(el(130 + r - 14 + ((328 - 2 * r) / (n - 1)) * k, y, r, 17, '#e3c27a') for k in range(n)) + L(510, y + 10, s, 30)
put('term.13', tt('Pods of the bean family, opened', 60), pod(140, '#8fbf5a', 7, 'moong', 14), pod(240, '#d9b07a', 2, 'groundnut', 46), pod(340, '#6fbf4e', 6, 'peas'), pod(440, '#8a5a34', 5, 'tamarind'), pod(540, '#a7b85a', 4, 'tur'))
put('term.19', tt('One field, season after season', 60), ''.join(rect(x, 130, 200, 300, '#cfe6a4', 6) for x in (40, 300, 560)), sq(42, 340, 196, 88, MUD), sq(302, 340, 196, 88, MUD), sq(562, 340, 196, 88, MUD), G(crop(0, 'rice'), 140, 140, .68), G(crop(0, 'dal'), 400, 140, .68), G(crop(0, 'rice'), 660, 140, .68), arr(244, 250, 294, 250, INK, 8), arr(504, 250, 554, 250, INK, 8), t(140, 480, 'rice', 29), t(400, 480, 'black gram', 29), t(660, 480, 'rice', 29))
# ---- steps
cupsoil = lambda x, y, w=190, h=250, lv=.55: path(f'M{x - w / 2 + 8},{y - h * lv} L{x - w / 2 + 14},{y} L{x + w / 2 - 14},{y} L{x + w / 2 - 8},{y - h * lv}Z', GRAIN[0]) + ''.join(dot(x - 62 + (k * 47) % 126, y - 14 - (k * 29) % (h * lv - 26), 4, '#c69a68') for k in range(22)) + path(f'M{x - w / 2},{y - h} L{x - w / 2 + 14},{y} L{x + w / 2 - 14},{y} L{x + w / 2},{y - h}')
put('setup.e1.0', table(), cupsoil(230, 470), thin(128, 332, 332, 332, RED, 6), jug(520, 398, 0, .6, 1.05), qm(690, 300, 130), t(230, 190, '100 millilitres', 27), t(230, 530, 'dry soil', 28), t(520, 530, 'water', 28))
put('setup.e1.4', table(560), table_grid(50, 90, 700, 3, 3, ['soil', 'water that went in', 'bubbles'], 90, 27, ['loose soil', 'sand', 'pressed soil'], [220, 290, 190]), pencil(560, 540, 130, -30))
fcol = ('#d6ecf8', '#cfe6b0', '#8fc46a')
put('setup.e2.0', table(440), ''.join(jar(x, 440, 170, 240, .78, f) + rect(x - 30, 320, 60, 46, '#fff', 6) + t(x, 354, s, 32) for x, f, s in zip((150, 400, 650), fcol, 'ABC')), t(150, 490, 'plain water', 27), t(400, 490, 'a little', 27), t(400, 522, 'fertiliser', 27), t(650, 490, 'four times', 27), t(650, 522, 'as much', 27), qm(400, 150, 110))
card = lambda x, y, w=250: rect(x - w / 2, y, w, 20, '#e0b878', 3)
put('setup.e2.2', table(), jar(330, 470, 210, 300, .72), ''.join(bean(x, 160, 108) for x in (270, 330, 390)), card(330, 168), ''.join(path(f'M{x - 2},188 L{x},266', w=6, col=INK) + path(f'M{x - 2},188 L{x},265', w=4, col='#fff') for x in (270, 330, 390)), L(520, 160, 'seeds sit on the card', 26), arr(516, 152, 424, 158, INK, 5), L(520, 225, 'air', 27), arr(516, 216, 410, 222, INK, 5), L(520, 300, 'root tips in', 26), L(520, 332, 'the water', 26), arr(516, 296, 404, 272, INK, 5), t(400, 550, 'dark paper goes around the jar after this', 27))
put('setup.e2.3', table(), jar(220, 470, 190, 230, .72), card(220, 226, 220), ''.join(sprout(x, 226, h) for x, h in ((165, 70), (220, 120), (275, 90))), ruler(300, 226, 190), L(380, 110, 'from the card', 27), L(380, 144, 'up to the tip', 27), t(590, 250, 'which green?', 27), ''.join(G(rect(0, 0, 46, 130, f, 4) + poly([(4, 0), (42, 0), (23, -30)], f), 450 + k * 76, 310) + t(473 + k * 76, 500, str(k + 1), 30) for k, f in enumerate(('#cfe6a0', '#9ccf6e', '#5fae4a', '#2f7a34'))))
put('setup.e2.4', table(), jar(190, 470, 190, 230, .72), card(190, 190, 220), ''.join(sprout(x, 190, 70) for x in (135, 190, 245)), ''.join(path(f'M{x},210 c6,30 -8,60 4,104 M{x},236 c-10,20 -14,34 -18,56', w=q, col=c) for x in (135, 190, 245) for q, c in ((9, INK), (5, '#fff'))), hand(40, 202, .8), arr(330, 290, 330, 190, RED, 8), paper(440, 110, 310, 330), t(595, 155, 'roots on day 18', 27), *[L(460, 220 + k * 70, s, 27) + thin(510, 224 + k * 70, 730, 224 + k * 70, INK, 2) for k, s in enumerate(('A', 'B', 'C'))], pencil(560, 470, 120, -25))
cut = lambda x, y, h=230: path(f'M{x},{y} L{x},{y - h}', w=7, col=DARK) + ''.join(leaf(x, y - h + d, 44, r, LEAF, .4) for d, r in ((0, -40), (0, 220), (34, -10), (34, 190)))
put('setup.e3.0', table(), ''.join(jar(x, 470, 220, 250, .78) + ''.join(cut(x + k, 440, 260) for k in (-70, -35, 0, 35, 70)) + rect(x - 30, 385, 60, 46, '#fff', 6) + t(x, 419, s, 32) for x, s in ((220, 'A'), (580, 'B'))), ''.join(f'<circle cx="{490 + (k * 47) % 180}" cy="{300 + (k * 31) % 150}" r="6" fill="#fff" stroke="#5f9fca" stroke-width="2"/>' for k in range(14)), t(220, 520, 'almost no air', 27), t(220, 552, 'in the water', 27), t(580, 520, 'air in the water', 27), qm(400, 320, 110))
put('setup.a1.2', table(), rect(230, 120, 180, 350, '#e2eef2', 14), sq(234, 250, 172, 216, '#b08a5e'), rect(220, 96, 200, 34, GOLD, 6), ruler(420, 470, 300), t(600, 220, 'hold the ruler', 27), t(600, 254, 'against the glass', 27), t(600, 330, 'measure every', 27), t(600, 364, 'layer', 27), t(400, 540, "don't move the jar", 28))
def notched(x, y, w=300, h=330, lvl=None, tape=False):
    dp = (168, 112, 28, 56, 84); pw = w / 5; d = f'M{x},{y} L{x},{y - h}'
    for i, q in enumerate(dp): a = x + i * pw + pw / 2; d += f' L{a - 13},{y - h} L{a - 13},{y - h + q} L{a + 13},{y - h + q} L{a + 13},{y - h}'
    d += f' L{x + w},{y - h} L{x + w},{y} Z'
    return path(d, '#dceef5') + ''.join(t(x + i * pw + pw / 2, y - h + q + 34, s, 27) for i, (q, s) in enumerate(zip(dp, ('N', 'P', 'K', 'Ca', 'Fe')))) + (rect(x + 2, y - h - 4, pw - 4, 186, '#9aa4b5', 3) if tape else '')
put('setup.a5.0', table(500), notched(90, 500), ''.join(L(450, 210 + k * 50, s, 27) for k, s in enumerate(('N  nitrogen: 6 cm', 'P  phosphorus: 4 cm', 'K  potassium: 1 cm', 'Ca  calcium: 2 cm', 'Fe  iron: 3 cm'))), t(600, 150, 'how deep to cut', 28), t(400, 560, 'a deep notch means very little of it', 28))
tray = lambda x, y, w: path(f'M{x},{y} L{x + 16},{y + 26} L{x + w - 16},{y + 26} L{x + w},{y}', '#c9ccd6')
put('setup.a5.1', table(530), tray(60, 504, 430), notched(130, 504), G(tumbler(0, 0, 90, 110, .7), 400, 110, 1, -40), t(640, 200, 'cups of water', 28), ''.join(thin(570 + k * 26, 240, 570 + k * 26, 300, INK, 6) for k in range(4)), qm(640, 430, 110), t(640, 480, 'where will it stop', 26))
put('setup.a5.2', table(530), tray(60, 504, 430), notched(130, 504, tape=True), hand(112, 250, .9), G(tumbler(0, 0, 90, 110, .7), 420, 110, 1, -40), t(640, 210, 'tape over N', 28), qm(640, 380, 110), t(640, 440, 'where will it', 26), t(640, 472, 'stop now', 26))
put('setup.a6.2', ''.join(rect(x, 60, 246, 430, '#eef7fb', 8) for x in (14, 277, 540)), G(plant(0, 0), 137, 340, .9), roots(137, 348, .5), sq(279, 290, 242, 90, '#a9d6f5'), sq(279, 380, 242, 108, MUD), G(crop(0, 'rice'), 400, 110, .9), roots(400, 380, .55), sq(542, 250, 242, 130, '#a9d6f5'), sq(542, 380, 242, 108, MUD), path('M662,386 C650,330 670,290 660,246', w=10, col=DARK), el(660, 246, 78, 15, LEAF), roots(662, 386, .55), ''.join(qm(x, 455 if x > 200 else 420, 60) for x in (230, 490, 752)), t(137, 535, 'tulsi in a pot', 27), t(400, 535, 'rice in a field', 27), t(662, 535, 'lotus in a pond', 27))
bot = lambda x, y, hp=230: rect(x - 90, y - 320, 180, 320, '#eaf4f8', 10) + sq(x - 86, y - hp, 172, hp - 4, '#7a5636') + ''.join(el(x - 70 + (k * 43) % 142, y - 20 - (k * 61) % (hp - 40), 13, 7, ('#d98a3a', '#5f8a3a', '#b9a05a', '#4f3826')[k % 4], k * 40) for k in range(22)) + ''.join(dot(x - 90 if k % 2 else x + 90, y - 50 - k * 42, 5) for k in range(6))
put('setup.p1.3', table(500), bot(240, 500), thin(150, 230, 330, 230, RED, 6), rect(232, 90, 14, 300, WOODB, 4), path('M180,120 C200,80 280,80 300,120', w=7, col=RED) + poly([(312, 138), (288, 126), (306, 108)], RED), ruler(350, 500, 300), L(410, 238, 'height on day 1', 25, RED), paper(440, 290, 310, 170), ''.join(L(456, 330 + k * 42, s, 26) for k, s in enumerate(('height', 'colour', 'smell'))), ''.join(thin(560, 334 + k * 42, 735, 334 + k * 42, INK, 2) for k in range(3)), t(400, 560, 'days 4, 11, 21 and 35', 28))
tok = lambda x, y, f: circ(x, y, 20, f)
Y, Gn, Rd, Bl = GOLD, '#4caf50', '#e2574c', '#3b8fe0'
bx = lambda x, n, s: rect(x, 120, 148, 380, '#fffdf6', 10) + circ(x + 74, 120, 26, INK) + t(x + 74, 130, n, 28, '#fff') + t(x + 74, 475, s, 26)
mush = lambda x, y, s=1: G(rect(-14, 0, 28, 50, '#fff', 8) + path('M-50,6 Q0,-70 50,6Z', '#e2574c') + dot(-16, -14, 6, '#fff') + dot(14, -18, 6, '#fff'), x, y, s)
branch = lambda x, y, s=1: G(path('M0,60 L0,-60 M0,20 L-34,-16 M0,0 L34,-34', w=9, col=WOODB) + leaf(0, -56, 34, -90) + leaf(-32, -14, 34, 215) + leaf(32, -32, 34, -35), x, y, s)
put('setup.g1.1', table(600, '#e3b76a'), ''.join(bx(6 + k * 160, str(k + 1), s) for k, s in enumerate(('sky card', 'soil card', 'trade', 'build', 'pay'))), rect(40, 200, 80, 120, '#ffe9a8', 8), sun(80, 260, 20), rect(200, 200, 80, 120, '#a97b4b', 8), el(240, 262, 26, 20, '#6b4526'), t(80, 380, 'trees take', 23), t(80, 408, 'sugar', 23), t(240, 380, 'fungus takes', 22), t(240, 408, 'minerals', 23), tok(372, 210, Y), arr(395, 210, 445, 210, INK, 5), tok(430, 300, Gn), arr(408, 300, 358, 300, INK, 5), t(400, 380, 'if both', 23), t(400, 408, 'agree', 23), branch(540, 235, .8), mush(590, 310, .7), t(560, 408, 'if you can', 23), tok(720, 240, Y), arr(720, 268, 720, 330, INK, 5), t(720, 380, '1 sugar to', 23), t(720, 408, 'stay alive', 23))
put('setup.g1.3', sq(0, 0, 800, 600, '#e3c590'), t(170, 190, 'branches', 30), t(170, 390, 'mushrooms', 30), ''.join(branch(330 + k * 110, 180, .9) for k in range(4)), ''.join(mush(330 + k * 110, 370, .9) for k in range(3)), t(400, 80, 'after round 8, count them all', 30), thin(60, 480, 740, 480, INK, 4), t(400, 540, 'total:  ____', 32))
put('setup.g1.4', sq(0, 0, 800, 600, '#e3c590'), table_grid(40, 70, 720, 5, 8, ['round', 'sky card', 'soil card', 'trades', 'built'], 54, 26, [str(k) for k in range(1, 9)], [100, 160, 160, 150, 150]))
put('setup.g2.3', sq(0, 0, 800, 600, '#e3c590'), paper(220, 50, 360, 490), t(400, 100, 'my points', 32), ''.join(t(280 + (k // 8) * 180, 150 + (k % 8) * 42, f'{k + 1}', 25) + thin(310 + (k // 8) * 180, 152 + (k % 8) * 42, 380 + (k // 8) * 180, 152 + (k % 8) * 42, INK, 2) for k in range(16)), thin(240, 466, 560, 466, INK, 4), t(400, 515, 'total:  ____', 31))
tree_bg = lambda: sq(0, 0, 800, 600, '#f2d9a6')
def thing(x, y, b, s, y2=None): return G(b, x, y) + t(x, y2 or y + 100, s, 24)
spoon = el(0, 40, 26, 36, GREY) + rect(-6, -80, 12, 90, GREY, 5)
put('flow.a2', tree_bg(), thing(140, 170, rect(-80, -50, 160, 100, '#fff', 4), 'white sheet'), thing(400, 170, spoon, 'spoon'), thing(640, 150, glass(0, 0, 46, 30), 'magnifying glass', 270), thing(140, 420, path('M-90,50 Q-40,-50 0,-54 Q50,-50 90,50Z', GRAIN[0]) + leaf(-50, 10, 70, -20, '#b98a3a') + leaf(0, 30, 70, 10, '#c9a04a'), 'soil and dead leaves', 520), thing(400, 420, rect(-50, -60, 100, 120, '#4a90d9', 6) + rect(-28, -40, 56, 30, '#fff', 3), 'notebook', 520), thing(640, 420, pencil(-60, 30, 110, -25), 'pencil', 520))
lot = lambda r: el(0, 0, r, r, '#f1e2bd') + ''.join(el(r * .58 * math.cos(a), r * .58 * math.sin(a), r * .17, r * .13, '#8a6a45', math.degrees(a)) for a in [k * math.pi / 4 for k in range(8)]) + circ(0, 0, r * .12, '#8a6a45')
put('flow.a6', tree_bg(), thing(130, 150, rect(-90, -36, 160, 72, '#f1e2bd', 30) + G(lot(36), 62, 0), 'lotus stem', 240), thing(330, 150, thin(-50, 40, 50, -50, '#e2574c', 12), 'clean straw', 240), thing(510, 150, circ(0, 0, 40, '#eacb93'), 'atta dough', 240), thing(690, 150, path('M-70,-30 Q-60,50 0,50 Q60,50 70,-30Z', GREY) + el(0, -30, 70, 16, '#a9d6f5'), 'bowl of water', 240), thing(160, 420, path('M-80,-10 L30,-10 L30,16 L-60,16Z', '#dfe3ea') + rect(30, -14, 70, 34, WOODB, 8), 'knife (grown-up)', 520), thing(400, 400, glass(0, 0, 46, 30), 'magnifying glass', 520), thing(650, 420, rect(-50, -60, 100, 120, '#4a90d9', 6) + rect(-28, -40, 56, 30, '#fff', 3), 'notebook', 520))
put('spot.5', sq(0, 0, 800, 600, '#e9eef0'), sq(0, 470, 800, 130, '#b9a88c'), lp(400, LEAF, '#ecdf7a'), L(560, 190, 'green at the top', 27), L(560, 400, 'yellow at the', 27), L(560, 432, 'bottom', 27))

# ---- steps and flashcards drawn again
def spoonf(x, y, rot=0, full=False): return G(rect(-6, -190, 12, 170, '#c9ced8', 6) + el(0, 0, 24, 32, '#c9ced8') + (el(0, -2, 17, 22, GRAIN[0]) if full else ''), x, y, 1, rot)
def plate_(x, y, w, s, size=26): return rect(x - w / 2, y - 31, w, 44, '#fff', 8) + t(x, y, s, size)
put('setup.e1.3', table(), tt('The third cup: press the soil, then add more'), ''.join(cupsoil(x, 470, lv=l) + thin(x - 96, 332, x + 96, 332, RED, 6) + rect(x - 24, 400, 48, 46, '#fff', 6) + t(x, 434, '3', 32) for x, l in ((190, .42), (610, .48))),
    spoonf(190, 340), arr(270, 130, 270, 200, RED, 8), arr(350, 360, 450, 360, INK, 7), spoonf(660, 190, 75, True), ''.join(dot(600 + k * 9, 240 + k * 24 % 70, 6, GRAIN[0]) for k in range(5)), L(330, 290, 'line', 26, RED), arr(326, 284, 292, 322, RED, 5),
    t(190, 520, 'press down hard: it sinks', 26), t(610, 520, 'add soil and press again,', 26), t(610, 554, 'up to the line', 26))
def pan(x, lid): return rect(x - 128, 300, 30, 22, '#9aa3b3', 6) + rect(x + 98, 300, 30, 22, '#9aa3b3', 6) + path(f'M{x - 100},260 L{x - 92},420 L{x + 92},420 L{x + 100},260Z', '#c9ced8') + (path(f'M{x - 108},260 Q{x},200 {x + 108},260Z', '#b4bbc9') + circ(x, 222, 11, INK) if lid else el(x, 260, 100, 18, '#a9d6f5') + ''.join(circ(x + d, 258 + d % 7, 8, '#fff') for d in (-60, -25, 10, 48)) + ''.join(path(f'M{x + d},225 q-14,-20 0,-40 t0,-40', w=5, col='#8d93a3') for d in (-40, 0, 40)))
put('setup.e3.1', table(), rect(80, 440, 240, 30, '#4a4f66', 6), ''.join(poly([(x, 440), (x + 12, 420), (x + 24, 440)], '#f08a2c') for x in (130, 188, 246)), pan(200, False), G(pan(0, True), 600, 50), arr(350, 350, 450, 350, INK, 7),
    tt('A grown-up boils the water, then it cools'), t(200, 118, 'boil for 5 minutes', 28), t(600, 190, 'wait an hour or more', 28), t(600, 226, 'lid on', 27), t(200, 520, '700 millilitres of water', 27), t(600, 520, 'until it is as cool as tap water', 27))
lf_ = lambda x, f: f'<path class="o" d="M{x},480 C{x - 130},400 {x - 110},210 {x},130 C{x + 110},210 {x + 130},400 {x},480Z" fill="{f}"/>'
ve_ = lambda x: thin(x, 530, x, 165, DARK, 7) + ''.join(thin(x, y, x + d * 56, y - 44, DARK, 4) for y in (420, 350, 280) for d in (-1, 1))
put('term.4', tt('An older leaf, short of potassium'), lf_(220, '#a8703a'), G(lf_(0, '#e8cf4e').replace('class="o"', ''), 220, 29, .905), G(lf_(0, '#5fae4a').replace('class="o"', ''), 220, 76, .74), ve_(220), lf_(580, '#5fae4a'), ve_(580), t(220, 572, 'yellow and brown edges', 27), t(580, 572, 'healthy leaf', 27))
rootline = lambda a, b: 360 + 40 * math.sin((b - 90) / 130)   # the middle of the root at depth b
near = lambda a, b, r: (b < 500 + r and abs(a - rootline(a, b)) < 44 + r) or math.hypot(a - 470, b - 300) < 58 + r or (abs(b - 200) < 16 + r and 200 < a + r and a - r < 360) or (abs(b - 440) < 22 + r and 390 - r < a < 800)
tags = [(660, 180, 130), (130, 200, 150), (665, 300, 250), (640, 500, 220)]
clear = lambda a, b, r: near(a, b, r) or any(abs(a - x) < w / 2 + r + 4 and abs(b - y + 9) < 24 + r for x, y, w in tags)
rp = ' '.join(f'{rootline(0, y):.0f},{y}' for y in range(112, 500, 10))
put('roots.0', sq(0, 0, 800, 90, '#eef6e6'), soil(0, 90, 800, 510, seed=12, avoid=clear, film=False), tt('Soil: a shared home'), f'<polyline points="{rp}" fill="none" stroke="{INK}" stroke-width="58" stroke-linecap="round"/><polyline points="{rp}" fill="none" stroke="{ROOT}" stroke-width="50" stroke-linecap="round"/>',
    path('M368,206 C300,196 260,206 212,198', w=11, col=INK) + path('M368,206 C300,196 260,206 212,198', w=6, col=ROOT), circ(446, 300, 46, '#ea8fa4'), ''.join(el(446 + a, 300 + b, 8, 5, '#fff', k * 40) for k, (a, b) in enumerate(((-18, -14), (12, -20), (22, 8), (-4, 8), (-22, 16), (6, 28)))),
    path('M395,440 C480,420 560,460 640,436 S740,450 800,430 M560,446 C600,470 620,462 660,474', w=5, col='#8f6ad1'), plate_(130, 200, 150, 'root hair'), plate_(665, 300, 250, 'nodule: bacteria'), plate_(640, 500, 220, 'fungus thread'), plate_(660, 180, 130, 'air gap'), thin(540, 292, 494, 298, INK, 4))
kk = lambda x, y, s: t(x, y, s, 27, '#fff')
bug = ''.join(thin(d * 18, -4, d * 18 + e, 34, INK, 4) + thin(d * 18, 4, d * 18 + e, -34, INK, 4) for d, e in ((-1, -12), (0, 0), (1, 12)))
put('expl.17', sq(0, 0, 800, 600, '#8a6238'), sq(0, 0, 800, 76, PAGE), thin(0, 76, 800, 76, INK, 4), tt('Life in a spoonful of soil'),
    path('M60,190 C100,150 140,220 180,180 S240,170 260,190', w=32, col=INK) + path('M60,190 C100,150 140,220 180,180 S240,170 260,190', w=25, col='#e59aa0'), kk(160, 262, 'earthworm'),
    ''.join(path(d, w=5, col='#fff') for d in ('M320,180 C370,160 430,210 480,170', 'M390,182 C400,150 420,130 440,120', 'M400,184 C400,210 380,222 360,228', 'M440,186 C450,210 470,214 490,220')), kk(405, 262, 'fungus threads'), roots(650, 90, .8), kk(650, 262, 'root'),
    G(bug + el(0, 0, 50, 26, '#2f3a5c') + thin(-50, 0, 30, 0, '#8f9bc0', 3) + circ(54, 0, 15, '#2f3a5c'), 150, 350), kk(150, 424, 'beetle'), G(bug + el(-30, 0, 24, 15, '#a33b2a') + el(0, 0, 12, 9, '#a33b2a') + circ(26, 0, 14, '#a33b2a') + thin(34, -10, 52, -24, INK, 3) + thin(34, 10, 52, 24, INK, 3), 405, 350), kk(405, 424, 'ant'),
    G(''.join(thin(0, 0, 36 * math.cos(a), 30 * math.sin(a), INK, 4) for a in (.5, 1, 2.1, 2.6, -.5, -1, -2.1, -2.6)) + el(0, 0, 22, 18, '#e0a84a'), 650, 350), kk(650, 424, 'mite'),
    ''.join(rect(70 + k * 56, 490 + (k * 37) % 26, 24, 11, '#f5d97a', 6) for k in range(13)), kk(400, 568, 'bacteria: hundreds of millions, far too small to see'))
# a fungus living with a root: each label on its own white plate, no grain under it
u_ = lambda a, b, r: abs(a - 400) < 46 + r and b < 440 + r
tg = [(150, 226, 250), (654, 244, 264), (400, 560, 460)]
clr = lambda a, b, r: u_(a, b, r) or any(abs(a - x) < w / 2 + r + 4 and abs(b - y + 9) < (40 if x != 400 else 26) + r for x, y, w in tg) or (b > 290 - r and abs(a - 400) < 330 and abs(abs(a - 400) - (b - 290) * 1.5) < 16 + r) or (abs(b - 300) < 24 + r and 200 - r < a < 610 + r)
thr = ''.join(path(f'M{400 + d * 26},{y} C{400 + d * 120},{y + 20} {400 + d * 200},{y + 90} {400 + d * e},{y + f}', w=5, col='#fff') for d in (-1, 1) for y, e, f in ((340, 330, 180), (370, 260, 150), (400, 170, 120)))
put('term.16', sq(0, 0, 800, 76, '#eef6e6'), sq(0, 76, 800, 524, '#8a6238'), grains(0, 80, 800, 515, seed=8, sizes=(26, 18, 12), avoid=lambda a, b, r: clr(a, b, r) or (b > 320 - r and abs(a - 400) < 350), film=False), thin(0, 76, 800, 76, INK, 4), tt('A fungus and a root, trading'), thr,
    path('M366,76 L366,410 Q400,450 434,410 L434,76Z', ROOT), ''.join(path(f'M{x},{y} q18,12 0,26', w=5, col='#fff') for x in (358, 434) for y in (330, 360, 390)),
    arr(372, 300, 236, 300, GOLD, 10), arr(566, 300, 440, 300, BLUE, 10), rect(25, 190, 250, 76, '#fff', 8), t(150, 222, 'sugar', 27), t(150, 254, 'root to fungus', 25), rect(522, 190, 264, 76, '#fff', 8), t(654, 222, 'minerals and water', 26), t(654, 254, 'fungus to root', 25), plate_(400, 560, 460, 'white threads = the fungus'))
rh_ = lambda a, b, r: abs(a - 400 - 30 * math.sin(b / 60)) < 22 + r and b < 440 + r
put('term.8', tt('Soil air: the air in the gaps'), soil(60, 80, 680, 400, seed=21, avoid=rh_, film=False, gap=8), path('M' + ' L'.join(f'{400 + 30 * math.sin(b / 60):.0f},{b}' for b in range(80, 440, 8)), w=26, col=INK) + path('M' + ' L'.join(f'{400 + 30 * math.sin(b / 60):.0f},{b}' for b in range(80, 440, 8)), w=18, col='#f2c98a'),
    circ(120, 535, 15, GRAIN[0]), L(146, 544, 'grain of soil', 26), rect(345, 520, 34, 30, AIR, 0), L(392, 544, 'air', 26), rect(480, 524, 50, 20, '#f2c98a', 8), L(544, 544, 'root hair', 26))

os.makedirs(D, exist_ok=True)
for k, v in out.items(): open(f'{D}/{k}.svg', 'w').write(wrap(v))
print(len(out))

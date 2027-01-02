"""The pictures of sci.what-is-life.cells-divide.L4: cards, steps, flashcards, story and game cards.
python3 app/build/drawings_py/rw_cells_divide_L4.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. The same things look the same everywhere: cells peach, nucleus purple, a chromosome a coloured rod
(red and blue are one size, green and yellow another), DNA letters A red, T blue, C green, G yellow."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big, TEAL
O = sys.argv[1]
W, CELL, NUC, RED, BLU, GRN, YEL = '#ffffff', '#ffdcae', '#b9a0e6', '#e8593b', '#4aa3df', '#7ab648', '#f6c744'
SKIN, GREY, STEEL, TABLE, TIS, LEAF, DEAD = '#b97a4b', '#8f8f98', '#c9ced8', '#e3b778', '#e9f4fb', '#5fae4a', '#d9c3a0'
CHANA = '#a8713c'
LET = dict(A=RED, T=BLU, C=GRN, G=YEL); PAIR = dict(A='T', T='A', C='G', G='C')
def save(key, title, body, foot=None):
    t = big(400, 50, title, 34 if len(title) < 38 else 29) if title else ''
    f = big(400, 580, foot, 27 if len(foot) < 50 else 24, TEAL) if foot else ''
    for k in key.split(): open(f'{O}/{k}.svg', 'w').write(wrap(t + body + f))
def lab(x, y, s, size=25, col=INK, a='middle'): return ''.join(big(x, y + k * (size + 5), t, size, col, a) for k, t in enumerate(s.split('|')))
def arr(x1, y1, x2, y2, w=6, col=INK, h=19):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2) + dot(x2, y2, 6)
def cell(x, y, r, col=CELL, nc=NUC, n=.36): return circ(x, y, r, col) + circ(x, y, r * n, nc)
def rod(x, y, h, col, rot=0): return g(rect(-h * .13, -h / 2, h * .26, h, col, h * .13), x, y, 1, rot)
def xx(x, y, h, col, rot=0): return g(rod(0, 0, h, col, 24) + rod(0, 0, h, col, -24) + dot(0, 0, h * .09), x, y, 1, rot)
def base(x, y, l, d=1, w=22, H=46, t=10):
    e = {'A': f'L{w},{H - t} L0,{H + t} L{-w},{H - t}', 'T': f'L{w},{H + t} L0,{H - t} L{-w},{H + t}',
         'C': f'L{w},{H - t} Q0,{H + 3 * t} {-w},{H - t}', 'G': f'L{w},{H + t} Q0,{H - 3 * t} {-w},{H + t}'}[l]
    return f'<g transform="translate({x} {y}) scale(1 {d})"><path class="o" d="M{-w},0 L{w},0 {e}Z" fill="{LET[l]}"/></g>' + big(x, y + d * H * .42 + 9, l, 25)
def strand(x, y, s, d=1, step=54, w=22, H=46, rail='#6b7aa8'):
    n = len(s); return ''.join(base(x + k * step, y, c, d, w, H) for k, c in enumerate(s)) + rect(x - 32, y - 8 - 6 * d, (n - 1) * step + 64, 16, rail, 8)
def ladder(x, y, s, new=None, **k):
    r2 = '#e59a2e' if new == 'b' else '#6b7aa8'; r1 = '#e59a2e' if new == 't' else '#6b7aa8'
    return strand(x, y, s, 1, rail=r1, **k) + strand(x, y + 92, ''.join(PAIR[c] for c in s), -1, rail=r2, **k)
def twist(x, y, L, amp=40, n=2.0, w=8):
    b = ''; N = 120; f = lambda i, s: (round(x + L * i / N, 1), round(y + s * amp * math.sin(2 * math.pi * n * i / N), 1)); R = random.Random(4)
    for i in range(3, N, 5):
        if abs(math.sin(2 * math.pi * n * i / N)) > .25:
            p = R.choice('ATCG'); (a, c), (_, e) = f(i, 1), f(i, -1); b += line([(a, c), (a, y)], 7, f'stroke="{LET[p]}"') + line([(a, y), (a, e)], 7, f'stroke="{LET[PAIR[p]]}"')
    return b + line([f(i, 1) for i in range(N + 1)], w, 'stroke="#6b7aa8"') + line([f(i, -1) for i in range(N + 1)], w, 'stroke="#8f9cc4"')
def sprout(x, y, L, rot=0, dots=(), mm=10, cut=False, h=11):
    """a kala chana sprout: the brown seed at (x,y), with the small beak that the root comes out beside, the root going right, its tip at L; dots are millimetres back from the tip"""
    tip = f'L{L},{-h * .55} L{L},{h * .55}' if cut else f'L{L - 14},{-h * .6} Q{L + 2},0 {L - 14},{h * .6}'
    b = path(f'M6,{-h} {tip} L6,{h}Z', '#fffdf2') + poly([(14, -17), (37, -3), (20, 12)], CHANA) + el(-3, 0, 27, 23, CHANA) + path('M-20,-7 Q-8,-15 4,-10', 'none', 3, '#6b431f') + path('M-18,8 Q-6,2 8,8', 'none', 3, '#6b431f')
    return g(b + ''.join(dot(L - d * mm, 0, 5) for d in dots), x, y, 1, rot)
def ruler(x, y, mm, n, every=5, h=58): # n millimetres, mm px each
    return rect(x - 14, y, mm * n + 28, h, '#f6d27a', 5) + ''.join(thin(x + k * mm, y, x + k * mm, y + (24 if k % every == 0 else 13), INK, 3) for k in range(n + 1)) + ''.join(big(x + k * mm, y + 49, str(k), 23) for k in range(0, n + 1, every))
def plate(x, y, rx=170, ry=62): return el(x, y + 8, rx, ry, STEEL) + el(x, y, rx, ry, '#dfe4ec') + el(x, y, rx * .84, ry * .78, TIS)
def tag(x, y, s, w=46): return rect(x - w / 2, y - 24, w, 46, W, 6) + big(x, y + 9, s, 28)
def table(y=420): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{TABLE}"/>'
def scissors(x, y, s=1, rot=0, open_=14):
    b = ''.join(g(poly([(-7, 6), (0, -112), (9, 6)], STEEL) + f'<ellipse cx="{-d * 8}" cy="52" rx="19" ry="30" fill="none" stroke="{RED}" stroke-width="11"/>' + line([(0, 4), (-d * 4, 24)], 9, f'stroke="{RED}"'), 0, 0, 1, d * open_) for d in (1, -1))
    return g(b + dot(0, 0, 6), x, y, s, rot)
def child(x, y, s=1, top=BLU, hair='#2a2030', bun=False, arm=None, sleep='#2a2030'):
    b = (circ(34, -52, 18, hair) if bun else '') + path('M-46,160 Q-50,66 0,62 Q50,66 46,160Z', top)
    b += circ(0, 10, 50, SKIN) + path('M-50,10 Q-52,-50 0,-48 Q52,-50 50,10 Q30,-20 0,-18 Q-30,-20 -50,10Z', hair) + dot(-17, 14, 5) + dot(17, 14, 5) + path('M-12,32 Q0,42 12,32', 'none', 4)
    if arm: b += line([(arm[0] > 0 and 30 or -30, 95), arm], 24, f'stroke="{INK}"') + line([(arm[0] > 0 and 30 or -30, 95), arm], 17, f'stroke="{SKIN}"')
    return g(b, x, y, s)
def finger(x, y, s=1, rot=0): return g(rect(-20, -16, 130, 32, SKIN, 16) + rect(80, -40, 110, 90, SKIN, 26) + path('M84,8 L120,8', 'none', 3) + path('M84,28 L120,28', 'none', 3) + el(-8, 0, 9, 9, '#f0c8a8'), x, y, s, rot)
def sheet(x, y, w, h, rot=0): return g(rect(-w / 2, -h / 2, w, h, W, 3), x, y, 1, rot)
def pencil(x, y, rot=-35, s=1): return g(rect(-60, -8, 110, 16, YEL, 3) + poly([(50, -8), (74, 0), (50, 8)], '#f3ddb5') + rect(-74, -8, 16, 16, '#f4a6b8', 3), x, y, s, rot)
def lens(x, y, r=60): return line([(x + r * .7, y + r * .7), (x + r * 1.6, y + r * 1.6)], 18) + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#eaf6fd" fill-opacity=".75" style="stroke-width:8"/>'
def tape(x, y, w=110, rot=0): return g(rect(-w / 2, -22, w, 44, '#dfeaf2', 2, 'fill-opacity=".8"'), x, y, 1, rot)
def book(x, y, s=1, l='#fff', r='#fff', lt='', rt=''): return g(path('M0,-40 Q-50,-62 -96,-44 L-96,44 Q-50,26 0,48Z', l) + path('M0,-40 Q50,-62 96,-44 L96,44 Q50,26 0,48Z', r) + lab(-48, 6, lt, 23) + lab(48, 6, rt, 23), x, y, s)
def rodset(x, y, h=44, gap=20, n=4): return ''.join(rod(x + (k - 1.5) * gap, y, h if k < 2 else h * .68, c) for k, c in enumerate((RED, BLU, GRN, YEL)))

# ---- card 0: one cell becomes two
c1 = f'<path class="o" d="M150,300 Q140,140 320,130 Q520,110 530,300 Q530,480 350,480 Q160,490 150,300Z" fill="{CELL}" style="stroke-width:9"/>' + circ(345, 300, 78, NUC) + ''.join(dot(x, y, 8, '#e59a55') for x, y in ((215, 240), (245, 390), (440, 210), (470, 360), (300, 190), (400, 430), (210, 320)))
save('expl.0.0 term.16', 'One cell, seen very big', c1 + ptr(595, 200, 515, 220) + lab(600, 190, 'her skin', 27, a='start') + ptr(595, 300, 400, 300) + lab(600, 292, 'the nucleus,|a round bag', 27, a='start') + ptr(595, 430, 445, 400) + lab(606, 425, 'watery jelly|and small parts', 24, a='start'))
def pinch(x, y, r, d, col=CELL, nuc=True):
    k = r * .45; b = f'M{x - d},{y - r} Q{x},{y - r * 1.02 + (r - k) * 1.1} {x + d},{y - r} A{r},{r} 0 0 1 {x + d},{y + r} Q{x},{y + r * 1.02 - (r - k) * 1.1} {x - d},{y + r} A{r},{r} 0 0 1 {x - d},{y - r}Z'
    return path(b, col) + (circ(x - d, y, r * .36, NUC) + circ(x + d, y, r * .36, NUC) if nuc else '')
save('expl.0.1', 'A cell divides', cell(95, 270, 52) + arr(158, 270, 196, 270) + cell(290, 270, 80) + arr(376, 270, 404, 270) + pinch(520, 270, 58, 44) + arr(632, 270, 660, 270) + cell(728, 205, 52) + cell(728, 330, 52)
     + lab(95, 440, 'one cell') + lab(290, 440, 'she grows') + lab(520, 440, 'she gets a waist|in the middle') + lab(715, 440, 'two daughter|cells'))
def tree():
    b = ''; rows = [(100, 1, 42), (215, 2, 42), (340, 4, 40), (470, 8, 34)]; xs = lambda n: [70 + 560 * (k + .5) / n for k in range(n)]
    for (y, n, r), (y2, n2, r2) in zip(rows, rows[1:]):
        for k, x in enumerate(xs(n)): b += line([(x, y), (xs(n2)[2 * k], y2)], 5) + line([(x, y), (xs(n2)[2 * k + 1], y2)], 5)
    for y, n, r in rows: b += ''.join(cell(x, y, r) for x in xs(n)) + big(720, y + 12, str(n), 36, TEAL)
    return b
save('expl.0.2', None, tree(), 'Every cell in a row splits into two in the next row.')
# ---- card 1: instructions
halfl = path('M-96,-44 Q-50,-62 -4,-42 L8,-20 L-6,0 L8,22 L-4,46 Q-50,26 -96,44Z', '#fff3c9') + lab(-52, 8, 'dal', 27); halfr = path('M96,-44 Q50,-62 6,-42 L18,-20 L4,0 L18,22 L6,46 Q50,26 96,44Z', '#fff3c9') + lab(56, 8, 'rice', 27)
save('expl.1.0', 'One cookery book and two houses', g(halfl, 160, 190, 1.1) + g(halfr, 250, 190, 1.1) + lab(205, 300, 'torn in two:|each house has half') + thin(400, 110, 400, 500, '#c9b894') + book(600, 170, 1, '#fff3c9', '#fff3c9', 'dal', 'rice') + book(600, 300, 1, '#fff3c9', '#fff3c9', 'dal', 'rice') + lab(600, 405, 'copied first: each|house has all of it'), 'A cell copies her instructions before she splits.')
sq = 'GATTCACCATG'
save('expl.1.1', 'Where the instructions are', cell(135, 210, 95) + path('M112,205 Q125,180 138,205 T160,212 Q150,232 130,222 T112,228', 'none', 4) + lab(135, 350, 'a cell and|her nucleus') + thin(160, 190, 330, 130) + thin(160, 228, 330, 292) + circ(430, 210, 118, '#efe8fb') + path('M345,225 Q365,130 405,190 T455,215 T500,160 Q535,215 470,265 T390,270 T350,250', 'none', 8, '#6b5bb0') + lab(430, 365, 'inside it: one|long thread, DNA') + thin(500, 160, 606, 150) + thin(510, 200, 606, 290) + rect(606, 120, 176, 200, W, 12) + ''.join(big(640 + 36 * (k % 4), 168 + 52 * (k // 4), c, 32, {'A': '#c23a1c', 'T': '#1f78b4', 'C': '#4c8a1f', 'G': '#a87700'}[c]) for k, c in enumerate('GATTCACCATGA')) + lab(694, 365, 'the thread has|four letters'), 'The order of the letters is what the instruction says.')
# ---- card 2: copying DNA
s5 = 'ATTCGA'
save('expl.2.0', 'DNA is a twisted ladder', twist(90, 165, 620, 52, 2.5) + lab(400, 265, 'twisted, as in the cell') + arr(400, 285, 400, 325) + ladder(265, 360, s5), 'The same ladder untwisted: two sides, and letters across.')
term2 = twist(60, 250, 680, 70, 2.5, 10) + ''.join(rect(130 + 150 * k, 420, 60, 60, LET[c], 8) + big(160 + 150 * k, 462, c, 34) for k, c in enumerate('ATCG'))
save('term.2', 'DNA', term2, 'Four kinds of letters, in a long order')
def pr(x, a, b, gp): return base(x, 150 - gp, a, 1, 56, 100, 24).replace('font-size:25px', 'font-size:46px') + base(x, 350 + gp, b, -1, 56, 100, 24).replace('font-size:25px', 'font-size:46px')
save('expl.2.1', 'Which letters fit together?', pr(110, 'A', 'T', 0) + pr(290, 'C', 'G', 0) + thin(400, 100, 400, 470, '#c9b894') + pr(510, 'A', 'C', 16) + pr(690, 'G', 'T', 16) + lab(200, 430, 'A fits T, C fits G', 29, '#2f7d32') + lab(600, 430, 'these don\'t fit', 29, '#b3261e'), 'The shapes here are only to show which ones hold on.')
def zipd():
    b = ''; top, n = 'ATTCGA', 54; x0 = 50
    for k, c in enumerate('ATTCGA'):
        up = 0 if k < 2 else min(74, (k - 1) * 30); x = x0 + k * n
        b += base(x, 150 - up * .5, c) + base(x, 242 + up * .5, PAIR[c], -1)
        if k: pass
    return b
def zip3():
    o, nw = '#6b7aa8', '#e59a2e'
    a = ladder(70, 105, 'ATTC')
    b = strand(330, 75, 'ATTC') + strand(330, 75 + 190, 'TAAG', -1)
    for x, y, c, r in ((520 + 42, 120, 'A', 20), (555, 190, 'T', -25), (555, 262, 'G', 15)): b += g(base(0, -20, c, 1, 18, 34, 8), x, y, 1, r)
    c = ladder(400 - 255, 375, 'ATTC', 'b') + ladder(400 + 95, 375, 'ATTC', 't')
    return a + arr(262, 150, 292, 150) + b + lab(150, 250, '1. one ladder') + lab(412, 322, '2. opened, and loose letters come', 24) + c + lab(165, 535, '3. two ladders, the same as the first one', 25, INK, 'start')
save('expl.2.2', None, zip3() + rect(620, 90, 160, 16, '#6b7aa8', 8) + lab(700, 138, 'old side', 24) + rect(620, 185, 160, 16, '#e59a2e', 8) + lab(700, 233, 'new side', 24))
# ---- card 3: chromosomes
reel = rect(-50, -70, 100, 20, '#c98f5a', 6) + rect(-50, 50, 100, 20, '#c98f5a', 6) + rect(-34, -50, 68, 100, RED, 4) + ''.join(thin(-34, y, 34, y + 8, '#a8331a', 3) for y in range(-42, 44, 12))
save('expl.3.0', 'How does a long thread fit in a small place?', g(reel, 120, 230, 1.2) + lab(120, 350, 'thread|on a reel') + path('M250,120 Q300,250 270,330 T250,470', 'none', 5, '#6b5bb0') + ''.join(circ(330 + 34 * (k % 3) + (17 if (k // 3) % 2 else 0), 150 + 62 * (k // 3), 17, '#f2c38a') + path(f'M{311 + 34 * (k % 3) + (17 if (k // 3) % 2 else 0)},{146 + 62 * (k // 3)} h38', 'none', 5, '#6b5bb0') for k in range(15)) + lab(355, 455, 'DNA wound|on tiny balls') + lab(255, 100, 'DNA', 25) + arr(460, 270, 510, 270) + rod(590, 270, 240, RED) + lab(620, 455, 'wound up again:|one chromosome'), 'Not to scale: really the thread is far, far thinner.')
def pairs46():
    b = circ(330, 310, 228, CELL) + circ(330, 310, 212, '#efe8fb'); R = random.Random(2); cols = [3, 5, 6, 5, 4]; k = 0
    for r, n in enumerate(cols):
        for i in range(n):
            h = 74 - k * 1.9; x = 330 + (i - (n - 1) / 2) * 66; y = 158 + r * 78; b += rod(x - 11, y, h, BLU) + rod(x + 11, y, h, RED); k += 1
    return b
save('expl.3.1', 'The 46 chromosomes of one cell', pairs46() + rod(620, 190, 60, RED) + lab(648, 182, '23 from|the egg cell', 25, a='start') + rod(620, 300, 60, BLU) + lab(648, 292, '23 from the|sperm cell', 25, a='start') + lab(690, 400, '23 pairs make 46', 25), None)
save('expl.3.2', 'The same chromosome at three times', path('M70,160 Q190,150 150,220 T100,270 Q60,330 170,320 T190,400', 'none', 9, RED) + lab(130, 460, 'most days: loose|and spread out') + arr(232, 270, 282, 270) + path('M340,160 Q440,150 410,220 T370,270 Q330,330 430,320 T450,400', 'none', 9, RED) + path('M360,170 Q460,160 430,230 T390,280 Q350,340 450,330 T470,410', 'none', 9, '#f0907a') + lab(400, 460, 'copied: now there|are two of it') + arr(512, 270, 562, 270) + xx(660, 275, 220, RED) + lab(660, 460, 'wound up tight:|the two look like X'), None)
# ---- card 4: numbers
def fly(x, y): return g(el(0, 6, 12, 22, '#b98a4a') + el(-16, 8, 9, 26, '#dfeaf2', 24) + el(16, 8, 9, 26, '#dfeaf2', -24) + circ(0, -20, 11, '#8a5a2a') + dot(-7, -22, 4, RED) + dot(7, -22, 4, RED), x, y)
def deer(x, y, s=1, c='#b9733a', ears=14): return g(rect(-46, -22, 84, 40, c, 18) + ''.join(rect(dx, 10, 9, 46, c, 4) for dx in (-40, -24, 14, 28)) + poly([(22, -12), (44, -58), (58, -52), (42, 4)], c) + el(60, -62, 20, 13, c, 12) + el(44, -80, 6, ears, c, -14) + dot(64, -65, 3), x, y, s)
def rice(x, y): return g(''.join(path(f'M0,40 Q{dx * .3},-10 {dx},-34', 'none', 5, LEAF) for dx in (-34, -12, 14, 36)) + ''.join(el(36 + dx, -34 + dy, 6, 10, YEL, 30) for dx, dy in ((0, 0), (8, 12), (-6, -10), (12, 26))), x, y)
def human(x, y): return child(x, y - 30, .48, GRN)
def dog(x, y): return g(rect(-44, -18, 78, 36, '#c9a06a', 16) + ''.join(rect(dx, 8, 10, 36, '#c9a06a', 4) for dx in (-38, -22, 10, 24)) + circ(42, -32, 20, '#c9a06a') + el(28, -34, 7, 15, '#8a5a2a', 12) + dot(48, -36, 3) + dot(61, -28, 4) + path('M-44,-8 Q-66,-20 -60,-40', 'none', 7, '#8a5a2a'), x, y)
save('expl.4.0', 'How many chromosomes in one cell?', ''.join(f(x + 120, y + 76) + big(x + 120, y + 166, n, 25) + big(x + 120, y + 204, c, 34, TEAL) for (f, n, c), (x, y) in zip([(deer, 'muntjac deer', '6 or 7'), (fly, 'fruit fly', '8'), (rice, 'rice plant', '24'), (human, 'human', '46'), (dog, 'dog', '78')], [(20, 85), (280, 85), (540, 85), (150, 330), (410, 330)])), None)
# ---- card 5: mitosis with four chromosomes
def big_cell(rx=250, ry=185): return el(400, 300, rx, ry, CELL)
def poles(x1=175, x2=625): return dot(x1, 300, 11, '#7a5230') + dot(x2, 300, 11, '#7a5230')
CH = [(RED, 92), (BLU, 92), (GRN, 64), (YEL, 64)]
save('expl.5.0', 'First: wound up tight', big_cell() + f'<ellipse cx="400" cy="300" rx="150" ry="128" fill="#efe8fb" stroke="#8d79c4" stroke-width="5" stroke-dasharray="16 16"/>' + ''.join(xx(x, y, h, c, r) for (c, h), (x, y, r) in zip(CH, ((340, 250, 20), (455, 260, -35), (350, 355, 60), (450, 350, 10)))) + ptr(690, 180, 530, 235) + lab(700, 130, 'the nucleus|comes apart') + ptr(150, 510, 340, 380) + lab(160, 540, 'an X: a chromosome and its copy', 25, a='start'))
ys = (185, 262, 340, 408)
save('expl.5.1', 'Then: lined up in the middle', big_cell() + ''.join(thin(175, 300, 384, y, '#7a5230') + thin(625, 300, 416, y, '#7a5230') for y in ys) + ''.join(xx(400, y, h * .8, c) for (c, h), y in zip(CH, ys)) + poles() + ptr(110, 130, 265, 245) + lab(110, 90, 'spindle threads,|from this end') + ptr(690, 130, 535, 245) + lab(690, 90, 'and from|that end'), 'Pulled from both sides, each X stays in the middle.')
save('expl.5.2', 'Then: pulled apart', big_cell(280) + ''.join(thin(150, 300, 262, 300 + (y - 300) * .8, '#7a5230') + thin(650, 300, 538, 300 + (y - 300) * .8, '#7a5230') for y in ys) + ''.join(path(f'M{x + d * h * .3},{yy - h * .36} L{x},{yy} L{x + d * h * .3},{yy + h * .36}', 'none', h * .3) + path(f'M{x + d * h * .3},{yy - h * .36} L{x},{yy} L{x + d * h * .3},{yy + h * .36}', 'none', h * .3 - 7, c) for (c, h0), y in zip(CH, ys) for h, yy in [(h0 * .72, 300 + (y - 300) * .8)] for x, d in ((268, 1), (532, -1))) + poles(150, 650) + arr(375, 300, 335, 300) + arr(425, 300, 465, 300), 'One copy of each colour goes to each end.')
save('expl.5.3', 'And then: two cells', g(pinch(0, 0, 105, 92, CELL, False), 400, 200, 1) + circ(300, 200, 62, '#efe8fb') + circ(500, 200, 62, '#efe8fb') + rodset(300, 200) + rodset(500, 200) + arr(400, 318, 400, 352) + ''.join(circ(x, 445, 84, CELL) + circ(x, 445, 56, '#efe8fb') + rodset(x, 445, 40, 18) for x in (290, 510)) + lab(660, 190, 'a waist', 26, a='start') + '', 'Each new cell has red, blue, green and yellow.')
pan = lambda x, y, b, t: rect(x, y, 350, 225, W, 12) + g(b, x + 175, y + 100, .44) + big(x + 175, y + 212, t, 25)
mini = {1: el(0, 0, 250, 185, CELL) + circ(0, 0, 140, '#efe8fb') + ''.join(xx(x, y, h, c, r) for (c, h), (x, y, r) in zip(CH, ((-60, -50, 20), (55, -40, -35), (-50, 55, 60), (50, 50, 10)))),
        2: el(0, 0, 250, 185, CELL) + ''.join(thin(-225, 0, 0, y - 300, '#7a5230', 5) + thin(225, 0, 0, y - 300, '#7a5230', 5) for y in ys) + ''.join(xx(0, y - 300, h * .8, c) for (c, h), y in zip(CH, ys)),
        3: el(0, 0, 290, 185, CELL) + ''.join(thin(d * 260, 0, d * 130, (k - 1.5) * 62, '#7a5230', 5) + rod(d * 130, (k - 1.5) * 62, h * .9, c, 90) for d in (-1, 1) for k, (c, h) in enumerate(CH)),
        4: pinch(0, 0, 150, 135, CELL, False) + ''.join(circ(d * 145, 0, 88, '#efe8fb') + rodset(d * 145, 0, 70, 30) for d in (-1, 1))}
save('term.5', 'Mitosis', pan(40, 80, mini[1], '1. copied and wound up') + pan(410, 80, mini[2], '2. lined up') + pan(40, 325, mini[3], '3. pulled apart') + pan(410, 325, mini[4], '4. split in two'))
# ---- card 6, 7: plant cell, bacterium, yeast
def plantc(mid): return rect(440, 130, 300, 190, '#8cc06a', 12) + rect(454, 144, 272, 162, '#dff0cf', 8) + circ(520, 225, 34, NUC) + circ(660, 225, 34, NUC) + mid
save('expl.6.0', 'Two ways to finish', pinch(205, 225, 92, 76) + lab(205, 375, 'animal cell: soft,|so she gets a waist') + plantc(rect(583, 182, 14, 86, '#4f8f35', 5)) + arr(590, 174, 590, 152, 5) + arr(590, 276, 590, 298, 5) + lab(590, 375, 'plant cell: a new wall grows|from the middle outwards', 24) + ptr(640, 104, 640, 134) + lab(640, 96, 'her stiff wall', 24), None)
def rodb(x, y, w, loops, waist=False):
    b = (path(f'M{x - w / 2 + 40},{y - 40} L{x - 14},{y - 40} L{x},{y - 20} L{x + 14},{y - 40} L{x + w / 2 - 40},{y - 40} A40,40 0 0 1 {x + w / 2 - 40},{y + 40} L{x + 14},{y + 40} L{x},{y + 20} L{x - 14},{y + 40} L{x - w / 2 + 40},{y + 40} A40,40 0 0 1 {x - w / 2 + 40},{y - 40}Z', '#a9d8a0') if waist else rect(x - w / 2, y - 40, w, 80, '#a9d8a0', 40))
    return b + ''.join(f'<ellipse cx="{x + dx}" cy="{y}" rx="26" ry="17" fill="none" stroke="{RED}" stroke-width="6"/>' for dx in loops)
save('expl.7.0 term.12', 'How a bacterium divides', rodb(180, 170, 150, (0,)) + lab(180, 250, 'one bacterium. Her DNA|is one loop (red)', 24) + arr(330, 170, 380, 170) + rodb(570, 170, 220, (-50, 50)) + lab(570, 250, 'she copies the loop|and grows longer', 24) + arr(570, 320, 570, 350) + rodb(570, 410, 230, (-60, 60), True) + lab(570, 490, 'she gets a waist', 24) + arr(430, 410, 380, 410) + rodb(95, 410, 140, (0,)) + rodb(265, 410, 140, (0,)) + lab(180, 490, 'two bacteria', 24))
save('expl.7.1 term.13', 'How a yeast cell makes a bud', ''.join(circ(x, 260, 78, '#f5e3a3') + (circ(x + 70, 190, r, '#f5e3a3') if r else '') + circ(x - 10, 268, 26, NUC) + (circ(x + 74, 186, 15, NUC) if r > 30 and r < 50 else '') for x, r in ((120, 0), (330, 24), (545, 46))) + lab(120, 385, 'one|yeast cell') + lab(330, 385, 'a small bump|comes out') + lab(555, 385, 'it grows and gets|a full set of DNA', 24) + circ(748, 190, 42, '#f5e3a3') + circ(748, 190, 15, NUC) + arr(668, 188, 698, 188, 5) + lab(735, 285, 'and breaks|off', 24), 'The new cell is smaller than the old one, and then she grows.')
# ---- card 8: skin
def skin(path_=False):
    b = ''; R = random.Random(5)
    for r in range(7):
        y = 105 + r * 15
        for k in range(8): b += el(48 + k * 66 + (r % 2) * 16, y, 34, 7, DEAD)
    for r, (h, n, w) in enumerate(((16, 8, 68), (22, 9, 61), (27, 10, 55))):
        y = 226 + sum((36, 48)[:r]);
        for k in range(n): b += el(45 + (k + .2) * w, y, w / 2 - 2, h * .8 + 2, '#f7c99a') + el(45 + (k + .2) * w, y, 8 + r * 2, 4 + r * 2, NUC)
    for k in range(13): b += rect(18 + k * 42, 345, 40, 56, CELL, 9) + circ(38 + k * 42, 373, 11, NUC)
    b += pinchv(18 + 4 * 42, 345) + pinchv(18 + 9 * 42, 345)
    return b + f'<rect x="10" y="404" width="556" height="76" fill="#f3a9a0"/>'
def pinchv(x, y): return rect(x, y - 2, 40, 30, '#ffc27a', 9) + rect(x, y + 28, 40, 30, '#ffc27a', 9) + circ(x + 20, y + 13, 8, NUC) + circ(x + 20, y + 43, 8, NUC)
save('expl.8.0', 'A thin slice of your skin, seen very big', skin() + lab(590, 128, 'dead cells,|flat and dry', 25, a='start') + lab(590, 232, 'living cells|going up', 25, a='start') + lab(590, 350, 'bottom layer,|where cells|divide (orange)', 25, a='start') + lab(590, 450, 'the deeper|part of skin', 25, a='start'))
save('expl.8.1', 'One cell on her way up', arr(60, 480, 60, 100, 7, TEAL) + lab(60, 520, 'about|a month', 24, TEAL) + pinchv(180, 420) + lab(260, 445, 'a cell at the bottom divides', 25, a='start') + el(200, 345, 46, 32, '#f7c99a') + circ(200, 345, 13, NUC) + lab(290, 352, 'new cells come in below and push her up', 24, a='start') + el(200, 262, 56, 22, '#f2c08a') + el(200, 262, 16, 7, NUC) + lab(290, 270, 'she fills with tough stuff and gets flat', 24, a='start') + el(200, 188, 62, 11, DEAD) + lab(290, 196, 'she dies, and she is dry and flat now', 24, a='start') + g(el(0, 0, 60, 9, DEAD), 215, 118, 1, -16) + lab(300, 124, 'she rubs off on your towel', 25, a='start'))
# ---- card 9: root
def rootz(x=300, top=70):
    b = ''
    for c in range(6):
        y = top
        for h in (118, 118): b += rect(x + c * 30, y, 30, h, '#fbf3da', 3); b += dot(x + 15 + c * 30, y + h / 2, 5, '#8d79c4'); y += h
        for h in (62, 42, 28): b += rect(x + c * 30, y, 30, h, '#d6ecc4', 3) + dot(x + 15 + c * 30, y + h / 2, 5, '#8d79c4'); y += h
        for k in range(5): b += rect(x + c * 30, y, 15, 15, YEL, 2) + rect(x + c * 30 + 15, y, 15, 15, YEL, 2); y += 15
    for y in range(top + 20, top + 220, 28): b += thin(x, y, x - 70, y - 8, INK, 4) + thin(x + 180, y, x + 250, y - 8, INK, 4)
    return b + path(f'M{x - 4},{y0(top)} h188 Q{x + 176},{y0(top) + 76} {x + 90},{y0(top) + 80} Q{x + 4},{y0(top) + 76} {x - 4},{y0(top)}Z', '#c98f5a')
def y0(top): return top + 118 * 2 + 62 + 42 + 28 + 75
save('expl.9.0', None, rootz(220, 20) + lab(510, 110, 'finished cells, with thin|hairs that take in water', 25, a='start') + ptr(500, 330, 405, 330) + lab(510, 322, 'cells who are drinking|water and getting long', 25, a='start') + ptr(500, 430, 405, 430) + lab(510, 424, 'small cells who divide:|the meristem', 25, a='start') + ptr(500, 505, 395, 505) + lab(510, 512, 'the cap', 25, a='start') + arr(110, 400, 110, 540, 7, TEAL) + lab(110, 350, 'the way|she grows', 24, TEAL))
save('expl.9.1', 'One cell gets long, and the tip moves on', ''.join(rect(x, 110, 70, 330 - h, '#fbf3da', 4) + rect(x, 440 - h, 70, h, YEL if k == 0 else '#d6ecc4', 5) + circ(x + 35, 440 - h / 2, 11, NUC) + path(f'M{x - 4},{440 + (h - 22)} h0', 'none') for k, (x, h) in enumerate(())) + ''.join(rect(x, 110, 80, 90, '#fbf3da', 4) + rect(x, 200, 80, h, c, 6) + circ(x + 40, 200 + h / 2, 11, NUC) + rect(x, 200 + h, 80, 24, YEL, 4) + path(f'M{x - 3},{224 + h} h86 Q{x + 80},{262 + h} {x + 40},{264 + h} Q{x},{262 + h} {x - 3},{224 + h}Z', '#c98f5a') for x, h, c in ((110, 26, YEL), (350, 100, '#d6ecc4'), (590, 230, '#d6ecc4'))) + arr(215, 250, 325, 250) + arr(455, 250, 565, 250) + lab(150, 365, 'just made') + lab(390, 430, 'some hours|later') + lab(735, 300, 'long now') , 'The cells above stay where they are. The cap is pushed down.')
# ---- card 10: the egg
def clump(x, y, n, r):
    P = {1: [(0, 0)], 2: [(-.95, 0), (.95, 0)], 4: [(-.95, -.95), (.95, -.95), (-.95, .95), (.95, .95)], 8: [(-1.9, -1), (0, -1.5), (1.9, -1), (-1.9, 1), (0, 1.6), (1.9, 1), (-.9, 0), (.9, 0)]}[n]
    return ''.join(cell(x + a * r, y + b * r, r) for a, b in P)
ball = circ(700, 230, 72, '#d6ecf7') + ''.join(circ(700 + 66 * math.cos(a * math.pi / 9), 230 + 66 * math.sin(a * math.pi / 9), 13, CELL) for a in range(18)) + ''.join(circ(x, y, 12, '#f2b0a0') for x, y in ((655, 222), (665, 245), (680, 205), (678, 228), (690, 250)))
save('expl.10.0', 'The first days', clump(65, 230, 1, 42) + clump(200, 230, 2, 29) + clump(345, 230, 4, 27) + clump(495, 230, 8, 19) + ball + ''.join(arr(x, 230, y, 230, 5) for x, y in ((112, 138), (262, 288), (404, 432), (558, 612))) + lab(65, 350, '1 cell') + lab(200, 350, '2, after|about a day') + lab(345, 350, '4') + lab(495, 350, '8') + lab(690, 350, 'a ball of about|100, in 5 or 6 days', 24), 'All of this is still smaller than a grain of sugar.')
rows = [('1', '2'), ('3', '8'), ('10', '1,024'), ('20', 'about 10 lakh'), ('30', 'about 100 crore'), ('44', 'about 17 lakh crore'), ('45', 'about 35 lakh crore')]
save('expl.10.1', None, rect(60, 30, 680, 510, W, 10) + big(200, 76, 'doublings', 28, TEAL) + big(510, 76, 'cells', 28, TEAL) + ''.join(thin(60, 96 + 62 * k, 740, 96 + 62 * k, '#c9b894') + big(200, 138 + 62 * k, a, 29) + big(510, 138 + 62 * k, b, 29) for k, (a, b) in enumerate(rows)), '44 doublings: a ten-year-old.  45: a grown-up.')
save('term.7', 'A fertilised egg is smaller than a full stop', rect(40, 110, 300, 300, W, 8) + ''.join(thin(70, 150 + 40 * k, 310, 150 + 40 * k, '#b9c3d3', 5) for k in range(6)) + lab(190, 450, 'a full stop,|seen very big') + dot(540, 250, 130) + circ(540, 250, 40, CELL) + circ(540, 250, 14, NUC) + line([(584, 250), (700, 250)], 4) + lab(735, 245, 'the|egg', 26) + dot(300, 352, 8) + dashed([(310, 345), (420, 215)]) + dashed([(310, 360), (430, 330)]), None)
# ---- card 11, 12: book of instructions, the frog
PG = ['#fff'] * 2
def cellbook(x, y, body, open_): return body + ''.join(rect(x - 75 + 52 * k, y + 88, 46, 58, YEL if k in open_ else W, 4) + big(x - 52 + 52 * k, y + 127, str(k + 1), 25) for k in range(3))
mus = lambda x, y: path(f'M{x - 105},{y} Q{x},{y - 42} {x + 105},{y} Q{x},{y + 42} {x - 105},{y}Z', '#f0907a') + ''.join(thin(x - 62, y + d, x + 62, y + d, '#b8452c', 3) for d in (-10, 10)) + el(x, y, 20, 13, NUC)
ski = lambda x, y: el(x, y, 92, 30, '#f7c99a') + el(x, y, 20, 11, NUC)
ner = lambda x, y: ''.join(line([(x, y), (x + a, y + b)], 8) for a, b in ((-60, -35), (-66, 20), (-24, -52), (-20, 46), (104, 0))) + line([(x + 104, y), (x + 126, y - 20)], 7) + line([(x + 104, y), (x + 126, y + 20)], 7) + circ(x, y, 27, '#f6dc8a') + circ(x, y, 11, NUC)
save('expl.11.0', 'The same pages, but different ones open', cellbook(150, 190, mus(150, 190), (0,)) + cellbook(400, 190, ski(400, 190), (1,)) + cellbook(650, 190, ner(640, 190), (2,)) + lab(150, 375, 'muscle cell') + lab(400, 375, 'skin cell') + lab(650, 375, 'nerve cell') + lab(400, 450, 'page 1: threads that pull,  page 2: tough stuff,|page 3: sending messages', 25), 'Yellow means open. Every cell has all the pages.')
frogc = '#8fbf6a'
tad = lambda x, y, s=1: g(path('M30,0 Q90,-30 130,0 Q90,30 30,0Z', '#6d7f4a') + el(0, 0, 42, 32, '#6d7f4a') + dot(-20, -10, 5), x, y, s)
save('expl.12.0', 'Did the gut cell still have the whole book?', tad(110, 130) + lab(130, 88, 'a tadpole') + ptr(130, 245, 108, 140) + cell(130, 290, 42, '#f2b0a0') + lab(130, 365, 'one of her|gut cells', 25) + arr(185, 290, 300, 290) + circ(385, 290, 78, '#d8cfae') + circ(385, 290, 17, NUC) + lab(385, 120, 'an egg with her own|nucleus destroyed', 25) + lab(385, 405, 'the nucleus from the|gut cell is put in', 25) + arr(478, 290, 560, 290) + tad(630, 290, 1.1) + lab(680, 370, 'a whole|new tadpole', 25), 'So nothing had been thrown out of the gut cell\'s DNA.')
# ---- card 13, 14: lifetimes, carbon
bars = [('gut lining', 60, '3 to 5 days', RED), ('skin, top layer', 130, 'about a month', '#f2a04a'), ('red blood cell', 205, 'about 4 months', '#d23c2a'), ('fat cell', 330, 'about 10 years', YEL), ('nerve cell, thinking part', 470, 'your whole life', BLU), ('middle of the eye lens', 470, 'your whole life', BLU)]
save('expl.13.0', 'How long does a cell last?', ''.join(big(290, 118 + 76 * k, n, 25, INK, 'end') + rect(306, 88 + 76 * k, w, 44, c, 8) + (big(318 + w, 119 + 76 * k, t, 25, INK, 'start') if w < 300 else big(306 + w / 2, 119 + 76 * k, t, 25)) for k, (n, w, t, c) in enumerate(bars)), 'A longer bar is a longer life. Not to scale.')
def gutp(): # the gut lining, side view
    arc = lambda cx, cy, r, a, b: [(cx + r * math.cos(math.radians(a + (b - a) * t / 24)), cy + r * math.sin(math.radians(a + (b - a) * t / 24)), a + (b - a) * t / 24) for t in range(25)]
    way, seg = [], lambda x1, y1, x2, y2: [(x1 + (x2 - x1) * t / 40, y1 + (y2 - y1) * t / 40) for t in range(41)]
    way += seg(0, 330, 90, 330) + [p[:2] for p in arc(90, 370, 40, -90, 0)] + seg(130, 370, 130, 410) + [p[:2] for p in arc(178, 410, 48, 180, 0)] + seg(226, 410, 226, 215) + [p[:2] for p in arc(300, 215, 74, 180, 360)] + seg(374, 215, 374, 410) + [p[:2] for p in arc(422, 410, 48, 180, 0)] + seg(470, 410, 470, 215) + [p[:2] for p in arc(544, 215, 74, 180, 360)] + seg(618, 215, 618, 410) + [p[:2] for p in arc(666, 410, 48, 180, 0)] + seg(714, 410, 714, 370) + [p[:2] for p in arc(754, 370, 40, 180, 270)] + seg(754, 330, 800, 330)
    P = [way[0]]
    for p in way[1:]: P += [p] if math.dist(p, P[-1]) > .01 else []
    D = [0]
    for p, q in zip(P, P[1:]): D.append(D[-1] + math.dist(p, q))
    def at(d, off): # the point d along the lining, off to the side of the food (+) or the body (-)
        k = min(max(next((i for i, v in enumerate(D) if v >= d), len(D) - 1), 1), len(D) - 1); (x1, y1), (x2, y2) = P[k - 1], P[k]; l = D[k] - D[k - 1]; t = (d - D[k - 1]) / l
        return x1 + (x2 - x1) * t + off * (y2 - y1) / l, y1 + (y2 - y1) * t - off * (x2 - x1) / l
    n = round(D[-1] / 33); w = D[-1] / n; b = ''
    for k in range(n):
        a = k * w; c = at(a + w / 2, -4); b += poly([at(a, 21), at(a + w / 2, 21), at(a + w, 21), at(a + w, -21), at(a + w / 2, -21), at(a, -21)], '#ffc27a' if c[1] > 405 else '#f7b9b0') + circ(*c, 8, NUC)
    return b + ''.join(g(rect(-19, -15, 38, 30, GREY, 8), x, y, 1, r) for x, y, r in ((300, 92, 20), (566, 90, -25))) + ''.join(arr(x, 400, x, 260, 6, TEAL) for x in (268, 332, 512, 576))
save('term.14', 'The lining of the gut, from the side', gutp() + lab(110, 120, 'in here the|food goes by', 24) + lab(430, 100, 'worn-out cells|come off', 24) + lab(400, 515, 'orange: cells at the bottom of small pits who divide|green arrows: the new ones move up the wall', 25), None)
tree_ = lambda x, y, s=1: g(rect(-9, 0, 18, 60, '#8a5a2a', 4) + circ(0, -24, 46, LEAF), x, y, s)
car = ''.join
C14 = lambda x, y: dot(x, y, 9, RED)
save('expl.14.0', 'How carbon-14 gets into a cell', rect(30, 90, 740, 110, '#d6ecf7', 12) + ''.join(C14(70 + 62 * k, 125 + 34 * (k % 3)) for k in range(11)) + big(400, 232, 'red dots: carbon-14 in the air', 25) + tree_(120, 330) + ''.join(C14(x, y) for x, y in ((100, 300), (130, 320), (128, 285))) + lab(120, 430, 'plants take|it in') + arr(200, 340, 262, 340) + el(345, 345, 66, 26, STEEL) + el(345, 332, 60, 17, '#fff3c9') + C14(325, 332) + C14(360, 330) + lab(345, 430, 'we eat|plants') + arr(428, 340, 490, 340) + cell(620, 340, 80) + C14(610, 335) + C14(632, 348) + lab(620, 455, 'and it goes into the DNA|of a cell made that year', 25), None)
def curve14():
    X = lambda yr: 110 + (yr - 1940) * 7.4; Y = lambda v: 470 - v * 3.3
    pts = [(1940, 4), (1955, 4), (1958, 20), (1961, 30), (1963, 96), (1965, 92), (1970, 62), (1975, 44), (1980, 31), (1990, 18), (2000, 11), (2010, 6), (2020, 4)]
    return thin(110, 470, 740, 470, INK, 4) + thin(110, 470, 110, 110, INK, 4) + line([(X(a), Y(v)) for a, v in pts], 7, f'stroke="{RED}"') + ''.join(big(X(y), 505, str(y), 24) + thin(X(y), 470, X(y), 480) for y in (1940, 1960, 1980, 2000, 2020)) + lab(300, 130, 'most in the air: 1963 to 1965', 25, a='start') + dashed([(X(1980), Y(31)), (X(1980), 470)], TEAL) + dot(X(1980), Y(31), 10, TEAL) + lab(X(1980) + 14, 330, 'this much carbon-14 in|the DNA: made in 1980', 24, TEAL, 'start') + lab(100, 125, 'more', 23, a='end') + lab(100, 472, 'less', 23, a='end')
save('expl.14.1', 'How much carbon-14 was in the air', curve14(), None)
# ---- card 15, 16, 17, 18
def ship(x, y, cols, s=1): return g(thin(0, -150, 0, 0, '#6b4a2a', 10) + path('M8,-145 Q100,-100 8,-40Z', W) + ''.join(path(f'M{-120 + 10 * k},{k * 20} L{120 - 10 * k},{k * 20} L{110 - 10 * k},{20 + k * 20} L{-110 + 10 * k},{20 + k * 20}Z', c) for k, c in enumerate(cols)), x, y, s)
o_, n_ = '#8a5a2a', '#e9c48c'
save('expl.15.0', 'Is it still the same ship?', ship(140, 290, [o_] * 4) + ship(400, 290, [n_, o_, n_, o_]) + ship(660, 290, [n_] * 4) + arr(262, 420, 290, 420) + arr(522, 420, 550, 420) + lab(140, 440, 'old planks') + lab(400, 440, 'some new') + lab(660, 440, 'all new'), 'The dark planks are old and the light ones are new.')
def cut(x, st):
    b = f'<rect x="{x - 110}" y="230" width="220" height="150" fill="#f3a9a0"/>'
    for s in (-1, 1):
        gap = (54, 54, 24, 0)[st]
        for k in range(4):
            cx = x + s * (gap + 14 + k * 28)
            if abs(cx - x) < 112: b += rect(cx - 13, 190, 26, 46, '#ffc27a' if st in (1, 2) and k == 0 else CELL, 6) + circ(cx, 213, 7, NUC)
    if st < 3: gap = (52, 52, 22)[st]; b += poly([(x - gap, 192), (x + gap, 192), (x + gap * .5, 300), (x, 330), (x - gap * .5, 300)], '#b8281c')
    if st in (1, 2): b += path(f'M{x - 62},186 Q{x},150 {x + 62},186Z', '#6b2a1a')
    return b
save('expl.16.0 term.15', 'How a cut closes', cut(140, 0) + cut(400, 1) + cut(660, 3) + arr(258, 290, 284, 290) + arr(518, 290, 544, 290) + lab(140, 425, 'a cut:|blood fills it') + lab(400, 425, 'under the scab, cells|at the edges (orange)|divide and move in', 24) + lab(660, 425, 'they meet,|and they stop'), None)
save('expl.17.0', 'Cells who stop, and cells who don\'t', ''.join(cell(70 + 62 * (k % 5), 200 + 62 * (k // 5), 30) for k in range(15)) + lab(195, 430, 'usual cells: when there|is no gap, they stop') + thin(400, 100, 400, 500, '#c9b894') + ''.join(cell(480 + 62 * (k % 5), 200 + 62 * (k // 5), 30) for k in range(15)) + ''.join(cell(604 + 44 * math.cos(a) * r, 250 + 44 * math.sin(a) * r, 20, '#c98fb5') for r, n in ((0, 1), (.85, 6), (1.65, 11)) for a in [2 * math.pi * i / n for i in range(n)]) + lab(604, 430, 'cancer cells (pink) keep|on and crowd the others'), None)
tel = lambda y, t, n: rect(260 - t, y, 360 + 2 * t, 46, '#f28c28', 20) + rect(260, y, 360, 46, '#c9b3e6', 4) + big(130, y + 33, n, 24)
save('expl.18.0', 'The ends get shorter', tel(110, 90, '') + tel(205, 65, '') + tel(300, 40, '') + tel(395, 12, '') + ''.join(lab(85, 142 + 95 * k, t, 24) for k, t in enumerate(('new cell', 'later', 'later still', 'stops'))) + lab(440, 490, 'orange: the telomeres, at the two ends|purple: the chromosome with the instructions', 25), None)
# ---- flashcards
rbc = lambda x, y, s=1: g(circ(0, 0, 44, '#d8402e') + dot(0, 0, 20, '#ee7f70'), x, y, s)
wbc = lambda x, y, s=1: g(circ(0, 0, 46, '#f3f0fb') + ''.join(circ(a, b, 14, NUC) for a, b in ((-14, -8), (6, -14), (16, 6))), x, y, s)
save('term.10', 'A stem cell in the marrow of a bone', cell(400, 165, 70, '#a9d8a0') + lab(520, 175, 'stem cell', 27, a='start') + arr(350, 230, 190, 345) + arr(400, 245, 400, 335) + arr(450, 230, 610, 345) + rbc(160, 410) + wbc(640, 410) + cell(400, 400, 52, '#a9d8a0') + lab(160, 500, 'red blood cells') + lab(400, 500, 'more stem cells') + lab(640, 500, 'white blood cells'), None)
# ---- opening
def towel():
    b = rect(470, 90, 250, 400, '#8fc3e0', 10) + ''.join(thin(470, y, 720, y, W, 8) for y in (130, 440)) + path('M-20,300 Q220,230 420,270 L470,262 Q520,262 524,292 Q520,330 470,326 L420,350 Q220,400 -20,470Z', SKIN)
    R = random.Random(3); b += ''.join(el(R.uniform(500, 700), R.uniform(160, 420), R.uniform(3, 6), 2.5, '#f2e3c8', R.uniform(0, 180)) for _ in range(34))
    return b
save('hook', None, towel() + lens(610, 360, 92) + ''.join(el(x, y, 20, 8, DEAD, r) for x, y, r in ((575, 330, 20), (630, 320, -30), (600, 375, 60), (655, 372, 10), (570, 400, -15))), 'Tiny flakes of skin stay on the towel.')
save('intro', None, table(330) + plate(400, 350, 320, 120) + sprout(250, 350, 270, 0) + finger(560, 330, 1, -38) + big(400, 90, 'Tomorrow this root will be longer.', 30) + big(400, 130, 'Which part will have grown?', 30))
save('intro.0', 'You are made of cells', child(150, 200, 1.5, GRN) + circ(215, 410, 14, 'none').replace('fill="none"', f'fill="none" stroke="{RED}"') + dashed([(226, 398), (440, 160)]) + dashed([(228, 420), (440, 440)]) + circ(560, 300, 200, '#fbe6cf') + ''.join(cell(560 + dx, 300 + dy, 42, '#f7c99a') for dy in (-132, -44, 44, 132) for dx in ((-90, 0, 90) if dy in (-132, 132) else (-135, -45, 45, 135))), 'A piece of skin too small to see, full of cells')
save('summary', None, clump(65, 300, 1, 42) + arr(113, 300, 146, 300) + clump(208, 300, 2, 28) + arr(270, 300, 302, 300) + clump(360, 300, 4, 25) + arr(414, 300, 444, 300) + clump(506, 300, 8, 19) + arr(568, 300, 612, 300) + child(695, 240, 1.25, RED, bun=True) + big(400, 110, 'You were one cell once.', 34) + big(400, 520, 'How did you get from one cell to this?', 30, TEAL))
save('spot.0', None, path('M-10,130 Q300,70 500,200 Q640,300 620,620 L180,620 Q260,420 -10,420Z', SKIN) + el(430, 270, 78, 56, '#f2b0a0') + path('M468,232 q40,20 30,62 q-26,10 -40,-20 q-10,-30 10,-42Z', '#6b2a1a') + ptr(640, 120, 490, 262) + lab(650, 72, 'the last bit|of scab') + ptr(150, 520, 390, 290) + lab(110, 550, 'new pink skin', 26))
save('spot.1', None, circ(400, 300, 210, SKIN) + dot(320, 250, 13) + dot(480, 250, 13) + path('M400,260 Q350,360 400,370 Q450,360 400,260', '#c98557') + ''.join(path(d, '#f5e6d3', 3) for d in ('M372,330 q16,-20 34,-6 q-4,20 -20,22Z', 'M410,340 q20,-10 24,10 q-10,14 -24,8Z')) + path('M340,430 Q400,470 460,430', 'none', 6) + ptr(650, 420, 432, 348) + lab(690, 450, 'thin skin|peeling off'))
save('spot.2', None, rect(-10, 60, 820, 46, '#8a6a4a', 20) + ''.join(el(40 + 84 * k, 48 + 14 * (k % 2), 52, 20, LEAF, (-1) ** k * 14) for k in range(10)) + ''.join(path(f'M{x},100 Q{x + 14},{(100 + y) / 2} {x},{y}', 'none', 14) + path(f'M{x},100 Q{x + 14},{(100 + y) / 2} {x},{y}', 'none', 8, '#a98a62') + line([(x, y - 22), (x, y)], 9, 'stroke="#f6ecc8"') for x, y in ((120, 300), (230, 430), (360, 260), (470, 455), (600, 350), (700, 410))) + f'<rect class="o" x="-10" y="510" width="820" height="100" fill="#8a5f3a"/>' + ptr(592, 480, 478, 452) + lab(600, 488, 'the pale tip', 25, a='start'))
# ---- story
def rope(x, y): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8}" fill="none" stroke="#c9a06a" stroke-width="9"/>' for r in (18, 30, 42))
stream = f'<rect x="-10" y="430" width="820" height="180" fill="#9fd3ea"/>' + ''.join(path(f'M{x},{y} q20,-10 40,0 t40,0', 'none', 4, W) for x, y in ((60, 520), (300, 560), (520, 500), (650, 570)))
trunk = lambda: rect(-20, 250, 420, 62, '#9a7a4a', 30) + el(398, 281, 16, 31, '#5c4426')
save('story.2', None, f'<rect width="800" height="600" fill="#eaf3dd"/>' + stream + trunk() + path('M390,284 Q520,290 600,350', 'none', 16) + path('M390,284 Q520,290 600,350', 'none', 10, '#b99a6a') + line([(580, 334), (600, 350)], 11, 'stroke="#f6ecc8"') + path('M-10,430 L-10,330 L330,330 Q360,400 380,430Z', '#8cae62') + child(120, 150, 1.1, '#4a6a8a') + rope(200, 260) + child(270, 190, .9, RED, bun=True) + lab(620, 120, 'The root is halfway|across the stream.', 27))
kn = lambda: ''.join(rect(150 + 88 * k, 226, 16, 46, INK, 5) for k in range(6))
save('story.3', 'Six knots of thread on the young root', f'<rect x="0" y="80" width="800" height="250" fill="#dcebd0"/>' + path('M-10,232 L600,240 Q650,249 600,258 L-10,266Z', '#b99a6a') + path('M560,239 L600,240 Q650,249 600,258 L560,259Z', '#f6ecc8') + kn() + lab(90, 200, 'to the tree') + lab(660, 200, 'the tip') + arr(110, 215, 30, 215, 4) + rect(140, 360, 520, 180, W, 6) + thin(180, 440, 610, 440, INK, 5) + ''.join(thin(190 + 72 * k, 420, 190 + 72 * k, 460, INK, 6) for k in range(6)) + ''.join(big(226 + 72 * k, 500, '?', 27) for k in range(5)) + big(582, 500, '?', 27) + big(400, 395, 'her notebook: how long is each gap?', 24))
save('story.4', None, f'<rect width="800" height="600" fill="#eaf3dd"/>' + stream + trunk() + path('M390,284 Q520,290 600,350', 'none', 16) + path('M390,284 Q520,290 600,350', 'none', 10, '#b99a6a') + line([(576, 331), (600, 350)], 11, 'stroke="#f6ecc8"') + path('M-10,430 L-10,330 L330,330 Q360,400 380,430Z', '#8cae62') + child(270, 170, 1.05, '#4a6a8a', arm=(95, 130)) + rect(345, 262, 54, 70, W, 4) + child(110, 200, .85, RED, bun=True) + ptr(660, 250, 603, 346) + lab(660, 190, 'Only this pale|end grows.', 27))
# ---- steps
def four(x, y, L, cut=False, mm=7): return ''.join(sprout(x + dx, y + dy, L, 0, cut=cut, h=6).replace('scale(1)', 'scale(.8)') for dx, dy in ((-105, -26), (10, -26), (-105, 20), (10, 20)))
def sp(x, y, L, cut=False): return g(sprout(0, 0, L / .62, 0, cut=cut), x, y, .62)
def plate4(x, y, L=70, cut=False): return plate(x, y, 185, 88) + ''.join(sp(x + dx, y + dy, L, cut) for dx, dy in ((-112, -34), (20, -34), (-112, 22), (20, 22)))
save('setup.e1.0', 'Soak them, then wrap them', path('M60,230 L340,230 Q320,380 200,380 Q80,380 60,230Z', STEEL) + el(200, 230, 140, 32, '#bfe3f5') + ''.join(el(110 + 30 * (k % 7), 224 + 15 * (k // 7), 13, 11, CHANA) for k in range(14)) + lab(200, 430, 'kala chana in water,|all night') + arr(370, 300, 430, 300) + path('M460,300 Q470,220 600,214 Q740,220 745,300 Q740,380 600,384 Q470,380 460,300Z', '#f3e3c0') + path('M500,270 Q600,320 710,262', 'none', 4) + path('M520,340 Q600,300 700,340', 'none', 4) + lab(600, 430, 'then in a damp cloth|for about two days'))
save('setup.e1.1', 'Look and guess', table(400) + sprout(250, 260, 290, 0, h=17) + ptr(540, 150, 530, 245) + lab(540, 120, 'the tip') + ptr(250, 150, 250, 238) + lab(250, 120, 'the seed') + child(110, 360, .9, GRN) + lab(430, 480, 'Which part of the root|will get longer?', 29), None)
save('setup.e1.2', 'Four sprouts on each plate', table(300) + plate4(205, 360) + plate4(595, 360) + tag(205, 230, 'A') + tag(595, 230, 'B') + lab(400, 530, 'All eight roots are whole, and about the same length.', 26))
save('setup.e1.3', 'Cut on B, and only touch on A', rect(20, 90, 370, 400, W, 14) + rect(410, 90, 370, 400, W, 14) + tag(70, 130, 'A') + tag(460, 130, 'B') + sprout(90, 260, 210, 0, h=14) + scissors(302, 395, .95, 0, 3) + lab(200, 180, 'closed scissors touch') + sprout(480, 260, 170, 0, cut=True, h=14) + path('M664,252 L690,252 Q704,260 690,268 L664,268Z', '#fffdf2') + scissors(657, 385, 1, 0, 9) + lab(600, 180, 'a grown-up cuts here') + lab(200, 535, 'nothing comes off', 25) + lab(600, 535, '3 millimetres come off', 25))
def meas(key, t, foot):
    save(key, t, sprout(180, 180, 330, 7, h=15) + path('M196,196 Q330,214 508,234', 'none', 5, RED) + lab(560, 190, 'the thread lies|along the root', 25, a='start') + arr(330, 250, 330, 320) + ruler(150, 380, 15, 35) + line([(150, 362), (478, 362)], 5, f'stroke="{RED}"') + lab(620, 335, 'then on the|ruler', 25, a='middle'), foot)
meas('setup.e1.4', 'Measure with a thread', 'After one day: measure every root and write it down.')
save('setup.e1.5', 'Find the average of each plate', rect(60, 90, 680, 330, W, 8) + ''.join(thin(60, 90 + 66 * k, 740, 90 + 66 * k) for k in range(1, 5)) + ''.join(thin(x, 90, x, 420) for x in (200, 380, 560)) + ''.join(big(x, 134, t, 24) for x, t in ((130, 'root'), (290, 'at the start'), (470, 'after 2 days'), (650, 'it grew by'))) + ''.join(big(130, 200 + 66 * k, f'A{k + 1}', 26) + ''.join(big(x, 200 + 66 * k, '?', 28, GREY) for x in (290, 470, 650)) for k in range(4)) + big(400, 480, 'Add the four numbers in the last column.', 27) + big(400, 522, 'Then divide by 4.', 27), None)
card = lambda y, L=300: rect(90, y, 620, 150, W, 6) + ''.join(thin(150 + k * 24, y, 150 + k * 24, y + (26 if k % 5 == 0 else 14), INK, 3) for k in range(23)) + ''.join(big(150 + k * 24, y + 52, str(k), 23) for k in (0, 5, 10, 15, 20))
def spl(x, y, L, dots=(), mm=24): # tip on the left at x
    return f'<g transform="translate({2 * 0 + x + L} {y}) scale(-1 1)">{sprout(0, 0, L, 0, dots, mm, h=13)}</g>'
save('setup.e2.0', 'Lay the root on your marked card', card(200) + spl(150, 305, 490) + arr(150, 430, 150, 335) + lab(150, 465, 'tip at zero') + lab(560, 150, 'millimetres', 24), 'Six dots will go on this root. Which gaps will get wider?')
save('setup.e2.1', 'Six small dots', card(200) + spl(150, 305, 490, (1, 3, 5, 7, 9, 11)) + g(rect(-9, -150, 18, 120, '#3a4060', 4) + poly([(-9, -30), (9, -30), (0, 0)], GREY), 174, 290, 1, 24) + ''.join(big(150 + 24 * d, 380, str(d), 24, TEAL) for d in (1, 3, 5, 7, 9, 11)), 'At 1, 3, 5, 7, 9 and 11 millimetres from the tip')
save('setup.e2.2', 'Cover them for one day', table(360) + plate(400, 380, 290, 100) + ''.join(g(spl(0, 0, 250, (1, 3, 5, 7, 9, 11), 12), x, y, .8) for x, y in ((180, 345), (430, 350), (200, 410))) + g(spl(0, 0, 250), 440, 415, .8) + lab(400, 140, 'three roots with dots and one without,|on damp tissue', 27) + path('M130,300 Q400,170 670,300', 'none', 6, '#7aa7c4') + circ(400, 228, 12, '#7aa7c4'), 'Lid on, warm and dark')
save('setup.e2.3', 'Measure every gap again', rect(60, 110, 680, 380, W, 8) + ''.join(thin(60, 110 + 54 * k, 740, 110 + 54 * k) for k in range(1, 7)) + ''.join(thin(x, 110, x, 490) for x in (330, 540)) + big(195, 147, 'the gap', 25) + big(435, 147, 'yesterday', 25) + big(640, 147, 'today', 25) + ''.join(big(195, 201 + 54 * k, t, 24) + big(435, 201 + 54 * k, m, 25) + big(640, 201 + 54 * k, '?', 27, GREY) for k, (t, m) in enumerate([('tip to dot 1', '1 mm')] + [(f'dot {k} to dot {k + 1}', '2 mm') for k in range(1, 6)])), 'Start at the tip and go back towards the seed.')
fold = lambda x, y, w, h, nx, ny: rect(x, y, w, h, W, 2) + ''.join(dashed([(x + w * k / nx, y), (x + w * k / nx, y + h)], GREY) for k in range(1, nx)) + ''.join(dashed([(x, y + h * k / ny), (x + w, y + h * k / ny)], GREY) for k in range(1, ny))
save('setup.a1.0', 'One sheet is one cell', table(300) + g(rect(-190, -130, 380, 260, W, 3), 400, 300) + dot(400, 300, 16, RED) + pencil(470, 380, -140), 'How many boxes after five folds? Guess first.')
save('setup.a1.1', 'Fold, open, count, and fold again', fold(50, 110, 260, 180, 2, 1) + arr(325, 200, 375, 200) + rect(395, 110, 130, 180, W, 2) + thin(395, 110, 395, 290, INK, 8) + lab(180, 330, 'fold in half') + lab(460, 330, 'shut') + arr(545, 200, 590, 200) + g(path('M0,0 L90,-26 L90,150 L0,180Z', W) + path('M0,0 L-5,0', 'none') + path('M90,-26 L170,0 L170,180 L90,150Z', '#f1eee6'), 605, 110) + lab(690, 330, 'open: count') + lab(400, 420, 'Shut it again the same way, and fold the|longer side in half once more.', 27), 'Write the number of boxes after every fold.')
save('setup.a1.2', 'Go on without paper', rect(170, 90, 460, 420, W, 8) + ''.join(thin(170, 90 + 70 * k, 630, 90 + 70 * k) for k in range(1, 6)) + thin(400, 90, 400, 510) + big(285, 136, 'doublings', 27) + big(515, 136, 'cells', 27) + ''.join(big(285, 206 + 70 * k, n, 28) + big(515, 206 + 70 * k, '?', 29, GREY) for k, n in enumerate(('7', '8', '9', '10', '20'))) + g(rect(-50, -80, 100, 160, '#3a4060', 10) + rect(-38, -66, 76, 34, '#d6ecc4', 4) + ''.join(rect(-38 + 27 * (k % 3), -20 + 24 * (k // 3), 21, 18, W, 3) for k in range(12)), 715, 300), 'Each number is two times the one above it, until 10.')
save('setup.a3.0', 'Three places', child(160, 170, 1.5, GRN) + ''.join(rect(430, 110 + 120 * k, 320, 90, W, 10) + big(590, 165 + 120 * k, t, 28) for k, t in enumerate(('back of the hand', 'forearm', 'heel'))), 'Which one will give the most flakes?')
save('setup.a3.1', 'Press, rub and peel', rect(40, 200, 330, 150, SKIN, 70) + tape(200, 275, 150) + finger(215, 262, .85, -52) + lab(190, 410, 'press and rub|for 5 seconds') + arr(385, 275, 425, 275) + rect(445, 200, 320, 150, SKIN, 70) + g(path('M-70,20 Q0,20 40,-60 L66,-46 Q30,50 -70,52Z', '#dfeaf2'), 610, 260) + arr(660, 190, 625, 135, 5) + lab(605, 410, 'peel it off|slowly'), 'Clean, whole skin only. Stop if it hurts.')
save('setup.a3.2', 'Stick the strips on black paper', rect(110, 90, 580, 400, '#3a3541', 6) + ''.join(tape(x, y, 190) for x in (270, 530) for y in (170, 290, 410)) + big(270, 125, 'first strip', 25, W) + big(530, 125, 'second strip', 25, W) + ''.join(big(400, y, t, 24, YEL) for y, t in ((222, 'hand'), (342, 'forearm'), (462, 'heel'))), 'Give every strip a number from 0 (clear) to 3 (cloudy).')
# the game: big words on the tokens
TK = [('Hours', YEL), ('Days', '#f2a04a'), ('Weeks to|months', '#b7d98a'), ('A year|or more', '#8fc3e0')]
tok = lambda x, y, k, s=1: g(rect(-62, -36, 124, 72, TK[k][1], 14) + lab(0, 9 if '|' not in TK[k][0] else -4, TK[k][0], 24), x, y, s)
back = lambda x, y: rect(x - 62, y - 36, 124, 72, '#8d79c4', 14) + thin(x - 30, y - 16, x + 30, y + 16, W) + thin(x + 30, y - 16, x - 30, y + 16, W)
gcard = lambda x, y, t, w=210, h=130: rect(x - w / 2, y - h / 2, w, h, W, 10) + lab(x, y - 8, t, 25)
save('setup.g1.0', 'Get ready', ''.join(tok(145 + 170 * k, 140, k) for k in range(4)) + big(400, 220, 'four tokens for player 1', 25) + ''.join(rect(330 - 4 * k, 270 - 5 * k, 150, 110, '#6b7aa8', 8) for k in range(5)) + big(560, 330, '20 cards', 27) + ''.join(tok(145 + 170 * k, 460, k) for k in range(4)) + big(400, 540, 'four tokens for player 2', 25))
save('setup.g1.1', 'One reads, the others guess', table(380) + child(190, 180, 1.1, RED, bun=True) + gcard(190, 330, 'Taste cells|on your tongue', 230, 110) + child(590, 180, 1.1, GRN) + back(590, 450) + lab(190, 450, 'the reader') + lab(590, 530, 'a token, face down'), None)
save('setup.g1.2', 'Turn over and check', table(380) + child(190, 180, 1.1, GRN) + gcard(190, 330, 'the back of|the card', 230, 110) + child(590, 180, 1.1, RED, bun=True) + back(480, 470) + arr(556, 470, 596, 470) + rect(612, 434, 124, 72, W, 14) + big(674, 480, '?', 32) + lab(190, 450, 'swap the reader'), 'Same words on the card and your token: one point.')
save('setup.g1.3', 'The last six cards', ''.join(gcard(160 + 240 * (k % 3), 190 + 160 * (k // 3), f'card {15 + k}') for k in range(6)), 'Add up your points at the end.')
save('setup.g1.4', 'Sort the cards into four rows', ''.join(tok(110, 125 + 115 * k, k) + ''.join(rect(210 + 105 * j, 85 + 115 * k, 92, 80, W, 8) for j in range(5)) for k in range(4)), 'What is the same about the cells in the top rows?')
# the plant
leafp = lambda x, y, d, s=1: el(x + d * 30 * s, y - 6, 28 * s, 13 * s, LEAF, -d * 16)
def stem(x, y, n, cut=False, col=RED): return thin(x, y, x, y - 62 * n - 20, '#4f8f35', 9) + ''.join(leafp(x, y - 62 * k - 20, d) for k in range(1, n + (0 if cut else 1)) for d in (-1, 1)) + ('' if cut else el(x, y - 62 * n - 30, 9, 16, '#8fd06a')) + rect(x - 11, y - 40, 22, 9, col, 3)
pot = poly([(230, 440), (570, 440), (535, 560), (265, 560)], '#c9683f') + el(400, 440, 170, 18, '#6b4a2a')
save('setup.p1.0', 'Pinch the red stem only', pot + stem(310, 440, 4) + stem(490, 440, 4, col=BLU) + line([(190, 90), (290, 150)], 32, f'stroke="{INK}"') + line([(190, 90), (290, 150)], 25, f'stroke="{SKIN}"') + line([(210, 190), (288, 165)], 32, f'stroke="{INK}"') + line([(210, 190), (288, 165)], 25, f'stroke="{SKIN}"') + lab(150, 250, 'top bud and the|two small leaves', 24) + lab(660, 250, 'this one is|left alone', 24) + ruler(620, 480, 6, 20, 10, 56))
def look(key, t, foot): save(key, t, thin(400, 540, 400, 90, '#4f8f35', 22) + el(520, 250, 130, 46, LEAF, -14) + el(280, 250, 130, 46, LEAF, 14) + circ(437, 296, 46, 'none').replace('fill="none"', f'fill="none" stroke="{RED}"') + circ(363, 296, 46, 'none').replace('fill="none"', f'fill="none" stroke="{RED}"') + lab(620, 400, 'look here, where a|leaf meets the stem', 26) + thin(520, 375, 470, 325), foot)
look('setup.p1.1', 'Day 4: look at the joints', 'Measure both stems too.')
save('setup.p1.2', 'Day 7: count the side shoots', rect(90, 110, 620, 300, W, 8) + ''.join(thin(90, 110 + 100 * k, 710, 110 + 100 * k) for k in (1, 2)) + ''.join(thin(x, 110, x, 410) for x in (290, 500)) + big(190, 168, 'stem', 27) + big(395, 168, 'how tall', 27) + big(605, 168, 'side shoots', 27) + big(190, 270, 'red', 28, RED) + big(190, 370, 'blue', 28, '#1f78b4') + ''.join(big(x, y, '?', 30, GREY) for x in (395, 605) for y in (270, 370)) + lab(400, 470, 'A side shoot is a small new branch. It comes|out just above the place where a leaf joins.', 25), None)
save('setup.p1.3', 'Day 14: draw both stems', rect(80, 90, 300, 410, W, 6) + rect(420, 90, 300, 410, W, 6) + big(230, 135, 'red', 28, RED) + big(570, 135, 'blue', 28, '#1f78b4') + big(230, 310, '?', 60, GREY) + big(570, 310, '?', 60, GREY) + pencil(400, 460, -50), 'What did you think? What did you see? Why?')
save('term.11', 'A meristem', g(stem(0, 0, 4, col='#4f8f35').replace(rect(-11, -40, 22, 9, '#4f8f35', 3), ''), 180, 470, 1.15) + thin(190, 140, 420, 130) + thin(190, 165, 420, 430) + circ(530, 290, 165, '#eef7e4') + ''.join(rect(x, y, 40, 40, '#d6ecc4', 6) + circ(x + 20, y + 20, 8, NUC) for x in (410, 454, 498, 542, 586, 630) for y in (202, 246, 290, 334) if (x, y) not in ((454, 246), (586, 290), (498, 334))) + ''.join(rect(x, y, 19, 40, YEL, 5) + rect(x + 21, y, 19, 40, YEL, 5) + dot(x + 9, y + 20, 5, '#8d79c4') + dot(x + 30, y + 20, 5, '#8d79c4') for x, y in ((454, 246), (586, 290), (498, 334))) + lab(150, 530, 'the bud at the top') + lab(530, 490, 'inside it: small cells,|and yellow ones just divided'))
# the challenge
save('setup.c1.0', 'What does a root need?', child(150, 260, 1.3, RED, bun=True) + rect(330, 90, 400, 400, W, 8) + big(530, 140, 'A root needs', 29) + ''.join(big(370, 210 + 70 * k, f'{k + 1}.', 28, INK, 'start') + thin(410, 212 + 70 * k, 700, 212 + 70 * k, '#b9c3d3', 4) for k in range(4)))
boxq = lambda x, t: rect(x - 130, 200, 260, 190, '#e0c49a', 10) + big(x, 320, '?', 80, GREY) + tag(x, 235, t)
save('setup.c1.1', 'Two homes of your own design', table(380) + boxq(210, 'A') + boxq(590, 'B') + lab(400, 460, 'four seeds with tiny roots in each,|side by side in the same place', 27))
meas('setup.c1.2', 'After two days: the longest root', 'Measure the longest root in A and the longest in B.')
# ---- things you need
T = {'chana': lambda: el(0, 20, 78, 26, STEEL) + ''.join(el(-46 + 15 * (k % 7), 2 + 12 * (k // 7), 10, 9, CHANA) for k in range(14)),
     'sprouts': lambda: el(0, 22, 84, 32, STEEL) + ''.join(g(sprout(0, 0, 90, 0), -50 + dx, dy, .6) for dx, dy in ((0, 0), (30, 22), (52, -2), (-6, 30))),
     'plates': lambda: el(0, 22, 82, 30, STEEL) + el(0, 6, 82, 30, '#dfe4ec'), 'lids': lambda: path('M-76,24 Q0,-58 76,24Z', STEEL) + circ(0, -24, 9, INK),
     'tissue': lambda: rect(-45, -48, 90, 96, W, 8) + el(0, -48, 45, 16, W) + el(0, -48, 15, 6, '#c9a06a'), 'scissors': lambda: g(scissors(0, 10, .62), 0, 0), 'ruler': lambda: g(ruler(-72, -28, 7.2, 20, 10), 0, 0, 1, -8),
     'thread': lambda: g(reel, 0, 0, .7), 'pen': lambda: pencil(0, 0, -35, 1), 'labels': lambda: tag(-34, 0, 'A', 56) + tag(34, 0, 'B', 56), 'spray': lambda: rect(-28, -10, 56, 64, '#bfe3f5', 8) + rect(-14, -32, 28, 22, BLU, 4) + rect(-44, -46, 62, 16, BLU, 5),
     'lens': lambda: lens(-14, -14, 38), 'marker': lambda: g(rect(-58, -11, 88, 22, '#3a4060', 5) + poly([(30, -9), (54, 0), (30, 9)], GREY), 0, 0, 1, -30), 'kajal': lambda: rect(-60, -6, 70, 44, '#22232f', 8) + thin(-10, -40, 62, 10, '#c98f5a', 6),
     'card': lambda: rect(-76, -28, 152, 56, W, 4) + ''.join(thin(-66 + 14 * d, -28, -66 + 14 * d, -4, INK, 3) for d in range(10)), 'news': lambda: rect(-72, -50, 144, 100, '#f1eee6', 2) + ''.join(thin(-60, -32 + 15 * k, 60, -32 + 15 * k, '#b9b5aa', 4) for k in range(5)),
     'calc': lambda: rect(-36, -54, 72, 108, '#3a4060', 9) + rect(-26, -44, 52, 24, '#d6ecc4', 3) + ''.join(rect(-26 + 19 * (k % 3), -12 + 19 * (k // 3), 14, 13, W, 2) for k in range(9)), 'paper': lambda: g(rect(-40, -52, 80, 104, W, 3), -8, 4, 1, -7) + g(rect(-40, -52, 80, 104, W, 3), 8, 0, 1, 5),
     'clock': lambda: circ(0, 0, 50, W) + line([(0, 0), (0, -34)], 6) + line([(0, 0), (22, 12)], 6), 'helper': lambda: child(0, -18, .52, GRN), 'tape': lambda: circ(0, 0, 48, '#dfeaf2') + circ(0, 0, 25, '#fff6e0') + rect(30, 26, 52, 22, '#dfeaf2', 2), 'black': lambda: rect(-64, -48, 128, 96, '#3a3541', 4),
     'bowl': lambda: path('M-66,-14 L66,-14 Q54,46 0,46 Q-54,46 -66,-14Z', STEEL) + el(0, -14, 66, 15, '#bfe3f5'), 'big': lambda: rect(-74, -52, 148, 104, W, 3),
     'strips': lambda: ''.join(rect(-72 + 12 * k, -48, 10, 96, c, 2) for k, c in enumerate([RED] * 4 + [BLU] * 4 + [GRN] * 4)), 'bowls': lambda: ''.join(path(f'M{x - 38},-6 L{x + 38},-6 Q{x + 30},36 {x},36 Q{x - 30},36 {x - 38},-6Z', STEEL) for x in (-42, 42)), 'string': lambda: path('M-70,20 Q-30,-50 0,0 T70,-20', 'none', 7, '#c9a06a'),
     'tulsi': lambda: g(pot + stem(330, 440, 3) + stem(470, 440, 3, col=BLU), -116, -102, .29), 'threads': lambda: path('M-60,-20 Q0,-50 60,-14', 'none', 8, RED) + path('M-60,24 Q0,-4 60,30', 'none', 8, BLU), 'note': lambda: rect(-46, -54, 92, 108, '#f6c744', 5) + rect(-32, -40, 64, 24, W, 3), 'box': lambda: rect(-66, -36, 132, 76, '#e0c49a', 6) + thin(-66, -8, 66, -8)}
def need(key, items):
    n = len(items); cols = 3 if n <= 6 else 4; rows_ = (n + cols - 1) // cols; w = 760 / cols; h = 540 / rows_
    save(key, None, rect(10, 10, 780, 580, '#f6e3bd', 20) + ''.join(g(T[t](), 20 + w * (k % cols + .5), 30 + h * (k // cols + .5) - 24) + lab(20 + w * (k % cols + .5), 30 + h * (k // cols + .5) + 58, l, 24 if cols == 3 else 23) for k, (t, l) in enumerate(items)))
need('flow.e1', [('chana', 'kala chana'), ('bowl', 'a soaking bowl'), ('plates', '2 plates'), ('lids', '2 lids'), ('tissue', 'kitchen tissue'), ('scissors', 'scissors'), ('ruler', 'ruler'), ('thread', 'thread'), ('pen', 'pencil'), ('labels', '2 labels'), ('spray', 'water'), ('lens', 'magnifying|glass')])
need('flow.e2', [('sprouts', '4 sprouts'), ('marker', 'fine marker'), ('kajal', 'kajal and|a toothpick'), ('ruler', 'ruler'), ('card', 'a strip of card'), ('plates', 'plate'), ('lids', 'lid'), ('tissue', 'kitchen tissue'), ('lens', 'magnifying|glass')])
need('flow.a1', [('news', '2 newspaper|sheets'), ('pen', 'pencil'), ('marker', 'marker'), ('calc', 'calculator')])
need('flow.a2', [('paper', '2 sheets of paper'), ('pen', 'pencil|and eraser'), ('clock', 'clock or timer'), ('helper', 'someone|to check')])
need('flow.a3', [('tape', 'clear sticky tape'), ('black', 'black paper'), ('lens', 'magnifying|glass'), ('pen', 'pencil')])
need('flow.a4', [('strips', '12 paper strips,|3 colours'), ('big', 'a big sheet|of paper'), ('tape', 'tape'), ('bowls', '2 bowls'), ('string', 'string'), ('scissors', 'scissors'), ('pen', 'pen')])
need('flow.p1', [('tulsi', 'tulsi with|2 stems'), ('threads', '2 coloured|threads'), ('ruler', 'ruler'), ('note', 'notebook'), ('pen', 'pencil')])
need('flow.c1', [('sprouts', 'kala chana|sprouts'), ('plates', 'plates or|a tumbler'), ('tissue', 'tissue, cloth|or sponge'), ('box', 'a box'), ('spray', 'water'), ('ruler', 'ruler'), ('thread', 'thread')])
# ---- two steps drawn again: look back after every letter, and the X shapes along the string inside the circle
CODE = 'ATTCGGATCCAGTTAGCT'
def tiles(y, s, n): return ''.join(rect(58 + 38 * k, y, 36, 42, LET[c] if k < n else W, 5) + (big(76 + 38 * k, y + 31, c, 26) if k < n else '') for k, c in enumerate(s))
save('setup.a2.2', 'Look back after every letter', rect(30, 110, 740, 340, W, 8) + big(58, 160, 'the code', 26, INK, 'start') + tiles(175, CODE, 18) + big(58, 405, 'your copy', 26, INK, 'start') + tiles(325, CODE, 6) + arr(266, 318, 266, 226, 7, RED) + lab(300, 282, 'the letter you just wrote: is it the same?', 23, a='start') + pencil(330, 420, 145, 1), 'If it is right, write the next one')
ex_ = lambda x, y, c: g(rect(-62, -7, 124, 14, c, 4), x, y, 1, 17) + g(rect(-62, -7, 124, 14, c, 4), x, y, 1, -17) + rect(x - 11, y - 11, 22, 22, '#fff3b0', 2)
save('setup.a4.2', 'Put them along the string', rect(60, 80, 680, 440, W, 6) + '<circle cx="400" cy="300" r="205" fill="none" stroke="#1f2340" stroke-width="5" stroke-dasharray="14 9"/>' + thin(400, 86, 400, 514, '#c9a06a', 7) + ''.join(ex_(400, 158 + 57 * k, c) for k, c in enumerate((RED, RED, BLU, BLU, GRN, GRN))), 'One half of each X points left, and one half points right')
# ---- two game cards (the whole picture is the card's)
save('card.10', None, rbc(250, 220, 2.4) + rbc(520, 190, 2.1) + rbc(390, 420, 2.3))
save('card.16', None, ''.join(path(f'M{x - 190},{y} L{x - 20},{y - 40} L{x + 150},{y - 36} L{x + 200},{y - 70} L{x + 210},{y - 20} L{x + 150},{y + 40} L{x - 20},{y + 40} L{x - 190},{y + 60}Z', '#e58878') + ''.join(thin(x - 130 + 26 * k, y - 8, x - 130 + 26 * k, y + 28, '#a8331a', 4) for k in range(11)) + el(x + 10, y + 8, 30, 17, NUC) for x, y in ((240, 150), (560, 260), (260, 390), (590, 500))))

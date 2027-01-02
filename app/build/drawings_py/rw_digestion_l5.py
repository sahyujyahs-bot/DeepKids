"""The pictures of sci.body.digestion.L5: cards, steps, flashcards and the things needed.
python3 app/build/drawings_py/rw_digestion_l5.py <out dir>   writes <key>.svg (render_svg.js, then add_drawing.py).
Everywhere: yellow beads = sugar units, blue squares = amino acids, teal = amylase, purple = pepsin, orange = lipase, green = fibre."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, tube, drop
from l5_two_strands import big, TEAL
O = sys.argv[1]
SUG, AMI, PEP, LIP, FIB, PINK, DEEP, RED, BROWN, STEEL, WOOD, WATER, WHITE, SKIN, GREY, LIVER, BILE, PAN = '#f6c945', '#6fa8dc', '#9a7bd0', '#f0894a', '#8cc97a', '#f6b3bd', '#e88a98', '#d23c2a', '#8b5a2b', '#cfd6e2', '#d9a866', '#a9d9f5', '#ffffff', '#c98a5e', '#9aa3b5', '#a5522d', '#7fae3a', '#f2d06b'

def save(key, title, body, foot=None):
    t = big(400, 50, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 24, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def words(x, y, lines, size=25, col=INK, a='middle', step=None):
    return ''.join(big(x, y + i * (step or size * 1.25), s, size, col, a) for i, s in enumerate(lines))
def lead(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 5)
def cross(x, y, s=1): return path(f'M{x-14*s},{y-14*s} L{x+14*s},{y+14*s} M{x+14*s},{y-14*s} L{x-14*s},{y+14*s}', w=8 * s, col=RED)
def tick(x, y, s=1): return path(f'M{x-16*s},{y} L{x-4*s},{y+14*s} L{x+18*s},{y-16*s}', w=8 * s, col='#2e8b57')
def key(x, kind, s=1):  # the outline of a join, or of the pocket that fits it, drawn from left to right around x=0, upwards
    w, h = 16 * s, 20 * s
    return {'tri': f'L{x-w},0 L{x},{-h} L{x+w},0', 'half': f'L{x-w},0 A{w},{w} 0 0 1 {x+w},0', 'sq': f'L{x-w*.8},0 L{x-w*.8},{-h} L{x+w*.8},{-h} L{x+w*.8},0', 'step': f'L{x-w*1.5},0 L{x-w*1.5},{-h*.6} L{x+w*1.5},{-h*.6} L{x+w*1.5},0'}[kind]
def join(x, y, kind, f=INK, s=1): return g(path('M0,0 ' + key(0, kind, .8 * s).replace('L', 'M', 1) + ' Z', f, 3), x, y)
def enz(x, y, kind, f=TEAL, s=1):  # an enzyme with its pocket at the bottom; (x, y) is the middle of its lower edge
    return g(path(f'M-62,0 {key(0, kind)} L62,0 C78,-30 70,-78 36,-84 C18,-98 -14,-96 -28,-84 C-66,-82 -78,-30 -62,0Z', f), x, y, s)
def beads(x, y, n, kind='tri', f=SUG, gap=54, r=19, sq=False, dots=False):
    b = line([(x, y), (x + gap * (n - 1), y)], 5)
    for i in range(n - 1): b += join(x + gap * (i + .5), y - 2, kind, f='#5b5f78', s=.9)
    for i in range(n):
        X = x + gap * i; b += rect(X - r, y - r, 2 * r, 2 * r, f, 5) if sq else circ(X, y, r, f)
        if dots: b += dot(X, y + (9 if dots == 'flip' and i % 2 else -9), 5)
    return b
def fat(x, y, s=1, cut=False):
    b = rect(0, -44, 22, 88, '#e0a030', 5)
    for k in (-30, 0, 30):
        o = 34 if cut else 0
        b += path(f'M{22+o},{k} l16,-7 l16,14 l16,-14 l16,14 l16,-14 l16,7', w=7, col=LIP)
    return g(b, x, y, s)
def clock(x, y, r, label=None, frac=0):
    b = rect(x - 8, y - r - 16, 16, 14, GREY, 3) + circ(x, y, r, WHITE)
    if frac: a = frac * 6.283; b += path(f'M{x},{y} L{x},{y-r+4} A{r-4},{r-4} 0 {1 if frac > .5 else 0} 1 {x+(r-4)*math.sin(a):.0f},{y-(r-4)*math.cos(a):.0f}Z', '#f9dc8a', 3)
    b += ''.join(line([(x + r * .82 * math.cos(k * .5236), y + r * .82 * math.sin(k * .5236)), (x + r * .93 * math.cos(k * .5236), y + r * .93 * math.sin(k * .5236))], 3) for k in range(12))
    return b + line([(x, y), (x, y - r * .7)], 4) + line([(x, y), (x + r * .45, y + r * .2)], 4) + (big(x, y + r + 34, label, 26) if label else '')
def katori(x, y, f=WHITE, s=1, top=True):  # a small steel cup; (x, y) is the middle of the rim
    return g(path('M-62,0 C-58,64 -34,74 0,74 C34,74 58,64 62,0Z', STEEL) + el(0, 0, 62, 15, f), x, y, s)
def table(y=360): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="#ead3a8"/>' + line([(0, y), (800, y)], 4)
def grid(x, y, ws, hs, cells, size=25, head='#dfeaf7'):
    b = ''; Y = y
    for r, h in enumerate(hs):
        X = x
        for c, w in enumerate(ws):
            b += rect(X, Y, w, h, head if r == 0 else WHITE, 0); s = cells[r][c]; ls = s.split('|') if s else []
            b += words(X + w / 2, Y + h / 2 + 9 - (len(ls) - 1) * size * .6, ls, size); X += w
        Y += h
    return b
def books(x, y, n=3): return ''.join(rect(x + (k % 2) * 8, y - 32 * (k + 1), 150, 32, ('#e57368', '#6fa8dc', '#f0b050')[k], 4) for k in range(n))
def q(x, y, s=60): return big(x, y, '?', s, RED)
def spoon(x, y, rot=0, s=1): return g(line([(0, 0), (0, -110)], 9, f'stroke="{GREY}"') + el(0, 16, 17, 24, STEEL), x, y, s, rot)
def lemon(x, y, r=44): return circ(x, y, r, '#f4d030') + circ(x, y, r * .82, '#fbf0a0') + ''.join(line([(x, y), (x + r * .75 * math.cos(k * .785), y + r * .75 * math.sin(k * .785))], 3, 'stroke="#e0bb28"') for k in range(8))
def face(x, y, r=90, f=SKIN): return circ(x, y - r * .18, r * 1.04, '#2b2030') + circ(x, y, r, f) + dot(x - r * .35, y - r * .1, r * .09) + dot(x + r * .35, y - r * .1, r * .09)

# ---------------------------------------------------------------- intro
parts = ['teeth', 'a stomach', 'a small intestine', 'a large intestine']
def cow(x, y, s=1, f='#e9d3b0'):
    b = ''.join(rect(a, 40, 22, 84, f, 5) for a in (-95, -60, 55, 90)) + el(0, 0, 130, 62, f) + path('M128,-30 C160,10 150,60 146,90', w=7) + el(-150, -40, 46, 34, f, 20) + el(-176, -26, 22, 20, '#f6e6cf') + dot(-158, -50, 5) + path('M-128,-70 C-136,-100 -118,-108 -112,-100', w=7) + el(-112, -50, 20, 10, '#d8b98c', 20)
    return g(b, x, y, s)
def child(x, y, s=1):
    return g(rect(-36, 48, 72, 96, '#e8a13c', 18) + rect(-28, 140, 20, 60, SKIN, 6) + rect(8, 140, 20, 60, SKIN, 6) + face(0, 0, 46) + path('M-14,20 Q0,30 14,20', w=4), x, y, s)
b = cow(230, 170, .95) + child(590, 130, .85) + big(230, 330, 'the cow has', 28) + big(590, 330, 'the child has', 28)
for i, p in enumerate(parts): b += rect(90, 350 + i * 50, 280, 42, '#e3f0da', 8) + big(230, 380 + i * 50, p, 25) + rect(450, 350 + i * 50, 280, 42, '#fbe3c0', 8) + big(590, 380 + i * 50, p, 25)
save('hook', 'The same parts. So why only the cow?', b)

# ---------------------------------------------------------------- cards
b = big(250, 92, 'inside the tube', 28) + big(250, 530, 'in the blood', 28, RED)
b += f'<rect x="0" y="430" width="800" height="70" fill="#f9d0cc"/>'
for k in range(5): b += rect(10 + k * 158, 300, 148, 120, PINK, 14) + circ(60 + k * 158, 372, 22, DEEP) + rect(100 + k * 158, 294, 30, 132, '#fff6e0', 4)
b += beads(50, 165, 9) + big(650, 160, 'a starch chain', 26) + big(650, 194, 'cannot go in', 26, RED)
for x, y in ((115, 262), (273, 340), (431, 360), (431, 395), (589, 460), (273, 466)): b += circ(x, y, 13, SUG)
b += big(600, 262, 'single sugar units go in', 25, '#2e8b57') + lead(700, 530, 721, 410) + big(660, 556, 'a gate', 26)
save('expl.0.0', 'The wall of the gut is made of cells', b)
b = big(40, 130, 'Starch: a chain of sugar units', 28, INK, 'start') + beads(70, 190, 12)
b += big(40, 290, 'Protein: a chain of amino acids', 28, INK, 'start') + beads(70, 350, 12, 'half', AMI, sq=True)
b += big(40, 455, 'Fat: three tails on one small piece', 28, INK, 'start') + fat(70, 520, 1.1)
save('expl.0.1', 'Three big molecules in your food', b)
b = f'<rect x="60" y="238" width="680" height="124" fill="{PINK}"/><rect x="58" y="254" width="684" height="92" fill="#fffaf0"/>' + line([(60, 238), (740, 238)]) + line([(60, 362), (740, 362)]) + line([(60, 254), (740, 254)], 3) + line([(60, 346), (740, 346)], 3) + ''.join(el(300 + (k % 6) * 34, 290 + (k // 6) * 30, 17, 8, WHITE, k * 31) for k in range(12))
b += big(110, 205, 'mouth end', 26) + big(680, 205, 'other end', 26) + big(400, 205, 'rice in the tube', 26) + rect(0, 440, 800, 60, '#f3a59c', 0) + big(400, 480, 'blood', 28) + arrow(400, 340, 400, 436, 8, RED) + big(425, 412, 'food has to go through the wall', 25, RED, 'start')
save('expl.0', 'The gut is a tube, open at both ends', b)

body = '#f7dcc4'
def torso(): return path('M352,140 L352,180 C270,190 240,210 236,270 L246,420 L252,600 L548,600 L554,420 L564,270 C560,210 530,190 448,180 L448,140Z', body) + circ(400, 100, 62, body)
def organs(lbl=True):
    b = tube('M400,126 L400,270', 14, DEEP) + path('M392,262 C410,262 420,250 446,250 C500,250 512,330 470,362 C445,382 410,380 388,372 L384,352 C410,352 420,340 412,318 C400,300 388,290 392,262Z', DEEP)
    b += path('M276,266 C300,232 390,240 404,268 C400,300 330,330 286,336 C270,320 268,290 276,266Z', LIVER) + el(345, 322, 11, 18, BILE, 20) + path('M384,388 C420,376 470,376 500,360 C500,384 440,404 390,402Z', PAN)
    b += tube('M316,520 L316,424 L484,424 L484,510 L440,540 L400,540 L400,590', 24, '#e9a070') + tube('M384,372 C350,392 350,404 360,446 L444,446 L444,466 L350,466 L350,486 L446,486 L446,506 L330,506', 12, PINK)
    return b
b = torso() + organs()
for (x, y, s, tx, ty, a) in ((210, 110, 'mouth', 392, 126, 'end'), (210, 215, 'food pipe', 396, 215, 'end'), (210, 290, 'liver', 300, 290, 'end'), (210, 400, 'pancreas', 395, 394, 'end'), (600, 300, 'stomach', 470, 300, 'start'), (600, 395, 'large', 486, 430, 'start'), (600, 485, 'small', 444, 486, 'start'), (600, 575, 'anus', 404, 588, 'start')):
    b += big(x, y + 8, s, 26, INK, a) + lead(x + (8 if a == 'end' else -8), y, tx, ty)
b += big(600, 430, 'intestine', 26, INK, 'start') + big(600, 520, 'intestine', 26, INK, 'start') + big(210, 322, '(your right)', 23, INK, 'end')
save('expl.1', '', b)
st = [('Mouth', 'chews and wets; starch is cut'), ('Food pipe', 'squeezes each mouthful down'), ('Stomach', 'churns with acid; protein is cut'), ('Small intestine', 'finishes the cutting; food goes to blood'), ('Large intestine', 'takes back water; home of microbes'), ('Rectum', 'keeps the leftovers until you go'), ('Anus', 'the leftovers leave')]
b = line([(60, 110), (60, 530)], 10, f'stroke="{DEEP}"')
for i, (n, j) in enumerate(st): y = 110 + i * 70; b += circ(60, y, 24, PINK) + big(60, y + 9, str(i + 1), 26) + big(100, y + 9, n, 27, INK, 'start') + big(310, y + 9, j, 24, TEAL, 'start')
save('expl.1.0', 'Seven parts, always in this order', b)
def lump(x, y, r): return el(x, y, r, r * .8, '#f3dcae')
b = big(400, 105, 'Force (teeth, stomach wall)', 28) + lump(130, 190, 75) + beads(90, 190, 3, gap=40, r=12) + arrow(230, 190, 310, 190)
for x, y in ((380, 160), (470, 210), (560, 155), (650, 205)): b += lump(x, y, 48) + beads(x - 24, y, 3, gap=24, r=9)
b += big(480, 290, 'small lumps, the same chains', 26) + dashed([(40, 325), (760, 325)]) + big(400, 375, 'Enzymes', 28) + beads(60, 480, 5, gap=48) + enz(132, 458, 'tri', s=.7) + arrow(300, 480, 380, 480) + ''.join(circ(430 + k * 62, 480, 19, SUG) for k in range(5)) + big(550, 540, 'the chain is cut into units', 26)
save('expl.2.0', 'Two ways to break food', b)
def cube(x, y, s, f='#f3dcae'): d = s * .35; return rect(x, y, s, s, f, 2) + poly([(x, y), (x + d, y - d), (x + s + d, y - d), (x + s, y)], '#fbeccb') + poly([(x + s, y), (x + s + d, y - d), (x + s + d, y + s - d), (x + s, y + s)], '#dcbf88')
b = cube(70, 210, 180) + big(160, 430, '2 cm', 28) + words(180, 480, ['outside:', '24 square cm'], 28, TEAL) + arrow(345, 280, 415, 280)
for j in (1, 0):
    for i in (0, 1): b += cube(470 + i * 155 + 34, 175 + j * 155 - 34 + 0, 76, '#ead0a0') + cube(450 + i * 155, 195 + j * 155, 76)
b += big(488, 458, '1 cm', 26) + words(600, 500, ['outside of all eight:', '48 square cm'], 28, TEAL)
save('expl.2.1', 'The same potato, cut into eight', b)
K = {'i': ('#6fb7ea', 'incisors'), 'c': ('#e57368', 'canines'), 'p': ('#f2c14e', 'premolars'), 'm': ('#8cc97a', 'molars')}
def jaw(seq, cx, cy, rx, ry, a0=0, a1=180):
    b = path(f'M{cx-rx},{cy} A{rx},{ry} 0 0 1 {cx+rx},{cy}', w=78, col=INK) + path(f'M{cx-rx},{cy} A{rx},{ry} 0 0 1 {cx+rx},{cy}', w=70, col=PINK)
    W = {'i': 30, 'c': 32, 'p': 38, 'm': 54}; tot = sum(W[c] for c in seq); pts = [(cx - rx * math.cos(math.pi * t / 400), cy - ry * math.sin(math.pi * t / 400)) for t in range(401)]
    L = [0]
    for k in range(400): L.append(L[-1] + math.dist(pts[k], pts[k + 1]))
    s = 0
    for c in seq:
        m = (s + W[c] / 2) / tot * L[-1]; k = min(range(401), key=lambda k: abs(L[k] - m)); k = max(1, min(399, k)); a = math.degrees(math.atan2(pts[k + 1][1] - pts[k - 1][1], pts[k + 1][0] - pts[k - 1][0]))
        w = W[c] * L[-1] / tot * .92; h = {'i': 22, 'c': 30, 'p': 38, 'm': 48}[c]; b += g(rect(-w / 2, -h / 2, w, h, K[c][0], 9), *pts[k], 1, a); s += W[c]
    return b
b = jaw('mmmppciiiicppmmm', 400, 470, 230, 350) + big(400, 205, 'front', 25) + words(400, 260, ['4 incisors', '2 canines', '4 premolars', '6 molars'], 28, INK, 'start', 48)
for i, k in enumerate('icpm'): b += rect(350, 238 + i * 48, 30, 28, K[k][0], 6)
b += big(170, 560, 'back', 25) + big(630, 560, 'back', 25)
save('expl.3.0', 'The lower teeth, seen from above', b)
def quarter(seq, x, y):
    b = ''
    for c in seq: w = {'i': 52, 'c': 52, 'p': 62, 'm': 78}[c]; b += (poly([(x, y), (x + w - 6, y), (x + w - 6, y + 46), (x + w / 2 - 3, y + 84), (x, y + 46)], K[c][0]) if c == 'c' else rect(x, y, w - 6, 70, K[c][0], 8)); x += w
    return b
b = big(60, 120, 'Milk teeth: 5 in a quarter', 29, INK, 'start') + quarter('iicmm', 60, 145) + big(740, 200, '4 × 5 = 20', 30, TEAL, 'end') + big(60, 300, 'Grown-up teeth: 8 in a quarter', 29, INK, 'start') + quarter('iicppmmm', 60, 325) + big(740, 300, '4 × 8 = 32', 30, TEAL, 'end')
for i, k in enumerate('icpm'): b += rect(60 + i * 178, 462, 28, 28, K[k][0], 6) + big(98 + i * 178, 485, K[k][1], 25, INK, 'start')
save('expl.3.1', 'One quarter of the mouth, front to back', b, 'The middle of the mouth is on the left.')
def tooth(cut=True):
    full = 'M300,180 C296,112 360,104 400,138 C440,104 504,112 500,180 C506,240 494,300 484,350 L462,500 C452,526 432,508 426,474 L400,390 L374,474 C368,508 348,526 338,500 L316,350 C306,300 294,240 300,180Z'
    return path(full, '#f1d27a') + path('M312,318 C300,260 296,220 300,180 C296,112 360,104 400,138 C440,104 504,112 500,180 C504,220 500,260 488,318 C478,260 480,220 470,190 C455,150 425,160 400,182 C375,160 345,150 330,190 C320,220 322,260 312,318Z', WHITE) + path('M368,250 C376,226 424,226 432,250 C436,300 440,350 446,470 L438,470 L412,360 C404,344 396,344 388,360 L362,470 L354,470 C360,350 364,300 368,250Z', DEEP, 3)
b = rect(120, 345, 560, 200, '#efe3cf', 20) + rect(120, 300, 560, 62, DEEP, 26) + tooth()
b += big(90, 140, 'enamel', 27, INK) + lead(145, 134, 306, 170) + big(90, 225, 'dentine', 27) + lead(145, 218, 345, 232) + words(685, 160, ['pulp: nerves', 'and blood', 'vessels'], 25) + lead(604, 180, 412, 262) + big(200, 340, 'gum', 27) + big(200, 450, 'jaw bone', 27) + big(610, 450, 'root', 27) + lead(575, 442, 462, 440)
save('expl.4.0', 'Inside a tooth', b)
b = ''
for i, (t1, t2) in enumerate((('bacteria eat', 'sugar'), ('acid makes', 'a dent'), ('the hole reaches', 'the dentine'))):
    x = 20 + i * 262; b += rect(x, 110, 236, 330, '#fdf0d6', 12) + rect(x + 18, 330, 200, 92, '#f1d27a', 4) + rect(x + 18, 250, 200, 80, WHITE, 4)
    if i == 1: b += path(f'M{x+80},250 Q{x+118},312 {x+156},250Z', '#fdf0d6')
    if i == 2: b += path(f'M{x+76},250 L{x+84},330 Q{x+118},392 {x+152},330 L{x+160},250Z', '#6b4a3a')
    for k in range(4): b += rect(x + 46 + k * 40, 214 - (k % 2) * 24 + (24 if i == 1 and k in (1, 2) else 0), 32, 17, FIB, 8)
    if i < 2: b += ''.join(rect(x + 50 + k * 50, 150, 14, 14, SUG, 2) for k in range(4))
    if i: b += ''.join(dot(x + 92 + k * 26, 240 + (k % 2) * 12 + (i - 1) * 40, 6, RED) for k in range(3))
    b += words(x + 118, 475, [t1, t2], 27)
b += big(46, 356 + 24, 'dentine', 25, INK, 'start') + big(46, 300, 'enamel', 25, INK, 'start')
save('expl.4.1', 'How a hole begins', b, 'green: bacteria, yellow: sugar, red: acid')
def throat(x, sw):
    b = rect(x, 90, 370, 430, body, 26) + path(f'M{x+30},210 L{x+150},210 L{x+150},110 L{x+215},110 L{x+255},230 L{x+255},516 L{x+195},516 L{x+195},335 L{x+175},335 L{x+175},516 L{x+115},516 L{x+115},300 L{x+30},262Z', '#fff6e0')
    b += path(f'M{x+177},516 L{x+177},338 L{x+193},338 L{x+193},516Z', DEEP, 2)
    b += path(f'M{x+115},318 Q{x+150},300 {x+184},326', w=14, col=RED) if sw else path(f'M{x+115},318 Q{x+112},280 {x+138},252', w=14, col=RED)
    b += (circ(x + 218, 290, 22, '#d9a25a') + arrow(x + 224, 330, x + 224, 420, 7, BROWN)) if sw else (arrow(x + 182, 130, x + 182, 210, 7, '#2f7fb5') + arrow(x + 150, 340, x + 147, 430, 7, '#2f7fb5'))
    return b + big(x + 105, 400, 'wind-', 23, INK, 'end') + big(x + 105, 428, 'pipe', 23, INK, 'end') + big(x + 264, 400, 'food', 23, INK, 'start') + big(x + 264, 428, 'pipe', 23, INK, 'start') + big(x + 60, 192, 'mouth', 23)
b = throat(20, False) + throat(410, True) + big(205, 556, 'breathing: the flap is up', 26) + big(595, 556, 'swallowing: the flap is down', 26) + big(40, 330, 'flap', 25, RED, 'start') + big(430, 330, 'flap', 25, RED, 'start')
save('expl.5.0', 'Two tubes in your throat', b)
b = ''
for i, (x, y) in enumerate(((20, 90), (410, 90), (20, 335), (410, 335))):
    b += rect(x, y, 370, 225, '#fdf3dd', 12) + circ(x + 28, y + 28, 19, INK) + big(x + 28, y + 37, str(i + 1), 25, WHITE); e = lambda X, Y, k='tri': enz(X, Y, k)
    if i == 0: b += beads(x + 70, y + 190, 5) + enz(x + 205, y + 130, 'tri', s=.85) + arrow(x + 300, y + 60, x + 300, y + 130)
    if i == 1: b += beads(x + 70, y + 160, 5) + enz(x + 205, y + 140, 'tri', s=.85) + big(x + 185, y + 212, 'the join fits the pocket', 25)
    if i == 2: b += beads(x + 30, y + 160, 3) + beads(x + 232, y + 160, 2) + enz(x + 186, y + 120, 'tri', s=.85) + big(x + 185, y + 212, 'cut: now there are two pieces', 25)
    if i == 3: b += enz(x + 205, y + 130, 'tri', s=.85) + words(x + 185, y + 176, ['the same enzyme,', 'ready for the next join'], 25)
save('expl.6.0', 'How amylase cuts a starch chain', b)
b = ''
for i, (n, k, f, t, c, sq) in enumerate((('amylase', 'tri', TEAL, 'starch', SUG, 0), ('protease', 'half', PEP, 'protein', AMI, 1), ('lipase', 'step', LIP, 'fat', 0, 0))):
    y = 200 + i * 165; b += big(40, y - 30, n, 29, INK, 'start') + big(760, y - 30, t, 29, INK, 'end')
    if c: b += beads(330, y, 6, k, c, sq=sq) + enz(411, y - 20, k, f, .85)
    else: b += fat(330, y, 1.1) + g(enz(0, 0, k, f, .7), 366, y - 36)
save('expl.6.1', 'Each enzyme has its own pocket', b)
blob = lambda x, y, f=TEAL: path(f'M{x-90},{y+10} C{x-110},{y-60} {x-60},{y-110} {x},{y-95} C{x+70},{y-110} {x+115},{y-50} {x+92},{y+14} C{x+90},{y+70} {x+50},{y+80} {x+30},{y+80} L{x},{y+38} L{x-30},{y+80} C{x-60},{y+84} {x-92},{y+60} {x-90},{y+10}Z', f)
b = blob(200, 230) + path('M130,220 C140,160 190,150 200,190 C210,230 160,240 180,270 M220,200 C240,150 290,180 270,220 C255,250 230,240 240,280', w=6, col='#dff5f0') + beads(146, 334, 3) + words(200, 430, ['folded: the pocket', 'holds the chain'], 27)
b += arrow(340, 240, 440, 240, 8, RED) + big(390, 212, 'heat', 27, RED) + path('M480,200 C520,110 560,290 600,190 C630,110 660,260 690,180 C720,110 770,200 750,270 C720,340 660,270 620,300', w=16, col=INK) + path('M480,200 C520,110 560,290 600,190 C630,110 660,260 690,180 C720,110 770,200 750,270 C720,340 660,270 620,300', w=10, col=TEAL) + beads(500, 360, 5) + words(620, 430, ['unfolded: no pocket,', 'so the chain is not cut'], 27)
save('expl.7.0', 'What heat does to amylase', b, 'Strong acid makes amylase lose its shape too.')
b = path('M250,120 C330,60 520,70 560,190 C590,290 560,340 556,400 L560,540 L360,540 L350,470 C320,478 270,480 262,452 L262,420 L244,400 L258,384 L254,360 C236,350 226,340 232,326 L256,280 C240,230 220,170 250,120Z', body) + path('M262,386 C310,380 370,384 410,400 L400,430 C350,424 300,426 264,420Z', DEEP)
b += el(520, 300, 16, 30, '#e8bf9c') + el(478, 330, 34, 46, TEAL) + el(430, 462, 42, 22, LIP) + el(335, 452, 36, 13, PEP) + line([(448, 340), (400, 392)], 5, f'stroke="{TEAL}"') + big(600, 250, 'in front', 26, INK, 'start') + big(600, 282, 'of the ear', 26, INK, 'start') + lead(594, 262, 490, 322) + big(600, 430, 'under', 26, INK, 'start') + big(600, 462, 'the jaw', 26, INK, 'start') + lead(594, 444, 450, 462) + big(200, 500, 'under the', 26, INK, 'end') + big(200, 532, 'tongue', 26, INK, 'end') + lead(206, 498, 325, 454) + big(200, 410, 'tongue', 26, INK, 'end') + lead(206, 402, 320, 404)
save('expl.8.0', 'The glands that make saliva', b); save('term.6', 'Three pairs of saliva glands', b)
b = rect(-10, 360, 820, 250, PINK, 0) + f'<rect x="0" y="288" width="800" height="72" fill="#f4e6a0"/>' + ''.join(line([(x, 360), (x, 440)], 3) for x in range(40, 800, 60)) + line([(0, 440), (800, 440)], 3) + ''.join(circ(x + 30, 402, 10, DEEP) for x in range(40, 800, 60) if not 340 < x < 420) + path('M352,288 L352,520 Q400,562 448,520 L448,288Z', '#fff6e0')
b += ''.join(drop(x, y, .62, RED) for x, y in ((385, 480), (420, 400), (378, 330), (360, 210), (470, 170), (620, 220), (150, 200))) + ''.join(g(enz(0, 0, 'half', PEP, .32), x, y) for x, y in ((420, 505), (385, 425), (420, 350), (430, 240), (550, 160), (250, 180), (690, 160)))
b += big(110, 110, 'inside the stomach', 27, INK, 'start') + big(40, 334, 'thick mucus', 27, INK, 'start') + big(40, 500, 'cells of the wall', 27, INK, 'start') + big(600, 500, 'a pit', 27) + lead(560, 492, 452, 470)
save('expl.9.0', 'The stomach wall, close up', b)
b = ''
for i, t in enumerate((['pocket covered:', 'cannot cut'], ['acid takes', 'the cover off'], ['now it cuts', 'protein'])):
    x = 140 + i * 260; b += rect(x - 122, 120, 244, 300, '#fdf3dd', 12) + enz(x, 270, 'half', PEP)
    if i == 0: b += rect(x - 34, 262, 68, 24, GREY, 8)
    if i == 1: b += g(rect(-34, -12, 68, 24, GREY, 8), x + 40, 340, 1, 30) + drop(x - 50, 320, .9, RED) + drop(x - 12, 372, .9, RED)
    if i == 2: b += beads(x - 81, 292, 4, 'half', AMI, sq=True)
    b += words(x, 465, t, 27)
save('expl.9.1', 'How pepsin is switched on', b, 'purple: pepsin, grey: cover, red: acid')
b = ''; cols = ['#d23c2a', '#dd5733', '#e6783b', '#ee9745', '#f4b452', '#f6cc68', '#d9d77a', '#a9d18e', '#8cc9a8', '#78bccb', '#67a5d8', '#5a8cd2', '#5174c4', '#4a5db2', '#44499c']
for p in range(15): b += rect(25 + p * 50, 270, 50, 64, cols[p], 0) + big(50 + p * 50, 312, str(p), 25, WHITE if p in (0, 1, 12, 13, 14, 11) else INK)
b += big(40, 372, 'more acid', 26, INK, 'start') + big(760, 372, 'more basic', 26, INK, 'end') + big(400, 372, '7 is neutral', 26)
b += words(150, 150, ['stomach juice', 'lemon juice'], 26) + lead(150, 200, 150, 266) + words(400, 120, ['pure water, mouth,', 'small intestine'], 26) + lead(400, 170, 400, 266) + big(580, 190, 'soap water', 26) + lead(560, 202, 550, 266)
b += rect(40, 420, 230, 110, '#f5c2b4', 10) + words(155, 462, ['pepsin works,', 'amylase stops'], 26) + rect(290, 420, 300, 110, '#cfe8c3', 10) + words(440, 462, ['amylase works,', 'pepsin stops'], 26)
save('expl.10.0', 'The pH scale', b)
b = path('M80,150 C130,80 330,90 380,150 C380,210 250,250 130,250 C80,240 60,190 80,150Z', LIVER) + big(210, 175, 'liver', 29, WHITE) + path('M430,110 C520,80 620,120 600,220 C580,300 470,310 400,300 L396,262 C440,262 470,250 460,210 C450,170 420,160 430,110Z', DEEP) + big(535, 205, 'stomach', 27)
b += path('M430,330 C520,300 640,340 720,320 C730,370 600,400 440,384Z', PAN) + big(580, 364, 'pancreas', 27) + tube('M398,282 C300,290 290,340 300,400 C310,470 420,490 700,480', 44, PINK) + big(540, 540, 'small intestine', 28) + el(215, 285, 24, 40, BILE, 15) + tube('M222,322 C230,370 250,392 292,398', 10, BILE) + tube('M436,360 C380,370 340,385 314,392', 10, '#e0b030') + big(80, 360, 'gall', 26) + big(80, 392, 'bladder', 26) + lead(130, 352, 200, 300) + big(150, 450, 'bile', 27, '#5d8a22') + lead(180, 440, 246, 388)
b += big(700, 420, 'pancreatic juice', 25, '#a87c10') + lead(600, 412, 390, 372)
save('expl.11.0', 'Two juices flow in from outside', b)
b = ''
for x, t in ((20, ['one big blob', 'of fat']), (284, ['bile makes', 'tiny droplets']), (548, ['lipase cuts', 'a fat molecule'])): b += rect(x, 100, 232, 330, '#e2f1fa', 12) + words(x + 116, 470, t, 27)
b += circ(136, 260, 88, '#f4d35e') + ''.join(circ(326 + (k % 4) * 50, 150 + (k // 4) * 56, 17, '#f4d35e') for k in range(20)) + fat(590, 180, 1) + enz(630, 152, 'step', LIP, .5) + arrow(660, 240, 660, 290) + fat(576, 350, 1, True)
save('expl.11.1', 'What bile does, and what lipase does', b, 'The fat molecule is drawn far larger than the droplets.')
save('expl.11.2', 'Where is it cut, and by what?', grid(20, 90, [130, 190, 190, 250], [70, 120, 120, 120], [['', 'mouth', 'stomach', 'small intestine'], ['starch', 'amylase', '(stops)', 'amylase, then|enzymes on the wall'], ['protein', 'not cut', 'pepsin', 'proteases, then|enzymes on the wall'], ['fat', 'hardly cut', 'hardly cut', 'bile makes droplets,|lipase cuts']], 24), 'The end: glucose, amino acids, fatty acids.')
b = path('M250,560 L250,210 C250,60 550,60 550,210 L550,560Z', PINK) + path('M290,560 L290,215 C290,110 510,110 510,215 L510,560Z', '#fde4e2') + tube('M335,556 L335,230 C335,150 465,150 465,230 L465,556', 16, '#e0574a') + tube('M400,556 L400,250', 16, '#f4e29a')
for k in range(7): y = 170 + k * 52; b += circ(150, y, 11, SUG) + arrow(168, y, 236, y, 4) if k % 2 else circ(200, y, 11, SUG)
b += ''.join(circ(335, y, 7, SUG) for y in (270, 340, 410, 480)) + words(110, 100, ['glucose in', 'the tube'], 26) + words(660, 180, ['wall, one', 'cell thick'], 26) + lead(600, 190, 532, 215) + words(670, 300, ['blood vessel'], 26) + lead(588, 292, 470, 310) + words(690, 420, ['lymph vessel', '(for fat)'], 26) + lead(588, 412, 404, 430)
save('expl.12.0', 'Inside one villus', b)
b = ''
for i, (n, f) in enumerate((('villus', PINK), ('liver', LIVER), ('heart', RED), ('leg muscle', '#e88a78'))):
    x = 105 + i * 197; b += [path(f'M{x-32},340 L{x-32},240 C{x-32},190 {x+32},190 {x+32},240 L{x+32},340Z', f), path(f'M{x-70},250 C{x-40},200 {x+60},220 {x+70},250 C{x+50},310 {x-20},330 {x-60},320Z', f), path(f'M{x},330 C{x-90},260 {x-50},190 {x},235 C{x+50},190 {x+90},260 {x},330Z', f), path(f'M{x-22},190 C{x+40},210 {x+40},290 {x+12},350 L{x-22},350 C{x-52},290 {x-46},220 {x-22},190Z', f)][i] + circ(x, 275, 10, SUG) + big(x, 400, n, 28)
    if i < 3: b += arrow(x + 76, 275, x + 122, 275, 7, RED)
save('expl.12.1', 'The way of one glucose unit', b + words(400, 470, ['The blood carries it all the way.', 'The heart pumps it to every part of the body.'], 27))
b = big(40, 130, 'Goes into the tube in a day: 9 litres', 28, INK, 'start') + rect(40, 150, 160, 90, WATER, 4) + rect(200, 150, 560, 90, '#f4e6a0', 4) + words(120, 190, ['2 litres:', 'food, drink'], 25) + words(480, 190, ['7 litres:', "the body's own juices"], 26) + big(40, 340, 'What happens to it?', 28, INK, 'start') + rect(40, 360, 712, 90, '#cfe8c3', 4) + rect(752, 360, 8, 90, BROWN, 0) + big(396, 414, '8.9 litres go back into the blood', 28) + big(760, 500, '0.1 litre leaves', 26, BROWN, 'end')
save('expl.13.0', 'Where does all the water go?', b)
b = big(40, 110, 'Starch: every unit the same way up', 28, INK, 'start') + beads(330, 235, 8, dots=True) + enz(357, 213, 'tri', s=.85) + tick(150, 210, 1.6) + big(150, 280, 'amylase fits', 25) + dashed([(30, 315), (770, 315)]) + big(40, 365, 'Cellulose: every second unit upside down', 28, INK, 'start') + beads(330, 510, 8, 'sq', FIB, dots='flip') + enz(357, 468, 'tri', s=.85) + cross(150, 480, 1.6) + big(150, 550, 'does not fit', 25)
save('expl.14.0', 'Both are chains of sugar units', b)
def bac(x, y, f, rot=0, s=1): return g(rect(-20, -9, 40, 18, f, 9), x, y, s, rot)
b = tube('M90,520 L90,200 L330,200 L330,470', 60, '#e9a070') + big(210, 290, 'large', 27) + big(210, 322, 'intestine', 27) + circ(560, 290, 210, '#fff6e0') + line([(345, 330), (385, 200)], 3) + line([(345, 360), (400, 428)], 3)
b += f'<path d="M378,395 A210,210 0 0 0 742,395 Z" fill="{PINK}" stroke="{INK}" stroke-width="4"/>' + path('M400,250 C450,200 500,300 560,240 C610,190 660,290 715,240', w=16, col=INK) + path('M400,250 C450,200 500,300 560,240 C610,190 660,290 715,240', w=10, col=FIB)
for x, y, c, r in ((430, 190, '#6fb7ea', 20), (480, 290, PEP, -30), (530, 200, LIP, 40), (590, 270, '#6fb7ea', -20), (640, 190, '#e57368', 15), (670, 300, PEP, 60), (560, 150, '#e57368', 0)): b += bac(x, y, c, r, 1.1)
b += ''.join(dot(x, y, 8, '#f0894a') for x, y in ((450, 340), (500, 360), (560, 330), (610, 360), (650, 345))) + ''.join(arrow(x, 370, x, 420, 4, '#f0894a') for x in (500, 610)) + big(560, 460, 'cells of the wall', 25) + big(560, 545, 'green: a strand of fibre', 26)
save('expl.15.0', 'Who works on your fibre', b)
def tubeline(y, seq): 
    b = ''; x = 40
    for w, h, f, l in seq: b += rect(x, y - h / 2, w, h, f, 10) + (words(x + w / 2, y + 8 - (len(l) - 1) * 14, l, 24) if l else ''); x += w
    return b
dots = lambda x, y, w, h, n: ''.join(bac(x + 24 + (k * 47) % (w - 48), y - h / 2 + 20 + (k * 31) % (h - 40), (TEAL, LIP, PEP)[k % 3], k * 40, .55) for k in range(n))
b = big(40, 110, 'Cow', 30, INK, 'start') + tubeline(210, [(210, 150, '#f7dcc4', None), (130, 70, DEEP, ['rest of', 'stomach']), (240, 46, PINK, ['small intestine']), (140, 70, '#e9a070', ['large'])]) + dots(44, 226, 200, 105, 26) + rect(75, 148, 140, 34, '#fff6e0', 8) + big(145, 173, 'rumen', 25) + big(45, 322, 'most microbes are here, before the small intestine', 26, TEAL, 'start')
b += big(40, 400, 'Person', 30, INK, 'start') + tubeline(470, [(130, 80, DEEP, ['stomach']), (380, 46, PINK, ['small intestine']), (210, 84, '#e9a070', None)]) + dots(552, 470, 200, 80, 14) + big(655, 408, 'large intestine', 24) + big(760, 555, 'most microbes are here, after it', 26, TEAL, 'end')
save('expl.15.1', 'Where do most of the microbes live?', b)
U = 660 / 51
def guts(y0, step, nums=True):
    b = ''
    for i, (n, t, l, w) in enumerate((('cat, 2.5 kg', 1.4, .25, ''), ('rabbit, 3 kg', 3.4, 1.5, ''), ('person, 65 kg', 8, 1.6, ''), ('cow, 470 kg', 51, 10, ''))):
        y = y0 + i * step; b += big(60, y - 14, n, 26, INK, 'start') + f'<rect x="60" y="{y}" width="{t*U:.1f}" height="36" fill="#f4d9a8" stroke="{INK}" stroke-width="3"/><rect x="{60+(t-l)*U:.1f}" y="{y}" width="{l*U:.1f}" height="36" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
        if nums: b += big(max(60 + t * U + 16, 60) if t < 50 else 740, y + (27 if t < 50 else -14), f'{t} m, large part {l if l > 1 else "25 c"}{"m" if l < 1 else " m"}', 25, TEAL, 'start' if t < 50 else 'end')
    return b
save('expl.16.0', 'Four guts, drawn to the same scale', guts(140, 110), 'Red: large intestine. Rounded measurements.')
pair = lambda x, y, r=20: line([(x, y), (x + 46, y)], 5) + circ(x, y, r, SUG) + circ(x + 46, y, r, '#f0894a')
b = big(40, 110, 'Plenty of lactase', 28, INK, 'start') + pair(70, 190) + big(93, 250, 'lactose', 25) + enz(230, 210, 'step', '#2f7fb5', .7) + big(230, 250, 'lactase', 25) + arrow(310, 190, 380, 190) + circ(430, 190, 20, SUG) + circ(490, 190, 20, '#f0894a') + arrow(530, 190, 600, 190) + words(690, 182, ['into the', 'blood'], 27, RED)
b += dashed([(30, 290), (770, 290)]) + big(40, 340, 'Very little lactase', 28, INK, 'start') + pair(70, 430) + arrow(150, 430, 220, 430) + rect(240, 370, 300, 130, '#e9a070', 30) + pair(290, 410, 15) + ''.join(bac(x, y, c, r) for x, y, c, r in ((400, 410, TEAL, 20), (460, 400, PEP, -30), (420, 460, '#e57368', 0), (310, 465, TEAL, 40), (495, 455, FIB, 10))) + big(390, 535, 'bacteria in the large intestine', 25) + arrow(555, 430, 610, 430) + ''.join(circ(640 + (k % 3) * 40, 400 + (k // 3) * 40, 13, WHITE) for k in range(6)) + big(690, 500, 'gas, acids', 26)
save('expl.17.0', 'What happens to milk sugar', b)
b = tube('M60,300 L360,300', 46, PINK) + tube('M420,120 L420,400', 96, '#e9a070') + f'<rect x="352" y="280" width="40" height="40" fill="{PINK}"/>' + tube('M400,440 C380,480 350,500 360,548', 16, DEEP) + words(190, 220, ['end of the', 'small intestine'], 26) + big(520, 180, 'large intestine', 27, INK, 'start') + big(520, 400, 'caecum', 27, INK, 'start') + lead(514, 392, 440, 400) + big(520, 500, 'appendix', 27, INK, 'start') + lead(514, 492, 384, 486) + arrow(420, 340, 420, 180, 6, WHITE)
save('expl.20.0', 'Where the appendix is', b)

# ---------------------------------------------------------------- steps
b = face(250, 300, 110) + path('M215,350 Q250,368 285,350', w=5) + lemon(620, 400, 60) + path('M380,200 C440,140 560,140 600,300', w=4, extra='stroke-dasharray="9 9"') + q(460, 330, 110)
save('setup.a1.0', 'Does your mouth wait for the food?', b)
save('setup.a1.3', 'My two times', grid(120, 130, [330, 230], [80, 120, 120], [['', 'seconds'], ['sitting quietly', ''], ['with the lemon', '']], 29), 'Write your own numbers.')
def sugar(k, x, y): return [cube(x - 32, y - 20, 62, WHITE), ''.join(cube(x - 50 + (i % 2) * 54, y - 36 + (i // 2) * 52, 30, WHITE) for i in range(4)), path(f'M{x-58},{y+40} Q{x},{y-50} {x+58},{y+40}Z', WHITE) + ''.join(dot(x - 30 + (i * 17) % 62, y + 6 + (i * 11) % 28, 3, GREY) for i in range(9))][k]
b = table(330)
for k, n in enumerate(('whole lump', 'four pieces', 'powder')): x = 140 + k * 260; b += sugar(k, x, 270) + big(x, 375, n, 28) + katori(x, 430, WATER) + q(x, 170)
save('setup.a2.0', 'Which one will be gone first?', b)
save('setup.a2.3', 'How long did each one take?', grid(120, 110, [320, 240], [75, 100, 100, 100], [['', 'time'], ['whole lump', ''], ['four pieces', ''], ['powder', '']], 29), 'Write your own times.')
def cat(x, y): return el(x, y, 46, 30, '#b5a08a') + circ(x - 48, y - 30, 24, '#b5a08a') + poly([(x - 68, y - 46), (x - 64, y - 70), (x - 50, y - 53)], '#b5a08a') + poly([(x - 44, y - 53), (x - 32, y - 70), (x - 28, y - 44)], '#b5a08a') + dot(x - 56, y - 32, 3) + dot(x - 42, y - 32, 3) + path(f'M{x+44},{y-6} C{x+80},{y-20} {x+74},{y-60} {x+60},{y-66}', w=8, col='#8f7b66') + rect(x - 34, y + 20, 12, 26, '#b5a08a', 4) + rect(x + 22, y + 20, 12, 26, '#b5a08a', 4)
def rabbit(x, y): return el(x, y, 46, 34, '#d9cdbd') + circ(x - 46, y - 26, 24, '#d9cdbd') + el(x - 54, y - 70, 8, 26, '#d9cdbd', -8) + el(x - 36, y - 70, 8, 26, '#d9cdbd', 8) + dot(x - 54, y - 30, 4) + circ(x + 48, y + 4, 12, WHITE) + el(x - 10, y + 32, 34, 9, '#d9cdbd')
b = cat(110, 310) + rabbit(270, 315) + child(385, 165, .95) + cow(632, 250, .78) + ''.join(big(x, 410, n, 27) + big(x, 446, f, 24, TEAL) for x, n, f in ((100, 'cat', 'eats animals'), (255, 'rabbit', 'eats plants'), (390, 'person', 'eats both'), (640, 'cow', 'eats plants')))
save('setup.a3.0', 'Whose intestines are the longest?', b + big(400, 530, 'Write the four names in order.', 28))
b = rect(0, 90, 800, 440, '#f0dfbf', 0) + line([(60, 110), (60, 520)], 4, f'stroke="{RED}"') + big(75, 128, 'start line', 24, RED, 'start')
for i, (n, w) in enumerate((('cat', 14), ('rabbit', 34), ('person', 80), ('cow', 510))): y = 170 + i * 92; L = w * 2.3; b += big(65, y - 8, n, 26, INK, 'start') + rect(60, y, min(L, 760), 36, '#fbf3df', 2) + (rect(60 + L - [2.5, 15, 16, 0][i] * 2.3, y, [2.5, 15, 16, 0][i] * 2.3, 36, RED, 2) if i < 3 else '')
save('setup.a3.2', 'Lay the strips from one start line', b + big(560, 420, 'the cow’s strip goes on and on', 24), 'Measure the red parts of the cat and the rabbit.')
save('setup.a3.3', 'My four animals', grid(20, 100, [120, 170, 140, 160, 170], [90, 85, 85, 85, 85], [['', 'eats', 'weight', 'whole|strip', 'red part'], ['cat'] + [''] * 4, ['rabbit'] + [''] * 4, ['person'] + [''] * 4, ['cow'] + [''] * 4], 26), 'Fill it in from your strips.')
def strip(x, y, w, f, kind, h=70, n=4):
    k = w / n; d = f'M{x},{y} '
    for i in range(1, n): d += key(0, kind).replace('-20.0', '20').replace('-20', '20') and {'tri': f'L{x+i*k-16},{y} L{x+i*k},{y+24} L{x+i*k+16},{y} ', 'half': f'L{x+i*k-16},{y} A16,16 0 0 0 {x+i*k+16},{y} ', 'sq': f'L{x+i*k-14},{y} L{x+i*k-14},{y+24} L{x+i*k+14},{y+24} L{x+i*k+14},{y} '}[kind]
    return path(d + f'L{x+w},{y} L{x+w},{y+h} L{x},{y+h}Z', f) + ''.join(dashed([(x + i * k, y + 28), (x + i * k, y + h)]) for i in range(1, n))
b = ''
for i, (n, f, k, s) in enumerate((('starch', '#e57368', 'tri', 'triangle'), ('protein', AMI, 'half', 'half circle'), ('fibre', FIB, 'sq', 'square'))): y = 130 + i * 135; b += big(40, y + 44, n, 28, INK, 'start') + strip(160, y, 460, f, k) + big(640, y + 44, s, 27, INK, 'start')
b += line([(160, 490), (275, 490)], 4) + line([(160, 480), (160, 500)], 4) + line([(275, 480), (275, 500)], 4) + big(217, 530, '6 cm', 26) + big(320, 530, 'dashed line: a join', 26, INK, 'start')
save('setup.a4.0', 'Three paper chains', b)
def tag(x, y, kind, f, n='', bend=0):
    t = {'tri': f'L-16,80 L{bend},104 L16,80', 'half': 'L-16,80 A16,16 0 0 0 16,80', 'sq': 'L-14,80 L-14,104 L14,104 L14,80'}[kind]
    return g(path(f'M-60,-60 L60,-60 L60,80 {" ".join(reversed(t.split(" "))) if 0 else ""} L16,80 ' + {'tri': f'L{bend},104 L-16,80', 'half': 'A16,16 0 0 1 -16,80', 'sq': 'L14,80 L14,104 L-14,104 L-14,80'}[kind] + ' L-60,80Z', f) + big(0, 18, n, 24), x, y)
b = tag(315, 170, 'tri', '#f0b050', 'tag') + arrow(420, 180, 420, 270) + strip(40, 330, 720, '#ead9f2', 'half', 90) + big(400, 470, 'Try every tag on every strip: nine tries.', 27)
b = tag(160, 160, 'tri', '#f0b050') + tag(330, 160, 'half', FIB) + tag(500, 160, 'sq', PINK) + big(330, 96, '', 24) + arrow(620, 130, 620, 270) + strip(60, 330, 680, '#f1e6d0', 'tri', 80).replace('L230.0', 'L230.0') + big(400, 455, 'Does the tooth fill the notch with no gap?', 28)
save('setup.a4.2', 'Try every tag on every strip', b, 'Three tags and three strips make nine tries.')
b = tag(250, 200, 'tri', '#f0b050', 'amylase', 44) + arrow(180, 330, 250, 318, 7, RED) + big(150, 380, 'push the tooth', 26, RED) + big(150, 412, 'to one side', 26, RED) + strip(420, 300, 340, '#e57368', 'tri', 80) + q(590, 270, 80) + big(590, 430, 'Does it still fit?', 28)
save('setup.a4.3', 'Bend the tooth and try again', b)
def four(names, y=330, f=WHITE, n=None): return ''.join(katori(110 + i * 193, y, f if isinstance(f, str) else f[i], 1.1) + big(110 + i * 193, y + 62, 'ABCD'[i] if not n else n[i], 32) + words(110 + i * 193, y + 125, names[i], 25) for i in range(4))
N4 = [['water'], ['saliva'], ['heated', 'saliva'], ['saliva', 'and lemon']]
save('setup.e1.1', 'Runny or thick? Guess for each cup', table(360) + four(N4) + ''.join(q(110 + i * 193, 250, 70) for i in range(4)))
W_, S_, H_, L_ = ('water', WATER), ('saliva', '#f4eeb0'), ('heated|saliva', '#f3b88a'), ('lemon|juice', '#f4d030')
b = table(440) + four([['']] * 4, 410) + big(20, 88, 'first half teaspoon', 25, TEAL, 'start') + big(20, 238, 'second half teaspoon', 25, TEAL, 'start')
for i, (p, r) in enumerate(((W_, W_), (W_, S_), (W_, H_), (L_, S_))):
    for (n, f), y in ((p, 130), (r, 282)): x = 110 + i * 193; b += drop(x - 50, y, 1, f) + words(x - 24, y + 8 - (len(n.split('|')) - 1) * 13, n.split('|'), 24, INK, 'start')
    b += arrow(110 + i * 193, 330, 110 + i * 193, 380, 5)
save('setup.e1.3', 'What goes into each cup of paste', b, '1 tablespoon of cool paste in every cup')
b = table(400) + ''.join(katori(90 + i * 140, 390, WHITE, .95) + spoon(104 + i * 140, 376, 18) + big(90 + i * 140, 446, 'ABCD'[i], 30) for i in range(4)) + clock(680, 230, 84, '10 minutes', .999) + words(300, 130, ['Stir each cup once', 'after 5 minutes.'], 29)
save('setup.e1.4', 'Give the saliva time to work', b)
def tilt(n, title, key_):
    b = big(200, 100, '1. flat on the table', 26) + circ(200, 320, 170, STEEL) + circ(200, 320, 148, '#eef1f7') + ''.join(circ(118 + i * 55, 232 + (16 if i in (0, 3) else 0), 22, WHITE) + big(118 + i * 55, 241 + (16 if i in (0, 3) else 0), n[i], 24) for i in range(4)) + big(200, 530, 'four blobs in a row', 26)
    b += big(600, 100, '2. lift that edge', 26) + line([(400, 470), (790, 470)], 5) + books(620, 470) + g(rect(0, -9, 330, 18, STEEL, 8), 440, 462, 1, -18) + el(735, 348, 20, 11, WHITE, -18) + arrow(785, 465, 785, 375, 4) + big(650, 330, 'about 10 cm', 25) + big(600, 530, 'after 1 minute, measure', 26) + clock(480, 240, 52)
    save(key_, title, b)
tilt('ABCD', 'Race the four blobs', 'setup.e1.5'); tilt('1234', 'Race the four blobs', 'setup.e2.2')
save('setup.e1.6', 'My results', grid(20, 90, [90, 250, 190, 230], [90, 85, 85, 85, 85], [['cup', 'what went in', 'my guess', 'how far it|ran (cm)'], ['A', 'water', '', ''], ['B', 'saliva', '', ''], ['C', 'heated saliva', '', ''], ['D', 'saliva and lemon', '', '']], 26), 'Compare each cup with cup A.')
save('setup.e2.3', 'My results', grid(60, 90, [90, 220, 170, 200], [90, 85, 85, 85, 85], [['cup', 'thick food', 'liquid', 'how far it|ran (cm)'], ['1', 'starch paste', 'water', ''], ['2', 'starch paste', 'saliva', ''], ['3', 'isabgol gel', 'water', ''], ['4', 'isabgol gel', 'saliva', '']], 26), 'Compare 1 with 2, and 3 with 4.')
def plate(x, y, full): return el(x, y, 120, 40, STEEL) + el(x, y - 4, 96, 28, '#eef1f7') + (path(f'M{x-50},{y-4} Q{x-10},{y-70} {x+30},{y-4}Z', WHITE) + el(x + 52, y - 10, 24, 12, '#d98a2a') if full else '')
b = dashed([(400, 90), (400, 520)]) + big(200, 130, 'just before lunch', 28) + big(600, 130, '20 minutes after lunch', 28) + plate(200, 330, True) + plate(600, 330, False) + q(200, 250) + q(600, 250) + big(200, 420, 'the belly is empty', 26) + big(600, 420, 'the belly is full', 26)
save('setup.e3.0', 'When is a belly noisier?', b, 'More sounds before, more after, or the same?')
def listen(tl, cap):
    b = table(470) + rect(50, 452, 620, 24, '#6fa8dc', 6) + circ(120, 405, 42, '#2b2030') + circ(122, 412, 38, SKIN) + dot(118, 392, 4) + path('M160,440 C170,380 330,350 400,392 L400,452 L165,452Z', '#4a9c8c') + rect(396, 400, 210, 48, '#5b4a7a', 18) + rect(596, 396, 48, 50, SKIN, 14)
    b += path('M384,256 C480,250 562,340 566,452 L450,452 C452,390 436,330 384,296Z', '#e8a13c') + rect(338, 262, 26, 112, '#c79a5c', 4) + circ(372, 224, 48, '#2b2030') + circ(376, 232, 44, SKIN) + dot(408, 226, 4) + clock(690, 200, 62, tl, .5) + big(190, 330, 'tube', 26) + lead(222, 322, 340, 320) + big(40, 524, 'The ear rests on the tube, and the tube', 25, INK, 'start') + big(40, 556, 'on the shirt, a little below the navel.', 25, INK, 'start')
    return b
save('setup.e3.1', 'Before lunch: count for 3 minutes', listen('3 minutes', ''))
b = listen('3 minutes', '')
save('setup.e3.2', '20 minutes after lunch: the same spot', b)
save('setup.e3.3', 'How many sounds in 3 minutes?', grid(70, 130, [220, 210, 230], [100, 110, 110], [['', 'before|lunch', '20 minutes|after lunch'], ['first person', '', ''], ['second person', '', '']], 27), 'Write your own counts.')
b = grid(60, 120, [260, 260], [80, 130, 130], [['cup', 'how far (cm)'], ['test cup|(my one change)', ''], ['control cup|(no change)', '']], 27) + rect(620, 110, 70, 400, '#f2dc8a', 4) + ''.join(line([(620, 130 + k * 24), (620 + (34 if k % 5 == 0 else 20), 130 + k * 24)], 3) for k in range(16)) + big(655, 548, 'ruler (cm)', 25)
save('setup.c1.2', 'Measure both trails', b)

b = table(360) + ''.join(katori(x, 350, WHITE, 1.3) + spoon(x + 16, 334, 18, 1.1) + words(x, 480, t, 27) for x, t in ((170, ['test cup:', 'one change']), (420, ['control cup:', 'no change']))) + clock(660, 220, 80, '3 or 4 minutes', .3) + big(295, 130, 'same paste, same saliva', 28)
save('setup.c1.1', 'Only one thing is different', b)

# ---------------------------------------------------------------- flashcards
b = path('M352,140 L352,520 L470,520 L470,300 L560,110 L430,90Z', 'none')
save('term.7', 'The epiglottis', throat(215, True) + big(235, 330, 'flap', 26, RED, 'start'), 'The flap is down while you swallow.')
b = ''.join(el(120 + (k % 5) * 36, 200 + (k // 5) * 26, 20, 9, WHITE, k * 37) for k in range(15)) + big(190, 320, 'rice', 27) + el(190, 430, 90, 60, '#e2b877') + ''.join(dot(140 + (k * 37) % 110, 405 + (k * 23) % 55, 6, '#b98a4a') for k in range(8)) + big(190, 530, 'roti', 27) + circ(560, 300, 190, '#fff') + line([(260, 230), (376, 260)], 3) + path('M420,300 ' + ' '.join(f'L{420+i*28},{300+60*math.sin(i*.9)}' for i in range(11)), 'none', 4) + ''.join(circ(420 + i * 28, 300 + 60 * math.sin(i * .9), 15, SUG) for i in range(11)) + big(560, 530, 'sugar units in a chain', 26)
save('term.10', 'Starch', b)
b = beads(60, 200, 13, 'half', AMI, sq=True) + enz(303, 180, 'half', PEP, .8) + big(450, 130, 'pepsin', 28, PEP) + arrow(400, 260, 400, 340) + beads(60, 420, 5, 'half', AMI, sq=True) + beads(440, 420, 6, 'half', AMI, sq=True) + big(400, 500, 'the protein chain is now two shorter chains', 27)
save('term.12', 'Pepsin cuts protein, in acid', b)
b = path('M80,220 C140,140 380,150 430,220 C430,300 280,350 140,350 C80,330 50,270 80,220Z', LIVER) + big(240, 255, 'liver', 32, WHITE) + drop(200, 400, 1.2, BILE) + drop(260, 420, 1.2, BILE) + big(235, 500, 'makes bile', 28) + el(620, 250, 52, 70, TEAL) + big(620, 160, 'saliva gland', 28) + drop(600, 370, 1.2, WATER) + drop(645, 395, 1.2, WATER) + big(620, 500, 'makes saliva', 28)
save('term.14', 'Glands make juices', b, 'Not to scale: the liver is far bigger.')
b = drop(400, 120, 1.4, WATER) + big(440, 130, 'saliva, with amylase in it', 26, INK, 'start') + beads(100, 250, 12) + arrow(400, 300, 400, 370) + ''.join(beads(80 + i * 116, 450, 2) for i in range(6)) + big(400, 530, 'short pieces, two sugar units long', 27)
save('term.9', 'Amylase cuts a starch chain', b)
b = el(400, 320, 360, 210, STEEL) + el(400, 312, 300, 165, '#eef1f7') + ''.join(el(190 + (k % 4) * 34, 240 + (k // 4) * 26, 18, 11, '#9c3b2e', k * 29) for k in range(12)) + big(240, 350, 'rajma', 27) + g(rect(-90, -14, 180, 28, '#7fae3a', 14) + ''.join(line([(-70 + k * 35, -12), (-60 + k * 35, 12)], 3) for k in range(5)), 430, 250, 1, -12) + big(440, 320, 'drumstick', 27) + circ(580, 270, 46, '#cfe39a') + circ(580, 270, 32, '#f29aa6') + big(590, 350, 'guava', 27) + circ(400, 410, 50, '#e2b877') + big(510, 420, 'roti', 27)
save('term.18', 'Foods with a lot of fibre', b)

# ---------------------------------------------------------------- things needed
def things(key_, items):
    b = ''; n = len(items); c = 4 if n > 6 else 3; rows = math.ceil(n / c)
    for i, (d, l) in enumerate(items):
        r = i // c; k = min(c, n - r * c); x = 400 + ((i % c) - (k - 1) / 2) * (760 / c); y = 300 + (r - (rows - 1) / 2) * (500 / rows); q_ = .78 if rows > 2 else 1; b += g(d(0, 0), x, y - (42 if rows > 2 else 30), q_) + words(x, y + (24 if rows > 2 else 62), l.split('|'), 24)
    save(key_, '', rect(10, 10, 780, 580, '#f6e6c6', 20) + b)
cup = lambda f=WHITE: lambda x, y: katori(x, y - 20, f, .8)
cups = lambda n: lambda x, y: ''.join(katori(x + (i - (n - 1) / 2) * 42, y - 15, WHITE, .36) for i in range(n))
bowl = lambda f: lambda x, y: katori(x, y - 25, f, 1)
tumb = lambda f: lambda x, y: path(f'M{x-32},{y-50} L{x+32},{y-50} L{x+25},{y+45} L{x-25},{y+45}Z', STEEL) + el(x, y - 50, 32, 9, f)
pl = lambda x, y: circ(x, y, 50, STEEL) + circ(x, y, 38, '#eef1f7')
bk = lambda x, y: g(books(-75, 45), x, y, .9)
ruler = lambda x, y: rect(x - 75, y - 15, 150, 30, '#f2dc8a', 3) + ''.join(line([(x - 65 + k * 14, y - 15), (x - 65 + k * 14, y - 3)], 3) for k in range(10))
pen = lambda x, y: g(rect(-60, -8, 100, 16, SUG, 2) + poly([(40, -8), (62, 0), (40, 8)], '#f6e0c0') + rect(-70, -8, 14, 16, PINK, 3), x, y, 1, -25)
note = lambda x, y: rect(x - 36, y - 48, 72, 96, '#6fa8dc', 6) + rect(x - 26, y - 38, 54, 76, WHITE, 3) + ''.join(line([(x - 18, y - 22 + k * 16), (x + 20, y - 22 + k * 16)], 2) for k in range(4))
clk = lambda x, y: clock(x, y + 4, 42)
sp = lambda x, y: spoon(x, y + 20, 40, .9)
lm = lambda x, y: lemon(x, y, 42)
pan = lambda x, y: path(f'M{x-50},{y-20} L{x+40},{y-20} L{x+34},{y+30} L{x-44},{y+30}Z', GREY) + line([(x + 40, y - 12), (x + 90, y - 22)], 10)
cloth = lambda x, y: rect(x - 50, y - 34, 100, 68, '#8fc1d8', 4) + ''.join(line([(x - 50, y - 16 + k * 18), (x + 50, y - 16 + k * 18)], 3) for k in range(3))
rock = lambda x, y: ''.join(cube(x - 62 + k * 44, y - 10, 28, WHITE) for k in range(3))
sci_ = lambda x, y: circ(x - 22, y + 30, 15, '#e57368') + circ(x + 22, y + 30, 15, '#e57368') + line([(x - 14, y + 18), (x + 24, y - 46)], 7, f'stroke="{GREY}"') + line([(x + 14, y + 18), (x - 24, y - 46)], 7, f'stroke="{GREY}"')
st3 = lambda x, y: ''.join(rect(x - 70, y - 38 + k * 26, 140, 20, f, 2) for k, f in enumerate(('#e57368', AMI, FIB)))
cards = lambda x, y: ''.join(rect(x - 66 + k * 46, y - 20, 38, 38, '#d8b98c', 2) for k in range(3))
pack = lambda x, y: rect(x - 34, y - 48, 68, 96, '#e6f0d6', 6) + rect(x - 34, y - 20, 68, 34, '#7fae3a', 0)
label = lambda x, y: ''.join(rect(x - 60 + k * 32, y - 14, 26, 28, WHITE, 3) + big(x - 47 + k * 32, y + 8, 'ABCD'[k], 23) for k in range(4))
things('flow.e1', [(cup(), 'cooled|starch paste'), (pan, 'small pan'), (cups(4), '4 small cups'), (cups(2), '2 katoris'), (bowl(WATER), 'just-boiled|water'), (lm, 'half a lemon'), (sp, 'teaspoons,|tablespoon'), (tumb(WATER), 'water'), (pl, 'big plate'), (bk, '3 books'), (ruler, 'ruler, clock'), (label, 'labels, pencil')])
things('flow.e2', [(cup(), 'cool starch|paste'), (pack, 'isabgol husk'), (tumb(WATER), 'water'), (cups(4), '4 small cups'), (cups(1), 'katori for|saliva'), (sp, 'teaspoons,|tablespoon'), (pl, 'big plate'), (bk, '3 books'), (ruler, 'ruler'), (clk, 'timer')])
things('flow.a2', [(rock, '3 lumps of|rock sugar'), (cloth, 'clean cloth'), (tumb(GREY), 'steel tumbler|for crushing'), (cups(3), '3 katoris'), (tumb(WATER), 'water'), (sp, '3 spoons'), (clk, 'timer'), (note, 'notebook'), (pen, 'pencil')])
things('flow.a4', [(st3, '3 strips, 24 cm'), (cards, '3 pieces of|card, 5 cm'), (sci_, 'scissors'), (ruler, 'ruler'), (note, 'notebook'), (pen, 'pencil')])
half = lambda x, y: el(x - 46, y + 8, 46, 52, '#e0b41e') + lemon(x - 42, y, 44) + el(x + 50, y + 8, 46, 52, '#e0b41e') + lemon(x + 54, y, 44)
tiss = lambda x, y: ''.join(g(path('M-34,-30 Q0,-38 34,-30 Q28,0 34,30 Q0,22 -34,30 Q-28,0 -34,-30Z', WHITE) + line([(-20, -14), (18, -14)], 2, 'stroke="#c3cad8"'), x - 42 + k * 28, y - 12 + k * 9) for k in range(4))
things('flow.a1', [(half, 'a lemon,|cut in half'), (tiss, '4 clean tissues'), (clk, 'timer'), (note, 'notebook'), (pen, 'pencil')])
b = path('M270,480 L270,210 C270,70 530,70 530,210 L530,480Z', PINK) + path('M306,480 L306,215 C306,116 494,116 494,215 L494,480Z', '#fde4e2') + tube('M352,520 L352,232 C352,158 448,158 448,232 L448,520', 20, '#e0574a')
for k in range(4): y = 196 + k * 68; b += circ(190, y, 11, SUG) + arrow(210, y, 334, y, 5)
b += ''.join(circ(352, y, 7, SUG) for y in (230, 298, 366, 434)) + ''.join(circ(448, y, 7, SUG) for y in (250, 310, 370, 430, 490)) + arrow(448, 530, 448, 588, 8, RED) + arrow(352, 590, 352, 534, 8, RED)
b += words(120, 110, ['digested food', 'in the intestine'], 26) + words(660, 150, ['wall of', 'the villus'], 26) + lead(600, 158, 514, 210) + words(670, 300, ['blood vessel'], 26) + lead(584, 292, 456, 334) + words(640, 536, ['the blood carries', 'the food away'], 26) + lead(524, 548, 466, 556) + words(200, 560, ['blood comes in'], 26) + lead(300, 552, 338, 560)
save('term.17', 'Absorption in one villus', b)

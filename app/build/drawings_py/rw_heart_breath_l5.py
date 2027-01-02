"""Drawings for sci.body.heart-blood-breath.L5. Run: python3 rw_heart_breath_l5.py <out folder>"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, arrow, circ, curve, dot, el, g, line, poly, wrap
from l45_h4 import dashed, path, rect, thin, tube
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CREAM, RED, BLUE, O2, AIR, WATER, PUR, SKIN, GREY = '#fff6e0', '#e0483e', '#3f7fd6', '#1769d1', '#dceffc', '#9fd6ef', '#9a63b8', '#b9785a', '#c9ccd6'
PINK, GREEN, DARK, TAN, YEL = '#f4b0ae', '#7bbf4e', '#6b3b1c', '#e9cf9c', '#f6c744'
def put(k, body, bg=CREAM): open(f'{OUT}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def t(x, y, s, n=25, c=INK, a='middle'): return ''.join(big(x, y + i * (n + 6), q, n, c, a) for i, q in enumerate(s.split('|')))
def head(s): return t(400, 48, s, 30)
def arr(pts, col=INK, w=7, h=None):
    """A coloured line with an arrow head at the end; pts is a list of points."""
    h = h or w * 2.4; (x1, y1), (x2, y2) = pts[-2], pts[-1]; a = math.atan2(y2 - y1, x2 - x1); q = pts[:-1] + [(x2 - h * .7 * math.cos(a), y2 - h * .7 * math.sin(a))]
    p = [(x2, y2), (x2 - h * 1.2 * math.cos(a - .5), y2 - h * 1.2 * math.sin(a - .5)), (x2 - h * 1.2 * math.cos(a + .5), y2 - h * 1.2 * math.sin(a + .5))]
    return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in q)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/><polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def bez(p0, p1, p2, n=16): return [((1 - s) ** 2 * p0[0] + 2 * s * (1 - s) * p1[0] + s * s * p2[0], (1 - s) ** 2 * p0[1] + 2 * s * (1 - s) * p1[1] + s * s * p2[1]) for s in [i / n for i in range(n + 1)]]
def carr(p0, p1, p2, col=INK, w=7): return arr(bez(p0, p1, p2), col, w)
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 2.5) + dot(x2, y2, 5)
def dots(n, x, y, w, h, seed, r=8, c=O2):
    R = random.Random(seed); P = []
    while len(P) < n:
        q = (x + R.random() * w, y + R.random() * h)
        if all(math.dist(q, p) > r * 2.5 for p in P): P.append(q)
    return ''.join(dot(round(a), round(b), r, c) for a, b in P)
def box(x, y, w, h, s, f='#fff', n=25): k = s.count('|'); return rect(x, y, w, h, f, 14) + t(x + w / 2, y + h / 2 + 9 - k * (n + 6) / 2, s, n)
def cell(x, y, r=34, f='#fbe3c8'): return circ(x, y, r, f) + dot(x, y, r * .3, '#a06a9c')
def rbc(x, y, rx=20, ry=13, rot=0): return el(x, y, rx, ry, RED, rot)
# ---------- bodies
def lung(x, y, s=1, f=PINK, m=1): return f'<g transform="translate({x} {y}) scale({s * m} {s})">{path("M8,0 C60,-10 100,70 104,150 C106,200 80,214 50,200 C26,190 8,190 6,160 Z", f)}</g>'
def fish(x, y, s=1, f='#a9bccb', m=1, outline=False):
    b = path('M-170,0 C-120,-80 20,-90 110,-18 L180,-70 L172,0 L180,70 L110,18 C20,90 -120,80 -170,0Z', f) + path('M-85,-58 C-62,-25 -62,25 -85,58')
    if not outline: b += poly([(-30, -66), (40, -62), (20, -100)], f) + poly([(-20, 66), (30, 60), (0, 96)], f)
    return f'<g transform="translate({x} {y}) scale({s * m} {s})">{b}{circ(-122, -18, 11, "#fff")}{dot(-124, -18, 5)}{path("M-168,2 L-146,8")}</g>'
def hop(x, y, s=1, f='#a9d67c'):
    b = path('M-150,-10 C-150,-70 120,-60 190,20 C120,60 -110,62 -150,-10Z', f) + circ(-178, -12, 44, f) + circ(-196, -24, 9, '#fff') + dot(-198, -24, 4)
    b += path('M-200,-52 C-215,-90 -250,-100 -270,-96', 'none', 4) + path('M-186,-54 C-190,-95 -215,-120 -235,-122', 'none', 4)
    b += line([(-100, 44), (-120, 90), (-140, 110)]) + line([(-50, 52), (-50, 95), (-68, 112)]) + path('M10,46 L110,-96 L150,108', 'none', 13, INK) + path('M10,46 L110,-96', 'none', 7, f) + line([(150, 108), (126, 114)])
    return g(b, x, y, s)
def heart4(x, y, s=1, col=True, labels=True):
    """Four chambers, seen from the front."""
    c = (BLUE, RED) if col is True else col if col else ('#fff', '#fff')
    b = path('M-160,-110 C-170,-170 -60,-180 0,-130 C60,-180 170,-170 160,-110 C170,40 90,150 0,200 C-90,150 -170,40 -160,-110Z', '#d98a80')
    b += path('M-140,-100 C-140,-150 -40,-145 -16,-112 L-16,-40 L-136,-40 Z', c[0]) + path('M140,-100 C140,-150 40,-145 16,-112 L16,-40 L136,-40 Z', c[1])
    b += path('M-142,-26 L-18,-26 L-18,150 C-90,110 -138,50 -142,-26Z', c[0]) + path('M20,-26 L124,-26 C118,50 80,98 20,130Z', c[1])
    if labels:
        for X, Y, q in ((-78, -90, 'right|atrium'), (76, -90, 'left|atrium'), (-78, 8, 'right|ventricle'), (70, 8, 'left|ventricle')): b += t(X, Y, q, 19, '#fff' if col is True else INK)
    return g(b, x, y, s)
def tree(x, y, L, a, d, w, col='#8fb3c9', sac=None, sp=.5):
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a); b = thin(round(x), round(y), round(x2), round(y2), col, w)
    if d == 0: return b + (circ(round(x2), round(y2), 7, sac) if sac else '')
    return b + tree(x2, y2, L * .72, a - sp, d - 1, w * .68, col, sac, sp) + tree(x2, y2, L * .72, a + sp, d - 1, w * .68, col, sac, sp)
def gill(x, y, s=1, f=RED):
    b = ''
    for k in range(4):
        b += ''.join(thin(-10 + k * 26, -70 + j * 14, 26 + k * 26, -62 + j * 14, f, 7) for j in range(11)) + path(f'M{-10 + k * 26},-80 C{-34 + k * 26},-30 {-34 + k * 26},40 {-10 + k * 26},88', 'none', 7, '#f0e6d8')
    return g(b, x, y, s)
def fhead(x, y, s=1, op=True):
    b = path('M-300,10 C-240,-130 -60,-190 130,-190 L330,-180 L330,190 L130,190 C-60,180 -230,120 -300,40 L-250,26 Z', '#a9bccb') + circ(-150, -60, 26, '#fff') + dot(-154, -60, 12)
    b += path('M-50,-120 C70,-110 80,110 -40,128 C-90,60 -90,-60 -50,-120Z', '#fbe9e2') + gill(-34, 6, 1.05)
    return g(b, x, y, s)
# ---------- things
def tumbler(x, y, w=90, h=120, f=WATER, lev=.8): return rect(x, y + h * (1 - lev), w, h * lev, f, 4, 'style="stroke-width:0"') + path(f'M{x},{y} L{x},{y+h} L{x+w},{y+h} L{x+w},{y}')
def ruler(x, y, L=150, rot=0):
    b = rect(0, 0, L, 34, '#f4dc94', 4) + ''.join(thin(10 + k * 10, 0, 10 + k * 10, 16 if k % 5 == 0 else 9, INK, 2) for k in range(int((L - 15) / 10)))
    return g(b, x, y, 1, rot)
def brush(x, y, s=1, spread=40, tip=40, h=90):
    """Hairs point down; spread = half width of the hairs at their widest."""
    b = rect(-9, -190, 18, 150, '#c98a4b', 6) + rect(-17, -46, 34, 46, GREY, 4)
    for k in range(-6, 7): b += path(f'M{k*2.4},0 C{k*spread/7:.0f},{h*.35:.0f} {k*spread/6:.0f},{h*.6:.0f} {k*tip/6:.0f},{h - abs(k) * 2}', 'none', 4, '#7a4a2a')
    return g(b, x, y, s)
def book(x, y, s=1): return g(rect(0, 0, 100, 124, '#4aa3df', 8) + rect(16, 10, 74, 104, '#fff', 3) + ''.join(thin(24, 30 + k * 18, 82, 30 + k * 18, GREY, 3) for k in range(5)), x, y, s)
def pencil(x, y, c=YEL, rot=-30, s=1): return g(rect(0, 0, 100, 18, c, 2) + poly([(100, 0), (126, 9), (100, 18)], '#f4e3c4') + poly([(118, 6), (126, 9), (118, 12)], INK), x, y, s, rot)
def sheet(x, y, w=100, h=124, f='#fff'): return rect(x, y, w, h, f, 2)
def cup(x, y, l, f='#fff', n=None, s=1): return g(path('M-40,-46 L40,-46 L30,40 L-30,40Z', f) + t(0, 12, l, 32) + (t(0, -60, str(n), 28) if n is not None else ''), x, y, s)
def straw(x, y, L=300, f=DARK, part=1): return rect(x, y, L, 24, '#eef7fb', 3) + rect(x + 3, y + 5, (L - 6) * part, 14, f, 2, 'style="stroke-width:0"')
def dropper(x, y, f=WATER, rot=0, s=1): return g(el(0, -74, 17, 26, RED) + path('M-9,-50 L-9,10 L-4,34 L4,34 L9,10 L9,-50Z', f), x, y, s, rot)
def mbox(x, y, w=110, h=60, d=26): return poly([(x, y), (x + 20, y - d), (x + w + 20, y - d), (x + w, y)], '#fbe9c8') + rect(x, y, w, h * .6, '#d9622b', 2) + poly([(x + w, y), (x + w + 20, y - d), (x + w + 20, y - d + h * .6), (x + w, y + h * .6)], '#b94d1e')
def jug(x, y, f=WATER): return path(f'M{x},{y} L{x+10},{y+120} L{x+90},{y+120} L{x+100},{y} L{x-14},{y-12}Z', '#eef7fb') + path(f'M{x+3},{y+34} L{x+10},{y+118} L{x+90},{y+118} L{x+97},{y+34}Z', f, 1) + path(f'M{x+98},{y+20} C{x+140},{y+20} {x+136},{y+90} {x+93},{y+90}')
def squeeze(x, y, rot=0, s=1, f=WATER, plug=False, cap=True):
    b = path('M-46,110 L-46,-20 C-46,-50 -18,-52 -18,-70 L18,-70 C18,-52 46,-50 46,-20 L46,110Z', '#eef7fb') + path('M-43,108 L-43,-6 L43,-6 L43,108Z', f, 1)
    if plug: b += el(0, -48, 15, 24, '#fff') + circ(-5, -40, 7, '#fff') + circ(6, -54, 7, '#fff')
    if cap: b += path('M-20,-70 L-20,-88 L-5,-94 L-4,-116 L4,-116 L5,-94 L20,-88 L20,-70Z', '#d9622b')
    return g(b, x, y, s, rot)
def cotton(x, y): return ''.join(circ(x + a, y + b, r, '#fff') for a, b, r in ((-26, 8, 26), (24, 10, 28), (0, -18, 30), (0, 14, 28)))
def clockf(x, y, r=56, a=90, lab=''): q = math.radians(a); return circ(x, y, r, '#fff') + ''.join(thin(x + (r - 9) * math.sin(k * math.pi / 6), y - (r - 9) * math.cos(k * math.pi / 6), x + (r - 3) * math.sin(k * math.pi / 6), y - (r - 3) * math.cos(k * math.pi / 6), INK, 3) for k in range(12)) + thin(x, y, x + (r - 16) * math.sin(q), y - (r - 16) * math.cos(q), RED, 5) + dot(x, y, 6)
def bowl(x, y, f=WATER): return path(f'M{x-70},{y} C{x-60},{y+80} {x+60},{y+80} {x+70},{y}Z', f) + el(x, y, 70, 15, '#eef7fb')
def beans(x, y): return ''.join(el(x - 56 + (k % 6) * 22 + (k // 6 % 2) * 10, y - 36 + k // 6 * 20, 11, 8, '#a63a30', 20) for k in range(24))
def scissors(x, y): return circ(x - 40, y - 20, 17, 'none') + circ(x - 40, y + 20, 17, 'none') + thin(x - 26, y - 12, x + 60, y + 30, INK, 8) + thin(x - 26, y + 12, x + 60, y - 30, INK, 8)
def hand(x, y, s=1, m=1, rot=0):
    """Back of a hand, wrist at the left, fingers to the right."""
    b = path('M-240,-46 L-90,-58 C-30,-76 20,-84 60,-80 L170,-84 C196,-84 196,-54 170,-52 L74,-46 L190,-44 C216,-42 214,-12 190,-12 L76,-12 L182,-4 C206,0 202,28 180,26 L72,20 L150,36 C172,44 164,66 144,62 L40,48 C0,62 -40,66 -70,60 L-20,110 C-10,130 -36,142 -52,126 L-120,66 L-240,52Z', SKIN)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s * m} {s})">{b}</g>'
def finger(x, y, rot=0, lab=''): return g(path('M-17,0 C-17,-26 17,-26 17,0 L19,120 L-19,120Z', '#d39a78') + path('M-9,-6 C-9,-18 9,-18 9,-6', '#f6d9c6', 3) + (t(0, 84, lab, 30) if lab else ''), x, y, 1, rot)
def face(x, y, mouth=True):
    """A face from the side, looking right."""
    b = path('M-90,110 L-90,60 C-150,-10 -130,-130 -20,-130 C60,-130 80,-70 78,-40 L104,-4 L80,4 L84,20 ' + ('L70,30 L84,42 ' if mouth else 'L84,30 ') + 'C86,70 50,76 10,70 L10,110Z', SKIN)
    return g(b + path('M-90,60 C-170,-20 -140,-160 -20,-150 C40,-148 70,-116 70,-90 C20,-100 -20,-80 -30,-30 C-44,-10 -60,20 -90,60Z', '#2c2230') + dot(44, -36, 6), x, y)
def kid(x, y, s=1, f='#e07aa0', arms=''):
    b = rect(-26, 60, 20, 90, SKIN, 8) + rect(6, 60, 20, 90, SKIN, 8) + path('M-36,-40 L36,-40 L50,80 L-50,80Z', f) + circ(0, -84, 40, SKIN) + path('M-42,-80 C-46,-136 46,-136 42,-80 C30,-104 -20,-108 -42,-80Z', '#2c2230') + dot(-13, -82, 4) + dot(13, -82, 4) + path('M-10,-66 C-4,-60 4,-60 10,-66', 'none', 3)
    return g(arms + b, x, y, s)
def grid(items, cols=3):
    """A picture of the things needed: [(drawing function centred in its own place, label)]"""
    rows = -(-len(items) // cols); b = rect(14, 14, 772, 572, '#f3dfb4', 20); ch = 560 / rows; cw = 760 / cols
    for i, (f, l) in enumerate(items):
        r = i // cols; n = min(cols, len(items) - r * cols); x = 400 + (i % cols - (n - 1) / 2) * cw; y = 20 + r * ch
        b += g(f, x, y + ch * .42, 1 if rows < 3 else .8) + t(x, y + ch - 22 - 29 * l.count('|'), l, 23)
    return b
I = {'brush': g(brush(0, 20, .7, 40, 30), 0, 0), 'tum': tumbler(-45, -60), 'ruler': ruler(-75, -17, 150, 0), 'book': book(-50, -62), 'pencil': pencil(-50, 24), 'cups': ''.join(cup(-60 + k * 40, -30 if r == 0 else 40, 'WB'[r], '#dceffc' if r == 0 else '#fbd9d6', None, .46) for r in (0, 1) for k in range(4)), 'beans': beans(0, 0)}
def things():
    nb, pc, ru = (I['book'], 'notebook'), (I['pencil'], 'pencil'), (I['ruler'], 'ruler')
    white = (sheet(-50, -62), 'white paper')
    put('flow.a1', grid([(I['brush'], 'soft paintbrush'), (I['tum'], 'clear tumbler|of water'), ru, nb, pc]))
    put('flow.a2', grid([(I['cups'], '4 W cups, 4 B cups'), (I['beans'], '70 dried beans'), (rect(-110, -20, 220, 40, '#c98a4b', 3) + t(0, -34, '1 metre', 23), 'strip of floor|or table'), nb, pc]))
    put('flow.a4', grid([(sheet(-70, -70, 90, 112) + sheet(-48, -58, 90, 112) + sheet(-26, -46, 90, 112), '3 sheets of paper'), (pencil(-50, 24, RED), 'red pencil'), (pencil(-50, 24, BLUE), 'blue pencil'), (pencil(-50, 24), 'ordinary pencil')], 2))
    put('flow.a5', grid([(straw(-100, -12, 200, '#eef7fb'), 'clear straw'), (dropper(0, 20, '#eef7fb'), 'dropper'), (cup(0, 0, '', DARK), 'cup of dark water'), (I['tum'], 'clean water'), (el(0, 0, 104, 40, '#e6e8ee') + el(0, -4, 78, 26, '#fff'), 'plate with|white paper'), (g(mbox(-60, 0), 0, -30, .8) + g(mbox(-60, 0), 10, 40, .8), '2 matchboxes')]))
    put('flow.a6', grid([(el(0, 0, 100, 46, GREY) + el(0, -4, 76, 32, '#e6e8ee'), 'steel plate|from the fridge'), ru, (clockf(0, 0), 'clock that|shows seconds'), nb, pc]))
    put('flow.e1', grid([(tumbler(-84, -50, 72, 100, '#fff', 0) + tumbler(12, -50, 72, 100, '#fff', 0), '2 clear tumblers'), (jug(-50, -56, DARK), 'cooled dark tea'), (jug(-50, -56), 'clean water'), (path('M-54,-40 L-40,56 L40,56 L54,-40Z', '#d9622b') + path('M-54,-40 C-30,-90 30,-90 54,-40', 'none'), 'bucket'), (ruler(-75, -40) + g(rect(0, 0, 120, 22, '#2c3b66', 8) + rect(96, 0, 34, 22, '#4aa3df', 6), -60, 20), 'ruler and marker'), (thin(-60, 10, 50, 10, GREY, 9) + el(66, 10, 26, 17, GREY), 'spoon'), white, nb, pc]))
    put('flow.e2', grid([(squeeze(0, 10, 0, .7), 'squeeze bottle'), (cotton(0, 0), 'cotton wool'), (path('M-44,-56 L44,-56 L34,56 L-34,56Z', GREY), 'steel tumbler'), (jug(-50, -56), 'jug of water'), (circ(-20, 0, 46, YEL) + rect(20, 24, 90, 22, '#f4dc94', 2) + t(-20, 9, '3 m', 24), 'measuring tape'), (rect(-50, -11, 100, 22, '#fff', 8), 'chalk'), nb, pc], 4))
    put('flow.p1', grid([nb, pc, (clockf(0, 0), 'clock that|shows seconds'), (sheet(-90, -62, 180, 120), 'chart paper'), (''.join(pencil(-64, -36 + k * 28, c, 0) for k, c in enumerate((RED, GREEN, BLUE))), 'colour pencils'), (circ(-10, -14, 42, '#dceffc') + thin(20, 18, 56, 56, INK, 13), 'hand lens|(if you have one)')]))
    put('flow.c1', grid([(mbox(-65, 0), 'empty matchbox'), (sheet(-56, -56, 90, 104, '#f2efe6') + ''.join(thin(-44, -38 + k * 15, 22, -38 + k * 15, GREY, 4) for k in range(6)), 'thin paper'), (''.join(thin(-50, -30 + k * 18, 54, -38 + k * 18, '#c98a4b', 6) for k in range(4)), 'toothpicks'), (rect(-30, -44, 60, 12, TAN, 3) + rect(-24, -32, 48, 62, '#d94f86', 2) + rect(-30, 30, 60, 12, TAN, 3), 'thread'), (circ(0, 0, 44, '#f3dfb4') + circ(0, 0, 24, '#f3dfb4'), 'sticky tape'), (scissors(0, 0), 'scissors'), ru, (bowl(0, -30), 'bowl of water')], 4))
    put('flow.c2', grid([(sheet(-50, -62) + pencil(-36, 30, YEL, -40), 'paper and pencil'), (squeeze(0, 6, 0, .7, cap=False), 'bottle'), (path('M-34,-50 L34,-50 C30,-34 70,-14 62,24 C52,58 -52,58 -62,24 C-70,-14 -30,-34 -34,-50Z', '#c8703c'), 'round pot'), (path('M-84,-24 L-66,40 L66,40 L84,-24Z', '#7db6d9') + el(0, -24, 84, 15, WATER), 'wide basin'), (jug(-50, -56), '1 litre jug'), ru, (sheet(-64, -50, 128, 100, '#f2efe6') + ''.join(thin(-50, -34 + k * 16, 50, -34 + k * 16, GREY, 4) for k in range(6)), 'newspaper')], 4))
# ---------- cards
def cards():
    put('hook', rect(20, 80, 370, 400, WATER) + rect(410, 80, 370, 400, '#eaf4fb') + rect(410, 400, 370, 80, GREEN, 4) + fish(205, 300, .75) + fish(590, 380, .75) + dots(3, 60, 110, 290, 80, 2) + dots(78, 425, 95, 340, 200, 5)
        + head('The same fish, in water and in air') + dot(140, 560, 9, O2) + t(160, 569, '= oxygen, in the same amount of water or air', 24, a='start') + t(205, 516, 'pond water') + t(595, 516, 'air'))
    b = head('From the air to a cell in your toe') + rect(20, 190, 130, 130, '#eaf4fb') + t(85, 264, 'air', 28) + box(200, 190, 130, 130, 'lungs', PINK, 28) + box(385, 190, 190, 130, 'heart, blood|and vessels', '#f0a49c') + cell(690, 255, 68) + t(690, 350, 'a body cell', 25)
    for x1, x2 in ((152, 196), (332, 381), (577, 618)): b += arr([(x1, 230), (x2, 230)], O2, 9) + arr([(x2, 285), (x1, 285)], '#8a8d99', 9)
    b += thin(20, 130, 330, 130, INK, 4) + thin(20, 130, 20, 160, INK, 4) + thin(330, 130, 330, 160, INK, 4) + t(175, 114, 'respiratory system', 26) + thin(345, 400, 575, 400, INK, 4) + thin(345, 400, 345, 360, INK, 4) + thin(575, 400, 575, 360, INK, 4) + t(460, 436, 'circulatory system', 26)
    put('expl.0.0', b + arr([(120, 500), (180, 500)], O2, 9) + t(196, 509, 'oxygen going in', 25, a='start') + arr([(510, 500), (450, 500)], '#8a8d99', 9) + t(526, 509, 'carbon dioxide', 25, a='start') + t(526, 540, 'coming out', 25, a='start'))
    # path of air
    b = path('M150,590 L150,470 C60,440 40,520 30,590Z M150,590', SKIN) + path('M30,600 C34,480 90,440 190,420 L196,350 C120,330 110,120 250,100 C380,90 420,170 410,230 L440,290 L408,300 L412,330 L396,340 L408,356 C404,400 360,392 322,388 L322,424 C430,440 500,480 510,600Z', '#e9b795')
    b += path('M404,268 C360,262 300,262 272,290 C262,320 268,350 268,390', 'none', 24, AIR) + rect(252, 384, 34, 34, '#f29b4b', 6) + rect(256, 420, 26, 84, '#bcd7e6', 4) + ''.join(thin(256, 434 + k * 14, 282, 434 + k * 14, INK, 3) for k in range(5))
    b += path('M269,504 L210,560', 'none', 20, '#bcd7e6') + path('M269,504 L330,560', 'none', 20, '#bcd7e6') + arr([(480, 262), (422, 268)], O2, 9) + circ(330, 200, 9, '#fff') + dot(333, 200, 4)
    for X, Y, q, a1, a2 in ((520, 212, 'nose', 424, 262), (520, 330, 'throat', 272, 330), (520, 404, 'larynx (voice box)', 284, 401), (520, 470, 'trachea (windpipe)', 280, 466), (560, 560, 'two bronchi', 322, 552)): b += thin(X - 8, Y - 8, a1, a2, INK, 3) + t(X, Y, q, 26, a='start')
    b = b.replace('</g>', '</g>') + path('M180,190 C170,80 400,60 408,178 C340,130 260,150 236,210 C226,260 214,280 196,330 C150,300 176,230 180,190Z', '#2c2230')
    put('expl.1', head('The way in') + b + t(490, 300, 'air', 24, O2) )
    b = head('Tubes that branch, and bags of air at the ends') + lung(218, 190, 1.55, PINK, 1) + lung(202, 190, 1.55, PINK, -1) + thin(210, 90, 210, 230, '#bcd7e6', 20)
    for m in (1, -1): b += tree(210, 228, 62, math.pi / 2 - m * .72, 4, 12, '#5d8fae', '#fff', .33)
    b += circ(590, 300, 180, '#fff') + dashed([(322, 400), (424, 230)]) + dashed([(322, 412), (440, 402)]) + thin(590, 130, 590, 214, '#5d8fae', 20)
    S = [(530, 230), (650, 230), (500, 316), (590, 300), (680, 316), (540, 396), (640, 396)]
    for x, y in S: b += circ(x, y, 46, AIR)
    for i, (x, y) in enumerate(S): b += path(f'M{x-44},{y+10} C{x-20},{y-14} {x+20},{y+30} {x+44},{y-6}', 'none', 7, RED if i % 2 else BLUE) + path(f'M{x-20},{y-40} C{x+6},{y-12} {x-10},{y+14} {x+14},{y+42}', 'none', 6, BLUE if i % 2 else RED)
    put('expl.1.0', b + t(210, 565, 'about 23 branchings', 25) + t(590, 520, 'air sacs (alveoli), and round|them a net of capillaries', 25))
    b = head('Oxygen crosses by itself') + rect(20, 80, 350, 380, AIR, 4) + rect(370, 80, 40, 380, '#e7b9a8', 2) + rect(410, 80, 370, 380, '#f6c6c0', 4) + dots(34, 40, 130, 300, 310, 3, 10) + dots(6, 440, 130, 310, 300, 8, 10) + rbc(600, 220, 62, 36) + rbc(640, 380, 62, 36)
    for y in (170, 250, 330, 410): b += arr([(330, y), (450, y)], O2, 9)
    b += arr([(450, 210), (332, 210)], O2, 4)
    put('expl.2', b + t(190, 112, 'air in the alveolus') + t(595, 112, 'blood') + t(390, 496, 'very thin, wet wall') + dot(250, 540, 10, O2) + t(270, 549, '= oxygen. Many cross over, few come back.', 24, a='start'))
    b = head('What moves the air')
    for X, inn in ((200, 1), (600, 0)):
        s = 1.25 if inn else 1.0; y = 190
        b += path(f'M{X-150},130 C{X-190},260 {X-175},420 {X-160},480 L{X+160},480 C{X+175},420 {X+190},260 {X+150},130', '#f6dcc8') + lung(X + 6, y, s, AIR) + lung(X - 6, y, s, AIR, -1) + thin(X, 110, X, 200, '#5d8fae', 16)
        b += path(f'M{X-165},{466} C{X-90},{466} {X+90},{466} {X+165},466' if inn else f'M{X-165},466 C{X-120},396 {X+120},396 {X+165},466', 'none', 16, RED)
        b += arr([(X + 40, 84), (X + 40, 140)] if inn else [(X + 40, 140), (X + 40, 84)], O2, 9)
        b += (arr([(X, 476), (X, 530)], INK, 7) if inn else arr([(X, 480), (X, 428)], INK, 7)) 
        b += t(X, 556, 'In: it pulls down' if inn else 'Out: it goes back up', 25)
    put('expl.3', b + t(400, 590, 'red: the diaphragm, a wide sheet of muscle', 24))
    b = head('One quiet breath of an adult') + rect(140, 90, 200, 420, '#a9c3d6', 4) + t(240, 290, '2,100 ml|old air that|stayed in', 25) + rect(140, 90, 200, 2, INK, 0)
    b += rect(480, 340, 200, 70, '#3fa0ea', 4) + t(580, 384, '350 ml', 27, '#fff') + rect(480, 410, 200, 30, '#f29b4b', 4) + t(700, 434, '150 ml', 25, a='start') + arr([(470, 380), (352, 380)], O2, 9)
    put('expl.3.0', b + t(580, 318, 'new air: 500 ml', 27) + t(580, 480, 'The orange part only|fills the tubes.', 24) + t(240, 546, 'air in the lungs after', 24) + t(240, 575, 'a quiet breath out', 24) + t(580, 190, '2,100 + 350 = 2,450|350 is one seventh of it', 25))
    b = head('Water goes through, and does not turn back') + fhead(390, 310) + arr([(20, 330), (130, 332)], O2, 11) + carr((160, 334), (290, 330), (345, 320), O2, 9) + carr((470, 330), (560, 350), (640, 300), O2, 11)
    put('expl.4', b + t(64, 262, 'water in', 25) + t(630, 276, 'water out', 25) + lead(300, 540, 390, 410) + t(240, 566, 'gills, full of blood', 25) + t(600, 566, '(gill cover cut away)', 23))
    b = head('One gill, closer and closer') + path('M150,90 C50,180 50,400 150,500', 'none', 26, '#f0e6d8') + path('M150,90 C50,180 50,400 150,500', 'none', 3)
    for k in range(15): y = 118 + k * 26; x = 150 - 70 * math.sin(math.pi * (y - 90) / 410); b += thin(x + 8, y, x + 150, y - 8, RED, 9)
    b += circ(570, 300, 205, '#fff') + dashed([(226, 262), (400, 192)]) + dashed([(226, 274), (420, 440)]) + rect(372, 284, 396, 34, RED, 8)
    for k in range(9): b += rect(400 + k * 39, 200, 13, 82, '#f0766c', 5) + rect(400 + k * 39, 320, 13, 82, '#f0766c', 5)
    for k in (1, 3, 5, 7): b += arr([(426 + k * 39 - 39 + 39, 178), (426 + k * 39, 268)], O2, 6)
    put('expl.4.0', b + t(140, 548, 'gill bone with|filaments (red threads)', 23) + t(570, 440, 'lamellae:|thin plates', 25) + thin(570, 418, 560, 396, INK, 3) + t(575, 540, 'a piece of one filament', 25) + t(570, 164, 'water', 25, O2))
    b = head('The same plates, in water and in air') + rect(20, 80, 370, 400, WATER) + rect(410, 80, 370, 400, '#eef6fb')
    for k in range(6): b += path(f'M{60+k*56},440 C{54+k*56},340 {70+k*56},240 {62+k*56},130', 'none', 22, INK) + path(f'M{60+k*56},440 C{54+k*56},340 {70+k*56},240 {62+k*56},130', 'none', 15, RED)
    for k in range(6): x = 480 + k * 46; b += path(f'M{x},440 C{x},360 {560+k*14},330 {560+k*14},150', 'none', 22, INK) + path(f'M{x},440 C{x},360 {560+k*14},330 {560+k*14},150', 'none', 15, RED)
    for k in range(5): b += dots(5, 82 + k * 56, 150, 10, 250, k + 20, 6)
    b += dots(20, 430, 95, 90, 220, 31, 6) + dots(22, 670, 95, 90, 240, 32, 6)
    put('expl.5', b + t(205, 520, 'Water holds them apart.|Oxygen reaches every side.', 24) + t(595, 520, 'They stick together. Oxygen|reaches only the outside.', 24) + t(740, 585, '') )
    def flow(w, bl, opp, cap):
        b = head('In opposite directions' if opp else 'In the same direction') + rect(60, 110, 680, 120, '#bfe2f5', 6) + rect(60, 270, 680, 120, '#f6b9b2', 6) + rect(60, 230, 680, 40, '#e7cdbf', 2)
        for i in range(5):
            x = 130 + i * 135; b += circ(x, 180, 36, '#fff') + t(x, 190, str(w[i]), 28) + circ(x, 320, 36, '#fff') + t(x, 330, str(bl[i]), 28)
            d = w[i] - bl[i]
            if d: b += arr([(x, 222), (x, 280)], '#1c8a4c', 5 + d / 14)
        b += arr([(90, 130), (200, 130)], O2, 8) + t(214, 138, 'water', 25, O2, 'start') + (arr([(710, 372), (600, 372)], '#a3221a', 8) + t(590, 381, 'blood', 25, '#a3221a', 'end') if opp else arr([(90, 372), (200, 372)], '#a3221a', 8) + t(214, 381, 'blood', 25, '#a3221a', 'start'))
        return b + t(400, 440, cap, 25) + arr([(150, 520), (150, 560)], '#1c8a4c', 8) + t(176, 548, '= oxygen crossing. Numbers = parts of oxygen.', 24, a='start')
    put('expl.6', flow([100, 80, 60, 50, 50], [0, 20, 40, 50, 50], False, 'At 50 and 50 they are equal, and it stops.'))
    put('expl.6.0', flow([100, 80, 60, 40, 20], [80, 60, 40, 20, 0], True, 'The water always has more, so it never stops.'))
    b = head('Inside your heart') + heart4(400, 300, 1.28) + arr([(110, 130), (230, 190)], BLUE, 11) + arr([(690, 130), (570, 190)], RED, 11)
    b += carr((350, 430), (200, 530), (130, 460), BLUE, 11) + carr((440, 430), (620, 530), (690, 440), RED, 11)
    put('expl.7', b + t(100, 90, 'from the body', 25) + t(700, 90, 'from the lungs', 25) + t(100, 430, 'to the lungs', 25) + t(700, 410, 'to the body', 25) + t(670, 300, 'thick wall', 25) + thin(612, 306, 560, 320, INK, 3) + t(400, 590, 'The person is facing you, so their right side is on your left.', 23))
    b = head('Two loops') + box(310, 80, 180, 66, 'lungs', '#dceffc', 28) + box(310, 500, 180, 66, 'body', '#f7e2c6', 28)
    b += heart4(400, 300, .62, labels=False) + carr((368, 340), (150, 250), (306, 120), BLUE, 9) + carr((494, 120), (640, 190), (478, 242), RED, 9) + carr((432, 336), (760, 440), (494, 540), RED, 18) + carr((306, 540), (40, 420), (316, 244), BLUE, 14)
    for n, x, y in ((1, 348, 250), (2, 352, 322), (3, 332, 113), (4, 448, 250), (5, 438, 322), (6, 332, 533)): b += circ(x, y, 17, YEL) + t(x, y + 9, str(n), 24)
    put('expl.7.0', b + t(125, 150, 'gentle push:|about 25', 25, BLUE) + t(690, 400, '') + t(690, 330, 'strong push:|about 120', 25, RED) + t(135, 575, '1 right atrium  2 right ventricle', 20) * 0 + t(20, 200, '', 23) + t(640, 130, '') )
    b = head('Three kinds of tubes, cut across') + circ(170, 270, 110, RED) + circ(170, 270, 60, '#fbe3df') + circ(400, 270, 30, '#f4b0ae') + rbc(400, 270, 21, 21) + circ(630, 270, 110, BLUE) + circ(630, 270, 94, '#e3ecfa') + ''.join(rbc(x, y) for x, y in ((150, 250), (190, 288), (600, 230), (660, 260), (610, 310), (660, 330)))
    put('expl.8', b + t(170, 430, 'artery|thick, stretchy wall|from the heart', 25) + t(400, 430, 'capillary|one cell|thick', 25) + t(630, 430, 'vein|thinner wall|to the heart', 25) + t(400, 570, 'Not to scale: a real capillary is hundreds of times thinner.', 23))
    b = head('A valve in a vein')
    for X, o in ((210, 1), (590, 0)):
        b += rect(X - 80, 100, 160, 380, '#f6c6c0', 4) + thin(X - 80, 100, X - 80, 480, BLUE, 14) + thin(X + 80, 100, X + 80, 480, BLUE, 14)
        for m in (-1, 1): b += path(f'M{X+m*74},330 C{X+m*70},290 {X+m*48},260 {X+m*44},220' if o else f'M{X+m*74},330 C{X+m*50},330 {X+m*6},300 {X+m*3},240', 'none', 13, '#7a2f8f')
        b += (arr([(X, 460), (X, 130)], RED, 12) if o else arr([(X, 120), (X, 205)], RED, 12)) + t(X, 520, 'open: blood goes up|to the heart' if o else 'shut: blood cannot|go back', 25)
    put('expl.8.0', b + t(400, 290, 'flaps', 25, '#7a2f8f') + thin(366, 284, 262, 262, '#7a2f8f', 3) + thin(434, 284, 572, 280, '#7a2f8f', 3) + t(400, 130, 'heart', 25) + t(400, 160, 'is up', 25))
    b = head('The biggest tubes') + tube('M310,60 L310,180', 34, BLUE) * 0 + tube('M300,90 L300,230', 36, BLUE) + tube('M300,350 L300,560', 36, BLUE) + tube('M420,250 C420,90 560,90 560,230 L560,560', 40, RED) + tube('M370,260 C370,170 330,150 250,130', 28, BLUE) * 0 + heart4(400, 350, .9, labels=False) + tube('M352,352 C350,230 400,190 480,190', 26, BLUE)
    b += arr([(300, 100), (300, 190)], '#fff', 7) + arr([(300, 540), (300, 470)], '#fff', 7) + arr([(560, 380), (560, 500)], '#fff', 7)
    for x, y, q, a1, a2, an in ((250, 130, 'vena cava|(from above)', 282, 140, 'end'), (250, 520, 'vena cava|(from below)', 282, 515, 'end'), (620, 330, 'aorta', 582, 325, 'start'), (620, 190, 'artery to|the lungs', 484, 190, 'start')): b += thin(x + (6 if an == 'end' else -6), y - 8, a1, a2, INK, 3) + t(x, y, q, 25, a=an)
    put('expl.8.1', b + t(130, 330, 'blue: little|oxygen', 24, BLUE) + t(690, 460, 'red: a lot|of oxygen', 24, RED))
    def fishloop(col=True, title='A fish: two chambers, one loop'):
        c = (BLUE, RED) if col else ('#8a8d99', '#8a8d99'); f = ('#9dbdf0', '#f7b0a9') if col else ('#fff', '#fff')
        return head(title) + box(60, 250, 170, 90, 'atrium', f[0], 27) + box(300, 110, 200, 90, 'ventricle', f[0], 27) + box(570, 250, 170, 90, 'gills', '#dceffc', 27) + box(300, 400, 200, 90, 'body', '#f7e2c6', 27) + carr((150, 244), (170, 160), (292, 156), c[0], 11) + carr((508, 156), (640, 160), (655, 242), c[0], 11) + carr((655, 348), (640, 444), (508, 446), c[1], 11) + carr((292, 446), (170, 440), (150, 348), c[0], 11)
    put('expl.9', fishloop() + thin(40, 230, 40, 96, INK, 3) * 0 + t(150, 230, '') + t(400, 300, 'heart = atrium|and ventricle', 25) + t(400, 560, 'blue: little oxygen, red: a lot of oxygen', 25))
    def froghum(frog, col=True):
        c = (BLUE, RED, PUR) if col else ('#8a8d99',) * 3; f = ('#9dbdf0', '#f7b0a9', '#cfa6e0') if col else ('#fff',) * 3
        b = head('A frog: three chambers' if frog else 'A human: four chambers') + box(300, 76, 200, 66, 'lungs', '#dceffc', 27) + box(270, 510, 260, 66, 'body and skin' if frog else 'body', '#f7e2c6', 27) + box(232, 210, 160, 86, 'right|atrium', f[0], 24) + box(408, 210, 160, 86, 'left|atrium', f[1], 24)
        if frog: b += box(270, 340, 260, 100, 'one ventricle', f[2], 26) + arr([(312, 298), (340, 338)], c[0], 9) + arr([(488, 298), (460, 338)], c[1], 9) + arr(bez((268, 380), (30, 240), (292, 106)), c[2], 10) + arr([(400, 442), (400, 504)], c[2], 11)
        else: b += box(232, 340, 160, 100, 'right|ventricle', f[0], 24) + box(408, 340, 160, 100, 'left|ventricle', f[1], 24) + thin(400, 190, 400, 462, INK, 10) + arr([(312, 298), (312, 336)], c[0], 9) + arr([(488, 298), (488, 336)], c[1], 9) + arr(bez((228, 390), (30, 250), (292, 106)), c[0], 10) + arr([(488, 442), (460, 504)], c[1], 11)
        return b + arr(bez((506, 106), (700, 150), (574, 246)), c[1], 10) + arr(bez((264, 546), (20, 480), (226, 262)), c[0], 10)
    put('expl.9.0', froghum(True) + t(670, 360, 'here the two|partly mix', 25, PUR) + thin(590, 364, 536, 382, PUR, 3))
    b = head('Closed: the blood stays in tubes') + tube('M400,140 C100,140 90,420 250,440', 30, RED) + tube('M550,440 C710,420 700,140 400,140', 30, BLUE) + ''.join(path(f'M250,440 C320,{y} 480,{y} 550,440', 'none', 10, PUR) for y in (380, 420, 460, 500)) + ''.join(cell(x, y, 17) for x, y in ((350, 440), (400, 440), (450, 440), (400, 480), (350, 408), (450, 408), (400, 512), (400, 378)))
    put('expl.10', b + circ(400, 140, 58, '#d98a80') + t(400, 150, 'heart', 27) + arr([(240, 175), (170, 235)], '#fff', 6) + arr([(632, 235), (560, 175)], '#fff', 6) + t(400, 290, 'artery, capillaries, vein,|and back to the heart', 25) + t(400, 560, 'The thin purple tubes are capillaries, between the body cells.', 23))
    b = head('Open: the liquid flows free') + hop(430, 300, 1.55, '#cfe8a0') + path('M250,232 C340,212 520,222 660,282', 'none', 26, INK) + path('M250,232 C340,212 520,222 660,282', 'none', 18, RED) + ''.join(dot(x, y, 5, '#fff') for x, y in ((400, 220), (470, 224), (540, 237), (610, 258))) + el(430, 320, 130, 26, '#e7b26a') + el(330, 350, 36, 20, PINK) + el(560, 350, 40, 18, PINK)
    b += carr((240, 236), (200, 280), (260, 330), '#1c8a4c', 8) + arr([(300, 384), (470, 386)], '#1c8a4c', 8) + carr((620, 360), (650, 330), (616, 276), '#1c8a4c', 8)
    put('expl.10.0', b + lead(470, 130, 480, 222) + t(470, 118, 'tube heart along the back', 25) + lead(600, 520, 470, 330) + t(600, 546, 'stomach', 25) + arr([(40, 560), (100, 560)], '#1c8a4c', 8) + t(112, 569, '= haemolymph flowing', 24, a='start'))
    def airhop(lab=True):
        b = hop(430, 300, 1.55, '#cfe8a0') + path('M226,300 C360,290 560,300 680,324', 'none', 9, '#7d8ba3')
        for k in range(8): x = 250 + k * 54; y = 352 - abs(k - 2) * 2; b += path(f'M{x},{y} L{x+6},{300 + k * 2} M{x+6},{300+k*2} L{x-12},{258 + k * 4} M{x+2},{326} L{x+24},{336}', 'none', 5, '#7d8ba3') + el(x, y, 8, 11, INK)
        b += path('M446,346 L500,270 L560,190', 'none', 5, '#7d8ba3') + path('M226,300 L150,280', 'none', 5, '#7d8ba3')
        return b
    put('expl.11', head('Air tubes inside a grasshopper') + airhop() + lead(250, 520, 304, 354) + t(250, 550, 'spiracles: holes for air', 25) + lead(470, 120, 400, 292) + t(470, 108, 'tracheae: air tubes (grey)', 25))
    b = head('Where the tube ends') + path('M20,200 L420,250 L420,300 L20,330Z', '#dceffc') + path('M340,240 L420,250 L420,300 L340,306Z', '#8cc8ea', 2) + path('M422,170 C560,110 780,150 770,300 C770,450 560,460 422,400Z', '#f2a39a') + circ(660, 300, 40, '#a06a9c') + dots(13, 50, 222, 270, 80, 4, 9) + dots(2, 360, 262, 44, 24, 5, 9) + dots(4, 445, 200, 110, 140, 9, 9) + arr([(300, 374), (480, 374)], O2, 9)
    put('expl.11.0', b + t(170, 170, 'air in the tube', 26) + lead(400, 490, 382, 280) + t(390, 520, 'a little liquid in the tip', 26) + t(620, 370, 'muscle cell', 26) + t(650, 560, '(much larger than real)', 23))
    b = head('A frog pushes the air in')
    def fr(X, o):
        b = path(f'M{X-170},420 C{X-190},250 {X-90},180 {X+40},190 C{X+120},196 {X+160},230 {X+165},262 L{X+20},270', '#8ab84f') + path(f'M{X+165},262 C{X+150},{350 if o else 300} {X+60},{390 if o else 318} {X},{390 if o else 330} L{X-60},420 L{X-170},420 L{X-60},290 L{X+20},270Z', '#dbe6a0') + circ(X + 60, 196, 26, '#dbe6a0') + dot(X + 64, 194, 11)
        b += path(f'M{X+150},264 C{X+140},{336 if o else 288} {X+60},{372 if o else 302} {X+10},{364 if o else 310} C{X-20},340 {X-20},290 {X+20},276Z', AIR) + el(X - 90, 372, 46, 30 if o else 42, AIR, -30)
        return b
    b += fr(190, 1) + fr(590, 0) + carr((400, 190), (370, 220), (318, 252), O2, 9) * 0 + arr([(380, 180), (336, 226), (286, 262), (262, 320)], O2, 8) + arr([(690, 292), (600, 306), (524, 350)], O2, 8) + arr([(660, 372), (660, 316)], INK, 7) + arr([(270, 360), (270, 410)], INK, 7)
    put('expl.12.0', b + t(190, 470, '1. Mouth floor goes down,|air comes in at the nostril.', 24) + t(590, 470, '2. Nostril shuts, mouth floor|goes up, air goes to the lungs.', 24) + t(102, 382, 'lung', 23) + t(498, 382, 'lung', 23) + t(470, 440, '') + lead(120, 130, 104, 366) * 0)
    b = head('Two breaths, and the air goes one way')
    for Y, inn in ((190, 1), (430, 0)):
        r = 1 if inn else .68
        b += path(f'M60,{Y} C140,{Y-90} 420,{Y-96} 540,{Y-30} C600,{Y-60} 640,{Y-96} 680,{Y-96} C720,{Y-96} 720,{Y-60} 760,{Y-52} L708,{Y-42} C690,{Y+10} 600,{Y+70} 440,{Y+76} C240,{Y+84} 120,{Y+50} 60,{Y}Z', '#efe3c4') + dot(690, Y - 74, 6)
        b += el(200, Y + 2, 74 * r, 52 * r, AIR) + el(470, Y + 22, 64 * r, 34 * r, AIR) + rect(300, Y - 20, 84, 56, PINK, 10) + t(342, Y + 17, 'lungs', 24)
        if inn: b += arr([(716, Y - 62), (640, Y - 28), (520, Y - 30), (340, Y - 46), (222, Y - 18)], O2, 9) + arr([(388, Y + 20), (446, Y + 20)], '#8a8d99', 9)
        else: b += arr([(222, Y + 6), (294, Y + 6)], O2, 9) + arr([(486, Y + 16), (600, Y - 14), (712, Y - 64)], '#8a8d99', 9)
    put('expl.13', b + t(30, 92, 'In: the sacs swell', 25, a='start') + t(30, 340, 'Out: the sacs shrink', 25, a='start') + t(190, 298, 'back sac', 23) + t(470, 298, 'front sac', 23) + arr([(60, 560), (110, 560)], O2, 9) + t(124, 569, 'fresh air', 24, a='start') + arr([(330, 560), (380, 560)], '#8a8d99', 9) + t(394, 569, 'air that has given up oxygen', 24, a='start'))
    b = head('An artery that feeds the heart muscle')
    for k, (q, n) in enumerate((('clear', 0), ('narrow', 1), ('blocked', 2))):
        y = 90 + k * 160; b += rect(60, y, 460, 120, '#d9766c', 6) + rect(60, y + 20, 460, 80, '#f9d3cc', 2)
        if n: b += path(f'M180,{y+20} C240,{y+62} 320,{y+62} 380,{y+20}Z', YEL) + path(f'M180,{y+100} C240,{y+66} 320,{y+66} 380,{y+100}Z', YEL)
        if n < 2: b += arr([(80, y + 58), (160, y + 58)], RED, 10 if not n else 7) + arr([(400, y + 58), (500, y + 58)], RED, 10 if not n else 4)
        else: b += el(278, y + 60, 66, 20, '#6d1410') + arr([(80, y + 58), (190, y + 58)], RED, 8) + t(450, y + 69, 'no blood', 24)
        b += t(545, y + 50, ('clear:|blood flows', 'narrow: fatty|patches (yellow)', 'blocked by a|clot (dark red)')[k], 25, a='start')
    put('expl.14', b + t(400, 590, 'The heart muscle beyond the block gets no oxygen.', 24))
    b = head('A tulsi, by day and in the dark') + rect(20, 80, 370, 400, '#fdf3c9') + rect(410, 80, 370, 400, '#3b4468') + circ(70, 130, 30, YEL)
    for X in (205, 595): b += path(f'M{X-60},400 L{X+60},400 L{X+46},470 L{X-46},470Z', '#c8703c') + thin(X, 400, X, 220, '#6b4a2a', 9) + ''.join(el(X + m * 42, y, 36, 18, '#4f9a48', m * -22) for y in (370, 320, 270) for m in (1, -1)) + el(X, 212, 18, 32, '#4f9a48')
    b += arr([(262, 240), (364, 176)], O2, 20) + arr([(40, 402), (118, 402)], O2, 7) + arr([(428, 402), (512, 402)], O2, 9) + arr([(655, 250), (750, 190)], GREY, 9) + t(290, 120, 'oxygen out|(a lot)', 24, O2) + t(82, 436, 'oxygen in|(a little)', 23, O2) + t(474, 436, 'oxygen|in', 24, '#9fd0ff') + t(690, 130, 'carbon|dioxide out', 24, '#fff')
    put('expl.16', b + t(205, 515, 'Light: making food|and breathing', 25) + t(595, 515, 'Dark: only|breathing', 25))
    b = head('How dust is carried out') + rect(20, 130, 760, 130, AIR, 4) + rect(20, 210, 760, 96, '#d8e08a', 4)
    for k in range(8): x = 22 + k * 95; b += rect(x, 360, 94, 130, '#f6c9b4', 8) + dot(x + 47, 440, 16, '#a06a9c') + ''.join(path(f'M{x+10+j*15},360 C{x+10+j*15},335 {x+18+j*15},320 {x+24+j*15},312', 'none', 4) for j in range(6))
    b += ''.join(poly([(x, y), (x + 14, y - 6), (x + 22, y + 8), (x + 8, y + 16)], '#6b5b4b') for x, y in ((80, 270), (210, 262), (330, 276), (480, 264), (620, 272), (700, 262), (300, 170), (90, 185))) + arr([(260, 236), (560, 236)], INK, 9)
    put('expl.17', b + t(140, 165, 'air and dust', 25) + t(560, 165, 'mucus moves up to the throat', 25) + t(400, 540, 'green: sticky mucus with dust in it|short hairs under it: cilia, pink: cells of the wall', 24))
    b = head('The leak, and the way back') + tube('M20,140 L780,140', 64, RED) + ''.join(rbc(x, 140, 26, 17) for x in range(90, 760, 130)) + ''.join(cell(x, y, 36) for x, y in ((110, 260), (230, 270), (350, 256), (470, 270), (590, 258), (710, 268))) + ''.join(g(path('M0,-18 C12,-2 14,4 14,10 A14,14 0 0 1 -14,10 C-14,4 -12,-2 0,-18Z', '#8cc8ea'), x, y) for x, y in ((170, 206), (290, 210), (410, 204), (530, 210), (650, 206), (170, 330), (290, 340), (410, 330), (530, 340), (650, 330)))
    b += tube('M60,430 L760,430', 50, '#a8dca0') + path('M400,406 C430,410 440,424 446,429 M400,454 C430,450 440,436 446,431', 'none', 7, '#2f6d3a') + arr([(500, 430), (700, 430)], '#2f6d3a', 8) + ''.join(arr([(x, 360), (x, 398)], '#3a7fb0', 6) for x in (170, 290, 530, 650))
    put('expl.18', b + t(400, 96, 'capillary, with red blood cells', 24) + lead(420, 505, 424, 448) + t(420, 532, 'valve', 24) + t(140, 500, 'lymph vessel', 25) + t(640, 500, 'back to a vein|near the heart', 24) + t(400, 582, 'blue drops: watery liquid that has leaked out', 24))
    b = head('Blood of four colours')
    for k, (n, f, q) in enumerate((('human', RED, 'haemoglobin|in red cells'), ('earthworm', '#b9342b', 'haemoglobin|loose in|the liquid'), ('octopus', '#5aa9e6', 'haemocyanin|(copper)'), ('icefish', '#f4fafd', 'no haemoglobin,|no haemocyanin'))):
        x = 105 + k * 197; b += g(path('M0,-90 C46,-20 62,10 62,42 A62,62 0 0 1 -62,42 C-62,10 -46,-20 0,-90Z', f), x, 210) + t(x, 360, n, 29) + t(x, 410, q, 23 if k < 3 else 21)
    put('expl.19', b)
    b = head('What keeps the air sacs open') + rect(40, 90, 720, 400, '#f6dcc8', 30) + path('M120,130 C300,90 500,90 680,130 C720,260 700,400 660,450 C500,480 300,480 140,450 C100,400 80,260 120,130Z', PINK)
    for x, y in ((290, 210), (400, 200), (510, 210), (240, 300), (345, 295), (455, 295), (560, 300), (290, 385), (400, 390), (510, 385)): b += circ(x, y, 56, YEL) + circ(x, y, 46, AIR)
    for p in (((120, 290), (56, 290)), ((680, 290), (744, 290)), ((400, 130), (400, 82)), ((200, 440), (150, 484)), ((600, 440), (650, 484))): b += arr(list(p), INK, 9)
    put('expl.21', b + t(400, 530, 'Arrows: the chest pulls outward on the lung.', 25) + t(400, 568, 'Yellow: a thin soapy liquid, surfactant.', 25))
    b = rect(0, 190, 800, 410, WATER, 0) + head('A murrel takes a gulp of air') + g(path('M-330,-60 C-250,-140 -60,-150 320,-130 L320,130 C60,140 -160,130 -250,60 C-300,30 -320,0 -290,-16 L-250,-20Z', '#7c7258') + circ(-190, -66, 22, '#f3dfa0') + dot(-192, -66, 10) + path('M-60,-104 C0,-124 90,-116 110,-70 C70,-46 -20,-40 -60,-66Z', AIR) + path('M-40,-60 C-30,-90 -14,-90 -8,-60 C0,-92 20,-96 26,-62 C36,-96 56,-94 60,-64 C70,-90 86,-86 90,-70', 'none', 9, RED) + gill(-20, 40, .7), 400, 330, 1, 14)
    put('expl.22', b + arr([(40, 110), (60, 180), (96, 226)], O2, 9) + t(90, 100, 'air', 26, O2) + lead(560, 130, 430, 240) + t(590, 118, 'folds full of blood, in air', 25) + lead(330, 540, 380, 400) + t(330, 566, 'gills, for when the water has oxygen', 25))
    return fishloop, froghum, airhop
# ---------- flashcards
def terms(airhop):
    put('term.2', rect(40, 60, 340, 400, AIR, 4) + rect(380, 60, 36, 400, '#e7b9a8', 2) + rect(416, 60, 344, 400, '#f6c6c0', 4) + dots(30, 60, 80, 250, 360, 3, 12) + dots(5, 500, 80, 230, 360, 8, 12) + ''.join(arr([(330, y), (466, y)], O2, 9) for y in (140, 260, 380)) + t(210, 505, 'many') + t(590, 505, 'few') + t(398, 550, 'thin wall'))
    b = lung(408, 180, 1.9, PINK) + lung(392, 180, 1.9, PINK, -1) + rect(384, 40, 32, 180, '#bcd7e6', 6) + ''.join(thin(384, 56 + k * 18, 416, 56 + k * 18, INK, 3) for k in range(9))
    for m in (1, -1): b += path(f'M400,216 L{400+m*90},290', 'none', 24, INK) + path(f'M400,216 L{400+m*90},290', 'none', 17, '#5d8fae') + ''.join(path(q, 'none', 10, '#5d8fae') for q in (f'M{400+m*88},288 L{400+m*150},340', f'M{400+m*88},288 L{400+m*80},400', f'M{400+m*80},400 L{400+m*50},450', f'M{400+m*80},400 L{400+m*120},450'))
    put('term.5', b + t(560, 80, 'trachea', 27, a='start') + thin(552, 72, 420, 90, INK, 3) + thin(640, 180, 480, 262, INK, 3) + thin(640, 180, 340, 250, INK, 3) + t(648, 176, 'bronchi', 27, a='start'))
    b = ''.join(tree(400, 190, 90, math.pi / 2 - m * .8, 3, 20, '#8a8d99', '#4aa3df') for m in (1, -1)) + thin(400, 70, 400, 196, '#8a8d99', 26)
    put('term.9', b + t(400, 50, 'from the nose', 25) + t(600, 130, 'grey: tubes,|where no oxygen crosses', 25) + t(400, 540, 'blue: air sacs, where oxygen crosses', 25))
    put('term.12', fhead(390, 300) + lead(560, 530, 400, 400) + t(560, 560, 'gill, with red threads') + t(210, 560, '(cover cut away)', 23))
    b = rect(40, 270, 720, 60, RED, 10) + ''.join(rect(70 + k * 50, 130, 18, 138, '#f0766c', 7) + rect(70 + k * 50, 332, 18, 138, '#f0766c', 7) for k in range(14))
    put('term.13', b + t(400, 310, 'filament', 30, '#fff') + t(400, 90, 'lamellae: the thin plates', 28) + t(400, 540, 'much larger than real', 24))
    def four(top):
        c = ('#9dbdf0', '#f7b0a9'); w = '#fff'
        b = box(220, 130, 170, 130, 'right|atrium', c[0] if top else w, 26) + box(410, 130, 170, 130, 'left|atrium', c[1] if top else w, 26) + rect(220, 280, 170, 200, c[0] if not top else w, 14) + rect(410, 280, 170, 200, '#c8463c' if not top else w, 14)
        if not top: b += rect(436, 300, 118, 154, c[1], 10)
        b += t(305, 375, 'right|ventricle', 24) + t(495, 375, 'left|ventricle', 24)
        return b + (arr([(110, 90), (212, 160)], BLUE, 12) + arr([(690, 90), (588, 160)], RED, 12) + t(110, 70, 'from the body') + t(690, 70, 'from the lungs') + t(400, 550, 'The atria take the blood in.', 27) if top else arr([(214, 430), (110, 500)], BLUE, 12) + arr([(586, 430), (700, 500)], RED, 12) + t(110, 540, 'to the lungs') + t(690, 540, 'to the body') + t(690, 300, 'thick wall') + thin(660, 312, 574, 344, INK, 3))
    put('term.16', four(True)); put('term.17', four(False))
    put('term.19', circ(400, 260, 62, '#d98a80') + t(400, 269, 'heart', 28) + box(320, 40, 160, 66, 'lungs', '#dceffc', 27) + box(300, 500, 200, 66, 'body', '#f7e2c6', 27) + carr((350, 226), (210, 140), (314, 76), BLUE, 10) + carr((486, 76), (590, 140), (452, 224), RED, 10) + carr((450, 300), (700, 430), (506, 532), RED, 15) + carr((294, 532), (100, 430), (350, 300), BLUE, 12) + t(640, 160, 'small loop') + t(690, 330, 'big loop'))
    put('term.22', g(el(0, 0, 76, 150, '#8a4b22') + path('M0,-120 L0,145') + el(0, -150, 46, 36, '#6b3715') + dot(-18, -156, 6, '#fff') + dot(18, -156, 6, '#fff') + path('M-20,-182 C-50,-240 -110,-240 -140,-220', 'none', 5) + path('M20,-182 C50,-240 110,-240 140,-220', 'none', 5) + ''.join(line([(m * 70, y), (m * 130, y + d), (m * 150, y + d * 2)]) for y, d in ((-70, -20), (0, 14), (70, 30)) for m in (1, -1)), 250, 320) + g(path('M0,-90 C46,-20 62,10 62,42 A62,62 0 0 1 -62,42 C-62,10 -46,-20 0,-90Z', '#dfe9b4'), 590, 290) + t(590, 450, 'haemolymph:|pale, not red', 27) + t(250, 550, 'cockroach', 27))
# ---------- steps
def steps(fishloop, froghum):
    put('setup.a1.0', rect(60, 70, 420, 460, '#fff', 6) + t(270, 150, 'Why can most fish|not get enough oxygen|from the air?', 27) + t(270, 320, 'My guess: ..........', 27) + t(270, 400, 'Because ..........', 27) + pencil(330, 500) + rect(520, 420, 250, 90, GREEN, 6) + fish(640, 400, .6))
    put('setup.a1.1', tumbler(260, 170, 280, 360, WATER, .8) + brush(400, 310, 1.35, 52, 48, 90) + g(ruler(0, 0, 250), 276, 440) + t(400, 575, 'ruler flat against the glass') + t(620, 120, 'hold the brush|straight down'))
    put('setup.a1.2', rect(60, 60, 680, 460, '#fff', 8) + thin(400, 60, 400, 520, INK, 4) + t(230, 110, 'in water', 30) + t(570, 110, 'in air', 30) + pencil(600, 470) + t(400, 565, 'Draw the thin plates of the gill in each box.'))
    put('setup.a2.0', ''.join(cup(x, 330, 'W', '#dceffc', None, 1.5) + cup(x + 130, 330, 'B', '#fbd9d6', None, 1.5) for x in (130,)) + el(0, 0, 0, 0, INK) + arr([(100, 150), (640, 150)], INK, 9) + t(360, 120, 'both move this way, together', 27) + t(130, 440, '16 beans') + t(260, 440, 'empty') + ''.join(dashed([(x, 250), (x + 200, 250), (x + 200, 400), (x, 400), (x, 250)], '#8a8d99', 4) for x in (340, 565)) + t(440, 335, 'next stop', 25, '#6b6f80') + t(665, 335, 'next stop', 25, '#6b6f80') + t(400, 530, 'W = water, B = blood, bean = oxygen', 26))
    W4 = ''.join(cup(190 + k * 140, 200, 'W', '#dceffc') + cup(190 + k * 140, 380, 'B', '#fbd9d6') for k in range(4))
    put('setup.a2.1', W4 + arr([(150, 100), (650, 100)], O2, 9) + t(400, 84, 'water') + arr([(650, 470), (150, 470)], '#a3221a', 9) + t(400, 510, 'blood') + t(400, 565, 'Each B faces one W.', 25))
    put('setup.a2.2', W4 + cup(60, 200, 'W', '#8cc8ea') + cup(740, 200, 'W', '#eef1f5') + cup(60, 380, 'B', '#f0a49c') + cup(740, 380, 'B', '#fff') + arr([(150, 110), (650, 110)], O2, 8) + arr([(650, 460), (150, 460)], '#a3221a', 8) + t(70, 76, 'new:|16 beans', 23) + t(725, 76, 'take|away', 23) + t(75, 510, 'count,|take away', 23) + t(725, 510, 'new:|empty', 23) + t(400, 295, 'each pair shares', 26) + ''.join(arr([(190 + k * 140, 250), (190 + k * 140, 326)], '#1c8a4c', 4) * 0 for k in range(4)) + t(400, 560, 'slide, fill, share, count', 26))
    put('setup.a2.3', rect(80, 60, 640, 470, '#fff', 8) + thin(400, 60, 400, 530, INK, 4) + thin(80, 130, 720, 130, INK, 4) + t(240, 108, 'same way', 28) + t(560, 108, 'opposite way', 28) + ''.join(t(110, 180 + k * 76, f'stop {k+1}: ......', 26, a='start') for k in range(4)) + ''.join(t(430 + (k // 5) * 150, 180 + (k % 5) * 70, f'{k+1}: .....', 25, a='start') for k in range(10)) + t(400, 575, 'beans in the blood cup'))
    vein = 'M130,300 C260,290 360,310 470,296'
    H = hand(360, 300, 1.45) + path(vein, 'none', 13, '#5f86a8')
    put('setup.a3.0', rect(0, 430, 800, 170, '#d9b98a', 0) + H + path('M250,296 C330,250 400,250 460,232', 'none', 11, '#5f86a8') + lead(300, 110, 300, 296) + t(300, 96, 'a vein', 27) + t(110, 475, 'wrist', 27) + t(620, 480, 'fingers', 27))
    put('setup.a3.1', H + finger(470, 310, 0, '1') + finger(330, 314, 0, '2') + arr([(330, 150), (170, 150)], INK, 9) + t(250, 130, 'slide to the wrist', 26) + t(620, 470, 'Finger 1 stays', 26) + t(480, 560, '') + t(110, 420, 'wrist', 26))
    put('setup.a3.2', H + path('M240,302 C330,304 400,304 470,296', 'none', 13, SKIN) + dashed([(250, 296), (350, 300), (456, 296)], '#5f86a8', 3) + finger(470, 400, 0, '1') + arr([(540, 470), (540, 390)], INK, 9) * 0 + arr([(530, 400), (530, 500)], INK, 9) + t(630, 470, 'lift finger 1', 26) + t(330, 130, 'the flat piece of vein', 26) + thin(336, 142, 346, 288, INK, 3) + t(110, 420, 'wrist', 26))
    put('setup.a3.3', hand(450, 300, 1.45, 1).replace(SKIN, '#d39a78') + finger(190, 236, 180) + finger(240, 232, 180) + thin(330, 385, 330, 385, INK, 1) + clockf(660, 130, 70, 90) + t(660, 240, '15 seconds', 26) + t(215, 60, 'two fingertips', 26) + t(470, 560, 'palm up, on the thumb side of the wrist', 25) if False else
        g(path('M-300,-70 L60,-80 C120,-130 180,-160 210,-140 C230,-124 190,-90 160,-60 L330,-52 C352,-50 352,-20 330,-20 L190,-14 L350,-4 C372,0 370,28 350,28 L190,24 L330,44 C350,50 344,76 324,74 L180,60 L280,86 C296,94 288,114 270,110 L130,92 C90,100 70,90 50,80 L-300,76Z', '#d9a684') + path('M100,-50 C70,-20 80,40 120,66', 'none', 3), 400, 340) + finger(200, 300, 180) + finger(244, 300, 180) + clockf(700, 90, 60, 90) + t(706, 180, '15 seconds', 24) + t(200, 130, 'two fingertips', 26) + t(490, 190, 'thumb', 25) + t(300, 530, 'palm up, fingers on the thumb side', 26))
    put('setup.a4.0', fishloop(False, 'Fish') + t(400, 300, 'You choose|the colours.', 26))
    put('setup.a4.1', froghum(True, False) + t(680, 380, 'You choose|the colours.', 25)); put('setup.a4.2', froghum(False, False) + t(680, 380, 'You choose|the colours.', 25))
    def st(y, f, part=1): return el(400, y + 110, 330, 60, '#e6e8ee') + el(400, y + 104, 280, 44, '#fff') + mbox(240, y + 50, 90, 50, 20) + mbox(450, y + 50, 90, 50, 20) + straw(200, y, 400, f, part)
    put('setup.a5.0', st(300, DARK, .6) + dropper(160, 312, DARK, -90, 1.1) + t(130, 250, 'dropper of|dark water', 25) + t(430, 260, 'straw, lying level', 26) + t(400, 520, 'two matchboxes on a white plate', 26))
    put('setup.a5.1', st(300, DARK) + dropper(160, 312, WATER, -90, 1.1) + t(130, 250, 'dropper of|clean water', 25) + arr([(300, 250), (520, 250)], INK, 9) + t(410, 226, 'push slowly', 26) + t(680, 320, '?', 60) + t(400, 520, 'Count the droppers until the straw is clear.', 26))
    put('setup.a5.2', straw(60, 230, 300, WATER) + arr([(20, 190), (110, 190)], O2, 9) + arr([(310, 190), (400, 190)], O2, 9) + t(75, 160, 'in') + t(360, 160, 'out') + tumbler(530, 180, 160, 220, WATER, .8) + arr([(560, 90), (580, 165)], O2, 9) + arr([(640, 165), (665, 90)], O2, 9) + t(545, 76, 'in') + t(680, 76, 'out') + t(210, 330, 'two openings', 28) + t(610, 450, 'one opening', 28) + t(400, 545, 'Which is like a lung, and which like a gill?', 27))
    put('setup.a6.0', el(400, 330, 240, 120, GREY) + el(400, 320, 190, 88, '#eceef3') + g(path('M-90,-40 C-30,-70 60,-60 100,-30 C80,20 70,50 20,60 C-40,50 -90,20 -90,-40Z', '#e07aa0') + path('M-50,-20 C0,-40 40,-20 60,10', 'none', 3), 470, 320) + t(400, 130, 'cold steel plate, 10 minutes in the fridge', 27) + t(400, 520, 'wipe it dry with a cloth', 27))
    put('setup.a6.1', face(170, 250) + rect(390, 160, 18, 220, GREY, 4) + arr([(262, 284), (370, 284)], O2, 9) + t(200, 440, 'mouth open,|plate upright', 26) + face(570, 200, False) + rect(590, 384, 190, 18, GREY, 4) + arr([(680, 212), (692, 366)], O2, 9) + t(600, 440, 'mouth closed,|plate below the nose', 26) + t(325, 130, 'one hand’s|width', 24) + t(400, 550, 'Breathe out slowly and count to three.', 26))
    put('setup.a6.2', el(400, 280, 280, 150, GREY) + el(400, 268, 225, 112, '#eceef3') + finger(430, 290, 20) + t(300, 290, '?', 90) + t(400, 530, 'Touch the patch. What is it made of?', 28))
    def marked(x, y, f, lev, s=1, lab=True):
        b = tumbler(0, 0, 180, 360, f, lev) + ''.join(thin(0, 360 - c * 36, 180, 360 - c * 36, INK if f != DARK or c * 36 > lev * 360 - 2 else '#fff', 4) + (t(196, 368 - c * 36, f'{c} cm', 25, a='start') if lab else '') for c in (4, 6, 8)); return g(b, x, y, s)
    put('setup.e1.0', marked(360, 120, '#fff', 0) + rect(240, 120, 60, 360, '#f4dc94', 3) + ''.join(thin(300, 480 - k * 36, 276, 480 - k * 36, INK, 3) + t(256, 488 - k * 36, str(k), 23) for k in range(1, 10)) + t(270, 90, 'ruler (cm)', 25) + t(450, 540, 'Measure from the bottom.', 27))
    b = ''
    for k, q in enumerate(('1. Pour out|to the 4 line', '2. Fill up with|clean water to 8', '3. Stir|five times')):
        x = 50 + k * 260; b += g(tumbler(0, 0, 170, 300, '#8a5a36' if k else DARK, (.4, .8, .8)[k] / 1) + ''.join(thin(0, 300 - c * 30, 170, 300 - c * 30, INK, 3) for c in (4, 6, 8)), x, 130) + t(x + 85, 480, q, 25)
    b += arr([(135, 200), (135, 300)], INK, 10) * 1 + arr([(395, 80), (395, 180)], O2, 10) + thin(700, 90, 660, 400, GREY, 9) + el(658, 400, 14, 22, GREY)
    put('setup.e1.1', b + t(400, 60, 'One breath', 32) + t(400, 575, 'The lines are at 4, 6 and 8 centimetres.', 24))
    put('setup.e1.2', path('M60,360 L90,540 L290,540 L320,360Z', '#d9622b') + el(190, 360, 130, 24, '#8a4a20') + g(tumbler(-60, -100, 120, 200, DARK, .55), 250, 190, 1, -75) + path('M140,206 C128,240 130,300 134,352', 'none', 13, DARK) + t(190, 80, 'pour out to the 4 line', 26) + rect(420, 130, 360, 330, '#fff', 3) + tumbler(460, 200, 120, 200, '#8a5a36', .8) + tumbler(620, 200, 120, 200, WATER, .8) + t(600, 170, 'white paper', 24) + t(520, 440, 'yours', 25) + t(680, 440, 'clean', 25) + t(600, 520, 'Do they look the same?', 27))
    put('setup.e1.3', marked(300, 120, DARK, .8) + arr([(260, 194), (260, 262)], INK, 10) + t(150, 220, 'pour out|only this much', 25) + t(400, 545, 'from 8 down to 6, which is one quarter', 27))
    put('setup.e1.4', rect(100, 70, 600, 440, '#fff', 8) + ''.join(thin(100, y, 700, y, INK, 4) for y in (160, 277, 394)) + thin(400, 70, 400, 510, INK, 4) + t(250, 125, 'size of one breath', 27) + t(550, 125, 'breaths I counted', 27) + t(250, 230, 'one half', 28) + t(250, 347, 'one quarter', 28) + t(250, 464, 'one eighth', 28) + t(550, 230, '.........', 28) + t(550, 347, '.........', 28) + t(550, 464, 'I predict ......', 27) + t(400, 565, 'Write your own numbers.'))
    put('setup.e1.5', tumbler(110, 180, 180, 300, '#8a5a36', .8) + lung(594, 210, 1.3, AIR) + lung(582, 210, 1.3, AIR, -1) + thin(588, 120, 588, 240, '#5d8fae', 20) + arr([(160, 90), (160, 170)], O2, 9) + arr([(240, 170), (240, 90)], O2, 9) + arr([(550, 90), (550, 160)], O2, 9) + arr([(626, 160), (626, 90)], O2, 9) + t(400, 60, 'one opening, in and out', 28) + t(200, 530, 'tumbler', 28) + t(588, 530, 'lungs', 28) + t(400, 575, 'What is the same? What is different?', 26))
    put('setup.e2.0', rect(0, 380, 800, 220, '#d8cdb8', 0) + thin(130, 400, 130, 580, '#fff', 12) + squeeze(130, 250, 0, 1) + t(130, 90, 'start line', 27) + ''.join(thin(x - 26, 460, x + 26, 510, '#fff', 9) + thin(x + 26, 460, x - 26, 510, '#fff', 9) for x in (420, 640)) + t(420, 300, 'guess 1:|no plug?', 27) + t(640, 300, 'guess 2:|with plug?', 27) + t(480, 560, 'Put your two crosses where you think.', 25))
    kd = kid(150, 330, 1.25, arms=thin(10, -20, 76, 10, SKIN, 17))
    put('setup.e2.1', rect(0, 510, 800, 90, '#d8cdb8', 0) + thin(196, 514, 196, 596, '#fff', 11) + kd + squeeze(286, 340, 90, .7) + thin(200, 352, 262, 352, SKIN, 17) + arr([(376, 340), (470, 340)], O2, 9) + t(560, 350, '?', 60) + rect(220, 556, 540, 22, '#f4dc94', 2) + t(540, 545, 'tape from the line', 25) + t(520, 200, 'bottle level, at your waist,|squeezed with both hands', 27))
    put('setup.e2.2', squeeze(330, 330, 0, 2.1, plug=True, cap=False) + g(path('M-20,0 L-20,-18 L-5,-24 L-4,-46 L4,-46 L5,-24 L20,-18 L20,0Z', '#d9622b'), 330, 130, 2.1) + arr([(440, 90), (440, 160)], INK, 8) + t(540, 120, 'cap goes|back on', 26) + lead(520, 240, 352, 236) + t(530, 236, 'cotton wool, packed|firmly, two finger-|widths deep', 26, a='start'))
    put('setup.e2.3', g(squeeze(0, 0, 180, 1.1, plug=True), 190, 190) + ''.join(dot(190, y, 7, '#3a9ad0') for y in (336, 356, 376)) + path('M130,390 L250,390 L236,520 L144,520Z', GREY) + t(190, 560, '1. Catch the water', 26) + squeeze(590, 400, 0, 1.15, cap=False) + g(path('M-60,-65 L60,-65 L46,65 L-46,65Z', GREY), 490, 190, 1, 110) + path('M556,218 C586,230 590,270 590,316', 'none', 13, '#8cc8ea') + cotton(740, 490) + t(590, 560, '2. Pour it back, no plug', 26) + arr([(300, 300), (390, 300)], INK, 9))
    put('setup.e2.4', rect(50, 70, 330, 440, '#fff', 12) + rect(420, 70, 330, 440, '#fff', 12) + t(215, 120, 'fish', 32) + t(585, 120, 'human', 32) + fish(215, 210, .6) + t(215, 320, 'one ventricle:|one push', 26) + heart4(585, 215, .42, labels=False) + t(585, 340, 'two ventricles:|two pushes', 26) + t(215, 440, 'like my test ......', 26) + t(585, 440, 'like my test ......', 26) + t(400, 565, 'Which of your results goes with which heart?', 26))
    cols = ('animal', 'what|moves', 'breaths in|1 minute', 'air or|water', 'how they|get oxygen')
    put('setup.p1.0', rect(30, 70, 740, 450, '#fff', 8) + ''.join(thin(30 + k * 148, 70, 30 + k * 148, 520, INK, 3) for k in range(1, 5)) + ''.join(thin(30, y, 770, y, INK, 3) for y in (160, 232, 304, 376, 448)) + ''.join(t(104 + k * 148, 110 + (15 if '|' not in q else 0), q, 23) for k, q in enumerate(cols)) + t(400, 565, 'one row for each animal'))
    put('setup.p1.1', rect(380, 130, 390, 300, '#dff1fa', 6) + rect(380, 180, 390, 250, WATER, 2) + fish(580, 310, .8) + kid(130, 380, 1, '#f2a33c', arms=thin(20, -20, 80, -30, SKIN, 16)) + clockf(240, 340, 40, 60) + lead(430, 480, 450, 314) + t(420, 510, 'mouth', 26) + lead(600, 480, 520, 330) + t(620, 510, 'gill cover', 26) + t(400, 570, 'Watch from a little distance, for one minute.'))
    put('setup.p1.2', rect(60, 40, 680, 500, '#fff', 4) + ''.join(box(90 + k * 158, 60, 146, 160, '', '#eef5fb') + t(163 + k * 158, 92, q, 25) for k, q in enumerate(('lungs', 'gills', 'air tubes', 'skin'))) + path('M150,260 L150,490 L710,490') + t(430, 526, 'your animals', 25) + t(300, 290, 'breaths in one minute', 25) + t(430, 400, 'your bar chart', 27, '#8a8d99') + t(400, 582, 'your poster', 25))
    put('setup.c1.0', rect(110, 130, 300, 190, '#f7ecd2', 4) + rect(136, 156, 248, 138, '#e3cfa4', 2) + t(260, 364, 'matchbox tray') + ''.join(rect(470, 130 + k * 42, 270, 28, '#f2efe6', 2) for k in range(4)) + t(605, 334, 'paper strips') + ''.join(thin(120, 430 + k * 20, 270, 424 + k * 20, '#c98a4b', 7) for k in range(4)) + t(195, 545, 'toothpicks') + rect(370, 420, 60, 12, TAN, 3) + rect(376, 432, 48, 62, '#d94f86', 2) + rect(370, 494, 60, 12, TAN, 3) + t(400, 545, 'thread') + scissors(620, 460) + t(620, 545, 'scissors') + t(400, 80, 'What will keep the wet strips apart?', 28))
    put('setup.c1.1', path('M150,390 C180,560 620,560 650,390Z', WATER) + el(400, 390, 250, 40, '#dff1fa') + rect(280, 130, 240, 90, '#f7ecd2', 3) + ''.join(thin(310 + k * 36, 100, 310 + k * 36, 210, '#b9b4a4', 7) for k in range(6)) + arr([(400, 240), (400, 340)], INK, 10) + t(590, 290, 'in and out,|2 seconds', 27) + t(400, 80, 'your design in the tray', 27))
    put('setup.c1.2', g(ruler(0, 0, 640), 80, 330, 1) + ''.join(rect(x, 280, w, 34, '#e6e0cf', 2) for x, w in ((80, 150), (234, 130), (368, 170))) + t(300, 250, 'strips that did not stick, end to end', 27) + t(400, 450, 'Their length in centimetres is your score.', 27))
    fs = lambda P: ''.join(fish(x, y, .26, '#8fa3b3', m) for x, y, m in P)
    put('setup.c2.0', path('M110,230 L150,480 L490,480 L530,230Z', '#7db6d9') + path('M120,290 L150,478 L490,478 L520,290Z', WATER) + fs(((230, 350, 1), (390, 340, -1), (260, 430, -1), (410, 430, 1))) + clockf(660, 260, 76, 60) + t(660, 380, 'two hours', 28) + t(320, 190, '2 litres of water, 4 fish', 28) + t(400, 560, 'How will they get enough oxygen?', 28))
    put('setup.c2.1', squeeze(130, 300, 0, 1.5, cap=False) + arr([(130, 289), (194, 289)], RED, 5) + arr([(130, 289), (66, 289)], RED, 5) + path('M270,230 L390,230 C386,260 470,300 456,380 C440,460 220,460 204,380 C190,300 274,260 270,230Z', '#e3ab82') + path('M214,330 L446,330 C470,380 450,450 330,450 C210,450 190,380 214,330Z', WATER, 2) + arr([(330, 330), (444, 330)], RED, 5) + arr([(330, 330), (216, 330)], RED, 5) + path('M490,380 L530,465 L740,465 L780,380Z', '#cfe3ee') + path('M502,404 L530,463 L740,463 L768,404Z', WATER, 2) + arr([(635, 404), (764, 404)], RED, 5) + arr([(635, 404), (506, 404)], RED, 5) + t(130, 520, 'bottle') + t(330, 520, 'pot') + t(635, 520, 'basin') + t(400, 100, '1 litre in each. Measure along the red arrow.', 27) + t(400, 575, '(not to scale)', 23))
    put('setup.c2.2', rect(60, 40, 680, 510, '#fff', 4) + ''.join(box(x, y, 310, 130, q, '#eef5fb', 25) for x, y, q in ((80, 60, 'How does|oxygen get in?'), (410, 60, 'How does the|water stay cool?'), (80, 400, 'What stops it|from spilling?'), (410, 400, 'What could|still go wrong?'))) + t(400, 300, 'Draw your plan here.', 28, '#8a8d99') + pencil(620, 340))
    def cd(x, y, h, c, w=150, hh=100): return rect(x, y, w, hh, '#fff', 8) + rect(x, y, w, 36, c, 8) + t(x + w / 2, y + 26, h, 21 if w < 150 else 23)
    G3 = (('ANIMAL', '#b9dd9a'), ('BREATHING', '#a9d6ef'), ('BLOOD', '#f4b0ae'))
    put('setup.g1.0', ''.join(''.join(cd(50 + k * 245 + j * 8, 150 + j * 10, h, c, 190, 130) for j in range(5)) + t(160 + k * 245, 380, '8 cards', 28) for k, (h, c) in enumerate(G3)) + t(400, 90, 'Three kinds of cards', 30) + t(400, 480, 'One body = one animal, with its own|breathing card and blood card', 27))
    put('setup.g1.1', ''.join(rect(70 + j * 5, 110 + j * 5, 130, 170, '#4a5d8f', 8) for j in range(4)) + t(145, 330, 'pile') + rect(600, 115, 130, 170, '#fff', 8) + rect(600, 115, 130, 36, '#f4b0ae', 8) + t(665, 330, 'throw-away heap', 23) + ''.join(cd(290, 110 + k * 64, h, c, 190, 56) for k, (h, c) in enumerate(G3)) + t(385, 335, 'a body') + ''.join(rect(230 + k * 84, 410, 78, 110, '#fff', 6) for k in range(4)) + arr([(150, 350), (150, 460), (222, 460)], INK, 8) + arr([(385, 404), (385, 350)], INK, 8) + arr([(574, 460), (665, 460), (665, 350)], INK, 8) + t(100, 440, '1 take', 25) + t(470, 390, '2 lay down', 25) + t(715, 440, '3 throw', 25) + t(400, 562, 'your hand', 26))
    put('setup.g1.2', t(400, 70, 'Sort them twice', 30) + ''.join(box(x, y, 320, 180, '', '#fff') + t(x + 160, y + 45, q, 28) for x, y, q in ((60, 110, 'open blood'), (420, 110, 'closed blood'), (60, 350, 'breathes air'), (420, 350, 'breathes water'))) + t(400, 325, 'then', 26) + t(400, 575, '8 bodies each time', 25))
    put('setup.g2.0', ''.join(rect(90 + j * 7, 130 - j * 6, 300, 270, '#fff', 10) for j in range(4)) + ''.join(t(262, 180 + k * 76, f'Clue {k+1}: ........', 27) for k in range(3)) + rect(460, 110, 290, 290, '#fff', 4) + t(605, 160, 'score', 29) + t(605, 220, 'clue 1: 3 points|clue 2: 2 points|clue 3: 1 point', 27) + t(240, 460, '12 cards, clues up') + t(605, 460, 'a sheet for points'))
    put('setup.g2.1', kid(190, 340, 1.5, '#e07aa0', arms=thin(20, -20, 92, 0, SKIN, 16)) + rect(292, 290, 18, 120, '#fff', 4) + kid(620, 350, 1.4, '#5aa9e6', arms=thin(-20, -20, -50, -46, SKIN, 16)) + rect(330, 60, 210, 90, '#fff', 20) + t(435, 98, 'Who could|it be?', 25) + t(190, 130, 'reader', 27) + t(620, 130, 'guesser', 27) + lead(420, 420, 312, 370) + t(430, 450, 'card, hidden|from the guesser', 24))
    put('setup.g2.2', rect(80, 100, 320, 380, '#fff', 4) + t(240, 160, 'total points', 29) + t(240, 250, 'player 1: .....', 28) + t(240, 340, 'player 2: .....', 28) + rect(500, 130, 220, 300, '#fff', 12) + t(610, 320, '?', 110) + t(610, 480, 'the one that|surprised you', 26) + pencil(330, 460))
# ---------- worksheets
def sheets():
    put('ws.ws-core.17', fish(400, 290, 2.1, '#fff', 1, True) + t(400, 560, 'Draw the heart, the gills, the body and one loop.', 27), '#fff')
    b = heart4(400, 310, 1.4, False, False)
    for n, x, y, a1, a2 in ((1, 60, 180, 290, 220), (2, 60, 420, 290, 380), (3, 740, 180, 510, 220), (4, 740, 420, 480, 370)): d = 1 if x < 400 else -1; b += thin(x - 30, y + 14, x + 90 * d * (1 if d > 0 else 1), y + 14, INK, 3) + thin(x + 90 * d, y + 14, a1, a2, INK, 3) + dot(a1, a2, 6) + t(x, y, str(n), 32)
    put('ws.ws-stretch.15', b + t(400, 50, 'The person is facing you.', 26), '#fff')
    put('ws.ws-challenge.13', rect(40, 90, 36, 170, '#b9dd9a', 2) + rect(40, 320, 36, 170, '#b9dd9a', 2) + el(58, 290, 22, 32, '#fff') + path('M560,180 C680,150 770,220 760,310 C750,420 620,440 550,390 C510,330 510,230 560,180Z', '#fde3df') + circ(660, 300, 34, '#e2c6e0') + t(650, 470, 'muscle cell', 27) + lead(190, 200, 72, 282) + t(240, 190, 'spiracle', 27) + t(70, 540, 'body wall', 27, a='start') + t(400, 50, 'Draw the air tubes in between.', 27), '#fff')
things(); fl, fh, ah = cards(); terms(ah); steps(fl, fh); sheets()

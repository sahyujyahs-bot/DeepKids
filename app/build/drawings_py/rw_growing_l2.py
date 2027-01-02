"""Pictures for sci.body.growing.L2 (Growing up). python3 app/build/drawings_py/rw_growing_l2.py <out dir>   writes <key>.svg files."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el, g, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big, TEAL
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SK, SK2, HAIR, FLOOR, RED, BLUE, ORG, PUR = '#b9794c', '#d9a277', '#2a2230', '#e3cfa6', '#d6392c', '#3f7fd0', '#f39a3a', '#6b5a8e'
DISC, BONE, PAPER, WOOD = '#5f9fe0', '#fffaf0', '#fffdf5', '#c99a5b'
def put(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))
def uni(segs, col, o=4):  # round strokes joined into one shape with one outline
    st = lambda d, w, c: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return ''.join(st(d, w + 2 * o, INK) for d, w in segs) + ''.join(st(d, w, col) for d, w in segs)
def L(*p): return 'M' + ' L'.join(f'{x},{y}' for x, y in p)
def person(x, y, s=1, sk=SK, top='#3fae9f', low='#4b57a5', la=None, ra=None, hair='short', hc=HAIR, skirt=False, face='smile', legs=None, old=False, sit=False):
    la = la or [(-46, -272), (-70, -210), (-74, -150)]; ra = ra or [(46, -272), (70, -210), (74, -150)]
    b = ''
    if hair == 'long': b += path('M-46,-340 Q-60,-250 -40,-250 L40,-250 Q60,-250 46,-340Z', hc)
    if sit: b += uni([('M-22,-170 L-95,-60 L30,-34', 32), ('M22,-170 L95,-60 L-30,-22', 32)], low)
    else:
        lg = legs or [[(-22, -160), (-24, -95), (-25, -22)], [(22, -160), (24, -95), (25, -22)]]
        for p in lg: b += uni([(L(*p), 30)], sk) + uni([(L(p[-1], (p[-1][0] + (-14 if p[0][0] < 0 else 14), p[-1][1] + 8)), 22)], sk)
        b += path('M-40,-175 L40,-175 L66,-85 L-66,-85Z', low) if skirt else uni([(L(p[0], ((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2)), 38) for p in lg], low)
    b += uni([('M0,-300 L0,-270', 24)], sk)
    b += path('M-46,-290 Q0,-276 46,-290 L46,-160 Q0,-150 -46,-160Z', top)
    for p in (la, ra):
        m = ((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2)
        b += uni([(L(*p), 24), (L(p[-1], p[-1]), 32)], sk) + uni([(L(p[0], m), 30)], top)
    b += circ(0, -342, 42, sk) + circ(-42, -338, 8, sk) + circ(42, -338, 8, sk)
    b += path('M-43,-348 Q-44,-392 0,-392 Q44,-392 43,-348 Q20,-368 0,-366 Q-24,-364 -43,-348Z', hc)
    if hair == 'puff': b += circ(38, -372, 18, hc)
    if hair == 'bun': b += circ(0, -398, 17, hc)
    b += dot(-15, -340, 5) + dot(15, -340, 5) + path('M0,-334 L-3,-324 L4,-324', 'none', 2.5)
    b += path('M-14,-314 Q0,-302 14,-314', 'none', 3.5) if face == 'smile' else el(0, -312, 11, 9, '#8f2f2f')
    if old: b += path('M-30,-326 Q-26,-320 -28,-314 M30,-326 Q26,-320 28,-314', 'none', 2)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def B(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def floor(y, c=FLOOR): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{c}"/>' + thin(0, y, 800, y, INK, 3)
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 6, RED)
def arr(x1, y1, x2, y2, c=RED, w=6):
    import math
    a = math.atan2(y2 - y1, x2 - x1); h = 20
    p = [(x2, y2)] + [(x2 - h * math.cos(a + s * .5), y2 - h * math.sin(a + s * .5)) for s in (-1, 1)]
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - 12 * math.cos(a):.1f}" y2="{y2 - 12 * math.sin(a):.1f}" stroke="{c}" stroke-width="{w}"/><polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{c}"/>'
def q(x, y, s=70): return big(x, y, '?', s, RED)
def turn(b, x, y, r): return f'<g transform="translate({x} {y}) rotate({r})">{b}</g>'
def girl(x, y, s=1, **k): return person(x, y, s, **{**dict(top=ORG, low=PUR, hair='puff'), **k})
def grown(x, y, s=1, **k): return person(x, y, s, **{**dict(top=BLUE, low='#4b3a6e', sk='#8a5433'), **k})
def tag(x, y, s, size=25): w = len(s) * size * .56 + 22; return rect(x - w / 2, y - size - 3, w, size + 16, '#fff', 8) + B(x, y, s, size)
def spine(x, base, t, n=4, bw=110, bh=44, lab=False):
    "n bones upwards from base with discs t thick between them"
    b = ''; y = base
    for i in range(n):
        b += rect(x + bw / 2 - 4, y - bh + 10, 46, bh - 20, BONE, 9) + rect(x - bw / 2, y - bh, bw, bh, BONE, 10); y -= bh
        if i < n - 1: b += rect(x - bw / 2 + 5, y - t, bw - 10, t, DISC, min(t / 2, 12)); y -= t
    return b, y
def book(x, y, r=0, w=110): return turn(rect(-w / 2, -24, w, 24, '#3fae9f', 4) + thin(-w / 2 + 8, -12, w / 2 - 8, -12, '#fff', 3), x, y, r)
def ruler(x, y, l=300, h=46, n=30): return rect(x, y, l, h, '#f2d28a', 4) + ''.join(thin(x + i * l / n, y, x + i * l / n, y + (18 if i % 5 == 0 else 10), INK, 2) for i in range(1, n))
def foot(x, y, s=1, f=PAPER):
    "a paper foot, heel at y"
    return g(path('M0,0 C-30,0 -34,-40 -30,-80 C-26,-120 -42,-140 -36,-176 C-30,-196 30,-196 38,-164 C44,-120 28,-90 30,-50 C30,-20 24,0 0,0Z', f) + ''.join(el(a, b, r, r * 1.2, f) for a, b, r in ((-26, -198, 14), (-4, -204, 10), (13, -199, 9), (27, -188, 8), (38, -174, 7))), x, y, s)
def teddy(x, y, s=1): return g(el(0, 0, 90, 46, '#a5713f') + el(0, 4, 56, 28, '#d3a06a') + el(-80, 30, 30, 14, '#a5713f', 20) + el(100, -18, 40, 18, '#a5713f', -8) + el(100, 24, 40, 18, '#a5713f', 8) + circ(-150, -44, 17, '#a5713f') + circ(-172, 38, 17, '#a5713f') + circ(-130, 0, 48, '#a5713f') + el(-146, 2, 20, 16, '#d3a06a') + dot(-132, -20, 5) + dot(-132, 20, 5) + dot(-150, 2, 5) + el(-40, -44, 30, 14, '#a5713f', -30), x, y, s)
def baby(x, y, s=1): return g(path('M0,-46 Q110,-60 190,-30 Q206,0 190,18 Q110,24 0,14Z', '#f4b6c8') + circ(-26, -28, 44, SK) + path('M-62,-50 Q-44,-82 -6,-68 Q-30,-62 -62,-50Z', HAIR, 3) + dot(-36, -30, 4.5) + dot(-16, -30, 4.5) + path('M-36,-12 Q-26,-4 -16,-12', 'none', 3), x, y, s)
def box(x, y, s='', w=44): return rect(x, y, w, w, PAPER, 5) + B(x + w / 2, y + 32, s, 25)
def packet(x, y, s=1): return g(rect(-36, -96, 72, 96, '#fff', 6) + rect(-36, -62, 72, 34, ORG, 2) + B(0, -36, '1 kg', 25), x, y, s)
def scene(y=520): return floor(y)

# ---- the six stages
def stages(y=440):
    b = baby(70, y - 2, .5) + person(205, y, .40, SK, '#f6c744', '#3f7fd0') + girl(300, y, .58) + person(425, y, .78, SK, '#e57aa6', '#4b57a5', hair='long', skirt=True) + person(565, y, .82, SK, '#d6392c', '#8a2a3a', hair='bun', skirt=True)
    return b + person(705, y, .79, SK, '#8f6cc4', '#6b4fa0', hair='bun', hc='#b9b9c4', skirt=True, old=True) + uni([(f'M758,{y - 118} L766,{y - 4}', 7)], '#8a5a2b')
ROW = [(92, 'baby', ''), (205, 'toddler', ''), (308, 'child', ''), (425, 'teenager', ''), (565, 'adult', ''), (705, 'older adult', '')]
put('expl.0', floor(440), stages(), B(400, 74, 'The six stages of a human life', 32), *[B(x, 492, n, 25) for x, n, _ in ROW], arr(60, 540, 740, 540, TEAL, 5), B(400, 578, 'time', 25, TEAL))
put('term.4', floor(440), stages(), B(400, 74, 'Six life stages', 34), *[B(x, 492, n, 25) for x, n, _ in ROW])
def tooth(x, y, w, h, up, f='#fff'):  # crown top at y, root below
    return path(f'M{x - w / 2},{y + h * .1} Q{x - w / 2},{y} {x - w / 4},{y} Q{x},{y + h * .08} {x + w / 4},{y} Q{x + w / 2},{y} {x + w / 2},{y + h * .1} L{x + w * .36},{y + h * .5} L{x + w * .22},{y + h} L{x},{y + h * .62} L{x - w * .22},{y + h} L{x - w * .36},{y + h * .5}Z', f)
put('expl.0.0', path('M60,250 Q400,222 740,250 L740,470 Q400,520 60,470Z', '#f2dcb8') + path('M60,250 Q400,222 740,250 L740,292 Q400,264 60,292Z', '#e98f8f'), *[tooth(x, 180, 62, 126, 1) for x in (170, 285, 400, 515, 630)], *[tooth(x, 348, 92, 112, 1, '#dff0fb') for x in (170, 285, 400, 515, 630)],
    B(400, 60, 'milk teeth: small, and they fall out', 29), lead(400, 72, 400, 196), B(400, 566, 'bigger teeth, waiting inside the jawbone', 29), lead(400, 534, 400, 420), B(108, 276, 'gum', 24), B(106, 330, 'bone', 24))
# ---- food becomes you
plate = circ(150, 250, 112, '#e6eaf0') + circ(150, 250, 90, '#f7f9fb') + el(122, 226, 44, 32, '#fff') + el(184, 222, 34, 26, '#f6c744') + el(188, 282, 32, 22, '#5fae4a') + el(124, 290, 34, 24, '#fff') + circ(124, 290, 12, '#f2a93b')
bits = ''.join(f(x, y) for f, x, y in [(lambda x, y: dot(x, y, 9, '#f2a93b'), 345, 214), (lambda x, y: dot(x, y, 9, '#5fae4a'), 385, 248), (lambda x, y: dot(x, y, 9, '#3f7fd0'), 428, 220), (lambda x, y: dot(x, y, 9, '#f2a93b'), 462, 262), (lambda x, y: dot(x, y, 9, '#8f6cc4'), 352, 276), (lambda x, y: dot(x, y, 9, '#3f7fd0'), 410, 286)])
put('expl.1', plate, B(150, 410, 'food', 30), rect(312, 176, 178, 146, '#f6c3bd', 70), bits, B(401, 372, 'tiny bits', 30), B(401, 406, 'in your blood', 30), arr(268, 250, 306, 250), arr(496, 250, 540, 250),
    uni([('M575,140 L700,140', 20), ('M572,132 L572,148', 24), ('M703,132 L703,148', 24)], BONE), B(638, 196, 'new bone', 28), path('M560,250 Q638,200 716,250 Q638,300 560,250Z', '#d9655a'), B(638, 330, 'new muscle', 28), rect(566, 362, 144, 44, SK, 12), B(638, 444, 'new skin', 28),
    B(400, 540, 'The bits are really far too small to see.', 26), B(400, 66, 'From your plate to more of you', 32))
def handc(x, y, s, f=SK):
    b = uni([('M-44,-60 L-54,-150', 30), ('M-15,-70 L-18,-178', 30), ('M16,-70 L18,-172', 30), ('M44,-60 L56,-142', 30), ('M-44,-10 L-92,-66', 30), ('M-30,-40 L30,-40 L30,10 L-30,10 L-30,-40', 62), ('M0,0 L0,62', 62)], f)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
import random
def cells(x, y, s, r):
    import math
    st = [(-44, -60, -54, -150, 15), (-15, -70, -18, -178, 15), (16, -70, 18, -172, 15), (44, -60, 56, -142, 15), (-44, -10, -92, -66, 15), (-50, -66, 50, -66, 12), (0, -20, 0, 80, 29)]
    def d(px, py, a, b, c, e):
        t = max(0, min(1, ((px - a) * (c - a) + (py - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2))); return math.hypot(px - a - t * (c - a), py - b - t * (e - b))
    o = ''; gx = r * 2.15
    for j in range(-40, 40):
        for i in range(-40, 40):
            px, py = (i + (j % 2) * .5) * gx, j * gx * .87; u, v = px / s, py / s
            if any(d(u, v, a, b, c, e) < w + 3 - r / s for a, b, c, e, w in st) or (abs(u) < 60 - r / s and -68 < v < 40): o += f'<circle cx="{x + px:.1f}" cy="{y + py:.1f}" r="{r}" fill="#f0b98e" stroke="#6b3f22" stroke-width="2"/>' + dot(round(x + px, 1), round(y + py, 1), 2.4, '#6b3f22')
    return o
put('expl.1.0', B(400, 62, 'A bigger hand has more cells', 32), handc(190, 390, .8), cells(190, 390, .8, 9), handc(550, 370, 1.35), cells(550, 370, 1.35, 9), B(190, 560, "a baby's hand", 28), B(550, 560, "a child's hand", 28), B(165, 130, 'one cell', 27), lead(175, 142, 172, 258))
# ---- too slow to see
def mark(y, t, s, c): return f'<line x1="150" y1="{y}" x2="262" y2="{y}" stroke="{c}" stroke-width="6"/>' + B(290, y + 9, t, 28, INK, 'start') + B(290, y + 43, s, 25, INK, 'start')
put('expl.2', rect(140, -20, 130, 640, WOOD, 2), '<rect x="0" y="0" width="138" height="600" fill="#cfe3ee"/>', mark(200, 'this year', '120 cm from the floor', RED), mark(440, 'last year', '114 cm from the floor', BLUE), arr(205, 320, 205, 210), arr(205, 320, 205, 430), B(290, 316, '6 cm taller', 36, RED, 'start'), B(290, 352, 'in one whole year', 27, INK, 'start'), B(540, 70, 'Two lines on a door frame', 30))
cw = 64
put('expl.2.0', B(400, 56, 'One centimetre on a ruler, drawn very big', 30), rect(60, 90, 680, 190, '#f2d28a', 6), *[thin(80 + i * cw, 90, 80 + i * cw, 90 + (110 if i in (0, 10) else 80 if i == 5 else 56), INK, 4) for i in range(11)], f'<rect x="82" y="92" width="{cw - 4}" height="52" fill="{RED}" opacity=".55"/>', B(80, 244, '0', 36), B(720, 244, '1', 36),
    lead(130, 330, 112, 150), B(70, 362, '1 tiny gap = 1 millimetre', 29, RED, 'start'), B(70, 396, 'about as much as you grow in 1 week', 27, INK, 'start'), rect(60, 432, 680, 130, '#e9f2ec', 12), B(400, 478, 'In a year there are 52 weeks, so you grow', 27), B(400, 520, '50 to 60 millimetres, which is 5 or 6 centimetres', 27))
# ---- by age
H = [(0, 50), (2, 86), (4, 103), (6, 115), (8, 127), (10, 139), (12, 151), (14, 160), (16, 163), (18, 163)]
put('expl.3', B(400, 48, 'How tall a girl is at each age', 31), thin(50, 500, 760, 500, INK, 4), *[rect(62 + i * 70, 500 - h * 2.45, 48, h * 2.45, ORG if a in (0, 12, 14) or a == 2 else TEAL, 4) + B(86 + i * 70, 490 - h * 2.45, str(h), 25) + B(86 + i * 70, 530, str(a), 26) for i, (a, h) in enumerate(H)], B(400, 568, 'age in years (number on top: height in centimetres)', 25))
G = [('a baby', '1st year', 25, ORG), ('a child', 'of 7', 6, TEAL), ('a teenager', 'growth spurt', 8, ORG), ('an adult', 'of 40', 0, TEAL)]
put('expl.3.0', B(400, 54, 'Taller by how much in one year?', 32), thin(50, 470, 750, 470, INK, 4), *[(rect(95 + i * 175, 470 - c * 14, 90, c * 14, f, 4) if c else '') + B(140 + i * 175, 456 - c * 14, f'{c} cm', 32) + B(140 + i * 175, 512, n, 28) + B(140 + i * 175, 546, m, 25) for i, (n, m, c, f) in enumerate(G)])
# ---- growing layers
def legbone(x, top, bot, w, lay):
    b = uni([(f'M{x},{top + 40} L{x},{bot - 40}', w), (f'M{x - w * .5},{top + 24} L{x + w * .5},{top + 24}', w * 1.1), (f'M{x - w * .5},{bot - 24} L{x + w * .5},{bot - 24}', w * 1.1)], BONE)
    if lay: b += ''.join(path(f'M{x - w * .76},{y} Q{x},{y + 8} {x + w * .76},{y} L{x + w * .76},{y + 16} Q{x},{y + 24} {x - w * .76},{y + 16}Z', DISC) for y in (top + 52, bot - 72))
    return b
put('expl.4', B(400, 50, 'A long bone from the leg', 32), legbone(210, 170, 480, 54, True), legbone(590, 90, 480, 62, False), B(210, 540, "a child's bone", 30), B(590, 540, "an adult's bone", 30), B(400, 268, 'growing', 27), B(400, 298, 'layers', 27), lead(340, 268, 256, 232), lead(340, 292, 256, 416), B(400, 396, 'hard bone', 27), lead(482, 388, 566, 360), lead(320, 388, 222, 340))
# ---- measuring
wall = '<rect x="0" y="0" width="800" height="600" fill="#f3ead6"/>'
put('expl.5', wall, floor(520), rect(310, 60, 140, 300, PAPER, 3), girl(380, 520, .95), book(380, 146, 0, 130), f'<line x1="314" y1="150" x2="446" y2="150" stroke="{BLUE}" stroke-width="5"/>', lead(520, 112, 438, 134), B(530, 120, 'book lies flat', 27, INK, 'start'), lead(520, 206, 402, 196), B(530, 214, 'eyes look ahead', 27, INK, 'start'), lead(520, 330, 424, 330), B(530, 338, 'back against', 27, INK, 'start'), B(530, 370, 'the wall', 27, INK, 'start'), lead(520, 470, 418, 508), B(530, 462, 'barefoot,', 27, INK, 'start'), B(530, 494, 'heels down', 27, INK, 'start'), lead(290, 172, 322, 152), B(284, 196, 'line under', 27, INK, 'end'), B(284, 228, 'the book', 27, INK, 'end'), B(400, 42, 'Measured the right way', 30))
def cross(x, y, r=26): return f'<path d="M{x - r},{y - r} L{x + r},{y + r} M{x + r},{y - r} L{x - r},{y + r}" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>'
def tiptoe(x, y, s): return girl(x, y - 26 * s, s).replace('M-25,-22 L-39,-14', 'M-25,-22 L-31,14').replace('M25,-22 L39,-14', 'M25,-22 L31,14')
put('expl.5.0', wall, floor(480), thin(400, 0, 400, 600, INK, 3), tiptoe(200, 480, .88), book(200, 112, 0, 130), girl(600, 480, .88), book(600, 122, -16, 130), cross(90, 90), cross(490, 90), B(200, 530, 'standing on tiptoes:', 27), B(200, 564, 'the line is too high', 27), B(600, 530, 'a book that slopes:', 27), B(600, 564, 'the line is wrong', 27))
# ---- discs
s1, y1 = spine(180, 480, 12); s2, y2 = spine(540, 480, 30)
put('expl.6', B(400, 48, 'The same four bones, evening and morning', 30), s1, s2, dashed([(90, y1), (690, y1)]), arr(660, y1, 660, y2 - 2), B(640, y2 - 18, 'taller', 29, RED), thin(60, 484, 740, 484, INK, 4), B(195, 526, 'bedtime:', 28), B(195, 558, 'discs are thinner', 27), B(560, 526, 'morning:', 28), B(560, 558, 'discs are thicker', 27), B(372, 372, 'disc', 28), lead(338, 362, 236, 375), lead(404, 362, 484, 349), B(372, 462, 'bone', 28), lead(334, 452, 240, 460), lead(410, 452, 484, 460), B(372, 130, 'drawn much', 24), B(372, 158, 'bigger than real', 24))
back = path('M-120,70 Q-150,80 -156,150 L-176,420 L176,420 L156,150 Q150,80 120,70 Q50,64 40,40 L-40,40 Q-50,64 -120,70Z', ORG) + path('M-58,71 Q0,110 58,71 L40,40 L-40,40Z', SK) + rect(-34, 0, 68, 62, SK, 4).replace('class="o"', 'class="o"') + circ(0, -60, 84, HAIR) + circ(74, -128, 30, HAIR)
bumps = ''.join(rect(-17, 46 + i * 25, 34, 17, BONE, 5) + (f'<rect x="-14" y="{63 + i * 25}" width="28" height="8" fill="{DISC}"/>') for i in range(15))
s3, y3 = spine(590, 440, 26, 4, 120, 46)
put('expl.6.0', g(back + bumps, 210, 172, 1), circ(210, 420, 46, 'none'), thin(250, 396, 470, 130, INK, 3), thin(250, 444, 470, 470, INK, 3), rect(470, 110, 300, 370, '#fff6e0', 12), s3, B(620, 526, 'a piece of it, bigger', 27), B(600, 150, 'from the side', 25), B(320, 70, 'backbone', 29, INK, 'start'), lead(345, 84, 222, 262), B(590, 426, 'bone', 24), B(730, 390, 'disc', 24), lead(700, 381, 642, 381))
def sponge(x, y, w, h): return rect(x, y, w, h, '#f6d25a', min(18, h / 2)) + ''.join(el(x + 24 + (i * 61) % (w - 48), y + h * (.3 + .4 * ((i * 7) % 3) / 2), 9, 5, '#d9ab2c') for i in range(6))
put('expl.6.1', B(400, 58, 'A wet sponge', 32), thin(400, 90, 400, 520, INK, 3), thin(40, 420, 380, 420, INK, 4), sponge(90, 372, 230, 46), uni([('M150,352 L262,352', 32), ('M262,352 L300,250 L330,120', 40)], SK), arr(206, 190, 206, 322), *[g(path('M0,-16 C10,-2 12,4 12,8 A12,12 0 0 1 -12,8 C-12,4 -10,-2 0,-16Z', '#6db7ea', 3), x, y) for x, y in ((60, 396), (44, 370), (346, 396), (364, 368))], B(205, 480, 'pressed: water goes out', 27), B(205, 514, 'and it gets thin', 27), path('M450,250 L470,420 L730,420 L750,250', '#d9eef9'), sponge(490, 300, 220, 104), thin(456, 290, 744, 290, '#4aa3df', 4), B(600, 480, 'left in water: water goes', 27), B(600, 514, 'in and it gets thick', 27))
# ---- what else helps
def bed(x, y, s=1): return g(rect(0, 0, 300, 34, '#8a5a2b', 6) + rect(0, 30, 16, 40, '#8a5a2b', 3) + rect(284, 30, 16, 40, '#8a5a2b', 3) + rect(8, -24, 284, 26, '#fff', 8) + el(54, -34, 46, 18, '#e6eaf0') + circ(66, -58, 32, SK) + path('M36,-70 Q44,-96 76,-90 Q56,-80 36,-70Z M34,-66 Q36,-94 70,-90 Q52,-66 40,-44Z', HAIR, 3) + path('M70,-58 q7,6 14,0', 'none', 3) + path('M76,-44 q6,4 12,0', 'none', 3) + path('M96,-62 Q190,-84 290,-40 L290,0 L96,0Z', '#3f7fd0'), x, y, s)
moon = path('M0,-34 A34,34 0 1 0 34,10 A28,28 0 0 1 0,-34Z', '#f6e27a')
def panel(x, y, c): return rect(x, y, 370, 275, c, 14)
put('expl.7', panel(20, 15, '#c9d3ef'), panel(410, 15, '#d9eef9'), panel(20, 310, '#f9e3d2'), panel(410, 310, '#e9f2dc'), g(moon, 330, 80), bed(50, 180, .95), B(70, 62, 'sleep', 31, INK, 'start'),
    B(430, 62, 'staying healthy', 31, INK, 'start'), rect(688, 90, 24, 52, '#9aa3b2', 4), uni([('M700,92 L640,92 L640,112', 16)], '#9aa3b2'), ''.join(thin(640 + i, 124, 640 + i, 180, '#4aa3df', 4) for i in (-7, 0, 7)), uni([('M440,232 L560,214 L628,196', 30), ('M460,262 L580,236 L648,208', 30)], SK), *[circ(x, y, r, '#fff') for x, y, r in ((610, 186, 10), (664, 188, 12), (596, 212, 8), (676, 212, 9))], B(430, 128, 'soap and water', 25, INK, 'start'),
    B(40, 357, 'care', 31, INK, 'start'), grown(200, 660, .78, la=[(-46, -272), (-62, -205), (-6, -196)], ra=[(46, -272), (78, -205), (40, -180)], hair='bun').replace('<g ', '<g clip-path="url(#pc)" ', 1), '<defs><clipPath id="pc"><rect x="-240" y="-500" width="480" height="305"/></clipPath></defs>', baby(178, 524, .44),
    B(430, 357, 'birth parents', 31, INK, 'start'), person(500, 572, .46, SK, '#d6392c', '#8a2a3a', hair='bun', skirt=True), girl(595, 572, .36), person(690, 572, .5, '#8a5433', BLUE, '#4b3a6e'))
put('expl.7.0', '<rect width="800" height="600" fill="#c9d3ef"/>', g(moon, 720, 80), rect(40, 400, 720, 40, '#8a5a2b', 8), rect(50, 352, 700, 50, '#fff', 12), el(130, 338, 90, 30, '#e6eaf0'), uni([('M250,312 L430,312', 92), ('M430,300 L700,300', 42), ('M430,332 L700,332', 42)], SK), uni([('M250,312 L400,312', 92)], ORG), circ(150, 290, 66, SK), path('M88,272 Q100,214 168,226 Q206,240 212,268 Q160,232 88,272Z', HAIR, 3), el(150, 272, 40, 26, '#f6c3bd'), dot(158, 303, 9, RED), path('M196,288 q6,8 0,14', 'none', 3), uni([('M448,300 L560,300', 9), ('M584,300 L690,300', 9), ('M448,332 L560,332', 9), ('M584,332 L690,332', 9)], BONE, 2), *[dot(x, y, 6, RED) for x, y in ((186, 306), (216, 309), (250, 310), (290, 313), (330, 309), (370, 313), (404, 309), (434, 316), (470, 316), (510, 316), (550, 316), (590, 316), (630, 316), (670, 316))],
    B(150, 120, 'this small part, just under', 27, INK, 'start'), B(150, 152, 'the brain, makes growth hormone', 27, INK, 'start'), lead(140, 140, 156, 296), B(250, 500, 'growth hormone in the blood', 27), lead(290, 476, 330, 316), B(620, 500, 'leg bones', 27), lead(620, 474, 620, 338))
# ---- space
def astro(x, y, s=1): return g(uni([('M-30,-130 L-36,-16', 50), ('M30,-130 L36,-16', 50), ('M-54,-240 L-92,-150', 42), ('M54,-240 L92,-150', 42)], '#f4f6fa') + rect(-60, -270, 120, 150, '#f4f6fa', 26) + rect(-28, -222, 56, 36, '#9fb4cc', 6) + circ(0, -310, 62, '#f4f6fa') + el(0, -308, 46, 42, SK) + path('M-44,-322 Q-30,-356 0,-350 Q30,-356 44,-322 Q0,-340 -44,-322Z', HAIR, 3) + dot(-14, -306, 5) + dot(14, -306, 5) + path('M-12,-288 Q0,-278 12,-288', 'none', 3), x, y, s)
s4, y4 = spine(310, 470, 12, 4, 84, 40); s5, y5 = spine(700, 470, 26, 4, 84, 40)
put('expl.8', '<rect x="400" width="400" height="600" fill="#2c3357"/>', *[dot(x, y, 3, '#fff') for x, y in ((430, 60), (430, 130), (760, 90), (770, 110), (450, 300), (600, 560), (770, 330), (430, 480))], '<rect y="480" width="400" height="120" fill="#9ccb7c"/>' + thin(0, 480, 400, 480, INK, 3), astro(130, 482, .85), turn(astro(0, 0, .85), 512, 420, 14), rect(244, y4 - 30, 146, 500 - y4, '#fff6e0', 10).replace(f'height="{500 - y4}"', f'height="{476 - y4 + 30}"'), s4, rect(634, y5 - 30, 146, 476 - y5 + 30, '#fff6e0', 10), s5, B(200, 540, 'on Earth: discs are thinner', 26), B(600, 540, 'in space: discs are thicker', 26, '#fff'), B(317, y4 - 46, 'backbone', 24), B(200, 50, 'the same astronaut', 27), B(600, 50, 'some days later', 27, '#fff'))
# ---- all seven years old
put('expl.9', floor(470), person(85, 470, .74, SK2, '#e57aa6', '#4b57a5', hair='long', skirt=True), person(205, 470, .88, SK, TEAL, '#4b3a6e'), girl(322, 470, .68), rect(398, 290, 84, 110, '#4a4f66', 8), person(440, 452, .72, '#8a5433', '#f6c744', '#4b57a5', legs=[[(-20, -160), (-22, -110), (-22, -24)], [(20, -160), (22, -110), (22, -24)]]), el(386, 418, 10, 52, '#4a4f66'), el(494, 418, 10, 52, '#4a4f66'), person(578, 470, .8, SK, '#d6392c', '#3b4260', hair='bun', skirt=True), person(700, 470, .94, SK2, '#8f6cc4', '#4b57a5'), B(400, 60, 'All of these children are 7 years old', 31), B(400, 540, 'Different heights, and all of them can be healthy', 27))
# ---- smooth or jumps
def chart(x, pts, t): return rect(x, 90, 360, 400, PAPER, 10) + arr(x + 50, 430, x + 50, 120, INK, 4) + arr(x + 50, 430, x + 340, 430, INK, 4) + f'<polyline points="{" ".join(f"{x + 50 + a},{430 - b}" for a, b in pts)}" fill="none" stroke="{TEAL}" stroke-width="8" stroke-linejoin="round"/>' + B(x + 66, 138, 'height', 25, INK, 'start') + B(x + 200, 468, 'time', 25) + B(x + 180, 540, t, 31)
st = [(6, 30)]
for i in range(5): st += [(6 + (i + 1) * 50, 30 + i * 42), (6 + (i + 1) * 50, 72 + i * 42)]
put('expl.10', B(400, 54, 'How does a baby get longer?', 32), chart(25, [(6, 30), (256, 240)], 'smoothly?'), chart(415, st, 'or in jumps?'))
# ---- nerve cell
def nerve(x, y, n, l):
    import math
    return ''.join(uni([(f'M{x},{y} Q{x + l * .5 * math.cos(a) + 14 * math.sin(3 * a):.0f},{y + l * .5 * math.sin(a) + 18:.0f} {x + l * math.cos(a):.0f},{y + l * math.sin(a):.0f}', 6)], '#8f6cc4', 2) for a in [i * 2 * math.pi / n + .3 for i in range(n)]) + circ(x, y, 34, '#b79ae0') + circ(x, y, 13, '#6b4fa0')
random.seed(4)
put('expl.11', thin(400, 90, 400, 500, INK, 3), nerve(200, 290, 3, 80), *[dot(600 + r * c, 290 + r * s_, 7, RED) for r, c, s_ in [(random.uniform(60, 185), *(lambda t: (__import__('math').cos(t), __import__('math').sin(t)))(random.uniform(0, 6.28))) for _ in range(40)]], nerve(600, 290, 11, 165), B(200, 520, 'a nerve cell alone:', 27), B(200, 554, 'few, short threads', 27), B(600, 520, 'with nerve growth factor:', 27), B(600, 554, 'many long threads', 27), B(400, 56, 'The red dots are the message', 31))
# ---- opening, flashcard, story
frock = path('M-34,-96 L-62,-80 L-88,-34 L-62,-22 L-44,-50 L-50,40 L50,40 L44,-50 L62,-22 L88,-34 L62,-80 L34,-96 Q0,-76 -34,-96Z', '#f48fb1') + ''.join(dot(a, b, 5, '#fff') for a, b in ((-24, -40), (0, -14), (24, -40), (-24, 14), (24, 14)))
hk = wall + floor(500) + girl(270, 500, 1.1, la=[(-46, -272), (-96, -215), (-52, -232)], ra=[(46, -272), (96, -215), (52, -232)]) + g(frock, 270, 268, .92) + uni([('M200,246 L200,246', 32), ('M340,246 L340,246', 32)], SK) + B(430, 190, 'the frock you wore', 29, INK, 'start') + B(430, 224, 'when you were 4', 29, INK, 'start') + lead(422, 206, 322, 262) + B(430, 360, 'you now, at 7', 29, INK, 'start') + lead(422, 352, 306, 352)
put('hook', hk)
put('intro', wall, floor(480), person(170, 480, .66, SK, '#f48fb1', '#f48fb1', hair='short', skirt=True), girl(560, 480, .88), arr(270, 300, 450, 300, TEAL), B(360, 280, '3 years', 30, TEAL), B(170, 540, 'you at 4', 30), B(560, 540, 'you at 7', 30), q(360, 400, 80))
stool = rect(0, 0, 150, 18, WOOD, 4) + rect(12, 18, 14, 92, WOOD, 3) + rect(124, 18, 14, 92, WOOD, 3)
def pencil(x, y, c, r=0): return turn(rect(0, -7, 86, 14, c, 3) + poly([(86, -7), (106, 0), (86, 7)], '#f2d9a8'), x, y, r)
def frame(x=250): return rect(x, -20, 130, 540, WOOD, 2)
put('summary', wall, '<rect x="380" y="0" width="420" height="520" fill="#dfeaf2"/>', floor(520), frame(), rect(268, 60, 94, 190, PAPER, 3), girl(315, 520, .95), g(stool, 560, 410), ruler(568, 378, 130, 24, 13), pencil(570, 368, BLUE, -4), pencil(580, 346, RED, 3), book(636, 338, 0, 110))
s6, y6 = spine(260, 500, 30, 5, 150, 56)
put('term.5', s6, B(540, 210, 'bone', 36), lead(490, 198, 330, 214), B(540, 330, 'disc', 36), lead(490, 318, 326, 343), B(540, 440, 'bone', 36), lead(490, 428, 330, 386), B(400, 60, 'A piece of a backbone', 32))
put('story.2', wall, floor(530), rect(330, -20, 210, 550, '#a8713d', 3), rect(352, 20, 166, 230, '#b98048', 4), rect(352, 290, 166, 210, '#b98048', 4), circ(520, 280, 11, '#e0b84a'), f'<line x1="380" y1="176" x2="478" y2="176" stroke="{INK}" stroke-width="5"/><line x1="380" y1="196" x2="478" y2="196" stroke="{INK}" stroke-width="5"/>', B(486, 172, '', 24), person(230, 530, .9, SK, '#3b4260', '#3f7fd0', hair='long', skirt=True, face='o', ra=[(46, -272), (100, -300), (158, -366)]), person(650, 530, 1.02, SK2, '#3fae9f', '#d6392c', hair='long', skirt=True))
# ---- experiment 1
def strip(x=268, y=60, h=190, w=94): return rect(x, y, w, h, PAPER, 3) + rect(x + w / 2 - 20, y - 8, 40, 16, '#f4e3a1', 2)
win = lambda x, y, night: rect(x, y, 120, 120, '#2c3a7a' if night else '#bfe3f7', 4) + (g(moon, x + 56, y + 62, .9) + dot(x + 24, y + 28, 3, '#fff') + dot(x + 96, y + 92, 3, '#fff') if night else circ(x + 60, y + 60, 28, '#f6c744'))
put('setup.e1.0', wall, floor(520), win(40, 50, True), girl(190, 520, .9), rect(390, 60, 370, 400, '#fff', 40), circ(350, 250, 14, '#fff'), circ(318, 226, 8, '#fff'), rect(520, 110, 110, 300, PAPER, 3), f'<line x1="528" y1="260" x2="622" y2="260" stroke="{BLUE}" stroke-width="6"/>', *[f'<line x1="528" y1="{y}" x2="622" y2="{y}" stroke="{RED}" stroke-width="5" stroke-dasharray="10 9"/>' for y in (190, 330)], B(510, 199, 'higher?', 27, RED, 'end'), B(510, 269, 'same?', 27, RED, 'end'), B(510, 339, 'lower?', 27, RED, 'end'), B(640, 255, "tonight's", 24, BLUE, 'start'), B(640, 282, 'line', 24, BLUE, 'start'))
up = [(-46, -272), (-110, -300), (-160, -352)]
def measure(night, c): return wall + floor(520) + rect(190, -20, 120, 540, WOOD, 2) + strip(204, 90, 190, 92) + girl(250, 520, .84) + grown(480, 520, 1.16, la=[(-46, -272), (-100, -290), (-142, -306)], ra=[(46, -272), (24, -222), (-84, -250)]) + book(260, 189, 0, 120) + pencil(386, 232, c, 200) + win(630, 60, night)
put('setup.e1.3', measure(False, RED))
put('setup.e1.2', measure(True, BLUE))
mm = 30
put('setup.e1.4', rect(60, 40, 330, 520, PAPER, 4), f'<line x1="90" y1="440" x2="408" y2="440" stroke="{INK}" stroke-width="7"/>', B(230, 480, 'the lower line', 27), rect(410, 40, 130, 460, '#f2d28a', 4), *[thin(410, 440 - i * mm, 410 + (72 if i == 10 else 54 if i == 5 else 38), 440 - i * mm, INK, 4) for i in range(13)], B(508, 450, '0', 36), B(508, 150, '1', 36), f'<rect x="412" y="{440 - mm + 2}" width="34" height="{mm - 4}" fill="{RED}" opacity=".6"/>', lead(560, 400, 440, 426), B(570, 384, '1 tiny gap', 27, RED, 'start'), B(570, 416, '= 1 millimetre', 27, RED, 'start'), lead(560, 490, 462, 440), B(570, 500, 'zero on the', 27, INK, 'start'), B(570, 532, 'lower line', 27, INK, 'start'), arr(365, 430, 365, 130), B(232, 250, 'count the gaps', 27), B(232, 282, 'up to the', 27), B(232, 314, 'other line', 27))
put('setup.e1.5', wall, floor(520), rect(560, -20, 130, 540, WOOD, 2), strip(578, 90, 190, 94), q(625, 205, 60), girl(170, 520, .84, ra=[(46, -272), (90, -240), (120, -250)]), grown(420, 520, 1.1, la=[(-46, -272), (-90, -230), (-120, -210)]), turn(rect(-54, -40, 108, 80, PAPER, 3) + B(0, -4, 'my', 25) + B(0, 24, 'guess', 25), 282, 292, -4))
def flowe1(): return wall + floor(520) + rect(320, -20, 160, 540, WOOD, 2) + strip(340, 60, 200, 120) + girl(400, 520, .9) + book(400, 166, 0, 130) + win(60, 90, True) + win(620, 90, False) + B(120, 250, 'bedtime', 28) + B(680, 250, 'morning', 28) + q(120, 340) + q(680, 340)
put('flow.e1', flowe1())
# ---- experiment 2
wide = dict(la=[(-46, -268), (-110, -268), (-180, -268)], ra=[(46, -268), (110, -268), (180, -268)])
put('setup.e2.0', wall, floor(530), girl(400, 530, 1.1, **wide), q(400, 76, 72))
put('flow.e2', wall, floor(530), girl(330, 530, 1.05, **wide), arr(330, 92, 132, 92), arr(330, 92, 528, 92), arr(640, 330, 640, 118), arr(640, 330, 640, 526), B(655, 330, 'height', 29, INK, 'start'), B(330, 70, 'arm span', 29), q(715, 250))
def string(x1, x2, y, c='#e0a64a'): return uni([(f'M{x1},{y} L{x2},{y}', 9)], c)
put('setup.e2.3', floor(0, '#ecd9b0'), string(210, 700, 240), string(210, 700, 360, '#7ab648'), tag(120, 250, 'height', 27), tag(112, 370, 'arm span', 27), rect(570, 170, 180, 260, '#fff', 10), q(660, 335, 110), dashed([(210, 180), (210, 420)]), B(210, 470, 'these ends together', 27), B(630, 470, 'which one is longer?', 27))
put('setup.e2.4', rect(40, 60, 720, 480, PAPER, 6), *[thin(40, 60 + i * 96, 760, 60 + i * 96, INK, 3) for i in range(1, 5)], *[thin(x, 60, x, 540, INK, 3) for x in (220, 400, 580)], B(130, 118, 'Person', 27), B(310, 104, 'Height', 27), B(310, 136, 'string', 27), B(490, 104, 'Arm span', 27), B(490, 136, 'string', 27), B(670, 104, 'Which is', 27), B(670, 136, 'longer?', 27), *[B(130, 214 + i * 96, n, 27) for i, n in enumerate(('me', 'mother', 'brother', 'Nani'))])
# ---- activities
def shirt(x, y, s, c): return g(path('M-50,-120 L-84,-96 L-150,10 L-112,30 L-66,-44 L-70,120 L70,120 L66,-44 L112,30 L150,10 L84,-96 L50,-120 Q0,-92 -50,-120Z', c), x, y, s)
put('setup.a1.2', floor(0, '#dfe8f2'), shirt(220, 330, .9, '#f48fb1'), shirt(560, 300, 1.45, ORG), B(220, 530, '3 years ago', 31), B(560, 530, 'now', 31))
F = [(.62, '#f6d5b8'), (.8, '#cfe7d6'), (1.1, '#d9d3ef'), (1.28, '#cfe3f5')]
fx = (110, 270, 455, 665)
put('setup.a2.1', floor(0, '#ecd9b0'), *[foot(x, 430, s * 1.25, c) for x, (s, c) in zip(fx, F)], thin(40, 436, 760, 436, INK, 3), turn(ruler(0, 0, 250, 40, 25), 742, 430, -90), B(110, 480, 'smallest', 28), B(660, 480, 'biggest', 28), arr(210, 472, 560, 472, TEAL), B(400, 550, 'measure from the heel to the longest toe', 27))
put('flow.a2', floor(0, '#ecd9b0'), *[foot(x, 450, s * 1.25, c) for x, (s, c) in zip((140, 640, 300, 470), (F[1], F[0], F[3], F[2]))], B(400, 540, 'Is the oldest foot the biggest?', 31))
put('setup.a2.2', floor(0, '#ecd9b0'), *[rect(x - 62, 200, 124, 200, '#fff', 8) + q(x, 330, 90) for x in (110, 300, 490, 680)], B(120, 460, 'youngest', 29), B(680, 460, 'oldest', 29), arr(220, 450, 580, 450, TEAL), B(400, 120, 'Now put the paper feet in order of age', 30))
put('setup.a3.1', wall, floor(520), rect(110, 496, 170, 26, '#9aa3b2', 6), girl(195, 496, .84), circ(315, 240, 9, '#fff'), circ(350, 216, 14, '#fff'), rect(380, 50, 380, 330, '#fff', 40), *[packet(x, y, .85) for x, y in ((450, 350), (520, 350), (590, 350), (485, 262), (555, 262), (520, 174))], q(690, 250, 100), B(570, 450, 'How many packets', 28), B(570, 484, 'weigh as much as you?', 28))
bundle = el(0, 0, 90, 44, '#bfe0f2') + ''.join(thin(a, -36, a - 26, 36, '#6db7ea', 5) for a in (-40, -6, 30, 62)) + path('M-60,-18 Q0,20 70,-22', 'none', 3)
put('setup.a3.2', wall, floor(480), g(bundle, 170, 436), girl(610, 480, .95), arr(290, 330, 490, 330, TEAL), q(390, 300, 90), B(170, 540, 'when you were born', 27), B(610, 540, 'now', 29))
def lying(y=300): return turn(girl(0, 0, 1.25, la=[(-46, -272), (-58, -210), (-54, -150)], ra=[(46, -272), (58, -210), (54, -150)]), 110, y, 90)
wl = '<rect x="0" y="0" width="92" height="600" fill="#cfe3ee"/>' + thin(92, 0, 92, 600, INK, 4)
S50 = 498 * 50 / 120
put('setup.a4.1', floor(0, '#ecd9b0'), wl, lying(230), string(104, 104 + S50, 400), B(104 + S50 / 2, 446, 'your birth string', 27), B(46, 60, 'wall', 26), dashed([(104 + S50, 330), (104 + S50, 400)]), B(450, 540, 'The string starts at your heels.', 28))
put('setup.a4.2', floor(0, '#ecd9b0'), wl, lying(230), string(104, 104 + S50, 400), dashed([(104 + S50, 400), (104 + 2 * S50, 400)], '#a06a1a', 6), path(f'M{150},378 Q{104 + S50},300 {104 + S50 + 60},376', 'none', 5, RED), poly([(104 + S50 + 66, 388), (104 + S50 + 44, 372), (104 + S50 + 70, 362)], RED), q(620, 430, 90), B(450, 500, 'Move the string up: its lower end goes', 27), B(450, 534, 'where its upper end was.', 27), B(46, 60, 'wall', 26))
# ---- games
def card(x, y, t, w=150, h=96, r=0): return turn(rect(-w / 2, -h / 2, w, h, '#fff', 8) + B(0, 9, t, 25), x, y, r)
put('setup.g1.2', floor(0, '#cfe7d6'), thin(400, 50, 400, 420, INK, 4), B(200, 70, 'still growing taller', 28), B(600, 70, 'had stopped', 28), card(130, 170, 'girl at 7', r=-3), card(290, 200, 'baby', r=4), card(170, 300, 'toddler', r=3), *[rect(x - 70, y - 46, 140, 92, '#fff', 8) + q(x, y + 22, 60) for x, y in ((320, 330), (520, 180), (690, 220), (560, 330))], B(400, 480, 'Who goes on which side?', 31))
def board(ox, oy, c, size=25):
    b = ''; n = 0
    for r in range(4):
        for k in range(5):
            x = ox + (k if r % 2 == 0 else 4 - k) * c; y = oy + (3 - r) * c; star = n in (3, 6, 9, 12, 15, 18)
            b += rect(x, y, c, c, '#f6c744' if star else '#cfe7d6' if n % 2 else '#fff', 4)
            b += B(x + c / 2, y + c / 2 + 9, 'Start' if n == 0 else 'Finish' if n == 19 else str(n), size if 0 < n < 19 else 24) + (B(x + c - 16, y + 24, '★', 24, RED) if star else ''); n += 1
    return b
put('setup.g2.0', board(130, 60, 108, 30), B(400, 540, '★ squares: take a growing card', 29))
def dice(x, y): return turn(rect(-34, -34, 68, 68, '#fff', 10) + ''.join(dot(a, b, 6) for a, b in ((-16, -16), (16, -16), (-16, 16), (16, 16))), x, y, 10)
pile = ''.join(rect(640 + i * 4, 90 - i * 4, 110, 150, BLUE, 8) for i in range(4)) + B(706, 168, '?', 60, '#fff')
put('setup.g2.1', floor(0, '#dfe8f2'), board(40, 60, 108, 30), circ(40 + 54 + 216, 60 + 324 + 84, 20, '#d9a13b'), circ(40 + 54 + 324, 60 + 324 + 84, 20, TEAL), pile, B(700, 284, 'growing', 26), B(700, 314, 'cards', 26), dice(700, 400), B(700, 476, 'dice', 26), uni([('M600,620 L470,520', 46), ('M470,520 L436,486', 24)], SK))
put('setup.g2.2', floor(0, '#dfe8f2'), rect(50, 90, 330, 250, PAPER, 10), rect(420, 90, 330, 250, PAPER, 10), B(215, 136, 'stays:', 29), B(215, 170, 'you are taller for good', 26), B(585, 136, 'comes and goes', 29), B(585, 170, 'every day', 26), q(215, 290, 80), q(585, 290, 80), *[rect(250 + i * 46, 400 + (i % 2) * 8, 90, 120, BLUE, 8) for i in range(5)], B(400, 572, 'the 12 growing cards', 27))
# ---- project and challenge
put('setup.p1.1', wall, rect(240, -20, 260, 640, PAPER, 3), f'<line x1="270" y1="370" x2="420" y2="370" stroke="{INK}" stroke-width="6"/><line x1="270" y1="330" x2="352" y2="330" stroke="{INK}" stroke-width="6"/>', pencil(450, 300, '#f6c744', 163), uni([('M700,250 L520,284', 46), ('M520,284 L436,300', 24)], SK), B(520, 420, "last month's line:", 27, INK, 'start'), B(520, 454, '1 June, 7:30', 27, INK, 'start'), lead(512, 412, 414, 372), B(60, 60, 'today', 27, INK, 'start'), lead(100, 76, 268, 328))
put('setup.c1.0', floor(0, '#ecd9b0'), teddy(410, 300, 1.35), dashed([(165, 170), (165, 430)], RED, 5), dashed([(600, 170), (600, 430)], RED, 5), q(165, 150), q(600, 150), B(165, 480, 'start where?', 29), B(600, 480, 'stop where?', 29))
put('setup.c1.1', floor(0, '#ecd9b0'), teddy(260, 160, .9), book(600, 130, 0, 190), book(600, 170, 0, 190), B(600, 216, 'two books', 27), ruler(60, 300, 320, 50), B(220, 390, 'ruler', 27), path('M480,330 q30,-50 60,0 t60,0 t60,0 t60,0', 'none', 7, '#a06a1a'), B(600, 390, 'string', 27), B(260, 256, 'soft toy', 27), rect(270, 430, 260, 100, '#c9ced8', 20), rect(292, 448, 216, 64, '#e6eaf0', 12), B(400, 570, 'tray or steel plate', 27))
put('setup.c1.2', rect(160, 40, 480, 520, PAPER, 8), B(400, 110, 'How long is the toy?', 32), *[B(210, 220 + i * 110, t, 30, INK, 'start') + thin(390, 226 + i * 110, 510, 226 + i * 110, INK, 3) + B(530, 220 + i * 110, 'cm', 30, INK, 'start') for i, t in enumerate(('1st time', '2nd time', '3rd time'))])
# ------------------------------------------------ redrawn: the small shirt and the three dates
def small(x, y, s):  # a girl in an old shirt: short sleeves, and the shirt stops above the tummy button
    b = girl(0, 0, 1, top=SK) + uni([(L((-47, -274), (-58, -248)), 31)], ORG) + uni([(L((47, -274), (58, -248)), 31)], ORG) + path('M-45,-291 Q0,-276 45,-291 L42,-222 Q0,-214 -42,-222Z', ORG) + dot(0, -194, 4)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
put('setup.a1.1', wall, floor(520), rect(440, 60, 270, 490, '#b9813f', 14), rect(462, 82, 226, 446, '#d3ebf5', 6), small(575, 505, .98), small(220, 560, 1.22), B(330, 590, '', 24))
DAYS3 = ('1 June', '1 July', '1 August')
put('flow.p1', wall, floor(560), rect(330, 20, 190, 540, PAPER, 3), *[rect(x, 12, 40, 18, '#e8d27a', 2) for x in (326, 484)], *[thin(350, 190 - 16 * i, 470, 190 - 16 * i, INK, 5) + line([(474, 190 - 16 * i), (566, 250 - 76 * i)], 3) + B(574, 260 - 76 * i, d, 31, INK, 'start') for i, d in enumerate(DAYS3)], girl(190, 572, .97), B(650, 400, 'How much will', 29), B(650, 436, 'you grow?', 29))
put('setup.p1.2', wall, rect(200, -20, 440, 640, PAPER, 3), *[thin(300, 470 - 140 * i, 440, 470 - 140 * i, INK, 6) + B(458, 480 - 140 * i, d, 32, INK, 'start') for i, d in enumerate(DAYS3)], rect(226, 150, 62, 330, '#f7e7a8', 3), *[thin(288, 470 - 14 * k, 264 if k % 5 == 0 else 274, 470 - 14 * k, INK, 3) for k in range(23)], B(110, 300, 'ruler', 29), thin(150, 292, 226, 292, INK, 3), B(420, 60, 'From the first line to the last', 27), B(420, 560, 'drawn much bigger than real', 26))

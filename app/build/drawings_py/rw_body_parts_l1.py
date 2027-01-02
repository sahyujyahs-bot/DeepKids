"""Pictures for Body parts L1 (sci.body.body-parts.L1).
python3 app/build/drawings_py/rw_body_parts_l1.py <out dir>   writes <key>.svg files."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el, g, INK
from l45_h4 import rect, path, dashed, thin, barrow, mango
from l5_two_strands import big, TEAL
OUT = sys.argv[1]
SK, SK2, SK3, SK4 = '#b9794c', '#8a5433', '#d9a277', '#6e4229'
BONE, MUS, RED, TAPE, STEEL, HAIR = '#fffaf0', '#e2675b', '#d6392c', '#f4e3a1', '#c9ced8', '#2a2230'
FLOOR = '#e3cfa6'
def put(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))
def uni(segs, col, o=4):  # round strokes joined into one shape with one outline
    st = lambda d, w, c: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return ''.join(st(d, w + 2 * o, INK) for d, w in segs) + ''.join(st(d, w, col) for d, w in segs)
def lab(x, y, s, tx, ty, size=27, a='start'):  # a name with a line to the thing
    w = len(s) * size * .5
    ex = x - 8 if (a == 'start' and tx < x) else x + w + 14 if a == 'start' else x + 8 if tx > x else x - w - 8
    return thin(ex, y - 9, tx, ty, INK, 3) + dot(tx, ty, 6, RED) + big(x, y, s, size, INK, a)
def floor(y): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{FLOOR}"/>' + thin(0, y, 800, y, INK, 3)
def q(x, y, s=70): return big(x, y, '?', s, RED)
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
    if hair == 'bun': b += circ(0, -398, 17, hc)
    b += dot(-15, -340, 5) + dot(15, -340, 5) + path('M0,-334 L-3,-324 L4,-324', 'none', 2.5)
    b += path('M-14,-314 Q0,-302 14,-314', 'none', 3.5) if face == 'smile' else el(0, -312, 11, 9, '#8f2f2f')
    if old: b += path('M-30,-326 Q-26,-320 -28,-314 M30,-326 Q26,-320 28,-314', 'none', 2)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def hand(x, y, s=1, rot=0, sk=SK, thumb='out', flip=1, tape=False, lines=False, sleeve='#f28c28'):  # open hand, wrist at 0,0, fingers up, thumb on the left
    th = 'M-50,-62 L-60,-128' if thumb == 'in' else 'M-44,-60 L-104,-128'
    f = [('M0,50 L0,-10', 70), ('M-26,-40 L-26,-100 L26,-100 L26,-40Z', 52), (th, 30), ('M-40,-110 L-44,-205', 27), ('M-13,-110 L-14,-228', 27), ('M14,-110 L16,-216', 27), ('M40,-110 L46,-180', 25)]
    b = uni(f, sk) + f'<path d="M-26,-40 L-26,-100 L26,-100 L26,-40Z" fill="{sk}"/>' + rect(-42, 40, 84, 50, sleeve, 8)
    if lines: b += path('M-44,-165 h12 M-20,-180 h12 M10,-172 h12 M38,-150 h12 M-30,-60 Q0,-40 34,-66 M-26,-30 Q4,-14 34,-36', 'none', 2.5)
    if tape: b += rect(-84, -92, 142, 34, TAPE, 5) + thin(-60, -75, 40, -75, '#d3bd6c', 2)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s * flip} {s})">{b}</g>'
def pinch(x, y, s=1, sk=SK, flip=1, sleeve='#f28c28', rot=0):  # thumb and first finger meet at 0,0; the arm goes up to the right
    b = uni([('M150,-165 Q60,-235 -6,-176', 27)], sk) + uni([('M150,-160 Q40,-205 -26,-118', 28)], sk)
    b += uni([('M260,-250 L165,-125', 74), ('M160,-125 L140,-105', 100), ('M130,-140 Q16,-165 -4,-24', 30), ('M130,-76 Q84,16 18,17', 32)], sk)
    b += path('M-16,-34 Q-8,-44 4,-36', 'none', 2.5) + path('M34,4 Q40,14 34,28', 'none', 2.5) + g(rect(-45, -26, 90, 60, sleeve, 8), 262, -254, 1, 37)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s * flip} {s})">{b}</g>'
def grain(x, y, r=0, s=1): return el(x, y, 15 * s, 6 * s, '#fff', r)
def bowl(x, y, w=150, f=STEEL, beans=0, h=None):
    h = h or w * .42
    bs = ''.join(bean(x - w * .3 + (k % 5) * w * .15, y - 4 - (k // 5) * 12 + (k % 2) * 6) for k in range(beans))
    return el(x, y, w / 2, w * .1, '#e9edf3') + bs + path(f'M{x - w / 2},{y} Q{x - w * .42},{y + h} {x - w * .18},{y + h} L{x + w * .18},{y + h} Q{x + w * .42},{y + h} {x + w / 2},{y} Q{x},{y + w * .2} {x - w / 2},{y}Z', f)
def bean(x, y, r=20): return el(x, y, 13, 8, '#9c2f2a', r)
def coin(x, y, r=34): return el(x, y, r, r * .62, '#d5dae2') + el(x, y, r * .78, r * .46, '#e9edf3') + big(x, y + r * .25, '₹1', r * .62)
def plate(x, y, w=230, n=5): return el(x, y, w / 2, w * .2, STEEL) + el(x, y, w * .4, w * .145, '#e9edf3') + ''.join(grain(x - 50 + k * 25, y + (-8 if k % 2 else 8), k * 40) for k in range(n))
def shirt(x, y, s=1): return g(path('M-34,-70 L-80,-40 L-62,0 L-44,-10 L-44,86 L44,86 L44,-10 L62,0 L80,-40 L34,-70 Q0,-44 -34,-70Z', '#8fc7ee') + thin(0, -54, 0, 86, INK, 3) + ''.join(circ(10, k, 6, '#fff') for k in (-34, -4, 26, 56)), x, y, s)
def tapeR(x, y, r=46): return circ(x, y, r, TAPE) + circ(x, y, r * .55, '#fff6e0') + path(f'M{x + r},{y} L{x + r},{y + r} L{x + r + 34},{y + r}', 'none', 8, '#d3bd6c')
def phone(x, y, t='30'): return rect(x - 42, y - 75, 84, 150, '#2a2f45', 12) + rect(x - 34, y - 60, 68, 120, '#e9f6ec', 4) + big(x, y + 10, t, 36)
def peg(x, y, rot=0): return g(rect(-70, -19, 140, 17, '#e6b566', 5) + rect(-70, 2, 140, 17, '#e6b566', 5) + circ(0, 0, 13, 'none'), x, y, 1, rot)
def crayon(x, y, c, rot=0, s=1): return g(rect(-50, -11, 84, 22, c, 3) + poly([(34, -11), (54, 0), (34, 11)], c), x, y, s, rot)
def mirror(x, y, w, h): return rect(x, y, w, h, '#a9794a', 20) + rect(x + 14, y + 14, w - 28, h - 28, '#d6ecf7', 12)
def table(y=430): return rect(-10, y - (10 if y == 0 else 0), 820, 640 - y, '#dcb47c', 0)
def knob(x1, y1, x2, y2, w, f=BONE): return uni([(L((x1, y1), (x2, y2)), w), (L((x1, y1), (x1, y1)), w * 1.75), (L((x2, y2), (x2, y2)), w * 1.75)], f, 3)
def armb(pts, c=(BONE, BONE, BONE), sk=SK, hrot=90, W=92, s=.62, muscle=None):  # arm with bones inside: shoulder, elbow, wrist
    (x0, y0), (x1, y1), (x2, y2) = pts
    b = uni([(L(*pts[:2]), W), (L(*pts[1:]), W * .8)], sk) + hand(x2, y2, s, hrot, sk, sleeve='none').replace(rect(-42, 40, 84, 50, 'none', 8), '')
    b += uni([(L(*pts[1:]), W * .8)], sk, 0) + (muscle or '')
    import math
    dx, dy = x2 - x1, y2 - y1; n = math.hypot(dx, dy); nx, ny = -dy / n * 11, dx / n * 11; ux, uy = dx / n, dy / n
    b += knob(x1 + nx + ux * 12, y1 + ny + uy * 12, x2 + nx, y2 + ny, 10, c[1]) + knob(x1 - nx + ux * 12, y1 - ny + uy * 12, x2 - nx, y2 - ny, 10, c[1])
    b += knob(x0, y0, x1 - (x1 - x0) * .05, y1 - (y1 - y0) * .05, 17, c[0])
    hb = ''.join(uni([(d, 9)], c[2], 2.5) for d in ('M-30,-50 L-40,-100', 'M-10,-54 L-13,-102', 'M10,-54 L14,-102', 'M28,-48 L40,-98', 'M-42,-119 L-43,-142', 'M-14,-119 L-14,-148', 'M15,-119 L16,-146', 'M42,-114 L43,-134', 'M-43,-154 L-44,-170', 'M-14,-162 L-14,-182', 'M16,-160 L16,-178', 'M44,-146 L45,-158', 'M-44,-182 L-44,-200', 'M-14,-196 L-14,-218', 'M16,-192 L16,-208', 'M45,-170 L46,-178', 'M-44,-62 L-66,-86', 'M-76,-97 L-100,-124'))
    hb += ''.join(circ(a, c_, 9, c[2]) for a, c_ in ((-24, -28), (-4, -32), (16, -28), (-14, -10), (8, -10)))
    return b + f'<g transform="translate({x2} {y2}) rotate({hrot}) scale({s})">{hb}</g>'
def crow(x, y, s=1, flip=1):
    b = path('M-60,10 L-190,70 L-170,90 L-40,50Z', '#23252f') + thin(0, 60, -8, 130, INK, 8) + thin(28, 58, 36, 130, INK, 8) + path('M-30,130 L14,130 M14,130 L60,130', 'none', 6)
    b += el(10, 10, 92, 54, '#3a3d4a', -18) + path('M-70,20 Q0,-50 60,-10 Q20,50 -110,60Z', '#23252f') + circ(88, -58, 38, '#3a3d4a') + path('M118,-76 L182,-52 L120,-40Z', '#1a1b22') + dot(98, -66, 7, '#fff') + dot(99, -66, 4)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def crowopen(x, y, s=1):
    w = path('M30,-10 Q120,-120 250,-90 L330,-40 L290,-36 L310,0 L262,-6 L270,34 L220,20 L214,62 L164,40 L140,80 L96,44 L50,60Z', '#23252f')
    b = w + f'<g transform="scale(-1 1)">{w}</g>' + path('M-26,60 L-44,170 L44,170 L26,60Z', '#23252f') + el(0, 20, 46, 78, '#3a3d4a') + circ(0, -76, 32, '#3a3d4a') + path('M-10,-100 L0,-146 L10,-100Z', '#1a1b22') + dot(-15, -84, 5, '#fff') + dot(15, -84, 5, '#fff')
    return g(b, x, y, s)
def cat(x, y, s=1):
    b = path('M-120,-60 Q-190,-90 -170,-170', 'none', 24) + path('M-120,-60 Q-190,-90 -170,-170', 'none', 16, '#e0a04e')
    b += ''.join(uni([(f'M{k},-40 L{k},40', 22)], '#e0a04e') for k in (-90, -55, 45, 80)) + el(-5, -70, 125, 52, '#e0a04e') + poly([(92, -150), (96, -205), (128, -168)], '#e0a04e') + poly([(150, -168), (184, -203), (186, -148)], '#e0a04e') + circ(138, -125, 52, '#e0a04e')
    b += dot(120, -134, 6) + dot(156, -134, 6) + poly([(132, -118), (146, -118), (139, -110)], '#c4605a') + ''.join(thin(139 + k * 24, -108 + j, 139 + k * 72, -112 + 2 * j, INK, 2) for k in (-1, 1) for j in (-5, 5))
    return g(b, x, y, s)
def sheet(x, y, w, h, t='', size=40): return rect(x, y, w, h, '#fff', 4) + (big(x + w / 2, y + h / 2 + size * .35, t, size) if t else '')
def ohand(x, y, s, c, flip=1, rot=0): return hand(x, y, s, rot, '#fff', flip=flip, sleeve='none').replace(INK, c).replace(rect(-42, 40, 84, 50, 'none', 8), '')
def cards(x, y, s=1): return ''.join(g(rect(-60, -80, 120, 160, TEAL, 10) + circ(0, 0, 26, '#8ed1c6'), x + k * 7, y - k * 6, s, k * 3) for k in range(4))
def tube(x, y, rot, w=150): return g(rect(-w / 2, -38, w, 76, '#efece2', 10) + ''.join(thin(-w / 2 + 14, k, w / 2 - 14, k, '#a5a294', 3) for k in (-22, -8, 8, 22)) + rect(-10, -40, 24, 80, TAPE, 2), x, y, 1, rot)
def banana(x, y): return el(x, y, 26, 15, '#fbeeb0') + dot(x - 5, y, 2.5) + dot(x + 5, y, 2.5)

# ---- opening, summary, flashcards
put('hook', hand(200, 440, 1.4, 0, thumb='in', tape=True), coin(480, 180, 52), shirt(660, 190, 1.1), g(path('M-100,20 A100,70 0 0 1 100,20Z', '#e6b05c') + dot(-30, -14, 6, '#b97e30') + dot(20, -24, 7, '#b97e30') + dot(50, 0, 5, '#b97e30'), 560, 430), q(385, 205), big(480, 262, 'a coin', 26), big(660, 325, 'a button', 26), big(560, 490, 'a piece of dosa', 26), big(200, 590, 'thumb taped down', 26))
put('summary', rect(20, 60, 240, 480, '#fff', 14), rect(280, 60, 240, 480, '#fff', 14), rect(540, 60, 240, 480, '#fff', 14), person(140, 470, .86), big(140, 520, 'names of parts', 26), hand(400, 330, .95, 0, thumb='in', tape=True), plate(400, 450, 190), big(400, 520, 'a taped thumb', 26),
    person(615, 440, .72, top='#e8593b', hair='bun', ra=[(46, -272), (115, -272), (192, -272)]), g(tube(0, 0, 0, 90), 696, 244, .72), big(660, 520, 'a straight arm', 26))
full = person(400, 585, 1.38, face='smile', la=[(-46, -272), (-84, -215), (-112, -160)], ra=[(46, -272), (84, -215), (112, -160)])
put('term.0', full, lab(560, 90, 'head', 448, 96, 32), lab(240, 240, 'arm', 284, 288, 32, 'end'), lab(600, 400, 'hand', 556, 366, 32), lab(240, 470, 'leg', 366, 470, 32, 'end'), lab(540, 560, 'foot', 450, 566, 32))
put('term.1', hand(400, 470, 1.75), lab(60, 120, 'thumb', 222, 250, 36), path('M318,58 L318,40 L486,40 L486,58', 'none', 4), big(620, 62, 'four fingers', 34))
put('term.2', armb([(180, 130), (330, 430), (560, 250)], hrot=52, W=100, s=.7), f'<circle cx="330" cy="425" r="78" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 10"/>', big(330, 560, 'the elbow is a joint', 34), lab(440, 110, 'bones', 245, 240, 34), lab(440, 110, 'bones', 440, 340, 34))
mus = lambda: uni([('M262,210 Q300,250 312,330', 62)], MUS, 3)
put('term.4', armb([(230, 150), (270, 440), (500, 300)], hrot=58, W=116, s=.7, muscle=uni([('M268,210 L290,330', 58)], MUS, 3)), lab(420, 150, 'muscle', 292, 250, 36), big(400, 570, 'Bend your arm and feel it get fat and hard.', 28))

# ---- cards
Y = lambda v: 590 + v * 1.45
put('expl.0', person(400, 590, 1.45, la=[(-46, -272), (-88, -215), (-120, -160)], ra=[(46, -272), (88, -215), (120, -160)]),
    lab(560, 90, 'head', 452, 92), lab(560, 165, 'neck', 414, 172), lab(240, 190, 'shoulder', 338, 190, a='end'), lab(200, 282, 'elbow', 272, 278, a='end'), lab(600, 318, 'wrist', 562, 336), lab(610, 385, 'hand', 578, 362),
    lab(200, 340, 'tummy', 378, 322, a='end'), lab(200, 408, 'hip', 354, 362, a='end'), lab(560, 450, 'knee', 438, 452), lab(560, 528, 'ankle', 442, 545), lab(240, 560, 'toes', 340, 572, a='end'))
put('expl.0.0', floor(500), uni([('M360,60 L370,360', 120), ('M368,360 L366,420', 84), ('M366,440 L540,462', 66), ('M352,450 L352,450', 74)], SK), path('M572,452 q14,2 18,14 M556,478 q6,8 4,16', 'none', 2.5), circ(372, 396, 15, '#a56a40'),
    lab(560, 300, 'ankle', 376, 394, 36), lab(190, 440, 'heel', 322, 458, 36, 'end'), lab(640, 420, 'toes', 562, 460, 36))
face = circ(400, 330, 210, SK) + circ(190, 330, 34, SK) + circ(610, 330, 34, SK) + path('M196,290 Q190,110 400,112 Q610,110 604,290 Q520,200 400,206 Q280,200 196,290Z', HAIR) + el(320, 310, 34, 24, '#fff') + dot(320, 310, 15) + el(480, 310, 34, 24, '#fff') + dot(480, 310, 15) + path('M400,325 Q372,388 384,392 L418,392', 'none', 5) + el(400, 448, 58, 30, '#7e2a2a') + el(400, 468, 32, 30, '#ee8f94')
put('expl.1', face, lab(40, 200, 'eyes see', 300, 304), lab(642, 440, 'ears hear', 616, 342), lab(14, 420, 'nose smells', 392, 380), lab(24, 560, 'tongue tastes', 392, 484), lab(610, 560, 'skin feels', 520, 460))
put('expl.1.0', uni([('M60,420 L600,420', 130)], SK), hand(590, 420, .95, 90, sleeve='none').replace(rect(-42, 40, 84, 50, 'none', 8), ''), uni([('M60,420 L600,420', 130)], SK, 0), uni([('M470,40 L390,190', 70), ('M396,180 L330,330', 34), ('M420,190 L400,232', 40), ('M440,180 L430,226', 40)], SK2), ''.join(path(f'M{330 - r},{352} A{r},{r * .5} 0 0 0 {330 + r},{352}', 'none', 4, RED) for r in (28, 46, 64)), big(220, 120, 'a light touch', 32), big(300, 555, 'The skin here feels the finger.', 32))
put('expl.2', floor(540), person(360, 570, 1.25, la=[(-46, -272), (-62, -330), (-26, -408)], ra=[(46, -272), (70, -340), (30, -408)], top='#e8a23b', legs=[[(-22, -160), (-50, -95), (-75, -24)], [(22, -160), (40, -95), (38, -22)]]).replace('M-43', 'M-43'), circ(364, 40, 30, RED), dashed([(400, 34), (560, 20), (700, 60)]),
    lab(520, 110, 'hands close', 404, 62), lab(520, 190, 'eyes watch', 382, 146), lab(70, 200, 'arms reach', 284, 158), lab(520, 470, 'legs take a step', 412, 450))
put('expl.2.0', table(470), person(340, 560, 1.35, top='#7c5ab8', hair='bun', ra=[(46, -272), (100, -215), (26, -300)], la=[(-46, -272), (-82, -215), (-60, -165)], face='open'), rect(-10, 470, 820, 140, '#dcb47c', 0), el(520, 510, 130, 34, STEEL), el(520, 506, 104, 24, '#e9edf3'), el(490, 498, 42, 17, '#fff'), el(560, 502, 42, 17, '#fff'), el(366, 150, 13, 9, '#fff'),
    lab(520, 70, 'eyes find the idli', 364, 100), lab(520, 170, 'fingers hold a piece', 384, 158), lab(530, 290, 'elbow bends', 482, 270), lab(40, 150, 'mouth chews', 330, 140), big(520, 580, 'idli on a plate', 26))
put('expl.3', pinch(330, 400, 1.5), grain(334, 394, -20, 1.5), barrow(210, 330, 300, 380, RED, 12), barrow(450, 530, 372, 440, RED, 12), big(130, 270, 'the finger', 30), big(130, 304, 'presses here', 30), big(600, 540, 'the thumb', 30), big(600, 574, 'presses here', 30), lab(24, 510, 'a grain of rice', 318, 400, 28))
bent = uni([('M400,90 L400,170', 84), ('M352,190 L352,270 L448,270 L448,190Z', 60), ('M318,210 L300,300', 32), ('M340,290 L336,360 Q332,400 356,414', 32), ('M376,300 L374,376 Q372,412 394,424', 32), ('M412,300 L414,372 Q414,408 432,416', 32), ('M450,290 L452,348 Q452,380 466,388', 30)], SK) + '<path d="M352,190 L352,270 L448,270 L448,190Z" fill="' + SK + '"/>' + rect(284, 218, 196, 42, TAPE, 5) + rect(350, 30, 100, 62, '#f28c28', 8)
put('expl.3.0', floor(540), bent, coin(400, 520, 60), lab(60, 200, 'thumb taped', 304, 240, 30), lab(530, 330, 'four fingers, all', 462, 350, 30), big(530, 366, 'bend the same way', 26, INK, 'start'), big(530, 530, 'a coin', 30, INK, 'start'))
def legb():
    b = uni([('M150,150 L430,190', 130), ('M430,190 L400,470', 104), ('M396,490 L520,520', 64)], SK)
    b += knob(160, 150, 412, 186, 24) + knob(418, 222, 396, 456, 18) + knob(442, 236, 418, 446, 8) + circ(470, 184, 20, BONE) + uni([('M392,496 L400,500', 26), ('M430,508 L505,522', 15)], BONE, 3)
    return b
put('expl.4', legb(), ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="12 9"/>' for x, y, r in ((156, 150, 56), (430, 200, 72), (400, 476, 46))), lab(60, 60, 'hip', 150, 94, 34), lab(560, 120, 'knee', 500, 168, 34), lab(150, 460, 'ankle', 352, 474, 34), lab(560, 330, 'bones', 416, 340, 34), lab(560, 330, 'bones', 330, 176, 34), big(400, 580, 'The red circles show three joints.', 30))
put('expl.4.0', armb([(70, 300), (330, 300), (560, 300)], hrot=90, W=110, s=.8), lab(40, 130, 'one long bone', 180, 290, 30), lab(330, 180, 'two thinner bones', 450, 286, 30), big(270, 470, 'elbow (a joint)', 30), thin(290, 438, 332, 318) + dot(332, 318, 6, RED), big(570, 500, 'wrist (a joint)', 30), thin(574, 468, 574, 318) + dot(574, 318, 6, RED), big(660, 130, 'small bones', 30), thin(670, 142, 664, 262), big(400, 575, 'Your arm has more than one bone.', 30))
put('expl.4.1', floor(530), thin(400, 40, 400, 530, INK, 3), person(130, 560, 1.15, top='#e8593b', hair='bun', ra=[(46, -272), (105, -272), (184, -272)]), tube(252, 247, 0, 80), banana(366, 238), person(560, 560, 1.15, top='#e8593b', hair='bun', ra=[(46, -272), (116, -226), (36, -302)], face='open'), banana(584, 210), big(200, 60, 'elbow straight', 32), big(600, 60, 'elbow bent', 32))
put('expl.5', armb([(200, 140), (240, 440), (500, 270)], hrot=54, W=124, s=.75, muscle=uni([('M244,190 L268,330', 58)], MUS, 3)), barrow(330, 420, 330, 330, RED, 12), lab(400, 90, 'muscle: short and fat', 262, 210, 32), lab(60, 560, 'elbow', 230, 448, 32), big(620, 420, 'the pull lifts these', 30), big(620, 456, 'two bones', 30), thin(560, 385, 440, 328))
put('expl.5.0', armb([(110, 230), (390, 300), (610, 340)], hrot=100, W=124, s=.75, muscle=uni([('M150,275 L300,314', 44)], MUS, 3)), thin(200, 448, 220, 300) + dot(220, 300, 6, RED) + big(50, 480, 'muscle at the back: short now', 30, INK, 'start'), barrow(460, 200, 540, 300, RED, 12), big(500, 110, 'the arm opens', 32), big(500, 148, 'out straight', 32), lab(560, 560, 'elbow', 384, 312, 32))
put('expl.6', ''.join(hand(x, 465, s, 0, c, lines=ln, sleeve=sl) for x, s, c, ln, sl in ((70, .36, SK3, 0, '#8fc7ee'), (190, .54, SK2, 0, '#e8593b'), (335, .72, SK, 0, '#3fae9f'), (510, .9, SK4, 0, '#f6c744'), (700, .84, SK3, 1, '#7c5ab8'))), big(400, 70, 'Four fingers and a thumb on each hand', 34), ''.join(big(x, 590, t, 26) for x, t in ((70, 'baby'), (190, 'child'), (335, 'aunt'), (510, 'father'), (700, 'grandmother'))))
chair = circ(0, -70, 66, 'none') + circ(0, -70, 8, INK) + circ(84, -22, 20, 'none') + path('M-44,-215 L-44,-120 L60,-120 L84,-40 L110,-30', 'none', 8)
def seated(x, y, s, sk, top, low, hc):
    b = uni([('M0,-140 L74,-136 L92,-50 L112,-46', 32)], low) + g(person(0, 0, 1, sk, top, low, legs=[[(-10, -160), (-8, -158), (-6, -156)], [(10, -160), (8, -158), (6, -156)]], ra=[(40, -272), (66, -215), (70, -165)], hc=hc), 0, 30) + chair
    return g(b, x, y, s)
put('expl.6.0', floor(540), person(120, 560, 1.25, SK2, '#4aa3df', '#3a3d4a'), person(270, 560, 1.15, SK3, '#e8593b', '#7ab648', hair='bun', hc='#d9d6d2', skirt=True, old=True), person(400, 560, .78, SK, '#f6c744', '#7c5ab8', hair='long', skirt=True), seated(580, 560, 1.2, SK4, '#3fae9f', '#4b57a5', HAIR))
pen = g(rect(-9, -130, 18, 120, '#4aa3df', 4) + poly([(-9, -10), (9, -10), (0, 10)], '#f4e3a1'), 0, 0, 1, 30)
dots = ''.join(circ(470 + 46 * k + 16 * (j % 2), 430 + 17 * (j // 2), 5, '#fff' if (k * 5 + j * 3) % 4 else INK) for k in range(6) for j in range(6))
put('expl.6.1', rect(20, 20, 370, 265, '#fff', 12), rect(410, 20, 370, 265, '#fff', 12), rect(215, 305, 370, 275, '#fff', 12),
    path('M120,210 q12,-24 24,0 t24,0 t24,0', 'none', 4), g(pen, 196, 206, .8), pinch(206, 176, .5, SK, -1), big(205, 262, 'writing, left hand', 26),
    ''.join(circ(470 + 42 * k + 14 * (j % 2), 180 + 15 * (j // 2), 5, INK if (k * 5 + j * 3) % 4 else '#fff') for k in range(6) for j in range(6)), uni([('M700,60 L650,110', 60), ('M640,100 L596,186', 24), ('M664,112 L636,160', 26)], SK2), big(595, 262, 'reading raised dots', 26),
    hand(330, 475, .5, 25, SK3), hand(470, 475, .5, -25, SK3, flip=-1), big(400, 568, 'sign language', 26))
RB, BB, YB = '#f2938a', '#8fc7ee', '#f6d868'
wing = path('M70,420 Q90,350 200,370 L420,352 L560,380 L760,440 L690,446 L730,490 L640,478 L660,530 L560,500 L550,556 L470,508 L440,562 L370,506 L330,556 L270,500 L220,540 L180,480 L100,490Z', '#3a3d4a') + knob(100, 420, 250, 430, 15, RB) + knob(268, 420, 480, 388, 9, BB) + knob(266, 444, 482, 410, 9, BB) + uni([('M505,396 L590,404', 12), ('M604,408 L650,420', 10)], YB, 3) + circ(494, 396, 9, YB)
put('expl.7', armb([(90, 190), (290, 190), (500, 190)], (RB, BB, YB), hrot=90, W=90, s=.72), wing, big(150, 60, 'one long bone', 27), thin(170, 72, 190, 176), big(415, 60, 'two thinner bones', 27), thin(410, 72, 400, 170), big(660, 60, 'hand bones', 27), thin(630, 72, 590, 170), big(50, 292, 'your arm', 30, INK, 'start'), big(50, 585, "a crow's wing", 30, INK, 'start'), big(740, 590, 'not to scale', 23, INK, 'end'))
def ant():
    b = ''
    for n, (x0, p) in enumerate(((350, [(250, 180), (190, 90)]), (400, [(390, 150), (350, 50)]), (440, [(520, 160), (600, 70)]))):
        b += path(L((x0, 290), *p), 'none', 11) + path(L((x0, 310), *[(x, 600 - y) for x, y in p]), 'none', 11)
    b += path('M235,275 L170,215 L80,235 M235,325 L170,385 L80,365', 'none', 8) + el(590, 300, 110, 72, '#5b3a2a') + circ(465, 300, 20, '#5b3a2a') + el(390, 300, 66, 42, '#6b4a3a') + el(265, 300, 62, 54, '#5b3a2a') + dot(240, 262, 9) + dot(240, 338, 9) + path('M206,285 L180,296 L204,300 M206,315 L180,304', 'none', 5)
    return b
put('expl.7.0', ant(), *(circ(x, y, 23, '#fff') + big(x, y + 10, str(k), 28) for k, x, y in ((1, 180, 74), (2, 346, 36), (3, 616, 54), (4, 180, 526), (5, 346, 560), (6, 616, 546))), big(60, 180, 'feelers', 32), thin(80, 192, 100, 226), thin(50, 192, 76, 352), big(690, 190, 'six legs', 32))
put('expl.8', floor(530), person(400, 560, 1.3, SK, '#c2306d', '#e8a23b', la=[(-46, -272), (-116, -272), (-170, -320)], ra=[(46, -272), (116, -272), (170, -320)], hair='bun', legs=[[(-22, -160), (-80, -110), (-60, -24)], [(22, -160), (80, -110), (60, -24)]]), uni([('M492,455 L480,520', 24)], '#c9ced8'), uni([('M478,532 L498,542', 28)], '#8a5433'), lab(590, 430, 'artificial leg', 492, 470, 30), lab(590, 585, 'rubber foot', 500, 542, 30))
bb = lambda x, y, s: g(path('M-60,-20 Q-70,-60 -30,-60 L90,-50 Q120,-30 90,-4 L-30,6 Q-56,6 -60,-20Z', '#f6c744') + uni([('M90,-40 L150,-62', 24), ('M90,-16 L150,-4', 24), ('M-10,-50 L30,-96', 20)], SK) + circ(-86, -34, 48, SK) + path('M-132,-44 Q-120,-88 -76,-82 Q-100,-70 -132,-44Z', HAIR) + path('M-104,-30 q8,6 14,0 M-78,-30 q8,6 14,0 M-94,-10 q8,6 16,0', 'none', 3), x, y, s)
put('expl.9', floor(520), bb(220, 500, 1.25), person(590, 550, 1.3, SK, '#4aa3df', '#3a3d4a'), big(210, 300, 'about 300 bones', 32), big(330, 90, '206 bones', 32), thin(414, 84, 520, 110), big(240, 580, 'a new baby', 30), big(590, 590, 'a grown-up', 30).replace('590" y="590', '710" y="590'))
put('expl.9.0', thin(400, 30, 400, 570, INK, 3), uni([('M190,210 L190,390', 34)], BONE), uni([('M170,130 L210,130', 44)], BONE), uni([('M166,470 L214,470', 46)], BONE), rect(160, 164, 60, 22, '#8fc7ee', 6), rect(160, 410, 60, 24, '#8fc7ee', 6), uni([('M590,130 L590,470', 44), ('M566,110 L614,110', 62), ('M562,490 L618,490', 64)], BONE), big(190, 60, 'a young child', 32), big(600, 60, 'a grown-up', 32), lab(262, 180, 'cartilage', 214, 176, 27), lab(262, 424, 'cartilage', 214, 422, 27), lab(262, 300, 'bone', 202, 300, 27), big(190, 560, 'three pieces', 30), big(600, 575, 'one long bone', 30))

put('expl.11', floor(510), el(130, 490, 120, 26, '#4a4f66'), el(130, 482, 104, 18, '#6b6f86'), big(130, 560, 'hot tawa', 30),
    uni([('M500,420 L340,420 L190,330', 62)], SK), hand(196, 334, .62, -58, SK, flip=-1, sleeve='none').replace(rect(-42, 40, 84, 50, 'none', 8), ''), uni([('M500,420 L340,420 L196,334', 62)], SK, 0),
    *(rect(580, 190 + 40 * k, 70, 32, BONE, 8) for k in range(8)), rect(606, 160, 18, 350, '#f6c744', 6), el(615, 110, 90, 62, '#f4a6b8'), path('M560,100 q20,-20 40,0 t40,0 t30,0 M570,130 q20,-16 40,0 t40,0', 'none', 3),
    barrow(250, 352, 352, 410, '#e8902a', 9), barrow(352, 408, 596, 408, '#e8902a', 9), barrow(596, 436, 352, 436, TEAL, 9), barrow(612, 330, 612, 200, '#7c5ab8', 9),
    *(circ(x, y, 22, '#fff') + big(x, y + 10, t, 28) for x, y, t in ((440, 366, '1'), (440, 478, '2'), (540, 260, '3'))), big(790, 90, 'brain', 30, INK, 'end'), big(770, 360, 'spine', 30, INK, 'end'),
    big(30, 50, '1  message to the spine', 27, INK, 'start'), big(30, 90, '2  message back: pull away', 27, INK, 'start'), big(30, 130, '3  then the brain gets the news', 27, INK, 'start'))

# ---- things needed
put('flow.a1', mirror(230, 50, 340, 490), thin(290, 180, 380, 90, '#fff', 10), thin(300, 250, 440, 110, '#fff', 8))
put('flow.a2', table(0), *(g(rect(-130, -90, 260, 180, '#efece2', 3) + ''.join(thin(-110, k, 110, k, '#a5a294', 4) for k in range(-50, 80, 20)) + big(0, -62, 'NEWS', 26), 220 + 50 * k, 190 + 46 * k, 1, -8 + 8 * k) for k in range(3)), tapeR(630, 170, 60), el(590, 440, 140, 60, STEEL), el(590, 436, 110, 44, '#e9edf3'), banana(560, 430), banana(624, 436))
put('flow.a3', sheet(40, 60, 200, 250, '1', 90), sheet(290, 60, 200, 250, '2', 90), sheet(540, 60, 220, 250, 'MANY', 54), mirror(80, 350, 170, 220), *(sheet(320 + 110 * (k % 2), 370 + 62 * (k // 2), 96, 44) for k in range(6)), g(rect(-100, -12, 170, 24, '#f6c744', 2) + poly([(70, -12), (106, 0), (70, 12)], '#f0d9b0'), 660, 460, 1, -35))
put('flow.a4', table(0), sheet(70, 50, 660, 380), *(crayon(150 + 125 * k, 505, c, -12 + 7 * k, 1.1) for k, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#7c5ab8'))))
put('flow.e1', table(0), tapeR(130, 150, 62), plate(390, 160, 290), bowl(660, 130, 170), coin(190, 430, 60), shirt(540, 420, 1.6))
put('flow.e2', table(0), bowl(210, 250, 290, beans=10), bowl(560, 250, 290), phone(390, 480))
put('flow.c1', table(0), bowl(150, 90, 190, beans=5), bowl(400, 90, 190), tapeR(630, 110, 52), g(rect(-110, -12, 220, 24, '#ecc98f', 12), 150, 280, 1, -6), g(rect(-110, -12, 220, 24, '#ecc98f', 12), 150, 330, 1, 5), peg(420, 300, -10), rect(560, 250, 200, 70, '#d9b98a', 4), *(el(120 + 60 * k, 470, 38, 26, 'none').replace('fill="none"', 'fill="none" style="stroke:#d6392c;stroke-width:8"') for k in range(3)), uni([('M460,480 L640,480', 14), ('M680,480 L700,480', 50)], STEEL))

# ---- steps
put('setup.a1.2', floor(520), person(300, 560, 1.3, top='#e8593b', hair='bun'), uni([('M800,330 L600,410', 70), ('M590,405 L390,440', 26), ('M600,430 L560,446', 30), ('M606,450 L574,464', 28)], SK2), big(560, 120, 'What does this', 34), big(560, 162, 'part help you do?', 34))
girl = dict(top='#e8593b', hair='bun')
put('setup.a2.0', person(190, 590, 1.35, ra=[(46, -272), (130, -272), (230, -272)], **girl), tube(385, 223, 0, 190), uni([('M800,60 L560,130', 56), ('M560,130 L440,190', 28), ('M570,140 L470,196', 26)], SK2), uni([('M800,430 L560,330', 56), ('M560,330 L420,262', 28)], SK2), big(560, 560, 'the elbow is inside the tube', 30))
put('setup.a2.1', floor(480), person(200, 560, 1.25, sit=True, ra=[(46, -272), (126, -250), (220, -226)], la=[(-46, -272), (-80, -215), (-50, -165)], **girl), tube(365, 250, 13, 130), el(610, 500, 120, 32, STEEL), el(610, 496, 94, 22, '#e9edf3'), banana(580, 492), banana(642, 494), q(330, 110, 90))
put('setup.a2.2', floor(480), person(200, 560, 1.25, sit=True, ra=[(46, -272), (130, -272), (226, -272)], la=[(-46, -272), (-80, -215), (-50, -165)], **girl), tube(375, 220, 0, 130), banana(494, 206), big(590, 380, 'only this hand', 32), thin(580, 350, 505, 240))
put('setup.a2.3', floor(500), person(300, 560, 1.3, ra=[(46, -272), (80, -205), (130, -165)], la=[(-46, -272), (-40, -196), (62, -200)], **girl), tube(640, 530, 8, 170), lab(480, 220, 'feel your elbow', 404, 292, 32))
put('setup.a3.2', floor(480), cat(170, 480, .9), crow(435, 415, .75), person(690, 570, 1.1, top='#3fae9f'))
put('setup.a4.2', table(0), hand(250, 430, 1.5, 0, SK2, lines=True), hand(560, 430, 1.0, 0, SK, flip=-1, sleeve='#e8593b'))
put('setup.e1.0', floor(0), plate(170, 190, 260), bowl(390, 180, 130), coin(400, 440, 56), shirt(660, 210, 1.35), *(circ(x, y, 30, '#fff') + big(x, y + 12, t, 34) for x, y, t in ((170, 90, '1'), (400, 350, '2'), (660, 70, '3'))), big(240, 300, 'rice into the bowl', 30), big(400, 530, 'a coin on the floor', 30), big(660, 380, 'a button', 30))
put('setup.e1.1', hand(190, 440, 1.4, 0, thumb='in', tape=True), plate(560, 110, 230), coin(520, 300, 46), shirt(540, 480, .95), q(740, 135), q(740, 325), q(740, 505))
put('setup.e1.2', floor(470), hand(250, 110, .95, 180, flip=-1), plate(230, 430, 260), bowl(500, 410, 180), coin(700, 510, 40), big(560, 120, 'thumb free', 36))
put('setup.e1.3', hand(400, 490, 1.75, 0, thumb='in', tape=True), lab(70, 130, 'thumb', 300, 292, 32), lab(560, 480, 'tape, not tight', 470, 366, 32))
put('setup.e1.4', floor(430), hand(230, 110, .95, 180, thumb='in', tape=True, flip=-1), plate(230, 420, 260), coin(480, 510, 44), shirt(670, 400, 1.1), big(560, 120, 'thumb taped', 36))
put('setup.e1.5', table(400), hand(300, 90, .95, 180, flip=-1), el(330, 480, 120, 46, STEEL), el(330, 476, 94, 33, '#e9edf3'), grain(330, 476), path('M560,500 q30,-50 70,-10 t70,0', 'none', 26, TAPE), big(630, 560, 'the tape is off', 28), big(560, 130, 'one grain', 36))
for k, fl, t in ((1, 1, 'the hand you write with'), (2, -1, 'your other hand')):
    hx = 400
    put(f'setup.e2.{k}', table(330), bowl(210, 400, 260, beans=10), bowl(590, 400, 260), pinch(hx, 290, .8, flip=fl), bean(hx, 290), phone(70 if fl > 0 else 730, 130), big(400 if 1 else 0, 580, t, 34))
put('setup.e2.3', table(0), sheet(60, 50, 680, 500), *(thin(60, 50 + 100 * k, 740, 50 + 100 * k) for k in range(1, 5)), *(thin(x, 50, x, 550) for x in (230, 400, 560)), big(145, 110, 'Person', 28), big(315, 110, 'Right hand', 26), big(480, 110, 'Left hand', 26), big(650, 94, 'Writes', 26), big(650, 126, 'with', 26))
put('setup.p1.1', sheet(90, 50, 620, 500), big(400, 115, 'My hands can…', 42), *(rect(125 + 190 * k, 170, 170, 220, '#fdf3da', 8) + big(210 + 190 * k, 295, str(k + 1), 50, '#b9a77c') + thin(135 + 190 * k, 450, 285 + 190 * k, 450, '#b9a77c') for k in range(3)))
put('setup.p1.2', sheet(90, 30, 620, 550), big(400, 90, 'Same and different', 40), person(290, 480, .82, **girl), person(500, 480, .9, SK2, '#4aa3df', '#3a3d4a', hair='long', skirt=True), thin(150, 515, 650, 515, '#b9a77c'), thin(150, 552, 650, 552, '#b9a77c'))
put('setup.c1.0', table(380), hand(220, 90, .95, 180, thumb='in', tape=True, flip=-1), bowl(270, 430, 230, beans=5), bowl(600, 430, 230), big(560, 120, 'thumb taped', 34), dashed([(380, 400), (440, 340), (500, 400)]), big(270, 570, 'five beans', 30), big(600, 570, 'empty bowl', 30))
put('setup.c1.1', g(rect(-110, -12, 220, 24, '#ecc98f', 12), 160, 90, 1, -5), g(rect(-110, -12, 220, 24, '#ecc98f', 12), 160, 130, 1, 4), big(160, 195, 'sticks', 30), peg(410, 110, 8), big(410, 195, 'clothes peg', 30), rect(570, 80, 190, 64, '#d9b98a', 4), big(665, 195, 'strip of card', 30), *(el(90 + 60 * k, 360, 38, 26, 'none').replace('fill="none"', 'fill="none" style="stroke:#d6392c;stroke-width:8"') for k in range(3)), big(150, 455, 'rubber bands', 30), tapeR(390, 350, 54), big(400, 455, 'tape', 30), uni([('M560,360 L690,360', 14), ('M720,360 L735,360', 46)], STEEL), big(650, 455, 'spoon', 30))
put('setup.c1.2', table(380), hand(270, 90, .95, 180, flip=-1), bowl(270, 430, 230, beans=5), bowl(600, 430, 230), big(560, 120, 'no tape, no tool', 34))
put('setup.g1.1', floor(440), person(150, 520, 1.1, SK2, '#7c5ab8', '#3a3d4a', hair='bun', hc='#d9d6d2', old=True, sit=True, ra=[(46, -272), (80, -215), (40, -200)], la=[(-46, -272), (-80, -215), (-40, -200)]), rect(110, 250, 84, 62, '#fff', 4), thin(122, 268, 180, 268, '#a5a294'), thin(122, 284, 180, 284, '#a5a294'), person(440, 540, .9, sit=True, **girl), person(660, 540, .9, SK2, '#4aa3df', '#3a3d4a', sit=True), q(440, 130), q(660, 130), big(150, 575, 'reads the clue', 28), big(550, 585, 'touch the part, say its name', 28))
put('setup.g1.2', table(0), bowl(400, 230, 360, beans=8), big(400, 500, 'How many beans?', 42))
put('setup.g2.0', floor(200), cards(400, 390, 1.1), big(400, 110, 'an open floor, nothing to trip on', 34))
put('setup.g2.2', crowopen(400, 300, 1.1), q(690, 130, 100))
put('story.3', rect(0, 0, 800, 600, '#c9976a', 0), path('M-10,560 Q150,470 270,500 T420,470', 'none', 20, '#fff'), pinch(420, 300, 1.25, SK, sleeve='#c2306d'), ''.join(dot(418 + (k * 7) % 11 - 5, 330 + 9 * k, 4, '#fff') for k in range(16)), big(0, -50, ''))
loop = ''.join(f'<ellipse cx="250" cy="330" rx="46" ry="105" fill="none" stroke="#fff" stroke-width="11" transform="rotate({a} 250 330) translate(0 -105)"/>' for a in range(0, 360, 45))
put('spot.0', rect(0, 0, 800, 600, '#a9744c', 0), loop, *(dot(250 + 70 * i, 330 + 70 * j, 7, '#fff') for i in (-3, 3) for j in (-3, -1, 1, 3)), path('M420,540 Q470,500 520,500', 'none', 11, '#fff'), pinch(520, 360, 1.1, SK2, sleeve='#7ab648'), ''.join(dot(518 + (k * 7) % 9 - 4, 388 + 9 * k, 4, '#fff') for k in range(12)))

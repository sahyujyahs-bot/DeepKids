"""Drawings for the lesson "Air around us" (level 1). python3 rw_air-around-us_l1.py <out dir> writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, leaf
from l45_h4 import rect, path, dashed, thin, sun, sc
from l5_two_strands import big
SKIN, SKIN2, OR, BL, PU, WOOD, AIR, RED, PAPER, HAIR = '#b87848', '#8d5a3a', '#f39a3c', '#5b8fd6', '#6b5b8f', '#d6a25a', '#5aa9e6', '#d8392b', '#fffdf5', '#2b2240'
WIND = '#2f7fd0'
out = {}
def put(k, b, bg='#f3ead6'): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def tube(pts, w, col): 
    p = ' '.join(f'{x},{y}' for x, y in pts); s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<polyline points="{p}" {s} stroke="{INK}" stroke-width="{w + 8}"/><polyline points="{p}" {s} stroke="{col}" stroke-width="{w}"/>'
def arr(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 3.2; bx, by = x2 - h * .8 * math.cos(a), y2 - h * .8 * math.sin(a)
    q = [(round(x2, 1), round(y2, 1))] + [(round(x2 - h * math.cos(a + t), 1), round(y2 - h * math.sin(a + t), 1)) for t in (.5, -.5)]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x},{y}" for x, y in q)}" fill="{col}"/>'
def carr(d, tip, deg, col=RED, w=7):
    a = math.radians(deg); h = 24; x, y = tip
    q = [(x + h * .6 * math.cos(a), y + h * .6 * math.sin(a))] + [(x - h * .5 * math.cos(a) + s * 13 * math.sin(a), y - h * .5 * math.sin(a) - s * 13 * math.cos(a)) for s in (1, -1)]
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in q)}" fill="{col}"/>'
def air(boxes, seed=1, r=7):
    random.seed(seed); b = ''
    for x, y, w, h, n in boxes:
        L = []
        for _ in range(n * 40):
            if len(L) == n: break
            p = (x + random.random() * w, y + random.random() * h)
            if all(math.dist(p, q) > r * 3.4 for q in L): L.append(p)
        b += ''.join(dot(round(a), round(c), r, AIR) for a, c in L)
    return b
def q(x, y, s=110, col=RED): return big(x, y, '?', s, col)
def head(x, y, r=52, skin=SKIN, closed=False, bun=True, mouth='smile'):
    b = (circ(x + r, y - r * .25, r * .3, HAIR) if bun else '') + circ(x, y, r, skin)
    b += f'<path d="M{x - r},{y - 4} A{r},{r} 0 0 1 {x + r},{y - 4} Q{x},{y - r * .75} {x - r},{y - 4}Z" fill="{HAIR}" stroke="{INK}" stroke-width="4"/>'
    for s in (-1, 1): b += path(f'M{x + s * r * .38 - 9},{y + 4} q9,8 18,0', w=4) if closed else dot(x + s * r * .38, y + 4, 6)
    return b + (path(f'M{x - 14},{y + r * .45} q14,12 28,0', w=4) if mouth == 'smile' else circ(x, y + r * .5, 7, '#7a2f2f') if mouth == 'o' else thin(x - 10, y + r * .5, x + 10, y + r * .5, INK, 4))
def kid(x, y, arms, skin=SKIN, top=OR, legs='stand', s=1, **k):
    """x, y is the neck; arms: a list of points from each shoulder to the hand, measured from the neck"""
    b = ''
    if legs == 'stand': b += tube([(-22, 150), (-24, 270)], 24, PU) + tube([(22, 150), (24, 270)], 24, PU)
    if legs == 'walk': b += tube([(-10, 150), (-50, 265)], 24, PU) + tube([(10, 150), (55, 262)], 24, PU)
    if legs == 'sit': b += tube([(-20, 150), (-85, 168), (10, 185)], 28, PU) + tube([(20, 150), (85, 168), (-10, 185)], 28, PU)
    b += rect(-46, 8, 92, 150, top, 30)
    for A in arms: b += tube(A, 20, top) + circ(A[-1][0], A[-1][1], 15, skin)
    return sc(b + head(0, -42, 52, skin, **k), x, y, s)
def side(x, y, s=1, skin=SKIN, closed=False, mouth='', top=OR):
    """a face seen from the side, looking right; x, y the middle of the head"""
    b = path('M-60,110 L-60,60 L30,60 L30,110', skin) + path('M-170,230 Q-160,110 -60,105 L30,105 Q110,120 120,230Z', top)
    b += circ(0, 0, 100, skin) + path('M92,-18 L122,22 L94,34', skin) + f'<path d="M93,-16 L94,32" stroke="{skin}" stroke-width="8"/>'
    b += path('M78,-64 A100,100 0 1 0 -50,86 Q-40,20 -20,-20 Q30,-30 78,-64Z', HAIR) + circ(-98, 30, 30, HAIR) + el(-22, 16, 13, 20, skin)
    b += path('M50,-4 q12,9 24,0', w=5) if closed else dot(62, -6, 8)
    return sc(b + (circ(88, 58, 9, '#7a2f2f') if mouth == 'o' else path('M50,60 q16,10 32,0', w=5)), x, y, s)
def hand(x, y, rot=0, s=1, skin=SKIN, top=OR):
    """a hand reaching right, fingertips at x, y"""
    b = rect(-190, -32, 90, 64, top, 10) + rect(-112, -22, 40, 44, skin, 8) + el(-52, 0, 40, 34, skin) + ''.join(tube([(-30, -21 + 14 * n), (-4 if n in (1, 2) else -12, -21 + 14 * n)], 9, skin) for n in range(4)) + tube([(-62, -24), (-32, -40)], 11, skin)
    return g(b, x, y, s, rot)
def flat(x, y, s=1, twist=False, rot=0):
    """a flat plastic bag with two handles, x, y the middle"""
    b = path('M-70,-90 L70,-90 L78,110 L-78,110Z', '#e4eef5') + thin(-40, -50, -20, 60, '#9fb3c6') + thin(30, -60, 12, 30, '#9fb3c6') + thin(-10, 20, 40, 80, '#9fb3c6')
    b += (path('M-14,-90 L-8,-130 L8,-130 L14,-90Z', '#e4eef5') + thin(-10, -104, 10, -98) + thin(-9, -118, 9, -112)) if twist else path('M-52,-90 L-52,-140 Q-34,-160 -16,-140 L-16,-90', 'none') + path('M16,-90 L16,-140 Q34,-160 52,-140 L52,-90', 'none')
    return g(b, x, y, s, rot)
def fat(x, y, s=1, dots=True, rot=0):
    b = path('M-16,-100 Q-120,-90 -118,20 Q-112,120 0,120 Q112,120 118,20 Q120,-90 16,-100 L10,-140 L-10,-140Z', '#e4eef5') + thin(-13, -112, 13, -106) + thin(-11, -126, 11, -120) + path('M-90,-20 Q-88,-50 -66,-66', w=6, col='#fff')
    return g(b + (air([(-80, -60, 160, 150, 16)], 4) if dots else ''), x, y, s, rot)
def bed(x, y, s=1):
    return sc(rect(0, 0, 24, 110, WOOD) + rect(236, 0, 24, 110, WOOD) + rect(-10, -14, 280, 26, WOOD) + rect(-4, -52, 268, 40, '#3fa79a', 12) + rect(6, -76, 70, 34, '#fff', 14), x, y, s)
def bucket(x, y, s=1, f=BL): return sc(path('M-60,-66 Q0,-150 60,-66', w=5) + path('M-60,-60 L-44,70 L44,70 L60,-60Z', f) + el(0, -60, 60, 15, '#35609c'), x, y, s)
def notebook(x, y, s=1, rot=0): return g(rect(-50, -66, 100, 132, PAPER, 8) + rect(-50, -66, 18, 132, PU, 6) + ''.join(thin(-20, k, 36, k, '#9fb3c6') for k in (-36, -12, 12, 36)), x, y, s, rot)
def straw(x1, y1, x2, y2): return tube([(x1, y1), (x2, y2)], 11, '#f3b6cf')
def boat(x, y, s=1, sail=False): return sc((thin(0, -40, 0, -150, INK, 6) + poly([(4, -148), (4, -60), (66, -62)], '#fff') if sail else '') + poly([(0, -62), (44, 0), (-44, 0)], '#fff') + poly([(-92, -28), (-40, 0), (40, 0), (92, -28), (56, 32), (-56, 32)], PAPER), x, y, s)
def tray(x, y, w=560): return path(f'M{x - w / 2},{y} L{x + w / 2},{y} L{x + w / 2 - 50},{y + 74} L{x - w / 2 + 50},{y + 74}Z', '#c6ccd8') + el(x, y, w / 2, 34, '#dfe4ec') + el(x, y + 3, w / 2 - 22, 25, '#8fc7ee')
def paper(x, y, w, h): return rect(x, y, w, h, PAPER, 6)
def table(y, f='#dcc194'): return f'<rect x="-5" y="{y}" width="810" height="{605 - y}" fill="{f}" stroke="{INK}" stroke-width="4"/>'
def wav(x, y, L=120, col=WIND, d=1): return carr(f'M{x},{y} q{d * L / 4},-16 {d * L / 2},0 t{d * L / 2},0', (x + d * L, y), 20 if d > 0 else 160, col, 6)
def cotton(x, y, s=1): return sc(circ(-16, 4, 18, '#fff') + circ(16, 4, 18, '#fff') + circ(0, -10, 20, '#fff') + dot(0, 6, 15, '#fff'), x, y, s)
def grid(x, y, cols, rowh, heads, rows, size=24):
    W_ = sum(cols); b = rect(x, y, W_, rowh * (len(rows) + 1), PAPER, 6) + f'<rect x="{x + 2}" y="{y + 2}" width="{W_ - 4}" height="{rowh - 2}" fill="#f6dfa8"/>'
    for n in range(1, len(rows) + 1): b += thin(x, y + rowh * n, x + W_, y + rowh * n)
    cx = x
    for c, h in zip(cols, heads):
        b += big(cx + c / 2, y + rowh / 2 + 8, h, size) + (thin(cx, y, cx, y + rowh * (len(rows) + 1)) if cx > x else ''); cx += c
    return b + ''.join(big(x + 14, y + rowh * (n + 1) + rowh / 2 + 8, r, size, INK, 'start') for n, r in enumerate(rows))
def fanb(x, y): return thin(x, 0, x, y, INK, 6) + el(x - 76, y, 66, 12, '#c6ccd8') + el(x + 76, y, 66, 12, '#c6ccd8') + circ(x, y, 18, '#9aa4ba')
half = thin(400, 20, 400, 580, INK, 4)

# the opening, the summary and the word cards
put('hook', half + fanb(200, 90) + big(200, 150, 'fan off', 26) + kid(200, 300, [[(-46, 34), (-66, 90), (-44, 140)], [(46, 34), (66, 90), (44, 140)]], legs='sit', closed=True, mouth='flat') + big(200, 560, 'sitting still', 30)
    + kid(560, 300, [[(-46, 34), (-66, 90), (-44, 140)], [(46, 34), (118, 30), (104, -36)]], legs='sit', mouth='flat') + carr('M640,200 q50,30 36,80', (674, 290), 105) + carr('M676,280 q14,-50 -30,-80', (640, 196), 215) + q(480, 200) + big(590, 560, 'waving a hand', 30))
put('intro', ''.join(rect(18 + n * 260, 70, 244, 400, PAPER, 14) + big(140 + n * 260, 530, t, 34) + q(140 + n * 260, 170, 90) for n, t in enumerate(('catch it?', 'feel it?', 'push with it?')))
    + flat(140, 360, .85) + sc(rect(-26, -6, 52, 50, SKIN, 16) + ''.join(tube([(-20 + 13 * n, 0), (-22 + 15 * n, -36)], 8, SKIN) for n in range(4)) + tube([(24, 22), (44, 4)], 9, SKIN), 400, 320, 2) + straw(730, 220, 660, 350) + el(630, 400, 32, 18, RED))
put('summary', table(470) + bed(40, 400, 1.15) + kid(560, 250, [[(-46, 34), (-110, 76), (-150, 50)], [(46, 34), (66, 90), (60, 140)]], mouth='flat') + flat(390, 380, .6) + q(220, 250))
put('term.0', table(480) + circ(520, 340, 140, '#fff') + poly([(520, 290), (568, 325), (550, 380), (490, 380), (472, 325)], INK) + ''.join(thin(520 + a, 340 + b, 520 + c, 340 + d, INK, 5) for a, b, c, d in ((0, -50, 0, -138), (48, -15, 132, -42), (30, 40, 84, 110), (-30, 40, -84, 110), (-48, -15, -132, -42)))
    + rect(150, 250, 70, 220, '#5b8fd6', 10) + rect(176, 130, 18, 130, '#c6ccd8', 4) + rect(125, 110, 120, 26, INK, 10) + rect(130, 462, 110, 20, INK, 6) + path('M220,430 Q300,470 330,380 L376,352', w=10) + arr(262, 360, 336, 320, WIND) + big(290, 290, 'air', 34, WIND) + big(185, 560, 'pump', 32) + big(520, 560, 'football', 32))
put('term.1', table(470) + side(150, 300, .9) + rect(600, 410, 170, 24, WOOD) + rect(620, 434, 18, 80, WOOD) + rect(736, 434, 18, 80, WOOD) + path('M650,340 L720,340 L712,408 L658,408Z', RED) + path('M718,356 q34,8 -4,38', w=7) + dashed([(290, 290), (630, 360)], '#8a8f9c', 5) + big(450, 230, 'air is here,', 32, WIND) + big(450, 270, 'but we can’t see it', 32, WIND))

# the cards
room = rect(40, 40, 720, 470, '#fbf1d3', 6) + table(510) + rect(560, 150, 170, 360, '#a8733c') + rect(576, 166, 138, 328, '#5d3c22', 4) + thin(576, 280, 714, 280, INK, 5) + thin(576, 390, 714, 390, INK, 5) + bed(80, 400, 1.05) + bucket(460, 440)
put('expl.0', room + air([(60, 60, 680, 60, 24), (60, 130, 480, 170, 28), (110, 426, 205, 70, 9), (590, 180, 110, 90, 6), (590, 295, 110, 82, 6), (590, 405, 110, 80, 6), (424, 400, 72, 96, 6), (370, 320, 30, 170, 5)], 3) + big(200, 556, 'under the bed', 26) + big(440, 556, 'in the bucket', 26) + big(672, 556, 'in the cupboard', 26) + ''.join(arr(x, 530, x, 512, INK, 4) for x in (215, 460, 655)))
def bottle(x, full):
    o = f'M{x - 26},170 L{x - 26},210 Q{x - 76},236 {x - 76},290 L{x - 76},470 Q{x - 76},490 {x - 56},490 L{x + 56},490 Q{x + 76},490 {x + 76},470 L{x + 76},290 Q{x + 76},236 {x + 26},210 L{x + 26},170'
    return (path(o + 'Z', '#6db7ea') if full else path(o, '#eaf4fa') + air([(x - 58, 290, 116, 180, 16), (x - 14, 180, 28, 70, 3)], 7)) + el(x, 170, 26, 7, '#fff')
put('expl.0.0', table(488) + bottle(210, True) + bottle(590, False) + arr(330, 340, 460, 340) + big(395, 310, 'drink it', 30) + big(210, 100, 'full of water', 34) + big(590, 60, 'looks empty,', 34) + big(590, 104, 'but it’s full of air', 34, WIND))
put('expl.1', fat(400, 320, 1.5) + hand(222, 340) + g(hand(0, 0), 578, 340, 1, 180) + arr(300, 340, 232, 340, WIND) + arr(500, 340, 568, 340, WIND) + big(400, 60, 'the air inside pushes back', 34, WIND) + big(400, 570, 'blue dots: air', 32, WIND) + big(110, 440, 'press', 32) + big(690, 440, 'press', 32))
put('expl.1.0', half + flat(200, 320, 1.15, True) + fat(600, 310, 1.25) + big(200, 540, 'hardly any air in it', 32) + big(600, 540, 'full of air', 32))
put('expl.2', table(470) + side(130, 330, .8) + rect(560, 420, 200, 22, WOOD) + rect(580, 442, 18, 70, WOOD) + rect(724, 442, 18, 70, WOOD) + path('M620,340 L704,340 L694,418 L630,418Z', RED) + path('M702,356 q40,10 -5,44', w=8) + thin(560, 0, 560, 50, INK, 5) + circ(560, 84, 34, '#ffe27a')
    + arr(575, 130, 640, 320, '#e0a11a') + arr(600, 372, 222, 326, '#e0a11a') + big(420, 110, 'bulb', 30) + big(662, 545, 'cup', 30) + big(715, 210, 'light falls', 27) + big(715, 242, 'on the cup', 27) + big(410, 262, 'light goes from the cup', 27) + big(410, 294, 'to the eye', 27) + big(390, 420, 'straight through', 27, WIND) + big(390, 452, 'the air', 27, WIND))
def armh(y, bend):
    b = rect(-20, y, 190, 110, OR, 14) + path(f'M170,{y + 8} L560,{y + 16} Q590,{y + 50} 560,{y + 84} L170,{y + 102}Z', SKIN) + el(600, y + 50, 56, 40, SKIN) + ''.join(tube([(630, y + 24 + n * 17), (692, y + 24 + n * 17)], 10, SKIN) for n in range(4))
    return b + ''.join(path(f'M{x},{y + 10} q{26 if bend else 1},-8 {38 if bend else 3},{-16 if bend else -36}', w=4) for x in range(200, 550, 26))
put('expl.3', armh(140, False) + armh(440, True) + thin(0, 300, 800, 300, INK, 4) + big(390, 60, 'still air: the tiny hairs stand up', 32) + big(390, 345, 'moving air: it bends the hairs', 32) + ''.join(wav(x, 394, 120) for x in (180, 350, 520)) + big(90, 402, 'air', 32, WIND))
put('expl.3.0', table(510) + kid(420, 240, [[(-46, 34), (-80, 86), (-30, 110)], [(46, 34), (92, 80), (122, 30)]], legs='walk') + arr(560, 440, 740, 440) + big(650, 410, 'running', 32) + ''.join(carr(f'M{720},{y} q-40,-16 -80,0 t-80,0', (556, y), 170, WIND, 6) for y in (150, 200, 330)) + ''.join(carr(f'M330,{y} q-40,-16 -80,0 t-80,0', (166, y), 170, WIND, 6) for y in (170, 250, 330)) + big(640, 105, 'air rubs past', 32, WIND))
def tee(x, y, f, k=32): return g(path('M-34,0 L34,0 L64,34 L44,54 L32,42 L32,110 L-32,110 L-32,42 L-44,54 L-64,34Z', f), x, y, 1, -k)
put('expl.4', table(500, '#b9d28b') + arr(200, 76, 560, 76, WIND, 12) + big(380, 46, 'the wind is going this way', 32, WIND) + rect(50, 130, 14, 372, '#8a8f9c') + rect(396, 130, 14, 372, '#8a8f9c') + thin(60, 150, 400, 150, INK, 5) + g(tee(0, 0, RED), 120, 156, .8) + g(tee(0, 0, '#f2c14e'), 220, 156, .8) + g(tee(0, 0, '#55a868'), 318, 156, .8) + big(230, 340, 'clothes', 30)
    + rect(470, 350, 90, 150, '#c9705a', 4) + rect(460, 334, 110, 22, '#a85a48', 4) + ''.join(el(520 + n * 56, 300 - n * 22, 26 + n * 7, 20 + n * 5, '#9a9aa5') for n in range(5)) + big(680, 340, 'smoke', 30) + ''.join(g(leaf(0, 0, 24, 11, 0, '#c98a3a'), x, y, 1, r) for x, y, r in ((130, 440, 10), (220, 410, -20), (310, 455, 15))) + arr(340, 430, 380, 426, WIND, 5) + big(225, 560, 'leaves', 30), '#dbeefb')
blade = lambda r: g(path('M-8,0 Q-16,-70 0,-165 Q14,-70 8,0Z', '#fff'), 200, 210, 1, r)
put('expl.4.0', table(520, '#b9d28b') + thin(400, 0, 400, 600, INK, 4) + path('M188,210 L212,210 L220,520 L180,520Z', '#fff') + blade(0) + blade(120) + blade(240) + circ(200, 210, 14, '#c6ccd8') + wav(20, 120, 90) + wav(20, 300, 90) + carr('M262,76 A146,146 0 0 1 336,166', (338, 176), 75) + big(200, 575, 'windmill', 32)
    + thin(589, 245, 525, 372, INK, 4) + g(poly([(0, -90), (62, 0), (0, 90), (-62, 0)], RED) + thin(0, -90, 0, 90) + thin(-62, 0, 62, 0), 620, 160, 1, 20) + line([(588, 245), (600, 280), (578, 310), (592, 340)], 5) + sc(kid(0, 0, [[(-46, 34), (-60, 90), (-50, 130)], [(46, 34), (80, 20), (100, -30)]]), 470, 388, .55) + wav(430, 110, 100) + wav(430, 190, 90) + big(612, 575, 'kite', 32) + big(630, 400, 'string', 30) + arr(590, 380, 560, 318, INK, 4), '#dbeefb')
put('expl.5', f'<rect x="0" y="420" width="440" height="180" fill="#5fb0e0"/>' + path('M440,420 Q560,380 800,390 L800,610 L440,610Z', '#eecf8e') + thin(0, 420, 440, 420, INK, 4) + sun(730, 60, 34) + big(190, 510, 'cool sea', 34) + big(640, 510, 'hot sand', 34) + ''.join(arr(x, 360, x, 190, RED, 9) for x in (590, 680)) + big(620, 168, 'warm air goes up', 30, RED) + arr(150, 350, 480, 350, WIND, 10) + arr(150, 300, 480, 300, WIND, 10) + big(250, 222, 'cool air moves in:', 30, WIND) + big(250, 258, 'this is the wind', 30, WIND), '#dbeefb')
def chest(x, r, inn):
    b = rect(x - 78 - r, 250, 156 + 2 * r, 270, '#f8c27a', 50) + head(x, 170, 74, mouth='flat') + rect(x - 11, 250, 22, 70, '#f2b0b0', 4)
    b += ''.join(path(f'M{x + s * 12},305 Q{x + s * (50 + r)},280 {x + s * (62 + r)},360 Q{x + s * (70 + r)},{440 + r} {x + s * 40},{436 + r} Q{x + s * 12},{430 + r} {x + s * 12},305Z', '#ef8f95') for s in (-1, 1))
    b += air([(x - 48 - r, 340, 34 + r, 80 + r, 7 if inn else 2), (x + 20, 340, 34 + r, 80 + r, 7 if inn else 2)], 5, 6)
    return b + path(f'M{x - 7},185 q7,8 14,0', w=4)
put('expl.6', half + chest(200, 24, True) + chest(600, 0, False) + carr('M50,240 Q110,240 180,206', (186, 202), -30, WIND) + carr('M590,206 Q520,240 460,240', (450, 240), 180, WIND) + big(200, 60, 'breathing in', 34) + big(600, 60, 'breathing out', 34) + big(62, 282, 'air in', 28, WIND) + big(466, 282, 'air out', 28, WIND) + big(200, 565, 'lungs get bigger', 32) + big(600, 565, 'lungs get smaller', 32))
put('expl.6.0', path('M560,300 L720,200 L700,300 L720,400Z', '#e8893c') + el(380, 300, 220, 120, '#f2a24a') + path('M330,190 Q410,120 480,206Z', '#e8893c') + path('M270,205 Q330,300 270,396', '#f7bd78', 6) + path('M290,230 Q330,300 290,372', w=4, col='#c0392b') + circ(215, 262, 17, '#fff') + dot(213, 262, 8) + circ(160, 312, 12, '#7a2f2f') + arr(20, 312, 138, 312, '#1f6fb5', 9) + arr(300, 370, 400, 462, '#1f6fb5', 9) + big(80, 280, 'water in', 30) + big(480, 490, 'water out', 30) + big(250, 90, 'flap over the gills', 32) + arr(250, 104, 278, 196, INK, 5) + ''.join(dot(x, y, 8, '#fff') for x, y in ((620, 90), (650, 60), (60, 480))), '#a9d8f2')
put('expl.7', path('M60,500 Q40,300 210,170 Q330,290 270,470 Q180,560 60,500Z', '#62a84c') + path('M100,500 Q150,350 206,190', w=5) + ''.join(path(f'M{a},{b} Q{a + 40},{b - 40} {a + 86},{b - 50}', w=3) for a, b in ((118, 440), (138, 380), (160, 320))) + path('M84,520 L50,580', w=10, col='#4f7f3c') + circ(170, 400, 24, 'none') + thin(178, 377, 462, 126, INK, 4) + thin(184, 420, 470, 479, INK, 4) + circ(580, 300, 210, '#a5d68a')
    + ''.join(g(el(0, 0, 54, 30, '#4f9a3f') + el(0, 0, 34, 11, '#23401c'), x, y, 1, r) for x, y, r in ((510, 220, 20), (650, 260, -25), (540, 390, -10), (670, 400, 30))) + arr(440, 100, 506, 212, WIND) + arr(654, 254, 740, 130, WIND) + big(400, 84, 'air in', 30, WIND) + big(740, 106, 'air out', 30, WIND) + big(185, 110, 'tulsi leaf', 32) + big(580, 560, 'seen through a microscope', 30))
def panel(n): return rect(18 + n * 260, 90, 244, 410, PAPER, 14)
def cup(x, y, op): return rect(x, y, 110, 200, '#a8733c', 4) + (rect(x + 8, y + 8, 94, 184, '#5d3c22', 2) if op else thin(x + 55, y, x + 55, y + 200) + dot(x + 46, y + 100, 5) + dot(x + 64, y + 100, 5))
ok = lambda x, y, arms, **k: sc(kid(0, 0, arms, **k), x, y, .78)
put('expl.8', panel(0) + panel(1) + panel(2) + ok(90, 268, [[(-46, 34), (-56, 90), (-50, 130)], [(46, 34), (66, 90), (56, 130)]], mouth='flat') + cup(142, 270, False) + q(190, 200, 80) + cup(402, 270, True) + flat(454, 375, .42) + ok(340, 268, [[(-46, 34), (-56, 90), (-50, 130)], [(46, 34), (80, 60), (122, 66)]], mouth='flat') + ok(620, 268, [[(-46, 34), (-56, 90), (-50, 130)], [(46, 34), (80, 60), (100, 10)]], mouth='o') + path('M655,130 h100 q14,0 14,14 v50 q0,14 -14,14 h-66 l-20,26 l2,-26 h-16 q-14,0 -14,-14 v-50 q0,-14 14,-14Z', '#fff') + big(704, 180, 'I saw', 27) + big(140, 560, '1. guess', 34) + big(400, 560, '2. test', 34) + big(660, 560, '3. say it', 34))
put('expl.8.0', table(520, '#b9d28b') + rect(388, 250, 24, 272, '#8a8f9c') + circ(400, 236, 24, '#5d6580') + ''.join(thin(400, 230, x, y, INK, 9) for x, y in ((192, 207), (568, 180), (446, 330))) + path('M190,165 A42,42 0 1 0 190,249Z', RED) + el(190, 207, 12, 42, '#8f2018') + path('M570,138 A42,42 0 1 1 570,222Z', RED) + el(570, 180, 12, 42, '#8f2018') + path('M405,330 A42,30 0 1 0 489,330Z', RED) + el(447, 330, 42, 10, '#8f2018') + wav(20, 90, 150) + wav(20, 140, 120) + big(95, 50, 'wind', 32, WIND) + big(660, 120, 'cup', 32) + big(400, 570, 'the faster the wind, the faster it turns', 32) + carr('M300,110 Q400,60 500,100', (508, 104), 25), '#dbeefb')
put('expl.10.0', f'<rect width="800" height="200" fill="#4f86c6"/><rect y="190" width="800" height="210" fill="#8fc2ea"/>' + poly([(120, 560), (330, 130), (400, 190), (560, 560)], '#8f8a86') + poly([(330, 130), (283, 226), (322, 212), (350, 240), (372, 206), (408, 208), (400, 190)], '#fff') + table(558, '#b9d28b') + air([(20, 440, 130, 100, 20), (560, 440, 220, 100, 34), (20, 300, 180, 110, 12), (520, 300, 260, 110, 18), (30, 150, 200, 100, 4), (470, 150, 300, 90, 5), (470, 30, 280, 50, 1)], 9, 7).replace(AIR, '#0d3b78') + big(610, 130, 'up here: little air', 32, '#fff') + big(610, 285, 'dots: air', 30) + big(400, 592, 'down here: lots of air', 30), '#dbeefb')
bits = [(190, 210), (330, 150), (470, 200), (620, 150), (650, 290), (290, 310)]
put('expl.11', sun(80, 70, 42) + ''.join(circ(x, y, 12, '#fff') for x, y in bits) + ''.join(thin(112, 90, x - 14, y - 8, '#ffe27a', 5) for x, y in bits[:4]) + ''.join(arr(x + 18 * math.cos(a), y + 18 * math.sin(a), x + 62 * math.cos(a), y + 62 * math.sin(a), '#1746c0', 5) for x, y in bits for a in (-.9, .35, 2.1, 3.6)) + sc(kid(0, 0, [[(-46, 34), (-60, 90), (-50, 130)], [(46, 34), (60, 90), (50, 130)]], legs=''), 400, 490, 1) + arr(464, 226, 424, 432, '#1746c0', 6) + arr(306, 326, 374, 434, '#1746c0', 6) + big(240, 46, 'sunlight', 30) + big(150, 400, 'white circles:', 28) + big(150, 434, 'bits of air', 28) + big(640, 400, 'blue arrows:', 28, '#1746c0') + big(640, 434, 'blue light', 28, '#1746c0') + big(150, 560, 'not to scale', 24), '#a9d8f2')

# the covers: the things and the question, never what happens
put('flow.a1', fanb(400, 90) + big(400, 150, 'fan off', 28) + kid(400, 320, [[(-46, 34), (-66, 90), (-44, 140)], [(46, 34), (66, 90), (44, 140)]], legs='sit', closed=True, mouth='flat') + q(620, 340, 150))
put('flow.a2', poly([(140, 250), (620, 230), (680, 540), (90, 550)], PAPER) + el(300, 430, 34, 18, RED) + el(420, 470, 30, 16, '#f2c14e') + straw(700, 90, 470, 350) + q(330, 190, 130))
put('flow.a3', table(470) + path('M200,370 Q210,520 320,520 Q430,520 440,370Z', '#c6ccd8') + el(320, 370, 120, 26, '#cdeaf5') + straw(560, 110, 350, 372) + notebook(640, 390, 1.2, 8) + big(320, 560, 'soapy water', 30) + q(200, 230, 130))
put('flow.c1', table(420) + tray(400, 430) + boat(230, 418, .8) + q(400, 250, 150) + big(640, 360, 'finish', 30) + big(230, 320, 'start', 30))
put('flow.e1', table(480) + bed(60, 410, 1.05) + bucket(450, 440) + flat(640, 340, 1.05) + q(200, 250, 110) + q(450, 250, 110))
put('flow.e2', kid(230, 260, [[(-46, 34), (-66, 90), (-44, 140)], [(46, 34), (110, 60), (180, 60)]], closed=True, mouth='flat') + notebook(520, 250, 1.1, -8) + tube([(800, 300), (580, 280)], 26, BL) + circ(566, 278, 20, SKIN2) + q(440, 150, 110))
put('flow.p1', rect(210, 90, 340, 430, OR, 8) + thin(236, 92, 236, 518, INK, 4) + big(392, 250, 'My', 60) + big(392, 320, 'Air', 60) + big(392, 390, 'Book', 60) + ''.join(g(rect(-10, -80, 20, 130, c, 3) + poly([(-10, -80), (10, -80), (0, -112)], '#f4dfb8'), 620 + n * 46, 400, 1, 8 + n * 8) for n, c in enumerate((RED, BL, '#55a868'))))

# the steps
put('setup.a1.2', fanb(400, 90) + big(400, 150, 'fan off', 28) + kid(400, 320, [[(-46, 34), (-66, 90), (-44, 140)], [(46, 34), (66, 90), (44, 140)]], legs='sit', mouth='flat') + q(240, 300) + big(610, 250, 'where is', 34) + big(610, 292, 'the air now?', 34))
put('setup.a2.2', rect(150, 60, 500, 400, WOOD, 8) + rect(180, 90, 440, 340, PAPER, 4) + big(400, 250, 'your', 44) + big(400, 305, 'painting', 44) + big(400, 540, 'what moved the paint?', 38))
put('setup.a3.2', circ(400, 270, 190, '#e8f4f8') + path('M260,220 Q280,130 360,115', w=10, col='#3fa79a') + path('M540,320 Q520,410 440,428', w=10, col='#ef9ab8') + q(400, 320, 160) + big(400, 550, 'what is inside?', 40))
put('setup.c1.1', table(340) + tray(400, 300, 620) + boat(190, 288, .7) + big(190, 190, 'start', 30) + big(630, 240, 'finish', 30) + big(400, 70, 'air only, no touching!', 40, RED) + straw(60, 470, 210, 440) + notebook(330, 470, .9, 90) + flat(520, 480, .5) + circ(690, 460, 46, '#f0e2b0') + circ(690, 460, 24, '#dcc194') + ''.join(big(x, 582, t, 27) for x, t in ((135, 'straw'), (330, 'notebook'), (520, 'bag'), (690, 'tape'))))
put('setup.c1.2', grid(90, 110, [360, 260], 84, ['my way', 'how many?'], ['1', '2', '3', '4'], 32) + big(400, 70, 'which way needed the fewest?', 34))
put('setup.e1.1', flat(400, 320, 1.4, True) + hand(286, 340) + g(hand(0, 0), 514, 340, 1, 180) + arr(250, 440, 150, 440) + arr(550, 440, 650, 440) + big(200, 490, 'pull', 32) + big(600, 490, 'pull', 32) + big(400, 70, 'squeezed flat, twisted shut', 34) + big(400, 560, 'can you make it fat?', 34))
put('setup.e1.2', table(500) + bed(430, 380, 1.3) + g(path('M-70,-90 L70,-90 L78,110 L-78,110Z', '#e4eef5') + el(0, -90, 70, 20, '#b9cddb'), 300, 440, .62, 78) + hand(352, 402, 32) + carr('M330,360 Q380,330 420,400', (428, 420), 65) + big(300, 110, 'open the bag wide,', 34) + big(300, 154, 'sweep it once,', 34) + big(300, 198, 'twist it shut', 34) + big(360, 560, 'under the bed', 32))
put('setup.e1.3', half + table(430).replace('width="810"', 'width="405"') + fat(200, 330, .85, False) + hand(108, 340, 0, .5) + g(hand(0, 0), 292, 340, .5, 180) + big(200, 560, '1. press gently', 32) + sc(kid(0, 0, [], legs='', closed=True), 510, 380, 1.1) + g(fat(0, 0, .72, False), 690, 352, 1, -90) + rect(402, 515, 396, 83, '#f3ead6', 0).replace('class="o"', '') + big(600, 80, 'open it a little,', 32) + big(600, 120, 'near the cheek', 32) + big(600, 560, '2. what do you feel?', 32))
def restable(x=20, y=30, cols=(220, 160, 170, 210), top=122, rowh=70):  # the results table of the bag test, all empty
    heads = [['Place'], ['My guess:', 'is there', 'air here?'], ['Did the', 'bag get', 'fat?'], ['What did I', 'feel when I', 'squeezed it?']]; W_, H_ = sum(cols), top + 6 * rowh
    b = rect(x, y, W_, H_, PAPER, 6) + f'<rect x="{x + 2}" y="{y + 2}" width="{W_ - 4}" height="{top - 2}" fill="#f6dfa8"/>'; cx = x
    for c, h in zip(cols, heads): b += (thin(cx, y, cx, y + H_) if cx > x else '') + ''.join(big(cx + c / 2, y + top / 2 + 9 + (n - (len(h) - 1) / 2) * 32, t, 27) for n, t in enumerate(h)); cx += c
    return b + ''.join(thin(x, y + top + rowh * n, x + W_, y + top + rowh * n) + big(x + 12, y + top + rowh * n + 44, r, 26, INK, 'start') for n, r in enumerate(('middle of room', 'under the bed', 'in the cupboard', 'in the bucket', 'behind a door', 'in a corner')))
put('setup.e1.4', restable())
put('setup.e2.2', grid(40, 60, [300, 210, 210], 78, ['part of my skin', 'real, out of 3', 'pretend'], ['palm', 'back of the hand', 'cheek', 'arm', 'sole of the foot'], 29))
def mat(x, y, kind, w=200, h=230):
    eye = lambda cx, cy: el(cx, cy, 46, 26, '#fff') + dot(cx, cy, 14)
    hnd = lambda cx, cy: sc(rect(-26, -6, 52, 50, SKIN, 16) + ''.join(tube([(-20 + 13 * n, 0), (-22 + 15 * n, -36)], 8, SKIN) for n in range(4)) + tube([(24, 22), (44, 4)], 9, SKIN), cx, cy, 1)
    return rect(x, y, w, h, PAPER, 12) + (eye(x + w / 2, y + 60) + hnd(x + w / 2, y + 156) if kind == 2 else hnd(x + w / 2, y + 118) if kind == 1 else eye(x + w / 2, y + 115))
put('setup.g1.1', mat(60, 320, 2) + mat(300, 320, 1) + mat(540, 320, 0) + rect(320, 40, 160, 190, '#fbe3a8', 12) + q(400, 168, 110) + hand(324, 150, 0) + ''.join(arr(x1, 245, x2, 305) for x1, x2 in ((330, 200), (400, 400), (470, 600))) + big(160, 585, 'see and feel', 27) + big(400, 585, 'feel only', 27) + big(640, 585, 'see only', 27))
put('setup.g1.2', rect(60, 110, 680, 380, PAPER, 16) + sc(mat(-100, -115, 1), 170, 300, .8) + ''.join(rect(290 + n * 110, 220, 92, 160, '#fbe3a8', 10) + q(336 + n * 110, 320, 60) for n in range(4)) + big(400, 560, 'what is the same in all four?', 34))
def lane(n, t, b): return rect(18 + n * 260, 90, 244, 400, PAPER, 14) + big(140 + n * 260, 60, f'round {n + 1}', 32) + b + cotton(210 + n * 260, 400) + big(140 + n * 260, 545, t, 32)
put('setup.g2.1', lane(0, 'wave', notebook(100, 340, .95, -12) + carr('M50,230 Q100,190 150,230', (156, 236), 45)) + lane(1, 'blow', side(364, 340, .46)) + lane(2, 'squeeze', g(fat(0, 0, .46, False), 610, 395, 1, 90)))
put('setup.g2.2', grid(60, 110, [330, 170, 170], 84, ['how many?', 'player 1', 'player 2'], ['1: waves', '2: blows', '3: squeezes'], 32) + big(400, 530, 'what pushed the cotton balls?', 36))
frames = lambda x: ''.join(f'<rect x="{x}" y="{130 + n * 130}" width="220" height="110" rx="8" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>' + big(x - 26, 196 + n * 130, str(n + 1), 32) for n in range(3))
put('setup.p1.1', rect(40, 40, 320, 500, PAPER, 8) + big(200, 96, 'the air pushes', 32) + frames(100) + rect(440, 90, 310, 360, '#bfe0f5', 6) + el(600, 260, 90, 80, '#62a84c') + rect(586, 330, 28, 118, '#8a5a34', 2) + thin(595, 90, 595, 450, INK, 6) + thin(440, 270, 750, 270, INK, 6) + rect(420, 446, 350, 24, WOOD, 4) + big(595, 540, 'look out of the window', 32))
put('setup.p1.2', rect(40, 40, 360, 500, PAPER, 8) + rect(400, 40, 360, 500, PAPER, 8) + big(580, 96, 'who uses air?', 32) + frames(470) + big(220, 290, 'page 2', 34, '#9aa4ba') + big(400, 585, 'show your book to someone', 32))

# the worksheets
put('ws.ws-core.1', rect(40, 110, 340, 400, '#fff') + rect(420, 110, 340, 400, '#fff') + big(210, 80, 'flat bag', 36) + big(590, 80, 'bag of air', 36))
put('ws.ws-core.6', table(520) + rect(30, 80, 12, 440, '#8a8f9c') + rect(430, 80, 12, 440, '#8a8f9c') + thin(36, 100, 436, 100, INK, 5) + tee(120, 106, RED) + tee(230, 106, '#f2c14e') + tee(340, 106, BL) + ''.join(rect(x, 340, 10, 180, '#5d6580', 2) for x in range(70, 430, 40)) + rect(50, 326, 390, 16, '#5d6580', 4)
    + g(poly([(0, -60), (42, 0), (0, 60), (-42, 0)], RED) + thin(0, -60, 0, 60), 660, 90, 1, 25) + line([(634, 140), (650, 180), (624, 210), (560, 330)], 4) + ''.join(g(leaf(0, 0, 24, 11, 0, '#c98a3a'), x, y, 1, r) for x, y, r in ((520, 180, 10), (560, 250, -20), (740, 260, 15))) + path('M560,440 L640,440 L626,520 L574,520Z', '#c9705a') + path('M600,440 Q610,360 690,330', w=7, col='#3f7f35') + ''.join(g(leaf(0, 0, 26, 11), x, y, 1, r) for x, y, r in ((626, 372, -20), (660, 360, 30), (694, 326, -20))) + path('M690,452 L786,452 L772,520 L704,520Z', '#8a5a44') + rect(684, 436, 108, 20, '#8a5a44', 4)
    + big(250, 565, 'railing', 28) + big(590, 565, 'plant', 26) + big(720, 565, 'heavy pot', 26), '#dbeefb')
put('ws.ws-stretch.6', side(300, 290, 1.25, closed=True) + big(300, 60, 'draw two arrows: air in, air out', 34))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

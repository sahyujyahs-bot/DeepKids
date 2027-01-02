"""Code-drawn pictures for How we breathe L3. python3 app/build/drawings_py/rw_breathe_l3.py <out dir> writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, clock
from l5_two_strands import big as B, TEAL
OUT = {}
def put(k, *b): OUT[k] = wrap(''.join(b))
SK, LG, PK, RED, BLU, ORG, GRY, WOOD, GRN = '#e9b48c', '#f2a0a0', '#f7cdc8', '#d8433b', '#2f7fd0', '#ee8a1d', '#c9d2dc', '#c98f55', '#5fae4a'
def L(x1, y1, x2, y2, w=3, c=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def A(x1, y1, x2, y2, c=BLU, w=10):
    d = math.hypot(x2 - x1, y2 - y1); u, v = (x2 - x1) / d, (y2 - y1) / d; h = w * 2.2; bx, by = x2 - u * h, y2 - v * h
    return L(x1, y1, bx, by, w, c) + f'<polygon points="{x2},{y2} {bx-v*h*.75},{by+u*h*.75} {bx+v*h*.75},{by-u*h*.75}" fill="{c}"/>'
def P(d, c=INK, w=4, f='none'): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def lab(x, y, s, tx, ty, a='start', size=26):  # a label with a thin line to the thing it names
    w = len(s) * size * .56; x0 = x if a == 'start' else x - w if a == 'end' else x - w / 2
    ex, ey = (x0 + w + 6, y - 8) if tx > x0 + w else (x0 - 7, y - 8) if tx < x0 else (x0 + w / 2, y + 9 if ty > y else y - size)
    return L(round(ex), ey, tx, ty, 2.5) + B(x, y, s, size, a=a)
def T(x, y, s, a='middle', c=INK, size=26):  # words on a plain patch, where the picture behind them is busy
    w = len(s) * size * .56 + 20; x0 = x - 10 if a == 'start' else x - w + 10 if a == 'end' else x - w / 2
    return f'<rect x="{x0}" y="{y-size-2}" width="{w}" height="{size+14}" rx="8" fill="#fff6e0"/>' + B(x, y, s, size, c, a)
def Q(x, y, s=70): return B(x, y, '?', s, RED)

# ---- a chest: mode in / out / rest; the centre of the neck is 0,0
def chest(mode='out', arms=True, ribs=True):
    i = mode == 'in'; w = 150 if i else 128; dy = 305 if i else 275; t = 172 if i else 148
    b = path(f'M-42,-40 L-42,0 C-80,20 -{w+30},20 -{w+40},70 L-{w+28},250 C-{w+22},320 -{t},380 -{t-8},450 L{t-8},450 C{t},380 {w+22},320 {w+28},250 L{w+40},70 C{w+30},20 80,20 42,0 L42,-40 Z', SK)
    lw = w - 22
    b += path(f'M-16,70 C-60,50 -{lw},120 -{lw},{dy-45} C-{lw-6},{dy+2} -40,{dy-40} -18,{dy-40} Z', LG) + path(f'M16,70 C60,50 {lw},120 {lw},{dy-45} C{lw-6},{dy+2} 46,{dy-40} 30,{dy-60} C10,{dy-90} 16,120 16,70 Z', LG)
    b += rect(-13, -40, 26, 110, GRY, 6) + ''.join(L(-12, y, 12, y, 3) for y in range(-28, 66, 14)) + P('M0,68 L-50,120 M0,68 L50,120', GRY, 12)
    if ribs: b += ''.join(P(f'M{s*(w-2)},{y-(14 if i else 0)} C{s*(w+10)},{y+14} {s*(w-20)},{y+34} {s*(w-52)},{y+40}', '#fffdf2', 10) for s in (-1, 1) for y in (95, 135, 175, 215))
    b += P(f'M-{w+6},{dy+12} Q0,{dy-4 if i else dy-90} {w+6},{dy+12}', RED, 13)
    return b

def face(s=1):  # a head from the front
    return (path('M-62,-10 C-70,-90 70,-90 62,-10 C66,10 60,20 58,24 L-58,24 C-60,20 -66,10 -62,-10Z', '#2b2320') + el(0, 8, 54, 60, SK) + path('M-54,-4 C-40,-50 -6,-44 4,-36 C20,-46 46,-40 54,-2 C60,-70 -60,-70 -54,-4Z', '#2b2320')
            + dot(-20, 6, 5) + dot(20, 6, 5) + P('M-4,18 Q0,26 6,20', INK, 3) + P('M-14,40 Q0,50 14,40', INK, 3))
def kid(arm='down', shirt=ORG):
    b = rect(-18, 56, 36, 40, SK, 4) + path('M-20,84 C-60,88 -84,100 -88,130 L-76,330 L76,330 L88,130 C84,100 60,88 20,84 Q0,104 -20,84Z', shirt)
    if arm == 'ribs': b += ''.join(P(f'M{s*84},130 L{s*138},210 L{s*82},236', INK, 34) + P(f'M{s*84},130 L{s*138},210 L{s*82},236', SK, 26) + el(s * 70, 238, 24, 15, SK) for s in (-1, 1))
    elif arm == 'chesttummy': b += P('M-84,130 L-130,200 L-30,176', INK, 34) + P('M-84,130 L-130,200 L-30,176', SK, 26) + el(-16, 172, 28, 16, SK) + P('M84,130 L134,240 L34,262', INK, 34) + P('M84,130 L134,240 L34,262', SK, 26) + el(20, 264, 28, 16, SK)
    else: b += ''.join(P(f'M{s*84},130 L{s*104},260', INK, 34) + P(f'M{s*84},130 L{s*104},260', SK, 26) for s in (-1, 1))
    return b + face()

# ---- a head from the side, facing left, cut open
def head(cav=True, mouth=True):
    b = path('M580,600 L570,430 C650,380 670,240 610,140 C550,50 380,40 300,110 C270,140 262,180 262,215 L204,296 C194,316 206,328 232,328 L238,350 L222,368 L238,384 L226,402 L242,420 C236,450 262,470 300,468 L392,462 L396,600 Z', SK)
    if cav: b += path('M230,327 L262,268 C300,222 420,222 466,290 C482,330 486,420 486,600 L430,600 C432,480 436,400 424,337 L262,337 Z', '#fbe3df', 3)
    if mouth: b += path('M240,384 C300,356 380,358 427,378 L430,410 C360,436 290,426 240,390Z', '#c9655f', 3)
    return b
HAIR = path('M300,110 C380,40 550,50 610,140 C650,210 650,290 625,350 C600,300 590,230 560,190 C480,160 380,170 300,110Z', '#2b2320')

def page(title, rows, y0=170, dy=100):
    b = rect(90, 40, 620, 530, '#fffdf5', 10) + ''.join(circ(118, y, 8, GRY) for y in range(90, 560, 70)) + B(410, 100, title, 32)
    for i, r in enumerate(rows): b += B(150, y0 + i * dy, r, 27, a='start') + L(150, y0 + 42 + i * dy, 670, y0 + 42 + i * dy, 2, '#9aa4b5')
    return b
def table(cols, rows, x=40, y=70, w=720, h=460, first=230, title=None, size=24):
    n = len(cols) - 1; cw = (w - first) / n; rh = h / (len(rows) + 1)
    b = rect(x, y, w, h, '#fffdf5', 4) + rect(x, y, w, rh, '#dbe8f5', 4) + (B(400, 46, title, 30) if title else '')
    for i in range(n): b += L(x + first + i * cw, y, x + first + i * cw, y + h, 3)
    for i in range(len(rows)): b += L(x, y + (i + 1) * rh, x + w, y + (i + 1) * rh, 3) + B(x + 14, y + (i + 1.5) * rh + 9, rows[i], size, a='start')
    b += B(x + 14, y + rh / 2 + 9, cols[0], size, a='start')
    return b + ''.join(B(x + first + (i + .5) * cw, y + rh / 2 + 9, c, size) for i, c in enumerate(cols[1:]))

# ---- cards
put('expl.0.0', P('M90,430 L150,430 C260,430 270,170 400,170 C530,170 540,430 650,430 L710,430', TEAL, 10), A(215, 330, 285, 210), B(135, 250, 'air goes in', 32, BLU), A(515, 210, 585, 330, ORG), B(682, 250, 'air comes out', 32, ORG),
    L(120, 480, 680, 480, 4), L(120, 465, 120, 495, 4), L(680, 465, 680, 495, 4), B(400, 530, 'one breath', 36))
def dots(y, n, c): return ''.join(dot(252 + i * 510 / n + 255 / n, y, 5.5 if n > 30 else 9, c) for i in range(n))
put('expl.0.1', B(400, 60, 'Breaths in one minute', 34), *(rect(245, y - 42, 524, 84, '#fff', 10) + B(30, y - 4, s, 26, a='start') + B(30, y + 28, t, 24, a='start') + dots(y, n, c) for y, s, t, n, c in ((160, 'newborn baby', 'about 40', 40, ORG), (310, 'child of eight', 'about 20', 20, BLU), (460, 'grown-up', 'about 15', 15, TEAL))),
    L(250, 535, 764, 535, 3), B(250, 568, '0 seconds', 24, a='start'), B(766, 568, '60 seconds', 24, a='end'))
put('expl.1.0', head(), HAIR, P('M325,262 C360,250 400,262 420,280 M320,290 C350,280 390,290 415,304 M322,316 C350,308 380,312 405,322', '#d77d78', 9), ''.join(L(238 + i * 9, 320 - i * 9, 250 + i * 9, 322 - i * 6, 3) for i in range(5)),
    A(120, 380, 226, 336), P('M262,318 C330,244 420,236 458,320 L462,520', BLU, 6), A(460, 500, 460, 560, BLU, 7),
    lab(30, 250, 'nostril', 214, 322), lab(30, 190, 'hairs', 246, 312), lab(790, 50, 'folded walls', 412, 278, 'end'), lab(780, 420, 'to the throat', 480, 470, 'end'), B(70, 420, 'air', 28, BLU), lab(60, 500, 'mouth', 300, 400))
put('expl.1.1', rect(0, 360, 800, 250, LG, 0), rect(0, 290, 800, 72, '#d9efc4', 0), *(dot(x, y, r, '#6b5a45') for x, y, r in ((130, 306, 13), (250, 300, 9), (330, 318, 11), (560, 304, 14), (690, 312, 10))), *(circ(x, y, 9, '#9a5fc0') for x, y in ((190, 322), (430, 308), (620, 326))),
    A(60, 120, 250, 120), B(270, 130, 'air passing by', 28, BLU, 'start'), dot(480, 190, 11, '#6b5a45'), A(490, 200, 540, 270, '#6b5a45', 5), lab(560, 200, 'dust', 494, 190), lab(40, 230, 'germ (purple)', 186, 312), B(600, 400, 'mucus is the', 26, a='start'), B(600, 432, 'green layer', 26, a='start'), B(300, 470, 'wall of the nose', 30))
def nosecut(x, big_left):
    a, c = (30, 13) if big_left else (13, 30)
    return path(f'M{x-120},420 C{x-110},300 {x-50},170 {x},150 C{x+50},170 {x+110},300 {x+120},420 Z', SK) + el(x - 46, 345, a, 62, '#5b2f2a') + el(x + 46, 345, c, 62, '#5b2f2a') + L(x, 250, x, 418, 8, '#d77d78')
put('expl.2.0', nosecut(200, True), nosecut(600, False), B(200, 90, 'now', 32), B(600, 90, 'a few hours later', 32), A(345, 300, 455, 300, INK, 7), A(154, 540, 154, 440, BLU, 18), A(246, 540, 246, 440, BLU, 6), A(554, 540, 554, 440, BLU, 6), A(646, 540, 646, 440, BLU, 18), B(200, 585, 'thick arrow: more air', 24), B(600, 585, 'thin arrow: less air', 24))
put('expl.3.0', path('M250,0 L260,300 C200,350 60,360 40,440 L40,610 L760,610 L760,440 C740,360 600,350 540,300 L550,0Z', SK), rect(355, 90, 90, 470, '#f4c6c0', 30), *(rect(348, y, 104, 26, GRY, 12) for y in range(105, 545, 40)), lab(590, 180, 'windpipe', 450, 200), lab(590, 260, 'a ring of', 454, 278), B(590, 292, 'cartilage', 26, a='start'), B(150, 520, 'chest', 28), B(300, 50, 'neck', 28))
put('expl.3.1', el(400, 430, 120, 55, '#e58f86'), el(400, 430, 70, 14, '#7c3a35'), P('M330,350 A125,125 0 1 1 470,350', INK, 50), P('M330,350 A125,125 0 1 1 470,350', GRY, 42), P('M318,356 Q400,376 482,356', '#e58f86', 12), B(400, 250, 'air', 34, BLU), lab(600, 150, 'ring (like a C)', 520, 200, 'start', 24), lab(590, 330, 'open side', 478, 360, 'start', 24), lab(590, 480, 'food pipe', 515, 440), B(400, 50, 'front of the neck', 26), B(400, 550, 'back of the neck', 26))
def throat(up):
    b = rect(0, 0, 800, 610, SK, 0) + path('M250,0 L250,290 L270,330 L270,610 L370,610 L370,350 L410,350 L410,610 L480,610 L480,0 Z', '#fbe3df')
    b += ''.join(rect(250, y, 20, 26, GRY, 6) + rect(368, y, 14, 26, GRY, 6) for y in range(370, 600, 42))
    b += path('M252,300 C262,250 270,210 300,190 C310,230 296,280 276,318Z', RED) if up else path('M252,300 C300,282 350,300 384,338 C340,346 290,344 262,324Z', RED)
    return b
put('expl.4.0', throat(True), P('M400,30 L390,200 C380,290 330,300 322,400', BLU, 10), A(322, 390, 322, 520), B(560, 90, 'air', 32, BLU, 'start'), L(550, 80, 412, 90, 2.5), lab(30, 210, 'flap is up', 272, 240), lab(30, 480, 'windpipe', 258, 480), lab(530, 480, 'food pipe', 470, 480), B(30, 80, 'front', 26, a='start'), B(770, 560, 'back', 26, a='end'))
put('expl.4.1', throat(False), el(420, 230, 28, 20, WOOD), P('M350,40 C380,100 400,140 414,190', WOOD, 8), A(444, 290, 444, 480, WOOD), lab(530, 200, 'a piece of roti', 452, 228), lab(20, 220, 'flap is down', 300, 300), lab(30, 480, 'windpipe', 258, 480), lab(530, 480, 'food pipe', 470, 480), B(30, 80, 'front', 26, a='start'), B(770, 560, 'back', 26, a='end'))
def cords(x, o):
    v = 46 if o else 7
    return circ(x, 290, 150, PK) + path(f'M{x},175 L{x+v},400 L{x-v},400Z', '#4a2422') + path(f'M{x},175 L{x-v},400 L{x-v-34},392 Z', '#fffdf5') + path(f'M{x},175 L{x+v},400 L{x+v+34},392 Z', '#fffdf5')
put('expl.5.0', cords(200, True), cords(600, False), B(200, 90, 'only breathing', 30), B(600, 90, 'speaking', 30), B(200, 540, 'apart: air passes silently', 25), B(600, 540, 'close: they shake', 25), B(400, 480, 'vocal cords (white)'), L(262, 462, 236, 394, 2.5), L(538, 462, 585, 394, 2.5))
TR = "M0,0"
def tree(x, y, L0, ang, n, w, c='#8fa0b5', sp=.42):
    if not n: return ''
    x2, y2 = x + L0 * math.sin(ang), y + L0 * math.cos(ang)
    return L(x, y, round(x2), round(y2), w, c) + tree(x2, y2, L0 * .74, ang - sp, n - 1, w * .68, c, sp) + tree(x2, y2, L0 * .74, ang + sp, n - 1, w * .68, c, sp)
LUNGS = path('M360,250 C300,210 190,330 180,520 C180,590 300,570 356,530Z', PK) + path('M440,250 C500,210 610,330 620,520 C620,590 520,570 470,520 C440,480 444,400 440,250Z', PK)
put('expl.6.0', g(head(), 110, -40, .52), g(HAIR, 110, -40, .52), path('M312,272 L316,300 C190,300 60,330 40,420 L40,610 L664,610 L664,420 C640,330 500,300 412,300 L412,272Z', SK), g(LUNGS, -49, 30, 1), rect(338, 180, 26, 180, GRY, 6), *(L(340, y, 362, y, 3) for y in range(200, 356, 14)), tree(351, 356, 62, -.75, 5, 13), tree(351, 356, 62, .75, 5, 13),
    P('M236,128 C270,92 330,90 348,130 L350,300', BLU, 5), A(351, 290, 351, 340, BLU, 6), lab(20, 90, 'nose', 222, 122), lab(520, 130, 'throat', 358, 160), lab(520, 230, 'windpipe', 366, 240), lab(690, 560, 'lungs', 550, 540), L(683, 552, 260, 560, 2.5), A(130, 170, 210, 142))
def tier():
    b = rect(372, 30, 24, 70, GRY, 5); pts = [(384, 100)]
    for k, y in enumerate((210, 320, 430, 540)):
        n = 2 ** (k + 1); new = [(384 + (i - (n - 1) / 2) * 600 / n, y) for i in range(n)]
        b += ''.join(L(*pts[i // 2], x, yy, 20 - 4 * k, '#8fa0b5') for i, (x, yy) in enumerate(new)); pts = new
        b += B(775, y + 8, str(n), 34, RED, 'end')
    return b
put('expl.6.1', tier(), B(420, 74, 'windpipe', 28, a='start'), B(775, 74, 'tubes', 26, RED, 'end'), B(775, 120, '1', 34, RED, 'end'))
SAC = [(470, 200), (560, 170), (640, 220), (440, 290), (530, 270), (620, 310), (470, 380), (560, 370), (650, 400), (540, 455)]
put('expl.7.0', P('M40,300 C160,300 260,310 440,300', INK, 46), P('M40,300 C160,300 260,310 440,300', '#8fa0b5', 38), *(circ(x, y, 58, PK) for x, y in SAC), lab(90, 180, 'a very thin air tube', 200, 290), lab(560, 70, 'an air sac', 570, 120, 'middle'), B(400, 560, 'drawn thousands of times bigger', 26))
def sac(way):
    b = rect(0, 380, 800, 120, '#f3b0aa', 0) + L(0, 380, 800, 380, 4) + L(0, 500, 800, 500, 4) + P('M180,0 C120,120 130,300 300,362 C360,378 440,378 500,362 C670,300 680,120 620,0', INK, 22) + P('M180,0 C120,120 130,300 300,362 C360,378 440,378 500,362 C670,300 680,120 620,0', PK, 14)
    c = BLU if way == 'o' else ORG
    b += ''.join(dot(x, y, 12, c) for x, y in ((280, 90), (400, 70), (520, 110), (330, 180), (470, 190), (400, 250))) + ''.join(dot(x, y, 12, c) for x, y in ((250, 440), (340, 460), (470, 440), (560, 465), (660, 435)))
    return b + (A(400, 290, 400, 430, c, 12) if way == 'o' else A(400, 440, 400, 296, c, 12))
for k, w, s in (('expl.7.1', 'o', 'oxygen'), ('expl.7.2', 'c', 'carbon dioxide')):
    put(k, sac(w), B(20, 60, 'air in', 26, a='start'), B(20, 92, 'the sac', 26, a='start'), L(112, 74, 250, 74, 2.5), lab(20, 300, 'thin wall', 196, 300, 'start'), B(20, 450, 'blood', 28, a='start'), B(425, 236, s, 24, BLU if w == 'o' else ORG, 'start'), A(600, 535, 760, 535, RED, 6), B(590, 545, 'the blood flows this way', 25, a='end'))
put('expl.8.0', path('M200,180 C250,200 250,250 236,290 C250,340 230,390 200,410 C170,390 150,340 164,290 C150,250 150,200 200,180Z', PK), *(A(200 + s * 115, y, 200 + s * 62, y, RED, 7) for s in (-1, 1) for y in (290,)), circ(600, 290, 125, INK), circ(600, 290, 117, '#8fd0e8'), circ(600, 290, 105, PK), B(200, 90, 'only water inside', 27), B(600, 90, 'with surfactant', 27), B(200, 500, 'the wet walls', 26), B(200, 532, 'pull together', 26), B(600, 130, 'the sac opens easily', 26), lab(600, 520, 'surfactant (blue)', 600, 400, 'middle', 24))
put('expl.9.0', g(chest('out'), 400, 70, 1.1), lab(620, 90, 'windpipe', 416, 90), lab(20, 240, 'rib', 268, 210), lab(630, 300, 'lung', 490, 260), lab(20, 440, 'diaphragm', 270, 372), B(400, 530, 'tummy', 28))
put('expl.9.1', g(chest('in'), 400, 90, 1.02), B(400, 36, 'Breathing in', 32), A(400, 395, 400, 470, RED, 12), A(222, 215, 150, 170, INK, 8), A(578, 215, 650, 170, INK, 8), B(20, 130, 'ribs up', 26, a='start'), B(20, 160, 'and out', 26, a='start'), B(775, 130, 'ribs up', 26, a='end'), B(775, 160, 'and out', 26, a='end'), lab(20, 420, 'diaphragm', 240, 410), B(20, 452, 'goes down', 26, a='start'), B(640, 500, 'tummy', 26, a='start'), B(640, 530, 'comes out', 26, a='start'))
put('expl.9.2', g(chest('out'), 400, 90, 1.02), B(400, 36, 'Breathing out', 32), A(400, 440, 400, 350, RED, 12), A(160, 180, 226, 222, INK, 8), A(640, 180, 574, 222, INK, 8), B(20, 150, 'ribs come', 26, a='start'), B(20, 180, 'down', 26, a='start'), B(775, 150, 'ribs come', 26, a='end'), B(775, 180, 'down', 26, a='end'), lab(20, 440, 'diaphragm', 265, 380), B(20, 472, 'curves up', 26, a='start'), B(600, 500, 'tummy goes in', 26, a='start'))
def air():
    b = ''; y = 530; gap = 15
    k = 0
    while y > 20:
        n = int(780 / (gap * 1.5)); b += ''.join(dot(round(12 + (i + (k % 2) / 2) * gap * 1.5), round(y), 3.6, '#5b93d0') for i in range(n + 1)); y -= gap; gap *= 1.065; k += 1
    return b
put('expl.10.0', rect(0, 540, 800, 70, GRN, 0), air(), g(kid('down'), 400, 415, .38), T(400, 375, 'you'), T(780, 60, 'high up: dots far apart', 'end'), T(20, 440, 'down here: dots close', 'start'))
put('expl.10.1', path('M120,520 C180,420 250,400 400,400 L400,400 C470,400 500,430 500,470 C500,520 460,540 400,540 L130,600Z', SK), rect(410, 420, 82, 96, '#f7dcd0', 30), rect(400, 130, 100, 285, '#f4e3b8', 10), B(450, 235, 'rice', 32), B(450, 290, '1 kg', 36), A(450, 30, 450, 118, RED, 12), lab(560, 480, 'your thumbnail', 494, 470), B(530, 90, 'presses down', 28, RED, 'start'))
put('expl.10.2', g(chest('out', ribs=False), 400, 110, .9), *(A(400 + s * 320, y, 400 + s * 190, y) for s in (-1, 1) for y in (190, 290)), *(A(400 + s * 30, y, 400 + s * 92, y, ORG, 9) for s in (-1, 1) for y in (210, 280)), B(90, 130, 'air outside', 28, BLU), B(710, 130, 'air outside', 28, BLU), B(400, 560, 'orange arrows: the air inside presses back', 27, ORG))
def box(x, y, w, h, pts, c): return rect(x, y, w, h, '#fff', 6) + ''.join(dot(x + w * a, y + h * b, 10, BLU) for a, b in pts)
PT = [(a, b) for a in (.14, .38, .62, .86) for b in (.2, .5, .8)]
put('expl.11.0', box(70, 210, 190, 190, PT, 0), box(440, 130, 300, 350, PT, 0), A(285, 305, 420, 305, INK, 9), B(165, 170, 'less room', 30), B(590, 95, 'more room', 30), B(165, 450, '12 dots, close', 26), B(165, 482, 'press more', 26), B(590, 525, 'the same 12 dots,', 26), B(590, 557, 'spread out: press less', 26))
def side(mode):
    i = mode == 'in'
    return g(head(mouth=True), 130, -25, .42) + g(HAIR, 130, -25, .42) + path('M296,220 L302,262 C250,290 226,330 228,400 L224,610 L470,610 C486,500 486,330 430,290 L375,262 L372,220Z' if not i else 'M296,220 L302,262 C236,290 196,330 200,400 L196,610 L480,610 C496,500 496,330 436,290 L375,262 L372,220Z', SK) + (path('M322,290 C250,300 226,400 232,500 C300,530 400,540 450,490 C470,380 420,290 340,290Z', LG) if i else path('M322,300 C270,310 256,380 262,440 C300,420 390,420 430,450 C446,370 410,300 340,300Z', LG)) + P('M318,180 L322,310', GRY, 12) + P('M206,520 Q330,530 474,520' if i else 'M232,490 Q340,400 470,490', RED, 12)
for k, m in (('expl.11.1', 'in'), ('expl.11.2', 'out')):
    i = m == 'in'; c = BLU if i else ORG
    put(k, side(m), *((A(60, 140, 196, 118, c, 18), B(20, 200, 'air goes in', 30, c, 'start')) if i else (A(196, 118, 60, 140, c, 18), B(10, 200, 'air goes out', 30, c, 'start'))), B(520, 90, 'outside:', 28, a='start'), B(520, 124, 'presses harder' if i else 'presses less', 28, a='start'), B(520, 330, 'inside the lungs:', 28, a='start'), B(520, 364, 'presses less' if i else 'presses harder', 28, a='start'), L(512, 345, 410, 380, 2.5), lab(520, 540, 'diaphragm down' if i else 'diaphragm up', 470 if i else 440, 522 if i else 474))
def hundred(n, o, c, other):
    col = ['#dfe6ef'] * n + [BLU] * o + [ORG] * c + ['#8c8c8c'] * other
    return ''.join(rect(40 + (i % 10) * 46, 90 + (i // 10) * 46, 46, 46, col[i], 0) for i in range(100))
def key(rows): return ''.join(rect(530, y - 26, 32, 32, c, 2) + B(574, y, s, 25, a='start') + B(574, y + 32, t, 25, a='start') for y, c, s, t in rows)
put('expl.12.0', B(270, 60, 'Air you breathe in', 32), hundred(78, 21, 0, 1), key(((140, '#dfe6ef', 'nitrogen', '78 parts'), (260, BLU, 'oxygen', '21 parts'), (380, '#8c8c8c', 'other gases', '1 part'))))
put('expl.12.1', B(270, 60, 'Air you breathe out', 32), hundred(78, 16, 4, 2), key(((140, '#dfe6ef', 'nitrogen', 'about 78 parts'), (250, BLU, 'oxygen', 'about 16 parts'), (360, ORG, 'carbon dioxide', 'about 4 parts'), (470, '#8c8c8c', 'other gases', 'and rounding'))))
def cell():
    return circ(400, 300, 140, '#fdf0c0') + circ(420, 290, 42, '#d9b24e') + A(130, 200, 262, 245) + B(20, 180, 'oxygen', 30, BLU, 'start') + A(130, 400, 262, 355, GRN) + B(20, 440, 'sugar', 30, GRN, 'start') + A(538, 240, 670, 190, ORG) + B(570, 160, 'carbon dioxide', 28, ORG, 'start') + A(538, 355, 660, 400, TEAL) + B(660, 440, 'water', 30, TEAL, 'start') + B(400, 480, 'one cell', 32) + B(400, 540, 'it also gives warmth'.replace('it', 'this'), 26)
put('expl.13.0', cell()); put('term.25', cell())
def run(x=0, y=0, s=1):
    lim = lambda p, c, w: P(p, INK, w + 8) + P(p, c, w)
    return g(lim('M0,300 L-80,370 L-170,350', '#8a5a3c', 34) + lim('M0,300 L90,350 L70,470', '#a06a48', 34) + lim('M0,130 L-70,190 L-20,250', SK, 26) + path('M-40,110 C0,90 40,96 52,130 L40,300 L-50,300Z', ORG) + path('M-52,280 L44,280 L60,340 L0,330 L-50,350Z', '#3d5a80') + lim('M24,130 L90,190 L150,140', SK, 26) + circ(30, 36, 52, SK) + path('M-20,50 C-40,-30 40,-40 74,0 C40,-6 10,10 4,40Z', '#2b2320') + dot(58, 34, 5), x, y, s)
put('expl.14.0', run(300, 60, 1), *(dot(x, y, 10, ORG) for x, y in ((362, 380), (380, 430), (330, 350), (210, 424), (255, 400))), P('M350,350 C300,300 300,260 310,200', RED, 9), *(dot(x, y, 8, ORG) for x, y in ((312, 300), (304, 260), (308, 225))), A(309, 220, 312, 180, RED, 8), lab(560, 420, 'carbon dioxide', 396, 430), B(560, 452, '(orange dots)', 25, a='start'), lab(560, 270, 'blood (red)', 312, 270))
put('expl.14.1', g(head(False, False), 210, -30, .5), path('M322,98 C316,30 420,10 470,40 C520,70 510,130 480,140 L400,150 C360,140 330,140 322,98Z', '#f0b7c4'), path('M420,140 L470,140 L450,210 L425,210Z', RED), path('M400,260 L410,290 C250,290 200,330 190,420 L200,610 L690,610 L690,420 C680,330 600,290 500,290 L505,260Z', SK), g(path('M-10,0 C-60,0 -110,80 -110,190 C-60,170 -30,160 -10,160Z', LG) + path('M10,0 C60,0 110,80 110,190 C60,170 30,160 10,160Z', LG), 445, 320, 1), P('M310,530 Q445,420 580,530', RED, 13), P('M440,205 L446,300 L446,420', '#7a3fb0', 6), A(446, 400, 446, 462, '#7a3fb0', 6), P('M444,300 C520,290 590,330 600,380', '#7a3fb0', 6), A(594, 350, 602, 410, '#7a3fb0', 6), lab(560, 60, 'brain', 500, 70), lab(560, 190, 'base of the brain', 462, 178), lab(20, 300, 'signals', 436, 270), B(20, 332, '(purple)', 25, a='start'), lab(20, 560, 'diaphragm', 322, 522), B(785, 250, 'rib muscles', 25, a='end'), L(700, 262, 612, 395, 2.5))
def gx(t): return 130 + t * 105
def gy(v): return 480 - v * 8
put('expl.14.2', L(130, 110, 130, 480, 4), L(130, 480, 770, 480, 4), *(L(122, gy(v), 770, gy(v), 1.5, '#b9c2cf') + B(112, gy(v) + 9, str(v), 26, a='end') for v in (10, 20, 30, 40)), rect(gx(1), 112, 105, 366, '#fbe0b8', 0), P('M130,%d L%d,%d L%d,%d C%d,%d %d,%d %d,%d L760,%d' % (gy(20), gx(1), gy(20), gx(2), gy(40), gx(2.7), gy(24), gx(3.5), gy(21), gx(5), gy(20), gy(20)), RED, 8), B(gx(1.5), 150, 'running', 25), B(gx(.5), 460, 'sitting', 25), B(gx(3.8), 250, 'resting again', 26), *(B(gx(t), 512, str(t), 26) for t in range(7)), B(450, 556, 'minutes', 28), B(20, 70, 'breaths in one minute', 28, a='start'))
put('expl.15.0', g(head(False, False), 0, 0, 1), path('M300,210 C296,90 420,60 500,90 C590,120 610,230 570,290 C520,320 470,300 440,300 C380,310 310,290 300,210Z', '#f0b7c4'), P('M340,150 C380,130 400,170 440,140 M360,220 C400,200 440,240 480,200 M480,130 C520,150 520,180 560,190 M400,270 C440,250 470,280 510,260', '#c77f92', 5), path('M455,300 L505,300 L490,400 L462,400Z', RED), P('M476,400 L478,560', '#7a3fb0', 6), P('M330,120 C300,60 420,40 520,60 C640,100 660,300 640,400 C620,470 540,470 500,480', BLU, 6), A(520, 476, 484, 486, BLU, 6), A(478, 540, 478, 596, '#7a3fb0', 7), lab(20, 110, 'front: you decide', 326, 130), lab(10, 560, 'base: runs by itself', 462, 372), B(780, 560, 'to the breathing', 25, a='end'), B(780, 590, 'muscles', 25, a='end'))
def tube_wall(limp=False, x=0, w=800):
    b = rect(x, 440, w, 180, LG, 0) + ''.join(rect(x + i, 430, 78, 110, PK, 10) + circ(x + i + 39, 490, 13, RED) for i in range(4, w - 10, 82))
    for i in range(14, w - 10, 20):
        b += P(f'M{x+i},430 C{x+i},400 {x+i+4},380 {x+i+14},362', INK, 4) if not limp else P(f'M{x+i},430 C{x+i+2},420 {x+i+12},418 {x+i+20},424', INK, 4)
    return b
put('expl.16.0', tube_wall(), rect(-10, 300, 820, 62, '#d9efc4', 0), *(dot(x, y, r, '#6b5a45') for x, y, r in ((110, 320, 12), (240, 332, 8), (360, 314, 11), (520, 328, 9), (680, 318, 13))), A(330, 230, 560, 230, TEAL, 14), B(580, 242, 'to the throat', 28, TEAL, 'start'), lab(60, 250, 'mucus with dust', 110, 312), B(400, 200, '', 20), B(400, 582, 'cells of the wall', 28), B(640, 420, '', 20), lab(40, 120, 'cilia (tiny hairs)', 30, 380), B(700, 60, 'air in the tube', 26, BLU, 'end'))
put('expl.17.0', circ(270, 300, 240, '#4a3426'), circ(270, 300, 200, '#6a4c38'), dot(655, 300, 8, INK), B(270, 310, 'one hair', 34, '#fff6e0').replace('stroke-width:0', 'stroke-width:0'), B(270, 345, '(cut across)', 26, '#fff6e0'), B(655, 250, 'one speck', 30), B(655, 360, 'about 30 times', 27), B(655, 394, 'thinner', 27), L(655, 262, 655, 286, 2.5))
def puff(x, y, s=1, c='#8f9299'): return ''.join(dot(x + a * s, y - b * s, r * s, c) for a, b, r in ((0, 0, 12), (12, 24, 17), (-2, 50, 21), (18, 78, 25)))
def flame(x, y, s=1): return g(path('M-16,0 C-26,-30 -4,-40 0,-64 C10,-40 28,-28 16,0Z', ORG), x, y, s)
put('expl.17.1', rect(40, 160, 110, 70, '#4aa3df', 6), rect(150, 185, 50, 45, '#2f7fb5', 6), circ(75, 235, 17, INK), circ(165, 235, 17, INK), puff(24, 200, .6), B(130, 290, 'lorry', 27), path('M310,235 L330,195 L370,210 L400,180 L440,200 L470,235Z', '#9a8a70'), flame(385, 200, .7), puff(390, 140, .8), B(390, 290, 'burning rubbish', 27), rect(640, 150, 30, 80, RED, 4), L(655, 150, 668, 128, 4), *(L(672, 120, 672 + 34 * math.cos(a), 120 + 34 * math.sin(a), 4, ORG) for a in [k * .8 for k in range(8)]), puff(700, 110, .7), B(660, 290, 'firecracker', 27),
    rect(160, 440, 150, 90, '#b9694a', 2), rect(180, 370, 34, 74, '#b9694a', 2), puff(200, 360, .8), B(230, 575, 'factory chimney', 27), L(500, 525, 600, 505, 14, '#7a5230'), L(500, 505, 600, 525, 14, '#7a5230'), flame(550, 510, 1), el(550, 430, 62, 20, GRY), puff(620, 420, .8), B(560, 575, 'wood fire', 27))
put('expl.17.2', tube_wall(False, 0, 390), tube_wall(True, 410, 400), rect(390, 0, 20, 610, '#fff6e0', 0), rect(0, 320, 390, 42, '#d9efc4', 0), rect(410, 290, 400, 130, '#c9c99a', 0), *(dot(x, 338, 8, '#6b5a45') for x in (60, 190, 310)), *(dot(430 + (i * 83) % 350, 306 + (i * 37) % 100, 7, '#4b4038') for i in range(18)), A(110, 260, 290, 260, TEAL), B(195, 60, 'clean air', 32), B(600, 60, 'smoke', 32), B(195, 235, 'mucus moves up', 26), B(600, 235, 'mucus stays', 26), lab(195, 150, 'cilia stand and push', 60, 385, 'middle', 25) if False else B(195, 150, 'cilia push', 26), B(600, 150, 'cilia slow, limp', 26), L(195, 162, 30, 380, 2.5) if False else '', B(195, 582, 'wall of the tube', 25), B(600, 582, 'wall of the tube', 25))
def cook(x, y, s=.42): return g(kid('down', '#9a5fc0'), x, y, s)
put('expl.18.0', L(400, 30, 400, 570, 4), cook(110, 300), L(220, 480, 320, 460, 14, '#7a5230'), L(220, 460, 320, 480, 14, '#7a5230'), flame(270, 464, 1), el(270, 385, 56, 18, GRY), *(puff(a, b, s) for a, b, s in ((320, 360, 1), (200, 300, 1), (60, 200, 1), (300, 220, 1), (150, 180, .9))), B(200, 540, 'wood fire, no chimney', 27), cook(480, 300), rect(570, 410, 160, 70, GRY, 6), P('M610,408 L620,396 M640,408 L640,394 M670,408 L662,396', BLU, 5), el(645, 384, 56, 16, '#9aa4b5'), path('M560,250 L740,250 L690,180 L610,180Z', '#b9c2cf'), rect(628, 40, 44, 142, '#b9c2cf', 0), A(650, 360, 650, 270, '#8f9299', 7), B(600, 540, 'gas stove, chimney', 27), B(540, 90, 'chimney', 25), B(0, 0, '', 20))
import random; random.seed(4)
NET = ''.join(P(f'M{random.randint(-20,820)},{random.choice([150,470])} C{random.randint(0,800)},{random.randint(150,300)} {random.randint(0,800)},{random.randint(300,470)} {random.randint(-20,820)},{random.choice([150,470])}', '#8fb0c8', random.choice([4, 6, 8])) for _ in range(46))
put('expl.18.1', NET, *(dot(random.randint(40, 760), random.randint(170, 330), 9, '#4b4038') for _ in range(20)), *(dot(x, y, 9, '#4b4038') for x, y in ((90, 70), (230, 100), (640, 60), (720, 95))), A(400, 30, 400, 130), B(420, 70, 'dirty air', 28, BLU, 'start'), A(400, 485, 400, 560), B(420, 540, 'cleaner air, to your nose', 28, BLU, 'start'), rect(20, 275, 290, 46, '#fff6e0', 8), B(165, 307, 'threads of the mask', 26))
def dotbox(x0, x1, y0, y1, n): return ''.join(dot(x0 + (x1 - x0) * ((i * .6180339) % 1), y0 + (y1 - y0) * (i + .5) / n, 5, BLU) for i in range(n))
put('expl.19.0', rect(0, 480, 400, 130, '#7cc4ee', 0), path('M240,480 L400,480 L400,610 L180,610Z', '#e8cf9a'), path('M400,610 L400,420 L520,300 L600,230 L680,290 L810,210 L810,610Z', '#a79a8c'), path('M560,265 L600,230 L640,260 L615,275 L600,262 L585,280Z', '#fff'), L(400, 0, 400, 610, 4), dotbox(20, 380, 250, 470, 150), dotbox(420, 790, 50, 215, 62), g(kid('down'), 320, 440, .22), g(kid('down', TEAL), 680, 215, .22), B(195, 60, 'by the sea', 30), B(195, 96, 'air packed closely', 25), B(590, 420, 'Leh, 3,500 metres up', 27), B(590, 456, 'air spread thinner', 25))
put('expl.19.1', *(circ(x, 280, 165, '#fff') + ''.join(dot(x + 105 * math.cos(a), 280 + 105 * math.sin(a), 15, BLU) for a in [k * 2 * math.pi / m for k in range(m)]) + ''.join(dot(x + e, 280 + f, 15, BLU) for e, f in ex) for x, m, ex in ((200, 6, [(-35, 20), (35, 20), (0, -40)]), (600, 5, [(0, 0)]))), B(200, 70, 'one breath by the sea', 28), B(600, 70, 'one breath in Leh', 28), B(200, 500, '9 dots', 32), B(600, 500, '6 dots', 32), B(400, 560, 'same size, less air', 30))
def wall4(x, s, t, c): return rect(x, 230, 170, 200, '#bfe3f5' if c else '#eef6fb', 0) + rect(x, 330, 170, 20, '#d77d78', 0) + rect(x, 350, 170, 90, '#f3b0aa', 0) + ''.join(dot(x + a, b, 10, BLU) for a, b in ((35, 260), (120, 255), (70, 295), (50, 390), (130, 400))) + A(95, 0, 95, 1, BLU, 1) * 0 + A(x + 95, 300, x + 95, 385, BLU, 7) + B(x + 85, 180, s, 25) + B(x + 85, 212, t, 25)
put('expl.20.0', wall4(20, 'fish', 'gill', 1), wall4(217, 'earthworm', 'damp skin', 0), wall4(413, 'insect', 'end of a tube', 0), wall4(610, 'you', 'air sac', 0), B(400, 90, 'outside is at the top, the body is below', 27), lab(400, 510, 'thin, wet wall', 300, 346, 'middle', 28), B(400, 560, 'blue dots: oxygen', 27, BLU))
def pore(x, o):
    k = 74 if o else 14
    return (''.join(path(f'M{x},150 C{x+s*(k+70)},170 {x+s*(k+70)},410 {x},430 C{x+s*k},380 {x+s*k},200 {x},150Z', GRN) + ''.join(dot(x + s * (k * .8 + 32), y, 8, '#2f7a35') for y in (230, 290, 350)) for s in (-1, 1)))
put('expl.21.0', rect(0, 100, 800, 380, '#cfe5b5', 0), el(200, 290, 50, 110, '#3d4a2f'), pore(200, 1), pore(600, 0), B(200, 60, 'open', 34), B(600, 60, 'closed', 34), lab(400, 540, 'guard cells', 250, 420, 'middle'), L(420, 515, 640, 410, 2.5), lab(400, 180, 'pore', 215, 270, 'middle'))
OUT['term.36'] = OUT['expl.21.0']
def plant(x): return rect(x - 50, 440, 100, 90, '#c0683f', 6) + L(x, 440, x, 230, 10, GRN) + ''.join(el(x + s * 52, y, 50, 22, GRN, -s * 25) for s, y in ((-1, 390), (1, 340), (-1, 290), (1, 245)))
put('expl.22.0', rect(0, 0, 400, 610, '#dff1fb', 0), rect(400, 0, 400, 610, '#39456e', 0), circ(60, 60, 34, '#ffd84a'), circ(740, 60, 28, '#f4f0dc'), plant(200), plant(600), B(200, 60, 'day', 34), B(600, 60, 'night', 34, '#fff'),
    A(265, 300, 385, 250, BLU, 18), B(390, 185, 'oxygen out', 25, BLU, 'end'), A(385, 370, 275, 380, BLU, 5), B(390, 430, 'a little in', 24, BLU, 'end'), A(20, 240, 130, 280, ORG, 18), B(10, 180, 'carbon', 25, ORG, 'start'), B(10, 210, 'dioxide in', 25, ORG, 'start'), A(125, 400, 20, 420, ORG, 5), B(10, 470, 'a little out', 24, ORG, 'start'),
    A(780, 370, 672, 370, '#7cc0ff', 5), B(790, 420, 'oxygen in', 25, '#9fd0ff', 'end'), A(530, 370, 425, 370, '#ffb45c', 5), B(412, 300, 'carbon', 25, '#ffc27a', 'start'), B(412, 330, 'dioxide out', 25, '#ffc27a', 'start'))
put('expl.25.0', rect(40, 150, 190, 230, GRY, 12), rect(65, 175, 140, 80, '#3d7fb0', 6), P('M75,220 L105,220 L120,190 L140,240 L155,215 L195,215', '#aef0c0', 5), circ(90, 300, 14, '#fff'), circ(135, 300, 14, '#fff'), circ(180, 300, 14, '#fff'), B(135, 430, 'ventilator', 28), P('M230,200 C320,80 420,60 500,110 L545,160', INK, 24), P('M230,200 C320,80 420,60 500,110 L545,160', '#bfe3f5', 16), A(330, 50, 440, 30, BLU, 9), B(460, 42, 'air', 28, BLU, 'start'), g(chest('in', ribs=False), 560, 200, .8), lab(290, 330, 'lungs', 480, 340, 'start'), A(560, 250, 560, 310, BLU, 9))
put('expl.25.1', P('M70,80 L70,180 L330,180', INK, 22), P('M70,80 L70,180 L330,180', '#bfe3f5', 14), A(110, 130, 220, 130, BLU, 8), B(110, 100, 'air comes in', 26, BLU, 'start'), circ(400, 180, 82, SK), P('M352,120 C380,95 420,95 448,120', '#2b2320', 12), P('M372,165 Q382,172 392,165 M412,165 Q422,172 432,165', INK, 4), P('M385,215 Q400,222 415,215', INK, 4), rect(330, 182, 130, 14, '#bfe3f5', 6), P('M460,190 L640,190 L640,460', INK, 22), P('M460,190 L640,190 L640,460', '#bfe3f5', 14), rect(560, 330, 160, 220, '#fff', 8), rect(560, 380, 160, 170, '#7cc4ee', 4), P('M640,300 L640,460', INK, 22), P('M640,300 L640,470', '#bfe3f5', 14), *(circ(x, y, r, '#eaf7fd') for x, y, r in ((660, 480, 9), (680, 450, 11), (665, 415, 8), (610, 470, 9), (600, 430, 10), (690, 400, 8))), lab(330, 470, 'bubbles in water', 592, 450, 'start') if False else B(300, 470, 'bubbles in water', 27, a='start'), L(535, 462, 590, 440, 2.5), B(300, 300, 'the baby', 27, a='start'), B(300, 332, 'breathes here', 27, a='start'))
put('hook', g(kid('chesttummy', TEAL), 400, 130, 1.3), A(210, 200, 388, 156, BLU, 9), B(105, 170, 'air goes in', 30, BLU, 'start'), lab(40, 380, 'hand on chest', 350, 350), lab(570, 500, 'hand on tummy', 446, 474))

# ---- the bottle chest
def bottle(x, y, sheet=0, hole='tape', bal='rest', s=1):  # neck at the top; sheet: 0 flat, 1 down, -1 up
    b = path('M-28,0 L-28,40 C-80,70 -90,100 -90,140 L-90,330 L90,330 L90,140 C90,100 80,70 28,40 L28,0Z', '#e2f2fb')
    if bal == 'rest': b += path('M-20,0 C-16,50 -26,70 -24,110 C-22,150 22,150 24,110 C26,70 16,50 20,0Z', '#ef7fa3')
    else: b += path('M-20,0 L-16,50 L16,50 L20,0Z', '#ef7fa3') + B(0, 160, '?', 80, RED)
    b += rect(-34, -8, 68, 16, '#ef7fa3', 7)
    q = {0: 334, 1: 430, -1: 240}[sheet]
    b += P(f'M-90,326 Q0,{q} 90,326', INK, 12) + P(f'M-90,326 Q0,{q} 90,326', '#9a5fc0', 6) + rect(-96, 306, 192, 14, '#b5793c', 6)
    b += circ(62, 215, 11, '#3a3f55') if hole == 'open' else rect(44, 198, 38, 34, '#f2d16b', 3)
    return g(b, x, y, s)
put('setup.e1.0', bottle(400, 90, 0, 'tape', 'rest', 1.25), lab(535, 90, 'mouth of the balloon', 446, 90, 'start', 24), B(535, 120, 'folded over', 24, a='start'), lab(40, 200, 'balloon: the lung', 372, 200, 'start', 25), lab(560, 260, 'tape over', 502, 350, 'start', 25), B(560, 290, 'the hole', 25, a='start'), lab(40, 400, 'bottle: the chest', 288, 400, 'start', 24), lab(40, 490, 'rubber band', 280, 484, 'start', 25), lab(560, 560, 'sheet: diaphragm', 430, 508, 'start', 25))
put('setup.e1.1', *(bottle(x, 110, sh, h, '?', .85) + B(x, 60, t, 34) + B(x, 530, u, 25) + B(x, 562, v, 25) for x, sh, h, t, u, v in ((140, 1, 'tape', 'A', 'sheet down', 'hole covered'), (400, -1, 'tape', 'B', 'sheet up', 'hole covered'), (660, 1, 'open', 'C', 'sheet down', 'hole open'))))
for n, sh, h, t, ar in ((2, 1, 'tape', 'hole covered', (400, 470, 400, 580)), (3, -1, 'tape', 'hole covered', (400, 590, 400, 480)), (4, 1, 'open', 'hole open', (400, 470, 400, 580))):
    put(f'setup.e1.{n}', bottle(400, 50, sh, h, '?', 1.2), A(*ar, RED, 13), B(430, 575, 'pull down' if sh == 1 else 'push up', 30, RED, 'start'), lab(570, 300, t, 490, 308), L(200, 455, 130, 455, 0) , B(40, 90, 'Test ' + 'ABC'[n - 2], 36, a='start'))
LINES = page('What happened?', ['I thought', 'I saw', 'I think this is because'], 200, 120)
put('setup.e1.5', LINES); put('setup.e2.5', LINES)
# ---- count my breaths
put('setup.e2.1', page('My three guesses', ['Sitting still: ____ breaths a minute', 'After jogging: ____ breaths a minute', 'Back to resting after ____ minutes'], 200, 120).replace('font-size:27px', 'font-size:28px'))
put('setup.e2.2', *(rect(x, 230, w, 110, c, 6) + B(x + w / 2, 275, s, 27) + B(x + w / 2, 312, t, 25) for x, w, c, s, t in ((40, 180, '#bfe3f5', 'count', '30 seconds'), (220, 360, '#fff', 'wait, go on drawing', '1 minute'), (580, 180, '#bfe3f5', 'count', '30 seconds'))), B(400, 130, 'You draw all the time', 32), B(130, 400, '× 2', 36, RED), B(670, 400, '× 2', 36, RED), B(400, 480, '30 seconds × 2 = 1 minute', 30))
put('setup.e2.3', L(120, 560, 680, 560, 5), run(330, 70, 1), clock(660, 140, 70, 1), B(660, 250, '1 minute', 28), B(40, 110, 'knees up high', 28, a='start'))
put('setup.e2.4', table(['When', 'in 30 seconds', 'in 1 minute'], ['resting, 1st', 'resting, 2nd', 'after jogging', '1 minute later', '2 minutes later', '3 minutes later'], first=250))
# ---- the breath bottle
def tub(x=400): return path(f'M{x-230},360 L{x+230},360 L{x+190},580 L{x-190},580Z', '#eaf3f8') + path(f'M{x-218},420 L{x+218},420 L{x+190},580 L{x-190},580Z', '#8fcdf0')
def inv(level, x=400): return path(f'M{x-85},60 L{x+85},60 L{x+85},330 C{x+80},380 {x+32},390 {x+32},420 L{x+32},480 L{x-32},480 L{x-32},420 C{x-32},390 {x-80},380 {x-85},330Z', '#8fcdf0')
put('setup.e3.0', tub(), inv(0), P('M400,300 L400,530 L560,530 L650,330', INK, 15), P('M400,300 L400,530 L560,530 L650,330', RED, 9), lab(560, 110, 'bottle full of water', 490, 130, 'start', 25), lab(600, 270, 'you blow here', 652, 322, 'start', 25), lab(20, 330, 'neck under water', 366, 450, 'start', 25), lab(20, 240, 'straw', 392, 320))
put('setup.e3.1', path('M130,180 L330,180 L310,480 L150,480Z', '#e2f2fb'), *(L(150 + i * 4, 480 - y, 190, 480 - y, 4) + B(205, 489 - y, t, 24, a='start') for i, (y, t) in enumerate(((220, '200 ml'), (110, '100 ml')))), B(230, 130, 'your cup', 30), B(400, 250, 'biggest breath:', 29, a='start'), L(400, 310, 560, 310, 3), B(575, 312, 'cups', 29, a='start'), B(400, 400, 'one quiet breath:', 29, a='start'), L(400, 460, 560, 460, 3), B(575, 462, 'cups', 29, a='start'), B(230, 560, 'ml means millilitres', 25))
def blower(x, y, s=1): return g(head(True, False), x, y, s) + g(HAIR, x, y, s)
def tube2(d): return P(d, INK, 15) + P(d, RED, 9)
up = path('M548,210 L612,210 L612,250 C612,275 670,280 675,330 L675,570 L485,570 L485,330 C490,280 548,275 548,250Z', '#e2f2fb')
put('setup.e3.2', g(head(False, True) + HAIR, 50, 110, .5), tube2('M166,306 L90,340 L45,430'), A(130, 370, 75, 445, BLU, 7), B(200, 60, '1. four quiet', 28), B(200, 94, 'breaths out', 28), L(400, 20, 400, 590, 3), B(600, 60, '2. count the cups', 28), B(600, 94, 'that fill it again', 28), up, rect(485, 420, 190, 150, '#8fcdf0', 4), g(path('M-60,-50 L60,-50 L48,50 L-48,50Z', '#bfe3f5'), 690, 170, .9, -60), P('M640,160 C600,170 582,180 580,420', '#8fcdf0', 12))
put('setup.e3.3', g(head(False, True) + HAIR, 290, 30, .8), tube2('M476,338 L280,370 L150,520'), A(330, 410, 200, 520, BLU, 12), B(40, 110, 'biggest breath:', 32, a='start'), B(40, 150, 'all of it out', 32, a='start'), B(40, 575, 'to the bottle', 27, a='start'))
put('setup.e3.4', *(rect(60, y, 680, 110, '#fffdf5', 10) + B(90, y + 65, s, 30, a='start') + L(x, y + 72, x + 130, y + 72, 3) + B(x + 142, y + 66, 'ml', 30, a='start') for y, s, x in ((50, 'four quiet breaths', 500), (230, 'one quiet breath', 500), (420, 'biggest breath', 500))), A(400, 164, 400, 226, RED, 7), B(425, 206, 'divide by 4', 28, RED, 'start'))
# ---- the board game
def strip(cols=None, y=250):
    return ''.join(rect(20 + (i % 7) * 109, y + (i // 7) * 130, 105, 105, (cols or {}).get(i + 1, '#fff'), 8) + B(72 + (i % 7) * 109, y + 66 + (i // 7) * 130, str(i + 1), 38) for i in range(14))
def pawn(x, y, c): return path(f'M{x-15},{y+22} L{x},{y-14} L{x+15},{y+22}Z', c) + circ(x, y - 18, 11, c)
put('setup.g1.0', strip(y=230), *(pawn(38 + i * 23, 200, c) for i, c in enumerate((RED, BLU, GRN, '#f2c62e'))), B(150, 190, 'everyone starts on square 1', 28, a='start'), B(400, 110, '1 is the nostril, 14 is the air sac', 30), B(400, 540, 'lay all 14 in one long line', 27))
put('setup.g1.1', g(head(), 110, -40, .52), g(HAIR, 110, -40, .52), path('M312,272 L316,300 C190,300 60,330 40,420 L40,610 L664,610 L664,420 C640,330 500,300 412,300 L412,272Z', SK), g(LUNGS, -49, 30), rect(338, 180, 26, 180, GRY, 6), tree(351, 356, 62, -.75, 5, 13), tree(351, 356, 62, .75, 5, 13), *(L(x, y, a, b, 2.5) + circ(x, y, 26, '#fff') + B(x, y + 10, n, 28) for n, x, y, a, b in (('1', 130, 130, 218, 128), ('5', 500, 120, 358, 165), ('7', 500, 220, 364, 250), ('9', 220, 260, 348, 352), ('14', 720, 520, 470, 480))))
put('setup.g1.2', *(rect(60 + i * 5, 90 - i * 5, 170, 220, '#bfe3f5', 10) for i in range(4)), B(160, 200, 'move', 30), B(160, 235, 'cards', 30), *(rect(560 + i * 5, 90 - i * 5, 170, 220, '#f7d9a8', 10) for i in range(4)), B(660, 200, 'question', 30), B(660, 235, 'cards', 30), rect(310, 90, 170, 220, '#fff', 10), B(395, 210, 'Move 2', 34), *(rect(130 + i * 140, 420, 120, 120, '#fff', 8) + B(190 + i * 140, 520, str(i + 3), 34) for i in range(4)), pawn(190, 440, RED), P('M200,400 C260,340 400,340 460,395', RED, 5), A(455, 385, 470, 410, RED, 5))
put('setup.g1.3', strip({**{k: '#bfe5b0' for k in (2, 3, 6, 7, 9, 11)}, **{k: '#f6b3ac' for k in (8, 12)}, **{k: '#f7d9a8' for k in (4, 5, 10, 13)}}, 150), *(rect(60, y, 34, 34, c, 4) + B(110, y + 27, s, 27, a='start') for y, c, s in ((430, '#bfe5b0', 'moves you forward'), (480, '#f6b3ac', 'can send you back'), (530, '#f7d9a8', 'asks you a question'))))
# ---- two nostrils
put('setup.a1.0', rect(200, 40, 400, 520, '#eaf3f8', 14), L(200, 220, 600, 220, 5), L(200, 400, 600, 400, 5), el(400, 380, 130, 20, GRY), el(400, 376, 92, 11, '#eef1f5'), B(400, 300, 'steel plate', 28), B(400, 90, 'fridge', 30), clock(700, 130, 60, 1 / 6), B(700, 230, '10 minutes', 26))
put('setup.a1.1', g(head(True, True) + HAIR, 260, -30, .85), el(390, 275, 150, 14, GRY) if False else rect(255, 296, 175, 14, GRY, 6), A(436, 250, 400, 290, BLU, 6), B(40, 110, 'breathe out once', 28, a='start'), B(40, 144, 'through your nose', 28, a='start'), lab(40, 400, 'cold plate, held flat', 300, 312))
def plate(x, y, r): return circ(x, y, r, GRY) + circ(x, y, r * .8, '#eef1f5')
put('setup.a1.2', rect(70, 30, 660, 540, '#fffdf5', 10), plate(400, 270, 190), dashed([(400, 125), (400, 415)], '#8a93a5'), B(320, 190, 'left', 27), B(480, 190, 'right', 27), B(110, 530, 'time: ________', 30, a='start'), B(560, 530, 'draw the patches', 25))
put('setup.a1.3', rect(40, 60, 720, 480, '#fffdf5', 10), plate(220, 290, 140), plate(580, 290, 140), B(220, 120, 'first time', 29), B(580, 120, 'a few hours later', 29), B(220, 490, 'time: ____', 28), B(580, 490, 'time: ____', 28))
# ---- the air path in wool
def outline(): return rect(30, 20, 740, 560, '#fffdf5', 6) + P('M400,40 C330,40 320,110 340,160 C350,190 364,200 366,214 L366,240 C260,250 190,270 180,350 L180,575 M400,40 C470,40 480,110 460,160 C450,190 436,200 434,214 L434,240 C540,250 610,270 620,350 L620,575', INK, 5)
WOOL = P('M400,120 C396,170 404,220 400,330', ORG, 9)
put('setup.a2.0', outline(), WOOL, *(rect(x, y, w, 40, '#f7e9a8', 4) + B(x + w / 2, y + 29, s, 25) + L(x + (w if x < 400 else 0), y + 20, 400 + (-8 if x < 400 else 8), ty, 2.5) for x, y, w, s, ty in ((60, 90, 100, 'nose', 122), (620, 130, 110, 'throat', 172), (50, 190, 140, 'voice box', 212), (600, 230, 140, 'windpipe', 270))), lab(640, 440, 'wool', 404, 320))
put('setup.a2.1', outline(), WOOL, P('M376,300 C310,290 220,360 214,520 C250,560 340,550 370,510Z M424,300 C490,290 580,360 586,520 C550,560 460,550 430,510Z', INK, 4), P('M400,330 L320,390 M400,330 L480,390 M320,390 L276,450 M320,390 L350,460 M480,390 L450,460 M480,390 L524,450', '#6c7f9a', 8), B(695, 395, '2 tubes', 27, RED), B(695, 465, '4 tubes', 27, RED), B(50, 70, 'Go on until you', 25, a='start'), B(50, 102, 'have done 5 splits', 25, a='start'))
put('setup.a2.2', circ(300, 290, 130, PK), P('M150,400 C240,470 370,460 450,370', INK, 32), P('M150,400 C240,470 370,460 450,370', RED, 24), B(300, 290, 'air sac', 28), lab(80, 520, 'blood tube', 250, 445), A(560, 200, 700, 200, BLU, 9), B(560, 165, 'blue: oxygen', 28, BLU, 'start'), A(560, 360, 700, 360, ORG, 9), B(530, 310, 'orange:', 28, ORG, 'start'), B(530, 400 + 10, 'carbon dioxide', 28, ORG, 'start'), B(560, 500, 'Which way does', 27, a='start'), B(560, 534, 'each one go?', 27, a='start'))
put('setup.a2.3', outline(), WOOL, P('M376,300 C310,290 220,360 214,520 C250,560 340,550 370,510Z M424,300 C490,290 580,360 586,520 C550,560 460,550 430,510Z', INK, 4), tree(400, 330, 62, -.85, 5, 9), tree(400, 330, 62, .85, 5, 9), path('M800,60 L540,80 C500,82 430,100 420,112 C412,126 424,136 440,134 L560,130 L580,170 L800,190Z', SK), B(60, 90, 'start at the nose', 27, a='start'))
# ---- feel the diaphragm
put('setup.a3.0', rect(0, 450, 800, 160, '#e2c79a', 0), P('M250,410 L620,410', INK, 84), P('M250,410 L620,410', TEAL, 76), P('M610,420 L770,430', INK, 46), P('M610,420 L770,430', '#3d5a80', 38), g(face(), 170, 400, 1, -90), rect(380, 340, 130, 24, RED, 4), lab(560, 260, 'light book', 500, 342), Q(445, 300, 80), P('M250,430 L350,436', INK, 30), P('M250,430 L350,436', SK, 22), B(400, 560, 'watch the book', 30))
put('setup.a3.1', g(kid('ribs', BLU), 400, 130, 1.3), lab(570, 480, 'hands on your ribs', 500, 445, 'start', 25), B(40, 90, 'breathe in and out', 28, a='start'))
put('setup.a3.2', P('M40,200 C200,180 400,215 760,200', WOOD, 9), L(330, 170, 330, 235, 6, RED), L(560, 170, 560, 235, 6, RED), B(310, 140, 'mark: breathed out', 25, a='middle'), B(600, 90, 'mark: breathed in', 25), L(560, 102, 560, 165, 2.5), rect(300, 260, 440, 80, '#f4d35e', 4), *(L(330 + i * 11.5, 262, 330 + i * 11.5, 300 if i % 10 == 0 else 284, 3) for i in range(35)), B(330, 330, '0', 24), B(445, 330, '?', 26), B(520, 430, 'measure from mark to mark', 27), B(130, 260, 'string', 27))
def outl(x): return P(f'M{x-30},120 L{x-30},160 C{x-100},180 {x-130},200 {x-130},260 L{x-120},470 M{x+30},120 L{x+30},160 C{x+100},180 {x+130},200 {x+130},260 L{x+120},470', INK, 5)
put('setup.a3.3', rect(30, 40, 740, 530, '#fffdf5', 10), outl(220), outl(580), B(220, 95, 'breathing in', 29), B(580, 95, 'breathing out', 29), Q(220, 340), Q(580, 340), B(400, 535, 'draw the diaphragm in both', 27))
# ---- sort ten
PILES = ('lungs', 'gills', 'damp skin', 'air holes', 'pores'); PC = ('#f7cdc8', '#bfe3f5', '#f1d3b0', '#dcd0ee', '#cfe5b5')
def piles(y): return ''.join(rect(16 + i * 156, y, 146, 130, PC[i], 8) + B(89 + i * 156, y + 74, p, 25) for i, p in enumerate(PILES))
NM = ('goat', 'person', 'rohu fish', 'earthworm', 'cockroach', 'frog', 'mudskipper', 'mango leaf', 'mangrove', 'tadpole')
put('setup.a4.0', *(rect(16 + (i % 5) * 156, 60 + (i // 5) * 100, 146, 62, '#fffdf5', 4) + B(89 + (i % 5) * 156, 100 + (i // 5) * 100, n, 24) for i, n in enumerate(NM)), B(400, 330, 'five sheets for the piles', 28), piles(380))
put('setup.a4.1', rect(290, 70, 220, 80, '#fffdf5', 4), B(400, 120, 'earthworm', 32), Q(400, 270, 90), *(A(400 + (i - 2) * 40, 290, 89 + i * 156, 380, '#8a93a5', 4) for i in range(5)), piles(400))
put('setup.a4.2', piles(160), Q(400, 430, 110), B(400, 500, 'What is the same in all five?', 32))
# ---- yawn notes
put('setup.a5.1', rect(40, 60, 420, 200, '#fff', 30), poly([(120, 256), (110, 320), (190, 256)], '#fff'), B(250, 120, '1. When do you yawn', 27), B(250, 152, 'the most?', 27), B(250, 200, '2. Do you yawn when', 27), B(250, 232, 'someone else yawns?', 27), rect(420, 320, 340, 130, '#dff0d8', 30), poly([(660, 446), (700, 510), (710, 446)], '#dff0d8'), *(dot(540 + i * 50, 385, 10) for i in range(3)), B(40, 540, 'write down what they say', 30, a='start'))
put('setup.a5.2', page('What five people said', ['Yes to question 2: ____ out of 5', 'Most of them yawn when', 'I think we yawn because'], 200, 120))
# ---- dust cards
def card(x, y, s, w=150): return rect(x, y, w, w, '#fff', 4) + rect(x + w * .33, y + w * .33, w * .34, w * .34, '#fff', 0) + (B(x + w / 2, y + w + 32, s, 25) if s else '')
put('setup.p1.0', rect(60, 90, 330, 330, '#fff', 6), f'<rect x="64" y="94" width="322" height="322" fill="#f5e9a8" opacity=".6"/>', rect(180, 210, 90, 90, 'none', 0), B(225, 196, '2 cm', 27), path('M560,430 L380,300 C366,286 380,270 396,278 L480,320 L600,330 L700,420Z', SK), lab(440, 130, 'thin layer of jelly', 340, 150), B(225, 470, 'front', 28), B(460, 510, 'On the back write:', 25, a='start'), B(460, 542, 'window, kitchen,', 25, a='start'), B(460, 574, 'bedroom, closed box', 25, a='start'))
def place(x, y, t, pic): return rect(x, y, 370, 270, '#fffdf5', 8) + pic + B(x + 185, y + 258, t, 27)
def sm(x, y): return path(f'M{x-34},{y+14} L{x-20},{y-10} L{x+34},{y-10} L{x+20},{y+14}Z', '#fff')
put('setup.p1.1', place(20, 15, 'window', rect(120, 40, 160, 120, '#bfe3f5', 2) + L(200, 40, 200, 160, 5) + rect(80, 185, 240, 16, WOOD, 2) + sm(200, 172)), place(410, 15, 'kitchen', rect(450, 185, 290, 16, WOOD, 2) + rect(470, 145, 90, 40, GRY, 4) + el(515, 128, 34, 14, '#9aa4b5') + sm(680, 172)), place(20, 310, 'bedroom', rect(50, 440, 170, 50, '#9a5fc0', 8) + rect(50, 400, 20, 110, WOOD, 2) + rect(60, 424, 50, 22, '#fff', 6) + rect(260, 470, 100, 14, WOOD, 2) + sm(310, 457)), place(410, 310, 'closed box', rect(490, 400, 210, 110, '#d6e9f5', 6) + rect(480, 384, 230, 20, '#4aa3df', 4) + sm(595, 485)))
put('setup.p1.2', rect(60, 80, 420, 420, '#fff', 6), rect(180, 200, 180, 180, '#fffbe2', 0), *(dot(x, y, 6) for x, y in ((210, 230), (300, 250), (250, 320), (330, 350), (100, 130), (420, 160), (130, 440), (440, 400), (400, 300))), circ(270, 290, 150, 'none'), L(376, 396, 500, 530, 20, WOOD), B(510, 170, 'inside the square:', 25, a='start'), B(510, 204, 'count these', 25, a='start'), B(510, 290, 'outside the square:', 25, a='start'), B(510, 324, 'do not count', 25, a='start'), B(270, 555, 'an example', 25))
T4 = ['after waking', 'after play', 'afternoon', 'before bed']
put('setup.p2.0', table(['breaths a minute', 'Day 1', 'Day 2', 'Day 3'], T4, first=250))
put('setup.p2.1', rect(290 + 157, 70, 157, 460, '#fbe0b8', 0), table(['breaths a minute', 'Day 1', 'Day 2', 'Day 3'], T4, first=250).replace('fill="#fffdf5"', 'fill="none"'), B(525, 46, 'fill this one today', 27, RED))
put('setup.p2.2', L(130, 70, 130, 460, 4), L(130, 460, 780, 460, 4), *(L(122, 460 - v * 8, 780, 460 - v * 8, 1.5, '#b9c2cf') + B(112, 469 - v * 8, str(v), 26, a='end') for v in (10, 20, 30, 40)), *(rect(150 + k * 160 + j * 42, 444, 40, 16, (ORG, BLU, GRN)[j], 0) for k in range(4) for j in range(3)), T(450, 290, 'draw each bar up from here'), A(450, 310, 450, 420, RED, 6), *(B(212 + k * 160, 496, t, 24) for k, t in enumerate(('waking', 'play', 'afternoon', 'bed'))), B(20, 44, 'breaths in one minute', 27, a='start'), *(rect(170 + i * 190, 530, 30, 30, c, 2) + B(212 + i * 190, 555, f'Day {i+1}', 27, a='start') for i, c in enumerate((ORG, BLU, GRN))))
# ---- cloth filter
def cup(x, y, s=1, rot=0, flour=True): return g((path('M-70,-90 L70,-90 L52,90 L-52,90Z', '#e8f3fa')) + (path('M-56,50 L56,50 L52,90 L-52,90Z', '#fff') if flour else '') + path('M-82,-96 L82,-96 L92,-40 L60,-56 L30,-40 L0,-58 L-30,-40 L-60,-56 L-92,-40Z', '#f2c9a0') + rect(-74, -84, 148, 12, RED, 5), x, y, s, rot)
put('setup.ch1.0', cup(400, 300, 1.8), lab(590, 140, 'cloth', 530, 150), lab(600, 230, 'rubber band', 532, 160), lab(600, 420, 'flour', 480, 430), lab(60, 330, 'cup', 300, 330))
put('setup.ch1.1', rect(150, 510, 500, 40, '#262a3a', 4), g(path('M-70,-90 L70,-90 L52,90 L-52,90Z', '#e8f3fa') + path('M-68,-76 L68,-76 L62,-36 L-62,-36Z', '#fff') + path('M-82,-96 L82,-96 L92,-40 L60,-56 L30,-40 L0,-58 L-30,-40 L-60,-56 L-92,-40Z', '#f2c9a0') + rect(-74, -84, 148, 12, RED, 5), 400, 220, 1.2, 180), L(560, 345, 560, 505, 3), B(580, 430, '10 cm', 28, a='start'), path('M800,150 L640,170 L520,180 C490,186 490,210 520,214 L640,230 L800,270Z', SK), B(640, 130, 'tap 10 times', 28), B(400, 585, 'black paper', 27))
put('setup.ch1.2', table(['filter', '1st', '2nd', '3rd'], ['thin cotton, 1 layer', 'thick cotton, 1 layer', 'thin cotton, 2 layers', 'tissue, 1 layer'], first=330, title='How much flour came through?'))
put('setup.ch1.3', *(path(f'M200,{y} L500,{y-50} L640,{y+20} L330,{y+80}Z', c) for y, c in ((380, '#f2c9a0'), (270, '#fff'), (160, '#e8a8a0'))), Q(700, 300, 110), B(400, 530, 'which layers, and in which order?', 30), B(400, 60, 'your filter', 32))
# ---- pacing tool
def hill(x, y, sx, sy): return [(x, y), (x + 4 * sx, y - sy), (x + 10 * sx, y)]
def hills(n, x, y, sx, sy, w=8):
    return ''.join(L(*hill(x + i * 10 * sx, y, sx, sy)[0], *hill(x + i * 10 * sx, y, sx, sy)[1], w, BLU) + L(*hill(x + i * 10 * sx, y, sx, sy)[1], *hill(x + i * 10 * sx, y, sx, sy)[2], w, ORG) for i in range(n))
put('setup.ch2.0', hills(1, 80, 440, 64, 280, 10), *(circ(80 + 64 * i, 440 - 70 * i, 8, '#fff') + B(80 + 64 * i - 26, 440 - 70 * i, str(i), 28, BLU) for i in range(1, 5)), *(circ(336 + 64 * i, 160 + 46.7 * i, 8, '#fff') + B(336 + 64 * i + 24, 156 + 46.7 * i, str(i), 28, ORG) for i in range(1, 7)), B(40, 200, 'breathe in', 30, BLU, 'start'), B(540, 220, 'breathe out', 30, ORG, 'start'), B(400, 510, 'one step is one second', 30), B(400, 560, '4 seconds up, 6 seconds down', 28))
put('setup.ch2.1', rect(30, 120, 740, 260, '#fffdf5', 6), hills(6, 60, 320, 11.3, 130, 7), path('M150,600 L128,300 C126,276 152,272 158,294 L176,400 L250,430 L270,600Z', SK), rect(560, 420, 120, 165, '#2b3148', 14), rect(572, 440, 96, 120, '#bfe3f5', 4), B(620, 512, '1:00', 32), B(400, 80, 'six hills are one minute', 30))
put('setup.ch2.2', *(rect(20 + i * 260, 130, 240, 300, '#fffdf5', 10) + B(140 + i * 260, 480, t, 27) for i, t in enumerate(('bigger hills', 'a button', 'a sound'))), hills(1, 40, 380, 20, 200, 8), L(300, 250, 500, 250, 5, WOOD), circ(380, 250, 30, RED), dot(372, 250, 4), dot(388, 250, 4), A(330, 320, 460, 320, INK, 5), B(400, 512, 'on a string', 27), *(P(f'M{660+k*26},{220-k*14} Q{680+k*28},280 {660+k*26},{340+k*14}', BLU, 6) for k in range(4)), B(400, 70, 'change only one thing', 32))
put('setup.ch2.3', table(['version', 'breaths a minute', 'easy to follow?'], ['1st', '2nd', '3rd'], first=170, size=27))
# ---- flashcards
def tum(x, r): return path(f'M{x-30},150 L{x-30},470 L{x+40},470 C{x+60+r},430 {x+60+r},330 {x+44},250 C{x+40},210 {x+34},170 {x+30},150Z', ORG)
put('term.1', tum(190, 0), tum(540, 60), P('M290,210 C340,150 420,150 470,210', INK, 6), A(462, 196, 478, 224, INK, 5), P('M470,500 C420,550 340,550 290,500', INK, 6), A(300, 512, 284, 488, INK, 5), B(380, 130, 'air in', 30, BLU), B(380, 585, 'air out', 30, ORG), B(385, 360, '1 breath', 36))
put('term.2', path('M400,70 C350,220 260,350 250,440 C260,510 340,500 400,520 C460,500 540,510 550,440 C540,350 450,220 400,70Z', SK), el(330, 455, 42, 26, '#5b2f2a'), el(470, 455, 42, 26, '#5b2f2a'), lab(30, 350, 'nostril', 300, 448), lab(650, 350, 'nostril', 500, 448))
OUT['term.5'] = OUT['expl.2.0']; OUT['term.10'] = OUT['expl.5.0']; OUT['term.31'] = OUT['expl.17.0']; OUT['term.18'] = OUT['expl.8.0']
OUT['term.27'] = OUT['expl.16.0']
put('term.8', throat(True), lab(20, 480, 'windpipe (front)', 258, 480, 'start', 25), lab(530, 480, 'food pipe (behind)', 470, 480, 'start', 25), lab(540, 120, 'throat', 440, 130))
OUT['term.13'] = OUT['expl.7.0']
put('term.39', g(chest('out', ribs=False), 260, 120, .9), A(260, 340, 260, 440, RED, 12), B(40, 560, 'the diaphragm jerks down', 28, a='start'), rect(500, 80, 240, 130, '#fff', 50), poly([(530, 200), (470, 250), (580, 206)], '#fff'), B(620, 162, 'hic!', 48))
put('term.50', path('M0,420 C120,420 180,260 330,260 C480,260 520,420 640,430 L640,610 L0,610Z', SK), g(rect(-24, -90, 48, 90, '#e8ecf2', 10) + rect(-36, -6, 72, 26, '#9aa4b5', 8), 330, 246), P('M330,160 C330,60 470,60 540,130', INK, 6), rect(540, 60, 230, 210, '#2b3148', 12), el(655, 165, 80, 60, '#54607e'), circ(625, 150, 26, '#cfd6e6'), el(672, 180, 38, 24, '#cfd6e6', 20), P('M300,300 Q330,312 360,300 M285,330 Q330,350 375,330', BLU, 5), lab(20, 120, 'scanner', 300, 200), B(655, 310, 'the baby on', 26), B(655, 342, 'the screen', 26), B(200, 540, 'mother’s belly', 28), lab(20, 220, 'sound', 296, 310))
# ---- things needed
TRAY = rect(20, 20, 760, 560, '#f1e0b6', 16)
def it(x, y, pic, s, t=''): return g(pic, x, y) + B(x, y + 104, s, 24) + (B(x, y + 132, t, 24) if t else '')
BOT = path('M-16,-80 L16,-80 L16,-56 C40,-44 40,-30 40,-10 L40,70 L-40,70 L-40,-10 C-40,-30 -40,-44 -16,-56Z', '#e2f2fb') + rect(-19, -92, 38, 16, BLU, 4)
def ball(r, c): return el(0, -10, r, r * 1.2, c) + poly([(-7, r * 1.2 - 8), (7, r * 1.2 - 8), (0, r * 1.2 - 20)], c)
TAPE = circ(0, 0, 46, '#f2d16b') + circ(0, 0, 22, '#f1e0b6') + rect(30, 30, 50, 16, '#f2d16b', 2)
SCI = L(-30, -60, 24, 30, 9, '#8a93a5') + L(30, -60, -24, 30, 9, '#8a93a5') + circ(-34, 48, 20, 'none') + circ(34, 48, 20, 'none')
RUL = rect(-75, -18, 150, 36, '#f4d35e', 3) + ''.join(L(-65 + i * 13, -16, -65 + i * 13, 0, 3) for i in range(11))
PEN = g(rect(-60, -9, 100, 18, '#f2c62e', 2) + poly([(40, -9), (40, 9), (64, 0)], '#f7dcc0') + rect(-74, -9, 16, 18, LG, 3), 0, 0, 1, -30)
BANDS = P('M-50,0 a26,20 0 1 0 52,0 a26,20 0 1 0 -52,0 M0,20 a26,20 0 1 0 52,0 a26,20 0 1 0 -52,0', RED, 8)
PAP = rect(-45, -60, 90, 120, '#fff', 3); STR = P('M-60,20 C-40,-60 20,-50 10,0 C0,40 -40,20 -20,-10 C0,-40 60,-30 60,30', WOOD, 7)
put('flow.e1', TRAY, it(120, 130, BOT, 'clear bottle,', '1 litre'), it(300, 130, ball(38, '#ef7fa3'), 'small balloon'), it(490, 120, ball(54, '#9a5fc0'), 'big balloon'), it(680, 130, BANDS, '2 rubber bands'), it(120, 390, TAPE, 'sticky tape'), it(300, 390, SCI, 'scissors,', 'for a grown-up'), it(490, 390, PEN, 'pencil'), it(680, 390, RUL, 'ruler'))
CUPP = path('M-40,-50 L40,-50 L32,55 L-32,55Z', '#e2f2fb') + ''.join(L(-32, y, -10, y, 3) for y in (-20, 5, 30))
put('flow.e3', TRAY, it(120, 130, BOT, '2 litre bottle', 'with cap'), it(310, 130, path('M-60,-40 L60,-40 L46,60 L-46,60Z', BLU) + P('M-58,-40 C-40,-95 40,-95 58,-40', INK, 5), 'bucket'), it(500, 130, P('M-30,60 L-6,-40 L50,-66', INK, 15) + P('M-30,60 L-6,-40 L50,-66', RED, 9), 'bendy straw'), it(680, 130, CUPP, 'measuring cup'), it(120, 390, g(rect(-60, -12, 90, 24, GRN, 3) + rect(30, -8, 24, 16, INK, 3), 0, 0, 1, -30), 'marker pen'), it(310, 390, PAP, 'paper'), it(500, 390, PEN, 'pencil'), it(680, 390, rect(-60, -40, 120, 80, '#9fd3c7', 6) + L(-60, -20, 60, -20, 5, '#fff') + L(-60, 20, 60, 20, 5, '#fff'), 'old towel'))
put('flow.ch1', TRAY, it(120, 130, path('M-40,-50 L40,-50 L32,55 L-32,55Z', '#e2f2fb'), 'cup'), it(310, 130, path('M-60,40 C-40,-40 40,-40 60,40Z', '#fff') + P('M60,-50 L30,-10', '#8a93a5', 9) + el(22, 0, 18, 12, GRY, -50), 'fine flour,', 'a teaspoon'), it(500, 130, rect(-50, -40, 100, 80, '#f2c9a0', 2), 'thin cotton'), it(680, 130, rect(-50, -40, 100, 80, '#c9776a', 2) + L(-50, 0, 50, 0, 2) + L(0, -40, 0, 40, 2), 'thick cotton'), it(120, 390, rect(-50, -40, 100, 80, '#fff', 2), 'tissue paper'), it(310, 390, BANDS, '2 rubber bands'), it(500, 390, rect(-60, -45, 120, 90, '#262a3a', 2), 'black paper'), it(680, 390, RUL, 'ruler'))
put('flow.p1', TRAY, it(120, 120, ''.join(rect(-60 + i * 16, -50 + i * 10, 64, 64, '#fff', 3) for i in range(4)), '4 white cards'), it(310, 120, rect(-45, -20, 90, 66, '#cfe3f2', 8) + rect(-50, -44, 100, 26, BLU, 6), 'petroleum jelly'), it(500, 120, RUL, 'ruler'), it(680, 120, g(rect(-60, -12, 90, 24, GRN, 3) + rect(30, -8, 24, 16, INK, 3), 0, 0, 1, -30), 'marker pen'), it(140, 390, TAPE, 'sticky tape'), it(390, 390, circ(-10, -20, 42, '#dff1fb') + L(22, 12, 54, 46, 12, WOOD), 'magnifier'), it(640, 390, rect(-70, -30, 140, 80, '#d6e9f5', 6) + rect(-78, -46, 156, 20, '#4aa3df', 4), 'box with a lid'))
put('flow.a3', TRAY, it(160, 260, rect(-70, -14, 140, 28, RED, 4) + L(-64, 8, 64, 8, 3, '#fff'), 'light book'), it(400, 260, STR, 'string, 1 metre'), it(640, 260, RUL, 'ruler'))
put('flow.a1', TRAY, it(160, 260, el(0, 0, 80, 34, GRY) + el(0, -3, 54, 20, '#eef1f5'), 'steel plate'), it(340, 260, rect(-45, -40, 90, 80, '#9fd3c7', 6), 'dry cloth'), it(500, 260, PAP, 'paper'), it(660, 260, PEN, 'pencil'))
put('flow.a2', TRAY, it(150, 150, rect(-80, -55, 160, 110, '#fff', 3), 'big paper'), it(400, 150, P('M-60,20 C-40,-60 20,-50 10,0 C0,40 -40,20 -20,-10 C0,-40 60,-30 60,30', ORG, 8), 'wool, 1 metre'), it(640, 150, TAPE, 'sticky tape'), it(150, 400, ''.join(rect(-70 + (i % 5) * 29, -24 + (i // 5) * 32, 25, 22, '#f7e9a8', 2) for i in range(10)), '10 paper slips'), it(400, 400, PEN, 'pencil'), it(640, 400, ''.join(g(rect(-50, -9, 90, 18, c, 2) + poly([(40, -9), (40, 9), (58, 0)], c), 0, -40 + i * 26) for i, c in enumerate((RED, BLU, ORG, GRN))), 'crayons'))

MS = '#b58a5c'
put('story.2', rect(0, 0, 800, 610, '#dfeef6', 0), path('M0,300 L800,270 L800,610 L0,610Z', '#9a7b5f'), path('M0,520 C200,500 320,560 480,540 C640,520 720,560 800,550 L800,610 L0,610Z', '#8fc3dc'),
    *(path(f'M{x - 7},{y} L{x - 4},{y - h} Q{x},{y - h - 9} {x + 4},{y - h} L{x + 7},{y}Z', '#8d8378') for x, y, h in ((70, 340, 110), (130, 325, 80), (190, 345, 120), (640, 320, 90), (700, 335, 120), (755, 320, 80))),
    path('M330,330 C350,262 400,250 420,262 L440,338Z', '#d9a566'), path('M470,338 C500,290 560,290 590,352Z', '#d9a566'), path('M640,408 C690,360 740,370 742,402 C740,440 690,450 640,424Z', '#d9a566'),
    path('M180,390 C176,340 230,318 300,322 C420,318 560,350 650,404 L650,428 C560,440 400,462 280,452 C210,450 182,430 180,390Z', MS), circ(222, 322, 24, MS), circ(262, 316, 24, MS), circ(218, 318, 11, '#fff'), dot(215, 318, 6), circ(260, 311, 11, '#fff'), dot(257, 311, 6),
    P('M184,404 Q214,420 246,408', w=4), P('M318,350 Q344,392 318,436', w=4), *(dot(x, y, 6, '#8a6238') for x, y in ((380, 360), (430, 385), (480, 372), (530, 396), (580, 400), (400, 415), (470, 420))),
    path('M330,420 C350,410 384,420 380,440 L352,500 L300,506 L318,470Z', '#d9a566'), P('M316,500 L336,462 M334,502 L350,466', w=3),
    lab(470, 490, 'front fin', 366, 462, 'start'), lab(290, 250, 'eyes on top', 266, 290, 'start'), T(420, 180, 'mudskipper'), T(790, 180, 'roots', 'end'))
# ---- redrawn: ribs, rib muscles, things needed, a hazy street
def cage():
    W = (82, 118, 145, 164, 176, 184, 188, 186, 176, 160); back = front = ''; BONE, CART = '#fffdf2', '#bcd6e6'; ends = []
    def bone(d, c, w): return P(d, INK, w + 5) + P(d, c, w)
    for i, w in enumerate(W):
        y = 96 + 36 * i; fx, fy = 44 + 9 * i, y + 62; ends.append((fx, fy))
        for s in (-1, 1):
            x = lambda v: 400 + s * v
            back += bone(f'M{x(12)},{y} C{x(w*.6)},{y-20} {x(w)},{y-6} {x(w)},{y+28}', '#d9cba6', 9)
            to = (18, 142 + 27 * i) if i < 7 else (ends[i - 1][0] - 2, ends[i - 1][1] + 6)
            front += bone(f'M{x(fx)},{fy} Q{x((fx + to[0]) / 2)},{fy + 4} {x(to[0])},{to[1]}', CART, 9) + bone(f'M{x(w)},{y+26} C{x(w)},{y+52} {x(fx + (w - fx) * .5)},{fy+6} {x(fx)},{fy}', BONE, 12)
    low = ''.join(bone(f'M{400+s*12},{y} Q{400+s*60},{y-4} {400+s*w},{y+30}', '#d9cba6', 9) for s in (-1, 1) for y, w in ((460, 104), (496, 74)))
    return back + low + ''.join(rect(388, 70 + 27 * i, 24, 21, '#e9dcb8', 4) for i in range(18)) + front + path('M378,118 L422,118 L416,150 L420,330 L400,366 L380,330 L384,150Z', BONE)
put('term.20', cage(), lab(30, 150, 'breastbone', 384, 210), lab(30, 300, 'rib', 222, 296), lab(620, 540, 'backbone', 408, 540), B(400, 44, 'The ribs: 12 on each side', 32))
RY = (110, 220, 330, 440)
def ribd(y): return f'M60,{y} C240,{y-36} 440,{y-10} 540,{y+70}'
def at(y, t): u = 1 - t; return (u**3 * 60 + 3 * u * u * t * 240 + 3 * u * t * t * 440 + t**3 * 540, u**3 * y + 3 * u * u * t * (y - 36) + 3 * u * t * t * (y - 10) + t**3 * (y + 70))
def mus(y): a, b = [at(y, k / 20) for k in range(21)], [at(y + 110, k / 20) for k in range(21)]; return poly([(round(p), round(q)) for p, q in a + b[::-1]], '#e0695c') + ''.join(L(*a[k], *b[k + 2], 3, '#a83a32') for k in range(19))
put('term.21', B(400, 48, 'The muscles between the ribs', 33), *(mus(y) for y in RY[:3]), *(P(ribd(y), INK, 36) + P(ribd(y), '#fffdf2', 29) for y in RY), lab(600, 180, 'rib', 520, 160), lab(600, 262, 'rib muscle', 470, 246), A(640, 470, 720, 350, RED, 13), B(672, 552, 'they pull the ribs', 26), B(672, 584, 'up and out', 26), B(230, 560, 'a close look at one side', 26))
SLIPS = ''.join(rect(-88 + (i % 5) * 36, -44 + (i // 5) * 50, 32, 40, '#fff', 2) + L(-82 + (i % 5) * 36, -24 + (i // 5) * 50, -62 + (i % 5) * 36, -24 + (i // 5) * 50, 2) for i in range(10))
SHEETS = ''.join(rect(-96 + i * 30, -56 + i * 8, 74, 90, c, 4) for i, c in enumerate(PC))
put('flow.a4', TRAY, B(400, 90, 'What you need', 32), g(SLIPS, 160, 280, 1.15), g(SHEETS, 410, 280, 1.15), g(PEN, 655, 280, 1.3), B(160, 400, '10 paper slips', 27), B(410, 400, '5 sheets', 27), B(410, 432, 'for the piles', 27), B(655, 400, 'pencil', 27))
CHAIR = rect(-46, -96, 14, 190, WOOD, 3) + rect(-46, -96, 14, 100, WOOD, 3) + rect(-46, 0, 104, 18, WOOD, 3) + rect(42, 16, 14, 78, WOOD, 3) + rect(-32, -84, 10, 60, '#e2b27c', 2)
put('flow.e2', TRAY, B(400, 84, 'What you need', 32), clock(120, 250, 58, 0), B(120, 384, 'clock with', 26), B(120, 414, 'seconds', 26), g(PAP, 310, 250), B(310, 384, 'paper', 26), g(PEN, 480, 250, 1.1), B(480, 384, 'pencil', 26), g(CHAIR, 665, 250, 1.1), B(665, 400, 'chair', 26), el(400, 500, 210, 44, '#fffdf5'), B(400, 509, 'a clear patch of floor', 26))
put('spot.2', '<rect width="800" height="600" fill="#d9d5c8"/>', circ(610, 110, 44, '#eee7c6').replace('class="o"', ''), *(f'<rect x="{x}" y="{y}" width="{w}" height="{480-y}" fill="{c}"/>' for x, y, w, c in ((560, 250, 90, '#cdc9bd'), (665, 210, 100, '#cbc7bb'), (400, 200, 130, '#bdb9ad'))), *(f'<rect x="{x}" y="{y}" width="20" height="26" fill="#cfcbc0"/>' for x in (420, 455, 490) for y in (230, 285, 340, 395)), rect(20, 130, 170, 360, '#a77f62', 2), *(rect(x, y, 34, 44, '#5d6a80', 2) for x in (45, 125) for y in (160, 240, 320, 400)), '<rect y="480" width="800" height="120" fill="#8d8a80"/>', L(0, 480, 800, 480, 4), circ(292, 196, 58, '#f6e7a0').replace('class="o"', 'opacity=".6"'), rect(285, 220, 14, 264, '#4a5064', 3), path('M262,176 L322,176 L306,146 L278,146Z', '#4a5064'), circ(292, 196, 20, '#fff3b0'), T(292, 110, 'streetlight'), T(610, 186, 'the Sun'), B(400, 552, 'Smoke in the air. How far can you see?', 31, '#fff'))
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, v in OUT.items(): open(f'{o}/{k}.svg', 'w').write(v)
    print(len(OUT))

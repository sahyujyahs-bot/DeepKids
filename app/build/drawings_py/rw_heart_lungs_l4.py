"""Pictures for sci.body.organs-inside.L4 (who sets the pace of heart and breath).
python3 app/build/drawings_py/rw_heart_lungs_l4.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow
from l45_h4 import rect, path, thin, dashed, tube, brain, clock, pol
from l5_two_strands import big
SK, HAIR, RED, PINK, YEL, ORA, BLUE, GRN, VIO = '#9a6240', '#2b2140', '#e8593b', '#f4b6c6', '#ffd84a', '#ef8a2c', '#4a8fd0', '#4c9a57', '#6b5aa0'
DIA, VAG = '#b8402f', '#e0a300'
P = {}
def t(x, y, s, size=26, a='middle', col=INK): return big(x, y, s, size, col, a)
def head(y, c='ti'): return t(400, 52, y, 32)
def heart(x, y, s=1, f=RED): return g(f'<path class="o" d="M0,40 C-70,-10 -50,-60 -18,-52 C-6,-49 0,-38 0,-32 C0,-38 6,-49 18,-52 C50,-60 70,-10 0,40Z" fill="{f}"/>', x, y, s)
def sw(x, y, r, label, frac=0):
    return rect(x - 8, y - r - 20, 16, 18, '#a9b4c4', 3) + clock(x, y, r, frac) + (t(x, y + r + 32, label, 25) if label else '')
def bubble(x, y, w, h, lines, tail, size=25, think=False):
    b = '' if think else poly([(x + w * .4, y + h - 3), (x + w * .6, y + h - 3), tail], '#fff')
    if think: b += circ((x + w / 2) * .5 + tail[0] * .5, (y + h) * .5 + tail[1] * .5, 10, '#fff') + circ(tail[0], tail[1], 6, '#fff')
    b += rect(x, y, w, h, '#fff', 26) + ('' if think else thin(x + w * .4 + 3, y + h, x + w * .6 - 3, y + h, '#fff', 7))
    return b + ''.join(t(x + w / 2, y + h / 2 + 9 + (i - (len(lines) - 1) / 2) * 32, s, size) for i, s in enumerate(lines))

def face(girl=True, happy=True):
    b = (circ(26, -282, 17, HAIR) if girl else '') + circ(0, -244, 38, SK)
    b += f'<path class="o" d="M-38,-246 C-40,-296 40,-296 38,-246 C22,-266 -14,-268 -38,-246Z" fill="{HAIR}"/>'
    b += dot(-13, -240, 4.5) + dot(13, -240, 4.5) + path('M-11,-224 Q0,-214 11,-224' if happy else 'M-10,-221 L10,-221', w=3.5)
    return b
ARM = {'down': ['M-34,-186 L-50,-104', 'M34,-186 L50,-104'],
       'pulse': ['M-34,-184 L-56,-138 L8,-124', 'M34,-184 L58,-148 L18,-132'],
       'belly': ['M-34,-186 L-52,-120 L-12,-106', 'M34,-186 L50,-104'],
       'clap': ['M-34,-184 L-50,-140 L-4,-158', 'M34,-184 L50,-140 L4,-158'],
       'up': ['M-34,-186 L-82,-208 L-92,-262', 'M34,-186 L82,-208 L92,-262'],
       'hold': ['M-34,-186 L-74,-150 L-96,-178', 'M34,-186 L50,-104'],
       'book': ['M-34,-186 L-52,-138 L-26,-120', 'M34,-186 L52,-138 L26,-120']}
def person(x, y, s=1, top=ORA, legs=VIO, girl=True, pose='down', sit=False, happy=True, lift=0):
    b = ''
    if sit:
        b += rect(-62, -190, 124, 130, '#d9a14e', 10) + thin(-62, -150, 62, -150, INK, 3)
        b += rect(-70, -82, 140, 22, '#e0b060', 6) + rect(-66, -60, 12, 60, '#d9a14e', 2) + rect(54, -60, 12, 60, '#d9a14e', 2)
        b += tube('M-18,-74 L-20,-8', 24, legs) + tube('M18,-74 L20,-8', 24, legs) + el(-22, -2, 18, 9, '#5a3a2a') + el(22, -2, 18, 9, '#5a3a2a')
    else:
        b += tube('M-16,-90 L-18,-8', 24, legs) + el(-22, -2, 18, 9, '#5a3a2a')
        b += tube(f'M16,-90 L20,{-50 - lift/2} L20,{-8 - lift}', 24, legs) + el(24, -2 - lift, 18, 9, '#5a3a2a')
    b += rect(-11, -212, 22, 24, SK, 4)
    b += f'<path class="o" d="M-38,-180 Q-34,-200 -12,-200 L12,-200 Q34,-200 38,-180 L42,-76 Q0,-66 -42,-76Z" fill="{top}"/>' + face(girl, happy)
    for d in ARM[pose]:
        b += tube(d, 20, top); q = d.split('L')[-1].split(','); b += circ(float(q[0]), float(q[1]), 13, SK)
    if pose == 'pulse': b += tube('M18,-132 L2,-133', 6, SK) + tube('M18,-125 L0,-126', 6, SK)
    return g(b, x, y, s)
def dad(x, y, s=1.2, pose='down'): return person(x, y, s, '#4a7fc4', '#3c4a78', False, pose)
FLOOR = f'<rect x="0" y="520" width="800" height="80" fill="#e6d3a8"/>' + thin(0, 520, 800, 520)
def stair(x=40, y=520): return ''.join(rect(x, y - 60 * (k + 1), 250 - 75 * k, 60, '#d6dfe8', 2) for k in (0, 1, 2))
def page(x, y, w, h): return rect(x, y, w, h, '#fffdf7', 8) + thin(x + 30, y + 8, x + 30, y + h - 8, '#e07a6a', 3)
def table(x, y, cols, rows, widths, h=62, size=24, head_h=None):
    b, hh = '', head_h or h
    X = [x]
    for w in widths: X.append(X[-1] + w)
    b += rect(x, y, X[-1] - x, hh, '#dcebf7', 0)
    for i, c in enumerate(cols):
        L = c.split('|')
        b += ''.join(t((X[i] + X[i + 1]) / 2, y + hh / 2 + 8 + (k - (len(L) - 1) / 2) * 28, q, size) for k, q in enumerate(L))
    for r, lab in enumerate(rows):
        yy = y + hh + r * h; b += rect(x, yy, X[-1] - x, h, '#fff', 0) + t(x + 14, yy + h / 2 + 8, lab, size, 'start')
    return b + ''.join(thin(q, y, q, y + hh + h * len(rows), INK, 3) for q in X[1:-1])
def pencil(x, y, rot=0, f=YEL, s=1): return g(rect(-60, -10, 100, 20, f, 2) + poly([(40, -10), (40, 10), (66, 0)], '#f3d9b0') + poly([(57, -4), (57, 4), (67, 0)], INK) + rect(-74, -10, 16, 20, '#f08fa0', 3), x, y, s, rot)

# ---------- the body from the front
def torso(s=1, x=400, y=0, f='#efc9a4'):
    return g(f'<path class="o" d="M-34,150 L-34,190 Q-130,200 -150,250 L-175,560 L-120,560 L-108,330 L-104,620 L104,620 L108,330 L120,560 L175,560 L150,250 Q130,200 34,190 L34,150Z" fill="{f}"/>' + f'<ellipse class="o" cx="0" cy="95" rx="62" ry="74" fill="{f}"/>', x, y, s)
def lung(side, flat=False, k=1.0):
    bot = (330 if flat else 300)
    d = f'M14,-60 C40,-78 {78*k:.0f},-30 {92*k:.0f},{bot-230} Q{60*k:.0f},{bot-262 if not flat else bot-236} 18,{bot-274 if not flat else bot-240} Z'
    return f'<path class="o" d="{d}" fill="{PINK}" transform="scale({side} 1)"/>'
def chest(x, y, s, flat):  # chest from the front, air in (flat) or out (domed)
    k = 1.13 if flat else 1.0
    b = tube('M0,-150 L0,-62', 16, '#cfe3f2') + tube('M0,-64 L-26,-40', 12, '#cfe3f2') + tube('M0,-64 L26,-40', 12, '#cfe3f2')
    b += lung(1, flat, k) + lung(-1, flat, k)
    for i in range(5):
        yy = -62 + i * 34 - (10 if flat else 0); w = (72 + i * 11) * k
        for sd in (1, -1): b += f'<path d="M{sd*8},{yy+8} C{sd*w*.5:.0f},{yy-18} {sd*w:.0f},{yy-6} {sd*(w+12):.0f},{yy+30}" fill="none" stroke="#fffaf0" stroke-width="11" stroke-linecap="round"/><path d="M{sd*8},{yy+8} C{sd*w*.5:.0f},{yy-18} {sd*w:.0f},{yy-6} {sd*(w+12):.0f},{yy+30}" fill="none" stroke="#8d7d5d" stroke-width="2.5"/>'
    e = 128 * k
    b += f'<path class="o" d="M{-e:.0f},136 Q0,{104 if flat else 10} {e:.0f},136 L{e:.0f},150 Q0,{122 if flat else 32} {-e:.0f},150Z" fill="{DIA}"/>'
    o = f'M-30,-170 L-30,-122 Q{-130*k:.0f},-112 {-150*k:.0f},-60 L{-150*k:.0f},210 M30,-170 L30,-122 Q{130*k:.0f},-112 {150*k:.0f},-60 L{150*k:.0f},210'
    return g(path(o, w=5) + b, x, y, s)
def lab(x1, y1, x2, y2, s, a='start', size=26):
    return thin(x1, y1, x2, y2) + dot(x2, y2, 6) + t(x1 + (8 if a == 'start' else -8 if a == 'end' else 0), y1 + 9, s, size, a)
def num(x, y, n): return circ(x, y, 21, '#fff') + t(x, y + 10, n, 27)

# ================= hook, summary
b = '<rect width="800" height="600" fill="#26305c"/>' + circ(690, 90, 42, '#fff3c4') + circ(708, 78, 36, '#26305c').replace('class="o"', '') + ''.join(dot(x, y, 3, '#fff6e0') for x, y in ((80, 60), (210, 110), (330, 50), (470, 100), (580, 50), (600, 160), (120, 170)))
b += rect(60, 440, 680, 50, '#c9924a') + rect(70, 400, 660, 46, '#fffdf7') + rect(50, 340, 24, 200, '#a8743a', 4) + rect(726, 380, 24, 160, '#a8743a', 4)
b += el(150, 388, 70, 24, '#fff') + f'<path class="o" d="M220,420 Q240,340 340,344 L640,366 Q720,372 726,430 L220,430Z" fill="{BLUE}"/>'
b += circ(160, 358, 36, SK) + f'<path class="o" d="M126,366 C112,312 176,306 190,338 C172,336 148,344 126,366Z" fill="{HAIR}"/>' + path('M160,356 Q166,361 172,356', w=3) + path('M180,352 Q185,357 190,352', w=3) + path('M172,374 Q178,378 184,374', w=3)
pts = [(250, 200)]
for i in range(8): x = 262 + i * 52; pts += [(x, 200), (x + 8, 168), (x + 16, 222), (x + 24, 200)]
b += line(pts + [(690, 200)], 5, 'stroke="#ff8a70"') + path('M250,280 ' + ' '.join(f'q40,-46 80,0 t80,0' for _ in range(2)) + ' q40,-46 80,0', w=5, col='#9fd4ff')
b += heart(210, 196, .6) + big(150, 288, 'breaths', 27, '#fff6e0', 'middle').replace('paint-order:stroke', '') + big(130, 206, 'heart', 27, '#fff6e0')
P['hook'] = b.replace('.t,', '.t,')

b = g(torso(1, 0, -20), 330, 40, .95)
b += g(brain(ORA), 330, 108, .3) + line([(345, 160), (352, 230), (338, 290)], 7, f'stroke="{VAG}"') + g(lung(1, False) + lung(-1, False), 330, 320, .95)
b += tube('M330,205 L330,262', 12, '#cfe3f2') + f'<path class="o" d="M222,436 Q330,330 438,436 L438,448 Q330,350 222,448Z" fill="{DIA}"/>' + heart(345, 330, .75) + line([(338, 262), (340, 296)], 7, f'stroke="{VAG}"') + dot(328, 302, 7, YEL)
b += lab(560, 110, 372, 104, 'brain') + lab(560, 165, 342, 152, 'brainstem') + lab(560, 245, 352, 238, 'vagus nerve') + lab(560, 310, 404, 320, 'lungs') + lab(560, 375, 366, 340, 'heart') + lab(560, 440, 430, 434, 'diaphragm')
P['summary'] = b

# ================= cards
b = g(f'<path class="o" d="M-34,150 L-34,190 Q-120,196 -148,250 L-150,620 L110,620 L112,330 Q200,420 330,452 L345,392 Q250,360 170,262 Q120,200 34,190 L34,150Z" fill="#efc9a4"/><ellipse class="o" cx="0" cy="95" rx="62" ry="74" fill="#efc9a4"/><path class="o" d="M330,452 L345,392 Q400,384 426,408 L470,420 Q482,430 466,438 L472,450 Q470,464 450,458 L420,464 Q380,474 330,452Z" fill="#efc9a4"/>', 250, -10)
b += path('M268,300 Q300,216 372,262 Q440,372 606,420', w=12, col='#c8342c') + heart(272, 330, 1.05)
b += lab(540, 190, 410, 314, 'artery') + lab(150, 480, 250, 350, 'heart', 'middle').replace('y="489"', 'y="510"') + lab(600, 530, 588, 416, 'feel the tap here', 'middle').replace('y="539"', 'y="560"')
P['expl.0'] = b
def art(y, bulge):
    k = 34 if bulge else 0
    return f'<path class="o" d="M90,{y-40} L300,{y-40} Q400,{y-40-2*k} 500,{y-40} L710,{y-40} L710,{y+40} L500,{y+40} Q400,{y+40+2*k} 300,{y+40} L90,{y+40}Z" fill="{RED}"/>'
def finger(x, y): return f'<path class="o" d="M{x-28},{y-130} L{x-28},{y-26} A28,28 0 0 0 {x+28},{y-26} L{x+28},{y-130}Z" fill="{SK}"/>' + path(f'M{x-15},{y-24} A16,16 0 0 0 {x+15},{y-24}', w=3, f='#d9a98a')
b = t(400, 44, 'One piece of an artery') + finger(400, 190) + art(232, False) + t(210, 130, 'between two beats') + t(620, 130, 'wall is straight') + g(finger(400, 412), 0, 0) + f'<rect x="330" y="274" width="140" height="50" fill="#fff6e0"/>' + thin(372, 324, 428, 324, INK, 4) + art(490, True) + t(200, 390, 'at a beat') + t(620, 390, 'wall bulges out') + t(620, 590, '', 24)
b += t(470, 84, 'fingertip', 24, 'start')
P['expl.0.0'] = b
hand = f'<path class="o" d="M-20,250 L420,250 Q470,210 500,214 Q530,160 556,172 Q572,186 548,232 L590,246 L700,238 Q722,246 700,262 L612,270 L722,272 Q744,284 722,296 L612,298 L716,304 Q734,316 714,326 L606,326 L690,338 Q704,350 684,358 L560,360 Q480,372 420,350 L-20,360Z" fill="{SK}"/>'
def two(x, y): return f'<path class="o" d="M{x-70},-10 L{x-70},{y-150} Q{x-66},{y-110} {x-44},{y-110} L{x-44},{y-22} A22,22 0 0 0 {x},{y-22} A22,22 0 0 0 {x+44},{y-22} L{x+44},{y-110} Q{x+84},{y-100} {x+80},{y-160} L{x+80},-10Z" fill="#b57a52"/>' + thin(x, y - 22, x, y - 110, INK, 4)
b = g(hand, 0, 60) + two(380, 356) + lab(250, 190, 350, 290, 'two fingers', 'end') + lab(640, 180, 556, 244, 'thumb side', 'start') + t(300, 480, 'inside of the wrist, palm facing up') + t(300, 524, 'press gently until you feel a tap')
P['expl.1'] = b
b = t(400, 50, 'One minute is four lots of 15 seconds', 30) + circ(260, 320, 190, '#fff') + thin(260, 130, 260, 510, INK, 4) + thin(70, 320, 450, 320, INK, 4)
b += ''.join(t(260 + dx, 320 + dy, '21 taps', 30) + t(260 + dx, 320 + dy + 34, '15 s', 24) for dx, dy in ((80, -80), (80, 75), (-80, 75), (-80, -80)))
b += t(630, 270, '21 × 4 = 84', 42) + t(630, 330, '84 beats') + t(630, 364, 'in one minute')
P['expl.1.0'] = b
def bigheart(x, y, s): return heart(x, y, 4 * s)
b = head('The pacemaker starts every beat') + bigheart(400, 370, 1) + ''.join(f'<circle cx="322" cy="246" r="{r}" fill="none" stroke="#ffe48a" stroke-width="5" stroke-dasharray="14 10"/>' for r in (48,)) + f'<path d="M262,296 Q330,330 384,272 M262,360 Q360,392 420,290 M300,420 Q420,440 470,310" fill="none" stroke="#ffe48a" stroke-width="6" stroke-dasharray="14 10"/>' + circ(322, 246, 22, YEL)
b += lab(190, 140, 318, 240, 'pacemaker cells', 'middle').replace('y="149"', 'y="128"') + lab(640, 440, 440, 400, 'the signal', 'start', 25) + t(648, 480, 'spreads', 25, 'start') + t(400, 575, 'We look at the heart from the front.', 24)
P['expl.2'] = b
def beats(x, y): return ''.join(path(f'M{x+s*q},{y-34} Q{x+s*(q+22)},{y} {x+s*q},{y+34}', w=5, col=RED) for s in (1, -1) for q in (78, 98))
b = t(210, 52, 'a heart in its own body') + t(600, 52, 'a transplanted heart') + thin(400, 20, 400, 580, '#c9b17a', 3)
for x, cut in ((210, 0), (600, 1)):
    b += g(brain(ORA), x, 150, .55) + heart(x, 440, 1.3)
    b += (line([(x + 10, 250), (x - 14, 320), (x - 18, 385)], 9, f'stroke="{VAG}"') if not cut else line([(x + 10, 250), (x + 2, 290)], 9, f'stroke="{VAG}"') + line([(x - 18, 348), (x - 18, 385)], 9, f'stroke="{VAG}"')) + dot(x - 22, 392, 10, YEL) + beats(x, 430) + t(x, 550, 'beating', 27)
b += lab(300, 300, 202, 300, 'nerve') + lab(660, 318, 604, 318, 'cut')
P['expl.2.0'] = b
b = g(brain(ORA), 250, 150, .9) + heart(430, 470, 2.2) + path('M276,310 C300,380 340,350 380,396', w=12, col=VAG) + circ(386, 404, 16, YEL)
b += lab(560, 150, 372, 150, 'brain', 'start', 28) + lab(560, 250, 290, 270, 'brainstem', 'start', 28) + lab(560, 330, 322, 366, 'vagus nerve', 'start', 28) + lab(560, 410, 396, 406, 'pacemaker', 'start', 28) + lab(560, 490, 480, 470, 'heart', 'start', 28) + t(150, 570, 'not to scale', 24)
P['expl.3.0'] = b
b = t(400, 50, 'Six seconds of heartbeats', 30)
for y, n, s, c in ((210, 10, 'without the vagus signals: 105 in a minute', RED), (420, 7, 'with the vagus signals: 70 in a minute', BLUE)):
    b += t(400, y - 70, s, 27) + thin(70, y + 40, 730, y + 40, INK, 3) + ''.join(heart(80 + 640 / (10.5 if n == 10 else 7) * (i + .4), y, .5, c) for i in range(n))
b += t(70, 510, '0 s', 25) + t(730, 510, '6 s', 25) + t(400, 560, 'Each heart is one beat.', 26)
P['expl.3.1'] = b
def graph(xs, ys, xl, x0, labels, xt, ylo=70, yhi=150, step=10, c=RED):
    X = lambda v: 130 + v * 600; Y = lambda v: 480 - (v - ylo) / (yhi - ylo) * 360
    b = ''.join(thin(130, Y(v), 740, Y(v), '#e3d7b6', 2) + t(116, Y(v) + 8, str(v), 23, 'end') for v in range(ylo + 10, yhi, 20))
    b += thin(130, 100, 130, 480, INK, 4) + thin(130, 480, 745, 480, INK, 4)
    b += line([(X(a), Y(v)) for a, v in zip(xs, ys)], 7, f'stroke="{c}"') + ''.join(dot(X(a), Y(v), 10, c) + t(X(a) + dx, Y(v) + dy, str(v), 26) for a, v, dx, dy in zip(xs, ys, *labels))
    return b + ''.join(t(X(a), 515, s, 24) for a, s in zip(xs, xl)) + t(430, 566, xt, 26) + t(130, 78, 'beats per minute', 25)
b = t(480, 44, 'Your pulse when you start to step', 29) + graph([0, .25, .5, 1], [84, 108, 124, 140], ['rest', '15 s', '30 s', '60 s'], 0, ([36, 40, 30, -10], [12, 20, 34, -18]), 'time of stepping') + lab(390, 445, 205, 375, 'steep: the brake eases off', 'start', 24) + lab(470, 375, 560, 238, 'slower signals push', 'start', 24).replace('y="384"', 'y="404"')
P['expl.4'] = b
b = t(480, 44, 'Your pulse after you stop', 29) + graph([0, 1 / 3, 2 / 3, 1], [140, 110, 100, 95], ['stop', '1 min', '2 min', '3 min'], 0, ([44, 30, 0, -10], [0, -18, -20, -20]), 'time of resting', c=BLUE) + lab(330, 170, 240, 224, 'steep: the brake comes back', 'start', 24) + t(560, 425, 'then slowly', 24)
P['expl.4.0'] = b
def batt(x, y): return rect(x, y, 110, 46, '#58606e', 6) + rect(x + 110, y + 13, 12, 20, '#c9cfd8', 2) + t(x + 55, y + 32, 'battery', 23, col='#ffffff').replace('stroke:#fff6e0', '')
b = head('1845: the Weber brothers and a frog\'s heart') + heart(200, 260, 2) + line([(210, 176), (270, 120), (460, 120)], 10, f'stroke="{VAG}"') + batt(560, 190) + line([(560, 212), (440, 212), (440, 128)], 4) + line([(682, 212), (720, 212), (720, 92), (380, 92), (380, 114)], 4) + t(354, 158, 'vagus nerve', 25) + t(200, 372, "frog's heart", 25)
b += thin(60, 500, 740, 500, INK, 3) + dashed([(360, 410), (360, 520)]) + ''.join(heart(x, 470, .42) for x in (80, 130, 180, 230, 280, 330)) + ''.join(heart(x, 470, .42) for x in (400, 520, 640)) + t(205, 545, 'before', 25) + t(560, 545, 'current on: slower', 25)
P['expl.5'] = b
def dish(x, y, n, nerve):
    b = f'<path class="o" d="M{x-130},{y-40} L{x-110},{y+90} L{x+110},{y+90} L{x+130},{y-40}" fill="#bfe3f5"/>' + heart(x, y + 24, 1.15) + t(x, y + 32, n, 34, col='#ffffff').replace('stroke:#fff6e0', '')
    return b + (line([(x, y - 34), (x, y - 110), (x - 30, y - 140)], 9, f'stroke="{VAG}"') if nerve else '')
b = head('1921: Otto Loewi\'s two hearts') + dish(190, 330, '1', True) + dish(610, 330, '2', False) + batt(40, 100) + line([(162, 123), (190, 123), (190, 220)], 4) + line([(60, 146), (60, 190), (160, 190)], 4)
b += path('M300,270 C340,150 460,150 500,262', w=6).replace('/>', ' marker-end="url(#a)"/>') + ''.join(g('<path class="o" d="M0,-16 C10,-2 12,4 12,8 A12,12 0 0 1 -12,8 C-12,4 -10,-2 0,-16Z" fill="#7cc4ee"/>', x, y) for x, y in ((350, 232), (400, 216), (450, 232))) + t(400, 136, 'only the salty water', 25) + t(400, 166, 'is moved', 25) + t(190, 470, 'nerve gets current:', 25) + t(190, 502, 'this heart slows', 25) + t(610, 470, 'no nerve touched:', 25) + t(610, 502, 'this one slows too', 25)
P['expl.5.0'] = b
b = t(205, 48, 'breathing in', 30) + t(595, 48, 'breathing out', 30) + chest(180, 260, .9, True) + chest(620, 260, .9, False)
b += t(195, 510, 'diaphragm flat and low,', 25) + t(195, 542, 'ribs lifted outwards', 25) + t(605, 510, 'diaphragm domed and high,', 25) + t(605, 542, 'ribs lower', 25)
for y, s, l, q in ((150, 'rib', (259, 210), (548, 220)), (290, 'lung', (238, 290), (560, 285)), (442, 'diaphragm', (282, 380), (522, 372))):
    b += thin(400, y, *l) + thin(400, y, *q) + dot(*l, 6) + dot(*q, 6) + t(400, y + (32 if s == 'diaphragm' else -12), s, 25)
P['expl.6'] = b
def dots(x, y, w, h, nx, ny): return ''.join(dot(x + w * (i + .5 + (.18 if j % 2 else -.18)) / nx, y + h * (j + .5) / ny, 6.5, BLUE) for i in range(nx) for j in range(ny))
b = t(200, 46, 'before', 29) + t(600, 46, 'the chest gets bigger', 29) + thin(400, 20, 400, 580, '#c9b17a', 3)
b += dots(20, 70, 360, 150, 9, 4) + rect(100, 300, 200, 180, PINK, 20) + rect(180, 232, 40, 74, PINK, 0) + f'<rect x="183" y="290" width="34" height="24" fill="{PINK}"/>' + dots(112, 320, 176, 150, 4, 4)
b += dots(420, 70, 360, 150, 9, 4) + rect(460, 300, 280, 250, PINK, 20) + rect(580, 232, 40, 74, PINK, 0) + f'<rect x="583" y="290" width="34" height="24" fill="{PINK}"/>' + dots(475, 325, 250, 210, 4, 4) + arrow(600, 222, 600, 318)
b += t(100, 520, 'inside: same crowding', 24, 'start') + t(100, 550, 'as outside', 24, 'start') + t(640, 276, 'air flows in', 24, 'start')
P['expl.6.0'] = b
b = t(400, 50, 'Each box is one breath. A bigger box has more air.', 28)
for y, s, n, z in ((130, 'sitting', 3, 34), (270, 'walking fast', 4, 62), (440, 'running hard', 7, 74)):
    b += t(30, y + 8, s, 26, 'start') + ''.join(rect(215 + 560 / n * (i + .5) - z / 2, y - z / 2, z, z, '#9fd4ff', 8) for i in range(n))
b += thin(215, 515, 775, 515, INK, 4) + t(495, 552, 'the same 9 seconds for all three', 26)
P['expl.7'] = b
b = head('Two paths to the same muscle') + g(brain(ORA), 330, 190, 1) + f'<path class="o" d="M150,540 Q330,390 510,540 L510,560 Q330,420 150,560Z" fill="{DIA}"/>'
b += path('M350,372 L350,452', w=9, col=ORA) + poly([(334, 446), (366, 446), (350, 474)], ORA) + path('M250,110 C60,140 90,380 196,478', w=9, col=BLUE) + poly([(182, 486), (208, 466), (214, 500)], BLUE)
b += t(560, 120, 'thinking part', 26, 'start') + t(560, 152, 'of the brain', 26, 'start') + thin(552, 120, 440, 130) + dot(440, 130, 6) + lab(560, 320, 366, 320, 'brainstem') + t(372, 420, 'runs by itself', 26, 'start', '#b85f10') + t(20, 420, 'you', 26, 'start', '#2a68a5') + t(20, 452, 'take over', 26, 'start', '#2a68a5') + lab(560, 500, 462, 512, 'diaphragm')
P['expl.8'] = b
b = ''
for i, (s1, s2, c) in enumerate((('You hold your breath.', '', '#dcebf7'), ('Carbon dioxide builds up', 'in your blood.', '#ffe9b0'), ('Cells in your brainstem', 'and neck notice it.', '#ffd0a0'), ('The urge to breathe grows,', 'and you breathe.', '#f6b0a0'))):
    y = 30 + i * 142; b += rect(150, y, 500, 104, c, 22) + (t(400, y + 46, s1, 30) + t(400, y + 84, s2, 30) if s2 else t(400, y + 62, s1, 30)) + (arrow(400, y + 104, 400, y + 134) if i < 3 else '')
P['expl.9'] = b
b = t(120, 52, 'carbon dioxide in the blood', 26, 'start') + thin(110, 70, 110, 500, INK, 4) + thin(110, 500, 750, 500, INK, 4) + dashed([(110, 190), (750, 190)], DIA, 5) + t(740, 172, 'the urge to breathe is strong', 25, 'end', DIA)
b += line([(110, 360), (360, 190)], 8, f'stroke="{GRN}"') + line([(110, 470), (620, 190)], 8, f'stroke="{RED}"') + dot(360, 190, 11, GRN) + dot(620, 190, 11, RED)
b += t(122, 226, 'after normal', 23, 'start', '#2f7a3c') + t(122, 252, 'breathing', 23, 'start', '#2f7a3c') + t(470, 350, 'after fast, deep breaths:', 24, 'start', '#c03a20') + t(470, 380, 'the warning is too late', 24, 'start', '#c03a20') + t(430, 548, 'time while you hold your breath', 26)
P['expl.9.0'] = b
def eye(x, y, p, closed=False):
    if closed: return path(f'M{x-50},{y} Q{x},{y+30} {x+50},{y}', w=6) + ''.join(thin(x + k, y + 16 - abs(k) * .15, x + k * 1.25, y + 34 - abs(k) * .2, INK, 4) for k in (-30, 0, 30))
    return f'<path class="o" d="M{x-54},{y} Q{x},{y-48} {x+54},{y} Q{x},{y+48} {x-54},{y}Z" fill="#fff"/>' + circ(x, y, 23, '#8a5a34') + dot(x, y, p)
def wave_hand(x, y, s=1): return g(tube('M0,80 L0,30', 30, SK) + rect(-28, -20, 56, 56, SK, 16) + ''.join(tube(f'M{-20+i*13},-16 L{-26+i*17},{-56 - (6 if i in (1,2) else 0)}', 9, SK) for i in range(4)) + tube('M26,6 L46,-14', 10, SK), x, y, s)
b = ''
for i, (h, c, rows) in enumerate(((['Automatic', 'only'], '#f9d3ca', ('heartbeat', 'pupils in the dark')), (['Automatic, but', 'you can take over'], '#ffe7ad', ('breathing', 'blinking')), (['You', 'decide'], '#cfe6c9', ('waving', 'drawing')))):
    x = 16 + i * 260; b += rect(x, 20, 248, 560, c, 18) + t(x + 124, 66, h[0], 25) + t(x + 124, 98, h[1], 25) + t(x + 124, 320, rows[0], 24) + t(x + 124, 540, rows[1], 24)
b += heart(140, 220, 1.3) + eye(140, 440, 18) + g(lung(1) + lung(-1) + tube('M0,-96 L0,-60', 12, '#cfe3f2'), 400, 215, .8) + eye(400, 440, 9, True) + wave_hand(660, 210, .95) + pencil(660, 430, 125, YEL, .95) + path('M600,480 q20,-24 40,0 t40,0', w=5)
P['expl.10'] = b
b = t(400, 44, '12 seconds: every dot is one heartbeat', 30)
for y, n, s in ((110, 6, 'elephant'), (205, 17, 'child'), (300, 30, 'cat'), (395, 120, 'mouse')):
    r = 5 if n == 120 else 8
    b += t(20, y + 9, s, 27, 'start') + (''.join(dot(190 + 580 * (i % 40 + .5) / 40, y - 16 + 17 * (i // 40), r, RED) for i in range(n)) if n == 120 else ''.join(dot(190 + 580 * (i + .5) / n, y, r, RED) for i in range(n)))
b += t(20, 500, 'In a minute, at rest:', 26, 'start') + t(20, 545, 'elephant 30,  child 85,  cat 150,  mouse 600', 28, 'start')
P['expl.11'] = b
b = t(400, 48, 'a bump runs along the rope', 28) + path('M110,170 L330,170 Q375,170 400,110 Q425,170 470,170 L750,170', w=12, col='#a9794a') + tube('M0,210 L80,180', 30, SK) + circ(100, 170, 24, SK) + arrow(470, 110, 590, 110)
b += t(400, 300, 'a bulge runs along the artery wall', 28) + art(410, True) + line([(560, 340), (660, 340)], 4).replace('/>', ' marker-end="url(#a)"/>') + g(line([(0, 0), (70, 0)], 5, 'stroke="#ffffff"'), 560, 410) + poly([(628, 398), (628, 422), (648, 410)], '#fff') + t(400, 530, 'The bulge is fast: 5 to 10 metres in a second.', 25) + t(400, 566, 'The blood inside (white arrow) is much slower.', 25)
P['expl.12'] = b
b = t(400, 46, 'Each red mark is one heartbeat', 28); T0, per = 70, 220
f = lambda x: 400 - 70 * math.sin((x - T0) / per * 2 * math.pi - math.pi / 2)
b += ''.join(f'<rect x="{T0+k*per}" y="90" width="{per/2}" height="390" fill="#dcebf7"/>' + t(T0 + k * per + per / 4, 520, 'in', 27) + t(T0 + k * per + per * .75, 520, 'out', 27) for k in range(3))
x = T0 + 6
while x < T0 + 3 * per:
    b += thin(x, 130, x, 220, RED, 7); ph = ((x - T0) % per) / per; x += 21 if ph < .5 else 33
b += line([(x, round(f(x), 1)) for x in range(T0, T0 + 3 * per + 1, 6)], 7, f'stroke="{BLUE}"') + t(400, 262, 'closer together while breathing in', 25) + t(400, 566, 'blue line: air in the lungs, up for in and down for out', 25)
P['expl.13'] = b

# ================= flashcards
b = g(torso(1, 0, -20), 360, 40, .95) + g(brain(ORA), 360, 108, .3) + g(lung(1) + lung(-1), 360, 320, .95) + heart(374, 330, .75) + f'<path class="o" d="M372,440 Q440,430 430,490 Q400,540 346,520 Q388,490 372,440Z" fill="#e39ab0"/>'
b += line([(374, 160), (380, 240), (366, 300)], 8, f'stroke="{VAG}"') + line([(380, 240), (420, 300)], 6, f'stroke="{VAG}"') + line([(380, 240), (352, 262), (330, 330), (346, 410), (384, 460)], 8, f'stroke="{VAG}"')
b += lab(570, 150, 372, 152, 'brainstem') + lab(570, 230, 381, 232, 'vagus nerve') + lab(570, 300, 428, 320, 'lung') + lab(570, 370, 396, 336, 'heart') + lab(570, 470, 424, 478, 'stomach')
P['term.5'] = b
b = f'<path class="o" d="M150,600 L170,470 Q70,440 90,370 L50,340 L96,270 Q90,60 320,40 Q560,40 570,270 Q570,400 500,450 L520,600Z" fill="#d9a67e"/>' + g(brain(ORA), 330, 200, 1.15) + tube('M378,418 L424,600', 24, '#f3e3b0') + lab(620, 180, 490, 190, 'brain', 'start', 28) + lab(600, 350, 385, 350, 'brainstem', 'start', 28) + lab(600, 530, 420, 530, 'spinal', 'start', 28) + t(608, 572, 'cord', 28, 'start')
P['term.6'] = b
P['term.9'] = head('The diaphragm') + chest(360, 290, 1.25, False) + lab(600, 260, 452, 300, 'lung', 'start', 28) + lab(600, 470, 500, 446, 'diaphragm', 'start', 28)
P['term.10'] = head('The ribs go up and out') + chest(400, 300, 1.2, True) + arrow(210, 360, 120, 270) + arrow(590, 360, 680, 270) + t(400, 590, 'The muscles between the ribs lift them.', 26)
P['term.15'] = FLOOR + person(260, 520, 1.25, pose='pulse', sit=True) + sw(560, 330, 70, '') + t(560, 110, 'How long until I have', 28) + t(560, 146, 'my resting number again?', 28)

# ================= things needed
def I_watch(x, y): return sw(x, y, 58, '')
def I_chair(x, y): return rect(x - 42, y - 84, 84, 76, '#d9a14e', 8) + rect(x - 50, y - 8, 100, 20, '#e0b060', 5) + rect(x - 46, y + 12, 12, 64, '#d9a14e', 2) + rect(x + 34, y + 12, 12, 64, '#d9a14e', 2)
def I_note(x, y): return page(x - 62, y - 76, 124, 152) + ''.join(thin(x - 22, y - 44 + k * 28, x + 48, y - 44 + k * 28, '#9db8d0', 3) for k in range(5)) + pencil(x + 84, y + 18, -62, YEL, .9)
def I_step(x, y): return rect(x - 90, y - 10, 180, 56, '#d6dfe8', 3) + rect(x - 90, y - 66, 90, 56, '#d6dfe8', 3)
def I_graph(x, y): return rect(x - 66, y - 76, 132, 152, '#fff', 3) + ''.join(thin(x - 66 + 22 * k, y - 74, x - 66 + 22 * k, y + 74, '#9fd0b0', 2) for k in range(1, 6)) + ''.join(thin(x - 64, y - 76 + 21.7 * k, x + 64, y - 76 + 21.7 * k, '#9fd0b0', 2) for k in range(1, 7))
def I_tape(x, y): return f'<path d="M{x-90},{y+50} C{x-40},{y-90} {x+20},{y+90} {x+90},{y-50}" fill="none" stroke="{INK}" stroke-width="34"/><path d="M{x-90},{y+50} C{x-40},{y-90} {x+20},{y+90} {x+90},{y-50}" fill="none" stroke="{YEL}" stroke-width="27"/><path d="M{x-90},{y+50} C{x-40},{y-90} {x+20},{y+90} {x+90},{y-50}" fill="none" stroke="{INK}" stroke-width="14" stroke-dasharray="3 12"/>'
def I_cloth(x, y): return f'<path class="o" d="M{x-76},{y-50} Q{x},{y-66} {x+76},{y-50} L{x+70},{y+52} Q{x},{y+38} {x-70},{y+52}Z" fill="#9fd4ff"/>' + thin(x - 70, y + 22, x + 70, y + 22, '#fff', 6)
def I_glass(x, y): return poly([(x - 42, y - 70), (x + 42, y - 70), (x + 32, y + 70), (x - 32, y + 70)], '#eef7fc') + poly([(x - 38, y - 24), (x + 38, y - 24), (x + 32, y + 70), (x - 32, y + 70)], '#9fd4ff')
def I_cols(x, y): return pencil(x, y - 24, -12, RED, 1.2) + pencil(x, y + 28, -12, BLUE, 1.2)
def I_paper(x, y): return rect(x - 62, y - 76, 124, 152, '#fff', 3) + pencil(x + 84, y + 18, -62, YEL, .9)
W = (I_watch, 'phone or stopwatch')
N = (I_note, 'notebook and pencil')
for k, its in {'a1': [W], 'a2': [W, (I_chair, 'chair'), N], 'a3': [W, N], 'a4': [W, (I_paper, 'paper and pencil')], 'e1': [W, (I_step, 'low, sturdy step'), (I_chair, 'chair'), N, (I_graph, 'squared paper')],
               'e2': [(I_tape, 'soft tape measure'), (I_chair, 'chair without arms'), N], 'p1': [W, (I_graph, 'squared paper'), (I_cols, 'two coloured pencils'), N],
               'c1': [W, (I_chair, 'chair'), (I_cloth, 'cool, damp cloth'), (I_glass, 'glass of water'), (I_step, 'low step'), N]}.items():
    n = len(its); cut = (n + 1) // 2 if n > 3 else n; rows = [its[:cut], its[cut:]] if n > 3 else [its]; b = ''
    for r, row in enumerate(rows):
        y = (165 if r == 0 else 425) if len(rows) == 2 else 270
        for i, (fn, s) in enumerate(row): x = 800 / len(row) * (i + .5); b += fn(x, y) + t(x, y + 122, s, 24)
    P['flow.' + k] = b

# ================= steps: game
def card(x, y, w=130, h=180): return rect(x, y, w, h, '#fff', 12)
b = '<rect width="800" height="600" fill="#e9c98a"/>' + t(400, 70, "every 'you can take over' card", 29)
for i, ic in enumerate(('lungs', 'eye', 'mouth')): 
    x = 50 + i * 165; b += card(x, 180) + (g(lung(1) + lung(-1), x + 65, 262, .55) if ic == 'lungs' else eye(x + 65, 270, 8, True) if ic == 'eye' else f'<path class="o" d="M{x+20},270 Q{x+65},225 {x+110},270 Q{x+65},330 {x+20},270Z" fill="#8a2f2a"/>')
b += card(575, 150) + path('M605,210 L675,210 M605,240 L675,240 M605,270 L660,270', w=5, col='#9aa4b0') + tube('M800,420 L720,300', 44, SK) + circ(700, 292, 30, SK) + t(300, 440, 'Put them in a row, fronts up.', 28)
P['setup.g1.3'] = b
P['setup.g1.4'] = '<rect width="800" height="600" fill="#e9c98a"/>' + card(110, 150, 210, 290) + heart(215, 300, 1.5) + card(480, 150, 210, 290) + g(lung(1) + lung(-1) + tube('M0,-96 L0,-60', 12, '#cfe3f2'), 585, 290, .9) + t(400, 330, '?', 110) + t(215, 490, 'your heart', 29) + t(585, 490, 'your breathing', 29)

# ================= steps: e1
b = page(90, 40, 620, 520) + t(150, 100, 'My guesses', 29, 'start') + thin(150, 150, 660, 150, '#9db8d0', 3) + thin(150, 196, 660, 196, '#9db8d0', 3) + table(140, 230, ['moment', 'beats|in 15 seconds', 'beats|in a minute'], ['', '', '', ''], [170, 190, 190], 52, 24, 80) + pencil(690, 190, 130)
P['setup.e1.0'] = b
def dphone(x, y, s): return dad(x, y, 1.2, 'hold') + rect(x - 158, y - 272, 78, 110, '#2f3646', 8) + rect(x - 151, y - 262, 64, 90, '#e8f4fb', 3) + t(x - 119, y - 208, s, 26)
P['setup.e1.1'] = FLOOR + person(230, 520, 1.2, pose='pulse', sit=True) + dphone(600, 520, '15 s')
P['setup.e1.2'] = FLOOR + person(280, 520, 1.3, pose='down', sit=True) + sw(590, 260, 80, 'sit still: 2 minutes', 0)
def stepper(s, extra=''): return FLOOR + rect(60, 460, 330, 60, '#d6dfe8', 2) + rect(60, 400, 150, 60, '#d6dfe8', 2) + person(300, 460, 1.1) + arrow(440, 500, 440, 400) + arrow(480, 400, 480, 500) + sw(630, 250, 74, s) + extra
P['setup.e1.3'] = stepper('step for 15 seconds', t(460, 560, 'up, up, down, down', 26))
P['setup.e1.4'] = stepper('step for 30 seconds', t(460, 560, 'up, up, down, down', 26))
b = FLOOR + person(210, 520, 1.2, pose='pulse', sit=True) + t(560, 150, 'after 60 seconds of stepping:', 25) + t(560, 184, 'count four times, no break', 25)
b += ''.join(rect(365 + i * 102, 230, 102, 90, '#fff', 0) + t(416 + i * 102, 284, f'{i+1}', 30) + t(416 + i * 102, 356, '15 s', 25) for i in range(4))
P['setup.e1.5'] = b
P['setup.e1.6'] = FLOOR + person(210, 520, 1.2, pose='pulse', sit=True) + sw(470, 250, 62, '2 minutes') + sw(670, 250, 62, '3 minutes') + t(570, 120, 'count again at', 27)
def axes(x, y, w, h, xs, xl): return thin(x, y - h, x, y) + thin(x, y, x + w, y) + ''.join(thin(x, y - h * k / 5, x + w, y - h * k / 5, '#e3d7b6', 2) for k in range(1, 6)) + ''.join(thin(x + w * a, y, x + w * a, y + 10) + t(x + w * a, y + 36, s, 23) for a, s in zip(xs, xl))
b = page(20, 60, 370, 470) + page(410, 60, 370, 470) + t(215, 105, 'stepping', 28) + t(605, 105, 'resting', 28) + axes(80, 430, 280, 270, (.03, .25, .5, 1), ('0', '15', '30', '60')) + t(220, 505, 'seconds', 24) + axes(470, 430, 280, 270, (.03, 1 / 3, 2 / 3, 1), ('stop', '1', '2', '3')) + t(610, 505, 'minutes', 24) + t(84, 148, 'beats per minute', 23, 'start') + t(474, 148, 'beats per minute', 23, 'start')
P['setup.e1.7'] = b
P['setup.e1.8'] = FLOOR + person(240, 520, 1.25, pose='book') + page(180, 300, 120, 90) + dad(570, 520, 1.25) + t(400, 130, '?', 90)

# ================= steps: e2
P['setup.e2.0'] = page(20, 50, 760, 420) + table(62, 100, ['way of breathing', 'after|breathing out', 'after|breathing in', 'how much|it grew'], ['quiet', 'deepest, straight', 'deepest, bent'], [230, 165, 155, 145], 76, 24, 90) + t(400, 530, 'Which one will grow most? Guess first.', 28)
def tape(x, y, s=1.2): return g(rect(-41, -172, 82, 15, YEL, 2) + ''.join(thin(-34 + k * 8, -170, -34 + k * 8, -163, INK, 1.5) for k in range(9)) + tube('M6,-164 L26,-122', 8, YEL), x, y, s)
def measured(words, arrow_w): 
    x = 330
    b = FLOOR + person(x, 520, 1.45, pose='down', sit=True) + tape(x, 520, 1.45) + t(600, 150, words[0], 28) + t(600, 186, words[1], 28)
    return b + (f'<line x1="560" y1="250" x2="410" y2="200" stroke="{BLUE}" stroke-width="{arrow_w}"/>' + poly([(415, 200 - arrow_w * 1.3), (405, 200 + arrow_w * 1.6), (384, 190)], BLUE) + t(600, 282, 'air', 26) if arrow_w else '')
P['setup.e2.1'] = measured(('Breathe normally.', ''), 0) + lab(590, 330, 392, 296, 'tape, just under') + t(598, 372, 'the armpits', 26, 'start')
P['setup.e2.2'] = measured(('a quiet breath', 'out, then in'), 6)
P['setup.e2.3'] = measured(('your deepest', 'breath in'), 16)
b = FLOOR + rect(210, 250, 20, 270, '#d9a14e', 3) + rect(210, 390, 190, 22, '#e0b060', 5) + rect(376, 412, 16, 108, '#d9a14e', 2) + tube('M290,372 L420,378 L424,505', 36, VIO) + el(436, 512, 30, 12, '#5a3a2a')
b += f'<path class="o" d="M250,384 Q236,270 330,226 Q384,214 404,250 Q398,300 352,324 L336,384Z" fill="{ORA}"/>' + tube('M276,262 L366,320', 11, YEL) + circ(440, 232, 44, SK) + f'<path class="o" d="M404,256 C380,196 440,176 476,206 C450,208 424,220 404,256Z" fill="{HAIR}"/>' + circ(404, 186, 18, HAIR) + dot(464, 238, 5) + tube('M372,262 L400,330 L440,352', 22, ORA) + circ(446, 352, 14, SK) + rect(446, 318, 22, 44, '#2f3646', 4)
b += t(600, 130, 'bent forward,', 28) + t(600, 166, 'deepest breath in', 28) + lab(150, 180, 280, 262, 'tape', 'middle').replace('y="189"', 'y="168"')
P['setup.e2.4'] = b
b = page(60, 90, 680, 400)
for y, s in ((200, 'after breathing in'), (290, 'after breathing out'), (410, 'how much it grew')): b += t(130, y + 10, s, 28, 'start') + rect(480, y - 34, 170, 66, '#fff', 8) + t(700, y + 10, 'cm', 27)
b += t(450, 300, '−', 44) + thin(470, 345, 720, 345, INK, 5) + pencil(330, 540, -8)
P['setup.e2.5'] = b

# ================= steps: a1 to a4
P['setup.a1.0'] = FLOOR + person(210, 520, 1.25, pose='pulse', sit=True) + person(590, 520, 1.25, pose='belly', sit=True) + t(210, 52, '1. pulse: 15 seconds', 27) + t(590, 52, '2. breaths: 15 seconds', 27) + thin(400, 30, 400, 510, '#c9b17a', 3)
P['setup.a1.1'] = FLOOR + person(400, 520, 1.3, pose='pulse', sit=True) + bubble(60, 50, 210, 90, ['slow down!'], (322, 190), 28, True) + bubble(540, 50, 210, 90, ['go faster!'], (478, 190), 28, True)
P['setup.a1.2'] = FLOOR + person(270, 520, 1.3, sit=True, happy=False) + dad(600, 520, 1.2) + bubble(400, 40, 330, 90, ['1  2  3  4  5'], (590, 170), 32)
P['setup.a2.0'] = FLOOR + person(230, 520, 1.25, pose='pulse', sit=True) + dad(590, 520, 1.2) + bubble(380, 40, 340, 96, ['How was your day?'], (580, 180), 27)
P['setup.a2.1'] = FLOOR + person(230, 520, 1.3, pose='pulse', happy=False) + dad(590, 520, 1.2) + bubble(390, 40, 330, 96, ['Ready... wait...'], (580, 180), 28) + t(230, 62, "don't move yet", 27)
pair = page(130, 50, 540, 500) + table(190, 110, ['', 'calm', 'waiting'], ['1', '2', '3'], [70, 190, 190], 100, 28, 70)
P['setup.a2.2'] = pair + pencil(650, 460, 130)
P['setup.a2.3'] = pair + ''.join(circ(450, 230 + k * 100, 27, '#fff') + t(450, 243 + k * 100, '?', 38, col=RED) for k in range(3)) + t(400, 535, 'higher, lower or the same?', 27)
P['setup.a3.0'] = FLOOR + person(400, 520, 1.35, sit=True) + arrow(170, 200, 335, 200) + arrow(465, 200, 630, 200) + t(180, 120, 'in', 30) + t(180, 160, '1 2 3 4', 30) + t(620, 120, 'out', 30) + t(620, 160, '1 2 3 4 5 6', 30)
b = '<rect width="800" height="600" fill="#e9c98a"/>' + g(hand, 0, -20, .8) + g(two(380, 356), 0, -84, .8) + rect(60, 350, 680, 150, '#fffdf7', 6) + ''.join(dot(x, 425, 9) for x in (100, 150, 200, 250, 300)) + thin(330, 380, 330, 470, INK, 6) + dot(380, 425, 9) + pencil(470, 400, 160, YEL, 1.2) + t(205, 540, 'a dot for each beat', 26) + t(560, 540, 'a line when the breath changes', 26) + t(200, 384, 'in', 26) + t(620, 470, 'out', 26)
P['setup.a3.1'] = b
b = page(70, 70, 660, 440)
for y, s, n in ((190, 'dots in', 2), (370, 'dots out', 3)): b += t(120, y + 10, s, 30, 'start') + rect(270, y - 42, 120, 82, '#fff', 8) + t(450, y + 12, f'÷ {n}  =', 36) + rect(530, y - 42, 120, 82, '#fff', 8) + t(590, y + 72, 'beats in 10 s', 23)
P['setup.a3.2'] = b
def elephant(x, y, s): return g(''.join(rect(a, 20, 34, 90, '#9aa0ae', 8) for a in (-90, -44, 20, 62)) + el(0, 0, 115, 72, '#9aa0ae') + tube('M138,0 Q160,70 140,104', 20, '#9aa0ae') + circ(112, -26, 52, '#9aa0ae') + el(82, -22, 30, 42, '#b4b9c6') + dot(132, -36, 5) + path('M-112,-10 Q-136,20 -128,50', w=6), x, y, s)
def cat(x, y, s): return g(path('M60,40 Q110,20 96,-40', w=12) + el(10, 40, 58, 46, '#e39a4a') + circ(-36, -18, 38, '#e39a4a') + poly([(-66, -38), (-62, -76), (-38, -54)], '#e39a4a') + poly([(-34, -54), (-10, -76), (-6, -38)], '#e39a4a') + dot(-48, -20, 5) + dot(-24, -20, 5) + path('M-44,-4 Q-36,4 -28,-4', w=3) + el(-20, 84, 22, 10, '#e39a4a') + el(36, 84, 22, 10, '#e39a4a'), x, y, s)
P['setup.a4.0'] = FLOOR + person(190, 520, 1.25, pose='clap') + elephant(530, 400, 1.1) + ''.join((circ(70 + i * 72, 90, 30, YEL) if i % 2 else '') + t(70 + i * 72, 100, str(i + 1), 30) for i in range(10)) + t(540, 168, 'clap on the circled numbers', 27)
P['setup.a4.1'] = FLOOR + person(180, 520, 1.25, pose='clap') + g(face(), 440, 620, 1.3) + cat(650, 310, 1.1) + t(440, 440, 'child', 27) + t(440, 474, '14 claps', 27) + t(650, 440, 'cat', 27) + t(650, 474, '25 claps', 27) + sw(545, 110, 50, 'in 10 seconds')
def mouse(x, y, s): return g(path('M70,20 Q130,30 140,-20', w=5, col='#c98a96') + el(20, 10, 62, 38, '#a8a29a') + el(-44, 14, 34, 24, '#a8a29a') + circ(-30, -16, 17, '#d9b0b0') + dot(-56, 8, 4) + dot(-78, 16, 5) + el(0, 46, 14, 6, '#d9b0b0') + el(44, 46, 14, 6, '#d9b0b0'), x, y, s)
def hummer(x, y, s): return g(poly([(50, 30), (110, 66), (92, 20)], '#2f7d57') + el(20, 10, 48, 24, '#3aa373', 20) + el(28, -36, 18, 46, '#8fd0b0', 24) + circ(-30, -16, 20, '#3aa373') + line([(-48, -18), (-112, -30)], 5) + dot(-36, -20, 4), x, y, s)
b = mouse(190, 130, 1.3) + hummer(590, 130, 1.3) + t(190, 250, 'mouse', 27) + t(190, 286, '600 in a minute', 27) + t(590, 250, 'hummingbird, flying', 27) + t(590, 286, '1,200 in a minute', 27)
b += f'<rect x="0" y="500" width="800" height="100" fill="#d9a14e"/>' + thin(0, 500, 800, 500) + tube('M0,410 L190,420', 74, SK) + tube('M200,420 L330,410 L372,478', 26, SK) + path('M405,440 q14,14 0,28 M425,430 q22,24 0,48', w=5) + sw(600, 400, 46, '') + t(700, 412, '10 s', 27)
P['setup.a4.2'] = b

# ================= steps: p1
mom = ['waking, in bed', 'after breakfast', 'study time', 'right after play', 'after dinner', 'in bed, before sleep']
P['setup.p1.0'] = page(60, 30, 680, 490) + table(110, 60, ['moment', 'day 1', 'day 2'], mom, [290, 150, 150], 60, 25, 60) + g(poly([pol(0, 0, 18 if k % 2 == 0 else 8, 36 * k) for k in range(10)], YEL), 130, 560) + t(160, 569, 'my guess: highest', 25, 'start') + circ(470, 560, 14, '#fff') + t(496, 569, 'my guess: lowest', 25, 'start')
b = ''
for i, s in enumerate(['after breakfast', 'study time', 'right after play', 'after dinner', 'before sleep']):
    x, y = (20 + i * 260, 30) if i < 3 else (150 + (i - 3) * 260, 310); cx, cy = x + 120, y + 100
    b += rect(x, y, 240, 250, '#26305c' if i == 4 else '#fffdf7', 16) + (rect(x + 6, y + 200, 228, 44, '#fffdf7', 10) if i == 4 else '') + t(cx, y + 230, s, 25)
    b += (el(cx, cy, 86, 40, '#fff') + el(cx - 24, cy - 8, 34, 14, '#fff8ec') + el(cx + 26, cy - 2, 34, 14, '#fff8ec') if i == 0 else poly([(cx, cy - 30), (cx - 80, cy - 44), (cx - 80, cy + 30), (cx, cy + 46)], '#fff') + poly([(cx, cy - 30), (cx + 80, cy - 44), (cx + 80, cy + 30), (cx, cy + 46)], '#fff') if i == 1 else circ(cx, cy, 46, RED) + path(f'M{cx-44},{cy-10} Q{cx},{cy+20} {cx+44},{cy-10}', w=5, col='#fff') if i == 2 else el(cx, cy, 90, 46, '#d7dde4') + circ(cx - 30, cy - 4, 26, '#f0d9a8') + el(cx + 34, cy - 10, 24, 14, YEL) + el(cx + 30, cy + 18, 22, 11, GRN) if i == 3 else circ(cx + 60, cy - 50, 22, '#fff3c4') + rect(cx - 90, cy + 30, 180, 30, BLUE) + el(cx - 62, cy + 20, 30, 16, '#fff'))
P['setup.p1.2'] = b
def graph6(extra): return rect(60, 30, 680, 540, '#fffdf7', 8) + axes(140, 440, 560, 340, [.06 + .175 * k for k in range(6)], ['', '', '', '', '', '']) + ''.join(t(128, 440 - 68 * (k + 1) + 8, str(v), 24, 'end') for k, v in enumerate((60, 80, 100, 120, 140))) + ''.join(t(140 + 560 * (.06 + .175 * k), 482 + (28 if k % 2 else 0), s, 23) for k, s in enumerate(('waking', 'breakfast', 'study', 'play', 'dinner', 'bed'))) + t(140, 72, 'beats per minute', 24, 'start') + extra
P['setup.p1.3'] = graph6(pencil(425, 64, 0, RED, .8) + t(484, 72, 'day 1', 24, 'start') + pencil(617, 64, 0, BLUE, .8) + t(674, 72, 'day 2', 24, 'start'))
P['setup.p1.4'] = page(60, 40, 680, 320) + t(240, 190, 'the same?', 40, col=GRN) + t(560, 190, 'different?', 40, col=RED) + ''.join(tube(f'M{x},600 L{x},440', 70, SK) + tube(f'M{x},440 L{x},320', 26, SK) for x in (240, 560)) + t(400, 100, 'your page with both days', 27)

# ================= steps: c1
b = page(130, 30, 540, 540) + t(420, 92, 'Calm a racing pulse: ideas', 29)
for k in range(6): b += thin(190, 170 + k * 66, 560, 170 + k * 66, '#9db8d0', 4) + rect(590, 136 + k * 66, 38, 38, '#fff', 5) + (line([(597, 156 + k * 66), (607, 168 + k * 66), (632, 128 + k * 66)], 7, f'stroke="{GRN}"') if k in (1, 4) else '')
P['setup.c1.0'] = b
def chain(its):
    n = len(its); w = 760 / n - 26; b = ''
    for i, (a, c, z, col) in enumerate(its):
        x = 20 + i * (w + 26) + (i and 0); b += rect(x, 170, w, 250, col, 18) + t(x + w / 2, 240, a, 26) + t(x + w / 2, 274, c, 26) + sw(x + w / 2, 342, 28, '') + t(x + w / 2, 405, z, 26) + (arrow(x + w + 1, 295, x + w + 20, 295) if i < n - 1 else '')
    return b
S1, S3 = ('do', 'step-ups', '45 s', '#ffd0a0'), ('count your', 'pulse', '15 s', '#f9d3ca')
P['setup.c1.1'] = t(400, 100, 'First test: just sitting', 31) + chain([S1, ('just', 'sit', '45 s', '#dcebf7'), S3])
P['setup.c1.2'] = t(400, 100, 'Then test each of your two ideas', 31) + chain([('rest', 'first', '5 min', '#e6e6e6'), S1, ('use your', 'idea', '45 s', '#cfe6c9'), S3])
P['setup.c1.3'] = page(40, 50, 720, 480) + table(95, 110, ['test', 'beats in 15 s', 'beats in a minute'], ['just sitting', 'idea 1', 'idea 2'], [200, 200, 240], 90, 26, 70) + pencil(700, 490, 130)

# ================= story
b = '<rect width="800" height="600" fill="#cfe4ee"/>' + f'<path class="o" d="M-10,330 Q200,290 460,330 L440,470 L-10,480Z" fill="{YEL}"/>' + f'<path class="o" d="M810,420 Q640,400 520,440 L540,610 L810,610Z" fill="#a8743a"/>' + ''.join(path(f'M{x},{y} q20,-12 40,0 t40,0', w=4, col='#8fb8cc') for x, y in ((60, 540), (260, 560), (560, 90), (80, 110), (330, 70)))
b += g(hand, 10, -30, .84) + tube('M0,222 L180,224', 84, '#3b5fa8') + f'<path class="o" d="M810,40 L640,60 L470,150 L380,165 L360,215 A17,17 0 0 0 392,226 L398,232 A17,17 0 0 0 430,222 L520,214 L700,170 L810,160Z" fill="#b57a52"/>' + thin(394, 224, 404, 188, INK, 4) + f'<path class="o" d="M810,24 L690,44 L710,180 L810,170Z" fill="#7a4fa0"/>'
b += tube('M810,520 L660,500', 60, '#7a4fa0') + circ(630, 496, 34, '#b57a52') + sw(600, 470, 58, '', .25)
P['story.3'] = b

# ================= worksheets
lines4 = lambda y0, n: ''.join(num(520, y0 + k * 90, k + 1) + thin(556, y0 + 14 + k * 90, 770, y0 + 14 + k * 90, INK, 3) for k in range(n))
b = chest(250, 300, 1.35, False) + lines4(130, 4)
for n, (x1, y1, x2, y2) in enumerate(((330, 90, 252, 150), (60, 320, 190, 330), (440, 250, 360, 262), (440, 430, 360, 446)), 1): b += thin(x1, y1, x2, y2) + dot(x2, y2, 6) + num(x1, y1, n)
P['ws.ws-core.9'] = b
P['ws.ws-core.11'] = axes(110, 480, 640, 380, (.15, .55), ('start', 'stop')) + t(430, 570, 'time', 27) + t(112, 68, 'beats per minute', 26, 'start')
b = heart(250, 400, 3.2) + path('M190,20 C190,120 150,170 176,262', w=12, col=VAG) + path('M330,20 C330,120 260,190 212,274', w=12, col=GRN) + circ(192, 290, 20, YEL) + t(90, 50, 'slower', 27) + t(420, 50, 'faster', 27) + thin(70, 290, 184, 290) + num(60, 290, 1) + thin(80, 150, 166, 168) + num(70, 148, 2) + thin(400, 150, 306, 150) + num(410, 150, 3) + lines4(230, 3)
P['ws.ws-stretch.14'] = b

# a picture card of the game: goosebumps, close up on a forearm
def goose():
    b = f'<rect width="800" height="600" fill="#a9c6dc"/>' + path('M-20,250 C200,170 560,140 820,70 L820,560 C560,540 220,560 -20,600Z', SK, 6)
    for r in range(6):
        for k in range(11):
            x = 20 + k * 76 + (r % 2) * 38; y0 = 250 - x * .2; y = y0 + 48 + r * (560 - y0 - 60) / 6 + (k * 7 % 5) * 3; s = .8 + .08 * r
            b += f'<g transform="translate({x} {y:.0f}) scale({s:.2f})"><ellipse cx="3" cy="6" rx="21" ry="15" fill="#6f4029"/><ellipse cx="0" cy="0" rx="19" ry="15" fill="#b57a54"/><ellipse cx="-5" cy="-5" rx="9" ry="6" fill="#d9a580"/><path d="M0,-5 Q2,-34 9,-56" fill="none" stroke="{HAIR}" stroke-width="3.5" stroke-linecap="round"/></g>'
    return b
P['card.organs-inside-L4-g1-0-08'] = goose()
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, v in P.items(): open(f'{out}/{k}.svg', 'w').write(wrap(v))
    print(len(P))

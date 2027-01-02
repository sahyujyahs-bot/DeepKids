"""Drawings for sci.body.immune-system.L4: python3 rw_immune_l4.py <out folder>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big, TEAL
RED, GRN, BLU, YEL, PUR, ORA, PAPER = '#d94b3d', '#6fb44a', '#bfe0f5', '#f6c744', '#8f6ad1', '#e8833a', '#fffdf5'
COL = {'tri': RED, 'sq': '#3f86c9', 'rd': GRN}
out = {}
def put(k, *b): out[k] = ''.join(b)
def lab(x, y, s, size=26, col=INK, a='middle'): return ''.join(big(x, y + i * size * 1.2, t, size, col, a) for i, t in enumerate(s.split('|')))
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3)
def cup(tip, f):
    n = {'tri': '-7,-20 0,-4 7,-20', 'sq': '-7,-20 -7,-6 7,-6 7,-20'}.get(tip)
    if n: return f'<polygon points="-14,0 -14,-20 {n} 14,-20 14,0" fill="{f}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    return f'<path d="M-14,0 L-14,-20 L-8,-20 A8,8 0 0 0 8,-20 L14,-20 L14,0 Z" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'
L, AN = 34, 35
def ab(x, y, s=1, rot=0, tip='tri', f=None):  # an antibody: the joint of the Y is at x, y
    f = f or COL[tip]; a = math.radians(AN); ex, ey = L * math.sin(a), L * math.cos(a)
    lim = ''.join(f'<path d="M0,40 L0,0 M0,0 L{-ex},{-ey} M0,0 L{ex},{-ey}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for c, w in ((INK, 12), (f, 7)))
    return g(lim + g(cup(tip, f), -ex, -ey, 1, -AN) + g(cup(tip, f), ex, -ey, 1, AN), x, y, s, rot)
def spike(tip, r, s=1):
    b = thin(0, -r, 0, -r - 12 * s, INK, 4); y = -r - 10 * s
    if tip == 'tri': return b + poly([(-7 * s, y), (7 * s, y), (0, y - 16 * s)], COL[tip])
    if tip == 'sq': return b + f'<rect x="{-7*s}" y="{y-14*s}" width="{14*s}" height="{14*s}" fill="{COL[tip]}" stroke="{INK}" stroke-width="3"/>'
    return b + circ(0, y - 7 * s, 8 * s, COL[tip])
def germ(x, y, r=34, tip='tri', f='#c9a3dd', n=8, s=1, off=0): return g(''.join(g(spike(tip, r, s), 0, 0, 1, off + k * 360 / n) for k in range(n)) + circ(0, 0, r, f), x, y)
def stick(x, y, r, th, tip='tri', s=1, f=None):  # an antibody held on the spike at th degrees (0 is up)
    a = math.radians(th); d = r + (10 + 20 + L) * s; return ab(x + d * math.sin(a), y - d * math.cos(a), s, th + 180 - AN, tip, f)
def bcell(x, y, r=40, tip='tri', n=8, s=.5, f=BLU):
    b = ''
    for k in range(n):
        a = math.radians(k * 360 / n); d = r + 36 * s; b += ab(d * math.sin(a), -d * math.cos(a), s, k * 360 / n, tip)
    return g(b + circ(0, 0, r, f) + circ(0, 0, r * .45, '#5f9fd0'), x, y)
def eater(x, y, s=1): return g('<path class="o" d="M-60,-10 C-70,-60 -20,-70 5,-58 C50,-72 75,-30 62,0 C76,40 35,66 5,54 C-35,72 -72,40 -60,-10Z" fill="#fdfbf0"/>' + circ(-16, -8, 15, PUR) + circ(8, 4, 15, PUR) + circ(-6, 22, 13, PUR), x, y, s)
def tcell(x, y, r=42, f='#f8cf8a'): return circ(x, y, r, f) + circ(x, y, r * .5, ORA)
SK, HAIR = '#b97a50', '#2a2230'
def bust(x, y, s=1, skin=SK, hair=HAIR, shirt=TEAL, mood='smile', spots=False, long=False, cap=False, extra=''):
    b = (f'<path class="o" d="M-58,-20 C-64,-82 64,-82 58,-20 L62,62 L-62,62 Z" fill="{hair}"/>' if long else '')
    b += f'<path class="o" d="M-85,150 C-85,84 -50,72 -18,66 L18,66 C50,72 85,84 85,150 Z" fill="{shirt}"/>' + rect(-15, 40, 30, 34, skin, 4) + el(0, 0, 50, 56, skin)
    b += f'<path class="o" d="M-50,-8 C-58,-76 58,-76 50,-8 C34,-36 -20,-44 -50,-8Z" fill="{hair}"/>'
    if cap: b += '<path class="o" d="M-60,-14 C-66,-90 66,-90 60,-14 C40,-34 -40,-34 -60,-14Z" fill="#fffdf5"/>'
    b += (line([(-26, 2), (-14, 2)], 4) + line([(14, 2), (26, 2)], 4) if mood in ('shut', 'sneeze') else dot(-19, 2, 4.5) + dot(19, 2, 4.5))
    b += {'smile': path('M-14,26 Q0,38 14,26', w=4), 'sad': path('M-14,32 Q0,22 14,32', w=4), 'shut': path('M-10,28 L10,28', w=4), 'sneeze': el(0, 30, 11, 14, '#7c2f33')}[mood]
    if spots: b += ''.join(dot(a, c, 5, '#d8453b') for a, c in ((-30, 16), (32, 18), (-8, -14), (22, -18), (8, 12), (-20, 38), (30, 36)))
    return g(b + extra, x, y, s)
def page(x, y, w, h): return rect(x, y, w, h, PAPER, 10)
def die(x, y, n=3, s=1):
    P = {1: [(0, 0)], 2: [(-14, -14), (14, 14)], 3: [(-14, -14), (0, 0), (14, 14)], 4: [(-14, -14), (14, 14), (-14, 14), (14, -14)]}[n]
    return g(rect(-30, -30, 60, 60, '#fff', 10) + ''.join(dot(a, b, 5.5) for a, b in P), x, y, s)
def shield(x, y, s=1): return g('<path class="o" d="M-16,-18 L0,-23 L16,-18 L16,2 C16,14 6,20 0,24 C-6,20 -16,14 -16,2Z" fill="#5aa545"/>', x, y, s)
def town(x, y, c, n=5, red=(), sh=()):
    b = ''
    for k in range(n * n):
        q, r = k % n, k // n; b += rect(x + q * c, y + r * c, c, c, RED if k + 1 in red else '#fff', 0)
        if k + 1 in sh: b += shield(x + (q + .5) * c, y + (r + .5) * c, c / 62)
    return b
def arm(x, y, s=1, skin=SK, sleeve='#e8b64a', extra=''): return g(f'<path class="o" d="M0,0 L70,300 Q95,330 128,306 Q142,290 132,262 L122,-6 Z" fill="{skin}"/>' + f'<path class="o" d="M-30,-110 Q60,-150 150,-100 L150,10 Q60,36 -24,16 Z" fill="{sleeve}"/>' + line([(-24, -8), (150, -14)], 4) + extra, x, y, s)
def bottle(x, y, f='#a9d8f0', s=1): return g(rect(-16, -82, 32, 18, '#3f86c9', 4) + '<path class="o" d="M-14,-64 L14,-64 L30,-36 L30,70 L-30,70 L-30,-36Z" fill="#eef7fb"/>' + f'<rect x="-27" y="-24" width="54" height="91" fill="{f}"/>', x, y, s)

# ---- opening
put('hook', lab(400, 46, 'The same person, twice', 32), rect(30, 75, 740, 235, '#fbe6d8', 14), bust(180, 170, .85, mood='sad', spots=True), germ(330, 180, 26, 'tri'), lab(560, 160, 'The first time:|itchy spots, fever,|ill for a week', 28),
    rect(30, 335, 740, 240, '#dcefe4', 14), bust(150, 410, .72), bust(330, 410, .72, skin='#c98d62', shirt='#d9778a', mood='sad', spots=True, long=True), germ(240, 370, 18, 'tri', s=.7), lab(150, 553, 'same person', 25), lab(330, 553, 'ill friend', 25), lab(585, 425, 'Years later, right|beside an ill friend:|stays well', 28))
put('intro', arm(300, 180, 1.1, extra=circ(70, 92, 13, '#d9a27c') + circ(70, 92, 5, '#c58a63')), lab(630, 270, 'a small round scar|from the BCG injection', 27), lead(490, 268, 398, 280), lab(160, 190, 'sleeve|rolled up', 26))
out['spot.0'] = out['intro']
# ---- cards
put('expl.0', rect(0, 110, 800, 490, '#f0b98e', 0), rect(0, 90, 300, 40, '#e0a377', 0), rect(500, 90, 300, 40, '#e0a377', 0), path('M300,130 Q400,290 500,130 L500,60 L300,60Z', '#fff6e0', 4), lab(400, 50, 'scraped skin', 28),
    ''.join(el(x, y, 20, 11, GRN, r) for x, y, r in ((345, 245, 20), (420, 270, -20), (470, 225, 40), (300, 300, 0))), lab(640, 190, 'germs get in', 27), lead(560, 196, 492, 222),
    path('M-10,470 L810,470 L810,570 L-10,570Z', '#d94b3d'), ''.join(el(x, 520, 24, 14, '#f3877b') for x in (60, 170, 500, 620, 740)), eater(290, 520, .62), eater(330, 385, .7), eater(460, 345, .7), lab(130, 330, 'white blood|cells come and|eat germs', 26), lab(630, 440, 'blood vessel', 26), arrow(300, 470, 315, 432))
put('expl.0.0', lab(400, 50, 'The first time you meet a germ', 32), rect(70, 120, 660, 70, '#f6c744', 12), lab(400, 165, 'quick defence: starts at once', 28), path('M360,330 L730,230 L730,330Z', '#8cc3e8'), lab(520, 382, 'learning defence: builds up later', 28), thin(70, 430, 740, 430, INK, 5), ''.join(thin(70 + k * 64, 420, 70 + k * 64, 440) + lab(70 + k * 64, 475, str(k), 26) for k in range(0, 11, 2)), lab(400, 530, 'days since the germs got in', 28))
put('expl.1', lab(400, 52, 'Each kind of germ has its own shapes', 32), *[germ(x, 270, 62, t, f, 8, 1.7) + lab(x, 440, n, 26) for x, t, f, n in ((140, 'tri', '#c9a3dd', 'one virus'), (400, 'rd', '#f3c6a0', 'another virus'), (660, 'sq', '#bcd9a8', 'a third one'))], lab(400, 515, 'Every coloured shape is an antigen.|Real antigens are much more complicated.', 26))
def half(x, ok):
    b = poly([(x - 110, 470), (x + 110, 470), (x + 110, 560), (x - 110, 560)], '#c9a3dd') + thin(x, 470, x, 430, INK, 8)
    return b + (poly([(x - 21, 430), (x + 21, 430), (x, 382)], RED) if ok else circ(x, 405, 26, GRN))
def bigY(x, y): return ab(x, y, 3, 180 - AN, 'tri')
put('expl.2', lab(400, 50, 'One antibody fits one shape', 32), half(200, 1), bigY(200, 268), half(600, 0), bigY(600, 212), thin(400, 90, 400, 560, '#cbbf9c', 3), lab(200, 535, 'germ', 26), lab(600, 535, 'another germ', 26), lab(75, 340, 'fits|and sticks', 26, TEAL), lab(725, 385, "doesn't|fit", 26, RED), lab(315, 120, 'antibody', 26))
def sec(x, t): return rect(x, 20, 246, 560, PAPER, 14) + lab(x + 123, 480, t, 25)
v = lambda x, y, r=30, s=.8: germ(x, y, r, 'tri', s=s)
put('expl.2.0', sec(14, 'covers the spikes,|so the virus|can\'t get in'), v(137, 240), *[stick(137, 240, 30, t, s=.8) for t in range(0, 360, 90)], sec(277, 'holds germs|together|in a clump'), *[g(''.join(g(spike('tri', 18, .7), 0, 0, 1, f(a)) for a in (35, 235, 130, 285, 340)) + circ(0, 0, 18, '#c9a3dd'), 400 + 36 * sx, 240 + 36 * sy) for sx, sy, f in ((-1, -1, lambda a: a), (1, -1, lambda a: -a), (-1, 1, lambda a: 180 - a), (1, 1, lambda a: 180 + a))], *[ab(x, y, .7, r) for x, y, r in ((400, 152, 180), (400, 328, 0), (312, 240, 90), (488, 240, -90))], sec(540, 'white blood cells|grip the tail|and eat the germ'), eater(662, 318, 1.35), v(665, 150, 24, .6), *[stick(665, 150, 24, t, s=.6) for t in (135, 225, 315, 45)])
put('expl.3', lab(400, 52, 'Each B cell wears one kind of antibody', 32), *[bcell(x, 285, 52, t, 9, .66) for x, t in ((140, 'tri'), (400, 'rd'), (660, 'sq'))], *[lab(x, 470, n, 26) for x, n in ((140, 'only triangle|tips'), (400, 'only round|tips'), (660, 'only square|tips'))], lab(400, 565, 'You have billions of them, with millions of shapes.', 26))
put('expl.4', thin(400, 20, 400, 580, '#cbbf9c', 3), lab(200, 50, 'outside a cell', 30), germ(200, 250, 42, 'tri', s=1), *[stick(200, 250, 42, t) for t in (45, 180, 270)], lab(200, 480, 'antibodies|catch the virus', 27), lab(600, 50, 'inside a cell', 30), circ(655, 270, 120, '#f3c6a0'), circ(690, 320, 32, '#dd9d78'), *[germ(x, y, 15, 'tri', s=.5, n=7) for x, y in ((650, 200), (710, 230), (630, 270))], tcell(458, 275, 46), poly([(536, 262), (536, 292), (508, 277)], RED), lab(600, 455, 'The cell shows a piece|of the virus. A killer T cell|feels it and makes|the cell die.', 26), lab(470, 170, 'killer|T cell', 24))
put('expl.5', lab(400, 48, 'The cell that fits is already there', 32), *[bcell(90 + (k % 5) * 155, 180 + (k // 5) * 190, 31, t, 7, .38) for k, t in enumerate(['rd', 'sq', 'rd', 'sq', 'rd', 'sq', 'rd', 'tri', 'sq', 'rd'])], germ(400, 505, 24, 'tri', s=.62), lab(590, 515, 'a germ no one', 25), lab(590, 545, 'has met before', 25), circ(400, 370, 78, 'none'), lab(190, 515, 'Only one of these|B cells fits.', 26))
put('expl.5.0', lab(400, 48, 'She splits, and so do her copies', 32), *[bcell(x, y, 21, 'tri', 7, .31) for x, y in ((80, 300), (250, 200), (250, 400), *[(430, 120 + k * 120) for k in range(4)], *[(610 + (k % 2) * 120, 120 + (k // 2) * 120) for k in range(8)])], *[arrow(a, 300, b, 300) for a, b in ((130, 180), (305, 365), (488, 545))], *[lab(x, 560, n, 30) for x, n in ((80, '1'), (250, '2'), (430, '4'), (670, '8'))])
N = [1, 4, 16, 64, 256, 1024]
put('expl.6', lab(400, 48, 'If a cell splits twice a day', 32), thin(70, 470, 750, 470, INK, 5), *[rect(95 + k * 110, 470 - max(2, n * .36), 70, max(2, n * .36), '#5f9fd0', 0) + lab(130 + k * 110, 455 - max(2, n * .36), f'{n:,}', 28) + lab(130 + k * 110, 508, str(k), 28) for k, n in enumerate(N)], lab(410, 555, 'days', 28), lab(270, 200, 'number of cells|that fit the germ', 28))
put('expl.7', lab(400, 46, 'The same germ, two times', 32), thin(90, 490, 770, 490, INK, 5), thin(90, 490, 90, 90, INK, 5), path('M110,486 L180,484 C220,480 235,390 280,385 C320,385 340,440 395,455', w=8, col=ORA), path('M430,458 L455,456 C490,450 500,170 560,140 C620,130 680,220 755,240', w=8, col=TEAL), lab(245, 350, 'first time', 28, ORA), lab(655, 120, 'second time', 28, TEAL), lab(250, 245, 'after about|a week', 25), lab(405, 300, 'within|2 to 4 days', 25), germ(110, 535, 13, 'tri', s=.5), germ(430, 535, 13, 'tri', s=.5), lab(222, 544, 'germ comes', 24), lab(585, 544, 'same germ comes', 24), lab(600, 585, 'days go on this way', 23), arrow(725, 578, 765, 578), g(lab(0, 0, 'antibodies in the blood', 26), 60, 290, 1, -90))
def scout(x, y, s=1): return g(''.join(g('<path class="o" d="M-7,-20 Q0,-64 4,-66 Q10,-60 7,-20Z" fill="#f2a5b8"/>', 0, 0, 1, k * 51) for k in range(7)) + circ(0, 0, 32, '#f2a5b8') + circ(4, 2, 13, '#b8577a'), x, y, s)
put('expl.9', rect(0, 420, 330, 180, '#f0b98e', 0), path('M90,420 L130,500 L170,420Z', RED), lab(80, 395, 'cut', 27), *[el(x, y, 17, 9, GRN, 20) for x, y in ((130, 450), (200, 490), (110, 530))], path('M260,470 C420,470 400,250 530,230', w=42, col='#f0dca0'), scout(255, 480, .9), scout(410, 340, .6), el(440, 318, 9, 5, GRN), el(640, 200, 150, 120, '#e3d3f2'), scout(585, 200, .7), el(618, 180, 10, 6, GRN), *[tcell(x, y, 26) for x, y in ((668, 190), (725, 240), (700, 130), (655, 265))], lab(640, 60, 'lymph node', 28), lab(660, 360, 'T cells touch|the piece of germ', 26), lab(470, 480, 'A scout cell carries a|piece of a germ', 26, a='start'))
def row(y, t, ys): return rect(20, y, 760, 255, ys, 14) + lab(400, y + 38, t, 28)
def vial(x, y, inner): return g(rect(-22, -58, 44, 18, '#8a93a8', 4) + rect(-32, -40, 64, 90, '#eef7fb', 10) + inner, x, y)
put('expl.11', row(25, 'Without a vaccine', '#fbe6d8'), germ(150, 170, 28, 'tri', s=.8), arrow(225, 170, 300, 170), lab(480, 165, 'first meeting: slow.|You can fall ill.', 28), bust(690, 155, .72, mood='sad'), row(315, 'With a vaccine', '#dcefe4'), vial(85, 455, spike('tri', -14, 1)), arrow(135, 455, 180, 455), lab(300, 440, 'first meeting:|safe practice', 27), lab(300, 530, 'memory cells stay', 25, TEAL), arrow(410, 455, 455, 455), germ(503, 455, 19, 'tri', s=.6), lab(606, 430, 'second|meeting:|fast', 26), bust(712, 445, .6))
def jar(x, inner, t): return g(rect(-40, -96, 80, 26, '#8a93a8', 6) + rect(-66, -70, 132, 170, '#eef7fb', 16) + inner, x, 230) + lab(x, 385, t, 25)
put('expl.12', lab(400, 52, 'All four show your body an antigen', 32), jar(105, g(germ(0, 0, 24, 'tri', s=.7, f='#e9dcf2'), 0, 18), 'a weak germ:|measles|vaccine'), jar(302, g(germ(0, 0, 24, 'tri', s=.7, f='#b9b2bf') + thin(-26, -26, 26, 26, RED, 6) + thin(26, -26, -26, 26, RED, 6), 0, 18), 'a dead germ:|injected polio|vaccine'), jar(499, g(spike('tri', -20, 2), 0, 20), 'one piece:|hepatitis B|vaccine'), jar(696, path('M-45,15 q11,-24 22,0 t22,0 t22,0 t22,0', w=6, col=PUR), 'a message for|making a piece:|mRNA vaccine'))
put('expl.13', lab(400, 46, 'Each dose starts from a higher place', 32), thin(90, 480, 770, 480, INK, 5), thin(90, 480, 90, 90, INK, 5), path('M130,478 C160,470 170,400 200,395 C240,395 260,430 300,440 C330,430 340,290 375,280 C430,285 470,340 560,370 C590,360 600,160 640,150 C690,155 720,180 765,195', w=8, col=TEAL), *[thin(x, 480, x, 505, RED, 5) + lab(x, 540, n, 25, RED) for x, n in ((130, 'dose 1'), (300, 'dose 2'), (560, 'booster'))], g(lab(0, 0, 'antibodies in the blood', 26), 60, 290, 1, -90), lab(420, 582, 'time: weeks, then years (not to scale)', 24))
def flu(x, k):
    s = ''.join(g(thin(0, -52, 0, -64, INK, 4) + [poly([(-12, -62), (12, -62), (0, -90)], RED), poly([(-15, -62), (15, -62), (3, -84)], ORA), poly([(-18, -62), (18, -62), (14, -84), (-14, -84)], '#b8577a')][k], 0, 0, 1, a) for a in range(0, 360, 45)); return g(s + circ(0, 0, 52, '#c9a3dd'), x, 200)
put('expl.14', lab(400, 46, 'A flu virus changes a little each time', 32), *[flu(x, k) + lab(x, 340, t, 26) for k, (x, t) in enumerate(((140, 'two years ago'), (400, 'last year'), (660, 'this year')))], *[ab(x, 430, .95) for x in (140, 400, 660)], *[lab(x, 515, t, 26, c) for x, t, c in ((140, 'the old antibody|fits well', TEAL), (400, 'fits|a little', ORA), (660, 'hardly fits', RED))])
def crowd(x, prot, sick, baby):
    b = ''
    for k in range(12):
        q, r = k % 3, k // 3; cx, cy = x + 65 + q * 112, 140 + r * 105
        if k == baby: b += circ(cx, cy, 15, SK) + el(cx, cy + 34, 17, 22, '#f3b6c6')
        else: b += circ(cx, cy, 20, SK) + rect(cx - 21, cy + 22, 42, 40, RED if k in sick else '#9fb6c8', 8)
        if k in prot: b += shield(cx, cy + 42, .85)
    return b
put('expl.15', thin(400, 20, 400, 580, '#cbbf9c', 3), lab(200, 50, 'few are protected', 29), lab(600, 50, 'nearly all are protected', 29), crowd(20, (2, 3), (0, 1, 4, 7, 10, 6, 9), 11), crowd(420, (1, 2, 3, 4, 5, 6, 7, 8, 9, 10), (0,), 11), lab(200, 575, 'the germ reaches the baby', 26, RED), lab(600, 575, 'the germ stops', 26, TEAL), arrow(112, 165, 168, 165), arrow(197, 206, 197, 224), arrow(197, 311, 197, 329), arrow(197, 416, 197, 434), arrow(225, 478, 280, 478), arrow(512, 165, 562, 165))
put('expl.16', g(''.join(el(0, -34, 15, 28, '#f6c744', k * 60) .replace(f'rotate({k*60} 0 -34)', f'rotate({k*60})') for k in range(6)) + circ(0, 0, 17, ORA), 95, 130), thin(95, 175, 95, 290, GRN, 8), lab(110, 340, 'a flower', 26), *[germ(x, y, 15, 'rd', '#f6d65c', 8, .45) for x, y in ((190, 90), (235, 160), (290, 95))], lab(330, 200, 'pollen', 26), circ(450, 420, 80, '#f2c9d8'), circ(450, 430, 30, '#b8577a'), *[ab(450 + 104 * math.sin(math.radians(t)), 420 - 104 * math.cos(math.radians(t)), .75, t, 'rd') for t in (-60, -5, 50)], germ(422, 255, 18, 'rd', '#f6d65c', 7, .5), *[dot(x, y, 6, '#3f86c9') for x, y in ((560, 440), (585, 470), (565, 500), (600, 420), (610, 500), (545, 470))], lab(230, 445, 'a cell in the nose,|with antibodies|that fit pollen', 26), lab(560, 560, 'the cell lets out tiny drops', 26), bust(680, 200, 1, mood='sneeze', shirt='#d9778a'), *[dot(680 + dx, 270 + dy, 5, '#6fb7e0') for dx, dy in ((-40, 0), (-55, 14), (-30, 20), (-62, -8))], lab(665, 390, 'achoo!', 28))
out['term.13'] = out['expl.16']
put('expl.17', thin(400, 20, 400, 580, '#cbbf9c', 3), lab(200, 55, 'attacks by mistake', 29), circ(255, 270, 95, '#f3c6a0'), circ(270, 285, 32, '#dd9d78'), tcell(108, 260, 44), lab(200, 440, 'A T cell attacks|a healthy cell|of the body.', 27), lab(600, 55, 'a weak defence', 29), rect(450, 140, 300, 230, '#fbe0d0', 20), eater(540, 240, .7), *[el(x, y, 20, 11, GRN, r) for x, y, r in ((650, 180, 20), (690, 250, -30), (620, 320, 10), (500, 330, 40), (700, 330, 0))], lab(600, 440, 'Too few white blood|cells for all the germs.', 27))
put('expl.19', lab(400, 52, 'Three questions nobody can answer yet', 32), bcell(400, 320, 60, 'tri', 9, .75, '#d6ecc9'), lab(400, 470, 'a memory cell', 26), *[rect(x, y, w, 92, PAPER, 14) + lab(x + w / 2, y + 40, t, 25) for x, y, w, t in ((20, 110, 250, 'How long will|she live?'), (490, 90, 295, 'Why are some people|much more ill?'), (210, 495, 380, 'How do the brain and|the defence talk?'))])
# ---- flashcards
put('term.3', germ(330, 320, 130, 'tri', n=9, s=3, off=40), lab(640, 160, 'this shape is|an antigen', 30), lead(560, 190, 485, 190))
put('term.4', germ(400, 430, 95, 'tri', n=8, s=2.2), ab(400, 430 - 95 - 64 * 2.2 + 2, 2.2, 180 - AN, 'tri', TEAL), lab(660, 290, 'the tip fits|over the spike', 29), lead(560, 290, 436, 282), lab(210, 130, 'antibody', 30), lab(150, 440, 'virus', 30))
put('term.7', bust(330, 250, 2, extra=''.join(el(a, b, 7, 5, '#7cc46a', r) for a, b, r in ((-36, 46, 30), (-22, 54, 20), (36, 46, -30), (22, 54, -20), (-12, 66, 80), (12, 66, 80)))), lab(630, 330, 'lymph nodes', 30), lead(540, 335, 408, 345), lab(630, 372, '(under the skin)', 25))
out['spot.2'] = out['term.7']
put('term.11', lab(400, 52, 'Memory cells after each dose', 32), thin(120, 480, 700, 480, INK, 5), *[rect(x, 480 - h, 110, h, TEAL, 0) + lab(x + 55, 525, n, 28) for x, h, n in ((170, 70, 'dose 1'), (350, 190, 'dose 2'), (530, 340, 'booster'))])
put('term.14', arm(330, 190, 1.05, extra=line([(56, 92), (84, 84)], 5, 'stroke="#c0392b"')), lab(650, 220, 'one small scratch', 28), lead(560, 232, 428, 276), thin(140, 420, 290, 340, '#7b8494', 9), dot(296, 337, 9, '#8a5a34'), lab(170, 480, 'a tiny bit of a|smallpox scab', 28))
# ---- steps
def strip(x, y, n, s=46, txt=''): return ''.join(rect(x + k * (s + 6), y, s, s, '#fff', 6) + (lab(x + k * (s + 6) + s / 2, y + s * .72, txt[k], s * .6) if k < len(txt) else '') for k in range(n))
def keys(n): return page(40, 90, 300, 210) + lab(190, 135, 'the germ', 28) + germ(85, 215, 18, 'tri', s=.5) + strip(122, 195, n, 44) + lab(190, 360, f'{n} flips', 34, TEAL) + circ(190, 450, 46, YEL) + lab(190, 463, 'H', 40) + page(390, 90, 370, 440) + lab(575, 135, 'your cells', 28) + ''.join(lab(430, 210 + k * 75, str(k + 1), 30) + strip(470, 178 + k * 75, n, 46) for k in range(4)) + lab(575, 505, 'and so on', 26)
put('setup.e1.1', page(60, 50, 320, 500), *[lab(110, 105 + k * 58, str(k + 1), 28) for k in range(3)], *[strip(150, 75 + k * 58, 3, 44, t) for k, t in enumerate(('HHH', 'HHT', 'HTH'))], *[strip(150, 75 + k * 58, 3, 44) for k in (3, 4)], lab(220, 410, 'and so on,', 28), lab(220, 450, 'until you have all', 28), page(430, 130, 310, 210), lab(585, 180, 'the germ', 30), germ(485, 260, 20, 'tri', s=.55), strip(525, 238, 3, 50), circ(585, 440, 48, YEL), lab(585, 455, 'H', 42), lab(585, 535, 'flip three times', 28))
put('setup.e1.3', keys(2)); put('setup.e1.4', keys(4))
def table(head, rows, cw, x=40, y=110, rh=95): 
    b = ''; X = x
    for c, (h, w) in enumerate(zip(head, cw)):
        b += rect(X, y, w, rh, '#f6e3b0', 0) + lab(X + w / 2, y + (rh / 2 + 9 if '|' not in h else rh / 2 - 7), h, 25)
        for r, rr in enumerate(rows): b += rect(X, y + (r + 1) * rh, w, rh, '#fff', 0) + (lab(X + w / 2, y + (r + 1.5) * rh + 9, rr, 27) if c == 0 else '')
        X += w
    return b
put('setup.e1.5', table(('code', 'cells in each round', 'average'), ('2 flips', '3 flips', '4 flips'), (150, 410, 160)), lab(400, 545, 'average = all the numbers added ÷ rounds', 28))
S8, S16 = (2, 6, 9, 11, 15, 19, 21, 24), (1, 2, 4, 5, 7, 9, 10, 11, 14, 16, 18, 19, 20, 21, 23, 24)
def three(y=150, **k): return ''.join(town(x, y, 46, red=(13,), sh=s) + lab(x + 115, y - 30, n, 30) + lab(x + 115, y + 275, t, 26) for x, n, s, t in ((20, 'A', (), 'no shields'), (285, 'B', S8, '8 shields'), (550, 'C', S16, '16 shields')))
put('setup.e2.0', three(), germ(130, 520, 20, 'tri', s=.55), lab(470, 528, 'The germ starts in the red square.', 28))
out['flow.e2'] = three() + lab(400, 528, 'Which town will have the fewest sick people?', 29)
put('setup.e2.4', town(280, 60, 94, red=(13,), sh=S16), lab(140, 130, 'draw 16 slips', 29), path('M50,300 L230,300 Q215,390 140,390 Q65,390 50,300Z', '#bcd3e6'), *[g(rect(-22, -16, 44, 32, '#fff', 3) + lab(0, 9, t, 24), x, y, 1, r) for x, y, r, t in ((95, 285, -12, '4'), (150, 272, 8, '18'), (195, 288, 15, '7'))])
put('setup.e2.5', table(('town', 'shields', 'sick', 'well without|a shield'), ('A', 'B', 'C'), (120, 170, 170, 260)))
DOSE = (('BCG', ('birth',)), ('Hepatitis B', ('birth',)), ('Polio drops', ('birth', '6 wk', '10 wk', '14 wk', '16 mo')), ('Rotavirus', ('6 wk', '10 wk', '14 wk')), ('Measles, rubella', ('9 mo', '16 mo')))
put('setup.a1.1', lab(400, 50, 'An example vaccination card', 32), page(20, 80, 760, 430), *[lab(36, 145 + r * 82, n, 25, a='start') + ''.join(rect(262 + k * 101, 110 + r * 82, 92, 54, '#dcefe4', 8) + lab(308 + k * 101, 146 + r * 82, t, 24) for k, t in enumerate(ts)) for r, (n, ts) in enumerate(DOSE)], lab(400, 560, 'wk = weeks old, mo = months old', 27))
put('setup.a2.2', page(50, 60, 300, 480), *[lab(200, 130 + k * 72, w, 34) for k, w in enumerate(('HECARTE', 'YKOMEN', 'KLIM', 'GOMAN', 'DREGAN', 'LABL'))], *[lab(410, 175 + k * 140, t, 28, a='start') + rect(590, 130 + k * 140, 160, 70, '#fff') for k, t in enumerate(('first try', 'second try', 'new words'))])
put('flow.a2', page(40, 130, 300, 340), *[lab(190, 195 + k * 46, w, 28) for k, w in enumerate(('CANCIEV', 'ROMEMY', 'MREG', 'HPLYM', 'HEDLIS', 'LCEL'))], page(460, 130, 300, 340), *[lab(610, 195 + k * 46, w, 28) for k, w in enumerate(('CANCIEV', 'ROMEMY', 'MREG', 'HPLYM', 'HEDLIS', 'LCEL'))], arrow(360, 300, 440, 300), lab(190, 100, 'first try', 30), lab(610, 100, 'second try', 30), lab(400, 540, 'How long does each one take?', 30))
put('setup.a3.0', bust(330, 230, 1.9, extra=f'<path class="o" d="M96,150 L64,84 L30,58 Q20,46 32,44 L48,50 L40,40 Q40,30 52,36 L84,66 L130,140Z" fill="{SK}"/>' + dot(-56, 6, 6, RED) + dot(-62, 128, 6, RED)), lab(640, 300, 'two fingers,|under the jaw', 28), lead(540, 315, 425, 325), lab(100, 215, 'behind|the ear', 27), lead(155, 230, 214, 240), lab(95, 460, 'in the|armpit', 27), lead(145, 470, 202, 473))
put('setup.a5.2', f'<path class="o" d="M150,300 L230,300 L300,400 L370,300 L450,300 L450,540 L150,540Z" fill="#e8b64a"/>', lab(300, 490, 'changed germ', 28), dashed([(228, 288), (300, 392), (372, 288)], RED, 5), g('<path class="o" d="M-40,0 L-40,-70 L40,-70 L40,0 L70,0 L0,105 L-70,0Z" fill="#7fc4b8" opacity=".85"/>', 300, 190), lab(560, 190, 'a new tip: lay it|on the notch and|draw round it', 28), lead(435, 200, 375, 200), thin(590, 400, 720, 470, '#8a93a8', 12), thin(590, 470, 720, 400, '#8a93a8', 12), circ(570, 390, 22, 'none'), circ(570, 480, 22, 'none'))
put('setup.c1.2', rect(70, 240, 300, 200, '#c98d55', 6), rect(95, 262, 250, 156, '#8a5f38', 4), lab(220, 490, 'your box', 28), bottle(470, 330), lab(470, 445, 'cold|bottle', 26), bottle(590, 330, '#dff3fb'), lab(590, 445, 'frozen|bottle', 26), rect(660, 290, 110, 50, '#d9778a', 10), lab(715, 385, 'cloth', 26), circ(200, 120, 62, '#fff'), thin(200, 120, 200, 78, INK, 6), thin(200, 120, 234, 120, INK, 6), lab(390, 130, 'test for 3 hours', 30), circ(695, 190, 38, '#eee9da'), path('M670,175 L700,195 L690,215 M700,165 L715,190', w=3), lab(690, 130, 'newspaper', 26))
put('flow.c1', lab(400, 50, 'What you need', 32), *[bottle(x, 190, s=.95) for x in (80, 155, 230, 305)], lab(192, 305, '4 cold bottles', 27), bottle(470, 190, '#dff3fb', .95), lab(470, 305, 'frozen bottle', 27), rect(600, 160, 150, 95, '#c98d55', 6), lab(675, 305, 'box with a lid', 27), rect(585, 140, 180, 26, '#a8703d', 4), rect(70, 390, 190, 80, '#d9778a', 14), thin(70, 430, 260, 430, '#fff', 4), lab(165, 520, 'towel', 27), g(rect(-85, -50, 170, 100, '#eee9da', 2) + ''.join(thin(-70, k, 70, k, '#8a8a8a', 4) for k in (-28, -8, 12, 32)), 400, 430), lab(400, 520, 'newspaper', 27), rect(610, 380, 22, 90, '#fff', 11), circ(621, 475, 17, RED), thin(621, 470, 621, 420, RED, 7), lab(650, 520, 'thermometer|if you have one', 26))
put('setup.g1.3', page(200, 60, 400, 460), lab(300, 130, 'Player 1', 30), lab(500, 130, 'Player 2', 30), thin(400, 90, 400, 490), thin(220, 155, 580, 155), *[thin(x0 + k * 22, 190 + r * 75, x0 + k * 22, 240 + r * 75, TEAL, 5) for x0, rs in ((255, (0, 1)), (455, (0, 1))) for r in rs for k in range(4)], *[thin(x0 - 10, 235 + r * 75, x0 + 76, 195 + r * 75, TEAL, 5) for x0 in (255, 455) for r in (0, 1)], lab(400, 565, 'one line for each point', 28))
put('setup.g2.2', town(60, 60, 78, 6, sh=(3, 11, 14, 16, 19, 23, 27, 30, 32)), arrow(540, 420, 420, 480), g(shield(0, 0, 1.6) + f'<path class="o" d="M14,-6 Q40,-30 66,-18 L120,20 L90,70 L40,40 Q14,24 14,-6Z" fill="{SK}"/>', 580, 395), lab(660, 180, 'You may move|up to 3 shields.', 27))
put('setup.g2.3', table(('round', 'sick people', '8 or fewer?'), ('1', '2', '3'), (160, 260, 300)))
put('flow.p1', page(20, 90, 760, 400), thin(60, 290, 740, 290, INK, 6), *[circ(x, 290, 9, RED) + lab(x, 335 if k % 2 else 262, yr, 28) + lab(x, 375 if k % 2 else 165, t, 24) for k, (x, yr, t) in enumerate(((130, '1796', 'cowpox|tested'), (330, '1802', 'first child|in India'), (520, '1975', 'last case|in India'), (680, '1980', 'gone from|the world')))])
# ---- story: England, 1796
ENG, FAIR = '#8a5a34', '#f0c9a8'
def cow(x, y, s=1, notch=False):
    b = el(-64, -46, 30, 15, '#8b5230', -20) + el(64, -46, 30, 15, '#8b5230', 20) + (poly([(70, -66), (82, -50), (92, -66)], '#dfeed2') if notch else '')
    b += path('M-38,-70 Q-60,-96 -48,-116 M38,-70 Q60,-96 48,-116', w=12, col='#d8cfb8') + '<path class="o" d="M-48,-62 Q0,-90 48,-62 L40,20 Q0,62 -40,20Z" fill="#8b5230"/>' + el(0, 26, 38, 26, '#e0a98c') + dot(-14, 26, 5) + dot(14, 26, 5) + dot(-26, -26, 7) + dot(26, -26, 7)
    st = [(math.sin(math.radians(k * 36)) * (15 if k % 2 == 0 else 6), -48 - math.cos(math.radians(k * 36)) * (15 if k % 2 == 0 else 6)) for k in range(10)]
    return g(b + f'<polygon points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in st)}" fill="#fff"/>', x, y, s)
field = rect(0, 0, 800, 330, '#cfe6f2', 0) + rect(0, 320, 800, 290, '#a9cf8a', 0)
def side(x, y): return rect(x, y, 260, 130, '#8b5230', 50) + ''.join(rect(x + d, y + 110, 26, 120, '#8b5230', 6) for d in (20, 60, 180, 218)) + el(x + 150, y + 135, 34, 20, '#eab3a6') + path(f'M{x+256},{y+30} Q{x+300},{y+80} {x+280},{y+150}', w=8)
put('story.0', rect(0, 0, 800, 600, '#d8c19a', 0), *[thin(x, 0, x, 420, '#b8996b', 4) for x in range(60, 800, 110)], rect(0, 420, 800, 190, '#c9a86f', 0), side(430, 260), cow(410, 270, 1), bust(180, 250, 1.25, FAIR, ENG, '#6f86a8', cap=True, extra='<path class="o" d="M-34,82 L34,82 L46,150 L-46,150Z" fill="#fffdf5"/>'), g('<path class="o" d="M-46,-40 L46,-40 L36,50 L-36,50Z" fill="#b9c0c6"/>' + el(0, -40, 46, 11, '#fffdf5'), 320, 520), lab(180, 480, 'Hannah', 30), lab(560, 540, 'Blossom', 30))
put('story.2', rect(0, 0, 800, 600, '#e7d6b4', 0), g(f'<path class="o" d="M-20,-50 L150,-46 L250,-90 Q275,-84 262,-62 L200,-28 L310,-34 Q330,-22 312,-8 L206,2 L312,16 Q326,32 304,40 L200,32 L280,62 Q288,80 264,80 L150,58 L-20,56Z" fill="{FAIR}"/>' + rect(-110, -66, 110, 136, '#a8554e', 8) + ''.join(circ(a, c, 9, '#f6e3e0') + dot(a, c, 3, RED) for a, c in ((110, -12), (150, 18), (172, -18), (126, 30))), 110, 330), lab(230, 480, "Sarah's hand", 30), bust(640, 220, 1.15, FAIR, '#d9d5cf', '#33405c', 'shut', extra='<path class="o" d="M-16,70 L0,110 L16,70Z" fill="#fff"/>'), rect(520, 340, 46, 60, '#eaf6fb', 8), lab(640, 470, 'Dr Jenner', 30), lab(540, 440, 'glass', 26))
gate = ''.join(rect(40, y, 720, 24, '#a97a4a', 4) for y in (410, 470, 530)) + ''.join(rect(x, 380, 30, 200, '#8a5f38', 4) for x in (40, 385, 730))
put('story.3', field, cow(220, 290, 1.5), cow(570, 290, 1.5, True), gate, lab(220, 90, 'Blossom', 32), lab(570, 90, 'Primrose', 32), lab(700, 155, 'notch', 27), lead(700, 165, 694, 192))
put('story.4', rect(0, 0, 800, 600, '#e7d6b4', 0), bust(230, 230, 1.5, FAIR, ENG, '#b7a06a', 'shut'), lab(230, 510, 'James, eight years old', 29), circ(590, 290, 170, '#fffdf5'), f'<path class="o" d="M430,235 L750,225 L752,355 L432,350Z" fill="{FAIR}"/>', line([(545, 290), (590, 284)], 6, 'stroke="#c0392b"'), line([(545, 312), (590, 306)], 6, 'stroke="#c0392b"'), lab(590, 510, 'two small cuts on his arm', 29))
# the steps' picture of the lymph nodes: arms, and the lower dots in the armpits
b = rect(110, 24, 480, 552, PAPER, 6) + ''.join(el(x, 158, 13, 24, PAPER) for x in (268, 432)) + path('M322,225 L322,268 C262,278 224,290 212,335 L178,540 L232,540 L250,400 L262,540 L438,540 L450,400 L468,540 L522,540 L488,335 C476,290 438,278 378,268 L378,225Z', PAPER) + el(350, 150, 78, 98, PAPER)
b += ''.join(circ(x, y, 11, GRN) for x, y in ((256, 186), (444, 186), (300, 232), (400, 232), (318, 262), (382, 262), (250, 396), (450, 396)))
b += g(rect(-11, -150, 22, 130, YEL, 2) + poly([(-11, -150), (11, -150), (0, -186)], '#f5dcb0') + rect(-11, -20, 22, 24, '#ef9aa8', 3), 690, 520, 1, 6) + circ(636, 150, 11, GRN) + lab(660, 158, 'places', 26, a='start') + lab(624, 190, 'to feel', 26, a='start')
put('flow.a3', b)
b = lab(400, 60, 'A B cell, wearing antibodies', 32)
for k in range(16):
    b += f'<g transform="translate(400 300) rotate({k * 22.5})">' + ''.join(thin(*q, PUR, 8) for q in ((0, -140, 0, -172), (0, -172, -16, -196), (0, -172, 16, -196))) + '</g>'
put('term.5', b + circ(400, 300, 142, BLU) + circ(385, 290, 54, '#4aa0dc') + lab(400, 560, 'Y-shaped antibodies all over her outside', 28))

if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, b in out.items(): open(f'{o}/{k}.svg', 'w').write(wrap(b))
    print(len(out))

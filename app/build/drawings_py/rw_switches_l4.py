"""The pictures of sci.electricity.switches.L4: opening, cards, every step, story and flashcards.
python3 app/build/drawings_py/rw_switches_l4.py <out dir>   writes <slot key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. A bulb with a question mark is one whose light the child still has to guess."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, poly, INK
from l45_h4 import rect, path, thin
from l5_two_strands import TEAL
from l4_battery_loops import g, lab, arrow, tri, point, eline, electron, wire, cross, bat, bulb, heat, BLUE, RED, GREY, GREEN
from rw_simple_circuits_l4 import hold, box2, sheet, clipsw, who, pen, BG, PAPER, WOOD, YEL, ORANGE, SKIN, BLACKW, REDW, sock
CARD, FOILC, PIN, CLIP = '#d9b382', '#dfe4ee', '#e8c34a', '#7b8294'
O = {}
def d(k, *b): O[k] = ''.join(b)
def dash(x1, y1, x2, y2, c=INK, w=4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-dasharray="10 9"/>'
def strip(p): return eline(p, '#6d7486', 20) + eline(p, FOILC, 14)
def qh(x, y): return hold(x, y, 'dark') + circ(x, y, 37, '#fff') + lab(x, y + 15, '?', 44, RED)
def lamp(x, y, look): return qh(x, y) if look == '?' else hold(x, y, look)
def clipline(x1, y1, x2, y2, s=1):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1)); L = math.hypot(x2 - x1, y2 - y1) / s
    return g(path(f'M0,-10 L{L},-10 Q{L + 12},0 {L},10 L16,10 Q5,3 16,-3 L{L - 10},-3', w=5, col=CLIP), x1, y1, s, a)

# ---------- loops: switches above, batteries and bulb below ----------
def low(x, y, W, look):  # the lower side: batteries left, bulb right
    b, l, r = box2(x - W * .2, y); h = x + W * .27; L, R = x - W / 2, x + W / 2
    return wire([(r, y), (h - 46, y)], REDW) + b + lamp(h, y - 80, look), l, h + 46
def row_(x, y, st, look, W=560, H=230, s=1):
    body, l, r = low(x, y + H, W, look); n = len(st); xs = [x + (i - (n - 1) / 2) * W / (n + .2) for i in range(n)]; p = y + 10 * s; q = 45 * s
    o = wire([(l, y + H), (x - W / 2, y + H), (x - W / 2, p), (xs[0] - q, p)], BLACKW) + ''.join(wire([(a + q, p), (c - q, p)]) for a, c in zip(xs, xs[1:])) + wire([(xs[-1] + q, p), (x + W / 2, p), (x + W / 2, y + H), (r, y + H)], REDW)
    return o + body + ''.join(clipsw(a, y, k, s) for a, k in zip(xs, st))
def side_(x, y, st, look, W=560, H=330, gap=130, live=False):
    body, l, r = low(x, y + H, W, look); a, c = x - 130, x + 130; p = y + 10
    o = wire([(l, y + H), (x - W / 2, y + H), (x - W / 2, p + gap / 2), (a, p + gap / 2)], BLACKW) + wire([(c, p + gap / 2), (x + W / 2, p + gap / 2), (x + W / 2, y + H), (r, y + H)], REDW)
    for i in (0, 1): o += wire([(a, p + gap / 2), (a, p + i * gap), (x - 45, p + i * gap)]) + wire([(x + 45, p + i * gap), (c, p + i * gap), (c, p + gap / 2)])
    return o + body + clipsw(x, y, st[0]) + clipsw(x, y + gap, st[1]) + (''.join(tri(*q, 0, '#2f8fe0', 19) for q in ((x - 205, p + gap / 2), (a + 42, p + gap), (c - 34, p + gap), (x + 205, p + gap / 2))) if live else '')

# ---------- two-way switches ----------
def tw(x, y, pos, m=1, s=1, names=True, swing=False):  # m = 1: C on the left; m = -1: C on the right
    P = {'C': (-50 * m, 0), 'A': (40 * m, -55), 'B': (40 * m, 55)}; b = rect(-85, -95, 170, 190, CARD, 8)
    o = 'B' if pos == 'A' else 'A'
    if swing: b += dash(*P['C'], *P[o], CLIP, 6)
    b += ''.join(circ(*q, 12, PIN) for q in P.values()) + clipline(*P['C'], *P[pos]) + circ(*P['C'], 7, PIN)
    if names: b += lab(P['C'][0], 42, 'C', 30) + lab(P['A'][0] - 32 * m, -62, 'A', 30) + lab(P['B'][0] - 32 * m, 82, 'B', 30)
    return g(b, x, y, s)
def pair(x, y, a, c, look, live=False, W=560, names=True, loop=True):
    L, R = x - W / 2 + 110, x + W / 2 - 110; o = strip([(L + 40, y - 55), (R - 40, y - 55)]) + strip([(L + 40, y + 55), (R - 40, y + 55)])
    if loop:
        body, l, r = low(x, y + 275, W, look)
        o = wire([(l, y + 275), (x - W / 2 - 25, y + 275), (x - W / 2 - 25, y), (L - 50, y)], BLACKW) + wire([(R + 50, y), (x + W / 2 + 25, y), (x + W / 2 + 25, y + 275), (r, y + 275)], REDW) + body + o
    o = tw(L, y, a, 1, names=names) + tw(R, y, c, -1, names=names) + o
    # pins and clips lie over the strips
    for X, p, m in ((L, a, 1), (R, c, -1)):
        o += circ(X + 40 * m, y - 55, 12, PIN) + circ(X + 40 * m, y + 55, 12, PIN) + clipline(X - 50 * m, y, X + 40 * m, y + (-55 if p == 'A' else 55)) + circ(X - 50 * m, y, 7, PIN)
    if live: o += arrow(x - 70, y + (-95 if a == 'A' else 95), x + 70, y + (-95 if a == 'A' else 95), RED, 8, 20)
    return o

# ---------- stairs, people ----------
def wallsw(x, y, s=1): return g(rect(-22, -30, 44, 60, '#fff', 6) + rect(-11, -18, 22, 36, '#c9ced8', 4), x, y, s)
def stairs(x, y, n=7, w=52, h=36, col='#c98f5a'): return ''.join(rect(x + i * w, y - (i + 1) * h, (n - i) * w, h, col, 2) for i in range(n))
def hang(x, y, look):
    c = {'bright': '#ffe14a', '?': '#fff', 'dark': '#d3d8e2'}[look]
    return thin(x, 0, x, y - 30, INK, 5) + (circ(x, y, 62, '#fff3a8') if look == 'bright' else '') + rect(x - 14, y - 38, 28, 20, '#4b5162', 3) + circ(x, y, 28, c) + (lab(x, y + 13, '?', 38, RED) if look == '?' else '')
def person(x, y, shirt, hair='short', s=1, grey=False, up=False):
    h = '#b9bec9' if grey else INK; b = ''
    if hair == 'long': b += path('M-36,-40 Q-44,40 -30,52 L30,52 Q44,40 36,-40 Z', h)
    if hair == 'plaits': b += eline([(-32, -30), (-42, 10), (-38, 40)], h, 13) + eline([(32, -30), (42, 10), (38, 40)], h, 13)
    b += who(0, 0, shirt, up_=up)
    if grey: b += path('M-32,-34 Q-30,-72 0,-70 Q30,-72 32,-34 Q0,-56 -32,-34 Z', h) + eline([(-10, -22), (0, -25), (10, -22)], h, 6)
    return g(b, x, y, s)

# ---------- opening ----------
def scene(look='bright', marks=True): return rect(0, 0, 800, 600, '#3d4670', 0) + rect(0, 520, 800, 80, '#8a5f3d', 0) + stairs(230, 520, 8, 58, 42) + rect(694, 184, 106, 336, '#c98f5a', 2) + hang(420, 120, look) + wallsw(150, 320) + wallsw(745, 80) + person(85, 360, '#e8731c', 'plaits', .9) + (lab(150, 265, 'bottom', 28, '#fff') + lab(660, 70, 'top', 28, '#fff') if marks else '')
d('hook', scene('?'))
d('summary', pair(400, 190, 'A', 'B', '?'))
d('intro.0', bat(200, 180, 1, 190, 78), bat(200, 290, 1, 190, 78), eline([(150, 430), (190, 470), (270, 370)], GREEN, 18), lab(200, 545, 'AA batteries: yes', 32, GREEN), g(sock(0, 0), 520, 230, 1.7), wallsw(680, 230, 2.2), cross(600, 230, 135), lab(600, 480, 'never open or poke a|wall socket or switch', 32, RED))

# ---------- cards ----------
b0, l0, r0 = box2(300, 430)
d('expl.0.0', wire([(l0, 430), (130, 430), (130, 190), (350, 190)], BLACKW), wire([(450, 190), (670, 190), (670, 430), (576, 430)], REDW), wire([(r0, 430), (484, 430)], REDW), b0, hold(530, 350, 'dark'), lab(400, 130, 'a gap', 38, RED), arrow(400, 145, 400, 182, RED, 6, 15), lab(400, 540, 'The bulb is dark.', 32))
d('expl.0.1', g(row_(0, 0, [True], 'bright', 450, 270), 200, 150, .8), g(row_(0, 0, [False], 'dark', 450, 270), 600, 150, .8), lab(200, 70, 'closed', 40, GREEN), lab(600, 70, 'open', 40, RED), lab(200, 500, 'the clip touches|both pins', 30), lab(600, 500, 'there is a gap', 30))
d('expl.1.0', rect(60, 110, 290, 90, GREY, 6), rect(450, 110, 290, 90, GREY, 6), lab(205, 165, 'metal', 32), lab(595, 165, 'metal', 32), lab(400, 80, 'air', 34, BLUE), arrow(375, 235, 352, 235, INK, 5, 12), arrow(425, 235, 448, 235, INK, 5, 12), lab(400, 280, '1 millimetre', 32),
  lab(60, 360, 'what two batteries give', 30, INK, 'start'), rect(60, 375, 4, 34, GREEN, 0), lab(85, 403, '3 volts', 32, GREEN, 'start'), lab(60, 465, 'what a spark needs', 30, INK, 'start'), rect(60, 480, 520, 34, RED, 3), lab(600, 508, '3,000 volts', 32, RED, 'start'), lab(400, 575, 'The air isn\'t drawn to scale.', 24))
big_sw = rect(190, 170, 420, 230, CARD, 10) + wire([(40, 290), (280, 290)], BLACKW) + wire([(520, 290), (760, 290)], REDW) + circ(280, 290, 24, PIN) + circ(520, 290, 24, PIN) + clipline(280, 290, 520, 290, 1.8) + circ(280, 290, 13, PIN)
d('expl.2.0', big_sw, lab(220, 90, 'contact', 32, TEAL), point(235, 100, 274, 262), lab(580, 90, 'contact', 32, TEAL), point(565, 100, 526, 262), lab(400, 130, 'mover', 32, TEAL), point(400, 140, 400, 268), lab(400, 480, 'insulator', 32, TEAL), point(400, 450, 400, 372), lab(90, 350, 'wire', 30), lab(710, 350, 'wire', 30))
hills = [0, 60, 130, 200, 270, 335, 400, 470, 540, 605, 680]; up_ = [60, 20, 90, 30, 50, 10, 90, 20, 45, 90, 40]
xs = [60 + h for h in hills]
d('expl.3.0', poly([(60, 110)] + [(x, 210 + u) for x, u in zip(xs, up_)] + [(740, 110)], GREY), poly([(60, 490)] + [(x, 390 - u) for x, u in zip(xs, up_)] + [(740, 490)], '#a8afbd'), lab(400, 165, 'paper clip', 32), lab(400, 455, 'pin', 32), *(arrow(x, 245, x, 355, RED, 9, 20) for x in (190, 460, 665)), lab(400, 65, 'seen very large', 32), lab(400, 555, 'red arrows: the current, squeezed|through three places', 28, RED))
def pinp(x, y, c): return g(f'<ellipse cx="0" cy="0" rx="85" ry="34" fill="{c}" stroke="{INK}" stroke-width="5"/>' + poly([(-9, 32), (9, 32), (0, 150)], '#a8afbd'), x, y)
d('expl.3.1', pinp(200, 200, '#8c7455'), pinp(600, 200, '#f4dd84'), thin(560, 190, 590, 182, '#fff', 8), lab(200, 420, 'dull, with tarnish', 32), lab(600, 420, 'shiny metal', 32), g(rect(-60, -28, 120, 56, '#f2a7b5', 10) + rect(-60, -28, 45, 56, '#7fb0e0', 8), 400, 270, 1, -20), lab(400, 350, 'eraser', 28))
def button(x, nc, press=False):  # a push button cut open; nc: joined while it rests
    dy = 46 if press else 0; on = nc != press; y = 300 + dy
    b = rect(x - 130, 190, 260, 250, '#e9eef6', 12) + rect(x - 48, 100 + dy, 96, 36, BLUE, 8) + rect(x - 9, 136 + dy, 18, y - 136 - dy, '#b9c3d3', 2)
    fy = 346 if not nc else 300; cy = fy + 12 if not nc else fy - 12
    b += rect(x - 120, cy - 8, 70, 16, PIN, 3) + rect(x + 50, cy - 8, 70, 16, PIN, 3)
    b += rect(x - 85, y - 8 if nc else y - 8, 170, 15, '#c8763a', 3) 
    b += eline([(x + (-16 if i % 2 else 16), y + 10 + i * (425 - y - 10) / 7) for i in range(8)], CLIP, 5)
    return b
d('expl.4.0', button(205, False), button(595, True), lab(205, 60, 'normally open', 34, TEAL), lab(595, 60, 'normally closed', 34, TEAL), lab(205, 490, 'The spring holds it up,|so there\'s a gap.', 28), lab(595, 490, 'The spring presses it against|the yellow contacts.', 28))
d('expl.5.0', g(row_(0, 0, [True, True], 'bright', 560, 200), 300, 80, .9), g(row_(0, 0, [True, False], 'dark', 560, 200), 300, 370, .9), lab(695, 170, 'both|closed', 32, GREEN), lab(695, 460, 'one|open', 32, RED))
d('expl.5.1', side_(400, 90, [False, True], 'bright', live=True), lab(400, 530, 'blue arrows: the way the electrons go', 30, '#2f6fb5'))
def stairpic(look, where, bot, top, mark=''): 
    b = rect(0, 0, 400, 600, '#3d4670', 0) + rect(0, 500, 400, 100, '#8a5f3d', 0) + stairs(110, 500, 5, 42, 40) + rect(320, 300, 80, 200, '#c98f5a', 2) + hang(200, 110, look) + wallsw(50, 300, .9) + wallsw(370, 180, .9)
    b += person(60, 372, '#e8731c', 'plaits', .72) if where == 'b' else person(325, 172, '#e8731c', 'plaits', .72)
    return b + (lab(270, 190, '?', 60, '#ffe14a') if mark else '')
def tag(x, y, a, c): return lab(x, y, a, 28, TEAL) 
d('expl.6.0', stairpic('dark', 'b', 1, 0), g(row_(0, 0, [True, False], 'dark', 400, 230, .85), 600, 230, .9), lab(522, 165, 'bottom', 28, TEAL), lab(684, 165, 'top', 28, TEAL), lab(600, 540, 'in a row', 34))
d('expl.6.1', stairpic('bright', 't', 1, 0, 1), g(side_(0, 0, [True, False], 'bright', 400, 320), 600, 140, .9), lab(600, 85, 'bottom', 28, TEAL), lab(600, 340, 'top', 28, TEAL), lab(600, 540, 'side by side', 34))
d('expl.7.0', tw(400, 290, 'A', 1, 2.3, swing=True))
d('expl.7.1', pair(400, 190, 'A', 'A', 'bright', live=True), lab(400, 290, 'wire B', 30), lab(400, 72, 'wire A', 30))
d('expl.7.2', pair(400, 190, 'A', 'B', 'dark'), lab(390, 105, 'wire A', 30), lab(400, 290, 'wire B', 30), lab(590, 60, 'nothing touches this pin', 28, RED), point(600, 72, 538, 120))
d('expl.8.0', *(rect(x - 190, y - 135, 380, 275, '#fff9c9' if k == 'bright' else '#e3e6ee', 14) + g(pair(0, 0, a, c, k, names=False), x, y - 65, .52) + lab(x, y + 125, f'{a} and {c}', 30, GREEN if k == 'bright' else INK) for x, y, a, c, k in ((205, 150, 'A', 'A', 'bright'), (595, 150, 'B', 'B', 'bright'), (205, 445, 'A', 'B', 'dark'), (595, 445, 'B', 'A', 'dark'))))
def coil(x, y, n=7, h=150, w=62, c='#c8763a'): return rect(x - 15, y - 14, 30, h + 28, '#8a93a6', 3) + ''.join(eline([(x - w / 2, y + (i + .7) * h / n), (x + w / 2, y + (i + .2) * h / n)], INK, 13) + eline([(x - w / 2, y + (i + .7) * h / n), (x + w / 2, y + (i + .2) * h / n)], c, 8) for i in range(n))
nail = g(rect(-190, -11, 350, 22, '#a8afbd', 3) + rect(-205, -26, 20, 52, '#a8afbd', 3) + poly([(160, -11), (195, 0), (160, 11)], '#a8afbd') + ''.join(eline([(-120 + i * 20, 24), (-110 + i * 20, -24)], INK, 12) + eline([(-120 + i * 20, 24), (-110 + i * 20, -24)], '#c8763a', 7) for i in range(11)), 400, 180)
bb, lb, rb = box2(380, 420, 1)
d('expl.9.0', wire([(lb, 420), (270, 420), (280, 205)]), wire([(rb, 420), (500, 420), (482, 205)]), bb, nail, *(g(path('M0,-26 L0,26 Q10,36 20,26 L20,-20 Q14,-30 8,-20 L8,18', w=5, col=CLIP), x, y, 1, a) for x, y, a in ((560, 222, 0), (585, 226, 12), (575, 282, 5))), lab(660, 130, 'iron', 32), point(625, 132, 570, 166), lab(390, 110, 'coil of wire', 32), lab(695, 260, 'paper clips', 30), lab(380, 500, 'battery', 30))
def relay(x, on):  # green: the lamp's own circuit, through the strip; red: the coil's circuit
    e = 258 if on else 214
    b = wire([(x - 183, 165), (x - 183, 110), (x - 130, 110)], GREEN, 7) + wire([(x - 20, 110), (x + 184, 110), (x + 184, 330), (x + 151, 330)], GREEN, 7) + wire([(x + 5, 284), (x + 5, 330), (x + 59, 330)], GREEN, 7) + bat(x - 75, 110, 1, 104, 44)
    b += wire([(x - 141, 375), (x - 141, 470), (x - 112, 470)], REDW, 7) + wire([(x - 80, 285), (x - 42, 285), (x - 42, 415), (x + 110, 415), (x + 110, 470), (x + 66, 470)], REDW, 7) + wire([(x - 66, 470), (x - 46, 470)], REDW, 7) + bat(x + 14, 470, 1, 104, 44)
    b += thin(x - 112, 470, x - 66, 470 if on else 440, INK, 7) + circ(x - 112, 470, 7, INK) + circ(x - 66, 470, 7, INK)
    b += coil(x - 110, 276, 6, 110) + rect(x - 190, 160, 14, 290, '#8a93a6', 2) + rect(x - 190, 160, 56, 9, '#8a93a6', 2) + eline([(x - 145 + (8 if i % 2 else -8), 170 + i * (e / 20 - 2.2)) for i in range(6)], CLIP, 4)
    b += eline([(x - 183, 232), (x + 10, e)], INK, 20) + eline([(x - 183, 232), (x + 10, e)], '#c9ced8', 13) + circ(x + 5, e + 13, 9, PIN) + rect(x - 14, 274, 38, 12, PIN, 2)
    return b + hold(x + 105, 250, 'bright' if on else 'dark')
d('expl.9.1', relay(200, False), relay(600, True), lab(200, 55, 'lamp and its battery', 28, GREEN), lab(600, 55, 'lamp and its battery', 28, GREEN), lab(200, 535, 'switch open: no current|in the coil', 27), lab(600, 535, 'switch closed: current|in the coil', 27, RED), lab(195, 180, 'a gap', 27), lab(590, 180, 'they touch', 27), point(200, 190, 200, 248), point(596, 190, 604, 256))
trans = path('M-75,40 L-75,-20 Q-75,-85 0,-85 Q75,-85 75,-20 L75,40 Z', '#3a3f4d') + ''.join(rect(x - 6, 40, 12, 130, GREY, 2) for x in (-45, 0, 45))
d('expl.10.0', g(big_sw, -25, 110, .47), g(rect(-15, -110, 30, 110, SKIN, 15), 175, 228, 1.1, 12), lab(165, 380, 'a finger moves|the clip', 30), g(trans, 585, 170, 1.15), lab(585, 445, 'control', 32, RED), arrow(585, 415, 585, 372, RED, 7, 18), arrow(430, 340, 522, 340, BLUE, 8, 20), lab(455, 318, 'in', 30, BLUE), arrow(648, 340, 740, 340, BLUE, 8, 20), lab(710, 318, 'out', 30, BLUE), lab(585, 510, 'A small voltage on the|control opens the path.', 30))
def nmos(x, on):
    b = rect(x - 180, 250, 360, 170, '#d8dce6', 8) + rect(x - 180, 250, 90, 80, '#9fc3e0', 6) + rect(x + 90, 250, 90, 80, '#9fc3e0', 6) + rect(x - 90, 236, 180, 14, '#f7e9a8', 0) + rect(x - 80, 190, 160, 46, '#e8731c' if on else '#c9ced8', 5)
    b += ''.join(electron(x + s * (105 + 20 * i), 268 + 22 * j, 7) for s in (-1, 1) for i in range(4) for j in range(3))
    if on: b += ''.join(electron(x - 81 + 18 * i, 264 + 14 * (i % 2), 7) for i in range(10)) + arrow(x - 85, 305, x + 85, 305, BLUE, 8, 20)
    else: b += arrow(x - 85, 305, x - 25, 305, BLUE, 8, 20) + cross(x + 8, 305, 16)
    return b + lab(x, 222, 'control', 26, '#fff' if on else INK) + lab(x, 160, 'voltage' if on else 'no voltage', 30, RED if on else INK)
d('expl.10.1', nmos(205, False), nmos(595, True), lab(205, 470, 'no path', 32), lab(595, 470, 'a path of electrons', 32, BLUE), lab(400, 90, 'a block of silicon, cut open and drawn very large', 30), lab(400, 550, 'Blue dots are electrons that are free to move.', 28, BLUE))
def lip(x, y): return thin(x - 5, y, x - 5, y + 48, '#b98a2e', 4) + thin(x + 5, y, x + 5, y + 48, '#b98a2e', 4) + circ(x, y, 14, '#f3c64f')
def skin(x1, x2, y): return ''.join(lip(x, y) + g(lip(0, 0), x, y + 110, 1, 180) for x in range(x1, x2, 30))
def ion(x, y): return circ(x, y, 15, '#f5a59b') + thin(x - 7, y, x + 7, y, INK, 4) + thin(x, y - 7, x, y + 7, INK, 4)
def chan(x, y, op): w = 20 if op else 3; return path(f'M{x - w},{y - 30} Q{x - w - 6},{y + 55} {x - w},{y + 140} Q{x - 75},{y + 150} {x - 66},{y + 55} Q{x - 75},{y - 40} {x - w},{y - 30} Z', '#b79ae0') + path(f'M{x + w},{y - 30} Q{x + w + 6},{y + 55} {x + w},{y + 140} Q{x + 75},{y + 150} {x + 66},{y + 55} Q{x + 75},{y - 40} {x + w},{y - 30} Z', '#b79ae0')
d('expl.11.1', rect(0, 0, 800, 245, '#e3f2fa', 0), skin(20, 800, 245), rect(120, 235, 170, 130, BG, 0), rect(510, 235, 170, 130, BG, 0), chan(205, 245, False), chan(595, 245, True), *(ion(x, y) for x, y in ((90, 160), (170, 130), (235, 175), (300, 110), (420, 160), (520, 120), (595, 165), (680, 130), (595, 235), (595, 300), (595, 370), (560, 440), (640, 445))), arrow(595, 395, 595, 480, RED, 7, 18), lab(205, 440, 'closed', 34), lab(720, 420, 'open', 34, RED), lab(400, 60, 'outside the cell', 30), lab(400, 555, 'inside the cell', 30), lab(395, 420, 'cell skin', 28), point(395, 395, 395, 362))
def leaf(x, y, L, n, folded, s=1):  # the tip on the right; the last `folded` pairs are shut
    b = eline([(0, 0), (L, 0)], '#5b8a3c', 8)
    for i in range(n):
        p = 40 + i * (L - 50) / (n - 1); sh = i >= n - folded
        for m in (-1, 1): b += g('<ellipse cx="36" cy="0" rx="38" ry="12" fill="%s" stroke="%s" stroke-width="3"/>' % ('#6fae4e' if not sh else '#4f8c3a', INK), p, 0, 1, m * (78 if not sh else 14))
    return g(b, x, y, s)
def finger(x, y, rot=0, s=1): return g(rect(-20, -150, 40, 150, SKIN, 20) + path('M-12,-8 Q0,-26 12,-8 Z', '#f0cdb0'), x, y, s, rot)
d('expl.11.2', leaf(70, 300, 560, 12, 5), finger(655, 300, 50), arrow(600, 430, 330, 430, RED, 8, 20), lab(465, 490, 'the signal runs along the leaf', 30, RED), lab(200, 180, 'still open', 30), lab(520, 220, 'folded', 30))
box_ = lambda x, y, w, h: rect(x, y, w, h, '#f1ddb8', 6) + rect(x + 10, y - 2, w - 20, h - 8, BG, 2)
def tank(x, full=True):
    y = 210 if full else 330
    b = rect(x - 130, 130, 200, 300, '#fff', 6) + rect(x - 126, y, 192, 426 - y, '#8fc7ea', 2) + circ(x - 60, y - 4, 24, ORANGE) + eline([(x - 42, y - 14), (x + 90, 185)], INK, 8) + circ(x + 90, 185, 9, INK)
    return b + eline([(x + 90, 185), (x + 130, 150 if full else 210)], INK, 8) + circ(x + 138, 215, 9, PIN) + wire([(x + 138, 222), (x + 138, 330)], REDW, 7) + rect(x + 105, 330, 66, 56, '#c9ced8', 8) + lab(x + 138, 420, 'pump', 28)
def tilt(x): return g(rect(-150, 0, 300, 14, WOOD, 3) + rect(-150, -70, 14, 80, WOOD, 3) + rect(136, -70, 14, 80, WOOD, 3) + strip([(70, -6), (125, -6)]) + strip([(129, -14), (129, -66)]) + circ(94, -44, 29, '#dfe4ee') , x, 280, 1, 14)
d('expl.12.0', tilt(195), lab(195, 130, 'tilt switch', 34, TEAL), lab(195, 430, 'foil ball and|two contacts', 30), tank(600), lab(600, 80, 'float switch', 34, TEAL), lab(620, 490, 'the contacts are apart,|so the pump stops', 28), )
def reed(x, y, mag=True): 
    return rect(x - 130, y - 32, 260, 64, '#e6f2f7', 30) + eline([(x - 165, y - 6), (x - 20, y - 6), (x + 28, y - (3 if mag else 14))], CLIP, 9) + eline([(x + 165, y + 8), (x + 20, y + 8), (x - 25, y + (4 if mag else 16))], '#4b5162', 9) + (rect(x - 70, y + 90, 70, 44, RED, 3) + rect(x, y + 90, 70, 44, BLUE, 3) if mag else '')
d('expl.12.1', reed(200, 220), lab(200, 110, 'reed switch', 34, TEAL), lab(200, 400, 'magnet', 30), lab(600, 110, 'strip of two metals', 34, TEAL), eline([(470, 250), (560, 246), (640, 225), (700, 190)], '#c8763a', 15) , eline([(470, 236), (560, 232), (636, 211), (692, 178)], '#8a93a6', 13), rect(450, 220, 26, 50, '#4b5162', 3), rect(690, 255, 60, 16, PIN, 3), *(heat(x, 340) for x in (540, 600, 660)), lab(600, 400, 'heat', 30, RED), lab(742, 305, 'contact', 26))
def sq(x, kind):
    if kind == 'and': return g(row_(0, 0, [True, True], 'bright', 420, 210), x, 130, .58)
    if kind == 'or': return g(side_(0, 0, [True, False], 'bright', 420, 290, 110), x, 110, .58)
b1, l1, r1 = box2(-70, 210)
notc = wire([(l1, 210), (-210, 210), (-210, 0), (-60, 0)], BLACKW) + wire([(60, 0), (210, 0), (210, 210), (156, 210)], REDW) + wire([(r1, 210), (64, 210)], REDW) + b1 + hold(110, 130, 'dark') + rect(-70, -8, 30, 16, PIN, 3) + rect(40, -8, 30, 16, PIN, 3) + rect(-55, 26, 110, 14, '#c8763a', 3) + rect(-7, -60, 14, 88, '#b9c3d3', 2) + rect(-40, -80, 80, 26, BLUE, 6) + arrow(0, -140, 0, -86, RED, 8, 20)
d('expl.13.0', sq(135, 'and'), sq(400, 'or'), g(notc, 665, 150, .58), lab(135, 390, 'and', 40, TEAL), lab(400, 390, 'or', 40, TEAL), lab(665, 390, 'not', 40, TEAL), lab(135, 440, 'the first and|the second|are closed', 28), lab(400, 440, 'the first or|the second|is closed', 28), lab(665, 440, 'pressed: dark|not pressed: light', 28))
def sw3(x, y, v, s=1): return g(rect(-20, -38, 40, 76, '#fff', 8) + rect(-13, -31 if v else 3, 26, 28, RED if v else '#4b5162', 5), x, y, s)
d('expl.14.0', *(rect(20 + 195 * (n % 4), 40 + 270 * (n // 4), 178, 240, PAPER, 12) + ''.join(sw3(60 + 195 * (n % 4) + 48 * j, 130 + 270 * (n // 4), (n >> (2 - j)) & 1, 1.1) for j in range(3)) + lab(109 + 195 * (n % 4), 250 + 270 * (n // 4), str(n), 42) for n in range(8)))
d('expl.14.1', *(rect(150 + 180 * i, 210, 140, 140, PAPER, 10) + lab(220 + 180 * i, 310, v, 84) + lab(220 + 180 * i, 170, w, 40, TEAL) for i, (v, w) in enumerate((('1', '4'), ('0', '2'), ('1', '1')))), lab(400, 95, 'what each place is worth', 30, TEAL), lab(400, 460, '4 + 0 + 1 = 5', 54))
d('expl.15.0', rect(60, 90, 170, 170, PAPER, 12), lab(145, 215, 'A', 120), arrow(260, 175, 340, 175), lab(450, 205, '65', 90, TEAL), arrow(450, 240, 450, 300), *(sw3(120 + 80 * i, 390, int(c), 1.4) + lab(120 + 80 * i, 500, c, 44) for i, c in enumerate('01000001')), lab(400, 565, 'down is 0, up is 1', 28))
flower = ''.join(g('<ellipse cx="42" cy="0" rx="40" ry="22" fill="#f08bb0" stroke="%s" stroke-width="3"/>' % INK, 150, 220, 1, a) for a in range(0, 360, 60)) + circ(150, 220, 26, '#f6c744')
cols = ['#8ec07c', '#8ec07c', '#f08bb0', '#f08bb0', '#8ec07c', '#f08bb0', '#f5a3c0', '#f6c744', '#f08bb0', '#f5a3c0', '#f6c744', '#f6c744', '#f08bb0', '#f6c744', '#f6c744', '#e8b030']
d('expl.15.1', rect(40, 110, 220, 220, '#8ec07c', 6), flower, rect(120, 190, 34, 34, 'none', 0), eline([(154, 190), (330, 110)], INK, 3), eline([(154, 224), (330, 330)], INK, 3), *(rect(330 + 55 * (i % 4), 110 + 55 * (i // 4), 55, 55, c, 0) for i, c in enumerate(cols)), arrow(560, 192, 610, 192), lab(700, 150, 'red 246', 32, RED), lab(700, 205, 'green 199', 32, GREEN), lab(700, 260, 'blue 68', 32, BLUE), lab(150, 385, 'a photo', 32), lab(440, 385, 'one small piece', 32), lab(700, 320, 'one square', 30), lab(400, 500, 'Each number says how much of that light there is,|from 0 (none) to 255 (the most).', 30))
bx = [(110, 400), (170, 400), (170, 180), (215, 180), (215, 400), (265, 400), (265, 180), (320, 180), (320, 400), (355, 400), (355, 180), (410, 180), (410, 400), (432, 400), (432, 180), (740, 180)]
d('expl.16.0', thin(110, 440, 740, 440, INK, 5), *(thin(170 + 130 * i, 430, 170 + 130 * i, 452, INK, 5) + lab(170 + 130 * i, 488, str(i), 32) for i in range(5)), eline(bx, RED, 9), lab(590, 150, 'they stay together', 30), lab(60, 190, 'touch', 28), lab(60, 408, 'apart', 28), lab(290, 130, 'bouncing', 30, RED), lab(420, 545, 'thousandths of a second', 30))
def blocks(y, on): return ''.join(rect(50 + i * 92, y, 92 * on, 90, YEL, 2) for i in range(5)) + thin(50, y + 92, 510, y + 92, INK, 5)
d('expl.17.0', blocks(120, .8), blocks(350, .2), g(bulb(0, 0, 'bright'), 650, 155, 1.3), g(bulb(0, 0, 'dull'), 650, 385, 1.3), arrow(330, 500, 500, 500, INK, 5, 14), lab(250, 510, 'time', 30), lab(270, 90, 'on most of the time', 30), lab(270, 325, 'on for a short part', 30), lab(650, 285, 'bright', 30), lab(650, 515, 'dim', 30))
GC = ['#e0442f', '#e8a317', '#2e8b57', '#2f6fb5', '#8a3fd1', '#c8763a', '#27b3c4', '#d6558c']
def dna(x, y, on, w=40): return eline([(x - 8, y + 30), (x + 8 * w + 8, y + 30)], '#8a93a6', 8) + ''.join(rect(x + i * w + 3, y, w - 6, 60, GC[i] if i in on else '#e9ecf1', 5) for i in range(8))
nerve = eline([(0, 0), (230, 20)], INK, 20) + eline([(0, 0), (230, 20)], '#9fc3e0', 12) + ''.join(eline([(0, 0), (70 * math.cos(a), 70 * math.sin(a))], INK, 14) + eline([(0, 0), (70 * math.cos(a), 70 * math.sin(a))], '#9fc3e0', 7) for a in (1.4, 2.3, 3.2, 4.1, 5)) + circ(0, 0, 38, '#9fc3e0') + circ(0, 0, 15, '#4b6fa5')
d('expl.18.0', rect(70, 130, 260, 90, '#f0c49a', 24), circ(200, 175, 22, '#b97a4f'), g(nerve, 500, 165), lab(200, 80, 'skin cell', 34), lab(600, 80, 'nerve cell', 34), dna(40, 330, (0, 2, 5)), dna(440, 330, (1, 2, 6, 7)), lab(200, 440, '8 genes, 3 being read', 28), lab(600, 440, 'the same 8, 4 being read', 28), lab(400, 530, 'coloured: switched on, grey: switched off', 28, TEAL))
def op(y, on):
    b = eline([(60, y), (740, y)], '#8a93a6', 14) + ''.join(rect(330 + i * 130, y - 30, 120, 60, GC[2] if on else '#e9ecf1', 6) for i in range(3)) + lab(520, y + 75, 'genes for the tools', 28)
    pr = path('M-60,40 Q-80,-50 0,-60 Q80,-50 60,40 Q30,20 0,30 Q-30,20 -60,40 Z', '#b79ae0')
    return b + (g(pr, 240, y - 90, 1, -12) + rect(226, y - 168, 26, 26, '#fff', 3) + arrow(345, y - 60, 700, y - 60, RED, 8, 20) if on else g(pr, 240, y - 12))
d('expl.18.1', op(170, False), op(450, True), lab(240, 75, 'protein', 30), lab(105, 325, 'milk sugar', 28), point(186, 312, 222, 298), lab(560, 360, 'being read', 30, RED))
d('expl.19.0', eline([(60, 380), (190, 380), (190, 170), (320, 170)], RED, 12), path('M480,380 C610,380 610,170 740,170', w=12, col=BLUE), lab(190, 470, 'a jump', 34, RED), lab(610, 470, 'a smooth slope', 34, BLUE), lab(400, 320, '?', 120), lab(75, 425, 'off', 28), lab(300, 150, 'on', 28), lab(500, 425, 'off', 28), lab(725, 150, 'on', 28))

# ---------- the peg ----------
def peg(x, y, op=False, foil=True, s=1, card=False):  # jaws to the right
    a = 9 if op else 2; b = ''
    for m in (-1, 1): b += g(rect(-190, -15, 360, 30, '#e0b26a', 5) + (rect(95, -19, 80, 38, FOILC, 4) + rect(95, -25 if m < 0 else 17, 46, 9, '#f0e2a0', 2) if foil else ''), 0, m * (17 + (9 if card else 16 if op else 0)), 1, m * (a if op and not card else 0))
    if card: b += rect(60, -7, 250, 13, '#b98a55', 2)
    return g(b + circ(-30, 0, 24, GREY) + circ(-30, 0, 12, '#9aa3b5'), x, y, s)
d('setup.a1.0', strip([(590, 196), (690, 140)]), strip([(590, 384), (690, 440)]), peg(370, 290, True, s=1.5), lab(560, 90, 'foil', 34, TEAL), point(560, 102, 580, 178), lab(300, 120, 'tape outside', 34, TEAL), point(390, 130, 530, 172), lab(480, 520, 'the second piece of foil', 30, TEAL), point(540, 490, 575, 400), lab(700, 270, 'loose ends|for the leads', 27), point(715, 240, 695, 162), point(715, 318, 695, 420))
pb, pl, pr = box2(250, 470)
d('setup.a1.1', wire([(pl, 470), (70, 470), (70, 110), (500, 110), (500, 190)], BLACKW), wire([(500, 255), (500, 320), (720, 320), (720, 470), (606, 470)], GREEN), wire([(pr, 470), (514, 470)], REDW), pb, qh(560, 390), peg(370, 222, s=1.05), lab(250, 545, 'batteries', 30), lab(560, 545, 'bulb', 30), lab(210, 300, 'peg', 30))
d('setup.a1.2', peg(300, 260, True, s=1.4, card=True), lab(640, 180, 'cardboard', 32), point(660, 192, 660, 244), arrow(590, 330, 730, 330, RED, 9, 22), lab(660, 385, 'pull', 32, RED), lab(300, 450, 'The cardboard keeps the two|pieces of foil apart.', 30))
# ---------- the tilt box ----------
def tbox(ball): return rect(0, 200, 560, 16, '#c98f5a', 3) + rect(0, 60, 16, 156, '#c98f5a', 3) + rect(544, 60, 16, 156, '#c98f5a', 3) + strip([(420, 191), (505, 191)]) + strip([(535, 170), (535, 75)]) + circ(ball, 140, 58, '#dfe4ee') + eline([(ball - 30, 120), (ball, 150), (ball + 25, 115)], '#9aa3b5', 4)
d('setup.a2.0', g(tbox(90), 120, 150), lab(570, 440, 'strip on the floor', 32, TEAL), point(570, 410, 580, 352), lab(560, 110, 'strip on the wall', 32, TEAL), point(600, 122, 648, 220), lab(210, 200, 'foil ball', 32) , lab(400, 540, 'The two strips don\'t touch.', 30))
tb, tl, tr = box2(250, 500)
d('setup.a2.1', wire([(tl, 500), (70, 500), (70, 380), (430, 380), (455, 255)], BLACKW), wire([(560, 175), (720, 175), (720, 500), (606, 500)], GREEN), wire([(tr, 500), (514, 500)], REDW), tb, qh(560, 420), g(tbox(90), 110, 110, .8), path('M300,70 Q420,30 540,70', w=7, col=RED), arrow(530, 66, 552, 78, RED, 7, 20), lab(420, 100, 'tip it this way', 28, RED))
def page(x, y, w, h): return rect(x, y, w, h, PAPER, 8) + ''.join(circ(x + 26, y + 40 + i * 60, 7, GREY) for i in range(int((h - 40) // 60)))
d('setup.a2.2', page(60, 60, 680, 450), rect(130, 150, 260, 270, '#fff', 4), rect(430, 150, 260, 270, '#fff', 4), lab(260, 125, 'before', 34), lab(560, 125, 'after', 34), pen(600, 470, -40))
# ---------- cups ----------
def cup(x, y, up, s=1): return g(poly([(-45, -60), (45, -60), (32, 60), (-32, 60)], '#f2f5fa') + poly([(-41, -25), (41, -25), (37, 12), (-37, 12)], ORANGE) + rect(-50, -68, 100, 13, '#fff', 5), x, y, s, 0 if up else 180)
d('setup.a3.0', cup(230, 260, True, 1.8), cup(570, 260, False, 1.8), lab(230, 450, 'on: U', 42, GREEN), lab(570, 450, 'off: D', 42, RED))
d('setup.a3.1', cup(130, 290, True, 1.3), cup(290, 290, False, 1.3), cup(450, 290, True, 1.3), lab(555, 310, '+', 70, RED), cup(670, 290, True, 1.3), lab(400, 480, 'How many patterns now?', 36, RED))
d('setup.a3.2', *(cup(90 + 105 * i, 260, c == 'U', .95) + lab(90 + 105 * i, 380, c, 40) for i, c in enumerate('UUUDU')), sheet(585, 110, 195, 300), *(lab(600, 165 + 55 * i, t, 29, RED if i == 2 else INK, 'start') for i, t in enumerate(('A UUUUU', 'B UUUUD', 'C UUUDU', 'D UUUDD', 'E UUDUU'))), lab(300, 480, 'This row means C.', 36))
# ---------- the staircase test ----------
d('setup.e1.0', strip([(60, 290), (300, 290)]), strip([(500, 290), (740, 290)]), rect(190, 150, 420, 270, CARD, 10), strip([(150, 290), (300, 290)]), strip([(500, 290), (650, 290)]), circ(300, 290, 24, PIN), circ(500, 290, 24, PIN), clipline(300, 290, 440, 165, 1.7), circ(300, 290, 13, PIN), arrow(330, 375, 470, 375, INK, 5, 14), arrow(470, 375, 330, 375, INK, 5, 14), lab(400, 365, '2 cm', 30), lab(110, 360, 'foil', 32), lab(690, 360, 'foil', 32), lab(245, 350, 'pin 1', 28), lab(555, 350, 'pin 2', 28), lab(400, 480, 'double cardboard', 32), lab(470, 110, 'paper clip', 32))
d('setup.e1.1', g(big_sw.replace(clipline(280, 290, 520, 290, 1.8), clipline(280, 290, 455, 140, 1.8)), 0, 20), path('M490,190 Q545,225 530,262', w=7, col=RED), arrow(533, 250, 527, 278, RED, 7, 20), g(rect(-60, -28, 120, 56, '#f2a7b5', 10) + rect(-60, -28, 45, 56, '#7fb0e0', 8), 400, 500), lab(560, 510, 'eraser', 30), lab(280, 365, 'pin 1', 30), lab(520, 365, 'pin 2', 30))
d('setup.e1.2', row_(400, 150, [False, False], '?', 620, 290), lab(271, 80, 'switch 1', 30, TEAL), lab(530, 80, 'switch 2', 30, TEAL))
d('setup.e1.3', side_(400, 130, [False, False], '?', 620, 380, 160), lab(400, 62, 'switch 1', 30, TEAL), lab(400, 378, 'switch 2', 30, TEAL))
O['setup.e1.4'] = scene('?', False) + lab(150, 265, 'switch 1', 30, '#fff') + lab(640, 90, 'switch 2', 30, '#fff')
d('setup.e1.5', pair(400, 280, 'A', 'A', '?', W=720, loop=False), lab(400, 190, 'long strip, A to A', 30), lab(400, 400, 'long strip, B to B', 30), strip([(20, 280), (90, 280)]), strip([(710, 280), (780, 280)]), lab(400, 500, 'The strips don\'t touch each other.', 30))
d('setup.e1.6', g(pair(0, 0, 'A', 'A', '?', W=520), 270, 170, .82), sheet(570, 70, 200, 400), *(thin(570, 70 + 80 * i, 770, 70 + 80 * i, '#9aa3b5', 3) for i in range(1, 5)), thin(670, 70, 670, 470, '#9aa3b5', 3), lab(620, 120, 'clips', 28), lab(720, 120, 'guess', 28), *(lab(620, 202 + 80 * i, t, 30) for i, t in enumerate(('A  A', 'A  B', 'B  B', 'B  A'))))
d('setup.e1.7', pair(400, 230, 'A', 'B', '?'), lab(150, 105, 'first', 30, RED), lab(660, 105, 'second', 30, RED), point(165, 115, 190, 190), point(650, 115, 612, 250), lab(190, 582, 'bottom of the stairs', 28), lab(610, 582, 'top of the stairs', 28))
# ---------- switch hunt ----------
bell = rect(-45, -60, 90, 120, '#fff', 12) + circ(0, 0, 24, RED)
torch = rect(-70, -22, 110, 44, '#3a7d5f', 6) + poly([(40, -22), (75, -42), (75, 42), (40, 22)], GREY) + rect(-25, -32, 30, 12, RED, 3)
remote = rect(-30, -70, 60, 140, '#4b5162', 10) + ''.join(circ(-13 + 26 * (i % 2), -42 + 28 * (i // 2), 8, '#fff' if i else RED) for i in range(8))
lift = rect(-40, -65, 80, 130, GREY, 8) + circ(0, -28, 22, '#fff') + circ(0, 28, 22, '#fff') + poly([(-10, -22), (10, -22), (0, -38)], INK) + poly([(-10, 22), (10, 22), (0, 38)], INK)
d('setup.p1.0', page(60, 40, 680, 480), *(g(b, x, y) + lab(x, y + 105, t, 30) for b, x, y, t in ((bell, 240, 140, 'doorbell'), (torch, 560, 140, 'torch'), (remote, 240, 370, 'remote'), (lift, 560, 370, 'lift'))))
d('setup.p1.1', sheet(25, 100, 750, 360), *(thin(25 + 107 * i, 100, 25 + 107 * i, 460, '#9aa3b5', 3) for i in range(1, 7)), thin(25, 170, 775, 170, INK, 4), *(lab(78 + 107 * i, 146, t, 27) for i, t in enumerate(('finger', 'door', 'tipping', 'water', 'heat', 'light', 'magnet'))), lab(400, 530, 'Write each switch below the thing that moves it.', 30))
d('setup.p1.2', page(40, 60, 720, 440), *(rect(95 + 218 * i, 130, 200, 310, '#fff', 6) + lab(195 + 218 * i, 180, t, 30, TEAL) for i, t in enumerate(('normally|open', 'normally|closed', 'stays'))))
# ---------- the float switch ----------
LINE = dash(250, 235, 550, 235, RED, 5)
d('setup.ch1.0', eline([(246, 150), (246, 482), (554, 482), (554, 150)], INK, 10), rect(310, 410, 180, 70, '#f6c744', 8) + rect(300, 410, 200, 16, '#d99f2b', 5), LINE, lab(660, 245, 'your line', 30, RED), lab(400, 90, 'What could the water move?', 34), lab(400, 340, '?', 90, TEAL), lab(660, 440, 'a closed box|floats', 30), lab(115, 250, 'foil has to|touch foil', 30, TEAL), lab(400, 545, 'the container is still empty', 28))
def jug(x, y): return g(path('M-50,-60 L50,-60 L42,60 L-42,60 Z', '#dcecf5') + path('M50,-40 Q90,-30 46,30', w=8, col=INK) + rect(-43, -15, 86, 72, '#8fc7ea', 2), x, y, .9, -35)
cb, cl, cr = box2(645, 200, 2, 62)
WAVE = rect(250, 310, 300, 170, '#8fc7ea', 0) + eline([(246, 150), (246, 482), (554, 482), (554, 150)], INK, 10)
d('setup.ch1.1', g(WAVE + LINE, -110, 20, .9), g(jug(0, 0), 85, 85, .85), wire([(290, 110), (290, 50), (560, 50), (560, 200), (cl, 200)], BLACKW, 7), wire([(cr, 200), (750, 200), (750, 430), (691, 430)], REDW, 7), wire([(360, 140), (470, 140), (470, 430), (599, 430)], GREEN, 7), rect(150, 110, 210, 74, '#fff', 10), lab(255, 158, 'your switch', 30, TEAL), cb, qh(645, 350), lab(630, 520, 'far from the water', 30))
def full(x, h, look): return g(rect(-90, 200 - h, 180, h, '#8fc7ea', 0) + eline([(-92, 0), (-92, 202), (92, 202), (92, 0)], INK, 8) + dash(-90, 50, 90, 50, RED, 5), x, 285) + hold(x, 155, look)
d('setup.ch1.2', lab(400, 45, 'Now the opposite way', 34), full(200, 60, 'bright'), full(600, 150, 'dark'), arrow(330, 360, 470, 360, BLUE, 8, 20), lab(400, 330, 'fill', 30, BLUE), lab(200, 535, 'still filling:|the bulb shines', 30), lab(600, 535, 'at the line:|the bulb goes off', 30))
d('setup.ch1.3', page(80, 50, 640, 470), lab(400, 110, 'My switch', 32), g(WAVE + LINE, 150, 110, .62), lab(398, 240, '?', 70, TEAL), arrow(610, 330, 610, 210, RED, 9, 22), lab(600, 375, 'what moves?', 28, RED), lab(200, 250, 'where is|the gap?', 28), pen(590, 480, -35))
# ---------- game ----------
def qcard(x, y, r=0): return g(''.join(rect(-120 + 6 * i, -80 - 6 * i, 240, 160, PAPER, 10) for i in range(5)) + lab(25, -50, 'Two switches|are in a row…', 30) + lab(25, 40, 'Lit or dark?', 30, TEAL), x, y, 1, r)
slip = lambda t, x, y, r=0: g(rect(-75, -35, 150, 70, '#fff', 4) + lab(0, 13, t, 36), x, y, 1, r)
d('setup.g1.0', qcard(270, 290), slip('', 600, 200, 8), slip('', 620, 310, -6), pen(540, 430, -15), lab(610, 130, 'slips of paper', 30), lab(270, 430, '24 cards', 30))
d('setup.g1.1', person(200, 260, '#2e8b57', 'plaits', 1.6, up=True), person(600, 260, '#e8731c', 'short', 1.6, up=True), slip('LIT', 285, 130), slip('DARK', 515, 130), )
d('setup.g1.2', g(qcard(0, 0), 210, 280, .9), lab(210, 410, 'tricky pile', 32), lab(210, 455, 'points x 2', 32, RED), sheet(420, 110, 320, 340), lab(580, 155, 'points', 32), *(thin(440, 180 + 62 * i, 720, 180 + 62 * i, '#9aa3b5', 3) for i in range(5)), thin(580, 180, 580, 428, '#9aa3b5', 3))
# ---------- what you need ----------
tape = circ(0, 0, 50, '#f0e2a0') + circ(0, 0, 28, BG); foilr = rect(-75, -22, 130, 44, FOILC, 20) + rect(-20, 10, 100, 45, FOILC, 2)
bt = g(box2(0, 0)[0], 0, 0, .8); hd = g(hold(0, 0, 'dark'), 0, -26, .8)
def leads(n): return ''.join(wire([(-62, -38 + 76 * i / max(1, n - 1)), (62, -38 + 76 * i / max(1, n - 1))], (RED, BLACKW, GREEN, BLUE, '#e8a317')[i], 6) + rect(-80, -44 + 76 * i / max(1, n - 1), 20, 12, GREY, 2) + rect(60, -44 + 76 * i / max(1, n - 1), 20, 12, GREY, 2) for i in range(n))
er = rect(-55, -25, 110, 50, '#f2a7b5', 10) + rect(-55, -25, 40, 50, '#7fb0e0', 8); pap = rect(-50, -55, 90, 110, '#fff', 4) + g(pen(-40, 20, -40), 0, 0, .7)
cardb = rect(-70, -40, 140, 80, CARD, 5); cards4 = ''.join(rect(-70 + 9 * i, -40 - 9 * i, 110, 70, CARD, 5) for i in range(4))
clips = ''.join(g(clipline(0, 0, 55, 0), -62 + 72 * (i % 2), -25 + 48 * (i // 2)) for i in range(4)); pins = ''.join(circ(-64 + 32 * (i % 5), -20 + 40 * (i // 5), 12, PIN) for i in range(10))
jugw = g(jug(0, 0), 0, 0) ; cupw = cup(0, 0, True, .7)
def need(k, items):
    n = len(items); c = 4 if n > 6 else 3; rows = math.ceil(n / c); b = ''
    for i, (pic, t) in enumerate(items):
        r = i // c; m = min(c, n - r * c); x = 400 + (i % c - (m - 1) / 2) * 800 / c; y = 600 / rows * (r + .4); b += g(pic, x, y, .9 if c == 4 else 1.1) + lab(x, y + (82 if rows > 2 else 100), t, 25)
    O['flow.' + k] = b
BA, HO = (bt, '2 AA batteries'), (hd, 'bulb in a holder'); FO, TA = (foilr, 'kitchen foil'), (tape, 'tape')
need('e1', [BA, HO, (leads(5), '5 leads'), (pins, '10 pins'), (cards4, '4 pieces of|cardboard'), (clips, '4 paper clips'), FO, TA, (er, 'eraser'), (pap, 'pencil and table')])
pegi = g(peg(0, 0, s=.42, foil=False), 0, 0)
need('a1', [(pegi, 'clothes peg'), FO, (rect(-70, -18, 140, 36, CARD, 3), 'strip of cardboard'), TA, BA, HO, (leads(3), '3 leads')])
need('a2', [(poly([(-70, -20), (50, -20), (75, 10), (-45, 10)], '#f1ddb8') + poly([(-70, -20), (-45, 10), (-45, 55), (-70, 25)], '#c98f5a') + poly([(-45, 10), (75, 10), (75, 55), (-45, 55)], '#e0b26a'), 'small box'), FO, TA, BA, HO, (leads(3), '3 leads')])
need('a3', [(''.join(cup(-80 + 40 * i, 0, True, .42) for i in range(5)), '5 cups'), (pap, 'pencil and paper')])
need('ch1', [(path('M-55,-50 L-50,50 L50,50 L55,-50', '#dcecf5'), 'container'), (rect(-50, -25, 100, 55, '#f6c744', 8) + rect(-57, -35, 114, 16, '#d99f2b', 5), 'small closed box'), FO, (cardb, 'cardboard'), TA, (rect(-8, -60, 16, 120, RED, 4), 'straw'), (jugw, 'jug of water'), (cupw, 'cup'), (rect(-80, -10, 160, 30, '#b9c3d3', 10), 'tray'), BA, HO, (leads(3), '3 leads')])
need('p1', [(pap, 'paper and pencil'), (''.join(g(rect(-60, -7, 105, 14, c, 2) + poly([(45, -7), (66, 0), (45, 7)], '#f3dcb6'), 0, -36 + 24 * i) for i, c in enumerate((RED, BLUE, GREEN, '#e8a317'))), 'coloured pencils'), (torch, 'torch'), (g(remote, 0, 0, .85), 'remote')])
need('g1', [(g(qcard(0, 0), -5, 0, .55), '24 cards'), (slip('', 0, 0), 'slips of paper'), (g(pen(-60, 20, -20), 0, 0), 'pencil')])
# ---------- story ----------
WALL = '#f6e3bf'
def house():
    b = rect(0, 0, 800, 600, '#cfe6f2', 0) + poly([(60, 130), (400, 20), (740, 130)], '#b5563a') + rect(90, 130, 620, 410, WALL, 0) + rect(0, 540, 800, 60, '#8fb56a', 0) + rect(90, 318, 250, 14, WOOD, 0) + rect(590, 318, 120, 14, WOOD, 0) + stairs(330, 540, 6, 44, 35) + rect(594, 332, 116, 208, '#c98f5a', 2)
    return b + thin(420, 130, 420, 185, INK, 5) + circ(420, 205, 46, '#fff3a8') + circ(420, 205, 21, '#ffe14a') + wallsw(185, 430, .8) + rect(150, 365, 70, 32, '#fff', 3) + lab(185, 390, 'ON', 28, GREEN) + rect(148, 464, 74, 32, '#fff', 3) + lab(185, 489, 'OFF', 28, RED) + wallsw(660, 230, .8) + person(275, 428, '#2f6fb5', 'plaits', .65)
d('story.0', house())
d('story.2', rect(0, 0, 800, 600, WALL, 0), stairs(0, 600, 4, 200, 60), rect(-40, 460, 330, 140, '#b97a4f', 2), g(path('M-36,-40 Q-44,40 -30,52 L30,52 Q44,40 36,-40 Z', INK) + rect(-30, 92, 26, 66, BLACKW, 10) + rect(4, 92, 26, 66, BLACKW, 10) + who(0, 0, '#2e8b57', sit=True), 190, 330, 1.45), g(rect(-65, -80, 130, 160, '#fff', 10) + rect(-45, -60, 90, 120, '#e6e0d0', 6) + ''.join(circ(x, y, 14, PIN) + thin(x - 9, y, x + 9, y, INK, 3) for x, y in ((0, -35), (-25, 30), (25, 30))), 395, 250), person(560, 330, '#2f6fb5', 'plaits', 1.15), person(700, 270, '#c9b28a', 'short', 1.4, True), rect(20, 480, 100, 60, '#7a4b2e', 8), path('M40,480 Q70,445 100,480', w=7, col=INK))
d('story.3', rect(0, 0, 800, 600, WALL, 0), stairs(180, 560, 9, 56, 42), rect(684, 182, 116, 378, '#c98f5a', 2), rect(0, 560, 800, 40, WOOD, 0), wire([(130, 365), (130, 300), (680, 60)], RED, 7), wire([(150, 380), (165, 330), (700, 100)], BLUE, 7), hang(330, 90, 'bright'), wallsw(130, 400), wallsw(715, 80), lab(290, 340, 'two wires', 30), point(300, 312, 330, 268))
d('story.4', rect(0, 0, 800, 600, '#cfe6f2', 0), rect(0, 450, 800, 150, '#d9c3a0', 0), poly([(290, 400), (510, 400), (480, 540), (320, 540)], '#b5563a'), eline([(400, 400), (400, 250)], '#5b8a3c', 10), g(leaf(0, 0, 270, 9, 4), 405, 300, 1, -18), g(leaf(0, 0, 260, 9, 0), 395, 320, 1, 205), g(leaf(0, 0, 220, 8, 0), 400, 255, 1, -95), finger(680, 212, 55))
# ---------- roots, flashcards ----------
d('roots.0', g(big_sw, -40, 250, .7), finger(330, 440, 15, 1.1), g(circ(0, 0, 190, '#fff') + g(skin(-150, 160, -55) + rect(-120, -65, 90, 130, '#fff', 0) + rect(40, -65, 90, 130, '#fff', 0) + chan(-75, -55, False) + chan(85, -55, True) + ''.join(ion(x, y) for x, y in ((-90, -110), (0, -120), (85, -100), (85, -10), (85, 50), (60, 120))), 0, 0, .9), 590, 210), eline([(365, 290), (420, 260)], INK, 4), lab(590, 440, 'gates in the cells|of your arm', 30))
for a, b_ in {0: 'expl.0.1', 1: None, 5: 'expl.2.0', 12: 'expl.3.1', 13: 'expl.3.0', 16: None, 17: None, 18: None, 19: None, 22: None, 23: 'expl.5.1', 27: 'expl.13.0', 29: 'expl.9.0', 30: 'expl.9.1', 31: 'expl.10.0', 32: 'expl.10.1', 37: 'expl.16.0', 42: 'expl.11.1', 44: 'expl.18.0'}.items():
    if b_: O[f'term.{a}'] = O[b_]
d('term.2', row_(400, 140, [True], 'bright', 560, 300), arrow(85, 400, 85, 220, BLUE, 8, 20), arrow(715, 220, 715, 400, BLUE, 8, 20), lab(400, 540, 'blue arrows: the electrons go round', 30, BLUE)); d('term.1', row_(400, 140, [True], 'bright', 560, 300)); d('term.3', g(big_sw.replace(clipline(280, 290, 520, 290, 1.8), clipline(280, 290, 440, 120, 1.8)), 0, 0), lab(440, 480, 'a gap', 38, RED)); d('term.4', big_sw, lab(400, 480, 'no gap', 38, GREEN))
d('term.6', g(foilr, 200, 230, 2), clipline(470, 200, 640, 200, 2.2), lab(200, 420, 'foil', 34), lab(560, 420, 'paper clip', 34)); d('term.7', g(cardb, 200, 230, 1.9), g(rect(-130, -25, 260, 50, '#f3a14f', 5) + ''.join(thin(-115 + 23 * i, -25, -115 + 23 * i, -6, INK, 3) for i in range(11)), 580, 230), lab(200, 420, 'cardboard', 34), lab(580, 420, 'plastic ruler', 34))
d('term.8', bat(290, 250, 1, 200, 86), bat(500, 250, 1, 200, 86), lab(400, 420, '1.5 + 1.5 = 3 volts', 44, TEAL)); d('term.9', bat(400, 250, 1, 260, 110), lab(400, 420, '1.5 volts', 50, TEAL))
helix = lambda x0, x1, y, h, c, w: ''.join(eline([(x, y + sg * h * math.sin((x - 60) / 54)) for x in range(x0, x1, 4)], c, w) for sg in (1, -1))
rungs = lambda x0, x1, y, h, cs: ''.join(thin(x, y - h * math.sin((x - 60) / 54), x, y + h * math.sin((x - 60) / 54), cs[i % len(cs)], 7) for i, x in enumerate(range(x0, x1, 18)))
d('term.10', rect(110, 200, 210, 80, GREY, 6), rect(480, 200, 210, 80, GREY, 6), poly([(400 + (70 if i % 2 == 0 else 28) * math.cos(i * math.pi / 9), 240 + (70 if i % 2 == 0 else 28) * math.sin(i * math.pi / 9)) for i in range(18)], '#ffe14a'), lab(400, 120, 'spark', 40, RED), lab(215, 340, 'contact', 34), lab(585, 340, 'contact', 34), arrow(260, 400, 160, 400, INK, 8, 20), arrow(540, 400, 640, 400, INK, 8, 20), lab(400, 480, 'The contacts are just parting.', 34))
d('term.11', rect(0, 0, 800, 600, '#1f2747', 0), rect(70, 250, 210, 70, GREY, 6), rect(520, 250, 210, 70, GREY, 6), eline([(282, 285), (340, 215), (400, 195), (460, 215), (518, 285)], '#8fb8ff', 42), eline([(282, 285), (340, 215), (400, 195), (460, 215), (518, 285)], '#fff', 20), lab(400, 110, 'arc', 44, '#ffe14a'), lab(175, 390, 'metal rod', 34, '#fff'), lab(625, 390, 'metal rod', 34, '#fff'), lab(400, 500, 'It keeps on crossing the gap.', 36, '#fff'))
d('term.14', g(rect(-250, -22, 500, 44, '#e0b26a', 6), 400, 222, 1, 7), g(rect(-250, -22, 500, 44, '#e0b26a', 6), 400, 318, 1, -7), eline([(365, 262), (440, 192), (560, 212)], INK, 20), eline([(365, 278), (440, 348), (560, 328)], INK, 20), eline([(365, 262), (440, 192), (560, 212)], GREY, 12), eline([(365, 278), (440, 348), (560, 328)], GREY, 12), circ(362, 270, 52, GREY), circ(362, 270, 36, '#dfe4ee'), circ(362, 270, 20, '#8a93a6'), lab(330, 110, 'spring', 40, TEAL), point(338, 124, 360, 212), lab(400, 440, 'Its two metal arms press|the jaws of the peg together.', 34))
d('term.36', *(rect(40 + 91 * i, 200, 82, 120, '#dff0e3' if i == 2 else PAPER, 10) + lab(81 + 91 * i, 282, v, 62) for i, v in enumerate('01101001')), lab(263, 120, 'one bit', 40, TEAL), point(263, 134, 263, 192), lab(400, 420, 'Eight bits in a row.', 38), lab(400, 480, 'Each one is a 1 or a 0.', 38))
d('term.38', circ(130, 230, 62, RED), arrow(212, 230, 280, 230, INK, 9, 22), circ(380, 230, 82, '#fff'), thin(380, 230, 380, 174, INK, 8), thin(380, 230, 420, 254, INK, 8), arrow(480, 230, 548, 230, INK, 9, 22), rect(566, 165, 200, 130, '#cfeccf', 12), lab(666, 245, '1 press', 44), lab(130, 370, 'pressed', 36), lab(380, 370, 'wait a|moment', 36), lab(666, 370, 'counted|once', 36))
d('term.45', helix(60, 741, 250, 85, '#8a93a6', 11), rungs(78, 740, 250, 85, ('#e0442f', '#f2b632', '#5aa35a', '#4a90d9')), helix(60, 741, 250, 85, INK, 7), lab(400, 110, 'DNA', 46, TEAL), lab(400, 420, 'Two long strands, twisted together', 36), lab(400, 475, 'like a ladder.', 36))
d('term.49', g(sock(0, 0), 400, 230, 2.6), lab(400, 455, 'Mains electricity comes out here.', 34), lab(400, 510, 'Never put anything into the holes.', 34, RED))
d('term.16', g(tilt(0), 400, -130, 1.6)); d('term.17', g(reed(0, 0), 400, 230, 1.7), lab(400, 540, 'magnet', 32)); d('term.18', g(tank(0), 370, 0, 1.15))
d('term.19', eline([(150, 330), (330, 324), (490, 285), (610, 215)], '#c8763a', 24) + eline([(150, 306), (330, 300), (480, 263), (596, 195)], '#8a93a6', 22) + rect(120, 280, 40, 80, '#4b5162', 3) + rect(590, 340, 110, 24, PIN, 3) + ''.join(heat(x, 450) for x in (300, 400, 500)) + lab(400, 510, 'heat', 34, RED) + lab(645, 405, 'contact', 30) + lab(330, 220, 'two metals', 32))
d('term.20', g(button(0, False), 400, -40, 1.25), lab(670, 410, 'gap', 34, RED), point(636, 400, 545, 406)); d('term.21', g(button(0, True), 400, -40, 1.25), lab(655, 300, 'joined', 34, GREEN)) ; d('term.22', row_(400, 150, [True, True], 'bright', 620, 290))
d('term.24', tw(400, 290, 'A', 1, 2.3, swing=True)); d('term.25', pair(400, 280, 'A', 'B', '?', W=720, loop=False), lab(400, 190, 'traveller', 32, TEAL), lab(400, 400, 'traveller', 32, TEAL))
d('term.26', *(rect(x - 125, 130, 250, 150, c, 12) + lab(x, 185, t, 28) + lab(x, 255, v, 34) for x, c, t, v in ((160, '#cfeccf', 'The door is shut.', 'true'), (640, '#f6cfc9', 'Start is pressed.', 'false'))), lab(400, 220, 'and', 40, TEAL), arrow(400, 300, 400, 370), rect(230, 385, 340, 110, '#f6cfc9', 12), lab(400, 430, 'The oven runs.', 30), lab(400, 475, 'false', 34))
d('term.35', *(rect(150 + 180 * i, 190, 140, 140, PAPER, 10) + lab(220 + 180 * i, 290, v, 84) for i, v in enumerate('101')), lab(400, 440, '101 is 5', 50, TEAL))
d('term.40', rect(150, 90, 500, 400, '#e0442f', 180), rect(162, 102, 476, 376, '#fbe9c6', 170), circ(400, 300, 60, '#b79ae0'), lab(400, 200, 'cell', 34), lab(655, 70, 'membrane', 34, RED), point(630, 82, 590, 130))
d('term.41', circ(230, 250, 90, '#f5a59b'), lab(230, 285, '+', 110), circ(570, 250, 90, '#8fc1ee'), lab(570, 285, '−', 110), lab(230, 410, 'sodium ion', 34), lab(570, 410, 'chloride ion', 34), lab(400, 510, 'the two ions in salt', 30))
d('term.46', circ(400, 180, 20, BLUE), arrow(370, 215, 230, 340), arrow(430, 215, 570, 340), rect(130, 350, 190, 100, '#fff', 10), rect(480, 350, 190, 100, '#fff', 10), lab(225, 412, 'up', 38), lab(575, 412, 'down', 38), lab(400, 110, 'one tiny thing is measured', 32), lab(400, 520, 'Only two answers are possible here.', 30))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in O.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))
    print(len(O))

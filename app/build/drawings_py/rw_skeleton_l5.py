"""Pictures for Muscles in pairs, joints and skeletons of shell and water (sci.body.skeleton.L5).
python3 app/build/drawings_py/rw_skeleton_l5.py <out dir>   writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
P, SK, SK2, BONE, RED, BLUE, CAP, LIQ, DOUGH, SHELL, WOOD, GREEN = {}, '#c98d62', '#b0764c', '#f3ead2', '#d9472f', '#3d7fb5', '#9fd3ea', '#a9dcf5', '#ecd3a0', '#d9774a', '#a9794a', '#5fae4a'
PALE, WHITE, DARK = '#f0b9a8', '#ffffff', '#8a2a1a'

def ar(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 20
    b = [(x2, y2)] + [(round(x2 - L * math.cos(a + s), 1), round(y2 - L * math.sin(a + s), 1)) for s in (.48, -.48)]
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - 14 * math.cos(a):.1f}" y2="{y2 - 14 * math.sin(a):.1f}" stroke="{col}" stroke-width="{w}"/>' + f'<polygon points="{" ".join(f"{x},{y}" for x, y in b)}" fill="{col}"/>'
def curve(d, x, y, a, col=INK):  # a bent arrow: the path, then its tip at x, y pointing at angle a (degrees)
    r = math.radians(a); b = [(x + 10 * math.cos(r), y + 10 * math.sin(r))] + [(x - 14 * math.cos(r + s), y - 14 * math.sin(r + s)) for s in (.6, -.6)]
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5"/><polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in b)}" fill="{col}"/>'
def limb(pts, w, f=SK):
    s = " ".join(f"{x},{y}" for x, y in pts)
    return ''.join(f'<polyline points="{s}" fill="none" stroke="{c}" stroke-width="{k}" stroke-linejoin="round" stroke-linecap="round"/>' for c, k in ((INK, w + 8), (f, w)))
def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>' + dot(x2, y2, 5)
def L(x, y, s, size=26, col=INK, a='middle'): return big(x, y, s, size, col, a)
def l(x, y, s, size=26, col=INK): return big(x, y, s, size, col, 'start')
def belly(x1, y1, x2, y2, h, f):  # a muscle from one point to another, h wide
    a = math.atan2(y2 - y1, x2 - x1); n = (-math.sin(a) * h, math.cos(a) * h); mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return path(f'M{x1},{y1} Q{mx + n[0]:.0f},{my + n[1]:.0f} {x2},{y2} Q{mx - n[0]:.0f},{my - n[1]:.0f} {x1},{y1} Z', f)
def put(k, *b): P[k] = wrap(''.join(b))
def table(y=470): return rect(-10, y, 820, 150, '#d8b483', 0)
def person(x, y, c, s=1, hair='#2b1c16', up=False, arms=None):  # standing at x, feet at y
    arms = arms or ([(-26, -150), (26, -150)] if up else [(-30, -50), (30, -50)])
    b = limb([(-9, -40), (-10, -4)], 9) + limb([(9, -40), (10, -4)], 9) + ''.join(limb([(sx, -84), a], 8) for sx, a in zip((-14, 14), arms))
    b += path('M-17,-94 L17,-94 L24,-34 L-24,-34 Z', c) + circ(0, -114, 19, SK) + path('M-19,-112 Q-20,-136 0,-136 Q20,-136 19,-112 Q0,-128 -19,-112 Z', hair)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def ruler_v(x, top, zero, cm=40, n=None):
    n = n or int((zero - top) / cm); b = rect(x, top, 46, zero - top + 0, '#f6d36b', 2)
    for i in range(n + 1): b += f'<line x1="{x}" y1="{zero - i * cm}" x2="{x + 18}" y2="{zero - i * cm}" stroke="{INK}" stroke-width="3"/>'
    return b
def ruler_h(x, y, cm, n, lab=True):
    b = rect(x, y, cm * n, 46, '#f6d36b', 2)
    for i in range(n + 1): b += f'<line x1="{x + i * cm}" y1="{y}" x2="{x + i * cm}" y2="{y + 16}" stroke="{INK}" stroke-width="3"/>' + (L(x + i * cm, y + 42, str(i), 23) if lab and 0 < i < n else '')
    return b

# ---------- cards
body = lambda: limb([(150, 590), (150, 250)], 95, '#6a8caf') + circ(150, 130, 62, SK) + path('M88,125 Q85,60 150,58 Q215,60 212,118 Q150,85 88,125 Z', '#2b1c16')
put('expl.0.0', body(), rect(640, 60, 34, 540, WOOD, 0), limb([(185, 260), (400, 330), (610, 270)], 50), line([(185, 260), (400, 330), (610, 270)], 10, 'stroke="#f3ead2"'),
    belly(200, 290, 385, 352, 44, RED), limb([(618, 290), (624, 225)], 22), ar(330, 400, 220, 360, RED), l(215, 445, 'this muscle gets short and pulls', 26, DARK), ar(690, 260, 770, 260), L(725, 225, 'door', 26), L(420, 195, 'stiff bones push', 26), L(420, 227, 'the door', 26))

def thread(x, y, w, col, h): return rect(x, y, w, h, col, h // 2)
def myo(cx, y, half, up=True):
    b = ''
    for s in (-1, 1):
        for i in range(5):
            x = cx + s * (40 + i * 32)
            for v in (-1, 1): b += line([(x, y + 15 + v * 14), (x - s * -14, y + 15 + v * 40)], 4, f'stroke="{DARK}"') + dot(x + s * 14, y + 15 + v * 42, 6, DARK)
    return b + thread(cx - half, y, half * 2, '#e9a13b', 30)
put('expl.1.0', myo(400, 285, 190), *(thread(x, y, 300, BLUE, 16) for x in (60, 440) for y in (238, 346)), ar(90, 200, 300, 200, RED), ar(710, 200, 500, 200, RED), L(195, 175, 'dragged inwards', 26, DARK), L(605, 175, 'dragged inwards', 26, DARK),
    L(400, 75, 'The arms pull both ways inwards', 30), L(150, 420, 'thin actin thread', 26, BLUE), lead(150, 392, 150, 358), lead(400, 455, 400, 302), L(400, 485, 'thick myosin thread', 26, '#8a5a10'), lead(640, 420, 556, 338), L(650, 448, 'tiny arms', 26, DARK), L(400, 560, 'not to scale: only a few of the arms are drawn', 24))
def grip(x, y, n, s, head, att, atp):
    b = rect(x, y, 370, 250, WHITE, 12) + thread(x + 20, y + 62, 330, BLUE, 14) + thread(x + 20, y + 170, 330, '#e9a13b', 26) + line([(x + 180, y + 172), (x + head, y + (84 if att else 108))], 9, f'stroke="{DARK}"') + circ(x + head, y + (84 if att else 108), 14, RED)
    for i in range(7): b += dot(x + 50 + i * 46, y + 69, 5, WHITE)
    if atp: b += circ(x + atp[0], y + atp[1], 20, '#f6c744') + L(x + atp[0] + 52, y + atp[1] + 9, 'ATP', 24)
    return b + l(x + 16, y + 40, f'{n}. {s}', 24)
put('expl.2', grip(20, 30, 1, 'The arm holds on.', 215, 1, None), grip(410, 30, 2, 'An ATP arrives.', 215, 1, (265, 130)), grip(20, 300, 3, 'The arm lets go.', 215, 0, (215, 140)).replace('ATP</text>', 'ATP</text>'), grip(410, 300, 4, 'It grabs further along.', 140, 1, None), L(400, 585, 'blue: actin, orange: myosin, red: the end of the arm', 24))

def leg(x, bent):
    hip, knee = (x, 110), (x + (120 if bent else 20), 310); foot = (x + 30, 480) if bent else (x + 40, 510)
    b = limb([hip, knee, foot], 84) + limb([(foot[0], foot[1] + 25), (foot[0] + 70, foot[1] + 32)], 32)
    f, k = (belly(hip[0] + 22, 120, knee[0] + 12, 285, 34, PALE if bent else RED)), belly(hip[0] - 24, 130, knee[0] - 38, 300, 34, RED if bent else PALE)
    return b + line([hip, knee, foot], 12, 'stroke="#f3ead2"') + f + k
put('expl.3.0', leg(130, 1), leg(540, 0), L(200, 50, 'bending the knee', 28), L(580, 50, 'straightening the knee', 28), L(75, 215, 'back', 26, DARK), L(75, 245, 'pulls', 26, DARK), L(310, 190, 'front', 26), L(310, 220, 'is soft', 26), L(440, 215, 'back', 26), L(440, 245, 'is soft', 26), L(665, 190, 'front', 26, DARK), L(665, 220, 'pulls', 26, DARK))
def tumbler(x, y, w=70, h=90, f='#c9ced8'): return path(f'M{x - w / 2},{y} L{x + w / 2},{y} L{x + w / 2 - 8},{y + h} L{x - w / 2 + 8},{y + h} Z', f) + line([(x - w / 2 + 4, y + 16), (x + w / 2 - 4, y + 16)], 3)
put('expl.4', body(), limb([(190, 250), (290, 420), (520, 360)], 54), line([(190, 250), (290, 420), (520, 360)], 11, 'stroke="#f3ead2"'), belly(225, 255, 345, 398, 34, RED), tumbler(560, 285), limb([(530, 345), (590, 335)], 20), ar(560, 400, 560, 510), l(590, 460, 'the weight pulls', 26), l(590, 492, 'the arm down', 26), ar(420, 300, 340, 250, RED), l(330, 190, 'the biceps pulls up, a little', 26, DARK), l(330, 222, 'less than the weight', 26, DARK))
put('expl.6', L(400, 50, 'The longest and the smallest bone', 30), rect(150, 190, 470, 44, BONE, 20), circ(138, 190, 32, BONE), circ(150, 226, 26, BONE), circ(630, 192, 30, BONE), circ(632, 234, 28, BONE), rect(160, 194, 455, 36, BONE, 16, 'style="stroke:none"'), L(385, 140, 'thigh bone of a grown-up: about 45 centimetres', 26), L(160, 300, 'hip end', 24), L(630, 300, 'knee end', 24),
    el(230, 440, 74, 22, '#fffdf3'), L(230, 510, 'a grain of rice', 26), L(230, 542, 'about 6 millimetres', 24), path('M560,404 Q520,440 548,470 M560,404 Q606,440 580,470', 'none', 8), line([(530, 474), (600, 474)], 12), dot(560, 402, 9), L(565, 510, 'smallest ear bone', 26), L(565, 542, 'about 3 millimetres', 24), L(400, 370, 'these two are drawn much bigger than they are', 24))
put('expl.7', rect(20, 70, 370, 500, WHITE, 14), rect(410, 70, 370, 500, WHITE, 14), L(205, 45, 'hinge: the elbow', 28), L(595, 45, 'ball and socket: the hip', 28),
    rect(190, 95, 44, 150, BONE, 10), circ(212, 262, 32, BONE), path('M172,262 Q172,306 212,306 Q252,306 252,262 L276,262 L276,320 L330,330 L330,362 L190,352 Q140,330 148,262 Z', BONE), curve('M330,310 Q345,230 300,180', 296, 174, -125, RED), L(205, 400, 'swings one way and back', 25), rect(105, 430, 90, 110, WOOD, 2), rect(199, 430, 90, 110, '#c9a26a', 2), *(rect(190, y, 14, 24, '#c9ced8', 3) for y in (442, 505)), l(298, 490, 'like a', 24), l(298, 518, 'door', 24),
    path('M470,110 L600,110 Q690,120 690,170 Q690,215 655,222 Q650,150 595,150 Q540,152 535,205 Q480,190 470,110 Z', '#e6d9b4'), circ(595, 205, 48, BONE), rect(574, 240, 42, 100, BONE, 8), circ(595, 205, 46, BONE), lead(700, 260, 618, 210), L(715, 288, 'ball', 24), L(510, 145, 'cup', 24), curve('M540,300 Q500,290 510,255', 511, 250, -80, RED), curve('M650,320 Q690,330 700,345', 704, 352, 50, RED), L(595, 400, 'goes round in a circle', 25), path('M545,470 Q595,560 645,470 Z', '#c9ced8'), circ(595, 462, 36, '#e0529c'), l(660, 490, 'like a ball', 24), l(660, 518, 'in a cup', 24))
def box(x, y, t, s): return rect(x, y, 375, 262, WHITE, 12) + L(x + 187, y + 36, t, 27) + L(x + 187, y + 246, s, 24)
put('expl.8', box(15, 20, 'pivot: top of the neck', 'a ring turns round a peg'), path('M102,160 A100,52 0 1 0 302,160 A100,52 0 1 0 102,160 Z M147,160 A55,26 0 1 1 257,160 A55,26 0 1 1 147,160 Z', BONE, extra='fill-rule="evenodd"'), rect(184, 82, 36, 88, '#dcc88f', 16), curve('M300,210 Q345,180 325,130', 322, 124, -110, RED),
    box(410, 20, 'saddle: base of the thumb', 'moves in two directions'), path('M500,150 Q597,220 694,150 L694,196 Q597,262 500,196 Z', BONE), path('M560,80 L634,80 Q625,125 648,170 Q597,205 546,170 Q569,125 560,80 Z', '#dcc88f'), ar(655, 110, 735, 110, RED), ar(540, 110, 460, 110, RED),
    box(15, 300, 'ellipsoid: the wrist', 'tilts two ways, cannot spin'), path('M112,430 Q202,505 292,430 L292,470 Q202,530 112,470 Z', BONE), el(202, 412, 74, 44, '#dcc88f'), curve('M120,385 Q150,345 190,350', 198, 351, 10, RED), curve('M284,385 Q260,345 220,350', 212, 351, 170, RED),
    box(410, 300, 'gliding: small wrist bones', 'flat bones slide a little'), rect(500, 380, 150, 46, BONE, 12), rect(540, 430, 150, 46, '#dcc88f', 12), ar(560, 362, 640, 362, RED), ar(630, 500, 550, 500, RED))
zig = lambda x1, y1, x2, y2, n: line([(round(x1 + (x2 - x1) * i / n + (0 if i in (0, n) else (10 if i % 2 else -10) * (abs(y2 - y1) > abs(x2 - x1)))), round(y1 + (y2 - y1) * i / n + (0 if i in (0, n) else (10 if i % 2 else -10) * (abs(x2 - x1) >= abs(y2 - y1))))) for i in range(n + 1)], 5)
put('expl.8.0', el(330, 310, 210, 255, BONE), zig(130, 225, 530, 225, 24), zig(330, 225, 330, 455, 14), zig(330, 455, 165, 505 - 36, 10), zig(330, 455, 495, 469, 10), L(330, 130, 'plate', 26), L(225, 340, 'plate', 26), L(435, 340, 'plate', 26), L(330, 530, 'plate', 26), lead(630, 210, 520, 228), lead(630, 210, 340, 300), l(600, 180, 'sutures', 28, DARK), L(330, 40, 'front of the head', 24), L(330, 590, 'back of the head', 24))
put('expl.9.0', rect(40, 120, 250, 60, BONE, 26), rect(330, 120, 250, 60, BONE, 26), rect(225, 92, 170, 24, '#c9a26a', 10), lead(310, 55, 310, 100), L(310, 45, 'ligament', 28, DARK), L(140, 160, 'bone', 26), L(480, 160, 'bone', 26), l(600, 145, 'ties bone', 26), l(600, 177, 'to bone', 26),
    belly(60, 340, 400, 340, 110, RED), path('M385,330 L540,420 L530,440 L375,350 Z', '#fff3cf'), rect(480, 430, 290, 60, BONE, 26), L(225, 348, 'muscle', 28, WHITE), L(630, 470, 'bone', 26), lead(520, 330, 470, 384), l(528, 335, 'tendon', 28, DARK), L(400, 560, 'the tendon ties the muscle to the bone', 26))
def rope(y, x0, x1, amp, cols, w, per=150):
    b = ''
    segs = []
    for k, c in enumerate(cols):
        for x in range(x0, x1, 15):
            f = lambda x: y + amp * math.sin(2 * math.pi * (x / per + k / 3))
            z = math.cos(2 * math.pi * ((x + 7) / per + k / 3)); segs.append((z, x, f(x), f(x + 15), c))
    for z, x, a, c2, c in sorted(segs): b += f'<line x1="{x - 1}" y1="{a:.1f}" x2="{x + 16}" y2="{c2:.1f}" stroke="{INK}" stroke-width="{w + 6}"/><line x1="{x - 3}" y1="{a:.1f}" x2="{x + 18}" y2="{c2:.1f}" stroke="{c}" stroke-width="{w}"/>'
    return b
put('expl.11', L(400, 50, 'One collagen molecule: three strands', 28), rope(150, 60, 740, 38, (RED, '#f6c744', BLUE), 16), L(400, 265, 'many of them side by side', 28), *(rope(315 + i * 34, 60, 740, 11, (RED, '#f6c744', BLUE), 5, 90) for i in range(6)), L(400, 560, 'make the tough fibres of a tendon (not to scale)', 26))
def crableg(x=0, blank=False):
    b = path('M60,190 L430,190 L430,400 L60,400 Z', '#fbe3d3') + line([(60, 190), (430, 190)], 20, f'stroke="{SHELL}"') + line([(60, 400), (430, 400)], 20, f'stroke="{SHELL}"') + path('M500,210 L740,230 L740,360 L500,380 Z', '#fbe3d3') + line([(500, 210), (740, 230)], 20, f'stroke="{SHELL}"') + line([(500, 380), (740, 360)], 20, f'stroke="{SHELL}"') + path('M430,190 Q465,165 500,210', 'none', 6, '#e9a13b') + path('M430,400 Q465,425 500,380', 'none', 6, '#e9a13b')
    return b if blank else b + path('M120,215 Q260,190 400,235 L505,222 L505,234 L400,250 Q260,290 120,235 Z', BLUE) + path('M120,385 Q260,420 400,360 L505,366 L505,354 L400,344 Q260,300 120,365 Z', RED)
put('expl.12.0', crableg(), L(255, 245, 'B', 32, WHITE), L(255, 370, 'A', 32, WHITE), lead(200, 110, 200, 186), L(200, 95, 'hard shell', 26), lead(520, 110, 466, 182), L(540, 95, 'soft joint', 26), L(620, 300, 'next tube', 26), curve('M700,395 Q680,450 620,465', 612, 467, 170, RED), L(560, 510, 'A pulls: the leg bends down', 25, DARK), curve('M700,200 Q690,160 650,140', 643, 137, 205, BLUE), l(560, 50, 'B pulls: straight', 25, BLUE))
def crabtop(x, y, s, c, extra=''):
    b = ''.join(limb([(sx * 40, -5 + i * 14), (sx * 82, -12 + i * 20), (sx * 96, 14 + i * 22)], 7, c) for sx in (-1, 1) for i in range(3)) + ''.join(limb([(sx * 40, -18), (sx * 66, -50)], 10, c) + el(sx * 66, -66, 16, 23, c, sx * 15) + line([(sx * 66, -84), (sx * 64, -64)], 4) for sx in (-1, 1)) + el(0, 0, 58, 40, c) + dot(-16, -30, 6) + dot(16, -30, 6)
    return f'<g transform="translate({x} {y}) scale({s})" {extra}>{b}</g>'
def panel(x, y, n, s1, s2=''): return rect(x, y, 375, 280, WHITE, 12) + l(x + 14, y + 236, f'{n}. {s1}', 24) + l(x + 44, y + 264, s2, 24)
put('expl.13', panel(15, 12, 1, 'A new soft shell grows', 'under the old hard one.'), crabtop(200, 125, 1.15, SHELL), el(200, 125, 48, 30, '#f9c9ab'), panel(410, 12, 2, 'The old shell splits and', 'the crab climbs out.'), crabtop(560, 125, .9, '#e5d3b8'), crabtop(655, 135, .9, '#f9c9ab'),
    panel(15, 305, 3, 'The soft crab swells up', 'by taking in water.'), crabtop(200, 415, 1.25, '#f9c9ab'), *(ar(*a, BLUE) for a in ((40, 340, 90, 365), (365, 340, 315, 365))), panel(410, 305, 4, 'The new shell gets hard,', 'with room to grow into.'), crabtop(600, 415, 1.35, SHELL))
def spleg(x, bent):
    a, k, f = (x + 50, 420), (x + 160, 240), ((x + 285, 400) if bent else (x + 290, 75))
    b = limb([a, k, f], 58, '#8a6a52') + limb([a, k, f], 36, LIQ)
    return b + (belly(x + 92, 395, x + 205, 300, 20, RED) if bent else ''.join(ar(x + p, q, x + p + dx, q + dy, BLUE) for p, q, dx, dy in ((70, 395, 52, -82), (172, 222, 54, -72))))
put('expl.14', rect(15, 20, 375, 560, WHITE, 12), rect(410, 20, 375, 560, WHITE, 12), spleg(10, 1), spleg(415, 0), L(202, 500, 'A muscle pulls:', 26, DARK), L(202, 532, 'the joint bends.', 26, DARK), L(598, 500, 'Blood is pushed in:', 26, BLUE), L(598, 532, 'the joint straightens.', 26, BLUE), lead(300, 250, 190, 335), L(305, 238, 'muscle', 24), L(510, 140, 'blood', 24), lead(520, 150, 590, 238))
def worm_cut(cx=300, cy=310, blank=False):
    if blank: return circ(cx, cy, 240, '#fbe3d3') + circ(cx, cy, 46, '#f6d36b')
    return circ(cx, cy, 240, '#b9705f') + circ(cx, cy, 226, RED) + circ(cx, cy, 196, PALE) + ''.join(line([(cx + 138 * math.cos(t), cy + 138 * math.sin(t)), (cx + 190 * math.cos(t), cy + 190 * math.sin(t))], 3) for t in [i * math.pi / 14 for i in range(28)]) + circ(cx, cy, 134, LIQ) + circ(cx, cy, 46, '#f6d36b')
put('expl.15', worm_cut(270, 310), L(270, 40, 'one segment, cut across', 28), *(lead(535, y, x, yy) + l(545, y + 9, s, 26, c) for y, x, yy, s, c in ((120, 405, 143, 'skin', INK), (200, 466, 232, 'circular muscle', DARK), (290, 432, 290, 'longitudinal', DARK), (400, 360, 370, 'liquid', BLUE), (490, 290, 335, 'gut', '#8a5a10'))), l(545, 330, 'muscle', 26, DARK))
def seg(x, y, w, h, f=PALE): return rect(x, y, w, h, f, 18)
put('expl.15.0', seg(190, 130, 420, 90), *(line([(x, 132), (x, 218)], 8, f'stroke="{RED}"') for x in range(230, 600, 34)), ar(400, 60, 400, 122, DARK), ar(400, 290, 400, 228, DARK), ar(620, 175, 700, 175), ar(180, 175, 100, 175), l(425, 85, 'the circular muscles pull', 26, DARK), L(590, 280, 'it gets long and thin', 27),
    seg(290, 360, 210, 180), *(line([(296, y), (494, y)], 8, f'stroke="{RED}"') for y in range(385, 530, 26)), ar(190, 450, 282, 450, DARK), ar(600, 450, 508, 450, DARK), l(530, 385, 'the longitudinal', 26, DARK), l(530, 417, 'muscles pull', 26, DARK), l(530, 530, 'short and fat', 27), L(150, 430, 'one segment', 26), L(150, 200 + 60, 'one segment', 26))
def worm(x, y, sizes):  # sizes from the head (right) to the tail; returns the drawing and where the tail ends
    b = ''
    for i, s in enumerate(sizes):
        w, h = ((62, 32) if s else (34, 62)); x -= w; b += rect(x, y - h / 2, w, h, '#e6a08e' if s else '#c9705c', 12)
        if not s: b += line([(x + 10, y + 32), (x + 8, y + 42)], 3) + line([(x + 24, y + 32), (x + 22, y + 42)], 3)
        if i == 0: b += dot(x + w - 8, y - 4, 0.1)
    return b
A0, B0, C0 = [0] * 12, [1] * 4 + [0] * 8, [0] * 4 + [1] * 4 + [0] * 4
put('expl.16', worm(510, 120, A0), worm(622, 290, B0), worm(622, 460, C0), *(rect(-10, y, 820, 14, WOOD, 0) for y in (162, 332, 502)), dashed([(510, 60), (510, 530)]), dashed([(622, 60), (622, 530)]), ar(515, 62, 618, 62, RED), L(700, 70, 'moved', 24), L(700, 98, 'forward', 24), l(20, 50, '1. All segments are fat and grip.', 25), l(20, 222, '2. The front gets thin and long.', 25), l(20, 392, '3. The front is fat again and grips,', 25), L(400, 560, 'and the part behind is pulled up. The wave goes on.', 24), L(700, 300, 'head', 24), L(60, 300, 'tail', 24))
def roll(x, y, w, h, side=False): return rect(x, y, w, h, DOUGH, 8) + el(x + w, y + h / 2, h * .16, h / 2, '#f7e6c0')
put('expl.17', roll(60, 90, 160, 160), roll(60, 330, 640, 80), L(140, 70, '4 cm long', 26), l(262, 180, '4 cm wide', 26), L(380, 310, '16 cm long', 26), L(380, 378, '2 cm wide', 26), ruler_h(60, 450, 40, 17), L(400, 560, 'the same lump of dough, drawn to scale', 26))
put('expl.17.0', circ(210, 280, 160, DOUGH), dashed([(50, 280), (370, 280)]), L(210, 268, '4 cm', 28), L(210, 490, 'the cut end at the start', 26), *(circ(x, y, 80, DOUGH) + dashed([(x - 80, y), (x + 80, y)]) + L(x, y - 12, '2 cm', 26) for x in (520, 690) for y in (195, 365)), L(605, 490, 'four thin cut ends', 26), L(430, 295, '=', 60), L(400, 560, 'four small ends have as much dough as one big one', 26))
def tongue(x, y, ln, w, f='#e58a93'): return path(f'M{x},{y - w / 2} L{x + ln - w * .4},{y - w * .42} Q{x + ln + w * .1},{y} {x + ln - w * .4},{y + w * .42} L{x},{y + w / 2} Z', f)
put('expl.18', L(400, 45, 'The same tongue, seen from above', 28), tongue(80, 180, 250, 190), tongue(80, 430, 440, 112), dashed([(80, 75), (80, 560)]), l(95, 312, 'resting: short and wide', 26), L(300, 535, 'out: long, narrow and thin', 26), '', ar(300, 350, 300, 378, RED), '', ar(530, 430, 620, 430), l(420, 170, 'The tongue keeps its volume,', 25), l(420, 202, 'so when it is pulled narrower', 25), l(420, 234, 'and thinner, it gets longer.', 25), '', l(330, 372, 'pulled narrower', 25, DARK))
def isob(x, y, w, h, dx, dy): return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], '#f7c9cd') + poly([(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w, y)], '#fbdde0') + poly([(x + w, y), (x + w + dx, y - dy), (x + w + dx, y + h - dy), (x + w, y + h)], '#eeb0b6')
put('expl.18.0', isob(130, 230, 380, 200, 150, 110), *(line([(140, y), (500, y)], 9, f'stroke="{BLUE}"') for y in (270, 330, 390)), *(line([(x, 240), (x, 420)], 9, f'stroke="{RED}"') for x in (190, 270, 350, 430)), *(line([(x, 222), (x + 130, 128)], 9, f'stroke="{GREEN}"') for x in (190, 270, 350, 430)),
    L(320, 480, 'blue: along the tongue', 26, BLUE), L(320, 515, 'red: from top to bottom', 26, DARK), L(320, 550, 'green: across, from side to side', 26, '#2f6b22'), ar(560, 440, 700, 440), L(680, 480, 'to the tip', 25), L(400, 55, 'Three sets of fibres in a piece of tongue', 28))
def ten(pts, w0, w1, f):
    n = len(pts); return ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="{(w0 + (w1 - w0) * i / n) + e:.1f}" stroke-linecap="round"/>' for c, e in ((INK, 8), (f, 0)) for i, (a, b) in enumerate(zip(pts, pts[1:])))
oct_ = [(70 + t * 6.2, 465 + 50 * math.sin(t / 15)) for t in range(0, 101, 2)]
put('expl.19', L(400, 45, 'Your arm bends at the joints', 28), limb([(70, 230), (290, 230), (480, 130), (560, 150)], 50), line([(70, 230), (290, 230), (480, 130), (560, 150)], 11, 'stroke="#f3ead2"'), circ(290, 230, 16, WHITE), circ(480, 130, 14, WHITE), lead(330, 290, 292, 240), l(338, 300, 'elbow', 26), lead(590, 90, 488, 126), l(600, 98, 'wrist', 26), L(400, 368, 'An octopus’s arm has no bone and can bend anywhere', 27), ten(oct_, 54, 14, '#e58a5a'), *(circ(x, y + 14 - i * .25, max(7 - i * .1, 3), '#fbe3d3') for i, (x, y) in enumerate(oct_[2:46:3])), L(400, 582, 'not to scale', 24))
def cell(x, y, full): return (rect(x, y, 90, 70, '#8ed0ef', 14, 'style="stroke:#3f8a35;stroke-width:7"') + ''.join(ar(x + 45 + 8 * a, y + 35 + 6 * b, x + 45 + 34 * a, y + 35 + 26 * b, BLUE, 3) for a, b in ((1, 0), (-1, 0)))) if full else path(f'M{x + 4},{y + 6} Q{x + 45},{y + 24} {x + 86},{y + 6} Q{x + 70},{y + 35} {x + 86},{y + 64} Q{x + 45},{y + 48} {x + 4},{y + 64} Q{x + 20},{y + 35} {x + 4},{y + 6} Z', '#cfe6ee', 7, '#3f8a35')
def sprig(x, y, h, lean=0):
    tip = (x + lean, y - h + (h * .55 if lean else 0)); q = (x + lean * .15, y - h * 1.02) if lean else (x, y - h * .5)
    return path(f'M{x},{y} Q{q[0]},{q[1]} {tip[0]},{tip[1]}', 'none', 8, '#3f8a35') + ''.join(circ(tip[0] + a, tip[1] + b, 15, GREEN) for a, b in ((-20, 0), (20, 0), (0, -18), (0, 6)))
put('expl.20', rect(15, 20, 375, 560, WHITE, 12), rect(410, 20, 375, 560, WHITE, 12), L(202, 62, 'cells full of water', 27), L(598, 62, 'cells with too little water', 27), *(cell(60 + i * 96, 90 + j * 78, 1) for i in range(3) for j in range(2)), *(cell(455 + i * 96, 90 + j * 78, 0) for i in range(3) for j in range(2)), sprig(200, 500, 190), sprig(560, 500, 190, 90), line([(60, 502), (345, 502)], 6), line([(455, 502), (740, 502)], 6), L(202, 545, 'the stalk stands', 27), L(598, 545, 'the stalk droops', 27))
put('expl.22', L(400, 50, 'The Finger Lift as a fair test', 30), *(rect(20, y, 760, 145, WHITE, 12) + l(45, y + 45, a, 28, c) + l(45, y + 85, b, 26) + l(45, y + 120, e, 26) for y, a, b, e, c in ((80, 'We change one thing', 'which finger is lifted', '', DARK), (245, 'We measure one thing', 'how high the fingertip goes', '', BLUE), (410, 'We keep the rest the same', 'the palm flat on the table, the same ruler,', 'the same helper, measured in the same way', '#2f6b22'))))

# ---------- flashcards
def armx(x, bent, c1, c2):
    s, e = (x, 120), (x, 320); h = (x + 170, 260) if bent else (x + 12, 530)
    return limb([s, e, h], 76) + line([s, e, h], 12, 'stroke="#f3ead2"') + (belly(x + 22, 130, x + 48, 292, 40 if bent else 18, c1)) + belly(x - 24, 130, x - 14, 335, 18 if bent else 38, c2)
put('term.1', armx(190, 1, RED, PALE), armx(590, 0, PALE, BLUE), L(230, 55, 'the front one pulls', 27, DARK), L(590, 55, 'the back one pulls', 27, BLUE), L(260, 420, 'the elbow bends', 27), L(430, 470, 'the elbow', 27), L(430, 502, 'straightens', 27))
put('term.7', L(400, 60, 'Two kinds of thread in a muscle fibre', 30), myo(400, 265, 190), thread(60, 218, 300, BLUE, 16), thread(60, 326, 300, BLUE, 16), thread(440, 218, 300, BLUE, 16), thread(440, 326, 300, BLUE, 16), lead(400, 440, 400, 284), L(400, 470, 'myosin: thick, with tiny arms', 27, '#8a5a10'), lead(150, 160, 150, 222), L(170, 145, 'actin: thin', 27, BLUE), L(400, 560, 'not to scale', 24))
put('term.17', rect(250, -10, 300, 620, '#8a6a4a', 0), *(line([(x, 0), (x + 12, 200), (x - 6, 400), (x + 8, 600)], 4) for x in (300, 365, 440, 505)), *(limb([(400 + s * 36, y), (400 + s * 96, y - 24), (400 + s * 108, y + 22)], 8, '#d9a860') for s in (-1, 1) for y in (210, 262, 314)), path('M400,120 Q470,130 462,220 Q480,380 400,470 Q320,380 338,220 Q330,130 400,120 Z', '#d9a860'), *(line([(345 + i, 310 + i * 1.2), (455 - i, 310 + i * 1.2)], 3) for i in (0, 24, 46)), circ(360, 150, 15, '#f0d29a'), circ(440, 150, 15, '#f0d29a'), path('M400,165 Q418,220 400,290 Q382,220 400,165 Z', '#3a2618'), lead(565, 205, 408, 215), l(575, 160, 'the split where', 25), l(575, 190, 'the cicada', 25), l(575, 220, 'came out', 25), L(125, 330, 'empty', 27), L(125, 362, 'old skin', 27), lead(190, 340, 345, 330))

# ---------- the fishing net
def net(deg, lab='', stones=True, broken=False, extra=''):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); pt = lambda d, o=0: (470 + d * c, 250 - d * s * -1 + 0)
    a, b = (470 - 340 * c, 250 + 340 * s), (470 + 260 * c, 250 - 260 * s)
    water, shore = 430, 470
    g = '<rect width="800" height="600" fill="#f9c48a"/>'
    ny = a[1] + 175
    netd = path(f'M{a[0] - 95:.0f},{a[1] + 70:.0f} Q{a[0]:.0f},{a[1] - 40:.0f} {a[0] + 95:.0f},{a[1] + 70:.0f} Q{a[0]:.0f},{ny + 60:.0f} {a[0] - 95:.0f},{a[1] + 70:.0f} Z', '#e9dcae', 5) + ''.join(line([(a[0] + x, a[1] + 62 - abs(x) * .05), (a[0] + x * .5, ny + 4 - abs(x) * .6)], 2) for x in (-60, -30, 0, 30, 60)) + line([(a[0] - 95, a[1] + 70), (a[0] + 95, a[1] + 70)], 3)
    g += netd + f'<rect x="-10" y="{water}" width="440" height="190" fill="#3f8fa8" fill-opacity=".72"/>' + path(f'M400,{water} L430,{shore} L810,{shore} L810,610 L400,610 Z', '#e0c48c')
    g += limb([(440, 520), (470, 250), (500, 520)], 12, WOOD)
    hang = ''
    for d, n in ((90, 1), (130, 1), (170, 1), (210, 1)):
        x, y = 470 + d * c, 250 - d * s
        yy = min(y + 110, 492); hang += line([(x, y), (x, yy)], 4) + circ(x, yy, 15, '#8f8f98')
    x, y = 470 + 250 * c, 250 - 250 * s
    if broken: hang += line([(x, y), (x + 5, y + 50), (x, y + 95)], 7) + ''.join(circ(700 + q, 505, 21, '#77777f') for q in (-20, 28, 72)) * (extra != 'noball')
    else: hang += line([(x, y), (x, min(y + 110, 480))], 7) + ''.join(circ(x + q, min(y + 125, 490) + r, 21, '#77777f') for q, r in ((-16, 8), (18, 8), (0, -14)))
    return g + hang + limb([a, b], 18, WOOD) + circ(470, 250, 14, '#c9ced8')
put('story.0', net(-18), L(400, 45, 'A shore net at Fort Kochi, with the net up', 27), L(165, 400, 'the net', 25), L(614, 560, 'seven stones on the shore side', 24), l(20, 560, 'the sea', 25, WHITE), lead(560, 130, 478, 238), L(580, 118, 'the beam tips here', 25))
put('story.2', net(22, broken=True), L(330, 50, 'The thickest rope has broken.', 27), L(610, 570, 'three stones in the sand', 25), L(200, 560, 'the net is down', 25, WHITE))
put('story.3', net(22, broken=True), limb([(250, 480), (232, 352)], 8, '#d8b94a'), limb([(340, 480), (322, 318)], 8, '#d8b94a'), person(290, 560, '#b0413e', arms=[(-40, -82), (-36, -104)]), person(380, 560, '#3d6fa5', arms=[(-40, -82), (-36, -104)]), L(400, 50, 'They push with poles, and the beam stays down.', 27))
put('story.4', net(20, broken=True, extra='noball'), line([(714, 200), (712, 380)], 7), person(712, 400, '#c0392b', .9, arms=[(0, -175), (2, -160)]), person(690, 330, '#3d6fa5', .72, arms=[(28, -150), (30, -132)]), person(560, 585, '#7a5aa0', .9), person(620, 590, '#3f8a5a', .9), L(330, 50, 'Ammu and her mother hang on the broken rope.', 27), L(200, 560, 'the net is down', 25, WHITE))
put('story.5', net(-8, broken=True, extra='noball'), line([(716, 290), (716, 520)], 7), *(person(x, y, c, s, arms=[(718 - x) / s * .8 and ((714 - x) / s, -125), ((718 - x) / s, -105)]) for x, y, c, s in ((772, 480, '#3f8a5a', .78), (662, 482, '#7a5aa0', .78), (752, 520, '#e0a030', .8), (682, 530, '#c0392b', .8), (770, 575, '#4a4a6a', .84), (660, 570, '#3d6fa5', .7))), person(772, 480 + 0, '#3f8a5a', 0.01), person(790, 470, '#d9622b', .45), L(400, 50, 'Seven people pull the shore end down, and the net comes up.', 24))

# ---------- things needed
def I(k):
    return {'dough': el(0, 0, 62, 46, DOUGH), 'ball': circ(0, 0, 42, DOUGH), 'plate': el(0, 0, 76, 34, '#c9ced8') + el(0, 0, 52, 21, '#e6e9ef'), 'ruler': rect(-85, -18, 170, 36, '#f6d36b', 3) + ''.join(line([(x, -18), (x, -4)], 3) for x in range(-70, 80, 20)), 'card': rect(-62, -42, 124, 84, WHITE, 3),
        'book': rect(-46, -56, 92, 112, '#4aa3df', 8) + rect(-34, -44, 70, 88, WHITE, 4) + ''.join(line([(-24, y), (26, y)], 3) for y in (-24, -4, 16)), 'pencil': rect(-70, -9, 120, 18, '#f6c744', 2) + poly([(50, -9), (78, 0), (50, 9)], '#f3ead2'), 'scissors': circ(-46, -20, 18, RED) + circ(-46, 20, 18, RED) + line([(-32, -12), (62, 26)], 7) + line([(-32, 12), (62, -26)], 7),
        'tumbler': tumbler(0, -48), 'sprigs': ''.join(f'<g transform="translate({x} 55)">{sprig(0, 0, 90)}</g>' for x in (-90, -30, 30, 90)), 'door': rect(-44, -75, 88, 150, WOOD, 3) + circ(28, 4, 7, '#f6c744'), 'key': circ(-40, 0, 20, '#f6c744') + circ(-40, 0, 7, WHITE) + line([(-20, 0), (52, 0)], 9) + line([(36, 0), (36, 20)], 8) + line([(50, 0), (50, 20)], 8), 'spoon': line([(20, 8), (96, 8)], 10) + el(-20, 10, 46, 20, '#c9ced8') + el(-20, -12, 36, 26, '#f6d936'),
        'balloons': el(-44, 0, 34, 44, RED) + el(44, 0, 34, 44, BLUE) + poly([(-44, 44), (-52, 56), (-36, 56)], RED) + poly([(44, 44), (36, 56), (52, 56)], BLUE), 'tap': rect(-60, -22, 90, 26, '#c9ced8', 4) + rect(10, -22, 24, 60, '#c9ced8', 4) + rect(-26, -56, 12, 34, '#c9ced8', 2) + rect(-46, -62, 52, 12, '#c9ced8', 4), 'tray': rect(-85, -26, 170, 52, '#c9ced8', 12) + rect(-70, -15, 140, 30, '#e6e9ef', 8),
        'tape': circ(0, 0, 44, '#e9c46a') + circ(0, 0, 24, '#fff6e0'), 'thread': rect(-34, -46, 68, 92, WHITE, 4) + rect(-26, -30, 52, 60, RED, 2) + line([(26, 20), (60, 44), (90, 30)], 3), 'paper': poly([(-40, -10), (-22, -38), (10, -42), (40, -16), (38, 20), (12, 42), (-24, 36), (-44, 14)], WHITE) + line([(-22, -38), (0, 0), (38, 20)], 3) + line([(-44, 14), (0, 0), (10, -42)], 3), 'water': ''}[k]
def need(key, *it, cols=4):
    rows = (len(it) + cols - 1) // cols; b = rect(14, 14, 772, 572, '#eed9ab', 16)
    for i, (k, s) in enumerate(it):
        r = i // cols; n = min(cols, len(it) - r * cols); x = 400 + (i % cols - (n - 1) / 2) * 772 / cols; y = 300 + (r - (rows - 1) / 2) * 260 - 20
        b += f'<g transform="translate({x:.0f} {y:.0f})">{I(k)}</g>' + ''.join(L(round(x), round(y) + 108 + j * 28, w, 24) for j, w in enumerate(s.split('|')))
    put(key, b)
need('flow.a3', ('book', 'notebook'), ('pencil', 'pencil'), ('door', 'door'), ('key', 'key for a lock'), ('spoon', 'lemon in a spoon'), cols=3)
need('flow.a4', ('balloons', '2 balloons'), ('tap', 'tap'), ('tray', 'tray'), ('ruler', 'ruler'), cols=2)
need('flow.a6', ('sprigs', '4 stalks of coriander'), ('tumbler', 'tumbler of water'), ('scissors', 'scissors'), ('plate', 'plate'), cols=2)
need('flow.c1', ('card', 'thin card'), ('tape', 'sticky tape'), ('thread', 'strong thread'), ('scissors', 'scissors'), ('pencil', 'pencil'), ('paper', 'ball of paper'), cols=3)
need('flow.e1', ('dough', 'firm dough'), ('plate', 'plate or board'), ('ruler', 'ruler'), ('card', 'card'), ('scissors', 'scissors'), ('book', 'notebook'), ('pencil', 'pencil'))

# ---------- steps: Dough Worm (30 px is 1 cm)
def gauge(x, y, cm=36, lab=True):
    b, px, pts = '', x + cm, [(x, y)]
    for w in (4, 3, 2, 1): pts += [(px, y), (px, y + 2.5 * cm), (px + w * cm, y + 2.5 * cm), (px + w * cm, y)]; b += L(px + w * cm / 2, y + 2.5 * cm + 34, str(w), 26) if lab else ''; px += (w + 1) * cm
    return poly(pts + [(px, y), (px, y + 6 * cm), (x, y + 6 * cm)], WHITE) + b
put('setup.e1.0', gauge(60, 130, 42), L(390, 335, 'how wide each gap is, in centimetres', 25), '', el(660, 500, 80, 54, DOUGH), L(660, 585, 'dough', 26), L(390, 90, 'each gap is 2 and a half centimetres deep', 25), rect(60, 460, 12, 1, INK), ruler_h(60, 440, 42, 11), )
put('setup.e1.1', gauge(60, 110, 42), circ(186, 110 + 105 - 84 - 21 + 0, 82, DOUGH), L(186, 120, 'dough', 25), L(530, 80, 'The roll, seen from its end', 24), L(550, 110 - 2, '', 23), rect(150, 400, 168, 168 - 20, DOUGH, 8), ruler_h(150, 550, 42, 6), L(530, 440, 'The roll from the side:', 25), L(530, 475, '4 centimetres long', 25), L(530, 510, 'and 4 wide', 25))
def handtop(x, y, s=1, rot=0, up=()):  # the back of a right hand, fingers up; `up` fingers are coloured
    F = [(-58, -18, -112, -70, 26), (-44, -70, -56, -170, 25), (-14, -78, -16, -195, 26), (16, -76, 22, -178, 25), (44, -64, 58, -140, 22)]
    b = ''.join(limb([(a, c), (d, e)], w, '#f6c744' if i in up else SK) for i, (a, c, d, e, w) in enumerate(F)) + limb([(0, 60), (0, 190)], 78) + rect(-64, -84, 128, 158, SK, 40) + rect(-34, 50, 68, 60, SK, 0, 'style="stroke:none"')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
put('setup.e1.2', el(400, 330, 380, 190, '#c9ced8'), el(400, 330, 320, 150, '#e6e9ef'), rect(180, 250, 440, 76, DOUGH, 36), handtop(290, 380, .95), f'<g transform="translate(800 0) scale(-1 1)">{handtop(290, 380, .95)}</g>', ar(700, 330, 700, 200), ar(100, 200, 100, 330), L(400, 70, 'roll forward and back with flat hands', 27))
put('setup.e1.3', circ(180, 190, 52, DOUGH), L(180, 290, 'small lump', 26), circ(470, 190, 54, '#c9dc6a'), *(path(f'M470,136 Q{470 + d},190 470,244', 'none', 3) for d in (-36, 0, 36)), L(470, 290, 'an amla', 26), rect(150, 400, 200, 100, DOUGH, 8), ruler_h(150, 510, 50, 6), l(400, 430, 'the new roll: 4 centimetres', 25), l(400, 464, 'long and 2 wide', 25), ar(180, 320, 210, 385), L(324, 198, 'is as big as', 25))
put('setup.e1.4', rect(40, 90, 720, 330, WHITE, 6), *(line([(40, y), (760, y)], 4) for y in (170, 232, 294, 356)), *(line([(x, 90), (x, 420)], 4) for x in (200, 360, 560)), *(L(x, 125, a, 24) + L(x, 153, b, 24) for x, a, b in ((120, 'width', '(cm)'), (280, 'length I', 'guessed'), (460, 'length I', 'measured'), (660, 'measured', 'divided by 4'))), *(L(120, y, s, 26) for y, s in ((211, '4'), (273, '3'), (335, '2'), (397, '1, small'))), L(460, 211, '4', 26), L(660, 211, '4 ÷ 4 = 1', 26), L(400, 490, 'Your numbers go in the empty boxes.', 27), L(400, 530, 'The first row is done for you.', 27))
put('setup.e1.5', rect(60, 300, 680, 76, DOUGH, 10), poly([(392, 290), (408, 290), (408, 130), (392, 130)], '#c9ced8'), path('M392,290 L408,290 L400,312 Z', '#c9ced8'), rect(384, 40, 32, 100, WOOD, 8), ar(450, 190, 450, 280), dashed([(400, 290), (400, 400)]), L(400, 450, 'cut straight across, in the middle', 27))

# Finger Lift
def sidehand(lift):  # a hand from the side on a table, one finger lifted
    return table(420) + limb([(60, 385), (300, 378)], 56) + limb([(300, 384), (500, 396)], 34) + (limb([(290, 366), (390, 320), (480, 270)], 30, '#e0a878') if lift else '')
put('setup.e2.1', sidehand(1), ruler_v(500, 130, 420, 40), '', dashed([(440, 300), (600, 300)]), ar(590, 412, 590, 306, RED), l(610, 350, 'measure', 26, DARK), l(610, 382, 'this height', 26, DARK), lead(360, 200, 420, 292), L(340, 185, 'one finger up', 26), L(260, 480, 'palm and the other fingers stay flat', 25), l(560, 510, '0 mark at the table', 24), lead(600, 490, 524, 424))
put('setup.e2.2', table(-10).replace('height="150"', 'height="640"'), handtop(330, 360, 1.35, 0, (3,)), lead(560, 110, 362, 140), l(570, 100, 'lift the', 26), l(570, 132, 'ring finger', 26), lead(560, 260, 408, 185), l(570, 262, 'little finger:', 26), l(570, 294, 'may move too', 26), lead(150, 90, 300, 110), L(130, 50, 'middle finger:', 26), L(130, 82, 'may move too', 26))
put('setup.e2.3', line([(130, 60), (130, 470), (760, 470)], 5), *(L(200 + i * 120, 510, s, 25) for i, s in enumerate(('thumb', 'index', 'middle', 'ring', 'little'))), *(line([(122, 470 - i * 65), (138, 470 - i * 65)], 4) + L(100, 478 - i * 65, str(i), 25) for i in range(1, 7)), *(dashed([(165 + i * 120, 470), (165 + i * 120, 395), (235 + i * 120, 395), (235 + i * 120, 470)]) for i in range(5)), L(450, 130, 'How tall should each bar be?', 27), l(20, 40, 'average height (centimetres)', 25), L(445, 560, 'finger', 26))

# Tongue Puzzle
put('setup.a1.0', body(), limb([(190, 270), (330, 420), (470, 250)], 58), circ(478, 228, 34, SK), limb([(110, 300), (160, 450), (262, 322)], 40, SK2), circ(268, 316, 26, SK2), lead(480, 420, 285, 325), l(440, 450, 'feel here, at the front', 27), l(440, 484, 'of your upper arm', 27))
def face(tl, tw): return circ(400, 210, 200, SK) + path('M200,190 Q200,0 400,0 Q600,0 600,190 Q400,60 200,190 Z', '#2b1c16') + circ(320, 180, 20, WHITE) + circ(480, 180, 20, WHITE) + dot(320, 182, 9) + dot(480, 182, 9) + path('M385,235 Q400,252 415,235', 'none', 4) + el(400, 300, 78, 34, '#7a2b2b') + rect(400 - tw / 2, 296, tw, tl, '#e58a93', 36)
put('setup.a1.1', face(70, 110), ruler_h(250, 395, 27, 11, False), dashed([(345, 300), (345, 440)]), dashed([(455, 300), (455, 440)]), L(400, 500, 'read how wide the tongue is', 27), '', L(400, 545, 'the ruler doesn’t touch the tongue', 25))
put('setup.a1.2', rect(130, 50, 540, 420, WHITE, 8), *(circ(130, y, 9, '#c9ced8') for y in range(90, 450, 50)), path('M230,330 Q230,180 380,190 Q560,200 600,260 Q600,300 540,300 Q430,290 400,330 Q380,370 230,380 Z', '#fff'), L(270, 300, 'back', 25), L(560, 260, 'tip', 25), L(400, 430, 'what is inside?', 28), f'<g transform="translate(640 520) rotate(-40)">{I("pencil")}</g>', L(330, 540, 'your tongue from the side', 26))

# Who Is Working Now
put('setup.a2.0', rect(90, 330, 210, 26, WOOD, 4), rect(90, 130, 24, 220, WOOD, 4), rect(100, 356, 20, 210, WOOD, 4), rect(272, 356, 20, 210, WOOD, 4), limb([(190, 290), (190, 130)], 80, '#6a8caf'), circ(190, 60, 44, SK), path('M146,55 Q146,12 190,14 Q234,14 234,50 Q190,30 146,55 Z', '#2b1c16'), limb([(200, 300), (440, 300), (440, 520)], 60, SK), limb([(440, 535), (500, 540)], 30, SK2), dashed([(440, 300), (660, 290)], INK, 5), curve('M520,500 Q640,450 660,340', 662, 332, -85, RED), limb([(210, 150), (290, 215), (330, 262)], 26, SK2), circ(336, 262, 18, SK2), limb([(180, 170), (230, 320), (350, 352)], 24, SK2), circ(356, 348, 17, SK2), lead(430, 190, 342, 252), l(440, 190, 'one hand on top', 26), lead(330, 430, 354, 362), l(310, 455, 'one', 25), l(310, 483, 'under', 25), l(560, 560, 'straighten it', 26, DARK))
def lowleg(x, toes):
    b = limb([(x, 60), (x, 330 if toes else 380)], 74)
    return b + (limb([(x, 360), (x + 78, 455)], 38) + limb([(x + 78, 468), (x + 110, 470)], 26) if toes else limb([(x - 4, 440), (x + 100, 385)], 40) + circ(x - 4, 440, 30, SK))
put('setup.a2.1', lowleg(190, 1), lowleg(540, 0), line([(40, 490), (760, 490)], 6), circ(148, 190, 15, '#f6c744'), lead(90, 130, 140, 182), L(75, 90, 'feel the', 25), L(75, 118, 'calf', 25), circ(585, 190, 15, '#f6c744'), lead(650, 130, 594, 182), l(630, 90, 'feel beside', 25), l(630, 118, 'the shin bone', 25), L(210, 550, 'up on your toes', 27), L(580, 550, 'on your heels, toes up', 27))
def helper_arm(tum):
    a = [(190, 260), (300, 420), (470, 270)] if tum else [(190, 260), (300, 420), (520, 400)]
    b = body() + limb(a, 56) + circ(286, 318, 15, '#f6c744') + circ(212, 372, 15, '#f6c744')
    return b + (tumbler(500, 180) + limb([(465, 250), (530, 240)], 22) + rect(470, 480, 340, 24, WOOD, 2) if tum else circ(540, 400, 34, SK))
put('setup.a2.2', helper_arm(1), curve('M570,260 Q660,330 640,450', 640, 458, 95, RED), l(590, 220, 'lower it slowly,', 26), l(590, 252, 'count to five', 26), lead(360, 130, 292, 308), l(330, 115, 'front', 26), lead(250, 530, 215, 382), L(270, 560, 'back', 26))
put('setup.a2.3', helper_arm(0), lead(360, 200, 296, 310), l(340, 185, 'feel the front', 26), lead(250, 530, 215, 382), l(225, 560, 'feel the back', 26), L(600, 320, 'nobody can move it', 26))

# Joint Hunt
put('setup.a3.0', rect(60, 90, 190, 330, WOOD, 4), circ(225, 260, 10, '#f6c744'), curve('M270,420 Q330,390 330,330', 330, 322, -90, RED), L(160, 490, 'swing', 28), f'<g transform="translate(440 250) scale(1.5)">{I("key")}</g>', curve('M400,170 Q440,120 500,160', 506, 166, 50, RED), L(440, 490, 'turn', 28), f'<g transform="translate(670 270) scale(1.2)">{I("spoon")}</g>', ar(640, 190, 570, 190, RED), ar(650, 190, 720, 190, RED), L(660, 490, 'tilt', 28), L(400, 560, 'Which ways can each one move?', 27))
put('setup.a3.1', limb([(90, 250), (400, 250), (600, 120)], 74), circ(618, 108, 42, SK), limb([(150, 560), (270, 330), (272, 300)], 58, SK2), *(limb([(250 + i * 24, 300), (252 + i * 24, 218)], 20, SK2) for i in range(4)), L(150, 190, 'upper arm', 26), lead(470, 360, 408, 262), l(440, 390, 'only the elbow moves', 27), lead(440, 500, 300, 320), l(400, 530, 'this hand holds it still', 27))
put('setup.a3.2', limb([(60, 330), (400, 330)], 90), rect(390, 272, 170, 118, SK, 40), *(limb([(540, 290 + i * 26), (680, 285 + i * 30)], 22) for i in range(4)), limb([(430, 270), (480, 205)], 24), limb([(300, 60), (385, 262)], 30, SK2), lead(200, 180, 378, 268), L(140, 165, 'press here', 27), curve('M700,250 Q740,180 690,120', 686, 114, -125, RED), curve('M700,420 Q740,480 690,530', 685, 536, 130, RED), L(560, 480, 'move the hand', 27), L(560, 512, 'up and down', 27))

# Water Balloon Worm
def bal(x, y, rx, ry): return el(x, y, rx, ry, '#8cc6e8') + poly([(x + rx - 4, y), (x + rx + 26, y - 14), (x + rx + 26, y + 14)], '#8cc6e8')
put('setup.a4.0', rect(150, 60, 190, 44, '#c9ced8', 6), rect(296, 60, 46, 110, '#c9ced8', 6), rect(210, 10, 24, 50, '#c9ced8', 4), path('M300,170 L338,170 Q350,215 400,270 Q430,400 319,410 Q208,400 238,270 Q288,215 300,170 Z', '#8cc6e8'), path('M560,300 Q520,360 560,410 Q620,450 660,390 Q690,330 630,290 Q590,275 560,300 Z', '#f6b73c'), line([(605, 283), (600, 262)], 7), L(320, 460, 'balloon with water', 26), L(610, 475, 'a small mango', 26), L(440, 540, 'about the same size', 27))
put('setup.a4.1', rect(40, 250, 720, 220, '#c9ced8', 20), rect(62, 270, 676, 180, '#e6e9ef', 14), bal(380, 350, 150, 76), *(limb([(x, 300 if x < 380 else 300), (x, 400)], 24) for x in (350, 378, 406, 434)), limb([(300, 590), (340, 430)], 62), limb([(480, 110), (440, 275)], 62), ar(300, 180, 350, 260, RED), L(230, 165, 'squeeze gently', 27, DARK), '', L(400, 550, '', 23), l(430, 560, 'then measure its length', 26))
put('setup.a4.2', rect(40, 250, 720, 220, '#c9ced8', 20), rect(62, 270, 676, 180, '#e6e9ef', 14), bal(390, 355, 130, 86), *(limb([(x, 300), (x, 410)], 22) for x in (364, 390, 416)), limb([(340, 590), (370, 440)], 56), limb([(440, 120), (410, 270)], 56), limb([(60, 200), (215, 340), (222, 400)], 40, SK2), limb([(740, 200), (590, 330), (582, 400)], 40, SK2), ar(110, 355, 195, 355, RED), ar(700, 355, 612, 355, RED), L(150, 150, 'helper presses', 26, DARK), L(660, 150, 'helper presses', 26, DARK), L(440, 55, 'your hands', 27))
put('setup.a4.3', rect(30, 70, 740, 210, WHITE, 12), rect(30, 310, 740, 210, WHITE, 12), circ(150, 175, 50, SK), circ(650, 175, 50, SK2), L(150, 255, 'your hands', 25), L(640, 255, 'helper’s hands', 25), L(400, 195, '?', 70, DARK), ar(215, 175, 350, 175), ar(450, 175, 585, 175), belly(70, 415, 250, 415, 60, RED), belly(550, 415, 730, 415, 60, RED), L(160, 495, 'biceps', 25), L(640, 495, 'triceps', 25), L(400, 435, '?', 70, DARK), ar(265, 415, 350, 415), ar(450, 415, 535, 415))

# Armour Up Close
def prawn(x, y, s=1, rot=0):
    b = ''.join(rect(-150 + i * 50, -46 + i * 3, 56, 88 - i * 7, '#f3a27a', 16) for i in range(5)) + poly([(106, -8), (176, -34), (160, 4), (176, 38), (106, 16)], SHELL) + ''.join(line([(-126 + i * 50, 42 - i * 3), (-134 + i * 50, 70)], 5) for i in range(4))
    return f'<g transform="translate({x} {y}) scale({s}) rotate({rot})">{b}</g>'
put('setup.a5.0', el(390, 330, 340, 200, WHITE), el(390, 330, 280, 155, '#fdfdfd'), prawn(360, 330), circ(500, 300, 110, CAP).replace('fill="#9fd3ea"', 'fill="#9fd3ea" fill-opacity=".35"'), limb([(582, 382), (720, 520)], 22, WOOD), L(290, 80, 'white plate', 26), lead(290, 92, 290, 150), L(710, 80, 'hand lens', 26), lead(700, 92, 580, 226), L(170, 560, 'shell of a prawn', 26), lead(200, 535, 270, 390))
put('setup.a5.1', prawn(390, 300, 1.5), limb([(60, 120), (190, 250)], 44), limb([(50, 420), (186, 372)], 44), limb([(760, 110), (640, 270)], 44, SK2), limb([(760, 470), (640, 340)], 44, SK2), curve('M130,80 Q230,40 330,100', 338, 106, 40, RED), curve('M670,80 Q570,40 470,100', 462, 106, 140, RED), L(400, 480, 'bend it gently in several places', 27), L(400, 515, 'and watch where it gives way', 27))
put('setup.a5.2', rect(90, 50, 620, 400, WHITE, 8), *(path(d, '#fff') for d in ('M170,200 L390,190 L390,300 L170,310 Z', 'M430,200 L620,240 L610,320 L430,300 Z')), path('M390,190 Q410,180 430,200 M390,300 Q410,315 430,300', 'none', 4), lead(250, 130, 270, 192), L(250, 115, 'hard', 27), lead(440, 130, 411, 188), L(460, 115, 'soft', 27), L(400, 400, 'Where are the two muscles?', 27), f'<g transform="translate(250 520)">{I("pencil")}</g>', f'<g transform="translate(540 520)">{I("pencil").replace("#f6c744", RED)}</g>')

# Droop and Rise
def stand(x, n=2): return ''.join(sprig(x - 18 + i * 36 / max(n - 1, 1), 460, 250) for i in range(n)) + path(f'M{x - 60},300 L{x + 60},300 L{x + 48},470 L{x - 48},470 Z', LIQ, extra='fill-opacity=".7"')
flat = lambda x, y: path(f'M{x},{y} L{x + 210},{y}', 'none', 8, '#3f8a35') + ''.join(circ(x + 215 + a, y + b, 15, GREEN) for a, b in ((0, -14), (0, 14), (18, 0)))
put('setup.a6.0', table(470), stand(200), el(560, 460, 170, 40, '#c9ced8'), flat(430, 440), flat(440, 470), L(200, 540, 'in water', 27), L(560, 540, 'dry plate, no water', 27), L(400, 60, 'four stalks that look alike', 27))
put('setup.a6.1', limb([(40, 330), (230, 300)], 60), circ(255, 296, 38, SK), path('M285,296 L470,296', 'none', 9, '#3f8a35'), dashed([(470, 296), (700, 296)]), L(640, 260, '?', 60, DARK), L(400, 440, 'Does the tip stay up, or does it hang down?', 27), lead(300, 200, 300, 288), L(310, 185, 'hold the cut end', 26))
put('setup.a6.2', table(470), ''.join(sprig(200 - 42 + i * 28, 460, 0.1) for i in range(0)), path('M140,300 L260,300 L248,470 L152,470 Z', LIQ), *(path(f'M{172 + i * 20},450 L{165 + i * 24},270', 'none', 8, '#3f8a35') for i in range(4)), rect(110, 90, 190, 180, WHITE, 12), L(205, 205, '?', 80, DARK), circ(560, 250, 120, WHITE), line([(560, 250), (560, 165)], 8), line([(560, 250), (625, 285)], 8), dot(560, 250, 9), L(560, 420, 'wait 1 to 3 hours', 28), l(40, 535, 'all four stalks in water now', 26))

# Bend Survey
def prot(x, y, r): return path(f'M{x - r},{y} A{r},{r} 0 0 1 {x + r},{y} Z', '#dff0f7', extra='fill-opacity=".8"') + ''.join(line([(x + (r - 16) * math.cos(math.radians(a)), y - (r - 16) * math.sin(math.radians(a))), (x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a)))], 3) for a in range(0, 181, 15)) + L(x + r + 20, y - 4, '0', 25) + L(x, y - r - 12, '90', 25)
put('setup.p1.0', rect(-10, 400, 450, 40, WOOD, 2), rect(60, 440, 30, 170, WOOD, 2), prot(430, 372, 190), limb([(40, 372), (420, 372)], 46), limb([(430, 368), (520, 260), (580, 190)], 32), dashed([(430, 372), (700, 372)]), dashed([(430, 372), (590, 180)], RED, 5), path('M510,372 Q508,330 484,304', 'none', 6, RED), lead(640, 300, 512, 340), l(650, 290, 'read this', 26, DARK), l(650, 322, 'angle', 26, DARK), L(115, 330, 'forearm flat', 26), L(430, 500, 'middle mark of the protractor at the wrist', 25), lead(430, 475, 430, 380))
put('setup.p1.1', rect(700, 60, 40, 440, '#d9c9a8', 0), line([(40, 500), (740, 500)], 7), limb([(190, 470), (440, 470), (660, 470)], 46, '#6a8caf'), limb([(678, 470), (678, 400)], 26), limb([(190, 455), (290, 290)], 80, '#d9622b'), circ(345, 205, 50, SK), path('M297,195 Q300,148 348,152 Q396,156 392,196 Q345,172 297,195 Z', '#2b1c16'), limb([(310, 300), (440, 350), (560, 370)], 26), dashed([(572, 372), (696, 372)], RED, 6), dashed([(572, 372), (572, 300)]), L(636, 290, 'this gap', 27, DARK), L(718, 45, 'wall', 26), L(440, 560, 'legs straight, feet flat against the wall', 26))
def chart(x, t): return line([(x, 120), (x, 430), (x + 320, 430)], 5) + L(x + 160, 90, t, 26) + ''.join(L(x + 65 + i * 100, 465, a, 24) + L(x + 65 + i * 100, 493, b, 24) + dashed([(x + 32 + i * 100, 430), (x + 32 + i * 100, 360), (x + 96 + i * 100, 360), (x + 96 + i * 100, 430)]) for i, (a, b) in enumerate((('chil-', 'dren'), ('under', '40'), ('over', '55'))))
put('setup.p1.2', chart(50, 'wrist angle (degrees)'), chart(440, 'gap to the wall (cm)'), L(400, 560, 'How tall should each bar be?', 27))

# Crab Claw
put('setup.c1.0', rect(60, 40, 680, 440, WHITE, 8), rect(110, 220, 300, 100, '#e0c9a0', 4), path('M410,220 L600,150 L640,190 L410,265 Z', '#e0c9a0'), path('M410,275 L640,340 L600,385 L410,320 Z', '#f0dfbc'), L(500, 125, 'fixed finger', 26), L(520, 430, 'moving finger', 26), circ(412, 298, 9, RED), lead(330, 400, 406, 304), L(300, 425, 'hinge', 26), L(260, 278, 'arm, a tube', 26), L(540, 325, '?', 50, DARK), L(400, 545, 'Where will you tie the two threads?', 28))
put('setup.c1.1', rect(80, 90, 450, 90, '#e0c9a0', 4), el(530, 135, 18, 45, '#8a6a4a'), L(305, 145, 'tube: 15 cm long', 27), l(570, 145, '3 cm wide', 27), *(path(f'M{x},270 L{x + 240},290 L{x + 240},320 L{x},350 Z', '#f0dfbc') + L(x + 110, 320, s, 25) for x, s in ((80, 'fixed finger'), (420, 'moving finger'))), L(400, 400, 'each finger is 8 cm long', 27), line([(100, 470), (700, 470)], 5, f'stroke="{RED}"'), line([(100, 510), (700, 510)], 5, f'stroke="{BLUE}"'), L(400, 560, 'two threads', 27))
put('setup.c1.2', rect(150, 250, 350, 90, '#e0c9a0', 4), path('M500,250 L660,175 L720,210 L500,300 Z', '#e0c9a0'), path('M500,305 L720,370 L670,405 L500,340 Z', '#f0dfbc'), f'<g transform="translate(655 290) scale(.95)">{I("paper")}</g>', line([(150, 280), (60, 250)], 5, f'stroke="{RED}"'), line([(150, 315), (60, 345)], 5, f'stroke="{BLUE}"'), circ(50, 245, 30, SK), circ(50, 350, 30, SK), L(325, 303, 'tube', 27), L(170, 180, 'pull only the threads', 26), L(600, 460, 'ball of paper', 26), lead(610, 435, 645, 335))

# games
def deck(x, y, w, h, t='', f='#4aa3df'): return rect(x, y, w, h, f, 6) + ''.join(L(x + w / 2, y + h / 2 + 8 + (i - t.count('|') / 2) * 32, s, 25) for i, s in enumerate(t.split('|')) if s)
put('setup.g1.0', *(deck(30 + c * 92, 60 + r * 112, 76, 96) for c in range(6) for r in range(4)), deck(600, 130, 170, 230, 'answer|sheet,|face down', '#f6d36b'), L(300, 555, '4 rows of 6 cards', 28))
put('setup.g1.1', deck(50, 130, 320, 230, 'ELBOW|The biceps contracts.|The elbow bends.', WHITE), deck(430, 130, 320, 230, 'ELBOW|The triceps contracts.|The elbow straightens.', WHITE).replace('25px', '24px'), L(400, 440, 'One undoes the other, so they are a pair.', 27), L(400, 490, 'What is between the two muscles?', 27, DARK))
put('setup.g1.2', *(rect(x, y, 360, 240, WHITE, 14) + L(x + 180, y + 130, s, 30) for x, y, s in ((30, 40, 'bone'), (410, 40, 'shell'), (30, 300, 'liquid'), (410, 300, 'nothing hard'))))
SP = ('hinge', 'ball and|socket', 'pivot', 'saddle', 'ellipsoid', 'gliding', 'fixed')
mat = lambda f=(): rect(20, 60, 570, 440, '#dfeee0', 12) + ''.join(deck(36 + (i % 3) * 184, 76 + (i // 3) * 140, 170, 126, s, WHITE) for i, s in enumerate(SP))
put('setup.g2.0', mat(), deck(630, 200, 140, 180, 'action|side up', '#f6d36b'), L(305, 550, 'the mat with its seven spaces', 27), L(700, 430, 'the pile', 27))
put('setup.g2.1', deck(50, 150, 300, 240, 'Turn a key|in a lock.', WHITE), rect(560, 80, 200, 400, WOOD, 4), circ(660, 280, 30, '#c9ced8'), f'<g transform="translate(600 280) scale(1.1)">{I("key")}</g>', limb([(400, 560), (480, 340), (545, 285)], 44), curve('M500,200 Q560,150 620,190', 626, 196, 50, RED), L(200, 450, 'the card', 27), L(330, 90, 'slowly, three times', 27))
put('setup.g2.2', mat(), *(deck(60 + (i % 3) * 184 + d * 8, 176 + (i // 3) * 140 - d * 6, 56, 20, '', '#f6d36b') for i, n in ((0, 2), (1, 2), (2, 2), (3, 2), (4, 2)) for d in range(n)), L(305, 550, 'Which space has the most cards?', 27), l(610, 260, 'yellow:', 26), l(610, 292, 'cards that', 26), l(610, 324, 'were played', 26))

# worksheets
def armblank(x, bent): return limb([(x, 120), (x, 320), (x + 170, 250) if bent else (x + 10, 520)], 96, WHITE) + line([(x, 120), (x, 320), (x + 170, 250) if bent else (x + 10, 520)], 10, 'stroke="#d8ccb0"')
put('ws.ws-core.14', armblank(170, 1), armblank(570, 0), L(210, 45, 'bent arm', 27), L(580, 45, 'straight arm', 27), L(60, 210, 'back', 25), L(270, 180, 'front', 25), L(460, 210, 'back', 25), L(680, 210, 'front', 25))
put('ws.ws-stretch.13', circ(330, 300, 250, WHITE), circ(330, 300, 50, WHITE), L(330, 309, 'gut', 25), lead(640, 150, 548, 178), l(645, 145, 'skin', 27))
jt = ''.join((rect(300, 20, 200, 220, BONE, 20), path('M300,200 L500,200 Q500,262 400,262 Q300,262 300,200 Z', CAP), path('M290,262 Q400,310 510,262 L510,300 Q400,330 290,300 Z', '#fbe57a'), path('M300,312 Q400,340 500,312 L500,372 L300,372 Z', CAP), rect(300, 366, 200, 220, BONE, 20), rect(272, 130, 30, 340, '#c9a26a', 10), rect(498, 130, 30, 340, '#c9a26a', 10)))
put('ws.ws-challenge.12', jt, *(lead(x, y, a, b) + L(x + (26 if x > 400 else -26), y + 12, s, 36, DARK) for x, y, a, b, s in ((660, 90, 440, 110, 'A'), (660, 225, 470, 232, 'B'), (150, 290, 330, 290, 'C'), (150, 420, 286, 420, 'D'))))
put('expl.9', path('M300,70 Q170,300 300,530 L500,530 Q630,300 500,70 Z', '#f6cfd6'), jt, *(lead(x, y, a, b) + (l if x > 400 else lambda *q: L(*q, a='end'))(x + (8 if x > 400 else -8), y + 9, t, 25) for x, y, a, b, t in ((610, 70, 440, 90, 'thigh bone'), (640, 180, 541, 180, 'closed bag'), (640, 300, 514, 300, 'ligament'), (610, 540, 440, 520, 'shin bone'), (190, 200, 330, 228, 'cartilage cap'), (200, 290, 330, 290, 'synovial fluid'), (190, 380, 330, 350, 'cartilage cap'))))
put('ws.ws-challenge.13', crableg(blank=True), L(245, 305, 'first tube', 26), L(620, 305, 'second tube', 26), lead(465, 110, 465, 180), L(465, 95, 'soft joint', 26))

# ---- the crab claw: an L-shaped moving finger, its tail pointing out; the threads only in the last step, after the child's own plan
CARD, CARD2 = '#e0c89c', '#f0deb8'
def claw(x, y, threads=False):  # the hinge is at x, y; the tube runs to the left, the moving finger is the lower one
    b = rect(x - 330, y - 92, 330, 104, CARD, 4) + poly([(x - 4, y - 92), (x + 196, y - 158), (x + 236, y - 122), (x - 4, y - 46)], CARD)
    b += poly([(x - 4, y - 14), (x + 236, y + 60), (x + 196, y + 98), (x + 40, y + 48), (x + 24, y + 116), (x - 20, y + 110), (x - 8, y + 20)], CARD2) + circ(x + 2, y + 4, 9, RED)
    if threads:
        b += path(f'M{x + 62},{y + 22} L{x},{y - 30} L{x - 420},{y - 56}', 'none', 5, '#d9472f') + path(f'M{x + 4},{y + 96} L{x - 92},{y + 6} L{x - 420},{y - 16}', 'none', 5, BLUE)
        b += ''.join(dot(a, c, 7) for a, c in ((x + 62, y + 22), (x + 4, y + 96), (x - 92, y + 6)))
    return b
put('setup.c1.0', rect(50, 30, 700, 500, WHITE, 8), claw(440, 290), L(275, 258, 'arm, a tube'), L(590, 110, 'fixed finger'), L(650, 420, 'moving finger'), lead(330, 400, 436, 300), L(290, 430, 'hinge'), L(470, 448, 'tail'), L(250, 120, '?', 90, RED), L(400, 575, 'Where will you tie the two threads?', 29))
put('setup.c1.1', rect(80, 70, 430, 96, CARD, 6), el(510, 118, 20, 48, '#8a6a44'), L(290, 128, 'tube: 15 cm long', 27), L(640, 128, '3 cm wide', 27),
    poly([(70, 240), (340, 262), (340, 300), (70, 322)], CARD), L(200, 290, 'fixed finger', 25), L(205, 364, '8 cm long', 26),
    poly([(440, 240), (710, 262), (710, 300), (500, 318), (500, 392), (440, 392)], CARD2), L(606, 290, 'moving finger', 25), dot(484, 282, 6), dot(470, 374, 6), L(620, 364, '8 cm long', 26), l(516, 400, 'tail: 2 cm', 26), rect(120, 440, 560, 7, '#d9472f', 3), rect(120, 472, 560, 7, BLUE, 3), L(400, 524, 'two threads', 27), L(400, 568, 'dots = holes. One more goes in the side of the tube.', 26))
ball = poly([(-36, -18), (-8, -38), (28, -28), (40, 4), (20, 34), (-18, 36), (-40, 12)], WHITE) + line([(-36, -18), (0, 0), (28, -28)], 3) + line([(0, 0), (20, 34)], 3) + line([(0, 0), (-40, 12)], 3)
put('setup.c1.2', claw(430, 310, True), f'<g transform="translate(600 268)">{ball}</g>', limb([(-10, 250), (52, 254)], 34), limb([(-10, 300), (52, 294)], 34), L(275, 60, 'Pull one thread, then the other', 29), L(190, 190, 'pull to close', 26, '#b5301c'), L(190, 400, 'pull to open', 26, '#2a5f8f'), lead(270, 470, 336, 324), L(240, 500, 'hole in the tube'), L(446, 480, 'tail'), L(610, 450, 'moving finger'), L(540, 130, 'fixed finger'), lead(682, 268, 634, 268), L(730, 262, 'ball of', 25), L(730, 292, 'paper', 25))
# ---- ATP
def actin(y): return rect(60, y - 5, 680, 10, INK, 4) + ''.join(circ(80 + k * 40, y, 9, '#6fa8dc') for k in range(17))
b = L(400, 50, 'With ATP, the arm lets go', 32)
for y, on in ((130, True), (370, False)):
    hx, hy = (430, y + 14) if on else (385, y + 62)
    b += actin(y) + rect(60, y + 130, 680, 38, '#dcb988', 18) + line([(400, y + 130), (hx, hy)], 22) + line([(400, y + 130), (hx, hy)], 14, 'stroke="#e2583e"') + circ(hx, hy, 19, '#e2583e')
b += ''.join(circ(430 + k * 24, 432, 13, c) for k, c in enumerate(('#7fbf5a', '#f5c842', '#f08a2c'))) + l(510, 441, 'ATP arrives', 26) + l(500, 206, 'the arm holds on', 26) + L(230, 440, 'the arm lets go', 26) + L(230, 166, 'thin thread: actin', 24) + L(400, 326, 'thick thread: myosin', 24)
put('term.8', b)

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for k, v in P.items(): open(os.path.join(out, k + '.svg'), 'w').write(v)
print(len(P))

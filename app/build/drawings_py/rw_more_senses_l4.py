"""Code-drawn pictures for More senses L4 (balance, warm and cold, pain, other animals' senses).
python3 app/build/drawings_py/rw_more_senses_l4.py <out dir>   writes <slot key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, tube, drop, brain, pol
from l5_two_strands import big, TEAL

P = {}
RED, BLUE, GREEN, YEL, ORG, WOOD, FLOOR, STEEL = '#d9412b', '#2f7fc1', '#4f9d3a', '#f6c744', '#f28c28', '#c99a5b', '#e6c48f', '#c9ced8'
SKIN, SKIN2, HAIR, LIQ, BONE, WHITE = '#b9784f', '#96603e', '#2a2233', '#8fc7ec', '#f3e3c2', '#fffdf7'
def B(x, y, s, n=25, col=INK, a='middle'): return ''.join(big(x, y + i * (n + 6), t, n, col, a) for i, t in enumerate(s.split('|')))
def L(x, y, s, n=25, col=INK): return B(x, y, s, n, col, 'start')
def arr(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 3; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a); nx, ny = -math.sin(a) * w * 1.7, math.cos(a) * w * 1.7
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2:.0f},{y2:.0f} {bx+nx:.0f},{by+ny:.0f} {bx-nx:.0f},{by-ny:.0f}" fill="{col}"/>'
def ln(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def cv(d, col=INK, w=4): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def turn(cx, cy, r, d0, d1, col=RED, w=6):
    """a curved arrow from angle d0 to d1 (0 is up, clockwise)"""
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1); s = 1 if d1 > d0 else -1; a = math.radians(d1); tx, ty = s * math.cos(a), s * math.sin(a); nx, ny = -ty, tx; h = w * 1.9
    return cv(f'M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1 - d0) > 180 else 0} {1 if s > 0 else 0} {x1:.0f},{y1:.0f}', col, w) + f'<polygon points="{x1+tx*h*1.5:.0f},{y1+ty*h*1.5:.0f} {x1+nx*h:.0f},{y1+ny*h:.0f} {x1-nx*h:.0f},{y1-ny*h:.0f}" fill="{col}"/>'
def page(t): return B(400, 46, t, 30)
def bg(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 16)
def floor(y, x=0, w=800, f=FLOOR): return f'<rect x="{x}" y="{y}" width="{w}" height="{600-y}" fill="{f}"/>' + ln(x, y, x + w, y, INK, 4)
def tick(x, y, s=1): return cv(f'M{x-11*s},{y} L{x-3*s},{y+9*s} L{x+13*s},{y-11*s}', GREEN, 6)
def cross(x, y, s=1): return ln(x - 10 * s, y - 10 * s, x + 10 * s, y + 10 * s, RED, 6) + ln(x + 10 * s, y - 10 * s, x - 10 * s, y + 10 * s, RED, 6)

# people: the origin is the floor between the feet
def face(eyes, mouth='M-9,-213 Q0,-206 9,-213'):
    b = ''.join(dot(sx * 12, -229, 4.5) if eyes == 'open' else cv(f'M{sx*12-7},-229 Q{sx*12},-222 {sx*12+7},-229', INK, 3.5) for sx in (-1, 1))
    return b + cv(mouth, INK, 3.5)
def front(x, y, s=1, eyes='open', leg='two', arms='folded', shirt='#3fa79a', skin=SKIN, long=True, tilt=0, trousers='#5d57a6'):
    b = el(0, -222, 40, 44, HAIR) + rect(-41, -222, 20, 52, HAIR, 8) + rect(21, -222, 20, 52, HAIR, 8) if long else el(-32, -220, 7, 10, skin) + el(32, -220, 7, 10, skin)
    if leg == 'one': b += tube('M14,-108 L38,-66 L20,-34', 20, trousers) + el(14, -28, 13, 9, skin, 30) + tube('M-8,-108 L-4,-12', 20, trousers) + el(-6, -6, 19, 9, skin)
    else: b += tube('M-13,-108 L-14,-12', 20, trousers) + tube('M13,-108 L14,-12', 20, trousers) + el(-18, -6, 17, 9, skin) + el(18, -6, 17, 9, skin)
    b += path('M-34,-186 Q0,-198 34,-186 L30,-100 L-30,-100 Z', shirt)
    if arms == 'folded': b += tube('M-34,-176 L-42,-142 L14,-134', 13, skin) + tube('M34,-176 L42,-138 L-12,-146', 13, skin)
    elif arms == 'down': b += tube('M-34,-176 L-44,-110', 13, skin) + tube('M34,-176 L44,-110', 13, skin)
    elif arms == 'left': b += tube('M34,-176 L44,-110', 13, skin) + tube('M-34,-176 L-96,-168', 13, skin)
    elif arms == 'catch': b += tube('M34,-176 L46,-110', 13, skin) + tube('M-34,-176 L-62,-140 L-92,-150', 13, skin)
    b += el(0, -222, 31, 34, skin) + path('M-31,-228 Q-28,-262 0,-258 Q28,-262 31,-228 Q10,-246 0,-246 Q-12,-246 -31,-228Z', HAIR) + face(eyes)
    return f'<g transform="translate({x} {y}) scale({s}) rotate({tilt})">{b}</g>'
def side(x, y, s=1, eyes='open', pose='stand', arm=(50, -120), shirt='#3fa79a', skin=SKIN, long=True, flip=1, tilt=0, blind=False, look=0, trousers='#5d57a6'):
    """from the side, looking right; arm is where the hand is"""
    b = ''
    if pose == 'heel': b += tube('M0,-108 L-20,-10', 20, trousers) + tube('M0,-108 L26,-10', 20, trousers) + el(-14, -5, 23, 8, skin) + el(32, -5, 23, 8, skin)
    elif pose == 'sit': b += tube('M0,-96 L62,-92 L64,-10', 22, trousers) + el(74, -5, 23, 8, skin)
    else: b += tube('M-4,-108 L-6,-10', 20, trousers) + tube('M6,-108 L8,-10', 20, trousers) + el(6, -5, 23, 8, skin)
    dy = 12 if pose == 'sit' else 0
    top = path('M-22,-186 Q4,-198 22,-184 L22,-98 L-22,-98 Z', shirt)
    hd = el(-8, -224, 36, 40, HAIR) + (rect(-42, -222, 24, 56, HAIR, 10) if long else '') + el(4, -221, 29, 33, skin) + poly([(31, -224), (43, -214), (30, -210)], skin) + path('M-25,-226 Q-20,-262 8,-256 Q30,-254 30,-236 Q8,-246 -4,-228Z', HAIR)
    hd += (dot(18, -228, 4.5) if eyes == 'open' else cv('M11,-228 Q18,-221 25,-228', INK, 3.5)) + cv('M16,-204 Q23,-201 28,-204', INK, 3.5) + el(-8, -220, 6, 9, skin)
    if blind: hd += f'<rect x="-36" y="-238" width="68" height="17" rx="5" fill="#8a5cc4" stroke="{INK}" stroke-width="3"/>'
    if look: hd = f'<g transform="rotate({look} 0 -190)">{hd}</g>'
    am = tube(f'M2,-174 L{(2+arm[0])/2-6:.0f},{(-174+arm[1])/2+12:.0f} L{arm[0]},{arm[1]}', 13, skin) + dot(arm[0], arm[1], 9, skin) if arm else tube('M0,-174 L4,-108', 13, skin)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s}) rotate({tilt})">{b}<g transform="translate(0 {dy})">{top}{hd}{am}</g></g>'
def chair(x, y, s=1): return g(tube('M-34,-190 L-34,0', 8, WOOD) + tube('M44,-84 L44,0', 8, WOOD) + rect(-40, -90, 90, 14, WOOD, 4) + rect(-42, -190, 16, 70, WOOD, 4), x, y, s)
def wall(x, y0=70, y1=520): return rect(x, y0, 40, y1 - y0, '#e9dcc0', 2)
def blanket(x, y, w=150, h=26): return rect(x - w / 2, y - h, w, h, '#e58a72', 8) + ln(x - w / 2 + 6, y - h / 2, x + w / 2 - 6, y - h / 2, INK, 3)
def phone(x, y, t='0:00', s=1): return g(rect(-28, -46, 56, 92, INK, 9) + rect(-22, -36, 44, 70, '#e9f4fb', 3) + B(0, 7, t, 19), x, y, s)
def grid(x, y, rows, n=15, c=26, gap=12):
    b = ''
    for i, r in enumerate(rows):
        yy = y + i * (c + gap); b += B(x - 14, yy + c - 5, r, 24, INK, 'end')
        for k in range(n): b += f'<rect x="{x+k*c}" y="{yy}" width="{c}" height="{c}" fill="#fff" stroke="#8aa0b8" stroke-width="2"/>'
    return b
def sheet(head, rows, x=90, y=110, w=620, rh=74, widths=None):
    n = len(head); ws = widths or [w / n] * n; b = rect(x, y, sum(ws), rh * (len(rows) + 1), WHITE, 6); xx = x
    b += f'<rect x="{x+2}" y="{y+2}" width="{sum(ws)-4}" height="{rh-2}" fill="#f4e3b8"/>'
    for i in range(len(rows) + 1): b += ln(x, y + rh * (i + 1), x + sum(ws), y + rh * (i + 1)) if i < len(rows) else ''
    for j in range(n):
        b += B(xx + ws[j] / 2, y + rh / 2 + (9 if '|' not in head[j] else -6), head[j], 23)
        for i, r in enumerate(rows):
            if j < len(r) and r[j]: b += B(xx + ws[j] / 2, y + rh * (i + 1) + rh / 2 + 9, r[j], 24)
        if j: b += ln(xx, y, xx, y + rh * (len(rows) + 1))
        xx += ws[j]
    return b

# ---- the inner ear
def inner(x, y, s=1, loose=False):
    b = ''
    for d in ('M0,0 C-70,-40 -80,-170 -10,-176 C50,-176 40,-50 14,-4', 'M-6,2 C-120,-30 -150,-110 -98,-130 C-50,-140 -20,-50 4,0', 'M8,-2 C70,-50 130,-90 140,-46 C140,-6 60,10 12,4'): b += tube(d, 15, LIQ)
    b += path('M62,58 C110,20 190,30 190,86 C190,138 120,150 92,118', '#f0b59a') + cv('M188,86 C186,54 128,48 122,84 C120,110 152,116 156,92 C156,82 142,82 142,90', INK, 4)
    b += el(10, 24, 40, 28, LIQ, 10) + el(44, 68, 27, 24, LIQ)
    for px, py in ((-12, 24), (-2, 30), (8, 26), (18, 32), (28, 28), (36, 72), (46, 76), (54, 70)): b += f'<rect x="{px}" y="{py}" width="8" height="8" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return g(b, x, y, s)
def loop(cx, cy, r=100, bend=0, flow=None, head=None):
    """one loop: the liquid in it, and at the bottom the flap with hairs; bend leans the flap"""
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="50"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LIQ}" stroke-width="42"/>'
    y = cy + r; b += el(cx, y + 4, 52, 40, LIQ)
    b += path(f'M{cx-17},{y+40} Q{cx-17+bend*.5},{y} {cx-9+bend},{y-26} L{cx+9+bend},{y-26} Q{cx+17+bend*.5},{y} {cx+17},{y+40}Z', '#f7cf7a')
    for k in (-8, 0, 8): b += cv(f'M{cx+k},{y+42} Q{cx+k+bend*.35},{y+16} {cx+k+bend*.75},{y-6}', INK, 3)
    if flow: b += turn(cx, cy, r, *flow, col=BLUE, w=6)
    if head: b += turn(cx, cy, r + 46, *head, col=RED, w=7)
    return b
def crystals(cx, cy, tilt=0, slide=0):
    b = rect(-130, 62, 260, 34, '#f0b59a', 4)
    b += path(f'M{-120+slide},-10 L{120+slide},-10 L122,52 L-122,52Z', '#cdeed6')
    for k in range(9): b += cv(f'M{-104+k*26},62 Q{-104+k*26},36 {-104+k*26+slide*.75:.0f},14', INK, 3.5)
    for k in range(10): b += f'<rect x="{-116+k*24+slide}" y="{-28-(k%2)*3}" width="17" height="17" rx="2" fill="#fff" stroke="{INK}" stroke-width="3" transform="rotate({k*17%40-20} {-108+k*24+slide} -20)"/>'
    return f'<g transform="translate({cx} {cy}) rotate({tilt})">{b}</g>'
def tophead(x, y, rot=0, eye=0, s=1):
    b = el(-62, 0, 11, 18, SKIN) + el(62, 0, 11, 18, SKIN) + el(0, 0, 60, 66, HAIR) + path('M-55,-22 Q0,-96 55,-22 Q0,-44 -55,-22Z', SKIN) + poly([(-10, -62), (0, -84), (10, -62)], SKIN)
    for sx in (-1, 1):
        ex, ey = sx * 27, -46; px, py = pol(ex, ey, 8, eye); b += circ(ex, ey, 14, '#fff') + dot(round(px, 1), round(py, 1), 6)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def lamp(x, y): return path(f'M{x-26},{y+20} L{x-14},{y-16} L{x+14},{y-16} L{x+26},{y+20}Z', YEL) + rect(x - 6, y - 32, 12, 16, STEEL, 2)

P['expl.0'] = P['term.0'] = page('Three helpers tell the brain') + floor(540) + front(400, 540, 1.7, arms='down') + g(brain(), 400, 122, .2) \
    + bg(20, 90, 240, 120, '#dff0fb') + B(140, 126, 'Eyes:|where the walls|and the floor are', 24) + arr(262, 150, 366, 126, BLUE) \
    + bg(530, 90, 252, 120, '#fdeccc') + B(656, 126, 'Inner ears:|is my head turning|or tilting?', 24) + arr(528, 150, 436, 126, ORG) \
    + bg(20, 380, 250, 120, '#e0f2d6') + B(145, 416, 'Feet and legs:|how the floor is|pushing on me', 24) + cv('M272,440 L340,470 L350,520', GREEN, 5) + cv('M272,410 L322,250', GREEN, 5) + arr(322, 250, 374, 142, GREEN, 5)
P['expl.1'] = page('Inside your ear') + f'<rect x="0" y="70" width="800" height="530" fill="{BONE}"/>' \
    + path('M150,210 C60,170 10,260 40,350 C50,420 90,470 130,440 C170,420 150,380 190,360 L350,350 L350,290 L190,285 C200,250 190,225 150,210Z', SKIN) + cv('M130,250 C80,240 60,310 84,360 C100,390 120,390 128,360', INK, 4) \
    + path('M150,297 L352,300 L352,340 L160,345Z', '#7c4f36') + rect(350, 286, 10, 66, '#fff', 4) + tube('M362,318 L410,300 L440,318', 7, '#fff') + inner(500, 290, 1.15) \
    + B(105, 520, 'the part you|can touch', 25) + B(290, 400, 'eardrum', 25) + ln(318, 380, 350, 352) + B(700, 120, 'three loops,|for turning', 25) + ln(626, 130, 542, 156) \
    + B(460, 490, 'two pouches|with crystals', 25) + ln(480, 464, 512, 340) + B(690, 490, 'the part|that hears', 25) + ln(680, 464, 660, 420)
P['term.1'] = page('The balance part of your inner ear') + inner(360, 340, 1.4) + B(640, 130, 'three loops|feel turning', 26) + ln(556, 140, 418, 176) + B(190, 490, 'two pouches with crystals|feel tilting and speeding up', 25) + ln(250, 462, 350, 384) + B(690, 290, 'next to them:|the part|that hears', 25) + ln(660, 364, 606, 426)
P['expl.1.0'] = P['term.2'] = page('One loop, seen close up') + loop(210, 260, 100) + loop(590, 260, 100, bend=34, flow=(330, 285), head=(-28, 30)) \
    + B(210, 480, 'Head still:|the hairs are straight', 25) + B(590, 480, 'Head turning: the liquid is left|behind, so the hairs bend', 25) + B(590, 88, 'the loop turns', 24, RED) + B(590, 268, 'liquid', 24, BLUE) + B(210, 268, 'liquid', 24, BLUE) + B(400, 320, 'flap|with|hairs', 24) + ln(362, 366, 236, 380) + ln(438, 366, 548, 372) + B(400, 575, 'Much bigger than in real life', 23)
P['expl.1.1'] = page('Why you feel dizzy after spinning') + floor(470, 0, 400) + front(200, 470, 1.35, arms='down', tilt=5) + cv('M150,84 q12,-16 24,0 t24,0 t24,0 t24,0', RED, 5) + B(200, 520, 'You have stopped.', 27) + loop(590, 250, 100, bend=-34, flow=(25, 75)) + B(590, 258, 'liquid', 24, BLUE) + B(590, 480, 'The liquid is still moving,|so the hairs are still bent.', 26)
P['expl.2'] = page('Two pouches under the loops') + inner(400, 340, 1.4) + bg(40, 430, 250, 120) + B(165, 468, 'Each pouch has|a layer of tiny|white crystals.', 24) + ln(290, 460, 400, 388) + ln(290, 500, 450, 446) + B(660, 130, 'three loops', 26) + ln(584, 130, 460, 176) + B(720, 340, 'the part|that hears', 25) + ln(690, 384, 644, 432)
P['expl.2.0'] = P['term.3'] = page('Crystals, jelly and hairs, close up') + crystals(205, 290) + crystals(585, 290, 22, 34) + arr(205, 130, 205, 222, INK, 5) + B(205, 112, 'down', 24) + arr(585, 130, 585, 222, INK, 5) + B(585, 112, 'down', 24) \
    + B(60, 220, 'crystals', 24) + ln(70, 230, 96, 262) + B(205, 424, 'jelly with hairs in it,|and cells under it', 24) + ln(150, 400, 140, 330) + B(205, 530, 'Head straight:|the hairs are straight', 25) + B(585, 530, 'Head tilted: the crystals|slide, and the hairs bend', 25)
def knob(x, a, s):
    px, py = pol(x, 290, 62, a); return circ(x, 290, 84, WHITE) + ''.join(ln(*[round(v) for v in pol(x, 290, 96, d)], *[round(v) for v in pol(x, 290, 106, d)]) for d in range(-120, 121, 40)) + ln(x, 290, round(px), round(py), RED, 9) + dot(x, 290, 9) + B(x, 440, s, 28)
P['expl.3'] = P['term.8'] = page('Eyes shut: the brain listens more to the others') + knob(150, -120, 'eyes') + knob(400, 90, 'inner ears') + knob(650, 90, 'feet and legs') + B(150, 180, 'off', 25, RED) + B(400, 180, 'turned up', 25, GREEN) + B(650, 180, 'turned up', 25, GREEN) + B(400, 530, 'This is only a way to picture it. There are no real knobs.', 24)
def four(ticks=True, y=360):
    b = ''
    for i, (e, bl, t) in enumerate((('open', 0, 'A'), ('shut', 0, 'B'), ('open', 1, 'C'), ('shut', 1, 'D'))):
        x = 105 + i * 197; b += bg(x - 92, 66, 184, y - 20) + ln(x - 90, y, x + 90, y) + (blanket(x, y, 130, 22) if bl else '') + front(x, y - (22 if bl else 0), .92, e, 'one') + B(x - 70, 102, t, 30, RED)
        if ticks:
            for k, (n, ok) in enumerate((('eyes', e == 'open'), ('inner ears', True), ('feet', not bl))): b += B(x - 52, 434 + k * 40, n, 24, INK, 'start') + (tick if ok else cross)(x - 72, 426 + k * 40, .8)
    return b
P['expl.3.0'] = page('Which helpers are still clear?') + four() + B(105, 574, 'open, floor', 24) + B(302, 574, 'shut, floor', 24) + B(499, 574, 'open, blanket', 24) + B(696, 574, 'shut, blanket', 24)
P['setup.e1.0'] = page('The four tests') + four(False, 400) + B(105, 482, 'eyes open,|on the floor', 24) + B(302, 482, 'eyes shut,|on the floor', 24) + B(499, 482, 'eyes open,|on a blanket', 24) + B(696, 482, 'eyes shut,|on a blanket', 24) + B(400, 572, 'A grown-up stands beside you every time.', 26)
BOY = dict(long=False, shirt=ORG)
P['expl.4'] = page('What made it harder?') + floor(450) + front(190, 450, 1.25, 'open', 'one', **BOY) + blanket(600, 450, 190, 30) + front(600, 420, 1.25, 'shut', 'one', **BOY) + B(400, 300, '?', 90, RED) + B(190, 510, 'eyes open, on the floor', 26) + B(600, 510, 'eyes shut, on a blanket', 26) + B(400, 570, 'Two things are different, so we can’t tell.', 26)
P['expl.4.0'] = page('A fair test') + sheet(['', 'try 1', 'try 2'], [['which foot', 'left', 'left'], ['arms', 'folded', 'folded'], ['eyes', 'open', 'open'], ['rest before', '1 minute', '1 minute'], ['surface', 'floor', 'blanket']], 110, 76, rh=72, widths=[200, 190, 190]) + f'<rect x="104" y="432" width="592" height="80" rx="10" fill="none" stroke="{RED}" stroke-width="7"/>' + B(400, 560, 'Only the surface is different.', 28, RED)
P['expl.5'] = P['term.4'] = page('Seen from above') + lamp(210, 130) + lamp(590, 130) + tophead(210, 400, 0, 0, 1.25) + dashed([(176, 322), (206, 156)], BLUE, 4) + dashed([(244, 322), (214, 156)], BLUE, 4) + tophead(590, 400, -35, 35, 1.25) + dashed([(530, 360), (586, 156)], BLUE, 4) + dashed([(586, 320), (594, 156)], BLUE, 4) + turn(590, 400, 112, 20, -75, RED, 7) + B(300, 130, 'lamp', 25) + B(680, 130, 'lamp', 25) + B(210, 540, 'She looks at the lamp.', 26) + B(590, 540, 'Her head turns left. Her eyes|turn right and stay on the lamp.', 25) + B(690, 250, 'head turns', 24, RED)
def words(x, y, blur=0):
    b = rect(x, y, 130, 150, '#fff', 4)
    for dx in ((0,) if not blur else (-9, 0, 9)):
        for k in range(4): b += f'<g opacity="{1 if not blur else .35}">' + ''.join(f'<rect x="{x+16+j*36+dx}" y="{y+22+k*32}" width="{26 if (j+k)%2 else 20}" height="10" fill="{INK}"/>' for j in range(3)) + '</g>'
    return b
P['expl.5.0'] = ln(0, 300, 800, 300, INK, 4) + tophead(120, 180, 0, 0, .95) + turn(120, 180, 92, -35, 35, RED, 6) + B(120, 275, 'your head shakes', 24, RED) + words(250, 90) + bg(410, 70, 370, 190, '#e0f2d6') + B(595, 108, 'The loops feel it and turn|your eyes the other way.|The print stays clear.', 24) + tick(595, 225, 1.6) \
    + tophead(120, 470, 0, 0, .95) + B(120, 565, 'head still', 24) + words(250, 375, 1) + arr(300, 350, 256, 350, RED) + arr(330, 350, 376, 350, RED) + B(315, 565, 'the page shakes', 24, RED) + bg(410, 360, 370, 190, '#fbe0da') + B(595, 398, 'The loops feel nothing.|Your eyes chase the page.|The print smears.', 24) + cross(595, 515, 1.5) + B(312, 274, 'page still', 24)
def coach(x, y, w=330, f='#a9482f', n=3): return rect(x, y, w, 150, f, 14) + ''.join(rect(x + 18 + k * (w - 20) / n, y + 30, (w - 20) / n - 26, 58, '#dff0fb', 6) for k in range(n)) + ''.join(circ(x + 50 + k * (w - 100) / 3, y + 158, 17, '#555a6b') for k in range(4))
P['expl.6'] = P['term.10'] = page('The train that didn’t move') + coach(30, 90, 740, '#3f6fa8', 6) + arr(560, 270, 720, 270, RED, 9) + B(400, 300, 'The next train starts to move.', 26, RED) + coach(30, 330, 420, '#a9482f', 3) + front(250, 458, .4, arms=None) + rect(34, 418, 412, 60, '#a9482f', 0).replace('class="o"', '') + B(238, 536, 'Your train is standing still.', 25) \
    + bg(480, 330, 300, 200) + B(630, 368, 'Eyes: we’re moving!', 25, RED) + B(630, 420, 'Inner ears: no change.', 25, GREEN) + B(630, 472, 'Body: we’re still.', 25, GREEN)
P['expl.6.0'] = page('Reading in a car') + path('M60,470 L60,300 Q70,250 150,240 L230,130 Q240,110 280,110 L560,110 Q600,110 620,140 L690,250 Q750,260 750,320 L750,470Z', '#cfe3ef') + circ(190, 480, 48, '#555a6b') + circ(630, 480, 48, '#555a6b') + side(330, 450, 1.05, pose='sit', arm=(66, -140)) + rect(392, 276, 14, 60, '#fff', 2) + poly([(398, 276), (440, 264), (440, 324), (398, 336)], '#fff') + bg(470, 150, 190, 84, '#dff0fb') + B(565, 184, 'Eyes: the page|is still.', 24) + ln(470, 200, 356, 226, BLUE, 4) + bg(70, 150, 200, 84, '#fdeccc') + B(170, 184, 'Inner ears:|we’re turning.', 24) + ln(270, 210, 318, 228, ORG, 4) + B(400, 570, 'The two helpers don’t agree.', 27)
P['expl.6.1'] = page('The sliding room, from the side') + floor(480) + dashed([(560, 480), (560, 120), (150, 120)], '#8f8f98', 4) + cv('M90,476 L90,140 L470,140 L470,476', INK, 12) + side(300, 480, .82, arm=(40, -150), long=False, shirt=ORG, tilt=-14) + arr(640, 290, 490, 290, RED, 10) + B(686, 340, 'The wall slides|to the toddler.', 24, RED) + arr(250, 190, 180, 210, BLUE, 7) + B(150, 250, 'sways|back', 25, BLUE) + B(400, 540, 'The floor stays still. Nobody pushed.', 27) + B(690, 150, 'where the wall|was before', 23, '#6f6f78') + ln(600, 158, 566, 190, '#8f8f98', 3)
P['expl.7'] = page('A light fingertip tells the brain') + floor(520) + wall(560) + side(390, 520, 1.45, 'shut', 'heel', (114, -150)) + bg(30, 110, 250, 150, '#fdeccc') + B(155, 150, 'Fingertip: I feel|a small pull. We’re|swaying to one side!', 24) + arr(545, 276, 452, 160, ORG, 6) + B(690, 300, 'The wall|doesn’t|move.', 26) + B(150, 420, 'eyes shut,|heel to toe', 25)
def tomato(x, y, r=26): return el(x, y, r, r * .9, RED) + poly([(x - 10, y - r * .8), (x, y - r * 1.2), (x + 10, y - r * .8), (x, y - r * .6)], GREEN)
P['expl.7.0'] = page('How hard is the finger pressing?') + poly([(400, 340), (350, 520), (450, 520)], WOOD) + tube('M130,220 L670,450', 16, WOOD) + tomato(150, 190) + front(640, 430, 1, arms='down') + B(170, 400, 'the touch: as hard as|one small tomato presses,|100 grams', 25) + B(430, 110, 'the child: 25 kilograms,|as much as|250 small tomatoes', 25) + B(400, 575, 'So the finger isn’t holding the child up.', 27)
P['term.11'] = page('A light touch') + wall(560, 90, 560) + tube('M60,300 L420,310', 44, SKIN) + tube('M420,310 L540,318', 22, SKIN) + B(300, 230, 'Only the fingertip rests on the wall.', 26) + B(300, 420, 'It presses less than|a small tomato would.', 26)
P['expl.8'] = page('Crystals in the wrong place') + el(250, 400, 170, 90, LIQ) + cv('M250,316 C250,130 640,80 690,250 C710,400 560,470 410,430', INK, 70) + cv('M250,316 C250,130 640,80 690,250 C710,400 560,470 410,430', LIQ, 60) + ''.join(f'<rect x="{150+k*21}" y="{410+(k%2)*6}" width="17" height="17" rx="2" fill="#fff" stroke="{INK}" stroke-width="3"/>' for k in range(10)) + rect(130, 434, 240, 22, '#cdeed6', 4) + ''.join(f'<rect x="{x}" y="{y}" width="17" height="17" rx="2" fill="#fff" stroke="{INK}" stroke-width="3"/>' for x, y in ((560, 130), (586, 146), (610, 140), (634, 166))) + arr(655, 200, 680, 262, RED, 6) + B(250, 540, 'Most crystals lie in their pouch.', 25) + B(478, 245, 'A few have rolled into|a loop. They push the|liquid along.', 25) + ln(560, 218, 584, 168)
def skin(x, y, w, h): return rect(x, y, w, 46, '#c98a60', 0) + rect(x, y + 46, w, h - 46, '#eab08e', 0)
P['expl.9'] = P['term.12'] = page('A slice of skin, seen close up') + skin(80, 120, 640, 330) + cv('M260,190 C250,260 300,330 290,450', BLUE, 9) + ''.join(cv(f'M260,192 L{260+a},{166}', BLUE, 7) for a in (-26, 0, 26)) + cv('M540,260 C530,330 560,390 550,450', RED, 9) + ''.join(cv(f'M540,262 L{540+a},{236}', RED, 7) for a in (-26, 0, 26)) + B(190, 300, 'feels|cold', 27, BLUE) + B(630, 320, 'feels|warm', 27, RED) + B(400, 104, 'outside', 24) + cv('M290,450 C290,520 380,520 420,530 L700,530', BLUE, 7) + cv('M550,450 C550,490 580,505 620,505 L700,505', RED, 7) + arr(690, 518, 770, 518, INK, 6) + B(230, 560, 'nerves, going to the spinal|cord and on to the brain', 24)
def gate(x, op):
    b = f'<rect x="{x}" y="90" width="340" height="170" fill="#dff0fb"/><rect x="{x}" y="260" width="340" height="230" fill="#fbe7c6"/>'
    w = '#c08a5a'
    b += rect(x, 245, 130, 34, w, 2) + rect(x + 210, 245, 130, 34, w, 2)
    b += (rect(x + 128, 238, 42, 48, TEAL, 6) + rect(x + 170, 238, 42, 48, TEAL, 6)) if not op else (rect(x + 112, 238, 28, 48, TEAL, 6) + rect(x + 200, 238, 28, 48, TEAL, 6))
    pts = [(40, 130), (90, 190), (140, 140), (190, 200), (240, 130), (300, 190)] if not op else [(40, 130), (110, 170), (240, 130), (300, 190), (170, 200), (170, 262), (150, 330), (200, 350)]
    for px, py in pts: b += circ(x + px, py, 14, YEL) + B(x + px, py + 9, '+', 24)
    return b
P['expl.9.0'] = P['term.13'] = page('A gate in the wall of a nerve ending') + gate(40, 0) + gate(420, 1) + arr(590, 285, 590, 312, INK, 4) + B(210, 400, 'inside the|nerve ending', 24) + cv('M450,430 h60 l14,-34 l18,58 l14,-24 h60', RED, 6) + arr(610, 430, 730, 430, RED, 6) + B(600, 480, 'a signal starts', 24, RED) + B(210, 530, 'Gate shut: the charged|particles stay outside.', 25) + B(590, 530, 'Gate open:|they rush in.', 25)
def tx(t): return 70 + t * 13.2
P['expl.9.1'] = page('Which gate opens when?') + rect(tx(0), 250, tx(26) - tx(0), 60, '#a9d3f2', 0) + rect(tx(26), 250, tx(43) - tx(26), 60, '#fbd9a0', 0) + rect(tx(43), 250, tx(50) - tx(43), 60, '#ef8a72', 0) + ''.join(ln(tx(t), 310, tx(t), 326) + B(tx(t), 356, str(t), 24) for t in (0, 10, 20, 26, 33, 43, 50)) + B(400, 394, 'temperature of the skin, in degrees Celsius', 24) + B(tx(12), 150, 'cool gate opens:|feels cool', 26, BLUE) + B(tx(33), 150, 'warm gates open:|feels warm', 26, '#b5651d') + B(tx(47) - 4, 200, 'too hot!', 26, RED) + arr(tx(33), 480, tx(33), 372 + 34, INK, 5) + B(tx(33), 516, 'Your skin is often about here.', 25) + B(400, 570, 'The numbers are rough. They differ a little from gate to gate.', 23)
def chilli(x, y): return path(f'M{x-50},{y-16} C{x-20},{y-40} {x+40},{y-10} {x+56},{y+34} C{x+20},{y+22} {x-50},{y+30} {x-50},{y-16}Z', GREEN) + cv(f'M{x-50},{y-8} q-20,-8 -24,-28', GREEN, 8)
def cup(x, y): return rect(x - 34, y - 26, 68, 60, '#f3efe6', 8) + cv(f'M{x+34},{y-12} q28,6 0,32', INK, 6) + cv(f'M{x-14},{y-40} q-10,-14 0,-26 M{x+12},{y-40} q-10,-14 0,-26', RED, 5)
def ice(x, y): return rect(x - 32, y - 28, 64, 60, '#d5effb', 10) + cv(f'M{x-18},{y-12} l20,0', '#fff', 6)
def mint(x, y): return ''.join(f'<g transform="rotate({r} {x} {y+24})">' + path(f'M{x},{y+24} C{x-34},{y-6} {x-16},{y-44} {x},{y-50} C{x+16},{y-44} {x+34},{y-6} {x},{y+24}Z', '#6fbf5a') + ln(x, y + 20, x, y - 38) + '</g>' for r in (-38, 38, 0))
def door(x, y, col): return rect(x - 120, y, 76, 40, '#c08a5a', 2) + rect(x + 44, y, 76, 40, '#c08a5a', 2) + rect(x - 52, y - 8, 24, 56, col, 6) + rect(x + 28, y - 8, 24, 56, col, 6)
P['expl.10.0'] = page('The same gate, opened by two things') + ln(400, 80, 400, 540, '#b9a98a', 3) + cup(120, 170) + chilli(290, 170) + B(120, 240, 'too hot', 25) + B(290, 240, 'chilli', 25) + arr(130, 262, 180, 320, INK, 5) + arr(280, 262, 230, 320, INK, 5) + door(205, 340, RED) + arr(205, 390, 205, 460, RED, 7) + B(205, 500, 'The brain says: hot!', 27, RED) + ice(520, 170) + mint(690, 170) + B(520, 240, 'cold', 25) + B(690, 240, 'mint', 25) + arr(530, 262, 580, 320, INK, 5) + arr(680, 262, 630, 320, INK, 5) + door(605, 340, BLUE) + arr(605, 390, 605, 460, BLUE, 7) + B(605, 500, 'The brain says: cool!', 27, BLUE) + B(400, 570, 'The chilli and the mint don’t change the temperature.', 25)
def hand(x, y, s=1): return g(''.join(tube(f'M{a},-20 L{a*1.25},{-h}', 20, SKIN) for a, h in ((-36, 86), (-12, 104), (12, 98), (36, 78))) + tube('M-44,30 L-78,-14', 20, SKIN) + rect(-50, -30, 100, 100, SKIN, 22) + rect(-32, 60, 64, 110, SKIN, 10), x, y, s)
def bowl(x, y, w=130): return path(f'M{x-w},{y} Q{x-w*.9},{y+w*1.05} {x},{y+w*1.1} Q{x+w*.9},{y+w*1.05} {x+w},{y}Z', '#dfe3ee') + el(x, y, w, w*.2, LIQ)
P['expl.11'] = page('Same water: one fingertip, or a whole hand') + bowl(200, 330) + bowl(590, 330, 150) + tube('M200,110 L200,330', 30, SKIN) + ''.join(dot(x, y, 5, RED) for x, y in ((196, 326), (205, 334), (192, 340))) + f'<g transform="rotate(180 590 290)">{hand(590, 290, 1.0)}</g>' + ''.join(dot(540 + (k * 37) % 100, 250 + (k * 53) % 130, 5, RED) for k in range(26)) + B(200, 530, '38 degrees', 26) + B(590, 530, '38 degrees', 26) + B(400, 570, 'Each red dot stands for warm nerve endings that are sending.', 24)
P['expl.12'] = P['term.14'] = page('Deep inside: about 37 degrees, every day') + f'<rect x="0" y="70" width="400" height="530" fill="#fdeccc"/><rect x="400" y="70" width="400" height="530" fill="#dff0fb"/>' + ''.join(front(x, 520, 1.38, arms='down', eyes='open') + el(x, 325, 30, 48, '#f2604a') + B(x, 335, '37', 30, '#fff').replace('stroke:#fff6e0', '') for x in (200, 600)) + drop(266, 190, .7) + drop(132, 196, .7) + drop(274, 250, .6) + cv('M510,260 q-12,12 0,24 q12,12 0,24 M690,260 q12,12 0,24 q-12,12 0,24', BLUE, 5) + B(200, 110, '42 degrees outside', 26, RED) + B(600, 110, '5 degrees outside', 26, BLUE) + B(200, 566, 'sweating', 26) + B(600, 566, 'shivering', 26)
def ring(t, a, b2, c, e, col): return page(t) + bg(270, 80, 260, 100) + B(400, 120, a, 24) + bg(530, 240, 250, 110) + B(655, 282, b2, 24) + bg(225, 430, 350, 110, col) + B(400, 472, c, 24) + bg(20, 240, 250, 110) + B(145, 282, e, 24) + arr(534, 150, 620, 232, INK, 7) + arr(650, 356, 582, 440, INK, 7) + arr(222, 450, 160, 358, INK, 7) + arr(170, 232, 262, 150, INK, 7) + B(400, 300, 'round and|round', 25, '#6f6f78')
P['expl.12.0'] = P['term.15'] = ring('When you’re too warm', 'Sensors feel:|you’re too warm', 'The brain compares|with about 37', 'You sweat, and the vessels|near your skin get wider', 'You cool down', '#fbd9cf')
P['expl.12.1'] = ring('When you’re too cool', 'Sensors feel:|you’re too cool', 'The brain compares|with about 37', 'You shiver, and the vessels|near your skin get narrower', 'You warm up', '#cfe6f7')
def foot(x, y, s=1): return g(path('M-34,-230 L40,-230 C40,-120 44,-70 60,-52 C110,-44 176,-34 190,-14 C196,6 180,14 160,14 L-20,14 C-50,12 -44,-40 -36,-90Z', SKIN) + cv('M176,-22 q12,4 12,16', INK, 3), x, y, s)
P['expl.13'] = page('One bump, two pains') + floor(500) + rect(470, 120, 60, 380, WOOD, 4) + foot(270, 486, 1) + poly([(462, 440), (486, 420), (480, 448), (508, 452), (484, 466), (492, 492), (466, 474)], YEL) + B(500, 100, 'leg of the bed', 24) + bg(560, 170, 230, 100, '#fbd9cf') + B(675, 210, 'first: a sharp jab', 24) + B(675, 246, 'in the toe', 24) + bg(560, 300, 230, 130, '#dfe3ee') + B(675, 338, 'about a second|later: a dull throb|in the whole foot', 24)
P['expl.13.0'] = P['term.16'] = page('Both signals start at the same moment') + g(brain(), 400, 130, .42) + B(560, 120, 'brain', 26) + path('M330,190 L470,190 L452,480 C500,486 560,500 560,530 L340,530 Z', SKIN) + cv('M530,514 C440,500 380,480 376,200', WHITE, 14) + cv('M530,514 C440,500 380,480 376,200', RED, 6) + cv('M530,522 C460,514 430,496 426,470', BLUE, 5) + cv('M426,470 L432,200', '#9fb9cf', 3) + arr(376, 230, 376, 180, RED, 7) + dot(426, 462, 10, BLUE) + bg(30, 230, 260, 140, '#fbd9cf') + B(160, 268, 'Fast: nerve with a|coat. It has reached|the brain.', 24) + ln(290, 300, 368, 300, RED, 4) + bg(510, 290, 275, 140, '#dff0fb') + B(648, 328, 'Slow: nerve with no|coat. It has only got|as far as the ankle.', 24) + ln(512, 430, 438, 462, BLUE, 4) + B(630, 560, 'the stubbed toe', 25) + B(190, 560, 'Not to scale', 23)
P['expl.13.1'] = page('Why rubbing helps') + tube('M60,470 L250,420 L330,250', 54, SKIN) + circ(252, 424, 20, '#e0705a') + tube('M120,590 L220,500', 40, SKIN2) + el(236, 470, 42, 24, SKIN2, -35) + turn(236, 462, 74, 200, 265, INK, 5) + B(90, 380, 'bumped|elbow', 25) + rect(500, 90, 76, 450, '#f3d9b0', 30) + B(680, 420, 'spinal cord', 26) + ln(600, 412, 580, 412) + ''.join(arr(300, 400 + k * 15, 492, 300 + k * 15, GREEN, 5) for k in (-1, 0, 1, 2)) + ''.join(arr(290, 470 + k * 16, 492, 420 + k * 16, RED, 5) for k in (0, 1, 2)) + B(410, 185, 'touch signals', 25, GREEN) + B(400, 540, 'pain signals', 25, RED) + arr(538, 280, 538, 110, RED, 5) + B(690, 140, 'to the brain: only|some of the|pain signals', 25)
P['expl.15.0'] = page('One way to see it') + g(brain(), 400, 300, .75) + bg(20, 90, 230, 84, '#fbd9cf') + B(135, 126, 'signals from|the nerve endings', 23) + arr(252, 160, 310, 226, INK, 6) + bg(20, 400, 230, 84) + B(135, 450, 'attention', 25) + arr(252, 424, 312, 372, INK, 6) + bg(290, 480, 220, 74) + B(400, 526, 'fear or trust', 25) + arr(400, 476, 400, 392, INK, 6) + bg(290, 76, 220, 74) + B(400, 122, 'memory', 25) + arr(400, 154, 400, 210, INK, 6) + arr(522, 300, 610, 300, RED, 10) + B(690, 312, 'pain', 40, RED)
P['expl.15'] = page('Is the pain in the toe, or in the brain?') + front(400, 560, 1.75, arms='down', long=True) + dot(440, 548, 11, RED) + g(brain(), 400, 146, .2) + B(160, 200, 'here, in|the brain?', 30) + arr(250, 196, 350, 156, INK, 6) + B(680, 470, 'or here,|in the toe?', 30) + arr(560, 490, 462, 540, INK, 6)
def fly(x, y, s=1, h=True):
    b = ''.join(line([(sx * 14, yy), (sx * 64, yy + d), (sx * 92, yy + d * 2.1)], 4) for sx in (-1, 1) for yy, d in ((-40, -26), (-18, 6), (0, 34)))
    b += ''.join(f'<g transform="rotate({sx*-38} {sx*18} -34)">' + path(f'M{sx*18},-34 C{sx*30},20 {sx*50},120 {sx*22},150 C{sx*-4},140 {sx*6},20 {sx*18},-34Z', '#dbeefb') + '</g>' for sx in (-1, 1))
    b += el(0, 66, 30, 56, '#7a6552') + ''.join(cv(f'M{-27},{k} Q0,{k+10} 27,{k}', INK, 3) for k in (46, 70, 92)) + el(0, -22, 32, 40, '#5d5348') + el(0, -76, 30, 22, '#5d5348') + el(-20, -78, 13, 17, '#a63a2a') + el(20, -78, 13, 17, '#a63a2a')
    if h: b += ''.join(ln(sx * 24, 8, sx * 52, 26, INK, 5) + circ(sx * 56, 29, 9, ORG) for sx in (-1, 1))
    return g(b, x, y, s)
P['expl.17'] = P['term.18'] = page('A fly from above') + fly(400, 270, 1.75) + B(690, 505, 'two halteres,|right behind|the wings', 26, '#b5651d') + ln(600, 490, 508, 334, ORG, 4) + cv('M596,520 C480,590 250,500 296,336', ORG, 4) + B(90, 530, 'two wings', 26) + ln(110, 498, 222, 400) + ln(160, 510, 570, 400) 
P['ws.ws-core.9'] = fly(400, 270, 1.75) + ''.join(circ(x, y, 24, YEL) + B(x, y + 10, n, 28) for x, y, n in ((90, 440, '1'), (700, 440, '2'), (700, 130, '3'))) + ln(114, 434, 222, 400) + ln(678, 430, 512, 328) + ln(676, 130, 540, 128) + ''.join(ln(x, y, x + 130, y, INK, 3) for x, y in ((40, 530), (640, 530), (640, 210)))
def halt(x, push=0):
    b = cv(f'M{x-120},420 Q{x},380 {x+120},420 L{x+120},480 L{x-120},480Z', INK, 4).replace('fill="none"', 'fill="#5d5348"')
    b += cv(f'M{x},408 Q{x+push*.3},330 {x+push},240', INK, 20) + cv(f'M{x},408 Q{x+push*.3},330 {x+push},240', ORG, 12) + circ(x + push, 222, 30, ORG) + dot(x - 14, 410, 7, YEL) + dot(x + 14, 410, 7, YEL)
    return b
P['expl.17.0'] = page('One haltere, very much enlarged') + halt(400) + cv('M520,150 L520,290', BLUE, 6) + arr(520, 230, 520, 130, BLUE, 7) + arr(520, 220, 520, 316, BLUE, 7) + B(650, 220, 'up and down,|about 200 times|a second', 25, BLUE) + B(230, 230, 'knob', 26) + ln(270, 222, 364, 222) + B(200, 380, 'sensors at|the bottom', 25) + ln(280, 400, 380, 410) + B(400, 540, 'the fly’s body', 26)
P['expl.17.1'] = page('When the fly’s body turns') + halt(400, 70) + dashed([(400, 400), (400, 240)], '#8f8f98', 4) + turn(400, 470, 190, -50, -85, RED, 8) + B(130, 300, 'the body|turns', 27, RED) + arr(530, 222, 620, 222, BLUE, 9) + B(650, 290, 'the stalk is pushed|to the side', 25, BLUE) + B(655, 400, 'the sensors feel it', 25) + ln(520, 400, 428, 410) + B(400, 540, 'the fly’s body', 26)
def rat(x, y, s=1): return g(cv('M60,20 C110,30 120,-10 150,6', INK, 9) + cv('M60,20 C110,30 120,-10 150,6', '#e79a86', 4) + el(10, 0, 62, 36, '#f09a6a') + el(-54, 4, 32, 24, '#f09a6a') + circ(-40, -22, 14, '#f4b79a') + dot(-62, -2, 4) + line([(-20, 34), (-20, 46)], 5) + line([(36, 32), (36, 46)], 5), x, y, s)
def viper(lab=True):
    b = path('M0,200 L120,210 C160,130 300,110 400,150 C470,176 500,220 500,250 C500,280 470,292 430,296 C330,308 190,330 120,300 L0,320Z', '#7f9a4a') + cv('M498,262 C400,262 300,280 190,262', INK, 5) + ''.join(cv(f'M{150+k*40},{170+(k%2)*24} q16,-12 32,0', '#5c7434', 4) for k in range(5))
    return b + circ(366, 196, 24, YEL) + el(366, 196, 5, 20, INK) + el(424, 222, 15, 11, '#2a1d18') + dot(474, 224, 6)
P['expl.18'] = page('A pit viper and a rat in the dark') + f'<rect x="0" y="70" width="800" height="530" fill="#3d4463"/>' + g(viper(), 0, 90, 1) + rat(660, 400, .85) + ''.join(turn(620, 390, r, -75, -35, ORG, 5) for r in (70, 100, 130)) + bg(290, 92, 110, 48) + B(345, 126, 'eye', 26) + ln(356, 140, 364, 262, '#fff') + bg(440, 92, 150, 48) + B(515, 126, 'heat pit', 26) + ln(500, 140, 430, 300, '#fff') + bg(630, 180, 130, 48) + B(695, 214, 'nostril', 26) + ln(630, 214, 480, 312, '#fff') + bg(60, 470, 440, 90) + B(280, 506, 'The heat from the rat warms|the thin skin in the pit.', 25)
P['ws.ws-stretch.12'] = g(viper(), 60, 140, 1.15) + ''.join(circ(x, y, 24, YEL) + B(x, y + 10, n, 28) for x, y, n in ((380, 90, '1'), (560, 90, '2'), (730, 240, '3'))) + ln(386, 114, 474, 340) + ln(560, 114, 548, 388) + ln(714, 260, 612, 394) + ''.join(ln(x, y, x + 105, y) for x, y in ((235, 110), (600, 110), (676, 330)))
P['expl.18.1'] = P['term.19'] = page('A python’s lips') + path('M0,220 C160,150 360,130 520,180 C640,214 700,270 700,310 C700,350 640,372 560,380 C380,400 160,410 0,430Z', '#b98d52') + cv('M698,330 C560,330 380,350 180,340', INK, 5) + ''.join(el(300 + k * 54, 300 + (k > 5) * 4 - k * 2, 11, 15, '#2a1d18') for k in range(7)) + circ(440, 220, 30, YEL) + el(440, 220, 6, 25, INK) + dot(652, 262, 7) + path('M40,230 C140,190 220,190 300,210 C220,250 120,270 40,290Z', '#7c5730') + B(430, 470, 'a row of small heat pits|along the lips', 27) + ln(430, 440, 462, 318) + B(440, 130, 'eye', 26) + ln(440, 140, 440, 188) + B(730, 220, 'nostril', 24) + ln(700, 228, 660, 256)
def fish(x, y, s=1): return g(poly([(170, 0), (250, -70), (236, 0), (250, 70)], '#9db4c4') + el(0, 0, 190, 84, '#9db4c4') + path('M-50,-80 Q20,-134 90,-72', '#7f98ab') + path('M-20,20 q50,50 70,14', '#7f98ab') + circ(-136, -16, 16, '#fff') + dot(-138, -16, 7) + cv('M-92,-60 Q-64,0 -92,62', INK, 4) + cv('M-188,14 q16,6 30,2', INK, 4), x, y, s)
def stone(x, y, r=1, n=7): return ''.join(el(x - 8 * r * k / n, y, (150 - k * 20) * r, (100 - k * 13.5) * r, '#f7edd2' if k % 2 else '#e6cf9c') for k in range(n))
P['expl.19'] = page('Where the ear stones are') + fish(270, 260, 1.15) + el(156, 226, 15, 10, '#fff') + bg(480, 330, 290, 240) + el(625, 420, 90, 54, '#fffaf0') + cv('M556,410 Q625,390 694,430', '#b9a98a', 4) + B(625, 510, 'one ear stone,|much bigger than real', 24) + B(190, 480, 'The stones are inside the|head, behind the eye.', 25) + ln(160, 446, 156, 240)
P['expl.19.0'] = P['term.20'] = page('A thin slice of an ear stone') + stone(400, 290, 1.5) + B(140, 520, 'the middle:|the oldest part', 25) + ln(190, 490, 384, 300) + B(600, 540, 'the edge: the newest layer', 25) + ln(630, 510, 600, 350) + B(400, 84, 'Count the layers, and you know the age.', 25)
P['hook'] = floor(470) + B(200, 50, 'eyes open', 30) + B(600, 50, 'eyes shut', 30) + ln(400, 20, 400, 580, '#b9a98a', 3) + front(150, 470, 1.25, 'open', 'one') + front(320, 470, 1.45, arms='catch', shirt='#d9718f', skin=SKIN2) + front(545, 470, 1.25, 'shut', 'one', tilt=8) + front(715, 470, 1.45, arms='catch', shirt='#d9718f', skin=SKIN2) + cv('M478,190 q-14,20 0,40 M462,180 q-18,30 0,60', RED, 5) + B(150, 530, 'steady', 27) + B(545, 530, 'she wobbles', 27)
P['summary'] = floor(500) + front(300, 500, 1.6, 'shut', 'one') + front(530, 500, 1.75, arms='catch', shirt='#d9718f', skin=SKIN2) + B(110, 90, 'How do you|stay up?', 32)
P['term.5'] = page('The eyes flick by themselves') + ''.join(path(f'M{x-120},250 Q{x},150 {x+120},250 Q{x},340 {x-120},250Z', '#fff') + circ(x - 30, 248, 46, '#6b4a33') + dot(x - 30, 248, 20) for x in (230, 570)) + arr(400, 410, 220, 410, BLUE, 5) + B(310, 455, 'a slow slide', 26, BLUE) + arr(440, 410, 640, 410, RED, 10) + B(550, 455, 'a quick flick back', 26, RED) + B(400, 540, 'again and again, for a few seconds after spinning', 25)
P['term.6'] = page('Sensors in your foot and leg') + foot(330, 500, 1.6) + ''.join(dot(x, y, 9, YEL) + circ(x, y, 9, YEL) for x, y in ((310, 512), (400, 514), (490, 514), (570, 512), (320, 430), (350, 410), (310, 220), (350, 240), (326, 300))) + B(140, 250, 'in the|muscles', 26) + ln(190, 240, 300, 226) + B(150, 420, 'in the joint', 26) + ln(224, 412, 312, 428) + B(680, 420, 'in the skin|of the sole', 26) + ln(660, 456, 580, 508)
P['term.7'] = page('A standing body is always swaying a little') + floor(510) + ''.join(front(x, 510, 1.35, arms='down', tilt=t) + dashed([(x, 120), (x, 505)], BLUE, 4) + B(x, 560, s, 25) for x, t, s in ((150, -6, 'a little left'), (400, 0, 'straight'), (650, 6, 'a little right'))) + B(400, 92, 'Drawn bigger than it is. Usually you can hardly see it.', 23)

# ---- steps
ADULT = dict(shirt='#d9718f', skin=SKIN2, trousers='#4a4f6a')
P['setup.e1.1'] = page('Practise the pose once') + floor(470) + front(300, 470, 1.35, 'open', 'one') + front(500, 470, 1.55, arms='catch', **ADULT) + blanket(110, 500, 180, 36) + B(110, 540, 'blanket, folded|5 cm thick', 24) + B(130, 200, 'arms|folded', 25) + ln(170, 214, 250, 280) + B(420, 540, 'the other foot a hand’s|width off the floor', 24) + B(680, 200, 'a grown-up,|ready to|catch', 25)
def order(seq, t): return page(t) + ''.join(bg(25 + i * 195, 130, 165, 330) + B(107 + i * 195, 180, q, 44, RED) + (blanket(107 + i * 195, 430, 130, 20) if q in 'CD' else ln(45 + i * 195, 430, 170 + i * 195, 430)) + front(107 + i * 195, 430 - (20 if q in 'CD' else 0), .78, 'shut' if q in 'BD' else 'open', 'one') + (arr(186 + i * 195, 295, 222 + i * 195, 295, INK, 5) if i < 3 else '') for i, q in enumerate(seq)) + phone(90, 530) + B(440, 520, 'Up to 30 seconds each.|Rest for one minute after every try.', 26)
P['setup.e1.2'] = order('ABCD', 'Round 1'); P['setup.e1.3'] = order('DCBA', 'Round 2: in the opposite order')
def squares(rows, note, x=125, n=30, c=20, gap=46): return page('Colour one row for each test') + bg(40, 80, 720, 400) + grid(x, 130, rows, n, c, gap) + B(400, 530, note, 27)
P['setup.e1.4'] = squares('ABCD', 'one square = one second')
P['setup.e1.5'] = page('Which helpers were still clear?') + floor(520) + front(190, 520, 1.5, arms='down') + ''.join(bg(390, 110 + k * 120, 370, 96) + B(430, 168 + k * 120, n, 27, INK, 'start') + B(720, 172 + k * 120, '?', 44, RED) for k, n in enumerate(('your eyes', 'your inner ears', 'your feet')))
def read3(x, top, mode):
    b = tophead(x, top + 150, 0, 0, .8) + rect(x - 62, top + 26, 124, 14, '#fff', 2)
    if mode == 'head': b += turn(x, top + 150, 82, 60, 110, RED, 6) + turn(x, top + 150, 82, -60, -110, RED, 6)
    if mode == 'page': b += arr(x + 72, top + 33, x + 112, top + 33, RED, 6) + arr(x - 72, top + 33, x - 112, top + 33, RED, 6)
    return b
P['setup.e2.0'] = page('Three ways to read, seen from above') + ''.join(bg(15 + i * 262, 90, 246, 380) + read3(138 + i * 262, 150, m) + B(138 + i * 262, 128, f'Test {i+1}', 27) + B(138 + i * 262, 410, s, 24) for i, (m, s) in enumerate((('', 'nothing moves'), ('head', 'your head|shakes'), ('page', 'the page|shakes')))) + B(400, 530, 'The white bar is the page, seen from its edge.', 24)
def readside(x, y, t):
    b = chair(x, y, .9) + side(x, y, .9, pose='sit', arm=(40, -84), long=False) + side(x + 285, y, 1.02, arm=(78, -190), flip=-1, **ADULT) + rect(x + 190, y - 245, 16, 96, '#fff', 2)
    if t == 2: b += turn(x - 4, y - 205, 52, -40, 40, RED, 6)
    else: b += arr(x + 168, y - 262, x + 132, y - 262, RED, 6) + arr(x + 222, y - 262, x + 258, y - 262, RED, 6)
    return b
P['setup.e2.3'] = ln(400, 70, 400, 560, '#b9a98a', 3) + floor(450) + readside(60, 450, 2) + readside(455, 450, 3) + B(200, 50, 'Test 2', 30) + B(600, 50, 'Test 3', 30) + B(200, 500, 'Your head shakes.|The page is still.', 25) + B(600, 500, 'Your head is still. The page|shakes 5 cm to each side.', 25) + B(400, 585, 'two shakes in every second, 10 seconds', 24)
P['setup.e2.4'] = squares(['nothing moves', 'head shakes', 'page shakes'], 'one square = one word you read right', 250, 16, 29, 60)
def palm(x, y, cube=True): return tube(f'M{x-150},{y+26} L{x-40},{y+14}', 34, SKIN) + path(f'M{x-50},{y} Q{x+20},{y+50} {x+90},{y+2} L{x+80},{y+26} Q{x+20},{y+66} {x-50},{y+40}Z', SKIN) + (rect(x - 14, y - 40, 62, 56, '#f6cfd8', 12) + cv(f'M{x-2},{y-14} q20,-12 38,0', '#c98a9a', 3) if cube else '')
P['setup.e3.1'] = page('Practise before you hold any ice') + ln(400, 80, 400, 560, '#b9a98a', 3) + side(200, 520, 1.2, arm=None) + bg(70, 90, 250, 80) + B(195, 142, '50, 48, 46 …', 32) + rect(480, 130, 240, 150, '#f6cfd8', 4) + ice(600, 200) + arr(600, 300, 600, 350, INK, 6) + rect(550, 370, 100, 90, '#f6cfd8', 14) + cv('M566,400 q34,-16 68,0', '#c98a9a', 3) + B(600, 510, 'one layer of thin cloth|between ice and skin', 25)
def tries(t, a, c): 
    def one(x, k, n): return bg(x, 90, 330, 330) + B(x + 165, 130, f'Try {n}: {k}', 29, RED) + palm(x + 160, 330) + (el(x + 90, 210, 34, 20, '#fff') + circ(x + 96, 212, 13, '#6b4a33') + dashed([(x + 110, 226), (x + 168, 284)], BLUE, 4) + B(x + 220, 212, 'look at the ice', 24) if k == 'watch' else bg(x + 50, 170, 230, 70, '#fff') + B(x + 165, 216, '50, 48, 46 …', 30))
    return page(t) + one(30, a, c[0]) + one(440, 'count' if a == 'watch' else 'watch', c[1]) + arr(366, 250, 434, 250, INK, 7) + phone(110, 510, '0:20') + B(450, 480, '20 seconds each time. Put it down|sooner whenever you want.|Rest for three minutes after each try.', 25)
P['setup.e3.2'] = tries('The first two tries', 'watch', (1, 2)); P['setup.e3.3'] = tries('The last two tries', 'count', (3, 4))
P['setup.e3.4'] = page('Add your numbers') + ''.join(B(60, y + 50, s, 30, INK, 'start') + ''.join(rect(x, y, 90, 74, '#fff', 8) for x in (230, 400, 600)) + B(360, y + 50, '+', 40) + B(545, y + 50, '=', 40) for y, s in ((150, 'watch'), (320, 'count'))) + B(400, 500, 'Write your numbers in the boxes. Which sum is bigger?', 26)
def umb(x, y, s=1): return g(tube('M0,-60 L0,190', 7, WOOD) + path('M-210,40 Q-190,-90 0,-96 Q190,-90 210,40 Q170,16 126,40 Q84,16 42,40 Q0,16 -42,40 Q-84,16 -126,40 Q-170,16 -210,40Z', '#4f86c6') + ''.join(ln(0, -94, a, 36, '#fff', 3) for a in (-126, -42, 42, 126)), x, y, s)
def under(sit, st): return floor(520) + chair(440, 520, 1.15) + side(440, 520, 1.15, pose='sit', arm=(20, -94), look=-38, **sit) + umb(360, 190, 1) + side(270, 520, 1.3 if st is ADULT else 1.25, arm=(66, -150), **st) + turn(360, 100, 90, 50, -50, RED, 7) + B(640, 360, 'Hold the seat|and look up.', 27)
KID = dict(shirt='#3fa79a')
P['setup.a1.1'] = under(KID, ADULT) + B(590, 76, 'one turn in about|4 seconds', 25, RED); P['setup.a1.2'] = under(ADULT, KID) + B(620, 76, 'Now you turn it slowly.', 25, RED)
def table(x, y, w=200, h=150): return rect(x, y, w, 16, WOOD, 4) + rect(x + 14, y + 16, 14, h - 16, WOOD, 2) + rect(x + w - 28, y + 16, 14, h - 16, WOOD, 2)
def scale(x, y, t=''): return rect(x - 52, y - 34, 104, 34, STEEL, 5) + rect(x - 60, y - 44, 120, 12, '#e9ecf3', 4) + rect(x - 34, y - 27, 68, 22, '#dff3d0', 3) + B(x, y - 8, t, 20)
def heel(arm, hard): return floor(520) + side(230, 520, 1.5, arm=(70, -150), **ADULT) + side(430, 520, 1.25, 'shut', 'heel', arm) + table(510, 360, 240, 160) + scale(630, 360) + B(430, 570, 'heel to toe, eyes shut', 26)
P['setup.a2.1'] = heel((136, -174), 0) + B(620, 220, 'one fingertip,|under 100 grams', 26) + B(400, 50, 'First with no touch. Then with a light touch.', 28)
P['setup.a2.2'] = heel((96, -134), 1) + arr(560, 250, 560, 330, RED, 9) + B(650, 240, 'press hard|with your|whole hand', 26) + B(400, 50, 'Now a hard push', 30)
P['setup.a2.3'] = page('Add the two times in each row') + sheet(['', 'try 1', 'try 2', 'together'], [['no touch'], ['light touch'], ['hard push']], 60, 110, rh=90, widths=[210, 150, 150, 170]) + B(400, 530, 'How big are the differences?', 27)
P['setup.a3.1'] = page('Three dips, 5 seconds each') + ''.join(B(x, 110, t, 26) for x, t in ((130, '1. fingertip'), (370, '2. whole hand'), (640, '3. both hands'))) + bowl(130, 360, 90) + tube('M130,170 L130,362', 24, SKIN) + bowl(370, 360, 110) + f'<g transform="rotate(180 370 330)">{hand(370, 330, .8)}</g>' + el(370, 360, 108, 24, LIQ).replace('/>', ' opacity=".45"/>') + bowl(562, 360, 72) + bowl(716, 360, 72) + ''.join(f'<g transform="rotate(180 {x} 335)">{hand(x, 335, .6)}</g>' + el(x, 360, 70, 15, LIQ).replace('/>', ' opacity=".45"/>') for x in (562, 716)) + B(400, 575, 'Dry your hand and wait one minute after each dip.', 25)
P['setup.a3.2'] = page('Compare your numbers') + sheet(['', 'round 1', 'round 2'], [['fingertip'], ['one hand'], ['both hands']], 110, 90, rh=82, widths=[220, 180, 180]) + ln(90, 480, 710, 480, INK, 5) + ''.join(ln(90 + k * 62, 468, 90 + k * 62, 492) + B(90 + k * 62, 524, str(k), 24) for k in range(11)) + B(150, 570, 'not warm at all', 24) + B(640, 570, 'as warm as I’d like it', 24)
P['setup.a4.0'] = page('Sit still and feel') + floor(520) + chair(330, 520, 1.5) + side(330, 520, 1.5, 'shut', 'sit', (56, -106)) + phone(640, 260, '1:00', 1.6) + B(640, 390, 'one minute', 26) + B(560, 570, 'hands on your knees, eyes shut', 25)
P['setup.a4.3'] = page('How far apart are your two numbers?') + sheet(['', 'felt|inside', 'at the|wrist', 'difference'], [['sitting still'], ['after the jumps']], 50, 130, rh=110, widths=[220, 150, 150, 180]) + B(400, 530, 'Difference: the bigger number minus the smaller one', 25)
def tumbler(x, y, s=1, paper=False, q='', lab=''): return g(path('M-46,-130 L46,-130 L36,0 L-36,0Z', STEEL if not paper else '#fbf7ea') + el(0, -130, 46, 11, '#eef1f6') + (cv('M14,-116 L10,-4', '#b9b09a', 3) if paper else cv('M-28,-112 L-22,-16', '#fff', 6)), x, y, s) + (B(x, y - 52 * s, q, 44, RED) if q else '') + (B(x, y + 46, lab, 26) if lab else '')
P['setup.a6.0'] = page('One of these will be warm') + floor(420) + ''.join(tumbler(x, 420, 1.5, q='?') for x in (190, 400, 610)) + B(400, 510, 'Could you find it with your eyes shut,|without touching?', 28)
P['setup.a6.1'] = page('Fill them, and wrap each one in paper') + floor(420) + ''.join(tumbler(x, 420, 1.5, True) for x in (190, 400, 610)) + B(190, 470, 'warm water,|about 40 degrees', 25) + B(400, 470, 'tap water', 25) + B(610, 470, 'tap water', 25) + B(400, 180, 'one sheet of paper around each', 25) + B(400, 570, 'Leave a hand’s width between them.', 25)
def cheek(t): return floor(450) + ''.join(tumbler(x, 450, 1.2, True) for x in (430, 560, 690)) + g(side(0, 0, 1.25, 'shut', arm=None, blind=True, tilt=16), 222, 560) + rect(0, 452, 800, 150, FLOOR, 0) + ln(0, 450, 800, 450, INK, 4) + t
P['setup.a6.2'] = cheek(B(400, 50, 'Hold your cheek close, but don’t touch', 30) + B(430, 220, 'about 2 cm', 26, RED) + arr(420, 232, 360, 306, RED, 5) + B(400, 520, 'Three seconds at each tumbler. Then point.', 27))
P['setup.a6.3'] = page('How many ticks?') + ''.join(rect(95 + (k % 6) * 105, 110 + (k // 6) * 130, 80, 80, '#fff', 8) + B(135 + (k % 6) * 105, 222 + (k // 6) * 130, str(k + 1), 24) for k in range(12)) + B(400, 440, 'By luck alone you’d be right about 4 times out of 12.', 27) + B(400, 500, 'How many did you get?', 30, RED)
P['setup.g1.0'] = page('20 cards, and four tokens for each player') + ''.join(rect(330 + k * 5, 90 + k * 5, 150, 190, '#fff', 10) for k in range(4)) + B(420, 190, 'moment|on top', 26) + ''.join(circ(110 + i * 193, 400, 74, c) + B(110 + i * 193, 400 - 10 * s.count('|') + 8, s, 24) for i, (s, c) in enumerate((('EYES', '#dff0fb'), ('INNER|EARS', '#fdeccc'), ('FEET|AND LEGS', '#e0f2d6'), ('NOBODY|IS FOOLED', '#f4dcec'))))
P['setup.g1.3'] = page('The last five cards') + ''.join(rect(40 + k * 62, 170 + k * 8, 110, 150, '#fff', 10) for k in range(5)) + B(250, 420, 'five more cards', 26) + sheet(['player', 'points'], [[''], [''], ['']], 470, 130, rh=80, widths=[160, 130]) + B(400, 530, 'Add up your points.', 28)
P['setup.g1.4'] = P['expl.6.0'].split('<path class="o" d="M60,470')[0].replace('Reading in a car', 'Which two helpers disagree?') + path('M60,470 L60,300 Q70,250 150,240 L230,130 Q240,110 280,110 L560,110 Q600,110 620,140 L690,250 Q750,260 750,320 L750,470Z', '#cfe3ef') + circ(190, 480, 48, '#555a6b') + circ(630, 480, 48, '#555a6b') + side(350, 450, 1.05, pose='sit', arm=(66, -140)) + poly([(418, 276), (460, 264), (460, 324), (418, 336)], '#fff') + B(560, 230, '?', 90, RED) + B(400, 575, 'Meera is reading in a moving car and feels sick.', 26)
P['setup.p1.2'] = page('The average, and then the rows') + bg(40, 76, 720, 96) + B(400, 112, '8 + 12 + 10 = 30 seconds, for 3 people|30 ÷ 3 = 10 seconds, the average', 26) + bg(40, 190, 720, 310) + grid(125, 230, 'ABCD', 30, 20, 44) + B(400, 550, 'one square = one second', 27)
def foil(x, y): return rect(x - 50, y - 34, 100, 60, '#dfe3ea', 4) + ln(x - 30, y - 22, x - 6, y + 14, '#fff', 5) + ln(x + 8, y - 22, x + 32, y + 14, '#fff', 5)
def cloth(x, y, f='#f4a6b8'): return path(f'M{x-50},{y-26} q25,-14 50,0 t50,0 v50 q-25,14 -50,0 t-50,0Z', f)
def news(x, y): return rect(x - 46, y - 38, 92, 76, '#f2f0e8', 3) + rect(x - 36, y - 28, 72, 12, INK, 0) + ''.join(ln(x - 36, y - 4 + k * 12, x + 36, y - 4 + k * 12, '#8f8f98', 3) for k in range(3))
def bub(x, y): return rect(x - 50, y - 36, 100, 72, '#e4f3fa', 6) + ''.join(f'<circle cx="{x-36+i*24}" cy="{y-24+j*24}" r="9" fill="#fff" stroke="#7fb3cf" stroke-width="3"/>' for i in range(4) for j in range(3))
P['setup.c2.0'] = page('How could you slow the heat down?') + tumbler(400, 400, 1.6) + B(400, 440, 'warm water', 26) + arr(330, 290, 262, 290, RED, 8) + arr(470, 290, 538, 290, RED, 8) + arr(340, 220, 284, 180, RED, 8) + arr(460, 220, 516, 180, RED, 8) + B(400, 130, 'heat goes out', 26, RED) + cloth(110, 140) + B(110, 210, 'cloth?', 25) + news(110, 360) + B(110, 436, 'newspaper?', 25) + foil(690, 140) + B(690, 210, 'foil?', 25) + bub(690, 360) + B(690, 436, 'bubble wrap?', 25) + B(400, 545, 'What else could you use?', 27)
def cov(x): return rect(x - 62, 290, 124, 160, '#d8c39a', 12) + cv(f'M{x-62},330 h124 M{x-62},410 h124', INK, 3)
P['setup.c2.1'] = floor(450) + ''.join(cov(x) for x in (430, 570, 710)) + g(side(0, 0, 1.25, 'shut', arm=None, tilt=16), 212, 560) + rect(0, 452, 800, 150, FLOOR, 0) + ln(0, 450, 800, 450, INK, 4) + B(400, 50, 'The same cover on all three', 30) + B(430, 200, 'about 2 cm', 26, RED) + arr(414, 212, 352, 300, RED, 5) + B(400, 520, 'Eyes shut, no touching, 12 rounds', 27)

# ---- the story
NIGHT = '#39405e'
def paati(x, y, s, flip=1, arm=(50, -120), **k): return side(x, y, s, arm=arm, shirt='#8d4a2f', skin=SKIN2, flip=flip, trousers='#8d4a2f', **k).replace(HAIR, '#c9c6c9') 
def sari(x, y, s): return g(path('M-26,-110 L26,-110 L44,-6 L-40,-6Z', '#a35a34') + cv('M-34,-20 L40,-20', YEL, 6), x, y, s)
P['story.2'] = f'<rect width="800" height="600" fill="{NIGHT}"/>' + floor(500, f='#2c3048') + f'<polygon points="640,300 210,500 560,500" fill="#f6e7a8" opacity=".55"/>' + rect(150, 90, 26, 410, WOOD, 2) + rect(150, 70, 220, 26, WOOD, 2) + paati(270, 500, 1.45, -1, (62, -170)) + sari(270, 500, 1.45) + side(680, 500, 1.15, arm=(40, -168), flip=-1, shirt=ORG) + rect(620, 284, 16, 40, INK, 3) + dot(618, 300, 7, YEL)
P['story.3'] = f'<rect width="800" height="600" fill="#f4e8cc"/>' + floor(500) + rect(330, 70, 300, 120, '#3c5a4c', 6) + wall(740, 0, 500) + rect(30, 190, 150, 14, WOOD, 2) + scale(105, 190) + ''.join(side(x, 500, 1.15, 'shut', 'heel', a, shirt=c, long=l) for x, c, l, a in ((250, '#5b8fc9', False, (50, -150)), (440, '#3fa79a', True, (50, -150)), (620, ORG, True, (104, -170))))  + B(400, 560, 'heel to toe, eyes shut, one finger on the wall', 25)

# ---- the things needed
def th_umb(x, y): return umb(x, y - 10, .27)
def th_bowl(x, y): return bowl(x, y - 30, 56).replace(LIQ, '#f4f6fa')
def pen(x, y): return f'<g transform="rotate(-30 {x} {y})">' + rect(x - 40, y - 7, 64, 14, YEL, 2) + poly([(x + 24, y - 7), (x + 42, y), (x + 24, y + 7)], '#f3d9b0') + '</g>'
def paper(x, y, pn=True): return rect(x - 38, y - 48, 70, 92, '#fff', 3) + ''.join(ln(x - 26, y - 30 + k * 18, x + 20, y - 30 + k * 18, '#9aa6b8', 3) for k in range(4)) + (pen(x + 22, y + 18) if pn else '')
def squarebook(x, y): return rect(x - 42, y - 48, 78, 92, '#fff', 3) + ''.join(ln(x - 42 + k * 13, y - 46, x - 42 + k * 13, y + 42, '#8fb4d4', 2) + ln(x - 40, y - 48 + k * 15, x + 34, y - 48 + k * 15, '#8fb4d4', 2) for k in range(1, 6)) + pen(x + 24, y + 20)
def jug(x, y, c='#f0b89a'): return path(f'M{x-34},{y-44} L{x+30},{y-44} L{x+26},{y+44} L{x-28},{y+44}Z', c) + cv(f'M{x+30},{y-28} q34,24 -2,50', INK, 6)
def therm(x, y): return tube(f'M{x},{y-46} L{x},{y+24}', 11, '#fff') + circ(x, y + 32, 14, RED) + ln(x, y + 20, x, y - 20, RED, 5)
def towel(x, y): return rect(x - 46, y - 34, 92, 68, '#f2b36b', 6) + ln(x - 24, y - 32, x - 24, y + 32, '#fff', 4) + ln(x + 24, y - 32, x + 24, y + 32, '#fff', 4)
def tape(x, y): return circ(x, y, 34, ORG) + circ(x, y, 15, '#fff6e0') + rect(x + 4, y + 24, 48, 14, ORG, 2)
def fan(x, y): return rect(x - 6, y + 20, 12, 30, STEEL, 2) + circ(x, y - 8, 38, '#fff') + ''.join(el(x, y - 26, 9, 16, TEAL, 0).replace('rotate(0 ', f'rotate({k*120} ').replace(f'{y-26})', f'{y-8})') for k in range(3)) + dot(x, y - 8, 6)
def scis(x, y): return ln(x - 24, y - 44, x + 14, y + 16, '#7f8796', 9) + ln(x + 24, y - 44, x - 14, y + 16, '#7f8796', 9) + ''.join(f'<circle cx="{x+a}" cy="{y+30}" r="14" fill="none" stroke="{RED}" stroke-width="8"/>' for a in (-20, 20))
def torch(x, y): return f'<g transform="rotate(-24 {x} {y})">' + rect(x - 46, y - 12, 60, 24, '#555a6b', 4) + poly([(x + 14, y - 12), (x + 36, y - 26), (x + 36, y + 26), (x + 14, y + 12)], YEL) + '</g>'
def three(n): return lambda x, y: ''.join(tumbler(x + (k - (n - 1) / 2) * 42, y + 40, .42) for k in range(n))
def cubes(x, y): return ''.join(rect(x + a - 20, y + b - 20, 38, 38, '#d5effb', 7) for a, b in ((-24, -18), (24, -18), (-24, 26), (24, 26)))
def cloths(n): return lambda x, y: ''.join(rect(x - 46 + k * 10, y - 38 + k * 10, 62, 50, '#f6cfd8', 4) for k in range(n))
def bands(x, y): return ''.join(f'<ellipse cx="{x+a}" cy="{y}" rx="26" ry="18" fill="none" stroke="{RED}" stroke-width="5"/>' for a in (-18, 20))
def dots(x, y): return ''.join(f'<rect x="{x-56+(k%4)*20}" y="{y-26+(k//4)*22}" width="13" height="13" fill="#fff" stroke="{INK}" stroke-width="2"/>' for k in range(12)) + g(tape(0, 0), x + 44, y, .7)
def things(t, L_):
    n = 3 if len(L_) <= 6 else 4; rows = -(-len(L_) // n); rh = 470 / rows; b = page(t)
    for i, (f, s) in enumerate(L_): x, y = 800 / n * (i % n + .5), 80 + rh * (i // n) + rh * .36; b += f(x, y) + B(x, y + 84, s, 23)
    return b
th_chair = lambda x, y: chair(x - 4, y + 46, .5)
th_phone = lambda x, y: phone(x, y)
P['flow.a1'] = things('You need', [(th_umb, 'large umbrella'), (th_chair, 'steady chair'), (dots, 'paper bits and tape,|if it’s plain')])
P['flow.a3'] = things('You need', [(lambda x, y: th_bowl(x - 36, y) + th_bowl(x + 40, y + 14), 'two bowls'), (jug, 'warm water'), (therm, 'thermometer'), (towel, 'towel'), (th_phone, 'stopwatch'), (paper, 'paper and pencil')])
P['flow.a5'] = things('You need', [(three(2), 'two tumblers'), (cloths(2), 'two cloths'), (bands, 'two rubber bands'), (jug, 'warm water'), (therm, 'thermometer'), (fan, 'fan'), (th_phone, 'timer'), (paper, 'paper, pencil')])
P['flow.a6'] = things('You need', [(three(3), 'three tumblers'), (jug, 'warm water'), (lambda x, y: jug(x, y, LIQ), 'tap water'), (towel, 'tea towel'), (lambda x, y: cloth(x, y, '#8a5cc4'), 'scarf'), (lambda x, y: paper(x - 20, y, 0) + g(tape(0, 0), x + 46, y + 14, .7), '3 sheets, tape'), (paper, 'paper, pencil')])
P['flow.c1'] = things('You need', [(paper, 'paper, pencils'), (torch, 'torch or|night light'), (lambda x, y: cloth(x, y, '#a88bd0'), 'rough cloth'), (lambda x, y: rect(x - 52, y - 32, 104, 64, WOOD, 3), 'cardboard'), (tape, 'sticky tape'), (th_chair, 'chair: the bed'), (lambda x, y: table(x - 60, y - 24, 120, 70), 'table: the|toilet door')])
P['flow.c2'] = things('You need', [(three(3), 'three tumblers'), (jug, 'warm water'), (foil, 'kitchen foil'), (cloth, 'cotton cloth'), (news, 'newspaper'), (bub, 'bubble wrap'), (lambda x, y: g(tape(0, 0), x - 40, y, .8) + g(scis(0, 0), x + 36, y, .8), 'tape, scissors'), (paper, 'paper, pencil')])
P['flow.e1'] = things('You need', [(lambda x, y: rect(x - 62, y - 34, 124, 68, '#a9c9a0', 6), 'a mat, 2 m wide'), (lambda x, y: blanket(x, y + 24, 120, 44), 'thick folded blanket'), (th_phone, 'stopwatch'), (squarebook, 'squared notebook,|pencil'), (lambda x, y: cloth(x, y, '#d9718f'), 'clean scarf')])
P['flow.e2'] = things('You need', [(lambda x, y: rect(x - 44, y - 48, 88, 96, '#fff', 3) + ''.join(ln(x - 32, y - 30 + k * 15, x + 32, y - 30 + k * 15, INK, 6) for k in range(5)), 'a page with|large print'), (lambda x, y: ''.join(rect(x - 46 + (k % 3) * 32, y - 24 + (k // 3) * 32, 26, 22, YEL, 2) for k in range(6)), 'six sticky notes'), (lambda x, y: th_bowl(x, y) + ''.join(rect(x - 40 + k * 26, y - 40, 22, 14, '#fff', 2) for k in range(3)), 'six slips in a bowl'), (th_chair, 'chair'), (th_phone, 'stopwatch'), (squarebook, 'squared notebook,|pencil')])
P['flow.e3'] = things('You need', [(cubes, '4 ice cubes'), (cloths(4), '4 thin cloths'), (th_bowl, 'small bowl'), (towel, 'towel'), (th_phone, 'stopwatch'), (lambda x, y: rect(x - 70, y - 24, 140, 50, '#fff', 3) + ln(x - 58, y, x + 58, y) + ''.join(ln(x - 58 + k * 11.6, y - 6, x - 58 + k * 11.6, y + 6) for k in range(11)) + pen(x + 40, y + 34), 'a line from 0 to 10,|pencil')])
P['flow.p1'] = things('You need', [(lambda x, y: blanket(x, y + 24, 120, 44), 'folded blanket'), (th_phone, 'stopwatch'), (lambda x, y: g(sheet(['', ''], [[''], ['']], -60, -44, rh=30, widths=[60, 60]), x, y), 'a table on paper'), (squarebook, 'squared notebook,|pencil'), (lambda x, y: rect(x - 60, y - 12, 120, 26, '#f3d27a', 2) + ''.join(ln(x - 54 + k * 12, y - 12, x - 54 + k * 12, y - 3) for k in range(10)), 'ruler'), (th_chair, 'heavy chair to hold')])

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, b in P.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(b))
    print(len(P), 'pictures')

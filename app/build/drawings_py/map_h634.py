"""Code-drawn everyday objects, set-ups and diagrams (batch h634) for Science units: spot-it pictures and activity set-up steps.
Flat style, bold dark outline. No people, no animals.
python3 app/build/drawings_py/map_h634.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
W, WATER, GREY, LGREY, PAPER, STEEL = '#ffffff', '#7fb7e6', '#9aa0b4', '#d9dce6', '#fffdf5', '#c9ced9'
RED, ORG, YEL, GRN, BRN = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#a0693a'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arrow(x1, y1, x2, y2, col=INK, w=4):
    """a line with a drawn head (not a marker, so the head does not grow with the line)"""
    a = math.atan2(y2 - y1, x2 - x1); hl = 9 + w * 1.6; hw = 5 + w
    bx, by = x2 - math.cos(a) * hl * .8, y2 - math.sin(a) * hl * .8
    head = [(x2, y2), (x2 - math.cos(a) * hl + math.sin(a) * hw, y2 - math.sin(a) * hl - math.cos(a) * hw), (x2 - math.cos(a) * hl - math.sin(a) * hw, y2 - math.sin(a) * hl + math.cos(a) * hw)]
    return ln(x1, y1, bx, by, col, w) + f'<polygon points="{pts(head)}" fill="{col}"/>'
def title(s): return text(400, 42, s, 't')
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def wavy(x, y, h=90, col=RED, w=6):
    """a red wavy line rising from (x, y)"""
    return pth(f'M{x},{y} q14,-{h/6:.0f} 0,-{h/3:.0f} t0,-{h/3:.0f} t0,-{h/3:.0f}', 'none', w, col)
def clock(x, y, r, h, m):
    b = circ(x, y, r, W, 5)
    for k in range(12):
        a = k * math.pi / 6; b += ln(x + math.sin(a) * r * .8, y - math.cos(a) * r * .8, x + math.sin(a) * r * .92, y - math.cos(a) * r * .92, INK, 3)
    ah = math.radians((h % 12) * 30 + m * .5); am = math.radians(m * 6)
    return b + ln(x, y, x + math.sin(ah) * r * .5, y - math.cos(ah) * r * .5, INK, 6) + ln(x, y, x + math.sin(am) * r * .75, y - math.cos(am) * r * .75, INK, 4) + circ(x, y, 5, INK, 1)
def stopwatch(x, y, r, sweep=None):
    b = rect(x - 9, y - r - 20, 18, 12, STEEL, 3) + circ(x, y, r, W)
    for k in range(12):
        a = k * math.pi / 6; b += ln(x + math.sin(a) * r * .78, y - math.cos(a) * r * .78, x + math.sin(a) * r * .92, y - math.cos(a) * r * .92, INK, 2.5)
    return b + ln(x, y, x + 12, y - r * .6, RED, 4) + circ(x, y, 4, INK, 1)
def katori(x, y, s=1, fill='#fff', inner=None):
    """steel bowl seen from the side, with the contents showing at the top"""
    b = f'<g transform="translate({x} {y}) scale({s})">' + pth('M-60,-30 L60,-30 Q56,30 0,34 Q-56,30 -60,-30Z', STEEL, 4) + elp(0, -30, 60, 14, '#e9ecf3', 4)
    if inner: b += elp(0, -30, 52, 10, inner, 2.5)
    return b + ln(-44, -6, -34, 14, W, 4) + '</g>'
def vessel(x, y, level, rise=0, bubbles=True, mark=None, batter='#f4efe0'):
    """cutaway steel vessel (front wall removed): level = height of batter in px (of 150 inner height); rise = dome over the rim"""
    b = rect(x - 8 - 95, y - 100, 20, 14, STEEL, 3, 4) + rect(x + 83, y - 100, 20, 14, STEEL, 3, 4)  # handles
    inner_top = y - 150
    b += rect(x - 85, inner_top, 170, 150, '#eef0f6', 4, 4)
    b += rect(x - 81, y - level, 162, level - 2, batter, 0)
    if rise: b += pth(f'M{x-81},{inner_top} Q{x},{inner_top-rise*2} {x+81},{inner_top} Z', batter, 4)
    import random
    rnd = random.Random(int(x + level))
    if bubbles:
        top = inner_top - rise if rise else y - level
        for _ in range(16):
            bx = x + rnd.randint(-70, 70); by = rnd.randint(int(top + 8), y - 12); b += circ(bx, by, rnd.choice((3, 4, 5, 6)), '#fffdf2', 2)
    b += pth(f'M{x-85},{inner_top} L{x-85},{y} L{x+85},{y} L{x+85},{inner_top}', 'none', 5)
    if mark: b += ln(x - 98, y - mark, x - 60, y - mark, RED, 5)
    return b

# ---------- 1. space-time: two tapes on a ball ----------
U = 'sci.space-time.space.L4'
def gc(n, a, cx, cy, R, front):
    """points of a great circle with normal n, seen from tilt a; returns the front or back half as a path"""
    nx, ny, nz = n; u = (ny, -nx, 0); l = math.hypot(*u); u = (u[0] / l, u[1] / l, 0)
    v = (ny * u[2] - nz * u[1], nz * u[0] - nx * u[2], nx * u[1] - ny * u[0])
    ps = []
    for k in range(0, 361, 4):
        t = math.radians(k); P = tuple(u[i] * math.cos(t) + v[i] * math.sin(t) for i in range(3))
        sx = P[0]; sy = P[1] * math.cos(a) - P[2] * math.sin(a); d = P[1] * math.sin(a) + P[2] * math.cos(a)
        ps.append((cx + R * sx, cy - R * sy, d))
    segs, cur = [], []
    for x, y, d in ps:
        if (d >= 0) == front: cur.append((x, y))
        elif cur: segs.append(cur); cur = []
    if cur: segs.append(cur)
    return ''.join('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in s_) + ' ' for s_ in segs)
def proj(P, a, cx, cy, R):
    return cx + R * P[0], cy - R * (P[1] * math.cos(a) - P[2] * math.sin(a)), P[1] * math.sin(a) + P[2] * math.cos(a)
a = math.radians(32); cx, cy, R = 400, 335, 195
n1 = (0, 1, 0); g = math.radians(55); n2 = (math.sin(g) * math.cos(math.radians(40)), math.cos(g), math.sin(g) * math.sin(math.radians(40)))
body = circ(cx, cy, R, '#f2c46a', 5)
body += elp(cx - 60, cy - 70, 60, 30, '#f9dc9a', 0, -30).replace('stroke-width="0"', 'stroke-width="0" opacity=".6"')
for n, col in ((n1, RED), (n2, '#3b6fd4')):
    body += pth(gc(n, a, cx, cy, R, False), 'none', 9, col, 'stroke-dasharray="4 14" opacity=".8"')
for n, col in ((n1, RED), (n2, '#3b6fd4')):
    body += pth(gc(n, a, cx, cy, R, True), 'none', 11, col)
cr = (n1[1] * n2[2] - n1[2] * n2[1], n1[2] * n2[0] - n1[0] * n2[2], n1[0] * n2[1] - n1[1] * n2[0]); l = math.hypot(*cr)
for sgn in (1, -1):
    x, y, d = proj((sgn * cr[0] / l, sgn * cr[1] / l, sgn * cr[2] / l), a, cx, cy, R)
    body += circ(x, y, 13, YEL if d >= 0 else 'none', 4, '' if d >= 0 else 'stroke-dasharray="5 4"')
body += txt(130, 150, 'first tape', 24, RED, 'middle', 800) + txt(675, 150, 'second tape', 24, '#3b6fd4', 'middle', 800)
body += txt(400, 575, 'The tapes cross at two places, on opposite sides of the ball.', 20)
put(U, 'setup.a3.2', body + title('Two tapes meet at two places'))

# ---------- 2. evaporation a4.1: jug and clock ----------
U = 'sci.states.evaporation-and-condensation.L3'
jug = poly([(190, 190), (400, 190), (385, 480), (205, 480)], '#e9f4fb', 5)
jug = pth('M400,215 q60,0 60,60 q0,60 -50,70', 'none', 12, INK) + pth('M400,215 q60,0 60,60 q0,60 -50,70', 'none', 5, '#e9f4fb') + jug
jug += poly([(190, 190), (150, 170), (190, 200)], '#e9f4fb', 4)
jug += poly([(196, 330), (394, 330), (385, 480), (205, 480)], '#9fd0f0', 0) + ln(190, 330, 396, 330, '#4a8fc7', 5)
for k, (yy, lab) in enumerate(((250, '300'), (330, '200'), (410, '100'))):
    jug += ln(190 + (yy - 190) * .06, yy, 190 + (yy - 190) * .06 + 34, yy, INK, 3) + plain(280, yy + 7, lab, 18, GREY if yy != 330 else INK) 
jug += poly([(190, 190), (400, 190), (385, 480), (205, 480)], 'none', 5)
body = jug + txt(300, 530, 'clear water', 24) + ln(405, 330, 470, 330, RED, 4, '6 6') + plain(478, 312, 'level at the start', 18, RED, 'start')
body += clock(640, 150, 70, 4, 30) + txt(640, 262, '30 minutes later', 22) + arrow(660, 290, 660, 380, INK, 4) 
body += txt(640, 420, 'Mark the level.', 20) + txt(640, 448, 'Look again then.', 20)
put(U, 'setup.a4.1', body + title('Water in a jug, and the clock'))

# ---------- 3. fridge back ----------
U = 'sci.states.evaporation-and-condensation.L4'
body = rect(60, 130, 680, 430, '#efe6d2', 4) + ln(60, 520, 740, 520, INK, 4) + rect(60, 520, 680, 40, '#d8c9a6', 4)
body += rect(220, 160, 360, 360, '#e9ecf3', 5, 8) + rect(250, 190, 300, 270, '#cdd2de', 4, 4)
for k in range(10): body += ln(262, 205 + k * 24, 538, 205 + k * 24, INK, 4)
body += ln(262, 198, 262, 452, INK, 4) + ln(538, 198, 538, 452, INK, 4) + ln(400, 198, 400, 452, INK, 3)
body += rect(262, 470, 80, 30, STEEL, 3, 4)
for k in range(5): body += wavy(285 + k * 55, 100, 40, RED, 6)
body += txt(80, 240, 'warm air', 22, RED, 'start', 800)
body += txt(90, 440, 'back of', 20, INK, 'start') + txt(90, 466, 'the fridge', 20, INK, 'start')
put(U, 'spot.2', body + title('Behind the fridge'))

# ---------- 4. cartesian diver ----------
U = 'sci.states.floating-and-sinking.L5'
bot = pth('M200,170 L200,120 L260,120 L260,170 Q310,200 310,260 L310,500 Q310,530 280,530 L180,530 Q150,530 150,500 L150,260 Q150,200 200,170Z', '#e6f4fb', 5)
w = poly([(152, 230), (308, 230), (308, 500), (300, 524), (160, 524), (152, 500)], '#a9d6f2', 0)
body = w + ln(152, 230, 308, 230, '#4a8fc7', 4) + bot + rect(195, 92, 70, 30, RED, 5, 6)
dv = f'<g transform="translate(230 370)">' + pth('M-12,-34 L-12,24 L12,24 L12,-34Z', '#f6d8e8', 4) + elp(0, -34, 12, 8, '#e5b9d2', 3) + elp(0, 10, 9, 14, '#e9f4fb', 2.5) + circ(0, 4, 4, W, 1.5) + '</g>'
body += dv + arrow(360, 370, 270, 370, INK, 4) + txt(440, 366, 'diver', 24, INK, 'middle', 800) + txt(440, 394, '(in the middle)', 18)
body += rect(380, 130, 330, 120, W, 4, 10) + stopwatch(430, 195, 34) + txt(575, 180, 'Stays still', 24, INK, 'middle', 800) + txt(575, 212, 'for 5 seconds', 22)
put(U, 'setup.ch1.2', body + title('The diver hangs in the middle'))

# ---------- 5. chips packet on bus ----------
U = 'sci.states.gas-laws.L5'
body = rect(80, 70, 640, 320, '#cfe8f7', 6, 18)
body += poly([(80, 330), (200, 230), (300, 310), (440, 200), (560, 300), (640, 240), (720, 320), (720, 390), (80, 390)], '#79b86a', 4)
body += circ(620, 130, 34, '#ffd84a', 4) + elp(250, 130, 60, 22, W, 3) + elp(300, 120, 44, 18, W, 3)
body += ln(400, 70, 400, 390, INK, 5)
body += rect(40, 390, 720, 40, '#7a8fbf', 4, 8) + rect(60, 430, 680, 120, '#4f6aa8', 5, 16) + rect(60, 420, 680, 30, '#6c85c4', 4, 8)
top = ''.join(f'{300 + 20 * k},{300 + (10 if k % 2 else 0)} ' for k in range(0, 11))
bot_ = ''.join(f'{500 - 20 * k},{398 - (10 if k % 2 else 0)} ' for k in range(0, 11))
body += f'<path d="M300,300 L500,300 Q560,330 545,350 Q560,380 500,398 L300,398 Q240,380 255,350 Q240,330 300,300Z" fill="#e8392b" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += f'<polyline points="{top}" fill="none" stroke="{INK}" stroke-width="4"/><polyline points="{bot_}" fill="none" stroke="{INK}" stroke-width="4"/>'
body += elp(400, 349, 70, 30, '#f6c744', 3.5) + txt(400, 357, 'CHIPS', 22, INK, 'middle', 800)
body += txt(400, 580, 'The packet looks fatter on a bus up in the hills.', 21) 
put(U, 'spot.3', body + title('A packet on a bus seat'))

# ---------- liquids on a steel plate ----------
U = 'sci.states.liquids-up-close.L3'
def spoon(x, y, rot):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-5, 0, 10, 130, STEEL, 3.5, 5) + elp(0, 0, 26, 18, STEEL, 3.5) + '</g>'
body = elp(400, 340, 330, 200, '#dfe3ec', 5) + elp(400, 340, 270, 150, '#c9ced9', 3)
body += pth('M180,330 q-10,-60 50,-75 q70,-30 110,25 q40,60 -20,95 q-60,40 -120,10 q-20,-20 -20,-55Z', '#f2c46a', 4)
body += elp(520, 345, 40, 30, '#7fb7e6', 4)
body += ''.join(arrow(260 + 85 * math.cos(t), 330 + 55 * math.sin(t), 260 + 125 * math.cos(t), 330 + 82 * math.sin(t), RED, 3) for t in (0, 1.4, 2.8, 4.3, 5.6))
body += spoon(600, 190, -35) + spoon(190, 120, 20)
body += txt(260, 470, 'spreads fast', 24, RED, 'middle', 800) + txt(520, 420, 'spreads slowly', 24, '#2f6fb0', 'middle', 800)
put(U, 'setup.g1.1', body + title('A spoon of each liquid on a steel plate'))

# ---------- stepwell ----------
U = 'sci.states.liquids-up-close.L4'
stairs = [(40, 110)]
for k in range(1, 7): stairs += [(40 + 78 * (k - 1), 110 + 62 * k), (40 + 78 * k, 110 + 62 * k)]
hollow = stairs + [(508, 110)]
body = rect(0, 110, 800, 490, '#c9b27a', 0)
for k in range(9): body += ln(520 + (k % 2) * 40, 150 + k * 48, 640 + (k % 2) * 40, 150 + k * 48, '#a9925a', 3)
body += ''.join(ln(30, 200 + 60 * k + 30 * (k % 2), 30 + 40 * ((k + 1) % 3 + 1), 200 + 60 * k + 30 * (k % 2), '#a9925a', 3) for k in range(6))
body += f'<clipPath id="well"><polygon points="{pts(hollow)}"/></clipPath>'
body += poly(hollow, '#f6f0dc', 0) + '<g clip-path="url(#well)">' + rect(300, 400, 260, 120, '#8cc4ec', 0) + ln(300, 400, 520, 400, '#4a8fc7', 4) + '</g>'
body += pth('M' + ' L'.join(f'{x},{y}' for x, y in stairs), 'none', 6) + ln(508, 110, 508, 482, INK, 6) + ln(40, 110, 508, 110, INK, 4)
body += rect(0, 70, 800, 40, '#8fcf6a', 4)
body += txt(400, 99, 'ground level', 22, INK, 'middle', 800)
body += txt(615, 360, 'steps go down', 22, INK, 'middle', 800) + txt(615, 388, 'to the water', 22)
body += txt(380, 455, 'water', 22, '#1d5f99', 'middle', 800)
put(U, 'spot.8', body + title('A stepwell, cut open to show the steps'))

# ---------- particles: ants round the drop ----------
U = 'sci.states.particles.L3'
def ant(x, y, rot, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + ''.join(ln(dx, 0, dx - 4, sg * 13, INK, 2) for dx in (-6, 0, 6) for sg in (-1, 1)) + elp(10, 0, 7, 5, '#5a3a2a', 2) + elp(0, 0, 6, 5, '#5a3a2a', 2) + elp(-10, 0, 9, 6, '#5a3a2a', 2) + '</g>'
import random
rnd = random.Random(7)
body = rect(100, 90, 600, 420, '#fffdf5', 5, 10)
body += elp(240, 300, 34, 28, '#f6e08a', 4) + elp(560, 300, 34, 28, WATER, 4)
body += circ(240, 300, 0, 'none', 0) + txt(240, 312, 'S', 36, INK, 'middle', 800) + txt(560, 312, 'W', 36, INK, 'middle', 800)
for _ in range(34):
    r_ = rnd.uniform(46, 105); t = rnd.uniform(0, 6.28)
    body += ant(240 + r_ * math.cos(t) * 1.2, 300 + r_ * math.sin(t) * .95, math.degrees(t) + 180 + rnd.randint(-30, 30), 1.2)
body += txt(240, 480, 'many ants', 22, INK, 'middle', 800) + txt(560, 480, 'no ants', 22, INK, 'middle', 800)
put(U, 'setup.a4.1', body + title('The card, some time later'))

# ---------- water molecules in a tumbler ----------
U = 'sci.story-of-universe.big-bang.L4'
def h2o(x, y, s=1, lab=True):
    b = f'<g transform="translate({x} {y}) scale({s})">' + ln(0, 0, -36, 30, INK, 5) + ln(0, 0, 36, 30, INK, 5) + circ(-40, 33, 15, W, 4) + circ(40, 33, 15, W, 4) + circ(0, 0, 25, RED, 4)
    if lab: b += plain(0, 8, 'O', 24, W, 'middle', 800) + plain(-40, 40, 'H', 17, INK, 'middle', 800) + plain(40, 40, 'H', 17, INK, 'middle', 800)
    return b + '</g>'
body = poly([(110, 180), (360, 180), (335, 520), (135, 520)], '#e9f4fb', 5)
body += poly([(116, 240), (354, 240), (335, 520), (135, 520)], '#a9d6f2', 0) + ln(114, 240, 356, 240, '#4a8fc7', 4)
for (mx, my, rr) in ((180, 330, -20), (290, 310, 25), (240, 420, 5), (165, 450, 40), (300, 450, -35)): body += h2o(mx, my, .55, False).replace('rotate', 'rotate')
body += poly([(110, 180), (360, 180), (335, 520), (135, 520)], 'none', 5)
body += ln(360, 235, 474, 262, INK, 3, '8 8') + ln(335, 520, 520, 435, INK, 3, '8 8')
body += circ(620, 300, 160, '#f0f7fc', 5) + h2o(620, 280, 1.6) + txt(620, 500, 'one water molecule:', 22, INK, 'middle', 800) + txt(620, 528, '1 oxygen, 2 hydrogen', 22)
body += txt(235, 560, 'a tumbler of water', 22)
put(U, 'spot.3', body + title('Inside the water'))

# ---------- rainwater: mulch pot and watering can ----------
U = 'sci.water.rainwater-harvesting.L3'
def can(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + pth('M-70,-70 Q-110,-130 -30,-125', 'none', 9) + pth('M-70,-70 Q-110,-130 -30,-125', 'none', 4, '#fff6e0')
            + poly([(60, -20), (150, -120), (160, -112), (72, 0)], '#4a8fc7', 4) + elp(158, -118, 14, 22, '#4a8fc7', 4, 35) + rect(-80, -90, 150, 110, '#4a8fc7', 5, 12)
            + ln(-70, -70, 60, -70, '#7fb7e6', 4) + rect(-68, -97, 126, 12, '#3b7bb5', 4, 4) + '</g>')
body = poly([(110, 330), (330, 330), (305, 520), (135, 520)], '#c8693f', 5) + rect(96, 296, 248, 40, '#b5593a', 5, 6)
body += pth('M104,300 L336,300 L336,312 L104,312Z', '#5a3a22', 4) + elp(220, 296, 116, 18, '#5a3a22', 4)
import random
r2 = random.Random(3)
for k, (lx, ly, rot) in enumerate(((150, 296, -20), (185, 300, 15), (225, 292, -5), (262, 299, 25), (300, 295, -15), (205, 306, 70))):
    body += elp(lx, ly, 24, 9, '#c9a24a' if k % 2 else '#b8863a', 3, rot) + ln(lx - 16 * math.cos(math.radians(rot)), ly - 16 * math.sin(math.radians(rot)), lx + 16 * math.cos(math.radians(rot)), ly + 16 * math.sin(math.radians(rot)), '#7a5520', 1.5)
body += can(560, 500, 1.3)
body += arrow(190, 215, 215, 272, INK, 3) + txt(190, 200, 'dry leaves on top', 21, INK, 'middle', 800) + txt(590, 575, 'watering can', 20)
put(U, 'spot.5', body + title('A pot with dry leaves on the soil'))

# ---------- rainwater: propped steel plate with dust ----------
body = poly([(130, 400), (160, 360), (650, 262), (620, 302)], STEEL, 5)
body += poly([(130, 400), (620, 302), (620, 312), (130, 410)], '#9aa0b4', 4)
body += rect(560, 310, 130, 80, '#c8693f', 5, 3) + ln(580, 335, 670, 335, '#a64f2a', 3) + ln(580, 360, 670, 360, '#a64f2a', 3)
r3 = random.Random(5)
for _ in range(50):
    t = r3.random(); px = 175 + t * 440; py = 352 - t * 90 + 4
    body += circ(px, py - r3.randint(0, 24) * (1 if r3.random() < .4 else 0), r3.choice((2, 2.5, 3)), '#a98a5a', 0)
body += poly([(100, 400), (190, 400), (178, 520), (112, 520)], '#e9f4fb', 5) + ln(100, 400, 190, 400, '#4a8fc7', 0) + elp(145, 400, 45, 10, '#d6ebf7', 4)
body += ln(40, 521, 760, 521, INK, 5) + rect(0, 523, 800, 77, '#d8c9a6', 0)
body += txt(330, 205, 'steel plate, propped up on a brick', 22, INK, 'middle', 800) + arrow(330, 215, 350, 285, INK, 3)
body += txt(400, 475, 'a sprinkle of dust', 22, INK, 'middle', 800) + arrow(430, 450, 440, 305, INK, 3)
body += txt(145, 560, 'tumbler at the', 20) + txt(145, 585, 'low edge', 20) + txt(640, 440, 'brick', 20)
put(U, 'setup.a3.0', body + title('A tilted plate with dust'))

# ---------- water cycle: soil fan in the tray ----------
U = 'sci.water.water-cycle.L5'
def tray(x, y, w, h): return poly([(x, y), (x + w, y - 40), (x + w, y + h - 40), (x, y + h)], '#d8ddea', 5)
body = poly([(80, 190), (720, 190), (770, 440), (30, 440)], '#e9ecf3', 5) + poly([(100, 205), (700, 205), (745, 425), (55, 425)], '#f7f8fb', 3)
body += pth('M220,205 q40,60 -10,110 q-40,50 30,110', 'none', 20, '#7fb7e6') + pth('M220,205 q40,60 -10,110 q-40,50 30,110', 'none', 8, '#a9d6f2')
body += pth('M240,395 Q150,400 80,422 Q400,432 700,422 Q620,402 520,396 Q400,340 240,395Z', '#8a5a2a', 4)
for k in range(30): body += circ(150 + k * 17, 410 + (k * 7 % 12), 3, '#6a4220', 0)
body += txt(330, 250, 'high end:', 22, INK, 'start', 800) + txt(330, 278, 'water runs fast', 20, INK, 'start')
body += txt(590, 340, 'low end: the stream slows', 20, INK, 'middle', 800) + txt(400, 470, 'brown soil spreads out in a fan', 22, INK, 'middle', 800)
put(U, 'setup.a3.2', body + title('Where the stream slows'))

# ---------- water cycle ch1.1: sponge and ridges ----------
body = poly([(80, 190), (720, 190), (770, 470), (30, 470)], '#e9ecf3', 5) + poly([(104, 205), (696, 205), (744, 456), (56, 456)], '#f9d96a', 4)
for k in range(30): body += elp(110 + (k * 71) % 580, 220 + (k * 37) % 220, 7, 5, '#e8b93a', 2)
for yy in (290, 350, 410): body += poly([(95 - (yy - 205) * .04, yy), (705 + (yy - 205) * .04, yy), (709 + (yy - 205) * .04, yy + 18), (91 - (yy - 205) * .04, yy + 18)], '#b9895a', 4)
body += ''.join(arrow(180 + 120 * k, 230, 180 + 120 * k, 275, '#2f6fb0', 4) for k in range(5))
body += txt(400, 165, 'water poured in at the top', 22, '#2f6fb0', 'middle', 800) + txt(400, 520, 'sponge layer, with low cardboard ridges across it', 22, INK, 'middle', 800) + txt(400, 552, 'the ridges catch the water', 20)
put(U, 'setup.ch1.1', body + title('A tray with a sponge and ridges'))

# ---------- clouds: bag over leaves ----------
U = 'sci.weather.clouds-and-rain.L3'
def pot(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + poly([(-70, 0), (70, 0), (55, 100), (-55, 100)], '#c8693f', 5) + rect(-80, -22, 160, 28, '#b5593a', 5, 6) + '</g>'
def leaf(x, y, rot, sc=1): return elp(x, y, 38 * sc, 15 * sc, GRN, 4, rot)
body = pot(220, 430, 1) + ln(220, 408, 220, 260, '#3d7a35', 9)
for lx, ly, rt in ((180, 330, -35), (262, 320, 30), (190, 275, -50), (255, 262, 55), (222, 238, 90)): body += leaf(lx, ly, rt)
bag = pth('M130,360 Q110,230 190,170 Q220,150 250,170 Q335,230 305,360 Q220,385 130,360Z', 'rgba(220,240,255,.55)', 4)
body += bag + pth('M170,400 q50,-25 100,0', 'none', 7, '#e8593b') + pth('M175,396 Q220,380 268,396', 'none', 0)
body += ''.join(circ(x_, y_, 5, '#bfe3f5', 2) for x_, y_ in ((150, 300), (285, 290), (170, 215), (275, 215), (240, 360)))
# empty bag on a stick
body += ln(600, 470, 600, 250, '#8a5a2a', 8) + pth('M545,310 Q525,210 585,160 Q615,140 640,160 Q700,215 660,310 Q600,335 545,310Z', 'rgba(220,240,255,.55)', 4) + pth('M570,318 q30,-18 60,0', 'none', 7, '#e8593b')
body += rect(520, 470, 160, 30, '#5a3a22', 4, 6) + poly([(540, 500), (660, 500), (650, 560), (550, 560)], '#c8693f', 4)
body += txt(220, 95, 'plant with a clear bag', 21, INK, 'middle', 800) + txt(220, 120, 'tied over its leaves', 20) + txt(600, 85, 'empty bag', 21, INK, 'middle', 800) + txt(600, 110, 'tied on a stick, to compare', 20)
put(U, 'setup.p1.0', body + title('A bag over the leaves, and an empty bag'))

# ---------- clouds a1.2: strip against the window ----------
U = 'sci.weather.clouds-and-rain.L4'
body = rect(150, 90, 500, 440, '#cfe8f7', 8, 6) + ln(400, 90, 400, 530, INK, 6) + ln(150, 310, 650, 310, INK, 6)
body += elp(260, 190, 70, 22, W, 3.5) + elp(520, 395, 90, 26, '#e9eef8', 3.5) + elp(540, 210, 60, 14, W, 3) + elp(280, 435, 80, 20, '#e0e6f2', 3)
body += rect(150, 530, 500, 20, '#d8c9a6', 5)
body += rect(360, 120, 90, 380, W, 5, 3)
for k, (lab, yy) in enumerate((('high', 120), ('middle', 247), ('low', 374))):
    body += ln(360, yy, 450, yy, INK, 4) + plain(405, yy + 76, lab, 24, INK, 'middle', 800)
body += rect(360, 120, 90, 380, 'none', 5, 3)
body += arrow(95, 440, 352, 440, INK, 3) + txt(80, 420, 'paper strip', 21, INK, 'middle', 800)
put(U, 'setup.a1.2', body + title('A paper strip held against the window'))

# ---------- brinjal slices with water beads ----------
U = 'sci.what-is-life.cells.L4'
body = elp(400, 310, 330, 190, '#f3f4f8', 6) + elp(400, 310, 270, 140, '#e6e9f1', 4)
body += elp(400, 340, 210, 70, '#a9d6f2', 3)
for x, y in ((250, 300), (400, 280), (550, 300), (320, 360), (480, 360)):
    body += circ(x, y, 56, '#4a2f6a', 5) + circ(x, y, 46, '#f1e6b8', 3)
    for k in range(5): body += circ(x + [-22, 14, 22, -10, 0][k], y + [-14, -20, 10, 20, -2][k], 5, '#d6ebf7', 2) 
body += txt(400, 545, 'salted brinjal slices', 22, INK, 'middle', 800) + txt(400, 575, 'beads of water on top, and a pool underneath', 21)
put(U, 'spot.2', body + title('Salted brinjal on a plate'))

# ---------- bones: stack of katoris ----------
U = 'sci.body.bones-and-joints.L5'
def kst(x, y, offs):
    b = ''
    for k, o in enumerate(offs): b += katori(x + o, y - 54 * k, 1, None)
    return b
body = ln(40, 520, 760, 520, INK, 5) + rect(0, 522, 800, 78, '#d8c9a6', 0)
body += kst(200, 490, (0, 0, 0, 0)) + kst(580, 490, (0, 14, 36, 66))
body += pth('M660,200 q50,30 60,90', 'none', 5, RED) + poly([(720, 300), (704, 276), (736, 276)], RED, 3)
body += txt(200, 570, 'straight stack: stays up', 22, INK, 'middle', 800) + txt(580, 570, 'leaning stack: tips over', 22, INK, 'middle', 800)
put(U, 'setup.a2.1', body + title('Four katoris, stacked two ways'))

# ---------- gut: urine colour card ----------
U = 'sci.body.gut-and-bladder-health.L4'
cols = ['#fdf5c4', '#f9e27a', '#f0c23a', '#c98a12']
body = rect(90, 130, 620, 340, W, 5, 14)
for k, c in enumerate(cols):
    x = 130 + k * 145
    body += rect(x, 190, 120, 190, c, 5, 8) + plain(x + 60, 430, str(k + 1), 38, INK, 'middle', 800)
body += txt(400, 530, 'colour card: very pale to dark amber', 22, INK, 'middle', 800)
put(U, 'setup.p1.0', body + title('The colour card'))

# ---------- gut: three-day table ----------
nums = [[1, 2, 1], [2, 2, 3], [3, 4, 2]]
body = rect(80, 100, 640, 360, W, 5, 6)
body += rect(80, 100, 640, 70, '#dfe9f7', 5, 6) + ln(240, 100, 240, 460, INK, 4) + ln(400, 100, 400, 460, INK, 4) + ln(560, 100, 560, 460, INK, 4)
for k, d in enumerate(('Day 1', 'Day 2', 'Day 3')): body += plain(320 + k * 160, 147, d, 26, INK, 'middle', 800)
for r, (lab, row) in enumerate((('morning', nums[0]), ('midday', nums[1]), ('evening', nums[2]))):
    yy = 170 + r * 97
    body += ln(80, yy, 720, yy, INK, 4) + plain(160, yy + 58, lab, 26, INK, 'middle', 800)
    for c, v in enumerate(row): body += plain(320 + c * 160, yy + 62, str(v), 38, '#1d5f99', 'middle', 800)
body += txt(400, 510, 'numbers from the colour card, written in', 22, INK, 'middle', 800) + txt(400, 540, '(example numbers)', 18)
put(U, 'setup.p1.1', body + title('Three days, three times a day'))

# ---------- raw egg in a bowl ----------
U = 'sci.body.how-babies-grow.L5'
body = elp(400, 360, 290, 160, '#c9ced9', 6) + elp(400, 345, 255, 130, '#eef0f6', 4)
body += pth('M240,350 Q260,250 360,250 Q420,225 500,255 Q570,280 560,350 Q555,420 470,435 Q390,455 300,425 Q235,405 240,350Z', '#fbfbf2', 4)
body += circ(400, 345, 62, '#f6a91c', 5) + elp(380, 322, 18, 10, '#fdd36a', 0, -30)
body += txt(400, 540, 'the yolk stays whole in the middle, in the clear white', 21, INK, 'middle', 800)
put(U, 'spot.2', body + title('A raw egg in a bowl'))

# ---------- water tank with a float ----------
U = 'sci.body.keeping-balance.L4'
body = rect(0, 500, 800, 100, '#d8c9a6', 0) + ln(0, 500, 800, 500, INK, 5)
body += rect(120, 220, 440, 280, '#dfe3ec', 6, 10) + rect(134, 232, 412, 256, '#f2f4f9', 3, 4)
body += rect(136, 330, 408, 156, '#a9d6f2', 0) + ln(136, 330, 544, 330, '#4a8fc7', 5)
body += pth('M280,120 L280,300', 'none', 22) + pth('M280,120 L280,300', 'none', 12, '#9aa0b4') + pth('M280,300 q0,12 -12,12', 'none', 22) + pth('M280,300 q0,12 -12,12', 'none', 12, '#9aa0b4')
body += rect(250, 296, 42, 26, STEEL, 4, 4)
body += ln(268, 322, 268, 345, '#4a8fc7', 5, '2 8')
body += ln(300, 312, 420, 336, INK, 8) + circ(300, 312, 7, INK, 3) + circ(450, 340, 34, '#f6c744', 5)
body += pth('M550,200 Q620,200 620,260 L620,500', 'none', 22) + pth('M550,200 Q620,200 620,260 L620,500', 'none', 12, '#9aa0b4')
body += txt(280, 100, 'water comes in', 21, INK, 'middle', 800) + arrow(280, 112, 280, 140, INK, 3)
body += txt(440, 290, 'round float on an arm', 21, INK, 'middle', 800)
body += txt(650, 400, 'pipe to', 20, INK, 'start') + txt(650, 424, 'the taps', 20, INK, 'start')
body += txt(400, 545, 'tank cut open: when the water rises,', 20, INK, 'middle', 600) + txt(400, 573, 'the float rises and shuts the inlet', 20, INK, 'middle', 600)
put(U, 'spot.0', body + title('Inside a rooftop water tank'))

# ---------- idli batter ----------
def big(b, k=1.7): return f'<g transform="translate(400 500) scale({k}) translate(-400 -500)">{b}</g>'
def idli_note(x, y, s): return txt(x, y, s, 22, INK, 'middle', 800)
U = 'sci.changes.chemical-reactions.L4'
body = rect(0, 500, 800, 100, '#d8c9a6', 0) + ln(0, 500, 800, 500, INK, 5)
body += big(vessel(400, 500, 150, 38)) + idli_note(400, 550, 'batter risen to the brim') + txt(400, 578, 'small bubbles on the surface', 20)
body += txt(400, 100, 'steel vessel, cut open to show the batter', 21)
put(U, 'spot.0', body + title('Idli batter, next morning'))

U = 'sci.chemistry.reaction-speed.L3'
body = rect(0, 500, 800, 100, '#d8c9a6', 0) + ln(0, 500, 800, 500, INK, 5)
def sunny(x, y):
    return ''.join(ln(x + math.cos(a) * 34, y + math.sin(a) * 34, x + math.cos(a) * 50, y + math.sin(a) * 50, '#f2a516', 6) for a in [k * math.pi / 4 for k in range(8)]) + circ(x, y, 24, '#ffd84a')
def snow(x, y):
    return ''.join(ln(x, y, x + math.cos(a) * 30, y + math.sin(a) * 30, '#4a8fc7', 6) for a in [k * math.pi / 3 for k in range(6)]) + circ(x, y, 5, '#4a8fc7', 0)
body += vessel(200, 500, 150, 70, True, 60) + vessel(600, 500, 95, 0, True, 60)
body += sunny(120, 150) + idli_note(250, 160, 'warm day') + snow(520, 150) + idli_note(650, 160, 'cold day')
body += txt(200, 550, 'risen high', 22, INK, 'middle', 800) + txt(600, 550, 'risen less', 22, INK, 'middle', 800) + txt(400, 585, 'red line: where the batter started', 18, RED)
put(U, 'spot.3', body + title('The same batter on two days'))

U = 'sci.chemistry.reaction-speed.L5'
body = rect(0, 500, 800, 100, '#d8c9a6', 0) + ln(0, 500, 800, 500, INK, 5)
body += big(vessel(330, 500, 120, 20, True, 70) + ln(245, 430, 415, 430, RED, 3, '8 6'), 1.5)
body += txt(80, 380, 'mark at', 21, RED, 'middle', 800) + txt(80, 406, 'the start', 21, RED, 'middle', 800) + arrow(125, 396, 168, 396, RED, 3)
body += txt(590, 250, 'the batter has', 22, INK, 'middle', 800) + txt(590, 278, 'risen above the mark', 22, INK, 'middle', 800)
body += txt(330, 550, 'batter with bubbles', 22, INK, 'middle', 800)
put(U, 'spot.1', body + title('How far has the batter risen?'))

# ---------- recycling triangle on a bottle base ----------
U = 'sci.chemistry.carbon-chemistry.L4'
body = circ(400, 320, 220, '#e6f4fb', 6)
for k in range(5):
    a = k * 2 * math.pi / 5 + .3; body += elp(400 + math.cos(a) * 160, 320 + math.sin(a) * 160, 46, 30, '#d3e9f5', 4, math.degrees(a) + 90)
body += circ(400, 320, 78, '#eef7fc', 4)
body += pth('M392,252 L346,330', 'none', 7) + pth('M354,342 L444,342', 'none', 7) + pth('M450,330 L412,262', 'none', 7)
body += poly([(333, 340), (362, 322), (362, 350)], INK, 2) + poly([(448, 342), (428, 330), (428, 354)], INK, 2) + poly([(412, 250), (400, 276), (428, 268)], INK, 2)
body += plain(400, 322, '1', 36, INK, 'middle', 800)
body += txt(400, 575, 'the base of a plastic bottle: a triangle of arrows with a number inside', 20)
put(U, 'spot.3', body + title('Under the bottle'))

# ---------- salt jars ----------
U = 'sci.chemistry.chemistry-of-earth-and-space.L4'
def jar(x, y, fill, grain, lab):
    b = rect(x - 90, y - 190, 180, 230, 'rgba(235,245,250,.7)', 5, 22) + rect(x - 100, y - 232, 200, 44, '#8a6a3a', 5, 8)
    b += rect(x - 82, y - 120, 164, 154, fill, 0, 16)
    rr = random.Random(int(x))
    for _ in range(40):
        gx = x + rr.randint(-72, 72); gy = y - 112 + rr.randint(0, 138); sz = rr.choice((5, 7, 9)) if grain > 5 else rr.choice((2, 3))
        b += poly([(gx - sz, gy), (gx, gy - sz), (gx + sz, gy - sz * .4), (gx + sz * .6, gy + sz)], '#fff' if grain <= 5 else '#f4b6b0', 1.5 if grain > 5 else 0)
    return b + rect(x - 90, y - 190, 180, 230, 'none', 5, 22) + txt(x, y + 115, lab, 22, INK, 'middle', 800)
body = rect(40, 480, 720, 36, '#b98a52', 5, 4)
body += jar(240, 440, '#f2c9c3', 8, 'coarse pink rock salt') + jar(560, 440, '#f6f6f0', 3, 'fine white salt')
put(U, 'spot.4', body + title('Two jars of salt on a kitchen shelf'))

# ---------- remote with two cells ----------
U = 'sci.chemistry.electrochemistry.L4'
body = '<g transform="translate(40 62) scale(.9)">' + rect(250, 40, 300, 540, '#3a3f5c', 6, 40) + rect(272, 120, 256, 430, '#2a2d44', 4, 14)
body += rect(290, 170, 220, 100, '#4a4f6c', 3, 8) + rect(290, 310, 220, 100, '#4a4f6c', 3, 8)
body += rect(300, 185, 200, 70, '#c9ced9', 4, 35) + rect(300, 185, 58, 70, '#e8b93a', 4, 35) + plain(329, 231, '+', 34, INK, 'middle', 800) + plain(455, 231, '–', 34, INK, 'middle', 800)
body += rect(300, 325, 200, 70, '#c9ced9', 4, 35) + rect(300, 325, 58, 70, '#e8b93a', 4, 35) + plain(329, 371, '+', 34, INK, 'middle', 800) + plain(455, 371, '–', 34, INK, 'middle', 800)
body += pth('M498,335 q16,6 14,24 q6,18 -12,30 q-14,2 -10,-14 q-10,-16 8,-40Z', W, 3) + ''.join(circ(x_, y_, 4, W, 2) for x_, y_ in ((520, 352), (524, 372), (516, 388)))
body += circ(400, 70, 18, '#e8593b', 4) + '</g>'
body += arrow(690, 390, 575, 384, INK, 3) + txt(690, 340, 'white crust', 22, INK, 'middle', 800) + txt(690, 366, 'at one end', 20)
body += txt(130, 200, 'open back', 22, INK, 'middle', 800) + txt(130, 226, 'of the remote:', 22, INK, 'middle', 800) + txt(130, 262, 'two old cells', 22)
put(U, 'spot.2', body + title('Inside a TV remote'))

# ---------- curd and milk ----------
U = 'sci.chemistry.reaction-speed.L5'
body = rect(40, 80, 340, 440, '#efe6d2', 5, 6) + rect(420, 80, 340, 440, '#dcecf5', 5, 6)
body += rect(40, 400, 340, 120, '#b98a52', 5, 4) + katori(210, 349, 1.5, '#fff8e4') + txt(210, 560, 'on the counter', 24, INK, 'middle', 800) + txt(210, 125, 'firm curd', 22, INK, 'middle', 800)
body += rect(420, 330, 340, 14, '#fff', 4, 3) + rect(420, 150, 340, 14, '#fff', 4, 3) + katori(590, 279, 1.5, '#fffdf8') + txt(590, 560, 'on a fridge shelf', 24, INK, 'middle', 800) + txt(590, 125, 'still milk', 22, INK, 'middle', 800)
body += rect(420, 80, 340, 440, 'none', 5, 6)
put(U, 'spot.0', body + title('Two katoris, two places'))

# ---------- community chart ----------
U = 'sci.community.community-and-helpers.L3'
body = rect(100, 90, 600, 440, PAPER, 5, 10) + rect(100, 90, 600, 66, '#dfe9f7', 5, 10) + ln(400, 90, 400, 530, INK, 4)
body += plain(250, 135, 'Job', 28, INK, 'middle', 800) + plain(550, 135, 'Name', 28, INK, 'middle', 800)
for k, job in enumerate(('cleaning', 'planting', 'watering', 'cooking')):
    yy = 156 + k * 93.5
    body += ln(100, yy, 700, yy, INK, 4) + plain(250, yy + 58, job, 30, INK, 'middle', 800) + ln(440, yy + 68, 660, yy + 68, GREY, 3)
put(U, 'setup.a7.0', body + title('The helpers chart'))

# ---------- zebra crossing from above ----------
U = 'sci.community.getting-around.L1'
body = rect(0, 100, 800, 400, '#6f7589', 0) + rect(0, 60, 800, 40, '#cfe0b0', 4) + rect(0, 500, 800, 40, '#cfe0b0', 4)
body += ln(0, 300, 800, 300, YEL, 5, '30 24')
body += ''.join(rect(335, 115 + k * 48, 130, 30, W, 3) for k in range(8))
# bus (left lane, heading right, well back)
body += rect(40, 340, 220, 70, '#e8793b', 5, 12) + ''.join(rect(60 + 34 * k, 346, 26, 18, '#bfe3f5', 2.5, 3) for k in range(6)) + rect(236, 344, 20, 62, '#bfe3f5', 2.5, 3)
body += circ(80, 412, 0, W, 0) + ''.join(rect(x_, y_, 36, 10, INK, 0, 3) for x_, y_ in ((70, 334), (190, 334), (70, 410), (190, 410)))
# scooter at the stripes (small, heading right)
body += rect(262, 190, 56, 22, '#4a8fc7', 4, 10) + rect(300, 183, 14, 36, INK, 0, 4) + rect(270, 180, 14, 12, INK, 0, 3) + rect(270, 210, 14, 12, INK, 0, 3) + circ(318, 201, 5, INK, 0)
body += txt(150, 460, 'bus waits well back', 22, INK, 'middle', 800) + txt(180, 140, 'scooter stops', 22, INK, 'middle', 800) + txt(180, 166, 'at the stripes', 22, INK, 'middle', 800)
put(U, 'spot.3', body + title('Stopping for the zebra crossing (seen from above)'))

# ---------- tap sounds: plate, tumbler, spoon ----------
U = 'sci.community.transport-and-communication.L4'
def sound(x, y, n=2):
    return ''.join(pth(f'M{x + 18 * k},{y - 14 - 8 * k} q{10 + 4 * k},{14 + 8 * k} 0,{28 + 16 * k}', 'none', 4, '#4a8fc7') for k in range(1, n + 1))
body = rect(0, 460, 800, 140, '#d8c9a6', 0) + ln(0, 460, 800, 460, INK, 5)
body += elp(150, 440, 100, 24, STEEL, 5) + elp(150, 436, 72, 14, '#e9ecf3', 3) + sound(250, 400, 3) + txt(150, 520, 'steel plate', 22, INK, 'middle', 800)
body += poly([(370, 340), (470, 340), (456, 460), (384, 460)], '#e9f4fb', 5) + elp(420, 340, 50, 10, '#d6ebf7', 4) + sound(480, 380, 2) + txt(420, 520, 'tumbler', 22, INK, 'middle', 800)
body += rect(650, 436, 100, 10, STEEL, 4, 5) + elp(630, 441, 36, 18, STEEL, 4) + sound(680, 400, 1) + txt(660, 520, 'spoon', 22, INK, 'middle', 800)
body += txt(400, 140, 'tap each one gently with a spoon', 24, INK, 'middle', 800) + txt(400, 172, 'and listen: each makes its own sound', 21)
put(U, 'setup.ch1.1', body + title('Three things to tap'))

# ---------- lamp-post shadows ----------
U = 'sci.day-night-seasons.day-and-night.L4'
def lamp(x, y):
    return rect(x - 6, y - 210, 12, 210, '#4a4f6c', 4, 3) + rect(x - 18, y - 22, 36, 22, '#4a4f6c', 4, 3) + pth(f'M{x},{y-210} q0,-26 30,-26', 'none', 9) + pth(f'M{x},{y-210} q0,-26 30,-26', 'none', 4, '#4a4f6c') + elp(x + 36, y - 232, 16, 8, '#ffe9a0', 4)
body = rect(30, 80, 360, 460, '#cfe8f7', 5, 10) + rect(410, 80, 360, 460, '#f9c9a0', 5, 10)
body += rect(30, 440, 360, 100, '#8f94a6', 4, 0) + rect(410, 440, 360, 100, '#8f94a6', 4, 0)
body += ''.join(ln(210 + math.cos(a) * 36, 150 + math.sin(a) * 36, 210 + math.cos(a) * 50, 150 + math.sin(a) * 50, '#f2a516', 6) for a in [k * math.pi / 4 for k in range(8)]) + circ(210, 150, 28, '#ffd84a')
body += poly([(238, 444), (262, 444), (272, 470), (228, 470)], '#5a5f78', 0) + lamp(250, 440)
body += txt(210, 580, 'noon: the shadow is short', 22, INK, 'middle', 800)
body += ''.join(ln(725 + math.cos(a) * 30, 160 + math.sin(a) * 30, 725 + math.cos(a) * 44, 160 + math.sin(a) * 44, '#e8793b', 6) for a in [k * math.pi / 4 for k in range(8)]) + circ(725, 160, 24, '#ffb347')
body += poly([(634, 444), (646, 444), (440, 490), (436, 472)], '#5a5f78', 0) + lamp(640, 440)
body += txt(590, 580, 'evening: the shadow is long', 22, INK, 'middle', 800)
put(U, 'spot.7', body + title('A lamp-post and its shadow'))

# ---------- months circle ----------
U = 'sci.day-night-seasons.seasons.L5'
mn = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
body = rect(60, 70, 680, 500, PAPER, 5, 6) + circ(400, 320, 210, W, 6) + circ(400, 320, 140, 'none', 3)
for k in range(12):
    a = math.radians(k * 30 - 90 - 15)
    body += ln(400 + math.cos(a) * 140, 320 + math.sin(a) * 140, 400 + math.cos(a) * 210, 320 + math.sin(a) * 210, INK, 3)
    b = math.radians(k * 30 - 90)
    body += plain(400 + math.cos(b) * 175, 320 + math.sin(b) * 175 + 8, mn[k], 24, INK, 'middle', 800)
body += txt(400, 315, 'a year', 30, INK, 'middle', 800) + txt(400, 345, 'twelve months', 21)
put(U, 'setup.a3.0', body + title('A year drawn as a circle'))

# ---------- atta jar ----------
U = 'sci.electricity.static-and-charge.L4'
rr = random.Random(11)
body = rect(0, 500, 800, 100, '#d8c9a6', 0) + ln(0, 500, 800, 500, INK, 5)
body += rect(240, 120, 320, 380, 'rgba(235,245,250,.6)', 6, 26) + rect(255, 380, 290, 112, '#f1e3c2', 0, 10)
for _ in range(120):
    side = rr.choice((0, 1)); gx = 252 + rr.randint(0, 10) if side == 0 else 536 + rr.randint(0, 10); gy = rr.randint(150, 400)
    body += circ(gx, gy, rr.choice((1.5, 2, 2.5)), '#f1e3c2', 0)
body += rect(230, 90, 340, 44, '#4a8fc7', 6, 10) + rect(240, 120, 320, 380, 'none', 6, 26)
body += ln(255, 380, 545, 380, '#d2bd8a', 3)
body += txt(400, 560, 'clear plastic jar of atta', 22, INK, 'middle', 800) + arrow(660, 270, 560, 250, INK, 3) + txt(660, 300, 'a thin coat of flour', 21, INK, 'middle', 800) + txt(660, 326, 'clings to the walls', 21, INK, 'middle', 800)
put(U, 'spot.7', body + title('Flour clinging inside a jar'))

# ---------- thermometer on a shelf ----------
U = 'sci.energy.engines-and-fridges.L4'
body = rect(0, 0, 800, 600, '#efe6d2', 0) + rect(0, 520, 800, 80, '#b98a52', 0) 
body += rect(60, 380, 680, 30, '#b98a52', 5, 3) + ln(100, 410, 100, 520, INK, 5) + ln(700, 410, 700, 520, INK, 5)
body += rect(400, 100, 280, 250, '#cfe8f7', 6, 4) + ln(540, 100, 540, 350, INK, 5) + rect(380, 350, 320, 16, '#d8c9a6', 5, 3)
body += rect(110, 110, 70, 270, W, 5, 12) + rect(135, 130, 20, 200, '#eef0f6', 3, 10) + rect(139, 220, 12, 110, RED, 0) + circ(145, 345, 20, RED, 4)
for k in range(8): body += ln(163 if k % 2 == 0 else 163, 140 + k * 26, 175 if k % 2 == 0 else 170, 140 + k * 26, INK, 3)
body += rect(260, 300, 140, 80, PAPER, 4, 4) + ln(330, 300, 330, 380, INK, 3) + ''.join(ln(275 + 0, 322 + 18 * k, 322, 322 + 18 * k, '#c9d8ee', 2) for k in range(3)) + ''.join(ln(340, 322 + 18 * k, 388, 322 + 18 * k, '#c9d8ee', 2) for k in range(3))
body += f'<g transform="translate(240 392) rotate(-6)">' + rect(0, -5, 90, 10, YEL, 3) + poly([(0, -5), (-16, 0), (0, 5)], '#f3d9b0', 3) + '</g>'
body += txt(145, 90, 'room thermometer', 22, INK, 'middle', 800) + txt(330, 280, 'notebook', 22, INK, 'middle', 800) + txt(540, 88, 'window', 21, INK, 'middle', 800)
body += txt(400, 470, 'on a shelf in a shaded part of the room', 22, INK, 'middle', 800)
put(U, 'setup.p1.0', body + title('Where the thermometer sits'))

# ---------- curd bowl and butter ----------
U = 'sci.energy.heat.L3'
body = rect(0, 400, 800, 200, '#b98a52', 0) + ln(0, 400, 800, 400, INK, 5)
body += katori(220, 325, 2.2, '#fffdf0') + txt(220, 480, 'bowl of curd', 22, INK, 'middle', 800)
body += elp(560, 402, 150, 9, '#fde28a', 3) + rect(450, 354, 220, 48, '#f6c744', 5, 16) + ln(470, 368, 540, 368, '#fde28a', 5)
body += txt(560, 470, 'a pat of butter, softening', 22, INK, 'middle', 800) + txt(560, 498, 'at its edges', 22, INK, 'middle', 800)
put(U, 'spot.5', body + title('Curd and butter on the counter'))

# ---------- rooftop tank and pipe ----------
U = 'sci.energy.stored-energy.L5'
body = rect(0, 540, 800, 60, '#8fcf6a', 0) + ln(0, 540, 800, 540, INK, 5)
body += rect(250, 220, 300, 320, '#e8d9c0', 6, 4) + rect(240, 205, 320, 24, '#b98a52', 6, 4)
for r_ in range(3):
    for c_ in range(2): body += rect(290 + c_ * 130, 270 + r_ * 85, 70, 55, '#bfe3f5', 4, 3)
body += rect(300, 80, 150, 125, '#2f3350', 6, 28) + elp(375, 80, 75, 16, '#454a6e', 5) + rect(366, 60, 18, 18, '#454a6e', 4, 3)
body += rect(332, 205, 16, 10, '#2f3350', 0)
body += pth('M450,170 L520,170 L520,540', 'none', 20) + pth('M450,170 L520,170 L520,540', 'none', 11, '#9aa0b4')
body += txt(620, 120, 'black water tank', 22, INK, 'middle', 800) + arrow(560, 130, 455, 130, INK, 3)
body += txt(565, 330, 'pipe running down', 22, INK, 'start', 800) + txt(565, 358, 'the side of the building', 21, INK, 'start', 800) + arrow(600, 372, 540, 420, INK, 3)
put(U, 'spot.1', body + title('Water stored on a roof'))

# ---------- folded strip, 32 sections ----------
U = 'sci.evolution.family-tree-of-life.L4'
body = ''
for r_ in range(2):
    for c_ in range(16):
        n = r_ * 16 + c_ + 1
        body += rect(48 + c_ * 44, 190 + r_ * 110, 44, 90, '#fffdf5', 3.5, 0) + plain(70 + c_ * 44, 245 + r_ * 110, str(n), 18, INK, 'middle', 800)
body += txt(400, 140, 'the strip opened out: 32 equal sections', 24, INK, 'middle', 800) + txt(400, 440, 'first row: sections 1 to 16', 21) + txt(400, 470, 'second row: sections 17 to 32', 21)
put(U, 'setup.a3.2', body + title('The opened-out strip'))

# ---------- split river stone with a spiral ----------
U = 'sci.evolution.fossils-and-extinction.L5'
def spiral(cx, cy, turns=3.2, r0=10, r1=96):
    d = ''
    n = int(turns * 40)
    for i in range(n + 1):
        t = i / n; a = t * turns * 2 * math.pi; r = r0 + (r1 - r0) * t
        d += ('M' if i == 0 else 'L') + f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f} '
    return d
body = elp(210, 320, 175, 150, '#2f3142', 6, -8)
body += elp(590, 320, 175, 150, '#2f3142', 6, 8)
for cx_ in (210, 590):
    body += elp(cx_, 320, 135, 112, '#5a5d72', 4, -8 if cx_ < 400 else 8) + pth(spiral(cx_, 320), 'none', 9, '#c9c2a8') + pth(spiral(cx_, 320), 'none', 3, '#8f8870')
body += txt(210, 530, 'one half', 22, INK, 'middle', 800) + txt(590, 530, 'the other half', 22, INK, 'middle', 800) + txt(400, 120, 'a smooth black river stone, split open:', 22, INK, 'middle', 800) + txt(400, 150, 'a coiled spiral pattern inside', 22, INK, 'middle', 800)
put(U, 'spot.3', body + title('A stone with a spiral inside'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

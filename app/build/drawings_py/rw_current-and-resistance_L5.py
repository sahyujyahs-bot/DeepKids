"""The pictures of sci.electricity.current-and-resistance.L5: cards, steps, flashcards, story, materials.
python3 app/build/drawings_py/rw_current-and-resistance_L5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
add_drawing.py. Everywhere: blue dot with a minus = electron, orange line = copper wire, red arrow = current (plus to minus)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed, hand, drop, clock
from l5_two_strands import big, TEAL
O = sys.argv[1]
CU, RED, BLUE, GRY, YEL, WHITE, BAD = '#d98a3d', '#d23c2a', '#2f6fb5', '#b9c3d0', '#ffd84a', '#ffffff', '#b3261e'
def save(key, title, body, foot=None, col=TEAL):
    t = big(400, 50, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 24, col) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); h = 10 + w * 1.6; p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def wire(pts, w=7): return line(pts, w + 5, f'stroke="{INK}"') + line(pts, w, f'stroke="{CU}"')
def el(x, y, r=12): return circ(x, y, r, '#cfe3fa') + line([(x - r * .5, y), (x + r * .5, y)], 3, f'stroke="{BLUE}"')
def bat(x, y, s=1, plus='r'):
    """an AA battery lying down; plus says on which side the bump is"""
    k = 1 if plus == 'r' else -1; b = rect(-62 if k > 0 else -62, -27, 124, 54, '#4a90d9', 7) + rect(62 if k > 0 else -75, -11, 13, 22, GRY, 3)
    b += f'<rect class="o" x="{-62 if k > 0 else 32}" y="-27" width="30" height="54" rx="5" fill="{GRY}"/>'
    return g(b + big(k * 42, 11, '+', 32, WHITE) + big(-k * 47, 10, '−', 32), x, y, s)
def bats(x, y, n, s=1, plus='r'): return ''.join(bat(x + (i - (n - 1) / 2) * 140 * s, y, s, plus) for i in range(n))
def bulb(x, y, lv=0, s=1, lab='', q=False, base=True):
    """a torch bulb whose base stands on (x, y); lv 0 dark, 1 dim, 2 medium, 3 bright"""
    gl, fil = ['#e9edf2', '#fbe9c8', '#fff0a0', '#fff36b'][lv], ['#7d8596', '#c9541c', '#ee7d14', '#ff9500'][lv]; b = ''
    if lv > 1:
        for a in range(-100, 101, 40 if lv == 2 else 25): b += f'<line x1="0" y1="-47" x2="0" y2="-{58 if lv == 2 else 66}" stroke="#f2a516" stroke-width="6" stroke-linecap="round" transform="translate(0 -72) rotate({a})"/>'
    b += circ(0, -72, 38, gl) + path('M-13,-34 L-13,-62 Q-8,-84 -4,-66 Q0,-84 4,-66 Q8,-84 13,-62 L13,-34', w=4, col=fil)
    b += rect(-19, -38, 38, 30, GRY, 4) + line([(-19, -28), (19, -24)], 3) + line([(-19, -18), (19, -14)], 3) + (rect(-34, -12, 68, 22, '#6b4a3a', 5) if base else dot(0, -5, 7))
    b += big(0, 42, lab, 32) if lab else ''
    b += big(0, -124, '?', 44, RED) if q else ''
    return g(b, x, y, s)
def part(x, y, t, w=120, h=52, f='#e9dcc0', fs=27): return rect(x - w / 2, y - h / 2, w, h, f, 6) + big(x, y + fs * .36, t, fs)
def row(x, y, w, h, n, levels, s=1, labs='', q=False, parts=None, out=()):
    """one loop: batteries below, bulbs (or parts) above"""
    b = wire([(x, y), (x, y + h), (x + w, y + h), (x + w, y), (x, y)]); k = len(parts or levels)
    for i in range(k):
        px = x + w * (i + .5) / k if k > 1 else x + w / 2
        if parts: b += part(px, y, parts[i])
        elif i in out: b += rect(px - 34 * s, y - 12 * s, 68 * s, 22 * s, '#6b4a3a', 5)
        else: b += bulb(px, y, levels[i], s, labs[i] if labs else '', q)
    return b + bats(x + w / 2, y + h, n, s * .9, 'l')
def fork(lv=(0, 0, 0), amps=None, q=False, out=False, nums=False, parts=None, thick=None):
    """batteries below, A on the left, then B (upper branch) and C (lower branch)"""
    ta, tb, tc = thick or (7, 7, 7)
    b = wire([(280, 500), (70, 500), (70, 260), (390, 260)], ta) + wire([(700, 260), (745, 260), (745, 500), (520, 500)], ta)
    b += wire([(390, 260), (390, 170), (700, 170), (700, 260)], tb)
    b += wire([(390, 260), (390, 385), (510, 385)], tc) + wire([(590, 385), (700, 385), (700, 260)], tc) + (rect(506, 373, 78, 22, '#6b4a3a', 5) if out else wire([(510, 385), (590, 385)], tc))
    b += dot(390, 260, 12, RED) + dot(700, 260, 12, RED) + bats(400, 500, 2, 1, 'l')
    if parts: b += part(225, 260, parts[0], 130) + part(545, 170, parts[1], 130) + part(545, 385, parts[2], 130)
    else:
        b += bulb(225, 260, lv[0], 1, 'A', q) + bulb(545, 170, lv[1], .8, '', q and not out and False) + big(615, 138, 'B', 32)
        if q: b += big(480, 130, '?', 40, RED)
        b += big(630, 365, 'C', 32) if not out else big(640, 352, 'C is out', 27, RED)
        if not out: b += bulb(545, 385, lv[2], .8) + (big(480, 350, '?', 40, RED) if q else '')
        else: b += g(bulb(0, 0, 0, .8, base=False), 480, 458, 1, 78).replace('translate(480 458)', 'translate(430 440)')
    if amps: b += big(140, 232, amps[0], 30, RED) + arrow(90, 290, 170, 290, 7, RED) + big(450, 148, amps[1], 28, RED) + (big(450, 430, amps[2], 28, RED) if not out else '')
    if nums:
        for i, (x, y) in enumerate([(400, 452), (70, 400), (390, 205), (390, 335), (700, 210), (700, 330)]): b += circ(x, y, 21, '#fff3c4') + big(x, y + 10, str(i + 1), 28)
    return b
def page(x, y, w, h): return rect(x, y, w, h, WHITE, 6)
def table(x, y, ws, hh, rows, fs=25, head=True):
    b = ''; yy = y
    for r, cells in enumerate(rows):
        xx = x
        for c, t in enumerate(cells): b += rect(xx, yy, ws[c], hh, '#cfe6f5' if head and r == 0 else WHITE, 0) + big(xx + ws[c] / 2, yy + hh / 2 + fs * .36, t, fs); xx += ws[c]
        yy += hh
    return b
def atoms(x0, y0, nx, ny, d, shake, r=20, seed=2):
    R = random.Random(seed); b = ''
    for j in range(ny):
        for i in range(nx):
            x, y = x0 + i * d, y0 + j * d
            for k in range(1, shake + 1):
                for s in (-1, 1): b += path(f'M{x + s * (r + 5 * k)},{y - 10} Q{x + s * (r + 5 * k + 5)},{y} {x + s * (r + 5 * k)},{y + 10}', w=3, col='#8a93a6')
            b += circ(x, y, r, GRY)
    return b

# --- opening
b = ''
for cx, n in ((200, 1), (600, 2)):
    if n == 1: b += wire([(cx - 110, 250), (cx - 110, 420), (cx + 110, 420), (cx + 110, 250), (cx - 110, 250)]) + bulb(cx, 250, 3, 1)
    else: b += wire([(cx - 140, 320), (cx - 140, 420), (cx + 140, 420), (cx + 140, 320), (cx - 140, 320)]) + wire([(cx - 140, 320), (cx - 140, 190), (cx + 140, 190), (cx + 140, 320)]) + bulb(cx, 190, 3, .8) + bulb(cx, 320, 3, .8)
    b += bats(cx, 420, 2, .62, 'l')
b += line([(400, 90), (400, 520)], 3) + big(200, 500, 'one bulb', 28) + big(600, 500, 'two bulbs, two paths', 28)
save('hook', 'The same two batteries', b, 'Does more electricity come out now, or less?')
b = ''
for y, h, n in ((200, 84, 5), (420, 26, 2)):
    b += rect(260, y - h / 2, 330, h, '#cfe9f7', 6) + arrow(120, y, 240, y, 14, TEAL) + big(165, y - 30, 'same push', 26, TEAL)
    for i in range(n): yy = y + (i - (n - 1) / 2) * (h - 14) / max(1, n - 1); b += arrow(600, yy, 720, yy, 4, BLUE)
save('intro.0', 'Blowing through two straws', b + big(425, 140, 'wide straw', 27) + big(425, 385, 'thin straw', 27), 'The same push, and less air through the thin one')
save('summary', 'The Fork Test', fork(q=True), 'Which one will be brightest?')
# --- current
def strip(y, n, x0=70, x1=730, h=110, gate=None, seed=1):
    R = random.Random(seed); b = rect(x0, y - h / 2, x1 - x0, h, '#f0b98a', 30)
    for i in range(n): x = x0 + 40 + (x1 - x0 - 80) * i / (n - 1); b += el(round(x), round(y + R.uniform(-h * .3, h * .3)), 13)
    return b
save('expl.0.0', 'Counting electrons', strip(300, 17) + dashed([(400, 190), (400, 410)], RED, 6) + big(400, 170, 'count here, for one second', 28, RED) + arrow(270, 450, 530, 450, 8, BLUE) + big(400, 495, 'all of them drift this way', 27, BLUE) + big(150, 225, 'copper wire', 26), 'Each dot with a minus is one electron')
b = rect(190, 145, 420, 60, '#7cc4ee', 14) + rect(90, 125, 100, 100, GRY, 10) + rect(128, 92, 24, 34, GRY, 4) + rect(105, 78, 70, 18, RED, 6) + ''.join(drop(640 + i * 34, 185 + i * 24, .8) for i in range(3)) + big(140, 260, 'tap opens', 26) + big(400, 130, 'hose, already full', 26)
b += strip(410, 12, 120, 620, 64) + bulb(690, 440, 3, 1) + big(370, 490, 'wire, already full of electrons', 26)
save('expl.0.1', 'Full from the start', b, 'Push at one end, and the far end gets some at once')
# --- voltage
b = rect(150, 210, 470, 170, '#dcecfa', 18) + rect(620, 260, 36, 70, GRY, 6) + line([(385, 210), (385, 380)], 3, 'stroke="#9aa3b5"')
R = random.Random(5)
for i in range(22): b += el(178 + (i % 5) * 36 + R.uniform(-4, 4), 236 + (i // 5) * 30 + R.uniform(-3, 3), 12)
for x, y in ((470, 260), (560, 330), (510, 300)): b += el(x, y, 12)
b += big(260, 180, 'flat end, minus', 28) + big(560, 180, 'bump, plus', 28) + big(260, 430, 'too many electrons', 28, BLUE) + big(530, 430, 'too few', 28, BLUE)
save('expl.1.0', 'Inside an AA battery', b, 'The crowded ones want to get to the other end')
save('expl.1.1', 'Two batteries in a row', bats(400, 250, 2, 2) + big(255, 350, '1.5 volts', 32) + big(545, 350, '1.5 volts', 32) + path('M120,390 L120,420 L690,420 L690,390', w=4) + big(400, 480, '1.5 + 1.5 = 3 volts', 40, TEAL), 'The plus of one touches the minus of the next')
def bird(x, y, s=1): return g(f'<path class="o" d="M-70,-40 L-130,-20 L-75,-15Z" fill="#4a5a78"/>' + f'<ellipse class="o" cx="0" cy="-45" rx="78" ry="42" fill="#5f7398"/>' + circ(72, -88, 30, '#5f7398') + poly([(98, -95), (130, -84), (98, -76)], '#e8a317') + dot(80, -94, 5) + path('M-30,-50 Q0,-20 40,-45', w=4) + line([(-15, -4), (-15, 30)], 6) + line([(20, -4), (20, 30)], 6), x, y, s)
b = line([(20, 290), (780, 290)], 12, f'stroke="{INK}"') + bird(400, 255, 1.1) + circ(383, 290, 12, RED) + circ(423, 290, 12, RED) + line([(20, 500), (780, 500)], 12, f'stroke="{INK}"')
b += big(400, 345, 'almost no difference between the two feet', 28, TEAL) + arrow(70, 320, 70, 485, 5, RED) + arrow(70, 470, 70, 308, 5, RED) + big(95, 420, 'a huge difference from wire to wire', 28, RED, 'start')
save('expl.1.2', 'Why the bird is safe', b, 'Both feet are on the same wire')
b = row(170, 230, 460, 220, 1, [3], 1.05); b += arrow(190, 190, 300, 190, 8, RED) + big(245, 165, 'current', 28, RED)
for x, y in ((170, 300), (170, 370), (230, 450), (570, 450), (630, 380), (630, 300), (520, 230), (580, 230)): b += el(x, y, 12)
b += arrow(690, 400, 690, 280, 6, BLUE) + big(650, 510, 'electrons', 28, BLUE) + arrow(110, 280, 110, 400, 6, BLUE)
save('expl.1.3', 'Two directions', b, 'We draw the arrow from plus to minus. Electrons go the other way.')
# --- resistance
def bar(x, y, w, h, t, f='#f0b98a'): return rect(x, y, w, h, f, 8)
b = bar(60, 140, 200, 40, '') + big(290, 170, 'the wire we start with', 28, INK, 'start') + bar(60, 270, 400, 40, '') + big(485, 300, 'twice as long:', 28, INK, 'start') + big(485, 336, 'double resistance', 28, RED, 'start') + bar(60, 420, 200, 40, '') + bar(60, 464, 200, 40, '') + big(290, 455, 'two side by side, or one with', 28, INK, 'start') + big(290, 490, 'twice the metal: half', 28, TEAL, 'start')
save('expl.2.0', 'Long is harder, thick is easier', b)
b = ''
for i, (n, f, k, t) in enumerate((('copper', '#e39a5c', 9, 'very easy'), ('nichrome', '#a9b0bd', 5, 'about 60 times harder'), ('pencil graphite', '#6d7385', 2, 'much harder still'), ('plastic', '#a9d8a0', 0, 'almost nothing'))):
    y = 105 + i * 115; b += big(250, y + 42, n, 28, INK, 'end') + rect(270, y, 200, 66, f, 8) + big(665, y + 42, t, 23)
    for j in range(k): b += arrow(480, y + 33 + (j - (k - 1) / 2) * 7, 522, y + 33 + (j - (k - 1) / 2) * 7, 2, BLUE)
save('expl.2.1', 'What the wire is made of', b, 'Every piece has the same size. Blue: what gets through')
# --- heat
def zig(pts): return line(pts, 5, f'stroke="{RED}"') + el(*pts[-1], 13)
b = atoms(110, 150, 7, 4, 97, 2) + zig([(40, 198), (166, 203), (157, 292), (257, 298), (254, 202), (351, 197), (353, 390), (449, 386), (446, 298), (544, 293), (543, 388), (760, 394)])
save('expl.3.0', 'One electron between the atoms', b, 'Every turn is a push from a shaking atom')
b = rect(30, 110, 350, 380, WHITE, 12) + rect(420, 110, 350, 380, WHITE, 12) + atoms(85, 180, 4, 4, 80, 1, 16) + atoms(475, 180, 4, 4, 80, 3, 16)
b += zig([(40, 220), (205, 222), (207, 300), (365, 300)]) + zig([(428, 220), (517, 222), (513, 300), (596, 298), (594, 222), (676, 220), (674, 300), (672, 380), (594, 382), (592, 455), (758, 455)]) + big(205, 95, 'cold', 30, BLUE) + big(595, 95, 'hot', 30, RED) + big(205, 530, 'small shakes, few turns', 27) + big(595, 530, 'big shakes, many turns', 27)
save('expl.3.1', 'Cold metal and hot metal', b)
# --- Ohm
b = ''
for i, (v, r, a) in enumerate(((3, 10, '0.3'), (6, 10, '0.6'), (6, 20, '0.3'))):
    x = 40 + i * 255; b += wire([(x, 190), (x, 340), (x + 210, 340), (x + 210, 190), (x, 190)]) + part(x + 105, 190, f'{r} Ω', 100) + rect(x + 55, 312, 100, 56, '#4a90d9', 7) + big(x + 105, 350, f'{v} V', 28, WHITE)
    b += ''.join(arrow(x + 62 - 0, 120 + k * 22, x + 148, 120 + k * 22, 7, RED) for k in range(2 if a == '0.6' else 1)) + big(x + 105, 430, f'{v} ÷ {r} = {a}', 30) + big(x + 105, 470, f'{a} amperes', 27, RED)
save('expl.4.0', 'Divide the volts by the ohms', b, 'V = volts, the push.   Ω = ohms, the resistance')
def base(x, y, s=1, t='2.5 V  0.3 A'): return g(circ(0, -150, 105, '#eef4fa') + path('M-30,-50 L-34,-130 Q-20,-190 -8,-140 Q0,-190 8,-140 Q20,-190 34,-130 L30,-50', w=5, col='#ee7d14') + rect(-62, -62, 124, 46, GRY, 5) + big(0, -30, t, 21) + ''.join(line([(-62, y0), (62, y0 + 10)], 4) for y0 in (0, 22, 44)) + path('M-62,-16 L-62,56 L62,56 L62,-16', w=4) + poly([(-34, 56), (34, 56), (14, 82), (-14, 82)], '#4a4f66'), x, y, s)
b = base(210, 375, 1) + big(560, 190, '2.5 V', 40, TEAL) + big(560, 228, 'the push it is made for', 24) + big(560, 300, '0.3 A', 40, RED) + big(560, 338, 'the current it gets then', 24) + line([(400, 372), (720, 372)], 4) + big(560, 425, '2.5 ÷ 0.3 = 8.3', 38) + big(560, 470, 'about 8 ohms', 32)
save('expl.5.0', 'Two numbers give you the third', b)
b = ''
for i, (a, c, f) in enumerate((('amperes = volts ÷ ohms', '3 ÷ 6 = 0.5', '#fbd9d3'), ('ohms = volts ÷ amperes', '3 ÷ 0.5 = 6', '#e9dcc0'), ('volts = amperes × ohms', '0.5 × 6 = 3', '#cfe6f5'))): b += rect(70, 110 + i * 140, 660, 112, f, 14) + big(400, 156 + i * 140, a, 34) + big(400, 202 + i * 140, c, 32, TEAL)
save('expl.5.1', 'One rule, three ways', b, '3 volts, 0.5 amperes and 6 ohms belong together')
def axes(x, y, w, h): return arrow(x, y, x + w, y, 5) + arrow(x, y, x, y - h, 5) + big(x + w / 2, y + 36, 'more volts →', 25) + f'<g transform="translate({x - 18} {y - h / 2}) rotate(-90)">{big(0, 0, "more current →", 25)}</g>'
b = axes(80, 440, 290, 290) + line([(80, 440), (330, 190)], 7, f'stroke="{CU}"') + axes(470, 440, 290, 290) + path('M470,440 Q520,300 740,255', w=7, col='#ee7d14') + big(225, 120, 'cool copper wire', 29) + big(615, 120, 'glowing bulb', 29)
save('expl.6.0', 'How the current goes up', b, 'Straight for the wire. For the bulb it bends over')
b = axes(150, 450, 540, 340).replace('x="420.0" y="486"', 'x="615" y="486"') + path('M150,447 L400,445 Q440,440 455,360 L480,140', w=8, col=RED) + line([(425, 440), (425, 462)], 5) + big(425, 492, '2 volts', 28, RED) + big(290, 415, 'almost nothing', 27) + big(620, 230, 'suddenly a lot', 27)
save('expl.6.1', 'A red LED', b)
# --- row, loop, fork, parallel
b = wire([(120, 190), (120, 400), (680, 400), (680, 190), (120, 190)]) + part(290, 190, '10 Ω') + part(510, 190, '10 Ω') + bats(400, 400, 2, 1, 'l') + arrow(150, 150, 225, 150, 7, RED) + big(400, 350, '3 volts', 29) + big(400, 262, '10 + 10 = 20 ohms', 32, TEAL) + big(400, 490, '3 ÷ 20 = 0.15 amperes', 34, RED)
save('expl.7.0', 'Two in a row', b, 'There is only one path, so add the ohms')
b = wire([(120, 250), (120, 440), (680, 440), (680, 250), (120, 250)]) + bulb(260, 250, 0, 1.1) + rect(505, 238, 75, 24, '#6b4a3a', 5) + g(bulb(0, 0, 0, 1.1, base=False), 620, 160, 1, 50) + bats(400, 440, 2, 1, 'l') + big(260, 320, 'dark', 29) + big(540, 320, 'empty holder', 27, RED)
save('expl.7.1', 'One bulb is out', b, 'The path is open, so the other one goes dark too')
pts = [(90, 480)]; x, y = 90, 480
for i in range(9): pts += [(x, y - 38)]; x += 28; y -= 38; pts += [(x, y)]
x += 40; pts += [(x, y)]
for i in range(3): pts += [(x, y + 38)]; x += 30; y += 38; pts += [(x, y)]
x += 45; pts += [(x, y)]
for i in range(6): pts += [(x, y + 38)]; x += 30; y += 38; pts += [(x, y)]
pts[-1] = (x + 20, y)
b = poly(pts, '#e9dcc0') + big(150, 250, '9 up:', 30, TEAL) + big(150, 288, 'battery', 28, TEAL) + big(590, 160, '3 down: 10 ohms', 29, RED) + big(675, 300, '6 down:', 29, RED) + big(675, 336, '20 ohms', 29, RED) + big(400, 535, '3 + 6 = 9', 36)
save('expl.8.0', 'Up 9 volts, and down again', b, 'Each stair is one volt')
def split(a, c1, c2, d): return wire([(40, 300), (250, 300)], 16) + wire([(550, 300), (760, 300)], 16) + wire([(250, 300), (250, 180), (550, 180), (550, 300)], 8) + wire([(250, 300), (250, 420), (550, 420), (550, 300)], 8) + dot(250, 300, 16, RED) + dot(550, 300, 16, RED) + arrow(70, 255, 190, 255, 12, RED) + big(130, 225, a, 34, RED) + arrow(340, 145, 460, 145, 6, RED) + big(400, 120, c1, 34, RED) + arrow(340, 385, 460, 385, 6, RED) + big(400, 365, c2, 34, RED) + arrow(610, 255, 730, 255, 12, RED) + big(670, 225, d, 34, RED)
save('expl.9.0', 'The fork: 0.15 + 0.15 = 0.3', split('0.3 A', '0.15 A', '0.15 A', '0.3 A') + big(250, 470, 'junction', 28) + big(550, 470, 'junction', 28) + big(400, 520, 'two equal branches', 27), 'What goes in comes out')
def person(x, y, f): return circ(x, y - 46, 15, '#c98d62') + rect(x - 15, y - 30, 30, 46, f, 9)
cols = ['#d98a3d', '#4a90d9', '#7ab648', '#c05a8a', '#8a6fd1', '#e8c34a']
def win(x, y): return rect(x - 45, y - 100, 90, 110, '#8a5a3a', 6) + rect(x - 30, y - 85, 60, 50, '#cfe9f7', 4) + person(x, y - 20, '#9aa3b5') + rect(x - 52, y - 32, 104, 42, '#a5714a', 4)
b = win(110, 240) + ''.join(person(200 + i * 62, 230, cols[i % 6]) for i in range(8)) + line([(30, 290), (770, 290)], 3) + win(110, 420) + win(110, 545 - 10) + ''.join(person(200 + i * 62, 410, cols[i % 6]) for i in range(4)) + ''.join(person(200 + i * 62, 525, cols[(i + 4) % 6]) for i in range(4)) + big(600, 400, 'two windows:', 29, TEAL) + big(600, 440, 'twice as many', 29, TEAL) + big(600, 480, 'every minute', 29, TEAL) + big(440, 130, 'one window', 29)
save('expl.10.0', 'The same eight people', b)
b = wire([(50, 220), (50, 400), (290, 400), (290, 220), (50, 220)]) + part(170, 220, '10 Ω', 110) + rect(120, 372, 100, 56, '#4a90d9', 7) + big(170, 410, '6 V', 28, WHITE) + big(170, 180, '0.6 A', 30, RED) + big(170, 475, '0.6 from the battery', 26)
b += wire([(430, 290), (430, 400), (730, 400), (730, 290), (430, 290)]) + wire([(430, 290), (430, 170), (730, 170), (730, 290)]) + part(580, 170, '10 Ω', 110) + part(580, 290, '10 Ω', 110) + rect(530, 372, 100, 56, '#4a90d9', 7) + big(580, 410, '6 V', 28, WHITE) + big(580, 130, '0.6 A', 30, RED) + big(580, 250, '0.6 A', 30, RED) + big(580, 475, '0.6 + 0.6 = 1.2 A', 30, RED) + line([(360, 110), (360, 500)], 3)
save('expl.10.1', 'One path, and two paths', b, 'Like one part with 6 ÷ 1.2 = 5 ohms')
save('expl.11.0', 'All three bulbs: 3 volts ÷ 15 ohms', fork((3, 1, 1), ('0.2 A', '0.1 A', '0.1 A'), thick=(12, 6, 6)), 'A gets all of it. B and C get half each.')
save('expl.11.1', 'Without C: 3 volts ÷ 20 ohms', fork((2, 2, 0), ('0.15 A', '0.15 A', ''), out=True, thick=(9, 9, 4)), 'A is weaker than before, and B is brighter')
b = wire([(150, 290), (150, 470), (650, 470), (650, 290)], 14) + wire([(150, 290), (150, 160), (650, 160), (650, 290)], 14) + wire([(150, 300), (650, 300)], 6) + part(400, 160, '10 Ω', 130) + part(400, 300, '20 Ω', 130) + rect(340, 440, 120, 60, '#4a90d9', 7) + big(400, 482, '6 V', 30, WHITE) + arrow(185, 120, 300, 120, 14, RED) + big(550, 125, '6 ÷ 10 = 0.6 A', 28, RED) + arrow(190, 265, 290, 265, 6, RED) + big(545, 265, '6 ÷ 20 = 0.3 A', 27, RED)
save('expl.12.0', 'Two branches that are not equal', b, 'The harder one still gets its share')
def heat(x, y, n=4): return ''.join(path(f'M{x + i * 34},{y} q-14,-18 0,-34 q14,-16 0,-34', w=5, col=RED) for i in range(n))
b = wire([(300, 380), (180, 380), (180, 200), (620, 200), (620, 380), (500, 380)], 8) + bat(400, 380, 1.5) + heat(345, 180) + heat(350, 325) + line([(150, 130), (650, 470)], 14, f'stroke="{BAD}"') + line([(650, 130), (150, 470)], 14, f'stroke="{BAD}"') + big(400, 525, '1.5 ÷ 0.2 = 7.5 amperes: very hot', 32, BAD)
save('expl.13.0', 'Never do this', b, 'Only a wire, and nothing that holds the current back', BAD)
b = row(170, 260, 460, 190, 1, [2], 1.3) + path('M655,130 L680,160 L735,90', w=14, col='#3f9b57') + big(400, 530, '1.5 ÷ 8 = about 0.2 amperes', 32, TEAL)
save('expl.13.1', 'With a bulb in the path', b, 'The thin wire in the bulb holds the current back')
def flame(x, y, s=1): return g(path('M0,0 C-34,-10 -26,-50 0,-82 C26,-50 34,-10 0,0Z', f='#f2831c', w=4) + path('M0,-4 C-14,-10 -10,-28 0,-44 C10,-28 14,-10 0,-4Z', f=YEL, w=0), x, y, s)
b = wire([(60, 270), (740, 270)], 20) + arrow(90, 310, 210, 310, 7, RED) + flame(400, 250) + big(600, 325, 'the normal current', 28) + wire([(60, 460), (740, 460)], 20) + arrow(90, 498, 210, 498, 7, RED) + arrow(90, 524, 210, 524, 7, RED) + ''.join(flame(310 + i * 60, 440) for i in range(4)) + big(600, 515, 'twice the current', 28)
save('expl.14.0', 'How hot the wire gets', b, '2 × 2 = 4 times the heat')
def pylon(x, y, h, s=1): return line([(x - 28 * s, y), (x - 6 * s, y - h), (x + 6 * s, y - h), (x + 28 * s, y)], 5) + line([(x - 24 * s, y - h * .2), (x + 16 * s, y - h * .5), (x - 10 * s, y - h * .75)], 3) + line([(x + 24 * s, y - h * .2), (x - 16 * s, y - h * .5), (x + 10 * s, y - h * .75)], 3) + line([(x - 50 * s, y - h * .84), (x + 50 * s, y - h * .84)], 5) + ''.join(line([(x + k * 46 * s, y - h * .84), (x + k * 46 * s, y - h * .84 + 24)], 7, 'stroke="#4aa39a"') for k in (-1, 1))
b = f'<rect x="0" y="470" width="800" height="130" fill="#b9dc8a"/>' + rect(20, 370, 100, 100, '#c7cdd8', 4) + rect(38, 300, 24, 70, '#c7cdd8', 2) + pylon(215, 470, 300) + pylon(395, 470, 300) + pylon(545, 470, 210, .75) + line([(655, 470), (655, 330)], 9) + line([(630, 345), (680, 345)], 6) + rect(715, 400, 70, 70, '#f3c58a', 3) + poly([(705, 402), (750, 358), (795, 402)], '#b5523b')
b += path('M100,372 Q140,300 169,242', w=3) + path('M261,242 Q305,280 349,242', w=3) + path('M441,242 Q480,310 510,318', w=3) + path('M580,318 Q610,350 632,345', w=3) + path('M678,345 Q700,375 720,388', w=3)
b += big(305, 130, '800,000 volts', 30, RED) + big(560, 235, '400,000', 28, RED) + big(655, 300, '11,000', 28, RED) + big(735, 345, '230', 28, RED) + big(70, 515, 'power', 25) + big(70, 543, 'station', 25) + big(305, 515, '1,800 kilometres', 27) + big(655, 515, 'street', 25) + big(750, 515, 'home', 25)
save('expl.14.1', 'Many volts for the long way', b, 'Not to scale, and there are more steps in between', INK)
def meter(x, y, t, r=52): return circ(x, y, r, WHITE) + big(x, y + 15, t, 42)
b = wire([(170, 230), (170, 440), (630, 440), (630, 230), (170, 230)]) + bulb(400, 230, 2, 1.2) + bat(400, 440, 1.2, 'l') + meter(630, 340, 'A') + big(705, 432, 'ammeter', 27, INK)
save('expl.15.0', 'Measuring the current', b, 'All the current goes through the meter')
b = wire([(170, 320), (170, 470), (630, 470), (630, 320), (170, 320)]) + bulb(400, 320, 2, 1) + bat(400, 470, 1.1, 'l') + line([(300, 320), (300, 150), (352, 150)], 5, f'stroke="{RED}"') + line([(500, 320), (500, 150), (452, 150)], 5) + meter(400, 140, 'V') + dot(300, 320, 11, RED) + dot(500, 320, 11) + big(530, 130, 'voltmeter', 27, INK, 'start')
save('expl.15.1', 'Measuring the voltage', b, 'The two tips touch the two sides of the bulb')
b = ''
for x, sky, ink, on in ((0, '#cfe9f7', INK, 0), (400, '#39406b', WHITE, 1)):
    b += f'<rect x="{x}" y="75" width="400" height="455" fill="{sky}"/><rect x="{x}" y="470" width="400" height="60" fill="#8ab86a"/>' + line([(x + 200, 470), (x + 200, 190), (x + 290, 190)], 12, 'stroke="#8a93a6"') + rect(x + 255, 190, 80, 24, '#4a4f66', 6) + (f'<path d="M{x + 265},214 L{x + 325},214 L{x + 385},440 L{x + 215},440Z" fill="{YEL}" opacity=".6"/>' if on else '') + circ(x + 200, 182, 15, RED)
    b += big(x + 140, 145, 'sensor', 27, ink) + big(x + 108, 300, 'holds back', 26, ink) + big(x + 108, 335, 'a lot' if on else 'very little', 26, ink)
b += circ(80, 130, 0, YEL)
save('expl.16.0', 'In the day, and in the evening', b, 'Dark: less current through the sensor, and the lamp goes on')
b = path('M290,420 A160,160 0 1 1 510,420', w=46, col=INK) + path('M290,420 A160,160 0 1 1 510,420', w=38, col='#5a6072') + line([(400, 305), (505, 185)], 12, f'stroke="{RED}"') + circ(400, 305, 30, GRY) + wire([(290, 430), (290, 510), (120, 510)]) + line([(400, 335), (400, 510), (680, 510)], 8, f'stroke="{RED}"') + big(118, 250, 'carbon strip', 27) + big(640, 190, 'contact that', 27, RED) + big(640, 224, 'you turn', 27, RED) + big(150, 485, 'current in', 27) + big(600, 485, 'current out', 27)
save('expl.16.1', 'Inside a volume knob', b, 'The further it turns, the more strip the current goes through')
def ion(x, y): return circ(x, y, 15, '#f6b3a8') + big(x, y + 9, '+', 25, RED)
b = ''.join(circ(30 + i * 27, 265, 12, '#f3cf7a') + circ(30 + i * 27, 335, 12, '#f3cf7a') + line([(30 + i * 27, 277), (30 + i * 27, 323)], 3, 'stroke="#b98a2e"') for i in range(28))
for k, x in enumerate((180, 400, 620)): b += (rect(x - 50, 245, 30, 110, '#4f9d86', 10) + rect(x + 20, 245, 30, 110, '#4f9d86', 10) + f'<rect x="{x - 20}" y="250" width="40" height="100" fill="#fff6e0"/>' if k == 0 else rect(x - 40, 245, 38, 110, '#4f9d86', 10) + rect(x + 2, 245, 38, 110, '#4f9d86', 10))
b += ''.join(ion(x, y) for x, y in ((180, 200), (180, 255), (180, 310), (120, 190), (245, 195), (330, 200), (400, 185), (470, 205), (560, 190), (640, 200), (715, 190), (150, 400), (215, 405))) + arrow(180, 330, 180, 385, 6, RED) + big(400, 130, 'outside the cell', 28) + big(560, 420, 'inside the cell', 28) + big(180, 460, 'open gate', 28, RED) + big(400, 395 + 65, 'shut', 28) + big(620, 460, 'shut', 28) + arrow(250, 500, 560, 500, 7, TEAL)
save('expl.17.0', 'Gates in the skin of a nerve cell', b, 'The signal: one gate after another opens')
b = arrow(110, 470, 740, 470, 5) + arrow(110, 470, 110, 120, 5) + path('M300,310 Q480,250 710,170', w=8, col=RED) + line([(300, 310), (300, 470)], 8, f'stroke="{RED}"') + line([(125, 470), (300, 470)], 10, f'stroke="{RED}"') + big(430, 505, 'colder  ←      →  warmer', 27) + f'<g transform="translate(85 300) rotate(-90)">{big(0, 0, "more resistance →", 26)}</g>' + big(330, 400, '269 degrees below zero', 27, INK, 'start') + big(205, 435, 'nothing', 28, RED)
save('expl.18.0', 'Mercury, colder and colder', b, 'Read it from right to left')
b = rect(250, 90, 60, 420, WHITE, 30) + circ(280, 510, 42, RED) + rect(266, 200, 28, 300, RED, 4); Y = lambda t: 130 + (25 - t) * 1.2
for t, s, c in ((25, '+25: a warm room', INK), (0, '0: ice melts', BLUE), (-180, '−180: a ceramic superconductor', RED), (-196, '−196: liquid nitrogen', BLUE), (-269, '−269: mercury', RED)):
    y = Y(t); yt = y + (-12 if t == -180 else 18 if t == -196 else 0); b += line([(310, y), (335, y)], 5) + big(350, yt + 9, s, 27, c, 'start')
save('expl.19.0', 'How cold is that?', b.replace(rect(266, 200, 28, 300, RED, 4), rect(266, 130, 28, 360, RED, 4)), 'Degrees Celsius')
b = arrow(150, 490, 740, 490, 5) + arrow(150, 490, 150, 100, 5) + big(450, 528, 'stronger magnet →', 27) + line([(160, 430), (250, 377), (340, 377), (375, 320), (480, 320), (520, 150), (710, 150)], 8, f'stroke="{RED}"') + big(615, 130, '25,813 ohms', 29) + big(425, 302, '12,906', 28) + big(285, 358, '8,604', 28) + f'<g transform="translate(125 300) rotate(-90)">{big(0, 0, "more resistance →", 26)}</g>' + big(620, 330, 'half of 25,813', 25, TEAL) + big(470, 410, 'a third of 25,813', 25, TEAL)
save('expl.20.0', 'The resistance goes up in steps', b)
b = rect(40, 190, 250, 60, '#7cc4ee', 8) + rect(470, 190, 290, 60, '#7cc4ee', 8) + ''.join(drop(310 + (i % 3) * 18, 250 + i * 38, .9) for i in range(5)) + big(150, 170, 'cut pipe', 28) + wire([(40, 470), (290, 470)], 12) + wire([(470, 470), (690, 470)], 12) + bulb(700, 470, 0, .9) + big(150, 440, 'cut wire', 28) + big(380, 480, 'nothing', 28, RED) + big(590, 330, 'water pours out', 28, BLUE)
save('expl.21.0', 'Cut a pipe, and cut a wire', b)
b = ''
for x, t, e in ((200, 'new', 1), (600, 'old', .06)):
    b += big(x, 110, t + ' battery', 31) + rect(x - 130, 140, 250, 130, '#dcecfa', 14) + rect(x + 120, 180, 20, 50, GRY, 4) + ''.join(el(x - 95 + (i % 6) * 36, 175 + (i // 6) * 58, 13) for i in range(12)) + big(x, 310, '12 electrons', 27, BLUE) + rect(x - 120, 380, 240, 56, WHITE, 8) + rect(x - 120, 380, 240 * e, 56, '#f2a516', 8) + big(x, 480, 'energy', 29)
save('expl.21.1', 'What is gone?', b, 'As many electrons as before. (We drew 12, really there are far more.)')
# --- Fork Test steps
b = bats(260, 180, 2, 1.1) + ''.join(bulb(150 + i * 250, 440, 0, 1.25, 'ABC'[i]) + big(150 + i * 250, 305, '', 20) for i in range(3)) + big(600, 170, 'joined in a row:', 27) + big(600, 205, 'plus to minus', 27) + ''.join(big(150 + i * 250, 530, '2.5 V  0.3 A', 26, TEAL) for i in range(3))
save('setup.e1.0', 'Three bulbs with the same numbers', b)
save('setup.e1.1', 'Bulb A alone', row(170, 250, 460, 210, 2, [3], 1.3, 'A'), 'Look for 10 seconds, then take one clip off')
save('setup.e1.2', 'The fork', fork(q=True), 'The red dots are where the paths split and meet')
save('setup.e1.3', 'Six wires, in this order', fork(nums=True), '3 and 4 both start at the same side of A')
save('setup.e1.4', 'Unscrew C', fork(out=True).replace('xx', '') + big(225, 125, '?', 44, RED) + big(480, 130, '?', 40, RED), 'What do A and B do now?')
b = page(130, 80, 540, 450) + g(fork(thick=(16, 7, 7)), 190, 75, .52) + ''.join(big(160, 420 + i * 42, t, 26, INK, 'start') + line([(300, 424 + i * 42), (640, 424 + i * 42)], 2) for i, t in enumerate(('I thought', 'I saw', 'Why?')))
save('setup.e1.5', '', b, 'Thick: all the current. Thin: half of it')
b = f'<rect x="0" y="75" width="800" height="460" fill="#39406b"/>' + bulb(400, 430, 1, 2) + path('M130,520 C90,360 170,190 340,150 C360,170 340,200 300,220 C240,270 250,400 310,520Z', f='#c98d62', w=5) + path('M670,520 C710,360 630,190 460,150 C440,170 460,200 500,220 C560,270 550,400 490,520Z', f='#c98d62', w=5)
save('setup.e1.6', 'Make a little cave with your hands', b, 'Look at the thin wire. Does it glow a bit?')
# --- push and path
def four(i, x, y, s=1, w=250): n, k = ((1, 1), (2, 1), (1, 2), (2, 2))[i]; return g(row(0, 0, w, 130, n, [0] * k, .75, q=False), x, y, s)
b = ''.join(four(i, 110 + (i % 2) * 340, 170 + (i // 2) * 225, .95) + big(75 + (i % 2) * 340, 130 + (i // 2) * 225, str(i + 1), 38, RED) for i in range(4))
save('setup.e2.0', 'Four circuits', b, 'Which will be brightest, and which weakest?')
for k, (i, j) in enumerate(((0, 1), (2, 3))):
    b = four(i, 60, 230, 1.2) + four(j, 440, 230, 1.2) + big(210, 480, f'circuit {i + 1}', 30) + big(590, 480, f'circuit {j + 1}', 30) + big(210, 120, '?', 44, RED) + big(590, 120, '?', 44, RED)
    save(f'setup.e2.{k + 1}', 'One battery, then two' if k == 0 else 'Two bulbs in a row', b, 'How bright?')
save('setup.e2.3', 'Divide batteries by bulbs', table(60, 110, [150, 160, 130, 240], 76, [['circuit', 'batteries', 'bulbs', 'divided'], ['1', '1', '1', '1 ÷ 1 ='], ['2', '2', '1', '2 ÷ 1 ='], ['3', '1', '2', '1 ÷ 2 ='], ['4', '2', '2', '2 ÷ 2 =']], 28), 'Which answers are the same?')
# --- cups
def cup(x, y, n, s=1, water=None, line_=True):
    b = poly([(-75, -110), (75, -110), (55, 90), (-55, 90)], '#fbfbf7')
    if water: b += f'<path d="M-71,-82 L71,-82 L54,88 L-54,88Z" fill="#9fd3f0"/>'
    if line_: b += dashed([(-71, -82), (71, -82)], RED, 4)
    for i in range(n): b += circ((i - (n - 1) / 2) * 28, 66, 7, INK)
    return g(b, x, y, s)
pencil = lambda x, y, s=1, rot=0: g(rect(-90, -11, 150, 22, '#e8c34a', 2) + poly([(60, -11), (98, 0), (60, 11)], '#f3dcb5') + poly([(86, -4), (98, 0), (86, 4)], INK), x, y, s, rot)
b = ''.join(cup(150 + i * 200, 240, i + 1, 1.1) + big(150 + i * 200, 385, ('one hole', 'two holes', 'three holes')[i], 27) for i in range(3)) + pencil(320, 465, 2) + rect(428, 440, 24, 50, '#8ecae6', 2) + big(640, 455, 'tape, 1 cm', 26) + big(640, 487, 'from the tip', 26) + big(690, 140, 'fill to', 25, RED) + big(690, 168, 'here', 25, RED)
save('setup.a1.0', 'Three cups', b, 'Push the pencil in up to the tape each time')
b = poly([(90, 430), (560, 430), (510, 540), (140, 540)], '#b9d7e8') + cup(300, 230, 0, 1.3, True) + circ(300, 316, 9, INK) + path('M300,318 Q312,390 318,500', w=12, col='#4aa3df') + rect(185, 215, 30, 90, '#c98d62', 14) + ''.join(rect(380, 190 + i * 32, 72, 28, '#c98d62', 14) for i in range(4)) + circ(655, 270, 88, WHITE) + rect(640, 158, 30, 24, GRY, 4) + line([(655, 270), (655, 205)], 7) + line([(655, 270), (700, 290)], 5, f'stroke="{RED}"') + big(655, 410, 'clock on', 28)
save('setup.a1.1', 'Finger off, clock on', b, 'Stop when the stream turns into drops')
save('setup.a1.2', 'Your times', table(50, 110, [150, 170, 170, 210], 84, [['holes', 'first time', 'second time', 'divide'], ['1', '', '', ''], ['2', '', '', '1 hole ÷ 2'], ['3', '', '', '1 hole ÷ 3']], 27), 'How many times faster was it?')
# --- numbers
b = bat(210, 300, 2) + rect(150, 272, 100, 56, WHITE, 28, f'style="stroke:{RED}"') + big(200, 311, '1.5 V', 30) + base(580, 360, 1) + rect(507, 290, 146, 62, 'none', 31, f'style="stroke:{RED};stroke-width:6"') + big(210, 430, 'V: volts, the push', 27, TEAL) + big(580, 500, 'A: amperes, the current', 27, TEAL)
save('setup.a2.0', 'Find the numbers', b)
b = page(60, 130, 430, 330) + big(275, 200, 'volts ÷ amperes', 32) + big(275, 280, '2.5 ÷ 0.3 = 8.3', 40, TEAL) + big(275, 350, 'about 8 ohms', 34) + bulb(635, 400, 2, 2.1) + big(635, 460, '2.5 V  0.3 A', 27)
save('setup.a2.1', 'The resistance of the bulb', b)
b = rect(140, 110, 520, 330, '#4a4f66', 18) + ''.join(bat(400, 175 + i * 100, 1.7, 'rlr'[i]) for i in range(3)) + line([(527, 175), (560, 175), (560, 275), (508, 275)], 9, 'stroke="#c9ced8"') + line([(272, 275), (240, 275), (240, 375), (292, 375)], 9, 'stroke="#c9ced8"') + big(400, 500, '1.5 + 1.5 + 1.5 = 4.5 volts', 36, TEAL)
save('setup.a2.2', 'A toy with three batteries', b, 'The metal strips join plus to minus')
# --- pencil dimmer
def lead(x, y, w, h=18): return rect(x, y - h / 2, w, h, '#3d4254', 6)
def clip(x, y, f): return poly([(x - 13, y - 42), (x + 13, y - 42), (x + 7, y + 8), (x - 7, y + 8)], f)
def dim(x2, lv, t): return wire([(130, 420), (130, 200), (560, 200)]) + wire([(560, 200), (690, 200), (690, 250)]) + wire([(390, 420), (130, 420)]) + bulb(330, 200, lv, 1.2)
b = wire([(200, 200), (110, 200), (110, 440), (260, 440)]) + bats(260, 440, 2, .9, 'l') + wire([(200, 200), (592, 200), (592, 400)]) + bulb(300, 200, 0, 1.05) + lead(415, 440, 200, 9) + wire([(385, 440), (396, 440), (396, 330), (560, 330), (560, 400)]) + clip(592, 434, RED) + clip(560, 434, '#333') + big(520, 486, 'thin pencil lead', 26) + big(650, 395, '1 cm', 28, RED) + big(300, 275, 'bulb', 27)
save('setup.a3.0', 'One path, with a bulb in it', b, 'Batteries, bulb, a bit of pencil lead, and back')
b = rect(70, 330, 660, 70, '#f3dc8a', 4) + ''.join(line([(110 + i * 97, 330), (110 + i * 97, 355)], 4) + big(110 + i * 97, 389, str(i), 26) for i in range(7)) + lead(92, 290, 582, 10) + clip(110, 284, RED) + big(75, 222, 'first clip stays', 27, RED, 'start')
b += ''.join(arrow(110 + c * 97, 480, 110 + c * 97, 410, 6, TEAL) for c in (1, 3, 5)) + big(400, 520, 'second clip: 1, 3 and 5 centimetres', 29, TEAL)
save('setup.a3.1', 'Move the second clip', b, 'Only the lead between the clips counts')
b = table(60, 140, [170, 190], 84, [['length', 'how bright?'], ['1 cm', ''], ['3 cm', ''], ['5 cm', '']], 28) + lead(480, 220, 260, 8) + big(610, 268, 'this lead', 27) + lead(480, 370, 260, 30) + big(610, 430, 'a thick one', 27) + big(610, 480, '?', 44, RED)
save('setup.a3.2', 'What did the light do?', b)
# --- house
def switch(x, y, closed=False, s=1): return g(rect(-50, -14, 100, 36, '#e9dcc0', 4) + dot(-32, 2, 9) + dot(32, 2, 9) + (line([(-32, 2), (32, 2)], 6, 'stroke="#8a93a6"') if closed else line([(-32, 2), (24, -34)], 6, 'stroke="#8a93a6"')), x, y, s)
b = poly([(200, 130), (470, 70), (740, 130)], '#d9694a') + rect(210, 130, 520, 330, '#fdf3da', 2) + line([(383, 130), (383, 460)], 4) + line([(556, 130), (556, 460)], 4) + wire([(110, 250), (110, 165), (720, 165)]) + wire([(110, 330), (110, 430), (720, 430)]) + f'<g transform="translate(110 290) rotate(-90)">{bats(0, 0, 2, .55)}</g>'
for i in range(3): x = 297 + i * 173; b += wire([(x, 165), (x, 430)]) + bulb(x, 300, 0, .85) + f'<g transform="translate({x} 375)">{switch(0, 0, False, .8)}</g>'
save('setup.p1.0', '', b + big(470, 500, 'bulb above, paper-clip switch below', 27), 'Each room has its own path from the top wire to the bottom wire')
b = wire([(300, 480), (50, 480), (50, 160), (750, 160), (750, 480), (500, 480)]) + wire([(50, 320), (750, 320)]) + bats(400, 480, 2, .9, 'l') + bulb(280, 160, 0, .75) + switch(520, 158, False, 1) + bulb(280, 320, 3, .75) + switch(520, 318, True, 1) + big(400, 215, 'second room', 28) + big(400, 375, 'first room', 28)
save('setup.p1.1', 'One room, then the next', b, 'Every room: plus, bulb, switch, minus')
rows = [['switch 1', 'switch 2', 'switch 3', 'which glow?']] + [['closed' if k & 4 else 'open', 'closed' if k & 2 else 'open', 'closed' if k & 1 else 'open', ''] for k in range(8)]
save('setup.p1.2', 'Eight ways', table(60, 80, [160, 160, 160, 200], 51, rows, 24), '2 × 2 × 2 = 8')
b = wire([(80, 260), (80, 450), (720, 450), (720, 260), (80, 260)]) + bulb(190, 260, 0, 1) + bulb(350, 260, 0, 1) + rect(476, 248, 68, 22, '#6b4a3a', 5) + g(bulb(0, 0, 0, 1, base=False), 575, 180, 1, 50) + switch(640, 258, True, .9) + bats(400, 450, 2, .9, 'l') + big(190, 120, '?', 44, RED) + big(350, 120, '?', 44, RED) + big(510, 325, 'unscrewed', 27, RED)
save('setup.p1.3', 'All three on one path', b, 'What do the other two do?')
# --- string of lights
b = wire([(80, 260), (80, 450), (720, 450), (720, 260), (80, 260)]) + bulb(190, 260, 0, 1.1, '1') + rect(366, 248, 68, 22, '#6b4a3a', 5) + g(bulb(0, 0, 0, 1.1, base=False), 440, 170, 1, 40) + bulb(610, 260, 0, 1.1, '3') + big(400, 310, '2', 35) + bats(400, 450, 2, .9, 'l') + big(190, 105, '?', 44, RED) + big(610, 105, '?', 44, RED)
save('setup.ch1.0', 'Three bulbs on one path', b, 'Unscrew one and see')
b = page(70, 90, 660, 430) + ''.join(bulb(210 + i * 190, 250, 0, 1, str(i + 1)) for i in range(3)) + bats(400, 440, 2, .9, 'l') + big(400, 370, '?', 60, RED)
save('setup.ch1.1', 'Draw the wires', b, 'Each bulb needs a way from plus and a way back to minus')
b = wire([(60, 200), (740, 200)]) + wire([(300, 480), (60, 480), (60, 200)]) + wire([(740, 200), (740, 480), (500, 480)]) + wire([(60, 350), (740, 350)]) + bulb(270, 200, 0, .9) + bulb(530, 200, 0, .9) + bulb(400, 350, 0, .9) + bats(400, 480, 2, .8, 'l') + big(200, 170, '1', 32) + big(600, 170, '2', 32) + big(480, 320, '3', 32)
save('setup.ch1.2', 'A mixed plan', b, 'Two bulbs share one path, and the third has its own')
b = page(140, 90, 520, 430) + ''.join(big(170, 160 + i * 115, t, 29, INK, 'start') + line([(170, 210 + i * 115), (630, 210 + i * 115)], 3, 'stroke="#9aa3b5"') for i, t in enumerate(('The best plan:', 'How bright?', 'Which empties the batteries first?')))
save('setup.ch1.3', 'Write it down', b)
# --- game
def card(x, y, n, u, f, s=1): return g(rect(-62, -85, 124, 170, WHITE, 12) + rect(-50, -73, 100, 146, f, 8) + big(0, 5, n, 52) + big(0, 48, u, 21), x, y, s)
V, AM, OH = '#cfe6f5', '#fbd9d3', '#e9dcc0'
b = ''.join(card(x + k * 10, 270 - k * 10, n, u, f, 1.25) for x, n, u, f in ((140, '6', 'volts', V), (380, '2', 'amperes', AM), (620, '3', 'ohms', OH)) for k in range(3)) + ''.join(big(x, 440, '10 cards', 28) for x in (150, 390, 630))
save('setup.g1.0', 'Three piles', b)
b = card(140, 280, '2', 'amperes', AM, 1.25) + big(262, 295, '×', 50) + card(390, 280, '3', 'ohms', OH, 1.25) + big(513, 295, '=', 50) + card(640, 280, '6', 'volts', V, 1.25)
save('setup.g1.1', 'A trio', b, 'Two amperes times three ohms make six volts')
b = rect(60, 80, 680, 460, '#c9a06a', 20) + rect(290, 245, 84, 116, '#4f6fa8', 9) + rect(298, 237, 84, 116, '#5f80bb', 9) + card(470, 300, '9', 'volts', V, .7) + ''.join(card(210 + i * 95, 455, n, u, f, .68) for i, (n, u, f) in enumerate((('6', 'volts', V), ('2', 'amperes', AM), ('3', 'ohms', OH), ('4', 'amperes', AM), ('12', 'volts', V)))) + ''.join(rect(175 + i * 95, 95, 74, 100, '#5f80bb', 8) for i in range(5)) + big(190, 310, 'pile', 28, WHITE) + big(620, 310, 'open card', 28, WHITE)
save('setup.g1.2', '', b, 'Five cards each, one pile and one open card')
b = ''.join(card(x, 180, n, u, f, .95) for x, n, u, f in ((200, '12', 'volts', V), (400, '4', 'amperes', AM), (600, '3', 'ohms', OH))) + ''.join(card(x, 400, n, u, f, .95) for x, n, u, f in ((200, '12', 'volts', V), (400, '?', 'amperes', AM), (600, '6', 'ohms', OH)))
save('setup.g1.3', 'Twice the ohms', b, '12 ÷ 6 = ?')
# --- materials
def led(x, y): return bulb(x, y + 45, 0, .9)
def clipw(x, y): return path(f'M{x - 55},{y + 10} C{x - 20},{y - 70} {x + 20},{y + 70} {x + 55},{y - 10}', w=7, col=RED) + poly([(x - 75, y + 2), (x - 50, y + 2), (x - 52, y + 24), (x - 78, y + 18)], GRY) + poly([(x + 75, y - 2), (x + 50, y - 2), (x + 52, y - 24), (x + 78, y - 18)], GRY)
ICON = {'bat': lambda x, y: rect(x - 62, y - 30, 124, 60, '#3d4254', 6) + bat(x, y, .8), 'bulb': led, 'wire': clipw, 'pencil': lambda x, y: pencil(x, y, .7, -20), 'paper': lambda x, y: page(x - 38, y - 48, 76, 96) + ''.join(line([(x - 24, y - 24 + i * 20), (x + 24, y - 24 + i * 20)], 2) for i in range(4)),
 'cup': lambda x, y: cup(x, y, 0, .5, line_=False), 'tape': lambda x, y: circ(x, y, 40, '#8ecae6') + circ(x, y, 22, '#f0dcae'), 'jug': lambda x, y: path(f'M{x - 34},{y - 46} L{x + 34},{y - 46} L{x + 28},{y + 46} L{x - 28},{y + 46}Z', f='#9fd3f0', w=4) + path(f'M{x + 32},{y - 24} q32,20 -2,48', w=6), 'bowl': lambda x, y: path(f'M{x - 56},{y - 16} L{x + 56},{y - 16} Q{x + 40},{y + 40} {x},{y + 40} Q{x - 40},{y + 40} {x - 56},{y - 16}Z', f='#e6a27e', w=4), 'clock': lambda x, y: circ(x, y, 44, WHITE) + line([(x, y), (x, y - 30)], 5) + line([(x, y), (x + 20, y + 8)], 5, f'stroke="{RED}"'),
 'toy': lambda x, y: rect(x - 62, y - 40, 124, 80, '#4f9d86', 12) + rect(x - 50, y - 28, 100, 56, '#3d4254', 5) + bat(x, y - 13, .55) + bat(x, y + 15, .55, 'l'), 'lead': lambda x, y: ''.join(lead(x - 65, y - 20 + i * 20, 130, 6) for i in range(3)), 'ruler': lambda x, y: rect(x - 70, y - 16, 140, 32, '#f3dc8a', 3) + ''.join(line([(x - 60 + i * 15, y - 16), (x - 60 + i * 15, y - 2)], 2) for i in range(9)),
 'box': lambda x, y: rect(x - 60, y - 24, 120, 64, '#c98d5a', 4) + rect(x - 66, y - 42, 132, 24, '#dba873', 4), 'clip': lambda x, y: path(f'M{x - 30},{y - 8} L{x + 26},{y - 8} q16,10 0,22 L{x - 34},{y + 14} q-20,-16 0,-34 L{x + 32},{y - 20}', w=5, col='#8a93a6'), 'pin': lambda x, y: circ(x, y - 18, 20, '#d9b04a') + line([(x - 4, y), (x - 14, y + 38)], 6, 'stroke="#b98a2e"') + line([(x + 4, y), (x + 14, y + 38)], 6, 'stroke="#b98a2e"'), 'cards': lambda x, y: card(x - 22, y, '6', 'volts', V, .5) + card(x + 22, y + 4, '3', 'ohms', OH, .5)}
P = [('pencil', 'pencil'), ('paper', 'paper')]
for k, L in {'e1': [('bat', '2 batteries in holders'), ('bulb', '3 bulbs in holders'), ('wire', '6 wires with clips')] + P, 'e2': [('bat', '2 batteries in holders'), ('bulb', '2 bulbs in holders'), ('wire', '5 wires with clips')] + P, 'a1': [('cup', '3 equal cups'), ('pencil', 'sharp pencil'), ('tape', 'tape'), ('jug', 'jug of water'), ('bowl', 'bowl or sink'), ('clock', 'clock'), ('paper', 'paper')],
 'a2': [('bat', 'AA battery'), ('bulb', 'torch bulb'), ('toy', 'toy with battery box')] + P, 'a3': [('lead', 'thin pencil leads'), ('bat', '2 batteries in holders'), ('bulb', 'bulb in a holder'), ('wire', '4 wires with clips'), ('ruler', 'ruler')] + P, 'p1': [('box', 'shoebox'), ('bat', '2 batteries in holders'), ('bulb', '3 bulbs in holders'), ('wire', '12 wires with clips'), ('clip', '3 paper clips'), ('pin', '6 paper fasteners'), ('ruler', 'ruler')] + P,
 'ch1': [('bat', '2 batteries in holders'), ('bulb', '3 bulbs in holders'), ('wire', '8 wires with clips')] + P, 'g1': [('cards', '30 cards'), ('paper', 'score sheet')]}.items():
    n = len(L); c = 3; b = ''; rws = math.ceil(n / c); hh = 480 / rws
    for i, (ic, t) in enumerate(L): m = min(c, n - (i // c) * c); x = 400 + (i % c - (m - 1) / 2) * 250; y = 90 + hh * (i // c + .5); b += ICON[ic](x, y - 22) + big(x, y + 62, t, 23)
    save('flow.' + k, 'What you need', b)
# --- flashcards
b = el(130, 200, 34) + el(290, 200, 34) + arrow(95, 200, 30, 200, 7, RED) + arrow(325, 200, 390, 200, 7, RED) + big(210, 290, 'push away', 30) + el(530, 200, 34) + circ(720, 200, 34, '#f6b3a8') + big(720, 216, '+', 44, RED) + arrow(570, 200, 615, 200, 7, TEAL) + arrow(680, 200, 635, 200, 7, TEAL) + big(625, 290, 'pull together', 30) + big(400, 420, 'minus and minus, or plus and plus: push', 29) + big(400, 470, 'minus and plus: pull', 29)
save('term.1', 'Charge', b)
save('term.3', '1 ampere', strip(260, 15) + dashed([(400, 170), (400, 350)], RED, 6) + big(400, 420, '6,000,000,000,000,000,000', 38, RED) + big(400, 470, 'electrons go past in one second', 30))
open(f'{O}/term.4.svg', 'w').write(open(f'{O}/expl.1.0.svg').read().replace('Inside an AA battery', '1.5 volts between the two ends').replace('The crowded ones want to get to the other end', 'The difference pushes'))
for new, old in (('term.0', 'expl.0.0'), ('term.5', 'expl.1.1'), ('term.8', 'expl.2.0'), ('term.13', 'expl.3.0'), ('term.24', 'expl.13.0'), ('term.33', 'expl.17.0')): open(f'{O}/{new}.svg', 'w').write(open(f'{O}/{old}.svg').read())
save('term.6', 'An AA cell', bat(400, 290, 3) + big(240, 430, 'minus end', 32) + big(575, 430, 'plus end', 32))
save('term.10', 'Copper wire joins the parts', row(170, 280, 460, 190, 1, [3], 1.2) + big(165, 235, 'copper wire', 29), 'The current gets through copper easily')
b = circ(400, 255, 150, '#eef4fa') + line([(345, 420), (345, 240), (362, 225)], 6) + line([(455, 420), (455, 240), (438, 225)], 6)
b += path('M360,225 ' + ' '.join(f'c2,-34 18,-34 18,-4 c0,24 -10,24 -8,4' for i in range(8)), w=5, col='#ee7d14') + rect(330, 392, 140, 80, GRY, 6) + ''.join(line([(330, y), (470, y + 12)], 4) for y in (410, 432, 454))
save('term.12', 'Inside a torch bulb', b + line([(445, 200), (590, 150)], 3) + big(600, 158, 'filament', 30, INK, 'start'), 'A very thin wire, wound into a tiny coil')
b = rect(330, 210, 400, 120, '#8ecae6', 50) + rect(430, 238, 150, 64, '#dfe9d8', 8) + big(505, 284, '37.0', 40) + circ(655, 270, 22, WHITE) + poly([(345, 232), (345, 308), (190, 292), (190, 248)], '#bfe3f2') + path('M192,246 L120,246 A24,24 0 0 0 120,294 L192,294Z', f=GRY, w=4)
b += line([(128, 262), (190, 262), (430, 262)], 4, f'stroke="{CU}"') + line([(128, 278), (190, 278), (430, 278)], 4, f'stroke="{CU}"') + circ(124, 270, 13, RED) + line([(124, 288), (150, 390)], 3) + big(60, 420, 'thermistor: a tiny bead', 28, RED, 'start') + big(60, 455, 'inside the metal tip', 28, RED, 'start') + big(505, 190, 'shows the degrees', 28)
save('term.32', 'A digital thermometer', b, 'Two thin wires join the bead to the part that measures')
save('term.9', '1 ohm', wire([(170, 220), (170, 420), (630, 420), (630, 220), (170, 220)]) + part(400, 220, '1 ohm', 160, 70, fs=34) + rect(320, 385, 160, 70, '#4a90d9', 8) + big(400, 432, '1 volt', 34, WHITE) + arrow(190, 170, 300, 170, 8, RED) + big(245, 145, '1 ampere', 30, RED), '1 volt pushes 1 ampere through')
save('term.14', "Ohm's law", rect(70, 150, 660, 130, '#fbd9d3', 16) + big(400, 230, 'amperes = volts ÷ ohms', 42) + big(400, 370, '3 volts ÷ 10 ohms', 38) + big(400, 430, '= 0.3 amperes', 38, TEAL))
save('term.18', 'A loop', row(170, 250, 460, 210, 1, [3], 1.3), 'Closed all the way round, so the bulb glows')
b = rect(60, 210, 190, 110, '#4a90d9', 12) + rect(250, 245, 22, 40, GRY, 4) + big(155, 275, 'battery', 29, WHITE) + arrow(300, 265, 430, 265, 14, '#f2a516') + big(365, 225, 'energy', 29) + bulb(520, 330, 3, 1.4) + arrow(600, 200, 690, 150, 9, '#f2a516') + big(715, 130, 'light', 29) + arrow(600, 290, 690, 320, 9, RED) + big(715, 360, 'heat', 29)
save('term.19', 'Energy', b, 'The battery gives it, and the bulb turns it into light and heat')
b = circ(210, 270, 130, '#8fc6ea') + path('M150,200 Q210,170 240,220 Q290,260 230,300 Q210,360 180,300 Q130,260 150,200Z', f='#8ab86a', w=3) + circ(590, 270, 130, '#d5d8df') + circ(540, 220, 24, '#bcc1cb') + circ(640, 330, 32, '#bcc1cb') + el(210, 270, 26) + el(590, 270, 26) + big(210, 450, 'on the Earth', 30) + big(590, 450, 'on the Moon', 30) + big(400, 285, '=', 70, TEAL)
save('term.38', 'The same everywhere', b, 'Each electron has exactly the same charge')
# --- story, things to spot, roots
def leafr(x, y, r=0): return g('<path class="o" d="M-15,0 Q0,-13 15,0 Q0,13 -15,0Z" fill="#5fae4a" style="stroke-width:2.5"/>', x, y, 1, r)
def channels(n, plank):
    b = f'<rect x="0" y="75" width="800" height="465" fill="#c9b17a"/>' + rect(30, 260, 260, 90, '#7cc4ee', 0) + path('M290,258 L290,120 L760,120 L760,220 L340,220 L340,278 L760,278 L760,318 L340,318 L340,390 L760,390 L760,430 L290,430 L290,350Z', f='#7cc4ee', w=4) + f'<rect x="284" y="264" width="14" height="82" fill="#7cc4ee"/>'
    b += rect(368, 112, 20, 62, '#8a5a3a', 3) + big(400, 105, 'plank', 28) if plank else ''
    R = random.Random(4)
    for k, (y0, y1) in zip(n, ((135, 205), (288, 308), (400, 420))):
        for i in range(k): b += leafr(420 + i * 333 / k, R.uniform(y0, y1), R.uniform(0, 180))
    return b + ''.join(leafr(55 + i % 10 * 24, 275 + i // 10 * 12, i * 37) for i in range(sum(n))) + big(150, 245, 'main channel', 27) + big(570, 255, f'wide: {n[0]} leaves', 27) + big(570, 355, f'narrow: {n[1]} leaves', 27) + big(570, 468, f'long, to Raziya: {n[2]} leaves', 27)
save('story.3', 'The fork from above', channels((35, 15, 10), False), '35 + 15 + 10 = 60 leaves in one minute')
save('story.4', 'The fork from above, with the plank', channels((24, 18, 12), True), '24 + 18 + 12 = 54 leaves in one minute')
b = path('M40,190 Q220,260 400,190 Q580,260 760,190', w=5) + ''.join(g(rect(-9, 0, 18, 16, '#4a4f66', 3) + (''.join(f'<line x1="0" y1="62" x2="0" y2="74" stroke="#f2a516" stroke-width="5" transform="rotate({a} 0 38)"/>' for a in range(-120, 121, 40)) if i != 3 else '') + circ(0, 34, 19, YEL if i != 3 else '#8a93a6'), x, y) for i, (x, y) in enumerate(((95, 210), (175, 226), (265, 226), (345, 211), (455, 211), (535, 226), (625, 226), (705, 211)))) + rect(0, 420, 800, 24, '#a5714a', 0) + ''.join(rect(30 + i * 75, 444, 16, 100, '#a5714a', 0) for i in range(10)) + big(345, 320, 'dark', 29, RED)
save('spot.1', 'One is dark, and the others glow', b, 'So the dark one was not on their only path')
b = path('M120,140 Q330,120 320,230 Q350,270 375,290 Q350,300 340,310 Q372,330 330,352 Q350,400 290,420 Q240,430 230,520 L90,520 L90,200Z', f='#c98d62', w=5) + path('M100,150 Q200,70 300,140 Q260,190 180,190 Q150,260 90,290Z', f=INK, w=4) + dot(270, 215, 7) + path('M110,290 q-26,20 4,48', w=5) + circ(352, 322, 9, '#7a3f33') + ''.join(path(f'M{385 + i * 24},{300 - i * 5} q16,22 0,{44 + i * 10}', w=5, col=BLUE) for i in range(3)) + bulb(620, 450, 3, 2.1) + big(430, 420, 'sound', 29, BLUE) + big(620, 510, 'light', 29, '#b56a00')
save('roots.0', 'Both come from the narrow place', b, 'The small round lips, and the thin wire in the bulb')
print(len([f for f in os.listdir(O) if f.endswith('.svg')]))

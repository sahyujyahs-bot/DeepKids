"""The pictures of sci.electricity.conductors-and-insulators.L4: cards, steps, flashcards, story and things needed.
python3 app/build/drawings_py/rw_conductors_and_insulators_l4.py <out dir>   writes <key>.svg; render with render_svg.js and
add with app/build/add_drawing.py. Everywhere: orange = metal that conducts, blue dot = electron, blue plastic = insulator,
orange ball + = sodium ion, green ball - = chloride ion."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big, TEAL
O = sys.argv[1]
CU, BAT, STEEL, RED, BLUE, GRN, PL, YEL, WATER, SKIN = '#e08a3c', '#3c9a5f', '#c9ced8', '#d23c2a', '#2f6fb5', '#3a9a4a', '#a9d0f0', '#ffd84a', '#bfe3f5', '#a8693f'
WHITE, WOOD, DARK = '#ffffff', '#d9a962', '#3a3f55'
def save(key, title, body, foot=None, bad=False):
    t = big(400, 52, title, 34 if len(title) < 40 else 29) if title else ''
    f = big(400, 580, foot, 27 if len(foot) < 52 else 23, '#b3261e' if bad else TEAL) if foot else ''
    for k in key.split(): open(f'{O}/{k}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); h = 12 + w; st = f'stroke="{col}"'
    p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1))
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def wire(pts, col=CU, w=8): return line(pts, w + 5) + line(pts, w, f'stroke="{col}"')
def batt(x, y, s=1, rot=0): # an AA battery, the bump (+) on the right; x, y is its middle
    return g(rect(-70, -23, 128, 46, BAT, 6) + rect(-70, -23, 30, 46, '#dfe3ea', 6) + rect(58, -11, 12, 22, STEEL, 3) + big(36, 11, '+', 34, WHITE) + big(-55, 10, '−', 30), x, y, s, rot)
def batts(x, y, s=1): return rect(x - 152 * s, y - 32 * s, 304 * s, 64 * s, DARK, 8) + batt(x - 72 * s, y, s) + batt(x + 72 * s, y, s)
def rays(x, y, r, col='#f2a516', n=8): return ''.join(thin(x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 18), y + math.sin(a) * (r + 18), col, 5) for a in [math.pi + k * math.pi / (n - 1) for k in range(n)])
def bulb(x, y, on=True, s=1, dim=False): # x, y = bottom of its base
    c = YEL if on else '#e8ecf2'
    return g((rays(0, -74, 50, n=5 if dim else 8) if on else '') + circ(0, -74, 38, '#f0b25a' if dim else c) + path('M-10,-40 L-8,-70 Q-4,-84 0,-70 Q4,-84 8,-70 L10,-40', w=4, col='#c4541a' if on else '#777') + rect(-16, -40, 32, 40, '#9aa3b5', 4) + thin(-16, -27, 16, -27) + thin(-16, -14, 16, -14), x, y, s)
def led(x, y, on=True, s=1, legs=True, faint=False): # x, y = flat bottom; long leg on the left
    b = (rays(0, -40, 46, RED) if on and not faint else '') + (thin(-10, 0, -10, 62, '#8a90a0', 6) + thin(10, 0, 10, 40, '#8a90a0', 6) if legs else '')
    return g(b + path('M-24,-6 V-42 A24,24 0 0 1 24,-42 V-6 Z', ('#f2897c' if faint else '#ff4a36') if on else '#8c3a34') + rect(-28, -8, 56, 10, '#c9ced8' if not on else '#ffb3a8', 3), x, y, s)
def resistor(x, y, s=1, rot=0): return g(thin(-62, 0, 62, 0, '#8a90a0', 6) + rect(-34, -13, 68, 26, '#ead0a0', 10) + ''.join(f'<rect x="{a}" y="-11" width="8" height="22" fill="{c}"/>' for a, c in ((-20, '#7a4a24'), (-4, '#111'), (12, '#7a4a24'))), x, y, s, rot)
def spoon(x, y, s=1, rot=0): return g(rect(-20, -8, 190, 16, STEEL, 8) + el(-60, 0, 54, 30, STEEL) + el(-60, 0, 36, 17, '#e9ecf1'), x, y, s, rot)
def ruler(x, y, s=1, rot=0): return g(rect(-120, -22, 240, 44, '#f6d76a', 3) + ''.join(thin(-110 + 10 * k, -22, -110 + 10 * k, -4 if k % 5 == 0 else -12, INK, 2) for k in range(23)), x, y, s, rot)
def pencil(x, y, s=1, rot=0): return g(rect(-95, -13, 190, 26, '#f2b01e', 0) + poly([(-95, -13), (-95, 13), (-135, 0)], '#f0d9b0') + poly([(95, -13), (95, 13), (135, 0)], '#f0d9b0') + poly([(-122, -4), (-122, 4), (-137, 0)], INK) + poly([(122, -4), (122, 4), (137, 0)], INK), x, y, s, rot)
def coin(x, y, r=28): return circ(x, y, r, '#d9dde5') + f'<circle cx="{x}" cy="{y}" r="{r * .76}" fill="none" stroke="{INK}" stroke-width="2"/>' + big(x, y + r * .36, '5', r)
def foil(x, y, s=1): return g(path('M-60,-34 L-20,-42 L30,-32 L62,-40 L56,0 L64,34 L10,40 L-30,32 L-62,38 L-54,4Z', '#dfe3ea') + thin(-30, -20, 10, 4, '#9aa3b5') + thin(10, 4, -6, 28, '#9aa3b5') + thin(20, -18, 44, 12, '#9aa3b5'), x, y, s)
def eraser(x, y, s=1): return g(rect(-40, -20, 80, 40, WHITE, 6) + rect(-40, -20, 46, 40, BLUE, 6), x, y, s)
def stick(x, y, s=1, rot=0): return g(rect(-90, -12, 180, 24, '#ecc98e', 12), x, y, s, rot)
def tomato(x, y, s=1): return g(circ(0, 0, 46, '#e0402c') + circ(0, 0, 37, '#f27b5e') + ''.join(g(el(0, -20, 9, 13, '#f9c9a0') + dot(0, -20, 3, '#f7e29a'), 0, 0, 1, k * 72) for k in range(5)), x, y, s)
def news(x, y, s=1, wet=False): return g(rect(-75, -24, 150, 48, '#b9cbd6' if wet else '#f3f1ea', 2) + ''.join(thin(-64, -12 + 9 * k, 64 - 20 * (k % 2), -12 + 9 * k, '#70768a', 3) for k in range(4)), x, y, s)
def finger(x, y, s=1, rot=0, col=SKIN): return g(path('M-120,-26 H-10 A26,26 0 0 1 -10,26 H-120 Z', col) + path('M-24,-20 H-6 A18,18 0 0 1 6,0 H-24Z', '#e9c0a4'), x, y, s, rot)
def hand(x, y, s=1, flip=1, col=SKIN): # a hand seen from the back, fingers to the right; x, y = the tip of the long finger
    b = rect(-250, -38, 110, 72, col, 20) + ''.join(rect(-165, -46 + 24 * k, 165 - (18, 0, 10, 34)[k], 24, col, 12) for k in range(4)) + rect(-176, -42, 60, 84, col, 22).replace('class="o"', '') + g(rect(0, -12, 80, 24, col, 12), -170, -42, 1, -38)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def cup(x, y, w=150, h=170, lvl=.72, f=WATER, lab=None, op=.95): # y = its rim
    a = w * .1; yy = y + h * (1 - lvl); d = a * (1 - lvl)
    return path(f'M{x - w / 2 + d},{yy} H{x + w / 2 - d} L{x + w / 2 - a},{y + h} H{x - w / 2 + a} Z', f, extra=f'opacity="{op}"') + path(f'M{x - w / 2},{y} L{x - w / 2 + a},{y + h} H{x + w / 2 - a} L{x + w / 2},{y}', w=5) + (big(x, y + h + 36, lab, 26) if lab else '')
def ion(x, y, sgn, r=17): return circ(x, y, r, '#f2a23c' if sgn > 0 else '#7cc47a') + big(x, y + r * .55, '+' if sgn > 0 else '−', r * 1.7)
def electron(x, y, r=9): return circ(x, y, r, '#4a8fe0')
def tick(x, y, s=1): return path(f'M{x - 20 * s},{y} L{x - 4 * s},{y + 18 * s} L{x + 26 * s},{y - 22 * s}', w=10 * s, col=GRN)
def cross(x, y, r=24, w=10): return path(f'M{x - r},{y - r} L{x + r},{y + r} M{x + r},{y - r} L{x - r},{y + r}', w=w, col=RED)
def socket(x, y, s=1): return g(rect(-60, -60, 120, 120, '#f4f1e8', 12) + dot(0, -28, 12) + dot(-24, 20, 9) + dot(24, 20, 9), x, y, s)
def plug(x, y, s=1, col='#eef0f4', cord=True): # seen from the pin side: earth pin on top
    return g((path('M0,110 V190', w=20, col=DARK) if cord else '') + path('M-70,-90 H70 A18,18 0 0 1 88,-72 V60 L40,112 H-40 L-88,60 V-72 A18,18 0 0 1 -70,-90Z', col) + circ(0, -48, 20, CU) + circ(-40, 30, 13, CU) + circ(40, 30, 13, CU), x, y, s)
def person(x, y, s=1, shirt='#3f8f4f', arm=None, col=SKIN, arm2=None): # x, y = feet; arms end at the given points (own scale)
    b = rect(-24, -92, 18, 88, '#4a5a8a', 6) + rect(6, -92, 18, 88, '#4a5a8a', 6) + el(-18, -2, 18, 8, DARK) + el(18, -2, 18, 8, DARK)
    for p in (arm or (-46, -110), arm2 or (46, -110)): b += line([(-24 if p[0] < 0 else 24, -168), p], 20) + line([(-24 if p[0] < 0 else 24, -168), p], 13, f'stroke="{col}"') + circ(p[0], p[1], 10, col)
    return g(b + rect(-34, -186, 68, 100, shirt, 16) + circ(0, -222, 34, col) + path('M-35,-222 A35,36 0 0 1 35,-222 Q20,-244 0,-240 Q-20,-244 -35,-222Z', '#26222c') + dot(-12, -220, 4) + dot(12, -220, 4) + path('M-9,-206 Q0,-199 9,-206', w=3), x, y, s)
def mixer(x, y, s=1): # x, y = bottom middle; the base is steel
    return g(rect(-70, -96, 140, 96, STEEL, 12) + circ(0, -40, 20, DARK) + path('M-48,-100 L-58,-220 H58 L48,-100Z', '#dff0f8') + rect(-62, -240, 124, 22, DARK, 6), x, y, s)
def ground(y=480, lab='the ground', lx=130): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="#b98a52"/>' + line([(-10, y), (810, y)]) + (big(lx, y + 62, lab, 26, WHITE) if lab else '')
def tag(x, y, n, col=TEAL): return circ(x, y, 24, col) + big(x, y + 10, n, 28, WHITE)
# the tester: batteries at the bottom, lamp on the left side, gap on top from gx1 to gx2
def tester(lamp='bulb', on=True, dim=False, x1=170, x2=630, yt=210, yb=470, gx1=290, gx2=510, lab=True, faint=False):
    m = (yt + yb) // 2; b = wire([(gx1, yt), (x1, yt), (x1, yb), (x2, yb), (x2, yt), (gx2, yt)]) + batts(400, yb, .8)
    if lamp == 'bulb': b += g(rect(-26, 0, 52, 22, DARK, 4), x1, m + 30) + bulb(x1, m + 32, on, 1, dim)
    if lamp == 'led': b += g(led(0, 0, on, 1, False, faint), x1, m - 22) + resistor(x1, m + 62, .9, 90)
    return b + circ(gx1, yt, 8, CU) + circ(gx2, yt, 8, CU)
# --- cards
save('expl.0.0 term.0', 'A spoon in the gap', tester(on=True) + spoon(365, 210, 1.15) + big(400, 160, 'steel spoon', 27) + big(262, 345, 'bulb', 27, a='start') + big(400, 420, '2 AA batteries', 26), 'The bulb glows: the spoon is a conductor')
save('expl.0.1 term.1', 'A ruler in the gap', tester(on=False) + ruler(400, 210, 1.1) + big(400, 160, 'plastic ruler', 27) + big(262, 345, 'bulb', 27, a='start') + big(400, 420, '2 AA batteries', 26), 'The bulb stays dark: the ruler is an insulator')
def atomC(x, y, s=1):
    b = f'<circle cx="0" cy="0" r="200" fill="#e9f1fb"/>' + circ(0, 0, 44, '#f2a23c') + big(0, 16, '+', 50)
    for a, r in ((30, 88), (205, 92), (80, 160), (150, 155), (255, 165), (330, 158)): b += circ(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), 19, '#4a8fe0') + big(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)) + 10, '−', 30, WHITE)
    return g(b, x, y, s)
save('expl.1.0', 'One atom of carbon', atomC(300, 315, 1) + thin(345, 300, 545, 230) + big(555, 238, 'nucleus (plus)', 27, a='start') + thin(395, 364, 545, 364) + big(555, 372, 'electron (minus)', 27, a='start') + big(555, 408, '6 of them', 27, BLUE, 'start'), 'Not to scale')
def copper(drift, y0=150, rows=4, h=92, n=7, seed=4):
    R = random.Random(seed); b = rect(50, y0 - 50, 700, rows * h + 10, '#fbe6cf', 16)
    for r in range(rows):
        for c in range(n): b += circ(110 + c * 97, y0 + r * h, 25, '#e9a266') + big(110 + c * 97, y0 + 11 + r * h, '+', 32)
    for r in range(rows):
        for c in range(n - 1):
            x, y = 158 + c * 97 + R.randint(-6, 6), y0 + r * h + R.choice((-32, 34)) * (1 if r < rows - 1 else .9)
            a = 0 if drift else R.uniform(0, 6.28); L = 34
            b += arrow(x, y, x + L * math.cos(a), y + L * math.sin(a) * .7, 3, BLUE) + electron(x, y)
    return b
save('expl.2.0', 'Copper wire with no battery', copper(False) + circ(150, 530, 14, '#e9a266') + big(175, 539, 'copper atom (stays)', 24, a='start') + electron(480, 530) + big(500, 539, 'free electron', 24, a='start'))
save('expl.2.1 term.2', 'The same wire joined to a battery', copper(True) + big(60, 92, '− end', 27, BLUE, 'start') + big(740, 92, '+ end', 27, RED, 'end') + circ(150, 530, 14, '#e9a266') + big(175, 539, 'copper atom (stays)', 24, a='start') + electron(480, 530) + big(500, 539, 'free electron', 24, a='start'))
def chain():
    b = ''; P = [(130 + 135 * k, 340 if k % 2 else 250) for k in range(5)]
    def pair(x1, y1, x2, y2):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2; a = math.atan2(y2 - y1, x2 - x1) + math.pi / 2
        return electron(mx + 11 * math.cos(a), my + 11 * math.sin(a)) + electron(mx - 11 * math.cos(a), my - 11 * math.sin(a))
    bd = at = ''
    for k, (x, y) in enumerate(P):
        s = 1 if k % 2 else -1
        for dx in (-34, 34): hx, hy = x + dx, y + s * 108; bd += thin(x, y, hx, hy, '#c9ced8', 20); at += pair(x + dx * .45, y + s * 20, hx - dx * .1, hy - s * 4) + circ(hx, hy, 22, WHITE) + big(hx, hy + 10, 'H', 26)
        if k: bd += thin(*P[k - 1], x, y, '#c9ced8', 20); at += pair(*P[k - 1], x, y)
        at += circ(x, y, 34, '#8d94a8') + big(x, y + 12, 'C', 32, WHITE)
    bd += thin(60, 300, *P[0], '#c9ced8', 20) + thin(*P[4], 740, 300, '#c9ced8', 20)
    return bd + at
save('expl.3.0', 'A small piece of a plastic chain', chain() + thin(192, 312, 170, 486) + big(300, 515, 'a bond: two electrons shared by two atoms', 26), 'No electron is left over to move along')
def cord():
    b = path('M30,250 H420 V390 H30Z', '#3a3f55') + el(420, 320, 24, 70, '#565c78')
    for k, (dy, L) in enumerate(((-44, 250), (-22, 300), (0, 320), (22, 290), (44, 240), (-33, 270), (11, 310), (33, 275))): b += path(f'M420,{320 + dy * .8} C500,{320 + dy} 560,{320 + dy * 1.3} {420 + L},{320 + dy * 2}', w=17) + path(f'M420,{320 + dy * .8} C500,{320 + dy} 560,{320 + dy * 1.3} {420 + L},{320 + dy * 2}', w=11, col=CU)
    return b + thin(200, 250, 200, 190) + big(200, 176, 'plastic coat: insulator', 28, BLUE) + thin(620, 250, 600, 190) + big(590, 176, 'copper: conductor', 28, '#a8560f')
save('expl.3.1', 'A wire with its end cut open', cord())
def salt():
    b = ''
    for r in range(4):
        for c in range(4): b += ion(95 + c * 62, 200 + r * 62, 1 if (r + c) % 2 == 0 else -1, 27)
    b += arrow(345, 295, 425, 295, 8)
    b += rect(450, 150, 310, 300, WATER, 10)
    for x, y, s in ((500, 200, 1), (590, 185, -1), (690, 215, 1), (545, 265, -1), (640, 280, 1), (720, 300, -1), (490, 330, 1), (580, 350, -1), (670, 370, 1), (735, 410, -1), (510, 410, -1), (610, 420, 1)): b += ion(x, y, s, 24)
    return b + big(188, 490, 'dry salt: stuck', 28) + big(605, 490, 'in water: free to move', 28)
save('expl.4.0', 'Salt, dry and in water', salt() + ion(210, 535, 1, 15) + big(235, 544, 'sodium', 24, a='start') + ion(430, 535, -1, 15) + big(455, 544, 'chlorine', 24, a='start'))
def ioncup2(): # batteries have + on the right, so the right wire is the plus one: plus ions go left, minus ions go right
    b = cup(400, 210, 440, 320, .86) + wire([(250, 440), (250, 115), (285, 115)]) + wire([(550, 440), (550, 115), (515, 115)]) + batts(400, 115, .72)
    for x, y in ((380, 300), (480, 335), (400, 410), (500, 470)): b += arrow(x - 20, y, x - 72, y, 5, '#a8560f') + ion(x, y, 1, 20)
    for x, y in ((420, 262), (310, 350), (420, 372), (330, 455)): b += arrow(x + 20, y, x + 72, y, 5, GRN) + ion(x, y, -1, 20)
    return b + big(225, 180, '− wire', 27, a='end') + big(575, 180, '+ wire', 27, a='start')
save('expl.4.1 term.3', 'Ions moving in salt water', ioncup2(), 'Plus goes to minus, and minus goes to plus')
def testcup(x, y, on, inside, w=230, h=220):
    b = cup(x, y, w, h, .84) + inside + wire([(x - 45, y + 150), (x - 45, y - 95), (x - 24, y - 95)], w=6) + wire([(x + 45, y + 150), (x + 45, y - 95), (x + 24, y - 95)], w=6)
    return b + led(x, y - 89, on, .9, False) + g(batts(0, 0, .28), x + 45, y - 45, 1, -90) + resistor(x - 45, y - 42, .68, 90)
def sugar(x, y): return ''.join(circ(x + 15 * math.cos(a), y + 15 * math.sin(a), 8, '#f4d9a0') for a in [k * math.pi / 3 for k in range(6)]) + circ(x, y, 8, '#f4d9a0')
inS = ''.join(sugar(x, y) for x, y in ((130, 360), (210, 340), (225, 420), (165, 300), (285, 370), (140, 430), (270, 440)))
inN = ''.join(ion(x, y, s, 15) for x, y, s in ((530, 340, 1), (600, 300, -1), (600, 365, 1), (670, 345, -1), (535, 420, -1), (600, 435, 1), (668, 420, -1), (680, 382, 1)))
save('expl.5.0', 'Sugar water and salt water', testcup(205, 250, False, inS) + testcup(600, 250, True, inN) + big(205, 515, 'sugar: whole, no charge', 26) + big(600, 515, 'salt: ions', 26) + big(290, 150, 'dark', 26, a='start') + big(690, 150, 'glows', 26, RED, 'start') + big(400, 215, 'batteries', 25) + thin(340, 208, 264, 206) + thin(460, 208, 532, 207) + thin(572, 206, 632, 206) + big(132, 216, 'resistor', 25, a='end') + big(535, 180, 'resistor', 25, a='end'))
def ions(n, x, seed):
    R = random.Random(seed); b = ''; pts = []
    while len(pts) < n:
        p = (x + R.randint(-58, 58), R.randint(262, 412))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 17 for q in pts): pts.append(p)
    return ''.join(circ(px, py, 7, '#f2a23c' if k % 2 else '#7cc47a') for k, (px, py) in enumerate(pts))
save('expl.5.1', 'How many ions are in the water?', ''.join(cup(x, 200, 165, 230, .8, lab=l) + ions(n, x, n) for x, l, n in ((110, 'clean rain', 2), (303, 'filtered', 4), (497, 'tap water', 10), (690, 'sea water', 42))) + arrow(110, 510, 690, 510, 7) + big(400, 556, 'conducts better and better', 28, TEAL))
def grid154():
    b = batt(130, 120, 1) + big(225, 131, '1 battery pushes with 1.5 volts', 28, a='start')
    for r in range(11):
        for c in range(14): b += f'<g transform="translate({62 + c * 52} {196 + r * 29})"><rect class="o" x="-21" y="-9" width="38" height="18" rx="3" fill="{BAT}" style="stroke-width:2"/><rect x="17" y="-4" width="6" height="8" fill="{INK}"/><rect x="-20" y="-8" width="9" height="16" fill="#dfe3ea"/></g>'
    return b
save('expl.6.0 term.8', 'How hard is 230 volts?', grid154(), '154 batteries, joined in one long row: as hard as a wall socket')
def threeR():
    b = ''
    for y, th, w, l in ((165, spoon(385, 165, .95), 26, 'spoon: much less than 1 ohm'), (310, pencil(400, 310, 1), 7, 'pencil lead: some ohms'), (455, ruler(400, 455, 1), 0, 'ruler: a huge number of ohms')):
        b += arrow(150, y, 235, y, 18, '#8a5fc0') + th + (arrow(560, y, 680, y, w, CU) if w else cross(620, y, 20)) + big(400, y + 58, l, 26)
    return b + big(190, 110, 'the same push', 26, '#6a3fa0') + big(630, 110, 'the current', 26, '#a8560f')
save('expl.6.1 term.5', 'The same push on three things', threeR(), 'More ohms, less current')
def drops(pts): return ''.join(g(path('M0,-16 C9,-3 12,4 12,8 A12,12 0 0 1 -12,8 C-12,4 -9,-3 0,-16Z', '#6db4f2'), x, y) for x, y in pts)
save('expl.7.0', 'Dry skin and wet skin, the same push', hand(430, 200, 1.1, -1).replace('scale(-1.2100000000000002', 'scale(-1.1') + arrow(300, 200, 425, 200, 4, RED) + big(150, 175, 'dry skin:', 28) + big(150, 212, 'up to', 26) + big(150, 248, '100,000 ohms', 28) + hand(430, 420, 1.1, -1) + drops(((480, 400), (540, 440), (590, 395), (650, 425), (520, 470))) + arrow(290, 420, 425, 420, 26, RED) + big(140, 395, 'wet skin:', 28) + big(140, 432, 'about', 26) + big(140, 468, '1,000 ohms', 28), 'Red arrow: the current that gets in')
save('expl.7.1 intro.1', 'Two very different pushes', person(215, 480, 1.25, arm2=(64, -130)) + batt(345, 318, .9) + big(215, 540, '1.5 volts', 32) + tick(390, 400, 1.5) + thin(440, 110, 440, 540, '#9aa3b5', 4) + socket(620, 280, 1.9) + cross(620, 280, 130, 16) + big(620, 480, '230 volts', 32) + big(620, 530, 'can kill', 30, RED), None)
def plugcut():
    b = ''
    b += rect(250, 130, 190, 330, PL, 30) + rect(430, 190, 190, 210, '#7fb2dd', 20)
    for y, c, n in ((190, '#3a9a4a', 1), (295, RED, 0), (400, '#33384e', 0)):
        yy = 295 + (y - 295) * .55
        b += path(f'M{90 if n else 130},{y} H300 L440,{yy} H760', w=26 if not n else 32) + path(f'M{90 if n else 130},{y} H300 L440,{yy} H760', w=19 if not n else 25, col=CU) + path(f'M440,{yy} H715', w=34) + path(f'M440,{yy} H715', w=27, col=c)
    b += rect(430, 190, 190, 210, '#7fb2dd', 20, 'fill-opacity=".55"')
    return b + big(110, 120, 'brass pins', 27, '#a8560f') + thin(120, 130, 140, 172) + big(345, 104, 'plastic body', 27, BLUE) + big(530, 165, 'outer coat', 27, BLUE) + thin(690, 372, 690, 430) + big(660, 462, 'a coat on each wire', 27, BLUE) + thin(745, 228, 745, 195) + big(690, 180, 'copper', 27, '#a8560f')
save('expl.8.0', 'A plug and its cord, cut open', plugcut(), 'Orange carries the current. Everything else keeps it in.')
def sw2(x, on):
    a = 9 if on else -9
    return rect(x - 160, 190, 320, 240, '#dceaf7', 18) + wire([(x - 178, 380), (x - 70, 380)], w=14) + wire([(x + 70, 380), (x + 178, 380)], w=14) + g(rect(-66, -24, 132, 48, WHITE, 8), x, 190, 1, a) + rect(x - 8, 222, 16, 108 if on else 84, PL, 3) + rect(x - 88, 340 if on else 306, 176, 20, CU, 5) + (arrow(x - 70, 405, x + 70, 405, 6, RED) if on else big(x, 372, 'air', 27, BLUE)) + big(x, 480, 'on' if on else 'off', 32)
save('expl.8.1', 'Inside a switch', sw2(205, True) + sw2(595, False) + big(400, 130, 'plastic button', 27, BLUE) + thin(310, 140, 265, 180) + thin(490, 140, 535, 180) + big(400, 302, 'metal', 24, '#a8560f') + thin(355, 300, 296, 342) + thin(445, 300, 505, 314), 'Red arrow: the current')
def tower(lab=True, x=560):
    b = ground(520, None) + line([(x - 70, 520), (x - 26, 130), (x + 26, 130), (x + 70, 520)], 9, 'stroke="#7d8596"') + ''.join(line([(x - 26 - k * 11, 130 + k * 98), (x + 37 + k * 11, 228 + k * 98)], 5, 'stroke="#7d8596"') + line([(x + 26 + k * 11, 130 + k * 98), (x - 37 - k * 11, 228 + k * 98)], 5, 'stroke="#7d8596"') for k in range(4))
    b += line([(x + 26, 150), (x - 330, 165), (x - 30, 200)], 9, 'stroke="#7d8596"')
    for k in range(6): b += el(x - 310, 188 + k * 22, 34, 11, '#a8643c')
    return b + path(f'M-10,300 Q{x - 420},318 {x - 310},312 Q{x - 150},330 810,300', w=11) + path(f'M-10,300 Q{x - 420},318 {x - 310},312 Q{x - 150},330 810,300', w=6, col='#d5dae3')
save('expl.8.2 spot.1', 'How a power line hangs', tower() + big(310, 235, 'stack of discs', 27, BLUE, 'start').replace('x="310"', 'x="300"') + big(60, 390, 'bare wire', 27, '#a8560f', 'start') + thin(110, 362, 110, 316) + big(640, 180, 'steel', 27, a='start') + big(640, 212, 'tower', 27, a='start') + big(300, 430, 'air all around', 27, BLUE, 'start'))
def fault(earth):
    b = ground(480) + mixer(270, 400, 1.15) + rect(150, 400, 240, 80, WOOD, 4)
    b += path('M130,120 V350 H215', w=14) + path('M130,120 V350 H215', w=9, col=RED) + circ(222, 350, 11, CU) + big(150, 104, 'live wire, come loose', 25, RED, 'start')
    if earth: b += path('M345,360 H460 V545', w=18) + path('M345,360 H460 V545', w=12, col=GRN) + arrow(490, 380, 490, 530, 16, RED) + big(515, 440, 'earth wire', 28, GRN, 'start') + rect(600, 110, 150, 170, WHITE, 10) + rect(655, 165, 40, 70, DARK, 5) + rect(660, 200, 30, 30, RED, 4) + big(675, 148, 'off', 27) + big(675, 318, 'safety switch', 25) + big(675, 350, 'turns all off', 25)
    else: b += person(560, 480, 1.25, arm=(-166, -98)) + arrow(372, 330, 490, 300, 8, RED) + path('M530,265 V430', w=9, col=RED) + arrow(548, 440, 548, 545, 9, RED) + big(640, 290, 'through', 27, RED, 'start') + big(640, 322, 'the person', 27, RED, 'start')
    return b
save('expl.9.0 term.10', 'No earth wire', fault(False), None)
save('expl.9.1', 'With an earth wire', fault(True), None)
save('term.11', 'The earth wire', ground(480) + mixer(300, 400, 1.15) + rect(180, 400, 240, 80, WOOD, 4) + path('M375,360 H500 V550', w=18) + path('M375,360 H500 V550', w=12, col=GRN) + big(530, 400, 'earth wire', 30, GRN, 'start') + big(110, 250, 'metal body', 27, a='start').replace('x="110"', 'x="40"') + thin(190, 255, 232, 330))
def mainsw(x, y, s=1, off=True): return g(rect(-70, -90, 140, 180, '#eef0f4', 10) + rect(-28, -46, 56, 100, DARK, 6) + rect(-20, 6 if off else -38, 40, 40, RED if off else GRN, 5) + big(0, -58, 'MAIN', 24), x, y, s)
def scene3():
    b = ''.join(rect(x, 110, 236, 380, WHITE, 14) for x in (20, 282, 544)) + tag(60, 150, '1') + tag(322, 150, '2') + tag(584, 150, '3')
    b += mixer(195, 400, .85) + hand(118, 300, .42) + arrow(112, 250, 52, 250, 7, TEAL) + rect(130, 400, 126, 20, WOOD, 3)
    b += mainsw(400, 300, 1.1) + arrow(478, 250, 478, 340, 7, TEAL)
    b += person(650, 440, .95, '#e08a3c', arm2=(56, -96)) + rect(690, 352, 62, 46, '#8a5a34', 6) + path('M700,352 Q721,322 742,352', w=5)
    return b + big(138, 530, 'hand away', 26) + big(400, 530, 'main switch off', 26) + big(662, 530, 'electrician', 26)
save('expl.10.0', 'If something gives you a tingle', scene3())
def rescue():
    b = rect(20, 90, 370, 420, WHITE, 14) + rect(410, 90, 370, 420, WHITE, 14)
    b += rect(40, 400, 110, 110, WOOD, 3) + mixer(95, 400, .6) + person(190, 500, 1.05, '#8a5fc0', arm=(-64, -128)) + person(325, 500, 1.05, '#3f8f4f', arm=(-78, -140)) + cross(262, 350, 46, 14)
    return b + person(510, 500, 1.1, '#3f8f4f', arm2=(74, -150)) + mainsw(655, 320, 1.25) + tick(700, 160, 1.6)
save('expl.10.1', 'Someone is getting a shock', rescue() + big(205, 550, "don't touch them", 29, RED) + big(595, 550, 'main switch off first', 29, GRN))
def dual(x, lamp, on):
    b = cup(x, 330, 200, 180, .8, '#cfe3ee') + wire([(x - 40, 450), (x - 40, 240), (x - 130, 240), (x - 130, 130), (x - 82, 130)], w=6) + wire([(x + 82, 130), (x + 130, 130), (x + 130, 240), (x + 40, 240), (x + 40, 450)], w=6) + batts(x, 130, .55)
    return b + (bulb(x - 130, 268, on, .85) if lamp == 'bulb' else led(x - 130, 214, on, 1, False) + resistor(x + 130, 190, .8, 90)) + big(x, 550, 'bulb: dark' if lamp == 'bulb' else 'LED: glows', 30, INK if lamp == 'bulb' else RED)
save('expl.11.0', 'The same salt water, two lamps', dual(210, 'bulb', False) + dual(595, 'led', True))
def scaleline(words=True):
    b = ''.join(f'<rect x="{40 + k * 9}" y="330" width="10" height="26" fill="rgb({224 - k * 2},{138 + int(k * .5)},{60 + int(k * 1.9)})"/>' for k in range(80)) + rect(40, 330, 720, 26, 'none', 4)
    it = [(75, 'copper', 1, wire([(45, 262), (105, 262)], w=14)), (160, 'steel', 0, spoon(150, 400, .42)), (245, 'pencil lead', 1, pencil(245, 262, .42)), (340, 'sea water', 0, cup(340, 385, 50, 56, .7, '#5fa8d0')), (430, 'tap water', 1, cup(430, 236, 50, 56, .7)), (510, 'wet wood', 0, stick(510, 405, .5) + drops(((490, 385), (530, 382)))), (595, 'plastic', 1, ruler(595, 264, .42)), (665, 'glass', 0, circ(665, 408, 24, '#dff0f5') + circ(658, 400, 7, WHITE)), (735, 'rubber', 1, el(735, 262, 30, 24, '#5a6078') + el(735, 262, 17, 12, '#fff6e0'))]
    for x, n, up, p in it: b += p + thin(x, 300 if up else 356, x, 330 if up else 372, INK, 3) + big(x + (6 if n == 'copper' else 0), 205 if up else 478, n, 24)
    return b
save('expl.11.1', 'One long line', scaleline() + big(40, 120, 'conducts best', 29, '#a8560f', 'start') + big(760, 120, 'conducts least', 29, BLUE, 'end') + arrow(270, 110, 530, 110, 6), 'The gaps are not to scale')
# --- more cards
def sheet():
    b = bd = ''; s = 62; pts = set(); R = random.Random(5)
    cs = [(150 + c * s * 1.732 + (r % 2) * s * .866, 185 + r * s * 1.5) for r in range(3) for c in range(5)]
    for cx, cy in cs:
        v = [(round(cx + s * math.sin(k * math.pi / 3)), round(cy - s * math.cos(k * math.pi / 3))) for k in range(6)]
        for k in range(6): bd += thin(*v[k], *v[(k + 1) % 6], '#9aa3b5', 7); pts.add(v[k])
    q = []
    for p in sorted(pts):
        if all(math.hypot(p[0] - a[0], p[1] - a[1]) > 8 for a in q): q.append(p)
    for x, y in q: b += circ(x, y, 15, '#565c70')
    for cx, cy in cs: b += electron(cx - 10, cy + R.randint(-14, 14), 9) + arrow(cx + 2, cy, cx + 34, cy, 3, BLUE)
    return bd + b
save('expl.12.0', 'Graphite: a flat sheet of carbon', sheet() + circ(140, 500, 14, '#565c70') + big(165, 509, 'carbon atom', 26, a='start') + electron(430, 500) + big(450, 509, 'electron left over', 26, a='start'), 'Each atom joins to three others')
def diamond():
    c = (400, 310); P = [(400, 145), (215, 360), (455, 470), (610, 340)]; b = ''
    for p in P:
        mx, my = (c[0] + p[0]) / 2, (c[1] + p[1]) / 2; a = math.atan2(p[1] - c[1], p[0] - c[0]) + math.pi / 2
        b += thin(*c, *p, '#c9ced8', 24) + electron(mx + 12 * math.cos(a), my + 12 * math.sin(a), 10) + electron(mx - 12 * math.cos(a), my - 12 * math.sin(a), 10)
    return b + ''.join(circ(*p, 40, '#8d94a8') + big(p[0], p[1] + 13, 'C', 36, WHITE) for p in P) + circ(*c, 46, '#565c70') + big(400, 324, 'C', 40, WHITE)
save('expl.12.1', 'Diamond: every electron is in a bond', diamond() + thin(520, 318, 600, 220) + big(610, 205, 'a bond', 27), 'Each atom joins to four others')
def crow(x, y, s=1, wing=False, col='#3b3f52'): # x, y = the wire between her feet
    b = thin(-16, 0, -12, -42, INK, 6) + thin(18, 0, 14, -42, INK, 6) + path('M-118,-40 L-40,-104 Q20,-136 60,-112 Q84,-60 20,-40 Q-30,-28 -118,-40Z', col) + circ(66, -128, 32, col) + poly([(94, -136), (136, -122), (94, -114)], '#26222c') + dot(74, -134, 5, WHITE)
    b += path('M-50,-92 Q0,-100 20,-70 Q-20,-44 -84,-50Z', '#565c78') if not wing else path('M-20,-100 Q-40,-200 30,-262 Q50,-180 40,-104Z', '#565c78')
    return g(b, x, y, s)
def wline(y): return path(f'M-10,{y} H810', w=15) + path(f'M-10,{y} H810', w=9, col='#d5dae3')
save('expl.13.0', 'Both feet on one wire', wline(400) + crow(400, 395, 1.5) + arrow(80, 440, 720, 440, 8, RED) + big(400, 490, 'the current stays in the wire', 28, RED), 'The push is the same under both feet')
save('expl.13.1', 'One wing on a second wire', wline(470) + wline(130) + crow(400, 465, 1.26, True, '#7a5a3a') + path('M436,140 C440,240 400,330 420,455', w=12, col=RED) + arrow(420, 420, 420, 462, 12, RED) + big(620, 205, 'now the current', 28, RED) + big(620, 240, 'goes through her', 28, RED))
def spark(): return ''.join(rect(x, 290, 200, 30, '#8f97a8', 4) for x in (40, 560)) + circ(285, 305, 62, STEEL) + circ(515, 305, 62, STEEL) + path('M347,305 L372,282 L384,318 L408,288 L424,326 L453,305', w=14, col='#f2a516') + path('M347,305 L372,282 L384,318 L408,288 L424,326 L453,305', w=6, col='#fff7c0') + line([(347, 400), (347, 420), (453, 420), (453, 400)], 5) + big(400, 458, '1 centimetre of air', 28) + big(400, 190, 'about 30,000 volts', 32, RED)
save('expl.14.0', 'When air gives way', spark(), 'Two metal balls. The spark is air that conducts for a moment.')
def three4():
    b = ''.join(rect(x, 120, 236, 350, c, 14) for x, c in ((20, '#3d3550'), (282, '#a9bccb'), (544, '#d5ecfa')))
    b += rect(55, 280, 166, 34, '#ff5a2a', 17) + rect(75, 288, 126, 10, '#ffc070', 5) + thin(24, 297, 55, 297, CU, 9) + thin(221, 297, 252, 297, CU, 9)
    b += rect(388, 320, 26, 150, '#6b4a34', 4) + circ(400, 270, 74, '#3f7f4a') + circ(350, 300, 46, '#3f7f4a') + circ(450, 300, 46, '#3f7f4a') + ''.join(thin(x, y, x - 9, y + 26, BLUE, 4) for x, y in ((310, 150), (360, 140), (420, 160), (480, 145), (500, 210), (305, 230), (500, 370), (320, 400)))
    b += circ(710, 180, 34, YEL) + rays(710, 180, 42) + poly([(590, 420), (630, 270), (760, 270), (720, 420)], '#2f5f9f') + ''.join(thin(590 + 40 * t + 43 * k, 420 - 150 * t, 590 + 40 * t + 43 * k, 420 - 150 * t) for k in range(1) for t in (0,)) + thin(633, 420, 673, 270, WHITE, 3) + thin(677, 420, 717, 270, WHITE, 3) + thin(610, 345, 740, 345, WHITE, 3)
    return b + big(138, 515, 'red-hot glass', 27) + big(400, 515, 'a wet tree', 27) + big(662, 515, 'silicon in the Sun', 27)
save('expl.14.1', 'Heat, water and light', three4(), 'All three conduct better than before')
def sil(y, on):
    b = wire([(60, y), (270, y)], w=12) + wire([(530, y), (740, y)], w=12) + rect(270, y - 52, 260, 104, '#8f97b8', 8) + big(400, y + 12, 'silicon', 32, WHITE)
    b += arrow(400, y - 130, 400, y - 62, 8, '#8a5fc0') + big(425, y - 92, 'a small push', 26, '#6a3fa0', 'start') if on else big(400, y - 75, 'no push from the side', 26, '#6a3fa0')
    return b + (arrow(560, y - 32, 720, y - 32, 8, RED) + big(640, y + 48, 'current', 26, RED) if on else big(640, y + 48, 'no current', 26))
save('expl.15.0 term.12', 'A switch with no moving parts', sil(190, False) + sil(430, True), None)
def graph():
    b = arrow(110, 500, 110, 120, 5) + arrow(110, 500, 740, 500, 5) + path('M130,200 Q400,270 560,330 L560,497 H700', w=9, col=RED) + thin(560, 500, 560, 514, INK, 4)
    return b + big(130, 128, 'resistance', 28, a='start') + big(430, 550, 'colder', 28) + big(590, 540, '−269 °C', 28, RED, 'start') + big(640, 470, 'zero', 28, RED) + big(300, 200, 'mercury', 28, RED)
save('expl.16.0', 'The resistance drops all at once', graph())
def floatm(): return path('M180,400 H620 L580,500 H220Z', '#dfe6ee') + el(400, 400, 220, 42, '#cfeaf7') + el(400, 396, 110, 22, DARK) + rect(340, 232, 120, 54, '#9aa3b5', 6) + ''.join(path(f'M{x},{388} q-16,-30 0,-56 t0,-50', w=6, col='#c4d8e6') for x in (215, 265, 545, 590)) + big(400, 268, 'magnet', 26) + thin(460, 395, 640, 320) + big(660, 305, 'superconductor', 26) + big(400, 470, 'very cold liquid', 27) + dashed([(360, 296), (360, 366)], '#8a5fc0', 4) + dashed([(440, 296), (440, 366)], '#8a5fc0', 4) + big(215, 250, 'nothing', 26) + big(215, 282, 'holds it up', 26)
save('expl.16.1 term.13', 'A magnet floating', floatm())
def gatecell():
    b = rect(90, 130, 620, 380, '#cfe9f7', 20) + rect(150, 195, 500, 250, '#e8c34a', 90) + rect(176, 221, 448, 198, '#dff3fb', 70)
    b += rect(300, 180, 60, 56, '#dff3fb', 2) + rect(286, 178, 14, 58, '#8a5fc0', 4) + rect(360, 178, 14, 58, '#8a5fc0', 4) + arrow(330, 150, 330, 290, 7, '#a8560f') + rect(500, 178, 16, 58, '#8a5fc0', 4) + rect(516, 178, 16, 58, '#8a5fc0', 4)
    for x, y in ((230, 160), (400, 160), (440, 160), (600, 162), (120, 300), (680, 330), (330, 325), (490, 290)): b += ion(x, y, 1, 14)
    return b + big(330, 545, 'yellow: a skin of fat', 26, '#8a6a00') + big(400, 300, '', 20) + big(235, 290, '', 20) + big(300, 385, 'salty water', 27, a='start').replace('x="300"', 'x="340"') + big(315, 110, 'open gate', 26, '#6a3fa0') + big(530, 110, 'shut gate', 26, '#6a3fa0') + big(640, 545, 'ions +', 26, '#a8560f')
save('expl.17.0', 'A cell and its gates', gatecell())
def nerve():
    b = ''
    for y, core, wr, seg in ((210, '#9fd0ea', '#f2d98a', True), (420, CU, '#8fa3d8', False)):
        b += path(f'M60,{y} H740', w=36) + path(f'M60,{y} H740', w=28, col=core)
        b += ''.join(rect(110 + k * 150, y - 44, 130, 88, wr, 34) for k in range(3)) if seg else rect(110, y - 40, 430, 80, wr, 6)
        b += path(f'M{100},{y} H{560}', w=1) [:0]
    return b + big(300, 135, 'fat (myelin): insulator', 27, BLUE) + big(655, 168, 'salty water', 26, '#a8560f') + big(655, 268, 'nerve', 32) + big(300, 350, 'plastic: insulator', 27, BLUE) + big(655, 385, 'copper', 26, '#a8560f') + big(655, 482, 'wire', 32)
save('expl.17.1', 'A nerve and a wire', nerve(), 'A conductor inside, an insulator around it')
def mimosa():
    b = path('M400,560 Q392,330 400,120', w=12, col='#6a8f3a')
    def leaf(x, y, d, op):
        st = path(f'M{x},{y} L{x + d * 210},{y - 60}', w=7, col='#6a8f3a'); r = ''
        for k in range(8):
            px, py = x + d * (52 + k * 21), y - 15 - k * 6; L = 34 * op + 6
            for s in (-1, 1): r += g(el(0, -L / 2 - 3, 8, L / 2 + 3, '#5fae4a'), px, py, 1, -d * 16 + (0 if s < 0 else 180) + d * s * -1 * (1 - op) * 62)
        return st + r
    b += leaf(400, 220, 1, 0.15) + leaf(400, 330, -1, .55) + leaf(400, 430, 1, 1)
    b += finger(625, 120, .8, 145) + path('M600,155 L410,212 Q398,260 402,325 L220,278', w=6, col='#f2831e').replace('fill="none"', 'fill="none" stroke-dasharray="14 9"')
    return b + big(690, 210, 'touched leaf:', 25) + big(690, 240, 'folded', 25) + big(140, 400, 'next leaf: starts to fold', 25) + big(640, 470, 'still open', 25) + big(150, 180, 'electric signal', 27, '#c4541a') + thin(240, 190, 395, 240, '#c4541a', 3)
save('expl.18.0', 'A touch-me-not', mimosa())
# --- intro, summary, terms
save('hook', None, path('M20,330 H250 V420 H20Z', '#d8452f') + el(250, 375, 15, 45, '#b3331f') + ''.join(path(f'M252,{352 + k * 11} Q320,{348 + k * 12} 385,{340 + k * 17}', w=13) + path(f'M252,{352 + k * 11} Q320,{348 + k * 12} 385,{340 + k * 17}', w=8, col=CU) for k in range(5)) + thin(130, 330, 130, 270) + big(130, 255, 'plastic', 30) + thin(345, 342, 330, 270) + big(330, 255, 'metal', 30) + thin(425, 90, 425, 530, '#9aa3b5', 4) + rect(660, 190, 110, 150, '#f4f1e8', 10) + rect(693, 225, 44, 80, WHITE, 5) + hand(630, 265, .78) + drops(((500, 262), (540, 300), (575, 252), (600, 292), (520, 340), (585, 345))) + cross(620, 430, 32, 13) + big(600, 130, 'wet hand, switch', 30))
save('intro.0', 'What could close the gap?', tester(on=False, yt=170, yb=390) + big(400, 190, '?', 60, RED) + big(262, 280, 'bulb', 26, a='start') + spoon(110, 480, .7) + ruler(330, 485, .68) + pencil(515, 485, .54) + cup(640, 440, 90, 90, .7) + tomato(740, 490, .75) + big(400, 340, '2 AA batteries', 25))
save('summary', None, g(tester(on=True) + spoon(365, 210, 1.15), -20, 110, .53) + g(tester(on=False) + ruler(400, 210, 1.1), 395, 110, .53) + big(192, 440, 'spoon: glows', 30) + big(607, 440, 'ruler: dark', 30), None)
save('term.4', 'An electric current', g(wire([(150, 180), (650, 180), (650, 440), (150, 440), (150, 180)]) + batts(400, 440, .85) + rect(374, 178, 52, 20, DARK, 4) + bulb(400, 182, True, .95).replace('translate(400 182)', 'translate(400 180)') + ''.join(electron(x, y) for x, y in [(150, 240), (150, 310), (150, 380), (650, 240), (650, 310), (650, 380), (220, 180), (290, 180), (510, 180), (580, 180), (210, 440), (590, 440)]) + arrow(110, 390, 110, 230, 6, BLUE) + arrow(690, 230, 690, 390, 6, BLUE) + arrow(200, 145, 310, 145, 6, BLUE) + arrow(490, 145, 600, 145, 6, BLUE) + big(400, 320, 'electrons move all the way round', 27, BLUE), 0, 45), 'In a ring, from the − end to the + end')
save('term.6', 'A circuit tester', tester(on=False) + big(400, 165, 'the gap', 30, RED) + arrow(350, 190, 302, 206, 4, RED) + arrow(450, 190, 498, 206, 4, RED) + big(262, 345, 'lamp', 27, a='start') + big(400, 420, '2 AA batteries', 26), 'Put a thing in the gap and look at the lamp')
save('term.7', 'A red LED', led(400, 330, True, 2.6) + big(300, 470, 'long leg: +', 28, a='end') + big(500, 430, 'short leg: −', 28, a='start') + big(585, 250, 'far smaller than', 25, a='start') + big(585, 282, 'a torch bulb', 26, a='start'))
save('term.9', 'Mains electricity', ground(500, None) + rect(110, 130, 22, 370, '#8a6a4a', 3) + rect(60, 160, 122, 16, '#8a6a4a', 3) + path('M70,160 Q260,260 440,240', w=5) + path('M170,160 Q300,240 440,228', w=5) + rect(430, 250, 320, 250, '#f7e3bd', 4) + poly([(405, 250), (775, 250), (590, 130)], '#c4543c') + thin(520, 250, 520, 290, INK, 5) + el(520, 296, 58, 9, '#9aa3b5') + rect(630, 340, 80, 160, '#e4eaf2', 8) + thin(630, 400, 710, 400) + thin(695, 360, 695, 385, INK, 5) + big(520, 345, 'fan', 26) + big(590, 440, '', 20) + big(595, 490, 'fridge', 26, a='end') + big(270, 300, '230 volts', 32, RED))
# --- the Water Test
CL = [('A', 'drinking', WATER), ('B', 'tap', '#b5dcec'), ('C', 'sugar', WATER), ('D', 'lemon', '#f3eeb0'), ('E', 'salt', WATER)]
def five(y, lvl, names=True): return ''.join(cup(90 + k * 155, y, 120, 140, lvl, f) + big(90 + k * 155, y + 178, a, 32) + (big(90 + k * 155, y + 210, n, 26) if names else '') for k, (a, n, f) in enumerate(CL))
save('setup.e1.0', 'Guess first', five(100, 0.02).replace('opacity="0.95"', 'opacity="0"') + ''.join(rect(52 + k * 155, 370, 76, 70, WHITE, 6) + big(90 + k * 155, 420, '?', 42, RED) for k in range(5)) + big(400, 490, 'your guess, from 0 to 3', 28), '0 no glow, 1 faint, 2 clear, 3 bright')
def e1b(lamp, on=False, labels=True):
    # card at the top left with two ends hanging below it
    b = batts(470, 490, .85) + wire([(602, 490), (720, 490), (720, 265)], RED)
    if lamp == 'led': b += thin(720, 200, 720, 265, '#8a90a0', 7) + thin(698, 200, 698, 232, '#8a90a0', 7) + led(709, 200, on, 1.15, False) + thin(698, 232, 650, 232, '#8a90a0', 7) + resistor(590, 232, 1.05) + wire([(525, 232), (440, 232), (440, 110), (270, 110), (270, 150)], BLUE)
    else: b += rect(690, 240, 60, 24, DARK, 4) + bulb(720, 242, on, 1) + wire([(690, 252), (440, 252), (440, 110), (270, 110), (270, 150)], BLUE)
    b += wire([(338, 490), (60, 490), (60, 110), (170, 110), (170, 150)], '#565c78')
    return b + thin(170, 150, 170, 330, CU, 9) + thin(270, 150, 270, 330, CU, 9) + rect(100, 150, 240, 90, '#e9d3a4', 4) + ''.join(rect(x - 30, 180, 60, 24, '#fff7dc', 2) for x in (170, 270))
L1 = big(220, 275, 'card', 26)[:0] + big(355, 200, 'card', 26, a='start') + line([(170, 345), (170, 358), (270, 358), (270, 345)], 4) + big(220, 392, 'one finger-width', 25) + big(590, 195, 'resistor', 26) + big(668, 120, 'LED', 27, a='end') + big(740, 250, 'long', 24, a='start') + big(740, 276, 'leg', 24, a='start') + big(470, 548, '2 AA batteries', 26)
save('setup.e1.1', 'The LED tester', e1b('led') + L1)
save('setup.e1.2', 'The same amount of water in each', five(130, .5) + ''.join(big(90 + k * 155, 378, t, 24, TEAL) for k, t in enumerate(('nothing', 'nothing', '1 teaspoon', '1 teaspoon', '1 teaspoon'))) + big(400, 440, 'sugar, lemon juice and salt: one level teaspoon each', 26), 'Drinking water in A, C, D and E. Tap water in B.')
def dip(x=300, lab='A', lamp=True):
    return cup(x, 260, 260, 250, .74, lab=None) + thin(x - 50, 250, x - 50, 420, CU, 9) + thin(x + 50, 250, x + 50, 420, CU, 9) + path(f'M{x - 50},225 Q{x - 60},110 {x - 200},120', w=8, col='#565c78') + path(f'M{x + 50},225 Q{x + 70},110 {x + 230},150', w=8, col=BLUE) + rect(x - 160, 222, 320, 34, '#e9d3a4', 4) + big(x, 490, lab, 40)
save('setup.e1.3', 'Dip, count to five, look', dip(290) + led(600, 240, True, 1.4, False, True).replace('#f2897c', '#c4645a') + path('M520,150 Q600,70 690,150 L672,170 Q600,105 538,170Z', SKIN) + big(600, 300, 'shade the LED', 26) + big(600, 332, 'with your hand', 26) + big(600, 420, 'glow: 0, 1, 2 or 3?', 28, TEAL) + big(400, 552, 'The two ends must not touch each other', 26))
save('setup.e1.4', 'Salt, one pinch at a time', cup(210, 260, 230, 230, .7) + big(210, 460, 'A', 40) + hand(250, 130, .62, 1) + ''.join(dot(x, y, 4, '#8a90a0') for x, y in ((245, 160), (252, 185), (238, 205), (258, 225), (246, 245))) + ''.join(rect(440, 130 + k * 92, 300, 74, WHITE, 8) + big(460, 177 + k * 92, f'pinch {k + 1}:', 28, a='start') + rect(640, 143 + k * 92, 76, 48, '#fff6e0', 5) + big(678, 177 + k * 92, '?', 30, RED) for k in range(4)), 'Stir ten times, dip, and write the score')
save('setup.e1.5', 'Now with the torch bulb', e1b('bulb') + cup(220, 275, 220, 150, .75) + thin(170, 240, 170, 335, CU, 9) + thin(270, 240, 270, 335, CU, 9) + big(220, 405, 'E', 32) + big(640, 130, 'does it light?', 27, RED, 'end') + big(470, 548, '2 AA batteries', 26))
save('setup.e1.6', 'Write it down, clear up', rect(60, 110, 400, 400, WHITE, 6) + ''.join(big(85, 165 + k * 128, t, 27, a='start') + thin(85, 205 + k * 128, 435, 205 + k * 128, '#9aa3b5') for k, t in enumerate(('What I thought', 'What I saw', 'Why'))) + rect(500, 190, 260, 64, DARK, 8) + big(630, 165, 'empty holder', 26) + batt(590, 330, .9) + batt(690, 395, .9) + big(630, 470, 'batteries out', 27), 'Pour the water away. Nobody drinks it.')
# --- Two Testers
def things(): return spoon(110, 140, .8) + coin(300, 140, 34) + foil(440, 140, .9) + pencil(640, 140, .85) + ruler(140, 260, .8) + eraser(320, 260, 1) + stick(470, 260, .8) + tomato(620, 260, 1) + news(140, 370, 1) + finger(360, 370, 1)
NM = ''.join(big(x, y, t, 24) for x, y, t in ((110, 190, 'spoon'), (300, 205, 'coin'), (440, 205, 'foil'), (640, 190, 'pencil'), (140, 312, 'ruler'), (320, 312, 'eraser'), (470, 312, 'dry stick'), (620, 336, 'tomato'), (140, 425, 'newspaper'), (320, 425, 'fingertip')))
save('setup.e2.0', 'Ten things, three piles', things() + NM + ''.join(rect(40 + k * 250, 455, 220, 80, WHITE, 10) + big(150 + k * 250, 488, f'pile {k + 1}', 26) + big(150 + k * 250, 520, t, 23, TEAL) for k, t in enumerate(('lights the bulb', 'only the LED', 'neither'))))
save('setup.e2.1', 'First the torch bulb', tester(on=False, gx1=258, gx2=542) + pencil(400, 210, 1.02) + big(400, 160, 'touch the lead at both tips', 27) + big(262, 345, 'bright, dim or dark?', 27, RED, 'start') + big(400, 420, '2 AA batteries', 26))
def ledloop(on=False, gx1=352, gx2=448):
    b = wire([(gx1, 210), (150, 210), (150, 470), (650, 470), (650, 400)]) + batts(400, 470, .8) + thin(650, 400, 650, 352, '#8a90a0', 7)
    return b + led(639, 350, on, 1.15, False) + line([(628, 352), (628, 374), (560, 374), (560, 340)], 7, 'stroke="#8a90a0"') + resistor(560, 288, .85, 90) + wire([(560, 235), (560, 210), (gx2, 210)]) + circ(gx1, 210, 7, CU) + circ(gx2, 210, 7, CU)
save('setup.e2.2', 'Then the LED, if the bulb was dark', ledloop() + tomato(400, 210, 1.5) + thin(330, 210, 372, 210, CU, 9) + thin(428, 210, 470, 210, CU, 9) + big(400, 122, 'tomato slice', 27) + big(530, 295, 'resistor', 25, a='end') + big(690, 290, 'LED', 27, a='start') + big(300, 360, 'bright, faint', 27, RED) + big(300, 392, 'or dark?', 27, RED) + big(400, 535, 'The long leg goes to the + end', 26))
save('setup.e2.3', 'The same paper, dry and wet', news(205, 250, 1.6) + big(205, 340, 'dry', 32) + arrow(345, 250, 440, 250, 8) + news(600, 230, 1.6, True) + el(600, 360, 150, 34, '#e4eaf2') + el(600, 354, 120, 22, WATER) + drops(((560, 300), (640, 305))) + big(600, 435, 'wet with salt water', 30) + ''.join(thin(x, 120, x, 232, CU, 9) for x in (170, 240, 565, 635)) + big(400, 500, 'The two wire ends, one finger-width apart', 27), 'What does the LED do each time?')
save('setup.e2.4', 'Ten things on one line', line([(50, 300), (750, 300)], 8) + ''.join(rect(52 + k * 71, 330, 58, 58, WHITE, 6) + thin(81 + k * 71, 300, 81 + k * 71, 330) + big(81 + k * 71, 370, '?', 30, RED) for k in range(10)) + big(50, 250, 'conducts best', 30, '#a8560f', 'start') + big(750, 250, 'conducts least', 30, BLUE, 'end'), 'Which of them are hard to place?')
# --- Coin Train
def trk(y=300): return ''.join(rect(144, yy - 22, 520, 44, '#f6d76a', 3) + ''.join(thin(152 + 12.6 * k, yy - 22, 152 + 12.6 * k, yy - (4 if k % 5 == 0 else 12), INK, 2) for k in range(41)) for yy in (y - 54, y + 54))
def coins(y=300, tape=False, x0=170, d=52): return ''.join(coin(x0 + k * d, y, 25) + (rect(x0 + k * d - 11, y - 48, 22, 96, '#fdeeb0', 2, 'fill-opacity=".8"') if tape else '') for k in range(10))
PUSH = coin(112, 300, 25) + finger(84, 300, .8)
save('setup.a1.0', 'Ten coins that can slide', trk() + coins() + PUSH + big(404, 195, 'ruler', 27) + big(404, 420, 'ruler', 27) + big(20, 420, 'push this one in', 26, RED, 'start') + arrow(700, 395, 700, 335, 6, RED) + big(700, 425, 'watch here', 26, RED), 'The tenth coin lies just at the end of the rulers')
save('setup.a1.1', 'Ten coins taped to the table', coins(tape=True) + PUSH + big(20, 420, 'push just as gently', 26, RED, 'start') + big(400, 200, 'a strip of tape over each coin', 27) + arrow(700, 395, 700, 335, 6, RED) + big(700, 425, 'watch here', 26, RED), None)
save('setup.a1.2', 'Which row is which?', g(coins(0, False, 0, 56), 60, 190, 1) + g(coins(0, True, 0, 56), 60, 340, 1) + big(690, 202, '?', 54, RED) + big(690, 352, '?', 54, RED) + wire([(110, 470), (300, 470)], w=20) + big(205, 520, 'copper wire', 28) + rect(470, 452, 210, 38, '#d8452f', 18) + big(575, 520, 'its plastic coat', 28))
# --- Plug Detectives
save('setup.a2.0', 'A plug that is out of the wall', plug(400, 270, 1.6))
save('spot.0', 'A plug that is out of the wall', plug(330, 270, 1.5) + thin(365, 198, 530, 160) + big(540, 168, 'earth pin: thick, long', 26, '#a8560f', 'start').replace('x="540"', 'x="535"') + thin(410, 315, 530, 300) + big(540, 290, 'two current pins', 26, '#a8560f', 'start') + thin(445, 385, 530, 400) + big(540, 410, 'plastic body', 26, BLUE, 'start') + thin(345, 510, 530, 510) + big(540, 519, 'cord', 26, BLUE, 'start'))
save('setup.a2.1', 'Draw it, then colour it', rect(70, 100, 430, 440, WHITE, 6) + plug(285, 270, 1.15, WHITE).replace(CU, WHITE).replace(DARK, WHITE).replace('stroke:#ffffff', 'stroke:#1f2440') + g(rect(-70, -15, 130, 30, '#f2831e', 4) + poly([(60, -15), (60, 15), (92, 0)], '#f2831e'), 630, 220) + big(630, 280, 'conductors', 28, '#a8560f') + g(rect(-70, -15, 130, 30, '#3f7fd0', 4) + poly([(60, -15), (60, 15), (92, 0)], '#3f7fd0'), 630, 380) + big(630, 440, 'insulators', 28, BLUE))
save('setup.a2.2', 'The parts of a torch', batt(170, 170, 1.1) + batt(350, 170, 1.1) + big(260, 235, 'two batteries', 26) + path('M510,170 ' + ' '.join(f'q9,-44 18,0 q-4,40 -2,0' for _ in range(6)), w=5, col='#70768a') + big(565, 235, 'spring', 26) + bulb(700, 205, False, .9) + big(700, 240, 'bulb', 26) + rect(70, 320, 260, 22, STEEL, 3) + big(200, 385, 'metal strip', 26) + rect(420, 300, 110, 50, '#565c78', 8) + rect(450, 288, 40, 26, RED, 5) + big(475, 385, 'switch', 26) + rect(160, 430, 360, 66, '#3f6fb0', 14) + path('M520,430 L580,408 V518 L520,496Z', '#3f6fb0') + big(340, 535, 'plastic case', 26) + big(690, 420, 'Where does', 26, TEAL) + big(690, 452, 'the current go?', 26, TEAL))
# --- Safety Walk
def iron(x, y, s=1): return g(path('M-80,30 H80 V-4 Q40,-26 -20,-26 Q-64,-20 -80,30Z', STEEL) + path('M-30,-26 Q-30,-66 10,-66 H56 V-20', w=18, col=DARK), x, y, s)
def mboard(x, y, s=1, down=None): return g(rect(-90, -64, 180, 128, '#e4e7ee', 10) + rect(-74, -40, 148, 80, '#cfe0ea', 4) + ''.join(rect(-66 + k * 28, -26, 22, 52, WHITE, 3) + rect(-61 + k * 28, -18 if k != down else 2, 12, 18, GRN if k != down else RED, 2) for k in range(5)), x, y, s)
def swpl(x, y, s=1): return g(rect(-46, -56, 92, 112, '#f4f1e8', 8) + rect(-18, -30, 36, 60, WHITE, 4) + thin(-18, 0, 18, 0), x, y, s)
def cordp(x, y, s=1): return g(path('M-70,20 Q-30,-50 10,10 T80,-10', w=22) + path('M-70,20 Q-30,-50 10,10 T80,-10', w=15, col='#565c78'), x, y, s)
def holder(x, y, s=1): return g(thin(0, -70, 0, -34, INK, 6) + rect(-24, -36, 48, 40, DARK, 6) + circ(0, 34, 32, '#fff3b0'), x, y, s)
save('setup.a3.0', 'Six insulators to look for', swpl(135, 165) + plug(400, 150, .55) + cordp(660, 165) + iron(135, 380) + holder(400, 375) + mboard(660, 370, .9) + ''.join(big(x, y, t, 26) for x, y, t in ((135, 262, 'switch'), (400, 285, 'plug'), (660, 262, 'cord'), (135, 462, 'iron handle'), (400, 482, 'bulb holder'), (660, 482, 'meter board cover'))), "Only look, and stay an arm's length away")
save('setup.a3.1', 'Cracked, worn or wet?', plug(140, 235, .9) + path('M62,160 L100,200 L84,240 L120,300', w=6, col=RED) + big(140, 455, 'cracked plug', 27) + path('M290,300 Q400,180 520,280', w=34) + path('M290,300 Q400,180 520,280', w=26, col='#565c78') + path('M375,243 Q405,234 432,240', w=16, col=CU) + big(405, 455, 'coat worn through', 27) + rect(590, 300, 170, 64, '#f4f1e8', 8) + ''.join(dot(x, 332, 7) for x in (620, 645, 700, 725)) + drops(((610, 270), (660, 255), (710, 275), (740, 245))) + path('M585,170 H680 V205', w=14, col='#9aa3b5') + big(675, 455, 'board near water', 27) + ''.join(cross(x, 510, 16, 8) for x in (140, 405, 675)), "Don't touch. Tell a grown-up.", True)
save('setup.a3.2', None, rect(90, 50, 620, 500, WHITE, 8) + big(400, 105, 'Five rules for our home', 34) + ''.join(tag(140, 165 + k * 78, str(k + 1)) + big(185, 175 + k * 78, 'I', 26, a='start') + thin(205, 180 + k * 78, 390, 180 + k * 78, '#9aa3b5') + big(405, 175 + k * 78, 'because', 26, TEAL, 'start') + thin(525, 180 + k * 78, 670, 180 + k * 78, '#9aa3b5') for k in range(5)))
# --- Safe Cable
def gc(x, y, t, c=WHITE, w=120, h=80, fs=24): return rect(x - w / 2, y - h / 2, w, h, c, 8) + ''.join(big(x, y + 9 + (k - (len(t.split('|')) - 1) / 2) * 27, p, fs) for k, p in enumerate(t.split('|')))
OC, IC, DC = '#f6c58e', '#b7d8f3', '#e3d3f2'
save('setup.g1.0', 'What you are building', ''.join(rect(90 + k * 4, 220 - k * 4, 130, 180, WHITE, 8) for k in range(5)) + big(172, 300, 'pile', 28) + big(165, 445, 'pictures up', 25) + ''.join(gc(345 + k * 126, 320, 'conductor', OC, 120, 130, 22) for k in range(4)) + gc(408, 235, 'insulator', IC, 220, 70) + gc(660, 235, 'insulator', IC, 220, 70) + big(555, 440, '4 conductors, 2 insulators across', 26), 'A finished cable')
save('setup.g1.1', 'Say it, and say why', person(150, 500, 1.15) + person(650, 500, 1.15, '#8a5fc0', arm=(-64, -140)) + rect(215, 110, 330, 110, WHITE, 18) + poly([(240, 219), (290, 219), (200, 262)], WHITE) + rect(244, 214, 44, 8, WHITE, 0).replace('class="o"', '') + big(380, 155, 'Conductor, because', 26) + big(380, 188, 'it is a metal.', 26) + gc(400, 350, 'An iron|nail', WHITE, 160, 110, 27) + gc(530, 410, 'back', '#f6e7c0', 110, 76), 'The other player reads the back')
save('setup.g1.2', "'It depends' can go in either place", ''.join(gc(150 + k * 140, 360, 'conductor', OC, 132, 130, 23) for k in range(3)) + rect(504, 295, 132, 130, '#fff6e0', 8, 'stroke-dasharray="10 8"') + big(570, 372, '?', 50, RED) + gc(185, 262, 'insulator', IC, 220, 70) + rect(310, 227, 220, 70, '#fff6e0', 8, 'stroke-dasharray="10 8"') + big(420, 280, '?', 46, RED) + gc(660, 160, 'it depends', DC, 150, 90) + arrow(590, 180, 500, 222, 6, '#8a5fc0') + arrow(670, 212, 610, 288, 6, '#8a5fc0'))
save('setup.g1.3', 'All the cards in one line', gc(90, 300, 'copper', OC) + gc(222, 300, 'nail', OC) + gc(354, 300, 'sea water', OC) + gc(486, 300, 'tap water', DC) + gc(618, 300, 'dry|wood', IC, 120, 80) + gc(734, 300, 'rubber|glove', IC, 100, 80) + big(40, 210, 'best conductor', 28, '#a8560f', 'start') + big(765, 210, 'best insulator', 28, BLUE, 'end') + line([(40, 365), (765, 365)], 7), 'Put the other cards in between')
# --- Quiz board
LY = [150, 230, 310, 390, 470]; MP = [2, 3, 0, 4, 1] # the row of each question's answer; on the back, left and right are swapped
def clip(x, y, d): return g(path('M-34,-9 H24 A9,9 0 0 1 24,9 H-26 A6,6 0 0 1 -26,-3 H16', w=5, col='#70768a'), x, y, 1, 0 if d > 0 else 180)
def front(): return rect(140, 105, 520, 410, '#f7ecd0', 6) + ''.join(clip(140, y, 1) + clip(660, y, -1) + big(185, y + 10, f'question {k + 1}', 26, a='start') + big(615, y + 10, 'answer ' + 'CEABD'[k], 26, a='end') for k, y in enumerate(LY))
save('setup.p1.0', 'The front of the board', front(), 'Ten paper clips on the edges')
def back(lab=False):
    b = rect(140, 105, 520, 410, '#e9d8ae', 6) + ''.join(clip(140, y, 1) + clip(660, y, -1) for y in LY)
    for k, m in enumerate(MP): b += path(f'M640,{LY[k]} L160,{LY[m]}', w=40, col='#fdf3c4') .replace('/>', ' opacity=".95"/>') + path(f'M640,{LY[k]} L160,{LY[m]}', w=22) + path(f'M640,{LY[k]} L160,{LY[m]}', w=16, col='#c4cad6')
    return b
save('setup.p1.1', 'The back of the board', back() + big(400, 92, 'grey is foil, yellow is the tape over it', 25), 'Tape keeps the strips apart where they cross')
def play(on):
    b = g(front(), 250, 50, .64); y1, y2 = 50 + .64 * LY[0], 50 + .64 * LY[2 if on else 1]
    b += wire([(326, y1), (90, y1), (90, 515), (214, 515)], w=6) + wire([(688, y2), (760, y2), (760, 515), (660, 515)], w=6) + batts(330, 515, .75) + wire([(446, 515), (600, 515)], w=6)
    return b + rect(600, 505, 60, 20, DARK, 4) + bulb(630, 507, on, .85)
save('setup.p1.2', 'The right pair', play(True), 'The bulb glows')
save('setup.p1.3', 'A wrong pair', play(False), 'The bulb stays dark')
save('setup.p1.4', 'Name the parts', g(back(), 110, 75, .72) + big(40, 130, 'foil', 27, '#a8560f', 'start') + thin(95, 125, 260, 178) + big(30, 300, 'clip', 27, '#a8560f', 'start') + thin(85, 295, 205, 298) + big(720, 130, 'card', 27, BLUE) + thin(700, 140, 560, 168) + big(720, 300, 'tape', 27, BLUE) + thin(690, 295, 515, 270) + big(230, 520, 'orange word: conductor', 26, '#a8560f') + big(580, 520, 'blue word: insulator', 26, BLUE))
# --- Full Bucket Signal
def mug(x, y, w=260, h=300, lvl=0, line_=True): return (path(f'M{x - w / 2 + 3},{y + h * (1 - lvl)} H{x + w / 2 - 3} V{y + h} H{x - w / 2 + 3}Z', WATER) if lvl else '') + path(f'M{x - w / 2},{y} V{y + h} H{x + w / 2} V{y}', w=6) + (dashed([(x - w / 2 + 6, y + 70), (x + w / 2 - 6, y + 70)], RED, 5) if line_ else '')
save('setup.c1.0', 'Choose the line', mug(240, 160) + line([(90, 160), (78, 160), (78, 230), (90, 230)], 4) + big(240, 265, 'the line', 27, RED) + big(240, 515, 'three finger-widths below the rim', 24) + rect(480, 130, 270, 330, WHITE, 6) + big(615, 180, 'My first idea', 28) + big(615, 330, '?', 90, RED))
save('setup.c1.1', 'Does it light at the line?', mug(220, 190, 260, 300, .78) + thin(190, 130, 190, 285, CU, 9) + thin(245, 130, 245, 285, CU, 9) + rect(180, 168, 76, 40, '#e0b070', 5) + big(217, 125, '', 20) + path('M190,130 V90 H420 V300 H470', w=7, col='#565c78') + path('M245,130 V112 H500 V190 H540', w=7, col=BLUE) + resistor(600, 190, .95) + led(704, 185, True, 1, False, True) + line([(662, 190), (694, 190)], 7, 'stroke="#8a90a0"') + path('M714,188 V300 H640', w=7, col=RED) + batts(560, 300, .55) + big(560, 360, 'batteries, resistor and LED', 25) + big(560, 392, 'stay outside and dry', 25) + big(217, 530, 'tap water, poured slowly', 26))
save('setup.c1.2', 'Make the light brighter', led(140, 300, True, 1.6, False, faint=True) + big(140, 365, 'now', 30) + arrow(205, 260, 262, 260, 8) + rect(280, 110, 250, 400, WHITE, 6) + big(405, 160, 'Our changes', 28) + ''.join(big(310, 245 + k * 100, f'{k + 1}.', 32, a='start') + big(420, 250 + k * 100, '?', 50, RED) for k in range(3)) + arrow(545, 260, 595, 260, 8) + led(695, 300, True, 1.3, False) + big(695, 365, 'brighter', 30), 'Change only one thing at a time')
save('setup.c1.3', 'One for a real place', rect(70, 230, 250, 230, '#33384e', 20) + rect(140, 200, 110, 36, '#565c78', 8) + big(195, 350, 'tank', 32, WHITE) + rect(430, 110, 310, 400, WHITE, 6) + big(585, 160, 'My design', 30) + big(585, 320, '?', 90, RED) + big(585, 430, 'orange: conductors', 25, '#a8560f') + big(585, 465, 'blue: insulators', 25, BLUE), 'Overhead tank, plant saucer, fridge tray?')
# --- story, roots, meter board
def grinder(x, y, s=1): return g(rect(-95, -90, 190, 90, '#c4543c', 12) + circ(60, -44, 13, DARK) + path('M-80,-94 L-88,-190 H88 L80,-94Z', STEEL) + rect(-14, -246, 28, 90, '#8a8f9c', 5) + rect(-60, -256, 120, 16, '#8a8f9c', 5), x, y, s)
def old(x, y, s, arm=None): return person(x, y, s, '#f4efe2', arm=arm, col='#8a5a38').replace('#26222c', '#e8e8ec').replace('#4a5a8a', '#f4efe2')
save('story.0', None, '<rect width="800" height="600" fill="#f1dcb5"/>' + path('M90,110 Q130,60 200,100 Q270,90 262,170 Q290,240 210,250 Q120,270 100,200 Q60,160 90,110Z', '#c9a877').replace('class="o"', '') + rect(430, 90, 150, 130, '#8fb0c4', 4) + ''.join(thin(x, 95, x - 10, 215, '#dcebf4', 3) for x in (455, 480, 505, 530, 560)) + thin(505, 90, 505, 220, INK, 5) + rect(0, 480, 800, 120, '#b9854e', 0) + rect(60, 470, 300, 22, '#3f5a46', 6) + grinder(210, 470, 1.15) + person(430, 520, 1.15, '#d8452f', arm=(-58, -190)) + old(640, 535, 1.45) + path('M615,300 Q600,330 606,380', w=20, col='#e4b04a') + path('M345,300 l16,-14 l2,18 l16,-12', w=5, col='#f2a516'))
save('story.3', None, '<rect width="800" height="600" fill="#f1dcb5"/>' + rect(0, 470, 800, 130, '#b9854e', 0) + person(140, 520, 1.25, '#3f6fb0', arm2=(96, -130)) + path('M105,222 Q86,270 96,330', w=14, col='#26222c') + person(660, 520, 1.15, '#d8452f', arm=(-118, -160)) + cup(400, 330, 170, 180, .74) + thin(368, 300, 368, 430, CU, 8) + thin(432, 300, 432, 430, CU, 8) + path('M368,300 V190 H300', w=7, col=RED) + path('M432,300 V240 H470 V190', w=7, col=BLUE) + batts(232, 190, .42) + path('M168,190 V120 H459 V150', w=7, col='#565c78') + resistor(310, 120, .9) + big(310, 92, 'resistor', 24) + led(470, 190, True, .9, False) + ''.join(dot(x, y, 4, WHITE) for x, y in ((510, 345), (480, 352), (455, 368), (440, 385))) + big(400, 560, 'salt water', 28, WHITE))
def storypath():
    b = '<rect width="800" height="600" fill="#f1dcb5"/>' + rect(520, 0, 290, 440, '#a9c4d4', 0).replace('class="o"', '') + thin(520, 0, 520, 440, INK, 10) + rect(0, 440, 810, 170, '#b98a52', 0) + rect(40, 430, 400, 14, '#3f5a46', 4) + grinder(140, 430, 1) + person(330, 430, 1.1, '#d8452f', arm=(-96, -170))
    b += rect(660, 60, 20, 380, '#8a6a4a', 2) + rect(622, 120, 96, 90, '#8f97a8', 8) + big(670, 174, 'T', 34, WHITE) + path('M690,210 V470', w=6, col='#33384e')
    b += ''.join(path(p, w=9, col=RED).replace('fill="none"', 'fill="none" stroke-dasharray="4 16"') for p in ('M222,262 L305,230', 'M320,240 V430 V515 H690 V430'))
    return b + big(470, 560, 'the way of the current', 27, WHITE) + big(670, 245, '', 20) + big(652, 105, 'transformer', 22, a='end')
save('story.4', None, storypath())
save('roots.0', None, dual(210, 'bulb', False).replace('>bulb: dark<', '><') + dual(595, 'led', True).replace('>LED: glows<', '><') + line([(60, 560), (740, 560)], 8), None)
save('spot.5', 'A meter board', mboard(400, 290, 3, 3) + big(400, 530, 'one small switch has turned off', 28))
# --- things needed
def lay(items, key):
    n = len(items); cols = 4 if n > 6 else 3; rows = -(-n // cols); b = rect(20, 20, 760, 560, '#f3dfb6', 18); cw = 740 / cols; rh = 540 / rows
    for k, (f, name) in enumerate(items):
        r, c = divmod(k, cols); m = n - r * cols if r == rows - 1 else cols; x = 400 + (c - (m - 1) / 2) * cw; y = 30 + r * rh + rh * .42
        ly = min(30 + r * rh + rh * .84 - (12 if '|' in name else 0), y + 95); up = 8 if '|' in name and rows > 2 else 0
        b += g(f, x, y - up, {4: .72, 3: .85}.get(rows, 1)) + ''.join(big(x, ly + j * 25, p, 23) for j, p in enumerate(name.split('|')))
    save(key, None, b)
W3 = ''.join(wire([(-60, -24 + k * 24), (60, -24 + k * 24)], c, 8) for k, c in enumerate((RED, BLUE, '#565c78')))
B2, LED1, RES, BUL = batts(0, 0, .5), led(0, -12, False, .9), resistor(0, 0, .95), rect(-22, 32, 44, 16, DARK, 4) + bulb(0, 34, False, .8)
TAPE = circ(0, 0, 36, '#f6e7a8') + circ(0, 0, 18, '#f3dfb6') ; CARD = rect(-55, -32, 110, 64, '#e9d3a4', 3); PAP = rect(-36, -46, 72, 92, WHITE, 3) + ''.join(thin(-24, -26 + 17 * k, 24, -26 + 17 * k, '#9aa3b5') for k in range(4))
PEN = pencil(0, 0, .42, -25); CUP5 = ''.join(cup(-56 + 28 * k, -30, 40, 52, .02).replace('opacity="0.95"', 'opacity="0"') for k in range(5)); MUG = rect(-32, -36, 60, 72, '#e8b0a0', 6) + path('M28,-20 H48 V16 H28', w=8)
SAL = el(-40, 8, 34, 16, WHITE) + el(40, 8, 34, 16, '#fbf3e0'); LEM = circ(0, 0, 32, '#f7e04a') + circ(0, 0, 25, '#fbf0a0') + ''.join(thin(0, 0, 23 * math.cos(a), 23 * math.sin(a), '#e8c820') for a in [k * math.pi / 4 for k in range(8)])
CLOTH = path('M-50,-30 Q0,-44 50,-30 L44,32 Q0,20 -50,34Z', '#9ac4b0'); SCI = path('M-30,-34 L24,24 M30,-34 L-24,24', w=9, col='#8f97a8') + circ(-32, 32, 13, '#f3dfb6') + circ(32, 32, 13, '#f3dfb6')
CRAY = g(rect(-50, -11, 86, 22, '#f2831e', 3) + poly([(36, -11), (36, 11), (58, 0)], '#f2831e'), 0, -18) + g(rect(-50, -11, 86, 22, '#3f7fd0', 3) + poly([(36, -11), (36, 11), (58, 0)], '#3f7fd0'), 0, 18); TOR = rect(-60, -18, 90, 36, '#3f6fb0', 8) + path('M30,-18 L60,-32 V32 L30,18Z', '#3f6fb0')
DW = cup(-34, -36, 56, 72, .75) + cup(34, -36, 56, 72, .75, '#b5dcec')
lay([(B2, '2 AA batteries|in a holder'), (W3, '3 wires'), (led(-30, -12, False, .8) + led(30, -12, False, .8), '2 red LEDs'), (RES, '100 ohm resistor'), (BUL, 'torch bulb|in a holder'), (CUP5, '5 cups'), (MUG, 'mug for rinsing'), (DW, 'drinking water|and tap water'), (SAL, 'salt and sugar'), (LEM, 'half a lemon'), (spoon(-10, 0, .5), 'teaspoon'), (CARD, 'strip of card'), (TAPE, 'sticky tape'), (CLOTH, 'old cloth'), (PAP + g(PEN, 46, 20, .8), 'table and pencil')], 'flow.e1')
lay([(B2, '2 AA batteries|in a holder'), (W3, '3 wires'), (BUL, 'torch bulb|in a holder'), (LED1, 'red LED'), (RES, '100 ohm resistor'), (spoon(-15, 0, .55), 'steel spoon'), (coin(-34, 0, 24) + foil(36, 0, .6), 'coin and foil'), (ruler(0, -18, .5) + eraser(0, 24, .7), 'ruler and eraser'), (pencil(0, 0, .5), 'pencil, sharp|at both ends'), (stick(0, 0, .6), 'dry wooden stick'), (tomato(0, 0, .8), 'slice of tomato'), (news(0, 0, .75), 'strip of|newspaper'), (el(0, 8, 54, 18, '#e4eaf2') + el(0, 4, 40, 11, WATER), 'salt water|in a saucer'), (PAP + g(PEN, 46, 20, .8), 'table and pencil')], 'flow.e2')
lay([(''.join(coin(-70 + (k % 6) * 28, -18 + (k // 6) * 34, 16) for k in range(11)), '11 coins'), (ruler(0, -24, .7) + ruler(0, 24, .7), '2 rulers'), (TAPE, 'sticky tape')], 'flow.a1')
lay([(plug(0, -18, .42), 'a plug that is|out of the wall'), (TOR, 'a torch that opens'), (PAP, 'paper'), (PEN, 'pencil'), (CRAY, 'orange and|blue crayons')], 'flow.a2')
lay([(rect(-48, -60, 96, 120, '#a8743c', 4) + PAP, 'paper on a board'), (PEN, 'pencil'), (rect(-80, -56, 160, 112, WHITE, 3), 'large sheet'), (CRAY, 'crayons')], 'flow.a3')
lay([(CARD, 'stiff card'), (foil(0, 0, .8), 'kitchen foil'), (TAPE, 'wide sticky tape'), (''.join(clip(-60 + (k % 5) * 30, -18 + (k // 5) * 36, 1).replace('scale(1)', 'scale(.42)') for k in range(10)), '10 steel|paper clips'), (B2, '2 AA batteries|in a holder'), (W3, '3 wires'), (rect(-52, 32, 44, 16, DARK, 4) + bulb(-30, 34, False, .8) + bulb(34, 40, False, .8), 'torch bulb in a|holder, and a spare'), (PAP, 'paper'), (rect(-50, -6, 92, 12, BLUE, 5) + poly([(42, -6), (42, 6), (58, 0)], INK), 'pen'), (SCI, 'scissors')], 'flow.p1')
lay([(B2, '2 AA batteries|in a holder'), (W3, '3 wires'), (LED1, 'red LED'), (RES, '100 ohm resistor'), (BUL, 'torch bulb|in a holder'), (foil(0, 0, .8), 'kitchen foil'), (CARD, 'card'), (TAPE, 'sticky tape'), (rect(-50, -22, 76, 13, '#e0b070', 4) + rect(-50, -4, 76, 13, '#e0b070', 4) + rect(-20, 20, 76, 13, '#e0b070', 4) + rect(-20, 38, 76, 13, '#e0b070', 4), '2 clothes pegs'), (MUG, 'plastic mug'), (cup(0, -36, 64, 76, .75), 'tap water'), (rect(-62, -18, 60, 40, '#f2d24a', 8) + rect(20, -14, 44, 32, '#3f8f4f', 5), 'dry sponge|or bottle cap')], 'flow.c1')

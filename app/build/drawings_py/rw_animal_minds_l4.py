"""Pictures for sci.animals.animal-minds.L4. Run: python3 rw_animal_minds_l4.py <out folder>; writes one svg for each picture key."""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin, tube
from l5_two_strands import big, arrow, TEAL

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
CREAM, SKIN, RED, BLUE, YEL, GREEN, GREY, WOOD = '#fff6e0', '#b9784e', '#e0523c', '#4a9bd9', '#f6c945', '#6fb24c', '#cfd6e2', '#d9a566'


def put(key, body, bg=CREAM):
    open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))


def flip(body, x): return f'<g transform="translate({2 * x} 0) scale(-1 1)">{body}</g>'
def ghost(x, y, r, col='#8a8fa8'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="9 7"/>'
def down(x, y1, y2, col=INK): return thin(x, y1, x, y2 - 16, col, 8) + f'<polygon points="{x},{y2} {x - 16},{y2 - 22} {x + 16},{y2 - 22}" fill="{col}"/>'
def dots(x, y, w, h, pts, f=INK, r=11): return rect(x, y, w, h, '#fff', 12) + ''.join(dot(x + w * a, y + h * b, r, f) for a, b in pts)


SC = {1: [(.45, .5)], 2: [(.3, .35), (.68, .66)], 3: [(.3, .3), (.72, .42), (.42, .74)], 4: [(.25, .25), (.7, .2), (.4, .56), (.76, .76)],
      6: [(.2, .22), (.6, .15), (.82, .42), (.4, .48), (.22, .78), (.68, .8)],
      8: [(.18, .17), (.52, .13), (.83, .24), (.35, .4), (.7, .5), (.18, .66), (.48, .74), (.8, .82)],
      9: [(.17, .15), (.5, .2), (.82, .14), (.32, .43), (.66, .44), (.16, .7), (.46, .66), (.82, .7), (.55, .88)],
      12: [(.16, .12), (.45, .1), (.78, .14), (.3, .31), (.62, .33), (.86, .4), (.14, .5), (.45, .54), (.72, .6), (.22, .76), (.52, .82), (.84, .84)],
      16: [(.14, .1), (.38, .13), (.62, .08), (.86, .14), (.22, .3), (.5, .31), (.76, .33), (.12, .5), (.36, .5), (.62, .53), (.88, .52), (.22, .71), (.48, .73), (.76, .74), (.34, .91), (.66, .92)]}


def bird(x, y, s, body, head, beak='#3a3a44', belly=None, wing=None, legs='#3a3a44', up=0):
    """A bird seen from the side, looking right; (x, y) is between the feet."""
    b = line([(-8, -42), (-12, 0), (-26, 2)], 5) + line([(-12, 0), (4, 2)], 5) + line([(18, -42), (16, 0), (2, 2)], 5) + line([(16, 0), (32, 2)], 5)
    b += poly([(-50, -92), (-140, -52), (-132, -34), (-36, -58)], wing or body) + el(0, -78, 66, 40, body, -18)
    if belly: b += el(22, -72, 36, 24, belly, -30)
    b += el(-22, -80, 48, 24, wing or body, 14) + poly([(78, -140), (116, -128 - up), (78, -118)], beak) + circ(58, -126, 31, head)
    return g(b + dot(68, -133, 5, '#fff') + dot(69, -133, 3.5), x, y, s)


def crow(x, y, s): return bird(x, y, s, '#3a3d4c', '#5b5e70', '#24242c', wing='#2a2c38')
def raven(x, y, s): return bird(x, y, s, '#2e3140', '#2e3140', '#1b1b22', wing='#232531')
def jay(x, y, s): return bird(x, y, s, '#9aa3b5', '#3f7fc4', '#3a3a44', '#e9edf4', '#3f7fc4')


def chick(x, y, s):
    b = line([(-12, -40), (-14, 0), (-28, 2)], 5, 'stroke="#d9822b"') + line([(14, -40), (14, 0), (30, 2)], 5, 'stroke="#d9822b"')
    b += el(0, -74, 56, 44, '#ffe07a') + el(-18, -72, 24, 15, '#f6c945', 15) + poly([(74, -128), (96, -118), (74, -110)], '#f0922e') + circ(46, -120, 32, '#ffe07a')
    return g(b + dot(56, -126, 5), x, y, s)


def bee(x, y, s):
    b = ''.join(line([(k, 16), (k + 6, 34), (k + 16, 40)], 3) for k in (8, 16, 24))
    b += el(-22, 0, 48, 25, '#f2b632') + ''.join(path(f'M{k},{-24 + abs(k + 22) * .22} L{k},{24 - abs(k + 22) * .22}', w=9) for k in (-48, -28, -8))
    b += el(18, -2, 22, 21, '#8a5a24') + circ(48, 0, 17, '#4a3320') + dot(53, -3, 4, '#fff') + line([(56, -14), (70, -32)], 3) + line([(60, -8), (80, -20)], 3)
    return g(b + el(-6, -34, 38, 15, '#dff0fb', 28) + el(14, -36, 28, 12, '#dff0fb', 10), x, y, s)


def ant(x, y, s, leg):
    """Side view, walking left; feet on y. leg: length of the legs; 62 is normal. All six legs start from the thorax."""
    hy = -leg * .9
    b = ''
    for a, c in ((-16, -46), (0, -8), (16, 40)):
        for o, w in ((9, 4), (0, 5)):
            b += line([(a, hy), (a + (c - a) * .55 + o, hy - 12), (c + o * 1.4, 0)], w)
    b += line([(-52, hy - 14), (-76, hy - 34), (-96, hy - 24)], 4) + el(72, hy - 8, 40, 22, '#7a3f22', -10) + circ(32, hy, 8, '#a8562e') + el(0, hy, 27, 14, '#a8562e') + el(-44, hy - 6, 22, 17, '#a8562e')
    return g(b + dot(-50, hy - 9, 4), x, y, s)


def fish(x, y, s, f): return g(poly([(-38, 0), (-66, -20), (-66, 20)], f) + el(0, 0, 44, 22, f) + dot(22, -5, 5), x, y, s)


def cuttle(x, y, s):
    b = path('M-150,0 C-120,-66 40,-66 62,-20 L62,24 C40,62 -120,62 -150,0Z', '#e6c9a4') + path('M-146,4 C-120,46 30,56 58,26 C30,86 -130,80 -146,4Z', '#cfe0ee')
    b += ''.join(path(f'M100,{k * 9} C130,{k * 13} 150,{k * 9} 176,{k * 7 + 6}', w=11, col='#c99b6e') for k in (-2, -1, 0, 1, 2))
    b += el(82, 0, 36, 31, '#d9b184') + circ(84, -6, 11, '#fff8e6') + path('M76,-6 Q80,0 84,-6 Q88,0 92,-6', w=4)
    return g(b + ''.join(el(a, c, 12, 5, '#b98a5c') for a, c in ((-96, -14), (-50, -30), (-10, -14), (-60, 4), (20, -30))), x, y, s)


def person(x, foot, s=1, shirt='#f28c3a', pants='#5b5aa0', arms=((-46, -110), (46, -110)), legs=(-16, 16), hair='short', look=0, skin=SKIN):
    """Feet on `foot`; arms are where the hands are and legs where the feet are, from the middle."""
    b = ''
    if hair == 'plait': b += tube('M-26,-226 C-44,-200 -40,-180 -36,-160' if look >= 0 else 'M26,-226 C44,-200 40,-180 36,-160', 13, '#2a2230')
    for lx in legs:
        b += tube(f'M{lx * .35},-98 L{lx},-10', 20, pants) + el(lx + 8 * look, -6, 18, 8, '#3a3340')
    b += rect(-32, -184, 64, 96, shirt, 20)
    for hx, hy in arms:
        sx = 24 if hx >= 0 else -24
        b += tube(f'M{sx},-168 Q{(sx + hx) / 2 + (10 if hx >= 0 else -10)},{(hy - 168) / 2 + 8} {hx},{hy}', 15, shirt) + circ(hx, hy, 10, skin)
    b += circ(0, -218, 35, skin) + path('M-36,-220 C-40,-268 40,-268 36,-220 C24,-240 -14,-238 -36,-220Z', '#2a2230')
    if hair == 'bun': b += circ(0, -262, 14, '#2a2230')
    ex = 9 * look
    b += dot(-11 + ex, -216, 4) + dot(11 + ex, -216, 4) + path(f'M{-9 + ex},-202 Q{ex},-195 {9 + ex},-202', w=3)
    return g(b, x, foot, s)


def half(x, y, arms, **k):
    """Somebody behind a table whose edge is at y."""
    return person(x, y + 92, 1.25, arms=arms, **k)


def table(y, f='#e8c995'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'
def plate(x, y, w=80): return el(x, y, w, w * .32, '#eef2f7') + el(x, y, w * .7, w * .2, '#dfe6ee')
def raisin(x, y): return el(x, y, 15, 10, '#5a2c3a', 15)
def puff(x, y, r=10): return circ(x, y, r, '#fffdf2')
def timer(x, y, t='3:00'): return rect(x - 62, y - 36, 124, 72, '#2f6fb5', 12) + rect(x - 48, y - 24, 96, 42, '#e9f6d8', 6) + big(x, y + 9, t, 30)
def bowl(x, y, w, h=70): return path(f'M{x - w},{y} C{x - w * .8},{y - h * 1.5} {x + w * .8},{y - h * 1.5} {x + w},{y}Z', '#c5ccd8') + path(f'M{x - w * .6},{y - h * .55} Q{x - w * .45},{y - h * .95} {x - w * .1},{y - h * 1.02}', w=5, col='#fff')
def palm(x, y, h, s=1, broken=False):
    b = tube(f'M{x},{y} Q{x + 14 * s},{y - h / 2} {x + 4 * s},{y - h}', 24 * s, '#5a4a42')
    if broken: return b + poly([(x - 14, y - h), (x - 6, y - h - 34), (x + 4, y - h - 12), (x + 14, y - h - 30), (x + 22, y - h)], '#5a4a42')
    for a in (-165, -140, -95, -55, -20, 10, 170):
        r = math.radians(a); ex, ey = x + 130 * s * math.cos(r), y - h + 95 * s * math.sin(r) + 30 * s
        b += path(f'M{x + 4 * s},{y - h} Q{(x + ex) / 2},{y - h - 62 * s} {ex:.0f},{ey:.0f} Q{(x + ex) / 2},{y - h - 22 * s} {x + 4 * s},{y - h}Z', '#3f6b4c')
    return b


def sheet(x, y, w, h, heads, rows, cols):
    """An empty table: heads over the columns, rows as the first column."""
    b = rect(x, y, w, h, '#fff', 8)
    n = len(rows) + 1; rh = h / n; xs = [x]
    for c in cols: xs.append(xs[-1] + w * c)
    b += ''.join(thin(x, y + rh * i, x + w, y + rh * i) for i in range(1, n)) + ''.join(thin(q, y, q, y + h) for q in xs[1:-1])
    b += ''.join(big((xs[i] + xs[i + 1]) / 2, y + rh / 2 + 9, t, 25) for i, t in enumerate(heads))
    return b + ''.join(big((xs[0] + xs[1]) / 2, y + rh * (i + 1.5) + 9, t, 25) for i, t in enumerate(rows))


# ------------------------------------------------------------------ opening and cards
def screens(balls):
    b = rect(70, 190, 250, 210, '#a9c6a0', 8) + rect(480, 190, 250, 210, '#a9c6a0', 8)
    for x in (130, 195, 260): b += balls(x)
    for x in (565, 645): b += balls(x)
    return b


GROUND = f'<rect class="o" x="-10" y="400" width="820" height="230" fill="#e9d3a6"/>'
put('hook', GROUND + screens(lambda x: circ(x, 70, 27, YEL) + down(x, 108, 176)) + chick(400, 560, 1.15))
put('expl.0.0', GROUND + screens(lambda x: ghost(x, 300, 27, '#4c5f48')) + chick(400, 560, 1.15) + big(195, 165, '3 balls hidden', 32) + big(605, 165, '2 balls hidden', 32))
put('intro', half(200, 400, ((-46, -84), (120, -95)), shirt=BLUE, hair='short', look=1) + half(620, 400, ((-50, -84), (50, -84)), hair='bun', look=-1) + table(400)
    + g(rect(-65, -50, 130, 100, '#fff', 8) + dot(-32, -16, 12) + dot(28, -4, 12) + dot(-8, 26, 12), 395, 352))
put('expl.0', GROUND + ''.join(thin(x, 0, x, y - 32) + circ(x, y, 32, YEL) for x, y in ((90, 300), (190, 260), (290, 310), (600, 290), (710, 250))) + chick(430, 540, 1.7))
put('expl.0.1', rect(95, 200, 120, 120, RED, 2) + rect(235, 200, 120, 120, RED, 2) + ''.join(rect(x, 211, 98, 98, RED, 2) for x in (440, 548, 656)) + big(225, 400, '2 big squares', 32) + big(597, 400, '3 small squares', 32)
    + big(400, 500, 'the same amount of red on both sides', 32, TEAL))
b = ''.join(fish(x, y, .9, '#e0a64a') for x, y in ((110, 210), (170, 300), (90, 380)))
b += ''.join(fish(x, y, .9, '#e0a64a') for x, y in ((590, 160), (690, 190), (570, 240), (670, 275), (740, 330), (580, 335), (660, 390), (560, 430)))
put('expl.0.2', b + fish(370, 300, 1.15, '#e0603c') + arrow(440, 510, 300, INK) + big(130, 480, 'a group of 3', 30) + big(650, 510, 'a group of 8', 30), '#cfe8f5')

coin = lambda x, y: circ(x, y, 32, '#e9c25c') + circ(x, y, 22, '#f5d98a')
put('expl.1', f'<rect width="800" height="600" fill="#e8c995"/>' + ''.join(coin(x, y) for x, y in ((110, 240), (215, 300), (135, 370))) + thin(330, 90, 330, 520, INK, 3)
    + ''.join(coin(x, y) for x, y in ((420, 190), (540, 160), (690, 220), (480, 300), (610, 330), (420, 410), (700, 420))))
b = dots(70, 130, 300, 300, SC[6], r=17) + rect(430, 130, 300, 300, '#fff', 12)
b += ''.join(rect(458, y - 38, 244, 76, '#fff', 38, f'style="stroke:{c}"') + ''.join(dot(x, y, 17) for x in (505, 580, 655)) for y, c in ((215, RED), (345, BLUE)))
put('expl.1.0', b + big(220, 490, '6 dots, scattered', 32) + big(580, 490, '3 and 3', 32))


def pair(a, c, y, lab, h=190):
    return dots(150, y, 190, h, SC[a], RED) + dots(390, y, 190, h, SC[c], RED) + big(245, y + h + 36, str(a), 32) + big(485, y + h + 36, str(c), 32) + big(690, y + h / 2 + 10, lab, 34, TEAL)


put('expl.2', pair(4, 8, 40, 'easy') + pair(8, 9, 320, 'hard'))
put('expl.2.0', pair(1, 2, 40, 'easy') + pair(8, 9, 320, 'hard'))
b = ''
for i, (p, q) in enumerate(((1, 2), (2, 3), (4, 5), (8, 9))):
    x = 60 + i * 185
    b += rect(x, 420 - 260 * p / q, 60, 260 * p / q, '#9cc8e8', 4) + rect(x + 70, 160, 60, 260, BLUE, 4) + big(x + 65, 460, f'{p} to {q}', 30)
put('expl.3', thin(40, 420, 760, 420, INK, 4) + b + arrow(60, 740, 520, TEAL) + big(110, 570, 'easier', 30, TEAL) + big(690, 570, 'harder', 30, TEAL) + big(400, 90, 'small pile and big pile, side by side', 30))
bean = lambda x, y: el(x, y, 15, 11, '#d9a441', 20)


def ring(x, y): return f'<ellipse cx="{x}" cy="{y}" rx="82" ry="62" fill="#fffdf5" stroke="{TEAL}" stroke-width="5"/>' + ''.join(bean(x + a, y + c) for a, c in ((-30, -20), (28, -24), (-24, 22), (32, 20)))


put('expl.3.0', ring(170, 170) + big(400, 180, '4 beans: 1 ring', 32, INK, 'start') + ring(170, 380) + ring(350, 380) + big(470, 390, '8 beans: 2 rings', 32, INK, 'start') + big(400, 540, 'ratio 1 to 2', 38, TEAL))
put('expl.3.1', ring(110, 170) + ring(290, 170) + big(400, 180, '8 beans: 2 rings', 32, INK, 'start') + ring(110, 370) + ring(290, 370) + ring(470, 370) + big(570, 360, '12 beans:', 32, INK, 'start') + big(570, 400, '3 rings', 32, INK, 'start') + big(400, 540, 'ratio 2 to 3', 38, TEAL))
b = ''
for y, n, t in ((50, 16, 'looked longer'), (320, 12, "didn't look longer")):
    b += dots(40, y, 130, 190, SC[8], r=8) + dots(185, y, 130, 190, SC[8], r=8) + arrow(330, 400, y + 95, INK) + dots(415, y, 130, 190, SC[n], RED, 8)
    b += big(178, y + 222, '8, and 8 again', 27) + big(480, y + 222, str(n), 30)
    b += big(675, y + 92, 'the babies', 26, TEAL) + big(675, y + 125, t, 26, TEAL)
put('expl.3.2', b)


def banana(x, y, s=1): return g(path('M-46,-34 C-40,30 20,48 56,8 C60,2 54,-4 48,0 C20,18 -18,6 -30,-38 C-32,-48 -46,-46 -46,-34Z', '#f7d348'), x, y, s)


put('expl.4', ''.join(banana(x, 250, 1.15) + big(x, 380, str(i), 46, RED if i == 5 else INK) for i, x in enumerate(range(100, 720, 150), 1)) + f'<circle cx="700" cy="366" r="40" fill="none" stroke="{RED}" stroke-width="5"/>' + big(400, 500, 'the last number tells you how many', 32, TEAL))
b = ''
for y, lab, t in ((120, ['1', '2', '', '3', '4'], 'one is skipped'), (390, ['1', '2', '3, 4', '5', '6'], 'one is counted twice')):
    b += ''.join(banana(x, y) + big(x, y + 98, n, 36, RED if i == 2 else INK) for i, (x, n) in enumerate(zip(range(100, 720, 150), lab)))
    b += ghost(400, y + 86, 26, RED) if not lab[2] else ''
    b += big(400, y + 155, t, 30, TEAL)
put('expl.4.0', b)


def tunnel(xs, old=None, dish=True):
    b = rect(90, 190, 680, 210, '#fdeecb', 4) + ''.join(rect(x - 14, 192, 28, 206, '#3b57a6', 0) + big(x, 172, str(i), 32) for i, x in enumerate(xs, 1))
    b += el(xs[2] + 46, 384, 30, 11, '#fff') if dish else ''
    return b + bee(90, 295, 1) + (dashed([(old, 196), (old, 440)], RED, 6) + big(old, 476, 'the third stripe was here', 28, RED) if old else '') + big(xs[2] + 46 if not old else 655, 440, 'sugar water', 28)


put('expl.5', rect(340, 130, 400, 300, '#fdeecb', 4) + ''.join(rect(x, 132, 34, 296, '#3b57a6', 0) for x in (400, 490, 580, 670)) + bee(190, 280, 2), '#cfe3c4')
put('expl.5.0', tunnel((230, 330, 430, 530)))
put('expl.5.1', tunnel((200, 360, 560, 735), 430))
SAND = '#f0d9a0'
put('expl.6', rect(-10, 430, 820, 200, '#dfc07f', 0) + ant(420, 450, 2.1, 125), SAND)
b = thin(110, 70, 110, 520, GREEN, 6) + big(110, 50, 'food', 30) + dashed([(470, 70), (470, 520)], INK, 5) + big(470, 50, 'nest', 30)
for y, st, leg, t in ((190, 60, 34, 'shortened legs'), (340, 90, 56, 'normal legs'), (505, 130, 88, 'stilts')):
    b += thin(60, y, 770, y, '#b08d4c', 4) + ''.join(path(f'M{110 + k * st},{y} q{st / 2},-34 {st},0', w=4, col=RED) for k in range(4))
    b += flip(ant(110 + 4 * st + 34, y, .62, leg), 110 + 4 * st + 34) + big(745, y - 62 if leg < 80 else y + 42, t, 26, INK, 'end')
put('expl.6.1', b + big(440, 585, '4 steps each', 30, TEAL), SAND)
SEA = '#bfe0ee'


def boxes(y=330):
    b = rect(430, y - 110, 150, 150, '#e9f6fb', 4) + f'<rect x="425" y="{y - 100}" width="12" height="130" fill="{SEA}"/>' + rect(620, y - 110, 150, 150, '#e9f6fb', 4) + rect(612, y - 112, 18, 154, '#7a8699', 2)
    b += path(f'M480,{y} q30,-34 60,-4 q-6,16 -24,14 q-20,10 -36,-10Z', '#f2b3a0')
    b += path(f'M665,{y - 20} q34,-34 62,6 l16,-10 l-2,26 l-16,-6 q-30,10 -60,-16Z', '#9ab86a') + dot(678, y - 24, 4) + ''.join(thin(688 + k * 11, y, 685 + k * 11, y + 14) for k in range(4)) + thin(668, y - 24, 640, y - 46, INK, 3)
    return b + big(505, y + 84, 'prawn piece', 28) + big(505, y + 118, 'open now', 28, TEAL) + big(695, y + 84, 'live shrimp', 28) + big(695, y + 118, 'opens later', 28, TEAL)


put('expl.7.1', cuttle(210, 320, 1.05) + boxes(), SEA)
put('expl.7', cuttle(250, 340, 1.5) + timer(640, 150, '2:00') + path('M560,400 q40,-44 80,-5 q-8,20 -32,18 q-26,12 -48,-13Z', '#f2b3a0'), SEA)
put('expl.8', half(260, 400, ((-50, -84), (50, -84)), hair='plait', look=1) + table(400) + plate(420, 470, 90) + rect(392, 430, 56, 36, '#fffdf8', 12) + rect(620, 210, 110, 190, '#a9744a', 12) + rect(606, 380, 138, 24, '#8d5c38', 6))
put('expl.8.0', thin(110, 480, 720, 480, INK, 4) + rect(190, 480 - 12 * 30, 150, 360, GREEN, 6) + rect(480, 480 - 90, 150, 90, RED, 6) + big(265, 100, 'about 12 minutes', 30) + big(555, 370, 'about 3 minutes', 30) + big(265, 525, 'promise kept', 30) + big(555, 525, 'promise broken', 30))


def horse(x, y, s):
    """Looking right, a front leg lifted to tap; (x, y) on the ground below the body."""
    br = '#9a6238'
    b = tube('M-92,-150 C-140,-130 -128,-70 -138,-40', 16, '#3b2a22') + ''.join(tube(d, 24, br) for d in ('M-70,-100 L-82,-54 L-74,-8', 'M-44,-100 L-46,-54 L-42,-8', 'M50,-100 L50,-54 L48,-8', 'M72,-106 L106,-76 L92,-34'))
    b += ''.join(rect(k - 15, -12, 30, 14, '#3b2a22', 4) for k in (-74, -42, 48)) + rect(76, -42, 30, 14, '#3b2a22', 4)
    b += el(0, -138, 100, 52, br) + path('M50,-172 L96,-262 L136,-238 L96,-116Z', br) + path('M92,-268 C118,-284 138,-270 150,-250 L186,-214 C190,-196 172,-190 160,-198 L112,-226Z', br) + poly([(98, -264), (98, -296), (116, -272)], br)
    return g(b + path('M94,-268 C66,-250 62,-206 44,-176 L64,-168 C78,-206 84,-230 102,-250Z', '#3b2a22') + dot(136, -244, 5) + dot(174, -206, 3), x, y, s)


man = lambda x, y, s, **k: person(x, y, s, shirt='#6b6f8a', pants='#4a4450', skin='#e9bf9a', look=-1, **k)
put('expl.9', GROUND + horse(270, 540, 1.35) + man(660, 560, 1.15, arms=((-52, -150), (44, -96))) + rect(530, 60, 200, 110, '#3d5a4c', 8) + big(630, 130, '2 + 3 = ?', 40, '#fff'))
b = thin(400, 30, 400, 570, INK, 3)
b += horse(120, 450, .82) + man(318, 450, .8, arms=((-34, -100), (34, -100))) + big(200, 70, 'he can see', 30) + big(200, 106, 'the person', 30) + big(200, 520, '1, 2, 3, 4, 5', 32) + big(200, 560, 'and stops', 32, TEAL)
b += horse(520, 450, .82) + man(742, 450, .8, arms=((-34, -100), (34, -100))) + rect(688, 200, 24, 250, '#a9c6a0', 4) + big(600, 70, "he can't see", 30) + big(600, 106, 'the person', 30) + big(600, 520, '1, 2, 3, 4, 5, 6, 7, 8', 32) + big(600, 560, 'and goes on', 32, RED)
put('expl.9.0', b)
nut = lambda x, y: el(x, y, 15, 8, '#f3e2b8', 30)
put('expl.11', rect(-10, 440, 820, 190, '#b9a06a', 0) + path('M-10,440 L810,440', w=5) + jay(360, 450, 2.1) + g(el(0, 0, 15, 8, '#f3e2b8', 90), 612, 184, 1.6), '#dfeef5')
b = ''
for x, t, n in ((30, 'breakfast here', 3), (420, 'never breakfast here', 9)):
    b += rect(x, 110, 350, 340, '#f6e7c4', 4) + big(x + 175, 80, t, 30) + rect(x + 40, 300, 270, 110, '#d9b67a', 8)
    b += ''.join(nut(x + 75 + (k % 5) * 50, 330 + (k // 5) * 45) for k in range(n)) + big(x + 175, 500, f'{"a few" if n < 5 else "many more"} nuts hidden', 30, TEAL)
b += path('M140,210 a62,36 0 0 0 124,0Z', '#c5ccd8') + ''.join(dot(160 + k * 17, 203, 8, '#c98a3a') for k in range(6)) + el(600, 214, 62, 12, '#eef2f7')
put('expl.11.0', b)


def panel(i, t):
    x = 20 + i * 260
    return rect(x, 120, 240, 330, '#eef4f2', 6) + big(x + 120, 500, t, 28)


TOOL = lambda x, y: rect(x, y, 15, 62, '#8a8fa8', 4)
b = panel(0, 'picks the tool') + TOOL(215, 290) + raven(112, 420, .6) + circ(226, 410, 14, RED) + rect(190, 380, 20, 40, YEL, 4)
b += panel(1, 'many hours pass') + circ(400, 285, 78, '#fff') + thin(400, 285, 400, 228, INK, 6) + thin(400, 285, 440, 305, INK, 6)
b += panel(2, 'opens the box') + raven(636, 420, .6) + rect(695, 330, 76, 90, '#b9824a', 4) + TOOL(722, 282) + puff(733, 385, 12)
put('expl.11.1', b)
GREENB = '#cfe3c4'
put('expl.12', rect(420, 110, 300, 340, '#fff', 12) + bee(230, 290, 2), GREENB)
put('expl.12.0', rect(70, 120, 250, 290, '#fff', 12) + rect(480, 120, 250, 290, '#fff', 12) + rect(530, 180, 60, 60, INK, 2) + circ(650, 320, 34, INK) + flip(bee(400, 480, 1.3), 400) + path('M330,455 C270,440 220,400 205,345', w=6, col=RED) + poly([(205, 318), (190, 348), (222, 346)], RED)
    + big(195, 90, '0 shapes', 32) + big(605, 90, '2 shapes', 32), GREENB)
b = ''
for y, c, t, n in ((50, BLUE, 'blue: add one', 3), (320, YEL, 'yellow: take one away', 1)):
    b += rect(60, y, 250, 170, '#fff', 12) + ''.join(rect(x, y + 55, 60, 60, c, 2) for x in (105, 205)) + arrow(345, 450, y + 85, INK)
    b += rect(490, y, 250, 170, '#fff', 12) + ''.join(rect(615 - 35 * n + 5 + k * 70, y + 55, 60, 60, c, 2) for k in range(n)) + big(400, y + 215, t, 32)
put('expl.12.1', b)
b = el(400, 180, 270, 88, '#fbf7ea') + path('M150,190 Q400,240 650,185', w=3, col='#d8cfb4') + big(400, 310, 'a grain of rice, 6 millimetres long', 30)
b += g(el(-82, 0, 32, 42, '#f0b6b0', 12) + el(82, 0, 32, 42, '#f0b6b0', -12) + el(0, 0, 60, 42, '#f4c6bf') + el(-22, -24, 20, 13, '#e79d96') + el(22, -24, 20, 13, '#e79d96'), 400, 430, 1) + big(400, 520, "a bee's whole brain", 30)
put('expl.13', b)
b = rect(20, 230, 130, 130, '#fff', 10) + dot(55, 270, 13) + dot(112, 290, 13) + dot(70, 328, 13) + arrow(155, 200, 295, INK)
b += ''.join(circ(240 + i * 120, 295, 38, '#f4b6c6') + (arrow(282 + i * 120, 320 + i * 120, 295, INK)) for i in range(4)) + big(725, 290, 'about', 32, TEAL) + big(725, 328, 'three', 32, TEAL)
put('expl.13.0', b + big(85, 200, 'the card', 28) + big(420, 400, 'four pretend neurons', 30))
put('expl.13.1', thin(90, 450, 740, 450, INK, 4) + ''.join(rect(125 + i * 122, 450 - h, 80, h, RED if i == 2 else '#f0b6a6', 4) + big(165 + i * 122, 490, str(i + 1), 32) for i, h in enumerate((45, 150, 300, 160, 55))) + big(415, 545, 'dots the crow sees', 30) + big(415, 90, 'how many messages this neuron sends', 30))
bat = lambda x, y, c: rect(x - 9, y - 58, 18, 14, GREY, 3) + rect(x - 24, y - 46, 48, 100, c, 8) + rect(x - 24, y - 24, 48, 16, YEL, 0)
put('expl.14', ''.join(bat(85 + i * 105, 190, GREEN) + dashed([(85 + i * 105, 255), (85 + i * 105, 325)]) + bat(85 + i * 105, 400, BLUE) for i in range(7)) + big(400, 540, 'one beside one, and no number word needed', 31, TEAL))

# ------------------------------------------------------------------ steps
STR = '#d8432f'


def strings(title, d1, d2, toy_left=True, labels=False, q=False):
    b = rect(40, 60, 720, 500, WOOD, 20) + (big(400, 40, title, 30) if title else '')
    toy = lambda x: rect(x - 42, 92, 84, 64, YEL, 10) + circ(x, 124, 17, '#f08a2e')
    book = lambda x: rect(x - 62, 84, 124, 82, '#8a6cc4', 6) + thin(x - 44, 88, x - 44, 162, '#fff', 4)
    b += tube(d1, 10, STR) + tube(d2, 10, STR)
    b += toy(280 if toy_left else 520) + book(520 if toy_left else 280)
    if labels: b += big(280, 200, 'toy', 28, INK, 'end').replace('x="280"', 'x="255"') + big(545, 200, 'heavy book', 28, INK, 'start')
    return b + (big(400, 350, '?', 110, '#fff') if q else '') + big(400, 535, 'your side of the table', 28)


put('setup.a1.0', strings('', 'M280,156 L280,480', 'M520,166 L520,480', labels=True))
put('flow.a1', strings('', 'M280,156 L280,480', 'M520,166 L520,480', q=True))
put('setup.a1.1', strings('', 'M280,156 C280,300 520,330 520,480', 'M520,166 C520,300 280,330 280,480'))
Z = lambda a, c, y0: f'M{a},{y0} C{a},215 {c},205 {c},262 C{c},315 {a},315 {a},368 C{a},425 {c},425 {c},480'
put('setup.a1.2', strings('', Z(280, 520, 156), Z(520, 280, 166), toy_left=False))
put('setup.a1.3', tube('M-20,220 L820,190', 34, '#8a5f3c') + raven(250, 196, 1) + thin(560, 198, 560, 450, STR, 7) + path('M520,450 q40,-22 80,4 q10,50 -36,56 q-52,-4 -44,-60Z', '#c9584c') + big(600, 320, 'string', 30, INK, 'start') + big(630, 490, 'meat', 30, INK, 'start'), '#dfeef5')
FLOOR = '<rect class="o" x="-10" y="450" width="820" height="170" fill="#e2bd86"/>'
NEST = rect(392, 450, 16, 150, RED, 0) + big(400, 440, 'nest', 30)
FOOD = rect(622, 450, 16, 150, BLUE, 0) + big(655, 590, 'food', 30, INK, 'start')
WALK = dict(hair='plait', shirt='#4fa36b')
prints = lambda xs, y=520: ''.join(el(x, y + (i % 2) * 24, 19, 9, '#fff') + big(x, y - 18, str(i + 1), 26) for i, x in enumerate(xs))
put('setup.a2.0', FLOOR + NEST + FOOD + person(604, 482, .95, look=1, **WALK) + prints((440, 496, 552, 604), 538) + big(180, 120, '4 normal steps', 32, INK, 'start') + arrow(210, 430, 160, INK))
put('setup.a2.1', FLOOR + NEST + FOOD + person(662, 482, .95, look=-1, legs=(-22, 14), **WALK) + big(360, 120, '4 normal steps', 32) + arrow(480, 240, 160, INK))
put('setup.a2.2', FLOOR + NEST + FOOD + person(606, 482, .95, look=-1, legs=(-62, 46), arms=((-58, -130), (54, -126)), **WALK) + big(360, 120, '4 giant steps', 32) + arrow(480, 240, 160, INK))
shoe = lambda x, y: path(f'M{x},{y} C{x - 8},{y - 50} {x + 60},{y - 50} {x + 90},{y - 44} L{x + 180},{y - 52} C{x + 200},{y - 30} {x + 196},{y} {x + 180},{y}Z', '#b9784e') + tube(f'M{x + 150},{y - 60} L{x + 158},{y - 190}', 54, '#5b5aa0')
put('setup.a2.3', '<rect class="o" x="-10" y="430" width="820" height="200" fill="#e2bd86"/>' + shoe(390, 430) + shoe(196, 430) + rect(594, 430, 16, 170, BLUE, 0) + big(625, 500, 'food', 32, INK, 'start') + arrow(330, 110, 520, INK) + big(400, 100, '4 tiny steps, heel against toe', 32))
put('flow.a2', FLOOR + NEST + FOOD + person(662, 482, .95, look=-1, **WALK) + big(210, 250, '?', 130, TEAL))
SKY = '#d6ebf5'
RAIL = ''.join(thin(x, 90, x, 330, '#9aa6b8', 6) for x in range(20, 800, 52)) + rect(-10, 78, 820, 16, '#7d8aa0', 0) + '<rect class="o" x="-10" y="330" width="820" height="300" fill="#d8c7a8"/>'
STOOL = tube('M190,420 L170,570', 18, WOOD) + tube('M610,420 L630,570', 18, WOOD) + rect(130, 390, 540, 36, WOOD, 10)
two = lambda a, c: plate(a, 378, 92) + puff(a - 20, 370) + puff(a + 18, 374) + plate(c, 378, 92) + ''.join(puff(c - 36 + (k % 3) * 36, 366 + (k // 3) * 16) for k in range(6))
put('setup.a4.0', RAIL + STOOL + two(270, 530) + rect(262, 250, 276, 44, '#fff', 8) + dashed([(270, 318), (530, 318)], INK, 4) + big(400, 283, '30 centimetres', 30) + big(270, 480, '2 pieces', 30) + big(530, 480, '6 pieces', 30), SKY)
put('setup.a4.1', RAIL + STOOL + two(270, 530) + tube('M-10,300 L70,240', 40, '#f28c3a') + circ(92, 224, 24, SKIN) + path('M120,190 C170,100 250,110 290,150', w=6, col=RED, extra='stroke-dasharray="12 9"') + circ(312, 170, 26, '#e9c25c') + big(400, 490, 'heads: the 6 goes on the left', 29) + big(400, 535, 'tails: the 6 goes on the right', 29), SKY)
put('setup.a4.2', '<rect class="o" x="-10" y="480" width="820" height="150" fill="#d8c7a8"/>' + rect(40, 90, 240, 420, '#8a5f3c', 4) + rect(62, 112, 196, 396, '#fdf3da', 2) + person(160, 505, 1.15, look=1, hair='bun', arms=((-40, -120), (34, -120))) + rect(165, 352, 64, 46, '#fff', 3)
    + g(STOOL + two(270, 530), 360, 220, .62), SKY)
put('setup.a4.3', rect(200, 30, 400, 540, '#fff', 8).replace('fill="#fff"', 'fill="none"') + sheet(200, 30, 400, 540, ('Day', '2 or 6?'), ('1', '2', '3', '4', '5'), (.4, .6)))
put('flow.a4', RAIL + STOOL + two(270, 530) + crow(400, 82, .5) + big(400, 540, '?', 80, INK), SKY)
pl = lambda x, n: plate(x, 440, 120) + ''.join(rect(x - 62 + (k % 3) * 44, 412 + (k // 3) * 26, 30, 20, '#e6b875', 4) for k in range(n))
put('setup.c1.0', table(360) + pl(200, 3) + pl(470, 5) + crow(330, 356, 1) + rect(620, 130, 150, 200, '#fff', 4) + ''.join(thin(640, y, 750, y, '#9aa6b8') for y in (200, 245, 290)) + big(695, 170, 'my list', 26) + big(200, 530, '3 pieces', 30) + big(470, 530, '5 pieces', 30))
put('setup.c1.1', f'<rect width="800" height="600" fill="#e8c995"/>' + rect(60, 60, 440, 480, '#fff', 6) + big(280, 120, 'my test', 34) + g(rect(-150, -14, 250, 28, YEL, 4) + poly([(100, -14), (140, 0), (100, 14)], '#f3dcc0') + rect(-172, -14, 24, 28, '#ef8fa0', 4), 630, 130, .75, -25) + plate(645, 300, 105) + plate(645, 440, 105))
put('setup.c1.3', f'<rect width="800" height="600" fill="#e8c995"/>' + rect(130, 50, 540, 500, '#fff', 6) + big(400, 115, 'my final plan', 34) + ''.join(big(170, y, f'{i}', 34, TEAL, 'start') + thin(215, y + 4, 630, y + 4, '#9aa6b8') for i, y in enumerate((200, 290, 380, 470), 1)))
b = sheet(50, 60, 420, 480, ('Card', 'Try 1', 'Try 2'), ('2', '3', '4', '5', '6', '6 grouped', '…'), (.42, .29, .29))
put('setup.e1.4', b + dots(530, 70, 210, 180, SC[6], r=13) + dots(530, 320, 210, 180, [(.25, .32), (.5, .32), (.75, .32), (.25, .68), (.5, .68), (.75, .68)], r=13) + big(635, 290, 'scattered', 28) + big(635, 540, 'grouped', 28))
b = ''.join(''.join(f'<rect x="{150 + i * 155}" y="{430 - k * 58}" width="90" height="58" fill="#fff" stroke="#9aa6b8" stroke-width="3"/>' for k in range(1, 7)) + big(195 + i * 155, 480, t, 28) for i, t in enumerate(('6, 12', '12, 18', '18, 24', '24, 30')))
put('setup.e2.4', b + thin(120, 430, 750, 430, INK, 4) + ''.join(big(100, 430 - k * 58 + 38, str(k), 27) for k in range(1, 7)) + big(430, 545, 'the pair of piles', 30) + big(430, 52, 'right answers, out of 6', 30))
TB = table(360)
PUZ = rect(-95, -60, 190, 120, '#fff', 4) + path('M-60,40 L-60,0 L-25,-30 L10,0 L10,40Z', w=3, col='#8a8fa8') + circ(55, -25, 16, '#fff')
put('setup.e3.2', half(400, 360, ((-60, -84), (60, -84)), hair='bun') + TB + bowl(400, 540, 190, 84) + timer(680, 450))
put('setup.e3.3', half(250, 360, ((-56, -84), (62, -86)), hair='bun', look=1) + TB + g(PUZ, 290, 450, 1.1) + line([(330, 348), (312, 440)], 9, 'stroke="#f2b632"') + bowl(600, 560, 165, 76) + timer(680, 410))
put('setup.e3.4', sheet(60, 120, 680, 340, ('Day', 'Way of waiting', 'Minutes'), ('1', '2', '3'), (.18, .52, .3)))
put('flow.e3', f'<rect width="800" height="600" fill="#e8c995"/>' + plate(210, 190, 120) + raisin(210, 186) + plate(500, 190, 120) + raisin(478, 184) + raisin(524, 192) + timer(700, 90) + bowl(200, 500, 150, 90) + g(PUZ, 540, 430, 1.3))
seed = lambda x, y: el(x, y, 15, 10, '#8fae4e', 25)
nest = lambda x, y: path(f'M{x - 80},{y} a80,60 0 0 0 160,0Z', '#c98a4a') + el(x, y, 80, 16, '#a86f38')
b = thin(400, 30, 400, 570, INK, 3)
for x, t, c in ((200, 'Safe', GREEN), (600, 'Thief', RED)): b += rect(x - 75, 50, 150, 200, '#fff', 14) + big(x, 162, t, 42, c)
b += down(200, 275, 380, INK) + nest(200, 450) + ''.join(seed(x, 446) for x in (160, 200, 240)) + big(200, 565, '3 seeds for you', 30) + nest(600, 450) + big(600, 565, 'nothing', 30)
put('setup.g1.2', b)
put('setup.g1.3', sheet(130, 110, 540, 360, ('Pile', 'My seeds'), ('Meadow', 'Riverbank', 'Total'), (.5, .5)))
put('term.1', rect(270, 110, 260, 260, '#fff', 40) + dot(335, 175, 25) + dot(400, 240, 25) + dot(465, 305, 25) + big(400, 490, 'three, without counting', 38, TEAL))

# ------------------------------------------------------------------ story
RAIN = ''.join(thin((k * 137) % 800, (k * 83) % 560, (k * 137) % 800 - 16, (k * 83) % 560 + 36, '#c3cede', 2) for k in range(60))


def umbrella(x, y): return thin(x, y - 140, x, y, INK, 6) + path(f'M{x - 105},{y - 138} C{x - 90},{y - 224} {x + 90},{y - 224} {x + 105},{y - 138} Q{x + 70},{y - 154} {x + 35},{y - 138} Q{x},{y - 154} {x - 35},{y - 138} Q{x - 70},{y - 154} {x - 105},{y - 138}Z', '#3d4258')


PATH = '<rect x="0" y="430" width="800" height="170" fill="#7c6a50"/><rect x="0" y="380" width="800" height="52" fill="#5c7f92"/>' + thin(0, 380, 800, 380, '#44606f', 4) + thin(0, 432, 800, 432, '#4e4434', 5)
b = PATH + ''.join(palm(x, 440, h, s, br) for x, h, s, br in ((330, 230, .85, 0), (440, 240, .85, 0), (550, 225, .85, 0), (655, 170, .9, 1), (750, 235, .85, 0)))
put('story.0', b + person(250, 560, .95, '#4a7fb0', '#4a4450', arms=((-36, -110), (36, -150)), look=1) + umbrella(284, 420) + person(95, 560, .8, '#d8576b', '#5b5aa0', hair='plait', look=1) + RAIN, '#8b99ab')
b = '<rect x="0" y="470" width="800" height="130" fill="#7c6a50"/>' + palm(600, 470, 300, .9) + tube('M470,620 Q500,300 480,-20', 120, '#6b574a') + ''.join(path(f'M{418 + (y > 250) * 4},{y} q62,22 126,0', w=4, col='#4e3f35') for y in range(40, 600, 62))
put('story.2', b + person(160, 590, 1.25, '#4a7fb0', '#4a4450', arms=((-40, -110), (40, -150)), look=1) + umbrella(210, 402) + person(330, 590, 1.1, '#d8576b', '#5b5aa0', hair='plait', look=1, arms=((-38, -104), (92, -176))) + RAIN, '#8b99ab')

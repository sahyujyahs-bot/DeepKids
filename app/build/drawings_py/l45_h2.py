"""Code-drawn pictures for courtship-and-mates L5, family-tree-of-life L5, refraction L4, perception L5.
python3 app/build/drawings_py/l45_h2.py <out dir>  writes <unit id>__<slot key>.svg; render with render_svg.js,
add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

C, F, R, P = ('sci.animals.courtship-and-mates.L5', 'sci.evolution.family-tree-of-life.L5',
              'sci.light.refraction.L4', 'sci.senses.perception.L5')
CREAM, SKY, WATER, GRASS, SAND = '#fff6e0', '#bfe3f5', '#7cc4e6', '#7ab648', '#e6cf97'
RED, BLUE, GREEN, YEL, GREY, DK, ORG, PINK, BRN = ('#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#9aa0ab', '#2a2f45',
                                                  '#f28c28', '#f4a6b5', '#8a5a34')
o = {}

def put(u, k, body, bgc=CREAM): o[f'{u}__{k}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=0, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def lab(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def dash(pts, col=INK, w=3): return f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}" style="stroke-width:{w};stroke:{col};stroke-dasharray:9 8"/>'
def thin(pts, col=INK, w=3): return f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}" style="stroke-width:{w};stroke:{col}"/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = (f' style="' + (f'stroke-width:{w};' if w else '') + (f'stroke:{col}' if col else '') + '"') if (w or col) else ''
    return f'<path class="o" d="{d}" fill="{f}"{st} {extra}/>'
def ground(y, f='#c9b17a'): return f'<rect y="{y}" width="800" height="{600 - y}" fill="{f}"/><line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>'

def sperm(x, y, s=1, rot=0, col='#6b8fd6'):
    tail = f'<path class="o n" d="M-8,0 q-14,-10 -28,0 t-28,0 t-28,0" style="stroke-width:3"/>'
    return g(tail + el(0, 0, 11, 8, col), x, y, s, rot)

def bird(x, y, s=1, body='#9aa0b8', head='#7d84a0', tail='#6e7590', beak='#f2b01e', flip=1, low=False, down=False, comb=None, longtail=False):
    b = ''
    if longtail:
        for k, a in enumerate((-40, -20, 0, 20)):
            b += el(-95, -30 + k * 4, 60, 12, ('#4aa3df', '#2e9c6a', '#f28c28', '#8a5a34')[k], -20 + a * .4)
    b += poly([(-60, -10), (-100, -30), (-92, 6)], tail) if not longtail else ''
    b += line([(0, 38), (0, 78), (-12, 82)]) + line([(18, 38), (18, 78), (6, 82)])
    b += el(0, 0, 66, 42, body)
    b += el(-10, 0, 40, 22, head, -15)
    hy = 8 if down else -40
    hx = 70 if down else 55
    b += circ(hx, hy, 24, head)
    if down: b += poly([(hx + 18, hy + 6), (hx + 48, hy + 28), (hx + 20, hy + 20)], beak)
    else: b += poly([(hx + 20, hy - 2), (hx + 46, hy + 6), (hx + 20, hy + 12)], beak)
    if comb: b += circ(hx - 6, hy - 26, 9, comb) + circ(hx + 8, hy - 26, 9, comb)
    b += dot(hx + 6, hy - 5, 4)
    return g(b, x, y, s * flip if False else s) if flip == 1 else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'

def nest(x, y, s=1):
    b = el(0, 0, 100, 34, '#a9794a')
    for k in range(-80, 90, 24): b += thin([(k, -20), (k + 30, 14)], '#6b4a2b', 3)
    return g(b, x, y, s)

def cow(x, y, s=1, body='#fffdf5', patch='#2a2f45', horn=True):
    b = ''
    for lx in (-70, -45, 45, 70): b += rect(lx - 8, 20, 16, 62, body, 4)
    b += el(0, 0, 100, 48, body) + el(-40, -10, 26, 20, patch) + el(30, 8, 24, 18, patch, 20)
    b += poly([(-98, -10), (-124, 30), (-112, 38), (-92, 10)], patch)
    b += el(112, -22, 36, 28, body, 15) + el(126, -14, 22, 17, PINK) + dot(104, -34, 4)
    b += poly([(98, -48), (84, -70), (110, -52)], patch)
    if horn: b += line([(108, -44), (106, -66), (118, -76)])
    return g(b, x, y, s)

def balance_base(): return rect(380, 440, 40, 12, '#8a8f9c', 3) + thin([(400, 440), (400, 200)], INK, 8)

def pill(x, y, w, s, f):
    return rect(x - w / 2, y - 18, w, 36, f, 18) + lab(x, y + 7, s)

# ---------------- courtship ----------------
b = circ(280, 300, 150, '#fff1c9') + circ(300, 290, 40, '#f6c744') + dot(300, 290, 12, '#e8a020')
b += lab(280, 500, 'Egg cell, drawn large', 't')
b += f'<g transform="translate(600 300) rotate(-35)"><rect class="o" x="-90" y="-10" width="120" height="20" fill="#f6c744"/><polygon class="o" points="30,-10 66,0 30,10" fill="#e8c8a0"/><polygon points="55,-3 66,0 55,3" fill="{INK}"/><rect class="o" x="-110" y="-10" width="20" height="20" fill="{PINK}"/></g>'
b += dot(660, 340, 5) + lab(640, 440, 'Real size:', 's') + lab(640, 468, 'about a pencil dot', 's') + arrow(655, 420, 660, 352)
put(C, 'term.1', b)

b = circ(640, 300, 120, '#fff1c9') + circ(640, 300, 34, '#f6c744')
import random
random.seed(4)
for i in range(11):
    sx, sy = 70 + random.randint(0, 300), 110 + i * 38 + random.randint(-8, 8)
    b += sperm(sx + 60, sy, 1.15, random.randint(-12, 12))
b += lab(640, 470, 'Egg cell', 't') + lab(200, 560, 'Many sperm cells, one egg', 't')
put(C, 'term.2', b)

b = circ(420, 330, 110, '#fff1c9') + circ(420, 330, 30, '#f6c744') + sperm(262, 330, 1.7)
b += lab(150, 470, 'Sperm cell', 's') + lab(420, 490, 'Egg cell', 's')
b += arrow(530, 330, 610, 330)
for (x, y) in ((690, 300), (730, 300), (710, 335), (670, 335)): b += circ(x, y, 22, '#fff1c9')
b += lab(695, 420, 'Ball of cells', 's') + lab(400, 60, 'They join, then divide', 't')
put(C, 'term.4', b)

b = bird(180, 400, 1.35, '#a0603a', '#8a4a2a', '#6b3a1a', comb=RED, flip=1)
b += bird(590, 400, 1.35, '#4a5a8a', '#2e7a4a', '#2e7a4a', comb=RED, longtail=True)
b = bird(230, 420, 1.3, '#a0603a', '#8a4a2a', '#6b3a1a', comb=RED) + bird(610, 420, 1.3, '#3a5a8a', '#2e7a4a', '#2e7a4a', comb=RED, longtail=True)
b += circ(220, 130, 56, '#fff1c9') + circ(220, 130, 16, '#f6c744') + lab(220, 230, 'Egg cell, large', 's')
for i, (x, y) in enumerate(((560, 100), (610, 135), (660, 100), (585, 175), (640, 175))): b += sperm(x + 30, y, 1.2, 10 * (i % 3) - 10)
b += lab(610, 230, 'Sperm cells, tiny', 's') + lab(230, 565, 'Hen', 't') + lab(610, 565, 'Rooster', 't')
put(C, 'term.3', b)

b = ground(400, '#6b4a3a') + nest(400, 420, 1.5)
b += bird(400, 340, 1.5, '#9aa0b8', '#7d84a0', '#6e7590')
b += el(480, 372, 22, 14, '#ffffff', -10) + lab(400, 550, 'Pigeon on the egg', 't')
put(C, 'term.10', b, SKY)

b = ground(430, '#6b4a3a') + nest(300, 460, 1.4)
b += bird(180, 360, 1.15, '#9aa0b8', '#7d84a0', '#6e7590') if False else ''
b += g(el(0, 0, 50, 30, '#9aa0b8') + el(0, 0, 40, 18, '#7d84a0') + circ(34, -8, 16, '#7d84a0') + dot(40, -12, 3) + poly([(48, -8), (70, 0), (48, 0)], '#f2b01e'), 300, 415, 1)
b += bird(470, 345, 1.1, '#9aa0b8', '#7d84a0', '#6e7590', down=True, flip=-1)
b += lab(300, 560, 'Chick', 's') + lab(470, 560, 'Parent feeds the chick', 's')
put(C, 'term.8', b, SKY)

def worm(x, y, rot, col='#d98a7a', L=300):
    d = f'M0,0 q{L*.12},-30 {L*.25},0 t{L*.25},0 t{L*.25},0 t{L*.25},0'
    return g(f'<path class="o n" d="{d}" style="stroke-width:22;stroke:{INK}"/><path d="{d}" fill="none" style="stroke-width:14;stroke:{col};stroke-linecap:round"/>'
             f'<path d="M{L*.28},-6 q0,-4 {L*.1},-4" fill="none" style="stroke-width:16;stroke:#f0b0a0"/>', x, y, 1, rot)
b = ground(0, '#7a5230') + worm(120, 340, -6) + worm(160, 460, 4, '#c97868') + lab(400, 150, 'Earthworms on wet soil', 't')
b += lab(400, 560, 'Each worm has both egg and sperm cells', 's')
put(C, 'term.20', b, SKY)

# balance
b = balance_base() + thin([(180, 250), (620, 190)], INK, 8) + circ(400, 220, 14, YEL)
b += thin([(180, 250), (130, 340)], INK, 3) + thin([(180, 250), (240, 340)], INK, 3) + thin([(620, 190), (570, 280)], INK, 3) + thin([(620, 190), (670, 280)], INK, 3)
b += f'<path class="o" d="M120,340 h130 q-10,28 -65,28 q-55,0 -65,-28z" fill="#c9b17a"/>' + f'<path class="o" d="M560,280 h120 q-10,24 -60,24 q-50,0 -60,-24z" fill="#c9b17a"/>'
b += cow(190, 285, .5) + cow(250, 308, .28) + cow(620, 230, .4, '#6b4a3a', '#3a2a1a', True)
b += lab(200, 410, 'Cow and calf', 's') + lab(620, 330, 'Bull', 's') + lab(200, 450, 'nine months and milk', 's')
b += lab(400, 70, 'Who gives more to the young?', 't')
put(C, 'expl.3', b)

def fish(x, y, s=1, col=ORG, flip=1):
    b = poly([(-48, 0), (-78, -26), (-78, 26)], col) + el(0, 0, 54, 32, col)
    for bx in (-8, 24): b += f'<rect x="{bx-5}" y="-30" width="10" height="60" fill="#fffdf5" opacity=".95" style="clip-path:ellipse(54px 32px at {-bx}px 0)"/>'
    b += dot(30, -8, 4) + poly([(-5, -30), (10, -48), (28, -28)], col)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'

def anemone(x, y, s=1, cols=('#e86a8a', '#f29bb0')):
    b = ''
    for k in range(-5, 6):
        b += f'<path class="o n" d="M{k*14},0 q{k*10},-60 {k*18},-95" style="stroke-width:7;stroke:{cols[0]}"/>' + circ(k * 14 + k * 4, -95, 7, cols[1])
    return g(b + el(0, 6, 80, 22, '#a05a6a'), x, y, s)

b = rect(0, 0, 800, 600, '#9dd4ec') + ground(520, '#c9b17a') + el(400, 520, 300, 40, '#8a8f9c')
b += f'<path class="o" d="M360,470 q40,-40 100,0 v50 h-100z" fill="#8a8f9c"/>'
for i in range(6): b += el(380 + i * 14, 450 + (i % 2) * 8, 6, 8, '#f28c28')
b += anemone(250, 470, 1.0) + fish(430, 380, 1.3, ORG, -1)
b += lab(400, 70, 'Clownfish guard and fan their eggs', 't')
put(C, 'expl.10', b, '#9dd4ec')

b = rect(0, 0, 800, 600, '#9dd4ec')
b += ground(500, '#e6cf97') + anemone(180, 500, 1.0)
b += fish(110, 290, 1.2, ORG, 1) + fish(270, 345, .95, ORG, -1) + fish(210, 200, .55, ORG, 1)
b += lab(110, 235, 'female', 's') + lab(345, 352, 'male', 's', 'start') + lab(210, 150, 'small', 's')
b += lab(180, 565, 'Clownfish: all begin as males', 's')
b += rect(440, 300, 330, 230, '#e6cf97') + lab(605, 290, 'Turtle nest in sand', 's')
for i, (x, y) in enumerate(((510, 470), (565, 490), (620, 470), (675, 492), (730, 472))): b += circ(x, y, 22, '#ffffff')
b += rect(470, 330, 14, 100, '#ffffff', 5) + circ(477, 444, 12, RED) + rect(474, 360, 6, 80, RED) + lab(620, 360, 'Sand temperature', 's') + lab(620, 390, 'decides the sex', 's')
put(C, 'expl.16', b, '#9dd4ec')


# ---------------- family tree of life ----------------
TC = '#2e7a4a'
def fk(x, y, xl, yl, xr, yr, ym, col=TC, w=7):
    return (thin([(x, y), (x, ym)], col, w) + thin([(xl, ym), (xr, ym)], col, w)
            + thin([(xl, ym), (xl, yl)], col, w) + thin([(xr, ym), (xr, yr)], col, w))
def tip(x, y, s, col, dy=-34, c='s'):
    return circ(x, y, 15, col) + lab(x, y + dy, s, c)
def tick(x, y, col=RED): return f'<line x1="{x-13}" y1="{y}" x2="{x+13}" y2="{y}" style="stroke:{col};stroke-width:6;stroke-linecap:round"/>'
def ticks(x, y0, y1, n):
    return ''.join(tick(x, y0 + (y1 - y0) * (i + 1) / (n + 1)) for i in range(n))
TIPCOL = ('#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#b07ad0', '#f28c28')
NAMECOL = {'Shark': '#8a96a8', 'Dolphin': '#6f8fb0', 'Cow': '#fffdf5', 'Sponge': '#e8c860', 'Comb jelly': '#b07ad0', 'Others': '#9aa0ab',
           'crow': '#2a2f45', 'lizard': '#7ab648', 'cat': '#f28c28', 'cow': '#fffdf5'}
def tree3(ox, names, counts=None, col=TC, dashed=False, cols=TIPCOL, sx=1):
    """names = (outlier, a, b). counts = ticks on 6 vertical segments."""
    ln = dash if dashed else thin
    segs = [(110, 480, 410), (30, 410, 170), (190, 410, 290), (150, 290, 170), (230, 290, 170)]
    b = ''
    segs = [(x * sx, y0, y1) for x, y0, y1 in segs]
    for x, y0, y1 in segs: b += ln([(ox + x, y0), (ox + x, y1)], col, 7)
    b += ln([(ox + 30 * sx, 410), (ox + 190 * sx, 410)], col, 7) + ln([(ox + 150 * sx, 290), (ox + 230 * sx, 290)], col, 7)
    if counts:
        for (x, y0, y1), n in zip(segs, counts): b += ticks(ox + x, y0, y1, n)
    for x, nm, cc in ((30, names[0], cols[0]), (150, names[1], cols[1]), (230, names[2], cols[2])):
        b += tip(ox + x * sx, 170, nm, NAMECOL.get(nm, cc), -26)
    return b

b = fk(400, 520, 240, 160, 560, 300, 430) + fk(560, 300, 470, 160, 650, 160, 230)
b += tip(240, 160, 'House cat', '#f28c28', -30, 't') + tip(470, 160, 'Lion', '#f6c744', -30, 't') + tip(650, 160, 'Leopard', '#e8a020', -30, 't')
b += lab(400, 575, 'Lion and leopard are closer cousins', 's')
put(F, 'term.0', b)

b = thin([(400, 560), (400, 360)], TC, 12) + thin([(400, 360), (210, 130)], TC, 12) + thin([(400, 360), (590, 130)], TC, 12)
b += circ(400, 360, 26, RED) + arrow(620, 450, 430, 380) + lab(640, 495, 'The join: the', 't') + lab(640, 528, 'shared ancestor', 't')
put(F, 'term.2', b)

b = thin([(400, 540), (400, 360)], TC, 10) + thin([(400, 360), (230, 150)], TC, 10) + thin([(400, 360), (570, 150)], TC, 10)
b += circ(400, 360, 20, RED) + circ(230, 150, 30, '#7a9ec8') + circ(570, 150, 30, '#a0a0a8')
b += lab(230, 85, 'Whale', 't') + lab(570, 85, 'Hippo', 't') + arrow(640, 440, 425, 374) + lab(660, 480, 'Shared ancestor', 's') + lab(400, 580, 'Whales and hippos are close cousins', 's')
put(F, 'term.3', b)

# clade: scissors
b = thin([(300, 570), (300, 300)], '#7a5230', 22) + thin([(300, 360), (170, 240), (120, 140)], '#7a5230', 14) + thin([(170, 240), (210, 130)], '#7a5230', 10)
b += circ(120, 130, 22, GREEN) + circ(210, 120, 22, GREEN) + circ(300, 270, 24, GREEN)
b += thin([(300, 420), (400, 380)], '#7a5230', 14)
b += dash([(500, 350), (560, 420), (600, 520)], '#7a5230', 10) + dash([(560, 420), (680, 440)], '#7a5230', 8) + dash([(560, 420), (700, 380)], '#7a5230', 8)
b += circ(600, 520, 20, GREEN) + circ(682, 440, 20, GREEN) + circ(702, 380, 20, GREEN)
b += f'<g transform="translate(425 372) rotate(-12) scale(1.0)"><line class="o" x1="-50" y1="-22" x2="70" y2="14" style="stroke-width:7"/><line class="o" x1="-50" y1="22" x2="70" y2="-14" style="stroke-width:7"/><circle class="o" cx="-70" cy="-30" r="17" fill="{RED}"/><circle class="o" cx="-70" cy="30" r="17" fill="{RED}"/></g>'
b += lab(560, 570, 'Cut one branch: its twigs all fall', 's') + lab(590, 100, 'One clade = a branch', 's') + lab(590, 128, 'and all its twigs', 's')
put(F, 'term.4', b, SKY)

def shark(x, y, s=1):
    b = poly([(-110, 0), (-160, -50), (-150, 0), (-160, 48)], '#8a96a8') + el(0, 0, 120, 38, '#8a96a8')
    b += el(10, 14, 90, 16, '#e8eef4') + poly([(-10, -34), (20, -95), (50, -34)], '#8a96a8') + poly([(10, 30), (-10, 66), (40, 34)], '#8a96a8')
    b += dot(80, -8, 5) + line([(60, 10), (76, 14)], 3) + line([(52, 4), (68, 8)], 3)
    return g(b, x, y, s)
def dolphin(x, y, s=1):
    b = poly([(-100, -10), (-170, -6), (-175, 6), (-100, 18)], '#6f8fb0') + poly([(-175, 0), (-205, -8), (-205, 8)], '#6f8fb0')
    b += el(0, 0, 120, 38, '#6f8fb0', -4) + el(10, 14, 90, 16, '#dfe9f2', -4)
    b += poly([(-5, -34), (-30, -86), (40, -32)], '#6f8fb0') + el(115, 2, 36, 12, '#6f8fb0', 6) + dot(88, -8, 5)
    return g(b, x, y, s)
b = shark(200, 230, .9) + dolphin(590, 240, .9)
b += f'<ellipse cx="55" cy="230" rx="32" ry="68" fill="none" style="stroke:{RED};stroke-width:5"/><ellipse cx="445" cy="238" rx="50" ry="18" fill="none" style="stroke:{RED};stroke-width:5"/>'
b += lab(100, 430, 'Seen from behind:', 's') + lab(100, 456, 'upright tail', 's') + rect(95, 480, 12, 90, '#8a96a8', 5) + lab(590, 430, 'Seen from behind:', 's') + lab(590, 456, 'flat tail', 's') + el(590, 525, 90, 14, '#6f8fb0')
b += lab(400, 60, 'Look alike, but not close cousins', 't') + lab(200, 360, 'Shark', 's') + lab(590, 360, 'Dolphin', 's')
put(F, 'term.6', b, SKY)

b = thin([(300, 560), (300, 500)], TC, 8) + fk(300, 500, 130, 150, 440, 420, 500) + fk(440, 420, 320, 150, 560, 300, 360) + fk(560, 300, 500, 150, 640, 150, 230)
b += tip(130, 150, 'Earthworm', '#d98a7a', -28) + tip(320, 150, 'Shark', '#8a96a8', -28) + tip(500, 150, 'Dolphin', '#6f8fb0', -28) + tip(640, 150, 'Cow', '#fffdf5', -28)
put(F, 'term.7', b)

b = tree3(20, ('A', 'B', 'C'), [2, 3, 2, 3, 2, 3], cols=('#4aa3df',) * 3) + tree3(420, ('A', 'B', 'C'), [0, 1, 0, 1, 0, 1], cols=('#4aa3df',) * 3)
b += lab(150, 560, 'Many marks: many changes', 's') + lab(550, 560, 'Few marks: few changes', 's')
put(F, 'term.8', b)

def strip(letters, x0, y, w=70, cols=None, circ_i=None):
    b = ''
    for i, ch in enumerate(letters):
        b += rect(x0 + i * w, y, w, w, (cols or {}).get(i, '#fffdf5')) + lab(x0 + i * w + w / 2, y + w * .68, ch, 't')
    return b
b = strip('ATGGTGCAC', 85, 250) + lab(400, 170, 'One strand of DNA, read as letters', 't') + lab(400, 400, 'Each box is one letter', 's')
put(F, 'term.9', b)

b = strip('ATGGTGCAC', 85, 150) + strip('ATGGAGCAC', 85, 330, cols={4: '#f6c744'})
b += f'<circle cx="{85 + 4 * 70 + 35}" cy="365" r="52" fill="none" style="stroke:{RED};stroke-width:6"/>'
b += lab(400, 90, 'Same strand in two cousins', 't') + lab(400, 480, 'One letter differs: one change', 's') + lab(400, 530, 'Changes pile up as time passes', 's')
put(F, 'term.10', b)

b = circ(400, 300, 200, '#fffdf5')
for i, ch in enumerate('ACGT' * 3):
    a = math.radians(i * 30 - 90)
    b += lab(400 + 160 * math.cos(a), 300 + 160 * math.sin(a) + 9, ch, 't')
b += thin([(400, 300), (400, 170)], INK, 6) + thin([(400, 300), (500, 340)], INK, 6) + circ(400, 300, 10, RED)
b += pill(86, 300, 128, 'Human', '#f4c9a0') if False else ''
b += rect(20, 280, 120, 44, '#f4c9a0', 22) + lab(80, 311, 'Human', 's') + rect(660, 280, 120, 44, '#d9b08c', 22) + lab(720, 311, 'Chimp', 's')
b += arrow(142, 302, 195, 302) + arrow(658, 302, 605, 302) + lab(400, 560, 'DNA changes tick like a slow clock', 's')
put(F, 'term.11', b)

b = rect(90, 110, 620, 380, '#fffdf5', 12) + ''.join(thin([(110, y), (690, y)], '#bcd0e8', 2) for y in range(160, 480, 40)) + thin([(150, 110), (150, 490)], '#e8593b', 3)
b += lab(430, 250, '6 changes ÷ 20 rounds', 't') + lab(430, 330, '= 0.3 changes', 't') + lab(430, 390, 'in each round', 't')
put(F, 'term.12', b)

b = rect(100, 470, 250, 30, '#8a8f9c', 6) + rect(150, 440, 150, 30, '#c9ccd4', 4) + rect(180, 340, 90, 100, '#4a5a8a', 6) + lab(225, 400, '1 kg', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
b += lab(225, 300, 'A weight we know', 's')
b += rect(470, 360, 240, 120, '#d9c9a3', 14) + lab(590, 410, 'Fossil', 't') + lab(590, 450, 'about 50 million years', 's')
sp = ''.join(f'{"M" if i == 0 else "L"}{590 + (4 + i * 1.6) * math.cos(i * .45):.1f},{250 + (4 + i * 1.6) * math.sin(i * .45):.1f} ' for i in range(0, 52))
b += f'<circle class="o" cx="590" cy="250" r="54" fill="#d9c9a3"/><path d="{sp}" fill="none" style="stroke:#7a5a30;stroke-width:5"/>'
b += lab(590, 180, 'A date we know', 's')
put(F, 'term.13', b)

b = thin([(80, 330), (210, 330)], TC, 8) + fk(210, 330, 210, 230, 210, 430, 330) if False else ''
b = thin([(70, 300), (150, 300)], TC, 8) + thin([(150, 220), (150, 400)], TC, 8)
b += thin([(150, 220), (700, 220)], TC, 8) + thin([(150, 400), (370, 400)], TC, 8) + thin([(370, 340), (370, 460)], TC, 8)
b += thin([(370, 340), (700, 340)], TC, 8) + thin([(370, 460), (590, 460)], TC, 8) + thin([(590, 420), (590, 500)], TC, 8) + thin([(590, 420), (700, 420)], TC, 8) + thin([(590, 500), (700, 500)], TC, 8)
for yy, nm, cc in ((220, 'Crow', '#2a2f45'), (340, 'Cat', '#f28c28'), (420, 'Cow', '#fffdf5'), (500, 'Lizard', '#7ab648')): b += circ(700, yy, 14, cc) + lab(722, yy + 8, nm, 's', 'start')
b = b.replace(lab(722, 500 + 8, 'Lizard', 's', 'start'), lab(722, 540, 'Lizard', 's', 'start')) if False else b
b += rect(60, 548, 640, 10, '#e6cf97', 2)
for i, v in enumerate((100, 80, 60, 40, 20, 0)):
    x = 150 + i * 110
    b += thin([(x, 548), (x, 574)], INK, 3) + lab(x, 595, str(v) if v else 'today', 's')
b += lab(400, 90, 'A tree laid along a ruler', 't') + lab(400, 130, 'millions of years ago', 's')
put(F, 'term.14', b)

b = '<text class="t" x="400" y="120" text-anchor="middle" style="font-size:34px">((crow, crocodile), lizard)</text>'
b += fk(400, 540, 230, 220, 520, 400, 470) + fk(520, 400, 430, 220, 610, 220, 320)
b += tip(230, 220, 'Lizard', '#7ab648', -30) + tip(430, 220, 'Crow', '#2a2f45', -30) + tip(610, 220, 'Crocodile', '#8a9a60', -30)
b += lab(400, 580, 'The brackets are the forks', 's')
put(F, 'term.16', b)

def tree4(ox, order, col=TC, dashed=False):
    ln = dash if dashed else thin
    b = ''
    segs = [((ox + 130, 500), (ox + 130, 430)), ((ox + 60, 430), (ox + 200, 430)), ((ox + 60, 430), (ox + 60, 340)), ((ox + 200, 430), (ox + 200, 340)),
            ((ox + 20, 340), (ox + 100, 340)), ((ox + 20, 340), (ox + 20, 250)), ((ox + 100, 340), (ox + 100, 250)),
            ((ox + 160, 340), (ox + 240, 340)), ((ox + 160, 340), (ox + 160, 250)), ((ox + 240, 340), (ox + 240, 250))]
    for p, q in segs: b += ln([p, q], col, 7)
    for x, nm in zip((20, 100, 160, 240), order):
        b += circ(ox + x, 250, 13, NAMECOL[nm]) + lab(ox + x, 215, nm, 's')
    return b
b = tree4(30, ('crow', 'lizard', 'cat', 'cow')) + tree4(470, ('lizard', 'crow', 'cat', 'cow'))
b += lab(400, 380, '=', 't').replace('class="t"', 'class="t" style="font-size:80px"') + lab(400, 580, 'Flip a fork: same tree', 't')
put(F, 'expl.0', b)

rows = ('Shark', 'Dolphin', 'Cow'); cols_ = ('Backbone', 'Gills', 'Lungs', 'Milk', 'Hair')
has = {'Shark': (1, 1, 0, 0, 0), 'Dolphin': (1, 0, 1, 1, 1), 'Cow': (1, 0, 1, 1, 1)}
b = ''
for j, c in enumerate(cols_): b += lab(250 + j * 105 + 52, 150, c, 's')
for i, r in enumerate(rows):
    b += lab(40, 245 + i * 100, r, 't', 'start')
    for j in range(5):
        x, y = 250 + j * 105, 190 + i * 100
        b += rect(x, y, 100, 80, '#fffdf5' if not has[r][j] else '#d9efc8')
        if has[r][j]: b += thin([(x + 30, y + 42), (x + 46, y + 58), (x + 72, y + 22)], '#2e7a4a', 8)
put(F, 'expl.1', b)

def three(ox, nm, counts, total, best=False):
    b = tree3(ox, nm, counts, sx=.95)
    return b + lab(ox + 100, 540, f'{total} changes', 't') + (lab(ox + 100, 580, 'fewest', 's') if best else '')
b = three(0, ('Cow', 'Shark', 'Dolphin'), [3, 2, 3, 2, 2, 2], 14) + three(268, ('Shark', 'Dolphin', 'Cow'), [2, 1, 2, 2, 1, 2], 10, True) + three(536, ('Dolphin', 'Shark', 'Cow'), [3, 3, 3, 2, 3, 2], 16)
put(F, 'expl.2', b)

seq = 'ATGCTTACGA'
def dnarow(y, ins, nm):
    s = seq[:4] + ('CAG' if ins else '---') + seq[4:]
    b = lab(40, y + 38, nm, 's', 'start')
    for i, ch in enumerate(s):
        f = '#f6c744' if (ins and 4 <= i < 7) else '#fffdf5'
        b += rect(190 + i * 46, y, 46, 56, f) + lab(190 + i * 46 + 23, y + 38, ch, 't')
    return b
b = dnarow(190, 1, 'Species 1') + dnarow(280, 1, 'Species 2') + dnarow(370, 0, 'Species 3')
b += f'<rect x="{190 + 4 * 46 - 6}" y="170" width="{3 * 46 + 12}" height="276" rx="14" fill="none" style="stroke:{RED};stroke-width:5;stroke-dasharray:10 8"/>'
b += lab(400, 110, 'A short block, inserted in the same place', 't') + lab(400, 520, 'Sharing it points to one shared ancestor', 's')
put(F, 'expl.3', b)

b = rect(60, 450, 680, 12, '#e6cf97', 3)
for i, v in enumerate((100, 80, 60, 40, 20, 0)):
    x = 100 + i * 120
    b += thin([(x, 450), (x, 480)], INK, 3) + lab(x, 515, str(v) if v else 'today', 's')
b += lab(400, 560, 'millions of years ago', 's')
b += thin([(340, 450), (340, 300)], INK, 4) + circ(340, 290, 26, '#d9c9a3') + lab(340, 240, 'Fossil: dated', 's')
b += thin([(100 + 3 * 120 - 120 + 40, 150), (580, 150)], INK, 0) if False else ''
b += thin([(240, 130), (240, 330)], TC, 0) if False else ''
b += f'<path class="o n" d="M460,190 h120 M460,175 v30 M580,175 v30" style="stroke-width:6;stroke:{RED}"/>' + lab(520, 240, 'Undated fork:', 's') + lab(520, 268, 'somewhere here', 's')
b += thin([(520, 140), (520, 190)], TC, 7) if False else ''
b += dash([(460, 290), (460, 450)], RED, 3) + dash([(580, 290), (580, 450)], RED, 3)
b += thin([(520, 150), (470, 100)], TC, 7) + thin([(520, 150), (570, 100)], TC, 7) + thin([(520, 150), (520, 185)], TC, 7) + circ(520, 150, 8, RED)
put(F, 'expl.5', b)

def pair(cx, cy, a, b2, ca, cb):
    bb = thin([(cx, cy + 40), (cx, cy)], TC, 8) + thin([(cx, cy), (cx - 80, cy - 70)], TC, 8) + thin([(cx, cy), (cx + 80, cy - 70)], TC, 8)
    bb += circ(cx - 80, cy - 70, 15, ca) + circ(cx + 80, cy - 70, 15, cb) + lab(cx - 80, cy - 100, a, 's') + lab(cx + 80, cy - 100, b2, 's')
    return bb + circ(cx, cy, 8, RED)
b = pair(200, 250, 'Whale', 'Hippo', '#7a9ec8', '#a0a0a8') + pair(600, 250, 'Dugong', 'Elephant', '#8a9aa8', '#9aa0ab')
b += pair(200, 500, 'Crocodile', 'Crow', '#8a9a60', '#2a2f45') + pair(600, 500, 'Tomato', 'Potato', RED, '#c9a060')
put(F, 'expl.7', b)

TUBE = '#cfe3f2'
def tube(pts):
    s = ' '.join(f'{x},{y}' for x, y in pts)
    return (f'<polyline points="{s}" fill="none" stroke="{INK}" stroke-width="94" stroke-linejoin="round" stroke-linecap="round"/>', f'<polyline points="{s}" fill="none" stroke="{TUBE}" stroke-width="82" stroke-linejoin="round" stroke-linecap="round"/>')
tubes = [[(400, 525), (400, 420)], [(170, 160), (170, 420), (560, 420), (560, 300)], [(440, 160), (440, 300), (680, 300), (680, 160)]]
b = ''.join(tube(t)[0] for t in tubes) + ''.join(tube(t)[1] for t in tubes)
b += thin([(680, 170), (680, 300), (560, 300), (560, 395), (400, 395)], RED, 5) + thin([(170, 170), (170, 395), (400, 395)], RED, 5)
b += thin([(440, 170), (440, 300), (530, 300), (530, 445), (400, 445)], BLUE, 5) + thin([(400, 395), (400, 530)], RED, 5)
b += lab(170, 95, 'Gorilla', 's') + lab(440, 95, 'Chimp', 's') + lab(680, 95, 'Human', 's')
b += lab(120, 560, 'Tube: the species', 's') + lab(120, 586, 'Line: one gene', 's')
put(F, 'expl.8', b)

b = ''
for i, (x, mark) in enumerate(((40, 0), (290, 1), (540, 1))):
    b += rect(x, 150, 220, 330, '#fffdf5', 10) + thin([(x + 110, 150), (x + 110, 480)], '#d8d0b8', 3)
    for j, n in enumerate(('1', '2', '3', '3', '5', '6')):
        y = 215 + j * 46
        b += lab(x + 60, y, n, 't')
        if mark and n == '3': b += f'<circle cx="{x + 60}" cy="{y - 9}" r="22" fill="none" style="stroke:{RED};stroke-width:4"/>'
        b += thin([(x + 130, y + 8), (x + 200, y + 8)], '#b8c4d8', 3)
b = b.replace(lab(40 + 60, 215 + 3 * 46, '3', 't'), lab(100, 353, '4', 't'), 1) if False else b
b += lab(150, 110, 'Notebook A', 's') + lab(400, 110, 'Notebook B', 's') + lab(650, 110, 'Notebook C', 's') + lab(400, 560, 'Same odd slip, copied along', 's')
put(F, 'expl.9', b)

b = rect(0, 100, 800, 80, '#b0b4bc') + rect(0, 180, 800, 90, '#d6b88a') + rect(0, 270, 800, 80, '#b0b4bc') + rect(0, 350, 800, 250, '#c9a070')
b += lab(120, 150, 'Ash: dated', 's') + lab(120, 330, 'Ash: dated', 's')
b += f'<g transform="translate(300 228) rotate(-8)"><rect class="o" x="-90" y="-12" width="180" height="24" rx="12" fill="#fffdf5"/><circle class="o" cx="-96" cy="-12" r="18" fill="#fffdf5"/><circle class="o" cx="-96" cy="12" r="18" fill="#fffdf5"/><circle class="o" cx="96" cy="-12" r="18" fill="#fffdf5"/><circle class="o" cx="96" cy="12" r="18" fill="#fffdf5"/></g>'
b += lab(300, 290, 'Bone', 's').replace('y="290"', 'y="200"') if False else ''
b += lab(300, 190, 'Bone', 's') if False else ''
b += lab(550, 235, 'Bone', 's') if False else ''
b += strip('GATTACA', 440, 190, 46, {i: '#f6c744' for i in (1, 4)}).replace('class="o"', 'class="o"') if False else ''
for i, ch in enumerate('ATGCCGA'):
    b += rect(520 + i * 36, 196, 36, 44, ('#f6c744', '#4aa3df', '#7ab648', '#e8593b')[i % 4], 0) 
b += lab(640, 175, 'DNA from the bone', 's') + lab(400, 60, 'Ash above and below gives the age', 't')
put(F, 'expl.10', b, CREAM)

def tree3d(ox, names, y=0):
    return tree3(ox, names, None, '#6a6f80', True, cols=('#fffdf5', '#fffdf5', '#fffdf5'))
b = tree3(10, ('Sponge', 'Comb jelly', 'Others'), None, '#6a6f80', True, sx=1.5) + tree3(440, ('Comb jelly', 'Sponge', 'Others'), None, '#6a6f80', True, sx=1.5)
b += lab(390, 330, '?', 't').replace('class="t"', 'class="t" style="font-size:100px"') + lab(400, 570, 'Which branched off first?', 't')
put(F, 'expl.11', b)

b = ground(380, '#7a5230').replace('#7a5230', '#7a5230')
b = f'<path class="o" d="M110,300 L130,480 L670,480 L690,300 Z" fill="#b8bcc6"/><ellipse class="o" cx="400" cy="300" rx="290" ry="92" fill="#b8bcc6"/><ellipse class="o" cx="400" cy="304" rx="262" ry="76" fill="#3a1f4a"/>'
random.seed(9)
for i in range(70):
    a = random.random() * 6.283; r = random.random() ** .5
    b += f'<ellipse cx="{400 + r * 240 * math.cos(a):.0f}" cy="{304 + r * 66 * math.sin(a):.0f}" rx="6" ry="2.5" fill="#6a4a7a" transform="rotate({random.randint(-30, 30)} {400 + r * 240 * math.cos(a):.0f} {304 + r * 66 * math.sin(a):.0f})"/>'
b += f'<ellipse class="o" cx="640" cy="520" rx="34" ry="16" fill="#9ab86a" transform="rotate(-20 640 520)"/><line x1="610" y1="530" x2="670" y2="508" style="stroke:#4a6a30;stroke-width:3"/>'
b += lab(640, 574, 'Cardamom pod', 's') + lab(400, 110, 'Black rice pudding', 't')
put(F, 'story.6', b)

# ---------------- refraction ----------------
RAY, AIRC, WATC, BL, OR_ = '#d62f0f', '#eaf6fd', '#9bd0ea', '#2f7fd0', '#f28c28'
GLASS = '#c8ecf0'
def rayhead(p, q, col=RAY, s=15):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1; dx, dy = dx / L, dy / L
    tip_ = q; b1 = (q[0] - s * dx + s * .55 * dy, q[1] - s * dy - s * .55 * dx); b2 = (q[0] - s * dx - s * .55 * dy, q[1] - s * dy + s * .55 * dx)
    return f'<polygon points="{tip_[0]:.1f},{tip_[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="{col}"/>'
def ray(pts, col=RAY, w=5, head=True):
    b = f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" style="stroke:{col};stroke-width:{w};stroke-linecap:round;stroke-linejoin:round"/>'
    return b + (rayhead(pts[-2], pts[-1], col) if head else '')
def mathang(cx, cy, r, a1, a2, col=BL, w=5):
    """arc about (cx,cy) from math-angle a1 to a2 (deg, CCW from +x, y up)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    sweep = 0 if a2 > a1 else 1
    return f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 {sweep} {x2:.1f},{y2:.1f}" fill="none" style="stroke:{col};stroke-width:{w};stroke-linecap:round"/>'
def air_water(y=300, h=None):
    return rect(-5, -5, 810, y + 5, AIRC, 0, 'style="stroke:none"') + rect(-5, y, 810, 610 - y, WATC, 0, 'style="stroke:none"') + f'<line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>'
def sc(v, k): return (v[0] * k, v[1] * k)
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def dot2(a, b): return a[0] * b[0] + a[1] * b[1]
def unit(a): L = math.hypot(*a); return (a[0] / L, a[1] / L)
def refract(d, n_, n1, n2):
    d = unit(d); n_ = unit(n_)
    if dot2(d, n_) > 0: n_ = (-n_[0], -n_[1])
    c = -dot2(d, n_); r = n1 / n2; k = 1 - r * r * (1 - c * c)
    if k < 0: return None
    return add(sc(d, r), sc(n_, r * c - math.sqrt(k)))
def hit(p, d, poly):
    best = None
    for i in range(len(poly)):
        a, bb = poly[i], poly[(i + 1) % len(poly)]
        e = sub(bb, a); den = d[0] * e[1] - d[1] * e[0]
        if abs(den) < 1e-9: continue
        w_ = sub(a, p); t = (w_[0] * e[1] - w_[1] * e[0]) / den; u = (w_[0] * d[1] - w_[1] * d[0]) / den
        if t > 1e-6 and -1e-9 <= u <= 1 + 1e-9 and (best is None or t < best[0]): best = (t, add(p, sc(d, t)), (e[1], -e[0]))
    return best
def through(p, d, poly, n_=1.5, L=180):
    """path of a ray from p along d through a glass polygon; returns points [p, in, out, far]."""
    pts = [p]
    t, q, nrm = hit(p, d, poly); pts.append(q)
    d1 = refract(d, nrm, 1, n_)
    t, q2, nrm2 = hit(q, d1, poly); pts.append(q2)
    d2 = refract(d1, nrm2, n_, 1)
    pts.append(add(q2, sc(unit(d2), L)))
    return pts

# intro / story.2 : Snell's window
def window(extra):
    b = rect(0, 0, 800, 600, '#14527a', 0, 'style="stroke:none"') + circ(400, 300, 300, '#1c6a96').replace('class="o"', 'style="stroke:none"')
    b += circ(400, 300, 250, '#cfe0ea').replace('class="o"', 'style="stroke:#fff;stroke-width:6"')
    random.seed(11)
    for i in range(34):
        a = random.random() * 6.283; r = 190 + random.random() * 52
        x, y = 400 + r * math.cos(a), 300 + r * math.sin(a)
        b += el(round(x), round(y), random.randint(7, 15), random.randint(5, 10), random.choice(('#b8a47c', '#8a8f9c', '#c9b17a', '#6f7a8a')), random.randint(0, 90)).replace('class="o"', 'style="stroke:#566;stroke-width:1.5"')
    if extra:
        for x in (300, 330, 470, 505):
            b += f'<path d="M{x},248 q-8,-30 6,-60 q-10,30 12,60" fill="#3f9a4a" style="stroke:#2a6a30;stroke-width:3"/>' if False else ''
    b += circ(400, 300, 172, '#8fd0f5').replace('class="o"', 'style="stroke:#fff;stroke-width:6"')
    b += circ(400, 300, 172, 'none').replace('class="o"', 'style="stroke:#fff;stroke-width:3"')
    b += poly([(305, 265), (495, 265), (460, 305), (340, 305)], '#2f3550') + el(400, 262, 95, 10, '#3d4560') + rect(396, 190, 8, 74, '#2f3550') + poly([(404, 196), (450, 250), (404, 250)], '#fff6e0')
    b += lab(400, 36, 'Looking up from under water', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#14527a"')
    b += lab(400, 588, 'Bright window = the sky.  Silver ring = the seabed.', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#14527a"')
    return b
put(R, 'intro', window(False), '#14527a'); put(R, 'story.2', window(True), '#14527a')

def rayto(hx, hy, th, L=300, up=True):
    t = math.radians(th); return (hx - L * math.sin(t), hy - L * math.cos(t))
def raydown(hx, hy, ph, L=300):
    t = math.radians(ph); return (hx + L * math.sin(t), hy + L * math.cos(t))
def snell(th, n=1.33): return math.degrees(math.asin(math.sin(math.radians(th)) / n))
def label_bg(): return ''

b = air_water(330) + dash([(400, 90), (400, 330)], INK, 3) + dot(400, 330, 8, RED)
b += thin([(400, 300), (430, 300), (430, 330)], INK, 3) + lab(415, 125, 'normal', 't', 'start')
b += lab(60, 560, 'Water', 't', 'start') + lab(60, 60, 'Air', 't', 'start') + ray([rayto(400, 330, 50, 330), (400, 330)])
b += lab(445, 175, 'a line at 90° to the surface', 's', 'start')
put(R, 'term.0', b)

VX, VY = 200, 440
ang_ = math.degrees(math.atan2(250, 420))
b = thin([(VX, VY), (720, VY)], INK, 6) + thin([(VX, VY), (VX + 420, VY - 250)], INK, 6) + circ(VX, VY, 10, RED)
b += mathang(VX, VY, 170, 0, ang_, BL, 7) + rayhead((VX + 170 * math.cos(math.radians(ang_ - 6)), VY - 170 * math.sin(math.radians(ang_ - 6))), (VX + 170 * math.cos(math.radians(ang_)), VY - 170 * math.sin(math.radians(ang_))), BL, 18)
b += lab(VX + 210, VY - 70, 'angle', 't')
b += lab(400, 90, 'Two lines that meet make an angle', 't') + lab(400, 540, 'The curved arrow shows how far they open', 's')
put(R, 'term.1', b)

# protractor
b = f'<path class="o" d="M100,430 A300,300 0 0 1 700,430 Z" fill="#fdf0b8"/><path d="M180,430 A220,220 0 0 1 620,430" fill="none" style="stroke:{INK};stroke-width:2"/>'
for d_ in range(0, 181, 10):
    t = math.radians(d_); l = 36 if d_ % 30 == 0 else 18
    b += f'<line x1="{400 + 300 * math.cos(t):.1f}" y1="{430 - 300 * math.sin(t):.1f}" x2="{400 + (300 - l) * math.cos(t):.1f}" y2="{430 - (300 - l) * math.sin(t):.1f}" style="stroke:{INK};stroke-width:3"/>'
for d_ in (0, 30, 60, 90):
    t = math.radians(d_); b += lab(400 + 236 * math.cos(t), 430 - 236 * math.sin(t) + 8, str(d_), 's')
b += circ(400, 430, 9, RED) + thin([(400, 430), (700, 430)], INK, 3)
b += lab(400, 520, 'Angles are measured in degrees (°)', 't')
put(R, 'term.2', b)

# torch + card
b = rect(60, 270, 230, 100, '#e8593b', 14) + poly([(290, 255), (350, 235), (350, 405), (290, 385)], '#f6c744') + rect(350, 230, 22, 180, '#1b1b25', 3)
b += rect(350, 322, 22, 8, YEL, 0, 'style="stroke:none"') + thin([(372, 326), (730, 326)], '#f2c230', 7) + rayhead((600, 326), (740, 326), '#f2c230', 22)
b += rect(100, 290, 60, 24, '#fffdf5', 6) + lab(240, 470, 'Torch', 't') + lab(361, 470, 'Black card', 's') + lab(361, 498, 'with a slit', 's') + lab(580, 400, 'Thin straight beam', 's')
put(R, 'term.3', b, '#3a3f58')
b = b  # dark bg labels need light text
o[f'{R}__term.3'] = o[f'{R}__term.3'].replace('class="t"', 'class="t" style="fill:#fff;stroke:#3a3f58"').replace('class="s"', 'class="s" style="fill:#fff;stroke:#3a3f58"')

def refr_scene(th, show_in=True, show_out=False, water_y=330, lbl=True):
    hx, hy = 400, water_y; ph = snell(th)
    b = air_water(hy) + dash([(hx, hy - 240), (hx, hy + 240)], INK, 3)
    b += ray([rayto(hx, hy, th, 330), (hx, hy)]) + ray([(hx, hy), raydown(hx, hy, ph, 300)]) + dot(hx, hy, 7, INK)
    return b
b = air_water(330) + dash([(400, 80), (400, 330)], INK, 3) + ray([rayto(400, 330, 55, 330), (400, 330)]) + dot(400, 330, 7)
b += mathang(400, 330, 110, 90, 145, BL, 7) + lab(310, 215, 'angle', 't').replace('class="t"', 'class="t" style="fill:#1d5fa8"') + lab(310, 245, 'in air', 's').replace('class="s"', 'class="s" style="fill:#1d5fa8"')
b += lab(415, 120, 'normal', 's', 'start') + lab(60, 560, 'Water', 't', 'start') + lab(60, 60, 'Air', 't', 'start')
put(R, 'term.4', b)

ph = snell(55)
b = air_water(330) + dash([(400, 80), (400, 580)], INK, 3) + ray([rayto(400, 330, 55, 330), (400, 330)]) + ray([(400, 330), raydown(400, 330, ph, 300)]) + dot(400, 330, 7)
b += mathang(400, 330, 110, 270, 270 + ph, OR_, 7) + lab(520, 500, 'angle in water', 't').replace('class="t"', 'class="t" style="fill:#b85f00"') + lab(520, 530, 'is smaller', 's')
b += lab(415, 120, 'normal', 's', 'start') + lab(60, 570, 'Water', 't', 'start') + lab(60, 60, 'Air', 't', 'start') + lab(250, 300, 'Ray bends', 's').replace('x="250"', 'x="150"') if False else ''
b += lab(415, 120, 'normal', 's', 'start') + lab(60, 570, 'Water', 't', 'start') + lab(60, 60, 'Air', 't', 'start')
put(R, 'term.5', b)

b = ''
mats = (('Air', '#eaf6fd', 150), ('Water', '#9bd0ea', 113), ('Glass', '#c8ecf0', 100), ('Diamond', '#e8e0ff', 62))
for i, (nm, col, L) in enumerate(mats):
    x = 40 + i * 185
    b += rect(x, 190, 170, 200, col, 10) + lab(x + 85, 160, nm, 't')
    b += thin([(x + 85 - L / 2, 290), (x + 85 + L / 2 - 8, 290)], RAY, 8) + rayhead((x + 85 - L / 2, 290), (x + 85 + L / 2, 290), RAY, 20)
b += lab(400, 470, 'Light moves fastest in air', 't') + lab(400, 510, 'and slowest in diamond (shorter arrow = slower)', 's')
put(R, 'term.6', b)

b = rect(0, 0, 800, 260, '#eaf6fd', 0, 'style="stroke:none"') + rect(100, 260, 600, 240, GLASS, 8) + lab(90, 90, 'Air', 't') + lab(190, 470, 'Glass', 't')
b += ray([(160, 500), (400, 260)]) + ray([(400, 260), (640, 500)]) + dot(400, 260, 6, INK) + dash([(400, 140), (400, 400)], INK, 3)
b += lab(400, 560, 'No light escapes: it all bounces back', 's')
put(R, 'term.7', b)

SY = 240
b = air_water(SY) + lab(60, 60, 'Air', 't', 'start') + lab(60, 560, 'Water', 't', 'start')
sx0, sy0 = 90, 510
hxs = [sx0 + (sy0 - SY) * math.tan(math.radians(t_)) for t_ in (22, 48.75, 62)]
b += dash([(hxs[1], 120), (hxs[1], 400)], INK, 3)
ex = math.degrees(math.asin(1.33 * math.sin(math.radians(22))))
b += ray([(sx0, sy0), (hxs[0], SY)], RAY) + ray([(hxs[0], SY), (hxs[0] + 140 * math.sin(math.radians(ex)), SY - 140 * math.cos(math.radians(ex)))], RAY)
b += ray([(sx0, sy0), (hxs[1], SY)], BL) + ray([(hxs[1], SY), (hxs[1] + 150, SY - 2)], BL)
b += ray([(sx0, sy0), (hxs[2], SY)], '#2a8a3a') + ray([(hxs[2], SY), (hxs[2] + 130 * math.sin(math.radians(62)), SY + 130 * math.cos(math.radians(62)))], '#2a8a3a')
b += dot(sx0, sy0, 11, YEL).replace('<circle', '<circle stroke="#1f2440" stroke-width="3"')
b += f'<path d="M{hxs[1] - 110 * math.sin(math.radians(48.75)):.1f},{SY + 110 * math.cos(math.radians(48.75)):.1f} A110,110 0 0 1 {hxs[1]:.1f},{SY + 110}" fill="none" style="stroke:{BL};stroke-width:6"/>'
b += lab(300, 520, 'critical angle', 't', 'start').replace('class="t"', 'class="t" style="fill:#1d5fa8"') + lab(300, 548, 'the ray skims the surface', 's', 'start') + thin([(360, 500), (hxs[1] - 6, SY + 112)], BL, 3)
b += lab(hxs[0] + 70, 125, 'leaves', 's', 'start') + lab(hxs[2] + 20, 420, 'bounces back', 's', 'start')
put(R, 'term.8', b)

# optical fibre
def fibre_path(t):
    x = 120 + 560 * t; y = 300 + 120 * math.sin(t * math.pi * 2.2) * (1 - .3 * t) - 40 * t
    return (x, y)
pts = [fibre_path(i / 200) for i in range(201)]
poly_ = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
b = f'<polyline points="{poly_}" fill="none" stroke="{INK}" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{poly_}" fill="none" stroke="#dff3f6" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"/>'
zz = []
for i in range(0, 200, 5):
    p0, p1 = pts[i], pts[i + 1]; nx, ny = -(p1[1] - p0[1]), (p1[0] - p0[0]); L = math.hypot(nx, ny) or 1
    sgn = 1 if (i // 5) % 2 == 0 else -1
    zz.append((p0[0] + sgn * 17 * nx / L, p0[1] + sgn * 17 * ny / L))
b += ray(zz, RAY, 4)
b += lab(400, 90, 'A glass strand as thin as a hair', 't') + lab(400, 560, 'Light zigzags inside, bouncing off the walls', 's')
put(R, 'term.9', b)

# prism
PR = [(250, 480), (550, 480), (400, 230)]
d0 = unit((1, -0.25))
p0 = (60, 400)
pp = through(p0, d0, PR, 1.5)
b = poly(PR, GLASS) + ray([pp[0], pp[1]], RAY) + ray([pp[1], pp[2]], RAY, 5, False) + ray([pp[2], pp[3]], RAY)
b += lab(400, 530, 'Glass prism', 't') + lab(400, 80, 'The ray bends toward the base', 't')
put(R, 'term.10', b)

def lens_concave(x, h=260, w=22, wm=8):
    return f'<path class="o" d="M{x - w},{300 - h / 2} Q{x - wm * 1.4 + 0},300 {x - w},{300 + h / 2} L{x + w},{300 + h / 2} Q{x + wm * 1.4},300 {x + w},{300 - h / 2} Z" fill="{GLASS}"/>'
def lens_convex(x, h=260, w=34):
    return f'<path class="o" d="M{x},{300 - h / 2} Q{x + w * 2},300 {x},{300 + h / 2} Q{x - w * 2},300 {x},{300 - h / 2} Z" fill="{GLASS}"/>'
b = dash([(40, 300), (760, 300)], '#9aa0ab', 2)
for dy in (-90, -45, 45, 90):
    b += ray([(60, 300 + dy), (300, 300 + dy)], RAY, 4, False) + thin([(300, 300 + dy), (300, 300 + dy)], RAY, 4)
    b += ray([(300, 300 + dy), (700, 300 + dy * 2.3)], RAY, 4)
b += lens_concave(300) + lab(400, 560, 'A hollow lens spreads rays apart', 't') + lab(300, 100, 'Thin in the middle', 's')
put(R, 'term.11', b)

b = dash([(40, 300), (760, 300)], '#9aa0ab', 2)
fx = 560
for dy in (-100, -50, 50, 100):
    b += ray([(60, 300 + dy), (300, 300 + dy)], RAY, 4, False) + ray([(300, 300 + dy), (fx, 300)], RAY, 4, False) + rayhead((300 + (fx - 300) * .5, 300 + dy * .5), (fx - 4, 300 + 0), RAY, 0) if False else ray([(60, 300 + dy), (300, 300 + dy), (fx, 300)], RAY, 4)
b += lens_convex(300) + circ(fx, 300, 9, INK)
b += rect(300, 440, 260, 16, '#f6e08a', 2)
for k in range(0, 261, 20): b += f'<line x1="{300 + k}" y1="440" x2="{300 + k}" y2="{452 if k % 100 else 458}" style="stroke:{INK};stroke-width:2"/>'
b += thin([(300, 330), (300, 440)], INK, 2) + thin([(fx, 310), (fx, 440)], INK, 2) + lab(430, 490, 'Distance to the focus', 't') + lab(fx, 270, 'focus', 's')
put(R, 'term.12', b)

# spectacles
b = circ(260, 320, 105, '#dff3f6') + circ(540, 320, 105, '#dff3f6') + path('M365,300 Q400,270 435,300', 'none', 9)
b += thin([(155, 300), (80, 250)], INK, 12) + thin([(645, 300), (720, 250)], INK, 12) + thin([(155, 300), (60, 230)], INK, 0)
b += f'<text x="95" y="215" class="t" style="font-size:36px">+2</text>' + lab(400, 520, 'Reading spectacles: +2', 't') + lab(400, 560, 'The + means bulging lenses', 's')
b += arrow(130, 225, 106, 252) if False else ''
put(R, 'term.13', b)

# eyes
def eye_base(cx=470, cy=300, r=150):
    b = el(cx, cy, r, r * .9, '#fffdf5') + f'<path d="M{cx + r * .55},{cy - r * .62} A{r},{r * .9} 0 0 1 {cx + r * .55},{cy + r * .62}" fill="none" style="stroke:{RED};stroke-width:12;stroke-linecap:round"/>'
    b += el(cx - r + 55, cy, 18, 62, GLASS)
    return b
def eye_view(ox, sc_, rays_end, back_pt=None, hollow=False, bulge=False):
    pass
def tree_small(x, y, s=1):
    return g(rect(-5, -40, 10, 40, '#7a5230') + circ(0, -62, 34, '#4f9a3e') + circ(-24, -42, 22, '#4f9a3e') + circ(24, -42, 22, '#4f9a3e'), x, y, s)
# term.14 short sight
b = tree_small(70, 330, 1.0) + lab(70, 370, 'far tree', 's') + eye_base()
fx_ = 480
for dy in (-45, 0, 45):
    b += ray([(130, 300 + dy), (365, 300 + dy), (fx_, 300), (585, 300 + dy * 1.3 * -1)], RAY, 4)
b += circ(fx_, 300, 8, INK) + lab(fx_, 245, 'focus too early', 's') + lab(585, 560, 'rays spread', 's').replace('x="585"', 'x="470"') if False else ''
b += circ(fx_, 300, 8, INK) + lab(470, 520, 'Rays meet in front of the retina', 't') + lab(470, 555, 'then spread: a blurry far view', 's') + lab(600, 140, 'retina', 's')
put(R, 'term.14', b)

# term.15 long sight
b = f'<g>{rect(40, 290, 60, 50, "#e8c860", 4)}{rect(54, 300, 32, 6, "#fffdf5")}{rect(54, 315, 32, 6, "#fffdf5")}</g>' + lab(70, 380, 'near book', 's') + eye_base()
fx2 = 680
for dy in (-45, 0, 45):
    b += ray([(100, 300 + dy * .25), (365, 300 + dy), (585, 300 + dy * .55)], RAY, 4, False)
    b += dash([(585, 300 + dy * .55), (fx2, 300)], RAY, 3)
b += ray([(100, 300), (365, 300), (585, 300)], RAY, 4, False) + circ(fx2, 300, 8, INK, ) + lab(fx2, 250, 'focus', 's')
b += lab(450, 520, 'Rays would meet behind the retina', 't') + lab(450, 555, 'so a near book is blurry', 's') + lab(600, 140, 'retina', 's')
put(R, 'term.15', b)

# term.16 cut-open eye
b = f'<path class="o" d="M330,300 A200,180 0 1 1 330,301 Z" fill="#fffdf5"/>' if False else ''
b = el(420, 300, 220, 200, '#fffdf5') + el(215, 300, 30, 90, GLASS) + f'<path d="M570,130 A220,200 0 0 1 570,470" fill="none" style="stroke:{RED};stroke-width:14;stroke-linecap:round"/>'
b += circ(215, 300, 0, 'none') + f'<g transform="translate(585 240) rotate(180) scale(1.0)">{rect(-5, -40, 10, 40, "#7a5230")}{circ(0, -62, 34, "#7ab648")}{circ(-24, -42, 22, "#7ab648")}{circ(24, -42, 22, "#7ab648")}</g>'
b += circ(585, 300, 85, 'none').replace('class="o"', 'style="stroke:#f6c744;stroke-width:5;stroke-dasharray:6 6"')
b += lab(400, 70, 'Inside a cut-open eye', 't') + lab(400, 540, 'A tiny upside-down tree glows on the retina', 's')
put(R, 'term.16', b)

# mirage
b = rect(0, 0, 800, 300, '#bfe3f5', 0, 'style="stroke:none"') + rect(0, 300, 800, 300, '#d9c9a3', 0, 'style="stroke:none"')
b += poly([(370, 300), (430, 300), (800, 600), (0, 600)], '#6a6f7a') + poly([(397, 300), (403, 300), (420, 600), (380, 600)], '#f6c744') if False else poly([(375, 300), (425, 300), (780, 600), (20, 600)], '#6a6f7a')
b += el(400, 322, 230, 38, '#bfe3f5', 0, 'style="stroke:#fff;stroke-width:3"') + el(400, 322, 205, 26, '#e8f6ff')
def lorry(x, y, s, flip=1):
    return (f'<g transform="translate({x} {y}) scale({s} {s * flip})">' + rect(-60, -40, 74, 40, '#e8593b', 3) + rect(18, -28, 34, 28, '#4aa3df', 3)
            + rect(30, -22, 14, 12, '#dff3f6', 2) + circ(-38, 2, 9, INK) + circ(-8, 2, 9, INK) + circ(36, 2, 9, INK) + '</g>')
b += lorry(400, 308, 1.3) + lorry(400, 334, 1.3, -1)
b += lab(400, 70, 'Hot road: a shiny patch ahead', 't') + lab(180, 540, 'Hot air near the road', 's').replace('x="180"', 'x="400"').replace('y="540"', 'y="560"') + lab(400, 110, 'It mirrors the sky and an upside-down lorry', 's')
put(R, 'term.18', b)

# rails
b = rect(0, 0, 800, 600, '#bfe3f5', 0, 'style="stroke:none"') + rect(0, 250, 800, 350, '#a9b98a', 0, 'style="stroke:none"') + f'<line class="o" x1="0" y1="250" x2="800" y2="250"/>'
b += poly([(380, 250), (420, 250), (640, 600), (160, 600)], '#b8a88a')
for i in range(10):
    t = (i / 10) ** 1.7; y = 260 + t * 340; w = 20 + t * 460
    b += f'<line x1="{400 - w / 2 - 20 * t:.0f}" y1="{y:.0f}" x2="{400 + w / 2 + 20 * t:.0f}" y2="{y:.0f}" style="stroke:#6b4a2b;stroke-width:{3 + t * 14:.0f}"/>'
b += thin([(396, 250), (180, 600)], '#4a4f5c', 9) + thin([(404, 250), (620, 600)], '#4a4f5c', 9)
b += lab(400, 70, 'Rails stay the same distance apart', 't') + lab(400, 110, 'but seem to meet far away', 's')
put(R, 'term.19', b)

# ---- refraction: explain pictures ----
th = 60; ph = snell(60)
b = air_water(330) + dash([(400, 70), (400, 590)], INK, 3) + ray([rayto(400, 330, th, 340), (400, 330)]) + ray([(400, 330), raydown(400, 330, ph, 300)]) + dot(400, 330, 7)
b += mathang(400, 330, 120, 90, 90 + th, BL, 7) + lab(285, 200, '60°', 't').replace('class="t"', 'class="t" style="fill:#1d5fa8;font-size:32px"')
b += mathang(400, 330, 120, 270, 270 + ph, OR_, 7) + lab(455, 485, '41°', 't').replace('class="t"', 'class="t" style="fill:#b85f00;font-size:32px"')
b += lab(415, 100, 'normal', 's', 'start') + lab(60, 60, 'Air', 't', 'start') + lab(60, 570, 'Water', 't', 'start') + lab(620, 270, 'The ray bends toward', 's').replace('x="620"', 'x="580"') + lab(580, 298, 'the normal in water', 's')
put(R, 'expl.0', b)

NS = (('Air', 1.0, '#eaf6fd'), ('Water', 1.33, '#9bd0ea'), ('Oil', 1.47, '#f3dd7a'), ('Glass', 1.5, '#c8ecf0'), ('Diamond', 2.4, '#e8e0ff'))
b = thin([(40, 440), (760, 440)], INK, 4) + lab(400, 60, 'Refractive index (taller = slower light)', 't')
for i, (nm, n_, col) in enumerate(NS):
    x = 70 + i * 140; h = n_ * 135
    b += rect(x, 440 - h, 100, h, col, 4) + lab(x + 50, 440 - h - 12, str(n_).rstrip('0').rstrip('.') if n_ != 1.0 else '1', 't')
    L = 90 / n_
    b += thin([(x + 50 - L / 2, 500), (x + 50 + L / 2 - 6, 500)], RAY, 7) + rayhead((x + 50 - L / 2, 500), (x + 50 + L / 2, 500), RAY, 16) + lab(x + 50, 545, nm, 's')
b += lab(760, 585, 'arrow = speed of light', 's', 'end')
put(R, 'expl.1', b)

# glass block & prism
BLK = [(110, 220), (330, 220), (330, 420), (110, 420)]
d0 = unit((1, .55)); p0 = (20, 250)
pp = through(p0, d0, BLK, 1.5)
parallel = [(20, 250), (pp[1][0], pp[1][1])]
b = poly(BLK, GLASS) + ray([pp[0], pp[1]], RAY, 5, False) + ray([pp[1], pp[2]], RAY, 5, False) + ray([pp[2], pp[3]], RAY)
b += dash([(20, 250), (pp[3][0] + 0, 250 + (pp[3][0] - 20) * .55 if False else 250 + (pp[3][0] - 20) * .55)], '#9aa0ab', 3)
PR2 = [(450, 450), (700, 450), (575, 220)]
pq = through((370, 340), unit((1, -.2)), PR2, 1.5, 90)
b += poly(PR2, GLASS) + ray([pq[0], pq[1]], RAY, 5, False) + ray([pq[1], pq[2]], RAY, 5, False) + ray([pq[2], pq[3]], RAY)
b += lab(220, 500, 'Glass block:', 's') + lab(220, 528, 'ray comes out parallel,', 's') + lab(220, 556, 'but shifted sideways', 's') + lab(575, 500, 'Prism: ray turns', 's') + lab(575, 528, 'toward the base', 's')
put(R, 'expl.2', b)

# fish and cone
def plainfish(x, y, s=1, col='#9aa8c0', flip=1):
    b = poly([(-48, 0), (-82, -28), (-82, 28)], col) + el(0, 0, 56, 34, col) + poly([(-5, -33), (12, -52), (30, -30)], col) + dot(32, -8, 5) + el(0, 14, 40, 10, '#e8eef4')
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
b = air_water(200) + lab(30, 80, 'Air', 't', 'start')
b += poly([(100, 200), (440, 200), (300, 470), (240, 470)], '#fff6c8').replace('class="o"', 'style="stroke:#f2a30a;stroke-width:3;stroke-dasharray:8 6"')
for xx, aa in ((120, 160), (200, 200), (270, 250)): pass
b += ray([(90, 50), (150, 200)], '#f2a30a', 4, False) + ray([(300, 40), (270, 200), (268, 460)], '#f2a30a', 4, False) + ray([(430, 70), (400, 200), (284, 462)], '#f2a30a', 4)
b += plainfish(270, 495, .9) + lab(270, 580, 'The whole sky squeezes into a cone', 's')
b += circ(600, 300, 130, '#14527a') + circ(600, 300, 100, '#8fd0f5').replace('class="o"', 'style="stroke:#fff;stroke-width:5"') + f'<g>' + circ(600, 300, 130, 'none').replace('class="o"', 'style="stroke:#cfe0ea;stroke-width:28"') + '</g>'
random.seed(5)
for i in range(18):
    a_ = random.random() * 6.283; r = 105 + random.random() * 18
    b += el(round(600 + r * math.cos(a_)), round(300 + r * math.sin(a_)), 7, 5, random.choice(('#b8a47c', '#8a8f9c')), random.randint(0, 90)).replace('class="o"', 'style="stroke:#566;stroke-width:1"')
b += lab(600, 480, 'Fish view: window of sky,', 's') + lab(600, 508, 'silver ring of pebbles', 's')
put(R, 'expl.3', b)

# jet and fibre
b = rect(0, 0, 800, 600, '#1a1f38', 0, 'style="stroke:none"')
b += rect(30, 150, 110, 210, '#b8d8e8', 14, 'style="fill-opacity:.55"') + rect(34, 230, 102, 126, '#4aa3df', 8, 'style="fill-opacity:.7;stroke:none"')
b += rect(8, 262, 24, 48, '#e8593b', 4) if False else ''
b += thin([(20, 300), (60, 300)], '#7fff7f', 5) if False else ''
jet = [(140 + x_, 320 + 0.0026 * x_ * x_) for x_ in range(0, 271, 10)]
jp = ' '.join(f'{x:.0f},{y:.0f}' for x, y in jet)
b += f'<polyline points="{jp}" fill="none" stroke="#f8f0a0" stroke-width="30" stroke-linecap="round" opacity=".28"/><polyline points="{jp}" fill="none" stroke="#fff6a0" stroke-width="12" stroke-linecap="round"/><polyline points="{jp}" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>'
b += rect(90, 262, 14, 120, '#e8593b', 3) if False else ''
b += f'<g transform="translate(10 330)">{rect(0, -14, 40, 28, "#e8593b", 4)}<polygon points="40,-6 90,-3 90,3 40,6" fill="#7fff7f"/></g>'
b += rect(560, 220, 220, 130, '#8fb8c8', 20, 'style="fill-opacity:.5"')
b += thin([(560, 285), (780, 285)], INK, 0) if False else ''
b += f'<rect x="560" y="240" width="220" height="90" rx="12" fill="#cfe9f0" style="stroke:#fff;stroke-width:3"/><rect x="560" y="262" width="220" height="46" fill="#a9d0de" style="stroke:none"/>'
zz = [(570, 285)]
for i in range(1, 11): zz.append((570 + i * 20, 285 + (-1) ** i * 18))
b += ray(zz, '#fff6a0', 4)
b += lab(150, 90, 'Water jet in a dark room', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1a1f38"') + lab(670, 190, 'Optical fibre, cut open', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1a1f38"')
b += lab(400, 560, 'Light stays inside the water, just as inside the fibre', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1a1f38"')
put(R, 'expl.4', b, '#1a1f38')

# lens pair focus
def convex_lens(x, cy, h=240): return lens_convex(x, h).replace('300', str(cy)) if False else (
    f'<path class="o" d="M{x},{cy - h / 2} Q{x + 68},{cy} {x},{cy + h / 2} Q{x - 68},{cy} {x},{cy - h / 2} Z" fill="{GLASS}"/>')
def concave_lens(x, cy, h=240):
    return f'<path class="o" d="M{x - 20},{cy - h / 2} Q{x - 8},{cy} {x - 20},{cy + h / 2} L{x + 20},{cy + h / 2} Q{x + 8},{cy} {x + 20},{cy - h / 2} Z" fill="{GLASS}"/>'
b = dash([(20, 160), (390, 160)], '#9aa0ab', 2) + dash([(410, 160), (780, 160)], '#9aa0ab', 2)
cy1 = 190; cy2 = 190
b = dash([(10, cy1), (390, cy1)], '#9aa0ab', 2) + dash([(410, cy2), (790, cy2)], '#9aa0ab', 2)
for dy in (-70, -35, 35, 70):
    b += ray([(20, cy1 + dy), (170, cy1 + dy), (330, cy1)], RAY, 4)
b += convex_lens(170, cy1, 200) + circ(330, cy1, 8, INK) + thin([(170, cy1 + 120), (330, cy1 + 120)], INK, 3) + thin([(170, cy1 + 108), (170, cy1 + 132)], INK, 3) + thin([(330, cy1 + 108), (330, cy1 + 132)], INK, 3) + lab(250, cy1 + 160, 'focal length', 's')
for dy in (-70, -35, 35, 70):
    b += ray([(420, cy2 + dy), (570, cy2 + dy), (760, cy2 + dy * 2.2)], RAY, 4)
    b += dash([(570, cy2 + dy), (570 - 160, cy2 + dy * 0)], RED, 2) if False else f'<polyline points="570,{cy2 + dy} {570 - 150 * (1 - 0)},{cy2 + dy * 0:.0f}" fill="none" style="stroke:#9aa0ab;stroke-width:2;stroke-dasharray:6 6"/>' if False else ''
fp = 570 - 160
for dy in (-70, -35, 35, 70):
    ex_ = 760; ey_ = cy2 + dy * 2.2
    b += f'<polyline points="570,{cy2 + dy} {fp},{cy2}" fill="none" style="stroke:#7a7f8c;stroke-width:3;stroke-dasharray:7 6"/>'
b += concave_lens(570, cy2, 200) + circ(fp, cy2, 8, INK) + thin([(fp, cy2 + 120), (570, cy2 + 120)], INK, 3) + lab(480, cy2 + 160, 'focal length', 's')
b += lab(200, 50, 'Bulging lens', 't') + lab(590, 50, 'Hollow lens', 't') + lab(200, 480, 'Rays meet at a real point', 's') + lab(590, 480, 'Dotted lines trace back', 's') + lab(590, 508, 'to a point behind', 's')
put(R, 'expl.6', b)

# eyes corrected
def mini_eye(cx, cy, r=120):
    return el(cx, cy, r, r * .9, '#fffdf5') + f'<path d="M{cx + r * .55},{cy - r * .62} A{r},{r * .9} 0 0 1 {cx + r * .55},{cy + r * .62}" fill="none" style="stroke:{RED};stroke-width:11;stroke-linecap:round"/>' + el(cx - r + 42, cy, 14, 48, GLASS)
b = mini_eye(250, 300) + mini_eye(650, 300)
for dy in (-36, 0, 36):
    # left: hollow lens first (spreads), rays then meet on the retina
    b += ray([(30, 300 + dy), (58, 300 + dy), (131, 300 + dy * 1.5), (320, 300)], RAY, 4)
    b += ray([(430, 300 + dy), (458, 300 + dy), (531, 300 + dy * .7), (720, 300 + dy * 0)], RAY, 4) if False else ''
for dy in (-36, 0, 36):
    b += ray([(430, 300 + dy), (480, 300 + dy), (531, 300 + dy * .8), (722, 300)], RAY, 4)
b += concave_lens(58, 300, 130) + convex_lens(480, 300, 130)
b += lab(200, 130, 'Short sight', 't') + lab(200, 160, 'hollow lens in front', 's') + lab(600, 130, 'Long sight', 't') + lab(600, 160, 'bulging lens in front', 's')
b += lab(200, 500, 'Focus lands on the retina', 's') + lab(600, 500, 'Focus lands on the retina', 's')
put(R, 'expl.7', b)

# telescope
b = rect(160, 215, 520, 170, '#c9d2e0', 10) + rect(160, 215, 520, 170, 'none', 10, 'style="fill:none"')
b = rect(150, 225, 540, 150, '#b8c4d6', 8)
b += tree_small(40, 340, .9) + lab(60, 400, 'far tree', 's')
for dy in (-50, 0, 50):
    b += ray([(90, 300 + dy), (210, 300 + dy), (470, 300 - dy * 0 + dy * -.0), ], RAY, 4, False) if False else ''
fpt = 470
for dy in (-50, 0, 50):
    b += ray([(100, 300 + dy * .6), (210, 300 + dy), (fpt, 300 - dy * .3 * 0), (610, 300 + dy * -0.0)], RAY, 4, False) if False else ''
for dy in (-55, 0, 55):
    b += ray([(95, 300 + dy), (210, 300 + dy), (fpt, 300 + 0)], RAY, 4, False)
    b += ray([(fpt, 300), (620, 300 + dy * .6), (720, 300 + dy * .6)], RAY, 4, True) if False else ''
b += f'<g transform="translate({fpt} 300) rotate(180) scale(.3)">{rect(-5, -40, 10, 40, "#7a5230")}{circ(0, -62, 34, "#4f9a3e")}</g>'
b += ray([(fpt, 300), (620, 300 - 40)], RAY, 4, False) + ray([(fpt, 300), (620, 300 + 40)], RAY, 4, False) + ray([(620, 300 - 40), (720, 300 - 40)], RAY, 4) + ray([(620, 300 + 40), (720, 300 + 40)], RAY, 4)
b += convex_lens(210, 300, 190) + convex_lens(620, 300, 100)
b += lab(210, 150, 'Large lens', 's') + lab(620, 190, 'Small lens', 's') + lab(fpt, 440, 'Small upside-down picture', 's') + lab(400, 520, 'A telescope', 't')
put(R, 'expl.8', b)

# ---------------- perception ----------------
BRAIN = '#f4a6b5'
def brain(x, y, s=1):
    b = el(0, 0, 100, 74, BRAIN)
    for d in ('M-60,-20 q20,-28 44,-4', 'M-10,-44 q26,10 20,36 q-18,-6 -30,18', 'M30,-40 q36,16 14,48', 'M-70,16 q26,-16 48,10 q18,22 40,6', 'M20,30 q26,10 44,-10', 'M-24,46 q10,-14 30,-6'):
        b += f'<path d="{d}" fill="none" style="stroke:#c9748c;stroke-width:4;stroke-linecap:round"/>'
    return g(b, x, y, s)
def bubble(x, y, w=220, h=130, tail_to=None):
    b = el(x, y, w / 2, h / 2, '#fffdf5') + circ(x - w / 2 + 20, y + h / 2 + 22, 14, '#fffdf5') + circ(x - w / 2 + 2, y + h / 2 + 52, 8, '#fffdf5')
    return b
def tail_bub(x, y, w, h, dx, dy):  # bubble with 2 small circles towards (dx,dy)
    return el(x, y, w / 2, h / 2, '#fffdf5') + circ(x + dx * .55, y + dy * .55, 13, '#fffdf5') + circ(x + dx, y + dy, 8, '#fffdf5')
def mango(x, y, s=1, rot=-20):
    b = el(0, 0, 70, 50, '#f6b02c') + el(14, -4, 40, 28, '#f28c28') + poly([(-4, -46), (24, -78), (40, -50)], '#4f9a3e') + thin([(0, -48), (4, -62)], '#7a5230', 5)
    return g(b, x, y, s, rot)
def hand(x, y, s=1, rot=0, col='#e0b08a'):
    b = rect(-45, -35, 90, 80, col, 22)
    for i, fx in enumerate((-38, -14, 10, 34)): b += rect(fx - 9, -105 + (6 if i in (0, 3) else 0), 22, 80, col, 11)
    b += f'<path class="o" d="M-45,10 q-45,-30 -55,-65 q-2,-20 18,-18 q16,6 30,38 z" fill="{col}"/>'
    return g(b, x, y, s, rot)
def box(x, y, w, h, f='#c9a060'):
    return rect(x, y, w, h, f, 4) + thin([(x + w / 2, y), (x + w / 2, y + h)], '#8a6a30', 3) + rect(x + w / 2 - 14, y, 28, h * .25, '#e8d49a', 0, 'style="stroke-width:2"')
def qmark(x, y, s=80, col=INK): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:800 {s}px sans-serif;fill:{col}">?</text>'
def eye_s(x, y, s=1):
    b = el(0, 0, 60, 38, '#fffdf5') + circ(8, 0, 22, '#6a4a8a') + circ(8, 0, 10, INK) + dot(14, -6, 4, '#fff')
    return g(b, x, y, s)
def pulse(x, y, w=60, h=26): return thin([(x, y), (x + w * .3, y), (x + w * .4, y - h), (x + w * .5, y + h * .5), (x + w * .6, y), (x + w, y)], RED, 4)

# term.0 fingertip
b = f'<path class="o" d="M80,200 L520,200 Q700,200 700,330 Q700,460 520,460 L80,460 Z" fill="#f1c9a0"/>'
b += f'<path d="M540,215 Q680,225 680,330 Q680,435 540,445 L90,445 L90,215 Z" fill="#e8b48a" style="stroke:none"/>'
for i, (x, y) in enumerate(((600, 245), (640, 295), (645, 365), (600, 420), (470, 232), (470, 428))):
    b += circ(x, y, 17, '#f6c744') + thin([(x, y + 17 if y < 330 else y - 17), (x - 40 if x > 500 else x, 330)], '#8a5a34', 3)
b += lab(300, 140, 'Fingertip: skin cut open', 't') + lab(320, 340, 'Sensor cells under the skin', 's') + lab(300, 540, 'Each one feels touch or pressure', 's')
put(P, 'term.0', b)

# term.1 nerve with pulses
b = thin([(40, 330), (760, 330)], '#e8c860', 28)
b = f'<polyline points="40,330 760,330" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><polyline points="40,330 760,330" fill="none" stroke="#f1d98a" stroke-width="24" stroke-linecap="round"/>'
for x in (110, 330, 550): b += pulse(x, 330, 100, 70)
for x in (60, 280, 500): b += circ(x, 330, 0, 'none') if False else ''
b += arrow(60, 450, 740, 450) + lab(400, 500, 'Small pulses of electricity run along a nerve', 's') + lab(400, 120, 'A nerve', 't')
put(P, 'term.1', b)

# term.2 eye -> brain
b = eye_s(130, 300, 1.6) + brain(660, 300, 1.15)
b += f'<polyline points="210,300 590,300" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><polyline points="210,300 590,300" fill="none" stroke="#f1d98a" stroke-width="14" stroke-linecap="round"/>'
for x in (250, 380, 470): b += pulse(x, 300, 60, 40)
b += lab(130, 400, 'Eye', 't') + lab(660, 420, 'Brain', 't') + lab(400, 520, 'Pulses carry the signal', 's')
put(P, 'term.2', b)

# term.3 brain with nerves in/out
b = brain(400, 280, 1.8)
for k, (x, y) in enumerate(((100, 140), (100, 280), (100, 420))):
    b += thin([(x + 20, y), (280, 280)], '#8a5a34', 6) if False else arrow(x + 20, y, 290, 280 + (y - 280) * .25)
for k, (x, y) in enumerate(((700, 160), (700, 400))):
    b += arrow(510, 280 + (y - 280) * .25, x - 20, y)
b += lab(100, 110, 'In: from', 's') + lab(100, 135, 'senses', 's').replace('y="135"', 'y="132"') if False else ''
b += lab(110, 90, 'Signals in', 't') + lab(690, 90, 'Signals out', 't') + lab(400, 560, 'The brain', 't')
put(P, 'term.3', b)

# term.4 sensor cell
b = el(300, 300, 130, 95, '#f1d98a') + circ(260, 300, 44, '#c98a30') + path('M430,300 Q520,300 560,300', 'none', 10, '#8a5a34') + arrow(590, 300, 730, 300)
b += lab(300, 450, 'Sensor cell', 't') + lab(660, 250, 'signal', 't') + lab(300, 140, 'It turns touch, light or sound', 's') + lab(300, 170, 'into a signal', 's')
put(P, 'term.4', b)

# term.6 eye with light on retina
b = eye_base(470, 300, 200)
for dy in (-60, 0, 60):
    b += ray([(70, 300 + dy), (310, 300 + dy), (620, 300)], RAY, 4, True)
b += lab(130, 200, 'Light', 't') + lab(600, 130, 'Retina', 't') + lab(470, 560, 'Light lands on the retina', 's')
put(P, 'term.6', b)

# term.7 hand reaching for box with 'heavy' bubble
b = box(470, 330, 180, 130) + hand(280, 350, 1.2, 90)
b += tail_bub(250, 130, 250, 120, 80, 80) + lab(250, 140, 'heavy', 't')
b += lab(560, 520, 'A box', 's')
put(P, 'term.7', b)

# term.8 guess vs reality
b = box(500, 330, 160, 130) + hand(220, 400, 1.1, 90)
b += arrow(310, 330, 480, 330).replace('<line class="o"', '<line class="o" style="stroke-dasharray:10 8"') + lab(400, 300, 'guess', 't')
b += arrow(310, 480, 480, 480) + lab(400, 525, 'reality', 't')
put(P, 'term.8', b)

# term.9 brain sends guess to eye
b = brain(400, 150, 1.3) + eye_s(400, 450, 1.8) + arrow(400, 250, 400, 370).replace('<line class="o"', '<line class="o" style="stroke-width:7"') + lab(500, 320, 'guess', 't', 'start') + lab(400, 560, 'The brain sends a guess down to the eye', 's')
put(P, 'term.9', b)

# term.10 question mark over two boxes
b = qmark(400, 240, 180) + box(180, 360, 190, 140) + box(430, 360, 190, 140, '#d9b878')
put(P, 'term.10', b)

# term.11 muller-lyer
def ml(y, inward):
    b = thin([(200, y), (600, y)], INK, 7)
    for x, sg in ((200, 1), (600, -1)):
        d = sg * (1 if inward else -1)
        b += thin([(x, y), (x + d * 50, y - 50)], INK, 7) + thin([(x, y), (x + d * 50, y + 50)], INK, 7)
    return b
b = ml(200, True) + ml(400, False) + dash([(200, 120), (200, 480)], RED, 3) + dash([(600, 120), (600, 480)], RED, 3)
b += lab(400, 80, 'Which line is longer?', 't') + lab(400, 560, 'Both lines are exactly equal', 's')
put(P, 'term.11', b)

# term.12 small box and large box on a balance
b = balance_base() + thin([(200, 220), (600, 220)], INK, 8) + circ(400, 220, 14, YEL)
b += thin([(200, 220), (150, 330)], INK, 3) + thin([(200, 220), (250, 330)], INK, 3) + thin([(600, 220), (550, 330)], INK, 3) + thin([(600, 220), (650, 330)], INK, 3)
b += f'<path class="o" d="M140,330 h120 q-10,24 -60,24 q-50,0 -60,-24z" fill="#c9b17a"/><path class="o" d="M540,330 h120 q-10,24 -60,24 q-50,0 -60,-24z" fill="#c9b17a"/>'
b += box(170, 290, 60, 40) + box(535, 215, 130, 115, '#d9b878')
b += lab(200, 400, 'small box', 's') + lab(600, 400, 'large box', 's') + lab(400, 520, 'The pans sit level: same weight', 't')
put(P, 'term.12', b)

# term.14 tablet and smile
b = circ(220, 300, 90, '#fffdf5') + thin([(170, 300), (270, 300)], '#c9ccd4', 4) + lab(220, 450, 'Plain tablet', 't')
b += arrow(340, 300, 470, 300)
b += circ(600, 300, 100, '#f6c744') + circ(565, 270, 10, INK) + circ(635, 270, 10, INK) + path('M545,330 Q600,395 655,330', 'none', 7) + lab(600, 460, 'Feels better', 't')
put(P, 'term.14', b)

# term.15 phantom limb
b = f'<path class="o" d="M40,250 L420,250 L420,370 L40,370 Z" fill="#e0b08a"/><line x1="420" y1="250" x2="420" y2="370" style="stroke:{INK};stroke-width:4"/>'
hd = '<g transform="translate(500 310)">' + f'<rect x="0" y="-60" width="110" height="120" rx="26" fill="none" style="stroke:{INK};stroke-width:4;stroke-dasharray:10 8"/>' + ''.join(f'<rect x="{110 + 0}" y="{-58 + i * 30}" width="62" height="24" rx="12" fill="none" style="stroke:{INK};stroke-width:4;stroke-dasharray:8 7"/>' for i in range(4)) + '</g>'
b += hd + lab(230, 440, 'Arm that remains', 's') + lab(560, 440, 'Hand that is felt', 's') + lab(400, 130, 'The brain still has a map of the hand', 't')
put(P, 'term.15', b)

# term.16 heart, stomach -> brain
heart = path('M0,30 C-70,-20 -50,-70 -10,-50 C0,-44 0,-40 0,-36 C0,-40 0,-44 10,-50 C50,-70 70,-20 0,30 Z', '#e8593b')
stomach = path('M-50,-30 Q10,-60 40,-20 Q70,40 10,50 Q-50,60 -40,0 Q-55,-10 -50,-30 Z', '#e8a07a')
b = brain(400, 180, 1.1) + g(heart, 200, 440, 1.8) + g(stomach, 600, 440, 1.7)
b += f'<path d="M230,390 C260,300 320,250 340,235" fill="none" style="stroke:{INK};stroke-width:5;stroke-dasharray:3 9;stroke-linecap:round"/><path d="M590,390 C560,300 480,250 460,235" fill="none" style="stroke:{INK};stroke-width:5;stroke-dasharray:3 9;stroke-linecap:round"/>'
b += lab(200, 565, 'Heart', 's') + lab(600, 565, 'Stomach', 's') + lab(400, 60, 'Signals from inside the body', 't')
put(P, 'term.16', b)

# term.17 three cones
b = rect(60, 170, 680, 300, '#fbe3d6', 8)
cols = ('#e8593b', '#4fae4a', '#4aa3df')
for i in range(9):
    c_ = cols[i % 3]; x = 110 + i * 70
    b += f'<path class="o" d="M{x - 24},{440} L{x - 8},{250} Q{x},{232} {x + 8},{250} L{x + 24},{440} Z" fill="{c_}"/>'
b += lab(400, 120, 'Cone cells in the retina', 't') + lab(400, 530, 'Three kinds: red, green and blue', 's') + lab(400, 560, 'respond best to different light', 's')
put(P, 'term.17', b)

# term.21 flower hidden pattern
def flower(x, y, s=1, uv=False):
    b = ''
    for k in range(6):
        a_ = k * 60
        b += el(0, -88, 40, 70, '#f6c744', a_) if False else f'<ellipse class="o" cx="0" cy="-88" rx="40" ry="70" fill="#f6c744" transform="rotate({a_})"/>'
    b += circ(0, 0, 36, '#8a5a34')
    if uv:
        for k in range(6):
            b += f'<ellipse cx="0" cy="-70" rx="16" ry="38" fill="none" style="stroke:{INK};stroke-width:4;stroke-dasharray:6 6" transform="rotate({k * 60})"/>'
        b += f'<circle r="62" fill="none" style="stroke:{INK};stroke-width:4;stroke-dasharray:6 6"/>'
    return g(b, x, y, s)
b = flower(400, 320, 1.2, True) + lab(400, 60, 'A flower with a hidden pattern', 't') + lab(400, 550, 'Dotted: a pattern bees see and we cannot', 's')
put(P, 'term.21', b)

# term.23 blind spot
b = eye_base(400, 300, 230)
b = el(400, 300, 230, 207, '#fffdf5') + el(215, 300, 22, 72, GLASS)
b += f'<path d="M565,118 A230,207 0 0 1 612,260" fill="none" style="stroke:{RED};stroke-width:13;stroke-linecap:round"/><path d="M612,340 A230,207 0 0 1 565,482" fill="none" style="stroke:{RED};stroke-width:13;stroke-linecap:round"/>'
b += thin([(630, 300), (730, 300)], '#e8c860', 30) + lab(700, 360, 'Nerve leaves', 's') + lab(700, 388, 'here', 's') + lab(560, 220, 'Gap', 't').replace('x="560"', 'x="580"') + lab(400, 560, 'No sensor cells at the gap: the blind spot', 's')
put(P, 'term.23', b)

# term.24 afterimage
b = rect(60, 220, 240, 240, '#f4a6b5') + arrow(330, 340, 410, 340) + rect(440, 200, 300, 280, '#ffffff') + rect(500, 250, 180, 180, '#cfeccc', 0, 'style="stroke:none"')
b += lab(180, 180, 'Stare at pink', 't') + lab(590, 160, 'Then look at a', 't') + lab(590, 188, 'white wall', 't') + lab(590, 540, 'A pale green ghost square', 's')
put(P, 'term.24', b)

# term.25 kitchen scale with two boxes -> both 1 kg
b = rect(150, 420, 500, 100, '#b8c4d6', 20) + rect(180, 395, 440, 26, '#8a8f9c', 6) + f'<circle class="o" cx="400" cy="470" r="34" fill="#fffdf5"/><text x="400" y="477" class="s" text-anchor="middle" style="font-size:20px">1 kg</text>'
b += box(220, 330, 80, 65) + box(420, 260, 150, 135, '#d9b878') + lab(400, 100, 'Two boxes, one scale', 't') + lab(260, 310, 'small', 's') + lab(495, 240, 'large', 's')
put(P, 'term.25', b)

# term.26 wet road, clouds -> thought
b = rect(0, 330, 800, 270, '#7a7f8c', 0, 'style="stroke:none"') + rect(0, 0, 800, 330, '#cfd8e2', 0, 'style="stroke:none"') + f'<line class="o" x1="0" y1="330" x2="800" y2="330"/>'
b += g(el(0, 0, 80, 34, '#9aa4b2') + circ(-34, -14, 34, '#9aa4b2') + circ(22, -26, 40, '#9aa4b2') + circ(58, -6, 30, '#9aa4b2'), 160, 120, 1.1) + g(el(0, 0, 80, 34, '#9aa4b2') + circ(-34, -14, 34, '#9aa4b2') + circ(22, -26, 40, '#9aa4b2'), 370, 80, .9)
b += el(260, 470, 150, 36, '#a9d0e8') + el(520, 520, 110, 26, '#a9d0e8')
b += arrow(410, 270, 500, 215) + tail_bub(620, 130, 240, 110, -90, 70) + lab(620, 140, 'It rained!', 't')
b += lab(260, 575, 'Wet road, grey clouds', 's')
put(P, 'term.26', b)

# term.28 palm leaf and notebook
b = ''
for i in range(3):
    b += f'<rect class="o" x="{60 + i * 30}" y="{140 + i * 40}" width="320" height="64" rx="10" fill="#d9c27a"/>'
    for k in range(7): b += thin([(90 + i * 30 + k * 38, 160 + i * 40), (110 + i * 30 + k * 38, 160 + i * 40)], '#8a6a30', 3) + thin([(95 + i * 30 + k * 38, 180 + i * 40), (115 + i * 30 + k * 38, 180 + i * 40)], '#8a6a30', 3)
    b += circ(90 + i * 30 + 14, 172 + i * 40, 7, CREAM) if False else ''
b += thin([(110, 120), (110, 330)], '#6b4a2b', 4) + circ(110, 172, 6, '#6b4a2b')
b += rect(470, 150, 230, 320, '#4a74c8', 10) + rect(490, 150, 210, 320, '#fffdf5', 6) + ''.join(thin([(510, 200 + k * 36), (680, 200 + k * 36)], '#b8c4d8', 3) for k in range(7))
b += lab(220, 400, 'Palm-leaf manuscript', 's') + lab(585, 520, 'Notebook', 's') + lab(400, 80, 'Old and new ways to keep writing', 't')
put(P, 'term.28', b)

# term.29 lamp and eyes
b = poly([(380, 160), (480, 160), (510, 250), (350, 250)], '#f6c744') + thin([(430, 250), (430, 400)], INK, 8) + rect(370, 400, 120, 20, '#8a8f9c', 8)
for k in range(5): b += thin([(430 + (k - 2) * 60, 270), (430 + (k - 2) * 90, 330)], '#f2c230', 5)
b += eye_s(130, 450, 1.1) + eye_s(250, 450, 1.1) + arrow(300, 440, 360, 360) + lab(190, 530, 'Two eyes', 's') + lab(430, 540, 'Lamp', 's')
put(P, 'term.29', b)

# term.30 mango with question bubble
b = mango(300, 400, 1.6) + tail_bub(520, 180, 240, 130, -110, 90) + qmark(520, 215, 90)
b += lab(300, 540, 'A mango', 't')
put(P, 'term.30', b)

# term.31 tea with glow
b = circ(400, 330, 200, '#fff0b0').replace('class="o"', 'style="stroke:none;fill-opacity:.55"') + circ(400, 330, 150, '#ffe680').replace('class="o"', 'style="stroke:none;fill-opacity:.5"')
b += f'<path class="o" d="M300,300 h200 v90 q0,70 -100,70 q-100,0 -100,-70z" fill="#fffdf5"/><path class="o n" d="M500,320 q60,0 60,40 q0,40 -60,40" style="stroke-width:10"/>' + el(400, 302, 100, 14, '#c9863a')
b += ''.join(f'<path d="M{x},270 q-20,-30 0,-55 q20,-25 0,-50" fill="none" style="stroke:{GREY};stroke-width:6;stroke-linecap:round"/>' for x in (360, 400, 440))
b += lab(400, 540, 'A cup of tea, and awareness of it', 't')
put(P, 'term.31', b)

# term.34 drop with molecules
b = f'<path class="o" d="M400,60 Q220,300 220,380 Q220,540 400,540 Q580,540 580,380 Q580,300 400,60 Z" fill="#bfe6f8"/>'
mpos = ((330, 400), (450, 360), (400, 470), (500, 460), (320, 320), (420, 250), (360, 500) )
for (x, y) in mpos[:6]:
    b += circ(x, y, 17, '#e8593b') + circ(x - 24, y + 14, 10, '#fffdf5') + circ(x + 24, y + 14, 10, '#fffdf5')
b += lab(660, 360, 'Each group is', 's', 'middle').replace('x="660"', 'x="680"') + lab(680, 390, 'one water', 's') + lab(680, 418, 'molecule', 's') + lab(120, 120, 'A drop, magnified', 's')
put(P, 'term.34', b)

# ---- perception: explain pictures ----
b = mango(110, 300, 1.2) + eye_s(300, 300, 1.2)
b += f'<polyline points="370,300 530,300" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><polyline points="370,300 530,300" fill="none" stroke="#f1d98a" stroke-width="14" stroke-linecap="round"/>'
for x in (390, 450): b += pulse(x, 300, 50, 36)
b += tail_bub(660, 270, 240, 190, -110, 100) + mango(660, 270, .8) + arrow(30, 480, 30, 480) if False else ''
b += tail_bub(660, 250, 240, 190, -110, 150) + mango(660, 250, .85)
b += lab(110, 420, 'Mango', 's') + lab(300, 400, 'Eye', 's') + lab(450, 440, 'Same small pulses', 's') + lab(660, 440, 'Best guess', 't') + lab(450, 530, 'The mango you see is made by the brain', 's')
put(P, 'expl.0', b)

b = brain(400, 160, 1.5) + eye_s(400, 500, 1.7)
b += thin([(330, 270), (330, 380)], INK, 16) + poly([(296, 380), (364, 380), (330, 430)], INK) + thin([(470, 420), (470, 290)], INK, 3) + poly([(458, 296), (482, 296), (470, 270)], INK)
b += lab(300, 335, 'prediction', 't', 'end') + lab(500, 360, 'surprise only', 's', 'start')
put(P, 'expl.3', b)

b = lab(400, 150, "Chai is India's favourite", 't') + f'<path class="o" d="M310,305 q-20,-30 20,-40 q30,-30 60,-10 q50,-20 70,20 q30,20 -10,50 q-10,30 -60,20 q-40,20 -70,-10 q-40,-10 -10,-30z" fill="{INK}"/>'
b += f'<text x="400" y="240" text-anchor="middle" style="font:700 34px sans-serif;fill:#8a90ac">drink</text>'
b += lab(400, 450, 'You fill the missing word in', 's') + lab(400, 485, 'before you even notice it is gone', 's')
put(P, 'expl.5', b)

def dress(x, y, c1, c2, s=1):
    b = poly([(-50, -120), (50, -120), (45, -40), (110, 130), (-110, 130), (-45, -40)], c1)
    for k in range(6): b += f'<polygon points="{-100 + k * 36},130 {-82 + k * 36},130 {-44 + (k * 36) * .4},-40 {-48 + (k * 36) * .4},-40" fill="{c2}" style="stroke:none;opacity:.0"/>'
    for k in range(5): b += f'<path d="M{-120 + k * 55},130 L{-40 + k * 20},-40" style="stroke:{c2};stroke-width:16" fill="none"/>' if False else ''
    for yy in (0, 40, 80, 120): b += f'<line x1="{-50 - yy * .45}" y1="{yy - 20}" x2="{50 + yy * .45}" y2="{yy - 20}" style="stroke:{c2};stroke-width:14"/>'
    b += poly([(-50, -120), (50, -120), (45, -40), (-45, -40)], c1)
    for yy in (-100, -70): b += f'<line x1="-48" y1="{yy}" x2="48" y2="{yy}" style="stroke:{c2};stroke-width:12"/>'
    b += f'<path d="M-50,-120 L50,-120 L45,-40 L110,130 L-110,130 L-45,-40 Z" fill="none" style="stroke:{INK};stroke-width:4;stroke-linejoin:round"/>'
    return g(b, x, y, s)
b = rect(30, 90, 340, 420, '#f6dc8a', 8) + rect(430, 90, 340, 420, '#9fc4ec', 8)
b += circ(120, 150, 28, '#fff3b0') + dress(200, 310, '#3a5aa8', '#2a2a35', 1.2) + dress(600, 310, '#fffdf5', '#d9a830', 1.2)
b += lab(200, 60, 'Yellow lamp?', 't') + lab(600, 60, 'Blue shadow?', 't') + lab(200, 550, 'Brain sees blue and black', 's') + lab(600, 550, 'Brain sees white and gold', 's')
put(P, 'expl.9', b)

b = ''
spec = ((2, ('#e8c860', '#c9b890'), 'Two kinds of cone'), (3, ('#e8593b', '#f4a6b5'), 'Three kinds'), (4, ('#e8593b', '#f4a6b5'), 'Four kinds'))
for i, (nc, (c1, c2), cap) in enumerate(spec):
    cx = 140 + i * 260
    b += circ(cx, 170, 80, '#fffdf5')
    cc = ('#e8593b', '#4fae4a', '#4aa3df', '#b07ad0')[:nc] if nc != 2 else ('#4fae4a', '#4aa3df')
    for k in range(8):
        a_ = k * .785; b += circ(round(cx + 48 * math.cos(a_)), round(170 + 48 * math.sin(a_)), 11, cc[k % nc])
    b += circ(cx, 170, 14, INK)
    for dx, col in ((-34, c1), (0, c2), (34, c1)):
        b += thin([(cx + dx, 440), (cx + dx, 380)], '#4f9a3e', 6) + circ(cx + dx, 365, 22, col)
    b += lab(cx, 290, cap, 's') + lab(cx, 500, ('dull yellows', 'bright reds', 'richest colours')[i], 's')
b += lab(400, 570, 'Same flowers, seen differently', 't')
put(P, 'expl.10', b)

b = rect(180, 130, 440, 260, '#2a2f45', 24, '') + rect(200, 150, 400, 220, '#fffdf5', 10)
b += lab(400, 110, 'Close up', 't') + circ(260, 220, 20, RED) + circ(310, 220, 20, '#4fae4a') + circ(360, 220, 20, '#4aa3df') if False else ''
b = circ(250, 290, 200, '#1d2236')
for r_ in range(5):
    for c_ in range(3):
        x, y = 150 + c_ * 100 + (0 if r_ % 2 == 0 else 0), 180 + r_ * 60
        for k, col in enumerate(('#e8593b', '#4fae4a', '#33406a')): b += circ(x + k * 30, y, 13, col)
b += lab(250, 540, 'Up close: red and green dots lit', 's') + arrow(470, 290, 540, 290)
b += rect(570, 200, 190, 190, '#f2d84a') + lab(665, 440, 'Far away: looks yellow', 's') + lab(665, 470, 'No yellow dot anywhere', 's') + lab(400, 60, 'A phone screen', 't')
put(P, 'expl.15', b)

# path at dusk with rope and ghost snake
b = rect(0, 0, 800, 330, '#6a5a9a', 0, 'style="stroke:none"') + rect(0, 150, 800, 180, '#e8a070', 0, 'style="stroke:none;opacity:.7"') + rect(0, 330, 800, 270, '#5a4a3a', 0, 'style="stroke:none"')
b += poly([(360, 330), (440, 330), (760, 600), (40, 600)], '#a89070') + f'<line class="o" x1="0" y1="330" x2="800" y2="330"/>' + circ(640, 120, 50, '#fff0b0')
rope = 'M250,470 q40,-60 100,-30 q70,30 130,-10 q50,-30 70,20 q-20,50 -90,40 q-80,10 -130,-10 q-70,-10 -80,-10 z'
b += f'<path d="M270,470 q80,-70 150,-20 q70,40 130,-10" fill="none" style="stroke:#c9a060;stroke-width:22;stroke-linecap:round"/><path d="M300,500 q80,-30 150,10" fill="none" style="stroke:#c9a060;stroke-width:22;stroke-linecap:round"/>'
b += f'<path d="M270,462 q80,-90 150,-30 q80,30 120,-20 q40,-30 60,-10" fill="none" style="stroke:{INK};stroke-width:5;stroke-dasharray:3 8;stroke-linecap:round"/><circle cx="600" cy="400" r="14" fill="none" style="stroke:{INK};stroke-width:5;stroke-dasharray:3 6"/>'
b += lab(400, 70, 'A path at dusk', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#3a2f55"') + lab(400, 565, 'A rope, or a snake the brain guessed?', 's')
put(P, 'expl.18', b)

b = brain(400, 280, 2.1)
random.seed(21)
nodes = [(400 + random.randint(-170, 170), 280 + random.randint(-110, 110)) for _ in range(18)]
for i in range(len(nodes)):
    for j in range(i + 1, len(nodes)):
        if math.hypot(nodes[i][0] - nodes[j][0], nodes[i][1] - nodes[j][1]) < 120: b += f'<line x1="{nodes[i][0]}" y1="{nodes[i][1]}" x2="{nodes[j][0]}" y2="{nodes[j][1]}" style="stroke:{INK};stroke-width:2.5;opacity:.7"/>'
for (x, y) in nodes: b += dot(x, y, 6)
b += circ(660, 430, 48, '#fff0b0').replace('class="o"', 'style="stroke:#f2c230;stroke-width:6;stroke-dasharray:3 8"') + qmark(660, 462, 80)
b += lab(660, 520, 'Where does', 's') + lab(660, 548, 'awareness fit?', 's') + lab(400, 60, 'A brain: a busy network', 't')
put(P, 'expl.20', b)

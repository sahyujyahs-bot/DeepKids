"""Code-drawn diagrams for Science units (Level 4): chemical reactions, fire, reversible and irreversible
changes, acids and bases, carbon chemistry, polymers.
python3 app/build/drawings_py/l45_h42.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, SKY = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5'
BONE, WHITE, BLACK = '#f1e6c8', '#ffffff', '#3a3a45'
REA, FIR, REV, ACI, CAR, POL = ('sci.changes.chemical-reactions.L4', 'sci.changes.fire.L4',
    'sci.changes.reversible-and-irreversible.L4', 'sci.chemistry.acids-and-bases.L4', 'sci.chemistry.carbon-chemistry.L4', 'sci.chemistry.polymers.L4')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none'): return f'<path class="o" d="{d}" fill="{f}"/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ring(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{ORG}" stroke-width="5"/>'
def bond(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 8)
def molecule(parts, bonds):
    return ''.join(bond(*parts[a][:2], *parts[b][:2]) for a, b in bonds) + ''.join(circ(*p) for p in parts)
def h2(x, y): return molecule([(x - 18, y, 14, WHITE), (x + 18, y, 14, WHITE)], [(0, 1)])
def o2(x, y): return molecule([(x - 26, y, 24, RED), (x + 26, y, 24, RED)], [(0, 1)])
def h2o(x, y): return molecule([(x, y, 26, RED), (x - 36, y + 30, 14, WHITE), (x + 36, y + 30, 14, WHITE)], [(0, 1), (0, 2)])
def tumbler(x, y, w, h, fill, level=.7):
    top = y + h * (1 - level)
    return (f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-18},{y+h} L{x+18},{y+h}Z" fill="#eef7fb"/>'
            f'<path class="o" d="M{x+(1-level)*h*.1:.0f},{top:.0f} L{x+w-(1-level)*h*.1:.0f},{top:.0f} L{x+w-18},{y+h} L{x+18},{y+h}Z" fill="{fill}"/>')
def bubbles(pts): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="3"/>' for x, y, r in pts)
def nail(x, y, body, head):
    return g(rect(-60, -8, 120, 16, body, 6) + f'<polygon class="o" points="60,-8 92,0 60,8" fill="{body}"/>' + rect(-72, -16, 16, 32, head, 6), x, y, 1, -20)
def rusty_nail(x, y): return nail(x, y, '#b5532a', '#8a3d1c') + ''.join(dot(x + dx, y + dy, 6, '#d9772b') for dx, dy in ((-30, 6), (10, -14), (40, 14), (-5, 20)))
def shiny_nail(x, y): return nail(x, y, '#b9bcc6', '#8d909c')
def flame(x, y, s=1, f=YEL, inner=ORG):
    return g(path('M0,-70 C28,-35 30,-10 22,12 C14,30 -14,30 -22,12 C-30,-10 -28,-35 0,-70Z', f) + path('M0,-28 C12,-10 12,4 8,14 C4,22 -4,22 -8,14 C-12,4 -12,-10 0,-28Z', inner), x, y, s)
def candle(x, y, h=130): return rect(x - 18, y, 36, h, '#fff1c9', 4) + thin(x, y, x, y - 12, INK, 4)
def heap(x, y, w, f): return path(f'M{x-w},{y} Q{x-w*.5},{y-w*.9} {x},{y-w*.9} Q{x+w*.5},{y-w*.9} {x+w},{y} Z', f)
def jar(x, y, w, h, fill=None):
    b = f'<path class="o" d="M{x-w/2},{y} L{x+w/2},{y} L{x+w/2},{y+h} Q{x},{y+h+12} {x-w/2},{y+h}Z" fill="#eef7fb"/>'
    return b + (f'<path d="M{x-w/2+4},{y+h*.35} L{x+w/2-4},{y+h*.35} L{x+w/2-4},{y+h-3} Q{x},{y+h+8} {x-w/2+4},{y+h-3}Z" fill="{fill}"/>' if fill else '')
def drop(x, y, f=BLUE): return path(f'M{x},{y-26} C{x+22},{y} {x+22},{y+8} {x},{y+8} C{x-22},{y+8} {x-22},{y} {x},{y-26}Z', f)

# ---------- Chemical reactions ----------
put(REA, 'term.0', title('Things on their own') + heap(80, 330, 55, WHITE) + T(80, 400, 'salt') + heap(240, 330, 55, '#fbe9b0') + T(240, 400, 'sugar') + jar(400, 250, 80, 110, SKY) + T(400, 400, 'water')
    + g(rect(-60, -8, 120, 16, '#b9bcc6', 6) + rect(-72, -16, 16, 32, '#8d909c', 6), 560, 320, 1, -25) + T(560, 400, 'iron nail') + jar(720, 250, 80, 110) + T(720, 400, 'oxygen') + T(720, 430, 'in the air', 's'))
put(REA, 'term.2', title('Iron turns into something new') + shiny_nail(190, 300) + arrow(290, 300, 500, 300) + rusty_nail(610, 300) + T(190, 400, 'shiny') + T(610, 400, 'rusty'))
def bottle(x, y): return rect(x - 30, y + 40, 60, 110, '#e9d9a6', 10) + rect(x - 12, y, 24, 46, '#e9d9a6', 4) + rect(x - 40, y + 70, 80, 40, WHITE, 3)
put(REA, 'term.4', title('Two things go in') + bottle(130, 110) + T(130, 300, 'vinegar') + path('M590,160 Q630,215 700,175 Q650,145 590,160Z', '#cfcfd6') + heap(645, 170, 30, WHITE) + T(650, 260, 'baking soda') + tumbler(320, 330, 160, 190, '#f5f1e0', .3) + arrow(180, 250, 330, 340) + arrow(620, 220, 470, 330))
def fizz(): return tumbler(250, 250, 300, 260, '#e9f4d0', .8) + bubbles([(310, 300, 14), (380, 330, 10), (440, 290, 16), (500, 340, 9), (350, 400, 12), (470, 420, 11), (400, 260, 8)])
put(REA, 'term.5', title('A new gas comes out') + fizz() + arrow(420, 240, 560, 150) + circ(640, 120, 82, '#e7edf4') + T(640, 115, 'carbon') + T(640, 142, 'dioxide'))
put(REA, 'term.6', title('Bubbles of gas rise') + tumbler(260, 130, 280, 380, '#d5ecf6', .85) + bubbles([(330, 460, 12), (360, 380, 16), (420, 320, 12), (460, 250, 18), (380, 220, 10), (500, 400, 14), (330, 290, 9), (480, 180, 12), (420, 440, 9)]))
put(REA, 'term.9', title('About 1 part in 5 is oxygen') + jar(400, 130, 200, 380) + ''.join(f'<rect x="304" y="{140+i*70}" width="192" height="68" fill="{c}" stroke="{INK}" stroke-width="3"/>' for i, c in enumerate(['#d7e4ee'] * 4 + [YEL])) + T(520, 180, 'other gases', 's', 'start') + T(520, 450, 'oxygen', 's', 'start'))
put(REA, 'term.11', title('One water molecule') + molecule([(400, 270, 80, RED), (270, 380, 40, WHITE), (530, 380, 40, WHITE)], [(0, 1), (0, 2)]) + T(400, 280, 'oxygen') + T(180, 470, 'hydrogen', 's', 'start') + T(620, 470, 'hydrogen', 's', 'end') + T(400, 560, 'two hydrogens and one oxygen', 's'))
put(REA, 'term.3', title('Ice melts: still water') + rect(120, 380, 560, 30, '#c9ccd6', 8) + el(470, 372, 140, 22, SKY) + path('M200,350 L270,290 L360,290 L360,370 L200,370Z', '#dff2fb') + T(280, 470, 'ice') + T(470, 470, 'water'))
put(REA, 'expl.1', title('Ice, water, steam: all water') + path('M90,330 L150,280 L250,280 L250,370 L90,370Z', '#dff2fb') + T(170, 440, 'ice') + el(400, 360, 90, 24, SKY) + T(400, 440, 'water')
    + ''.join(f'<path d="M{600+dx},360 C{578+dx},330 {622+dx},310 {600+dx},280" fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>' for dx in (-25, 0, 25)) + T(600, 440, 'steam'))
put(REA, 'expl.5', title('Atoms regroup, none are lost') + h2(80, 250) + h2(80, 350) + o2(190, 300) + T(150, 420, 'hydrogen + oxygen', 's') + arrow(270, 300, 400, 300) + h2o(520, 270) + h2o(680, 270) + T(600, 420, 'two water molecules', 's'))
put(REA, 'expl.0', title('Iron + oxygen + water make rust') + shiny_nail(110, 290) + T(110, 380, 'iron') + path('M240,300 C210,300 205,260 235,255 C240,225 290,225 300,255 C335,250 345,300 310,300Z', '#e1ebf3') + T(272, 340, 'oxygen') + drop(420, 280) + T(420, 340, 'water') + arrow(490, 280, 570, 280) + heap(670, 330, 90, '#b5532a') + T(670, 380, 'rust'))
put(REA, 'expl.2', title('Three new things appear') + fizz() + arrow(560, 330, 650, 210) + arrow(560, 400, 650, 400) + arrow(560, 450, 650, 520) + circ(710, 150, 64, '#e7edf4') + T(710, 145, 'carbon') + T(710, 170, 'dioxide') + drop(715, 395) + T(715, 445, 'water')
    + ''.join(poly([(x, 515), (x + 14, 505), (x + 24, 519), (x + 12, 533)], WHITE) for x in (680, 710, 740)) + T(715, 570, 'sodium acetate'))
put(REA, 'expl.6', title('Sodium + chlorine make salt') + path('M80,330 L140,290 L210,300 L230,350 L170,380 L100,370Z', '#d5d9e2') + T(150, 440, 'sodium') + T(150, 470, 'a metal', 's') + jar(340, 270, 90, 140, '#cfe8a8') + T(340, 460, 'chlorine') + T(340, 490, 'a gas', 's') + arrow(450, 340, 540, 340) + rect(570, 330, 170, 60, '#7d8aa0', 14) + heap(655, 335, 60, WHITE) + T(655, 440, 'table salt'))

# ---------- Fire ----------
put(FIR, 'term.1', title('Atoms swap partners') + molecule([(110, 300, 36, RED), (180, 300, 26, BLUE)], [(0, 1)]) + molecule([(110, 400, 36, YEL), (180, 400, 26, GREEN)], [(0, 1)]) + arrow(270, 350, 400, 350)
    + molecule([(520, 300, 36, RED), (590, 300, 36, YEL)], [(0, 1)]) + molecule([(520, 400, 26, BLUE), (590, 400, 26, GREEN)], [(0, 1)]))
put(FIR, 'term.2', title('What a burning candle makes') + candle(260, 330) + flame(260, 330, 1.2) + arrow(300, 260, 470, 150) + T(490, 150, 'carbon dioxide', 's', 'start') + arrow(300, 290, 470, 260) + T(490, 265, 'water vapour', 's', 'start') + arrow(300, 320, 470, 380) + T(490, 390, 'soot', 's', 'start'))
put(FIR, 'term.4', title('Drops of water on the cold steel') + tumbler(260, 180, 280, 320, '#d9dce6', .7) + ''.join(drop(x, y + 20) for x, y in ((300, 260), (360, 320), (420, 270), (480, 340), (330, 410), (450, 430), (390, 220), (500, 250))) + T(400, 560, 'water from the air', 's'))
put(FIR, 'term.11', title('Same iron, two states') + shiny_nail(200, 300) + T(200, 380, 'shiny') + rusty_nail(600, 300) + T(600, 380, 'rusty'))
def log(x, y, s=1): return g(rect(-90, -26, 180, 52, '#8a5a35', 22) + circ(90, 0, 26, '#c99263') + circ(90, 0, 12, '#8a5a35'), x, y, s)
put(FIR, 'expl.3', title('More surface, more air, faster burning') + log(200, 430, 1.1) + flame(180, 380, 1.1) + flame(240, 390, .9) + ''.join(arrow(x, 540, x, 480) for x in (150, 250)) + T(200, 580, 'log: air reaches little', 's')
    + ''.join(g(rect(-70, -5, 140, 10, '#8a5a35', 5), 600, 460 + k * 12, 1, -40 + k * 28) for k in range(4)) + flame(600, 420, 1.1) + flame(540, 430, .8) + flame(660, 430, .8) + ''.join(arrow(x, 540, x, 490) for x in (500, 550, 600, 650, 700)) + T(600, 580, 'twigs: air reaches many places', 's'))
put(FIR, 'expl.4', title('Two flames, two colours') + rect(140, 420, 120, 40, GREY, 8) + rect(170, 396, 60, 26, '#6d6d76', 4) + flame(200, 400, 1.3, '#7ec3e8', '#3a7fd0') + arrow(80, 500, 140, 450) + arrow(320, 500, 260, 450) + T(200, 550, 'gas stove: plenty of air', 's')
    + candle(600, 420, 110) + flame(600, 410, 1.5) + ''.join(dot(600 + dx, 370 + dy, 5, BLACK) for dx, dy in ((-8, 10), (6, -4), (0, 22), (-3, -20))) + T(600, 570, 'candle: soot glows yellow', 's'))
def balance(left, right):
    pan = lambda x, items: rect(x - 100, 360, 200, 12, '#d9a35b', 4) + items + thin(x - 100, 360, x, 215, INK, 3) + thin(x + 100, 360, x, 215, INK, 3)
    return poly([(400, 250), (350, 500), (450, 500)], '#b4a37a') + rect(250, 500, 300, 20, '#8a6a45', 6) + rect(150, 205, 500, 16, '#d9a35b', 6) + pan(150, left) + pan(650, right)
put(FIR, 'expl.2', title('Nothing is lost: both pans level') + balance(log(110, 335, .55) + jar(200, 270, 70, 90, '#e7edf4') + T(110, 405, 'log', 's') + T(200, 405, 'air', 's'),
    jar(580, 270, 56, 90, '#9a9a9a') + T(580, 405, 'ash', 's') + jar(650, 270, 56, 90, SKY) + T(650, 405, 'water', 's') + jar(720, 270, 56, 90, '#e7edf4') + T(720, 430, 'carbon', 's') + T(720, 455, 'dioxide', 's')))
put(FIR, 'term.12', title('Candle and air weigh the same after') + balance(candle(110, 340, 70) + flame(110, 330, .5) + jar(200, 270, 70, 90, '#e7edf4') + T(110, 405, 'candle', 's') + T(200, 405, 'air', 's'),
    jar(620, 270, 60, 90, '#e7edf4') + T(620, 405, 'gases', 's') + jar(710, 270, 60, 90, '#e7edf4') + T(710, 405, 'gases', 's')))

# ---------- Reversible and irreversible ----------
def cubes(cx, cy, s):
    b = ''
    for dx, dy in ((-70, -30), (10, -40), (-40, 40), (40, 30)):
        x, y = cx + dx, cy + dy
        b += (poly([(x, y), (x + s, y - s * .4), (x + s * 2, y), (x + s, y + s * .4)], WHITE) + poly([(x, y), (x + s, y + s * .4), (x + s, y + s * 1.4), (x, y + s)], '#dfe5ee')
              + poly([(x + s * 2, y), (x + s, y + s * .4), (x + s, y + s * 1.4), (x + s * 2, y + s)], '#c3ccd9'))
    return b
put(REV, 'term.3', title('Salt up close: tiny cubes') + circ(400, 300, 160, '#f0f7fb') + cubes(400, 300, 55) + thin(515, 415, 620, 520, INK, 24) + heap(150, 520, 40, WHITE) + T(150, 565, 'a pinch', 's'))
put(REV, 'term.8', title('Paper torn into pieces') + poly([(180, 220), (310, 190), (330, 280), (200, 310)], WHITE) + poly([(350, 200), (470, 220), (450, 300), (340, 290)], WHITE) + poly([(490, 230), (610, 210), (620, 320), (500, 300)], WHITE) + poly([(260, 340), (400, 330), (420, 440), (290, 450)], WHITE))
BR = [('#f6e8c0', 'white'), ('#efd49a', 'cream'), ('#dca64f', 'golden'), ('#a2642a', 'brown'), ('#2e1c10', 'burnt')]
put(REV, 'expl.6', title('Toasting changes bread for good') + ''.join(path(f'M{50+i*145},350 L{50+i*145},250 Q{40+i*145},200 {70+i*145},195 Q{95+i*145},170 {120+i*145},195 Q{150+i*145},200 {140+i*145},250 L{140+i*145},350Z', c) + T(95 + i * 145, 400, n, 's') for i, (c, n) in enumerate(BR)) + arrow(80, 480, 720, 480) + T(400, 530, 'more heat, more change', 's'))
def cycle():
    b = '<circle cx="250" cy="260" r="115" fill="#fff6e0" stroke="#1f2440" stroke-width="4" stroke-dasharray="14 10"/>'
    for x, y, lab, c in ((250, 150, 'cloud', '#e7edf4'), (360, 260, 'rain', SKY), (250, 370, 'river', SKY), (140, 260, 'sea', SKY)): b += circ(x, y, 42, c) + T(x, y + 7, lab, 's')
    return b + arrow(285, 175, 335, 220) + arrow(335, 305, 285, 345) + arrow(215, 345, 165, 300) + arrow(165, 215, 215, 175)
put(REV, 'expl.9', title('Round and round, or one way only') + cycle() + T(250, 470, 'can go round again', 's') + circ(540, 280, 38, '#c4975a') + T(540, 287, 'seed', 's') + arrow(585, 280, 650, 280) + f'<path d="M710,330 Q705,290 710,250 M710,290 Q685,275 680,260 M710,285 Q735,270 740,255" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linecap="round"/>' + T(630, 470, 'one way only', 's'))

# ---------- Acids and bases ----------
def zoom_glass(x, y, red, blue):
    b = tumbler(x - 100, y, 200, 240, '#fff1c9', .8)
    for k, (n, f) in enumerate(((red, RED), (blue, BLUE))): b += ''.join(dot(x - 70 + (i * 37 + k * 17) % 130, y + 90 + (i * 53 + k * 29) % 130, 8, f) for i in range(n))
    return b
put(ACI, 'expl.0', title('Red dots: H+   Blue dots: OH-') + zoom_glass(150, 150, 12, 1) + T(150, 440, 'lemon juice') + T(150, 475, 'many H+', 's') + zoom_glass(400, 150, 3, 3) + T(400, 440, 'water') + T(400, 475, 'equal', 's') + zoom_glass(650, 150, 1, 12) + T(650, 440, 'soapy water') + T(650, 475, 'many OH-', 's'))
put(ACI, 'term.1', title('Red dots are H+') + zoom_glass(240, 150, 14, 0) + T(240, 440, 'lemon juice') + T(240, 475, 'many H+', 's') + zoom_glass(560, 150, 2, 0) + T(560, 440, 'water') + T(560, 475, 'very few H+', 's'))
put(ACI, 'term.2', title('Ten times paler each time') + tumbler(100, 160, 160, 240, '#e9467a') + T(180, 440, 'strong') + tumbler(320, 160, 160, 240, '#f5b2c8') + T(400, 440, '10 times paler') + tumbler(540, 160, 160, 240, '#fde8ef') + T(620, 440, '100 times paler'))
PH = ['#d7263d', '#e8453c', '#f06a2d', '#f59a23', '#f7c52d', '#d6df3a', '#8fcf4a', '#4fb86a', '#3aa9a0', '#3a8fc9', '#3a6fc9', '#4a56b8', '#5b44a8', '#6e3aa0', '#7f2f96']
put(ACI, 'term.4', title('pH paper: colour tells the number') + ''.join(rect(50 + i * 47, 250, 47, 90, c, 2) + T(73 + i * 47, 380, str(i), 's') for i, c in enumerate(PH)) + T(100, 225, 'acid', 's') + T(700, 225, 'base', 's') + T(400, 470, 'the strip is held next to the chart', 's'))
put(ACI, 'expl.1', title('Each step down: 10 times more H+') + thin(250, 120, 250, 540, INK, 6) + thin(480, 120, 480, 540, INK, 6)
    + ''.join(thin(250, 150 + i * 72, 480, 150 + i * 72, INK, 6) + T(190, 160 + i * 72, str(7 - i), 't') + circ(560, 150 + i * 72, 8 + i * 5, RED) + T(640, 158 + i * 72, ['1', '10', '100', '1,000', '10,000', '100,000'][i], 's', 'start') for i in range(6)) + T(600, 110, 'H+ (relative)', 's'))
put(ACI, 'term.5', title('In balance: acid equals base') + balance(''.join(dot(90 + (i % 5) * 28, 350 - (i // 5) * 24, 10, RED) for i in range(10)) + T(150, 410, 'acid', 's'), ''.join(dot(590 + (i % 5) * 28, 350 - (i // 5) * 24, 10, BLUE) for i in range(10)) + T(650, 410, 'base', 's')))

# ---------- Carbon ----------
put(CAR, 'expl.1', title('Atoms have a number of sticks') + bond(150, 300, 215, 300) + circ(150, 300, 36, WHITE) + T(150, 390, 'hydrogen: 1')
    + bond(400, 300, 350, 255) + bond(400, 300, 450, 255) + circ(400, 300, 42, RED) + T(400, 390, 'oxygen: 2')
    + ''.join(bond(650, 300, 650 + dx, 300 + dy) for dx, dy in ((0, -75), (0, 75), (-75, 0), (75, 0))) + circ(650, 300, 46, BLACK) + T(650, 410, 'carbon: 4'))
HEX = [(math.cos(math.radians(60 * k)) * 65, math.sin(math.radians(60 * k)) * 65) for k in range(6)]
put(CAR, 'expl.2', title('Carbon builds chains, branches, rings') + molecule([(x, y, 24, BLACK) for x, y in ((70, 330), (130, 280), (190, 330), (250, 280))], [(0, 1), (1, 2), (2, 3)]) + T(160, 420, 'chain')
    + molecule([(x, y, 24, BLACK) for x, y in ((330, 330), (390, 280), (450, 330), (510, 280), (390, 200))], [(0, 1), (1, 2), (2, 3), (1, 4)]) + T(420, 420, 'branch')
    + molecule([(660 + x, 300 + y, 24, BLACK) for x, y in HEX], [(i, (i + 1) % 6) for i in range(6)]) + T(660, 420, 'ring'))

# ---------- Polymers ----------
put(POL, 'term.0', title('One bead') + circ(400, 280, 55, BLUE) + T(400, 410, 'one monomer', 't'))
put(POL, 'term.1', title('A necklace of identical beads') + thin(60, 300, 740, 300, INK, 5) + ''.join(circ(100 + i * 40, 300, 18, BLUE) for i in range(17)) + ring(420, 300, 27) + thin(420, 335, 420, 365, INK, 2) + T(420, 395, 'one monomer', 's') + T(400, 480, 'many monomers make a polymer', 't'))
put(POL, 'term.2', title('Beads join on, one at a time') + thin(80, 330, 640, 330, INK, 5) + ''.join(circ(100 + i * 40, 330, 18, BLUE) for i in range(11)) + circ(620, 220, 18, BLUE) + arrow(620, 245, 570, 315) + T(400, 460, 'the chain grows', 's'))
put(POL, 'expl.0', title('A chain of paper clips') + ''.join(f'<ellipse cx="{110+i*80}" cy="300" rx="62" ry="28" fill="none" stroke="{INK}" stroke-width="14"/><ellipse cx="{110+i*80}" cy="300" rx="62" ry="28" fill="none" stroke="{["#b9bcc6", "#d5d9e2"][i % 2]}" stroke-width="7"/>' for i in range(8)) + ring(350, 300, 68) + thin(350, 370, 350, 400, INK, 2) + T(350, 430, 'one clip: monomer', 's') + T(400, 520, 'the whole chain: polymer', 's'))
def chains_rows(x0, gap, dots_between):
    b = ''.join(thin(x0, 220 + k * gap, x0 + 280, 220 + k * gap, BLUE, 10) for k in range(3))
    return b + (''.join(circ(x0 + 30 + i * 55, 220 + gap // 2 + k * gap, 9, YEL) for k in range(2) for i in range(5)) if dots_between else '')
put(POL, 'term.9', title('Chains pressed close, or held apart') + chains_rows(60, 36, False) + T(200, 400, 'tight together', 's') + chains_rows(460, 70, True) + T(600, 440, 'small dots between', 's'))
put(POL, 'expl.4', title('Tight: stiff. Dots between: bendy.') + chains_rows(60, 36, False) + T(200, 400, 'stiff', 't') + chains_rows(460, 70, True) + T(600, 440, 'bendy', 't'))
put(POL, 'term.12', title('Chains tied by short rungs') + ''.join(thin(150, 240 + k * 120, 650, 240 + k * 120, BLUE, 10) for k in range(2)) + ''.join(thin(190 + i * 60, 240, 190 + i * 60, 360, INK, 5) for i in range(8)) + T(400, 440, 'rungs hold the chains', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

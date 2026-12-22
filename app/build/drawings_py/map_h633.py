"""Code-drawn spot-it and set-up pictures (batch h633) for Science units: flat diagrams of everyday things.
python3 app/build/drawings_py/map_h633.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from map_h480 import poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, pencil, notebook, sun, INK, W, WATER, GREY, LGREY, PAPER, SKIN, TICK, CROSS, WARN
from l45_h320 import arrowl, RED, ORG, YEL, BLUE, NIGHT
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
STEEL, DSTEEL, BROWN, GREEN, SKYB = '#c9ced9', '#9aa0b4', '#a0693a', '#5fae4a', '#bfe3f5'
def lab(x, y, s, a='middle', size=21): return txt(x, y, s, size, a=a)
def lead(x1, y1, x2, y2): return ln(x1, y1, x2, y2, INK, 2.5)

# ---- 1 tyre with rainwater and larvae
U = 'sci.ecology.populations.L5'
b = rect(0, 400, 800, 200, '#d8c9a3', 0) + '<g transform="translate(-90 70)">'
b += elp(400, 330, 270, 110, '#2f323d', 5) + elp(400, 322, 190, 70, '#454957', 4) + elp(400, 322, 165, 58, '#7fb7e6', 4)
b += elp(330, 305, 70, 10, '#ffffff', 0, -6).replace('<ellipse', '<ellipse fill-opacity=".45"')
# a few larvae seen from above as short comma shapes
for x, y, r in ((380, 330, 15), (440, 312, -25), (470, 340, 40), (350, 316, -50)):
    b += f'<g transform="translate({x} {y}) rotate({r})">' + pth('M0,0 q10,-5 18,2 q6,4 12,0', 'none', 4, 'style="stroke:#3b2f2f"') + circ(0, 0, 4.5, '#3b2f2f', 1.5) + '</g>'
b += '</g>' + lab(230, 250, 'old tyre holding rainwater') + lead(230, 258, 250, 330)
# close-up circle
cx, cy = 600, 160
b += circ(cx, cy, 100, '#dff1fb', 4) + f'<clipPath id="cl"><circle cx="{cx}" cy="{cy}" r="97"/></clipPath><g clip-path="url(#cl)">' + rect(cx - 100, cy - 60, 200, 200, '#7fb7e6', 0) + ln(cx - 100, cy - 60, cx + 100, cy - 60, '#2a6eaf', 4)
b += ln(cx - 8, cy - 60, cx - 8, cy - 40, '#3b2f2f', 4) + pth(f'M{cx-8},{cy-40} q10,25 -4,45 q-14,18 -34,20', 'none', 9, 'style="stroke:#3b2f2f"') + circ(cx - 44, cy + 28, 12, '#3b2f2f', 2) + '</g>'
b += circ(cx, cy, 100, 'none', 4) + lab(cx, cy + 128, 'one larva, close up') + lab(cx, cy - 68, 'water surface', size=15)
b += lab(400, 570, 'tiny wriggling larvae near the top of the water')
put(U, 'spot.1', b + title('A tyre that holds water'))

# ---- 2 steam iron with cut-away
U = 'sci.electricity.switches.L4'
b = poly([(60, 380), (430, 380), (430, 360), (360, 300), (60, 300)], DSTEEL, 4)
b += pth('M60,300 Q60,230 200,215 L330,215 Q380,215 392,260 L430,360', '#c9ced9', 4) + rect(60, 372, 370, 14, '#e9eaf2', 4, 4)
b += pth('M120,215 Q200,120 330,150 Q380,165 372,215', '#e8593b', 4)  # handle
b += pth('M150,215 Q205,160 320,175', 'none', 3, 'style="stroke:#fff6e0"')
b += circ(150, 268, 24, W, 4) + ln(150, 268, 162, 254, INK, 4) + circ(150, 268, 3, INK, 1) + lab(150, 322, 'dial', size=19)
b += circ(250, 255, 11, '#ffd84a', 3) + ln(250, 230, 250, 205, '#f2a516', 4) + ln(231, 238, 218, 226, '#f2a516', 4) + ln(269, 238, 282, 226, '#f2a516', 4)
b += lab(250, 290, 'light', size=19)
b += circ(330, 300, 26, 'none', 3, 'stroke-dasharray="6 5"') + ln(350, 285, 495, 215, INK, 2)
# cut-away magnifier
cx, cy = 600, 235
b += circ(cx, cy, 130, W, 4)
b += rect(cx - 100, cy + 60, 200, 14, '#b9bfce', 3) + rect(cx - 70, cy + 74, 140, 8, '#b9bfce', 0)
# bent strip: two metals
b += pth(f'M{cx-90},{cy+40} L{cx-20},{cy+40} Q{cx+40},{cy+40} {cx+60},{cy-20}', 'none', 18, 'style="stroke:#c0584a"')
b += pth(f'M{cx-90},{cy+52} L{cx-20},{cy+52} Q{cx+50},{cy+52} {cx+72},{cy-24}', 'none', 8, 'style="stroke:#7a8296"')
b += rect(cx - 98, cy + 30, 16, 36, '#6a6f8a', 3, 3)
b += rect(cx + 40, cy - 80, 54, 12, '#6a6f8a', 3, 3) + circ(cx + 72, cy - 62, 5, '#ffd84a', 2)
b += lab(cx - 20, cy - 78, 'contact', size=18) + lab(cx, cy + 165, 'bent metal strip', size=21) + ln(cx, cy + 142, cx + 10, cy + 55, INK, 2.5)
put(U, 'spot.4', b + title('Inside a steam iron'))

# ---- 3 biscuit packet back
U = 'sci.energy.energy-around-us.L4'
b = rect(190, 90, 420, 450, '#f4c95d', 4, 6)
for y in (90, 524): b += ''.join(ln(190 + k * 14, y, 190 + k * 14, y + 16, INK, 2) for k in range(31))
b += rect(190, 106, 420, 12, '#e3b14a', 0)
b += rect(225, 150, 350, 330, W, 4, 4)
b += plain(400, 184, 'NUTRITION INFORMATION', 17, w=800) + plain(400, 204, 'per 100 g', 15, w=500)
rows = ('Energy (kJ)', 'Protein (g)', 'Fat (g)', 'Carbohydrate (g)', 'Sugar (g)', 'Salt (g)')
for i, r in enumerate(rows):
    y = 232 + i * 38
    b += ln(235, y + 8, 565, y + 8, INK, 2) + plain(245, y + 2, r, 18, a='start', w=600) + ln(480, y + 4, 550, y + 4, GREY, 3)
b += f'<ellipse cx="400" cy="234" rx="170" ry="24" fill="none" stroke="{RED}" stroke-width="6"/>'
b += rect(240, 462, 110, 6, INK, 0) + ''.join(rect(240 + k * 7, 448, 3 + (k % 3), 16, INK, 0) for k in range(14))
b += lab(95, 240, 'energy row', 'middle', 19) + arrowl([(150, 234), (214, 234)], RED, 4)
put(U, 'spot.3', b + title('The back of a biscuit packet'))

# ---- 4 solar water heater
U = 'sci.energy.energy-around-us.L4'
b = rect(0, 0, 800, 400, '#9fd4f0', 0) + sun(690, 105, 44)
b += rect(70, 400, 660, 150, '#e0cfae', 4) + rect(50, 380, 700, 24, '#bfae8c', 4)
for x in (110, 200, 290, 380, 470, 560, 650): b += rect(x, 440, 54, 60, '#9fd4f0', 3)
# panel box tilted
b += poly([(120, 372), (380, 372), (420, 250), (180, 250)], '#35507a', 4)
for k in range(1, 6): b += ln(120 + k * 43 + 0, 372, 180 + k * 40, 250, '#cfe4ff', 2)
for k in (1, 2, 3): b += ln(120 + 15 * k - 0, 372 - 30.5 * k, 380 + 10 * k - 0, 372 - 30.5 * k, '#cfe4ff', 2)
b += poly([(130, 362), (200, 362), (220, 300)], '#ffffff', 0, 'fill-opacity=".18"')
b += ln(150, 390, 150, 372, INK, 4)
# stand legs
b += ln(200, 380, 200, 372, INK, 4)
# tank
b += rect(470, 270, 210, 84, '#e9eaf2', 4, 40) + ln(500, 285, 500, 340, W, 5) + rect(540, 354, 30, 26, '#8a8fa6', 3, 2) + rect(610, 354, 30, 26, '#8a8fa6', 3, 2)
b += pth('M420,256 L420,230 L475,230 L475,285', 'none', 8, 'style="stroke:#8a8fa6"')
b += lab(300, 230, 'glass panels') + lab(575, 250, 'tank') + lab(400, 580, 'on a flat roof, in bright sun')
put(U, 'spot.4', b + title('A solar water heater'))

# ---- 5 window breeze and damp cloth
U = 'sci.energy.engines-and-fridges.L4'
b = rect(0, 0, 800, 600, '#1f2a5c', 0) + rect(0, 0, 800, 64, '#fff6e0', 0)
b += ''.join(circ(x, y, r, '#fff6e0', 0) for x, y, r in ((90, 80, 2), (700, 100, 2), (400, 60, 2), (560, 70, 3), (230, 70, 2)))
b += circ(680, 70, 22, '#fff6e0', 0) + circ(692, 64, 20, '#1f2a5c', 0)
def window(x, y, w, h): return rect(x - 14, y - 14, w + 28, h + 28, '#e0cfae', 4) + rect(x, y, w, h, '#2c3c7c', 4)
b += window(80, 150, 250, 340)
b += poly([(80, 150), (190, 170), (190, 470), (80, 490)], '#3a4a8e', 3)  # open pane
b += pth('M330,200 Q380,230 340,270 Q300,300 345,330', 'none', 5, 'style="stroke:#fff6e0"').replace('stroke="#1f2440"', 'stroke="#fff6e0"')
b += arrowl([(30, 300), (110, 300), (260, 310)], '#fff6e0', 5)
b += rect(190, 150, 140, 340, '#f6c744', 0, 0, 'fill-opacity=".0"')
b += plain(205, 540, 'open window at night', 21, col='#fff6e0')
b += window(460, 150, 250, 340)
b += ln(470, 175, 700, 175, INK, 5)
b += poly([(500, 175), (660, 175), (660, 380), (500, 380)], '#e8f1ff', 4)
b += ''.join(pth(f'M{x},{380} q-4,12 0,22', 'none', 4, 'style="stroke:#7fb7e6"').replace('stroke="#1f2440"', 'stroke="#7fb7e6"') for x in (520, 560, 600, 640))
b += ''.join(ln(500 + k * 32, 175, 500 + k * 32, 380, '#c9d8ee', 2) for k in range(1, 5))
b += plain(585, 540, 'damp cloth hanging', 21, col='#fff6e0')
put(U, 'setup.p1.2', b + title('Night breeze and a damp cloth'))

# ---- 7 cut a plastic bottle in half
U = 'sci.environment.caring.L2'
def bottle(x, y, s=1):
    d = 'M-34,-120 L-34,-70 Q-60,-50 -60,-10 L-60,150 Q-60,175 -36,175 L36,175 Q60,175 60,150 L60,-10 Q60,-50 34,-70 L34,-120 Z'
    return f'<g transform="translate({x} {y}) scale({s})">' + pth(d, '#d5eefb', 4) + rect(-38, -146, 76, 26, '#e8593b', 4, 5) + ln(-58, 20, 58, 20, W, 5) + '</g>'
b = bottle(270, 330, 1.35) + ln(180, 330, 360, 330, RED, 5, '12 9')
def scissors(x, y):
    return (f'<g transform="translate({x} {y}) scale(-1.5 1.5)">' + poly([(0, 0), (90, -8), (92, 4)], '#dfe3ee', 3) + poly([(0, 0), (90, 18), (92, 6)], '#c9ced9', 3)
            + circ(-30, -16, 18, '#e8593b', 4) + circ(-30, 20, 18, '#e8593b', 4) + circ(-30, -16, 9, '#fff6e0', 3) + circ(-30, 20, 9, '#fff6e0', 3) + circ(8, 0, 4, INK, 1) + '</g>')
b += scissors(600, 300)
b += f'<g transform="translate(620 470)">' + circ(0, 0, 70, '#f3d9b0', 4) + circ(0, 0, 36, '#fff6e0', 4) + rect(-12, 62, 100, 18, '#f3d9b0', 3.5, 2) + '</g>'
b += lab(150, 130, 'plastic bottle') + lab(400, 290, 'cut here') + lab(500, 480, 'tape') + lab(600, 365, 'scissors', size=19)
put(U, 'setup.old1.1', b + title('Cut the bottle in half'))

# ---- 8 tilted tray, bowl, 10 papers
U = 'sci.environment.swachh-bharat.L3'
b = rect(100, 420, 560, 20, '#c9a778', 4) + ''.join(rect(380 + 0, 400 - k * 0, 0, 0, '#000', 0) for k in range(0))
b += rect(130, 340, 140, 80, '#c0584a', 4, 3) + rect(130, 340, 140, 16, '#d98a7e', 3, 3) + rect(130, 276, 140, 64, '#c0584a', 4, 3)
b += rect(130, 308, 140, 32, '#c0584a', 0) if False else ''
b = rect(80, 440, 620, 22, '#c9a778', 4)
b += ''.join(rect(150 + k * 0, 380 - 56 * k, 150, 56, '#c0584a', 4, 3) if False else '' for k in range(1))
# books stack at the high end
b += rect(100, 360, 150, 40, '#c0584a', 4, 3) + rect(104, 320, 142, 40, '#4a6fa5', 4, 3) + rect(108, 280, 134, 40, '#e8b43c', 4, 3) + rect(112, 400, 138, 40, '#5fae4a', 4, 3)
# tray sloping down to the right
tray = [(120, 270), (560, 380), (550, 410), (110, 300)]
b += poly(tray, '#9fa6bb', 4) + poly([(120, 270), (560, 380), (555, 392), (116, 282)], '#c9ced9', 3)
# bowl at low end
b += pth('M540,400 Q545,470 610,470 Q675,470 680,400 Z', '#f4c95d', 4) + elp(610, 400, 70, 12, '#e3b14a', 4)
import random as _r
_r.seed(633)
pap = [(185, 300, 12), (245, 292, -20), (300, 318, 30), (225, 322, 5), (345, 312, -35), (395, 337, 15), (430, 331, -10), (280, 346, 25), (355, 349, -5), (470, 361, 20)]
for x, y, r in pap:
    b += f'<g transform="translate({x} {y}) rotate({r})">' + poly([(-14, -9), (13, -11), (15, 8), (-12, 10)], W, 3) + '</g>'
b = '<g transform="translate(0 -60)">' + b
b += lab(260, 215, 'tilted tray (a tiny street)') + lead(300, 225, 330, 300) + lab(610, 510, 'bowl', size=21) + lab(180, 500, 'books', size=21) + lab(400, 560, '10 bits of torn paper on the tray')
put(U, 'setup.ch2.0', b + '</g>' + title('The tilted tray'))

# ---- 10 cups A to D
U = 'sci.evolution.story-of-life.L4'
def cup(x, y, letter, fill='#fffdf5', milk='#fff6e0'):
    return (f'<g transform="translate({x} {y})">' + poly([(-52, -50), (52, -50), (40, 40), (-40, 40)], STEEL, 4) + rect(-46, -48, 92, 14, W, 0) + elp(0, -50, 52, 11, '#e9eaf2', 4) + elp(0, -50, 44, 7, fill, 2.5)
            + plain(0, 15, letter, 44, w=800) + '</g>')
b = cup(130, 300, 'A') + cup(400, 300, 'C') + cup(670, 300, 'D') + cup(400, 480, 'B')
b += arrowl([(200, 300), (320, 300)], INK, 6) + arrowl([(470, 300), (590, 300)], INK, 6)
b += lab(260, 275, 'a spoon of A', size=19) + lab(530, 275, 'a spoon of C', size=19)
b += lab(130, 400, 'set with starter', size=19) + lab(130, 425, '(day 1)', size=19)
b += lab(400, 565, 'B: set with no starter, kept apart', size=19)
b += lab(260, 340, 'day 2', size=19) + lab(530, 340, 'day 3', size=19) + lab(670, 395, 'day 4', size=19)
put(U, 'setup.p1.3', b + title('A line of curd, and B alone'))

# ---- 11 steel tumblers on drying rack
U = 'sci.food.nutrients.L3'
b = rect(60, 470, 680, 30, '#8a8fa6', 4, 4) + rect(60, 500, 680, 10, '#6a6f8a', 0)
b += ''.join(rect(60 + k * 22, 470, 8, 30, '#c9ced9', 0) for k in range(0))
for i, x in enumerate((150, 320, 490, 660)):
    b += ln(x, 470, x, 190, '#6a6f8a', 7) + poly([(x - 50, 470), (x + 50, 470), (x + 40, 230), (x - 40, 230)], STEEL, 4)
    b += elp(x, 230, 40, 9, '#e9eaf2', 3.5)
    b += ln(x - 30, 260, x - 22, 440, W, 5)
    b += elp(x, 470, 50, 11, '#e9eaf2', 4) + elp(x, 472, 40, 7, W, 0).replace('fill="#ffffff"', 'fill="#ffffff" fill-opacity=".9"')
    b += f'<ellipse cx="{x}" cy="470" rx="46" ry="9.5" fill="none" stroke="#ffffff" stroke-width="5" stroke-dasharray="{30+i*8} 6"/>'
b += lab(400, 565, 'faint white rings at the bottoms', size=22) + lead(250, 535, 300, 480)
b = b.replace(lead(250, 535, 300, 480), '')
b += lab(400, 140, 'steel tumblers, upside down on a drying rack', size=21)
put(U, 'spot.0', b + title('Tumblers on the rack'))

# ---- 16 wobbly doll: coin in the base / on top
U = 'sci.forces.how-toys-work.L4'
def doll(coin_low):
    b = rect(60, 470, 680, 18, '#c9a778', 4)
    b += pth('M250,470 Q250,380 400,380 Q550,380 550,470 Z', '#d9a76a', 4)
    for x, y in ((300, 440), (360, 425), (470, 435), (520, 455)): b += circ(x, y, 3, '#b07d45', 0)
    b += poly([(345, 390), (455, 390), (400, 150)], '#fffdf5', 4) + ln(400, 150, 400, 390, '#e9eaf2', 2)
    if coin_low: b += elp(400, 400, 48, 11, '#c9ced9', 3.5) + elp(400, 396, 48, 11, '#e0e4ee', 3.5) + lab(400, 540, 'coin pressed into the base', size=19) + lead(400, 505, 400, 415)
    else: b += elp(400, 153, 30, 8, '#c9ced9', 3.5) + elp(400, 148, 30, 8, '#e0e4ee', 3.5) + lab(450, 135, 'coin stuck on top of the cone', 'start', 19)
    b += lab(160, 380, 'dough base', size=19) + lab(160, 245, 'paper cone', size=19) + lead(160, 253, 360, 300)
    return b
put(U, 'setup.p1.0', doll(True) + title('Doll 1: the weight is low').replace('Doll 1', 'Doll 1'))
b = doll(False)
b = b.replace(lab(160, 380, 'dough base', size=19), lab(160, 420, 'dough base, no coin', size=19))
put(U, 'setup.p1.1', b + title('Doll 2: the weight is high'))

# ---- 17 measuring tape, two slide distances
U = 'sci.forces.normal-force.L4'
b = '<g transform="translate(0 -110)">' + rect(0, 330, 800, 380, '#d8c9a3', 0) + ln(0, 330, 800, 330, INK, 4)
b += rect(40, 440, 720, 56, '#f6c744', 4, 3)
for k in range(0, 61): 
    x = 52 + k * 11.6; h = 26 if k % 10 == 0 else (18 if k % 5 == 0 else 10)
    b += ln(x, 440, x, 440 + h, INK, 2)
# start line and two marks
b += ln(400, 380, 400, 520, INK, 4) + lab(400, 365, 'start (towels touching)', size=19)
b += rect(160, 395, 240, 18, '#e8593b', 0, 0, 'fill-opacity=".0"') + arrowl([(400, 410), (112, 410)], '#2a6eaf', 6) + arrowl([(400, 410), (520, 410)], '#e8593b', 6)
b += ln(112, 395, 112, 440, '#2a6eaf', 5) + ln(520, 395, 520, 440, '#e8593b', 5)
b += lab(286, 550, 'one slid this far', size=20) + lab(495, 550, 'the other slid this far', size=20)
b = b.replace(lab(286, 550, 'one slid this far', size=20), lab(256, 560, 'long slide', size=22)).replace(lab(495, 550, 'the other slid this far', size=20), lab(460, 560, 'short slide', size=22))
b += lab(400, 250, 'a measuring tape laid on the floor') + lab(400, 290, 'read each distance from the start line', size=19) + '</g>'
put(U, 'setup.a2.2', b + title('Measure how far each slid'))

# ---- 18 tray raised on books, towel, ruler
U = 'sci.forces.normal-force.L5'
b = rect(0, 470, 800, 130, '#d8c9a3', 0) + ln(0, 470, 800, 470, INK, 4)
b += rect(70, 436, 230, 34, '#e8793b', 4, 12) + ''.join(ln(90 + k * 30, 442, 90 + k * 30, 464, '#f2a516', 3) for k in range(7))
b += rect(520, 434, 140, 36, '#4a6fa5', 4, 3) + rect(526, 398, 128, 36, '#e8b43c', 4, 3)
b += poly([(110, 420), (650, 376), (652, 392), (112, 436)], '#9fa6bb', 4)
# ruler standing beside the books
b += rect(690, 190, 44, 280, '#f6c744', 4, 3) + ''.join(ln(690, 470 - k * 10, 690 + (22 if k % 5 == 0 else 12), 470 - k * 10, INK, 2) for k in range(1, 28))
b += lab(240, 380, 'tray', size=21) + lab(180, 520, 'folded towel on the table') + lab(590, 345, 'books', size=21) + lab(712, 160, 'ruler', size=21)
put(U, 'setup.a2.1', b + title('Raise one end a little'))

# ---- 19 bicycle chain and gears
U = 'sci.forces.simple-machines.L4'
def gear(x, y, r, n, fill):
    ps = []
    for k in range(n * 2):
        a = math.pi * k / n; rr = r + 12 if k % 2 == 0 else r
        for da in (-math.pi / (n * 2) * .5, math.pi / (n * 2) * .5): ps.append((x + math.cos(a + da) * rr, y + math.sin(a + da) * rr))
    return poly(ps, fill, 4) + circ(x, y, r * .35, '#fff6e0', 4) + circ(x, y, 7, INK, 1)
R1, R2 = 130, 52
c1, c2 = (240, 330), (600, 330)
b = ''
# chain loop
th = math.asin((R1 - R2) / (c2[0] - c1[0]))
top1 = (c1[0] + R1 * math.sin(th), c1[1] - R1 * math.cos(th)); top2 = (c2[0] + R2 * math.sin(th), c2[1] - R2 * math.cos(th))
bot1 = (top1[0], 2 * c1[1] - top1[1]); bot2 = (top2[0], 2 * c2[1] - top2[1])
chain = f'M{top1[0]:.1f},{top1[1]:.1f} L{top2[0]:.1f},{top2[1]:.1f} A{R2},{R2} 0 0 1 {bot2[0]:.1f},{bot2[1]:.1f} L{bot1[0]:.1f},{bot1[1]:.1f} A{R1},{R1} 0 0 1 {top1[0]:.1f},{top1[1]:.1f} Z'
b += gear(*c1, R1, 24, '#c9ced9') + gear(*c2, R2, 10, '#c9ced9')
b += pth(chain, 'none', 14, 'style="stroke:#3a3d4a"') + pth(chain, 'none', 7, 'style="stroke:#9aa0b4;stroke-dasharray:14 8"')
b += rect(c1[0] - 14, c1[1] - 6, 190, 12, '#6a6f8a', 3, 5) + rect(c1[0] + 160, c1[1] - 30, 40, 24, '#4a4f64', 3, 5)
b += lab(240, 150, 'big gear (the pedals turn it)') + lab(600, 200, 'small gear', size=21) + lab(600, 225, '(turns the back wheel)', size=19) + lab(420, 520, 'the chain links them', size=21)
b += arrowl([(130, 300), (140, 250), (190, 210)], '#e8593b', 5)[:0]
put(U, 'spot.1', b + title('A bicycle chain'))

# ---- 22 dish antennas on a roof
U = 'sci.gravity.orbits.L5'
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 0, 800, 70, '#fff6e0', 0)
b += rect(60, 390, 680, 210, '#e0cfae', 4)
for i in range(6):
    for j in range(2): b += rect(100 + i * 108, 440 + j * 85, 60, 50, '#bfe3f5', 3) if True else ''
b += rect(40, 370, 720, 30, '#bfae8c', 4)
def dish(x, y):
    return (f'<g transform="translate({x} {y})">' + rect(-8, -20, 16, 20, '#6a6f8a', 3) + ln(0, -20, 0, -70, '#6a6f8a', 7)
            + f'<g transform="rotate(-35 0 -70)">' + pth('M-46,-72 Q0,-30 46,-72 Q0,-58 -46,-72', '#e9eaf2', 4) + ln(0, -62, 0, -34, '#6a6f8a', 3) + circ(0, -30, 6, '#6a6f8a', 2) + '</g></g>')
for x, y in ((130, 370), (260, 370), (390, 370), (520, 370), (650, 370)): b += dish(x, y)
b += lab(400, 120, 'all the dishes point the same way', size=22)
b += arrowl([(250, 215), (330, 165)], '#e8593b', 5)[:0]
put(U, 'spot.0', b + title('Dishes on a roof'))

# ---- 26 drop dome on coin
U = 'sci.how-we-know.safe-practical-work.L4'
b = rect(60, 440, 680, 28, '#9fa6bb', 4, 4) + elp(400, 430, 190, 40, '#e3b14a', 4) + elp(400, 424, 190, 40, '#f0c658', 4) + elp(400, 424, 160, 30, '#f6d57a', 2.5)
b += pth('M240,420 Q240,330 400,325 Q560,330 560,420 Q400,455 240,420Z', '#7fb7e6', 4, 'fill-opacity=".75"') + pth('M300,370 Q330,345 380,342', 'none', 5, 'style="stroke:#ffffff"')
# dropper
b += rect(470, 90, 40, 80, '#e8593b', 4, 14) + poly([(466, 170), (514, 170), (500, 250), (480, 250)], '#d5eefb', 4) + poly([(484, 250), (496, 250), (490, 268)], '#d5eefb', 3)
b += pth('M490,285 q-14,22 0,34 q14,-12 0,-34Z', '#7fb7e6', 3.5)
b += lab(310, 300, 'water drops form a dome', size=22) + lead(330, 310, 350, 345) + lab(580, 330, 'a drop about to fall', 'start', 20) + lead(575, 322, 515, 305)
b += lab(260, 520, 'coin') + lead(260, 497, 280, 445)
put(U, 'setup.a3.1', b + title('Drops on a coin'))

# ---- 27 two tumblers of milk
U = 'sci.life-chemistry.enzymes.L5'
b = rect(40, 430, 720, 24, '#c9a778', 4) + rect(40, 454, 720, 90, '#d9bd8e', 0)
def tumb(x, kind):
    t = poly([(x - 60, 300), (x + 60, 300), (x + 48, 430), (x - 48, 430)], STEEL, 4) + elp(x, 300, 60, 12, '#e9eaf2', 4)
    return t
for x, kind in ((180, 'set'), (400, 'liquid')):
    pass
b += poly([(120, 300), (240, 300), (228, 430), (132, 430)], STEEL, 4) + elp(180, 300, 60, 12, '#e9eaf2', 4) + elp(180, 300, 52, 9, '#fffdf5', 2.5)
b += poly([(340, 300), (460, 300), (448, 430), (352, 430)], STEEL, 4) + elp(400, 300, 60, 12, '#e9eaf2', 4) + elp(400, 302, 52, 9, '#fffdf5', 2.5)
b += pth('M360,300 q12,-8 24,0 t24,0 t24,0', 'none', 3, 'style="stroke:#7fb7e6"')
b += pth('M150,302 q10,5 20,0 M185,298 q10,5 20,0 M165,308 q12,4 24,0', 'none', 2.5, 'style="stroke:#c9bfa0"')
# cloth
b += poly([(520, 430), (700, 430), (690, 330), (590, 322), (528, 340)], '#e8f1ff', 4) + ''.join(ln(540 + k * 30, 430, 545 + k * 30, 335, '#c0584a', 2) for k in range(6)) + ''.join(ln(525, 345 + k * 22, 698, 345 + k * 22, '#c0584a', 2) for k in range(4))
b = '<g transform="translate(0 -110)">' + b + lab(180, 475, 'set (thick)') + lab(400, 475, 'still liquid') + lab(610, 475, 'cloth')
b += lab(400, 240, 'two tumblers of milk on a shelf', size=22) + '</g>'
put(U, 'spot.3', b + title('Milk on a shelf'))

# ---- 28 sieve with rice and beads
U = 'sci.light.invisible-light.L5'
b = rect(120, 480, 560, 24, '#9fa6bb', 4, 4)
b += poly([(180, 480), (620, 480), (590, 440), (210, 440)], '#d9dce6', 4) + elp(400, 480, 220, 10, '#d9dce6', 0)
b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3" fill="#fffdf5" stroke="{INK}" stroke-width="1.5" transform="rotate({r} {x} {y})"/>' for x, y, r in ((250, 460, 10), (290, 466, -15), (330, 456, 20), (370, 468, 0), (420, 458, -10), (460, 466, 25), (500, 457, 5), (540, 465, -20), (580, 462, 12), (310, 444, 5), (440, 446, -12), (520, 446, 18)))
# sieve: round, seen from the side: rim + mesh bowl + handle
b += pth('M230,250 Q230,370 400,375 Q570,370 570,250', '#e9eaf2', 4)
for k in range(0, 9): b += ln(250 + k * 38, 262, 280 + k * 29 + (k - 4) * 2, 360, '#9aa0b4', 1.5) if False else ''
for k in range(1, 8): b += pth(f'M{230+k*40},258 Q{240+k*38},350 {320+k*20},{368 - abs(k-4)*0}', 'none', 1.5, 'style="stroke:#9aa0b4"') if False else ''
b += ''.join(ln(250 + k * 25, 262 + abs(k - 6) * 0, 255 + k * 25 + 0, 262, '#9aa0b4', 0) for k in range(0))
b += f'<clipPath id="sv"><path d="M232,252 Q232,368 400,373 Q568,368 568,252Z"/></clipPath><g clip-path="url(#sv)">' + ''.join(ln(x, 250, x, 380, '#aab0c4', 1.5) for x in range(240, 570, 14)) + ''.join(ln(225, y, 575, y, '#aab0c4', 1.5) for y in range(260, 380, 14)) + '</g>'
b += elp(400, 250, 170, 22, '#e9eaf2', 4) + elp(400, 250, 160, 16, '#cfd4e2', 0)
b += rect(570, 242, 130, 16, '#6a6f8a', 3, 7)
# beads on top
for x, y, c in ((340, 244, '#e8593b'), (400, 246, '#4a6fa5'), (452, 244, '#f6c744'), (370, 250, '#5fae4a'), (430, 252, '#8a4fb3')): b += circ(x, y, 17, c, 3.5)
# falling rice
b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="2.5" fill="#fffdf5" stroke="{INK}" stroke-width="1.5" transform="rotate({r} {x} {y})"/>' for x, y, r in ((300, 400, 80), (360, 412, 70), (410, 396, 90), (455, 410, 80), (500, 400, 75), (330, 428, 85), (440, 430, 80)))
b += lab(400, 140, 'big beads stay on top', size=22) + lead(400, 150, 400, 220) + lab(400, 565, 'rice falls through the holes into the tray') + lab(150, 330, 'sieve', size=21) + lead(180, 335, 232, 320)
put(U, 'setup.a2.0', b + title('Rice and beads on a sieve'))

# ---- 29 lattice tower with dishes
U = 'sci.light.what-is-light.L4'
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 0, 800, 70, '#fff6e0', 0)
b += pth('M0,520 Q150,400 330,470 Q520,400 800,500 L800,600 L0,600Z', '#8fc477', 4)
b += poly([(360, 500), (440, 500), (410, 130), (390, 130)], 'none', 5)
for k in range(8):
    y1 = 500 - k * 46; y2 = y1 - 46; w1 = 40 - k * 2.6 + 0; w2 = w1 - 2.6
    b += ln(400 - w1, y1, 400 + w1, y1, INK, 4)
    b += ln(400 - w1, y1, 400 + w2, y2, INK, 3) + ln(400 + w1, y1, 400 - w2, y2, INK, 3)
def dish2(x, y, r, sd):
    return f'<g transform="translate({x} {y}) scale({sd} 1) rotate({r})">' + circ(0, 0, 24, '#e9eaf2', 4) + circ(0, 0, 9, '#9aa0b4', 2.5) + '</g>'
for x, y, sd in ((355, 220, -1), (445, 260, 1), (362, 330, -1), (440, 190, 1), (448, 380, 1)):
    b += ln(400, y, x, y, INK, 5) + elp(x, y, 12, 26, '#e9eaf2', 4, 0) + circ(x + (-6 if x < 400 else 6), y, 6, '#9aa0b4', 2)
b += ln(400, 130, 400, 100, INK, 5) + circ(400, 96, 5, RED, 2)
b += lab(580, 280, 'small dishes face', 'start', 21) + lab(580, 308, 'different directions', 'start', 21) + lab(150, 330, 'lattice tower', size=21) + lead(215, 330, 360, 330)
put(U, 'spot.4', b + title('A tower with dishes'))

# ---- 31 toy car, battery cover open, motor
U = 'sci.magnets.electromagnets.L5'
b = rect(160, 110, 400, 380, '#f6c744', 4, 40)
for x, y in ((140, 160), (140, 410), (540, 160), (540, 410)): b += rect(x, y, 40, 90, '#2b2f45', 4, 10)
b += rect(240, 130, 240, 100, '#e8f1ff', 3.5, 8) + lab(360, 188, 'under the toy car', size=19)
b += rect(240, 250, 150, 120, '#3a3d4a', 4, 6) + rect(250, 262, 130, 38, '#e8793b', 3.5, 19) + rect(250, 308, 130, 38, '#e8793b', 3.5, 19)
b += plain(266, 289, '+', 22, w=800, col='#fff6e0') + plain(266, 335, '+', 22, w=800, col='#fff6e0')
b += f'<g transform="translate(470 320) rotate(0)">' + rect(-40, -28, 80, 56, '#bfc4d2', 4, 12) + rect(40, -10, 24, 20, '#9aa0b4', 3.5, 3) + circ(-26, 0, 14, '#6a6f8a', 3) + '</g>'
b += pth('M390,283 q40,-30 60,-10', 'none', 4, 'style="stroke:#e8593b"') + pth('M390,330 q40,40 40,10', 'none', 4, 'style="stroke:#2a6eaf"')
# cover open (hinged below)
b += poly([(240, 372), (390, 372), (410, 470), (225, 470)], '#3a3d4a', 4)
b += lab(590, 270, 'cells', 'start', 21) + lead(582, 270, 382, 280) + lab(610, 400, 'small motor', 'start', 21) + lead(605, 395, 520, 335) + lab(300, 520, 'open battery cover')
put(U, 'spot.3', b + title('Inside a toy car').replace('Inside a toy car', 'Open the battery cover'))

# ---- 33 metro entrance: steps and ramp
U = 'sci.making-things.design-and-build.L3'
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 0, 800, 70, '#fff6e0', 0) + rect(0, 480, 800, 120, '#9fa6bb', 0) + ln(0, 480, 800, 480, INK, 4)
b += rect(280, 340, 240, 140, '#d9dce6', 4) + rect(280, 130, 240, 210, '#e0cfae', 4) + rect(270, 112, 260, 26, '#6a6f8a', 4)
b += rect(340, 200, 120, 140, '#2b2f45', 4, 3) + plain(400, 175, 'METRO', 28, w=800, col='#e8593b')
b += ''.join(rect(110 + k * 34, 480 - (k + 1) * 28, 280 - (110 + k * 34), (k + 1) * 28, '#d9dce6', 3.5) for k in range(5))
b += poly([(520, 340), (520, 480), (760, 480)], '#d9dce6', 4)
b += ln(520, 296, 760, 436, '#6a6f8a', 7)
b += ''.join(ln(x, 296 + (x - 520) * .583, x, 340 + (x - 520) * .583, '#6a6f8a', 4) for x in (520, 580, 640, 700, 756))
b += lab(170, 380, 'steps', size=22) + lab(640, 280, 'handrail', size=22) + lead(640, 288, 640, 330) + lab(660, 520, 'gentle ramp', size=22)
put(U, 'spot.4', b + title('A metro station entrance'))

# ---- 36 ruler through a water drop
U = 'sci.microorganisms.microbes-everywhere.L4'
b = rect(40, 300, 720, 90, '#f6c744', 4, 3)
for k in range(0, 61):
    x = 60 + k * 11.5; h = 36 if k % 10 == 0 else (26 if k % 5 == 0 else 16)
    b += ln(x, 300, x, 300 + h, INK, 2)
b += '<path d="M270,348 Q270,225 400,225 Q530,225 530,348 Z" fill="#d5eefb" fill-opacity=".9" stroke="#1f2440" stroke-width="4"/>'
b += '<clipPath id="dr2"><path d="M272,346 Q272,227 400,227 Q528,227 528,346 Z"/></clipPath><g clip-path="url(#dr2)">' + rect(272, 300, 256, 50, '#f6c744', 0) + ''.join(ln(400 + k * 34, 300, 400 + k * 34, 336 if k % 2 == 0 else 322, INK, 3) for k in range(-4, 5)) + '</g>'
b += pth('M300,262 Q320,238 360,230', 'none', 5, 'style="stroke:#ffffff"')
b += lab(400, 175, 'the same marks inside the drop are wider apart', size=20) + lead(400, 185, 400, 235)
b += lab(160, 440, 'marks outside the drop', size=20) + lead(160, 420, 150, 392) + lab(400, 500, 'a ruler under a drop of water', size=22)
b += lab(400, 560, 'each mark is 1 millimetre', size=20)
put(U, 'setup.ch1.1', b + title('A ruler seen through a drop'))

# ---- 37 bottle back and magnifier
U = 'sci.microorganisms.microbes-everywhere.L5'
b = rect(110, 120, 330, 400, '#d5eefb', 4, 24) + rect(110, 80, 330, 56, '#e8593b', 4, 12) + rect(150, 175, 250, 290, '#fffdf5', 4, 6)
b += plain(275, 205, 'LABEL', 18, w=800)
for i in range(11): b += ln(168, 232 + i * 20, 168 + (210 if i % 3 else 160), 232 + i * 20, '#6a6f8a', 3)
b += circ(520, 330, 100, '#fffdf5', 5) + circ(520, 330, 100, '#d5eefb', 0).replace('fill="#d5eefb"', 'fill="#d5eefb" fill-opacity=".4"')
for i in range(6): b += ln(450, 290 + i * 18, 450 + (130 if i % 3 else 90), 290 + i * 18, INK, 7)
b += poly([(595, 405), (640, 450), (700, 520), (672, 540), (620, 475), (578, 428)], '#8a4fb3', 4)
b += lab(275, 560, 'the back of a bottle', size=21) + lab(560, 205, 'small print, bigger', size=21)
put(U, 'setup.a4.1', b + title('Read the small print'))

# ---- 39 rocket in three stages of height
U = 'sci.motion.newtons-laws.L4'
def rocket(x, y, flame):
    b = ''
    if flame: b += poly([(x - 14, y + 70), (x + 14, y + 70), (x, y + 70 + flame)], '#f2a516', 4) + poly([(x - 7, y + 70), (x + 7, y + 70), (x, y + 70 + flame * .6)], '#ffd84a', 0)
    b += poly([(x - 18, y + 20), (x - 34, y + 70), (x - 18, y + 62)], RED, 4) + poly([(x + 18, y + 20), (x + 34, y + 70), (x + 18, y + 62)], RED, 4)
    b += pth(f'M{x-18},{y+70} L{x-18},{y-20} Q{x-18},{y-70} {x},{y-90} Q{x+18},{y-70} {x+18},{y-20} L{x+18},{y+70}Z', '#fffdf5', 4) + circ(x, y - 10, 9, '#7fb7e6', 3)
    return b
b = rect(0, 540, 800, 60, '#9fa6bb', 0) + ln(0, 540, 800, 540, INK, 4)
b += rect(110, 480, 120, 60, '#6a6f8a', 4)
b += rocket(170, 400, 60) + rocket(400, 270, 80) + rocket(630, 175, 100)
b += lab(260, 520, 'lift-off', 'start', 21) + lab(400, 470, 'higher', size=21) + lab(630, 390, 'higher still', size=21)
put(U, 'spot.6', b + title('A rocket climbs, flame below'))

# ---- 44 kitchen roll wick through a straw
U = 'sci.plants.inside-plants.L5'
b = rect(0, 400, 800, 200, '#d8c9a3', 0) + ln(0, 400, 800, 400, INK, 4)
b += poly([(130, 330), (560, 300), (562, 330), (132, 360)], '#d5eefb', 4) + ln(140, 335, 550, 308, W, 4)
b += poly([(560, 300), (580, 298), (582, 328), (562, 330)], '#d5eefb', 3)
# wick: twisted strip entering the straw end
b += poly([(560, 308), (740, 284), (746, 300), (738, 306), (742, 314), (562, 324)], '#fffdf5', 4)
b += ''.join(ln(580 + k * 24, 310 - k * 3, 592 + k * 24, 296 - k * 3 + 24, '#c9d8ee', 3) for k in range(5))
b += arrowl([(800, 220), (740, 270)], INK, 5)[:0]
b += lab(150, 260, 'drinking straw', size=22) + lead(190, 270, 230, 325) + lab(590, 220, 'twisted strip of kitchen roll', size=22) + lead(640, 232, 650, 292)
b += lab(400, 500, 'push the wick in through one end of the straw', size=22)
put(U, 'setup.c2.0', b + title('A wick through a straw'))

# ---- 47 bare lamp, shaded lamp, sky glow
U = 'sci.sky.stars-and-galaxies.L4'
b = rect(0, 0, 800, 600, '#1f2a5c', 0) + rect(0, 0, 800, 64, '#fff6e0', 0)
b += '<defs><radialGradient id="gl"><stop offset="0" stop-color="#ffd84a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient></defs>' + '<ellipse cx="400" cy="250" rx="420" ry="190" fill="url(#gl)"/>'
b += rect(0, 470, 800, 130, '#3a3d4a', 0) + ln(0, 470, 800, 470, '#6a6f8a', 4)
b += ''.join(circ(x, y, 2, '#fff6e0', 0) for x, y in ((60, 110), (150, 190), (330, 120), (480, 100), (620, 130), (720, 90), (700, 200), (90, 220)))
# bare lamp (left)
b += ln(200, 470, 200, 270, '#9aa0b4', 8) + ln(200, 270, 240, 255, '#9aa0b4', 8) + circ(250, 260, 16, '#ffd84a', 3)
b += ''.join(ln(250 + math.cos(a) * 26, 260 + math.sin(a) * 26, 250 + math.cos(a) * 50, 260 + math.sin(a) * 50, '#ffd84a', 4) for a in [k * math.pi / 5 for k in range(10)])
# shaded lamp (right)
b += ln(570, 470, 570, 270, '#9aa0b4', 8) + ln(570, 270, 610, 255, '#9aa0b4', 8) + poly([(590, 240), (640, 240), (660, 268), (570, 268)], '#6a6f8a', 3.5) + circ(615, 270, 10, '#ffd84a', 3)
b += poly([(595, 275), (635, 275), (690, 470), (545, 470)], '#ffd84a', 0, 'fill-opacity=".28"')
b += plain(250, 505, 'bare lamp', 21, col='#fff6e0') + plain(615, 505, 'shaded lamp', 21, col='#fff6e0') + plain(400, 120, 'pale glow in the sky', 22, col='#fff6e0')
b += plain(250, 540, 'light goes everywhere, up too', 18, col='#fff6e0') + plain(615, 540, 'light goes down only', 18, col='#fff6e0')
put(U, 'spot.3', b + title('Two street lamps'))

# ---- 48 railway tracks to a point
U = 'sci.space-time.space.L2'
hz = 250
b = rect(0, 0, 800, hz, '#bfe3f5', 0) + rect(0, hz, 800, 600 - hz, '#c9b88f', 0) + ln(0, hz, 800, hz, INK, 3)
vx = 400
for edge in (-1, 1):
    b += ln(vx + edge * 6, hz, vx + edge * 300, 600, '#6a6f8a', 7)
    b += ln(vx + edge * 6, hz, vx + edge * 220, 600, '#6a6f8a', 0)
for rail_off in (0,):
    pass
# second rail of each side: tracks are two rails each 'ends' at one point; draw two rails only
for k in range(1, 12):
    t = (k / 12) ** 1.7; y = hz + (600 - hz) * t; hw = 6 + 294 * t
    b += ln(vx - hw - 18 * t, y, vx + hw + 18 * t, y, '#8a5a3a', 3 + 8 * t)
b += ln(vx - 6, hz, vx - 300, 600, INK, 5) + ln(vx + 6, hz, vx + 300, 600, INK, 5)
b += circ(vx, hz, 5, RED, 1.5) + lab(540, 215, 'they seem to meet here', 'start', 22) + lead(535, 215, 410, 240)
b += lab(160, 330, 'the rails are the same', size=20) + lab(160, 356, 'distance apart all the way', size=20)
put(U, 'spot.1', b + title('Two rails seem to meet'))

# ---- 50 wind turbines on hills with a bus
U = 'sci.energy.energy-around-us.L3'
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 0, 800, 64, '#fff6e0', 0)
b += pth('M0,420 Q120,300 260,360 Q380,280 520,350 Q660,290 800,380 L800,600 L0,600Z', '#c9a46a', 4)
def turbine(x, y, h, rot):
    t = poly([(x - 5, y), (x + 5, y), (x + 2.5, y - h), (x - 2.5, y - h)], W, 3.5) + circ(x, y - h, 7, W, 3)
    for k in range(3):
        a = math.radians(rot + k * 120); L = h * .55
        t += poly([(x + math.cos(a) * 4 - math.sin(a) * 4, y - h + math.sin(a) * 4 + math.cos(a) * 4), (x + math.cos(a) * L, y - h + math.sin(a) * L), (x + math.cos(a) * 4 + math.sin(a) * 4, y - h + math.sin(a) * 4 - math.cos(a) * 4)], W, 3)
    return t
for x, y, h, r in ((170, 335, 150, -80), (350, 330, 170, -40), (540, 335, 150, -20), (690, 360, 120, -60), (80, 360, 100, -100)): b += turbine(x, y, h, r)
# road and bus
b += poly([(0, 520), (800, 480), (800, 540), (0, 580)], '#5a5e70', 0) + ln(0, 550, 800, 510, '#fff6e0', 3, '28 20')
b += f'<g transform="translate(300 498) rotate(-2.5)">' + rect(0, -60, 170, 62, '#e8593b', 4, 8) + ''.join(rect(10 + k * 38, -50, 30, 24, '#d5eefb', 3, 3) for k in range(4)) + circ(32, 4, 13, '#2b2f45', 4) + circ(138, 4, 13, '#2b2f45', 4) + '</g>'
b += lab(400, 592, 'white wind turbines on brown hills, a bus on the road below', size=20)
put(U, 'spot.0', b + title('Wind turbines on the hills'))

# ---- 51 two parked cars, windows shut and open a little
U = 'sci.energy.using-the-sun.L3'
def car(x, y, gap):
    b = f'<g transform="translate({x} {y})">' + pth('M0,0 L0,-50 Q0,-62 20,-64 L60,-66 L90,-104 Q96,-110 108,-110 L190,-110 Q204,-110 212,-100 L240,-66 L270,-62 Q290,-60 290,-46 L290,0 Z', '#4a6fa5', 4)
    wy = -100 if gap == 0 else -92
    b += poly([(96, -66), (116, -100), (150, -100), (150, -66)], '#d5eefb', 3.5) + poly([(160, -66), (160, -100), (192, -100), (222, -66)], '#d5eefb', 3.5)
    if gap: b += poly([(160, -100), (190, -100), (178, -86), (160, -86)], '#2b2f45', 0)
    b += circ(66, 2, 28, '#2b2f45', 4) + circ(66, 2, 11, '#c9ced9', 3) + circ(224, 2, 28, '#2b2f45', 4) + circ(224, 2, 11, '#c9ced9', 3) + '</g>'
    return b
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 0, 800, 64, '#fff6e0', 0) + sun(690, 130, 40) + rect(0, 420, 800, 180, '#9fa6bb', 0) + ln(0, 420, 800, 420, INK, 4)
b += car(40, 340, 0) + car(440, 340, 1)
b += lab(185, 470, 'windows shut') + lab(585, 470, 'window open a little') + lab(185, 520, 'parked in the sun', size=19) + lab(585, 520, 'parked in the sun', size=19)
put(U, 'spot.2', b + title('Two parked cars'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

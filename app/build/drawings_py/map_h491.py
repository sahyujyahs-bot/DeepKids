"""Code-drawn 'Spot it around you' pictures and set-up cards (batch h491) for Science units: single everyday objects, tables and kit.
Flat diagrams only; nothing here is a real place. python3 app/build/drawings_py/map_h491.py <out dir> writes <unit id>__<slot key>.svg;
render with render_svg.js, then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from map_h480 import (poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, sun, notebook, pencil, table, W, CREAM, WATER, GREY, LGREY, PAPER, SKIN, TICK, CROSS, WARN)
from l45_h320 import INK, RED, ORG, YEL, PURPLE, BLUE, NIGHT, arrowl
from map_h443 import GREEN, TAN, SAND, BROWN
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CLAY, WOOD, DWOOD, STEEL, DSTEEL = '#c8693c', '#c9a06a', '#9a6b3a', '#c3c9d4', '#8f97a8'
def tx(x, y, s, size=22, col=INK, a='middle', w=600): return plain(x, y + size * .35, s, size, col, a, w)
def grp(body, x=0, y=0, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{body}</g>'
def table_text(c, r, k, s, size=22, w=600, col=INK): x, y = c(r, k); return tx(x, y, s, size, col, w=w)
def sky(): return rect(0, 0, 800, 600, '#cfe6f7', 0)

# ---- body parts spot.4: chappals outside a doorway
def chappal(x, y, rot, sole, strap):
    return grp(elp(0, 0, 25, 62, sole, 4) + pth('M-18,-8 L0,-40 L18,-8', 'none', 8, f'style="stroke:{strap}"').replace(f'stroke="{INK}"', f'stroke="{strap}"') + circ(0, -40, 5, strap, 2.5), x, y, 1, rot)
b = rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 380, 800, 220, '#d8c9a8', 0) + ln(0, 380, 800, 380, INK, 4)
b += rect(190, 60, 420, 320, '#8a5a34', 6) + rect(215, 85, 370, 295, '#b27a47', 4) + rect(240, 110, 150, 120, '#c58f58', 3) + rect(410, 110, 150, 120, '#c58f58', 3)
b += rect(240, 250, 150, 110, '#c58f58', 3) + rect(410, 250, 150, 110, '#c58f58', 3) + circ(548, 238, 12, '#e8c24a', 3.5)
b += rect(150, 380, 500, 26, '#b9b3a2', 4)
for (x, y, r, s, t) in ((250, 500, -8, '#3f7fc1', '#f2c744'), (320, 505, 6, '#3f7fc1', '#f2c744'), (470, 495, 14, '#e8593b', '#fff6e0'), (545, 505, -4, '#e8593b', '#fff6e0'), (660, 510, 20, '#4a9a5a', '#1f2440')):
    b += chappal(x, y, r, s, t)
put('sci.body.body-parts.L3', 'spot.4', b)

# ---- bonds spot.3: pencil writing on a notebook page
b = rect(0, 0, 800, 600, '#d9b98c', 0)
b += grp(notebook(0, 0, 520, 400, PAPER), 130, 90, 1, -4)
sq = 'M215,240 q20,-30 40,0 t40,0 t40,0 t40,0 M225,300 q15,-28 30,0 t30,0 t30,0 M225,360 q18,-28 36,0 t36,0'
b += pth(sq, 'none', 4, 'style="stroke:#4a5578"').replace(f'stroke="{INK}"', 'stroke="#4a5578"')
b += pencil(520, 330, 200, 240)
b = b.replace('translate(520 330) rotate(200)', 'translate(322 298) rotate(-32)')
put('sci.chemistry.bonds.L3', 'spot.3', b)

# ---- electrochemistry spot.3: steel tumbler beside a rusty nail
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(0, 430, 800, 170, '#c9a06a', 0) + ln(0, 430, 800, 430, INK, 4)
b += poly([(150, 190), (390, 190), (355, 450), (185, 450)], STEEL, 5) + elp(270, 190, 120, 22, '#e4e8ef', 5) + ln(200, 230, 215, 410, W, 8)
nail = rect(0, -9, 250, 18, '#b0522a', 4, 3) + ''.join(circ(sx, sy, r, c, 1) for sx, sy, r, c in ((30, -2, 5, '#7a3418'), (70, 3, 4, '#d98a4a'), (115, -3, 6, '#7a3418'), (160, 2, 4, '#d98a4a'), (205, -2, 5, '#7a3418'))) + poly([(250, -9), (285, 0), (250, 9)], '#a04a28', 4) + rect(-18, -17, 18, 34, '#9a4524', 4, 5)
b += grp(nail, 430, 480, 1.25, -6)
put('sci.chemistry.electrochemistry.L5', 'spot.3', b)

# ---- food-chains spot.7: mushrooms on a damp lawn
def mush(x, y, s, cap='#e8dccb', spot=None):
    r = rect(-9, -60, 18, 62, '#f3ead7', 3.5, 6) + f'<path d="M-46,-58 a46,40 0 0 1 92,0 z" fill="{cap}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + ln(-30, -64, -16, -80, W, 4)
    return grp(r, x, y, s)
b = rect(0, 0, 800, 600, '#cfe6f7', 0) + rect(0, 300, 800, 300, '#6dbb54', 0) + ln(0, 300, 800, 300, INK, 4) + rect(0, 300, 800, 300, '#7cc65c', 0).replace('stroke-width="4"', 'stroke-width="0"')
b += rect(0, 430, 800, 170, '#5aa545', 0).replace('stroke-width="4"', 'stroke-width="0"')
for x in range(40, 800, 70): b += pth(f'M{x},420 l-8,-26 M{x},420 l2,-32 M{x},420 l10,-26', 'none', 4, 'style="stroke:#3d8a3a"').replace(f'stroke="{INK}"', 'stroke="#3d8a3a"')
for x, y, s in ((200, 520, 1.3), (330, 470, .9), (430, 540, 1.5), (560, 480, 1.0), (640, 540, 1.2), (110, 470, .7), (700, 460, .6)): b += mush(x, y, s)
for rx, ry in ((90, 90), (250, 150), (470, 70), (600, 140), (720, 80), (370, 210)): b += pth(f'M{rx},{ry} q-8,16 0,22 q8,-6 0,-22', '#7fb7e6', 3)
put('sci.ecology.food-chains.L3', 'spot.7', b)

# ---- tally marks setup p1.2
b = notebook(40, 70, 720, 470)
b += rect(70, 100, 640, 60, '#dfe9f7', 3.5)
for i in range(7): b += rect(70 + i * 91.4, 100, 91.4, 380, 'none', 3.5) + tx(70 + i * 91.4 + 45.7, 130, f'Day {i+1}', 22, w=700)
for i, n in enumerate((3, 4, 2, 5, 3, 4, 6)):
    x0 = 70 + i * 91.4 + 12
    for j in range(n):
        g, k = divmod(j, 5)
        yy = 180 + g * 70
        if k < 4: b += ln(x0 + k * 14, yy, x0 + k * 14, yy + 50, INK, 5)
        else: b += ln(x0 - 6, yy + 40, x0 + 62, yy + 10, INK, 5)
put('sci.health.diseases-of-modern-living.L5', 'setup.p1.2', b + title('A tally mark for each break') + tx(400, 565, 'a made-up example week', 20))


# ---- light colour spot.4: oily rainbow patch on a wet road
b = rect(0, 0, 800, 600, '#4a4f60', 0) + rect(0, 0, 800, 120, '#9ec4e0', 0) + rect(0, 120, 800, 480, '#4a4f60', 0) + ln(0, 120, 800, 120, INK, 4)
b += ln(60, 560, 330, 150, '#e8e4d0', 10, '34 30') + ln(740, 560, 480, 150, '#e8e4d0', 10, '34 30')
b += elp(400, 400, 330, 120, '#3a3f50', 0) + elp(400, 400, 330, 120, '#6f7488', 0).replace('fill="#6f7488"', 'fill="none"').replace('stroke-width="0"', 'stroke-width="3" stroke-opacity=".5"')
for rx, ry, c in ((250, 85, '#d84a8a'), (222, 70, '#f28c28'), (194, 56, '#f6c744'), (166, 43, '#5fae4a'), (138, 31, '#4aa3df'), (110, 20, '#8a4fb3'), (80, 11, '#d84a8a')):
    b += f'<ellipse cx="400" cy="400" rx="{rx}" ry="{ry}" fill="{c}" fill-opacity=".85" transform="rotate(-8 400 400)"/>'
put('sci.light.colour.L3', 'spot.4', b)

# ---- stove: blue flame ring (view from above)
b = rect(0, 0, 800, 600, '#c3c9d4', 0) + rect(60, 60, 680, 480, STEEL, 5, 20) + ln(80, 130, 720, 130, W, 3)
b += circ(400, 320, 190, '#2b2f45', 5) + circ(400, 320, 128, '#3b4060', 4)
for i in range(16):
    a = i * math.pi / 8; x, y = 400 + math.cos(a) * 128, 320 + math.sin(a) * 128
    b += grp(f'<path d="M0,-34 C14,-12 14,2 0,8 C-14,2 -14,-12 0,-34z" fill="#4aa3df" stroke="{INK}" stroke-width="2.5"/><path d="M0,-16 C6,-6 6,0 0,2 C-6,0 -6,-6 0,-16z" fill="#bfe6ff"/>', x, y, 1, math.degrees(a) + 90)
b += circ(400, 320, 62, '#3b4060', 4) + circ(400, 320, 38, '#2b2f45', 4)
put('sci.chemistry.bonds.L3', 'spot.4', b)

# ---- flight p1.1: table with five rows for five days
b = notebook(40, 70, 720, 470)
tb, c = table(80, 105, [100, 110, 140, 150, 140], 70, 6, None)
b += tb
for k, h in enumerate(('Day', 'Time', 'Weather', 'Birds seen', 'Flaps/glides')): b += table_text(c, 0, k, h, 20, 700)
for r in range(1, 6): b += table_text(c, r, 0, f'Day {r}', 21)
put('sci.forces.flight.L5', 'setup.p1.1', b + title('A row for each day'))

import random
def ghost(s, col): return s.replace(f'stroke="{INK}"', f'stroke="{col}"')
# ---- sorting-materials spot.5: grain tossed in a flat basket (a winnowing tray)
b = rect(0, 0, 800, 600, '#e9dcb8', 0) + rect(0, 470, 800, 130, '#d8c291', 0) + ln(0, 470, 800, 470, INK, 4)
tray = f'<path d="M-230,0 L230,0 L190,60 L-190,60 Z" fill="#d9ae5f" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(0, 0, 230, 32, '#e6c37a', 5)
tray += ''.join(ghost(pth(f'M{x},-22 q{-8 if x < 0 else 8},40 0,76', 'none', 2.5), '#a87a35') for x in range(-150, 160, 50))
b += grp(tray, 330, 400, 1, -8)
rnd = random.Random(7)
for i in range(46):
    x = 190 + rnd.random() * 280; y = 360 - rnd.random() * 220
    b += elp(x, y, 7, 4, '#d9a83a', 2.5, rnd.randint(0, 150))
for i in range(12):
    x = 480 + rnd.random() * 150; y = 250 + rnd.random() * 100
    b += grp(f'<path d="M0,0 q10,-8 18,0 q-8,8 -18,0z" fill="#f3ead2" stroke="{INK}" stroke-width="2"/>', x, y, 1, rnd.randint(-30, 30))
for y in (230, 280, 330): b += ghost(pth(f'M520,{y} q60,-14 120,0 t110,0', 'none', 3), '#7a8296')
b += txt(640, 195, 'light husk drifts away', 22) + txt(330, 540, 'heavy grain falls back into the tray', 22)
put('sci.materials.sorting-materials.L3', 'spot.5', b)

# ---- spinning spot.3: potter's wheel and a spinning top
b = rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 470, 800, 130, '#d8c9a8', 0) + ln(0, 470, 800, 470, INK, 4)
wheel = rect(-12, -80, 24, 80, '#8f97a8', 4) + rect(-110, 0, 220, 34, '#8f97a8', 5, 6) + elp(0, -88, 110, 20, '#c3c9d4', 5) + rect(-60, -150, 120, 62, '#b9704a', 4, 14)
b += grp(wheel, 200, 430, 1.1, 0)
b += pth('M90,285 q110,-40 220,0', 'none', 5, 'marker-end="url(#a)"')
top = poly([(-50, -60), (50, -60), (0, 30)], '#e8593b', 5) + elp(0, -60, 50, 12, '#f28c28', 5) + rect(-6, -118, 12, 58, '#8a4fb3', 4, 4) + ln(-30, -52, -8, 14, W, 4)
b += grp(top, 600, 440, 1.4, 0)
b += pth('M510,290 q90,-36 180,0', 'none', 5, 'marker-end="url(#a)"')
b += txt(200, 535, "potter's wheel", 24) + txt(600, 535, 'spinning top', 24)
put('sci.motion.spinning.L5', 'spot.3', b)

# ---- stretching-springs spot.1: cycle seat with coiled springs
def coil(cx, y0, n, A, gap, w=7, col='#6b7388'):
    return ''.join(ghost(pth(f'M{cx-A},{y0+i*gap} q{A},{gap*1.3} {2*A},{-gap*0.1}', 'none', w), col) for i in range(n))
b = rect(0, 0, 800, 600, '#e8eef7', 0)
b += rect(380, 440, 40, 130, STEEL, 5, 4) + rect(190, 400, 420, 18, '#6b7388', 5, 8) + ln(210, 408, 590, 408, W, 3)
for cx in (260, 540): b += coil(cx, 290, 5, 34, 22, 9) + coil(cx, 290, 5, 34, 22, 3, '#c3c9d4')
b += rect(220, 380, 80, 14, '#6b7388', 3, 5) + rect(500, 380, 80, 14, '#6b7388', 3, 5)
seat = f'<path d="M-300,0 C-300,-40 -150,-30 0,-34 C120,-36 230,-70 280,-20 C300,20 270,30 200,30 L-260,30 C-290,30 -300,20 -300,0Z" fill="#2b2f45" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ghost(pth('M-250,-6 C-120,-12 40,-16 150,-30', 'none', 3), '#6a6f8a')
b += grp(seat, 400, 280, 1, 0)
b += txt(400, 580, 'springs under the seat', 22) if False else ''
put('sci.forces.stretching-springs.L3', 'spot.1', b)

# ---- electromagnets spot.4: a metro train arriving at a platform
b = rect(0, 0, 800, 600, '#cfe6f7', 0) + rect(0, 380, 800, 220, '#9aa0b4', 0) + rect(0, 380, 800, 40, '#d9dce6', 4) + rect(0, 380, 800, 10, '#f6c744', 0)
cars = rect(40, 170, 720, 190, '#e6ebf2', 5, 26) + rect(40, 250, 720, 24, '#4aa3df', 0)
for i in range(4):
    x = 90 + i * 170
    cars += rect(x, 195, 80, 70, '#7fb7e6', 4, 6) + rect(x + 94, 195, 60, 140, '#c3d8ee', 4, 4) + ln(x + 124, 195, x + 124, 335, INK, 3)
cars += poly([(700, 170), (760, 200), (760, 340), (700, 360)], '#d0d6e2', 5)
b += cars + rect(60, 360, 700, 18, '#4a4f60', 4) + ''.join(circ(x, 372, 14, '#2b2f45', 4) for x in (130, 250, 560, 680))
for x in (180, 440, 700): b += rect(x - 10, 60, 20, 320, '#c3c9d4', 4) if False else ''
b += rect(0, 60, 800, 24, '#9aa0b4', 4) + ''.join(rect(x, 84, 14, 80, '#c3c9d4', 3) for x in (100, 330, 560)) 
b += rect(0, 420, 800, 12, '#4a4f60', 0) + ''.join(ln(x, 432, x, 460, INK, 3) for x in range(0, 800, 40)) + rect(0, 520, 800, 14, '#6f7488', 0) + rect(0, 560, 800, 14, '#6f7488', 0)
put('sci.magnets.electromagnets.L5', 'spot.4', b)

# ---- electromagnets spot.5: a label with 30 W circled
b = rect(0, 0, 800, 600, '#d8c9a8', 0) + grp(rect(-290, -190, 580, 380, '#fffdf5', 5, 16) + rect(-290, -190, 580, 70, '#4aa3df', 5, 16), 400, 305, 1, -3)
lab = ''.join(rect(-250, y, w, 16, '#d9dce6', 0, 8) for y, w in ((-80, 300), (-40, 400), (60, 340), (100, 220)))
lab += tx(-185, 3, 'Power', 30, a='start', w=700) + tx(-30, 10, '30 W', 56, a='start', w=800) + elp(60, 3, 105, 50, 'none', 7).replace(f'stroke="{INK}"', f'stroke="{RED}"')
lab += tx(-250, -157, 'RATING LABEL', 26, W, 'start', 800)
b += grp(lab, 400, 305, 1, -3)
put('sci.magnets.electromagnets.L5', 'spot.5', b)

# ---- sorting-materials spot.2: pigeonholes with parcels and letters
def envelope(x, y, w=70, h=46, col='#fffdf5'):
    return rect(x, y, w, h, col, 3, 3) + pth(f'M{x},{y} L{x+w/2},{y+h*.58} L{x+w},{y}', 'none', 3)
def parcel(x, y, w=80, h=64):
    return rect(x, y, w, h, '#c79a5e', 3.5, 4) + ln(x + w / 2, y, x + w / 2, y + h, '#8a5a34', 4) + ln(x, y + h / 2, x + w, y + h / 2, '#8a5a34', 4)
b = rect(0, 0, 800, 600, '#e8dcc0', 0) + rect(60, 70, 680, 480, '#a9743c', 6, 6)
cw, ch = 150, 140
for r in range(3):
    for c_ in range(4):
        x, y = 80 + c_ * 165, 90 + r * 154
        b += rect(x, y, cw, ch, '#7a5028', 4)
        item = {(0, 0): 'e', (0, 2): 'p', (0, 3): 'e', (1, 1): 'p', (1, 2): 'e', (1, 3): 'p', (2, 0): 'p', (2, 2): 'e', (2, 3): 'e'}.get((r, c_))
        if item == 'e': b += envelope(x + 40, y + 78, 72, 48) + envelope(x + 24, y + 56, 72, 48, '#e6f0fb')
        elif item == 'p': b += parcel(x + 34, y + 62)
put('sci.materials.sorting-materials.L3', 'spot.2', b)

# ---- sorting-materials spot.8: library shelves with coloured labels
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(40, 40, 720, 530, '#b27a47', 6)
cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#8a4fb3', '#f28c28', '#2a9d9d', '#d84a8a']
for r in range(3):
    y = 70 + r * 170
    b += rect(60, y, 680, 150, '#8f5d30', 4)
    x = 70; rnd = random.Random(r + 3); k = 0
    while x < 660:
        w = rnd.randint(18, 34); h = rnd.randint(95, 135)
        b += rect(x, y + 150 - 8 - h, w, h, cols[(k + r * 3) % 8], 3, 2) + ln(x + w / 2, y + 150 - 8 - h + 14, x + w / 2, y + 150 - 8 - h + 40, W, 3)
        x += w + 2; k += 1
    b += rect(60, y + 142, 680, 14, '#c58f58', 4) + rect(690, y + 20, 40, 90, cols[[0, 3, 1][r]], 4, 4) + ln(700, y + 42, 720, y + 42, W, 4) + ln(700, y + 60, 720, y + 60, W, 4)
put('sci.materials.sorting-materials.L3', 'spot.8', b)

# ---- entropy a3.0: five slips numbered 1 to 5 in a bowl
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(0, 460, 800, 140, '#c9a06a', 0) + ln(0, 460, 800, 460, INK, 4)
for i, (x, r) in enumerate(((190, -24), (290, -12), (400, 0), (510, 12), (610, 24))):
    b += grp(rect(-46, -110, 92, 150, PAPER, 4, 4) + tx(0, -40, str(i + 1), 66, w=800), x, 300, 1, r)
bowl = f'<path d="M110,330 a290,26 0 0 0 580,0 C690,470 580,540 400,540 C220,540 110,470 110,330Z" fill="{STEEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ln(160, 390, 200, 450, W, 7)
b += bowl + pth('M110,330 a290,26 0 0 1 580,0', 'none', 5)
put('sci.order-chaos.entropy.L4', 'setup.a3.0', b + title('Five slips in a bowl'))

# ---- plants inside spot.7: stacked jute sacks
def sack(x, y, w=190, h=120, col='#c9a066'):
    s_ = rect(x, y, w, h, col, 4.5, 26) + ''.join(ghost(pth(f'M{x+14},{y+yy} q{(w-28)/2},8 {w-28},0', 'none', 2.5), '#8a6a3a') for yy in (30, 60, 90))
    s_ += pth(f'M{x+w*.3},{y+4} q{w*.2},-18 {w*.4},0', 'none', 5) + ln(x + w * .35, y + 10, x + w * .65, y + 10, '#8a6a3a', 3)
    return s_
b = rect(0, 0, 800, 600, '#ece3c8', 0) + rect(0, 500, 800, 100, '#c9b48a', 0) + ln(0, 500, 800, 500, INK, 4)
for x in (110, 305, 500): b += sack(x, 380)
for x in (205, 400): b += sack(x, 262)
b += sack(302, 144)
put('sci.plants.inside-plants.L5', 'spot.7', b)

# ---- animals spot.8: an aquarium with a bubbling air stone
b = rect(0, 0, 800, 600, '#e8eef7', 0) + rect(60, 150, 620, 380, '#8cc8ec', 6, 8) + rect(60, 150, 620, 56, '#cfe9f8', 0)
b += rect(60, 470, 620, 60, '#c7b08a', 5) + ''.join(circ(80 + (i * 37) % 580, 485 + (i * 13) % 35, 6, c_, 2) for i, c_ in enumerate(['#a07850', '#d8c9a8', '#8a6a3a', '#e8dcc0'] * 6))
b += ln(60, 206, 680, 206, '#ffffff', 3, '14 10') + rect(40, 140, 660, 20, '#c3c9d4', 5, 6)
b += rect(240, 440, 70, 36, '#9aa0b4', 4, 12) + ''.join(ln(250 + i * 12, 448, 250 + i * 12, 468, W, 2) for i in range(5)) + rect(260, 432, 30, 12, '#6b7388', 3)
tube = pth('M275,442 L112,442 L112,134', 'none', 8)
b += tube + rect(60, 60, 130, 76, '#4a4f60', 5, 10) + circ(92, 98, 12, '#f6c744', 3) + ln(120, 88, 170, 88, W, 4) + ln(120, 108, 170, 108, W, 4)
for i, (x, y, r) in enumerate(((270, 410, 9), (284, 370, 12), (266, 330, 8), (290, 290, 14), (272, 252, 10), (294, 222, 7), (262, 190, 9), (252, 410, 6))):
    b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity=".75" stroke="{INK}" stroke-width="3"/>'
b += txt(215, 560, 'air stone', 22) + txt(430, 575, 'air pump', 22) if False else ''
b += txt(400, 505, 'air stone', 22) + arrowl([(350, 505), (318, 482)], INK, 4) + txt(340, 100, 'air pump', 22) + arrowl([(280, 100), (200, 100)], INK, 4)
put('sci.animals.animal-bodies.L3', 'spot.8', b)

# ---- kitchen-science spot.1: a jar of mango pickle with oil on top
def jar(x, y, w, h, fill='#eaf5fb', lid='#c0584a'):
    return rect(x + w * .08, y - 22, w * .84, 26, lid, 5, 5) + f'<path d="M{x+w*.12},{y+4} C{x},{y+14} {x},{y+30} {x},{y+50} L{x},{y+h-18} Q{x},{y+h} {x+18},{y+h} L{x+w-18},{y+h} Q{x+w},{y+h} {x+w},{y+h-18} L{x+w},{y+50} C{x+w},{y+30} {x+w},{y+14} {x+w*.88},{y+4}Z" fill="{fill}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(0, 480, 800, 120, '#c9a06a', 0) + ln(0, 480, 800, 480, INK, 4)
b += jar(250, 120, 300, 360)
b = b.replace('fill="#eaf5fb"', 'fill="#d98a3a"', 1) if False else b
rnd = random.Random(2)
jb = f'<clipPath id="jc"><rect x="251" y="190" width="298" height="286"/></clipPath><g clip-path="url(#jc)">' + rect(250, 190, 300, 300, '#b8421e', 0)
jb += ''.join(f'<ellipse cx="{300+(i*53)%210}" cy="{300+(i*47)%150}" rx="34" ry="22" fill="{["#e8a43a","#d6781e","#f0b84a"][i%3]}" stroke="{INK}" stroke-width="3" transform="rotate({i*37%90-45} {300+(i*53)%210} {300+(i*47)%150})"/>' for i in range(9))
jb += '</g>' + rect(250, 150, 300, 40, '#f6dd7a', 0).replace('<rect', '<rect fill-opacity=".85"') + ln(252, 190, 548, 190, INK, 3)
b += jb
b += jar(250, 120, 300, 360, 'none').replace('fill="none"', 'fill="none"') if False else ''
b += pth('M262,230 L262,410', 'none', 8).replace(f'stroke="{INK}"', 'stroke="#ffffff" stroke-opacity=".6"')
b += txt(640, 175, 'oil on top', 24, a='start') + arrowl([(630, 172), (556, 170)], INK, 4)
put('sci.changes.kitchen-science.L5', 'spot.1', b)

# ---- kitchen-science a2.1: a spoonful of curd going into one jar
def jar2(x, label, curd=False):
    b = jar(x, 250, 200, 250, '#f4fbff') if False else ''
    body = jar(x, 250, 200, 250, '#f4fbff')
    water = f'<clipPath id="c{label}"><rect x="{x+2}" y="300" width="196" height="198"/></clipPath><g clip-path="url(#c{label})">' + rect(x, 360, 200, 140, '#8cc8ec', 0) + rect(x, 300, 200, 60, '#f6dd7a', 0) + '</g>'
    return body.replace('</path>', '</path>') + water + ln(x + 2, 360, x + 198, 360, INK, 2.5, '8 6') + tx(x + 100, 545, label, 34, w=800)
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(0, 500, 800, 100, '#c9a06a', 0) + ln(0, 500, 800, 500, INK, 4)
b = b.replace(rect(0, 500, 800, 100, '#c9a06a', 0), '')
b += jar2(130, 'A') + jar2(470, 'B')
b += ghost(pth('M130,360 L330,360', 'none', 0), INK)
spoon = rect(-10, -4, 200, 8, '#c3c9d4', 3, 4) + f'<ellipse cx="-24" cy="0" rx="34" ry="22" fill="#c3c9d4" stroke="{INK}" stroke-width="4"/><ellipse cx="-24" cy="-3" rx="26" ry="14" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>'
b += grp(spoon, 590, 171, 1.2, -35)
b += f'<path d="M548,172 q22,-26 46,-4 q-6,10 -46,4z" fill="#ffffff" stroke="{INK}" stroke-width="3"/>' + f'<path d="M566,208 q-8,12 0,20 q8,-8 0,-20z" fill="#ffffff" stroke="{INK}" stroke-width="3"/>'
b += txt(440, 140, 'curd', 26) + arrowl([(480, 148), (532, 170)], INK, 4)
put('sci.changes.kitchen-science.L5', 'setup.a2.1', b + title('One spoon of curd goes into jar B'))

# ---- card rows: four-forces g1.2 score sheet + tricky pile; molecules g1.1; doppler g1.1
def slip(x, y, w, h, lines, size=22, col=PAPER, rot=0, w_=800):
    n = len(lines); t = ''.join(tx(0, (i - (n - 1) / 2) * (size + 6), s_, size, w=w_) for i, s_ in enumerate(lines))
    return grp(rect(-w / 2, -h / 2, w, h, col, 4, 6) + t, x, y, 1, rot)
b = rect(0, 0, 800, 600, '#c9a06a', 0)
sheet = rect(-190, -230, 380, 460, PAPER, 5, 8) + tx(0, -190, 'Score sheet', 30, w=800) + ln(-170, -160, 170, -160, INK, 3)
for i in range(7): sheet += ln(-170, -110 + i * 52, 170, -110 + i * 52, '#9fb4d8', 2.5)
sheet += ln(0, -160, 0, 220, INK, 3)
b += grp(sheet, 230, 310, 1, -3)
pile = ''.join(grp(rect(-80, -110, 160, 220, '#f6c744', 4, 10) + rect(-62, -92, 124, 184, '#fff6e0', 2.5, 6), 590 + i * 4, 290 + i * -3, 1, -6 + i * 5) for i in range(5))
pile += grp(rect(-80, -110, 160, 220, '#f6c744', 4, 10) + tx(0, -10, '?', 90, w=800), 592, 276, 1, 4)
b += pile + txt(590, 450, 'tricky pile', 28)
put('sci.forces.four-forces.L5', 'setup.g1.2', b + title('A score sheet and a tricky pile'))

b = rect(0, 0, 800, 600, '#c9a06a', 0) + rect(0, 150, 800, 300, '#d9b27a', 0)
labs = (('Carbo-', 'hydrate'), ('Lipid',), ('Protein',), ('Nucleic', 'acid'), ('Joined',))
cl = ('#f6c744', '#f28c28', '#e8593b', '#8a4fb3', '#4aa3df')
for i, l in enumerate(labs): b += slip(80 + i * 160, 300, 140, 120, l, 25, cl[i], (-2, 3, -3, 2, -1)[i])
put('sci.life-chemistry.molecules-of-life.L5', 'setup.g1.1', b + title('Five labels in a row'))

b = rect(0, 0, 800, 600, '#c9a06a', 0) + rect(0, 150, 800, 300, '#d9b27a', 0)
labs = (('Higher',), ('Lower',), ('Same',), ('Pile-up', 'or cone'))
for i, l in enumerate(labs): b += slip(110 + i * 193, 300, 165, 130, l, 30, ('#f6c744', '#4aa3df', '#5fae4a', '#e8593b')[i], (-2, 3, -3, 2)[i])
put('sci.sound.doppler-and-shock.L5', 'setup.g1.1', b + title('Four labels in a row'))

# ---- soil a2.0: a pile of paper slips with crop names
crops = 'rice wheat ragi tur cotton jute groundnut mustard tea coffee rubber coconut mango banana tomato marigold'.split()
b = rect(0, 0, 800, 600, '#c9a06a', 0)
rnd = random.Random(11)
for i, cname in enumerate(crops):
    r, c_ = divmod(i, 4)
    b += slip(130 + c_ * 180 + rnd.randint(-14, 14), 120 + r * 110 + rnd.randint(-8, 8), 150, 80, (cname,), 26, PAPER, rnd.randint(-9, 9), 700)
put('sci.planet-earth.soil-and-crops.L5', 'setup.a2.0', b + title('One crop on each slip'))

# ---- soil spot.5: a row of clay lamps drying on a shelf
def diya(x, y, s=1, col='#c8693c'):
    return grp(f'<path d="M-52,-18 L-72,-34 L-60,-10 C-52,14 -26,26 0,26 C26,26 52,14 56,-18Z" fill="{col}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + elp(2, -18, 54, 10, '#a8522c', 4) + ln(-30, 0, -14, 14, '#e8a07a', 4), x, y, s)
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(0, 0, 800, 600, '#e6d6b8', 0)
for y in (250, 450):
    b += rect(40, y, 720, 22, '#9a6b3a', 5) + rect(70, y + 22, 18, 60, '#7a5028', 3) + rect(712, y + 22, 18, 60, '#7a5028', 3)
    for i in range(6): b += diya(125 + i * 110, y - 26, 1.0, '#c8693c' if (i + y) % 2 else '#d7824f')
put('sci.planet-earth.soil-and-crops.L5', 'spot.5', b + rect(0, 0, 800, 0, 'none', 0))

# ---- moon-phases spot.3: a big orange Moon behind a water tank
b = rect(0, 0, 800, 600, '#1f2a5c', 0) + ''.join(circ(x, y, r, '#fff6e0', 0) for x, y, r in ((60, 70, 3), (150, 150, 2.5), (700, 80, 3), (620, 200, 2), (230, 50, 2), (740, 260, 3), (90, 290, 2)))
b += circ(400, 260, 150, '#f28c28', 0) + circ(360, 220, 18, '#e8772a', 0) + circ(445, 300, 24, '#e8772a', 0) + circ(420, 205, 12, '#e8772a', 0) + circ(350, 300, 14, '#e8772a', 0)
b += rect(0, 480, 800, 120, '#0f1530', 0) + rect(0, 468, 800, 22, '#2b2f45', 4)
b += rect(280, 420, 20, 50, '#0f1530', 3, 0).replace(f'stroke="{INK}"', 'stroke="#0f1530"') + rect(500, 420, 20, 50, '#0f1530', 3, 0)
tank = rect(300, 305, 200, 120, '#14193a', 4, 16) + rect(380, 288, 40, 20, '#14193a', 4, 6) + ''.join(ln(300, y, 500, y, '#2b3263', 2.5) for y in (340, 375, 400))
b += ghost(tank, '#0a0e24') + ln(280, 425, 520, 425, '#0a0e24', 8)
put('sci.sky.moon-phases.L3', 'spot.3', b)

# ---- tables
def sheet_table(uid, key, head, colw, heads, rows, rowh=62, size=21, ttl=None, first_col=True, x=None):
    n = len(rows) + 1; w = sum(colw); x0 = (800 - w) / 2 if x is None else x
    h = n * rowh; y0 = 300 - h / 2 + 10
    b = notebook(x0 - 40, y0 - 40, w + 80, h + 80)
    tb, c = table(x0, y0, colw, rowh, n, None); b += tb
    for k, hh in enumerate(heads): b += table_text(c, 0, k, hh, size, 700)
    for r, row in enumerate(rows, 1):
        for k, v in enumerate(row):
            if v: b += table_text(c, r, k, v, size, 600)
    put(uid, key, b + title(ttl))
    return c
sheet_table('sci.states.liquids-up-close.L5', 'setup.p1.2', None, [230, 160, 160], ['Recipe', 'Day 1', 'Day 3'], [('Recipe 1', '', ''), ('Recipe 2', '', ''), ('Recipe 3', '', '')], 80, 26, 'How long the bubbles last')
sheet_table('sci.energy.transfers.L5', 'setup.p1.1', None, [250, 150, 180], ['Appliance', 'Watts', 'Hours a day'], [(n_, '', '') for n_ in ('Fan', 'Light', 'TV', 'Fridge', 'Mixer', 'Phone charger')], 58, 22, 'Hours each appliance runs')

# antimatter: a page of ten drawings in two columns
b = notebook(40, 70, 720, 470)
for k, (hh, col) in enumerate((('Same in the mirror', '#dff1e0'), ('Different in the mirror', '#fbe2d8'))):
    x0 = 70 + k * 340
    b += rect(x0, 100, 320, 50, col, 3.5, 6) + tx(x0 + 160, 125, hh, 22, w=700)
    for i in range(5): b += rect(x0 + 10 + (i % 2) * 150, 165 + (i // 2) * 118 if i < 4 else 165 + 2 * 118, 145, 106, '#ffffff', 3, 6)
b = b.replace('', '')
put('sci.the-very-small.antimatter.L5', 'setup.p1.2', b + title('Ten drawings in two columns'))

# saving water a2.1: newspaper table of rainfall by city
b = rect(60, 80, 680, 470, '#ece6d4', 4, 4) + rect(90, 105, 620, 50, '#c3bfae', 0) + tx(400, 130, 'THE DAILY NEWS', 30, w=800)
b += ''.join(rect(90, 170 + i * 12, 620, 5, '#bdb7a3', 0) for i in range(2))
tb, c = table(160, 215, [250, 240], 52, 6, None); b += tb
b += table_text(c, 0, 0, 'City', 22, 700) + table_text(c, 0, 1, 'Rain in a year (mm)', 21, 700)
for r in range(1, 6):
    b += rect(c(r, 0)[0] - 100, c(r, 0)[1] - 6, 200, 12, '#c3bfae', 0, 6) + rect(c(r, 1)[0] - 60, c(r, 1)[1] - 6, 120, 12, '#c3bfae', 0, 6)
b += elp(*c(3, 0), 120, 28, 'none', 6).replace(f'stroke="{INK}"', f'stroke="{RED}"') + tx(c(3, 0)[0] - 150, c(3, 0)[1], 'your city', 22, RED, 'end', 800)
b += arrowl([(c(3, 0)[0] + 110, c(3, 0)[1]), (c(3, 1)[0] - 60, c(3, 1)[1])], RED, 4)
put('sci.water.saving-water.L5', 'setup.a2.1', b + title('Look up the yearly rain'))

# ---- saving-water p1.0: a labelled bucket in a kitchen corner
b = rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 440, 800, 160, '#d8c9a8', 0) + rect(400, 0, 400, 440, '#ebdcb8', 0) + ln(400, 0, 400, 440, INK, 4) + ln(0, 440, 800, 440, INK, 4)
bucket = f'<path d="M-110,-150 L110,-150 L85,130 L-85,130Z" fill="#4aa3df" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(0, -150, 110, 18, '#8cc8ec', 5) + pth('M-110,-150 C-90,-290 90,-290 110,-150', 'none', 5) + ln(-70, -110, -55, 90, W, 6)
b += grp(bucket, 400, 420, 1, 0)
b += rect(250, 190, 300, 110, PAPER, 4, 6) + tx(400, 225, 'reuse bucket,', 30, w=800) + tx(400, 268, 'not for drinking', 28, w=700)
b += ln(400, 300, 400, 318, INK, 3)
put('sci.water.saving-water.L5', 'setup.p1.0', b)
b = out.pop('sci.water.saving-water.L5__setup.p1.0')  # redrawn below with a better layout
b = rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 460, 800, 140, '#d8c9a8', 0) + rect(420, 0, 380, 460, '#ebdcb8', 0) + ln(420, 0, 420, 460, INK, 4) + ln(0, 460, 800, 460, INK, 4)
bucket = f'<path d="M-110,-150 L110,-150 L85,130 L-85,130Z" fill="#4aa3df" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(0, -150, 110, 18, '#8cc8ec', 5) + pth('M-110,-150 C-90,-250 90,-250 110,-150', 'none', 5) + ln(-70, -110, -55, 90, W, 6)
b += grp(bucket, 280, 410, 1, 0) + grp(rect(-100, -34, 200, 68, PAPER, 4, 6) + tx(0, -10, 'reuse bucket,', 22, w=800) + tx(0, 16, 'not for drinking', 21, w=700), 280, 420, 1, 0)
put('sci.water.saving-water.L5', 'setup.p1.0', b + title('The reuse bucket'))

# ---- water spot.3: a blue water tanker truck with a hose
b = rect(0, 0, 800, 600, '#cfe6f7', 0) + rect(0, 440, 800, 160, '#8a8f9c', 0) + ln(0, 440, 800, 440, INK, 4) + ''.join(ln(x, 520, x + 60, 520, '#e8e4d0', 8) for x in range(20, 800, 140))
b += rect(60, 320, 640, 50, '#4a4f60', 5, 6) + f'<rect x="170" y="180" width="480" height="170" rx="85" fill="#2f7fd0" stroke="{INK}" stroke-width="5"/>' + ln(220, 215, 600, 215, '#7fb7e6', 8) + rect(380, 160, 50, 26, '#4a4f60', 4, 5)
b += poly([(70, 230), (170, 230), (190, 290), (190, 350), (70, 350)], '#e8593b', 5) + poly([(88, 245), (150, 245), (170, 290), (88, 290)], '#bfe3f5', 3.5)
for x in (130, 440, 560): b += circ(x, 380, 38, '#2b2f45', 5) + circ(x, 380, 16, '#c3c9d4', 3)
b += rect(650, 290, 22, 30, '#4a4f60', 3) + pth('M670,305 C720,300 740,340 700,395 C690,420 740,430 760,440', 'none', 10) + pth('M670,305 C720,300 740,340 700,395 C690,420 740,430 760,440', 'none', 4).replace(f'stroke="{INK}"', 'stroke="#2b2f45"')
b += ''.join(f'<path d="M{760+i*6},{440+i} q4,18 0,30" fill="none" stroke="#2f7fd0" stroke-width="5" stroke-linecap="round"/>' for i in range(2))
put('sci.water.water-sources-and-uses.L3', 'spot.3', b)

# ---- ice ages spot.3: a large lone boulder on a grassy hill
b = rect(0, 0, 800, 600, '#cfe6f7', 0) + circ(640, 120, 50, '#ffd84a', 0) + '<path d="M-20,430 C150,300 360,260 520,330 C640,380 720,400 820,380 L820,620 L-20,620Z" fill="#7cc65c" stroke="#1f2440" stroke-width="5"/>'
b += '<path d="M-20,540 C200,470 400,470 820,520 L820,620 L-20,620Z" fill="#5aa545"/>'
boulder = f'<path d="M-120,70 C-150,10 -110,-70 -40,-95 C20,-120 100,-90 130,-30 C160,20 140,70 110,80Z" fill="#9aa0b4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ghost(pth('M-60,-60 C-20,-80 40,-70 80,-40 M-90,10 C-60,20 -20,10 0,30 M50,20 C70,10 100,20 115,40', 'none', 3), '#6b7388') + pth('M-100,-10 C-90,-50 -50,-80 -10,-90', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#d9dce6"')
b += grp(boulder, 400, 330, 1.0, 0)
for x, y in ((180, 400), (250, 380), (560, 400), (640, 420), (120, 470), (700, 470)): b += ghost(pth(f'M{x},{y} l-6,-20 M{x},{y} l2,-26 M{x},{y} l9,-20', 'none', 4), '#3d8a3a')
put('sci.weather.ice-ages.L5', 'spot.3', b)

# ---- cells spot.1: a clay pot of curd with a spoon
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(0, 460, 800, 140, '#c9a06a', 0) + ln(0, 460, 800, 460, INK, 4)
pot = f'<path d="M-160,-110 C-180,-10 -130,100 0,110 C130,100 180,-10 160,-110Z" fill="#c8693c" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ghost(pth('M-150,-60 C-100,-40 100,-40 150,-60 M-130,10 C-90,30 90,30 130,10', 'none', 3), '#8a3e1c')
b += grp(elp(0, 112, 90, 14, '#8a3e1c', 4) + pot + elp(0, -110, 160, 30, '#a8522c', 5) + elp(0, -112, 140, 22, '#fffdf5', 3.5) + ghost(pth('M-60,-116 q40,10 100,-4', 'none', 3), '#d9dce6'), 360, 340, 1, 0)
spoon = rect(0, -5, 260, 10, '#c3c9d4', 3.5, 4) + elp(-26, 0, 38, 24, '#c3c9d4', 4)
b += grp(spoon, 400, 250, 1, -52) + f'<path d="M335,240 q22,-24 52,-6 q-4,12 -52,6z" fill="#ffffff" stroke="{INK}" stroke-width="3"/>' if False else ''
b += grp(f'<g>{rect(0, -5, 260, 10, "#c3c9d4", 3.5, 4)}{elp(-26, 0, 38, 24, "#c3c9d4", 4)}</g>', 400, 300, 1, -45)
put('sci.what-is-life.cells.L3', 'spot.1', b)

# ---- chips packets (air spot.7, kinds-of-reactions spot.7)
def packet(x, y, col, col2, rot=0, s=1):
    body = f'<path d="M-130,-170 C-150,-60 -150,60 -130,170 C-60,190 60,190 130,170 C150,60 150,-60 130,-170 C60,-190 -60,-190 -130,-170Z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    body += rect(-132, -172, 264, 26, col2, 4, 4) + rect(-132, 148, 264, 26, col2, 4, 4)
    body += ''.join(ln(-124 + i * 12, -170, -124 + i * 12, -148, INK, 2) + ln(-124 + i * 12, 150, -124 + i * 12, 172, INK, 2) for i in range(21))
    body += circ(0, -10, 70, '#fff6e0', 4) + elp(-10, -14, 40, 24, '#e8c24a', 3, -20) + elp(14, 6, 34, 20, '#f2d36a', 3, 25) + ghost(pth('M-110,-110 C-120,-30 -120,40 -110,100', 'none', 7), '#ffffff')
    return grp(body, x, y, s, rot)
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(40, 460, 720, 26, '#9a6b3a', 5) + rect(60, 486, 20, 80, '#7a5028', 4) + rect(720, 486, 20, 80, '#7a5028', 4)
b += packet(400, 290, '#e8593b', '#c8472b', 0, .9) + packet(210, 330, '#4aa3df', '#2f82bd', -6, .7) + packet(600, 330, '#f6c744', '#d8a82a', 6, .7)
put('sci.air.air-around-us.L3', 'spot.7', b)
b = rect(0, 0, 800, 600, '#e8eef7', 0) + rect(0, 470, 800, 130, '#c9a06a', 0) + ln(0, 470, 800, 470, INK, 4)
b += packet(400, 290, '#4a9a5a', '#2f7a42', 0, .95)
b += arrowl([(640, 290), (560, 290)], INK, 5) + tx(700, 290, 'puffed up', 24, a='middle') if False else txt(620, 260, 'puffed-up bag', 26, a='start') + arrowl([(610, 258), (545, 230)], INK, 4)
put('sci.chemistry.kinds-of-reactions.L5', 'spot.7', b)

# ---- body-parts spot.5: a small fine-toothed comb on a counter
b = rect(0, 0, 800, 600, '#e8dcc0', 0) + rect(0, 380, 800, 220, '#c9a06a', 0) + ln(0, 380, 800, 380, INK, 4)
comb = f'<path d="M-250,-30 L250,-30 L250,6 L-250,6Z" fill="#f28c28" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ''.join(rect(-246 + i * 8.2, 6, 4.5, 56, '#f28c28', 2, 1) for i in range(60)) + ln(-230, -16, 230, -16, '#ffd29a', 5)
b += grp(comb, 400, 410, 1.15, -6)
put('sci.body.body-parts.L3', 'spot.5', b)

# ---- reversible spot.3: a bowl of risen batter full of bubbles
b = rect(0, 0, 800, 600, '#efe3cc', 0) + rect(0, 440, 800, 160, '#c9a06a', 0) + ln(0, 440, 800, 440, INK, 4)
b += f'<path d="M110,290 C110,420 210,470 400,470 C590,470 690,420 690,290Z" fill="#c3c9d4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M135,250 C135,200 230,170 400,170 C570,170 665,200 665,250 L665,290 L135,290Z" fill="#f3e6c8" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += pth('M110,290 a290,26 0 0 0 580,0', 'none', 5) 
rnd = random.Random(5)
for i in range(30):
    x = 190 + rnd.random() * 420; y = 195 + rnd.random() * 70; r = 6 + rnd.random() * 14
    b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#fffaf0" stroke="{INK}" stroke-width="3"/>' + ln(x - r * .4, y - r * .3, x - r * .1, y - r * .6, '#ffffff', 2)
b += f'<path d="M110,290 C110,420 210,470 400,470 C590,470 690,420 690,290 a290,26 0 0 1 -580,0Z" fill="#c3c9d4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ln(150, 330, 190, 410, W, 7)
put('sci.changes.reversible-and-irreversible.L5', 'spot.3', b)

# ---- magnetic-materials spot.0: a fridge covered in colourful magnets
b = rect(0, 0, 800, 600, '#e8dcc0', 0) + rect(240, 20, 320, 570, '#eef3f8', 6, 18) + ln(240, 210, 560, 210, INK, 5) + rect(262, 90, 14, 90, '#c3c9d4', 3, 6) + rect(262, 250, 14, 130, '#c3c9d4', 3, 6)
def star(x, y, r, col):
    ps = [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return poly(ps, col, 3.5)
def heart(x, y, s, col): return grp(f'<path d="M0,26 C-34,0 -30,-26 -14,-26 C-6,-26 0,-18 0,-14 C0,-18 6,-26 14,-26 C30,-26 34,0 0,26Z" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>', x, y, s)
b += circ(350, 80, 30, '#e8593b', 3.5) + star(450, 90, 36, '#f6c744') + heart(330, 250, 1.1, '#d84a8a') + rect(400, 230, 70, 46, '#4aa3df', 3.5, 8) + circ(490, 330, 32, '#5fae4a', 3.5) + star(335, 340, 30, '#8a4fb3')
b += poly([(420, 410), (470, 470), (370, 470)], '#f28c28', 3.5) + heart(500, 460, .9, '#e8593b') + rect(300, 500, 80, 50, '#f6c744', 3.5, 8) + circ(440, 540, 26, '#2a9d9d', 3.5) + circ(350, 80, 12, '#ffd1c6', 0)
b += rect(280, 120, 80, 40, PAPER, 3, 3) + ''.join(ln(290, 133 + i * 12, 350, 133 + i * 12, '#9fb4d8', 2) for i in range(2))
put('sci.materials.magnetic-materials.L3', 'spot.0', b)

# ---- magnetic-materials spot.7: a beach with dark streaks in the sand (seen from above)
b = rect(0, 0, 800, 600, '#e8cf9a', 0) + '<path d="M0,0 L800,0 L800,140 C650,190 520,110 380,160 C250,205 120,130 0,170Z" fill="#7fb7e6" stroke="#1f2440" stroke-width="5"/>'
b += '<path d="M0,200 C130,160 250,235 380,190 C520,140 650,220 800,170" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" stroke-opacity=".8"/>'
rnd = random.Random(4)
for i in range(7):
    y = 260 + i * 48; d = f'M{40+rnd.random()*60},{y} C220,{y-20+rnd.random()*30} 380,{y+25-rnd.random()*30} 560,{y-10+rnd.random()*20} S720,{y+10} {720+rnd.random()*40},{y-6}'
    b += ghost(pth(d, 'none', 14 + rnd.random() * 12), '#3b3640').replace('stroke-opacity', 'x') 
b += txt(400, 585, 'dark streaks in the sand', 24) if False else ''
put('sci.materials.magnetic-materials.L3', 'spot.7', b)

# ---- testing-materials spot.5: a spring balance with a bag of onions
b = rect(0, 0, 800, 600, '#e8eef7', 0) + rect(0, 0, 800, 70, '#9a6b3a', 5) + circ(400, 70, 12, '#6b7388', 3.5)
b += pth('M400,82 L400,110', 'none', 6) + rect(370, 110, 60, 220, '#f4f8fc', 5, 14) + rect(386, 128, 12, 170, '#d9dce6', 3)
for i in range(11): b += ln(398, 135 + i * 15, 416 - (6 if i % 5 == 0 else 0) * 0 + (0 if i % 5 else 0), 135 + i * 15, INK, 3 if i % 5 else 4)
b += ln(386, 175, 424, 175, RED, 5) + rect(388, 322, 24, 28, '#6b7388', 3, 4) + pth('M400,350 L400,372 q-14,6 0,22 q14,-8 0,-22', 'none', 5)
bag = f'<path d="M-60,0 C-170,40 -190,150 -150,200 C-100,250 100,250 150,200 C190,150 170,40 60,0Z" fill="#e8c9a0" fill-opacity=".55" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
for x, y, r in ((-80, 90, 52), (30, 80, 56), (-20, 160, 54), (90, 150, 46), (-100, 175, 40)):
    bag += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c0526f" stroke="{INK}" stroke-width="4"/>' + ghost(pth(f'M{x-r*.4},{y-r*.8} q{r*.4},{r*.8} 0,{r*1.6} M{x+r*.4},{y-r*.8} q{-r*.4},{r*.8} 0,{r*1.6}', 'none', 2.5), '#8a2f4a') + pth(f'M{x-5},{y-r+2} l5,-12 l5,12', 'none', 3)
bag += ghost(pth('M-60,0 q-4,-14 0,-28 M60,0 q4,-14 0,-28 M-60,-28 Q0,-60 60,-28', 'none', 5), INK)
b += grp(bag, 400, 330, 1, 0).replace('translate(400 330)', 'translate(400 390) scale(1)') if False else grp(bag, 400, 405, .78, 0)
put('sci.materials.testing-materials.L3', 'spot.5', b)

# ---- biomimicry spot.1: a sock covered with small hooked seeds
b = rect(0, 0, 800, 600, '#e8dcc0', 0) + rect(0, 440, 800, 160, '#c9a06a', 0) + ln(0, 440, 800, 440, INK, 4)
sock = f'<path d="M-90,-250 L60,-250 L66,-80 C66,-20 220,20 230,110 C240,190 170,230 100,220 C20,210 -60,120 -90,60Z" fill="#8cc8ec" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + rect(-94, -262, 160, 50, '#4aa3df', 5, 8) + ghost(''.join(ln(-85 + i * 20, -258, -85 + i * 20, -218, INK, 2) for i in range(8)), '#2f82bd')
b += grp(sock, 360, 330, 1, 0)
rnd = random.Random(8)
def burr(x, y, r=13):
    sp = ''.join(ln(x + math.cos(a) * r * .6, y + math.sin(a) * r * .6, x + math.cos(a) * (r + 7), y + math.sin(a) * (r + 7), INK, 2.2) + circ(x + math.cos(a) * (r + 7), y + math.sin(a) * (r + 7), 1.8, INK, 0) for a in [k * math.pi / 5 for k in range(10)])
    return sp + circ(x, y, r * .75, '#8a6a3a', 3)
for x, y in ((310, 160), (350, 190), (385, 150), (330, 235), (370, 270), (420, 330), (470, 380), (520, 420), (560, 440), (330, 310), (390, 210), (440, 400), (300, 200), (490, 340)):
    b += burr(x + rnd.randint(-4, 4), y)
b += txt(660, 270, 'small hooked seeds', 24) + arrowl([(630, 285), (500, 340)], INK, 4)
put('sci.making-things.biomimicry.L3', 'spot.1', b)

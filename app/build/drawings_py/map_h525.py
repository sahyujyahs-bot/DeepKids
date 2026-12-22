"""Code-drawn set-up cards and 'spot it' pictures (batch h525) for Science units: flat diagrams and plain everyday things.
python3 app/build/drawings_py/map_h525.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from map_h480 import (poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, sun, notebook, pencil, table, SKIN, WATER, GREY, LGREY, PAPER, CREAM, WARN, TICK, CROSS)
from l45_h320 import T, arrowl, thickline, INK, RED, ORG, YEL, BLUE
from map_h443 import GREEN, BROWN, W
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'sci.{uid}__{key}'] = wrap(body)
WOOD, STEEL, BRASS, CLAY, SKY = '#c9a778', '#c9ced9', '#e0b43c', '#c8794a', '#bfe3f5'
def tabletop(y=470, h=24): return rect(30, y, 740, h, WOOD, 4)
def lbl(x, y, s, size=21, a='middle', col=INK): return txt(x, y, s, size, col, a=a)
def drop(x, y, s=1, col=WATER):
    return f'<path d="M{x},{y-14*s} q{11*s},{16*s} {11*s},{26*s} a{11*s},{11*s} 0 0 1 {-22*s},0 q0,{-10*s} {11*s},{-26*s}z" fill="{col}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'

# 1 saving-water a2.2
body = notebook(50, 70, 450, 480)
body += plain(80, 135, 'Area', 26, a='start') + plain(260, 135, '5 m × 4 m = 20 m²', 26, a='start', w=500)
body += plain(80, 200, 'Rain', 26, a='start') + plain(260, 200, '1,000 mm a year', 26, a='start', w=500)
body += plain(80, 290, '20 × 1,000', 30, a='start', w=800) + plain(80, 345, '= 20,000 litres', 30, a='start', w=800, col='#2a6fb0')
body += plain(80, 410, '(an example: use your own', 20, a='start', w=500) + plain(80, 436, 'area and your city\'s rain)', 20, a='start', w=500)
body += pencil(330, 500, -12, 90)
bx, by = 640, 500
body += f'<path d="M{bx-80},{by-190} L{bx+80},{by-190} L{bx+62},{by} L{bx-62},{by}z" fill="#d7dce6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M{bx-77},{by-110} L{bx+77},{by-110} L{bx+62},{by} L{bx-62},{by}z" fill="{WATER}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
body += elp(bx, by - 190, 80, 12, '#aab0c0', 4) + pth(f'M{bx-80},{by-190} q80,-120 160,0', 'none', 5)
body += pth(f'M{bx-76},{by-110} q38,10 76,0 t76,0', 'none', 3, f'style="stroke:#fff"').replace(f'stroke="{INK}"', 'stroke="#fff"')
body += lbl(bx, by + 34, 'bucket of water', 21)
put('water.saving-water.L5', 'setup.a2.2', body + title('Area × rain = litres'))

# 2 clouds-and-rain p1.2
body = circ(330, 320, 200, STEEL, 5) + circ(330, 320, 168, '#dde1ea', 3)
body += f'<path d="M285,300 q10,-42 50,-36 q50,2 58,36 q10,36 -30,48 q-40,14 -70,-6 q-26,-18 -8,-42z" fill="{WATER}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
body += ln(300, 300, 330, 292, '#fff', 3) 
rx, ry = 80, 415
body += rect(rx, ry, 500, 56, '#f2d27a', 4, 4)
for k in range(0, 49):
    L_ = 26 if k % 5 == 0 else 14
    body += ln(rx + 10 + k * 10, ry, rx + 10 + k * 10, ry + L_, INK, 2.5 if k % 5 == 0 else 1.8)
for k in range(0, 10): body += plain(rx + 10 + k * 50, ry + 50, k, 16, w=600) if k else ''
body += lbl(330, 120 - 20, 'steel plate', 22)
body += arrowl([(610, 300), (410, 300)], INK, 4) + lbl(650, 335, 'puddle', 22)
body += arrowl([(650, 445), (590, 445)], INK, 3) + lbl(700, 452, 'ruler', 22) + ln(285, 392, 393, 392, RED, 5) + ln(285, 380, 285, 404, RED, 4) + ln(393, 380, 393, 404, RED, 4) + lbl(339, 380, 'width', 19)
put('weather.clouds-and-rain.L3', 'setup.p1.2', body + title('Measure the puddle across'))

# 3 clouds ch1.2: roof, gutter, cup
body = tabletop(500)
body += poly([(100, 190), (470, 290), (462, 318), (92, 218)], '#e8c9a0', 4)
for k in range(5): body += ln(150 + k * 70, 205 + k * 19, 144 + k * 70, 232 + k * 19, '#b18a5c', 2.5)
body += poly([(470, 292), (560, 300), (556, 340), (466, 322)], '#d0d4dc', 4) + ln(474, 308, 556, 316, INK, 2.5) + poly([(466, 322), (556, 340), (560, 352), (462, 336)], '#aeb4c0', 3.5)
body += lbl(250, 150, 'model roof (card)', 22) + arrowl([(330, 160), (320, 200)], INK, 3)
body += lbl(650, 280, 'folded foil', 21) + lbl(650, 304, 'gutter', 21) + arrowl([(600, 312), (560, 322)], INK, 3)
for dx, dy in ((140, 100), (230, 70), (330, 100), (420, 80), (120, 160)): body += drop(dx, dy, .8)
cx, cy = 505, 500
body += f'<path d="M{cx-52},{cy-130} L{cx+52},{cy-130} L{cx+44},{cy} L{cx-44},{cy}z" fill="#ffffff" fill-opacity=".7" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M{cx-48},{cy-50} L{cx+48},{cy-50} L{cx+44},{cy} L{cx-44},{cy}z" fill="{WATER}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
for k in range(1, 5): body += ln(cx + 52 - (14 if k % 2 else 22), cy - 130 + k * 26, cx + 52 - 2, cy - 130 + k * 26, INK, 2.5)
body += drop(cx - 10, 365, .8) + drop(cx + 8, 400, .7)
body += lbl(cx, cy + 50, 'measuring cup', 21)
put('weather.clouds-and-rain.L3', 'setup.ch1.2', body + title('Catch the water, then fold a gutter'))

# 4 ice-ages spot.4: two calendar strips
def cal(x, y, month, days, circled, note):
    b = rect(x, y, 330, 250, PAPER, 4, 10) + rect(x, y, 330, 54, '#e8593b', 4, 10) + rect(x, y + 30, 330, 24, '#e8593b', 0)
    b += ln(x, y + 54, x + 330, y + 54, INK, 4) + plain(x + 165, y + 38, month, 28, W if False else '#fff', w=800)
    for i, d in enumerate(days):
        cx_ = x + 40 + i * 62; cy_ = y + 125
        b += plain(cx_, cy_ + 9, d, 26, w=600)
        if d == circled: b += f'<ellipse cx="{cx_}" cy="{cy_}" rx="29" ry="26" fill="none" stroke="{RED}" stroke-width="5" transform="rotate(-6 {cx_} {cy_})"/>'
    b += txt(x + 165, y + 205, note, 21)
    return b
body = cal(50, 140, 'DECEMBER', [19, 20, 21, 22, 23], 21, 'shortest day, about 21')
body += cal(420, 140, 'JANUARY', [12, 13, 14, 15, 16], 14, 'Makar Sankranti / Pongal')
body += arrowl([(385, 265), (410, 265)], INK, 4)
body += lbl(400, 480, 'about 24 days between the two', 22)
put('weather.ice-ages.L5', 'spot.4', body + title('Two dates circled on a calendar'))
# 5 natural-events p1.1: helper list + phone numbers (blank lines, no real numbers)
body = notebook(80, 70, 640, 490)
body += plain(130, 130, 'Helpers', 30, a='start', w=800) + plain(480, 130, 'Phone', 30, a='start', w=800) + ln(440, 90, 440, 540, '#e8593b', 3)
for k in range(5):
    y = 200 + k * 68
    body += rect(112, y - 24, 26, 26, W, 3, 4) + ln(150, y + 2, 400, y + 2, INK, 2.5, '2 8') + ln(470, y + 2, 690, y + 2, INK, 2.5, '2 8')
body += pencil(640, 540, -20, 70)
put('weather.natural-events.L4', 'setup.p1.1', body + title('Helper list with phone numbers'))

# 6 migration spot.3: fridge and a compass
body = rect(70, 60, 230, 460, '#eef1f6', 5, 16) + ln(70, 210, 300, 210, INK, 4) + rect(268, 100, 12, 70, STEEL, 3, 5) + rect(268, 240, 12, 140, STEEL, 3, 5)
body += rect(90, 420, 130, 60, '#fff', 3, 3, 'transform="rotate(-4 155 450)"') + ln(100, 445, 200, 440, '#c9d8ee', 2) + ln(100, 465, 190, 460, '#c9d8ee', 2)
for (x, y, c) in ((120, 262, RED), (210, 300, BLUE), (140, 345, YEL), (225, 235, '#5fae4a')):
    body += rect(x - 17, y - 11, 34, 22, c, 3.5, 4) + ln(x - 9, y - 3, x + 9, y - 3, '#ffffff', 2)
body += rect(112, 408, 36, 24, '#e8793b', 3.5, 4)
body += lbl(185, 560, 'magnets on a fridge door', 20) 
cx, cy = 560, 300
body += circ(cx, cy, 120, GREY, 5) + circ(cx, cy, 100, W, 3.5) + circ(cx, cy - 138, 14, GREY, 4) + rect(cx - 12, cy - 124, 24, 16, GREY, 3, 3)
for a in range(0, 360, 15):
    r = math.radians(a); body += ln(cx + 100 * math.sin(r), cy - 100 * math.cos(r), cx + 88 * math.sin(r), cy - 88 * math.cos(r), INK, 2)
for t, x, y in (('N', 0, -72), ('E', 72, 0), ('S', 0, 72), ('W', -72, 0)): body += plain(cx + x, cy + y + 9, t, 26, w=800)
body += poly([(cx - 12, cy), (cx, cy - 56), (cx + 12, cy)], RED, 3.5) + poly([(cx - 12, cy), (cx, cy + 56), (cx + 12, cy)], W, 3.5) + circ(cx, cy, 6, INK, 2)
body += lbl(cx, cy + 165, 'a small compass', 22) + arrowl([(480, 300), (330, 300)], INK, 3, '10 8')
body += lbl(590, 520, 'bring it near a magnet', 20) + lbl(590, 546, 'and watch the needle', 20)
put('animal-behaviour.migration.L5', 'spot.3', body + title('Magnets at home, and a compass'))

# 7 migration a1.0: shadow stick
body = tabletop(500) + poly([(60, 500), (140, 380), (720, 380), (760, 500)], '#fffdf5', 4)
body += sun(110, 130, 40)
bx, by = 400, 450
body += poly([(bx - 36, by + 14), (bx - 26, by - 18), (bx + 26, by - 18), (bx + 36, by + 14)], '#b98a63', 4)
body += rect(bx - 6, by - 250, 12, 240, '#f6c744', 3.5, 2) + poly([(bx - 6, by - 250), (bx, by - 270), (bx + 6, by - 250)], '#f3d9b0', 3) + rect(bx - 6, by - 262, 12, 4, INK, 1, 0).replace('<rect', '<rect opacity="0"')
ax, ay = bx + 20, by - 8
tips = [(bx + 80, by - 12), (bx + 190, by - 4), (bx + 290, by + 6)]
for (tx, ty) in tips:
    body += ln(bx + 10, by - 6, tx, ty, '#4a4f6a', 4, '2 7') + circ(tx, ty, 6, RED, 2)
body += ln(bx + 10, by - 6, tips[1][0], tips[1][1], '#6a6f8a', 9)
body += lbl(bx + 90, by - 40, 'dot + time', 20) + lbl(bx + 230, by - 36, 'dot + time', 20)
body += lbl(bx - 160, by - 50, 'clay', 20) + arrowl([(bx - 130, by - 40), (bx - 44, by - 4)], INK, 3)
body += lbl(bx - 130, by - 250, 'pencil', 20) + arrowl([(bx - 90, by - 255), (bx - 14, by - 232)], INK, 3)
body += lbl(400, 560, 'paper, taped down', 20) + lbl(bx + 200, by + 34, 'shadow lines', 20)
put('animal-behaviour.migration.L5', 'setup.a1.0', body + title('A pencil stands in clay on paper'))

# 8 migration c1.0: model beach, lamp, paper turtle
body = rect(60, 120, 680, 200, '#e3c58a', 4, 6) + rect(60, 320, 680, 200, '#7fb7e6', 4, 6)
for k in range(6): body += pth(f'M{100+k*110},{400+(k%2)*50} q18,-12 36,0 t36,0', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#fff"')
body += rect(60, 120, 680, 40, '#a8a49a', 4, 4) + ln(60, 140, 740, 140, '#fff', 3, '22 16')
lx = 600
body += f'<polygon points="{lx-120},{300} {lx+120},{300} {lx+40},{140} {lx-40},{140}" fill="#ffe28a" fill-opacity=".45"/>'
body += rect(lx - 6, 120 - 6, 12, 130, '#6a6f8a', 3.5, 2) + rect(lx - 6, 238, 28, 12, '#6a6f8a', 0, 0).replace('<rect', '<rect opacity="0"')
body += poly([(lx - 28, 78), (lx + 28, 78), (lx + 20, 104), (lx - 20, 104)], '#6a6f8a', 3.5) + circ(lx, 100, 12, '#fff2a8', 3)
tx, ty = 280, 235
body += f'<g transform="translate({tx} {ty})">' + ''.join(poly(p, '#7fbf6a', 3.5) for p in (
    [(-28, -30), (-56, -52), (-36, -58), (-14, -34)], [(28, -30), (56, -52), (36, -58), (14, -34)], [(-26, 28), (-50, 46), (-34, 52), (-12, 32)], [(26, 28), (50, 46), (34, 52), (12, 32)], [(-8, 38), (0, 56), (8, 38)])) + elp(0, 0, 34, 44, '#4f9a4a', 4) + circ(0, -56, 14, '#7fbf6a', 3.5)
body += ln(-18, -14, 18, -14, INK, 2) + ln(-22, 6, 22, 6, INK, 2) + ln(-14, 24, 14, 24, INK, 2) + '</g>'
body += arrowl([(280, 285), (280, 345)], INK, 4)
body += lbl(130, 215, 'sand', 22) + lbl(240, 560, 'sea (blue paper)', 22) + lbl(lx, 290, 'bright road lamp', 21)
body += lbl(130, 275, 'paper turtle', 21) + arrowl([(170, 262), (232, 250)], INK, 3)
put('animal-behaviour.migration.L5', 'setup.c1.0', body + title('A model beach with a lamp and a paper turtle'))

# 9 clothes spot.6: ice block in a sack on a market stall
body = rect(60, 420, 680, 40, WOOD, 4) + rect(100, 460, 24, 120, '#a98652', 4) + rect(676, 460, 24, 120, '#a98652', 4)
body += poly([(180, 420), (200, 230), (600, 230), (620, 420)], '#cfe9f7', 4.5) + poly([(200, 230), (240, 190), (560, 190), (600, 230)], '#e8f6fd', 4.5)
body += ln(250, 260, 280, 380, '#fff', 4) + ln(300, 255, 316, 330, '#fff', 3)
sack = '#b9945c'
body += f'<path d="M140,430 Q120,330 170,290 Q200,330 230,290 Q260,330 300,300 L300,430z" fill="{sack}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M660,430 Q690,330 630,290 Q600,330 570,290 Q540,330 500,300 L500,430z" fill="{sack}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M300,300 Q400,330 500,300 L505,432 L295,432z" fill="{sack}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
for k in range(7):
    y = 320 + k * 16; body += ln(150, y, 280, y + 4, '#8a6a3a', 2) + ln(520, y, 650, y + 4, '#8a6a3a', 2) + ln(310, y + 14, 490, y + 14, '#8a6a3a', 2)
body += lbl(400, 150, 'block of ice', 24) + arrowl([(400, 160), (400, 205)], INK, 3)
body += lbl(110, 255, 'thick sack', 22) + arrowl([(120, 265), (150, 305)], INK, 3)
body += lbl(400, 510, 'a market stall', 22)
put('basic-needs.clothes.L1', 'spot.6', body + title('Ice wrapped in a sack'))

# 10 bones a4.2: disc on pencil pivot
body = tabletop(520)
px = 400
body += rect(px - 8, 130, 16, 380, '#f6c744', 3.5, 2) + poly([(px - 8, 130), (px, 100), (px + 8, 130)], '#f3d9b0', 3.5) + rect(px - 10, 500, 20, 14, '#e8798a', 3, 2).replace('<rect', '<rect opacity="0"')
body += elp(px, 320, 180, 46, '#c9a778', 4.5) + elp(px, 320, 10, 5, INK, 1.5)
body += rect(px - 8, 300, 16, 40, '#f6c744', 0, 0).replace('<rect', '<rect opacity="0"')
body += f'<path d="M{px+150},{300} A170,60 0 0 1 {px-150},{300}" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>' + f'<polygon points="{px-170},{305} {px-130},{270} {px-128},{312}" fill="{RED}"/>'
body += lbl(px + 190, 215, 'the disc turns', 22) + lbl(px + 190, 240, 'round the pencil', 22)
body += lbl(px - 220, 380, 'cardboard disc', 22) + arrowl([(px - 200, 365), (px - 150, 335)], INK, 3)
body += lbl(px + 40, 450, 'pencil through the middle', 21, a='start') + arrowl([(px + 36, 440), (px + 14, 400)], INK, 3)
body += lbl(px, 575, 'a pivot joint', 22)
put('body.bones-and-joints.L5', 'setup.a4.2', body + title('Turn the disc on the pencil'))

# 11 gut a5.2: stiff tube and ball
body = ''
tx0, tx1, ty0, ty1 = 110, 690, 230, 350
body += elp(tx1, 290, 26, 60, '#d6c29a', 4.5) + rect(tx0, ty0, tx1 - tx0, ty1 - ty0, '#efe0bd', 4.5)
body += elp(tx0, 290, 26, 60, '#cdb88c', 4.5) + elp(tx0, 290, 17, 45, '#7a6a4a', 2.5)
body += circ(380, 290, 44, '#e8593b', 4.5) + pth('M352,275 q10,-16 28,-18', 'none', 4).replace(f'stroke="{INK}"', 'stroke="#fff"')
body += lbl(560, 215, 'stiff paper tube', 22)
for x in (320, 380, 440):
    body += arrowl([(x, 150), (x, 220)], INK, 6) + arrowl([(x, 430), (x, 360)], INK, 6)
body += lbl(380, 130, 'squeeze', 24) + lbl(380, 470, 'squeeze', 24) + cross(560, 290, 1.4) + lbl(590, 395, 'the ball will not move', 21)
body += lbl(215, 295, 'ball inside', 20) + lbl(400, 540, 'the tube is stiff, so it does not squeeze in behind the ball', 20)
put('body.gut-and-bladder-health.L4', 'setup.a5.2', body + title('A stiff tube does not squeeze'))

# 12 keeping-balance a5.2: goosebumps close up
body = circ(400, 310, 205, SKIN, 6) + circ(400, 310, 190, '#efc4a0', 2.5)
import random as _r; _r.seed(7)
pts_ = []
for gy in range(160, 480, 62):
    for gx in range(220, 600, 70):
        x = gx + (35 if (gy // 62) % 2 else 0) + _r.randint(-6, 6); y = gy + _r.randint(-6, 6)
        if (x - 400) ** 2 + (y - 310) ** 2 < 150 ** 2: pts_.append((x, y))
for x, y in pts_:
    body += f'<path d="M{x-20},{y+12} q20,-34 40,0z" fill="#e3ac84" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + ln(x, y - 4, x, y - 46, INK, 3.5)
body += lbl(400, 570, 'goosebumps: each hair stands straight up on a small bump', 21) + lbl(660, 130, 'skin, magnified', 22) + arrowl([(640, 140), (580, 190)], INK, 3)
put('body.keeping-balance.L3', 'setup.a5.2', body + title('Goosebumps up close'))

# 13 chemical-reactions a2.2: slips slow -> fast, blue dot = uses oxygen
body = ''
slips = [('nail', 'rusting', True), ('idli batter', 'rising', False), ('cut brinjal', 'browning', True), ('baking soda', 'in vinegar', False), ('match', 'burning', True)]
for i, (a, b, ox) in enumerate(slips):
    x = 50 + i * 142; y = 250 + (i % 2) * 6
    body += f'<g transform="rotate({(-3,2,-2,3,-1)[i]} {x+62} {y+70})">' + rect(x, y, 124, 140, '#fffdf5', 4, 6) + ln(x + 12, y + 50, x + 112, y + 50, '#c9d8ee', 2)
    body += plain(x + 62, y + 40, a, 19, w=700) + plain(x + 62, y + 78, b, 19, w=700)
    if ox: body += circ(x + 100, y + 120, 11, '#2a6fe0', 3)
    body += '</g>'
body += arrowl([(60, 450), (730, 450)], INK, 6) + lbl(110, 490, 'slowest', 24) + lbl(690, 490, 'fastest', 24)
body += circ(250, 545, 11, '#2a6fe0', 3) + lbl(272, 553, '= uses oxygen from the air', 21, a='start')
put('changes.chemical-reactions.L5', 'setup.a2.2', body + title('New-substance slips, slow to fast'))

# 14 fire spot.1: blackened pan on a wood chulha
body = rect(60, 500, 680, 30, '#b99870', 4)
body += poly([(170, 500), (200, 300), (600, 300), (630, 500)], '#c8a070', 4.5)
body += f'<path d="M300,500 L300,420 Q400,340 500,420 L500,500z" fill="#2b2520" stroke="{INK}" stroke-width="4.5"/>'
body += poly([(260, 480), (420, 450), (425, 466), (265, 496)], '#8a5a30', 3.5) + poly([(540, 485), (390, 455), (384, 470), (536, 500)], '#7a4a28', 3.5)
body += f'<path d="M345,455 Q330,400 372,372 Q372,408 392,400 Q392,370 412,350 Q450,400 430,455z" fill="#f28c28" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>' + f'<path d="M375,455 Q365,420 395,404 Q420,430 408,455z" fill="#f6c744" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
body += rect(220, 270, 360, 34, '#e8ddc8', 4, 4).replace('#e8ddc8', '#c8a070') + ''
body += poly([(180, 268), (225, 222), (575, 222), (620, 268)], '#3a3a44', 4.5) + rect(170, 262, 460, 16, '#2b2b34', 4, 6) + rect(620, 236, 90, 18, '#2b2b34', 4, 8)
body += pth('M240,240 q60,-8 120,0 M450,238 q50,-6 90,2', 'none', 5, 'style="stroke:#5a5a68"').replace(f'stroke="{INK}"', 'stroke="#5a5a68"')
for (sx, sy) in ((340, 200), (430, 190), (520, 200)):
    body += pth(f'M{sx},{sy} q-26,-24 6,-44 q30,-20 -2,-52', 'none', 7).replace(f'stroke="{INK}"', 'stroke="#aeb4c0"')
body += lbl(120, 190, 'blackened steel pan', 21, a='start') + arrowl([(250, 200), (275, 230)], INK, 3)
body += lbl(110, 380, 'mud stove', 22) + lbl(110, 405, '(chulha)', 22) + arrowl([(170, 410), (205, 440)], INK, 3)
body += lbl(690, 420, 'wood fire', 22) + arrowl([(650, 430), (480, 450)], INK, 3) + lbl(660, 150, 'smoke', 22) + arrowl([(625, 150), (560, 160)], INK, 3)
put('changes.fire.L4', 'spot.1', body + title('A smoky wood fire under a blackened pan'))

# 15 kitchen-science a3.2: cup of water + mouth drawing
body = rect(70, 100, 400, 420, PAPER, 4, 6)
body += pth('M130,320 Q200,230 270,290 Q340,230 410,320 Q270,440 130,320z', '#f4a9b0', 5) + pth('M135,322 Q270,360 405,322', 'none', 4)
body += ln(110, 150, 430, 150, '#c9d8ee', 2) + ln(110, 480, 430, 480, '#c9d8ee', 2)
body += lbl(270, 190, 'my mouth', 24) + lbl(270, 520 - 12, 'drawing of a mouth', 20)
body += pencil(130, 440, -8, 100)
cx, cy = 620, 500
body += f'<path d="M{cx-70},{cy-190} L{cx+70},{cy-190} L{cx+56},{cy} L{cx-56},{cy}z" fill="#ffffff" fill-opacity=".7" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M{cx-66},{cy-130} L{cx+66},{cy-130} L{cx+56},{cy} L{cx-56},{cy}z" fill="{WATER}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + ln(cx - 62, cy - 130, cx + 62, cy - 130, '#fff', 3)
body += lbl(cx, cy + 40, 'water at room', 21) + lbl(cx, cy + 64, 'temperature', 21)
put('changes.kitchen-science.L5', 'setup.a3.2', body + title('A sip of room-temperature water'))

# 16 carbon-chemistry spot.5: diyas on a doorstep beside a kolam
body = rect(40, 300, 720, 60, '#b7b3a8', 4.5) + rect(40, 360, 720, 200, '#8f8a80', 4.5)
def diya(x, y):
    return (f'<path d="M{x-34},{y-12} Q{x},{y+30} {x+34},{y-12} Q{x+44},{y-18} {x+30},{y-20} L{x-30},{y-20} Q{x-44},{y-18} {x-34},{y-12}z" fill="{CLAY}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            + elp(x, y - 20, 30, 7, '#f6dc9a', 3) + f'<path d="M{x},{y-28} q-16,-18 0,-52 q16,34 0,52z" fill="#f6c744" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + f'<path d="M{x},{y-28} q-7,-10 0,-24 q7,14 0,24z" fill="#f28c28"/>')
def d_(x, y): return x
for k in range(6): body += diya(105 + k * 118, 300 + 28)
cx, cy, sp = 400, 460, 44
body += f'<path d="M{cx},{cy-2*sp-26} Q{cx+30},{cy-sp} {cx+2*sp+26},{cy} Q{cx+30},{cy+sp} {cx},{cy+2*sp+26} Q{cx-30},{cy+sp} {cx-2*sp-26},{cy} Q{cx-30},{cy-sp} {cx},{cy-2*sp-26}z" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
body += f'<circle cx="{cx}" cy="{cy}" r="{sp*0.62}" fill="none" stroke="#fff" stroke-width="6"/>'
for i, n in enumerate((1, 3, 5, 3, 1)):
    for j in range(n):
        body += circ(cx + (j - (n - 1) / 2) * sp, cy + (i - 2) * sp, 4.5, '#ffe28a', 1.5)
body += lbl(400, 150, 'clay lamps (diyas) lit on a doorstep', 24) + lbl(400, 192, 'with a kolam on the ground in front', 22)
body += lbl(150, 470, 'kolam:', 22) + lbl(150, 496, 'dots joined by', 20) + lbl(150, 518, 'a white line', 20) + arrowl([(215, 480), (290, 465)], INK, 3)
put('chemistry.carbon-chemistry.L4', 'spot.5', body + title('A row of lamps beside a kolam'))

# 17 metals-and-colours spot.0: brass tap with blue-green patch at the base
VERD = '#4fb8a2'
body = rect(60, 60, 140, 500, '#d8d2c2', 4)
body += rect(200, 300, 150, 80, BRASS, 4.5, 6) + rect(180, 270, 36, 140, '#c89a2c', 4.5, 6)
body += rect(300, 330, 50, 20, '#c89a2c', 0, 0).replace('<rect', '<rect opacity="0"')
body += rect(330, 290, 110, 100, BRASS, 4.5, 8) + rect(425, 300, 22, 60, '#c89a2c', 0, 0).replace('<rect', '<rect opacity="0"')
body += poly([(390, 390), (440, 390), (440, 470), (415, 480), (390, 470)], BRASS, 4.5)
body += rect(374, 210, 28, 86, BRASS, 4.5, 4) + rect(320, 190, 136, 30, '#c89a2c', 4.5, 12) + circ(388, 205, 6, '#fff3b0', 1.5)
body += ln(220, 316, 330, 316, '#fff3b0', 4) + ln(345, 306, 345, 376, '#fff3b0', 3)
for (x, y, rx, ry, rot) in ((190, 285, 18, 22, 0), (176, 330, 14, 40, 5), (192, 395, 24, 16, 0), (160, 372, 12, 18, 0), (225, 405, 12, 9, 0), (230, 292, 10, 8, 0), (150, 300, 10, 14, 0)):
    body += elp(x, y, rx, ry, VERD, 2.5, rot).replace(f'stroke="{INK}"', 'stroke="#2e8a78"')
body += lbl(600, 160, 'brass tap', 26) + lbl(600, 520, 'blue-green patch', 22) + lbl(600, 546, 'around the base', 22) + arrowl([(500, 520), (240, 420)], INK, 3)
put('chemistry.metals-and-colours.L5', 'spot.0', body + title('Blue-green on an old brass tap'))

# 18 metals-and-colours spot.2: rusty iron gate hinge
RUST, RUSTD = '#c0582a', '#8a3a1a'
body = rect(60, 60, 150, 500, '#d8d2c2', 4)
body += rect(190, 110, 36, 420, '#4a4a56', 4.5, 4)
for k in range(5): body += rect(280 + k * 90, 80, 24, 470, '#3d3d48', 4.5, 4)
body += rect(226, 170, 560, 22, '#3d3d48', 4.5, 3) + rect(226, 440, 560, 22, '#3d3d48', 4.5, 3)
for hy in (150, 420):
    body += rect(212, hy, 100, 50, '#2f2f3a', 4.5, 6) + circ(210, hy + 25, 22, '#2f2f3a', 4.5) + circ(210, hy + 25, 7, '#8a8a96', 2.5)
for (x, y, rx, ry, rot) in ((210, 178, 26, 20, 10), (260, 152, 30, 8, -6), (270, 200, 36, 8, 8), (230, 430, 24, 20, 0), (270, 470, 40, 8, 4), (300, 440, 22, 10, 0), (236, 120, 14, 9, 0), (192, 215, 12, 10, 0), (205, 480, 14, 9, 0)):
    body += elp(x, y, rx, ry, RUST, 2.5, rot).replace(f'stroke="{INK}"', f'stroke="{RUSTD}"')
for (x, y) in ((250, 165), (290, 214), (190, 190), (310, 455), (250, 490), (280, 130)): body += poly([(x, y), (x + 14, y - 6), (x + 18, y + 6), (x + 4, y + 10)], '#e08a4a', 2).replace(f'stroke="{INK}"', f'stroke="{RUSTD}"')
body += lbl(560, 290, 'iron gate', 26) + lbl(520, 578, 'orange-brown flakes of rust', 22) + arrowl([(380, 560), (320, 482)], INK, 3)
body += lbl(120, 110, 'hinge', 22) + arrowl([(160, 120), (225, 160)], INK, 3)
put('chemistry.metals-and-colours.L5', 'spot.2', body + title('Rust at the hinges of an iron gate'))

# 19 populations a3.1: paper strip 1900 - 2020
x0, x1 = 90, 710; ppy = (x1 - x0) / 120
def X(y): return x0 + (y - 1900) * ppy
body = rect(x0 - 50, 260, x1 - x0 + 100, 90, '#fffdf5', 4, 4)
for yr in range(1900, 2021, 5):
    big = yr % 20 == 0
    body += ln(X(yr), 260, X(yr), 260 + (30 if big else 16), INK, 3 if big else 2)
    if big: body += plain(X(yr), 332, yr, 21, w=700)
for yr, col, nm in ((1911, RED, '1911'), (1959, BLUE, '1959'), (2006, '#5fae4a', '2006')):
    body += circ(X(yr), 296, 12, col, 3.5) + ln(X(yr), 284, X(yr), 200, col, 4) + plain(X(yr), 180, nm, 26, w=800)
for a_, b_ in ((1911, 1959), (1959, 2006)):
    body += ln(X(a_) + 6, 140, X(b_) - 6, 140, INK, 4) + ln(X(a_) + 6, 128, X(a_) + 6, 152, INK, 4) + ln(X(b_) - 6, 128, X(b_) - 6, 152, INK, 4) + lbl((X(a_) + X(b_)) / 2, 125, 'gap = ?', 22)
body += lbl(400, 420, 'one centimetre for each 5 years', 22) + lbl(400, 456, 'coloured marks: the years the bamboo flowered', 22)
body += lbl(400, 520, 'work out the gap between each pair of marks', 22)
put('ecology.populations.L4', 'setup.a3.1', body + title('The bamboo calendar strip'))

# 20 current-and-resistance spot.0: torch bulb with printed numbers
body = circ(400, 215, 140, '#fff8d6', 5, 'fill-opacity=".85"') + poly([(330, 330), (470, 330), (500, 360), (300, 360)], '#fff8d6', 5, 'fill-opacity=".85"')
body += rect(335, 322, 130, 10, '#fff8d6', 0, 0).replace('<rect', '<rect opacity="0"')
body += pth('M345,360 L352,240 M455,360 L448,240', 'none', 3.5) + pth('M352,240 q48,-34 96,0', 'none', 4.5).replace(f'stroke="{INK}"', 'stroke="#f28c28"')
body += ln(300, 140, 322, 190, '#fff', 8)
body += rect(290, 420, 220, 120, '#c9ced9', 5, 6) + ''.join(ln(290, 420 + k * 24, 510, 420 + k * 24, '#8f95a8', 2.5) for k in range(1, 5))
body += rect(290, 360, 220, 60, '#aeb4c0', 5, 6) + plain(400, 398, '3.8 V   0.3 A', 32, w=800)
body += circ(400, 556, 16, '#8f95a8', 4)
body += lbl(680, 190, 'glass bulb', 22) + arrowl([(630, 196), (545, 215)], INK, 3)
body += lbl(660, 450, 'printed numbers', 22) + lbl(660, 476, 'on the metal base', 22) + arrowl([(600, 436), (515, 400)], INK, 3)
body += lbl(130, 300, 'thin wire', 22) + lbl(130, 326, 'inside', 22) + arrowl([(190, 296), (350, 240)], INK, 3)
put('electricity.current-and-resistance.L5', 'spot.0', body + title('Numbers printed on a torch bulb'))

# 21 engines-and-fridges a2.1: four cards in a ring
body = ''
cards = [('take in', 190, 160), ('squeeze', 480, 160), ('push', 480, 330), ('clear out', 190, 330)]
for k, (t, x, y) in enumerate(cards):
    body += f'<g transform="rotate({(-3,2,-2,3)[k]} {x+65} {y+55})">' + rect(x, y, 130, 110, '#fffdf5', 4, 8) + circ(x + 20, y + 22, 14, '#4a6fa5', 3) + plain(x + 20, y + 28, k + 1, 18, W, w=800) + plain(x + 70, y + 76, t, 24, w=700) + '</g>'
body += arrowl([(335, 205), (465, 205)], INK, 6) + arrowl([(545, 285), (545, 320)], INK, 6) + arrowl([(465, 385), (335, 385)], INK, 6) + arrowl([(255, 325), (255, 285)], INK, 6)
body += lbl(400, 280, 'ring', 26).replace('ring', 'one turn') + lbl(400, 310, 'then again', 22)
body += lbl(400, 480, 'lay the cards in a ring, in this order', 22)
body = f'<g transform="translate(0 70)">{body}</g>'
put('energy.engines-and-fridges.L4', 'setup.a2.1', body.replace('<g transform="translate(0 70)">', '<g transform="translate(0 50)">') + title('Four cards in a ring'))

# 22 laws-of-energy a2.1: two bottles in front of a fan
body = tabletop(500)
fx = 560
body += rect(fx - 12, 330, 24, 170, '#9aa0b4', 4, 3) + rect(fx - 60, 484, 120, 16, '#9aa0b4', 4, 6)
body += circ(fx, 250, 90, '#eef1f6', 5, 'fill-opacity=".6"')
for k in range(3):
    a = k * 120 + 20
    body += f'<g transform="translate({fx} 250) rotate({a})"><path d="M0,0 Q-34,-40 -10,-78 Q22,-60 0,0z" fill="#7fb7e6" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>'
body += circ(fx, 250, 12, '#6a6f8a', 3.5) + circ(fx, 250, 90, 'none', 5)
for dy in (-40, 0, 40): body += pth(f'M{fx-110},{250+dy} q-30,-8 -60,0 t-60,0', 'none', 4, 'style="stroke:#7fb7e6"').replace(f'stroke="{INK}"', 'stroke="#7fb7e6"')
def bottle(x, cloth, wet):
    b = f'<path d="M{x-5},300 L{x+5},300 L{x+5},330 Q{x+55},345 {x+55},390 L{x+55},490 Q{x+55},500 {x+45},500 L{x-45},500 Q{x-55},500 {x-55},490 L{x-55},390 Q{x-55},345 {x-5},330z" fill="#d9ecf7" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    b += rect(x - 14, 282, 28, 20, '#4a6fa5', 3.5, 3)
    b += f'<path d="M{x-56},380 L{x+56},380 L{x+56},492 Q{x+56},504 {x+44},504 L{x-44},504 Q{x-56},504 {x-56},492z" fill="{cloth}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    if wet:
        for dx, dy in ((-30, 400), (10, 430), (-10, 470), (32, 395)): b += drop(x + dx, dy, .6, '#5a9fd6')
        b += ''.join(ln(x - 50, 400 + k * 28, x + 50, 400 + k * 28, '#4a7fb0', 2) for k in range(4))
    else:
        b += ''.join(ln(x - 50, 400 + k * 28, x + 50, 400 + k * 28, '#d8c690', 2) for k in range(4))
    return b
body += bottle(130, '#9bbfdc', True) + bottle(300, '#f1e3b4', False)
body += lbl(130, 556, 'wet cloth', 22) + lbl(300, 556, 'dry cloth', 22) + lbl(560, 556, 'fan', 22) + lbl(215, 215, 'two identical bottles', 21) + lbl(215, 240, 'of cold water', 21)
body += lbl(390, 185, 'breeze', 22)
put('energy.laws-of-energy.L5', 'setup.a2.1', body + title('Both bottles stand in the breeze'))

# 23 sources-and-saving a2.1: page of six rows
body = notebook(70, 70, 660, 470)
colw = [240, 130, 200]; hx = 100
tb, c = table(100, 110, colw, 58, 7, None)
body += tb
for i, h in enumerate(('Appliance', 'Watts', 'Hours for 1 unit')): body += plain(*c(0, i), h, 21, w=800).replace('<text', '<text dy="7"')
for r in range(1, 7): body += ln(120, 110 + r * 58 + 44, 330, 110 + r * 58 + 44, '#c9d8ee', 1).replace('stroke-width="3"', 'stroke-width="1"')
body += plain(*c(1, 0), 'LED bulb (example)', 20).replace('<text', '<text dy="7"') + plain(*c(1, 1), '10', 24).replace('<text', '<text dy="8"') + plain(*c(1, 2), '100', 24).replace('<text', '<text dy="8"')
body += lbl(400, 580, '1,000 watt-hours = 1 unit, so hours = 1,000 ÷ watts', 20)
put('energy.sources-and-saving.L4', 'setup.a2.1', body + title('Six rows: name, watts, hours'))

# 24 energy renewable spot.2: gas cylinder with stamped date and a stove
body = rect(40, 500, 720, 30, WOOD, 4)
cx = 230
body += rect(cx - 12, 90, 24, 40, '#9aa0b4', 4, 3) + rect(cx - 50, 70, 100, 24, '#6a6f8a', 4, 6)
body += f'<path d="M{cx-85},210 Q{cx-85},120 {cx},118 Q{cx+85},120 {cx+85},210 L{cx+85},490 Q{cx+85},502 {cx+72},502 L{cx-72},502 Q{cx-85},502 {cx-85},490z" fill="#d7263d" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += ln(cx - 80, 235, cx + 80, 235, INK, 3) + ln(cx - 80, 440, cx + 80, 440, INK, 3) + ln(cx - 60, 170, cx - 60, 215, '#f08090', 6)
body += rect(cx - 50, 480, 100, 22, '#a31a2c', 3, 4)
for sx in (-60, 60): body += rect(cx + sx - 8, 500, 16, 0, W, 0, 0).replace('<rect', '<rect opacity="0"')
body += lbl(cx, 300, 'GAS', 40, col='#fff').replace('fill:#fff', 'fill:#fff')
body += rect(cx - 36, 340, 72, 44, '#c9ced9', 3.5, 3) + plain(cx, 372, 'C-25', 26, w=800)
body += lbl(cx, 560, 'gas cylinder', 22) + lbl(cx + 140, 340, 'stamped date', 21, a='start').replace('text-anchor="start"', 'text-anchor="start"')
body += arrowl([(cx + 135, 345), (cx + 40, 364)], INK, 3)
sx = 560
body += rect(sx - 130, 450, 260, 50, '#c9ced9', 5, 6) + poly([(sx - 110, 370), (sx + 110, 370), (sx + 130, 450), (sx - 130, 450)], '#aeb4c0', 5)
for bx in (sx - 55, sx + 55):
    body += elp(bx, 412, 40, 16, '#4a4f6a', 4.5) + elp(bx, 412, 22, 8, '#2b2f45', 3) + elp(bx, 404, 40, 8, '#8f95a8', 3).replace('<ellipse', '<ellipse opacity="0"')
body += ''.join(circ(sx - 80 + k * 53, 478, 10, '#6a6f8a', 3.5) for k in range(4))
body += lbl(sx, 560, 'two-burner gas stove', 22)
put('energy.renewable-and-not.L3', 'spot.2', body + title('A gas cylinder and a stove'))

# 25 stored-energy spot.4: wind-up toy car with a spring inside
body = tabletop(470)
body += f'<path d="M110,420 L110,350 Q110,320 150,316 L250,310 Q290,250 340,246 L460,246 Q510,250 540,310 L650,320 Q700,326 700,360 L700,420z" fill="#e8593b" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += poly([(300, 310), (336, 268), (400, 268), (400, 310)], '#bfe3f5', 3.5) + poly([(414, 310), (414, 268), (460, 268), (498, 310)], '#bfe3f5', 3.5)
body += rect(140, 340, 520, 70, '#fff6e0', 3.5, 14, 'fill-opacity=".92"')
sp = 'M170,375 '
for k in range(14): sp += f'q10,-40 20,0 q10,40 20,0 '
body += pth(f'M170,375 q0,-26 20,-26 q20,0 20,26 q0,26 20,26 q20,0 20,-26 q0,-26 20,-26 q20,0 20,26 q0,26 20,26 q20,0 20,-26 q0,-26 20,-26 q20,0 20,26 q0,26 20,26 q20,0 20,-26 q0,-26 20,-26 q20,0 20,26 q0,26 20,26 q20,0 20,-26 q0,-26 20,-26 q20,0 20,26 q0,26 20,26 q20,0 20,-26', 'none', 6, 'style="stroke:#6a6f8a"').replace(f'stroke="{INK}"', 'stroke="#6a6f8a"')
for wx in (230, 580): body += circ(wx, 430, 46, '#2b2f45', 5) + circ(wx, 430, 22, '#9aa0b4', 3.5) + circ(wx, 430, 5, INK, 1)
body += rect(660, 345, 50, 14, '#f6c744', 3.5, 6) + circ(718, 352, 14, '#f6c744', 3.5)
body += lbl(400, 190, 'a wound-up spring waits inside', 24) + arrowl([(400, 205), (400, 330)], INK, 4)
body += lbl(730, 310, 'key', 21) + arrowl([(730, 320), (722, 338)], INK, 3)
body += lbl(400, 560, 'let go, and the spring pushes the wheels', 22)
put('energy.stored-energy.L5', 'spot.4', body + title('A toy car with a spring inside'))

# 26 using-the-sun spot.4: street lamp with a small flat panel on top, at dusk
body = '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d4a8a"/><stop offset=".55" stop-color="#9a5f86"/><stop offset=".85" stop-color="#e8793b"/></linearGradient></defs>' + '<rect x="0" y="60" width="800" height="540" fill="url(#dusk)"/>'
body += circ(110, 400, 50, '#ffd84a', 0, 'opacity=".9"') + rect(0, 500, 800, 100, '#2b2f45', 0)
body += rect(380, 200, 24, 300, '#6a6f8a', 4, 3) + rect(366, 490, 52, 20, '#6a6f8a', 4, 4)
body += poly([(392, 200), (392, 160)], '#6a6f8a')
body += pth('M392,214 Q440,190 520,200', 'none', 9, 'style="stroke:#6a6f8a"').replace(f'stroke="{INK}"', 'stroke="#6a6f8a"')
body += f'<path d="M500,200 L560,200 L552,228 L508,228z" fill="#3a3f5a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + circ(530, 230, 12, '#fff2a8', 3)
body += f'<polygon points="470,250 590,250 640,498 420,498" fill="#ffe28a" fill-opacity=".18"/>'
body += poly([(290, 190), (470, 160), (480, 178), (300, 210)], '#1f3a8a', 4.5)
for k in range(1, 5): body += ln(290 + k * 36, 190 - k * 7.4 * 0.8, 300 + k * 36, 210 - k * 8, '#6f9ae0', 2)
body += ln(295, 200, 475, 169, '#6f9ae0', 2)
body += rect(380, 196, 24, 12, '#6a6f8a', 3, 2)
body += plain(200, 120, 'small flat panel', 22, '#fff') + plain(200, 148, 'on the top', 22, '#fff') + arrowl([(250, 160), (300, 185)], '#fff', 3)
body += plain(620, 140, 'lamp, lit at dusk', 22, '#fff') + arrowl([(580, 156), (545, 205)], '#fff', 3)
put('energy.using-the-sun.L3', 'spot.4', body + title('A street lamp with a small panel on top'))

# 27 story-of-life spot.4: rusty nail beside a steel katori
body = tabletop(450)
nx, ny = 60, 425
body += f'<g transform="translate({nx} {ny}) rotate(-3)">' + rect(0, -28, 26, 56, '#b9531f', 4.5, 8) + poly([(26, -12), (370, -12), (410, 0), (370, 12), (26, 12)], '#b9531f', 4.5)
for (rx_, ry_, rw, rh) in ((40, -12, 70, 8), (150, -12, 90, 6), (260, -12, 80, 9), (330, 2, 60, 9), (70, 3, 120, 9), (220, 4, 70, 8)):
    body += f'<rect x="{rx_}" y="{ry_}" width="{rw}" height="{rh}" rx="4" fill="#e08a4a" opacity=".9"/>'
body += rect(4, -24, 10, 46, '#e08a4a', 0, 3).replace('stroke-width="0"', 'stroke-width="0"') + '</g>'
body += lbl(250, 500, 'old iron nail', 22) + lbl(250, 526, 'orange-brown rust', 20)
kx = 590
body += f'<path d="M{kx-110},290 L{kx+110},290 Q{kx+110},440 {kx+50},448 L{kx-50},448 Q{kx-110},440 {kx-110},290z" fill="#d7dce6" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += elp(kx, 290, 110, 22, '#eef1f6', 5) + elp(kx, 292, 94, 14, '#aeb4c0', 3)
body += pth(f'M{kx-88},320 Q{kx-90},400 {kx-50},430', 'none', 7).replace(f'stroke="{INK}"', 'stroke="#fff"')
body += lbl(kx, 500, 'steel katori', 22) + lbl(kx, 526, 'still shiny', 20)
put('evolution.story-of-life.L4', 'spot.4', body + title('A rusty iron nail beside steel'))

# 28 junk-food ch2.2: score sheet, three tasters and a cost line
body = notebook(90, 70, 620, 480)
tb, c = table(130, 120, [220, 250], 60, 4, None)
body += tb
body += plain(*c(0, 0), 'Taster', 24, w=800).replace('<text', '<text dy="8"') + plain(*c(0, 1), 'Score 1 to 5', 24, w=800).replace('<text', '<text dy="8"')
for r_, n in enumerate(('Taster 1', 'Taster 2', 'Taster 3'), 1):
    body += plain(*c(r_, 0), n, 22).replace('<text', '<text dy="8"')
    for k in range(5): body += circ(c(r_, 1)[0] - 88 + k * 44, c(r_, 1)[1], 15, '#ffffff', 3) + plain(c(r_, 1)[0] - 88 + k * 44, c(r_, 1)[1] + 7, k + 1, 18, '#6a6f8a')
body += plain(130, 420, 'Cost of the mix:  Rs', 26, a='start', w=700) + ln(380, 424, 650, 424, INK, 3, '2 8')
body += pencil(560, 520, -20, 80)
put('food.junk-food.L5', 'setup.ch2.2', body + title('Three scores and a cost line'))

# 29 air-water-resistance p1.3: notebook page, Floated | Sank
body = notebook(80, 70, 640, 480)
body += ln(400, 110, 400, 500, '#e8593b', 4) + ln(110, 170, 690, 170, INK, 3)
body += plain(250, 150, 'Floated', 32, w=800, col='#2a8a4a') + plain(550, 150, 'Sank', 32, w=800, col='#c04040')
for k in range(5):
    y = 215 + k * 54
    body += ln(130, y, 380, y, INK, 2.5, '2 8') + ln(420, y, 670, y, INK, 2.5, '2 8')
body += plain(130, 520, 'My rule:', 24, a='start', w=700) + ln(250, 522, 670, 522, INK, 2.5, '2 8')
body += pencil(610, 560, -15, 70)
put('forces.air-water-resistance.L4', 'setup.p1.3', body + title('Day 5: sort the diary into two columns'))

# 30 flight a2.1: two card wings taped on straws, clip at the nose
def glider(cx, wing_w, wing_h, name):
    straw_len = 300; sy0 = 130
    b = rect(cx - 7, sy0, 14, straw_len, '#7fb7e6', 3.5, 6)
    wy = sy0 + 150
    b += rect(cx - wing_w / 2, wy, wing_w, wing_h, '#f3dfb0', 4, 3) + rect(cx - 12, wy - 6 + wing_h / 2 - 8, 24, 16, '#e8e2d0', 2.5, 2).replace('fill="#e8e2d0"', 'fill="#e8e2d0" fill-opacity=".9"')
    b += f'<path d="M{cx-9},{sy0+4} L{cx-9},{sy0+46} Q{cx-9},{sy0+54} {cx-1},{sy0+54} L{cx+1},{sy0+54} Q{cx+9},{sy0+54} {cx+9},{sy0+46} L{cx+9},{sy0+14}" fill="none" stroke="#6a6f8a" stroke-width="4" stroke-linecap="round"/>'
    b += lbl(cx, 80 + 0, 'nose', 20).replace('y="80"', 'y="112"') if False else ''
    b += lbl(cx, 478, name[1], 22) + lbl(cx, 504, name[0], 21)
    return b
body = glider(220, 200, 40, ('20 by 4 cm', 'long, thin wing')) + glider(580, 100, 80, ('10 by 8 cm', 'short, broad wing'))
body += lbl(220, 108, 'nose + clip', 20) + lbl(580, 108, 'nose + clip', 20)
body += lbl(400, 552, 'same wing area: 80 square centimetres', 22)
body += lbl(400, 200, 'straw', 20).replace('y="200"', 'y="400"') if False else ''
body += lbl(330, 410, 'straw', 20) + arrowl([(310, 402), (232, 385)], INK, 3)
put('forces.flight.L5', 'setup.a2.1', body + title('Two gliders to compare'))

# 31 friction spot.7: two dark curved tyre marks on a tar road near a junction (view from above)
body = rect(0, 60, 800, 540, '#9aa07a', 0, 0, 'opacity=".5"')
body += '<path d="M0,260 L800,260 L800,430 L0,430z" fill="#4a4f5a"/>' + '<path d="M330,430 L330,600 L470,600 L470,430z" fill="#4a4f5a"/>'
body += ln(0, 345, 330, 345, '#fff', 5, '30 24') + ln(470, 345, 800, 345, '#fff', 5, '30 24') + ln(400, 450, 400, 600, '#fff', 5, '30 24')
body += ln(0, 262, 800, 262, '#e8e2d0', 4) + ln(0, 428, 330, 428, '#e8e2d0', 4) + ln(470, 428, 800, 428, '#e8e2d0', 4) + ln(330, 430, 330, 600, '#e8e2d0', 4) + ln(470, 430, 470, 600, '#e8e2d0', 4)
for off in (0, 26):
    body += f'<path d="M{70+off},{395} C{200+off},{390} {290+off},{385} {345+off},{440} S{330+off},{540} {345+off},{590}" fill="none" stroke="#14161c" stroke-width="9" stroke-linecap="round" opacity=".85"/>'
body += plain(600, 520, 'two dark curved', 22, '#3a3f4a') + plain(600, 548, 'tyre marks', 22, '#3a3f4a')
body += plain(400, 170, 'a road seen from above, near a junction', 22, '#3a3f4a', w=700)
put('forces.friction.L5', 'spot.7', body + title('Tyre marks on a tar road'))

# 32 simple-machines L3 spot.2: sarota and chimta
body = tabletop(500)
# sarota: two brass arms hinged at the left, blade on the upper arm, a betel nut between
bx, by = 90, 330
body += '<g transform="translate(-40 -20) scale(1.2)">'
body += poly([(bx, by + 24), (bx + 270, by + 24), (bx + 282, by + 44), (bx, by + 44)], BRASS, 4.5)
body += poly([(bx + 270, by + 24), (bx + 270, by + 74), (bx + 340, by + 74), (bx + 340, by + 24)], BRASS, 0, 0).replace('stroke-width="0"', 'stroke-width="0"') if False else ''
body += f'<path d="M{bx+250},{by+44} L{bx+330},{by+44} L{bx+330},{by+60} L{bx+250},{by+60}z" fill="#c89a2c" stroke="{INK}" stroke-width="4"/>'
body += poly([(bx + 10, by + 4), (bx + 250, by - 24), (bx + 262, by - 4), (bx + 10, by + 24)], '#c89a2c', 4.5)
body += poly([(bx + 80, by + 10), (bx + 200, by - 8), (bx + 200, by + 22), (bx + 80, by + 24)], '#d8dce6', 3.5)
body += elp(bx + 130, by + 17, 34, 18, '#8a5a30', 3.5) + ln(bx + 114, by + 14, bx + 146, by + 12, '#c8955a', 2.5)
body += circ(bx + 12, by + 28, 12, '#6a6f8a', 3.5)
body += ''.join(elp(bx + 322 + k * 0, by - 14 + 0, 0.1, 0.1, 'none', 0) for k in range(0)) + f'<path d="M{bx+250},{by-24} Q{bx+330},{by-60} {bx+330},{by-4} Q{bx+330},{by+16} {bx+262},{by-4}" fill="#c89a2c" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
body += lbl(bx + 150, by - 40, 'sarota', 24) + lbl(bx + 130, by + 110, 'betel nut under the blade', 20) + arrowl([(bx + 130, by + 98), (bx + 130, by + 40)], INK, 3) + '</g>'
# chimta: two arms joined at top
cx = 600
body += f'<path d="M{cx-10},150 Q{cx-95},250 {cx-50},360 L{cx-14},490" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{cx-10},150 Q{cx-95},250 {cx-50},360 L{cx-14},490" fill="none" stroke="#9aa0b4" stroke-width="13" stroke-linecap="round"/>'
body += f'<path d="M{cx+10},150 Q{cx+95},250 {cx+50},360 L{cx+14},490" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{cx+10},150 Q{cx+95},250 {cx+50},360 L{cx+14},490" fill="none" stroke="#9aa0b4" stroke-width="13" stroke-linecap="round"/>'
body += circ(cx, 150, 14, '#6a6f8a', 4)
body += lbl(cx, 110, 'chimta (tongs)', 24)


# 33 simple-machines L5 spot.2: tongs gripping the rim of a hot vessel
body = rect(40, 500, 720, 30, WOOD, 4)
vx = 330
body += f'<path d="M{vx-170},300 L{vx+170},300 Q{vx+170},480 {vx+110},500 L{vx-110},500 Q{vx-170},480 {vx-170},300z" fill="#d7dce6" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += rect(vx - 182, 286, 364, 22, '#eef1f6', 5, 10) + pth(f'M{vx-130},340 Q{vx-135},440 {vx-90},480', 'none', 7).replace(f'stroke="{INK}"', 'stroke="#fff"')
for sx in (vx - 60, vx + 20, vx + 100):
    body += pth(f'M{sx},250 q-24,-26 6,-50 q28,-24 -4,-56', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#aeb4c0"')
# tongs: arms cross from handles at upper right down to the tips gripping the rim at the right
hx0, hy0 = 640, 130
body += f'<path d="M{hx0},{hy0} L{vx+162},296" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M{hx0},{hy0} L{vx+162},296" fill="none" stroke="#9aa0b4" stroke-width="11" stroke-linecap="round"/>'
body += f'<path d="M{hx0+60},{hy0+20} L{vx+190},318" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M{hx0+60},{hy0+20} L{vx+190},318" fill="none" stroke="#9aa0b4" stroke-width="11" stroke-linecap="round"/>'
body += circ(hx0 + 30, hy0 + 10, 12, '#6a6f8a', 4)
body += lbl(640, 90, 'kitchen tongs', 24) + lbl(120, 230, 'hot vessel', 24) + lbl(120, 258, '(steam rising)', 20) + arrowl([(150, 270), (200, 330)], INK, 3)
body += lbl(560, 400, 'the tips grip the rim', 21) + arrowl([(540, 380), (508, 318)], INK, 3)
put('forces.simple-machines.L5', 'spot.2', body + title('Tongs lift a hot vessel by its rim'))

# 34 simple-machines L5 ch2.2: three lid-lifter designs with F, E, L (lever diagrams)
def design(left, fulc, right, name, y=340):
    b = poly([(fulc - 22, y + 70), (fulc + 22, y + 70), (fulc, y + 14)], '#6a6f8a', 4)
    b += rect(left, y, right - left, 14, '#f6c744', 4, 4)
    b += arrowl([(left + 8, y - 90), (left + 8, y - 6)], '#2a8a4a', 5).replace('<polyline', '<polyline transform="translate(0 0)"')
    b += txt(left + 8, y - 100, 'L', 28, '#2a8a4a', w=800)
    b += arrowl([(right - 8, y - 80), (right - 8, y - 6)], '#2a6fb0', 5) + txt(right - 8, y - 92, 'E', 28, '#2a6fb0', w=800)
    b += txt(fulc, y + 108, 'F', 28, '#e8593b', w=800)
    b += rect(left - 20, y - 40, 40, 14, '#d7dce6', 3.5, 3).replace('<rect', '<rect opacity="0"')
    b += lbl((left + right) / 2, y + 160, name, 21)
    return b
body = rect(30, 470, 740, 10, WOOD, 3).replace('<rect', '<rect opacity="0"')
body += design(60, 100, 160, 'short spoon handle')
body += design(290, 330, 500, 'long handle', 340)
body += design(555, 575, 755, 'fulcrum close to the lid', 340)
body += lbl(400, 140, 'F = fulcrum    E = effort    L = load (the lid)', 22) + lbl(400, 178, 'draw each design and mark F, E and L', 20)
put('forces.simple-machines.L5', 'setup.ch2.2', body + title('Three lid-lifter designs'))

# 35 medicine-of-tomorrow spot.4: spectacles, hearing aid, walking stick on a table
body = tabletop(470)
gx, gy = 150, 400
body += circ(gx - 55, gy - 10, 44, '#e8f4fb', 5, 'fill-opacity=".7"') + circ(gx + 55, gy - 10, 44, '#e8f4fb', 5, 'fill-opacity=".7"') + pth(f'M{gx-12},{gy-20} q12,-14 24,0', 'none', 5)
body += pth(f'M{gx-99},{gy-14} L{gx-130},{gy-20} L{gx-138},{gy+40}', 'none', 5) + pth(f'M{gx+99},{gy-14} L{gx+130},{gy-20} L{gx+138},{gy+40}', 'none', 5)
body += ln(gx - 80, gy - 28, gx - 60, gy - 38, '#fff', 4) + ln(gx + 30, gy - 28, gx + 50, gy - 38, '#fff', 4)
body += lbl(gx, 520, 'spectacles', 22)
hx_, hy_ = 400, 380
body += elp(hx_, hy_ + 50, 46, 30, '#e9b48a', 4.5, -12) + elp(hx_ + 6, hy_ + 62, 30, 12, '#d79a70', 0, -12).replace('<ellipse', '<ellipse opacity=".6"')
body += pth(f'M{hx_-20},{hy_+30} Q{hx_-40},{hy_-70} {hx_+20},{hy_-70} Q{hx_+70},{hy_-70} {hx_+78},{hy_-10}', 'none', 18) + pth(f'M{hx_-20},{hy_+30} Q{hx_-40},{hy_-70} {hx_+20},{hy_-70} Q{hx_+70},{hy_-70} {hx_+78},{hy_-10}', 'none', 9).replace(f'stroke="{INK}"', 'stroke="#e9b48a"')
body += circ(hx_ + 80, hy_ + 2, 14, '#e9b48a', 4) + circ(hx_ - 4, hy_ + 52, 5, '#6a6f8a', 2)
body += lbl(hx_, 520, 'hearing aid', 22)
sx = 640
body += pth(f'M{sx},{120} q-60,0 -60,50 q0,20 20,20', 'none', 16) + pth(f'M{sx},{120} q-60,0 -60,50 q0,20 20,20', 'none', 8).replace(f'stroke="{INK}"', 'stroke="#a98652"')
body += rect(sx - 8, 190, 16, 270, '#a98652', 4, 6).replace('<rect', '<rect') + rect(sx - 9, 452, 18, 18, '#2b2f45', 3, 4)
body += lbl(sx, 520, 'walking stick', 22)
put('frontiers.medicine-of-tomorrow.L4', 'spot.4', body + title('Things that help us see, hear and walk'))

# 36 reading-genomes spot.5: a phone with a ten-digit number
body = rect(250, 70, 300, 480, '#2b2f45', 5, 36) + rect(268, 120, 264, 370, '#e8f1ff', 3, 6) + circ(400, 525, 12, '#6a6f8a', 2)
for k in range(10): body += rect(280 + (k % 5) * 48, 220 + (k // 5) * 70, 42, 56, '#ffffff', 3.5, 6) + plain(301 + (k % 5) * 48, 258 + (k // 5) * 70, 'x', 30, '#6a6f8a')
body += plain(400, 190, 'A phone number', 22, w=700) + plain(400, 395, '10 digits', 28, w=800) + plain(400, 430, '1,000 crore', 28, w=800, col='#e8593b') + plain(400, 458, 'different numbers', 20, w=600)
body += lbl(120, 300, 'ten boxes,', 22) + lbl(120, 326, 'each digit 0 to 9', 22) + arrowl([(200, 310), (270, 285)], INK, 3)
body += lbl(680, 300, '10 × 10 × … ten times', 20) + lbl(680, 326, '= 1,000 crore', 22) + arrowl([(600, 310), (545, 300)], INK, 3)
put('genetics.reading-genomes.L4', 'spot.5', body + title('Ten digits make 1,000 crore numbers'))

# 37 diseases-and-medicines p1.2: graph of two lines (colour rating 5..1 over days 1..6)
gx0, gy0, gw, gh = 130, 100, 560, 360
body = rect(60, 70, 680, 480, PAPER, 4, 8) + ln(gx0, gy0, gx0, gy0 + gh, INK, 4) + ln(gx0, gy0 + gh, gx0 + gw, gy0 + gh, INK, 4)
for v in range(1, 6):
    y = gy0 + gh - (v - 0.5) / 5 * gh * 1.0 + 0
    yy = gy0 + gh - (v - 1) / 4 * (gh - 40) - 20
    body += ln(gx0 - 8, yy, gx0 + gw, yy, '#c9d8ee', 1.5) + plain(gx0 - 22, yy + 7, v, 20, a='middle')
def P(d, v): return (gx0 + 40 + (d - 1) * (gw - 80) / 5, gy0 + gh - (v - 1) / 4 * (gh - 40) - 20)
sun_v = [5, 4.2, 3.2, 2.2, 1.5, 1]; sha_v = [5, 4.8, 4.5, 4.1, 3.7, 3.3]
for vals, col in ((sun_v, '#e8793b'), (sha_v, '#3a9a5a')):
    body += thickline([P(i + 1, v) for i, v in enumerate(vals)], col, 7) + ''.join(circ(*P(i + 1, v), 8, col, 3) for i, v in enumerate(vals))
for d in range(1, 7): body += plain(P(d, 1)[0], gy0 + gh + 30, d, 20)
body += plain(gx0 + gw / 2, gy0 + gh + 58, 'day', 21, w=700) + plain(40, gy0 + 140, 'colour', 20).replace('<text', '<text transform="rotate(-90 40 %d)"' % (gy0 + 140))
body += rect(430, 120, 14, 14, '#e8793b', 2, 2) + plain(452, 133, 'one plate', 20, a='start') + rect(430, 148, 14, 14, '#3a9a5a', 2, 2) + plain(452, 161, 'the other plate', 20, a='start')
put('health.diseases-and-medicines.L4', 'setup.p1.2', body + title('Day 6: draw the two lines'))

# 38 diseases-of-modern-living p1.0: table with seven day boxes and two rows
body = notebook(40, 110, 720, 360)
tb, c = table(75, 170, [140] + [75] * 7, 86, 3, None)
body += tb
body += plain(*c(0, 0), 'Day', 21, w=800).replace('<text', '<text dy="7"')
for d in range(1, 8): body += plain(*c(0, d), d, 24, w=800).replace('<text', '<text dy="8"')
body += plain(*c(1, 0), 'Breaks', 21, w=800).replace('<text', '<text dy="7"') + plain(*c(2, 0), 'Feeling', 21, w=800).replace('<text', '<text dy="7"')
body += lbl(400, 520, 'a tally mark for each break', 21) + lbl(400, 550, 'a number from 1 (tired) to 5 (lively)', 21)
body += pencil(690, 420, -25, 60)
put('health.diseases-of-modern-living.L5', 'setup.p1.0', body + title('A week table with two rows'))

# 39 shadows p1.0: pencil in dough on paper taped to a sunny windowsill
body = rect(60, 60, 680, 300, '#bfe3f5', 5, 4) + ln(400, 60, 400, 360, INK, 5) + ln(60, 210, 740, 210, INK, 4)
body += sun(640, 130, 34)
body += poly([(30, 360), (770, 360), (790, 410), (10, 410)], '#d8d2c2', 5) + poly([(10, 410), (790, 410), (790, 440), (10, 440)], '#b7b3a8', 4)
body += poly([(150, 372), (650, 372), (690, 404), (110, 404)], '#fffdf5', 3.5)
for (tx, ty) in ((140, 372), (660, 372), (100, 404), (700, 404)): body += poly([(tx - 14, ty - 3), (tx + 14, ty - 3), (tx + 14, ty + 8), (tx - 14, ty + 8)], '#e8e2d0', 2).replace('stroke="#1f2440"', 'stroke="#c8c0a8"')
body += elp(330, 392, 32, 10, '#f3e6c4', 3.5) + f'<path d="M300,392 Q300,376 330,372 Q360,376 360,392z" fill="#f3e6c4" stroke="{INK}" stroke-width="3.5"/>'
body += rect(326, 270, 8, 108, '#f6c744', 3, 2) + poly([(326, 270), (330, 258), (334, 270)], '#f3d9b0', 2.5)
body += ln(340, 392, 600, 394, '#6a6f8a', 7)
for tx in (440, 520, 596): body += circ(tx, 394, 6, RED, 2)
body += lbl(330, 235, 'pencil in dough', 21) + lbl(520, 440 - 8, 'tip of the shadow, marked each hour', 20).replace('y="432"', 'y="462"')
body += lbl(400, 520, 'sunny windowsill, paper taped down', 22)
body += lbl(150, 150, 'window', 22)
put('light.shadows.L4', 'setup.p1.0', body + title('A pencil shadow clock on the windowsill'))

# 40 invisible-light spot.5: CD under a lamp showing colour bands
body = rect(380, 60, 40, 14, '#6a6f8a', 3, 2) + ln(400, 74, 400, 110, INK, 5) + poly([(340, 170), (460, 170), (430, 110), (370, 110)], '#fff2a8', 4.5) + ''.join(ln(400 + k * 30, 180, 400 + k * 44, 230, '#f6c744', 4) for k in (-2, -1, 0, 1, 2))
cx, cy = 400, 380
body += elp(cx, cy, 250, 120, '#d7dce6', 5)
cols = ['#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3']
for (a0, a1) in ((-40, 40), (140, 220)):
    for k, col in enumerate(cols):
        rx_, ry_ = 90 + k * 22, 44 + k * 10.5
        p0 = (cx + rx_ * math.cos(math.radians(a0)), cy + ry_ * math.sin(math.radians(a0))); p1 = (cx + rx_ * math.cos(math.radians(a1)), cy + ry_ * math.sin(math.radians(a1)))
        body += f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{rx_},{ry_} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="15" stroke-linecap="butt" opacity=".9"/>'
body += elp(cx, cy, 250, 120, 'none', 5) + elp(cx, cy, 36, 17, '#fff6e0', 4.5) + elp(cx, cy, 70, 34, 'none', 2.5).replace(f'stroke="{INK}"', 'stroke="#8f95a8"')
body += lbl(150, 270, 'CD', 24) + lbl(650, 270, 'bands of colour', 22) + arrowl([(640, 285), (590, 340)], INK, 3)
body += lbl(400, 560, 'a CD held under a lamp', 22)
put('light.invisible-light.L5', 'spot.5', body + title('Rainbow colours on a CD'))

# 41 electricity-from-magnets spot.4: pylons across a field beside a railway track
body = rect(0, 330, 800, 270, '#9ad07a', 0) + rect(0, 330, 800, 270, '#5fae4a', 0, 0, 'opacity=".25"')
body += rect(0, 470, 800, 120, '#c9b48a', 0, 0, 'opacity=".5"')
def pylon(x, base, h, w):
    top = base - h
    b = ''
    b += ln(x - w / 2, base, x - 4, top + h * .1, INK, 4) + ln(x + w / 2, base, x + 4, top + h * .1, INK, 4)
    b += ln(x - 4, top + h * .1, x, top, INK, 4) + ln(x + 4, top + h * .1, x, top, INK, 4)
    for t in (.25, .5, .75):
        yy = base - h * t; ww = w / 2 * (1 - t * .85)
        b += ln(x - ww, yy, x + ww, yy, INK, 3)
    for t0, t1 in ((0, .25), (.25, .5), (.5, .75)):
        y0 = base - h * t0; y1 = base - h * t1; w0 = w / 2 * (1 - t0 * .85); w1 = w / 2 * (1 - t1 * .85)
        b += ln(x - w0, y0, x + w1, y1, INK, 2.5) + ln(x + w0, y0, x - w1, y1, INK, 2.5)
    for arm in (.78, .9):
        yy = base - h * arm; b += ln(x - w * .6, yy, x + w * .6, yy, INK, 4)
    return b
xs = (140, 400, 660); base = 440; H = 300
wire_pts = lambda dy, off: [(xs[0] + off, base - H * dy)]
for dy in (.78, .9):
    for off in (-.6 * 110 * 0.5, .6 * 110 * 0.5):
        pass
for k in range(2):
    xa, xb = xs[k], xs[k + 1]
    for dy in (.78, .9):
        for sgn in (-1, 1):
            ya = base - H * dy
            b_ = sgn * 110 * .6 * 1.0
            body += pth(f'M{xa+b_},{ya} Q{(xa+xb)/2+b_},{ya+70} {xb+b_},{ya}', 'none', 2.5)
for x in xs: body += pylon(x, base, H, 110)
body += pth(f'M{xs[0]-66-110},{base-H*.78+10} Q{xs[0]-90},{base-H*.78+10} {xs[0]-66},{base-H*.78}', 'none', 2.5) if False else ''
body += rect(0, 500, 800, 10, '#6a6f8a', 3, 0) + rect(0, 556, 800, 10, '#6a6f8a', 3, 0)
for k in range(0, 17): body += rect(k * 52 - 10, 490, 36, 86, '#8a5a30', 3, 2).replace('<rect', '<rect opacity=".0"') if False else rect(k * 52 - 6, 492, 30, 82, '#8a5a30', 2.5, 2)
body += rect(0, 505, 800, 6, '#8f95a8', 2.5, 0) + rect(0, 556, 800, 6, '#8f95a8', 2.5, 0)
body += lbl(400, 115, 'a line of pylons carrying electricity across a field', 22) + lbl(130, 595 - 10, 'railway track', 22).replace('y="585"', 'y="590"')
put('magnets.electricity-from-magnets.L4', 'spot.4', body + title('Pylons beside a railway track'))

# 42 biomimicry spot.6: earthen pot with beads of water on its damp outside
body = rect(40, 500, 720, 30, WOOD, 4)
cx = 400
body += f'<path d="M{cx-60},160 Q{cx-70},190 {cx-60},210 Q{cx-190},250 {cx-190},370 Q{cx-190},490 {cx-90},500 L{cx+90},500 Q{cx+190},490 {cx+190},370 Q{cx+190},250 {cx+60},210 Q{cx+70},190 {cx+60},160z" fill="#c8794a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += elp(cx, 160, 60, 14, '#a85e34', 5) + elp(cx, 160, 46, 8, '#5a3a22', 3)
body += pth(f'M{cx-150},290 Q{cx-170},380 {cx-120},460', 'none', 8).replace(f'stroke="{INK}"', 'stroke="#e0a070"')
body += f'<path d="M{cx-186},330 Q{cx-186},430 {cx-100},494 L{cx+100},494 Q{cx+186},430 {cx+186},330 Q{cx+120},350 {cx},350 Q{cx-120},350 {cx-186},330z" fill="#8a4a28" opacity=".35"/>'
import random as _r2; _r2.seed(3)
for k in range(26):
    x = cx + _r2.randint(-150, 150); y = _r2.randint(270, 470)
    if ((x - cx) / 185) ** 2 + ((y - 380) / 125) ** 2 < 1: body += drop(x, y, .6)
body += lbl(130, 300, 'damp outside', 22) + arrowl([(180, 310), (260, 340)], INK, 3)
body += lbl(670, 300, 'water beads', 22) + lbl(670, 326, 'on the clay', 22) + arrowl([(630, 335), (560, 380)], INK, 3)
body += lbl(cx, 565, 'an earthen water pot (matka)', 22)
put('making-things.biomimicry.L3', 'spot.6', body + title('A clay pot with a damp outside'))

# 43 houses-and-shelter spot.1: bamboo pandal frame with diagonal poles
def bamboo(x0, y0, x1, y1, w=16):
    dx, dy = x1 - x0, y1 - y0; L_ = math.hypot(dx, dy); ang = math.degrees(math.atan2(dy, dx))
    b = f'<g transform="translate({x0} {y0}) rotate({ang:.1f})">' + rect(0, -w / 2, L_, w, '#c8b64a', 3.5, w / 2)
    n = max(1, int(L_ // 70))
    for k in range(1, n + 1): b += ln(k * L_ / (n + 1), -w / 2, k * L_ / (n + 1), w / 2, '#8a7a22', 2.5)
    return b + '</g>'
body = rect(0, 500, 800, 100, '#c9b48a', 0, 0, 'opacity=".6"')
L, R, T0, B = 120, 680, 130, 500
mid = 400
for (a, b_) in ((L, mid), (mid, R)):
    body += bamboo(a, T0, b_, B) + bamboo(b_, T0, a, B)
body += bamboo(L, T0, R, T0) + bamboo(L, 300, R, 300) + bamboo(L - 20, 500, R + 20, 500)
for x in (L, mid, R): body += bamboo(x, T0 - 30, x, B + 10, 18)
for x in (L, mid, R):
    for y in (T0, 300, 500): body += circ(x, y, 9, '#b9531f', 3)
body += lbl(400, 100, 'bamboo poles tied with rope', 22) + lbl(230, 560, 'diagonal poles tied across', 21) + lbl(560, 560, 'the frame', 21)
body += lbl(740, 300, 'rope', 20) + arrowl([(715, 295), (693, 300)], INK, 3)
put('making-things.houses-and-shelter.L3', 'spot.1', body + title('The bamboo frame of a pandal'))

# 44 materials properties L3 spot.2: temple bell with a rope, ringing lines
body = rect(150, 70, 500, 22, '#8a5a30', 4.5, 3)
bx = 400
body += ln(bx, 92, bx, 150, INK, 6) + circ(bx, 150, 12, BRASS, 4)
body += f'<path d="M{bx-40},160 Q{bx-45},230 {bx-110},350 Q{bx-130},390 {bx-140},420 L{bx+140},420 Q{bx+130},390 {bx+110},350 Q{bx+45},230 {bx+40},160z" fill="{BRASS}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += ellipse_ if False else ''
body += pth(f'M{bx-125},395 L{bx+125},395', 'none', 4) + pth(f'M{bx-62},250 Q{bx-70},290 {bx-92},330', 'none', 7).replace(f'stroke="{INK}"', 'stroke="#fff3b0"')
body += circ(bx, 440, 24, '#8a6a22', 4.5) + ln(bx, 420, bx, 416, INK, 3)
body += ln(bx, 470, bx + 6, 540, '#a98652', 6) + circ(bx + 8, 548, 12, '#a98652', 3.5)
for k, off in enumerate((30, 60, 90)):
    for sgn in (-1, 1):
        x0 = bx + sgn * (150 + off - 10)
        body += f'<path d="M{x0},{330-k*8} q{sgn*18},40 0,{80+k*16}" fill="none" stroke="#4a6fa5" stroke-width="5" stroke-linecap="round" opacity="{1-k*.25}"/>'
body += lbl(bx + 190, 160, 'brass bell', 24, a='start') + lbl(bx - 190, 160, 'rings with a long,', 21, a='end') + lbl(bx - 190, 184, 'clear note', 21, a='end')
body += lbl(bx + 90, 548, 'rope', 21, a='start')
put('materials.properties.L3', 'spot.2', body + title('A temple bell, ringing'))

# 45 properties L4 spot.8: bicycle frame beside a steel I-beam
body = ''
tube = lambda a, b, w=12: ln(*a, *b, INK, w + 6) + ln(*a, *b, '#e8593b', w)
rw, fw = (130, 400), (330, 400)
pts_ = {'bb': (210, 400), 'seat': (180, 300), 'head': (310, 290), 'rear': (90, 400), 'front': (370, 400), 'seatTop': (172, 270), 'hbar': (318, 260)}
for a, b in (('bb', 'seat'), ('seat', 'head'), ('bb', 'head'), ('rear', 'bb'), ('rear', 'seat'), ('head', 'front')):
    body += tube(pts_[a], pts_[b])
body += ln(*pts_['seat'], *pts_['seatTop'], INK, 8) + rect(150, 258, 50, 14, INK, 2, 6) + ln(*pts_['head'], *pts_['hbar'], INK, 8) + pth('M300,258 q20,-10 40,2', 'none', 7)
body += circ(*pts_['bb'], 14, '#9aa0b4', 4) + circ(*pts_['rear'], 9, '#9aa0b4', 3.5) + circ(*pts_['front'], 9, '#9aa0b4', 3.5)
body += lbl(230, 480, 'bicycle frame:', 22) + lbl(230, 506, 'a frame of thin tubes', 21)
ix = 600
body += poly([(ix - 90, 180), (ix + 90, 180), (ix + 90, 215), (ix + 20, 215), (ix + 20, 405), (ix + 90, 405), (ix + 90, 440), (ix - 90, 440), (ix - 90, 405), (ix - 20, 405), (ix - 20, 215), (ix - 90, 215)], '#8f95a8', 5)
body += ln(ix - 80, 192, ix + 80, 192, '#d7dce6', 5) + ln(ix - 80, 428, ix + 80, 428, '#d7dce6', 5)
body += lbl(ix, 150, 'steel I-beam', 24) + lbl(ix, 480, 'cross-section: the shape', 21) + lbl(ix, 506, 'of the capital letter I', 21)
put('materials.properties.L4', 'spot.8', body + title('A bicycle frame and an I-beam'))

# 46 sense-of-self a2.0: funnel lined with filter paper over a tumbler
body = tabletop(500)
cx = 400
body += f'<path d="M{cx-60},400 L{cx-60},500 L{cx+60},500 L{cx+60},400z" fill="#ffffff" fill-opacity=".6" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
body += f'<path d="M{cx-58},470 L{cx+58},470 L{cx+58},498 L{cx-58},498z" fill="{WATER}" opacity=".9"/>'
body += rect(cx - 8, 332, 16, 68, '#e8793b', 4.5, 3)
body += f'<path d="M{cx-130},150 L{cx+130},150 L{cx+10},335 L{cx-10},335z" fill="#e8793b" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += f'<path d="M{cx-112},168 L{cx+112},168 L{cx+4},330 L{cx-4},330z" fill="#fffdf5" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + pth(f'M{cx-112},168 Q{cx},190 {cx+112},168', 'none', 3)
body += ln(cx - 70, 190, cx - 8, 300, '#d9d2b8', 2.5) + ln(cx + 70, 190, cx + 8, 300, '#d9d2b8', 2.5)
body += drop(cx - 3, 395, .9) + drop(cx + 6, 440, .8)
body += lbl(cx + 190, 150, 'funnel', 22, a='start') + lbl(cx + 190, 220, 'filter paper', 22, a='start') + arrowl([(cx + 185, 214), (cx + 70, 200)], INK, 3)
body += lbl(cx + 190, 440, 'tumbler', 22, a='start') + arrowl([(cx + 185, 436), (cx + 66, 440)], INK, 3)
body += lbl(cx - 190, 260, 'pour the mixture in', 22, a='end') + arrowl([(cx - 160, 255), (cx - 90, 190)], INK, 3)
put('mind.sense-of-self.L4', 'setup.a2.0', body + title('A filter that lets some things through'))

# 47 sense-of-self a4.0: six slips in a row
labels = [('ant colony', 'lakhs of ants'), ('banyan', 'many trunks'), ('lichen', 'fungus + alga'), ('aspen grove', 'joined roots'), ('man-of-war', 'joined animals'), ('a person', 'and gut bacteria')]
body = ''
for i, (a, b) in enumerate(labels):
    x = 30 + (i % 3) * 252; y = 150 + (i // 3) * 190
    body += f'<g transform="rotate({(-2,2,-1,1,-2,2)[i]} {x+110} {y+70})">' + rect(x, y, 220, 140, '#fffdf5', 4, 8) + ln(x + 14, y + 52, x + 206, y + 52, '#c9d8ee', 2) + plain(x + 110, y + 44, a, 25, w=800) + plain(x + 110, y + 92, b, 21, w=600) + '</g>'
body += lbl(400, 540, 'six slips, one case on each', 22)
put('mind.sense-of-self.L4', 'setup.a4.0', body + title('Write the six cases on slips'))

# 48 physics-of-sport spot.3: kite on a string, stronger pull in a gust
body = rect(0, 500, 800, 100, '#9ad07a', 0) + rect(0, 60, 800, 440, '#bfe3f5', 0)
kx, ky = 540, 180
body += f'<g transform="rotate(-14 {kx} {ky})"><polygon points="{kx},{ky-90} {kx+55},{ky} {kx},{ky+110} {kx-55},{ky}" fill="#e8593b" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/><polygon points="{kx},{ky-90} {kx+55},{ky} {kx},{ky} " fill="#f6c744" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><line x1="{kx}" y1="{ky-90}" x2="{kx}" y2="{ky+110}" stroke="{INK}" stroke-width="3"/><line x1="{kx-55}" y1="{ky}" x2="{kx+55}" y2="{ky}" stroke="{INK}" stroke-width="3"/></g>'
body += pth(f'M{kx-26},{ky+112} q-30,40 0,70 q30,40 -4,80', 'none', 4)
body += pth(f'M{kx-6},{ky+100} Q{kx-120},{ky+280} 150,500', 'none', 3)
body += rect(130, 490, 40, 14, '#8a5a30', 3.5, 3)
for dy in (-30, 20, 80): body += pth(f'M20,{ky+dy} q40,-16 80,0 t80,0', 'none', 5).replace(f'stroke="{INK}"', 'stroke="#7fb7e6"')
body += arrowl([(200, 150), (270, 150)], '#7fb7e6', 8) + lbl(190, 130, 'wind', 22)
body += arrowl([(kx - 50, ky + 210), (330, 440)], RED, 10).replace('<polyline', '<polyline') + lbl(280, 395, 'a gust: a stronger pull', 22, col=RED) + lbl(280, 421, 'on the string', 22, col=RED)
body += lbl(150, 540, 'string held at the ground', 21, a='start').replace('x="150"', 'x="200"')
put('motion.physics-of-sport.L5', 'spot.3', body + title('A kite pulls harder in a gust'))

# 49 spinning spot.5: cycle wheel with spokes, hub and rim
cx, cy = 400, 320
body = circ(cx, cy, 230, '#2b2f45', 5) + circ(cx, cy, 208, '#c9ced9', 4) + circ(cx, cy, 196, W, 3)
for k in range(36):
    a = math.radians(k * 10)
    body += ln(cx + 22 * math.cos(a + .35), cy + 22 * math.sin(a + .35), cx + 196 * math.cos(a), cy + 196 * math.sin(a), '#6a6f8a', 2)
body += circ(cx, cy, 34, '#9aa0b4', 5) + circ(cx, cy, 14, '#6a6f8a', 3.5)
body += lbl(cx + 340, 100, 'tyre', 22, a='end') + arrowl([(690, 108), (568, 172)], INK, 3)
body += lbl(cx - 210, 560, 'rim', 22) + arrowl([(215, 545), (260, 462)], INK, 3)
body += lbl(cx + 160, 420, 'spokes', 22).replace('x="560"', 'x="560"') + arrowl([(540, 395), (480, 350)], INK, 3)
body += lbl(cx, 410, 'hub', 22) + arrowl([(cx, 392), (cx, 360)], INK, 3)
put('motion.spinning.L3', 'spot.5', body + title('A cycle wheel: hub, spokes and rim'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

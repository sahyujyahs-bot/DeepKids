"""Code-drawn everyday objects, set-up cards and diagrams (batch h522) for Science units. Flat diagrams, made-up simple objects, no real places.
python3 app/build/drawings_py/map_h522.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js, then add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from map_h480 import (poly, rect, circ, elp, pth, ln, txt, plain, tick, cross, sun, notebook, pencil, table, cube, title,
                      CREAM, WATER, GREY, LGREY, PAPER, SKIN, WARN, TICK, CROSS)
from l45_h320 import arrowl, INK, RED, ORG, YEL, PURPLE, BLUE, NIGHT
from map_h443 import GREEN, TAN, SAND, BROWN, W
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
STEEL, DSTEEL = '#c9ced9', '#8d94a8'
def ground(y=470, col='#c9a778'): return rect(30, y, 740, 120, col, 4)

# --- antimatter L5 p1.0: notebook, same / different
body = notebook(120, 70, 560, 470)
body += ln(400, 90, 400, 520, INK, 3) + plain(260, 130, 'same', 30, w=800) + plain(540, 130, 'different', 30, w=800) + ln(130, 150, 670, 150, INK, 3)
body += pencil(650, 500, -35, 80)
put('sci.the-very-small.antimatter.L5', 'setup.p1.0', body + title('Two columns: same and different'))

# --- waves of matter ch1.3: empty table, three designs
tb, c = table(130, 120, [250, 290], 90, 4, None)
body = tb + plain(*c(0, 0), 'Design', 28, w=800).replace('<text', '<text dy="9"') + plain(*c(0, 1), 'How steady?', 28, w=800).replace('<text', '<text dy="9"')
for r, n in enumerate(('1', '2', '3'), 1): body += plain(*c(r, 0), 'Design ' + n, 28).replace('<text', '<text dy="9"')
body += pencil(640, 520, -30, 80)
put('sci.the-very-small.waves-of-matter.L5', 'setup.ch1.3', body + title('Three designs, how steady each was'))

# --- monsoon a3.1: die beside a table with ten rows
def die(x, y, s, n=5):
    b = rect(x, y, s, s, W, 5, 12); p = {5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)]}[n]
    return b + ''.join(circ(x + s * a, y + s * b_, s * .08, INK, 1) for a, b_ in p)
tb, c = table(330, 90, [90, 200, ], 42, 11, None)
body = tb + plain(*c(0, 0), 'Roll', 22, w=800).replace('<text', '<text dy="7"') + plain(*c(0, 1), 'Score', 22, w=800).replace('<text', '<text dy="7"')
for r in range(1, 11): body += plain(*c(r, 0), str(r), 22).replace('<text', '<text dy="7"')
body += die(80, 230, 150) + arrowl([(250, 300), (320, 300)], INK, 5)
body += plain(155, 450, 'roll the die', 24)
put('sci.weather.monsoon-and-oceans.L4', 'setup.a3.1', body + title('A die and a ten-row score table'))

# --- temple tank steps (cells L3 spot.3): green-edged stone steps down into water
body = ''
for k in range(4):
    x = 40 + k * 120; y = 180 + k * 70
    body += rect(x, y, 780 - x, 600 - y, '#c8c0ae', 4) + rect(x, y, 120, 14, '#5fae4a', 3)
body += rect(470, 400, 310, 200, WATER, 0, 0, 'fill-opacity=".8"') + ln(470, 400, 790, 400, INK, 4)
body += ''.join(pth(f'M{500+i*90},{450+j*60} q10,-10 20,0 t20,0', 'none', 3, 'style="stroke:#fff"') for i in range(3) for j in range(2))
body += txt(150, 160, 'stone steps', 24) + txt(480, 150, 'green edge', 24, GREEN) + arrowl([(440, 165), (400, 270)], INK, 4) + txt(630, 380, 'water', 24)
put('sci.what-is-life.cells.L3', 'spot.3', body + title('Green-edged steps into a temple tank'))

# --- brass lamp (consciousness spot.5)
BR, DBR = '#d9a62e', '#a87a14'
body = ground(480) + rect(300, 440, 200, 40, BR, 5, 8) + elp(400, 400, 150, 60, BR, 5)
body += pth('M520,380 q50,-10 100,-50 l30,6 q-30,60 -110,70z', BR, 5) + pth('M270,385 q-90,-20 -70,40 q20,30 80,-10', 'none', 12, f'style="stroke:{DBR}"')
body += rect(626, 322, 40, 14, '#f3e9d0', 3, 4) + '<path d="M646,316 q-18,-26 0,-52 q18,26 0,52z" fill="#ffb300" stroke="#1f2440" stroke-width="3"/>'
body += txt(646, 236, 'new wick', 22) + arrowl([(646, 244), (646, 296)], INK, 3) + txt(170, 340, 'mended handle', 22) + arrowl([(180, 350), (205, 395)], INK, 3)
put('sci.what-is-real.consciousness.L4', 'spot.5', body + title('An old lamp, new wick, mended handle'))
def label(x, y, s, size=22, col=INK, a='middle'): return txt(x, y, s, size, col, a)
def star(x, y, r=14, fill='#f6c744'):
    p = [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return poly(p, fill, 2.5)
def tiles(y0, col='#eadfc4'):
    b = rect(0, y0, 800, 600 - y0, col, 0)
    for k in range(0, 801, 100): b += ln(k, y0, k - 40, 600, '#c9b88f', 3)
    for k in range(y0 + 60, 600, 70): b += ln(0, k, 800, k, '#c9b88f', 3)
    return b + ln(0, y0, 800, y0, INK, 4)

# --- plunger flat on a bathroom floor
body = tiles(400, '#cfe3ea')
body += pth('M300,400 q0,-90 100,-90 q100,0 100,90z', '#d64545', 5) + rect(290, 392, 220, 14, '#a82f2f', 4, 6) + rect(386, 120, 28, 200, '#c8a06a', 4, 8)
body += label(640, 300, 'flat against', 22) + label(640, 326, 'the floor', 22) + arrowl([(600, 340), (520, 390)], INK, 4) + label(190, 250, 'rubber cup', 22) + arrowl([(220, 262), (300, 330)], INK, 4) + label(300, 150, 'handle', 22) + arrowl([(340, 160), (384, 190)], INK, 4)
put('sci.air.air-around-us.L4', 'spot.7', body + title('A plunger pressed flat on the floor'))

# --- ants in a line to a drop of payasam
body = tiles(60)
body += elp(650, 300, 46, 36, '#f3e2b0', 4) + ''.join(circ(px, py, 3, '#b07a3a', 1) for px, py in ((630, 292), (660, 300), (648, 318), (672, 286))) + label(650, 372, 'payasam', 22)
def ant(x, y, ang):
    legs = ''.join(ln(dx, 0, dx - 4, s_ * 13, INK, 2.5) for dx in (-6, 2, 10) for s_ in (-1, 1))
    return f'<g transform="translate({x} {y}) rotate({ang})">{legs}' + elp(-14, 0, 8, 6, '#3a2a22', 2.5) + elp(0, 0, 7, 5, '#3a2a22', 2.5) + elp(13, 0, 10, 7, '#3a2a22', 2.5) + '</g>'
for k in range(7): body += ant(110 + k * 70, 480 - k * 28 + (6 if k % 2 else -6), -22)
body += label(150, 540, 'ants in a line', 22)
put('sci.animals.animal-bodies.L3', 'spot.4', body + title('Ants in a line to a drop of payasam'))

# --- steel spoon and curd bowl on a fridge shelf
body = rect(60, 380, 680, 18, '#cfe9f2', 4) + rect(60, 150, 680, 14, '#cfe9f2', 4) + ln(60, 164, 60, 398, INK, 4) + ln(740, 164, 740, 398, INK, 4)
body += pth('M380,260 h230 q0,100 -115,110 q-115,-10 -115,-110z', '#ffffff', 5) + elp(495, 262, 115, 16, '#fffbea', 4) + rect(445, 368, 100, 12, '#ffffff', 4, 5)
body += label(495, 230, 'curd in a bowl', 22)
body += f'<g transform="translate(120 360) rotate(-6)">' + rect(0, -8, 160, 12, STEEL, 4, 6) + elp(190, -2, 38, 18, STEEL, 4) + '</g>' + label(180, 320, 'steel spoon', 22)
body += label(400, 430, 'fridge shelf', 22)
put('sci.changes.chemical-reactions.L5', 'setup.a1.0', body + title('A steel spoon beside a bowl of curd'))

# --- twisted charger wire in loops
body = rect(40, 380, 720, 160, '#c9a778', 4)
body += pth('M150,430 C260,300 340,300 300,400 C260,500 180,420 280,360 C380,300 460,340 440,420 C420,500 340,450 420,390 C520,320 600,380 560,440 C520,500 470,430 570,420', 'none', 14, f'style="stroke:{INK}"').replace(f'stroke="{INK}"', f'stroke="{INK}"')
body += pth('M150,430 C260,300 340,300 300,400 C260,500 180,420 280,360 C380,300 460,340 440,420 C420,500 340,450 420,390 C520,320 600,380 560,440 C520,500 470,430 570,420', 'none', 8, 'style="stroke:#fff"').replace(f'stroke="{INK}"', 'stroke="#fff"')
body += rect(570, 405, 60, 34, W, 4, 6) + rect(630, 413, 28, 6, STEEL, 3) + rect(630, 427, 28, 6, STEEL, 3) + rect(100, 412, 52, 36, W, 4, 8)
body += label(240, 280, 'white wire in loops', 22) + label(600, 366, 'plug', 22)
put('sci.changes.reversible-and-irreversible.L2', 'spot.3', body + title('A twisted charger wire in loops'))

# --- magnet lifting paper clips out of a mix
def clip(x, y, ang=0, col=STEEL): return f'<g transform="translate({x} {y}) rotate({ang})"><rect x="-14" y="-8" width="28" height="16" rx="8" fill="none" stroke="{DSTEEL}" stroke-width="3.5"/><rect x="-9" y="-4" width="22" height="9" rx="4.5" fill="none" stroke="{DSTEEL}" stroke-width="3"/></g>'
body = ground(480) + elp(400, 480, 300, 40, '#e8dbbf', 4)
import random as _r; _r.seed(3)
for k in range(60): body += circ(160 + _r.random() * 480, 470 + _r.random() * 30, 3, _r.choice(['#f6f1de', '#c9b88f', '#b8a27a']), 1)
body += rect(340, 130, 120, 40, '#7a7f95', 4, 6) + rect(340, 160, 36, 110, RED, 4, 4) + rect(424, 160, 36, 110, '#4a6fa5', 4, 4) + rect(340, 262, 36, 14, '#d9dce6', 3) + rect(424, 262, 36, 14, '#d9dce6', 3)
for x, y, a in ((358, 294, 90), (358, 320, 90), (442, 294, 90), (442, 320, 90), (442, 346, 90)): body += clip(x, y, a)
body += clip(210, 470, 10) + clip(600, 475, -30) + clip(300, 490, 60)
body += label(640, 200, 'magnet', 22) + arrowl([(600, 205), (470, 200)], INK, 4) + label(260, 330, 'paper clips', 22) + arrowl([(300, 322), (338, 308)], INK, 3) + label(600, 540, 'the rest of the mix stays', 22)
put('sci.changes.reversible-and-irreversible.L5', 'setup.ch1.1', body + title('A magnet lifts the clips out'))

# --- fruit salt packet and fizzing glass
body = ground(470, '#c9a778')
body += poly([(110, 470), (130, 250), (310, 250), (330, 470)], '#6bb7c9', 5) + rect(125, 232, 190, 24, '#4e9bb0', 4) + rect(150, 310, 140, 90, W, 3, 6) + plain(220, 350, 'FRUIT', 26, w=800) + plain(220, 383, 'SALT', 26, w=800)
body += poly([(450, 470), (430, 200), (650, 200), (630, 470)], '#e6f4fb', 5, 'fill-opacity=".8"') + poly([(446, 380), (436, 250), (644, 250), (634, 380)], WATER, 0, 'fill-opacity=".6"')
body += ''.join(circ(x, y, r, W, 2.5, 'fill-opacity=".85"') for x, y, r in ((480, 330, 8), (520, 290, 6), (560, 340, 9), (590, 280, 7), (540, 240, 6), (500, 260, 5), (610, 330, 6), (470, 380, 6)))
body += label(220, 530, 'packet', 22) + label(540, 530, 'glass of fizzing water', 22)
put('sci.chemistry.acids-and-bases.L5', 'spot.3', body + title('Fruit salt packet, fizzing water'))

# --- window grille with rust and chipped paint
body = rect(80, 80, 640, 470, '#bfe3f5', 5)
for k in range(8): body += rect(125 + k * 76, 80, 16, 470, '#2f6f55', 4, 4)
body += rect(80, 80, 640, 18, '#2f6f55', 4) + rect(80, 532, 640, 18, '#2f6f55', 4) + rect(80, 300, 640, 16, '#2f6f55', 4)
for x, y in ((133, 200), (209, 400), (361, 120), (437, 440), (589, 250), (133, 480)):
    body += elp(x + 8, y, 16, 34, '#b4531e', 2.5) + elp(x + 8, y + 6, 8, 18, '#d97a35', 0)
for x, y in ((80, 300), (400, 300), (600, 532), (220, 80)): body += elp(x + 20, y + 8, 30, 8, '#b4531e', 2.5)
body += label(400, 585, 'rust patches on a green grille', 22)
put('sci.chemistry.kinds-of-reactions.L5', 'spot.1', body + title('A window grille with rust patches'))

# --- steel pressure cooker on a stove
body = rect(70, 440, 660, 40, '#4b4f60', 5, 8) + rect(130, 430, 540, 18, '#6a6f84', 4, 5)
body += poly([(300, 428), (500, 428), (460, 402), (340, 402)], '#2b2f3f', 4)
body += rect(250, 220, 300, 190, STEEL, 5, 14) + pth('M240,220 q160,-90 320,0z', STEEL, 5) + rect(388, 118, 24, 28, '#2b2f3f', 3.5, 4) + rect(380, 100, 40, 20, DSTEEL, 4, 6)
body += rect(554, 270, 150, 34, '#222436', 4, 14) + rect(180, 280, 70, 24, '#222436', 4, 10)
body += label(640, 340, 'black handle', 22) + label(400, 90, 'whistle', 22) + label(400, 520, 'stove', 22)
put('sci.chemistry.polymers.L4', 'spot.2', body + title('A steel pressure cooker on a stove'))

# --- diya on a shelf in a dark room
body = rect(0, 0, 800, 600, '#15183a', 0)
body += circ(400, 310, 150, '#f6c744', 0, 'fill-opacity=".14"') + circ(400, 310, 90, '#f6c744', 0, 'fill-opacity=".22"')
body += rect(100, 430, 600, 26, '#8a5a2b', 5) + pth('M320,430 q-4,-60 80,-60 q84,0 80,60z', '#c8693a', 5) + elp(400, 370, 80, 12, '#a85227', 4)
body += rect(480, 346, 18, 12, '#f3e9d0', 3, 3) if False else ''
body += pth('M400,366 v-12', 'none', 6, 'style="stroke:#f3e9d0"').replace(f'stroke="{INK}"', 'stroke="#f3e9d0"')
body += '<path d="M400,350 q-30,-50 0,-110 q30,60 0,110z" fill="#ffb300" stroke="#1f2440" stroke-width="4"/><path d="M400,346 q-14,-30 0,-60 q14,30 0,60z" fill="#fff0a0"/>'
body += plain(400, 500, 'a small steady flame in a dark room', 24, '#fff6e0') + plain(400, 40, 'A diya with a steady flame', 28, '#fff6e0', w=800)
put('sci.chemistry.reaction-energy.L5', 'spot.5', body)

# --- clinic signboard
body = rect(60, 130, 680, 330, '#ffffff', 6, 16) + rect(60, 130, 680, 80, '#2a9d8f', 6, 16) + rect(60, 180, 680, 30, '#2a9d8f', 0)
body += plain(400, 190, 'CLINIC', 46, W, w=800) + plain(110, 270, 'Name:', 30, a='start', w=800) + plain(110, 340, 'Timings:', 30, a='start', w=800) + plain(110, 410, 'Address:', 30, a='start', w=800)
for y in (276, 346, 416): body += ln(280, y, 690, y, INK, 3)
body += rect(120, 460, 20, 90, '#8a8fa3', 4) + rect(660, 460, 20, 90, '#8a8fa3', 4)
put('sci.community.neighbourhood-and-help.L2', 'spot.3', body + title('A clinic signboard: name, timings, address'))

# --- line graph with seven points
body = notebook(90, 70, 620, 470, PAPER)
body += ln(170, 130, 170, 470, INK, 4) + ln(170, 470, 660, 470, INK, 4) + plain(140, 300, 'number', 20, a='middle', extra='transform="rotate(-90 140 300)"') + plain(415, 515, 'days', 22)
P7 = [(210, 400), (270, 250), (340, 360), (410, 190), (480, 330), (550, 220), (620, 300)]
body += f'<polyline points="{" ".join(f"{x},{y}" for x, y in P7)}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linejoin="round"/>' + ''.join(circ(x, y, 9, RED, 3) for x, y in P7)
put('sci.ecology.populations.L4', 'setup.p1.2', body + title('Seven points joined by a zigzag line'))

# --- fridge with a star label
body = ground(520, '#c9a778') + rect(250, 60, 300, 460, '#e8eef5', 6, 22) + ln(250, 230, 550, 230, INK, 5) + rect(272, 100, 14, 90, DSTEEL, 3, 6) + rect(272, 260, 14, 130, DSTEEL, 3, 6)
body += rect(330, 280, 190, 120, W, 4, 8) + rect(330, 280, 190, 34, '#2a9d8f', 4, 8) + rect(330, 296, 190, 18, '#2a9d8f', 0) + plain(425, 305, 'STAR LABEL', 17, W, w=800)
body += ''.join(star(362 + i * 36, 352, 15) for i in range(5))
body += label(640, 360, 'star label on', 22) + label(640, 386, 'the fridge door', 22) + arrowl([(590, 360), (532, 345)], INK, 4)
put('sci.energy.sources-and-saving.L5', 'spot.2', body + title('A fridge with a star label on its door'))

# --- solar water heater on a roof
body = rect(0, 480, 800, 120, '#d9d3c4', 5) + ln(0, 480, 800, 480, INK, 5)
body += rect(300, 150, 260, 70, STEEL, 5, 30) + circ(560, 185, 0, W, 0) + rect(360, 220, 14, 50, DSTEEL, 3) + rect(486, 220, 14, 50, DSTEEL, 3) + label(430, 135, 'water tank', 22)
for i in range(2):
    x = 130 + i * 210; body += poly([(x, 470), (x + 190, 470), (x + 190, 280), (x, 280)], '#27407a', 5) if False else ''
body += poly([(150, 470), (580, 470), (580, 280), (150, 280)], '#27407a', 5)
for k in range(1, 5): body += ln(150 + k * 86, 280, 150 + k * 86, 470, '#8aa4d6', 3)
for k in range(1, 3): body += ln(150, 280 + k * 63, 580, 280 + k * 63, '#8aa4d6', 3)
body += pth('M430,270 V222 M240,280 V222', 'none', 6) if False else ''
body += plain(365, 385, 'panels', 24, W, w=800) + label(400, 540, 'flat roof', 22) + label(650, 300, 'sun', 22) + sun(690, 220, 28)
put('sci.energy.sources-and-saving.L5', 'spot.6', body + title('A solar water heater on a flat rooftop'))

# --- green and blue bins outside a shop
body = rect(0, 100, 800, 330, '#f3d9b0', 0) + rect(0, 430, 800, 170, '#9aa0b4', 0) + ln(0, 430, 800, 430, INK, 5)
body += poly([(60, 100), (740, 100), (780, 170), (20, 170)], '#e8593b', 5) + rect(120, 200, 240, 230, '#cfe9f2', 4) + rect(480, 200, 160, 230, '#8a5a2b', 4)
def bin_(x, col, lid): return poly([(x, 380), (x + 180, 380), (x + 165, 560), (x + 15, 560)], col, 5) + rect(x - 8, 360, 196, 28, lid, 5, 8) + rect(x + 70, 340, 40, 20, lid, 4, 8)
body += bin_(180, '#2f9e44', '#1f7a33') + bin_(420, '#2f6fd0', '#1f4fa0')
put('sci.environment.caring.L1', 'spot.1', body + title('A green bin and a blue bin outside a shop'))

# --- potato with a green side and a sprout
body = ground(500, '#c9a778')
body += pth('M180,380 q-30,-120 120,-160 q150,-40 260,40 q90,70 20,170 q-110,70 -280,0 q-100,-10 -120,-50z', '#c9a067', 6)
body += '<clipPath id="pt"><path d="M180,380 q-30,-120 120,-160 q150,-40 260,40 q90,70 20,170 q-110,70 -280,0 q-100,-10 -120,-50z"/></clipPath><g clip-path="url(#pt)">' + pth('M120,200 L330,200 q50,60 -20,130 q-60,60 -50,120 L120,450z', '#9cc24a', 0, 'fill-opacity=".9"') + '</g>'
body += pth('M180,380 q-30,-120 120,-160 q150,-40 260,40 q90,70 20,170 q-110,70 -280,0 q-100,-10 -120,-50z', 'none', 6)
body += pth('M520,240 q10,-40 40,-60', 'none', 12, 'style="stroke:#e8e0a0"').replace(f'stroke="{INK}"', 'stroke="#e8e0a0"') + pth('M520,240 q10,-40 40,-60', 'none', 3)
body += ''.join(circ(x, y, 3, '#7a5a2b', 1) for x, y in ((420, 300), (470, 360), (360, 400), (500, 300), (330, 330)))
body += label(200, 170, 'green side', 22) + arrowl([(230, 180), (260, 260)], INK, 4) + label(620, 170, 'small sprout', 22) + arrowl([(600, 180), (565, 200)], INK, 4)
put('sci.food.food-safety.L5', 'spot.6', body + title('A potato with a green side and a sprout'))

# --- ceiling fan blade from the side with air arrows
body = rect(0, 0, 800, 60, '#e8dfc8', 0) + rect(380, 60, 40, 80, DSTEEL, 4, 6) + circ(400, 160, 40, '#8d94a8', 5)
body += rect(440, 178, 300, 20, '#e9d3a2', 5, 10) + rect(60, 178, 300, 20, '#e9d3a2', 5, 10)
for x in (210, 330, 470, 590): body += arrowl([(x, 290), (x, 430)], BLUE, 6)
body += label(400, 520, 'the turning blades push the air down', 24) + label(650, 150, 'fan blade', 22) + arrowl([(630, 160), (600, 176)], INK, 3)
put('sci.forces.flight.L5', 'spot.2', body + title('A ceiling fan seen from the side'))

# --- compass on a table with a magnet far away on a ruler
body = rect(30, 380, 740, 160, '#c9a778', 4)
body += rect(70, 440, 660, 56, '#f3e9a0', 4, 4) + ''.join(ln(100 + k * 20, 440, 100 + k * 20, 440 + (28 if k % 5 == 0 else 16), INK, 2.5) for k in range(0, 31))
body += circ(190, 300, 90, '#e8eef5', 5) + circ(190, 300, 74, W, 3) + poly([(190, 300 - 60), (178, 300), (202, 300)], RED, 3) + poly([(190, 300 + 60), (178, 300), (202, 300)], '#d9dce6', 3) + circ(190, 300, 6, INK, 1)
body += rect(570, 340, 130, 44, '#7a7f95', 4, 4) + rect(570, 340, 64, 44, RED, 4, 4) + rect(634, 340, 66, 44, '#4a6fa5', 4, 4)
body += label(190, 180, 'compass', 24) + label(635, 320, 'magnet', 24) + label(400, 535, 'ruler', 22)
put('sci.forces.four-forces.L5', 'setup.a2.1', body + title('A compass, with a magnet far away'))

# --- worn hollow in a stone temple step
body = rect(0, 0, 800, 600, '#fff6e0', 0)
body += poly([(0, 460), (0, 330), (380, 330), (380, 460)], '#b9b0a0', 5) if False else ''
body += pth('M60,520 V380 H300 q100,50 200,0 H740 V520z', '#c8c0ae', 6) + rect(60, 520, 680, 50, '#a79f8d', 5)
body += label(400, 300, 'smooth hollow worn in the middle', 24) + arrowl([(400, 312), (400, 392)], INK, 4) + label(160, 360, 'flat edge', 22) + label(650, 360, 'flat edge', 22)
body += label(400, 470, 'stone step', 24)
put('sci.forces.friction.L4', 'spot.6', body + title('A stone step worn into a hollow'))

# --- poster of fifteen levers sorted into three columns
def lever(x, y, cls, s=.55):
    f = {1: 0, 2: 1, 3: 2}[cls]; px = {1: 0, 2: 100, 3: -100}[cls]
    b = f'<g transform="translate({x} {y}) scale({s})">' + rect(-110, -8, 220, 16, '#c8a06a', 5, 4) + poly([(px - 18, 36), (px + 18, 36), (px, 8)], DSTEEL, 5)
    load = {1: -70, 2: 0, 3: 100}[cls]; eff = {1: 90, 2: 100, 3: 30}[cls] if False else {1: 90, 2: 100, 3: 0}[cls]
    return b + '</g>'
cols = (('Class 1', 'fulcrum in the middle'), ('Class 2', 'load in the middle'), ('Class 3', 'effort in the middle'))
body = rect(40, 80, 720, 490, PAPER, 5, 10)
for i, (h, d) in enumerate(cols):
    cx = 160 + i * 240; body += rect(cx - 100, 98, 200, 60, '#dfe9f7', 3, 8) + plain(cx, 126, h, 24, w=800) + plain(cx, 148, d, 14)
    for k in range(5): body += rect(cx - 90, 175 + k * 78, 180, 62, W, 3, 6) + plain(cx, 213 + k * 78, 'lever ' + str(i * 5 + k + 1), 18)
put('sci.forces.simple-machines.L5', 'setup.p1.2', body + title('Fifteen levers sorted into three columns'))

# --- sacks of rice of many colours
body = ground(520, '#c9a778')
cols = (('#f6f1de', 'white'), ('#b5532f', 'red'), ('#3a2a3a', 'black'), ('#a87a4a', 'brown'))
for i, (c, n) in enumerate(cols):
    x = 80 + i * 170
    body += pth(f'M{x},520 q-8,-190 10,-250 h120 q18,60 10,250z', '#d8c08a', 5) + elp(x + 70, 270, 62, 18, c, 4)
    body += ''.join(elp(x + 20 + (k * 37 % 100), 268 + (k * 11 % 8) - 4, 6, 3, c, 1, 20 * k) for k in range(8))
    body += label(x + 70, 570, n, 22) + rect(x + 25, 360, 90, 60, '#fff6e0', 2.5, 4)
put('sci.frontiers.gene-editing.L4', 'spot.1', body + title('Sacks of rice of many colours'))

# --- spring onion base in water
body = ground(530, '#c9a778')
body += poly([(300, 530), (310, 280), (490, 280), (500, 530)], '#e6f4fb', 5, 'fill-opacity=".85"') + poly([(305, 400), (310, 330), (490, 330), (497, 400)], WATER, 0, 'fill-opacity=".55"') if False else ''
body += poly([(290, 520), (300, 300), (500, 300), (510, 520)], '#e6f4fb', 5, 'fill-opacity=".8"') + poly([(296, 430), (300, 350), (500, 350), (504, 430)], WATER, 0, 'fill-opacity=".6"') + ln(300, 350, 500, 350, '#2a7fb8', 3)
for k, x in enumerate((360, 380, 400, 420, 440)): body += pth(f'M{x},350 q{(k-2)*-8},50 {(k-2)*10},{80+k%2*20}', 'none', 3, 'style="stroke:#f3ecd0"').replace(f'stroke="{INK}"', 'stroke="#d8cfa8"')
body += elp(400, 330, 54, 28, '#f3f1e2', 4) + pth('M370,310 q10,-130 -30,-250', 'none', 18, 'style="stroke:#2f9e44"').replace(f'stroke="{INK}"', 'stroke="#2f9e44"') + pth('M400,306 q0,-130 20,-260', 'none', 18).replace(f'stroke="{INK}"', 'stroke="#3fae54"') + pth('M430,310 q10,-100 70,-200', 'none', 18).replace(f'stroke="{INK}"', 'stroke="#2f9e44"')
body += label(150, 120, 'new green leaves', 22) + arrowl([(210, 130), (340, 100)], INK, 3) + label(150, 450, 'roots in water', 22) + arrowl([(230, 440), (350, 400)], INK, 3) + label(640, 340, 'white base', 22) + arrowl([(580, 335), (460, 332)], INK, 3)
put('sci.frontiers.medicine-of-tomorrow.L4', 'spot.5', f'<g transform="translate(0 55)">{body}</g>' + title('A spring onion base in water'))

# --- rooftop water tank with a pipe down the wall
body = rect(0, 560, 800, 40, '#9aa0b4', 4) + rect(200, 240, 400, 320, '#f3d9b0', 5) + rect(180, 225, 440, 22, '#d9d3c4', 5)
for k in range(3): body += rect(250 + k * 110, 300, 70, 90, '#bfe3f5', 4)
body += rect(260, 90, 160, 135, '#2b2f45', 5, 14) + rect(250, 80, 180, 22, '#3b405a', 5, 8) + rect(250, 218, 20, 12, '#d9d3c4', 0) + ln(280, 120, 280, 205, '#4b5070', 3) + ln(410, 120, 410, 205, '#4b5070', 3)
body += rect(510, 140, 18, 220, DSTEEL, 4, 2) if False else ''
body += pth('M420,200 h110 v370', 'none', 14, 'style="stroke:#4a6fa5"').replace(f'stroke="{INK}"', 'stroke="#4a6fa5"') + pth('M420,200 h110 v370', 'none', 3, 'style="opacity:.0"')
body += label(130, 130, 'water tank', 22) + arrowl([(180, 140), (252, 160)], INK, 3) + label(690, 380, 'pipe down', 22) + label(690, 408, 'the wall', 22) + arrowl([(640, 395), (545, 395)], INK, 3)
put('sci.gravity.falling.L3', 'spot.1', body + title('A rooftop tank with a pipe down the wall'))

# --- lift sign
body = rect(0, 0, 800, 600, '#cfd4de', 0) + rect(100, 160, 600, 280, '#8d94a8', 6, 8) + rect(120, 180, 560, 240, '#f2f2ee', 4, 4)
body += plain(400, 275, 'Capacity: 8 persons', 40, w=800) + plain(400, 345, '544 kg', 52, w=800)
body += ''.join(circ(x, y, 7, DSTEEL, 2.5) for x, y in ((135, 195), (665, 195), (135, 405), (665, 405)))
put('sci.gravity.weight-and-mass.L3', 'spot.3', body + title('The sign on a lift wall'))

# --- vial label with a pale square inside a darker circle
body = ground(520, '#c9a778')
body += rect(330, 100, 140, 40, '#d64545', 5, 8) + rect(345, 140, 110, 30, '#cfe9f2', 5, 4) + pth('M338,170 h124 v300 q0,40 -40,40 h-44 q-40,0 -40,-40z', '#e6f4fb', 5, 'fill-opacity=".85"')
body += rect(338, 230, 124, 180, W, 3) + circ(400, 320, 50, '#4a6fa5', 3) + rect(374, 294, 52, 52, '#dfe9f7', 3) + label(400, 450, 'vial', 22) if False else ''
body += pth('M338,170 h124 v300 q0,40 -40,40 h-44 q-40,0 -40,-40z', '#e6f4fb', 5) + rect(338, 235, 124, 170, W, 3) + circ(400, 320, 52, '#4a6fa5', 3) + rect(376, 296, 48, 48, '#dfe9f7', 3)
body += label(640, 320, 'pale square inside', 22) + label(640, 346, 'a darker circle', 22) + arrowl([(540, 330), (466, 322)], INK, 3)
put('sci.health.diseases-and-medicines.L4', 'spot.5', body + title('A vial label'))

# --- two bowls and a heap of beans
body = rect(30, 100, 740, 460, '#c9a778', 4)
body += circ(200, 330, 110, W, 5) + circ(200, 330, 80, '#f1ede0', 3) + circ(600, 330, 110, W, 5) + circ(600, 330, 80, '#f1ede0', 3)
import random as _r2; _r2.seed(7)
body += ''.join(elp(386 + _r2.random() * 40 - 20 + (k % 7) * 2, 440 + _r2.random() * 40 - 20, 9, 5, _r2.choice(['#a85a3a', '#c98b5a', '#8a4a2a']), 2, _r2.random() * 180) for k in range(36)) if False else ''
for k in range(45):
    a = _r2.random() * 6.28; r = _r2.random() ** .5 * 70
    body += elp(400 + math.cos(a) * r, 430 + math.sin(a) * r * .55, 10, 6, _r2.choice(['#a85a3a', '#c98b5a', '#8a4a2a']), 2.5, _r2.random() * 180)
body += label(200, 480, 'bowl', 22) + label(600, 480, 'bowl', 22) + label(400, 545, 'heap of beans', 22)
put('sci.health.medicines-and-poisons.L5', 'setup.g1.1', body + title('Two bowls and a heap of beans'))

# --- strip of tablets in a steel box beside a thermometer
body = rect(30, 420, 740, 130, '#c9a778', 4)
body += rect(70, 280, 330, 150, STEEL, 5, 12) + rect(70, 280, 330, 36, DSTEEL, 5, 12) + rect(90, 330, 290, 80, '#e6f4fb', 3, 4)
for k in range(5): body += circ(120 + k * 56, 370, 18, W, 3) + circ(120 + k * 56, 370, 8, '#f3e2b0', 0)
body += rect(480, 310, 240, 28, '#fffdf5', 4, 14) + circ(480, 324, 22, RED, 4) + rect(480, 320, 140, 8, RED, 0) + ''.join(ln(630 + k * 18, 312, 630 + k * 18, 324 + (6 if k % 2 == 0 else 0), INK, 2) for k in range(5))
body += label(235, 260, 'strip of tablets in a steel box', 22) + label(600, 380, 'thermometer', 22)
put('sci.how-we-know.stories-of-discovery.L3', 'spot.1', body + title('Tablets in a steel box, a thermometer'))

# --- twenty-two slips in a heap with a banknote beside
body = rect(30, 120, 740, 420, '#c9a778', 4)
import random as _r3; _r3.seed(11)
for k in range(22):
    a = _r3.random() * 6.28; r = _r3.random() ** .6 * 105
    body += f'<g transform="translate({220 + math.cos(a) * r:.0f} {330 + math.sin(a) * r * .65:.0f}) rotate({_r3.random() * 180:.0f})">' + rect(-34, -20, 68, 40, W, 3, 3) + ln(-24, -6, 24, -6, '#c9d8ee', 2) + ln(-24, 6, 24, 6, '#c9d8ee', 2) + '</g>'
body += rect(480, 270, 240, 120, '#b9d9a0', 5, 6) + rect(494, 284, 212, 92, 'none', 2.5, 4) + circ(600, 330, 28, '#d9ecc0', 3) + ''.join(ln(504, 300 + k * 16, 560, 300 + k * 16, INK, 2) for k in range(4))
body += label(220, 480, '22 slips', 24) + label(600, 430, 'banknote', 24)
put('sci.india.national-identity.L5', 'setup.a2.0', body + title('Twenty-two slips and a banknote'))

# --- phone slightly off centre on a round charger
body = rect(0, 0, 800, 600, '#c9a778', 0)
body += circ(380, 310, 190, '#3b405a', 6) + circ(380, 310, 150, '#4b5070', 4) + circ(380, 310, 20, '#6a6f8a', 3)
body += f'<g transform="translate(420 330) rotate(8)">' + rect(-80, -150, 160, 300, '#2b2f45', 5, 22, 'fill-opacity=".92"') + rect(-68, -126, 136, 252, '#9fd0f0', 3, 6) + circ(0, 135, 7, '#6a6f8a', 1.5) + '</g>'
body += ln(380, 120, 380, 500, '#fff6e0', 2, '6 6') + ln(190, 310, 570, 310, '#fff6e0', 2, '6 6')
body += label(160, 520, 'round charger', 22) + label(650, 130, 'phone a little', 22) + label(650, 156, 'off the centre', 22)
put('sci.magnets.electricity-from-magnets.L5', 'spot.4', body + title('A phone on a round charger, off centre'))

# --- cupboard door with a magnet catch on its frame
body = rect(30, 70, 740, 500, '#d8bd8a', 0) + rect(60, 80, 80, 460, '#8a5a2b', 5) + rect(300, 80, 20, 460, '#8a5a2b', 5)
body += rect(140, 90, 160, 440, '#c8924e', 5, 6) + rect(160, 110, 120, 400, '#d6a566', 3, 6)
body += rect(320, 90, 340, 440, '#c8924e', 5, 6) + rect(342, 110, 296, 400, '#d6a566', 3, 6) + rect(330, 280, 12, 60, DSTEEL, 3, 4)
body += rect(300, 276, 30, 28, '#7a7f95', 4, 3) + rect(300, 276, 14, 28, RED, 3, 3) if False else ''
body += rect(298, 196, 22, 34, '#7a7f95', 4, 3) + rect(298, 196, 22, 16, RED, 3, 3) + rect(321, 198, 8, 30, DSTEEL, 3, 2)
body += label(450, 190, 'small magnet', 22) + label(450, 216, 'catch', 22) + arrowl([(380, 205), (332, 212)], INK, 3)
put('sci.magnets.magnets-and-materials.L3', 'spot.0', body + title('A cupboard door held by a magnet catch'))

# --- water drop on a leaf magnifying the veins
body = rect(0, 0, 800, 600, '#fff6e0', 0)
body += pth('M60,420 C200,100 600,100 740,420 C600,520 200,520 60,420z', '#5fae4a', 5) + pth('M70,420 H730', 'none', 6, 'style="stroke:#3d8a3a"').replace(f'stroke="{INK}"', 'stroke="#3d8a3a"')
for k in range(-4, 5):
    if k: body += pth(f'M{400+k*40},420 L{400+k*78},{420-(5-abs(k))*28}', 'none', 3, 'style="stroke:#3d8a3a"').replace(f'stroke="{INK}"', 'stroke="#3d8a3a"') + pth(f'M{400+k*40},420 L{400+k*78},{420+(5-abs(k))*22}', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#3d8a3a"')
body += circ(400, 420, 80, '#e6f4fb', 5, 'fill-opacity=".6"') + '<clipPath id="dr"><circle cx="400" cy="420" r="77"/></clipPath><g clip-path="url(#dr)"><g transform="translate(400 420) scale(2.2) translate(-400 -420)">' + ''.join(pth(f'M{400+k*40},420 L{400+k*78},{420-(5-abs(k))*28}', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#2a6e2a"') + pth(f'M{400+k*40},420 L{400+k*78},{420+(5-abs(k))*22}', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#2a6e2a"') for k in range(-4, 5) if k) + pth('M70,420 H730', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#2a6e2a"') + '</g></g>'
body += label(640, 160, 'water drop', 24) + arrowl([(600, 175), (470, 360)], INK, 4) + label(400, 570, 'the veins look bigger inside the drop', 24)
put('sci.light.refraction.L5', 'spot.0', body + title('A water drop on a leaf'))

# --- a street at night: orange lamp and white lamp
body = rect(0, 0, 800, 600, '#15183a', 0) + rect(0, 470, 800, 130, '#3b405a', 0) + ln(0, 470, 800, 470, '#6a6f8a', 4)
for x, col in ((220, '#ff9a2e'), (580, '#f4f8ff')):
    body += circ(x, 190, 150, col, 0, 'fill-opacity=".14"') + circ(x, 190, 85, col, 0, 'fill-opacity=".25"') + rect(x - 8, 150, 16, 330, '#6a6f8a', 4) + rect(x - 40, 120, 80, 34, '#3b405a', 4, 10) + elp(x, 162, 38, 12, col, 3)
body += plain(220, 540, 'orange lamp', 24, '#fff6e0') + plain(580, 540, 'white lamp', 24, '#fff6e0') + plain(400, 40, 'Two lamps on a street at night', 28, '#fff6e0', w=800)
put('sci.light.light-fingerprints.L5', 'spot.2', body)

# --- chandelier and rainbow spots on a wall
body = rect(0, 0, 800, 600, '#f3ecd8', 0) + rect(0, 520, 800, 80, '#c9b88f', 0)
body += ln(400, 0, 400, 130, INK, 4) + rect(350, 130, 100, 24, '#c9a64a', 4, 8)
for k in range(-3, 4): body += ln(400 + k * 18, 154, 400 + k * 40, 230, INK, 2.5) + poly([(400 + k * 40, 222), (400 + k * 40 - 9, 246), (400 + k * 40, 270), (400 + k * 40 + 9, 246)], '#dff2ff', 3, 'fill-opacity=".9"')
RB = ['#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3']
for k in range(14):
    x = 110 + (k * 137) % 590; y = 300 + (k * 71) % 190
    body += ''.join(circ(x + i * 12 - 30, y + i * 2, 9, RB[i], 0, 'fill-opacity=".85"') for i in range(6)) if k % 3 == 0 else circ(x, y, 12, RB[k % 6], 0, 'fill-opacity=".85"')
body += label(130, 80, 'glass chandelier', 22, a='start') + label(130, 560, 'little rainbow spots on the wall', 22, a='start')
put('sci.light.colour.L3', 'spot.2', body + title('Rainbow spots from a glass chandelier'))

# --- dots of four colours in four curved lines
body = notebook(90, 70, 620, 470, PAPER)
for i, c in enumerate(('#e8593b', '#f6c744', '#4aa3df', '#8a4fb3')):
    y0 = 160 + i * 90
    body += ''.join(circ(150 + k * 56, y0 + 40 * math.sin(k * .55 + i * .6), 12, c, 3) for k in range(10))
put('sci.light.light-in-space.L4', 'setup.p1.2', body + title('Dots of four colours in four curved lines'))

#MAIN
if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + ".svg"), "w").write(v)
    print(len(out), "drawings")

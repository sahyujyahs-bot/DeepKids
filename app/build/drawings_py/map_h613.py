"""Code-drawn set-up cards and 'spot it' pictures (batch h613) for Science units. Flat diagrams of everyday things; nothing here is a real place.
python3 app/build/drawings_py/map_h613.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js, then add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from map_h480 import (poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, pencil, notebook, table, sun, W, INK, RED, ORG, YEL, BLUE, GREEN, BROWN, SAND, WATER, PAPER, CREAM, GREY, LGREY, TICK, CROSS, WARN, SKIN, T)
from insects_l3 import wrap
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
WOOD = '#c9a778'
def tabletop(y=470): return rect(0, y, 800, 130, WOOD, 4)
def note(x, y, col='#ffe066', s=''):
    return rect(x, y, 78, 78, col, 3.5, 3) + (plain(x + 39, y + 46, s, 20, w=700) if s else '')
def cupP(x, y, w=130, h=150, col='#f4f4f4'):   # paper cup: wider top
    return poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 22, y), (x - w / 2 + 22, y)], col, 4) + ln(x - w / 2 + 6, y - h + 22, x + w / 2 - 6, y - h + 22, '#e8793b', 6)
def cupPl(x, y, w=130, h=150): return poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 18, y), (x - w / 2 + 18, y)], '#d5eefb', 4) + ln(x - w / 2 + 14, y - h + 18, x - w / 2 + 28, y - 18, W, 4)
def tumbler(x, y, w=110, h=140, col='#c9ced9'): return poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 10, y), (x - w / 2 + 10, y)], col, 4) + ln(x - w / 2 + 14, y - h + 16, x - w / 2 + 22, y - 22, W, 4)

# --- equilibrium L5 c1.1
U = 'sci.chemistry.equilibrium.L5'
b = tabletop(440) + cupP(330, 440, 110, 130) + txt(330, 490, 'paper cup', 24) + cupPl(470, 440, 110, 130) + txt(470, 490, 'plastic cup', 24)
b += note(50, 362, '#ffe066') + note(135, 362, '#ffe066') + note(92, 284, '#ffe066') + txt(135, 262, 'group 1', 22)
b += note(590, 362, '#9be3a8') + note(675, 362, '#9be3a8') + note(632, 284, '#9be3a8') + txt(675, 262, 'group 2', 22)
put(U, 'setup.c1.1', b + title('Sticky notes in two groups'))

# --- community L4 ch1.1
U = 'sci.community.community-and-helpers.L4'
b = tabletop(330)
for i, (x, y) in enumerate(((100, 400), (160, 420), (215, 392), (130, 465), (190, 475), (245, 445), (105, 530), (170, 535), (235, 520))): b += circ(x, y, 26, '#f6c744', 3.5) + circ(x, y, 15, '#f9dc84', 2)
b += txt(170, 585, 'pile of tokens', 23)
b += rect(340, 470, 110, 54, '#c0584a', 4, 6) + rect(369, 395, 52, 78, '#8b4b3f', 4, 8) + rect(360, 380, 70, 24, '#8b4b3f', 4, 8) + txt(395, 565, 'stamp', 23)
b += rect(520, 390, 230, 160, '#e8793b', 4, 8) + rect(535, 400, 200, 140, PAPER, 3, 4) + ''.join(ln(550, 438 + k * 30, 720, 438 + k * 30, '#c9d8ee', 2) for k in range(3)) + txt(635, 585, 'notebook', 23)
put(U, 'setup.ch1.1', b + title("The fair officer's table"))

# --- biodiversity L4 a3.2 register
U = 'sci.ecology.biodiversity.L4'
b = rect(90, 80, 620, 470, PAPER, 4, 10)
b += plain(400, 125, 'Register', 30, w=800)
rows = (('Drawing', 'draw it here'), ('Name', ''), ('Place', ''), ('Helper', ''))
b += rect(120, 150, 250, 190, '#ffffff', 3, 4) + plain(245, 250, 'drawing', 22, col='#7a7f99', w=500)
for i, (h, _) in enumerate(rows[1:]):
    y = 170 + i * 62
    b += plain(400, y + 10, h + ':', 24, a='start', w=700).replace('x="400"', 'x="400"') + ln(500, y + 14, 680, y + 14, INK, 2.5)
b += pencil(300, 450, -8, 150)
put(U, 'setup.a3.2', b + title('A page in the register'))

# --- biodiversity L4 p1.1 count sheet
b = rect(70, 70, 660, 480, PAPER, 4, 10)
cols = ('Kind', 'Count')
b += rect(70, 70, 660, 56, '#dfe9f7', 4, 10) + plain(210, 108, 'Kind', 26, w=800) + plain(520, 108, 'Tally marks', 26, w=800) + ln(350, 70, 350, 550, INK, 3)
def tally(x, y, n):
    s = ''
    for g in range(n // 5):
        for k in range(4): s += ln(x + g * 70 + k * 12, y - 16, x + g * 70 + k * 12, y + 16, INK, 4)
        s += ln(x + g * 70 - 6, y + 10, x + g * 70 + 42, y - 10, INK, 4)
    r = n % 5
    for k in range(r): s += ln(x + (n // 5) * 70 + k * 12, y - 16, x + (n // 5) * 70 + k * 12, y + 16, INK, 4)
    return s
for i, (nm, n) in enumerate((('kind 1', 7), ('kind 2', 3), ('kind 3', 5), ('kind 4', 2))):
    y = 180 + i * 90
    b += ln(70, y + 45, 730, y + 45, INK, 2.5) if i < 3 else ''
    b += plain(210, y + 8, nm, 24, w=600) + tally(400, y, n)
put(U, 'setup.p1.1', b + title('A count sheet with tally marks'))

# --- cycles L5 g2.0
U = 'sci.ecology.cycles-and-decomposers.L5'
b = tabletop(430)
def card(x, y, rot, s='', col=PAPER): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-90, -60, 180, 120, col, 4, 8) + (plain(0, 6, s, 24, w=700) if s else '') + '</g>'
b += card(380, 410, -6) + card(420, 400, 5) + card(400, 385, -2) + card(400, 360, 0, '', '#ffffff')
b += f'<g transform="translate(400 340)">' + rect(-100, -66, 200, 132, '#ffffff', 4, 8) + plain(0, -8, 'Used', 30, w=800) + plain(0, 28, 'tea leaves', 30, w=800) + '</g>'
b += txt(400, 530, 'a pile of cut-out cards', 22)
put(U, 'setup.g2.0', b + title('The top card'))

# --- microcontrollers L5 g1.0
U = 'sci.electricity.microcontrollers.L5'
b = tabletop(540)
for i in range(24):
    r, c = divmod(i, 6); job = (r + c) % 2 == 0
    x, y = 70 + c * 112, 80 + r * 112
    b += f'<g transform="translate({x+48} {y+48}) rotate({[-3,2,-2,3,-1,2][(i*5)%6]})">' + rect(-48, -48, 96, 96, '#ffe9a8' if job else '#bfe3f5', 3.5, 8) + plain(0, 8, 'JOB' if job else 'SENSOR', 22 if job else 19, w=800) + '</g>'
b += txt(400, 580, '24 cards: 12 marked JOB, 12 marked SENSOR', 22)
put(U, 'setup.g1.0', b + title('The card pack'))

# --- stored energy L5 a2.1 marble on upturned bowl
U = 'sci.energy.stored-energy.L5'
b = tabletop(470)
b += pth('M200,470 L240,330 Q400,290 560,330 L600,470 Z', '#c9ced9', 4) + elp(400, 322, 160, 26, '#dfe3ec', 4) + ln(260, 420, 540, 420, W, 4)
b += circ(400, 282, 22, '#4aa3df', 4) + ln(392, 272, 396, 266, W, 4)
b += txt(400, 232, 'marble on the base of the upturned bowl', 22) + txt(400, 530, 'steel bowl, upside down', 22)
put(U, 'setup.a2.1', b + title('A marble that falls at a touch'))

# --- stored energy L5 ch1.1 tape on floor
b = rect(0, 330, 800, 270, '#d9c8a8', 4)
for k in range(8): b += ln(k * 120, 330, k * 120 - 40, 600, '#c4b090', 2)
b += rect(60, 380, 660, 46, '#f6c744', 4, 4) + ''.join(ln(60 + k * 22, 380, 60 + k * 22, 380 + (28 if k % 5 == 0 else 14), INK, 2) for k in range(1, 30))
b += ln(70, 330, 70, 470, RED, 6) + txt(70, 322, 'launch mark', 22, a='start') .replace('x="70"', 'x="70"') + circ(560, 355, 24, '#ffffff', 4) + pth('M545,345 q8,-8 18,-2 M548,362 q10,6 20,-4', 'none', 2.5, 'style="stroke:#9aa0b4"').replace('stroke="#1f2440"', 'stroke="#9aa0b4"')
b += txt(560, 305, 'landed paper ball', 22) + ln(560, 380, 560, 470, RED, 6) + txt(400, 510, 'measuring tape along the floor', 22)
b += H.arrowl([(80, 455), (550, 455)], INK, 4) + txt(315, 450, 'distance to measure', 21).replace('y="450"', 'y="445"')
put(U, 'setup.ch1.1', b + title('Measure the throw'))

# --- pollution L3 a1.2 two cloths
U = 'sci.environment.pollution.L3'
b = tabletop(480)
b += poly([(80, 200), (350, 190), (360, 420), (70, 430)], '#fdfdfd', 4) + poly([(450, 190), (720, 200), (730, 430), (440, 420)], '#fdfdfd', 4)
b += pth('M110,260 Q200,250 250,300 T330,330 L320,360 Q230,350 190,330 T100,300 Z', '#6b6f80', 3, 'opacity=".85"')
b += pth('M500,300 Q560,296 640,310', 'none', 14, 'style="stroke:#f1efe8" opacity=".8"').replace('stroke="#1f2440"', 'stroke="#ebe8e0"')
b += txt(215, 470, 'dark grey streak', 23) + txt(585, 470, 'almost white', 23) + txt(215, 540, 'cloth 1', 22) + txt(585, 540, 'cloth 2', 22)
put(U, 'setup.a1.2', b + title('Two cloths side by side'))

# --- pollution L5 a2.0 bag with slips
U = 'sci.environment.pollution.L5'
b = tabletop(420)
b += poly([(100, 440), (110, 250), (150, 235), (330, 235), (370, 250), (380, 440)], '#e8f4fb', 4) + pth('M150,235 q-10,-60 -4,-80 M330,235 q10,-60 4,-80 M146,155 q100,-30 188,0', 'none', 4)
b += ln(200, 300, 200, 420, W, 4) + txt(240, 490, 'clean plastic carry bag', 22)
for i in range(5): b += f'<g transform="translate({480 + (i%3)*95} {330 + (i//3)*85}) rotate({[-6,4,-3,5,-5][i]})">' + rect(0, 0, 80, 56, PAPER, 3.5, 3) + ln(10, 20, 70, 20, '#c9d8ee', 2) + ln(10, 36, 56, 36, '#c9d8ee', 2) + '</g>'
b += txt(580, 540, 'five small paper slips', 22)
put(U, 'setup.a2.0', b + title('A bag and five slips'))

# --- closest cousins L5 a4.0 numbers
U = 'sci.evolution.closest-cousins.L5'
b = rect(60, 90, 680, 440, PAPER, 4, 10)
for n, x, y, r, s in ((1, 160, 210, -12, 130), (2, 560, 180, 8, 110), (3, 380, 330, 14, 150), (4, 170, 460, -6, 120), (5, 600, 440, 10, 140)):
    b += f'<text x="{x}" y="{y}" text-anchor="middle" transform="rotate({r} {x} {y})" style="font:800 {s}px sans-serif;fill:{INK}">{n}</text>'
put(U, 'setup.a4.0', b + title('Numbers 1 to 5, written large'))

# --- fossils L5 a1.0 grid 10x10
U = 'sci.evolution.fossils-and-extinction.L5'
g = 40; x0, y0 = 140, 100
b = rect(x0 - 20, y0 - 20, g * 10 + 40, g * 10 + 40, PAPER, 4, 6)
for k in range(11): b += ln(x0 + k * g, y0, x0 + k * g, y0 + 10 * g, '#8fb0d8', 2) + ln(x0, y0 + k * g, x0 + 10 * g, y0 + k * g, '#8fb0d8', 2)
b += rect(x0, y0, 10 * g, 10 * g, 'none', 3.5) + pencil(580, 400, 160, 120)
b += txt(x0 + 200, y0 + 10 * g + 60, '10 by 10 squares', 22)
put(U, 'setup.a1.0', b + title('Squared paper'))

# --- population-change L5 a1.0 tumbler of beans from above
U = 'sci.evolution.population-change.L5'
b = circ(400, 320, 220, '#c9ced9', 5) + circ(400, 320, 196, '#e8ebf2', 4)
for i, (x, y) in enumerate(((330, 260), (440, 240), (500, 330), (400, 400), (310, 360), (420, 320), (360, 310), (470, 410))):
    dark = i % 2 == 0
    b += elp(x, y, 26, 16, '#4a2f2a' if dark else '#efe3c4', 3.5, (i * 37) % 180) 
b += txt(400, 580, 'steel tumbler from above: 4 dark beans, 4 pale beans', 22)
put(U, 'setup.a1.0', b + title('Eight beans in the tumbler'))

# --- balanced forces L5 a3.2 board on three caps
U = 'sci.forces.balanced-forces.L5'
b = tabletop(470)
def cap2(x, y, h=40): return f'<path d="M{x-34},{y} l8,-{h} h52 l8,{h}z" fill="#c0584a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
for x in (180, 400): b += cap2(x, 470, 56)
b += cap2(620, 458, 44)
b += rect(100, 390, 600, 24, '#d9b980', 4, 3)
b += rect(570, 458, 100, 12, PAPER, 3) + txt(620, 520, 'paper under this cap', 21)
b += txt(180, 520, 'cap', 21) + txt(400, 520, 'cap', 21) + txt(400, 360, 'board resting on only three caps', 22)
put(U, 'setup.a3.2', b + title('Three caps, one with paper'))

# --- balanced forces spot.2 stone arch with arrows
b = rect(0, 480, 800, 120, '#c9a778', 4)
b += rect(90, 140, 130, 340, '#d8b88c', 4) + rect(580, 140, 130, 340, '#d8b88c', 4) + rect(90, 100, 620, 60, '#d8b88c', 4)
stones = ''
import math as m
cx, cy, R1, R2 = 400, 480, 130, 210
for k in range(7):
    a1 = m.pi + k * m.pi / 7; a2 = m.pi + (k + 1) * m.pi / 7
    P = [(cx + R1 * m.cos(a1), cy + R1 * m.sin(a1)), (cx + R2 * m.cos(a1), cy + R2 * m.sin(a1)), (cx + R2 * m.cos(a2), cy + R2 * m.sin(a2)), (cx + R1 * m.cos(a2), cy + R1 * m.sin(a2))]
    stones += poly(P, '#e3cfa8' if k != 3 else '#f0c870', 4)
b += stones
b += rect(190, 400, 20, 80, '#d8b88c', 0) if False else ''
for k in (1, 2, 4, 5):
    am = m.pi + (k + .5) * m.pi / 7; p1 = (cx + 168 * m.cos(am), cy + 168 * m.sin(am))
    t = (-m.sin(am), m.cos(am)); 
for k in range(1, 7):
    a = m.pi + k * m.pi / 7; px, py = cx + 170 * m.cos(a), cy + 170 * m.sin(a); tx, ty = -m.sin(a), m.cos(a)
    b += H.arrowl([(px - tx * 30 - 0, py - ty * 30), (px - tx * 8, py - ty * 8)], RED, 4) + H.arrowl([(px + tx * 30, py + ty * 30), (px + tx * 8, py + ty * 8)], RED, 4)
b += txt(400, 580, 'stones push on each other and hold the arch up', 21)
put('sci.forces.balanced-forces.L5', 'spot.2', b + title('Pushes between the stones of an arch'))

# --- stretching springs L5 a3.0 letters
U = 'sci.forces.stretching-springs.L5'
letters = 'c e i i i n o s s s t t u v'.split()
b = rect(40, 200, 720, 200, PAPER, 4, 10)
for i, l in enumerate(letters): b += plain(80 + i * 47, 330, l, 56, w=800)
put(U, 'setup.a3.0', b + title('The mixed letters in a row'))

# --- human-enhancement L5 c1.1
U = 'sci.frontiers.human-enhancement.L5'
b = tabletop(470)
b += tumbler(220, 470, 140, 190, '#c9ced9') + rect(140, 330, 160, 150, '#f4d27a', 4, 12) + ''.join(ln(150, 345 + k * 22, 290, 345 + k * 22, '#e0b850', 3) for k in range(6))
b += txt(220, 270, 'tumbler wrapped in foam', 21)
b += elp(580, 440, 90, 30, '#c9ced9', 4) + rect(490, 410, 180, 30, '#c9ced9', 4, 4) + elp(580, 410, 90, 30, '#dfe3ec', 4)
b += elp(580, 436, 94, 33, 'none', 7).replace(f'stroke="{INK}"', 'stroke="#e8593b"')
b += txt(580, 370, 'jar lid with a rubber band', 21)
put(U, 'setup.c1.1', b + title('Two things to wrap'))

# --- synthetic life L5 c1.1
U = 'sci.frontiers.synthetic-life.L5'
b = ''
for i in range(3):
    x = 40 + i * 250
    b += rect(x, 130, 220, 360, PAPER, 4, 8) + plain(x + 110, 180, 'catch', 32, w=800) + ln(x + 20, 200, x + 200, 200, INK, 3) + ''.join(ln(x + 20, 250 + k * 40, x + 200, 250 + k * 40, '#c9d8ee', 2) for k in range(6))
    b += plain(x + 110, 530, f'design {i + 1}', 22, w=600)
put(U, 'setup.c1.1', b + title('Three design sheets'))

# ============ batch 2 ============
def sky(h=330, col='#bfe3f5'): return rect(0, 0, 800, h, col, 0)
def lbl(x, y, s, size=22): return txt(x, y, s, size)

# --- albinism spot.3 apple halves
U = 'sci.genetics.albinism.L4'
def apple_half(x, y, flesh, label):
    b = pth(f'M{x},{y-100} C{x-40},{y-130} {x-130},{y-100} {x-125},{y-10} C{x-120},{y+70} {x-60},{y+110} {x},{y+90} C{x+60},{y+110} {x+120},{y+70} {x+125},{y-10} C{x+130},{y-100} {x+40},{y-130} {x},{y-100} Z', '#d8483a', 4)
    b += pth(f'M{x},{y-90} C{x-34},{y-114} {x-114},{y-88} {x-110},{y-8} C{x-106},{y+60} {x-54},{y+96} {x},{y+78} C{x+54},{y+96} {x+106},{y+60} {x+110},{y-8} C{x+114},{y-88} {x+34},{y-114} {x},{y-90} Z', flesh, 3)
    b += pth(f'M{x},{y-40} C{x-26},{y-30} {x-26},{y+34} {x},{y+46} C{x+26},{y+34} {x+26},{y-30} {x},{y-40} Z', 'none', 3) + elp(x - 8, y, 6, 12, '#5a3a22', 2, -10) + elp(x + 8, y, 6, 12, '#5a3a22', 2, 10)
    b += pth(f'M{x},{y-100} q4,-30 20,-40', 'none', 5) + txt(x, y + 205, label, 23)
    return b
b = elp(400, 430, 370, 100, '#f4f4f4', 5) + elp(400, 430, 310, 70, '#e8ebf2', 3)
b += apple_half(250, 360, '#b8844a', 'left alone') + apple_half(550, 360, '#f6efc0', 'with lemon juice')
put(U, 'spot.3', b + title('Two apple halves on a plate'))

# --- albinism spot.4 variegated leaf
b = rect(0, 400, 800, 200, '#e6dcc8', 4) + rect(0, 380, 800, 28, '#f4efe4', 4)
b += rect(0, 0, 800, 380, '#d9eef9', 0) + ln(400, 0, 400, 380, '#ffffff', 10) + ln(0, 190, 800, 190, '#ffffff', 10)
leaf = 'M400,450 C300,400 220,300 280,210 C320,150 380,160 400,200 C420,160 480,150 520,210 C580,300 500,400 400,450 Z'
b += pth('M400,450 L400,200', 'none', 6, 'stroke-opacity=".0"') + f'<path d="{leaf}" fill="#3f9e4a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += pth('M400,450 L400,205', 'none', 3) + ''.join(pth(p, 'none', 2.5) for p in ('M400,400 L340,330', 'M400,400 L460,330', 'M400,330 L330,260', 'M400,330 L470,260'))
b += pth('M360,330 C330,290 350,250 390,280 C410,310 390,360 360,330 Z', '#f3ecc0', 0) + pth('M470,250 C500,260 510,310 470,340 C450,320 450,270 470,250 Z', '#f3ecc0', 0) + pth('M300,230 C320,205 350,215 345,245 C330,260 305,255 300,230 Z', '#f3ecc0', 0) + pth('M430,380 C460,370 475,350 450,345 C430,350 420,370 430,380 Z', '#f3ecc0', 0)
b += txt(400, 500, 'cream patches and green patches', 23) + txt(400, 540, 'one leaf, windowsill', 21)
put(U, 'spot.4', b + title('A leaf with two colours'))

# --- dna L4 spot.2 milk and curd
U = 'sci.genetics.dna-and-rna.L4'
def bowl2(x, y, fill, w=150):
    return poly([(x - w, y), (x + w, y), (x + w - 40, y + 90), (x - w + 40, y + 90)], '#d8dce6', 4) + elp(x, y, w, 30, '#f4f4f4', 4) + elp(x, y + 2, w - 16, 22, fill, 3)
b = tabletop(470)
b += bowl2(210, 330, '#fbfbf8') + elp(180, 330, 26, 9, '#ffffff', 2.5) + ln(180, 322, 260, 270, '#c9ced9', 6) + circ(262, 268, 12, '#ffffff', 3)
b += txt(210, 230, 'before: milk and one spoon of curd', 21) + txt(210, 460, 'before', 22)
b += bowl2(590, 330, '#f7f1dc') + ''.join(pth(f'M{590-60+k*40},{325+ (k%2)*8} q10,-5 20,0', 'none', 2.5, 'style="stroke:#d8cfae"').replace('stroke="#1f2440"', 'stroke="#d8cfae"') for k in range(4))
b += txt(590, 230, 'after: set curd', 21) + txt(590, 460, 'after', 22)
b += H.arrowl([(400, 340), (450, 340)], INK, 5)
put(U, 'spot.2', b + title('Milk turns into curd'))

# --- mutations L5 spot.4 tablets
U = 'sci.genetics.mutations.L5'
b = tabletop(430)
b += rect(70, 300, 300, 110, '#dfe3ec', 4, 6)
for i in range(4):
    for j in range(2): b += elp(120 + i * 70, 330 + j * 50, 26, 18, '#ffffff', 3.5) + ln(94 + i * 70, 330 + j * 50, 146 + i * 70, 330 + j * 50, '#c9ced9', 2)
b += txt(220, 462, 'strip of tablets', 22)
b += poly([(440, 330), (540, 330), (530, 430), (450, 430)], '#d5eefb', 4) + poly([(440, 330), (540, 330), (537, 360), (443, 360)], '#bfe3f5', 0) + ln(445, 370, 535, 370, W, 3) + txt(490, 470, 'glass of water', 22)
b += rect(600, 280, 150, 150, '#ffffff', 4, 6) + rect(600, 280, 150, 36, RED, 4, 6)
for r in range(4):
    for c in range(5): b += rect(610 + c * 26, 330 + r * 24, 18, 16, '#eef1f8', 1.5)
b += txt(675, 470, 'small calendar', 22)
put(U, 'spot.4', b + title('Tablets, water and a calendar'))

# --- weight-and-mass L3 spot.6 night rooftops
U = 'sci.gravity.weight-and-mass.L3'
b = rect(0, 0, 800, 600, '#1f2a5c', 0)
import random as _r
r_ = _r.Random(3)
for k in range(40): b += circ(r_.randint(10, 790), r_.randint(10, 330), r_.choice((1.5, 2, 2.5)), '#fff3b0', 0)
b += pth('M60,300 Q250,140 740,90', 'none', 4, 'stroke-dasharray="4 14" style="stroke:#fff3b0"').replace('stroke="#1f2440"', 'stroke="#fff3b0"')
b += circ(540, 128, 11, '#ffffff', 0) + circ(540, 128, 22, '#ffffff', 0, 'fill-opacity=".25"')
for (x, w, h) in ((0, 140, 90), (160, 120, 140), (300, 150, 100), (470, 110, 130), (600, 200, 90)):
    b += rect(x, 600 - h - 30, w, h + 40, '#0f1430', 3) + rect(x + 10, 600 - h - 50, 14, 20, '#0f1430', 3)
for x in (210, 520): b += elp(x, 395, 26, 8, '#0f1430', 0) + rect(x - 24, 395, 48, 46, '#0f1430', 0)
b += txt(400, 585, 'a bright dot moving across the night sky', 22, col='#ffffff').replace('stroke:#fff6e0', 'stroke:#1f2a5c')
put(U, 'spot.6', b + plain(400, 46, 'Night sky over rooftops', 26, col='#fff6e0', w=800))

# --- city-nature L3 a1.1 three sheets
U = 'sci.habitats.city-nature.L3'
b = ''
for i, h in enumerate(('Thrive', 'Manage', 'Leave')):
    x = 40 + i * 250
    b += rect(x, 110, 220, 420, PAPER, 4, 8) + rect(x, 110, 220, 56, '#dfe9f7', 4, 8) + plain(x + 110, 150, h, 28, w=800)
    for k in range((4, 3, 2)[i]):
        cx = x + 20 + (k % 2) * 100; cy = 190 + (k // 2) * 100
        b += rect(cx, cy, 90, 80, '#ffffff', 3, 4) + ln(cx + 12, cy + 56, cx + 78, cy + 56, '#c9d8ee', 2) + circ(cx + 45, cy + 28, 12, '#e3e6ef', 2)
put(U, 'setup.a1.1', b + txt(400, 575, 'cards sorted under each heading', 22) + title('Three sheets, cards sorted'))

# --- habitats L4 p1.1 plates
U = 'sci.habitats.habitats.L4'
b = sun(680, 100, 34) + rect(0, 440, 800, 160, '#c9a778', 4)
def plate(x, y, w=250): return poly([(x - w / 2, y - 14), (x + w / 2, y - 14), (x + w / 2 - 30, y + 6), (x - w / 2 + 30, y + 6)], '#ffffff', 4) + ln(x - w / 2 + 6, y - 14, x + w / 2 - 6, y - 14, '#c9ced9', 3)
b += plate(210, 470) + f'<path d="M110,456 C110,340 310,340 310,456 Z" fill="#7a4a2a" stroke="{INK}" stroke-width="4"/>' + ''.join(pth(f'M{130+k*18},{440-abs(k-5)*6} l6,-10', 'none', 2.5, 'stroke="#a8704a"').replace(f'stroke="{INK}"', 'stroke="#a8704a"') for k in range(0, 0))
b += txt(210, 520, 'plate with a coconut shell cover', 22) + plate(590, 470) + txt(590, 520, 'bare plate', 22)
put(U, 'p1.1' if False else 'setup.p1.1', b + title('Two plates in the sun'))

# --- how-diseases a2.0 grid
U = 'sci.health.how-diseases-spread.L5'
g = 70; x0, y0 = 150, 120
b = rect(x0 - 70, y0 - 60, 8 * g + 100, 6 * g + 100, PAPER, 4, 8)
for k in range(9): b += ln(x0 + k * g - 0, y0, x0 + k * g, y0 + 6 * g, '#8fb0d8', 2)
for k in range(7): b += ln(x0, y0 + k * g, x0 + 8 * g, y0 + k * g, '#8fb0d8', 2)
b += rect(x0, y0, 8 * g, 6 * g, 'none', 3.5)
for i, l in enumerate('ABCDEFGH'): b += plain(x0 + i * g + g / 2, y0 - 16, l, 28, w=800)
for j in range(6): b += plain(x0 - 28, y0 + j * g + g / 2 + 10, str(j + 1), 28, w=800)
put(U, 'setup.a2.0', b + title('A grid: letters across, numbers down'))

# --- safe-at-home L2 spot.2 scissors and pin
U = 'sci.health.safe-at-home.L2'
b = tabletop(400)
def blade(rot, col):
    return (f'<g transform="rotate({rot})">' + elp(-92, 0, 40, 27, 'none', 17).replace(f'stroke="{INK}"', f'stroke="{INK}"') + elp(-92, 0, 40, 27, 'none', 9).replace(f'stroke="{INK}"', 'stroke="#e8593b"')
            + poly([(-60, -8), (180, -8), (212, 0), (180, 8), (-60, 8)], col, 4) + '</g>')
sc = '<g transform="translate(210 345) rotate(-12)">' + blade(-15, '#c9ced9') + blade(15, '#dfe3ec') + circ(0, 0, 7, '#9aa0b4', 3) + '</g>'
b += sc + txt(300, 470, 'school scissors, rounded tips', 22)
b += pth('M560,346 q-4,-30 28,-30 q32,0 28,30 Z', '#e8793b', 4) + rect(556, 346, 68, 8, '#e8793b', 4, 3) + ln(590, 354, 590, 392, '#9aa0b4', 6) if False else ''
b += f'<g transform="translate(560 380) rotate(0)">' + pth('M0,-34 q-22,0 -22,34 q0,34 22,34 Z', '#e8793b', 4) + rect(0, -34, 8, 68, '#e8793b', 3.5, 2) + poly([(8, -3), (100, -1), (112, 0), (100, 1), (8, 3)], '#9aa0b4', 3) + '</g>'
b += txt(620, 470, 'drawing pin', 22)
put(U, 'spot.2', b + title('Scissors and a drawing pin'))

# --- safe-at-home L2 spot.5 cupboard + tv + strap
b = rect(560, 0, 240, 520, '#f1e7d2', 4) + rect(0, 520, 800, 80, '#c9a778', 4)
b += rect(300, 290, 260, 230, '#a8704a', 4) + ''.join(rect(314, 304 + k * 71, 232, 62, '#c9915f', 3) + circ(520, 335 + k * 71, 5, INK, 1) for k in range(3))
b += rect(350, 165, 160, 125, '#2b2f45', 4, 8) + rect(362, 177, 136, 90, '#6aa6d6', 3, 4) + rect(500, 190, 20, 66, '#3a3f58', 4, 3)
b += rect(520, 212, 40, 12, '#e8793b', 4, 2) + circ(554, 218, 6, '#c9ced9', 2.5)
b += txt(200, 140, 'TV on top of the cupboard', 22, a='middle') + ln(250, 150, 350, 200, INK, 2.5)
b += txt(680, 150, 'strap from the', 21) + txt(680, 176, 'back of the TV', 21) + txt(680, 202, 'to the wall', 21) + ln(640, 210, 556, 218, INK, 2.5)
b += txt(180, 450, 'cupboard', 22) + txt(400, 570, 'side view: the wall is on the right', 20)
put(U, 'spot.5', b + title('A strap holding the TV to the wall'))

# ============ batch 3 ============
# --- sleep L5 a1.0 paper-plate cell, GENE ON card, beans
U = 'sci.health.sleep.L5'
b = tabletop(470)
b += elp(250, 400, 190, 80, '#fdfdf8', 4) + elp(250, 396, 150, 58, '#f1efe4', 3) + txt(250, 520, 'paper plate cell', 22)
b += f'<g transform="translate(250 392) rotate(-4)">' + rect(-62, -22, 124, 44, '#ffe9a8', 3.5, 4) + plain(0, 7, 'GENE ON', 22, w=800) + '</g>'
for (x, y, r) in ((520, 440, 12), (560, 450, -30), (600, 436, 40), (540, 412, 10), (585, 410, -10), (630, 455, 25), (650, 425, -20), (510, 470, 5), (570, 475, -15), (615, 480, 35)):
    b += elp(x + 20, y, 15, 9, '#8a4b2e', 3, r)
b += txt(590, 520, 'a pile of dried beans', 22)
put(U, 'setup.a1.0', b + title('A cell, a gene card and beans'))

# --- how-we-know asking-questions L4 spot.4 hospital chart
U = 'sci.how-we-know.asking-questions.L4'
b = rect(150, 70, 500, 480, '#ffffff', 4, 6) + rect(330, 52, 140, 40, '#c9ced9', 4, 8) + plain(400, 130, 'Patient chart', 26, w=800)
b += rect(190, 160, 420, 56, '#dfe9f7', 3) + plain(290, 196, 'Time', 24, w=800) + plain(500, 196, 'Temp (°C)', 24, w=800) + ln(400, 160, 400, 520, INK, 2.5)
for k, (t, v) in enumerate((('6 am', '37.2'), ('10 am', '37.8'), ('2 pm', '38.4'), ('6 pm', '37.9'))):
    y = 216 + k * 70; b += ln(190, y, 610, y, INK, 2.5) + plain(290, y + 44, t, 26) + plain(500, y + 44, v, 26)
b += rect(190, 160, 420, 360, 'none', 3) + pencil(540, 566, -8, 90)
put(U, 'spot.4', b + title('A chart of times and temperatures'))

# --- questioning-evidence L4 spot.6 bus stop
U = 'sci.how-we-know.questioning-evidence.L4'
def bus(x, y, col):
    b = rect(x, y - 90, 220, 90, col, 4, 14) + ''.join(rect(x + 14 + k * 50, y - 76, 40, 36, '#d5eefb', 3, 3) for k in range(4)) + rect(x + 180, y - 76, 30, 62, '#d5eefb', 3, 3) + ln(x, y - 30, x + 220, y - 30, INK, 3)
    return b + circ(x + 50, y, 18, '#2b2f45', 4) + circ(x + 170, y, 18, '#2b2f45', 4) + circ(x + 50, y, 7, '#c9ced9', 2) + circ(x + 170, y, 7, '#c9ced9', 2)
b = rect(0, 0, 800, 330, '#d9eef9', 0) + rect(0, 330, 800, 40, '#c9ced9', 4) + rect(0, 370, 800, 140, '#6b6f80', 4) + ''.join(rect(10 + k * 100, 436, 60, 8, '#ffffff', 0) for k in range(8))
b += bus(300, 440, '#e8793b') + bus(535, 440, '#4aa3df')
b += ln(110, 330, 110, 190, '#6b6f80', 8) + rect(60, 150, 100, 44, '#ffffff', 4, 6) + plain(110, 182, 'BUS', 26, w=800)
b += txt(330, 540, 'a long empty road...', 22).replace('x="330"', 'x="190"').replace('y="540"', 'y="540"') + txt(520, 570, '...and then two buses arrive nose to tail', 22)
put(U, 'spot.6', b + title('A bus stop'))

# --- safe-practical L4 a2.1 rice on ruler
U = 'sci.how-we-know.safe-practical-work.L4'
b = tabletop(380)
b += rect(60, 330, 680, 60, '#f6c744', 4, 4) + ''.join(ln(60 + k * 34, 330, 60 + k * 34, 330 + (30 if k % 5 == 0 else 18), INK, 2.5) for k in range(1, 20)) + ''.join(plain(60 + k * 170, 378 + 4, str(k * 5), 18, w=700).replace('y="382"', 'y="372"') for k in range(1, 4)) + plain(76, 372, 'cm', 18, a='start', w=700)
for k in range(10): b += elp(72 + k * 24, 318, 12, 6, '#fffdf0', 2.5)
b += txt(240, 275, 'ten grains of rice, end to end', 22)
b += elp(600, 200, 12, 6, '#fffdf0', 2.5) + txt(600, 160, 'one grain', 22)
put(U, 'setup.a2.1', b + title('Rice grains beside a ruler'))

# --- stories-of-discovery L3 spot.4 bindi card
U = 'sci.how-we-know.stories-of-discovery.L3'
b = rect(120, 120, 400, 380, '#e8d7a8', 4, 8)
for r in range(5):
    for c in range(5):
        if (r, c) == (1, 3): continue
        b += circ(170 + c * 70, 170 + r * 70, 16, '#8b1a2b' if (r + c) % 2 else '#c0283a', 3) + circ(170 + c * 70, 170 + r * 70, 5, '#e8c24a', 1.5)
b += circ(380, 240, 16, '#c0283a', 3) + circ(380, 240, 5, '#e8c24a', 1.5)
b = b.replace(circ(380, 240, 16, '#c0283a', 3) + circ(380, 240, 5, '#e8c24a', 1.5), '')
b += f'<g transform="translate(600 300) rotate(-35)">' + circ(0, 0, 16, '#c0283a', 3) + '</g>' if False else ''
b += H.finger(560, 200, 1.0, 140) + circ(520, 216, 16, '#c0283a', 3) + circ(520, 216, 5, '#e8c24a', 1.5)
b += txt(320, 545, 'a card of small red and maroon bindis', 22) + txt(600, 120, 'peeling one off', 22)
put(U, 'spot.4', b + title('Peeling a bindi'))

# --- enzymes L4 a3.0 batter vessel with rubber band
U = 'sci.life-chemistry.enzymes.L4'
b = tabletop(480)
b += poly([(220, 200), (580, 200), (550, 480), (250, 480)], '#c9ced9', 4) + poly([(236, 300), (564, 300), (550, 480), (250, 480)], '#f3e6b8', 3) + elp(400, 300, 164, 14, '#f9efca', 3)
b += poly([(232, 288), (568, 288), (570, 306), (230, 306)], 'none', 7).replace(f'stroke="{INK}"', 'stroke="#e8593b"') if False else ''
b += rect(228, 296, 344, 10, '#e8593b', 3, 4)
b += elp(400, 200, 180, 18, '#dfe3ec', 4)
b += txt(400, 160, 'steel vessel of batter', 24) + txt(690, 270, 'rubber band', 22) + ln(600, 290, 650, 276, INK, 2.5) + txt(400, 540, 'the band marks where the batter reaches at the start', 20)
put(U, 'setup.a3.0', b + title('Mark the level of the batter'))

# --- enzymes L5 p1.1 two tumblers
U = 'sci.life-chemistry.enzymes.L5'
b = rect(30, 110, 350, 440, '#f1e7d2', 4, 8) + rect(30, 330, 350, 20, '#c9915f', 4) + rect(420, 110, 350, 440, '#e8f4fb', 4, 8) + rect(420, 330, 350, 20, '#c9ced9', 4)
b += tumbler(160, 330, 90, 120, '#d5eefb') + elp(160, 214, 70, 12, '#ffffff', 4) + rect(100, 208, 120, 6, '#ffffff', 3)
b += tumbler(590, 330, 90, 120, '#d5eefb')
b += plain(205, 150, 'A', 30, w=800).replace('x="205"', 'x="205"') if False else ''
b += txt(205, 395, 'Tumbler A', 24) + txt(205, 430, 'kitchen shelf, under a plate', 20) + txt(595, 395, 'Tumbler B', 24) + txt(595, 430, 'fridge shelf', 20)
b += txt(205, 150, 'kitchen shelf', 22) + txt(595, 150, 'inside the fridge', 22)
put(U, 'setup.p1.1', b + title('Same tumbler, two places'))

# --- invisible-light L4 spot.2 microwave
U = 'sci.light.invisible-light.L4'
b = rect(60, 140, 680, 360, '#d9dce6', 5, 18) + rect(90, 170, 440, 300, '#2b2f45', 4, 10) + rect(104, 184, 412, 272, '#3d4260', 3, 6)
for r in range(10):
    for c in range(18): b += circ(124 + c * 22, 202 + r * 24, 3.6, '#fff6e0', 0)
b += elp(310, 400, 130, 22, '#ffffff', 3.5, 0) + elp(310, 392, 80, 16, '#e8793b', 2.5) + elp(310, 388, 40, 8, '#f6c744', 0)
b += rect(570, 180, 140, 90, '#2b2f45', 4, 8) + plain(640, 235, '00:30', 34, col='#9be3a8', w=700) + circ(610, 340, 26, '#9aa0b4', 4) + circ(680, 340, 26, '#9aa0b4', 4) + rect(580, 410, 130, 36, '#9aa0b4', 4, 8)
b += txt(310, 535, 'door with a mesh of tiny holes, a plate of food inside', 21)
put(U, 'spot.2', b + title('A microwave oven door'))

# --- invisible-light L4 spot.5 X-ray room door
b = rect(0, 540, 800, 60, '#c9a778', 4) + rect(100, 90, 280, 450, '#a8704a', 5, 6) + rect(124, 114, 232, 190, '#c9915f', 3) + rect(124, 324, 232, 190, '#c9915f', 3) + circ(344, 330, 9, '#c9ced9', 3)
b += poly([(240, 130), (310, 250), (170, 250)], YEL, 5) + plain(240, 232, '!', 56, w=800) if False else ''
b += rect(160, 130, 160, 100, '#f6c744', 4, 6) + plain(240, 168, 'X-RAY', 30, w=800) + plain(240, 205, 'WARNING', 24, w=800)
b += ln(560, 80, 560, 140, INK, 4) + rect(520, 136, 80, 12, '#9aa0b4', 3, 4) if False else ''
b += ln(470, 80, 650, 80, '#6b6f80', 8) + pth('M560,80 L560,100', 'none', 5)
b += pth('M490,100 Q400,130 450,190 L440,330 Q430,420 470,470 Q560,500 650,470 Q690,420 670,330 L660,190 Q700,130 630,100 Z', '#7a8296', 4) + pth('M510,200 Q560,230 620,200', 'none', 3) + rect(500, 340, 140, 60, '#8b92a8', 3, 8)
b += txt(560, 540, 'heavy apron', 22).replace('y="540"', 'y="525"') + txt(240, 575, 'door of the X-ray room, with a warning sign', 21)
put(U, 'spot.5', b + title('The X-ray room door'))

# --- electricity uses L2 spot.0 windmills
U = 'sci.electricity.uses-of-electricity.L2'
def turbine(x, y, s, ang):
    b = poly([(x - 4 * s, y), (x + 4 * s, y), (x + 2 * s, y - 120 * s), (x - 2 * s, y - 120 * s)], '#ffffff', 3)
    hx, hy = x, y - 120 * s
    for k in range(3):
        a = math.radians(ang + k * 120); b += poly([(hx, hy), (hx + math.sin(a) * 70 * s - math.cos(a) * 3 * s, hy - math.cos(a) * 70 * s - math.sin(a) * 3 * s), (hx + math.sin(a) * 70 * s + math.cos(a) * 3 * s, hy - math.cos(a) * 70 * s + math.sin(a) * 3 * s)], '#ffffff', 2.5)
    return b + circ(hx, hy, 6 * s, '#ffffff', 3)
def palm(x, y, s=1):
    b = pth(f'M{x},{y} q{10*s},{-60*s} {4*s},{-120*s}', 'none', 7 * s)
    top = (x + 4 * s, y - 120 * s)
    for dx, dy in ((-60, 20), (-50, -10), (-20, -30), (20, -30), (50, -10), (60, 20)): b += pth(f'M{top[0]},{top[1]} q{dx*s*.5},{(dy-30)*s*.6} {dx*s},{dy*s}', 'none', 5 * s, 'style="stroke:#2f7d3a"').replace(f'stroke="{INK}"', 'stroke="#2f7d3a"')
    return b
b = rect(0, 0, 800, 600, '#cfe8f7', 0) + pth('M0,350 Q150,280 300,340 T520,330 T800,320 L800,600 L0,600Z', '#a9c9a0', 0) + rect(0, 420, 800, 180, '#d8c585', 0) + ln(0, 420, 800, 420, INK, 3)
for i, (x, y, s, a) in enumerate(((140, 490, 1.3, 20), (350, 465, 1.05, 70), (520, 450, .85, 40), (650, 440, .7, 100), (745, 435, .55, 10))): b += turbine(x, y, s, a)
b += palm(50, 550, 1.0) + palm(250, 565, .8)
put(U, 'spot.0', b + txt(400, 585, 'rows of tall white windmills on flat land', 22) + title('Windmills'))

# --- levels-of-life L5 spot.3 umbrella and cloth in sun
U = 'sci.ecology.levels-of-life.L5'
b = sun(660, 100, 44) + rect(0, 440, 800, 160, '#d8c585', 4)
b += pth('M110,400 Q220,230 330,400 Z', '#1f1f2b', 4) + ln(220, 314, 220, 456, INK, 5) + pth('M220,456 q0,24 -20,18', 'none', 5) + ln(110, 400, 330, 400, INK, 3) + pth('M164,400 Q220,336 276,400', 'none', 2.5)
b += poly([(430, 466), (720, 456), (740, 546), (410, 556)], '#fffdf5', 4) + ''.join(ln(440 + k * 40, 464 - k * 2, 425 + k * 40, 552, '#e8e4d4', 2) for k in range(7))
b += txt(220, 530, 'black umbrella', 23) + txt(575, 588, 'white cotton cloth', 23)
put(U, 'spot.3', b + title('Side by side in bright sun'))

# --- flight L4 spot.6 raindrops and ripples
U = 'sci.forces.flight.L4'
b = rect(0, 0, 800, 600, '#5b6682', 0) + rect(0, 380, 800, 220, '#8d96a8', 0)
b += elp(400, 450, 330, 110, '#9fb7d3', 4)
for (x, y, rx) in ((250, 450, 30), (250, 450, 70), (250, 450, 110), (520, 480, 24), (520, 480, 60), (520, 480, 95)):
    b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.32}" fill="none" stroke="#ffffff" stroke-width="3.5"/>'
for (x, y) in ((250, 280), (330, 200), (430, 320), (520, 360), (610, 220), (160, 360), (70, 250)):
    b += f'<path d="M{x},{y-26} q-10,22 0,30 q10,-8 0,-30z" fill="#bfe3f5" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
b += txt(400, 585, 'raindrops land in a puddle: ripples spread out in rings', 22)
put(U, 'spot.6', b + plain(400, 46, 'Rain on a puddle', 26, col='#fff6e0', w=800))

# --- story-of-life L3 spot.1 wall streaks under AC pipe
U = 'sci.evolution.story-of-life.L3'
b = rect(0, 0, 800, 600, '#f4f0e6', 0) + rect(120, 50, 560, 110, '#ffffff', 5, 10) + ''.join(ln(150, 80 + k * 18, 650, 80 + k * 18, '#d9dce6', 2) for k in range(4))
b += pth('M380,160 L380,200 Q380,214 394,214', 'none', 12) + pth('M380,160 L380,200 Q380,214 394,214', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#dfe3ec"') + elp(396, 238, 7, 11, '#7fb7e6', 3)
for (x, w, h, col, op) in ((340, 34, 240, '#3e7a42', .55), (378, 46, 270, '#3e7a42', .7), (432, 28, 200, '#4e8a4b', .55), (300, 22, 170, '#5f9a52', .5), (470, 18, 140, '#5f9a52', .45)):
    b += f'<path d="M{x},262 Q{x+w//2},250 {x+w},262 Q{x+w+6},{262+h*.5} {x+w*.6},{262+h} Q{x+w*.3},{262+h+10} {x+w*.1},{262+h*.6} Q{x-6},{262+h*.3} {x},262Z" fill="{col}" opacity="{op}"/>'
b += txt(400, 580, 'dark green streaks on the wall below the dripping pipe', 22)
put(U, 'spot.1', b + title('A wall below an AC pipe'))

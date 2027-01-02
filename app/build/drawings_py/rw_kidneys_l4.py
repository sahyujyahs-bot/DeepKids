"""Pictures for sci.body.kidneys-and-waste.L4: python3 rw_kidneys_l4.py <out folder>"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, arrow, curve, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SKIN, KID, BLOOD, VEIN, PEE, PINK, WATER, LIV = '#c98f63', '#b5503a', '#e2574c', '#5b8fd0', '#f3d35e', '#f0a0b0', '#a9d8f2', '#8a4434'
SUG, SALT, UREA, CO2, RED, PROT = '#f08c2e', '#ffffff', '#7a4bb0', '#8b909c', '#d63a35', '#3f9a6a'
STEEL, WOOD = '#cfd5de', '#ecd3a0'
def save(body, *keys):
    for k in keys: open(f'{OUT}/{k}.svg', 'w').write(wrap(body))
def L(x, y, s, size=25, a='middle', col=INK): return big(x, y, s, size, col, a)
def Ls(x, y, rows, size=25, a='middle', gap=31): return ''.join(L(x, y + i * gap, r, size, a) for i, r in enumerate(rows))
def title(s): return big(400, 46, s, 31)
def lead(*p): return line(p, 2.5)
def kid(x, y, s=1, flip=1, f=KID):
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">' + path('M 8,-42 C -18,-58 -40,-30 -38,2 C -36,36 -14,56 8,42 C 22,32 14,20 6,12 C -2,4 -2,-6 6,-12 C 16,-20 20,-34 8,-42 Z', f) + '</g>'
def body(cx, back=False, face=True, f=SKIN, y=0):
    half = lambda s: f'C {cx+s*26},150 {cx+s*60},155 {cx+s*105},163 C {cx+s*148},170 {cx+s*158},200 {cx+s*164},240 L {cx+s*188},440 C {cx+s*190},470 {cx+s*158},472 {cx+s*152},444 L {cx+s*124},262 L {cx+s*100},360 C {cx+s*116},420 {cx+s*120},450 {cx+s*120},610'
    import re
    a = f'M {cx-26},118 ' + half(-1)
    b = f'M {cx+26},118 ' + half(1)
    b = path(f'M {cx-26},118 ' + half(-1) + f' L {cx+120},610 C {cx+120},450 {cx+116},420 {cx+100},360 L {cx+124},262 L {cx+152},444 C {cx+158},472 {cx+190},470 {cx+188},440 L {cx+164},240 C {cx+158},200 {cx+148},170 {cx+105},163 C {cx+60},155 {cx+26},150 {cx+26},118 Z', f)
    b += el(cx, 88, 42, 48, f)
    if back: b += path(f'M {cx-44},100 C {cx-54},20 {cx+54},20 {cx+44},100 C {cx+30},128 {cx-30},128 {cx-44},100 Z', '#2b2233')
    else:
        b += path(f'M {cx-43},84 C {cx-50},22 {cx+50},22 {cx+43},84 C {cx+20},62 {cx-20},62 {cx-43},84 Z', '#2b2233')
        b += dot(cx - 15, 92, 4) + dot(cx + 15, 92, 4) + line([(cx - 10, 112), (cx, 116), (cx + 10, 112)], 3)
    return b
def bladder(x, y, rx=34, ry=30, f=PEE): return el(x, y, rx, ry, f)
def tract(cx, ky=325, by=500, s=.9):
    b = ''
    for k in (-1, 1): b += path(f'M {cx+k*40},{ky+10} C {cx+k*18},{ky+50} {cx+k*40},{by-60} {cx+k*18},{by-18}', w=13) + path(f'M {cx+k*40},{ky+10} C {cx+k*18},{ky+50} {cx+k*40},{by-60} {cx+k*18},{by-18}', w=7, col=PEE)
    b += path(f'M {cx},{by+20} L {cx},{by+68}', w=13) + path(f'M {cx},{by+20} L {cx},{by+68}', w=7, col=PEE)
    return b + kid(cx - 56, ky, s) + kid(cx + 56, ky, s, -1) + bladder(cx, by)
def lungs(cx, y=235):
    b = ''
    for k in (-1, 1): b += path(f'M {cx+k*14},{y-52} C {cx+k*50},{y-62} {cx+k*84},{y+10} {cx+k*78},{y+56} C {cx+k*50},{y+50} {cx+k*26},{y+56} {cx+k*14},{y+36} Z', '#f2b3a8')
    return path(f'M {cx},{y-90} L {cx},{y-40}', w=12) + path(f'M {cx},{y-90} L {cx},{y-40}', w=6, col='#fbe3da') + b
def rcell(x, y, r=17): return circ(x, y, r, RED) + el(x, y, r * .45, r * .45, '#a8231f')
def key(items, x, y, dx, size=24):
    b = ''
    for i, (c, s) in enumerate(items): b += circ(x + i * dx, y, 10, c) + L(x + i * dx + 20, y + 8, s, size, 'start')
    return b

# ---- cards
cell = lambda x, y, r: circ(x, y, r, '#cfe7f7') + circ(x, y, r * .28, '#9a86cf')
save(title('One of your cells at work') + cell(400, 320, 130) + arrow(110, 240, 272, 285) + arrow(110, 400, 272, 360) + arrow(528, 285, 690, 240) + arrow(528, 360, 690, 400)
     + L(130, 215, 'sugar', 28) + L(130, 445, 'oxygen', 28) + L(660, 205, 'carbon dioxide', 28) + L(680, 445, 'water', 28) + L(400, 540, 'The cell uses sugar and oxygen to get energy.'), 'expl.0')
save(title('What a cell sends out') + cell(300, 310, 130) + arrow(430, 310, 560, 310) + dot(590, 290, 9, CO2) + dot(620, 318, 9, CO2) + dot(650, 292, 9, CO2) + L(620, 370, 'carbon dioxide', 28) + L(300, 500, 'a cell', 28), 'term.0')
b = title('The blood carries the wastes away')
for i in range(5): b += cell(120 + i * 140, 190, 62)
b += rect(0, 330, 800, 120, BLOOD, 0) + ''.join(rcell(90 + i * 190, 405, 22) for i in range(4))
for i in range(5): b += arrow(120 + i * 140, 256, 120 + i * 140, 338) + dot(144 + i * 140, 292, 9, CO2) + dot(160 + i * 140, 358, 9, CO2)
b += L(400, 120, 'cells') + L(160, 490, 'blood flowing past', 25) + arrow(300, 482, 420, 482) + circ(120, 548, 10, CO2) + L(142, 556, 'carbon dioxide', 25, 'start') + rcell(470, 548, 17) + L(498, 556, 'red blood cell', 25, 'start')
save(b, 'expl.0.0')
liver = lambda x, y, s=1: g(path('M -100,10 C -100,-50 -40,-62 30,-46 C 70,-36 100,-30 112,-16 C 80,10 40,20 0,44 C -50,70 -96,60 -100,10 Z', LIV), x, y, s)
b = title('How protein ends up as urea') + ''.join(circ(70 + i * 27, 200 + (12 if i % 2 else -12), 15, PROT) for i in range(5)) + L(124, 265, 'protein', 27) + Ls(124, 300, ['from dal, egg, milk'], 23)
b += arrow(205, 200, 275, 200) + circ(330, 200, 22, '#d8452f') + L(330, 265, 'ammonia', 27) + L(330, 300, 'a poison', 23)
b += arrow(375, 200, 440, 200) + liver(560, 195) + L(555, 295, 'the liver changes it', 25) + arrow(560, 315, 560, 385) + ''.join(circ(x, y, 14, UREA) for x, y in ((520, 420), (560, 430), (600, 418))) + L(560, 485, 'urea', 28) + L(560, 520, 'much safer in the blood', 25)
save(b, 'expl.1', 'term.3')
b = body(400) + g(path('M 20,-30 C 60,-30 60,30 20,46 C -4,54 -16,30 0,14 C 10,0 4,-20 20,-30 Z', '#eab08a'), 440, 325, .9) + liver(368, 318, .62)
b += lead((312, 318), (215, 318)) + L(205, 326, 'liver', 28, 'end') + lead((475, 330), (590, 330)) + L(600, 338, 'stomach', 28, 'start') + Ls(108, 470, ['the body\'s', 'right side'], 24) + Ls(690, 470, ['the body\'s', 'left side'], 24)
save(b, 'expl.1.0')
def ways():
    b = body(400) + lungs(400) + kid(352, 350, .72) + kid(448, 350, .72, -1)
    for x, y in ((246, 250), (240, 290), (556, 260), (232, 340), (564, 310), (372, 62), (424, 62)): b += path(f'M {x},{y} c 7,10 7,18 0,18 c -7,0 -7,-8 0,-18 Z', WATER, 2)
    b += line([(455, 228), (600, 170)], 3) + L(612, 150, 'LUNGS', 27, 'start') + L(612, 182, 'carbon dioxide', 24, 'start')
    b += line([(470, 350), (606, 370)], 3) + L(612, 366, 'KIDNEYS', 27, 'start') + L(612, 398, 'urea, extra salt,', 24, 'start') + L(612, 428, 'extra water', 24, 'start')
    return b + line([(226, 300), (186, 290)], 3) + L(180, 260, 'SKIN', 27, 'end') + L(180, 292, 'sweat: water,', 24, 'end') + L(180, 322, 'a little salt', 24, 'end')
save(ways(), 'expl.2', 'term.1')
def backk(cx=400):
    b = body(cx, True)
    for i in range(9): b += rect(cx - 13, 168 + i * 31, 26, 23, '#fbf3df', 6)
    for k in (-1, 1):
        b += kid(cx + k * 52, 345, .85, 1 if k < 0 else -1)
        for i, (w, d) in enumerate(((70, 22), (80, 30), (82, 40))): b += path(f'M {cx+k*15},{224+i*36} C {cx+k*40},{218+i*36} {cx+k*w},{228+i*36} {cx+k*(w+6)},{224+i*36+d}', w=13) + path(f'M {cx+k*15},{224+i*36} C {cx+k*40},{218+i*36} {cx+k*w},{228+i*36} {cx+k*(w+6)},{224+i*36+d}', w=7, col='#fbf3df')
    return b
def backl(): return backk() + lead((484, 330), (620, 290)) + L(628, 286, 'lowest ribs', 27, 'start') + lead((462, 365), (620, 390)) + L(628, 398, 'kidney', 27, 'start') + lead((338, 365), (180, 390)) + L(172, 398, 'kidney', 27, 'end') + lead((388, 212), (200, 190)) + L(192, 198, 'backbone', 27, 'end') + L(690, 560, 'seen from behind', 24)
save(backl(), 'expl.3', 'term.4')
def tube(d, c, w=26): return path(d, w=w) + path(d, w=w - 8, col=c)
b = title('Three tubes meet at each kidney') + tube('M 800,210 L 400,265', BLOOD, 44) + tube('M 800,330 L 400,300', VEIN, 48) + tube('M 395,325 C 430,370 440,430 440,600', PEE, 24) + kid(300, 300, 3.1)
b += arrow(640, 174, 520, 191) + L(600, 145, 'blood comes in', 27) + arrow(520, 378, 640, 387) + L(650, 430, 'cleaned blood goes out', 26) + arrow(480, 470, 480, 550) + Ls(522, 505, ['urine goes down', 'the ureter'], 26, 'start') + L(250, 530, 'kidney', 28)
save(b, 'expl.3.0')
def glom(t, labels=True):
    b = title(t) + path('M 250,140 C 130,200 130,440 300,480 C 420,510 560,470 570,330 C 575,200 470,110 360,118', '#fdf0b8', 6) + tube('M 570,340 L 800,400', '#fdf0b8', 54)
    loop = 'M 0,90 C 120,110 230,120 290,200 C 340,260 250,300 260,240 C 270,180 380,170 400,240 C 420,310 330,330 330,280 C 330,220 480,230 470,310 C 460,380 380,370 390,330 C 400,290 300,320 300,370 C 300,430 420,430 410,380 C 395,320 260,360 240,320 C 200,240 130,200 0,190'
    b += path(loop, w=34) + path(loop, w=25, col=BLOOD)
    for x, y in ((60, 97), (170, 117), (300, 238), (390, 222), (466, 300), (330, 424), (100, 210)): b += rcell(x, y, 10)
    for x, y, c in ((230, 410, UREA), (255, 440, SALT), (500, 400, SUG), (530, 300, SALT), (440, 430, UREA), (480, 180, SUG), (420, 150, UREA), (200, 340, SUG), (530, 360, UREA), (590, 350, SUG), (640, 366, SALT), (690, 376, UREA), (350, 465, SALT)): b += circ(x, y, 8, c)
    b += L(66, 158, 'blood in', 24) + L(70, 250, 'blood out', 24) + lead((480, 270), (620, 190)) + Ls(628, 170, ['glomerulus:', 'the ball'], 25, 'start') + lead((560, 280), (620, 260)) + L(628, 268, 'the cup', 25, 'start') + L(700, 455, 'to the tube', 25)
    return b + key([(SUG, 'sugar'), (SALT, 'salt'), (UREA, 'urea')], 60, 555, 130) + rcell(470, 555, 14) + L(494, 563, 'red blood cell (stays in)', 24, 'start')
save(glom('The filter: a ball of blood vessels in a cup'), 'expl.4', 'term.7')
b = title('What fits through the holes?') + rect(0, 110, 800, 190, '#f6b9ae', 0) + L(120, 145, 'inside the blood', 25)
for x in range(0, 800, 100): b += rect(x + 15, 300, 70, 26, BLOOD, 6)
b += circ(210, 222, 66, RED) + el(210, 222, 30, 30, '#a8231f') + L(375, 200, 'red blood cell', 24)
b += path('M 540,236 C 520,200 560,180 585,200 C 610,170 650,200 630,228 C 655,250 620,285 595,262 C 570,290 530,270 540,236 Z', PROT) + L(590, 160, 'large protein', 24)
for x, c in ((0, SUG), (100, SALT), (300, UREA), (400, SUG), (500, SALT), (700, UREA)): 
    x = x or 800
    if x < 800: b += circ(x, 285, 9, c) + circ(x, 345, 9, c) + line([(x, 362), (x, 385)], 3) + poly([(x - 7, 385), (x + 7, 385), (x, 399)], INK)
b += L(400, 440, 'in the cup', 25) + key([(SUG, 'sugar'), (SALT, 'salt'), (UREA, 'urea')], 170, 490, 170) + L(400, 560, 'Not to scale: sugar, salt and urea are really far smaller.', 24)
save(b, 'expl.4.0')
def neph(x, y, s=1, lab=True):
    d = 'M 90,20 C 170,40 140,-60 210,-50 C 280,-40 180,70 260,60 C 330,50 250,240 300,250 C 350,260 300,40 360,20 C 430,0 380,120 440,130'
    b = tube(d, PEE, 24) + circ(40, 0, 62, '#fdf0b8')
    lo = 'M -60,-60 C 0,-40 20,-40 30,-20 C 44,8 10,24 12,-4 C 14,-34 66,-30 64,0 C 62,34 24,40 30,10 C 36,-10 70,30 34,34 C 0,36 0,0 -70,10'
    return g(b + path(lo, w=15) + path(lo, w=9, col=BLOOD), x, y, s)
b = title('One nephron, drawn very large') + kid(120, 320, 2) + rect(66, 240, 16, 16, '#fff', 2) + dashed([(82, 240), (290, 150)]) + dashed([(82, 256), (290, 440)]) + rect(290, 110, 490, 400, '#fffdf5', 14) + neph(350, 230, .95)
b += Ls(390, 325, ['ball in', 'a cup'], 25) + L(660, 155, 'long thin tube', 25) + L(150, 480, 'kidney', 26) + L(535, 555, 'about a million of these in each kidney', 25)
save(b, 'expl.4.1')
b = title('One nephron, drawn very large') + neph(210, 230, 1.05) + Ls(140, 340, ['ball in a cup:', 'the filter'], 26) + L(610, 150, 'long thin tube', 26) + L(400, 560, 'about a million of these in each kidney', 26)
save(b, 'term.6')
b = title('The tube gives back what you need') + tube('M 0,210 L 800,210', '#fdf0b8', 100) + tube('M 0,400 L 800,400', BLOOD, 84) + L(110, 140, 'the tube') + L(140, 480, 'blood vessel')
for x, c in ((130, SUG), (230, WATER), (330, SALT), (430, WATER), (530, SUG), (630, WATER)): b += circ(x, 220, 12, c) + arrow(x, 240, x, 365) + circ(x, 400, 12, c)
for x in (80, 180, 280, 380, 480, 580): b += circ(x, 190, 11, UREA)
b += circ(690, 190, 11, UREA) + circ(740, 225, 11, UREA) + line([(590, 140), (740, 140)], 4) + poly([(740, 130), (740, 150), (758, 140)], INK) + L(480, 148, 'on to urine') + key([(SUG, 'sugar'), (SALT, 'salt'), (WATER, 'water'), (UREA, 'urea: a lot stays')], 90, 545, 145)
save(b, 'expl.5', 'term.8')
b = title('Out of every 100 drops of water filtered')
for i in range(100): b += path(f'M {215+i%10*41},{92+i//10*41} c 15,18 15,30 0,30 c -15,0 -15,-12 0,-30 Z', PEE if i == 99 else '#7cc0ea', 2.5)
b += Ls(95, 270, ['99 go', 'back into', 'the blood'], 26) + Ls(705, 445, ['1 becomes', 'urine'], 26) + lead((640, 470), (602, 474))
save(b, 'expl.5.0')
b = title('What happens to each of them?')
b += rect(190, 90, 600, 90, '#f6b9ae') + L(95, 142, 'in the blood', 24) + rect(190, 245, 222, 26, BLOOD, 4) + rect(452, 245, 338, 26, BLOOD, 4) + L(95, 265, 'the filter', 24) + rect(190, 300, 600, 110, '#fdf0b8') + L(95, 362, 'in the tube', 24) + rect(190, 470, 600, 60, PEE) + L(95, 508, 'urine', 24)
b += rcell(260, 142, 24) + Ls(260, 212, ['red cell: too big'], 23).replace('x="260"', 'x="282"')
b += circ(400, 142, 13, SUG) + line([(390, 160), (390, 350), (430, 350)], 4) + arrow(430, 350, 430, 165) + L(470, 145, 'sugar', 23)
b += circ(570, 142, 13, UREA) + arrow(570, 160, 570, 462) + L(570, 120, 'urea', 23) + poly([(700, 128), (728, 128), (714, 154)], '#39a0a0') + arrow(714, 160, 714, 462) + L(702, 120, 'new medicine', 22)
for x in (390, 570, 714): b += f'<rect x="{x-9}" y="245" width="18" height="26" fill="#fff6e0"/>' + line([(x, 240), (x, 278)], 4)
b += L(500, 335, 'taken back', 23) + L(500, 362, 'by pumps', 23) + Ls(642, 350, ['not taken back'], 0) + L(400, 572, 'No pump takes the medicine back, or all of the urea, so they leave.', 24)
save(b, 'expl.6')
b = body(400) + tract(400) + lead((455, 320), (600, 290)) + L(608, 298, 'kidneys', 27, 'start') + lead((425, 420), (600, 405)) + L(608, 413, 'ureters', 27, 'start') + lead((434, 500), (600, 500)) + L(608, 508, 'bladder', 27, 'start') + lead((392, 556), (210, 556)) + L(200, 564, 'urethra', 27, 'end')
save(b, 'expl.7', 'term.10')
def blad():
    b = title('The bladder stretches as it fills')
    for x, rx, ry, s in ((210, 55, 42, 'nearly empty'), (560, 135, 140, 'full')):
        for k in (-1, 1): b += tube(f'M {x+k*rx*.6},{110} L {x+k*rx*.6},{330-ry*.75}', PEE, 20)
        b += tube(f'M {x},{330+ry-6} L {x},{330+ry+50}', PEE, 22) + el(x, 330, rx + 8, ry + 8, PINK) + el(x, 330, rx - 4, ry - 4, PEE) + L(x, 565, s, 28)
    return b + Ls(338, 130, ['ureters'], 25) + Ls(346, 305, ['stretchy', 'muscle'], 24) + lead((398, 318), (420, 318)) + lead((294, 318), (272, 322))
save(blad(), 'expl.7.0', 'term.11')
b = title('100 drops of urine')
for i in range(100): b += rect(200 + i % 10 * 40, 80 + i // 10 * 40, 36, 36, '#8a5a2b' if i >= 95 else WATER, 6)
b += Ls(95, 250, ['95 are', 'water'], 27) + Ls(705, 430, ['5 are urea,', 'salts and', 'other wastes'], 25) + lead((640, 462), (600, 462))
save(b, 'expl.8')
b = title('Where the yellow comes from')
for i, x in enumerate((110, 305, 500, 695)):
    if i: b += arrow(*((172, 220, 222, 220), (396, 220, 446, 220), (545, 220, 630, 220))[i - 1])
b += rcell(80, 200, 28) + rcell(135, 240, 28) + Ls(110, 330, ['old red blood', 'cells are', 'broken down'], 24)
b += tube('M 250,160 C 370,150 370,210 300,215 C 230,220 240,285 365,275', '#eab08a', 40) + ''.join(g(rect(-13, -5, 26, 10, '#3f9a6a', 5), x, y, .8, r) for x, y, r in ((300, 158, 10), (290, 216, -5), (330, 277, 0), (348, 185, 60))) + Ls(305, 330, ['bacteria in the', 'gut change', 'the colour'], 24)
b += kid(505, 220, 1.3) + Ls(500, 330, ['the kidneys', 'send it out'], 24) + poly([(650, 150), (740, 150), (730, 280), (660, 280)], '#f4fafc') + poly([(654, 195), (736, 195), (730, 280), (660, 280)], PEE) + Ls(695, 330, ['yellow', 'urine'], 24)
b += g(rect(-13, -5, 26, 10, '#3f9a6a', 5), 270, 500) + L(296, 508, 'bacteria (really far too small to see)', 24, 'start')
save(b, 'expl.8.0')
b = title('How the brain changes the urine') + line([(400, 75), (400, 590)], 3)
for x, h, n, back, hh, f, t in ((200, 'You drank a lot', 2, 1, 150, '#fbf0b0', 'a lot, pale'), (600, 'Hot day, no water', 7, 3, 45, '#d9a21e', 'a little, dark')):
    b += L(x, 110, h, 27) + L(x, 150, ('less' if n == 2 else 'more') + ' ADH from the brain', 24) + ''.join(poly([(x - 84 + i * 28 + (70 if n == 2 else 0), 170), (x - 64 + i * 28 + (70 if n == 2 else 0), 170), (x - 74 + i * 28 + (70 if n == 2 else 0), 188)], '#e06aa8') for i in range(n))
    b += tube(f'M {x-150},250 L {x+150},250', '#fdf0b8', 50) + ''.join(arrow(x + (i - (back - 1) / 2) * 60, 262, x + (i - (back - 1) / 2) * 60, 322) for i in range(back)) + tube(f'M {x-150},345 L {x+150},345', BLOOD, 34)
    b += L(x, 393, ('little' if back == 1 else 'nearly all the') + ' water taken back', 23) + poly([(x - 55, 410), (x + 55, 410), (x + 45, 545), (x - 45, 545)], '#f4fafc') + poly([(x - 45 - hh * .05, 545 - hh * .8), (x + 45 + hh * .05, 545 - hh * .8), (x + 45, 545), (x - 45, 545)], f) + L(x, 580, t, 25)
b += L(400, 224, 'tube', 23).replace('<text', '<rect x="368" y="202" width="64" height="30" fill="#fff6e0"/><text') + L(400, 318, 'blood', 23).replace('<text', '<rect x="362" y="296" width="76" height="30" fill="#fff6e0"/><text')
save(b, 'expl.9.0')
b = title('Inside a dialysis machine') + rect(60, 110, 680, 150, '#f6b9ae') + rect(60, 300, 680, 150, WATER)
for x in range(60, 740, 68): b += rect(x + 9, 262, 50, 36, '#fff', 6)
for x, y in ((120, 200), (280, 190), (430, 205), (590, 190)): b += rcell(x, y, 30)
for x in (196, 332, 468, 604): b += circ(x, 236, 10, UREA) + line([(x, 254), (x, 326)], 4) + poly([(x - 8, 322), (x + 8, 322), (x, 338)], INK) + circ(x, 356, 10, UREA)
b += L(180, 148, 'the person\'s blood', 25) + arrow(320, 140, 440, 140) + L(250, 425, 'clean, salty water', 25) + arrow(480, 418, 360, 418).replace('x1="480"', 'x1="500"').replace('x2="360"', 'x2="390"') + Ls(400, 495, ['A thin sheet full of tiny holes is between them.'], 25) + circ(150, 545, 10, UREA) + L(170, 553, 'urea goes through', 25, 'start') + rcell(440, 545, 16) + L(466, 553, 'blood cells stay', 25, 'start')
save(b, 'expl.10')
gv = body(190, f='#b57a50') + kid(246, 325, .9, -1) + bladder(190, 500) + path('M 226,335 C 208,400 220,440 206,478', w=13) + path('M 226,335 C 208,400 220,440 206,478', w=7, col=PEE)
GREY = '#a79a94'
gt = body(190) + kid(134, 325, .7, 1, GREY) + kid(246, 325, .7, -1, GREY) + bladder(190, 510) + path('M 138,452 C 150,500 160,500 170,498', w=13) + path('M 138,452 C 150,500 160,500 170,498', w=7, col=PEE) + kid(130, 436, .9)
b = g(gv, 8, 75, .84) + g(gt, 472, 75, .84) + L(168, 62, 'gave one kidney', 26) + L(632, 62, 'got a new kidney', 26)
b += lead((230, 350), (338, 300)) + Ls(398, 275, ['one kidney', 'left'], 24) + lead((575, 350), (462, 370)) + Ls(400, 375, ['old kidney'], 24) + lead((565, 442), (466, 490)) + L(398, 500, 'new kidney', 24)
save(b, 'expl.11')
b = title('One tiny bag of air in the lung') + circ(330, 310, 210, BLOOD) + circ(330, 310, 150, '#dff1fa') + tube('M 330,175 L 330,90', '#dff1fa', 60) + L(330, 300, 'air', 30)
for a in (20, 65, 115, 160, 205, 335):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); b += circ(330 + 182 * c, 310 + 182 * s, 9, CO2) + arrow(330 + 166 * c, 310 + 166 * s, 330 + 110 * c, 310 + 110 * s) + circ(330 + 88 * c, 310 + 88 * s, 9, CO2)
b += lead((530, 250), (590, 220)) + Ls(600, 200, ['blood flowing', 'around the bag'], 25, 'start') + circ(604, 340, 10, CO2) + Ls(624, 348, ['carbon', 'dioxide goes', 'from the blood', 'into the air'], 24, 'start') + arrow(330, 200, 330, 95) + L(374, 92, 'breathed out', 24, 'start')
save(b, 'expl.12')
b = title('A sweat gland, drawn very large') + rect(0, 170, 800, 90, '#d9a273', 0) + rect(0, 260, 800, 340, '#efc3a2', 0)
d = 'M 400,165 L 400,400 C 400,440 300,430 310,470 C 320,520 480,420 490,470 C 500,530 320,470 330,520 C 340,570 470,520 470,545'
b += tube(d, WATER, 30) + path('M 400,92 c 32,36 32,66 0,66 c -32,0 -32,-30 0,-66 Z', WATER) + lead((432, 130), (540, 120)) + L(548, 128, 'sweat', 27, 'start') + lead((416, 168), (540, 214)) + L(548, 222, 'pore', 27, 'start') + lead((496, 490), (590, 500)) + L(598, 508, 'coiled end', 27, 'start')
for y in (300, 350): b += circ(372, y, 8, SALT) + line([(362, y), (326, y)], 3) + poly([(328, y - 7), (328, y + 7), (314, y)], INK) + circ(300, y, 8, SALT)
b += Ls(150, 320, ['some salt is', 'taken back'], 25) + L(110, 150, 'outside', 25) + L(110, 225, 'skin', 25)
save(b, 'expl.13')
b = title('Food goes along the tube of the gut') + rect(60, 110, 680, 70, BLOOD) + L(160, 155, 'blood') + rect(60, 260, 680, 130, '#eab08a') + rect(60, 282, 680, 86, '#fbe7d3', 0)
for x in (150, 380, 610): b += el(x, 325, 30, 20, '#e9dca0') 
b += arrow(200, 325, 320, 325) + arrow(430, 325, 550, 325) + ''.join(circ(x, 300, 9, SUG) + arrow(x, 285, x, 188) + circ(x, 150, 9, SUG) for x in (270, 340, 480, 550))
b += L(90, 430, 'mouth end', 25, 'start') + L(710, 430, 'bottom end', 25, 'end') + el(110, 500, 24, 16, '#e9dca0') + L(144, 508, 'guava seed: stays in the tube all the way', 25, 'start') + circ(110, 552, 9, SUG) + L(144, 560, 'digested food: goes through the wall into the blood', 25, 'start')
save(b, 'expl.14')
b = title("Kolff's artificial kidney, 1943") + path('M 120,360 L 150,520 L 650,520 L 680,360 Z', '#cf9f63') + rect(170, 180, 460, 250, '#e0b478', 20)
for i in range(11): b += line([(195 + i * 40, 183), (215 + i * 40, 428)], 13) + line([(195 + i * 40, 183), (215 + i * 40, 428)], 7, f'stroke="{BLOOD}"')
b += f'<path d="M 128,400 L 150,518 L 650,518 L 672,400 Z" fill="{WATER}" opacity=".8"/>' + line([(128, 400), (672, 400)], 3) + tube('M 20,120 C 120,110 160,150 196,182', BLOOD, 18) + tube('M 615,428 C 700,350 700,160 780,130', BLOOD, 18)
b += Ls(100, 200, ['blood', 'in'], 24) + Ls(745, 300, ['blood', 'back'], 24) + L(400, 150, 'turning wooden drum', 25) + L(400, 475, 'tub of salty water', 26) + L(400, 565, 'The blood runs inside a clear tube wound around the drum.', 24)
save(b, 'expl.15')
b = body(400, f='#d9a67e') + lungs(400) + kid(344, 372, .8) + kid(456, 372, .8, -1) + path('M 404,232 C 430,214 448,246 410,276 C 384,262 384,222 404,232 Z', RED) + liver(366, 308, .5) + dashed([(400, 20), (400, 600)], INK, 3)
b += lead((325, 230), (190, 200)) + lead((475, 230), (610, 200)) + L(182, 208, 'lung', 26, 'end') + L(618, 208, 'lung', 26, 'start') + lead((322, 378), (190, 410)) + lead((478, 378), (610, 410)) + L(182, 418, 'kidney', 26, 'end') + L(618, 418, 'kidney', 26, 'start') + lead((425, 244), (610, 300)) + L(618, 308, 'one heart', 26, 'start') + lead((318, 308), (190, 308)) + L(182, 316, 'one liver', 26, 'end')
save(b, 'expl.16')
b = body(400) + tract(400) + lead((344, 320), (200, 290)) + L(192, 298, 'kidney', 27, 'end') + lead((456, 320), (600, 290)) + L(608, 298, 'kidney', 27, 'start') + lead((434, 500), (600, 500)) + L(608, 508, 'bladder', 27, 'start') + lead((374, 420), (200, 420)) + L(192, 428, 'thin tubes', 27, 'end')
save(b, 'summary')
# ---- opening
def strainer(x, y, s=1, lining=None):
    b = path('M -90,0 C -80,80 80,80 90,0 Z', '#e9edf2') + ''.join(line([(i, 2), (i, 56 - abs(i) * .35)], 1.5) for i in range(-70, 71, 14)) + ''.join(line([(-85 + j * 3, j * 9 + 8), (85 - j * 3, j * 9 + 8)], 1.5) for j in range(4))
    if lining: b += path('M -96,-8 C -80,66 80,66 96,-8 C 60,8 -60,8 -96,-8 Z', lining)
    return g(b + line([(-94, 0), (94, 0)], 7) + line([(94, 0), (190, -22)], 9), x, y, s)
def glass(x, y, w, h, f, lev=.8, c=STEEL): 
    t = y + h * (1 - lev)
    return poly([(x - w / 2, y), (x + w / 2, y), (x + w * .4, y + h), (x - w * .4, y + h)], '#f4f8fb') + poly([(x - w / 2 + w * .1 * (1 - lev), t), (x + w / 2 - w * .1 * (1 - lev), t), (x + w * .4, y + h), (x - w * .4, y + h)], f)
TEA = '#b9763c'
def spots(n, x0, y0, x1, y1, cols, r=8, seed=3, gap=30):
    rn, out, b = random.Random(seed), [], ''
    while len(out) < n:
        p = (rn.uniform(x0, x1), rn.uniform(y0, y1))
        if all(math.dist(p, q) > gap for q in out): out.append(p)
    return ''.join(circ(round(x), round(y), r, cols[i % len(cols)]) for i, (x, y) in enumerate(out))
b = title('Sweet tea poured through a strainer') + g(glass(0, 0, 130, 150, TEA, .6), 190, 130, 1, 60) + path('M 262,212 C 330,215 350,240 352,262', TEA, 2) + strainer(380, 290, 1.3)
b += ''.join(g(el(0, 0, 13, 6, '#3c2a1c'), x, y, 1, r) for x, y, r in ((330, 318, 20), (360, 330, -10), (395, 322, 30), (425, 330, 0), (378, 348, 15))) + line([(380, 378), (380, 440)], 8, f'stroke="{TEA}"') + glass(380, 420, 150, 150, TEA, .75) + spots(6, 330, 475, 430, 555, [SUG], 8, 4, 28)
b += lead((450, 325), (560, 380)) + L(568, 388, 'tea leaves stay', 26, 'start') + lead((436, 500), (530, 490)) + L(538, 498, 'sugar goes through', 26, 'start') + L(620, 250, 'strainer', 26)
save(b, 'hook')
b = title('A tiny drop of blood, seen very large') + el(330, 320, 270, 220, '#f6b9ae') + rcell(200, 260, 46) + rcell(430, 420, 46) + rcell(400, 200, 46)
for x, y, c in ((300, 170, SUG), (280, 300, UREA), (340, 300, SALT), (180, 380, SUG), (240, 430, UREA), (320, 470, SALT), (480, 300, UREA), (530, 250, SUG), (510, 350, SALT), (320, 370, SUG), (130, 320, SALT), (480, 200, SALT), (350, 420, UREA), (290, 230, SALT), (230, 340, SUG), (420, 320, SUG)): b += circ(x, y, 12, c)
b += circ(630, 190, 12, SUG) + L(652, 199, 'sugar', 26, 'start') + circ(630, 245, 12, SALT) + L(652, 254, 'salt', 26, 'start') + circ(630, 300, 12, UREA) + L(652, 309, 'a waste', 26, 'start') + rcell(630, 360, 18) + L(656, 369, 'blood cell', 25, 'start') + Ls(695, 450, ['How can only the', 'waste leave?'], 24)
save(b, 'intro')
# ---- steps
b = body(400) + L(160, 250, '?', 110) + L(650, 250, '?', 110) + Ls(108, 340, ['Where are', 'your kidneys?'], 24) + Ls(660, 340, ['How big is', 'one?'], 26)
save(b, 'setup.a1.0')
def noarm(cx):
    b = path(f'M {cx-26},118 C {cx-26},150 {cx-60},155 {cx-105},163 C {cx-130},170 {cx-126},230 {cx-124},262 L {cx-100},360 C {cx-116},420 {cx-120},450 {cx-120},610 L {cx+120},610 C {cx+120},450 {cx+116},420 {cx+100},360 L {cx+124},262 C {cx+126},230 {cx+130},170 {cx+105},163 C {cx+60},155 {cx+26},150 {cx+26},118 Z', '#f0a04a')
    return b + el(cx, 88, 42, 48, SKIN) + path(f'M {cx-44},100 C {cx-54},20 {cx+54},20 {cx+44},100 C {cx+30},128 {cx-30},128 {cx-44},100 Z', '#2b2233')
b = noarm(300)
for k in (-1, 1):
    arm = f'M {300+k*112},190 L {300+k*205},290 L {300+k*112},352'
    b += path(arm, w=48) + path(arm, w=40, col=SKIN) + path(f'M {300+k*112},352 L {300+k*62},338', w=24) + path(f'M {300+k*116},353 L {300+k*62},338', w=16, col=SKIN)
    b += dashed([(300 + k * 20, 290), (300 + k * 60, 300), (300 + k * 104, 318)]) 
b += lead((386, 308), (560, 250)) + L(568, 258, 'lowest ribs', 26, 'start') + lead((362, 338), (560, 340)) + L(568, 348, 'thumb', 26, 'start')
b += g(rect(-44, -36, 88, 74, SKIN, 24) + ''.join(line([(-22 + i * 22, -34), (-22 + i * 22, 4)], 3) for i in range(3)) + path('M -44,12 C -10,2 20,8 30,22', w=4), 640, 460) + Ls(640, 535, ['your fist'], 26)
save(b, 'setup.a1.1')
def paper(inner, extra=''): return rect(130, 20, 420, 560, '#ffffff', 6) + inner + extra
b = paper(g(body(400, f='#ffffff') + tract(400), 40, 30, .75).replace('translate(40 30)', 'translate(40 110)')) + g(poly([(0, -9), (150, -9), (150, 9), (0, 9)], '#f6c744') + poly([(0, -9), (-28, 0), (0, 9)], '#f3dcc0'), 600, 450, 1, -35)
b += L(340, 75, 'my drawing', 26) + lead((375, 355), (580, 250)) + L(588, 258, 'kidneys', 26, 'start') + lead((360, 420), (580, 340)) + L(588, 348, 'thin tubes', 26, 'start') + lead((365, 488), (580, 530)) + L(588, 540, 'bladder', 26, 'start')
save(b, 'setup.a1.2')
def bucket(x, y, s=1, f='#4c9fe0'): return g(path('M -40,-40 C -30,-90 30,-90 40,-40', w=4) + poly([(-44, -40), (44, -40), (32, 44), (-32, 44)], f) + el(0, -40, 44, 10, WATER), x, y, s)
b = title('180 litres filtered in one day')
for i in range(12): b += bucket(110 + i % 6 * 116, 190 + i // 6 * 170, 1.05)
b += L(400, 490, '12 buckets, 15 litres in each', 28) + L(400, 545, 'How much of this becomes urine?', 28)
save(b, 'setup.a2.0')
def bottle(x, y, s=1, lev=.95): return g(path('M -24,-150 L 24,-150 L 24,-120 C 60,-100 62,-90 62,-60 L 62,150 L -62,150 L -62,-60 C -62,-90 -60,-100 -24,-120 Z', '#f4f8fb') + path('M -60,-70 L 60,-70 L 62,150 L -62,150 Z', WATER, 3) + rect(-28, -176, 56, 28, '#e2574c', 5), x, y, s)
def spoon(x, y, s=1, r=0, f=STEEL): return g(line([(20, 0), (150, 0)], 9) + el(0, 0, 30, 19, f), x, y, s, r)
b = L(230, 120, '?', 90) + L(560, 120, '?', 90) + bottle(230, 350, 1.1) + glass(560, 390, 130, 130, WATER, .1) + rect(0, 517, 800, 90, WOOD, 0) + L(230, 565, 'rest of the litre', 26) + L(560, 565, '2 teaspoons', 26)
save(b, 'setup.a2.2')
def table(x, y, cols, rows, widths, h=54, fs=24):
    b = rect(x, y, sum(widths), h * (rows + 1), '#ffffff', 4); cx = x
    for c, w in zip(cols, widths):
        b += L(cx + w / 2, y + h / 2 + 8, c, fs); cx += w
        if cx < x + sum(widths): b += line([(cx, y), (cx, y + h * (rows + 1))], 3)
    return b + ''.join(line([(x, y + h * (i + 1)), (x + sum(widths), y + h * (i + 1))], 3) for i in range(rows))
b = title('Five scores for the smell, 0 to 3') + table(130, 90, ['When', 'Score'], 5, [380, 160], 76, 27)
for i, s in enumerate(['before the garlic', '5 minutes after', 'just after brushing', '1 hour after', '2 hours after']): b += L(320, 214 + i * 76, s, 27)
save(b, 'setup.a3.3')
def plate(x, y, rx=150, f='#d5dae2'): return el(x, y, rx, rx * .5, '#aab3c0') + el(x, y, rx * .76, rx * .36, f)
hand = lambda x, y: path(f'M {x+30},{y-30} L {x+170},{y-130}', w=52) + path(f'M {x+30},{y-30} L {x+180},{y-137}', w=44, col=SKIN) + path(f'M {x},{y} L {x+40},{y-32}', w=24) + path(f'M {x+1},{y-1} L {x+44},{y-35}', w=16, col=SKIN)
b = title('Rub a finger across each dry plate') + plate(210, 360, 165) + plate(590, 360, 165) + hand(210, 360) + L(210, 490, 'was salty water', 26) + L(590, 490, 'was plain water', 26) + L(590, 378, '?', 60) + L(130, 378, '?', 60)
save(b, 'setup.a4.2')
def leaves(ps): return ''.join(g(el(0, 0, 12, 6, '#3c2a1c'), x, y, 1, r) for x, y, r in ps)
b = glass(300, 180, 200, 270, TEA, .85) + leaves(((250, 430, 10), (285, 436, -15), (320, 428, 20), (350, 438, 0), (300, 415, 30))) + g(spoon(0, 0, 1.4, -75), 330, 370) + rect(0, 450, 800, 150, WOOD, 0) + path('M 550,450 C 570,380 650,380 670,450 Z', '#ffffff') + L(610, 500, 'salt, 1 level teaspoon', 25) + L(300, 500, 'tea leaves in hot water', 25) + L(400, 55, 'After 5 minutes, stir in the salt', 30)
save(b, 'setup.e1.0')
b = L(400, 55, 'Stir in the flour, then guess', 30) + glass(140, 190, 170, 230, TEA, .85) + leaves(((110, 405, 10), (150, 410, -15), (175, 402, 20))) + g(spoon(0, 0, 1, -8), 190, 150) + path('M 168,138 C 175,118 206,118 212,140 Z', '#f0dfb8') + L(300, 185, 'flour', 25)
b += strainer(330, 330, .62) + rect(460, 290, 120, 110, '#f3f6fa', 4) + ''.join(line([(460, 290 + i * 22), (580, 290 + i * 22)], 1.5) + line([(460 + i * 24, 290), (460 + i * 24, 400)], 1.5) for i in range(5)) + rect(640, 300, 110, 90, '#ffffff', 2) + rect(650, 312, 110, 90, '#ffffff', 2) + rect(0, 430, 800, 180, WOOD, 0) + L(140, 480, 'mixture', 25) + L(330, 480, 'strainer', 25) + L(520, 480, 'cloth', 25) + L(700, 480, 'two tissues', 25) + L(400, 550, 'Which of the four things will the tissue hold back?', 26)
save(b, 'setup.e1.1')
b = title('Compare the two afternoons') + L(205, 105, 'ordinary day', 27) + L(595, 105, 'water day', 27) + table(30, 130, ['time', 'shade', 'count'], 5, [120, 115, 115], 66) + table(420, 130, ['time', 'shade', 'count'], 5, [120, 115, 115], 66)
save(b, 'setup.e2.3')
b = title('Sort all the cards into three piles')
for x, s, f in ((150, 'STOPPED', '#f6b9ae'), (400, 'BACK', WATER), (650, 'OUT', PEE)): b += ''.join(rect(x - 75 + i * 5, 150 - i * 5, 150, 210, '#ffffff', 10) for i in range(4)) + rect(x - 95, 420, 190, 70, f, 14) + L(x, 466, s, 29)
save(b, 'setup.g1.3')
b = title('Plan your own filter') + rect(220, 90, 360, 400, '#ffffff', 6) + Ls(400, 290, ['my plan', '?'], 34, gap=60) + strainer(100, 180, .7) + rect(50, 310, 110, 90, '#ffffff', 2) + L(105, 440, 'tissue', 25) + L(100, 270, 'strainer', 25) + el(690, 160, 50, 26, 'none') + L(690, 225, 'rubber band', 24) + path('M 620,290 C 630,380 750,380 760,290 Z', STEEL) + L(690, 400, 'bowl', 25) + L(400, 550, 'Draw your idea, or lay out the things on the table.', 26)
save(b, 'setup.c1.1')
b = title('Write the two times side by side') + rect(80, 130, 290, 260, '#ffffff', 10) + rect(430, 130, 290, 260, '#ffffff', 10) + L(225, 185, 'one tissue filter', 27) + L(575, 185, 'my own filter', 27) + line([(120, 310), (240, 310)], 3) + L(300, 318, 'minutes', 26) + line([(470, 310), (590, 310)], 3) + L(650, 318, 'minutes', 26) + L(400, 480, 'Was your filter faster than half the first time?', 27)
save(b, 'setup.c1.3')
# ---- worksheets
b = body(400, f='#ffffff') + dashed([(292, 318), (508, 318)]) + lead((500, 318), (610, 290)) + Ls(618, 288, ['the lowest ribs', 'end here'], 25, 'start')
save(b, 'ws.ws-core.12')
b = title('One nephron, drawn very large') + neph(230, 260, 1.05)
for p in (((272, 262), (80, 420)), ((308, 300), (300, 440)), ((566, 440), (625, 480))): b += lead(*p)
for i, (x, y) in enumerate(((20, 460), (230, 480), (585, 520))): b += L(x + 12, y, f'{i+1}.', 26, 'start') + line([(x + 45, y), (x + 200, y)], 3)
save(b, 'ws.ws-stretch.10')
# ---- things needed
def pile(f, lab): return path('M -55,40 C -40,-30 40,-30 55,40 Z', f) + L(0, 75, lab, 25)
def lab(b, s): return b + L(0, 75, s, 25)
IT = {
 'paper': lab(rect(-42, -58, 84, 105, '#fff', 3), 'paper'), 'page': lab(rect(-40, -55, 80, 100, '#fff', 4) + rect(-40, -55, 14, 100, '#e2574c', 2) + ''.join(line([(-16, -32 + i * 18), (32, -32 + i * 18)], 2) for i in range(4)), 'notebook'),
 'pencil': lab(g(rect(-45, -8, 90, 16, '#f6c744', 2) + poly([(45, -8), (68, 0), (45, 8)], '#f3dcc0'), 0, 0, 1, -30), 'pencil'), 'yellow': lab(g(rect(-45, -12, 80, 24, PEE, 3) + poly([(35, -9), (58, 0), (35, 9)], PEE), 0, 0, 1, -30), 'yellow crayon'), 'orange': lab(g(rect(-45, -12, 80, 24, PEE, 3) + poly([(35, -9), (58, 0), (35, 9)], PEE), 0, -22, 1, -15) + g(rect(-45, -12, 80, 24, '#ec8a2c', 3) + poly([(35, -9), (58, 0), (35, 9)], '#ec8a2c'), 0, 18, 1, -15), 'crayons'),
 'garlic': lab(path('M 0,-45 C 40,-10 45,40 0,44 C -45,40 -40,-10 0,-45 Z', '#fbf6ea'), 'garlic clove'), 'curd': lab(path('M -60,-5 C -50,55 50,55 60,-5 Z', STEEL) + el(0, -5, 60, 16, '#fffef8'), 'curd rice'), 'brush': lab(g(rect(-60, -6, 100, 12, '#4c9fe0', 5) + rect(28, -22, 30, 17, '#fff', 2), 0, 0, 1, -20), 'toothbrush'), 'paste': lab(g(poly([(-55, -26), (-55, 26), (35, 16), (35, -16)], '#e7f3f8') + rect(35, -12, 20, 24, '#e2574c', 3), 0, 0, 1, -10), 'toothpaste'),
 'clock': lab(circ(0, -5, 46, '#fff') + line([(0, -5), (0, -36)], 5) + line([(0, -5), (22, 6)], 5), 'clock'), 'salt': pile('#ffffff', 'salt'), 'flour': pile('#f0dfb8', 'flour'), 'tea': pile('#4a3322', 'tea leaves'),
 'water': lab(glass(0, -55, 72, 100, WATER, .8), 'water'), 'water2': lab(glass(-42, -55, 66, 100, WATER, .85) + glass(42, -55, 66, 100, WATER, .85), '2 tumblers of water'), 'hot': lab(glass(0, -45, 72, 90, WATER, .8) + path('M -14,-52 c 8,-8 -8,-14 0,-22 M 12,-52 c 8,-8 -8,-14 0,-22', w=3), 'hot water'), 'tumbler': lab(poly([(-36, -55), (36, -55), (28, 45), (-28, 45)], STEEL) + el(0, -55, 36, 9, '#aab3c0'), 'tumbler'),
 'plates': lab(g(plate(0, 0, 62), -28, -14) + g(plate(0, 0, 62), 28, 16), '2 plates'), 'bowl': lab(path('M -55,-15 C -45,48 45,48 55,-15 Z', STEEL) + el(0, -15, 55, 14, '#aab3c0'), 'bowl'), 'spoon': lab(spoon(-50, 30, .8, -35), 'teaspoon'), 'spoon4': lab(''.join(spoon(-62 + i * 28, 30, .6, -60) for i in range(4)), '4 teaspoons'), 'bowls': lab(''.join(g(path('M -40,-12 C -32,34 32,34 40,-12 Z', STEEL) + el(0, -12, 40, 10, '#aab3c0'), x, y) for x, y in ((0, -32), (-42, 18), (42, 18))), '3 bowls'),
 'fan': lab(''.join(g(el(0, -30, 13, 30, '#a9cfe8'), 0, -10, .9, a) for a in (0, 120, 240)) + circ(0, -10, 9, INK), 'fan or Sun'), 'strainer': lab(strainer(-25, -15, .55), 'strainer'), 'cloth': lab(rect(-55, -50, 110, 95, '#8fc3ea', 3) + line([(-40, -50), (-40, 45)], 3, 'stroke="#fff"') + line([(40, -50), (40, 45)], 3, 'stroke="#fff"'), 'thin cloth'), 'tissue': lab(rect(-52, -46, 84, 78, '#fff', 2) + rect(-32, -34, 84, 78, '#fff', 2), 'tissues'), 'band': lab(el(0, -5, 50, 28, 'none').replace('stroke', 'stroke') + el(0, -5, 42, 21, 'none'), 'rubber bands'),
 'packets': lab(''.join(g(rect(-22, -30, 44, 60, c, 4) + rect(-15, -8, 30, 28, '#fff', 2), x, y) for c, x, y in (('#e2574c', -56, -56), ('#4c9fe0', 0, -56), ('#f6c744', 56, -56), ('#5fae4a', -56, 10), ('#f0a0b0', 0, 10), ('#9a86cf', 56, 10))), '6 food packets'),
}
IT['cloudy'] = lab(glass(0, -55, 72, 100, '#eadfbf', .8), 'flour water')
def things(key, names):
    b = rect(20, 20, 760, 560, WOOD, 20); n = len(names); cols = 2 if n <= 2 else 3 if n <= 6 else 4; rows = math.ceil(n / cols)
    for i, k in enumerate(names):
        r = i // cols; c = min(cols, n - r * cols)
        b += g(IT[k], 400 + (i % cols - (c - 1) / 2) * (700 / cols), 300 + (r - (rows - 1) / 2) * 178 - 10)
    save(b, key)
things('flow.a1', ['paper', 'pencil', 'yellow'])
things('flow.a3', ['garlic', 'curd', 'brush', 'paste', 'clock', 'page'])
things('flow.a4', ['salt', 'water', 'plates', 'spoon', 'bowl', 'fan'])
things('flow.e1', ['hot', 'tea', 'salt', 'flour', 'strainer', 'cloth', 'tissue', 'bowls', 'spoon4', 'tumbler', 'page'])
things('flow.e2', ['water2', 'clock', 'page', 'pencil', 'orange'])
things('flow.p1', ['packets', 'salt', 'bowl', 'page', 'pencil'][:2] + ['page', 'pencil'])
things('flow.c1', ['cloudy', 'tissue', 'cloth', 'strainer', 'bowl', 'tumbler', 'band', 'clock'])
# steps redrawn: a2 step 2, e1 step 6, a4 step 2
def arm(pts, w=22, c=SKIN): return ''.join(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{k}" stroke-width="{v}" stroke-linecap="round" stroke-linejoin="round"/>' for k, v in ((INK, w + 8), (c, w)))
save(rect(-20, 480, 840, 140, WOOD, 0) + bottle(170, 330, 1, .95) + L(170, 540, '1 litre of water', 27) + glass(600, 340, 130, 140, WATER, .12) + L(600, 540, 'steel tumbler', 27) + arm([(800, 150), (690, 190)], 44) + spoon(545, 245, 1, -20) + el(545, 243, 22, 11, WATER) + el(690, 192, 34, 26, SKIN)
     + path('M250,210 Q380,120 500,205', 'none', 6, RED) + poly([(512, 216), (484, 208), (502, 188)], RED) + L(380, 110, '2 teaspoons', 32), 'setup.a2.1')
b = L(400, 60, 'Write yes or no in every box', 32) + rect(40, 100, 720, 380, '#fffdf4', 10)
b += ''.join(line([(x, 100), (x, 480)], 3) for x in (180, 310, 460, 610)) + ''.join(line([(40, y), (760, y)], 3) for y in (210, 300, 390))
b += Ls(245, 148, ['tea', 'leaves']) + Ls(385, 148, ['spoon', 'seen?']) + Ls(535, 148, ['brown', 'colour']) + Ls(685, 148, ['salty', 'taste']) + ''.join(L(110, y, s, 27) for y, s in ((265, 'strainer'), (355, 'cloth'), (445, 'tissue')))
save(b + g(rect(0, -11, 170, 22, '#f6c744', 3) + poly([(170, -11), (204, 0), (170, 11)], '#f3d9b0') + rect(-18, -11, 20, 22, '#f4a6b8', 4), 300, 545), 'setup.e1.5')
b = line([(60, 530), (740, 530)], 4) + path('M262,300 C150,620 590,620 478,300', 'none', 7, '#8a5a34') + arm([(345, 395), (338, 445), (350, 492)], 26, '#4a5d8a') + arm([(395, 395), (402, 445), (390, 492)], 26, '#4a5d8a') + el(342, 503, 24, 11, '#3a3340') + el(398, 503, 24, 11, '#3a3340')
b += arm([(330, 262), (292, 320), (264, 302)], 20) + arm([(410, 262), (448, 320), (476, 302)], 20) + path('M326,240 Q370,222 414,240 L408,400 L332,400Z', '#f39a3a') + rect(356, 214, 28, 26, SKIN, 4) + circ(370, 165, 56, SKIN) + path('M314,160 Q316,100 370,102 Q424,100 426,160 Q400,126 370,128 Q340,126 314,160Z', '#2b2233')
b += dot(350, 172, 5) + dot(390, 172, 5) + line([(354, 192), (370, 199), (386, 192)], 4) + ''.join(path(f'M{x},{y} q8,13 0,19 q-8,-6 0,-19Z', WATER, 2.5) for x, y in ((338, 134), (370, 132), (402, 136), (304, 168), (437, 172)))
save(b + lead((520, 134), (414, 146)) + Ls(530, 128, ['sweat on', 'the forehead'], 27, 'start') + L(400, 580, 'skip or dance for 10 minutes', 29), 'setup.a4.1')

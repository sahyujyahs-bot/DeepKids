"""Code-drawn single objects, set-ups and plans (batch h502) for Science units: 'Spot it around you' and set-up pictures.
python3 app/build/drawings_py/map_h502.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js, then add with add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from map_h480 import (poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, sun, notebook, pencil, table, W, INK, RED, ORG, YEL, BLUE, NIGHT, WATER, GREY, LGREY, PAPER, SKIN, CREAM, arrowl, wrap)
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
STEEL, STEEL2, WOOD, TABLE, DARK = '#c9ced9', '#a9b0c0', '#b9824f', '#d9b98a', '#2b2f45'
def ground(y=470, col=TABLE): return rect(0, y, 800, 600 - y, col, 4)
def lt(x, y, s_, size=22): return plain(x, y, s_, size, '#fff6e0')
def steam(x, y, n=3, h=70):
    return ''.join(pth(f'M{x+dx},{y} q-14,-{h/4} 0,-{h/2} q14,-{h/4} 0,-{h/2}', 'none', 4, 'style="stroke:#9aa0b4;opacity:.8"') for dx in range(-26 * (n // 2), 26 * (n // 2) + 1, 26)[:n])

# 1 sesame seed on a woollen sock
U = 'sci.ecology.how-ecosystems-change.L4'
b = ground(430, '#e9d9bd')
sock = pth('M250,170 L420,170 L420,330 Q620,350 640,430 Q650,490 570,490 L330,490 Q230,480 250,380Z', '#b8c6e8', 5)
for k in range(10): sock += ln(260 + k * 16, 180, 260 + k * 16, 300, '#8fa0cc', 2.5)
sock += rect(250, 150, 170, 40, '#e8798a', 4, 6)
for k in range(14): sock += pth(f'M{330+k*22},{430+(k%2)*20} q8,-10 16,0', 'none', 2.5, 'style="stroke:#8fa0cc"')
b += sock + elp(500, 440, 15, 8, '#f0e2b0', 3, -20) + ln(500, 380, 500, 418, INK, 4)
b += arrowl([(560, 340), (512, 425)], INK, 4) + txt(780, 325, 'damp sesame seed', 24, a='end')
b += txt(330, 130, 'woollen sock', 24)
put(U, 'setup.a2.2', b + title('Press the damp seed on the sock'))

# 2 teaspoon and cup with a few drops
U = 'sci.ecology.levels-of-life.L4'
b = ground(430)
b += poly([(430, 250), (650, 250), (625, 430), (455, 430)], W, 4) + pth('M650,280 q60,10 40,60 q-14,34 -46,26', 'none', 8) + pth('M650,280 q60,10 40,60 q-14,34 -46,26', 'none', 4, 'style="stroke:#fff"')
b += poly([(446, 410), (634, 410), (627, 430), (453, 430)], '#bfe3f5', 0) + poly([(430, 250), (650, 250), (625, 430), (455, 430)], 'none', 4)
b += ''.join(circ(500 + k * 40, 420, 4, '#4aa3df', 1.5) for k in range(3))
b += pth('M110,350 L330,300', 'none', 14) + pth('M110,350 L330,300', 'none', 8, 'style="stroke:#c9ced9"') + f'<g transform="translate(100 352) rotate(-13)">' + elp(0, 0, 36, 22, STEEL, 4) + '</g>'
b += txt(210, 410, 'teaspoon', 24) + txt(540, 470, 'cup with a few drops of water', 22, y=0) if False else txt(210, 410, 'teaspoon', 24) + txt(540, 475, 'cup with a few drops of water', 23)
put(U, 'setup.ch1.2', b + title('A teaspoon and a cup of drops'))

# 3 street lamp at dusk
U = 'sci.electricity.switches.L4'
b = rect(0, 0, 800, 600, '#3b3f7a', 0) + rect(0, 0, 800, 200, '#2c2f66', 0) + rect(0, 330, 800, 100, '#e08a6a', 0, 0, 'opacity=".5"')
rnd = random.Random(3)
b += ''.join(circ(rnd.randint(20, 780), rnd.randint(30, 220), rnd.choice((1.5, 2)), '#fff6e0', 0) for _ in range(30))
b += poly([(0, 470), (800, 470), (800, 600), (0, 600)], '#4a4d5e', 4) + ln(0, 520, 800, 520, '#f6c744', 4, '30 24')
b += circ(545, 178, 110, '#ffd84a', 0, 'opacity=".16"') + circ(545, 178, 60, '#ffd84a', 0, 'opacity=".26"')
b += rect(390, 220, 20, 250, '#3a3a4a', 4) + rect(370, 460, 60, 14, '#3a3a4a', 4) + pth('M400,224 Q400,150 470,150 L520,150', 'none', 14) + pth('M400,224 Q400,150 470,150 L520,150', 'none', 7, 'style="stroke:#3a3a4a"')
b += poly([(500, 144), (590, 144), (570, 170), (520, 170)], '#3a3a4a', 4) + elp(545, 178, 26, 8, '#fff2a0', 3)
b += '<polygon points="520,184 570,184 640,470 450,470" fill="#fff2a0" opacity=".22"/>'
put(U, 'spot.3', b + lt(400, 570, 'a street lamp comes on as the sky gets dim'))

# 4 iron tawa on a stove
U = 'sci.energy.heat-moves.L3'
b = ground(380, '#8a8fa6') + rect(0, 380, 800, 20, '#6a6f8a', 4)
b0 = b; b = rect(180, 370, 440, 30, '#3a3a4a', 4, 6) + ''.join(rect(230 + k * 110, 340, 36, 30, '#6a6f8a', 3.5, 4) for k in range(3)) + rect(210, 300, 380, 40, '#c9ced9', 0, 0, 'opacity="0"')
b += poly([(120, 330), (680, 330), (640, 345), (160, 345)], '#2d2f3a', 4) + elp(400, 322, 300, 36, '#3a3d4a', 4) + elp(400, 316, 270, 26, '#4a4d5c', 3)
b += poly([(680, 322), (780, 300), (790, 322), (684, 342)], WOOD, 4) + ln(700, 322, 770, 308, '#8a5a30', 3)
b += txt(400, 255, 'iron tawa', 26) + txt(715, 285, 'wooden handle', 20)
b = b0 + f'<g transform="translate(-60 0)">{b}</g>' + txt(340, 440, 'stove', 24)
put(U, 'spot.0', b + title('An iron tawa on a stove'))

# 5 ice cube in a bowl
U = 'sci.energy.heat-moves.L5'
b = ground(400, TABLE)
b += pth('M200,300 Q200,430 400,440 Q600,430 600,300Z', W, 5) + elp(400, 300, 200, 26, '#eef2fa', 5) + elp(400, 305, 170, 18, '#d9dce6', 2)
ice = f'<g transform="translate(0 -20)">' + poly([(350, 270), (440, 270), (466, 292), (466, 340), (376, 340), (350, 318)], '#d5eefb', 4) + poly([(350, 270), (440, 270), (466, 292), (376, 292)], '#ecf8ff', 3) + poly([(376, 292), (466, 292), (466, 340), (376, 340)], '#c4e6f8', 3) + ln(386, 304, 386, 326, W, 4) + '</g>'
b += ice + txt(400, 520, 'one ice cube in a small bowl', 24)
put(U, 'setup.ch1.0', b + title('Ice cube in a bowl, on the table'))

# 7 suitcase on hanging luggage scale
U = 'sci.forces.measuring-forces.L3'
b = ln(400, 0, 400, 60, INK, 6) + circ(400, 70, 12, 'none', 5)
b += rect(350, 82, 100, 130, '#e9eef8', 5, 14) + rect(366, 100, 68, 44, '#b8f0c8', 4, 3) + plain(400, 134, '23.4', 28, '#1f3a2a', w=800) + plain(400, 182, 'kg', 20, w=700)
b += rect(388, 212, 24, 36, '#6a6f8a', 3, 4) + pth('M400,248 L400,290', 'none', 7)
b += pth('M340,360 q0,-70 60,-70 q60,0 60,70', 'none', 14) + pth('M340,360 q0,-70 60,-70 q60,0 60,70', 'none', 6, 'style="stroke:#6a6f8a"')
b += rect(230, 350, 340, 220, '#d7263d', 5, 22) + ''.join(ln(x, 362, x, 558, '#a81c2e', 4) for x in (300, 400, 500))
b += txt(590, 140, 'screen', 22, a='start') + ln(585, 135, 455, 125, INK, 3) + txt(640, 470, 'suitcase', 24) + txt(600, 215, 'hanging scale', 22, a='start') + ln(595, 210, 455, 190, INK, 3)
put(U, 'spot.2', b)

# 10 paper arrow stuck on ladle handle
U = 'sci.health.safe-at-home.L2'
b = ground(480, '#e9d9bd')
b += pth('M120,380 L560,300', 'none', 20) + pth('M120,380 L560,300', 'none', 11, 'style="stroke:#c9ced9"') + f'<g transform="translate(560 300) rotate(-10)">' + pth('M0,0 Q40,-20 90,0 Q80,60 20,60 Q-30,40 0,0Z', STEEL, 4) + '</g>'
b += poly([(250, 340), (300, 332), (300, 318), (340, 346), (300, 372), (300, 358), (250, 366)], '#f6c744', 4) + ln(150, 395, 150, 425, INK, 0)
b += txt(280, 405, 'paper arrow', 22) + txt(470, 480, 'steel ladle', 24, y=0) if False else txt(285, 410, 'paper arrow', 22) + txt(640, 410, 'ladle', 24) + txt(150, 340, 'handle', 22)
put(U, 'setup.a1.1', b + title('Stick the paper arrow on the handle'))

# 12 two leaves
U = 'sci.light.light-fingerprints.L5'
def leaf(x, y, rot, col, vein):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + pth('M-130,0 Q-60,-85 130,0 Q-60,85 -130,0Z', col, 5) + ln(-130, 0, 120, 0, vein, 4) + ''.join(ln(-60 + k * 40, 0, -30 + k * 40, -36, vein, 3) + ln(-60 + k * 40, 0, -30 + k * 40, 36, vein, 3) for k in range(4)) + ln(-130, 0, -165, 14, INK, 5) + '</g>'
b = ground(380) + leaf(250, 300, -12, '#4fa845', '#2f7a2c') + leaf(550, 300, 12, '#f2cc3c', '#b48a12') + txt(250, 450, 'green leaf', 26) + txt(550, 450, 'yellow leaf', 26)
put(U, 'spot.5', b + title('A green leaf beside a yellow leaf'))

# 14 fridge door with magnets
U = 'sci.magnets.magnets-and-materials.L3'
b = rect(200, 40, 400, 550, '#e9eef8', 5, 18) + ln(200, 190, 600, 190, INK, 4) + rect(215, 80, 14, 70, STEEL2, 3, 6) + rect(215, 215, 14, 120, STEEL2, 3, 6)
cols = ['#e8593b', '#4aa3df', '#f6c744', '#2a9d5c', '#8a4fb3', '#f28c28', '#e8798a']
shapes = [(300, 270, 'c'), (390, 240, 's'), (480, 290, 't'), (340, 350, 's'), (440, 380, 'c'), (530, 360, 's'), (310, 440, 't'), (400, 470, 'c'), (500, 460, 's'), (420, 320, 't')]
for i, (x, y, s) in enumerate(shapes):
    c = cols[i % len(cols)]
    b += circ(x, y, 24, c, 4) if s == 'c' else rect(x - 22, y - 22, 44, 44, c, 4, 6) if s == 's' else poly([(x, y - 26), (x + 26, y + 20), (x - 26, y + 20)], c, 4)
b += txt(400, 140, 'fridge door', 24) + txt(400, 570, 'magnets all over it', 22)
b = b.replace('>fridge door<', '>fridge door<')
put(U, 'spot.1', b)

# 15 egg tray
U = 'sci.making-things.paper.L4'
b = ground(0, '#e9d9bd')
b += poly([(80, 190), (720, 190), (740, 400), (60, 400)], '#a9aab2', 5)
for r in range(2):
    for k in range(6):
        x = 150 + k * 100 - r * 0; y = 250 + r * 100
        b += elp(x + (0 if r == 0 else 0), y, 40, 34, '#8f9098', 4) + elp(x, y - 4, 28, 22, '#b8b9c0', 3) + ln(x - 18, y - 8, x - 8, y - 18, W, 3)
b += pth('M80,190 L720,190', 'none', 6) + txt(400, 470, 'a grey egg tray: the paper is pressed into bumps', 22)
put(U, 'spot.2', b + title('A grey egg tray'))

# 16 kulhads with chai
U = 'sci.materials.what-is-it-made-of.L3'
b = ground(430, '#e9d9bd')
def kulhad(x, y):
    return poly([(x - 55, y - 100), (x + 55, y - 100), (x + 38, y), (x - 38, y)], '#c0584a', 5) + elp(x, y - 100, 55, 12, '#8a3a30', 4) + elp(x, y - 98, 45, 8, '#c7803a', 2) + ln(x - 46, y - 80, x - 32, y - 20, '#d97a6c', 3) + elp(x, y, 38, 6, '#a04030', 3)
for x in (170, 330, 490, 650): b += kulhad(x, 430) + steam(x, 310, 2, 90)
b += txt(400, 500, 'red clay kulhads of hot chai', 24) + txt(400, 540, 'made of clay, baked hard', 20)
put(U, 'spot.5', b + title('Kulhads of steaming chai'))

# 18 steel pot on a stove (mountain kitchen)
U = 'sci.sky.other-worlds.L5'
b = ground(420, '#8a8fa6') + rect(0, 420, 800, 20, '#6a6f8a', 4) + rect(230, 400, 340, 22, '#3a3a4a', 4, 6)
b += ''.join(poly([(x, 400), (x + 14, 360), (x + 28, 400)], '#4aa3df', 3) + poly([(x + 6, 400), (x + 14, 378), (x + 22, 400)], '#9ad7ff', 0) for x in (330, 372, 414, 456)) if False else ''
b += ''.join(circ(x, 382, 12, '#4aa3df', 3) for x in (340, 400, 460))
b += pth('M250,360 L550,360 L540,200 L260,200Z', STEEL, 5) + rect(240, 190, 320, 20, STEEL2, 5, 6) + ln(280, 220, 288, 340, W, 5) + pth('M240,230 L190,230', 'none', 12) + pth('M560,230 L610,230', 'none', 12)
b += steam(400, 170, 3, 100) + txt(400, 480, 'a steel pot on the stove', 24) + txt(400, 520, 'the kitchen is high in the mountains', 21)
put(U, 'spot.3', b)

# 20 washing-up liquid bottle
U = 'sci.the-very-small.molecules.L4'
b = ground(470, '#e9d9bd')
b += rect(335, 60, 130, 50, '#e8793b', 5, 8) + rect(375, 30, 50, 34, '#e8793b', 5, 6) + rect(300, 110, 200, 360, '#7fd0b4', 5, 40) + rect(320, 250, 160, 150, W, 4, 10)
b += ''.join(circ(x, y, r, '#bfe3f5', 3) for x, y, r in ((370, 350, 14), (410, 372, 10), (440, 345, 8)))
b += plain(400, 285, 'washing-up', 22, w=800) + plain(400, 312, 'liquid', 22, w=800)
b += txt(400, 530, 'a bottle of washing-up liquid', 24) + ln(480, 380, 560, 380, INK, 3) + txt(560, 372, 'label', 22, a='start')
put(U, 'spot.4', b)

# 21 magazine page cut into thin triangles
U = 'sci.waste.reduce-reuse-recycle.L4'
b = ground(0, '#e9d9bd')
b += ''.join(rect(142, 90 + k * 40, 156, 8, c, 0) for k, c in zip(range(6), ('#e8593b', '#4aa3df', '#f6c744', '#2a9d5c', '#e8593b', '#8a4fb3'))) if False else ''
cols = ['#e8593b', '#4aa3df', '#f6c744', '#2a9d5c', '#8a4fb3', '#f28c28']
b += rect(60, 80, 300, 440, '#fffdf5', 4) + rect(76, 100, 268, 150, '#f6c744', 3) + circ(160, 175, 40, '#e8593b', 3) + rect(76, 270, 268, 14, '#c9d8ee', 0) + rect(76, 300, 200, 14, '#c9d8ee', 0) + rect(76, 330, 240, 14, '#c9d8ee', 0) + rect(76, 380, 268, 120, '#4aa3df', 3)
b += arrowl([(380, 300), (440, 300)], INK, 5)
for k in range(5):
    x = 470 + k * 56; b += poly([(x, 130), (x + 26, 130), (x + 13, 470)] if k % 2 == 0 else [(x, 470), (x + 26, 470), (x + 13, 130)], cols[k], 4)
b += txt(210, 560, 'magazine page', 22) + txt(600, 515, 'long thin triangles', 22)
put(U, 'setup.a3.0', b + title('Cut the page into long triangles'))

# 22 water meter
U = 'sci.water.saving-water.L5'
b = ground(520, '#e9d9bd')
b += rect(330, 480, 140, 40, '#b9824f', 4, 6) + circ(400, 280, 190, '#c9a24a', 6) + circ(400, 280, 160, W, 5)
b += rect(300, 200, 200, 70, '#2b2f45', 4, 6)
for k, d in enumerate('0462 8'.replace(' ', '')): b += rect(310 + k * 36, 208, 32, 54, '#f2f2f2', 2, 3) + plain(326 + k * 36, 251, d, 40, '#1f2440', w=800)
b += rect(476, 208, 0, 0, 'none', 0)
for k, a in enumerate((0, 60, 120, 180, 240)): pass
b += ''.join(circ(x, 340, 36, W, 3) + ''.join(ln(x + math.sin(j * math.pi / 5) * 30, 340 - math.cos(j * math.pi / 5) * 30, x + math.sin(j * math.pi / 5) * 36, 340 - math.cos(j * math.pi / 5) * 36, INK, 2) for j in range(10)) + ln(x, 340, x + 18, 340 - 18, RED, 4) + circ(x, 340, 4, INK, 0) for x in (300, 400, 500))
b = b.replace('<rect x="310" y="208" width="32"', '<rect x="310" y="208" width="32"') + txt(400, 100, 'dial', 22) if False else b + txt(400, 570, 'water meter: the number counts the water used', 22)
b += ln(560, 235, 600, 200, INK, 3) + txt(605, 195, 'number', 22, a='start') + ln(560, 345, 600, 380, INK, 3) + txt(605, 400, 'small dials', 22, a='start')
put(U, 'setup.a5.0', b)

# 23 pot of boiled beetroot
U = 'sci.what-is-life.signs-of-life.L4'
b = ground(470, '#8a8fa6')
b += pth('M200,200 L600,200 L585,430 Q580,460 550,460 L250,460 Q220,460 215,430Z', STEEL, 5) + elp(400, 205, 200, 28, '#8f1f3a', 5) + elp(400, 208, 178, 18, '#b0284a', 2)
b += ''.join(circ(x, y, 24, '#7a1f4a', 4) for x, y in ((330, 210), (420, 215), (480, 205))) if False else ''
for x, y in ((330, 206), (410, 212), (480, 204)): b += elp(x, y, 30, 12, '#7a1030', 3)
b += pth('M200,250 L130,250', 'none', 12) + pth('M600,250 L670,250', 'none', 12) + steam(400, 170, 3, 70)
b += txt(400, 530, 'boiled beetroot: the water turned deep red', 24)
put(U, 'spot.4', b)

# 28 twelve strips of paper in two rows
U = 'sci.community.festivals.L4'
b = ground(0, '#e9d9bd')
cols = ['#e8593b', '#4aa3df', '#f6c744', '#2a9d5c', '#8a4fb3', '#f28c28']
for r in range(2):
    for k in range(6): b += rect(70 + k * 118, 160 + r * 190, 96, 150, cols[k] if r == 0 else cols[k], 4, 4) if False else rect(70 + k * 118, 150 + r * 200, 90, 160, W, 4, 3) + plain(115 + k * 118, 245 + r * 200, str(k + 1 + r * 6), 36, w=800)
b += txt(400, 580, 'twelve paper strips in two rows of six', 22)
put(U, 'setup.a1.0', b + title('Lay out twelve strips'))

# 30 vadam on a cloth
U = 'sci.ecology.cycles-and-decomposers.L3'
b = rect(60, 100, 680, 440, '#f2e6c8', 5) + ''.join(ln(60 + k * 85, 100, 60 + k * 85, 540, '#e0cfa0', 2) for k in range(1, 8))
for r in range(3):
    for k in range(6): b += elp(150 + k * 100, 180 + r * 130, 34, 30, W, 4) + circ(150 + k * 100 - 8, 180 + r * 130 - 6, 3, '#d9dce6', 0)
b += txt(400, 580, 'rows of white vadam drying on a cloth', 22)
put(U, 'spot.5', b)

# 31 pressure cooker
U = 'sci.energy.heat.L5'
b = ground(520, '#8a8fa6')
b += f'<g transform="translate(0 50)">' + poly([(210, 200), (590, 200), (580, 440), (220, 440)], STEEL, 5) + rect(190, 170, 420, 50, STEEL2, 5, 14) + rect(370, 110, 60, 40, '#3a3a4a', 4, 6) + rect(385, 80, 30, 34, '#6a6f8a', 4, 4) + ln(250, 235, 258, 415, W, 5)
b += rect(610, 175, 140, 36, '#2b2f45', 4, 16) + rect(40, 175, 150, 36, '#2b2f45', 4, 16) + txt(690, 262, 'black plastic handle', 21) + steam(400, 70, 3, 60) + '</g>'
b += txt(400, 575, 'a pressure cooker', 24)
put(U, 'spot.2', b)

# 32 fridge with five star label
U = 'sci.energy.transfers.L5'
def star(x, y, r, col='#f6c744'):
    ps = [(x + math.sin(k * math.pi / 5) * (r if k % 2 == 0 else r * .45), y - math.cos(k * math.pi / 5) * (r if k % 2 == 0 else r * .45)) for k in range(10)]
    return poly(ps, col, 3)
b = rect(200, 30, 260, 500, '#e9eef8', 5, 14) + ln(200, 200, 460, 200, INK, 4) + rect(220, 80, 12, 70, STEEL2, 3, 5) + rect(220, 240, 12, 120, STEEL2, 3, 5)
b += rect(500, 190, 230, 200, W, 4, 8) + rect(500, 190, 230, 46, '#2a9d5c', 4, 8) + plain(615, 222, 'energy label', 22, W, w=800)
b += ''.join(star(535 + k * 40, 300, 17) for k in range(5)) + plain(615, 360, '5 stars', 26, w=800)
b += txt(330, 575, 'a fridge with a star label on its door', 22)
put(U, 'spot.4', b)

# 33 strip of paper labelled 100 joules in
U = 'sci.energy.transfers.L5'
b = ground(0, '#e9d9bd') + rect(60, 220, 680, 120, '#4aa3df', 5, 4) + plain(400, 295, '100 joules in', 48, W, w=800)
b += txt(400, 420, 'the whole strip is all the energy that goes in', 22) + txt(400, 150, 'one broad strip of paper', 24)
put(U, 'setup.a2.0', b + title('Cut a broad strip: 100 joules in'))

# 34 steel katori floating
U = 'sci.forces.everyday-forces.L4'
b = ground(560, '#d9b98a') + rect(120, 320, 560, 250, '#bfe3f5', 5, 10) + rect(120, 320, 560, 250, 'none', 5) + ln(120, 340, 680, 340, '#7fb7e6', 3)
b += pth('M300,300 L500,300 Q490,350 400,355 Q310,350 300,300Z', STEEL, 5) + elp(400, 300, 100, 12, '#e9eef8', 4)
b += arrowl([(580, 200), (500, 295)], INK, 4) + txt(590, 190, 'steel katori', 23, a='start') + txt(400, 400, 'water', 26) + txt(250, 250, 'open end up', 23)
put(U, 'setup.a3.1', b + title('A steel katori floats on the water'))

# 35 ruler balanced on pencil
U = 'sci.forces.everyday-forces.L4'
b = ground(430, TABLE) + elp(400, 410, 170, 22, '#d9a050', 4, 0) if False else ground(430, TABLE)
b += circ(400, 395, 35, '#f6c744', 5) + circ(400, 395, 12, '#f3d9b0', 3) + rect(80, 345, 640, 50, '#fbe08a', 5, 3) if False else ''
b += rect(380, 395, 40, 36, '#f6c744', 4, 4) if False else ''
b += circ(400, 405, 30, '#f6c744', 5) + circ(400, 405, 11, '#f3d9b0', 3)
b += rect(100, 340, 600, 34, '#e8d27a', 5, 3) + ''.join(ln(130 + k * 20, 340, 130 + k * 20, 354 if k % 5 else 362, INK, 2) for k in range(29))
b += txt(400, 500, 'a ruler balanced on a round pencil', 24) + arrowl([(400, 300), (400, 335)], INK, 4) + txt(400, 285, 'balance point', 21)
put(U, 'setup.a4.0', b + title('A ruler balanced on a pencil'))

# 36 digital shop scale with round seal
U = 'sci.forces.measuring-forces.L3'
b = ground(430, '#8a8fa6') + poly([(150, 330), (650, 330), (690, 430), (110, 430)], '#e9eef8', 5) + rect(300, 345, 200, 55, '#b8f0c8', 4, 4) + plain(400, 388, '0.250 kg', 34, '#1f3a2a', w=800)
b += rect(200, 260, 400, 22, STEEL, 5, 6) + poly([(200, 282), (600, 282), (630, 330), (170, 330)], STEEL, 5)
b += circ(560, 380, 24, '#e8593b', 4) + circ(560, 380, 15, 'none', 2) + ln(580, 340, 650, 280, INK, 3) + txt(655, 270, 'round seal', 22, a='start') + txt(400, 520, 'a digital shop scale', 24)
b = b.replace('<rect x="200" y="260"', '<rect x="200" y="260"')
put(U, 'spot.1', b)

# 37 spring balance with onions
U = 'sci.forces.stretching-springs.L3'
b = rect(0, 0, 800, 30, '#8a8fa6', 4) + circ(400, 50, 14, 'none', 5) + ln(400, 60, 400, 80, INK, 5)
b += rect(375, 80, 50, 180, '#e9eef8', 5, 8) + ''.join(ln(375, 100 + k * 18, 395, 100 + k * 18, INK, 2.5) for k in range(8)) + rect(402, 80, 8, 180, 'none', 0) + ln(395, 160, 425, 160, RED, 5) + rect(388, 160, 24, 0, 'none', 0)
b += ln(400, 260, 400, 300, INK, 5) + pth('M400,300 Q330,310 300,400 L500,400 Q470,310 400,300', 'none', 5) + pth('M330,360 Q400,430 470,360 L480,470 Q400,520 320,470Z', '#c98a5a', 4)
for x, y, rr in ((340, 440, 36), (400, 470, 38), (460, 440, 36), (400, 410, 36)): b += elp(x, y, rr, rr - 4, '#b04a6a', 4) + poly([(x - 6, y - rr + 6), (x, y - rr - 10), (x + 6, y - rr + 6)], '#b04a6a', 3)
b += txt(560, 170, 'spring balance', 24, a='start') + ln(555, 165, 435, 150, INK, 3) + txt(400, 570, 'a bag of onions on the hook', 22)
put(U, 'spot.0', b)

# 39 biscuit packet with date circled
U = 'sci.health.medicines-and-poisons.L4'
b = ground(470, '#e9d9bd') + poly([(160, 100), (640, 100), (620, 480), (180, 480)], '#e8793b', 5) + poly([(160, 100), (640, 100), (645, 140), (155, 140)], '#c2552a', 4) + ''.join(ln(155 + k * 22, 100, 155 + k * 22 + 3, 140, '#9a3f1c', 3) for k in range(0, 22))
b += elp(400, 250, 110, 70, '#f3d9b0', 5) + ''.join(circ(360 + k * 40, 240 + (k % 2) * 30, 6, '#8a5a30', 0) for k in range(3)) + plain(400, 372, 'BEST BEFORE', 20, W, w=800) + plain(400, 420, '12 / 2027', 30, W, w=800)
b += elp(400, 412, 100, 30, 'none', 5, -2).replace(f'stroke="{INK}"', 'stroke="#2b3ad8"') + txt(400, 540, 'a biscuit packet, the date circled in pen', 22)
put(U, 'spot.1', b)

# 40 measuring cup beside tumbler
U = 'sci.health.medicines-and-poisons.L4'
b = ground(450, TABLE)
b += poly([(120, 220), (330, 220), (310, 450), (140, 450)], '#e9f4fb', 5) + pth('M330,250 q50,0 50,50 q0,40 -40,40', 'none', 7) + ''.join(ln(130 + k * 0, 270 + k * 40, 180, 270 + k * 40, INK, 3) + plain(215, 275 + k * 40, str(250 - k * 50), 17, w=700) for k in range(4))
b += poly([(124, 330), (326, 330), (310, 450), (140, 450)], '#bfe3f5', 0)
b += poly([(120, 220), (330, 220), (310, 450), (140, 450)], 'none', 5) + poly([(480, 250), (680, 250), (655, 450), (505, 450)], '#e9f4fb', 5)
b += txt(225, 495, 'measuring cup (marked)', 22) + txt(580, 495, 'plain tumbler (no marks)', 22)
put(U, 'spot.3', b)

# 41 bill bottom
U = 'sci.india.government-and-rights.L3'
b = rect(160, 40, 480, 540, W, 4, 4)
for k in range(5): b += ln(190, 80 + k * 38, 610, 80 + k * 38, '#c9d8ee', 2) + rect(190, 70 + k * 38, 110 + (k * 37) % 120, 10, '#d9dce6', 0)
b += ln(190, 280, 610, 280, INK, 3, '8 8') + plain(190, 330, 'Sub total', 24, a='start') + plain(610, 330, '500.00', 24, a='end')
b += plain(190, 380, 'CGST 9%', 24, a='start', w=800) + plain(610, 380, '45.00', 24, a='end') + plain(190, 430, 'SGST 9%', 24, a='start', w=800) + plain(610, 430, '45.00', 24, a='end')
b += ln(190, 455, 610, 455, INK, 3) + plain(190, 500, 'Total', 26, a='start', w=800) + plain(610, 500, '590.00', 26, a='end', w=800) + txt(400, 560, 'the bottom of a shop bill (example numbers)', 19)
put(U, 'spot.0', b)

# 42 spoon bright spot on wall
U = 'sci.light.lasers.L5'
b = rect(0, 0, 800, 420, '#d9d2c0', 0) + rect(0, 420, 800, 180, '#b9824f', 4)
b += elp(550, 160, 55, 45, '#fff6b0', 0, 0) + elp(550, 160, 90, 75, '#fff6b0', 0, 0).replace('fill="#fff6b0"', 'fill="#fff6b0" opacity=".35"')
b += elp(180, 340, 40, 28, STEEL, 5, -25) + pth('M205,358 L300,420 L330,400 L222,325', STEEL, 5) if False else ''
b += f'<g transform="translate(180 380) rotate(-25)">' + elp(0, 0, 50, 32, STEEL, 5) + elp(-8, -4, 26, 14, '#e9eef8', 0) + pth('M45,0 L190,0', 'none', 20) + pth('M45,0 L190,0', 'none', 10, 'style="stroke:#c9ced9"') + '</g>'
b += arrowl([(250, 330), (490, 190)], '#f2a516', 5, '12 10') + txt(560, 260, 'bright spot', 24) + txt(240, 460, 'steel spoon', 24, y=0) if False else arrowl([(250, 330), (490, 190)], '#f2a516', 5, '12 10') + txt(560, 260, 'bright spot', 24) + txt(240, 500, 'steel spoon', 24)
b += txt(400, 560, 'light bounces off the spoon onto the wall', 22)
put(U, 'spot.5', b)

# 43 white sheet in dim room
U = 'sci.light.shadows.L4'
b = rect(0, 0, 800, 600, '#4a4d6a', 0) + rect(0, 480, 800, 120, '#3a3d56', 4)
b += rect(150, 60, 500, 360, W, 4) + ln(150, 60, 650, 60, INK, 8) + ''.join(circ(150 + k * 125, 62, 7, '#c9ced9', 3) for k in range(5))
b += plain(400, 525, 'a white sheet hanging on the wall', 24, '#fff6e0') + plain(400, 560, 'in a dim room', 22, '#fff6e0')
put(U, 'setup.a1.0', b)

# 44 speaker with a compass
U = 'sci.magnets.compass-and-earth.L5'
b = ground(450, TABLE)
b += rect(110, 170, 250, 280, '#2b2f45', 5, 22) + circ(235, 270, 70, '#4a4f6c', 4) + circ(235, 270, 28, '#6a6f8a', 3) + circ(235, 395, 28, '#4a4f6c', 4) + circ(235, 395, 12, '#6a6f8a', 3)
b += circ(560, 340, 85, '#c9a24a', 5) + circ(560, 340, 68, W, 4) + ''.join(plain(560 + math.sin(math.radians(a)) * 54, 340 - math.cos(math.radians(a)) * 54 + 7, l, 18, w=800) for a, l in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W')))
b += poly([(560, 290), (570, 340), (550, 340)], RED, 3) + poly([(550, 340), (570, 340), (560, 390)], W, 3) + circ(560, 340, 4, INK, 0)
b += txt(235, 500, 'small speaker', 24) + txt(560, 500, 'compass', 24)
put(U, 'spot.4', b)

# 47 dashboard dial at 40
U = 'sci.motion.speed.L2'
b = rect(0, 0, 800, 600, '#2b2f45', 0) + circ(400, 310, 220, '#1a1d30', 6) + circ(400, 310, 200, '#2d3250', 3)
def ang(v): return math.radians(-135 + v * 270 / 120)
for v in range(0, 121, 10):
    a = ang(v); x1, y1 = 400 + math.sin(a) * 178, 310 - math.cos(a) * 178
    b += ln(400 + math.sin(a) * 160, 310 - math.cos(a) * 160, x1 + 0, y1 + 0, W, 5) + plain(400 + math.sin(a) * 138, 310 - math.cos(a) * 138 + 8, str(v), 20, W, w=700)
for v in range(0, 121, 5): a = ang(v); b += ln(400 + math.sin(a) * 170, 310 - math.cos(a) * 170, 400 + math.sin(a) * 178, 310 - math.cos(a) * 178, '#9aa0b4', 2)
a = ang(40); b += ln(400, 310, 400 + math.sin(a) * 112, 310 - math.cos(a) * 112, '#ff5a3c', 8) + circ(400, 310, 16, '#6a6f8a', 3)
b += plain(400, 430, 'km/h', 22, '#d9dce6') + lt(400, 570, 'the needle on a dashboard dial points to 40')
put(U, 'spot.4', b)

# 48 hanging brass lamp swaying
U = 'sci.motion.swings-and-pendulums.L4'
b = rect(0, 0, 800, 30, '#8a8fa6', 4) + ''.join(ln(400, 30, 400 + s * 0, 30, INK, 0) for s in (0,))
for ang_, op in ((0, 1), (-18, .35), (18, .35)):
    b += f'<g transform="rotate({ang_} 400 30)" opacity="{op}">' + ln(400, 30, 400, 250, INK, 4) + circ(400, 255, 10, '#c9a24a', 4) + poly([(370, 265), (430, 265), (445, 350), (355, 350)], '#d9aa3a', 5) + elp(400, 265, 30, 8, '#f2cc5a', 4) + elp(400, 350, 45, 10, '#b88a22', 4) + circ(400, 325, 14, '#fff2a0', 3) + '</g>'
b += arrowl([(250, 330), (200, 360)], INK, 4) + arrowl([(550, 330), (600, 360)], INK, 4) + txt(400, 520, 'a brass lamp hanging on a chain, swaying', 24) + txt(400, 560, 'the faint ones show where it swings', 20)
put(U, 'spot.3', b)

# 49 five boxes for five days
U = 'sci.order-chaos.cause-and-effect.L4'
b = notebook(40, 130, 720, 330)
for k in range(5): b += rect(70 + k * 134, 190, 120, 200, W, 4, 6) + plain(130 + k * 134, 222, f'Day {k+1}', 24, w=800)
b += txt(400, 520, 'five boxes in a row: one for each day', 22)
put(U, 'setup.p1.0', b + title('Rule five boxes across the page'))

# 54 wall clock with 60 marks
U = 'sci.sky.history-of-astronomy.L3'
b = rect(0, 0, 800, 600, '#e9d9bd', 0) + circ(400, 300, 240, '#c9a24a', 6) + circ(400, 300, 215, W, 5)
for k in range(60):
    a = math.radians(k * 6); r2 = 207; r1 = r2 - (24 if k % 5 == 0 else 12)
    b += ln(400 + math.sin(a) * r1, 300 - math.cos(a) * r1, 400 + math.sin(a) * r2, 300 - math.cos(a) * r2, INK, 4 if k % 5 == 0 else 2)
for k in range(1, 13): a = math.radians(k * 30); b += plain(400 + math.sin(a) * 160, 300 - math.cos(a) * 160 + 10, str(k), 30, w=800)
b += ln(400, 300, 400 + math.sin(math.radians(300)) * 100, 300 - math.cos(math.radians(300)) * 100, INK, 10) + ln(400, 300, 400 + math.sin(math.radians(60)) * 140, 300 - math.cos(math.radians(60)) * 140, INK, 6) + circ(400, 300, 10, RED, 3)
b += txt(400, 585, 'a round wall clock: 60 small minute marks', 22)
put(U, 'spot.2', b)

# 56 fireworks over rooftops
U = 'sci.the-very-small.atoms.L3'
b = rect(0, 0, 800, 600, '#1f2a5c', 0)
def burst(x, y, col, r=90):
    s = ''
    for k in range(16): a = k * math.pi / 8; s += ln(x + math.cos(a) * r * .3, y + math.sin(a) * r * .3, x + math.cos(a) * r, y + math.sin(a) * r, col, 5) + circ(x + math.cos(a) * r * 1.1, y + math.sin(a) * r * 1.1, 4, col, 0)
    return s
b += burst(200, 190, '#e8593b') + burst(430, 140, '#4fd07a', 80) + burst(630, 230, '#f6c744', 95)
b += poly([(0, 600), (0, 470), (90, 470), (90, 440), (200, 440), (200, 490), (300, 490), (300, 450), (400, 410), (500, 450), (500, 480), (620, 480), (620, 440), (720, 440), (720, 470), (800, 470), (800, 600)], '#14183a', 4)
b += ''.join(rect(x, y, 14, 18, '#f6c744', 0) for x, y in ((130, 480), (240, 530), (330, 480), (430, 470), (550, 510), (660, 480), (30, 520)))
b += lt(400, 585, 'red, green and yellow fireworks over rooftops')
put(U, 'spot.6', b)

# 58 dim photo zoomed to grains
U = 'sci.the-very-small.waves-of-matter.L5'
b = rect(120, 70, 560, 440, '#1a1d30', 5)
rnd = random.Random(5)
for _ in range(900):
    x, y = rnd.uniform(130, 670), rnd.uniform(80, 500)
    d = ((x - 400) / 230) ** 2 + ((y - 290) / 180) ** 2
    if rnd.random() < (.55 if d < 1 else .12): b += circ(round(x), round(y), rnd.choice((2.5, 3)), '#e9eef8', 0)
b += txt(400, 550, 'a dim photo zoomed in: it is made of separate grains', 22)
put(U, 'spot.5', b)

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

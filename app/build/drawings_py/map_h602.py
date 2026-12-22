"""Code-drawn spot-it and set-up pictures (batch h602): single objects, simple tools, tables and plans, flat style.
python3 app/build/drawings_py/map_h602.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
STEEL, STEEL2, WOOD, CREAM, SAND, W = '#c9d0d8', '#aab3bd', '#b98253', '#fff6e0', '#ece3c8', '#ffffff'
WATER, SOIL, COPPER = '#bfe3f5', '#8a6244', '#d9803b'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'
def C(x, y, r, f, extra=''): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'
def E(x, y, rx, ry, f, extra=''): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {extra}/>'
def P(ps, f, extra=''): return f'<polygon class="o" points="{pts(ps)}" fill="{f}" {extra}/>'
def D(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def L(ps, w=4, col=INK, dash=None, arrow=False):
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + (' marker-end="url(#a)"' if arrow else '') + '/>')
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def cap(s): return T(400, 580, s, 's')

# ============ heat L4 spot.3: pressure cooker and open pot ============
def steam(x, y, n=3, h=70, col=W):
    s = ''
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * 24
        s += D(f'M{xx},{y} C{xx - 16},{y - h * .3} {xx + 16},{y - h * .6} {xx},{y - h}', 'none', f'stroke="{INK}" stroke-width="4" style="stroke:{INK}"')
    return s
b = R(80, 360, 260, 150, STEEL, 12) + R(70, 340, 280, 30, STEEL2, 10) + R(350, 380, 56, 16, '#3a4864', 6) + R(14, 380, 56, 16, '#3a4864', 6)
b += P([(95, 340), (95, 310), (325, 310), (325, 340)], STEEL2) + R(190, 270, 40, 40, STEEL2, 6) + R(196, 245, 28, 26, '#3a4864', 5)
b += steam(210, 240, 3, 120) + T(210, 100, 'steam from the vent', 's')
b += R(470, 400, 270, 110, '#c58a5a', 14) + R(460, 390, 290, 22, '#a8703f', 8) + R(740, 410, 40, 14, '#3a4864', 6)
b += E(605, 392, 135, 12, WATER) + steam(560, 380, 2, 90) + steam(660, 380, 2, 110)
for cx_, cy_ in [(540, 392), (600, 388), (650, 394), (700, 390)]: b += C(cx_, cy_, 6, W)
b += T(215, 548, 'pressure cooker, lid on', 's') + T(605, 548, 'open pot, boiling', 's')
put('sci.energy.heat.L4', 'spot.3', b + title('Steam from a cooker and a pot'))

# ============ heat L4 spot.0: tawa on stove, flame off ============
b = R(120, 400, 560, 120, '#8a93a0', 14) + R(120, 400, 560, 26, '#6f7885', 10)
b += R(190, 440, 34, 34, '#2f3646', 17) + R(576, 440, 34, 34, '#2f3646', 17)
b += E(400, 380, 120, 20, '#3a4150') + L([(300, 380), (300, 395)], 0) + R(330, 384, 140, 14, '#2f3646', 6) + L([(350, 392), (450, 392)], 0)
b += D('M180,330 C180,375 620,375 620,330Z', '#3a4150') + E(400, 330, 220, 30, '#4a5262') + R(620, 318, 120, 22, '#2f3646', 8)
b += E(400, 330, 200, 22, '#5a6374', 'stroke="none"')
for i, x in enumerate((250, 330, 410, 490, 560)):
    b += D(f'M{x},290 C{x - 22},255 {x + 22},235 {x},195 C{x - 22},165 {x + 22},145 {x},105', 'none', f'stroke="{ORG}" stroke-width="5" style="stroke:{ORG}"')
b += T(180, 250, 'heat haze', 's', 'end') + T(400, 470, 'gas off, no flame', 's') + T(680, 300, 'tawa', 's', 'start')
put('sci.energy.heat.L4', 'spot.0', b + title('A cast iron tawa after cooking') + cap('Still hot, long after the flame is out'))

# ============ food-safety L4 spot.1: packet with green veg mark ============
b = D('M150,130 L650,130 L670,170 L670,470 L650,510 L150,510 L130,470 L130,170Z', '#f6c744')
for x in range(150, 650, 22): b += L([(x, 130), (x, 150)], 3)
for x in range(150, 650, 22): b += L([(x, 490), (x, 510)], 3)
b += R(190, 180, 420, 100, W, 14) + T(400, 245, 'Product name', 't')
b += R(520, 300, 70, 70, W, 6, f'style="stroke:{GREEN};stroke-width:6"') + C(555, 335, 20, GREEN, f'style="stroke:{GREEN}"')
b += L([(520, 335), (440, 335)], 4, INK, arrow=False) + T(430, 330, 'green dot in a square', 's', 'end') + T(430, 360, 'next to the name', 's', 'end')
b += R(190, 400, 250, 60, W, 8, 'fill-opacity=".7"') + T(315, 440, 'ingredients, weight', 's')
put('sci.food.food-safety.L4', 'spot.1', b + title('A food packet and its green dot') + cap('A green dot in a square marks food that is vegetarian'))

# ============ populations L4 ch1.1: tray with squares, chana ============
rn = random.Random(4)
b = R(80, 100, 640, 420, '#c9ced6', 22) + R(110, 130, 580, 360, '#e8ecf0', 12)
shaded = {(1, 0), (4, 1), (2, 2), (5, 2), (0, 3)}
cw, ch = 580 / 6, 360 / 4
for i in range(6):
    for j in range(4):
        x, y = 110 + i * cw, 130 + j * ch
        b += f'<rect x="{x:.0f}" y="{y:.0f}" width="{cw:.0f}" height="{ch:.0f}" fill="{"#f6c744" if (i, j) in shaded else "none"}" fill-opacity=".45" stroke="{INK}" stroke-width="3"/>'
for _ in range(120):
    x, y = rn.uniform(122, 678), rn.uniform(142, 478)
    b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="7" ry="6" fill="#c9954f" stroke="{INK}" stroke-width="1.8" transform="rotate({rn.randint(0, 90)} {x:.0f} {y:.0f})"/>'
b += T(400, 560, 'Count the chana in the shaded squares only', 's')
put('sci.ecology.populations.L4', 'setup.ch1.1', b + title('Chana spread over a tray of squares'))

# ============ vehicles L2 spot.3: petrol pump display ============
b = R(250, 110, 300, 400, '#e8593b', 22) + R(250, 110, 300, 60, '#b83a22', 18)
b += R(290, 200, 220, 70, '#1d2a22', 8) + R(290, 290, 220, 70, '#1d2a22', 8)
b += T(500, 252, '5.00', 't', 'end').replace('class="t"', 'class="t" style="fill:#7dff9a;stroke:none"')
b += T(500, 342, '520.00', 't', 'end').replace('class="t"', 'class="t" style="fill:#7dff9a;stroke:none"')
b += T(305, 232, 'LITRES', 's', 'start').replace('class="s"', 'class="s" style="fill:#c9ffd6;stroke:none;font-size:16px"')
b += T(305, 322, 'RUPEES', 's', 'start').replace('class="s"', 'class="s" style="fill:#c9ffd6;stroke:none;font-size:16px"')
b += R(300, 390, 90, 100, '#3a4864', 8) + D('M550,400 C620,400 620,300 640,300', 'none', 'stroke-width="12" style="stroke:#3a4864"') + R(630, 290, 40, 22, '#3a4864', 6)
b += L([(240, 190), (200, 190)], 3) + T(190, 215, 'litres', 's', 'end') + L([(240, 320), (200, 320)], 3) + T(190, 345, 'rupees', 's', 'end')
b += cap('Two numbers on a petrol pump (example numbers)')
put('sci.energy.vehicles-and-fuels.L2', 'spot.3', b + title('A petrol pump display'))

# ============ caring L3 spot.6: three bins in front of flats ============
b = R(60, 80, 680, 360, '#e3b99a', 6)
for r in range(4):
    for c in range(8): b += R(90 + c * 80, 105 + r * 82, 46, 52, '#9ec9e2', 3)
b += R(0, 440, 800, 160, '#d8d2c0', 0, 'stroke="none"') + L([(0, 440), (800, 440)], 4)
for x, col, nm in ((200, GREEN, 'green'), (400, '#3f7fcf', 'blue'), (600, RED, 'red')):
    b += P([(x - 60, 400), (x + 60, 400), (x + 50, 530), (x - 50, 530)], col) + R(x - 68, 380, 136, 28, col, 8) + T(x, 575, nm + ' bin', 's')
put('sci.environment.caring.L3', 'spot.6', b + title('Three bins below a block of flats'))

# ============ mutations L5 a2.2: 10x10 grid with 40 dots ============
rn = random.Random(9)
b = ''
g0, cs = 190, 38
red = {(2, 3), (3, 3), (7, 6)}
for i in range(10):
    for j in range(10):
        b += f'<rect x="{g0 + i * cs}" y="{90 + j * cs}" width="{cs}" height="{cs}" fill="{"#e8593b" if (i, j) in red else "#fff"}" stroke="{INK}" stroke-width="2"/>'
    b += T(g0 + i * cs + cs / 2, 82, str(i), 's').replace('class="s"', 'class="s" style="font-size:16px"') + T(g0 - 18, 90 + i * cs + cs / 2 + 6, str(i), 's').replace('class="s"', 'class="s" style="font-size:16px"')
cells = [(i, j) for i in range(10) for j in range(10)]
dots = [(7, 6)] + rn.sample([c for c in cells if c not in red], 39)
for i, j in dots: b += C(g0 + i * cs + cs / 2 + rn.randint(-6, 6), 90 + j * cs + cs / 2 + rn.randint(-6, 6), 6, INK, 'style="stroke:#fff;stroke-width:1.5"')
b += R(40, 150, 24, 24, '#e8593b', 3) + T(76, 172, 'gene', 's', 'start') + C(52, 230, 6, INK) + T(76, 238, 'dot', 's', 'start')
b += T(400, 575, '40 dots: only a few landed on the red squares', 's')
put('sci.genetics.mutations.L5', 'setup.a2.2', b + title('Where the 40 dots landed'))

# ============ dna a4.0: torch, coil, zigzag shadow ============
b = R(560, 80, 200, 420, '#efe7d2', 4) + T(660, 120, 'wall', 's')
b += R(60, 280, 150, 44, '#3f6fb0', 8) + P([(210, 270), (260, 250), (260, 354), (210, 334)], STEEL) + R(100, 270, 30, 14, '#2f4f80', 3)
b += P([(260, 252), (560, 140), (560, 440), (260, 352)], '#fff3b0', 'style="stroke:none" fill-opacity=".5"')
cx0 = 390
b += L([(cx0 - 20, 300), (cx0 + 20, 300)], 0)
for i in range(6):
    x = cx0 - 50 + i * 20
    b += D(f'M{x},262 C{x + 16},262 {x + 20},340 {x + 4},340 C{x - 12},340 {x - 8},262 {x},262', 'none', f'stroke-width="5" style="stroke:{COPPER}"')
b += L([(cx0 - 60, 300), (cx0 - 50, 300)], 5, COPPER) + L([(cx0 + 56, 300), (cx0 + 64, 300)], 5, COPPER)
zz = [(580, 300)]
for i in range(8): zz.append((600 + i * 20, 300 + (22 if i % 2 == 0 else -22)))
b += L(zz, 9, '#6b6b7a')
b += T(390, 400, 'coil', 's') + T(150, 360, 'torch', 's') + T(660, 360, 'shadow', 's')
put('sci.genetics.dna-and-rna.L4', 'setup.a4.0', b + title('A coil casts a zigzag shadow') + cap('Look at the shadow, not at the coil'))

# ============ habitats p1.0: two plates of soil and a cup ============
b = R(0, 440, 800, 160, '#e9dcc0', 0, 'stroke="none"') + L([(0, 440), (800, 440)], 4)
for x in (190, 450):
    b += E(x, 440, 120, 30, STEEL2) + D(f'M{x - 108},430 C{x - 80},470 {x + 80},470 {x + 108},430Z', STEEL, 'stroke="none"') + E(x, 424, 108, 22, SOIL)
    for i in range(14): b += C(x - 85 + (i * 37) % 170, 418 + (i * 13) % 14, 3, '#6a4a30', 'style="stroke-width:1.5"')
b += R(630, 360, 90, 110, '#d7eef8', 12) + R(634, 395, 82, 72, WATER, 10, 'stroke="none"') + T(675, 500, 'cup of water', 's')
b += T(190, 520, 'plate 1', 's') + T(450, 520, 'plate 2', 's') + T(320, 330, 'same amount of soil on each plate', 's')
put('sci.habitats.habitats.L4', 'setup.p1.0', b + title('Two plates, equal soil') + cap('Pour the same water on each plate'))

# ============ gene-editing g1.0: strip of letters ============
rn = random.Random(11)
b = ''
for j in range(3):
    for i in range(10):
        b += R(80 + i * 64, 150 + j * 80, 64, 80, W, 0, 'style="stroke-width:3"') + T(112 + i * 64, 202 + j * 80, rn.choice('ATGC'), 't')
b += T(400, 470, '3 rows of 10 squares: 30 letters from the die', 's') + T(400, 510, 'die key: 1 = A, 2 = T, 3 = G, 4 = C', 's')
put('sci.frontiers.gene-editing.L4', 'setup.g1.0', b + title('The strip of letters'))

# ============ twenty cards piles (direction and size, flight) ============
rn = random.Random(5)
b = ''
for i in range(20):
    x, y, a = 400 + rn.uniform(-120, 120), 310 + rn.uniform(-100, 100), rn.uniform(-35, 35)
    b += f'<g transform="rotate({a:.0f} {x:.0f} {y:.0f})">' + R(round(x - 70), round(y - 45), 140, 90, '#fff', 8, 'style="stroke-width:3"') + L([(x - 40, y - 15), (x + 40, y - 15)], 4, '#c9c2b0') + L([(x - 40, y + 5), (x + 20, y + 5)], 4, '#c9c2b0') + '</g>'
b += R(330, 280, 140, 90, '#fff', 8, 'transform="rotate(-6 400 325)"') + T(400, 330, '?', 't', 'middle').replace('class="t"', 'class="t" transform="rotate(-6 400 325)"')
b += T(400, 540, '20 cards, shuffled, questions facing up', 's')
put('sci.forces.direction-and-size.L5', 'setup.g1.0', b + title('The pile of cards'))
put('sci.forces.flight.L5', 'setup.g1.0', b + title('The pile of cards'))

# ============ static-and-charge L4 spot.2: three-pin plug ============
b = R(70, 250, 170, 150, '#4a5a78', 26) + R(240, 290, 22, 70, '#3a4864', 6) + R(120, 285, 70, 80, '#5d6f93', 14)
b += L([(70, 325), (20, 325)], 14, '#2f6fb0')
b += R(262, 262, 270, 24, STEEL, 8) + R(262, 332, 190, 24, STEEL, 8) + R(262, 372, 190, 24, STEEL, 8)
b += T(550, 280, 'longest pin: earth', 's', 'start') + T(470, 366, 'two shorter pins,', 's', 'start') + T(470, 396, 'both the same length', 's', 'start')
b += T(150, 440, 'plug body', 's') + T(38, 300, 'cable', 's')
b += R(580, 90, 150, 110, '#4a5a78', 22) + C(655, 122, 10, STEEL) + C(625, 170, 8, STEEL) + C(685, 170, 8, STEEL)
b += T(655, 228, 'seen from the front', 's')
put('sci.electricity.static-and-charge.L4', 'spot.2', b + title('A three-pin plug, from the side') + cap('The top pin is longer than the two lower pins'))

# ============ switches L3 spot.2: staircase switches ============
b = R(40, 80, 60, 470, '#e9dcc0') + R(600, 80, 60, 470, '#e9dcc0')
b += D('M100,520 L100,465 L200,465 L200,410 L300,410 L300,355 L400,355 L400,300 L500,300 L500,245 L600,245 L600,520Z', '#d6c2a0')
b += R(40, 520, 620, 26, '#b49a74')
def switch(x, y, on):
    return R(x, y, 40, 66, W, 8) + R(x + 9, y + (10 if on else 32), 22, 24, '#e6e0cf', 4)
b += switch(50, 380, True) + switch(610, 150, False)
b += L([(350, 80), (350, 150)], 4) + R(338, 140, 24, 14, STEEL2, 3) + C(350, 172, 26, YEL)
for a in range(-50, 51, 25): b += L([(350 + 40 * math.sin(math.radians(a)), 172 + 40 * math.cos(math.radians(a))), (350 + 56 * math.sin(math.radians(a)), 172 + 56 * math.cos(math.radians(a)))], 3, ORG)
b += T(110, 400, 'bottom switch', 's', 'start') + T(596, 190, 'top switch', 's', 'end') + T(300, 110, 'one light,', 's', 'end') + T(300, 140, 'two switches', 's', 'end')
put('sci.electricity.switches.L3', 'spot.2', b + title('Switches at both ends of a staircase') + cap('Either switch can turn the same light on or off'))

# ============ current-and-resistance L5 spot.3: two cables ============
b = ''
for y, r, cr, nm, sub in ((170, 24, 10, 'lamp cable', 'thin copper inside'), (370, 52, 30, 'appliance cable', 'thick copper inside')):
    b += R(60, y - r, 290, 2 * r, '#3a4864', r * .4) + C(350, y, r, '#3a4864') + C(350, y, cr + 5, '#f1e6c8') + C(350, y, cr, COPPER)
    if cr > 20:
        for a in range(0, 360, 60): b += C(350 + cr * .55 * math.cos(math.radians(a)), y + cr * .55 * math.sin(math.radians(a)), 8, '#f0a060', 'style="stroke-width:2"')
    b += T(430, y - 6, nm, 's', 'start') + T(430, y + 24, sub, 's', 'start')
b += T(400, 500, 'Thick copper has less resistance, so it can carry more current', 's') + T(200, 110, 'the cut end shows the copper', 's')
put('sci.electricity.current-and-resistance.L5', 'spot.3', b + title('Two cables, cut open'))

# ============ flight L5 a2.0: two card wings ============
b = R(180, 90, 440, 88, '#e9d4a8', 4) + T(400, 142, 'long and thin: 20 by 4 cm', 's')
b += R(290, 230, 220, 176, '#e9d4a8', 4) + T(400, 316, 'short and wide', 's') + T(400, 346, '10 by 8 cm', 's')
b += T(400, 470, 'Both wings have the same area:', 's') + T(400, 502, '80 square centimetres', 's') + T(400, 550, 'drawn to the same scale', 's')
put('sci.forces.flight.L5', 'setup.a2.0', b + title('Two card wings'))

# ============ air-water-resistance L4 p1.1: spoon, katori, bucket ============
b = R(0, 480, 800, 120, '#e9dcc0', 0, 'stroke="none"') + L([(0, 480), (800, 480)], 4)
b += P([(400, 200), (700, 200), (670, 480), (430, 480)], '#e8f4fa', 'fill-opacity=".85"') + P([(410, 290), (690, 290), (670, 480), (430, 480)], WATER, 'stroke="none"')
b += L([(410, 290), (690, 290)], 3, BLUE) + L([(400, 200), (430, 480)], 0) + D('M400,200 C450,100 650,100 700,200', 'none')
b += D('M480,262 C480,318 620,318 620,262Z', STEEL) + E(550, 262, 70, 9, STEEL2) + T(550, 380, 'katori floats', 's') + T(550, 70, 'bucket of water', 's').replace('y="70"', 'y="95"')
b += E(130, 450, 40, 20, STEEL, 'transform="rotate(-12 130 450)"') + L([(168, 458), (270, 470)], 14, STEEL2) + T(200, 520, 'steel spoon', 's')
b += T(400, 560, '', 's')
put('sci.forces.air-water-resistance.L4', 'setup.p1.1', b + title('Same steel: spoon and katori') + cap('Test the spoon, then the katori, in the bucket'))

# ============ stretching-springs L5 spot.5: shelf dips under a book ============
b = R(40, 80, 40, 450, '#e9dcc0') + R(720, 80, 40, 450, '#e9dcc0')
b += P([(80, 240), (130, 240), (80, 300)], STEEL2) + P([(720, 240), (670, 240), (720, 300)], STEEL2)
b += D('M80,226 C250,226 300,240 400,240 C500,240 550,226 720,226 L720,246 C550,246 500,260 400,260 C300,260 250,246 80,246Z', WOOD)
b += R(310, 160, 180, 80, '#3f6fb0', 4) + R(322, 168, 156, 64, '#e8593b', 2) + T(400, 210, 'heavy book', 's')
b += L([(80, 226), (720, 226)], 3, '#777', '10 8')
b += R(130, 320, 540, 230, W, 16, 'fill-opacity=".7"')
b += D('M170,400 C300,400 330,470 400,470 C470,470 500,400 630,400', 'none', f'stroke-width="12" style="stroke:{WOOD}"')
b += L([(170, 400), (630, 400)], 3, '#777', '10 8') + L([(400, 404), (400, 462)], 4, RED, arrow=True)
b += T(400, 520, 'the dip, drawn much bigger than it is', 's') + T(400, 365, 'straight line before the book', 's')
put('sci.forces.stretching-springs.L5', 'spot.5', b + title('A shelf bends under a heavy book'))

# ============ dna p1.1: two jars ============
def jar(x, y):
    s = R(x - 60, y, 120, 170, '#d7eef8', 14, 'fill-opacity=".85"') + R(x - 56, y + 40, 112, 126, WATER, 12, 'stroke="none"')
    s += L([(x, y - 40), (x, y + 120)], 6, '#3f9a3a') + E(x - 24, y - 24, 22, 9, GREEN, f'transform="rotate(-25 {x - 24} {y - 24})"') + E(x + 24, y - 6, 22, 9, GREEN, f'transform="rotate(25 {x + 24} {y - 6})"')
    return s
b = R(400, 0, 400, 600, '#c9c2b0', 0, 'stroke="none"') + L([(400, 0), (400, 600)], 4)
b += R(110, 110, 180, 190, '#bfe3f5', 4) + L([(200, 110), (200, 300)], 4) + L([(110, 205), (290, 205)], 4) + R(80, 322, 240, 22, WOOD, 4)
b += C(350, 135, 28, YEL, '') + ''.join(L([(350 + 38 * math.cos(a), 135 + 38 * math.sin(a)), (350 + 52 * math.cos(a), 135 + 52 * math.sin(a))], 4, ORG) for a in [i * math.pi / 4 for i in range(8)])
b += T(200, 380, 'bright window sill', 's') + T(600, 560, 'dim corner', 's') + L([(400, 520), (800, 520)], 4)
b += jar(600, 350)
b += jar(200, 152)
put('sci.genetics.dna-and-rna.L4', 'setup.p1.1', b + title('Two jars, two places'))

# ============ energy heat-moves L4 spot.5: rooftop panel and tank ============
b = R(40, 430, 720, 110, '#bdb6a6', 0) + R(40, 380, 720, 50, '#d6c9b0', 0)
b += R(130, 440, 14, 0, STEEL2)
b += P([(120, 420), (330, 340), (370, 380), (160, 462)], '#2a3556') + L([(190, 395), (230, 437)], 3, '#6f7da8') + L([(260, 368), (300, 410)], 3, '#6f7da8') + L([(145, 441), (345, 360)], 3, '#6f7da8')
b += R(485, 300, 150, 100, W, 42) + R(535, 276, 50, 26, '#e6e0cf', 6) + R(500, 400, 12, 30, STEEL2) + R(608, 400, 12, 30, STEEL2)
b += T(240, 320, 'black solar panel', 's') + T(560, 250, 'white water tank', 's') + T(400, 575, 'The roof, seen from the side', 's')
put('sci.energy.heat-moves.L4', 'spot.5', b + title('A rooftop with a panel and a tank'))

# ============ pollution L3 spot.1: exhaust pipe seen end-on ============
b = C(400, 300, 170, '#8a93a0') + C(400, 300, 135, '#6f7885') + C(400, 300, 118, '#2f3138', 'style="stroke-width:3"') + C(400, 300, 70, '#15171e', 'style="stroke-width:3"')
b += T(400, 520, 'black soot rings the inside of the pipe', 's') + L([(640, 130), (480, 250)], 4, INK, arrow=True) + T(650, 110, 'soot', 's')
put('sci.environment.pollution.L3', 'spot.1', b + title('Soot in an exhaust pipe') + cap('The end of a scooter exhaust pipe, seen from behind'))

# ============ mutations L5 p1.0: bowl of moong, from above ============
rn = random.Random(2)
b = C(400, 310, 200, STEEL) + C(400, 310, 178, STEEL2) + C(400, 310, 160, WATER)
for _ in range(40):
    a, r = rn.random() * 6.28, rn.random() ** .5 * 148
    x, y = 400 + r * math.cos(a), 310 + r * math.sin(a)
    b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="12" ry="8" fill="#7aa84a" stroke="{INK}" stroke-width="2.5" transform="rotate({rn.randint(0, 150)} {x:.0f} {y:.0f})"/>'
b += T(400, 560, 'steel bowl, from above: 40 moong seeds covered in water', 's')
put('sci.genetics.mutations.L5', 'setup.p1.0', b + title('Moong seeds, soaking'))

# ============ safe-practical ch2.2: bottle into measuring cup ============
b = R(0, 500, 800, 100, '#e9dcc0', 0, 'stroke="none"') + L([(0, 500), (800, 500)], 4)
b += P([(480, 230), (680, 230), (660, 500), (500, 500)], '#e8f4fa', 'fill-opacity=".85"') + P([(494, 390), (668, 390), (660, 500), (500, 500)], WATER, 'stroke="none"')
b += D('M680,260 C730,260 730,350 674,350', 'none', 'stroke-width="9"')
for i, y in enumerate(range(260, 500, 50)): b += L([(500 + (y - 230) * .08, y), (530 + (y - 230) * .08, y)], 4) + T(575, y + 6, str(500 - i * 100) if 500 - i * 100 > 0 else '0', 's').replace('class="s"', 'class="s" style="font-size:14px"')
b += '<g transform="rotate(125 280 200)">' + R(235, 100, 90, 190, '#e8f4fa', 22, 'fill-opacity=".9"') + R(261, 70, 38, 34, '#e8f4fa', 6) + R(239, 180, 82, 106, WATER, 18, 'stroke="none"') + '</g>'
b += D('M345,262 C380,300 395,330 400,390', 'none', f'stroke-width="7" style="stroke:{BLUE}"')
b += T(580, 548, 'measuring cup', 's') + T(150, 360, 'bottle to check', 's')
put('sci.how-we-know.safe-practical-work.L4', 'setup.ch2.2', b + title('Check a mark with a measuring cup') + cap('Pour slowly, then read the level at eye height').replace('y="580"', 'y="585"'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

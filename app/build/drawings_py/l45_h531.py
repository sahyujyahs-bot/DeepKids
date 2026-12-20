"""Code-drawn diagrams for Science L4 units: weather, cells divide, cells, inside a cell, signs of life, consciousness, other minds.
python3 app/build/drawings_py/l45_h531.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js, then add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, curve, leaf, INK
def arrow(x1, y1, x2, y2, w=2.5): return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke-width:{w}" marker-end="url(#a)"/>'
import l45_h4 as H
from l45_h4 import CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title, ground, sc, pol, arc, sine, wl, tube, sun, drop, brain, bacterium

out = {}
ticks = ''.join(thin(430, 470 - v * 3.6, 452, 470 - v * 3.6, INK, 4) for v in (0, 37, 100))
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; ic = ['sun', 'cloud', 'rain', 'rain', 'cloud', 'sun', 'sun']; tem = ['33', '31', '28', '27', '30', '33', '34']
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def dots(n, x0, y0, x1, y1, r, cols, seed=1, avoid=None):
    rnd = random.Random(seed); b = ''; placed = []
    tries = 0
    while len(placed) < n and tries < 5000:
        tries += 1
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if any((x - px) ** 2 + (y - py) ** 2 < (2.3 * r) ** 2 for px, py in placed): continue
        if avoid and avoid(x, y): continue
        placed.append((x, y)); b += circ(round(x), round(y), r, rnd.choice(cols) if isinstance(cols, list) else cols)
    return b
def lbl(x, y, s): return T(x, y, s, 's')
def thermo(x, y, h, fill_frac, col=RED):
    return rect(x - 14, y, 28, h, '#fff', 14) + rect(x - 8, y + h * (1 - fill_frac), 16, h * fill_frac, col, 6) + circ(x, y + h + 18, 26, col)
def tumbler(x, y, w=110, h=140, f=STEEL): return f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-14},{y+h} L{x+14},{y+h}Z" fill="{f}"/>'
def cup(x, y, f='#fff', liquid='#b0642e', handle=True):
    b = f'<path class="o" d="M{x},{y} L{x+110},{y} L{x+95},{y+90} Q{x+55},{y+105} {x+15},{y+90}Z" fill="{f}"/>'
    b += f'<path d="M{x+4},{y+10} L{x+106},{y+10} L{x+104},{y+22} L{x+6},{y+22}Z" fill="{liquid}"/>'
    if handle: b += f'<path class="o n" d="M{x+108},{y+14} Q{x+150},{y+20} {x+98},{y+62}"/>'
    return b
def molecule(x, y, s=1):
    return sc(circ(0, 0, 34, RED) + circ(-34, 28, 18, '#fff') + circ(34, 28, 18, '#fff'), x, y, s)
def mol_bonded(x, y, s=1):
    return sc(circ(-38, 28, 18, '#fff') + circ(38, 28, 18, '#fff') + circ(0, 0, 34, RED), x, y, s)

# ================= sci.weather.weather.L4 =================
W = 'sci.weather.weather.L4'
house = lambda x, y, f: rect(x, y, 140, 200, f, 6) + rect(x + 20, y + 40, 40, 50, SKY, 4) + rect(x + 80, y + 40, 40, 50, SKY, 4) + poly([(x - 10, y), (x + 70, y - 50), (x + 150, y)], '#c85a3c')
def ar(x1, y1, x2, y2, col=INK, w=3, h=11):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p1 = (bx + h * .55 * math.sin(a), by - h * .55 * math.cos(a)); p2 = (bx - h * .55 * math.sin(a), by + h * .55 * math.cos(a))
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')

put(W, 'term.0', sun(130, 100, 40) + rect(240, 80, 130, 36, '#fff', 18) + rect(520, 130, 110, 32, '#fff', 16)
    + ground(470, '#d9c9a3') + house(60, 270, '#f4d6a0') + house(580, 270, '#e9b8a0')
    + line([(200, 330), (580, 340)], 3)
    + ''.join(rect(260 + k * 80, 335, 36, 60, c, 4) for k, c in enumerate((PINK, SKY, YEL, GREEN)))
    + thermo(500, 360, 80, .85) + T(400, 560, 'weather, here and now', 't'))
bal = circ(400, 280, 190, '#f7d7e0')
arrs = ''
for k in range(14):
    a = k * 25.7 * math.pi / 180; x, y = 400 + 100 * math.cos(a), 280 + 90 * math.sin(a)
    dx, dy = 36 * math.cos(a + 1.1), 36 * math.sin(a + 1.1)
    arrs += dot(round(x), round(y), 9, BLUE) + f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x+dx:.0f}" y2="{y+dy:.0f}" stroke="{INK}" stroke-width="2.5" marker-end="url(#a)"/>'
for k in range(5):
    a = k * 1.3; x, y = 400 + 40 * math.cos(a), 280 + 40 * math.sin(a)
    arrs += dot(round(x), round(y), 9, BLUE) + f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x+30*math.cos(a+2):.0f}" y2="{y+30*math.sin(a+2):.0f}" stroke="{INK}" stroke-width="2.5" marker-end="url(#a)"/>'
put(W, 'term.1', el(400, 270, 190, 200, '#f7b6c8') + el(400, 270, 190, 200, 'none') + path('M385,468 L415,468 L425,500 L375,500Z', '#f7b6c8') + arrs + T(400, 560, 'gas particles, in all directions', 't'))
put(W, 'term.2', mol_bonded(160, 300, 0.55) + rect(380, 190, 230, 230, '#fff', 8) + path('M380,190 L440,140 L670,140 L610,190', '#f6f6f6') + path('M610,190 L670,140 L670,370 L610,420', '#e6e6ea')
    + lbl(160, 380, 'water molecule') + lbl(520, 470, 'sugar cube') + T(400, 520, 'the molecule is far, far smaller', 's'))
nit = lambda x, y: (x - 400) ** 2 < 0 and False
d3 = dots(100, 130, 100, 670, 470, 9, [BLUE] * 78 + ['#f6c744'] * 21 + ['#8f8f98'], seed=3)
put(W, 'term.3', rect(100, 70, 600, 430, '#eaf6fc', 10) + d3 + lbl(400, 542, 'blue: nitrogen, most of the air (78 in 100)') + T(400, 40, 'a room full of air', 't'))
LUNG = lambda: path('M120,200 Q80,260 100,380 Q130,420 190,400 L200,200 Q160,160 120,200Z', '#f0a8a8') + path('M280,200 Q320,260 300,380 Q270,420 210,400 L200,200 Q240,160 280,200Z', '#f0a8a8') + line([(200, 130), (200, 260)], 6)
leafg = lambda: path('M560,360 Q640,200 760,260 Q740,400 560,360Z', '#6cbf4a') + line([(560, 360), (740, 280)], 3) + line([(560, 360), (520, 420)], 5)
put(W, 'term.8', thermo(380, 100, 380, .65) + ticks + lbl(470, 478, '0: freezing').replace('x="470"', 'x="460"').replace('middle', 'start') + lbl(470, 346, '37: body').replace('x="470"', 'x="460"').replace('middle', 'start') + lbl(470, 116, '100: boiling').replace('x="470"', 'x="460"').replace('middle', 'start')
    + path('M130,500 L170,430 L230,430 L270,500Z', '#d6f0fb') + path('M180,430 L200,400 L220,430', '#eaf8ff') + lbl(200, 540, 'ice')
    + ''.join(path(f'M{150+k*40},{110} q-20,-30 0,-50 q20,-20 0,-45', 'none', 5, '#aab6c0') for k in range(3)) + lbl(190, 155, 'steam') + T(560, 580, 'degrees Celsius', 's'))
put(W, 'term.10', thermo(180, 130, 300, .34) + thermo(620, 130, 300, .55, ORG)
    + ''.join(thin(210, 130 + 300 - v, 232, 130 + 300 - v) for v in (60, 120, 180, 240)) + T(270, 360, '27', 't') + T(660, 220, '300', 't')
    + rect(310, 300, 180, 130, '#f4d6a0', 6) + poly([(300, 300), (400, 240), (500, 300)], '#c85a3c') + rect(380, 340, 40, 40, SKY, 4)
    + lbl(180, 560, 'degrees Celsius') + lbl(620, 560, 'kelvin') + lbl(400, 480, 'warm room'))
put(W, 'term.12', rect(60, 70, 680, 400, '#eaf6fc', 10) + dots(70, 90, 100, 700, 440, 8, '#cfe3ea', 2) + dots(12, 90, 100, 700, 440, 8, BLUE, 8)
    + rect(320, 390, 160, 14, BROWN, 3) + rect(380, 420, 40, 50, '#9a6a3a', 3).replace('x="380"', 'x="380"') + tumbler(355, 310, 90, 80, '#e9f6fc') + rect(362, 335, 76, 50, '#7cc4ee', 4)
    + lbl(560, 550, 'blue dots: water vapour') + title('Air holds water too'))
put(W, 'term.13', rect(0, 0, 400, 600, '#d8eefa', 0) + rect(400, 0, 400, 600, '#f9e4b5', 0)
    + dots(34, 20, 90, 380, 330, 7, BLUE, 4) + dots(5, 420, 90, 780, 330, 7, BLUE, 5)
    + ground(430, '#9fb3c0').replace('x="-10"', 'x="-10"').replace('width="820"', 'width="410"') + rect(400, 430, 410, 200, '#e8c27a', 0)
    + line([(400, 0), (400, 600)], 4)
    + path('M90,430 q8,-80 -10,-150', 'none', 14, '#8a6a3a') + ''.join(path(f'M80,290 q{dx},-50 {dx*1.6:.0f},-10', '#6cbf4a', 4, '#3b8a2c') for dx in (-60, -30, 30, 60))
    + el(570, 395, 70, 38, '#c9985a') + rect(520, 410, 14, 50, '#c9985a', 3) + rect(600, 410, 14, 50, '#c9985a', 3) + path('M620,380 q30,-60 50,-10', 'none', 14, '#c9985a') + circ(676, 342, 14, '#c9985a') + circ(540, 355, 14, '#c9985a') + circ(590, 352, 14, '#c9985a')
    + lbl(250, 530, 'humid') + lbl(600, 530, 'dry') + T(250, 52, 'coast', 't') + T(600, 52, 'desert', 't'))
put(W, 'term.14', rect(0, 400, 800, 200, '#cfc2a8', 0) + path('M120,500 q60,-50 160,-10 q50,40 -20,60 q-110,20 -140,-50Z', '#6ea8c8') + path('M520,510 q30,-20 70,-5 q20,20 -10,28 q-50,5 -60,-23Z', '#6ea8c8')
    + ''.join(drop(150 + 22 * k, 470 - k * 40 - (k % 2) * 20, .35, BLUE) for k in range(5)) + ''.join(drop(240 + 18 * k, 460 - k * 35, .3, BLUE) for k in range(4))
    + dots(6, 130, 140, 330, 440, 6, BLUE, 3).replace('class="o"', 'class="o" style="opacity:.0"') * 0
    + arrow(320, 500, 440, 500) + lbl(380, 540, 'a little later') + lbl(200, 570, 'wet patch') + lbl(550, 570, 'smaller patch') + title('evaporation: dots rise into the air'))
put(W, 'term.15', rect(60, 120, 340, 340, '#eaf6fc', 10) + dots(30, 80, 140, 380, 440, 8, '#cfe3ea', 1) + dots(14, 80, 140, 380, 440, 8, BLUE, 2) + lbl(230, 500, 'air')
    + rect(520, 140, 150, 300, '#fff', 8) + rect(524, 290, 142, 146, '#7cc4ee', 4) + thin(524, 290, 666, 290, INK, 4) + thin(668, 140, 690, 140, INK, 4) + lbl(595, 480, 'jug: half full')
    + T(400, 60, '50 per cent', 't') + lbl(590, 118, 'top: the most it could hold'))
put(W, 'term.17', tumbler(180, 250, 190, 230, '#e9f6fc') + rect(190, 330, 170, 140, '#bfe3f5', 4) + ''.join(drop(205 + 28 * (k % 6), 390 + 28 * (k // 6) % 3 + 10 * (k % 2), .35, BLUE) for k in range(12)) + rect(140, 480, 500, 20, BROWN, 4)
    + thermo(520, 200, 240, .25, BLUE) + rect(555, 220, 190, 70, '#fff', 8) + T(650, 248, 'below the', 's') + T(650, 274, 'dew point', 's') + title('dew point') + lbl(275, 540, 'cold tumbler, drops outside'))
put(W, 'term.18', tumbler(300, 220, 200, 250, '#e9f6fc') + rect(310, 290, 180, 175, '#bfe3f5', 4) + ''.join(drop(290 + 4, 300 + 40 * k, .3, BLUE) for k in range(5)) + ''.join(drop(506, 300 + 40 * k, .3, BLUE) for k in range(5))
    + dots(14, 80, 120, 260, 480, 6, BLUE, 6) + dots(14, 540, 120, 720, 480, 6, BLUE, 7) + arrow(250, 300, 290, 320) + arrow(250, 400, 290, 390) + arrow(550, 300, 512, 320) + arrow(550, 400, 512, 390)
    + T(400, 560, 'vapour condenses on the cold glass', 's') + T(400, 52, 'condensation', 't'))
put(W, 'term.20', thermo(240, 100, 330, .75, RED) + thermo(560, 100, 330, .5, RED) + circ(560, 458, 36, '#fff') + path('M530,445 q30,-20 60,0 q10,30 -5,48 q-25,12 -50,0 q-15,-20 -5,-48Z', '#cfe3ea', 3) + ''.join(thin(224, 100 + 330 - v * 3, 244, 100 + 330 - v * 3) for v in (50, 80)) + ''.join(thin(544, 100 + 330 - v * 3, 564, 100 + 330 - v * 3) for v in (50, 80))
    + lbl(240, 540, 'bare: higher') + lbl(560, 540, 'wet cloth: lower') + T(400, 52, 'the wet one reads cooler', 't'))
ap = ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="2.5" marker-end="url(#a)"/>' for x1, y1, x2, y2 in
    [(x, 120, x, 255) for x in range(220, 600, 60)] + [(x, 200, x, 255) for x in (190, 640)] + [(100, 330 + k * 25, 215, 330 + k * 25) for k in range(0, 3)] + [(700, 330 + k * 25, 590, 330 + k * 25) for k in range(0, 3)])
put(W, 'term.21', ap + rect(200, 260, 400, 120, '#6aa6d8', 6) + rect(200, 380, 400, 22, '#fff', 3) + rect(180, 402, 440, 24, BROWN, 4)
    + thin(210, 330, 590, 330, '#fff', 3) + rect(640, 360, 110, 16, '#f6c744', 3) + poly([(750, 360), (775, 368), (750, 376)], '#e7c9a0') + T(400, 70, 'air pressure', 't') + lbl(400, 480, 'air presses on every side'))
put(W, 'term.24', rect(200, 460, 400, 90, '#e9f6fc', 14) + rect(210, 500, 380, 40, '#9a9aa8', 8) + rect(370, 110, 60, 400, '#e9f6fc', 6) + rect(378, 190, 44, 320, '#9a9aa8', 4)
    + thin(430, 190, 470, 190, INK, 3) + thin(440, 190, 440, 500, RED, 4) + thin(430, 500, 470, 500, INK, 3).replace('y1="500"', 'y1="500"')
    + T(560, 350, '76 cm', 't') + lbl(400, 580, 'dish of mercury') + lbl(220, 380, 'mercury') + arrow(270, 372, 372, 372) + lbl(400, 90, 'empty space at the top').replace('x="400"', 'x="400"'))
put(W, 'term.25', circ(400, 300, 200, '#fff') + ''.join(thin(*pol(400, 300, 175, a), *pol(400, 300, 195, a), INK, 4) for a in range(-120, 121, 30)) + ''.join(T(*[round(v) for v in pol(400, 300, 145, a)][:1], round(pol(400, 300, 145, a)[1]) + 7, s, 's') for a, s in ((-90, '950'), (0, '1013'), (90, '1050')))
    + f'<line class="o" x1="400" y1="300" x2="400" y2="170" style="stroke-width:8"/>' + circ(400, 300, 14, RED) + T(400, 400, 'hectopascal', 's') + T(400, 440, '(hPa)', 's') + T(400, 40, 'air pressure dial', 't') + T(400, 580, 'average at sea level: 1013', 's'))
put(W, 'term.26', rect(0, 0, 800, 600, '#d8eefa', 0) + path('M0,500 q100,-20 200,0 t200,0 t200,0 t200,0 V600 H0Z', '#4aa3df') + thin(0, 450, 800, 450, INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="10 8"')
    + path('M0,450 L0,600', 'none') + path('M20,450 Q60,440 120,450 L120,480 L20,480Z', '#d9c9a3') + rect(60, 400, 40, 50, '#f4d6a0', 3) + poly([(52, 400), (80, 372), (108, 400)], '#c85a3c')
    + path('M360,450 L560,160 L700,330 L760,260 L800,330 L800,450Z', '#8a7a68') + path('M520,215 L560,160 L610,235 Q580,220 520,215Z', '#fff') + rect(660, 295, 36, 34, '#f4d6a0', 3) + poly([(654, 295), (678, 272), (702, 295)], '#c85a3c')
    + f'<line class="o" x1="620" y1="448" x2="620" y2="340" marker-end="url(#a)"/>' + T(220, 430, 'sea level', 's') + T(70, 320, 'Kochi', 's') + T(70, 346, 'at sea level', 's') + T(640, 500, 'Leh: about 3500 m up', 's'))
put(W, 'term.27', rect(0, 480, 800, 120, '#a8a8b0', 0) + rect(240, 480, 320, 40, '#43454f', 6) + ''.join(circ(290 + 110 * k, 465, 12, ORG) for k in range(3)) + path('M280,300 L520,300 L540,460 L260,460Z', '#bfc6d0') + rect(250, 270, 300, 40, '#9aa3b0', 8) + path('M380,270 L380,235 L420,235 L420,270', '#6a707c') + circ(400, 222, 14, '#444')
    + ''.join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-45}" stroke="{INK}" stroke-width="3" marker-end="url(#a)"/>' for x, y in ((310, 345), (360, 345), (440, 345), (490, 345))) + dots(0, 0, 0, 1, 1, 1, RED)
    + path('M385,196 q-14,-18 0,-34 M415,196 q14,-18 0,-34', 'none', 4, '#8f8f98') + T(400, 520 + 2, '', 's') + T(400, 560, 'steam trapped: water hotter than 100', 's') + T(150, 380, 'steam pushes', 's') + T(150, 408, 'on the lid', 's') + title('Pressure cooker'))
put(W, 'term.31', rect(0, 0, 800, 600, '#cfe8f7', 0) + ground(500, '#9bcf72') + thin(60, 330, 740, 330, INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="10 8"')
    + ''.join(el(x, 295, 70, 36, '#fff') + el(x - 30, 275, 34, 28, '#fff') + el(x + 25, 270, 40, 32, '#fff') + rect(x - 75, 300, 150, 30, '#fff', 2).replace('class="o"', 'class="o" style="stroke:none"') + thin(x - 70, 330, x + 70, 330, INK, 4) for x in (160, 400, 640))
    + f'<line class="o" x1="400" y1="496" x2="400" y2="340" marker-end="url(#a)"/>' + T(480, 430, 'height', 's') + T(400, 120, 'cloud base: the flat bottoms', 't') + sun(700, 100, 30))

# ---- weather, redrawn ----
put(W, 'term.4', title('oxygen: about 21 of every 100 air dots') + LUNG() + leafg()
    + dots(16, 330, 120, 510, 480, 7, '#cfe3ea', 9) + dots(4, 330, 120, 510, 480, 7, RED, 12)
    + dots(5, 120, 230, 280, 370, 7, RED, 4) + dots(4, 590, 240, 720, 340, 7, RED, 5)
    + ar(300, 400, 240, 360, INK, 4) + ar(570, 330, 520, 290, INK, 4) + lbl(190, 450, 'lung') + lbl(650, 450, 'leaf') + lbl(420, 540, 'red dots: oxygen'))
def tea(x, y, fast, col):
    b = cup(x, y, '#fff', col)
    for k in range(6):
        px, py = x + 25 + 30 * (k % 3), y + 45 + 20 * (k // 3); L = 40 if fast else 14
        b += ar(px, py, px + L, py - round(L * .5), INK, 3, 9 if fast else 7) + dot(px, py, 6, RED if fast else BLUE)
    return b
put(W, 'term.5', tea(90, 190, True, '#b0642e') + tea(460, 190, False, '#9fd4ee') + title('Same drink, two speeds')
    + lbl(250, 400, 'hot: fast, long arrows') + lbl(620, 400, 'cool: slow, short arrows'))
put(W, 'term.7', T(400, 70, 'energy', 't') + ''.join(thin(400, 90, x, 250, INK, 4) for x in (140, 400, 660))
    + circ(140, 330, 50, RED) + path('M100,320 Q140,290 180,320', 'none', 3, '#fff') + thin(60, 310, 20, 310) + thin(60, 335, 10, 335) + thin(60, 360, 30, 360)
    + cup(345, 280, '#fff', '#b0642e') + path('M370,270 Q360,240 380,225 M410,270 Q400,240 420,220', 'none', 4, '#8f8f98')
    + rect(540, 320, 20, 90, STEEL, 3) + rect(740, 320, 20, 90, STEEL, 3) + wl([(560, 365), (580, 365), (590, 330), (610, 400), (630, 330), (650, 400), (670, 330), (690, 400), (700, 365), (740, 365)], INK, 5)
    + lbl(140, 440, 'moving') + lbl(400, 440, 'hot') + lbl(650, 450, 'stretched'))
put(W, 'term.9', thermo(300, 60, 420, .04, BLUE) + dashed([(316, 470), (480, 470)], RED, 4) + T(600, 460, 'the lowest possible:', 's') + T(600, 492, 'about -273 degrees', 's')
    + el(580, 250, 55, 38, '#bfe3f5') + path('M550,248 q10,10 20,0 M590,248 q10,10 20,0', 'none', 3) + T(660, 190, 'z z', 't') + ar(535, 320, 600, 320, INK, 3, 9) + lbl(580, 360, 'a slow, sleepy molecule') + title('Coldest of all'))
put(W, 'term.32', rect(110, 130, 580, 380, 'none', 8, 'style="stroke-width:12;stroke:#a9794a"') + wl([(170, 320), (290, 322), (400, 318), (470, 320)], '#d9a441', 4) + circ(170, 320, 12, STEEL)
    + f'<line class="o" x1="470" y1="320" x2="580" y2="230" style="stroke-width:7"/>' + circ(470, 320, 10, RED)
    + path('M620,430 A180,180 0 0 0 600,200', 'none', 3) + ''.join(thin(*pol(470, 320, 165, a), *pol(470, 320, 182, a), INK, 3) for a in (30, 50, 70, 90, 110, 130))
    + lbl(250, 285, 'hair') + lbl(610, 190, 'pointer') + lbl(400, 560, 'humidity scale: dry to damp') + title('Hair hygrometer'))
def sunm(x, y): return ''.join(thin(x + math.cos(a) * 16, y + math.sin(a) * 16, x + math.cos(a) * 22, y + math.sin(a) * 22, '#f2a516', 3) for a in [k * math.pi / 4 for k in range(8)]) + circ(x, y, 12, '#ffd84a')
def wic(k, x, y):
    if k == 'sun': return sunm(x, y)
    c = '#fff' if k == 'cloud' else '#8fa0b0'
    b = el(x, y, 24, 11, c) + el(x - 8, y - 6, 12, 10, c) + el(x + 8, y - 8, 14, 10, c)
    if k == 'rain': b += ''.join(thin(x - 12 + 12 * j, y + 14, x - 16 + 12 * j, y + 26, BLUE, 3) for j in range(3))
    return b
put(W, 'term.33', rect(240, 30, 320, 540, '#2a2f45', 40) + rect(256, 80, 288, 440, '#fff6e0', 8) + T(400, 118, 'forecast', 't')
    + ''.join(T(310, 188 + 52 * k, d, 's') + wic(ic[k], 410, 180 + 52 * k) + T(500, 188 + 52 * k, tem[k] + '°', 's') for k, d in enumerate(days)))
put(W, 'term.34', rect(0, 0, 800, 600, '#14183a', 0) + H.stars(30) + circ(400, 330, 215, '#bfe3f5').replace('class="o"', 'class="o" style="stroke-width:0"') + circ(400, 330, 160, '#4a8c3c')
    + path('M300,280 q40,-40 90,-10 q20,40 -40,60 q-50,0 -50,-50Z', '#6cbf4a', 3) + path('M450,360 q50,-20 80,20 q-10,40 -60,30 q-30,-20 -20,-50Z', '#6cbf4a', 3)
    + ''.join(ar(*[round(v) for v in (pol(400, 330, 252, a) + pol(400, 330, 222, a))], '#fff6e0', 4, 12) for a in range(0, 360, 45))
    + T(400, 36, 'air, held by gravity', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
    + T(400, 340, 'Earth', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))


# flat-lay helpers
def paper(x, y, w=140, h=100, rot=-4):
    return sc(rect(0, 0, w, h, '#fff', 4) + ''.join(thin(14, 24 + 20 * k, w - 14, 24 + 20 * k, '#9fb0c8', 2) for k in range(4)), x, y, 1).replace('translate', f'rotate({rot} {x} {y}) translate', 1) if False else f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w, h, '#fff', 4) + ''.join(thin(14, 24 + 20 * k, w - 14, 24 + 20 * k, '#9fb0c8', 2) for k in range(4)) + '</g>'
def pencil(x, y, rot=-20): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, 150, 18, YEL, 3) + poly([(150, 0), (176, 9), (150, 18)], '#e7c9a0') + poly([(168, 5), (176, 9), (168, 13)], INK) + rect(0, 0, 20, 18, PINK, 3) + '</g>'
def ruler_thermo(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, 170, 26, '#fff', 13) + rect(10, 8, 110, 10, RED, 5) + circ(150, 13, 20, RED) + ''.join(thin(30 + 20 * k, 0, 30 + 20 * k, 7, INK, 2) for k in range(5)) + '</g>'
def news(x, y): return rect(x, y, 140, 100, '#e8e4d4', 4) + rect(x + 10, y + 10, 120, 80, '#d8d3bf', 2, 'style="stroke-width:2"') + T(x + 70, y + 40, 'NEWS', 's') + ''.join(thin(x + 18, y + 55 + 10 * k, x + 122, y + 55 + 10 * k, '#8f8f98', 2) for k in range(3))
def dish(x, y): return el(x, y, 100, 36, '#f4efe0') + el(x, y - 4, 76, 22, '#e3dcc8')
put(W, 'flow.ch1', tumbler(80, 90, 120, 150) + tumbler(240, 90, 120, 150) + T(140, 272, 'steel tumblers (2)', 's') + T(300, 292, 'same size', 's')
    + rect(410, 90, 150, 110, '#f4efe0', 6) + ''.join(thin(416, 100 + 14 * k, 554, 100 + 14 * k, '#d8cfb8', 2) for k in range(7)) + T(485, 230, 'cotton cloth', 's')
    + dish(680, 140) + T(680, 210, 'dish with a rim', 's')
    + rect(40, 330, 100, 150, '#e9f6fc', 10) + rect(46, 380, 88, 94, '#7cc4ee', 6) + T(90, 510, 'tap water', 's')
    + news(200, 340) + T(270, 480, 'folded newspaper', 's') + ruler_thermo(400, 380, -8) + T(500, 450, 'thermometer', 's')
    + paper(600, 310) + pencil(590, 470, -8) + T(660, 540, 'paper and pencil', 's') + title('Cool water without a fridge'))


# ================= shared cell bits =================
CELLF, NUCF = '#fbd9a8', '#b48ae0'
def cellb(x, y, rx, ry, f=CELLF, nuc=NUCF, nr=None, ns=1):
    b = el(x, y, rx, ry, f)
    if nuc: b += circ(round(x + (rx * .1)), round(y), nr or round(min(rx, ry) * .38), nuc)
    return b
def book(x, y, s=1):
    return sc(path('M-22,-14 Q-11,-20 0,-12 L0,14 Q-11,6 -22,12Z', '#fff', 3) + path('M22,-14 Q11,-20 0,-12 L0,14 Q11,6 22,12Z', '#fff', 3) + thin(-16, -4, -6, -2, INK, 2) + thin(6, -2, 16, -4, INK, 2) + thin(-16, 4, -6, 6, INK, 2) + thin(6, 6, 16, 4, INK, 2), x, y, s)
RUNG = ['#e8593b', '#4aa3df', '#f6c744', '#7ab648']
def ladder(x0, y0, L, amp=36, wl_=110, seed=2, w=7, vert=False):
    rnd = random.Random(seed); b = ''
    n = int(L / 14)
    for i in range(n + 1):
        t = i * 14; ph = 2 * math.pi * t / wl_
        a, c = amp * math.sin(ph), -amp * math.sin(ph)
        if abs(a) < 6: continue
        p1, p2 = (x0 + t, y0 + a), (x0 + t, y0 + c)
        b += f'<line x1="{p1[0]}" y1="{p1[1]:.0f}" x2="{p2[0]}" y2="{p2[1]:.0f}" stroke="{rnd.choice(RUNG)}" stroke-width="{w}" stroke-linecap="round"/>'
    return b + wl([(x0 + t, y0 + amp * math.sin(2 * math.pi * t / wl_)) for t in range(0, int(L) + 1, 4)], INK, 5) + wl([(x0 + t, y0 - amp * math.sin(2 * math.pi * t / wl_)) for t in range(0, int(L) + 1, 4)], '#6a6f9a', 5)
def chrom(x, y, s=1, f='#e8593b', rot=0):
    return g(f'<path class="o" d="M-14,-40 Q-4,-6 -4,0 Q-4,6 -14,40 L-4,44 Q4,14 6,0 Q4,-14 -4,-44Z" fill="{f}"/>'.replace('M-14,-40', 'M-16,-40') + el(8, 0, 4, 40, f, 0).replace('class="o"', 'class="o" style="stroke-width:0"') * 0 + path('M16,-40 Q6,-6 6,0 Q6,6 16,40 L6,44 Q-2,14 -4,0 Q-2,-14 6,-44Z', f, 4), x, y, s, rot)
def xchrom(x, y, s=1, f='#e8593b', rot=0):
    return g(path('M-22,-34 L22,34', 'none', 14, f) + path('M22,-34 L-22,34', 'none', 14, f) + circ(0, 0, 7, '#fff'), x, y, s, rot)
def book_cell(x, y, rx, ry, f, nuc='#b48ae0'): return el(x, y, rx, ry, f) + circ(x, y, 34, nuc) + book(x, y, .8)
CD = 'sci.what-is-life.cells-divide.L4'
put(CD, 'term.1', cellb(190, 300, 140, 140, CELLF, NUCF, 52) + ar(350, 300, 470, 300, INK, 10, 28) + cellb(570, 220, 80, 80, CELLF, NUCF, 30) + cellb(570, 400, 80, 80, CELLF, NUCF, 30).replace('cy="400"', 'cy="400"')
    + lbl(190, 480, 'one cell') + lbl(570, 530, 'daughter cells'))
put(CD, 'term.2', ladder(60, 300, 680, 90, 200, 5, 14) + T(400, 520, 'DNA', 't') )
put(CD, 'term.3', el(400, 300, 260, 240, CELLF) + circ(400, 300, 170, '#e2d0f5')
    + ''.join(xr for xr in [path(f'M{x-14},{y-36} L{x-14},{y+36}', 'none', 16, c) + path(f'M{x+14},{y-36} L{x+14},{y+36}', 'none', 16, c2) for (x, y, c, c2) in
        [(310, 250, '#e8593b', '#f08a72'), (400, 230, '#4aa3df', '#86c4ec'), (490, 250, '#7ab648', '#a6d67c'), (330, 350, '#f6c744', '#f9dd85'), (420, 345, '#e8593b', '#f08a72'), (500, 350, '#4aa3df', '#86c4ec')]])
    + lbl(400, 580, 'chromosomes: pairs in the nucleus') + lbl(400, 40, 'cell cut open'))
put(CD, 'term.4', wl([(40 + 6 * i, 300 + 22 * math.sin(i / 7)) for i in range(0, 127)], '#a9a9b3', 14) + wl([(310 + 6 * i, 300 + 22 * math.sin((i + 45) / 7)) for i in range(0, 30)], '#ffd23a', 18)
    + ar(400, 200, 400, 262, INK, 4, 14) + T(400, 175, 'gene', 't') + lbl(150, 380, 'the rest of the DNA thread') + title('One long thread of DNA'))
def divcell(x, y, stage):
    b = ''
    if stage == 4:
        b += path(f'M{x-60},{y} Q{x-60},{y-72} {x-6},{y-62} Q{x},{y-44} {x+6},{y-62} Q{x+60},{y-72} {x+60},{y} Q{x+60},{y+72} {x+6},{y+62} Q{x},{y+44} {x-6},{y+62} Q{x-60},{y+72} {x-60},{y}Z', CELLF)
    else: b += el(x, y, 62, 72, CELLF)
    if stage == 1: b += ''.join(xchrom(x + dx, y + dy, .55, c, r) for dx, dy, c, r in ((-20, -22, '#e8593b', 20), (22, -12, '#4aa3df', -30), (-8, 22, '#7ab648', 60), (24, 28, '#f6c744', 0)))
    if stage == 2: b += ''.join(xchrom(x - 30 + 20 * k, y, .55, c) for k, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744')))
    if stage == 3: b += ''.join(chrom(x - 30 + 20 * k, y - 28, .42, c, 0) + chrom(x - 30 + 20 * k, y + 28, .42, c, 0) for k, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744'))) + thin(x - 40, y, x + 40, y, '#9a8a6a', 2) * 0
    if stage == 4: b += ''.join(chrom(x - 30 + 20 * k, y - 32, .35, c) + chrom(x - 30 + 20 * k, y + 32, .35, c) for k, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744')))
    return b
put(CD, 'term.5', ''.join(rect(10 + 195 * k, 150, 185, 270, '#fff', 12) + divcell(102 + 195 * k, 285, k + 1) + T(102 + 195 * k, 190, str(k + 1), 't') for k in range(4))
    + ''.join(ar(196 + 195 * k, 285, 214 + 195 * k, 285, INK, 3, 8) for k in range(3)) + title('Dividing, step by step') + lbl(400, 480, 'copy, line up, pull apart, pinch in two'))
cyc = ''
for k, (a0, lab) in enumerate(((15, 'grow'), (105, 'copy'), (195, 'check'), (285, 'divide'))):
    cyc += arc(400, 300, 150, a0, a0 + 70) ; x, y = pol(400, 300, 215, a0 + 35); cyc += T(round(x), round(y) + 8, lab, 't')
put(CD, 'term.6', cyc + cellb(400, 300, 52, 52, CELLF, NUCF, 20) + title('The cell cycle'))
put(CD, 'term.7', rect(30, 90, 300, 300, '#fff', 8) + ''.join(thin(50, 130 + 30 * k, 250, 130 + 30 * k, '#9fb0c8', 3) for k in range(7)) + circ(200, 220, 8, INK) + T(180, 420, 'a full stop', 's')
    + circ(560, 230, 130, '#e9f6fc') + cellb(560, 230, 60, 60, '#fbe6c4', '#b48ae0', 22) + f'<line class="o" x1="472" y1="322" x2="420" y2="372" style="stroke-width:12"/>' + T(560, 400, 'fertilised egg', 's')
    + rect(120, 480, 440, 36, '#f6c744', 4) + ''.join(thin(130 + 40 * k, 480, 130 + 40 * k, 500 if k % 5 else 510, INK, 3) for k in range(11)) + f'<path class="o n" d="M130,540 L130,552 L170,552 L170,540"/>' + T(150, 586, '0.1 mm', 's') + T(530, 586, 'one mm', 's') + title('About the size of a full stop'))
cl8 = [(-100, -60), (0, -60), (100, -60), (-100, 40), (0, 40), (100, 40), (-50, 140), (50, 140)]
put(CD, 'term.8', ''.join(cellb(400 + dx, 240 + dy, 48, 48, '#fbd9a8', '#d2b5ee', 16) for dx, dy in cl8) + T(400, 520, 'embryo, 8 cells', 't'))
put(CD, 'term.9', el(230, 300, 170, 60, '#e8593b') + el(230, 300, 170, 60, 'none') + circ(230, 300, 40, '#f6c0b0') + book(230, 300, .85) + el(580, 300, 140, 100, '#f4cfa8') + circ(580, 300, 44, '#e2d0f5') + book(580, 300, 1.0)
    + lbl(230, 400, 'muscle cell') + lbl(580, 440, 'skin cell') + T(400, 520, 'the same book of instructions in each', 's') + title('Different cells, one book'))
stemc = cellb(400, 200, 70, 70, '#cfe9c0', '#7ab648', 26)
muscle = el(110, 450, 90, 26, '#e8593b'); blood = circ(400, 480, 50, '#e23b3b') + circ(400, 480, 18, '#b82020')
nerve = ''.join(thin(690, 440, 690 + 80 * math.cos(a), 440 + 80 * math.sin(a), INK, 5) for a in (-0.9, -0.3, 0.3, 0.9, 2.2, 3.1, 4.0)) + circ(690, 440, 34, '#f4cfa8') + circ(690, 440, 14, '#7a5ab0')
put(CD, 'term.10', stemc + ar(350, 240, 180, 410, INK, 4, 14) + ar(400, 275, 400, 410, INK, 4, 14) + ar(450, 240, 640, 400, INK, 4, 14) + muscle + blood + nerve + lbl(400, 100, 'stem cell') + lbl(110, 510, 'muscle-like cell') + lbl(400, 560, 'red blood cell') + lbl(690, 520, 'nerve-like cell'))
rootb = path('M360,40 L440,40 L440,300 Q440,470 410,545 Q400,560 390,545 Q360,470 360,300Z', '#fffdf5') + path('M372,500 Q386,470 400,468 Q414,470 428,500 Q420,545 410,548 Q400,562 390,548 Q380,545 372,500Z', '#b88a5a')
put(CD, 'term.11', rootb + thin(430, 420, 520, 300, INK, 3) + circ(610, 210, 130, '#fff') + ''.join(rect(520 + 32 * c, 130 + 32 * r, 30, 30, '#fff', 2, 'style="stroke-width:2.5"') for c in range(5) for r in range(5) if (c, r) not in ((1, 2), (3, 1), (2, 3)))
    + ''.join(rect(520 + 32 * c, 130 + 32 * r, 14, 30, '#ffd23a', 2, 'style="stroke-width:2.5"') + rect(536 + 32 * c, 130 + 32 * r, 14, 30, '#ffd23a', 2, 'style="stroke-width:2.5"') for c, r in ((1, 2), (3, 1), (2, 3)))
    + '<circle cx="610" cy="210" r="130" fill="none" class="o"/>' + lbl(610, 390, 'meristem: cells dividing') + lbl(400, 592, 'moong root, cut lengthwise; brown: root cap') + lbl(560, 70, '').replace('s', 's'))
put(CD, 'term.12', ''.join(rect(40 + 250 * k, 230, 220, 140, '#fff', 12) for k in range(3))
    + el(150, 300, 70, 28, '#9bd36b') + path('M130,300 a14,10 0 1 1 28,0 a14,10 0 1 1 -28,0', 'none', 3, '#3b7a2c')
    + el(400, 300, 95, 28, '#9bd36b') + path('M355,300 a16,10 0 1 1 32,0 a16,10 0 1 1 -32,0', 'none', 3, '#3b7a2c') + path('M400,300 a16,10 0 1 1 32,0 a16,10 0 1 1 -32,0', 'none', 3, '#3b7a2c')
    + el(583, 300, 40, 26, '#9bd36b') + el(679, 300, 40, 26, '#9bd36b') + path('M570,300 a12,8 0 1 1 24,0 a12,8 0 1 1 -24,0', 'none', 3, '#3b7a2c') + path('M667,300 a12,8 0 1 1 24,0 a12,8 0 1 1 -24,0', 'none', 3, '#3b7a2c')
    + ar(262, 300, 278, 300, INK, 4, 10) + ar(512, 300, 528, 300, INK, 4, 10) + lbl(150, 410, 'one rod') + lbl(400, 410, 'longer, DNA copied') + lbl(630, 410, 'two rods') + title('A bacterium divides'))
put(CD, 'term.13', el(330, 320, 150, 140, '#f3e4a8') + circ(330, 320, 44, '#e2d0f5') + book(330, 320, .8) + circ(530, 240, 62, '#f3e4a8') + rect(468, 252, 28, 20, '#f3e4a8', 0, 'style="stroke-width:0"') + circ(530, 240, 28, '#e2d0f5') + book(530, 240, .45)
    + ar(640, 140, 570, 190, INK, 4, 12) + T(660, 120, 'bud', 't') + lbl(330, 500, 'yeast cell') + lbl(400, 560, 'a copy of the instructions in each') + title('Yeast: budding'))


# ---- cells divide: more ----
def newcell(x, y, r=30, f='#e8c8d0'): return circ(x, y, r, f) + circ(x, y, r * .38, '#b48ae0')
bottom = ''.join(newcell(90 + 120 * k, 510) for k in (0, 1, 3, 4, 5)) + ''.join(newcell(x, 510, 24) for x in (330, 392)) + ar(360, 560, 360, 560, INK, 1, 1) * 0
cols = ''.join(rect(40 + 120 * k, 310, 100, 150, '#f4cfd8', 18) + circ(90 + 120 * k, 400, 16, '#b48ae0') for k in (0, 1, 4, 5)) + ''.join(rect(40 + 120 * k, 380, 100, 80, '#f4cfd8', 12) + circ(90 + 120 * k, 420, 16, '#b48ae0') for k in (2, 3))
old = ''.join(el(x, y, 46, 14, '#a9a9b3', r) for x, y, r in ((300, 290, -10), (400, 250, 8), (500, 205, -12))) + ''.join(circ(x, y, 5, '#6a6f9a') for x, y in ((300, 290), (400, 250), (500, 205)))
ups = ''.join(ar(90 + 120 * k, 560 if False else 478, 90 + 120 * k, 466, '#2f7fc0', 5, 14) for k in ())
put(CD, 'term.14', cols + bottom + old + ''.join(ar(x, 560, x, 492, '#2f7fc0', 6, 18) for x in (60, 180, 420, 540, 660)) * 0
    + ''.join(ar(90 + 120 * k, 484, 90 + 120 * k, 464, '#2f7fc0', 6, 16) for k in (0, 1, 4, 5)) + ar(330, 484, 330, 448, '#2f7fc0', 6, 16) + ar(392, 484, 392, 448, '#2f7fc0', 6, 16)
    + ar(540, 330, 640, 220, INK, 4, 14) + ar(300, 300, 340, 250, INK, 3, 12) * 0
    + T(400, 60, 'a gut lining, side view', 't') + lbl(210, 600 - 22, 'blue arrows: new cells pushing up') + lbl(600, 140, 'old, worn cells flake away') + lbl(400, 245 + 160, '').replace('s', 's') + lbl(120, 300, 'cells of the lining').replace('x="120"', 'x="150"'))
def ball8(x, y, r=14): return ''.join(newcell(x + dx, y + dy, r, '#fbd9a8') for dx, dy in ((-18, -36), (18, -36), (-40, -4), (0, -4), (40, -4), (-18, 28), (18, 28), (0, 58)))
hollow = ''.join(circ(round(x), round(y), 14, '#fbd9a8') for x, y in [(pol(0, 0, 46, a)[0] + 705, pol(0, 0, 46, a)[1] + 240) for a in range(0, 360, 30)])
put(CD, 'expl.6', circ(75, 240, 38, '#fbd9a8') + circ(75, 240, 14, '#b48ae0') + newcell(215, 240, 28, '#fbd9a8') * 0 + circ(195, 240, 28, '#fbd9a8') + circ(250, 240, 28, '#fbd9a8')
    + ''.join(circ(380 + dx, 240 + dy, 22, '#fbd9a8') for dx, dy in ((-24, -24), (24, -24), (-24, 24), (24, 24))) + ball8(545, 230) + hollow + circ(705, 240, 30, '#e9f6fc').replace('class="o"', 'class="o" style="stroke-width:0"')
    + ''.join(ar(x, 240, x + 28, 240, INK, 4, 10) for x in (125, 292, 440, 610)) * 0
    + ''.join(T(x, 350, a, 's') + T(x, 380, b, 's') for x, a, b in ((75, '1 cell', 'the start'), (222, '2 cells', '1 doubling'), (380, '4 cells', '2 doublings'), (545, '8 cells', '3 doublings'), (705, 'hollow ball', 'many doublings')))
    + title('One cell doubles, again and again'))


# ================= organelle bits =================
def mito(x, y, s=1, rot=0, f='#f4a259', inner='#d9772a'):
    b = el(0, 0, 70, 38, f) + el(0, 0, 60, 29, '#fcd9a8')
    b += wl([(-48 + 12 * k, (-14 if k % 2 == 0 else 14) * (1 if k % 2 == 0 else 1)) for k in range(9)], inner, 4).replace('stroke-width="4"', 'stroke-width="4"')
    return g(b, x, y, s, rot)
def mito_folds(x, y, s=1, rot=0):
    b = el(0, 0, 80, 44, '#f4a259') + el(0, 0, 70, 35, '#fde8c8')
    for k in range(-4, 5):
        d = -1 if k % 2 else 1
        b += path(f'M{k*14},{-34*d} Q{k*14+6},0 {k*14},{34*d*0.4}', 'none', 4, '#d9772a')
    return g(b, x, y, s, rot)
def chloro(x, y, s=1, rot=0):
    b = el(0, 0, 80, 46, '#5fae4a') + el(0, 0, 70, 38, '#9ad07a')
    for gx in (-38, 0, 38):
        for k in range(4): b += rect(gx - 17, -26 + k * 14, 34, 9, '#2f8a3a', 4, 'style="stroke-width:2.5"')
    return g(b, x, y, s, rot)
def nucleus(x, y, r=90, pores=True, dna=True, f='#d9c4f2'):
    b = circ(x, y, r, f) + f'<circle cx="{x}" cy="{y}" r="{r-9}" fill="none" stroke="{INK}" stroke-width="3"/>'
    if pores:
        for a in (20, 75, 130, 200, 260, 320):
            px, py = pol(x, y, r - 4, a); b += circ(round(px), round(py), 7, '#fff6e0')
    if dna:
        for k in range(5): b += path(f'M{x-45+k*20},{y-40+(k%2)*12} q18,28 -4,60 q-14,22 6,40', 'none', 4, '#7a5ab0')
    return b
def golgi(x, y, s=1):
    b = ''.join(path(f'M{-90+k*10},{-60+k*30} Q0,{-80+k*30} {90-k*10},{-60+k*30} Q0,{-40+k*30} {-90+k*10},{-60+k*30}Z', ['#f6c744', '#f4a259', '#f08a72', '#e8593b'][k], 4) for k in range(4))
    return sc(b, x, y, s)
def vesicle(x, y, r=14, f='#bfe3f5'): return circ(x, y, r, f)
def ribosome(x, y, s=1, rot=0): return g(el(0, 14, 30, 18, '#ef8fa6') + el(0, -12, 22, 14, '#e8593b'), x, y, s, rot)
def germ(x, y, s=1, rot=0): return g(el(0, 0, 40, 18, '#8bbf5a') + wl(sine(40, 0, 14, 4, 10), '#3b7a2c', 3), x, y, s, rot)
def tiny_atp(x, y, s=1, rot=0): return g(rect(-40, -18, 80, 36, '#ffd23a', 6) + rect(40, -8, 10, 16, '#ffd23a', 2) + T(0, 8, 'ATP', 's'), x, y, s, rot)
def spark(x, y, s=1): return g(poly([(0, -20), (6, -6), (20, 0), (6, 6), (0, 20), (-6, 6), (-20, 0), (-6, -6)], '#ffe14a'), x, y, s)
def membrane_cell(x, y, rx, ry, f='#fff0c8', ring='#f28c28', w=10): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{w+6}"/>' + f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{ring}" stroke-width="{w}"/>'
CE = 'sci.what-is-life.cells.L4'
fingr = rect(60, 380, 480, 120, '#f4c3a0', 60) + el(150, 380, 60, 24, '#f4c3a0').replace('class="o"', 'class="o" style="stroke-width:0"')
put(CE, 'term.0', path('M80,540 L80,330 Q80,290 120,290 Q160,290 160,330 L160,540Z', '#f4c3a0') + el(120, 292, 30, 16, '#f4d9c4').replace('class="o"', 'class="o" style="stroke-width:0"') + path('M105,283 q15,-22 30,0 q8,16 -15,18 q-22,-2 -15,-18Z', '#bfe3f5', 3)
    + thin(135, 285, 300, 190, INK, 3) + circ(520, 250, 200, '#e9f6fc')
    + el(450, 180, 60, 38, '#cfe9c0', -20) + circ(450, 180, 16, '#7ab648') + el(570, 150, 20, 46, '#f9d7a0', 30) + el(500, 330, 36, 56, '#d9c4f2', -30) + circ(500, 330, 12, '#7a5ab0')
    + el(610, 300, 48, 28, '#f9b9b9', 10) + ''.join(thin(590 + 14 * k, 320, 586 + 14 * k, 336, INK, 2) for k in range(5)) + path('M400,260 q-30,10 -10,40 q30,10 40,-20 q10,-30 -30,-20Z', '#c7e0f4', 3)
    + lbl(520, 480, 'cells: many kinds, in one drop') + title('A drop of pond water, magnified'))
put(CE, 'term.1', membrane_cell(400, 290, 220, 200) + circ(380, 290, 60, '#d9c4f2')
    + ''.join(ar(*[round(v) for v in (pol(400, 290, 270, a) + pol(400, 290, 215, a))], INK, 4, 14) for a in (-30, 40)) + ''.join(ar(*[round(v) for v in (pol(400, 290, 160, a) + pol(400, 290, 262, a))], INK, 4, 14) for a in (-80, 110, 190))
    + lbl(120, 90, 'cell membrane:') + lbl(120, 116, 'the bright line') + ar(120, 130, 210, 190, INK, 3, 10) + title('') + lbl(400, 570, 'things go in and out through the skin'))
put(CE, 'term.2', el(400, 300, 260, 220, '#fff3a8') + circ(300, 330, 64, '#d9c4f2') + circ(300, 330, 26, '#a98ad0')
    + ''.join(path(f'M{x1},{y1} A150,120 0 0 1 {x2},{y2}', 'none', 4, INK, 'marker-end="url(#a)"') for x1, y1, x2, y2 in ((420, 170, 600, 270), (610, 360, 480, 440))) + path('M330,440 A150,120 0 0 1 220,230', 'none', 4, INK, 'marker-end="url(#a)"')
    + lbl(560, 330, 'cytoplasm: the yellow jelly') + title('Slowly moving round'))
put(CE, 'term.3', membrane_cell(400, 300, 300, 230, '#fff0c8', '#f28c28', 6) + circ(400, 300, 130, '#d9c4f2') + circ(400, 300, 112, '#e9dcf8').replace('class="o"', 'class="o" style="stroke-width:3"')
    + ''.join(path(f'M{330+k*28},{240+(k%2)*20} q22,30 -6,64 q-16,26 8,50', 'none', 5, '#7a5ab0') for k in range(5)) + ar(660, 120, 510, 230, INK, 4, 14) + T(660, 100, 'nucleus', 't') + lbl(400, 580, 'double skin, with DNA threads inside'))
rooms = rect(150, 260, 500, 270, '#fff', 4) + poly([(120, 262), (400, 120), (680, 262)], '#c85a3c') + thin(400, 260, 400, 530, INK, 4) + thin(150, 395, 650, 395, INK, 4)
put(CE, 'term.4', rooms + rect(360, 470, 80, 60, '#a9794a', 4).replace('x="360"', 'x="360"') + T(400, 205, 'organelles', 't')
    + circ(270, 320, 36, '#d9c4f2') + T(270, 385, 'nucleus', 's') + circ(530, 330, 40, '#bfe3f5') + T(530, 385, 'vacuole', 's')
    + mito(270, 440, .5) + T(270, 510, 'mitochondrion', 's') + ribosome(530, 430, .9) + T(530, 510, 'ribosome', 's') + T(400, 580, 'a cell is like a house of small rooms', 's').replace('class="s"', 'class="s" style="font-size:19px"'))
put(CE, 'term.6', rect(80, 190, 640, 330, '#bfe6a8', 10) + ''.join(chloro(170 + 130 * c, 270 + 110 * r, .6, (c * 40 + r * 30) % 50 - 20) for c in range(5) for r in range(3))
    + ''.join(f'<line x1="{x}" y1="40" x2="{x-50}" y2="170" stroke="#f2a516" stroke-width="5"/>' for x in (260, 400, 540)) + ar(420, 80, 380, 180, '#f2a516', 7, 20) * 0 + sun(150, 80, 28) + ar(220, 80, 300, 172, '#f2a516', 7, 20)
    + lbl(640, 130, 'chloroplast: each green oval') + ar(640, 140, 560, 250, INK, 3, 12) + title('') + lbl(400, 570, 'sunlight falls on a leaf cell'))
put(CE, 'term.7', rect(100, 90, 600, 400, '#6cbf4a', 20) + rect(124, 114, 552, 352, '#e9f6a8', 12) + el(400, 290, 220, 140, '#b6dff6') + ''.join(ar(*[round(v) for v in (pol(400, 290, 150, a) + pol(400, 290, 200, a))], INK, 3, 11) * 0 for a in range(0, 360, 60))
    + ''.join(ar(x1, y1, x2, y2, INK, 4, 12) for x1, y1, x2, y2 in ((400, 290, 400, 170), (400, 290, 400, 410), (400, 290, 260, 290), (400, 290, 540, 290)))
    + circ(160, 150, 22, '#d9c4f2') + circ(640, 440, 22, '#d9c4f2') * 0 + lbl(400, 540, 'big blue vacuole presses on the wall') + lbl(400, 66, 'cell wall: the thick outer line').replace('x="400"', 'x="400"') + T(400, 300, 'vacuole', 't'))
put(CE, 'term.8', el(400, 300, 330, 250, '#fff0c8') + circ(250, 220, 40, '#d9c4f2') + mito_folds(200, 400, 1.0, -10) + mito_folds(520, 190, .9, 25) + mito_folds(560, 420, .9, -15)
    + spark(310, 410, 1.1) + ar(260, 430, 285, 420, INK, 1, 1) * 0 + ar(480, 200, 430, 160, INK, 3, 10) * 0 + lbl(200, 480, 'mitochondrion') * 0 + ar(150, 500, 180, 450, INK, 3, 10) * 0
    + T(200, 490, 'mitochondrion', 's') + ar(300, 80, 380, 130, INK, 3, 10) * 0 + lbl(590, 500, 'a spark of energy leaves one') * 0 + lbl(400, 570, 'energy leaves as a small spark'))
put(CE, 'term.9', rect(150, 140, 500, 300, '#fff', 10) + rect(155, 230, 238, 205, '#cfe9fa', 2, 'style="stroke:none"') + rect(407, 230, 238, 205, '#e6e0c8', 2, 'style="stroke:none"') + dots(14, 420, 250, 630, 420, 5, '#fff', 4).replace('class="o"', 'class="o" style="stroke-width:1.5"')
    + thin(400, 130, 400, 440, '#d9772a', 7).replace('stroke-linecap="round"', 'stroke-dasharray="14 6"') + ''.join(ar(340, 280 + 55 * k, 460, 280 + 55 * k, '#2f7fc0', 6, 20) for k in range(3))
    + lbl(270, 480, 'plain water') + lbl(530, 480, 'salty water') + T(400, 90, 'osmosis', 't') + lbl(400, 560, 'water crosses, towards the salty side') + lbl(400, 128, '').replace('s', 's'))
put(CE, 'term.10', circ(400, 300, 250, '#e3f4fb') + el(290, 220, 90, 56, '#cfe9c0', -15) + path('M230,200 q20,-30 50,-10 M300,240 q30,10 50,-10', 'none', 3, '#8bbf5a') + circ(280, 215, 14, '#8bbf5a')
    + el(500, 260, 100, 46, '#f9d7a0', 20) + ''.join(thin(430 + 22 * k, 240 + 8 * k, 424 + 22 * k, 218 + 8 * k, INK, 2) for k in range(6)) + ''.join(thin(450 + 22 * k, 305 + 8 * k, 456 + 22 * k, 322 + 8 * k, INK, 2) for k in range(6)) + circ(480, 270, 10, '#d9c4f2')
    + el(350, 410, 70, 26, '#6cbf4a', -10) + wl(sine(420, 396, 50, 8, 30), '#3b7a2c', 4) + circ(330, 410, 8, '#e8593b') + lbl(290, 330, 'amoeba') + lbl(590, 388, 'paramecium') + lbl(350, 470, 'euglena'))
put(CE, 'term.11', el(400, 300, 300, 150, '#9bd36b') + el(400, 300, 275, 125, '#c9e8a8') + path('M300,300 q20,-60 60,-40 q40,30 20,60 q-30,50 -70,20 q-30,-10 -10,-40Z', 'none', 6, '#7a5ab0') * 0 + path('M330,290 q10,-40 50,-30 q40,10 30,50 q-20,40 -60,20 q-25,-10 -20,-40Z', 'none', 6, '#7a5ab0')
    + T(400, 490, 'loop of DNA', 's') * 0 + ar(560, 150, 460, 250, INK, 3, 12) * 0 + lbl(400, 470, 'a loop of DNA bracketed below') * 0
    + path('M310,365 Q370,390 430,365', 'none', 4) + lbl(370, 425, 'loop of DNA, lying loose') + title('bacterium: no round nucleus') + lbl(400, 560, 'no nucleus; DNA floats in the cytoplasm'))
put(CE, 'term.12', path('M150,330 Q130,200 280,190 Q420,150 500,230 Q640,260 600,380 Q560,470 420,450 Q250,470 150,330Z', '#cfe9f4') + circ(380, 320, 40, '#d9c4f2')
    + path('M500,230 Q570,140 650,190 Q690,230 640,270 Q590,300 560,250', '#cfe9f4', 5) + circ(620, 225, 32, '#6cbf4a') + path('M300,440 Q270,500 310,525 Q350,525 360,450', '#cfe9f4', 4) + lbl(620, 130, 'food: a small green cell') + lbl(300, 560, 'a new arm forming') + lbl(280, 150, 'amoeba, no fixed shape') + ar(630, 280, 600, 270, INK, 1, 1) * 0)
put(CE, 'term.15', rect(60, 460, 680, 56, '#f6c744', 6) + ''.join(thin(80 + 20 * k, 460, 80 + 20 * k, 486 if k % 5 else 500, INK, 3) for k in range(33)) + T(120, 556, '0', 's') + T(420, 556, '1 millimetre', 's')
    + thin(300, 460, 265, 368, INK, 2) + thin(340, 460, 555, 347, INK, 2) + circ(400, 220, 190, '#fff') + ''.join(circ(250 + 50 * k, 230, 24, '#e23b3b') + circ(250 + 50 * k, 230, 8, '#b82020') for k in range(7)) + '<circle cx="400" cy="220" r="190" fill="none" class="o"/>'
    + T(400, 340, 'one red blood cell: about 7 micrometres', 's') + lbl(400, 80, 'magnified: cells in a row'))
# roots
put(CE, 'roots.0', ''.join(circ(50 + 62 * k, 300 + (k % 2) * 18, 12 + 5 * k, '#fbe3c0') for k in range(4)).replace('class="o"', 'class="o" style="opacity:.45"') + membrane_cell(540, 300, 190, 170, '#fff0c8', '#4aa3df', 8) + circ(530, 290, 50, '#d9c4f2')
    + ''.join(ar(*a, INK, 4, 14) for a in ((290, 190, 365, 225), (290, 300, 360, 300), (290, 410, 365, 380))) + ''.join(ar(*a, INK, 4, 14) for a in ((700, 230, 770, 200), (710, 330, 780, 340))) + T(255, 180, 'water', 's') + T(255, 290, 'air', 's') + T(255, 440, 'food', 's') + T(700, 400, 'and out again', 's')
    + lbl(140, 380, 'earlier cells') + lbl(540, 540, 'one cell, a thin bright skin') + title('Things cross the skin both ways'))
# story.2 seedlings
def tum_s(x, y, col, plant):
    b = f'<path class="o" d="M{x},{y} L{x+150},{y} L{x+130},{y+190} L{x+20},{y+190}Z" fill="{STEEL}"/>' + f'<path d="M{x+8},{y+80} L{x+142},{y+80} L{x+128},{y+184} L{x+22},{y+184}Z" fill="{col}"/>'
    return b + plant
good = path('M280,330 Q285,230 280,170', 'none', 8, '#4a8c3c') + el(250, 190, 40, 14, '#6cbf4a', -35) + el(310, 190, 40, 14, '#6cbf4a', 35) + el(280, 150, 38, 14, '#6cbf4a', -85).replace('rx="38" ry="14"', 'rx="22" ry="14"')
bad = path('M560,330 Q590,260 640,300', 'none', 8, '#9aa84a') + path('M640,300 q30,40 8,70', 'none', 8, '#9aa84a') * 0 + ''.join(path(f'M{x},{y} q-10,40 -4,60', 'none', 10, '#9aa84a') for x, y in ((600, 290),)) * 0 + el(655, 330, 34, 8, '#9aa84a', 60) + el(590, 290, 30, 8, '#9aa84a', -70)
put(CE, 'story.2', rect(0, 470, 800, 130, '#e0d2b0', 0) + rect(40, 40, 720, 420, '#cfe8f7', 10) + thin(400, 40, 400, 460, INK, 6) + sun(110, 120, 32) + rect(40, 440, 720, 30, BROWN, 4)
    + tum_s(210, 250, '#bfe3f5', good) + tum_s(540, 250, '#e8e8f0', bad) + T(285, 520, 'plain water: firm leaves', 's') + T(615, 520, 'salty water: drooping', 's') + title('') )


# ================= inside a cell =================
IC = 'sci.what-is-life.inside-a-cell.L4'
def lead(lx, ly, tx, ty, s, anchor='middle'): return thin(lx, ly, tx, ty, INK, 2.5) + T(lx, ly + (-8 if ly < ty else 26), s, 's', anchor)
def ladder2(x0, y0, L, amp, wl_, hl=None, seed=3, w=8, hlc='#f28c28'):
    rnd = random.Random(seed); b = ''
    for t in range(0, int(L) + 1, 12):
        a = amp * math.sin(2 * math.pi * t / wl_)
        if abs(a) < 8: continue
        c = hlc if hl and hl[0] <= t <= hl[1] else rnd.choice(RUNG)
        b += f'<line x1="{x0+t}" y1="{y0+a:.0f}" x2="{x0+t}" y2="{y0-a:.0f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    return b + wl([(x0 + t, y0 + amp * math.sin(2 * math.pi * t / wl_)) for t in range(0, int(L) + 1, 4)], INK, 5) + wl([(x0 + t, y0 - amp * math.sin(2 * math.pi * t / wl_)) for t in range(0, int(L) + 1, 4)], '#6a6f9a', 5)
def nuc2(x, y, r, f='#d9c4f2'):
    b = circ(x, y, r, f) + f'<circle cx="{x}" cy="{y}" r="{r-r*.1:.0f}" fill="none" stroke="{INK}" stroke-width="3"/>'
    for a in (20, 75, 130, 200, 260, 320):
        px, py = pol(x, y, r * .96, a); b += circ(round(px), round(py), round(r * .075), '#fff6e0')
    return b
put(IC, 'term.0', title('organelles') + membrane_cell(400, 320, 210, 190, '#fff0c8', '#f28c28', 6) + circ(325, 255, 58, '#d9c4f2') + mito_folds(485, 255, .85, -20) + golgi(315, 385, .5) + chloro(490, 390, .75, 15) + circ(405, 325, 24, '#bfe3f5')
    + lead(90, 110, 290, 240, 'nucleus', 'start') + lead(690, 110, 520, 235, 'mitochondrion', 'end') + lead(90, 540, 280, 395, 'Golgi body', 'start') + lead(700, 545, 540, 400, 'chloroplast', 'end') + thin(400, 560, 405, 348, INK, 2.5) + T(400, 590, 'small bag', 's'))
put(IC, 'term.1', nuc2(400, 310, 215) + ''.join(path(f'M{270+k*45},{200+(k%2)*30} q35,50 -10,110 q-25,40 10,90', 'none', 6, '#7a5ab0') for k in range(6)) + title('')
    + lead(130, 60, 340, 160, 'nucleus', 'start').replace('y="52"', 'y="52"') + ar(700, 90, 570, 140, INK, 3, 12) * 0 + T(690, 70, 'pore', 's') + ar(660, 85, 492, 124, INK, 3, 12) + lbl(400, 570, 'a nuclear pore, one of many'))
tang = ''.join(path(f'M{x-50+k*14},{y-50} q{(-1)**k*40},30 0,60 q{(-1)**k*-40},30 0,50', 'none', 5, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648'][k % 4]) for k in range(8) for x, y in [(160, 300)])
put(IC, 'term.2', nuc2(160, 300, 110, '#e2d0f5') + tang + ar(290, 300, 340, 300, INK, 5, 16) + ladder2(360, 300, 400, 60, 140, None, 7, 12) + T(560, 410, 'DNA', 't') + lbl(160, 450, 'tiny nucleus') + lbl(400, 520, 'the long ladder is folded up to fit in the nucleus') + title('DNA, folded away'))
put(IC, 'term.3', ladder2(50, 300, 700, 70, 200, (250, 430), 4, 10) + path('M250,400 Q250,425 340,425 Q430,425 430,400', 'none', 5, '#f28c28') + ar(340, 500, 340, 436, INK, 4, 14) * 0 + T(340, 490, 'gene', 't') + lbl(400, 570, 'a gene: one stretch of the ladder with a job') + title('DNA'))
bt = [(400 + 270 * math.sin(3 * t / 10 + 0.4), 300 + 170 * math.sin(2 * t / 10 + 1)) for t in range(0, 62)]
beads = ''.join(circ(round(x), round(y), 15, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#b48ae0'][k % 5]) for k, (x, y) in enumerate(bt[::2]))
put(IC, 'term.4', wl(bt, INK, 6) + beads + title('protein') + lbl(400, 570, 'beads: the building blocks, folded into a shape'))
mrna = [(284 + 3.5 * i, 268 + 32 * i / 114 + 12 * math.sin(i / 3)) for i in range(0, 114)]
put(IC, 'term.5', nuc2(160, 300, 130, '#e2d0f5') + wl(mrna, RED, 6) + ribosome(680, 300, 1.7, 0) + T(380, 240, 'messenger RNA', 't') + lbl(160, 470, 'nucleus') + lbl(680, 410, 'ribosome') + lbl(450, 520, 'a copy of one gene travels out through a pore') + ar(450, 250, 400, 290, INK, 1, 1) * 0)
chain = [(430 + 14 * k, 230 - 12 * k + (6 if k % 2 else -6)) for k in range(0, 7)]
put(IC, 'term.6', wl([(80, 360), (720, 360)], RED, 7) + el(400, 300, 130, 56, '#e8593b') + el(400, 395, 100, 40, '#ef8fa6') + el(400, 345, 8, 26, '#e8593b', 0)
    + wl([(400, 250), (430, 200), (480, 180), (530, 140)], INK, 5) + ''.join(circ(*c, 15, col) for c, col in zip([(400, 250), (428, 205), (466, 182), (505, 160), (545, 135), (590, 110), (630, 100)], ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#b48ae0', '#e8593b', '#4aa3df']))
    + lbl(620, 340, 'ribosome reads the strand').replace('x="620"', 'x="560"') * 0 + lbl(640, 420, 'ribosome: two parts') + lbl(150, 395, 'RNA strand') + lbl(560, 250, 'a protein chain grows') + title('Reading a strand, building a protein'))
put(IC, 'term.7', mito_folds(400, 300, 3.4) + ''.join(ar(*a, INK, 5, 18) for a in ((60, 250, 200, 280), (60, 350, 200, 320))) + T(110, 225, 'food', 's') + T(110, 395, 'oxygen', 's') + lbl(400, 560, 'mitochondrion: smooth outer skin, folded inner wall') + title(''))
musc = rect(430, 240, 330, 120, '#e8593b', 14) + ''.join(thin(460 + 32 * k, 244, 460 + 32 * k, 356, '#b82020', 5) for k in range(10))
put(IC, 'term.8', mito_folds(150, 300, 1.3) + musc + tiny_atp(400, 300, 1.2) + ar(335, 300, 380, 300, INK, 1, 1) * 0 + spark(420, 255, .8) + ar(460, 400, 560, 400, INK, 4, 14) * 0 + lbl(150, 400, 'mitochondrion') + lbl(595, 410, 'muscle thread') + lbl(400, 560, 'ATP carries energy to where it is used') + title('') + ar(230, 300, 330, 300, INK, 4, 14) + ar(470, 300, 520, 300, INK, 4, 14))
put(IC, 'term.9', mito_folds(380, 300, 1.7) + ''.join(ar(*a, INK, 5, 16) for a in ((60, 240, 240, 280), (60, 360, 240, 320))) + T(110, 215, 'sugar', 's') + T(110, 400, 'oxygen', 's')
    + ''.join(ar(*a, INK, 5, 16) for a in ((520, 250, 660, 190), (520, 300, 680, 300), (520, 350, 650, 420))) + T(700, 160, 'carbon dioxide', 's') * 0 + T(690, 180, 'carbon dioxide', 's').replace('x="690"', 'x="680"') + T(740, 280, 'water', 's') + spark(700, 430, 1.0) + T(700, 480, 'energy packets', 's') + title('cell respiration'))
put(IC, 'term.10', chloro(400, 330, 3.4) + ''.join(thin(130 + 40 * k, 60 + 20 * k, 90 + 40 * k, 140 + 20 * k, '#f2a516', 5) for k in range(0)) + sun(120, 90, 32) + ar(180, 120, 280, 210, '#f2a516', 8, 24) + lbl(400, 570, 'chloroplast: stacks of flat green discs') + title(''))
put(IC, 'term.11', golgi(330, 300, 2.0) + ''.join(vesicle(x, y, r) + '' for x, y, r in ((580, 240, 20), (630, 300, 16), (600, 360, 22), (680, 250, 14))) + ar(530, 300, 560, 300, INK, 1, 1) * 0 + ar(450, 250, 540, 240, INK, 3, 10) + ar(460, 330, 560, 350, INK, 3, 10) + lbl(300, 500, 'Golgi body') + lbl(620, 430, 'small bubbles carry things away') + title(''))
frag = ''.join(poly([(x, y), (x + 20, y + 6), (x + 14, y + 22), (x - 4, y + 16)], '#8bbf5a') for x, y in ((330, 250), (400, 330), (460, 260), (360, 380), (430, 420), (480, 340)))
put(IC, 'term.12', circ(400, 300, 190, '#e8d9f4') + frag + germ(300, 320, .9, -30) + lbl(400, 540, 'lysosome: a bag that breaks down a germ') + lbl(600, 120, 'germ, in pieces') + ar(570, 135, 470, 255, INK, 3, 12) + title(''))
put(IC, 'term.13', rect(80, 80, 640, 420, '#6cbf4a', 22) + rect(100, 100, 600, 380, '#fff0c8', 14) + path('M180,300 Q180,160 400,150 Q620,160 620,300 Q620,430 400,440 Q180,430 180,300Z', '#f6b4b4') + circ(140, 140, 24, '#d9c4f2') + mito(660, 440, .35) + chloro(130, 430, .3)
    + T(400, 300, 'vacuole', 't') + lbl(400, 560, 'the big vacuole squeezes the other rooms to the sides') + lbl(140, 192, 'nucleus').replace('x="140"', 'x="160"'))
put(IC, 'term.14', xchrom(220, 320, 3.2) + path('M270,225 Q330,160 400,230 T520,260', 'none', 6, '#7a5ab0') + ladder2(450, 330, 300, 40, 120, None, 8, 9) * 0 + T(210, 520, 'chromosome', 't') + ar(450, 180, 380, 215, INK, 3, 12) * 0 + T(520, 160, 'DNA unwinding', 's') + ladder2(440, 250, 300, 28, 110, None, 9, 8) + ar(600, 190, 560, 215, INK, 1, 1) * 0 + lbl(220, 570, 'each X holds one very long DNA thread') * 0)
bact = el(400, 290, 110, 52, '#bde0a0') + el(400, 290, 96, 40, '#d7efbf') + wl([(340, 290), (370, 270), (400, 300), (430, 275), (460, 290)], '#7a5ab0', 4)
put(IC, 'term.15', membrane_cell(400, 300, 300, 230, '#fff0c8', '#f28c28', 6) + circ(240, 260, 44, '#d9c4f2') + bact + lead(110, 540, 170, 400, 'big cell', 'start') + lead(620, 540, 480, 325, 'bacterium, inside', 'middle') + title('endosymbiosis') + lbl(590, 100, 'two skins, two kinds of life') * 0)


# ================= shared small things =================
def rod(x, y, s=1, f='#9bd36b', tail=True, rot=0):
    b = (wl(sine(-170, 0, 80, 9, 36) + [(-98, 0)], '#3b7a2c', 4) if tail else '') + el(0, 0, 100, 44, f) + circ(-30, -6, 5, '#3b7a2c').replace('class="o"', 'class="o" style="stroke-width:0"') + circ(30, 8, 5, '#3b7a2c').replace('class="o"', 'class="o" style="stroke-width:0"')
    return g(b, x, y, s, rot)
def duck(x, y, s=1): return g(el(0, 0, 34, 24, '#ffd84a') + circ(26, -26, 18, '#ffd84a') + poly([(42, -26), (58, -22), (42, -16)], ORG) + dot(30, -30, 3) + path('M-34,-6 q-16,-10 -14,-24', 'none', 4), x, y, s)
def rabbit(x, y, s=1): return g(el(0, 10, 44, 32, '#a9794a') + circ(38, -14, 22, '#a9794a') + el(30, -52, 8, 26, '#a9794a', -10) + el(46, -52, 8, 26, '#a9794a', 10) + circ(-44, 8, 12, '#fff') + dot(46, -18, 3), x, y, s)
def crow(x, y, s=1): return g(el(0, 0, 40, 24, '#2b2d3a', -10) + circ(34, -18, 16, '#2b2d3a') + poly([(48, -20), (70, -14), (48, -10)], '#e8a43b') + dot(38, -22, 3, '#fff') + poly([(-36, 4), (-72, 20), (-60, -6)], '#2b2d3a') + thin(-4, 22, -4, 40, '#c9985a', 4) + thin(10, 22, 10, 40, '#c9985a', 4), x, y, s)
SOL = 'sci.what-is-life.signs-of-life.L4'
neem = rect(155, 280, 30, 160, '#8a5a2b', 4) + ''.join(circ(x, y, r, '#5fae4a') for x, y, r in ((170, 230, 58), (120, 270, 46), (225, 270, 46), (170, 180, 44)))
bowl = f'<path class="o" d="M540,380 Q640,380 740,380 Q730,480 640,490 Q550,480 540,380Z" fill="#fff"/>' + el(640, 380, 100, 20, '#fff7e0')
put(SOL, 'term.0', ground(440, '#d9c9a3') + neem + rect(290, 370, 230, 70, '#c9c0b0', 4) + crow(400, 340, 1.1) + bowl
    + T(170, 495, 'neem tree', 's') + T(170, 525, 'alive', 't') + T(400, 495, 'crow', 's') + T(400, 525, 'alive', 't') + T(640, 515, 'curd (its bacteria)', 's') + T(640, 548, 'alive', 't') + title('Living things'))
put(SOL, 'term.2', ''.join(duck(44 + 89 * k, 330, .75) for k in range(9) if k != 4) + rabbit(402, 330, 1.0) + f'<circle cx="400" cy="330" r="56" fill="none" stroke="{RED}" stroke-width="7"/>'
    + T(400, 470, 'exception', 't') + ar(400, 440, 400, 410, INK, 1, 1) * 0 + title('A row of rubber ducks, and one rabbit') + lbl(400, 540, 'only the rabbit is alive'))
put(SOL, 'term.5', circ(400, 300, 190, '#bf2b57').replace('class="o"', 'class="o" style="stroke:#f28c28;stroke-width:14"') + circ(400, 300, 172, '#e8678c') + ''.join(dot(300 + 40 * (k % 5) + (k * 7) % 20, 230 + 40 * (k // 5) + (k * 11) % 15, 9, '#8a1a3a') for k in range(15)) + path('M720,160 L610,215', 'none', 5, INK, 'marker-end="url(#a)"') * 0
    + ar(720, 90, 562, 186, INK, 5, 18) + ar(562, 186, 700, 150, INK, 5, 18) + T(690, 64, 'bounces off', 's') + lbl(400, 560, 'cell membrane: the bright skin keeps the red inside') + T(400, 40, 'beetroot cell', 't') + lbl(140, 115, 'cell wall').replace('x="140"', 'x="150"') * 0)
def cube(x, y, s, f='#fff'): return poly([(x, y), (x + s, y - s * .5), (x + 2 * s, y), (x + s, y + s * .5)], '#fff') + poly([(x, y), (x + s, y + s * .5), (x + s, y + 1.5 * s), (x, y + s)], '#d8dbe6') + poly([(x + s, y + s * .5), (x + 2 * s, y), (x + 2 * s, y + s), (x + s, y + 1.5 * s)], '#b9bfd4')
saltc = ''.join(cube(60 + 60 * c + 30 * r, 160 + 30 * r - 0 * c + 60 * 0, 30) for r in range(3, -1, -1) for c in range(3)) if False else ''.join(cube(60 + 60 * c, 190 + 62 * r, 30) for r in range(4) for c in range(4))
crystals = ''.join(poly([(x, y), (x + 22, y - 34), (x + 46, y - 4), (x + 30, y + 30), (x + 4, y + 26)], '#f4e0a8') for x, y in ((560, 290), (610, 330), (570, 380), (620, 260), (540, 330), (650, 390), (600, 200), (560, 450)))
put(SOL, 'term.8', saltc + thin(620, 90, 620, 200, INK, 4) + crystals + T(180, 500, 'salt grains, enlarged', 's') + T(600, 530, 'mishri on a thread', 's') + T(400, 50, 'crystals', 't') + lbl(180, 140, 'tiny cubes in a neat pattern') + lbl(600, 150, ''))
moong = ''.join(el(300 + 28 * (k % 5) + (k * 9) % 12, 420 + 18 * (k // 5) + (k % 3) * 4, 15, 10, '#6cbf4a', (k * 40) % 90) for k in range(10))
put(SOL, 'term.9', rect(240, 280, 240, 260, '#e9f6fc', 24) + rect(230, 240, 260, 50, '#8f8f98', 10) + ''.join(thin(250 + 20 * k, 246, 250 + 20 * k, 286, '#6a707c', 3) for k in range(12)) + moong
    + drop(360, 150, 1.6) + ar(360, 185, 360, 235, INK, 4, 14) + T(560, 320, 'z z z', 't') + T(560, 360, 'dormant', 't') + T(620, 410, 'alive, but', 's') + T(620, 436, 'waiting', 's') + lbl(360, 580, 'moong seeds in a jar'))
put(SOL, 'term.10', rect(120, 60, 270, 490, '#f4f6fa', 22) + rect(150, 90, 210, 430, '#e3eef9', 8) + thin(150, 300, 360, 300, INK, 4) + poly([(390, 60), (560, 100), (560, 500), (390, 550)], '#dfe5ef') + thermo(240, 105, 90, .35, BLUE) + circ(300, 400, 38, '#fff') + f'<line class="o" x1="300" y1="400" x2="318" y2="378" style="stroke-width:5"/>' + circ(300, 400, 5, RED)
    + ''.join(ar(x, 330, x, 360, '#4aa3df', 4, 11) for x in (200, 240)) + T(440, 340, 'thermostat', 's') * 0 + lbl(300, 470, 'thermostat') + lbl(250, 280, 'thermometer') + T(640, 300, 'keeps cool', 's') + T(640, 330, 'on its own', 's'))
virus = ''.join(thin(*[round(v) for v in pol(0, 0, 36, a)], *[round(v) for v in pol(0, 0, 54, a)], INK, 4) + circ(*[round(v) for v in pol(0, 0, 58, a)], 6, '#e8593b') for a in range(0, 360, 30)) + circ(0, 0, 38, '#f6c744')
put(SOL, 'term.11', cellb(520, 320, 220, 200, '#fbd9a8', '#d9c4f2', 54) + sc(virus, 160, 200, 1) + ar(230, 215, 340, 270, INK, 5, 18) + lbl(160, 300, 'virus (small)') + lbl(520, 560, 'cell') + title('A virus enters a cell'))
gens = [(4, 1), (6, 2), (8, 4), (10, 7)]
gb = ''
for r, (n, d) in enumerate(gens):
    y = 120 + 130 * r
    for k in range(n):
        x = 400 + (k - (n - 1) / 2) * 62; col = '#3b4a6b' if k < d else '#9bd36b'
        gb += el(round(x), y, 24, 14, col, (k * 37) % 40 - 20)
    gb += T(80, y + 8, f'{r+1}', 't')
put(SOL, 'term.12', gb + ar(740, 100, 740, 480, INK, 4, 14) + T(710, 560, 'generations', 't') + lbl(210, 575, 'dark: a useful difference').replace('x="210"', 'x="200"') + title('') )
robot = rect(520, 200, 120, 100, STEEL, 14) + circ(550, 245, 12, '#fff') + circ(610, 245, 12, '#fff') + rect(540, 300, 80, 110, STEEL, 8) + rect(470, 310, 60, 18, STEEL, 6) + rect(630, 310, 60, 18, STEEL, 6) + thin(580, 200, 580, 170) + circ(580, 165, 8, RED) + rect(520, 420, 40, 80, STEEL, 6) + rect(600, 420, 40, 80, STEEL, 6)
spanner = path('M690,340 L740,400', 'none', 12, '#8f8f98') + circ(683, 332, 18, '#8f8f98')
put(SOL, 'term.13', rect(60, 400, 250, 20, BROWN, 4) + rect(90, 420, 20, 100, BROWN, 3) + rect(260, 420, 20, 100, BROWN, 3) + rod(200, 366, .5, '#9bd36b', False) + sc(drop(0, 0, 1.0, '#fff'), 90, 380) + rect(130, 405, 0, 0, '#fff') + T(185, 470, 'a drop of', 's') + T(185, 496, 'milk sugar', 's')
    + robot + rect(450, 480, 70, 40, '#c9785a', 6) + spanner + lbl(200, 570, 'bacterium') + lbl(580, 570, 'robot') + T(400, 50, 'both can be busy; only one is alive', 't').replace('class="t"', 'class="t" style="font-size:22px"'))
put(SOL, 'term.16', rect(340, 330, 120, 210, '#fff3d6', 10) + thin(400, 330, 400, 295, INK, 5) + el(400, 245, 30, 56, '#ffd23a') + el(400, 255, 15, 32, '#fff3a8') + ''.join(ar(x, y, x2, y2, '#4aa3df', 4, 12) for x, y, x2, y2 in ((230, 470, 345, 380), (570, 470, 455, 380))) * 0
    + ar(250, 330, 360, 265, '#4aa3df', 5, 14) + ar(550, 330, 440, 265, '#4aa3df', 5, 14) + T(150, 330, 'air', 's') + T(650, 330, 'air', 's') + ar(400, 190, 400, 100, RED, 5, 14) + ar(350, 210, 270, 150, ORG, 5, 14) + ar(450, 210, 530, 150, ORG, 5, 14) + T(400, 75, 'heat and light', 's') + T(400, 575, 'combustion: wax gas burns with air', 's'))


# ================= consciousness / other minds shared =================
def nervec(x, y, s=1, sparkx=None):
    b = ''.join(path(f'M0,0 Q{-30*k},{-20*k} {-70-10*k},{-50*k+10}', 'none', 5, '#7a5ab0') for k in (1, 2)) + ''.join(path(f'M0,0 Q{-30},{20*k} {-80},{50*k+10}', 'none', 5, '#7a5ab0') for k in (1, 2))
    b += wl([(0, 0), (150, 6), (300, -4), (440, 4)], '#7a5ab0', 6) + circ(0, 0, 36, '#e2d0f5') + circ(0, 0, 14, '#7a5ab0')
    if sparkx is not None: b += spark(sparkx, 0, 1.1)
    return sc(b, x, y, s)
def goat(x, y, s=1):
    b = ''.join(rect(lx, 40, 14, 60, '#e9d9c0', 3) for lx in (-70, -40, 40, 70)) + rect(-44, 60, 22, 34, '#fff', 4) + thin(-44, 70, -22, 70, '#9aa3b0', 2) + thin(-44, 80, -22, 80, '#9aa3b0', 2)
    b += el(0, 10, 90, 48, '#e9d9c0') + path('M80,-10 L130,-60 L150,-10 L120,30Z', '#e9d9c0') + circ(132, -28, 26, '#e9d9c0') + path('M118,-48 Q108,-80 124,-86', 'none', 6) + el(150, -26, 12, 8, '#d9c4a0') + path('M130,-3 Q135,25 125,28', 'none', 5) + dot(138, -36, 3.5) + path('M126,-12 q8,8 16,0', 'none', 2.5)
    return sc(b, x, y, s)
def mango(x, y, s=1): return g(el(0, 0, 36, 44, '#f6c744', 15) + path('M-6,-42 Q0,-56 10,-52', '#5fae4a', 3), x, y, s)
def phone(x, y, w=240, h=440, scr='#fff6e0'): return rect(x, y, w, h, '#2a2f45', 30) + rect(x + 14, y + 44, w - 28, h - 88, scr, 8)
CO = 'sci.what-is-real.consciousness.L4'
leafp = path('M580,470 Q560,380 590,300', 'none', 10, '#4a8c3c') + el(555, 290, 50, 20, '#6cbf4a', -50) + el(625, 300, 50, 20, '#6cbf4a', 40) + rect(540, 470, 80, 70, '#c9785a', 6)
put(CO, 'term.6', phone(70, 60, 220, 380) + circ(180, 85, 7, INK) + ar(60, 40, 165, 80, '#f2a516', 7, 20) + T(180, 490, 'sensor', 't') + T(180, 520, 'in the phone', 's')
    + leafp + ar(720, 190, 640, 250, '#f2a516', 7, 20) + T(580, 580, 'sensor', 't') + T(580, 560, 'in the leaf', 's') * 0)
cone = lambda x, y, c: path(f'M{x-14},{y} L{x+14},{y} L{x+7},{y+60} L{x-7},{y+60}Z', c, 3.5)
put(CO, 'term.10', el(200, 300, 180, 120, '#fff') + circ(200, 300, 80, '#7a5a3a') + circ(200, 300, 38, INK) + circ(185, 285, 10, '#fff').replace('class="o"', 'class="o" style="stroke-width:0"') + thin(300, 330, 460, 420, INK, 2) + thin(300, 270, 460, 150, INK, 2) + circ(580, 290, 190, '#fde6e6') + '<circle cx="580" cy="290" r="190" fill="none" class="o"/>'
    + ''.join(cone(x, 330, c) + f'<line x1="{x}" y1="140" x2="{x}" y2="328" stroke="{c}" stroke-width="5"/>' for x, c in ((480, RED), (580, GREEN), (680, BLUE))) + T(580, 525, 'red, green, blue sensors', 's') + title('colour vision') + lbl(200, 480, 'the eye') + lbl(580, 72, 'back of the eye'))
put(CO, 'term.16', circ(300, 300, 215, '#c9ced8') + circ(300, 300, 160, '#fff6e0') + sc(brain('#e3b97a'), 300, 280, .95) + el(250, 250, 30, 22, '#ff8a1e') + rect(560, 190, 190, 140, '#2a2f45', 12) + rect(574, 204, 162, 112, '#14183a', 6) + el(655, 260, 40, 28, '#ff8a1e')
    + lbl(655, 360, 'screen') + T(300, 575, 'busy part, in orange', 's') + title('brain scanner'))
put(CO, 'term.17', rect(0, 460, 800, 140, '#bcd9a0', 0) + goat(330, 330, 1.45) + rect(318, 40, 24, 110, '#e9f6fc', 8) + rect(314, 150, 32, 18, STEEL, 4) + drop(330, 205, .8) + lbl(430, 110, 'pain relief') + lbl(330, 560, 'sentience: she feels, and is calm') + title(''))
put(CO, 'term.19', sc(brain('#e3b97a'), 190, 270, 1.05) + ar(350, 270, 520, 270, INK, 6, 22) + T(440, 210, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"') * 0 + T(440, 250, '?', 't') + path('M620,420 Q620,330 640,290', 'none', 8, '#4a8c3c') + ''.join(el(640 + 40 * math.cos(a), 270 + 40 * math.sin(a), 34, 18, '#e8593b', a * 57) for a in [k * math.pi / 3 for k in range(6)]) + circ(640, 270, 20, YEL) + lbl(190, 440, 'brain') + lbl(640, 480, 'red flower') + title('how does a brain see red?'))
stomach = path('M0,-40 Q60,-60 90,-10 Q120,60 40,90 Q-30,110 -60,60 Q-80,0 -30,-20 Q-20,-30 0,-40Z', '#f4a6a0') + path('M-10,-40 Q-30,-90 -50,-100', 'none', 14, '#f4a6a0')
put(CO, 'term.20', sc(brain('#e3b97a'), 200, 250, 1.0) + sc(stomach, 580, 260, 1.4) + lbl(200, 460, 'brain: thinks and decides') + lbl(580, 460, 'stomach: digests food') + title('Each has its own job'))
put(CO, 'term.24', rect(0, 0, 800, 600, '#cfe8c0', 0) + path('M-20,200 Q250,150 380,300 T820,380 L820,560 Q560,580 340,470 T-20,380Z', '#4aa3df') + path('M-20,280 Q250,230 380,370 T820,450 L820,470 Q560,500 340,430 T-20,330Z', '#2f7fc0') * 0
    + ''.join(wl(sine(60 + 180 * k, 270 + 40 * k, 100, 4, 30), '#bfe3f5', 3) for k in range(3)) + path('M690,150 q-4,-80 4,-120', 'none', 14, '#8a5a2b') + ''.join(path(f'M694,40 q{dx},-30 {dx*1.8:.0f},0', 'none', 5, '#2f8a3a') for dx in (-50, -25, 25, 50))
    + rect(120, 120, 150, 70, '#fff', 6) + T(195, 150, 'this year', 's') + T(195, 178, 'Kaveri', 's') + thin(150, 190, 150, 270, INK, 5) + rect(450, 470, 160, 70, '#fff', 6) + T(530, 500, 'next year', 's') + T(530, 528, 'Kaveri', 's') + thin(470, 470, 470, 440, INK, 5) * 0 + title('') + lbl(400, 580, 'different water, same river'))
planks = ''.join(rect(160 + 60 * k, 300 + 26 * j, 60, 26, '#e0b878' if (k + j) % 3 == 0 else '#6a4528', 2, 'style="stroke-width:2.5"') for k in range(8) for j in range(3))
put(CO, 'term.25', ground(480, '#c9b17a') + rect(0, 520, 800, 80, '#6aa6d8', 0) * 0 + path('M120,300 L680,300 L600,390 L190,390Z', '#6a4528') * 0 + path('M120,290 L680,290 Q640,400 600,400 L200,400Q150,390 120,290Z', '#6a4528') + ''.join(rect(150 + 70 * k, 300 + 30 * j, 70, 28, '#e0b878' if (k * 2 + j) % 3 == 0 else '#6a4528', 2, 'style="stroke-width:2.5"') for k in range(7) for j in range(3)) * 0
    + ''.join(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="3"/>' for x1, x2, y in ((140, 660, 320), (170, 640, 350), (195, 610, 378))) + ''.join(rect(x, 292, 56, 28, '#e0b878', 2) for x in (200, 360, 500)) + ''.join(rect(x, 322, 56, 28, '#e0b878', 2) for x in (270, 430)) + rect(240, 352, 56, 26, '#e0b878', 2)
    + thin(400, 290, 400, 90, INK, 6) + poly([(400, 100), (590, 250), (400, 250)], '#fff') + poly([(400, 130), (270, 260), (400, 260)], '#fff') + ''.join(rect(520 + 60 * k, 480 + 14 * k, 80, 14, '#e0b878', 2) for k in range(2)) + rect(660, 462, 80, 14, '#e0b878', 2)
    + path('M0,440 L800,440', 'none', 4) * 0 + lbl(400, 570, 'ship of Theseus: light planks are new, dark are old') + lbl(620, 450, 'new planks') + title('replace every plank: same ship?'))
put(CO, 'term.26', membrane_cell(380, 300, 290, 220, '#fff0c8', '#f28c28', 8) + circ(300, 260, 64, '#d9c4f2') + mito(470, 220, .6, -20) + mito(470, 370, .5, 20) + golgi(280, 410, .4) + vesicle(540, 300, 16, '#bfe3f5')
    + lead(120, 70, 290, 240, 'nucleus', 'start') + lead(700, 100, 640, 180, 'membrane', 'end') + T(620, 560, 'about 30 lakh crore cells in a body', 's') + title(''))
put(CO, 'term.27', nervec(150, 300, 1.2, 400) + T(150, 380, 'cell body', 's') + T(420, 360, 'long fibre', 's') + T(630, 250, 'spark of signal', 's') + T(110, 200, 'branches', 's') + title('nerve cell'))
gut = path('M80,230 Q250,80 420,200 Q600,300 720,150', 'none', 90, '#f4c3b0') + path('M80,230 Q250,80 420,200 Q600,300 720,150', 'none', 66, '#fbe1d4')
gb = ''.join(el(*pos, 26, 11, col, rot) for pos, col, rot in [((160, 195), '#7ab648', 20), ((230, 150), '#e8593b', -30), ((300, 130), '#4aa3df', 10), ((350, 175), '#f6c744', 50), ((420, 215), '#7ab648', -10), ((470, 235), '#b48ae0', 30), ((540, 255), '#e8593b', 10), ((610, 245), '#4aa3df', -40), ((650, 195), '#f6c744', 30), ((690, 160), '#7ab648', 0)])
put(CO, 'term.30', gut + gb + lbl(400, 450, 'gut bacteria: many kinds, living in the gut') + title('inside the gut') + lbl(400, 90, '').replace('s', 's'))
put(CO, 'term.31', membrane_cell(400, 300, 330, 240, '#fff0c8', '#f28c28', 6) + circ(250, 220, 50, '#d9c4f2') + ''.join(circ(x, y, 70, '#ffe98a').replace('class="o"', 'class="o" style="stroke-width:0;opacity:.6"') + mito_folds(x, y, .7, r) for x, y, r in ((470, 200, -20), (540, 380, 25), (280, 400, 10))) + ar(660, 100, 540, 180, INK, 3, 12) + lbl(660, 80, 'mitochondria') + lbl(400, 570, 'each one glows: it is making energy') + title(''))
put(CO, 'term.32', circ(400, 300, 0, 'none') + path('M395,300 Q395,130 260,130 Q110,160 100,300 Q110,430 260,460 Q395,470 395,300Z', '#f4b6c6') + path('M405,300 Q405,130 540,130 Q690,160 700,300 Q690,430 540,460 Q405,470 405,300Z', '#f4d6a0')
    + ''.join(path(d, 'none', 4, '#c46f8a') for d in ('M160,250 Q220,200 280,260 Q340,200 380,260', 'M140,360 Q220,310 290,380 Q340,330 385,390')) + ''.join(path(d, 'none', 4, '#c8985a') for d in ('M440,250 Q500,200 560,260 Q620,200 670,260', 'M420,390 Q500,330 570,390 Q620,340 680,380'))
    + ''.join(thin(396, 250 + 28 * k, 404, 250 + 28 * k + 3, INK, 5) for k in range(5)) * 0 + ''.join(thin(380, 240 + 30 * k, 420, 240 + 30 * k, '#7a5ab0', 4) for k in range(5)) + lbl(240, 520, 'left half') + lbl(560, 520, 'right half') + T(400, 580, 'split brain: few fibres across the gap', 's') + title('seen from above'))
calc = rect(80, 200, 150, 220, '#3a3f58', 14) + rect(95, 215, 120, 50, '#cfe9c0', 4) + T(155, 252, '2 + 3', 's') + ''.join(rect(98 + 34 * (k % 3), 285 + 34 * (k // 3), 28, 26, '#e8e8ee', 4) for k in range(9))
lap = rect(520, 230, 220, 140, '#3a3f58', 8) + rect(534, 244, 192, 112, '#bfe3f5', 4) + poly([(500, 380), (760, 380), (780, 410), (480, 410)], '#c9ced8') + T(630, 312, '5', 't')
put(CO, 'term.33', ground(430, '#d9c9a3') + calc + sc(robot, -215, -60) + lap + lbl(155, 480, 'calculator') + lbl(360, 520, 'robot') + lbl(630, 480, 'laptop') + title('Machines on a table'))


# ---- consciousness: molecules, atoms, forces ----
speck = path('M420,180 Q520,130 640,190 Q720,260 690,360 Q640,460 520,450 Q420,470 400,360 Q380,260 420,180Z', '#a98f6a') + ''.join(circ(480 + 40 * (k % 4) + (k * 7) % 15, 250 + 40 * (k // 4) + (k * 5) % 12, 4, '#7a6240') for k in range(12))
put(CO, 'term.34', mol_bonded(160, 290, 1.6) + speck + lbl(160, 420, 'water molecule') + lbl(560, 510, 'a speck of dust') + T(400, 570, 'the speck is made of countless tiny particles', 's') + title('Far bigger than a molecule'))
put(CO, 'term.35', circ(400, 300, 170, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:10 10;stroke-width:3"') + circ(390, 295, 24, RED) + circ(412, 310, 22, '#8f8f98') + circ(570, 300, 14, '#ffd23a') + T(400, 540, 'electron', 't') * 0 + lead(690, 120, 580, 290, 'electron', 'end') + lead(130, 460, 380, 320, 'centre of the atom', 'start') + ar(560, 255, 520, 228, INK, 3, 11) * 0 + title('one atom, one electron'))
grain = path('M240,120 Q380,60 470,130 Q560,200 520,300 Q460,380 330,360 Q200,350 190,230 Q180,160 240,120Z', '#b89a6a')
put(CO, 'term.36', grain + ''.join(circ(260 + 36 * (k % 6), 170 + 40 * (k // 6), 4, '#7a6240') for k in range(0, 24, 3)) + thin(500, 300, 540, 340, INK, 2) + thin(440, 380, 500, 400, INK, 2) + circ(600, 420, 150, '#fff') + ''.join(circ(535 + 24 * (k % 6), 355 + 24 * (k // 6) + (12 if k % 2 else 0), 9, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648'][k % 4]) for k in range(24)) + '<circle cx="600" cy="420" r="150" fill="none" class="o"/>' * 0 + lbl(300, 460, 'a grain of dust') + lbl(600, 525, 'particles') + title(''))
put(CO, 'term.37', ground(500, '#9bcf72') + path('M-20,140 Q250,110 520,150', 'none', 22, '#8a5a2b') + ''.join(leaf(x, y, 55, 20, r) for x, y, r in ((100, 120, -20), (230, 100, 10), (360, 120, -10), (470, 130, 25), (170, 170, 30))) + line([(500, 150), (500, 200)], 3) + mango(500, 310, 1.4) + ar(500, 370, 500, 480, '#e8593b', 9, 24) + T(620, 440, 'gravity', 't') + title('') + lbl(500, 560, 'the mango falls straight down') * 0)
put(CO, 'term.38', circ(400, 290, 220, '#2b2d3a') + circ(400, 290, 175, '#eaf6fc') + rect(280, 520, 240, 36, STEEL, 8) * 0 + ''.join(ar(*[round(v) for v in (pol(400, 290, 80, a) + pol(400, 290, 160, a))], INK, 5, 16) for a in range(0, 360, 45)) + lbl(400, 300, 'air') + lbl(400, 575, 'air pushes outwards on the rubber on every side') + T(400, 40, 'pressure', 't') * 0 + T(600, 90, 'tyre, cut open', 's') + T(130, 560, 'pressure', 't') * 0 + title('pressure'))
put(CO, 'term.41', '<defs><radialGradient id="cl"><stop offset="0" stop-color="#4aa3df" stop-opacity=".9"/><stop offset=".6" stop-color="#4aa3df" stop-opacity=".35"/><stop offset="1" stop-color="#4aa3df" stop-opacity="0"/></radialGradient></defs>' + circ(400, 300, 0, 'none').replace('<circle', '<circle style="display:none"') + '<circle cx="400" cy="300" r="230" fill="url(#cl)"/>'
    + circ(390, 295, 22, RED) + circ(412, 310, 20, '#8f8f98') + lead(120, 90, 385, 285, 'nucleus', 'start') + lead(690, 110, 560, 230, 'electron cloud', 'end') + T(400, 575, 'where the electron might be: a fuzzy cloud', 's') + title(''))
glove = path('M300,420 L300,300 Q250,290 255,240 L300,150 Q320,140 330,165 L340,260 L350,100 Q370,85 385,105 L395,250 L410,85 Q430,75 440,100 L445,255 L470,120 Q490,115 495,135 L490,290 Q530,300 520,340 L510,420Z', '#e8b7d0') + rect(290, 410, 230, 50, '#c97aa0', 6) + path('M360,360 Q400,380 440,360', 'none', 3)
brush = lambda x, y, rot: f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, 150, 14, '#c9985a', 4) + rect(150, -2, 28, 18, STEEL, 3) + path('M178,-2 L208,3 L208,11 L178,16Z', '#e7c9a0', 3) + '</g>'
put(CO, 'flow.e2', glove + sc('', 0, 0) + brush(570, 170, 20) + brush(570, 230, 20) + T(650, 120, 'two soft brushes', 's') + rect(60, 460, 190, 90, '#c85a3c', 6) + rect(70, 470, 170, 70, '#f4efe0', 3) + T(155, 515, 'book', 's')
    + circ(660, 380, 52, '#fff') + thin(660, 380, 660, 345, INK, 4) + thin(660, 380, 685, 392, INK, 4) + T(660, 450, 'timer', 's') + paper(560, 465, 110, 60, -3) + pencil(560, 555, -3) + T(380, 560, 'cotton-wool glove', 's') + T(400, 50, 'Glove hand test', 't'))
# ================= other minds =================
OM = 'sci.what-is-real.other-minds.L4'
score = rect(220, 90, 360, 400, '#fff', 8) + ''.join(thin(250, 150 + 50 * k, 550, 150 + 50 * k, '#9fb0c8', 2) + (T(280, 180 + 50 * k - 6, '✓', 't') if k % 3 else T(280, 180 + 50 * k - 6, '✗', 't')) for k in range(6)) + T(400, 125, 'signs of mind', 's') + thin(250, 455, 550, 455, INK, 3) + T(400, 482, 'total: 4 of 6', 's')
put(OM, 'term.8', score + circ(560, 330, 46, 'none').replace('fill="none"', 'fill="#fff" fill-opacity=".35"') + thin(594, 364, 640, 410, INK, 10) + lbl(400, 560, 'evidence') + title(''))
scan = path('M120,330 A130,130 0 1 1 380,330 A130,130 0 1 1 120,330Z M180,330 A70,70 0 1 0 320,330 A70,70 0 1 0 180,330Z', '#c9ced8', 4, None, 'fill-rule="evenodd"')
put(OM, 'term.10', rect(60, 430, 440, 30, '#f4f6fa', 8) + rect(120, 460, 20, 90, STEEL, 3) + rect(420, 460, 20, 90, STEEL, 3) + circ(280, 270, 190, '#c9ced8') + circ(280, 270, 120, '#fff6e0') + sc(brain('#e3b97a'), 280, 262, .6) + el(250, 240, 20, 14, '#ff8a1e')
    + rect(560, 150, 200, 150, '#2a2f45', 12) + rect(574, 164, 172, 122, '#14183a', 6) + el(660, 220, 50, 34, '#ff8a1e') + lbl(660, 340, 'screen') + lbl(280, 580, 'brain scanner') + ar(470, 240, 550, 230, INK, 3, 12))
put(OM, 'term.12', nervec(130, 300, 1.2, 380) + T(150, 380, 'cell body', 's') + T(430, 360, 'long fibre', 's') + T(560, 250, 'spark of signal', 's') + T(110, 200, 'branches', 's') + title('nerve cell'))
sigs = ''.join(path(f'M{250+8*k},{500-0*k} q{6},-{10+k%3*4} {14},0', 'none', 2.5, '#3a3f58') for k in range(0))
put(OM, 'term.14', rect(190, 60, 420, 480, '#fff', 6) + T(400, 120, 'DECLARATION', 't') + ''.join(thin(230, 160 + 28 * k, 570, 160 + 28 * k, '#9fb0c8', 3) for k in range(5))
    + ''.join(wl([(230 + 70 * k + 4 * j, 470 - (j % 3) * 8 + 10 * math.sin(j * (k + 1))) for j in range(0, 16)], '#3a3f58', 2.5) for k in range(4)) + ''.join(wl([(230 + 70 * k + 6 * j, 510 - (j % 2) * 10 + 8 * math.cos(j * (k + 2))) for j in range(0, 14)], '#3a3f58', 2.5) for k in range(4))
    + pencil(630, 450, -70) + lbl(400, 580, 'declaration: many signatures') + lbl(400, 330, '').replace('s', 's'))
foot = path('M300,120 Q250,200 260,330 Q250,470 330,500 Q410,520 430,430 Q450,330 410,190 Q390,100 340,100 Q310,100 300,120Z', '#f4c3a0') + ''.join(circ(x, y, r, '#f4c3a0') for x, y, r in ((330, 70, 24), (375, 82, 20), (408, 108, 17), (433, 140, 15), (294, 98, 18))) 
thorn = poly([(350, 560), (370, 560), (360, 440)], '#5a7a3a')
put(OM, 'term.16', rect(100, 560, 600, 20, '#8a6a3a', 4) + sc(foot, 60, 0, 1.0) + sc(thorn, 60, 0, 1) * 0 + poly([(390, 560), (410, 560), (402, 470)], '#3a5a2a') + ''.join(thin(*pol(400, 420, 90, a), *pol(400, 420, 120, a), RED, 5) for a in (200, 230, 260, 290, 320)) + ar(560, 330, 640, 230, INK, 5, 18) + lbl(620, 450, 'pulls away') + T(590, 150, 'pain', 't') + lbl(400, 40, 'a thorn in the sole') * 0)
put(OM, 'term.17', rect(0, 420, 800, 180, '#d9c9a3', 0) + el(330, 440, 140, 28, '#fff') + el(330, 428, 90, 16, '#f0f0f6') + el(330, 400, 50, 22, '#fff', 0, 'style="stroke-width:3"') * 0 + circ(330, 395, 32, '#fff', ) + thin(300, 395, 360, 395, '#d0d0d8', 2) + tumbler(500, 270, 130, 170, '#d7dbe5') + rect(512, 330, 106, 100, '#bfe3f5', 4, 'style="stroke:none"') * 0 + T(330, 500, 'painkiller tablet', 's') + T(565, 500, 'water', 's') + title(''))
cort = lambda: el(0, 0, 150, 105, '#ff9a3a') + el(0, 0, 118, 76, '#fbd3dd') + ''.join(path(d, 'none', 4, '#c46f8a') for d in ('M-80,-20 Q-40,-50 0,-20 Q40,-50 80,-20', 'M-90,20 Q-50,0 -10,25 Q30,0 80,25')) + el(85, 78, 55, 32, '#e39ab0') + path('M10,70 L60,70 L55,185 Q35,195 20,185Z', '#e3b97a', 4)
put(OM, 'term.18', sc(cort(), 400, 280, 1.7) + lead(700, 100, 590, 190, 'cortex', 'end') + lbl(400, 570, 'the bright orange outer layer') + T(600, 460, 'inside: pale', 's') * 0 + title(''))
plant = path('M300,520 Q300,400 330,340', 'none', 10, '#4a8c3c') + el(300, 330, 60, 22, '#6cbf4a', -30) + el(360, 320, 60, 22, '#6cbf4a', -20) + el(320, 400, 55, 20, '#6cbf4a', -35) + rect(250, 500, 100, 70, '#c9785a', 6)
put(OM, 'term.22', rect(0, 520, 800, 80, '#c9b17a', 0) + rect(380, 60, 340, 400, '#cfe8f7', 6) + thin(550, 60, 550, 460, INK, 5) + thin(380, 260, 720, 260, INK, 5) + rect(360, 460, 380, 30, BROWN, 4) + sc(plant, 0, -40, 1) + sun(620, 130, 36) + ar(500, 170, 400, 270, '#f2a516', 7, 20) * 0 + ar(560, 210, 440, 310, '#f2a516', 7, 20) + T(150, 150, 'stimulus: light', 's').replace('x="150"', 'x="200"') * 0 + lbl(620, 40, 'light: the stimulus') + lbl(130, 110, 'leaves turn towards it') + title(''))
put(OM, 'term.24', circ(70, 300, 0, 'none') + rect(40, 330, 40, 130, '#f4c3a0', 20) + wl([(80, 360), (230, 330), (400, 360), (560, 320), (660, 340)], '#7a5ab0', 6) + sc(brain('#e3b97a'), 700, 300, .35) + spark(400, 345, 1.4) + lbl(60, 500, 'fingertip') + lbl(400, 420, 'electrical signal') + lbl(700, 440, 'brain') + title('A signal travels along a nerve cell'))
put(OM, 'term.26', rod(380, 250, 1.7, '#9bd36b', True) + lead(120, 100, 300, 230, 'whip-like tail', 'start') * 0 + lbl(180, 160, 'whip-like tail') + lbl(520, 160, 'bacterium') + path('M300,470 Q300,540 400,540 Q500,540 500,470Z', '#e9f6fc') + el(400, 470, 100, 14, '#fff7e0') + thin(500, 470, 580, 430, INK, 8) + circ(590, 425, 18, STEEL) + lbl(400, 580, 'curd in a spoon: bacteria live here') + title(''))
log = rect(60, 380, 680, 120, '#7a4a2a', 40) + ''.join(el(100 + 90 * k, 440, 26, 40, '#9a6a3a') for k in range(0)) + el(740, 440, 30, 60, '#a9794a')
mould = ''.join(wl([(120 + 18 * j, 400 + 10 * math.sin(j + k) - 8 * k) for j in range(0, 30)], '#f2c230', 8) for k in range(5)) + path('M200,390 Q280,300 380,350 Q460,300 560,370 Q640,330 680,390 Q500,420 300,415 Q220,420 200,390Z', '#f2c230') + ''.join(wl([(260 + 25 * j, 380 - 20 * math.sin(j / 2 + k)) for j in range(0, 16)], '#c99a10', 3) for k in range(3))
put(OM, 'term.27', rect(0, 480, 800, 120, '#9bcf72', 0) + log + mould + leaf(100, 330, 60, 24, 20) + leaf(700, 350, 60, 24, -20) + leaf(150, 520, 50, 20, 5) + lbl(400, 570, 'slime mould: one giant cell') + title('') + lbl(400, 190, 'spreading, branching veins'))
put(OM, 'term.28', cellb(220, 300, 160, 150, '#fff0c8', '#d9c4f2', 50) + mito(180, 380, .35, 10) + ''.join(circ(x, y, 5, '#8bbf5a') for x, y in ((290, 240), (310, 350), (160, 240), (260, 400))) + lead(110, 100, 200, 250, 'nucleus', 'start') * 0 + lbl(220, 490, 'cell')
    + ''.join(circ(520 + 64 * c + (32 if r % 2 else 0), 200 + 60 * r, 28, '#fbd9a8') + circ(520 + 64 * c + (32 if r % 2 else 0), 200 + 60 * r, 10, '#d9c4f2') for r in range(4) for c in range(3)) + lbl(600, 490, 'many cells make a body part') + title(''))
put(OM, 'term.29', phone(200, 40, 400, 520) + rect(220, 80, 360, 440, '#fff6e0', 6) + T(400, 125, 'program', 't') + ''.join(T(250, 190 + 55 * k, s, 's', 'start') for k, s in enumerate(('1. take number', '2. add 2', '3. show answer'))) + ''.join(thin(250, 205 + 55 * k, 550, 205 + 55 * k, '#9fb0c8', 2) for k in range(3)) + lbl(400, 590, 'a list of steps: a program') * 0)
put(OM, 'term.30', phone(200, 40, 400, 520) + rect(220, 80, 360, 440, '#fff6e0', 6) + rect(240, 110, 250, 80, '#d6eaf8', 20) + T(365, 160, 'Hello, who are you?', 's') + rect(310, 240, 250, 110, '#d5ecc2', 20) + T(435, 285, 'I am a chat', 's') + T(435, 315, 'program.', 's') + T(400, 440, '...', 't') + lbl(400, 590, 'chat program') * 0)
put(OM, 'term.41', rect(140, 160, 520, 300, 'none', 20, 'style="stroke-width:6"') * 0 + wl([(200, 300), (200, 180), (600, 180), (600, 420), (200, 420), (200, 330)], '#c85a3c', 8) + rect(170, 285, 60, 60, '#fff', 4) * 0
    + rect(165, 270, 70, 80, '#7ab648', 6) + T(200, 318, '+', 't') + circ(600, 300, 46, '#ffe98a') + ''.join(thin(*pol(600, 300, 56, a), *pol(600, 300, 78, a), '#f2a516', 5) for a in range(0, 360, 45)) + ar(340, 175, 400, 175, INK, 5, 16) + ar(460, 425, 400, 425, INK, 5, 16) + lbl(200, 460, 'battery') + lbl(600, 400, 'bulb') + lbl(400, 130, 'closed loop: the current goes round') + title('') )
put(OM, 'term.42', thin(400, 180, 400, 480, INK, 8) + rect(300, 480, 200, 30, BROWN, 6) + thin(220, 180, 580, 200, INK, 8) * 0 + wl([(180, 240), (400, 190), (620, 150)], INK, 7) + thin(180, 240, 150, 360, INK, 3) + thin(180, 240, 230, 360, INK, 3) + thin(620, 150, 590, 270, INK, 3) + thin(620, 150, 650, 270, INK, 3) * 0 + thin(620, 150, 660, 270, INK, 3)
    + el(190, 365, 70, 12, STEEL) + el(625, 275, 70, 12, STEEL) + circ(190, 322, 42, '#b82a2a') + circ(625, 242, 22, '#fff') + lbl(190, 440, 'cricket ball') + lbl(625, 350, 'table-tennis ball') + T(400, 60, 'mass', 't') + lbl(400, 560, 'more mass pulls its pan down') * 0)
put(OM, 'term.43', rect(40, 120, 300, 30, BROWN, 4) + rect(70, 150, 20, 130, BROWN, 3) * 0 + path('M200,115 Q240,80 290,100 L300,112 L210,118Z', STEEL, 4) * 0 + g(el(0, 0, 40, 16, STEEL) + el(-52, 0, 18, 12, STEEL, 0) + rect(-24, -3, -40, 6, STEEL, 2), 330, 100, 1, 30) * 0
    + g(el(0, 0, 30, 54, STEEL) + rect(-6, 40, 12, 90, STEEL, 4), 400, 330, 1, 20) * 0 + g(rect(-6, 20, 12, 100, STEEL, 4) + el(0, 0, 30, 46, STEEL), 400, 300, 1, 15) + dashed([(360, 120), (380, 220), (400, 300)], INK, 3) + ar(530, 180, 530, 400, '#e8593b', 9, 26) + T(630, 300, 'gravity', 't') + rect(0, 470, 800, 130, '#b9b4a8', 0) + thin(0, 520, 800, 520, '#8f8f98', 3) + thin(260, 470, 260, 600, '#8f8f98', 3) + thin(560, 470, 560, 600, '#8f8f98', 3) + lbl(400, 570, 'stone floor') * 0 + title('') + lbl(150, 80, 'table edge') * 0 + lbl(180, 190, 'table edge'))
cubeg = lambda x, y, s: cube(x, y, s)
put(OM, 'term.44', cube(100, 250, 80) + thin(250, 270, 440, 160, INK, 2) + thin(250, 400, 440, 440, INK, 2) + circ(580, 300, 190, '#fff') + ''.join(circ(480 + 40 * (k % 5), 200 + 40 * (k // 5), 11, '#4aa3df' if (k % 5 + k // 5) % 2 else '#e8593b') for k in range(25)) * 0 + ''.join(circ(490 + 46 * c, 210 + 46 * r, 12, '#4aa3df' if (c + r) % 2 else '#e8593b') for c in range(5) for r in range(5)) + lbl(180, 500, 'a grain of salt') + lbl(580, 540, 'particles, in a neat pattern') + title(''))
put(OM, 'term.47', ground(470, '#d9c9a3') + path('M80,470 Q70,400 130,380 Q190,370 220,410 Q250,450 240,470Z', '#8f8f98') + leaf(400, 440, 90, 30, -5) + drop(400, 395, 1.2) + circ(640, 330, 100, '#e8593b') + poly([(630, 430), (650, 430), (640, 450)], '#e8593b') + thin(640, 450, 640, 480, INK, 3) + path('M70,260 L70,240 L730,240 L730,260', 'none', 5) + T(400, 210, 'matter', 't')
    + lbl(160, 520, 'grey stone') + lbl(400, 520, 'drop of water') + lbl(640, 540, 'balloon of air') + title(''))
bill = rect(240, 40, 320, 520, '#fff', 4) + ''.join(thin(260, 100 + 60 * k, 540, 100 + 60 * k, '#c0cadd', 2) for k in range(8))
put(OM, 'story.2', bill + ''.join(T(270, 140 + 60 * k, s, 's', 'start') for k, s in enumerate(('1. Paati', '2. Me', '3. Crow?', '4. Money plant??', '5. Phone???', '6. Curd'))) + T(400, 85, 'the back of a bill', 's') + title(''))
plantw = path('M130,500 Q150,400 190,350', 'none', 8, '#4a8c3c') + ''.join(el(x, y, 48, 17, '#6cbf4a', r) for x, y, r in ((220, 340, 20), (230, 400, 10), (240, 450, 0), (200, 300, -20))) + rect(60, 500, 160, 70, '#c9785a', 6)
put(OM, 'story.3', rect(0, 0, 800, 600, '#8f99a8', 0) + rect(330, 60, 400, 440, '#9aa8bb', 6) + thin(530, 60, 530, 500, INK, 5) + thin(330, 280, 730, 280, INK, 5) + ''.join(thin(x, 80, x - 14, 260, '#d0e0f4', 3) for x in range(360, 720, 40)) + ''.join(thin(x, 300, x - 14, 480, '#d0e0f4', 3) for x in range(380, 720, 40))
    + el(450, 130, 70, 28, '#5a6270') + el(620, 150, 80, 30, '#5a6270') + rect(330, 500, 400, 20, BROWN, 4) + plantw + sc(plantw, 0, 0, 0) + lbl(400, 580, 'every leaf turns to the window') + title(''))


put(OM, 'term.46', thin(400, 250, 270, 350, INK, 6) + thin(400, 250, 530, 350, INK, 6) + circ(270, 350, 40, '#fff') + circ(530, 350, 40, '#fff') + circ(400, 250, 72, '#e8593b') + T(400, 262, 'O', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none;font-size:40px"') + T(270, 362, 'H', 't') + T(530, 362, 'H', 't')
    + lbl(400, 500, 'one water molecule') + T(400, 550, 'oxygen: large red; hydrogen: small white', 's') + title(''))
def lemon(x, y): return el(x, y, 50, 36, '#f6e04a', -15) + poly([(x + 44, y - 18), (x + 58, y - 22), (x + 48, y - 8)], '#f6e04a')
def coin(x, y): return circ(x, y, 28, '#d9b24a') + T(x, y + 8, '1', 's')
def book(x, y, w=200, h=130, c='#4a6fb0'): return rect(x, y, w, h, c, 6) + rect(x + 12, y + 10, w - 24, h - 20, '#f4efe0', 3) + thin(x + 24, y + 40, x + w - 40, y + 40, '#9fb0c8', 3) + thin(x + 24, y + 62, x + w - 40, y + 62, '#9fb0c8', 3)
def tally(x, y): return rect(x, y, 150, 100, '#fff', 4) + ''.join(thin(x + 10 + 40 * k, y, x + 10 + 40 * k, y + 100, '#9fb0c8', 2) for k in range(1, 4)) + ''.join(thin(x + 20, y + 20 + 20 * k, x + 140, y + 20 + 20 * k, '#9fb0c8', 2) * 0 for k in range(3)) + T(x + 75, y + 28, '| | | |', 's')
put(OM, 'flow.e1', tumbler(60, 100, 110, 140) + tumbler(210, 100, 110, 140) + rect(72, 160, 86, 70, '#bfe3f5', 3, 'style="stroke:none"') + rect(222, 160, 86, 70, '#bfe3f5', 3, 'style="stroke:none"') + T(190, 275, 'two identical tumblers', 's') + lemon(520, 160) + T(520, 235, 'one lemon', 's') + coin(690, 150) + T(690, 205, 'coin', 's')
    + book(70, 330, 220, 140) + T(180, 510, 'large book', 's') + tally(400, 340) + T(475, 475, 'tally sheet', 's') + pencil(560, 400, -8) + T(660, 460, 'pencil', 's') + el(690, 320, 40, 14, '#e9f6fc') * 0 + T(400, 50, 'The Sour Cup test', 't') + T(190, 560, 'clean drinking water in the tumblers', 's') * 0)
put(OM, 'flow.a2', rect(60, 90, 330, 220, '#fff', 6) + ''.join(thin(60 + 110 * k, 90, 60 + 110 * k, 310, INK, 3) for k in (1, 2)) + T(115, 130, 'signs', 's') + T(225, 130, 'additions', 's') + T(335, 130, 'not known', 's') + T(225, 340, 'paper in three columns', 's') + pencil(100, 400, -6) + T(190, 450, 'pencil', 's')
    + rect(470, 70, 270, 300, '#cfe8f7', 6) + thin(605, 70, 605, 370, INK, 5) + thin(470, 220, 740, 220, INK, 5) + rect(450, 370, 310, 24, BROWN, 4) + crow(600, 345, 1.0) + T(610, 440, 'a crow at the window', 's') + T(400, 560, 'watch one being for a minute', 's') + title(''))
put(OM, 'flow.ch1', rect(60, 90, 140, 100, '#fff', 4) + ''.join(thin(75, 120 + 20 * k, 185, 120 + 20 * k, '#9fb0c8', 2) for k in range(3)) + T(130, 225, 'paper', 's') + book(300, 70, 260, 200, '#c85a3c') + T(430, 305, 'large book as a screen', 's')
    + rect(620, 150, 110, 20, '#a9794a', 5) + rect(630, 170, 14, 90, '#a9794a', 3) + rect(706, 170, 14, 90, '#a9794a', 3) + rect(630, 60, 14, 100, '#a9794a', 3) + rect(630, 60, 90, 14, '#a9794a', 3) * 0 + T(675, 295, 'chair', 's') + tally(90, 380) + T(165, 510, 'tally sheet', 's') + pencil(300, 420, -6) + T(400, 490, 'pencil', 's') * 0 + T(400, 570, 'sender sits behind the book: hands hidden', 's') * 0 + title('') )


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

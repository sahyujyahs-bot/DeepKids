"""Pictures for sci.plants.plant-variety.L3 (kinds of plants). python3 app/build/drawings_py/rw_plantvariety_l3.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el, leaf, arrow, g, INK
from l45_h4 import rect, path, dashed, thin, sun, tube, sc
from l5_two_strands import big

GREEN, DARK, WOOD, WOOD2, SOIL, CREAM, RED, SKIN, SKY = '#5fae4a', '#3f8a3a', '#a9744a', '#8c5a2b', '#8b5e3c', '#fffdf5', '#d93a2b', '#b97a4e', '#cfe9f7'
LITE = '#8ccf63'
out = {}
def lab(x, y, s, size=25, col=INK, a='middle'): return big(x, y, s, size, col, a)
def stem(d, w=9, col=GREEN): return tube(d, w, col)
def soil(y, f=SOIL): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + thin(0, y, 800, y, INK, 4)
def paper(x, y, w, h): return rect(x, y, w, h, CREAM, 4)
def red(x1, y1, x2, y2, w=6, col=RED):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda t: (x2 - 20 * math.cos(a + t), y2 - 20 * math.sin(a + t))
    return thin(x1, y1, x2 - 10 * math.cos(a), y2 - 10 * math.sin(a), col, w) + f'<polygon points="{x2},{y2} {p(.5)[0]:.0f},{p(.5)[1]:.0f} {p(-.5)[0]:.0f},{p(-.5)[1]:.0f}" fill="{col}"/>'
def tree(x, y, s=1, fruit=False):
    b = path('M-22,0 Q-16,-70 -16,-150 L16,-150 Q16,-70 22,0Z', WOOD) + circ(-50, -175, 52, GREEN) + circ(50, -175, 52, GREEN) + circ(0, -215, 62, GREEN)
    return g(b + el(0, -165, 60, 34, GREEN).replace('class="o"', ''), x, y, s)
def shrub(x, y, s=1, n=5, flower=True):
    b = ''.join(stem(f'M{(k - (n - 1) / 2) * 10},0 Q{(k - (n - 1) / 2) * 16},-50 {(k - (n - 1) / 2) * 34},-105', 8, WOOD) for k in range(n))
    b += ''.join(circ(dx, dy, 34, GREEN) for dx, dy in ((-66, -118), (66, -118), (-26, -142), (30, -142), (0, -112)))
    if flower: b += ''.join(circ(dx, dy, 9, RED) for dx, dy in ((-66, -125), (-20, -150), (36, -138), (70, -110), (4, -110)))
    return g(b, x, y, s)
def herb(x, y, s=1, n=4):
    b = stem(f'M0,0 L0,{-n * 32}', 8, LITE)
    for k in range(1, n + 1): b += leaf(-24, -k * 32 + 6, 22, 11, 20, GREEN) + leaf(24, -k * 32 + 6, 22, 11, -20, GREEN)
    return g(b + leaf(0, -n * 32 - 16, 12, 20, 0, GREEN), x, y, s)
def winder(x, y0, y1, w=18, turns=4, lw=8):
    """a stem winding round a stick at x from y0 (bottom) up to y1"""
    h = (y0 - y1) / turns; b = rect(x - 6, y1 - 20, 12, y0 - y1 + 20, '#d9a866', 3)
    d = f'M{x},{y0}'
    for k in range(turns): d += f' C{x + w * 1.6},{y0 - h * (k + .2):.0f} {x + w * 1.6},{y0 - h * (k + .35):.0f} {x},{y0 - h * (k + .5):.0f} S{x - w * 1.6},{y0 - h * (k + .8):.0f} {x},{y0 - h * (k + 1):.0f}'
    b += stem(d, lw, GREEN)
    for k in range(turns): b += leaf(x + w + 22, y0 - h * (k + .3), 20, 12, -25, GREEN) + leaf(x - w - 22, y0 - h * (k + .8), 20, 12, 25, GREEN)
    return b
def creeper(x0, x1, y, s=1):
    L = x1 - x0; b = stem(f'M{x0},{y} ' + ''.join(f'q{L / 8},{-16 if k % 2 else 10} {L / 4},0 ' for k in range(4)), 8, GREEN)
    for k in range(5):
        x = x0 + L * (k + .5) / 5.2; b += thin(x, y, x, y - 30 * s, DARK, 5) + leaf(x, y - 36 * s, 26 * s, 15 * s, (-12, 10)[k % 2], GREEN)
    return b
def kid(x, y, s=1, top='#f29a38', arms='down', hair=True):
    b = rect(-26, -70, 22, 70, '#4d4a78', 6) + rect(4, -70, 22, 70, '#4d4a78', 6)
    A = {'down': [(-34, -150, -46, -84), (34, -150, 46, -84)], 'out': [(-34, -148, -96, -150), (34, -148, 96, -150)], 'right': [(-34, -150, -46, -84), (34, -148, 100, -160)]}[arms]
    b += ''.join(thin(*a, INK, 24) + thin(*a, SKIN, 17) for a in A) + rect(-36, -166, 72, 104, top, 16) + circ(0, -200, 34, SKIN)
    b += path('M-34,-202 Q-34,-242 0,-240 Q34,-242 34,-202 Q14,-222 -34,-202Z', '#2a2438')
    if hair: b += path('M-34,-202 Q-46,-170 -34,-160 M34,-202 Q46,-170 34,-160', 'none', 12, '#2a2438')
    return g(b + dot(-12, -198, 4) + dot(12, -198, 4) + path('M-10,-184 Q0,-176 10,-184', 'none', 3), x, y, s)
def pot(x, y, s=1): return g(path('M-62,0 L62,0 L46,100 L-46,100Z', '#cf6f43') + rect(-72, -16, 144, 24, '#b95c34', 5), x, y, s)
def hand(x, y, s=1, rot=0, f=SKIN):
    """a hand from below: fingers up, thumb to the right"""
    b = rect(-30, 36, 60, 70, '#f29a38', 6) + rect(-36, -24, 72, 66, f, 20) + ''.join(rect(-36 + k * 18, -40, 18, 36, f, 9) for k in range(4)) + el(40, 6, 12, 26, f, -18)
    return g(b, x, y, s, rot)
def thermo(x, y, s=1): return g(rect(-150, -6, 70, 12, '#c9ced8', 6) + rect(-84, -30, 190, 60, '#2aa79b', 14) + rect(-64, -18, 110, 36, '#1f2440', 6) + circ(78, 0, 11, '#fff') + ''.join(thin(-44 + k * 30, 0, -28 + k * 30, 0, '#bfe86a', 5) for k in range(3)), x, y, s)
def clock(x, y, s='3 min'): return circ(x, y, 42, '#fff') + thin(x, y, x, y - 28, INK, 5) + thin(x, y, x + 20, y, INK, 5) + lab(x, y + 74, s)
def brella(x, y, s=1): return g(rect(-4, -190, 8, 190, '#9aa0ab', 3) + path('M-130,-170 Q0,-320 130,-170 Q98,-190 65,-170 Q33,-190 0,-170 Q-33,-190 -65,-170 Q-98,-190 -130,-170Z', RED), x, y, s)
def peg(x, y, s=1): return g(rect(-16, -46, 13, 64, '#f2c14e', 5) + rect(3, -46, 13, 64, '#f2c14e', 5) + circ(0, -20, 7, '#9aa0ab'), x, y, s)
def coins(x, y, n=3): return ''.join(circ(x + (k - (n - 1) / 2) * 22, y - (k % 2) * 6, 13, '#f2c14e') for k in range(n))
def qm(x, y, s=60): return lab(x, y, '?', s, RED)
def rlines(x, y, w, n, step=44): return ''.join(thin(x, y + k * step, x + w, y + k * step, '#9aa0ab', 3) for k in range(n))
def wall(x, y, w, h): return rect(x, y, w, h, '#e8a06a', 0) + ''.join(thin(x, y + k * 40, x + w, y + k * 40, '#c97f4c', 2) for k in range(1, int(h / 40) + 1))
def grill(x, y, w, h, n=5): return rect(x, y, w, h, SKY, 4) + ''.join(thin(x + w * k / n, y, x + w * k / n, y + h, '#4a4f66', 9) for k in range(n + 1)) + ''.join(thin(x, y + h * k / 4, x + w, y + h * k / 4, '#4a4f66', 7) for k in range(5))
def moneyplant(x, y0, y1, rt=True):
    """a thin stem going up with heart leaves and little roots"""
    n = int((y0 - y1) / 62); b = stem(f'M{x},{y0} ' + ''.join(f'q{26 if k % 2 else -26},-31 0,-62 ' for k in range(n)), 9, GREEN)
    for k in range(n):
        yy = y0 - 40 - k * 62; sd = 1 if k % 2 else -1
        b += g(path('M0,0 C-26,-30 -44,4 0,40 C44,4 26,-30 0,0Z', '#7cc455'), x + sd * 42, yy, .8, -sd * 60)
    return b
def tell(mid, out_='because'):
    b = ''
    for k, (t, f) in enumerate((('I think', '#ffe3a8'), (mid, '#cfe9f7'), (out_, '#d3efc4'))):
        y = 50 + k * 175; b += rect(70, y, 660, 150, f, 18) + lab(100, y + 46, t + ' …', 32, a='start') + rlines(100, y + 90, 600, 2, 36)
    return b

def W(x, y, t, s=27): return lab(x, y, t, s, '#fff6e0').replace('stroke:#fff6e0', 'stroke:#1f2440')

# ---- opening and main cards
out['hook'] = f'<rect width="800" height="430" fill="{SKY}"/>' + sun(740, 60, 34) + soil(430, '#c79a63') + sc(path('M-60,0 Q-44,-120 -44,-240 L44,-240 Q44,-120 60,0Z', WOOD) + circ(-90, -270, 78, GREEN) + circ(90, -270, 78, GREEN) + circ(0, -320, 84, GREEN), 170, 430) + grill(340, 130, 180, 260, 4) + pot(430, 396, .6) + moneyplant(430, 386, 150) + creeper(545, 785, 440) + el(660, 470, 44, 32, '#f08a24') + path('M640,444 Q630,470 642,498 M660,438 L660,502 M680,444 Q690,470 678,498', 'none', 3) + lab(170, 520, 'neem tree') + lab(430, 520, 'money plant') + lab(665, 545, 'pumpkin plant')
b = lab(400, 44, 'Press the stem. Hard or soft?', 30) + red(300, 64, 190, 110) + red(500, 64, 590, 110)
b += rect(60, 116, 260, 84, '#e7c9a3', 16) + lab(190, 152, 'hard (woody)') + lab(190, 184, 'One stem or many?', 23) + rect(430, 116, 330, 84, '#cfeab9', 16) + lab(595, 152, 'soft') + lab(595, 184, 'How does it hold up?', 23)
b += red(140, 206, 95, 262) + red(240, 206, 275, 262) + red(500, 206, 455, 262) + red(595, 206, 600, 262) + red(690, 206, 725, 262)
b += lab(90, 292, 'one', 24) + lab(275, 292, 'many', 24) + lab(440, 292, 'stands', 24) + lab(600, 292, 'holds on', 24) + lab(725, 292, 'lies down', 24)
b += thin(20, 530, 780, 530, INK, 4) + tree(90, 530, .8) + shrub(265, 530, .8) + herb(440, 530, .9) + winder(590, 530, 360, 14, 3, 6) + creeper(665, 785, 526, .8)
b += ''.join(lab(x, 570, t, 27) for x, t in ((90, 'tree'), (265, 'shrub'), (440, 'herb'), (590, 'climber'), (722, 'creeper')))
out['expl.0'] = b
b = rect(60, 50, 300, 440, '#8c6a50', 6) + rect(440, 50, 300, 440, '#cfc8b4', 6)
for k in range(7): b += path(f'M{85 + k * 42},50 q{14 if k % 2 else -14},60 0,120 t{6 if k % 2 else -6},150 t0,170', 'none', 9, '#4a3020')
for k in range(9): b += path(f'M{70 + (k * 89) % 260},{100 + k * 42} q16,10 34,-4', 'none', 6, '#4a3020')
for k in range(7): b += thin(470 + (k * 97) % 220, 90 + k * 56, 510 + (k * 97) % 220, 90 + k * 56, '#a9a18a', 4)
out['expl.1.0'] = b + lab(210, 530, 'old neem', 28) + lab(210, 565, 'rough, deep cracks') + lab(590, 530, 'young peepal', 28) + lab(590, 565, 'pale and smoother')
b = soil(440, '#c79a63') + stem('M200,440 L200,250', 14, WOOD) + ''.join(stem(f'M200,{y} L{200 + d},{y - 46}', 7, WOOD) for y, d in ((300, -50), (290, 50))) + ''.join(leaf(200 + dx, dy, 15, 46, r, GREEN) for dx, dy, r in ((-60, 230, -40), (-30, 200, -20), (0, 190, 0), (30, 200, 20), (60, 230, 40), (-80, 262, -70), (80, 262, 70)))
b += shrub(590, 440, 1.68) + dashed([(60, 144), (760, 144)], '#7a7f92', 3) + lab(400, 130, 'same height', 25)
out['expl.2.0'] = b + red(310, 400, 226, 424) + red(470, 400, 530, 424) + lab(200, 500, 'young mango tree', 27) + lab(200, 535, 'one stem') + lab(590, 500, 'hibiscus', 27) + lab(590, 535, 'five stems')
def cor(f): return ''.join(el(dx, dy, 17, 14, GREEN) for dx, dy in ((-22, 0), (22, 0), (0, -18), (-12, -30), (14, -30)))
b = rect(40, 40, 345, 520, CREAM, 14) + rect(415, 40, 345, 520, CREAM, 14) + stem('M205,450 L205,180', 30, LITE) + stem('M205,250 L150,190', 10, LITE) + stem('M205,250 L262,190', 10, LITE) + g(cor(0), 205, 160, 1.5) + g(cor(0), 142, 185, 1) + g(cor(0), 270, 185, 1)
b += ''.join(dot(205 + dx, 200 + k * 30, 6, '#2f7fd0') for k in range(9) for dx in (-7, 7))
b += stem('M560,450 C560,330 545,240 620,240 C690,245 690,310 686,350', 20, '#a8c46a') + g(cor(0), 686, 352, 1.4, 180) + ''.join(dot(558 + (k % 2) * 3, 430 - k * 62, 6, '#2f7fd0') for k in range(3))
out['expl.3.0'] = b + lab(212, 495, 'plenty of water', 27) + lab(212, 532, 'stands up') + lab(588, 495, 'too little water', 27) + lab(588, 532, 'goes floppy') + dot(306, 108, 8, '#2f7fd0') + lab(345, 116, 'water', 23)
b = stem('M180,470 C180,300 190,200 250,150 C310,110 350,200 340,300', 11, GREEN) + ''.join(g(path('M0,0 C-26,-30 -44,4 0,40 C44,4 26,-30 0,0Z', '#7cc455'), x, y, .9, r) for x, y, r in ((150, 380, 60), (220, 300, -60), (170, 230, 70), (270, 110, 190), (360, 190, -50), (345, 300, 0)))
b += hand(180, 480, 1) + grill(480, 90, 250, 400, 5) + moneyplant(605, 490, 110)
out['expl.4'] = b + lab(190, 50, 'nothing to hold') + lab(605, 50, 'a grill to hold') + lab(605, 545, 'same kind of stem')
P4 = ''
for k, t in enumerate(('bean: the stem winds', 'bitter gourd: a tendril', 'money plant: little roots', 'bougainvillea: thorns')):
    x, y = 20 + (k % 2) * 385, 15 + (k // 2) * 290; P4 += rect(x, y, 375, 280, CREAM, 14) + lab(x + 187, y + 262, t, 26)
P4 += winder(207, 232, 50, 26, 3, 11)
P4 += thin(660, 25, 660, 235, '#9aa0ab', 7) + stem('M470,235 Q480,130 470,30', 11, GREEN) + leaf(440, 90, 30, 18, 20, GREEN) + leaf(520, 190, 34, 20, -20, GREEN) + path('M474,130 C540,90 590,150 640,122 C685,110 682,142 655,140 C634,142 642,164 664,160 C688,160 680,186 658,182 C640,182 646,202 662,200', 'none', 7, '#3f8a3a')
P4 += rect(60, 318, 150, 222, WOOD2, 0) + ''.join(thin(80 + k * 34, 320, 84 + k * 34, 538, '#5f3c1c', 4) for k in range(4)) + stem('M235,536 C225,470 240,400 228,322', 11, GREEN) + ''.join(thin(230, y, 196, y + d, '#d9b98a', 5) for y in (350, 400, 450, 505) for d in (-8, 8)) + ''.join(g(path('M0,0 C-26,-30 -44,4 0,40 C44,4 26,-30 0,0Z', '#7cc455'), 250, y, 1, -70) for y in (370, 470))
P4 += stem('M420,470 Q560,430 770,455', 18, WOOD) + stem('M450,535 C520,500 560,390 690,330', 11, GREEN) + ''.join(poly([(x, y), (x + 14, y + 8), (x + 34, y + 30)], '#8c5a2b') for x, y in ((520, 468), (556, 426), (610, 375))) + ''.join(poly([(x, y), (x + 26, y - 22), (x + 40, y + 6), (x + 14, y + 14)], '#e0569a') for x, y in ((672, 330), (600, 350)))
out['expl.4.0'] = P4
b = f'<rect width="800" height="300" fill="{SKY}"/>' + soil(300, '#a9744a') + stem('M30,296 Q200,280 400,298 T780,290', 16, GREEN)
for x in (110, 330, 520, 720): b += thin(x, 292, x, 190, DARK, 9) + leaf(x, 165, 62, 36, 0 if x % 20 else 10, GREEN)
for x in (230, 610): b += ''.join(path(f'M{x},304 q{d},50 {d * 1.4:.0f},{150 - abs(d)}', 'none', 6, '#fff1d6') for d in (-50, -24, 0, 24, 50))
out['expl.5.0'] = b + lab(420, 400, 'new roots') + red(350, 400, 290, 380, 5, '#fff6e0') + red(490, 400, 560, 380, 5, '#fff6e0') + lab(420, 560, 'soil', 25) + lab(420, 60, 'the stem lies on the ground')
RAY = '#f2a516'
def ray(x1, y1, x2, y2): return red(x1, y1, x2, y2, 6, RAY)
out['expl.6'] = f'<rect width="800" height="460" fill="{SKY}"/>' + soil(460) + sun(400, 60, 40) + tree(130, 460, 1.35) + moneyplant(300, 460, 150)  + rect(318, 130, 12, 330, '#d9a866', 3) + shrub(445, 460, .9) + herb(583, 460, 1) + creeper(640, 785, 456) + ray(350, 80, 190, 120) + ray(370, 110, 320, 150) + ray(410, 120, 445, 290) + ray(430, 115, 560, 290) + ray(445, 100, 700, 390) + ''.join(lab(x, 510, t, 25, '#fff6e0').replace('stroke:#fff6e0', 'stroke:#1f2440') for x, t in ((130, 'tree'), (300, 'climber'), (450, 'shrub'), (583, 'herb'), (710, 'creeper'))) + lab(520, 60, 'sunlight', 26, a='start')
b = f'<rect width="800" height="250" fill="{SKY}"/><rect y="250" width="800" height="220" fill="#7f9a72"/>' + soil(470) + sun(720, 60, 36)
for x in (110, 400, 690): b += rect(x - 22, 210, 44, 260, WOOD, 4) + el(x, 180, 150, 72, GREEN)
b += stem('M450,470 C430,420 430,360 428,300 C434,260 420,200 440,120', 9, '#9ad06a') + ''.join(leaf(x, y, 24, 14, r, '#9ad06a') for x, y, r in ((470, 420, -20), (462, 340, 20), (470, 110, -20), (415, 100, 20), (450, 82, 0))) + herb(250, 470, .6, 3) + ray(690, 90, 560, 130) + ray(655, 60, 490, 84) + ray(670, 75, 250, 120)
out['expl.6.0'] = b + lab(245, 340, 'very little light', 26, '#fff6e0').replace('stroke:#fff6e0', 'stroke:#1f2440') + lab(570, 330, 'climber', 26, '#fff6e0').replace('stroke:#fff6e0', 'stroke:#1f2440') + lab(250, 545, 'small plant', 26, '#fff6e0').replace('stroke:#fff6e0', 'stroke:#1f2440')
b = f'<rect width="800" height="430" fill="{SKY}"/>' + soil(430, '#b88a52') + sun(400, 80, 44) + creeper(60, 420, 426, 1.2) + ''.join(herb(x, 430, .9) for x in (520, 620, 720)) + ray(360, 130, 160, 360) + ray(390, 140, 330, 360) + ray(430, 135, 520, 280) + ray(450, 120, 700, 280)
out['expl.6.1'] = b + lab(240, 490, 'creeper', 27) + lab(620, 490, 'herbs', 27) + lab(400, 560, 'nothing taller blocks the light')
b = circ(205, 260, 170, '#dcecb0')
for r, dx in ((140, 10), (110, -8), (80, 8)): b += circ(205 + dx, 260, r, '#c5df93')
b += circ(208, 260, 46, '#fff8dc') + ''.join(circ(205 + 125 * math.cos(a), 260 + 125 * math.sin(a), 7, '#f4f8e0') for a in [k * .7 for k in range(9)])
b += circ(595, 260, 170, WOOD2) + circ(595, 260, 150, '#e6bd84') + ''.join(circ(595, 260, r, 'none').replace('stroke-width', 'x').replace('class="o"', f'stroke="{WOOD}" stroke-width="4"') for r in (120, 90, 60, 30))
out['expl.7.0'] = b + thin(250, 385, 250, 455, INK, 3) + lab(210, 480, 'bottoms of leaves', 26) + lab(205, 48, 'banana plant', 30) + lab(595, 48, 'tree', 30) + thin(560, 350, 560, 455, INK, 3) + lab(545, 480, 'hard wood', 26) + thin(720, 365, 735, 455, INK, 3) + lab(735, 480, 'bark', 26) + lab(205, 535, 'soft, no wood', 26) + lab(595, 535, 'not to scale', 23)
def cell(x, y, t, pic): return rect(x, y, 360, 255, CREAM, 14) + pic + lab(x + 180, y + 235, t, 26)
out['expl.8.0'] = cell(30, 30, 'door: a tree trunk', rect(165, 50, 90, 165, WOOD, 4) + dot(240, 135, 7, '#f2c14e') + rect(180, 65, 60, 55, '#c98f5c', 3) + rect(180, 145, 60, 55, '#c98f5c', 3)) + cell(410, 30, 'paper: a tree trunk', rect(545, 60, 110, 140, '#fff', 3) + rlines(560, 90, 80, 4, 26)) + cell(30, 310, 'sugar: sugarcane stem', rect(110, 335, 34, 160, '#9dbb4f', 6) + ''.join(thin(110, y, 144, y, INK, 5) for y in (375, 420, 462)) + red(165, 420, 205, 420) + ''.join(rect(225 + k * 32, 440, 28, 28, '#fff', 3) for k in range(3)) + ''.join(rect(241 + k * 32, 410, 28, 28, '#fff', 3) for k in range(2))) + cell(410, 310, 'sack: jute stem', path('M540,370 Q530,500 548,498 L652,498 Q670,500 660,370Z', '#c9a56a') + path('M540,370 Q600,350 660,370', 'none', 6) + ''.join(thin(548, y, 652, y, '#a07c45', 2) for y in range(390, 496, 15)) + ''.join(thin(x, 375, x, 496, '#a07c45', 2) for x in range(556, 652, 15)))
b = ''.join(rect(20 + k * 257, 60, 246, 450, CREAM, 14) for k in range(3))
b += ''.join(g(el(0, 0, 34, 11, '#a8763f') + thin(-26, 0, 26, 0, '#6b4522', 3), 143 + dx, 250 + dy, 1, r) for dx, dy, r in ((-50, -70, 20), (40, -60, -30), (-20, 0, 70), (55, 20, 10), (-50, 60, -20), (30, 80, 40)))
b += g(rect(-34, -130, 32, 260, '#a65a2a', 14) + rect(2, -130, 32, 260, '#b9682f', 14), 400, 250, 1, 12)
b += g(path('M-12,-40 L12,-40 L7,120 L-7,120Z', '#6b3f22') + ''.join(poly([(0, -46), (d, -76), (d * .5, -38)], '#6b3f22') for d in (-44, 44, -18, 18)) + circ(0, -74, 27, '#8a5430'), 657, 230, 1.3)
out['expl.8.1'] = b + lab(143, 440, 'cumin', 29) + lab(143, 480, 'seed') + lab(400, 440, 'cinnamon', 29) + lab(400, 480, 'bark') + lab(657, 440, 'clove', 29) + lab(657, 480, 'flower bud') + lab(400, 560, 'drawn much bigger than they are', 23)
b = el(330, 330, 290, 150, GREEN, -12) + path('M50,392 Q330,330 606,270', 'none', 6, DARK) + ''.join(path(f'M{150 + k * 100},{372 - k * 22} q40,{-60 if s > 0 else 50} 70,{-76 if s > 0 else 60}', 'none', 4, DARK) for k in range(4) for s in (1, -1)) + ''.join(el(180 + (k % 5) * 76, 290 + (k // 5) * 120 - (k % 5) * 15, 11, 6, '#1f3d1a') for k in range(10))
for k in range(5):
    x, y = 180 + k * 76, 290 - k * 15
    b += ''.join(dot(x + math.sin(j) * 7, y - 30 - j * 34, 7, '#2f7fd0') for j in range(4)) + red(x + 26, y - 30, x + 26, y - 110, 4, '#2f7fd0')
out['expl.10.0'] = b + lab(640, 130, 'water leaves as', 26) + lab(640, 164, 'an invisible gas', 26) + thin(490, 395, 590, 470, INK, 3) + lab(640, 500, 'tiny holes', 26) + lab(640, 534, '(drawn much bigger)', 23)
# ---- more cards
def jointed(x, y0, y1, w, n, f):
    h = (y0 - y1) / n; return rect(x - w / 2, y1, w, y0 - y1, f, 4) + ''.join(rect(x - w / 2 - 6, y0 - h * k - 6, w + 12, 12, f, 6) for k in range(1, n))
b = soil(520, '#c79a63') + jointed(210, 520, 170, 20, 4, '#d9c46a') + g(''.join(el(d, -k * 22, 10, 17, '#e0b040', -d) + thin(d, -k * 22 - 10, d * 2.6, -k * 22 - 56, '#b98a2a', 3) for k in range(5) for d in (-12, 12)), 210, 160) + ''.join(path(f'M210,{y} Q{210 + d},{y - 60} {210 + d * 1.5},{y + 10}', 'none', 9, '#b7b04a') for y, d in ((345, 70), (432, -70)))
b += jointed(560, 520, 20, 74, 5, '#8fb54a') + ''.join(path(f'M{560 + s * 42},{y} q{s * 60},-50 {s * 110},-20', 'none', 7, '#5f8a3a') + leaf(560 + s * 160, y - 10, 42, 12, s * 15, GREEN) for y, s in ((120, 1), (220, -1), (320, 1)))
b += red(330, 345, 240, 345) + red(430, 320, 510, 320) + lab(380, 325, 'joints', 28)
out['expl.11'] = b + lab(210, 565, 'wheat', 28) + lab(560, 565, 'bamboo', 28) + lab(385, 565, 'not to scale', 23)
pods = lambda x, y, r: g(path('M-40,0 Q0,-24 40,0 Q0,24 -40,0Z', '#9ad06a') + ''.join(circ(k * 18, 0, 6, '#d9b04a') for k in (-1, 0, 1)), x, y, .9, r)
b = soil(470) + shrub(150, 470, 1.8, 5, False) + ''.join(pods(x, y, r) for x, y, r in ((70, 300, 60), (130, 250, 80), (200, 270, 100), (240, 310, 70))) + herb(420, 470, 1, 3) + ''.join(pods(x, y, r) for x, y, r in ((375, 430, 110), (465, 430, 70)))
b += ''.join(path(f'M650,470 Q{650 + d},380 {650 + d * 2.2},320', 'none', 9, '#9ab84a') for d in (-30, -14, 14, 30)) + path('M650,470 L650,290 Q654,230 710,260', 'none', 8, '#9ab84a') + ''.join(el(658 + k * 11, 246 + abs(k - 2) * 5 + (k % 2) * 14, 7, 13, '#e0b040', 30) for k in range(6))
out['expl.12'] = b + W(150, 515, 'toor: a shrub') + W(420, 515, 'moong: a herb') + W(655, 515, 'rice: a grass') + W(285, 560, 'seeds in pods') + W(655, 560, 'seeds in an ear')
b = f'<rect width="800" height="250" fill="#eaf6fb"/><rect y="250" width="800" height="230" fill="#7cc4ee"/>' + soil(480) + thin(0, 250, 800, 250, '#2f7fb5', 4)
b += ''.join(el(150 + k * 130, 530, 64, 24, '#e6cf9e') for k in range(3)) + ''.join(path(f'M{215 + k * 130},545 q{d},26 {d * 2},34', 'none', 4, '#fff1d6') for k in range(3) for d in (-12, 0, 12))
b += stem('M215,520 C210,420 180,330 170,256', 10, '#7ab04a') + el(170, 250, 84, 15, GREEN) + stem('M345,520 C340,400 350,250 345,140', 10, '#7ab04a') + path('M260,128 Q345,170 430,128 Q345,100 260,128Z', GREEN) + stem('M475,520 C480,400 540,240 560,150', 10, '#7ab04a') + ''.join(el(560 + d, 110 - (3 - abs(d) / 16) * 4, 16, 40, '#f49ac0', d * .9) for d in (-44, 44, -24, 24, 0))
out['expl.13'] = b + lab(125, 218, 'floating leaf', 24) + lab(345, 82, 'leaf', 25) + lab(700, 110, 'flower', 25) + lab(620, 360, 'long stalks', 25) + thin(545, 352, 518, 352, INK, 3) + W(650, 538, 'stem, in the mud', 25) + lab(720, 290, 'water', 25) + W(700, 575, 'roots', 25) + thin(655, 568, 505, 562, '#fff6e0', 3)
m = 12.5; b = soil(510, '#c79a63') + ''.join(thin(60, 510 - h * m, 780, 510 - h * m, '#c9c2b0', 2) + lab(52, (518 if h else 502) - h * m, str(h), 23, a='end') for h in (0, 10, 20, 30))
b += kid(130, 510, 1.3 * m / 240) + rect(200, 510 - 7 * m, 110, 7 * m, '#e8a06a', 2) + poly([(190, 510 - 7 * m), (320, 510 - 7 * m), (255, 510 - 9 * m)], RED) + ''.join(stem(f'M{440 + k * 16},510 Q{440 + k * 18},250 {440 + k * 34},{510 - 30 * m + abs(k) * 20}', 6, '#8fb54a') for k in (-2, -1, 0, 1, 2)) + ''.join(leaf(440 + dx, dy, 26, 8, r, GREEN) for dx, dy, r in ((-70, 190, 30), (-40, 160, 20), (0, 140, 0), (40, 160, -20), (72, 190, -30), (-30, 230, 30), (34, 230, -30)))
b += rect(652, 190, 20, 320, WOOD, 2) + ''.join(circ(662 + dx, dy, r, GREEN) for dx, dy, r in ((-46, 210, 46), (46, 210, 46), (-28, 150, 46), (28, 150, 46), (0, 118, 46)))
out['expl.14'] = b + lab(130, 552, 'child', 24) + lab(255, 552, 'house', 24) + lab(440, 552, 'giant bamboo', 24) + lab(662, 552, 'sal tree', 24) + lab(70, 50, 'height in metres', 24, a='start')
b = rect(40, 190, 130, 220, WOOD2, 4) + el(105, 190, 65, 24, '#e6bd84') + red(190, 290, 250, 290) + circ(375, 290, 108, WOOD2) + circ(375, 290, 96, '#e6bd84') + ''.join(f'<circle cx="375" cy="290" r="{r}" fill="none" stroke="{WOOD}" stroke-width="4"/>' for r in (76, 56, 36, 16)) + rect(425, 240, 20, 20, 'none', 2).replace(INK, RED) + dashed([(445, 240), (540, 130)], RED) + dashed([(445, 260), (540, 450)], RED)
b += rect(540, 130, 230, 320, '#b98752', 6) + ''.join(circ(574 + (k % 4) * 54, 166 + (k // 4) * 62, 20, '#fff6e0') for k in range(20))
out['expl.15'] = b + lab(105, 460, 'a log') + lab(375, 460, 'cut end, with rings') + lab(655, 490, 'dead cells, cut across') + lab(640, 95, 'tiny piece, much bigger', 24) + lab(230, 555, 'white: empty inside') + lab(575, 555, 'brown: thick walls')
# ---- steps: games
CARDS = ('Neem', 'Mango', 'Peepal', 'Coconut', 'Teak', 'Rubber', 'Hibiscus', 'Rose', 'Cotton', 'Mehendi', 'Lemon', 'Tulsi', 'Coriander', 'Mint', 'Rice', 'Wheat', 'Sugarcane', 'Bamboo', 'Money plant', 'Pepper', 'Bitter gourd', 'Pumpkin', 'Watermelon', 'Sweet potato')
KIND = ['tree'] * 6 + ['shrub'] * 6 + ['herb'] * 6 + ['climber'] * 3 + ['creeper'] * 3
b = ''
for k, c in enumerate(CARDS):
    x, y = 14 + (k % 4) * 195, 12 + (k // 4) * 97; b += rect(x, y, 186, 88, CREAM, 8) + lab(x + 93, y + 38, c, 25) + lab(x + 93, y + 70, KIND[k], 23, '#0f766e')
out['setup.g1.0'] = b
def card(x, y, t, pic, sub='?', w=300, h=400): return rect(x, y, w, h, CREAM, 16) + pic + lab(x + w / 2, y + h - 60, t, 32) + lab(x + w / 2, y + h - 20, sub, 27, '#0f766e')
out['setup.g1.3'] = card(70, 40, 'Tulsi', shrub(220, 320, 1.4, 5, False), 'shrub') + card(430, 40, 'Bamboo', jointed(540, 330, 70, 30, 5, '#8fb54a') + jointed(590, 330, 90, 30, 5, '#8fb54a') + jointed(638, 330, 60, 30, 5, '#8fb54a'), 'giant grass') + red(220, 455, 220, 510) + red(580, 455, 580, 510) + qm(220, 575) + qm(580, 575)
b = rect(20, 380, 760, 190, '#d9a866', 10)
for k, t in enumerate(('tree', 'shrub', 'herb', 'climber', 'creeper')): b += rect(40 + k * 148, 400, 130, 150, CREAM, 8) + lab(105 + k * 148, 485, t, 26)
for k, t in enumerate(('Rice', 'Pumpkin', 'Coconut', 'Mint')): b += rect(50 + k * 180, 50 + (k % 2) * 30, 160, 130, '#fff', 10) + lab(130 + k * 180, 105 + (k % 2) * 30, t, 27) + lab(130 + k * 180, 145 + (k % 2) * 30, 'food', 25, '#0f766e')
out['setup.g1.4'] = b + red(400, 270, 400, 360) + lab(560, 325, 'sort by kind', 28)
SQ = (('a tree you', "can't hug", 'all round'), ('a shrub', 'with', 'flowers'), ('a herb', 'you can', 'smell'), ('a climber', 'with', 'tendrils'), ('a climber', 'with little', 'roots'), ('a creeper', 'on the', 'ground'), ('a grass', 'not on', 'a lawn'), ('a plant', 'in a wall', 'or crack'), ('a tree', 'giving', 'shade'), ('a plant', 'that gives', 'fruit'), ('a plant', 'used for', 'medicine'), ('something', 'made of', 'wood'), ('bark', 'you can', 'rub'), ('a plant', 'someone', 'planted'), ('a plant', 'nobody', 'planted'), ('a plant', 'that fits', 'no kind'))
out['setup.g2.0'] = ''.join(rect(20 + (k % 4) * 191, 15 + (k // 4) * 144, 185, 138, CREAM, 8) + ''.join(lab(112 + (k % 4) * 191, 55 + (k // 4) * 144 + j * 34, t, 25) for j, t in enumerate(s)) for k, s in enumerate(SQ))
def feel(q=True):
    return pot(400, 440, 1.3) + stem('M400,420 L400,110', 20, LITE) + ''.join(leaf(400 + s * 66, y, 52, 26, -s * 22, GREEN) for y, s in ((120, 1), (160, -1), (380, 1))) + leaf(400, 76, 22, 44, 0, GREEN) + thin(790, 300, 560, 285, INK, 62) + thin(790, 300, 560, 285, SKIN, 54) + thin(560, 268, 428, 252, INK, 36) + thin(560, 268, 428, 252, SKIN, 28) + thin(560, 306, 428, 292, INK, 36) + thin(560, 306, 428, 292, SKIN, 28) + lab(190, 260, 'hard or soft?', 30)
out['setup.g2.2'] = feel(); out['setup.a1.1'] = feel()
# ---- steps: Stem Test
ST = lambda x0, x1, y, w, f: stem(f'M{x0},{y} L{x1},{y}', w, f)
out['setup.e1.1'] = ST(70, 730, 400, 50, LITE) + path('M330,20 L330,240 Q334,330 400,366 Q456,330 460,240 L460,20Z', SKIN) + path('M362,290 Q366,352 400,366 Q432,352 436,290 Q400,262 362,290Z', '#f6d9c4') + red(560, 180, 560, 330, 8) + lab(640, 260, 'press', 28) + lab(640, 294, 'gently', 28) + lab(400, 510, 'Is there a mark afterwards?', 30)
out['setup.e1.2'] = ST(150, 650, 260, 26, LITE) + hand(150, 300, 1.2) + hand(650, 300, 1.2) + red(70, 180, 70, 300, 8) + red(730, 180, 730, 300, 8) + red(400, 210, 400, 120, 8) + lab(400, 90, 'bend slowly, then let go of one end', 28) + lab(400, 500, 'springs back?   snaps?   stays bent?', 28)
out['setup.e1.3'] = stem('M330,440 L330,140', 22, LITE) + hand(330, 440, 1.3) + peg(330, 90, 1.3) + red(430, 60, 365, 76) + lab(440, 62, 'the same clothes peg', 27, a='start') + dashed([(250, 140), (250, 400)], '#7a7f92') + lab(140, 260, 'about', 26) + lab(140, 294, '20 cm', 26) + lab(590, 260, 'Count to ten.', 30) + lab(590, 310, 'Stays up,', 27) + lab(590, 346, 'or bends over?', 27) + lab(590, 490, 'Hold only', 26) + lab(590, 524, 'the bottom end.', 26)
cols = ('stem', 'nail mark?', 'bend', 'stays up?', 'woody or', 'kind'); xs = (20, 150, 290, 410, 550, 690, 780)
b = rect(20, 90, 760, 420, CREAM, 4) + rect(550, 90, 230, 420, '#ffe9a8', 0) + ''.join(thin(x, 90, x, 510, INK, 3) for x in xs) + ''.join(thin(20, y, 780, y, INK, 3) for y in (180, 262, 344, 426)) + ''.join(lab((xs[k] + xs[k + 1]) / 2, 130, c, 23) for k, c in enumerate(cols)) + lab(620, 162, 'soft?', 23) + lab(735, 162, 'of plant', 23) + ''.join(lab((xs[k] + xs[k + 1]) / 2, 234 + r * 82, '✓', 30, '#0f766e') for k in range(4) for r in range(4)) + ''.join(qm(x, 236 + r * 82, 34) for x in (620, 735) for r in range(4))
out['setup.e1.4'] = b + lab(300, 60, 'done', 27) + lab(665, 60, 'fill in now', 27)
out['setup.e1.5'] = tell('I saw'); out['setup.e2.4'] = tell('I measured'); out['setup.e3.4'] = tell('I smelled')
# ---- steps: Shade Detective
def place(x, pic, t): return pic + qm(x, 120) + lab(x, 560, t, 25)
out['setup.e2.0'] = f'<rect width="800" height="470" fill="{SKY}"/>' + soil(470, '#cbb78c') + sun(200, 50, 28) + place(100, '', 'sunny ground') + place(300, el(300, 485, 90, 16, '#a08f68').replace('class="o"', '') + tree(300, 470, 1.15), 'big tree') + place(510, el(510, 485, 80, 14, '#a08f68').replace('class="o"', '') + shrub(510, 470, .8), 'shrub') + place(700, el(700, 485, 80, 14, '#a08f68').replace('class="o"', '') + brella(700, 470, .65), 'umbrella')
out['setup.e2.1'] = f'<rect width="800" height="330" fill="{SKY}"/>' + soil(330, '#d8c79a') + sun(150, 80, 40) + el(620, 440, 200, 110, '#a3926a').replace('class="o"', '') + tree(640, 400, 1.5) + thermo(200, 440, 1) + thermo(600, 470, .9) + red(330, 400, 430, 420, 8) + lab(200, 520, '1. sun, 3 minutes', 27) + lab(600, 585, '2. tree, 3 minutes', 27)
out['setup.e2.2'] = f'<rect width="800" height="330" fill="{SKY}"/>' + soil(330, '#d8c79a') + sun(400, 70, 36) + el(200, 440, 170, 70, '#a3926a').replace('class="o"', '') + el(610, 440, 170, 70, '#a3926a').replace('class="o"', '') + brella(200, 400, 1.1) + shrub(610, 410, 1.5) + thermo(210, 450, .9) + thermo(620, 455, .9) + lab(200, 545, 'umbrella, 3 minutes', 27) + lab(610, 545, 'shrub, 3 minutes', 27)
out['setup.e2.3'] = ''.join(rect(30 + k * 190, 190, 170, 190, CREAM, 8) + lab(115 + k * 190, 260, 'place: ___', 25) + lab(115 + k * 190, 330, '___ °C', 30) for k in range(4)) + lab(115, 130, 'hottest', 30) + lab(685, 130, 'coolest', 30) + red(200, 120, 600, 120, 8) + lab(400, 450, 'Write your own numbers.', 28) + lab(400, 490, '°C means degrees Celsius.', 26)
out['setup.e3.2'] = ''.join(rect(120 + k * 200, 200, 160, 190, CREAM, 12) + lab(200 + k * 200, 325, n, 90) for k, n in enumerate('134')) + f'<circle cx="400" cy="295" r="128" fill="none" stroke="{RED}" stroke-width="9"/>' + lab(400, 110, 'middle score: 3', 32) + red(140, 460, 660, 460, 7) + lab(400, 510, 'smallest to biggest', 28)
b = soil(480) + ''.join(herb(x, 480, s, 5) for x, s in ((230, 1.5), (330, 1.9), (430, 1.5))) + ''.join(circ(70 + k * 20, 440 - (k % 2) * 8, 15, '#9ad06a') for k in range(5)) + circ(152, 430, 17, '#e8743b') + dot(157, 426, 4) + qm(110, 380)
b += rect(600, 330, 140, 84, '#f4efe2', 30) + ''.join(rect(x, 405, 14, 75, '#f4efe2', 4) for x in (614, 640, 696, 720)) + path('M610,345 L560,270 L600,262 L640,335Z', '#f4efe2') + el(560, 262, 36, 20, '#f4efe2', 20) + path('M585,246 Q600,200 626,206', 'none', 8) + dot(552, 256, 4) + el(590, 262, 20, 8, '#d9cdb0', 30) + path('M534,276 l-6,22', 'none', 4)
out['setup.e3.3'] = b + qm(555, 190) + lab(330, 70, 'a mint plant', 28)
# ---- steps: activities
out['setup.a1.2'] = ''.join(thin(190 + k * 50, 180, 190 + k * 50, 340, INK, 11) for k in range(4)) + thin(150, 340, 380, 180, RED, 11) + lab(265, 420, '5 plants', 32) + ''.join(thin(530 + k * 50, 180, 530 + k * 50, 340, INK, 11) for k in range(2)) + lab(555, 420, '2 plants', 32) + lab(265, 130, 'the fifth goes across', 27) + lab(400, 520, '5 + 2 = 7 plants in this row', 32)
b = rect(150, 40, 500, 520, CREAM, 6) + thin(400, 40, 400, 560, INK, 3)
for k, (t, p) in enumerate((('tree', tree(215, 132, .28)), ('shrub', shrub(215, 236, .42)), ('herb', herb(215, 340, .45, 4)), ('climber', sc(winder(0, 200, 0, 18, 3, 8), 215, 372, .36)), ('creeper', creeper(170, 262, 540, .7).replace('rx="18', 'rx="9')))): b += p + lab(325, 100 + k * 104, t, 27) + qm(525, 108 + k * 104, 46) + (thin(150, 144 + k * 104, 650, 144 + k * 104, INK, 3) if k < 4 else '')
out['setup.a1.3'] = b
BOX = ('food', 'medicine', 'wood', 'cloth, rope', 'shade', 'other')
out['setup.a2.2'] = rect(60, 40, 680, 520, CREAM, 6) + thin(400, 40, 400, 560, INK, 4) + thin(60, 213, 740, 213, INK, 4) + thin(60, 386, 740, 386, INK, 4) + ''.join(lab(80 + (k % 2) * 340, 82 + (k // 2) * 173, t, 28, a='start') + circ(335 + (k % 2) * 340, 160 + (k // 2) * 173, 36, '#ffe9a8') + qm(335 + (k % 2) * 340, 173 + (k // 2) * 173, 38) + rlines(85 + (k % 2) * 340, 125 + (k // 2) * 173, 190, 2, 36) for k, t in enumerate(BOX))
out['setup.a2.3'] = rect(0, 380, 800, 220, '#d9a866', 0) + el(330, 400, 210, 84, '#fff') + el(330, 396, 150, 54, '#eef1f5') + path('M590,290 L720,290 L704,420 L606,420Z', '#fff') + path('M716,312 q50,10 -6,70', 'none', 10) + qm(330, 415, 74) + qm(655, 375, 64) + lab(400, 110, 'no plants in the world', 30) + lab(400, 150, 'What is left to eat and drink?', 27)
out['setup.a3.1'] = f'<rect width="800" height="520" fill="{SKY}"/>' + soil(520, '#8fb872') + path('M210,520 Q250,420 250,0 L530,0 Q530,420 575,520Z', WOOD2) + ''.join(thin(290 + k * 50, 20, 286 + k * 54, 500, '#5f3c1c', 4) for k in range(5)) + path('M249,262 Q390,292 531,262', 'none', 12, '#fff6e0') + circ(400, 284, 22, SKIN) + W(390, 346, 'ends meet here', 25) + kid(665, 520, 1.55, '#4aa3df', 'down', False) + dashed([(540, 266), (735, 266)], RED, 5) + lab(665, 90, "grown-up's", 25) + lab(665, 122, 'chest height', 25) + thin(120, 520, 120, 266, INK, 4) + thin(104, 266, 136, 266, INK, 4) + lab(60, 390, '1.3 to', 25) + lab(60, 422, '1.4 m', 25)
out['setup.a3.2'] = rect(0, 200, 800, 400, '#d9b98a', 0) + thin(70, 290, 660, 290, INK, 14) + thin(70, 290, 660, 290, '#fff6e0', 8) + circ(70, 290, 20, SKIN) + circ(660, 290, 20, SKIN) + rect(70, 340, 690, 70, '#f6c744', 4) + ''.join(thin(70 + k * 43, 340, 70 + k * 43, 364, INK, 3) for k in range(1, 16)) + ''.join(lab(70 + k * 215 + (14 if k == 0 else 0), 396, str(k * 50), 24) for k in range(4)) + dashed([(660, 312), (660, 340)], RED, 4) + lab(400, 90, 'the string, straight and not stretched', 28) + red(400, 110, 400, 270) + lab(400, 470, 'How many centimetres?', 30) + lab(400, 510, 'How many fives in that?', 30)
bp = lambda x, y, s=1: g(path('M-32,0 L-26,-230 L26,-230 L32,0Z', '#b7c96a') + path('M-10,0 Q-16,-120 -6,-230 M12,0 Q18,-120 8,-230', 'none', 4, '#7f9440') + ''.join(g(path('M0,0 Q-44,-90 0,-210 Q44,-90 0,0Z', GREEN) + thin(0, 0, 0, -200, DARK, 4), 0, -226, 1, r) for r in (-88, 88, -56, 56, -25, 25, 0)), x, y, s)
out['setup.a4.0'] = f'<rect width="800" height="520" fill="{SKY}"/>' + soil(520, '#a9744a') + bp(230, 520, 1.1) + rect(182, 330, 96, 80, 'none', 4).replace(INK, RED) + red(290, 370, 430, 370, 8) + rect(450, 270, 260, 190, '#b7c96a', 20) + el(710, 365, 36, 95, '#9aae52') + ''.join(path(f'M460,{y} Q580,{y + 10} 690,{y}', 'none', 4, '#7f9440') for y in (310, 360, 410)) + qm(710, 388, 60) + lab(590, 230, 'a piece of the trunk', 27) + lab(230, 565, 'banana plant', 27)
tw = lambda x, y, r: g(rect(-120, -20, 240, 40, WOOD2, 6) + el(122, 0, 14, 22, '#e6bd84'), x, y, 1, r)
out['setup.a4.3'] = tw(200, 210, -12) + g(tw(0, 0, 0), 520, 210, 1, 192) + lab(360, 110, 'the twig, broken in two', 28) + rect(250, 340, 250, 130, '#b7c96a', 16) + el(500, 405, 28, 65, '#dcecb0') + el(500, 405, 17, 42, '#c5df93') + el(500, 405, 8, 20, '#fff8dc') + lab(375, 515, 'the banana piece', 28) + lab(660, 400, 'Same inside,', 26) + lab(660, 434, 'or different?', 26)
b = f'<rect width="800" height="520" fill="{SKY}"/>' + soil(520, '#a9744a') + bp(250, 520, 1.15) + ''.join(el(300 + (k % 3) * 16, 300 + (k // 3) * 22, 20, 9, '#e8d44a', 60) for k in range(9)) + path('M262,262 Q300,266 312,292', 'none', 7, '#7f9440')
out['setup.a4.4'] = b + lab(520, 110, 'leaves', 28) + lab(470, 318, 'bananas', 28) + thin(400, 308, 350, 312, INK, 3) + lab(455, 450, 'trunk', 28) + thin(414, 442, 292, 442, INK, 3) + path('M590,250 q40,-40 80,0 t-80,40 t80,40 t-80,40', 'none', 20, '#8c6a30') + path('M590,250 q40,-40 80,0 t-80,40 t80,40 t-80,40', 'none', 10, '#d9b06a') + lab(635, 190, 'a rope', 28) + qm(700, 440, 60)
b = ''.join(rect(20 + k * 154, 60, 140, 190, '#fff', 8) + circ(90 + k * 154, 150, 42, '#cf6f43') + circ(90 + k * 154, 150, 34, '#f0dfb8') + lab(90 + k * 154, 232, t, 24) for k, t in enumerate(('0 min', '30 min', '60 min', '90 min', '120 min')))
out['setup.a5.2'] = b + qm(90, 165, 40) + ''.join(qm(90 + k * 154, 165, 40) for k in range(1, 5)) + red(40, 285, 760, 285, 6) + paper(180, 320, 440, 240) + circ(400, 440, 26, '#cf6f43') + lab(400, 490, 'pot', 24) + lab(400, 356, 'one dot for each photo', 26) + lab(400, 545, 'then join them in order', 25)
b = f'<rect width="800" height="500" fill="{SKY}"/>' + soil(500) + rect(40, 20, 720, 480, '#f0dcc0', 0) + rect(320, 70, 170, 130, '#9fd2ee', 4) + thin(405, 70, 405, 200, INK, 4) + thin(40, 200, 760, 200, RED, 3).replace('/>', ' stroke-dasharray="12 10"/>') + stem('M180,500 L180,400', 12, WOOD) + ''.join(leaf(180 + d, 385 - abs(d) / 3, 24, 13, -d, GREEN) for d in (-30, 30, 0)) + rect(600, 200, 10, 300, '#d9a866', 3) + stem('M605,500 C625,480 590,460 605,440 C622,420 590,410 605,395', 7, GREEN) + leaf(630, 460, 18, 11, -20, GREEN) + leaf(580, 420, 18, 11, 20, GREEN)
out['setup.a5.3'] = b + lab(180, 180, 'up to here?', 25) + W(180, 550, 'young tree') + W(605, 550, 'young climber') + qm(180, 320) + qm(660, 320)
bunch = lambda x0, x1, y: ''.join(path(f'M{x0},{y + k * 7} Q{(x0 + x1) / 2},{y + k * 11 + (k % 3) * 5} {x1},{y + k * 7}', 'none', 4, ('#c9a05a', '#a87f3c')[k % 2]) for k in range(-4, 5))
out['setup.a6.0'] = bunch(120, 680, 180) + bunch(120, 680, 380) + lab(400, 100, 'bunch 1: twist this one', 29) + lab(400, 300, 'bunch 2: leave this one loose', 29) + lab(400, 490, 'the same amount of fibre in each', 27) + red(130, 520, 670, 520, 5, INK) + red(670, 520, 130, 520, 5, INK) + lab(400, 565, 'about 50 cm', 26)
twist = lambda x0, x1, y: rect(x0, y - 15, x1 - x0, 30, '#c9a05a', 14) + ''.join(thin(x0 + 14 + k * 24, y + 13, x0 + 30 + k * 24, y - 13, '#8a6428', 4) for k in range(int((x1 - x0) / 24) - 1))
out['setup.a6.1'] = lab(60, 60, '1. Twist one way', 30, a='start') + twist(150, 620, 150) + circ(140, 150, 32, SKIN) + circ(630, 150, 32, SKIN) + path('M690,90 A66,66 0 0 1 690,212', 'none', 8, RED) + poly([(690, 196), (668, 214), (698, 228)], RED) + thin(0, 285, 800, 285, '#c9c2b0', 4) + lab(60, 335, '2. Bring the two ends together', 30, a='start') + path('M300,420 C560,380 700,470 560,500 C480,515 380,490 300,500', 'none', 30, '#c9a05a') + path('M300,420 C560,380 700,470 560,500 C480,515 380,490 300,500', 'none', 4, '#8a6428') + circ(280, 420, 30, SKIN) + circ(280, 500, 30, SKIN) + lab(700, 560, 'let go here', 27) + red(680, 535, 625, 485)
def hang(x, pic): return thin(x - 60, 60, x + 60, 60, INK, 12) + path(f'M{x},60 l0,20', 'none', 6) + pic + path(f'M{x - 46},330 L{x + 46},330 L{x + 36},420 L{x - 36},420Z', '#4aa3df') + path(f'M{x - 40},330 Q{x},280 {x + 40},330', 'none', 6) + red(x + 96, 300, x + 40, 318) + circ(x + 112, 290, 14, '#f2c14e') + rect(x - 100, 500, 200, 54, '#e0569a', 24)
out['setup.a6.2'] = hang(200, ''.join(path(f'M200,80 Q{200 + k * 9},180 200,300', 'none', 4, '#a87f3c') for k in range(-4, 5))) + hang(570, rect(560, 80, 20, 220, '#c9a05a', 8) + ''.join(thin(561, 104 + k * 22, 579, 92 + k * 22, '#8a6428', 4) for k in range(9))) + lab(80, 190, 'loose', 27) + lab(470, 190, 'rope', 27) + lab(200, 590, 'cushion', 25) + lab(570, 590, 'cushion', 25) + lab(385, 400, 'same bag,', 25) + lab(385, 432, 'coins one', 25) + lab(385, 464, 'by one', 25)
lens = lambda x, y, r=90: circ(x, y, r, '#eaf6fb') + thin(x + r * .7, y + r * .7, x + r * 1.5, y + r * 1.5, INK, 22)
out['setup.a6.3'] = rect(60, 330, 360, 170, '#b98b4a', 10) + ''.join(thin(70 + k * 18, 332, 76 + k * 18, 498, '#8a6428', 3) for k in range(19)) + path('M520,260 L740,260 L724,500 L536,500Z', '#d6b57a') + path('M570,260 Q630,140 690,260', 'none', 12, '#8a6428') + ''.join(thin(530, y, 732, y, '#a8834a', 2) for y in range(280, 498, 20)) + lens(330, 200) + ''.join(path(f'M{258 + k * 16},{170 + k * 5} q50,40 100,20', 'none', 4, '#8a6428') for k in range(4)) + lab(240, 550, 'doormat', 28) + lab(630, 550, 'bag', 28) + lab(150, 80, 'single fibres?', 27)
out['setup.a7.0'] = rect(70, 30, 660, 400, CREAM, 6) + ''.join(pot(160 + k * 122, 290, .62) + lab(160 + k * 122, 250, '?', 46, RED) for k in range(5)) + lab(400, 110, 'My garden: five useful plants', 30) + ''.join(g(rect(-60, -14, 100, 28, c, 4) + poly([(40, -14), (74, 0), (40, 14)], c), 150 + k * 170, 510, 1, -14) for k, c in enumerate(('#5fae4a', '#d93a2b', '#8c5a2b', '#f6c744')))
out['setup.a7.1'] = rect(120, 30, 560, 540, CREAM, 6) + pot(400, 290, 1) + herb(400, 276, 1.4, 4) + lab(170, 460, 'name:', 30, a='start') + thin(290, 462, 620, 462, INK, 4) + lab(170, 530, 'part we use:', 30, a='start') + thin(370, 532, 620, 532, INK, 4)
big_leaf = 'M400,520 L372,480 L340,484 L330,446 L296,440 L296,398 L264,380 L276,338 L252,306 L276,272 L268,230 L306,212 L316,170 L356,166 L400,90 L444,166 L484,170 L494,212 L532,230 L524,272 L548,306 L524,338 L536,380 L504,398 L504,440 L470,446 L460,484 L428,480Z'
out['setup.a8.0'] = path(big_leaf, GREEN) + thin(400, 110, 400, 580, DARK, 8) + ''.join(thin(400, y, 400 + s * 96, y - 50, DARK, 4) for y in (230, 300, 370, 440) for s in (1, -1)) + f'<circle cx="520" cy="290" r="110" fill="#ffffff" fill-opacity=".35" stroke="{INK}" stroke-width="12"/>' + thin(598, 368, 690, 470, INK, 24) + lab(130, 200, 'What shape?', 27) + lab(130, 270, 'What colours?', 27) + lab(130, 340, 'What edge?', 27) + lab(130, 410, 'How does it feel?', 25)
out['setup.p1.2'] = pot(300, 460, 1.2) + stem('M300,440 L300,170', 14, WOOD) + ''.join(leaf(300 + s * 60, y, 50, 24, -s * 20, GREEN) for y, s in ((380, 1), (340, -1), (290, 1), (250, -1))) + stem('M300,170 L300,80', 9, LITE) + leaf(276, 110, 20, 11, 30, LITE) + leaf(324, 100, 20, 11, -30, LITE) + leaf(300, 62, 11, 18, 0, LITE) + rect(390, 50, 54, 360, '#f6c744', 4) + ''.join(thin(390, 170 - k * 24, 412, 170 - k * 24, INK, 3) for k in range(5)) + ''.join(thin(390, 194 + k * 24, 412, 194 + k * 24, INK, 3) for k in range(9)) + dashed([(310, 170), (390, 170)], RED) + dashed([(310, 50), (390, 50)], RED) + lab(560, 100, 'new shoot:', 28, a='middle') + lab(560, 140, 'how many cm?', 28)
def frame(x, t, pic): return rect(x, 70, 350, 420, CREAM, 8) + lab(x + 175, 120, t, 31) + pic
out['setup.p1.3'] = frame(30, 'Day 1', pot(205, 370, .9) + herb(205, 356, 1.2, 4)) + frame(420, 'Day 21', rect(470, 160, 250, 290, 'none', 14).replace('class="o"', f'fill-opacity="0" stroke="{RED}" stroke-width="5" stroke-dasharray="14 12"') + qm(595, 330, 80)) + lab(400, 550, 'Stand in the same spot both times.', 29)
out['setup.p1.4'] = rect(110, 30, 580, 540, CREAM, 14) + lab(400, 85, 'Plant friend card', 34) + ''.join(lab(150, 160 + k * 88, t, 29, a='start') + thin(370, 162 + k * 88, 650, 162 + k * 88, INK, 4) for k, t in enumerate(('name', 'kind', 'uses', 'visitors', 'what changed')))
out['setup.c1.1'] = paper(40, 60, 340, 430) + paper(420, 60, 340, 430) + pot(210, 370, .9) + ''.join(thin(210 + d, 356, 210, 120, '#b98752', 10) for d in (-46, 0, 46)) + circ(210, 136, 12, RED) + pot(590, 370, .9) + thin(545, 356, 530, 110, '#b98752', 10) + thin(635, 356, 650, 110, '#b98752', 10) + ''.join(thin(531 + k * 2, 130 + k * 42, 649 - k * 2, 130 + k * 42, '#4aa3df', 5) for k in range(6)) + ''.join(thin(556 + k * 24, 120, 560 + k * 20, 350, '#4aa3df', 5) for k in range(4)) + lab(95, 105, 'idea 1', 27) + lab(475, 105, 'idea 2', 27) + lab(400, 545, 'Where would your plant hold on?', 29)
b = rect(300, 300, 250, 190, '#c9a06a', 4) + ''.join(thin(330 + k * 48, 300, 330 + k * 48, 490, '#fff6e0', 5) for k in range(5)) + ''.join(leaf(330 + (k % 5) * 48, 330 + (k // 5) * 46, 18, 11, (-20, 20)[k % 2], GREEN) for k in range(18)) + rect(200, 490, 480, 26, WOOD2, 4)
out['setup.c2.3'] = kid(110, 560, 1.35, '#f29a38', 'right') + b + lab(430, 100, 'which plants?', 28) + lab(430, 145, 'why do they fit?', 28) + lab(430, 190, 'when will there be shade?', 28)
# ---- things needed (two old ones showed the result)
out['flow.e1'] = ST(70, 420, 90, 18, WOOD) + ST(70, 420, 175, 14, LITE) + ST(70, 420, 255, 11, '#7cc455') + ST(70, 420, 345, 20, '#9ad06a') + lab(245, 52, 'twig', 26) + lab(245, 142, 'mint', 26) + lab(245, 226, 'coriander or methi', 26) + lab(245, 312, 'money plant', 26) + peg(560, 120, 1.5) + lab(640, 110, 'peg', 26) + lens(600, 290, 62) + lab(600, 205, 'hand lens', 26) + rect(70, 420, 420, 150, CREAM, 4) + ''.join(thin(70 + k * 84, 420, 70 + k * 84, 570, INK, 3) for k in range(1, 5)) + thin(70, 470, 490, 470, INK, 3) + thin(70, 520, 490, 520, INK, 3) + lab(280, 408, 'results table', 25) + g(rect(-90, -11, 150, 22, '#f6c744', 3) + poly([(60, -11), (94, 0), (60, 11)], '#e6bd84'), 640, 500, 1, -20) + lab(640, 570, 'pencil', 26)
out['flow.e2'] = thermo(230, 130, 1.3) + lab(230, 220, 'thermometer', 27) + brella(590, 300, .95) + lab(590, 340, 'umbrella', 27) + clock(140, 370, '') + lab(140, 455, 'timer', 27) + rect(260, 400, 270, 140, CREAM, 4) + thin(390, 400, 390, 540, INK, 3) + thin(260, 446, 530, 446, INK, 3) + thin(260, 492, 530, 492, INK, 3) + lab(395, 578, 'results table', 26) + g(rect(-80, -10, 140, 20, '#f6c744', 3) + poly([(60, -10), (90, 0), (60, 10)], '#e6bd84'), 660, 460, 1, -20) + lab(660, 535, 'pencil', 26)

# the story picture: pepper climbing a jackfruit trunk
def heartleaf(x, y, s, rot): return g(path('M0,0 C-34,-18 -50,24 -36,56 C-26,80 -8,96 0,112 C8,96 26,80 36,56 C50,24 34,-18 0,0Z', GREEN) + thin(0, 4, 0, 96, DARK, 3) + ''.join(path(f'M0,8 Q{k * 26},40 {k * 12},84', 'none', 2.5) for k in (-1, 1)), x, y, s, rot)
def berries(x, y, n=8): return stem(f'M{x},{y - 14} L{x},{y + n * 15}', 4) + ''.join(circ(x + dx, y + k * 15, 9, RED if (k * 3 + dx) % 11 == 0 else LITE) for k in range(n) for dx in (-9, 9))
def jackfruit(x, y): return stem(f'M{x},{y - 30} L{x},{y}', 12, WOOD2) + el(x, y + 74, 54, 78, '#b9b83f') + ''.join(dot(x + dx + (r % 2) * 9, y + 18 + r * 16, 3.5, '#6f7420') for r in range(8) for dx in range(-36, 37, 18) if (dx + 9) ** 2 / 46 ** 2 + (r * 16 - 56) ** 2 / 70 ** 2 < .9)
b = f'<rect width="800" height="520" fill="{SKY}"/>' + soil(520) + path('M300,540 Q322,480 320,-10 L480,-10 Q478,480 500,540Z', WOOD) + ''.join(path(d, 'none', 3, WOOD2) for d in ('M350,40 q-8,60 4,120', 'M452,120 q10,60 -2,130', 'M346,330 q-8,60 2,120', 'M450,400 q8,50 0,90'))
b += jackfruit(256, 300) + thin(314, 270, 256, 272, INK, 16) + thin(314, 270, 256, 272, WOOD2, 9)
b += stem('M420,530 C420,470 372,440 384,380 C396,320 440,300 424,230 C410,170 372,150 388,90 C396,50 420,30 416,-10', 10)
b += ''.join(heartleaf(x, y, .8, r) for x, y, r in ((410, 470, -70), (380, 420, 62), (392, 346, -66), (428, 268, 58), (424, 224, -72), (388, 142, 64), (388, 96, -60), (412, 40, 60)))
b += ''.join(stem(f'M{x},{y} Q{x + d},{y - 8} {x + d},{y + 16}', 4) + berries(x + d, y + 24, n) for x, y, d, n in ((386, 372, -28, 7), (428, 250, 34, 8), (384, 120, -30, 7)))
out['intro'] = b + lab(650, 130, 'a pepper plant,', 27) + lab(650, 164, 'climbing', 27) + thin(540, 124, 452, 112) + lab(646, 330, 'pepper berries', 27) + thin(550, 322, 478, 322) + lab(130, 130, 'the trunk of a', 27) + lab(130, 164, 'jackfruit tree', 27) + thin(222, 172, 336, 226) + lab(130, 470, 'a jackfruit', 27) + thin(170, 442, 222, 420)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))
    print(len(out))

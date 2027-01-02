"""Drawings for sci.animals.animal-bodies.L3: python3 rw_animal_bodies_l3.py <out folder>"""
import sys, os, math, random
O = sys.argv.pop() if len(sys.argv) > 1 else '.'
sys.argv.append(O)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
INK = '#1f2440'
NS = {}
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'insects_l3.py')).read().split('def ant(')[0]
exec(compile(src, 'insects_l3', 'exec'), NS)
wrap, circ, dot, line, poly, el = (NS[k] for k in ('wrap', 'circ', 'dot', 'line', 'poly', 'el'))
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def flat(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def path(d, f='none', w=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def big(x, y, s, size=28, col=INK, a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins, Arial, sans-serif" font-weight="600" font-size="{size}" fill="{col}">{s}</text>'
def arr(x1, y1, x2, y2, col='#d23c2a', w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6
    p = [(x2, y2)] + [(x2 - h * math.cos(a + s * .5), y2 - h * math.sin(a + s * .5)) for s in (-1, 1)]
    return path(f'M{x1},{y1} L{x2 - h * .7 * math.cos(a):.0f},{y2 - h * .7 * math.sin(a):.0f}', 'none', w, col) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def lead(x1, y1, x2, y2): return path(f'M{x1},{y1} L{x2},{y2}', 'none', 3) + dot(x2, y2, 5)
def save(k, b, bg='#fff6e0'): open(f'{O}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b))
def g(b, x, y, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'
OX, CO, BLOOD, SKIN, HAIR, SHIRT, PINK, WATER, SOIL, TEAL = '#2f7fd6', '#77727f', '#d9453a', '#b9774a', '#2a2140', '#f39a3a', '#f29ab5', '#cfe8f5', '#96653f', '#0f9a8a'
TABLE = flat(0, 430, 800, 170, '#ecd2a0') + path('M0,430 L800,430')
def o2(x, y): return circ(x, y, 10, OX)
def co(x, y): return circ(x, y, 10, CO)
def q(x, y, s=90): return big(x, y, '?', s, '#d23c2a')

def head(shut=False, mouth='M-22,36 Q0,54 22,36', blind=False):  # face, about 70 in radius
    b = circ(62, -40, 26, HAIR) + circ(0, 0, 70, SKIN) + path('M-70,-8 Q-64,-76 0,-76 Q64,-76 70,-8 Q40,-44 -10,-42 Q-50,-40 -70,-8 Z', HAIR)
    if blind: b += path('M-71,-18 L71,-18 L71,12 L-71,12 Z', '#a83246')
    elif shut: b += path('M-36,2 Q-25,12 -14,2 M14,2 Q25,12 36,2')
    else: b += dot(-25, 0, 7) + dot(25, 0, 7)
    return b + path(mouth, 'none', 4)
def body(f=SHIRT): return path('M-75,210 L-75,110 Q-70,72 0,72 Q70,72 75,110 L75,210 Z', f)
def arm(d, col=SHIRT): return path(d, 'none', 34, INK) + path(d, 'none', 27, col)
def hand(x, y): return circ(x, y, 17, SKIN)

def fish(x=0, y=0, s=1, lifted=True):  # faces right
    b = poly([(-235, 0), (-320, -80), (-300, 0), (-320, 80)], '#8fa9bd') + path('M-60,-98 L20,-150 L70,-92 Z', '#8fa9bd') + path('M-40,92 L-70,140 L20,100 Z', '#8fa9bd')
    b += path('M-245,0 Q-120,-130 60,-105 Q190,-85 250,-5 L225,8 L246,18 Q180,95 50,105 Q-120,125 -245,0 Z', '#b9cddd')
    b += circ(175, -28, 20, '#fff') + dot(179, -28, 10)
    for i in range(4):
        for j in range(3): b += path(f'M{-180 + 52 * i},{-45 + 45 * j} q14,16 0,32', 'none', 3, '#7f9ab0')
    if lifted:
        b += path('M105,-78 Q50,0 105,80 Q140,0 105,-78 Z', '#7c1f1f')
        for i in range(9): b += path(f'M{112 - abs(4 - i) * .5},{-58 + i * 14.5} L{84 + abs(4 - i) * 4},{-54 + i * 14.5}', 'none', 7, '#ef5a4a')
        b += path('M105,-78 Q62,-92 30,-60 Q18,-20 62,18 Q66,-36 105,-78 Z', '#a5bccd')
    else: b += path('M105,-78 Q50,0 105,80')
    return g(b, x, y, s)
def worm(d, w=36): return path(d, 'none', w + 8, INK) + path(d, 'none', w, '#e08a86') + path(d, 'none', w, '#c76f6c', 'stroke-dasharray="3 22" stroke-linecap="butt"').replace('stroke-linecap="round"', '', 1)
def crumbs(seed, x0, y0, x1, y1, n=40):
    r = random.Random(seed); return ''.join(el(r.randint(x0, x1), r.randint(y0, y1), r.randint(8, 20), r.randint(6, 13), '#7c5030', 0).replace('class="o"', '') for _ in range(n))

# ---- intro and summary
b = flat(0, 0, 400, 340, '#bfe0f2') + fish(200, 180, .5, False) + path('M40,300 q10,-50 0,-90 M70,310 q-10,-40 4,-70', 'none', 8, '#4c9a55') + big(200, 50, 'under water')
b += flat(400, 0, 400, 340, SOIL) + crumbs(3, 420, 80, 780, 320) + worm('M470,200 Q530,130 590,200 T720,190') + big(600, 50, 'in the soil', 28, '#fff')
b += flat(0, 340, 800, 260, '#3c4778') + big(150, 400, 'fast asleep', 28, '#fff') + rect(250, 500, 510, 90, '#efe3c8', 20) + el(360, 480, 95, 42, '#fff') + g(head(True, 'M-10,38 Q0,44 10,38'), 375, 455, .8, -80)
b += path('M440,590 L440,470 Q520,425 620,440 Q740,455 755,590 Z', '#5f9dd1') + path('M0,340 L800,340 M400,0 L400,340', 'none', 5)
save('hook', b)
def quad(i, body_, t): x, y = (i % 2) * 400, (i // 2) * 300; return g(body_, x, y) + big(x + 200, y + 282, t, 26)
p1 = g(head() + body() + arm('M60,120 Q105,180 20,165') + hand(8, 163), 170, 95, .72) + rect(290, 70, 70, 120, '#333a55', 10) + rect(298, 84, 54, 84, '#e6f4f7', 4) + big(325, 134, '1:00', 23)
def bottle(pull=0, s=1):
    h = 40 + pull; r = 34 + pull * .55
    b = path(f'M-26,-170 L-26,-120 Q-80,-95 -80,-40 L-80,120 L80,120 L80,-40 Q80,-95 26,-120 L26,-170 Z', '#dff0f4')
    b += path(f'M-16,-170 L-14,-110 Q{-r},-85 {-r * .95},{-60 + pull} Q0,{20 + pull * 1.3} {r * .95},{-60 + pull} Q{r},-85 14,-110 L16,-170 Z', PINK) + rect(-31, -182, 62, 20, PINK, 8)
    b += path(f'M-84,112 Q0,{124 + pull * 2.2} 84,112 L84,124 Q0,{140 + pull * 2.2} -84,124 Z', TEAL) + rect(-86, 104, 172, 14, '#6b6570', 6)
    return b + path(f'M0,{130 + pull * 1.1} l-8,26 l16,0 Z', TEAL) + circ(0, 160 + pull * 1.1, 9, TEAL)
p2 = g(bottle(), 200, 128, .68)
def glass(x, y, f='#cbe9f8', s=1): return g(path('M-58,-10 L-44,120 L44,120 L58,-10 Z', f) + path('M-66,-85 L-44,120 L44,120 L66,-85', 'none'), x, y, s)
p3 = glass(130, 130) + glass(275, 130) + path('M150,15 L128,225 M295,15 L272,225', 'none', 9, '#d23c2a')
p4 = g(head(blind=True), 200, 85, .85) + ''.join(path(f'M{70 + 65 * i - 26},190 q26,50 52,0 Z', '#cfd6e0') + el(70 + 65 * i, 190, 27, 7, '#fff') for i in range(5))
save('summary', quad(0, p1, 'count') + quad(1, p2, 'build') + quad(2, p3, 'test') + quad(3, p4, 'sniff') + path('M400,0 L400,600 M0,300 L800,300', 'none', 4))

# ---- cards
b = circ(390, 300, 185, '#fbd5c8') + circ(390, 340, 58, '#b894cf') + big(390, 185, 'one cell,', 27) + big(390, 217, 'drawn very large', 27)
b += ''.join(el(x, y, 30, 17, '#ef9a5b', r) for x, y, r in ((290, 290, 30), (480, 270, -30), (300, 385, -20), (480, 395, 20)))
b += rect(30, 145, 130, 54, '#f5c453', 20) + big(95, 181, 'food', 28) + arr(165, 185, 235, 225, '#c98a12') + o2(60, 400) + o2(95, 380) + o2(90, 420) + big(80, 465, 'oxygen', 28, OX) + arr(125, 395, 215, 365, OX)
b += arr(560, 300, 625, 300, '#e0a100', 14) + big(700, 265, 'energy', 30) + big(700, 303, 'to move,', 23) + big(700, 335, 'grow, think', 23) + big(700, 367, 'and stay warm', 23)
save('expl.0', b + big(390, 550, 'the cell joins food with oxygen, slowly', 27))
def grid(x, y, ox, cd):
    b = ''; c = ['o'] * ox + ['c'] * cd + ['n'] * (100 - ox - cd)
    return rect(x, y, 330, 330, '#fff', 10) + ''.join(f'<circle cx="{x + 30 + 30 * (i % 10)}" cy="{y + 30 + 30 * (i // 10)}" r="11" fill="{dict(o=OX, c="#d23c2a", n="#d8d4c6")[k]}"/>' for i, k in enumerate(c))
b = big(205, 50, 'room air', 32) + big(595, 50, 'air you breathe out', 32) + grid(40, 70, 21, 0) + grid(430, 70, 16, 4)
b += big(205, 440, '21 parts oxygen', 27, OX) + big(595, 440, '16 parts oxygen', 27, OX) + big(595, 475, '4 parts carbon dioxide', 27, '#d23c2a') + big(205, 475, 'almost no carbon dioxide', 25, '#d23c2a')
save('expl.1', b + big(400, 530, 'Each square is 100 equal parts of air.', 26) + big(400, 565, 'Grey: nearly all nitrogen.', 26, '#6b675c'))
def lungs(s=1, sac=True):
    L = 'M-22,10 Q-95,-10 -115,110 Q-125,200 -95,210 Q-40,200 -22,160 Z'
    b = path(L, PINK) + path(L.replace('M-22,10 Q-95,-10 -115,110 Q-125,200 -95,210 Q-40,200 -22,160 Z', 'M22,10 Q95,-10 115,110 Q125,200 95,210 Q40,200 22,160 Z'), PINK)
    b += path('M0,-110 L0,45 M0,45 L-55,85 M0,45 L55,85', 'none', 24) + path('M0,-110 L0,45 M0,45 L-55,85 M0,45 L55,85', 'none', 16, '#dccdb4')
    for k in (-1, 1): b += path(f'M{k * 55},85 L{k * 88},110 M{k * 55},85 L{k * 60},150 M{k * 60},125 L{k * 90},165 M{k * 70},97 L{k * 62},55 M{k * 60},130 L{k * 42},170', 'none', 6, '#c9607f')
    return g(b, 0, 0, s)
b = path('M95,600 L95,300 Q110,235 210,225 L210,180 L310,180 L310,225 Q410,235 425,300 L425,600 Z', SHIRT) + path('M135,600 L135,330 Q140,275 260,272 Q380,275 385,330 L385,600 Z', '#fdeee2')
b += path('M190,60 Q190,20 260,15 Q345,20 340,100 Q338,185 262,190 Q190,185 188,110 L170,112 Q176,85 190,60 Z', SKIN) + path('M188,62 Q190,8 262,8 Q350,12 342,120 Q318,70 270,62 Q225,58 188,62 Z', HAIR) + dot(218, 88, 6)
b += path('M178,112 Q235,105 262,135 L262,290', 'none', 20, INK) + path('M178,112 Q235,105 262,135 L262,290', 'none', 13, '#dccdb4') + g(lungs(.95), 262, 330) + path('M138,565 Q260,500 382,565', 'none', 16, '#b3402f')
b += arr(95, 112, 160, 112, OX) + big(62, 88, 'air', 27, OX)
for t, y, x2, y2 in (('windpipe', 225, 268, 245), ('lungs', 315, 350, 385), ('diaphragm', 545, 350, 542)):
    b += big(470, y + 9, t, 29, a='start') + lead(462, y, x2, y2)
b += circ(675, 345, 108, '#fff') + path('M575,385 Q620,375 650,350', 'none', 16, '#dccdb4') + ''.join(circ(x, y, 24, '#f9c3d2') for x, y in ((660, 300), (700, 285), (735, 315), (690, 330), (730, 360), (665, 360), (700, 395))) + big(675, 488, 'air sacs,', 27) + big(675, 520, 'drawn very large', 25) + path('M345,455 L572,370', 'none', 3, INK, 'stroke-dasharray="8 7"')
save('expl.2', b + big(60, 205, 'nose', 29) + lead(95, 180, 172, 122))
b = circ(330, 300, 225, '#f3b7b0') + path('M330,90 a210,210 0 1,0 1,0 Z', '#fdf3ee', 5)
b += ''.join(path(f'M{330 + 262 * math.cos(a):.0f},{300 + 262 * math.sin(a):.0f} A262,262 0 0,1 {330 + 262 * math.cos(a + 2.2):.0f},{300 + 262 * math.sin(a + 2.2):.0f}', 'none', 46, c) for a, c in ((-1.1, INK),)) + ''.join(path(f'M{330 + 262 * math.cos(a):.0f},{300 + 262 * math.sin(a):.0f} A262,262 0 0,1 {330 + 262 * math.cos(a + 2.2):.0f},{300 + 262 * math.sin(a + 2.2):.0f}', 'none', 38, BLOOD) for a in (-1.1,))
b += path('M180,40 L240,100', 'none', 64, INK) + path('M176,36 L246,106', 'none', 54, '#fdf3ee')
b += o2(330, 170) + o2(290, 205) + o2(400, 205) + arr(420, 215, 560, 235, OX) + o2(583, 242) + co(583, 352) + arr(555, 358, 415, 385, CO) + co(390, 388) + co(330, 440)
b += big(300, 290, 'air inside', 28) + big(300, 325, 'the air sac', 28) + big(695, 180, 'blood', 30, BLOOD) + lead(660, 190, 585, 200) + big(700, 440, 'very thin', 27) + big(700, 472, 'wall', 27) + lead(655, 440, 532, 400)
save('expl.2.0', b + big(395, 585, 'blue: oxygen      grey: carbon dioxide', 25))
def chest(x, big_, t):
    w = 145 if big_ else 125
    b = path(f'M{x - w},130 Q{x - w - 8},320 {x - w},500 L{x + w},500 Q{x + w + 8},320 {x + w},130 Q{x},95 {x - w},130 Z', '#fdeee2') + g(lungs(1.05 if big_ else .8), x, 200 if big_ else 210)
    y = 485 if big_ else 425
    return b + path(f'M{x - w},500 Q{x},{y - (25 if big_ else 50)} {x + w},500 Z', '#c9543f') + big(x, 50, t, 31)
b = chest(200, True, 'breathing in') + chest(600, False, 'breathing out') + arr(225, 75, 225, 125, OX) + arr(625, 128, 625, 78, CO) + arr(325, 395, 325, 445) + arr(705, 430, 705, 380)
save('expl.3', b + big(200, 545, 'diaphragm moves down,', 25) + big(200, 575, 'lungs get bigger', 25) + big(600, 545, 'diaphragm moves up,', 25) + big(600, 575, 'lungs get smaller', 25))
b = fish(380, 300, 1.12) + arr(770, 290, 672, 302, OX, 10) + arr(445, 330, 375, 385, OX, 10)
b += big(680, 130, 'water goes in', 27, OX) + big(680, 162, 'at the mouth', 27, OX) + lead(705, 175, 715, 285) + big(300, 480, 'water goes out from', 27, OX) + big(300, 512, 'under the gill cover', 27, OX) + big(560, 480, 'gills', 30, BLOOD) + lead(550, 452, 490, 340) + big(330, 92, 'gill cover, lifted', 27) + lead(380, 104, 435, 235)
save('expl.4', b, WATER); save('term.7', b, WATER)
def gill(x, y):
    b = path('M0,-190 Q-90,0 0,190', 'none', 46, INK) + path('M0,-190 Q-90,0 0,190', 'none', 38, '#f3e3d3')
    for i in range(13):
        t = i / 12; yy = -180 + 360 * t; xx = -45 * 4 * t * (1 - t) + 18
        b += path(f'M{xx},{yy} L{xx + 290},{yy + (t - .5) * 60}', 'none', 15, INK) + path(f'M{xx},{yy} L{xx + 290},{yy + (t - .5) * 60}', 'none', 10, '#ef4f43')
        b += ''.join(path(f'M{xx + 30 + 24 * k},{yy + (t - .5) * 60 * (30 + 24 * k) / 290 - 9} l0,18', 'none', 3, '#8d1f1b') for k in range(11))
    return g(b, x, y)
b = gill(230, 300)
save('setup.a4.3', b + big(400, 60, 'a small piece of a gill, drawn large', 28) + big(400, 570, 'Which of your towels has a shape like this?', 27), WATER)
b += ''.join(arr(655, yy, 560, yy, OX, 9) for yy in (190, 300, 410)) + big(715, 290, 'water', 29, OX) + big(715, 322, 'flows', 29, OX) + big(715, 354, 'between', 29, OX) + big(400, 50, 'thin red threads, full of blood', 28, BLOOD) + big(140, 560, 'curved bar', 27) + lead(140, 535, 168, 400) + big(520, 560, 'each thread has tiny folds', 26) + lead(470, 535, 440, 452)
save('expl.4.0', b, WATER)
b = flat(0, 0, 400, 600, WATER) + big(200, 60, 'in water', 32) + big(600, 60, 'in air', 32) + path('M400,0 L400,600', 'none', 4)
for x0 in (60, 480):
    b += path(f'M{x0},130 L{x0},450', 'none', 40, INK) + path(f'M{x0},130 L{x0},450', 'none', 32, '#f3e3d3')
b += ''.join(path(f'M72,{150 + 35 * i} Q200,{140 + 35 * i} 340,{150 + 35 * i}', 'none', 14, '#ef4f43') for i in range(9))
b += ''.join(path(f'M492,{150 + 35 * i} Q590,{262 + 9 * i} 745,{300 + 4 * i}', 'none', 14, c) for i in range(9) for c in ('#b3261e' if i % 2 else '#ef4f43',))
save('expl.5', b + big(200, 520, 'the threads spread out,', 26) + big(200, 552, 'water touches them all', 26) + big(600, 520, 'they stick together,', 26) + big(600, 552, 'only the outside is free', 26))
b = flat(0, 0, 800, 130, '#d5ebf7') + flat(0, 130, 800, 470, SOIL) + path('M0,130 L800,130') + crumbs(8, 20, 170, 780, 480, 90) + worm('M110,370 Q220,270 330,350 T540,350 T720,330', 56)
for x, y, x2, y2 in ((200, 205, 215, 278), (360, 235, 355, 318), (500, 250, 510, 340), (640, 225, 635, 300)): b += arr(x, y, x2, y2, '#7cc4ff', 7) + circ(x, y - 12, 11, '#7cc4ff')
b += rect(145, 510, 510, 62, '#fff6e0', 12) + big(400, 550, 'blue: oxygen, going in through the skin', 25) + big(400, 60, 'air', 28)+ big(690, 172, 'damp soil', 28, '#fff')
save('expl.6', b)
def hopper():
    b = path('M170,330 L60,130 L40,420', 'none', 24, INK) + path('M170,330 L60,130 L40,420', 'none', 16, '#5f9f3c')
    b += path('M70,330 Q80,250 300,240 L560,240 L560,385 L300,390 Q110,395 70,330 Z', '#8ccc5c') + el(615, 300, 75, 85, '#7bbf4e') + circ(640, 270, 20, '#fff') + dot(644, 270, 10) + path('M620,218 Q650,120 740,90 M640,222 Q690,150 775,150', 'none', 5)
    b += ''.join(path(f'M{x},385 L{x + 40},450 L{x + 15},520', 'none', 10, '#4c8a30') for x in (380, 470, 540))
    for i in range(8):
        x = 130 + 55 * i
        b += path(f'M{x},345 Q{x + 6},310 {x + 20},275 M{x + 8},305 L{x - 8},275 M{x + 14},290 L{x + 38},300 M{x + 6},312 L{x + 30},330', 'none', 5, '#e9f6ff') + el(x, 350, 9, 12, '#1f2440')
    return b
b = hopper() + big(170, 490, 'spiracles', 29) + big(170, 522, '(holes)', 25) + lead(175, 462, 240, 364) + big(330, 130, 'air pipes inside', 29) + lead(330, 142, 318, 280)
save('expl.8', b + big(430, 575, 'not to scale: the pipes are much thinner', 24)); save('term.10', b + big(430, 575, 'not to scale: the pipes are much thinner', 24))
b = flat(0, 0, 800, 130, '#eaf6fc') + flat(0, 130, 800, 470, '#a9d3c4') + path('M0,130 Q200,118 400,130 T800,130', 'none', 4)
b += g(path('M-420,160 Q-180,-150 120,-130 Q250,-110 300,-30 L270,-8 L290,22 Q200,150 -40,190 Q-240,210 -420,160 Z', '#8da98c') + path('M-60,-118 Q-150,20 -30,165 Q50,60 30,-40 Q0,-100 -60,-118 Z', '#f6e9dd') + circ(165, -62, 24, '#fff') + dot(172, -62, 12)
     + ''.join(path(f'M{-58 + 14 * i},{-25 - i * 3} q-16,-22 0,-36 q16,-14 2,-30', 'none', 7, '#b04a7a') for i in range(6)) + ''.join(path(f'M{20 - i * 3},{20 + i * 17} L-70,{12 + i * 17}', 'none', 9, '#ef4f43') for i in range(7)), 420, 245, 1, -18)
b += ''.join(circ(x, y, r, '#fff') for x, y, r in ((735, 112, 14), (765, 90, 10))) + big(610, 60, 'a gulp of air', 27) + big(160, 185, 'labyrinth organ', 28, '#8c2f5e') + lead(275, 180, 385, 200) + big(590, 480, 'gills', 30, '#a3271f') + lead(555, 455, 430, 320)
save('expl.9.0', b)
def plant(x, y, s=1): return g(path('M0,0 L0,-170', 'none', 10, '#3f8a3a') + ''.join(el(k * 48, yy, 46, 22, '#62b050', k * -28) for yy in (-50, -95, -140) for k in (-1, 1)) + el(0, -185, 20, 36, '#62b050') + path('M-58,0 L58,0 L42,90 L-42,90 Z', '#d77a3c'), x, y, s)
b = circ(400, 75, 48, '#ffcf3f') + ''.join(path(f'M{400 + 60 * math.cos(a):.0f},{75 + 60 * math.sin(a):.0f} L{400 + 76 * math.cos(a):.0f},{75 + 76 * math.sin(a):.0f}', 'none', 6, '#e0a100') for a in [k * math.pi / 5 for k in range(10)]) + big(400, 185, 'sunlight', 27)
b += g(head() + body(), 140, 300, .95) + plant(665, 400, 1.15) + arr(480, 90, 620, 160, '#e0a100', 9)
b += arr(545, 265, 245, 265, OX, 11) + big(395, 245, 'oxygen', 29, OX) + arr(245, 385, 545, 385, CO, 11) + big(395, 425, 'carbon dioxide', 29, '#5d5866') + big(395, 458, 'with carbon from your food', 24)
save('expl.13', b + big(400, 575, 'The plant uses light, and makes food and oxygen.', 26))
def moth(x, y, s=1): return g(el(-26, -8, 30, 20, '#e8d9b5', 25) + el(26, -8, 30, 20, '#e8d9b5', -25) + el(0, 0, 9, 24, '#a98b5d') + path('M-4,-22 L-14,-42 M4,-22 L14,-42', 'none', 3, '#e8d9b5'), x, y, s)
bat = path('M0,-10 Q-40,-70 -140,-60 Q-110,-30 -120,10 Q-80,-10 -60,25 Q-40,0 0,30 Q40,0 60,25 Q80,-10 120,10 Q110,-30 140,-60 Q40,-70 0,-10 Z', '#8d7fa8') + el(0, 5, 26, 38, '#6d5f88') + poly([(-22, -25), (-26, -60), (-4, -34)], '#6d5f88') + poly([(22, -25), (26, -60), (4, -34)], '#6d5f88') + dot(-9, -12, 4, '#fff') + dot(9, -12, 4, '#fff') + path('M-7,6 Q0,14 7,6', 'none', 3, '#fff')
b = g(bat, 180, 300, 1.1) + moth(640, 300, 1.4)
b += ''.join(path(f'M{325 + 42 * i},{225 - 6 * i} q24,45 0,90', 'none', 7, '#ffcf3f') for i in range(5)) + ''.join(path(f'M{560 - 42 * i},{345 + 2 * i} q-18,30 0,60', 'none', 7, '#7cc4ff') for i in range(6))
b += big(410, 185, 'sound goes out', 28, '#ffcf3f') + arr(310, 205, 500, 205, '#ffcf3f', 6) + big(420, 470, 'echo comes back', 28, '#7cc4ff') + arr(520, 435, 320, 435, '#7cc4ff', 6) + big(180, 400, 'bat', 28, '#fff') + big(645, 395, 'moth', 28, '#fff')
save('expl.14.0', b, '#1d2650')

# ---- steps
def chestkid(x, up): 
    s = 1.08 if up else 1
    return g(head() + g(body(), 0, 15, s) , x, 200) + path(f'M{x - 60},470 L{x + 60},470', 'none', 0)
b = chestkid(210, True) + chestkid(590, False) + arr(330, 380, 330, 290) + arr(480, 290, 480, 380) + big(210, 490, 'chest goes up', 28) + big(590, 490, 'chest goes down', 28) + path('M110,520 L110,535 L690,535 L690,520', 'none', 4) + big(400, 575, 'one breath', 32)
save('setup.e1.0', b)
b = big(240, 60, 'an example', 27, '#6b675c') + ''.join(rect(70 + 120 * i, 90, 95, 95, '#fff', 8) + big(117 + 120 * i, 152, n, 42) for i, n in enumerate(('14', '17', '15'))) + arr(240, 210, 240, 275)
b += ''.join(rect(70 + 120 * i, 300, 95, 95, '#fff', 8) + big(117 + 120 * i, 362, n, 42) for i, n in enumerate(('14', '15', '17'))) + el(237, 347, 66, 64, 'none').replace('class="o"', 'class="o n" stroke="#d23c2a" style="stroke:#d23c2a;stroke-width:6"') + big(240, 455, 'in order, middle one circled', 26) + path('M470,40 L470,560', 'none', 3)
b += ''.join(rect(585, 400 - 62 * i, 90, 58, c, 6) for i, c in enumerate(('#f39a3a', '#6fb7e0', '#f39a3a'))) + big(630, 200, '15 breaths', 27) + big(630, 232, '= 3 blocks', 27) + big(630, 520, '1 block = 5 breaths', 26) + path('M500,460 L770,460')
save('setup.e1.3', b)
b = rect(90, 40, 620, 520, '#fffdf5', 10) + ''.join(big(130, y, t, 29, a='start') + rect(130, y + 15, 540, 85, '#fff', 6) for y, t in ((95, 'What I found out'), (265, 'My numbers that show it'), (435, 'Why I think it happened')))
save('setup.e1.4', b, '#ecd2a0')
strw = lambda x1, y1, x2, y2: path(f'M{x1},{y1} L{x2},{y2}', 'none', 16, INK) + path(f'M{x1},{y1} L{x2},{y2}', 'none', 9, '#d23c2a')
b = TABLE + strw(205, 185, 180, 430) + glass(190, 320, '#dff1fa', 1.25) + glass(430, 320, '#dff1fa', 1.25)
b += path('M590,455 L590,290 Q590,255 622,240 L622,205 L668,205 L668,240 Q700,255 700,290 L700,455 Z', '#dff0f4') + strw(645, 250, 645, 90) + el(645, 200, 42, 24, '#f0dcae')
b += big(190, 535, 'glass 1', 29) + big(430, 535, 'glass 2', 29) + big(645, 500, 'empty bottle', 27) + big(645, 532, 'with a straw', 27) + big(555, 130, 'atta', 27) + big(555, 160, 'dough', 27) + lead(570, 170, 612, 196) + big(300, 110, 'the same clear', 27) + big(300, 142, 'limewater in both', 27)
save('setup.e2.1', b)
b = TABLE + rect(110, 90, 580, 370, '#2b2f4a', 6) + glass(270, 300, '#7f9db5', 1.3).replace(INK, '#fff') + glass(530, 300, '#7f9db5', 1.3).replace(INK, '#fff') + q(270, 400) + q(530, 400)
save('setup.e2.3', b + big(270, 515, 'your breath', 28) + big(530, 515, 'room air', 28) + big(400, 60, 'dark cloth behind them', 27) + big(400, 570, 'Which one is milkier?', 28))
def paper(x, y, t, r=0): return rect(x - 75, y - 60, 150, 120, '#fff', 4) + el(x, y + 5, 36, 18, {'sugar': '#eef6fb', 'salt': '#e6e6ea', 'biscuit': '#d8a35a'}[t]) + big(x, y + 92, t, 27)
def ant(x, y, r=0, s=1):
    b = ''.join(path(f'M{k * 9},0 L{k * 13 - 2},{m * 15}', 'none', 3) for k in (-1, 0, 1) for m in (-1, 1)) + el(-17, 0, 13, 9, INK) + el(0, 0, 8, 6, INK) + el(14, 0, 8, 7, INK) + path('M19,-4 L30,-12 M19,4 L30,12', 'none', 2.5)
    return g(b, x, y, s, r)
b = ''.join(paper(x, 110, t) for x, t in ((150, 'sugar'), (400, 'salt'), (650, 'biscuit')))
xs = (60, 240, 410, 580, 740); ys = (250, 310, 370, 430, 490)
b += rect(60, 250, 680, 240, '#fff', 4) + ''.join(path(f'M{x},250 L{x},490', 'none', 3) for x in xs[1:4]) + ''.join(path(f'M60,{y} L740,{y}', 'none', 3) for y in ys[1:4]) + ''.join(big((xs[i + 1] + xs[i + 2]) / 2, 290, t, 25) for i, t in enumerate(('10 min', '20 min', '30 min'))) + ''.join(big(150, 350 + 60 * i, t, 25) for i, t in enumerate(('sugar', 'salt', 'biscuit')))
save('setup.e3.1', b + big(400, 550, 'Count the ants on each paper three times.', 27))
b = flat(0, 0, 800, 90, '#e3c38f') + path('M0,90 L800,90') + path('M110,92 q18,-26 40,0 Z', INK) + big(250, 60, 'crack in the wall', 27) + paper(640, 440, 'sugar')
pts = [(140, 135, 50), (185, 190, 50), (240, 240, 40), (300, 285, 30), (365, 320, 25), (430, 355, 25), (495, 390, 25), (560, 420, 20)]
save('setup.e3.2', b + ''.join(ant(x, y, r if i % 3 else r + 180, .85) for i, (x, y, r) in enumerate(pts)) + q(480, 290, 110), '#f2e6cf')
b = TABLE + g(bottle(), 400, 290, 1.35) 
b += big(135, 180, 'balloon 1', 29) + big(135, 212, '= the lung', 27) + lead(210, 190, 378, 215) + big(655, 60, 'neck of the bottle', 27) + big(655, 92, '= the windpipe', 27) + lead(535, 80, 437, 105) + big(655, 300, 'bottle', 29) + big(655, 332, '= the chest', 27) + lead(590, 300, 495, 300) + big(135, 360, 'rubber band', 27) + big(135, 392, 'and tape', 27) + lead(225, 372, 290, 438) + big(645, 500, 'balloon 2, cut,', 27) + big(645, 532, 'with a knot', 27) + big(645, 564, '= the diaphragm', 27) + lead(530, 500, 420, 478)
save('setup.a2.1', b)
b = flat(0, 540, 800, 60, '#ecd2a0') + g(bottle(), 400, 265, 1.3) + arm('M640,340 Q590,440 510,350', SHIRT) + hand(505, 342) + arm('M180,560 Q280,560 385,490', SHIRT) + hand(396, 482) + arr(450, 480, 450, 560) + big(600, 520, 'pull the knot down', 27) + big(155, 180, 'watch the', 28) + big(155, 212, 'balloon inside', 28) + lead(255, 190, 375, 195)
save('setup.a2.2', b)
b = g(bottle(), 190, 260, 1.15) + g(head(True) + body() + arm('M65,125 Q125,190 25,185') + hand(10, 183), 560, 180, 1.35) + big(190, 540, 'the model', 29) + big(560, 540, 'hand on your belly', 29) + path('M385,60 L385,560', 'none', 3)
save('setup.a2.3', b)
b = rect(90, 50, 560, 500, '#fffdf5', 6) + g(bottle().replace(PINK, '#fffdf5').replace(TEAL, '#fffdf5').replace('#dff0f4', '#fffdf5').replace('#6b6570', '#fffdf5'), 270, 300, 1.25) + ''.join(path(f'M{x},{y} L455,{y2}', 'none', 3) + path(f'M460,{y2} L620,{y2}', 'none', 3, INK, 'stroke-dasharray="8 7"') for x, y, y2 in ((290, 215, 150), (370, 330, 300), (320, 448, 450)))
b += g(rect(-12, -150, 24, 190, '#f6c744', 2) + poly([(-12, 40), (12, 40), (0, 72)], '#f0dcae') + rect(-12, -172, 24, 24, PINK, 3), 700, 330, 1, 25)
save('setup.a2.4', b + big(540, 130, '?', 34) + big(540, 280, '?', 34) + big(540, 430, '?', 34), '#ecd2a0')
def box(x, y, t, b): return rect(x, y, 330, 210, '#3b4579', 14) + g(b, x + 165, y + 85) + big(x + 165, y + 190, t, 28, '#fff')
eye = path('M-62,0 Q0,-60 62,0 Q0,60 -62,0 Z', '#fff') + circ(0, 0, 24, '#8a5a33') + dot(0, 0, 11)
nose = path('M0,-55 Q-8,10 -38,28 Q-44,50 -16,48 Q0,58 16,48 Q44,50 38,28 Q8,10 0,-55 Z', SKIN) + dot(-16, 40, 6) + dot(16, 40, 6)
ear = path('M-25,45 Q-50,-60 15,-58 Q62,-50 42,0 Q30,22 22,40 Q0,66 -25,45 Z', SKIN) + path('M-5,25 Q-20,-34 14,-34 Q34,-28 20,-4 Q8,8 6,24', 'none', 4)
warm = circ(0, 25, 24, SKIN) + ''.join(path(f'M{x},-15 q-14,-16 0,-30 q14,-14 0,-28', 'none', 6, '#ff8a5c') for x in (-34, 0, 34))
save('setup.a5.2', big(400, 55, 'In a dark room, which one would you choose?', 28, '#fff') + box(50, 85, 'sight', eye) + box(420, 85, 'smell', nose) + box(50, 335, 'hearing', ear) + box(420, 335, 'feeling warmth', warm), '#1d2650')
def pane(i, t, b): x, y = (i % 2) * 400, (i // 2) * 300; return g(b, x + 200, y + 125) + big(x + 200, y + 275, t, 29)
btf = el(-70, -35, 75, 45, '#f28c28', -25) + el(-60, 45, 55, 38, '#f6b048', 20) + el(0, 0, 16, 62, '#4a3a2a', 70) + circ(62, -22, 18, '#4a3a2a') + path('M66,-38 Q80,-80 110,-90 M58,-40 Q60,-80 80,-100', 'none', 4) + path('M76,-12 Q105,20 110,95', 'none', 6, '#4a3a2a')
flm = path('M-120,120 Q-120,0 -50,-50', 'none', 40, INK) + path('M-120,120 Q-120,0 -50,-50', 'none', 32, PINK) + el(-25, -62, 48, 36, PINK) + path('M10,-85 Q80,-70 85,-20 Q90,30 50,45 Q52,5 18,-35 Z', '#f6d9d9') + path('M84,-8 Q86,30 50,45 Q54,18 44,0 Z', INK) + path('M12,-58 Q56,-40 62,10', 'none', 4) + dot(-22, -70, 7)
her = path('M-120,120 Q-60,90 -90,20 Q-110,-50 -55,-60', 'none', 36, INK) + path('M-120,120 Q-60,90 -90,20 Q-110,-50 -55,-60', 'none', 28, '#b8c3cf') + el(-35, -62, 46, 26, '#dfe5ea') + poly([(5, -76), (160, -48), (5, -48)], '#f0b73f') + path('M5,-61 L155,-49', 'none', 3) + path('M-70,-78 Q-110,-90 -135,-80', 'none', 8) + dot(-15, -68, 6)
par = path('M-110,120 Q-120,-70 -10,-85 Q60,-80 62,-20 L40,120 Z', '#6cc04a') + path('M35,-70 Q115,-65 92,30 Q70,10 52,0 Q40,-30 35,-70 Z', '#e04a3a') + path('M50,2 Q75,12 78,40 Q50,45 44,20 Z', '#b8352a') + circ(10, -42, 14, '#fff') + dot(12, -42, 7)
save('setup.a7.1', pane(0, 'butterfly', btf) + pane(1, 'flamingo', flm) + pane(2, 'heron', her) + pane(3, 'parrot', par) + path('M400,0 L400,600 M0,300 L800,300', 'none', 4))
MATS = (('LUNGS', '#a9cfe8'), ('GILLS', '#a8dccf'), ('SKIN', '#b9dd9c'), ('AIR PIPES', '#f1d88d'))
b = ''.join(rect(70 + 340 * (i % 2), 40 + 185 * (i // 2), 320, 165, c, 12) + big(230 + 340 * (i % 2), 130 + 185 * (i // 2), t, 34) for i, (t, c) in enumerate(MATS))
b += arm('M640,620 Q600,560 480,520', SHIRT) + rect(330, 430, 130, 160, '#fff', 10) + big(395, 520, 'FROG', 30) + hand(466, 515) + q(200, 550, 110)
save('setup.g1.1', b, '#e0cfae')
b = big(400, 60, 'these animals breathe through their skin', 28)
for i, t in enumerate(('earthworm', 'salamander', 'frog', 'mudskipper')): b += rect(20 + 193 * i, 110, 180, 220, '#fff', 10) + big(110 + 193 * i, 230, t, 26)
b += big(400, 400, 'Where does each of them live?', 30) + ''.join(circ(150 + 62 * i, 490, 24, '#dff1fa') for i in range(5)) + big(590, 500, 'count your tokens', 27)
save('setup.g1.3', b, '#e0cfae')
b = TABLE + path('M270,110 L530,110 L430,290 L430,360 L370,360 L370,290 Z', '#dff0f4') + path('M255,395 L545,395 Q520,520 400,520 Q280,520 255,395 Z', '#e9c6a8') + el(400, 395, 145, 18, '#f6e3d2') + q(400, 230, 110)
b += rect(40, 60, 150, 100, '#f6f0ff', 4) + path('M52,72 L178,72 L178,148 L52,148 Z', 'none', 3, '#8a7ab8') + big(115, 195, 'handkerchief', 25) + ''.join(circ(x, y, 26, '#fff') for x, y in ((90, 290), (125, 280), (110, 312))) + big(112, 372, 'cotton wool', 25)
b += rect(620, 65, 130, 80, '#f5d547', 10) + ''.join(dot(x, y, 5, '#c9a91f') for x, y in ((645, 90), (680, 110), (710, 85), (725, 120), (655, 125))) + big(685, 185, 'sponge', 25) + rect(615, 230, 150, 30, '#6fb7e0', 4) + ''.join(path(f'M{625 + 13 * i},260 L{625 + 13 * i},295', 'none', 5) for i in range(11)) + big(690, 335, 'comb', 25) + big(400, 60, 'your own filter', 30)
b += rect(620, 380, 140, 90, '#fff', 4) + big(690, 510, 'paper towel', 25)
save('setup.c2.1', b + big(400, 570, 'bowl', 27))
b = rect(40, 30, 720, 540, '#fffdf5', 10) + path('M130,110 L130,470 L720,470', 'none', 5) + big(60, 80, 'breaths in 1 minute', 27, a='start') + ''.join(path(f'M120,{470 - 80 * i} L140,{470 - 80 * i}') + big(108, 479 - 80 * i, str(10 * i), 25, a='end') for i in range(5)) + ''.join(path(f'M{210 + 125 * i},460 L{210 + 125 * i},480') + big(210 + 125 * i, 513, t, 23) for i, t in enumerate(('wake up', 'after play', 'evening', 'bedtime')))
save('setup.p1.2', b + big(420, 250, 'put a dot for each count,', 27) + big(420, 285, 'then join the dots', 27) + big(420, 552, 'time of day', 25))

# ---- redrawn in January: clearer animals, the question and not the answer
BK = '#211a1a'
def bant(x, y, r=0, s=1):  # a small black ant seen from above: six legs, all from the middle part
    b = ''.join(path(f'M{k * 5},0 L{k * 12},{m * 12} L{k * 20 - 2},{m * 24}', 'none', 2.6, BK) for k in (-1, 0, 1) for m in (-1, 1)) + f'<ellipse cx="-22" cy="0" rx="15" ry="10" fill="{BK}"/><ellipse cx="0" cy="0" rx="9" ry="6" fill="{BK}"/><circle cx="16" cy="0" r="8.5" fill="{BK}"/>' + path('M22,-4 L30,-10 L40,-8 M22,4 L30,10 L40,8', 'none', 2.4, BK)
    return g(b, x, y, s, r)
def bait(x, t):
    c = {'sugar': '#dff0fb', 'salt': '#d9d9e2', 'biscuit': '#d8a35a'}[t]; r = random.Random(t)
    return rect(x - 100, 110, 200, 160, '#fff', 4) + ''.join(f'<rect x="{x + r.randint(-38, 30)}" y="{190 + r.randint(-26, 18)}" width="{r.randint(8, 14)}" height="{r.randint(8, 13)}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.6" transform="rotate({r.randint(0, 40)} {x} 190)"/>' for _ in range(22)) + big(x, 310, t, 30)
b = ''.join(bait(x, t) for x, t in ((150, 'sugar'), (400, 'salt'), (650, 'biscuit'))) + ''.join(bant(60 + 97 * i, 460 + (i % 2) * 12 - 6, (-6, 5)[i % 2], 1.35) for i in range(8))
save('flow.e3', b + big(400, 64, 'Which food will the ants find first?', 33) + big(400, 560, 'small black ants on their path', 28), '#f2e6cf')

# breathing in: the air goes in at the nose, the chest rises
b = path('M225,600 L232,360 Q250,262 350,250 L350,205 L450,205 L450,250 Q560,262 575,330 L575,600 Z', SHIRT)
b += path('M330,86 Q330,46 400,41 Q485,46 480,126 Q478,211 402,216 Q330,211 328,160 L322,150 L330,142 L306,138 Q314,111 330,86 Z', SKIN) + path('M328,88 Q330,34 402,34 Q490,38 482,148 Q458,96 410,88 Q365,84 328,88 Z', HAIR) + circ(494, 104, 26, HAIR) + dot(355, 114, 6) + path('M326,168 Q340,176 352,170', 'none', 4)
b += path('M345,202 L345,262 Q400,290 455,262 L455,200', SKIN)
b += path('M370,464 L292,412', 'none', 46, INK) + path('M370,464 L292,412', 'none', 38, SKIN) + path('M520,330 C560,440 520,500 440,490 C400,484 385,474 370,464', 'none', 62, INK) + path('M520,330 C560,440 520,500 440,490 C400,484 385,474 370,464', 'none', 54, '#f7b05c') + circ(282, 404, 27, SKIN)
b += arr(90, 148, 296, 141, OX, 12) + big(150, 110, 'air goes in', 31, OX) + big(150, 196, 'at the nose', 31, OX) + arr(170, 470, 170, 330, '#d23c2a', 12) + big(105, 520, 'the chest', 31, '#d23c2a') + big(105, 556, 'rises', 31, '#d23c2a')
save('term.2', b)

# air sacs: every branch of the tube opens into its own bunch
def bunch(pts, r): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r + 5}" fill="{INK}"/>' for x, y in pts)
AIR = '#fbd0dc'; TB = ('M-20,300 L250,300', 'M240,300 C300,290 330,220 400,180', 'M240,300 C320,300 360,320 430,340', 'M240,300 C280,330 290,400 330,440')
BU = (((440, 130), (505, 120), (560, 165), (545, 225), (480, 235), (430, 190), (495, 178)), ((480, 320), (545, 300), (600, 335), (600, 400), (540, 420), (480, 390), (540, 360)), ((350, 470), (410, 450), (430, 505), (380, 535), (320, 520), (380, 495)))
b = ''.join(path(d, 'none', w + 10, INK) for d, w in zip(TB, (74, 36, 36, 32))) + ''.join(bunch(p, 40) for p in BU) + ''.join(path(d, 'none', w, AIR) for d, w in zip(TB, (74, 36, 36, 32))) + ''.join(f'<circle cx="{x}" cy="{y}" r="40" fill="{AIR}"/>' for p in BU for x, y in p)
b += ''.join(path(f'M{x - 26},{y + 22} A34,34 0 0 0 {x + 32},{y + 8}', 'none', 3, '#c9607f') for p in BU for x, y in p)
b += ''.join(path(d, 'none', 6, BLOOD) for d in ('M410,110 C470,170 520,110 585,150 M420,215 C480,170 540,240 580,190 M470,95 C470,150 450,190 470,262 M530,95 C520,150 560,200 530,258', 'M455,300 C520,350 570,290 630,350 M450,400 C520,360 570,440 630,390 M510,285 C500,340 530,380 510,440 M575,300 C560,350 600,390 570,440', 'M320,490 C360,470 400,520 460,490 M315,530 C360,500 400,550 440,525 M370,445 C360,480 390,510 370,560'))
b += arr(40, 300, 210, 300, OX, 11) + big(125, 240, 'air tube', 30) + big(125, 372, 'air', 30, OX) + lead(660, 150, 588, 172) + big(668, 148, 'air sacs', 30, a='start') + lead(668, 470, 620, 388) + big(640, 506, 'blood', 30, BLOOD, 'start') + big(640, 540, 'vessels', 30, BLOOD, 'start')
save('term.6', b + big(400, 50, 'The end of an air tube, drawn very large', 29))

# a kingfisher dives, and the small fish darts away
kf = path('M-150,-22 L-196,-34 L-190,-10 L-198,10 L-148,8Z', '#1f6fb0') + path('M-160,0 C-130,-52 -30,-62 40,-44 C66,-20 62,24 30,36 C-40,58 -120,40 -160,0Z', '#f08a35') + path('M-166,-4 C-130,-64 -40,-76 30,-50 C20,-14 -50,0 -166,-4Z', '#2a8fd0') + path('M-110,-34 C-60,-44 -10,-40 24,-28 C-20,10 -90,22 -150,10Z', '#1f6fb0') + ''.join(dot(x, y, 3, '#9fdcf5') for x, y in ((-80, -46), (-50, -52), (-20, -50), (-60, -24), (-30, -22), (-90, -18)))
kf += circ(66, -14, 46, '#2a8fd0') + path('M52,-2 C80,-10 104,0 106,10 C90,34 60,36 44,22Z', '#f08a35') + path('M30,10 C36,24 48,32 62,32 C50,40 34,36 24,24Z', '#fff') + poly([(104, -22), (206, 6), (102, 14)], '#2b2b35') + circ(84, -20, 9, '#fff') + dot(86, -20, 6)
b = flat(0, 0, 800, 290, '#e2f2fa') + flat(0, 290, 800, 310, '#8fcbe6') + path('M0,290 q50,-16 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0', 'none', 5, '#fff') + g(kf, 250, 150, 1.05, 32) + big(540, 110, 'kingfisher', 32) + lead(456, 104, 345, 168)
sf = poly([(-88, 0), (-132, -40), (-120, 0), (-132, 40)], '#aebfcd') + path('M-20,-34 L14,-60 L30,-30Z', '#aebfcd') + path('M-10,34 L6,54 L24,30Z', '#aebfcd') + path('M-94,0 C-50,-48 60,-48 104,0 C60,46 -50,46 -94,0Z', '#e3ecf2') + path('M56,-28 Q42,0 56,28', 'none', 3) + circ(76, -8, 8, '#fff') + dot(78, -8, 4) + ''.join(path(f'M{x},{y} q8,7 0,14', 'none', 2.5, '#8ea3b5') for x in (-50, -24, 2, 28) for y in (-18, 2))
b += g(sf, 540, 450, 1.15, 6) + ''.join(path(f'M{350 - k % 2 * 24},{410 + 26 * k} l-70,-6', 'none', 6, '#fff') for k in range(4)) + big(520, 555, 'her prey: a small fish darting away', 28)
save('term.15', b)

# six animals, each with the sense they use most
def rays(pts, col=OX): return ''.join(path(d, 'none', 5, col) for d in pts)
def eye(x, y, r, f='#f6c744'): return circ(x, y, r, f) + dot(x, y, r * .55)
DOG = path('M-92,98 C-96,20 -80,-60 -20,-74 C30,-84 50,-60 60,-34 L104,-18 C116,-8 114,16 98,24 L40,38 C20,46 16,70 22,98Z', '#c98d52') + path('M-30,-70 C-76,-74 -92,-30 -80,30 C-54,44 -34,14 -22,-30Z', '#7d4d28') + el(104, -14, 15, 12, '#1d1a22') + path('M96,12 Q70,26 46,20', 'none', 4) + dot(30, -34, 7) + rays(('M128,-20 q12,-12 22,0', 'M126,-42 q14,-14 28,-2', 'M128,4 q12,-10 24,2'))
EAG = path('M-90,98 C-90,10 -70,-70 0,-76 C44,-78 66,-50 66,-24 L62,24 C40,36 40,64 56,98Z', '#8a5a2e') + path('M-80,40 l16,18 l14,-20 l16,22 l16,-20 l16,22', 'none', 4, '#5c3a1c') + path('M62,-42 C110,-48 128,-14 112,28 C104,8 88,2 60,6Z', '#4a4a56') + path('M58,-44 C74,-46 80,-40 82,-22 L58,-14Z', '#f6c744') + eye(34, -30, 14) + path('M12,-52 L54,-40', 'none', 7) + rays(('M134,-50 l24,-10', 'M138,-30 l26,0', 'M134,-10 l24,10'))
OWL = path('M-60,98 C-74,40 -70,20 -60,0 L60,0 C70,20 74,40 60,98Z', '#a5753f') + path('M-78,-30 L-66,-88 L-26,-66 L26,-66 L66,-88 L78,-30 C84,30 40,58 0,58 C-40,58 -84,30 -78,-30Z', '#a5753f') + el(-30, -14, 38, 42, '#f0dfbd') + el(30, -14, 38, 42, '#f0dfbd') + eye(-28, -16, 21) + eye(28, -16, 21) + poly([(-10, 4), (10, 4), (0, 30)], '#55505e') + rays(('M96,-40 q14,24 0,48', 'M112,-52 q22,36 0,72', 'M-96,-40 q-14,24 0,48', 'M-112,-52 q-22,36 0,72'))
CAT = path('M-50,98 C-56,70 -50,50 -40,40 L40,40 C50,50 56,70 50,98Z', '#e39a4a') + poly([(-70, -20), (-66, -90), (-20, -58)], '#e39a4a') + poly([(70, -20), (66, -90), (20, -58)], '#e39a4a') + poly([(-58, -42), (-57, -72), (-36, -56)], PINK) + poly([(58, -42), (57, -72), (36, -56)], PINK) + el(0, -6, 76, 62, '#e39a4a') + ''.join(path(d, 'none', 6, '#a8601f') for d in ('M0,-66 L0,-42', 'M-20,-62 L-16,-42', 'M20,-62 L16,-42')) + el(-30, -12, 14, 16, '#bfe06a') + el(30, -12, 14, 16, '#bfe06a') + f'<ellipse cx="-30" cy="-12" rx="4" ry="13" fill="{INK}"/><ellipse cx="30" cy="-12" rx="4" ry="13" fill="{INK}"/>' + poly([(-9, 10), (9, 10), (0, 20)], PINK) + path('M0,20 Q-10,34 -22,28 M0,20 Q10,34 22,28', 'none', 4) + ''.join(path(f'M{m * 34},{18 + k * 7} L{m * 122},{4 + k * 17}', 'none', 4) for m in (-1, 1) for k in range(3))
SNK = path('M-110,84 C-60,116 60,116 104,84 C116,56 60,48 0,52 C-60,48 -120,56 -110,84Z', '#b58a4e') + path('M-84,58 C-50,76 50,76 78,56 C80,32 30,30 -6,34 C-50,32 -88,40 -84,58Z', '#b58a4e') + path('M-44,50 C-76,10 -50,-34 -8,-36', 'none', 44, INK) + path('M-44,50 C-76,10 -50,-34 -8,-36', 'none', 36, '#b58a4e') + ''.join(el(x, y, 13, 7, '#7a5426') for x, y in ((-80, 86), (-40, 94), (0, 96), (40, 94), (80, 84), (-44, 56), (0, 58), (40, 55))) + path('M-24,-60 C10,-76 66,-62 84,-34 C80,-14 20,-4 -20,-14 C-34,-30 -34,-48 -24,-60Z', '#c79a5c') + eye(38, -46, 8) + ''.join(dot(50 + k * 11, -24 - k * 1.5, 3.6, '#4a2a10') for k in range(3)) + path('M84,-34 L106,-36 L120,-46 M106,-36 L120,-28', 'none', 4, '#d23c2a') + rays(('M112,10 q-12,-14 0,-26 ', 'M130,16 q-12,-14 0,-28 q12,-14 0,-28', 'M148,10 q-12,-14 0,-26 q12,-14 0,-26'), '#e2622a')
BAT = g(bat, 0, -2, 1.02) + rays(('M-16,62 q16,12 32,0', 'M-28,76 q28,20 56,0', 'M-40,90 q40,28 80,0'))
b = ''
for i, (a, nm, se) in enumerate(((DOG, 'dog', 'smells'), (EAG, 'eagle', 'sees far'), (OWL, 'owl', 'hears'), (CAT, 'cat', 'feels with whiskers'), (BAT, 'bat', 'hears echoes'), (SNK, 'python', 'feels heat'))):
    x, y = 12 + 262 * (i % 3), 12 + 292 * (i // 3)
    b += rect(x, y, 252, 282, '#fffdf5', 14) + g(a, x + (126 if i in (2, 3, 4) else 108), y + 104, .88 if i != 4 else .84) + big(x + 126, y + 234, nm, 30) + big(x + 126, y + 267, se, 25, '#2f6db3')
save('expl.14', b)

# the jug today, and the same jug under its plate tomorrow
def jug(x, water, top=250):
    b = path(f'M{x + 88},235 C{x + 160},225 {x + 160},390 {x + 84},375', 'none', 26, INK) + path(f'M{x + 88},235 C{x + 160},225 {x + 160},390 {x + 84},375', 'none', 17, '#dfeef5')
    return b + path(f'M{x - 92},180 L{x + 92},180 L{x + 84},440 Q{x},458 {x - 84},440Z', '#f4fafc') + path(f'M{x - 89},{top} L{x + 89},{top} L{x + 84},440 Q{x},458 {x - 84},440Z', water, 3) + path(f'M{x - 92},180 L{x - 112},166 L{x - 88},206', '#f4fafc')
b = TABLE + jug(190, '#f5f2e6') + jug(590, '#c4e4f4') + path('M508,418 Q590,404 672,418 L671,440 Q590,456 509,440Z', '#fffdf5', 3) + el(590, 172, 124, 15, '#cfd5df') + el(590, 165, 78, 8, '#eef1f5')
b += path('M196,140 L176,372', 'none', 15, INK) + path('M196,140 L176,372', 'none', 8, '#c3c8d2') + el(174, 388, 17, 24, '#c3c8d2') + path('M110,92 L184,118', 'none', 50, INK) + path('M110,92 L184,118', 'none', 42, SKIN) + path('M20,20 C60,62 90,80 116,92', 'none', 66, INK) + path('M20,20 C60,62 90,80 116,92', 'none', 57, '#3f8fc4') + circ(198, 124, 28, SKIN) + path('M184,114 l30,6 M182,128 l30,6', 'none', 3) + arr(120, 226, 250, 226, '#d23c2a', 7)
b += arr(358, 320, 462, 320, INK, 9) + path('M392,210 a34,34 0 1 0 34,46 a28,28 0 0 1 -34,-46Z', '#f6c744') + big(412, 370, 'one night', 26)
b += big(190, 510, 'today: a grown-up', 28) + big(190, 545, 'stirs in the chuna', 28) + big(590, 510, 'tomorrow: clear water,', 28) + big(590, 545, 'white powder below', 28) + big(590, 118, 'covered with a plate', 28)
save('setup.e2.0', b)

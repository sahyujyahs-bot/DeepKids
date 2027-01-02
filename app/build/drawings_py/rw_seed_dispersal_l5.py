"""Drawings for the seed dispersal L5 lesson: python3 app/build/drawings_py/rw_seed_dispersal_l5.py <out dir> writes <key>.svg files."""
import math, os, random, sys, tempfile
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], tempfile.mkdtemp()]
import rw_seed_dispersal_l3 as B
sys.argv = [sys.argv[0], tempfile.mkdtemp()]
import rw_seed_dispersal_l4 as A
from insects_l3 import INK, circ, dot, el, g, leaf, line, poly, wrap
from l45_h4 import dashed, path, rect, sun, thin
from l5_two_strands import big
from rw_seed_dispersal_l4 import LF, DK, GR, RED, SAND, SEA, SKY, SOIL, WOOD, ar, band, bulbul, clip, hand, sky, sprout, tree, winged
CREAM, WIND, PINK, STEEL, TAN, DOWN, UP = '#fff6e0', '#5f8fb0', '#e79ab0', '#dfe5ee', '#e6cfa0', '#c0392b', '#2f6fb5'
def put(k, b, bg=None): open(f'{OUT}/{k}.svg', 'w').write(wrap((sky(bg) if bg else '') + b))
def t(x, y, s, size=27, a='middle', c=INK): return big(x, y, s, size, c, a)
def dash(x1, y1, x2, y2, c=INK): return dashed([(x1, y1), (x2, y2)], c, 4)
def wind(x, y, n=3, L=110, gap=40): return ''.join(ar(x, y + k * gap, x + L, y + k * gap, WIND, 6) for k in range(n))
def mahog(x, y, s=1, r=0):  # one-winged seed, heavy end at 0,0
    return g(path('M0,-10 C40,-46 130,-50 170,-18 C176,6 150,22 110,22 C60,24 30,20 0,12Z', '#c98d4e') + path('M14,-4 C60,-28 120,-30 156,-12', 'none', 2.5) + el(0, 0, 26, 17, '#7a4c22'), x, y, s, r)
def spinner(x, y, s=1, labels=False): return g(poly([(0, 0), (-120, -26), (-120, -52), (0, -22)], '#fff') + poly([(0, 0), (120, -26), (120, -52), (0, -22)], '#e9e4d4') + rect(-11, -22, 22, 110, '#fff', 2) + clip(0, 92, .9), x, y, s)
def shorty(x, y, s=1): return g(poly([(0, 0), (-60, -13), (-60, -39), (0, -22)], '#fff') + poly([(0, 0), (60, -13), (60, -39), (0, -22)], '#e9e4d4') + thin(-60, -26, -4, -11, INK, 2) + thin(60, -26, 4, -11, INK, 2) + rect(-11, -22, 22, 110, '#fff', 2) + clip(0, 92, .9), x, y, s)
def packet(x, y, s=1): return g(rect(-30, -16, 60, 32, '#fff', 2) + thin(-30, -6, 30, -6, INK, 2) + thin(-30, 5, 30, 5, INK, 2) + clip(0, 12, .8), x, y, s)
def fan(x, y, on=True, s=1, legs=120):
    b = rect(-12, 0, 24, 100 + legs, '#68707f', 4) + el(0, 104 + legs, 60, 14, '#68707f') + rect(-56, -20, 56, 40, '#68707f', 8) + el(6, 0, 30, 92, '#eaf4fa')
    b += el(6, -44, 9, 40, '#7fb2d4') + el(6, 44, 9, 40, '#7fb2d4') + circ(6, 0, 10, '#4a5068')
    return g(b, x, y, s) + (wind(x + 48 * s, y - 50 * s, 3, 90, 50 * s) if on else '')
def note(x, y, w, h, body=''): return rect(x, y, w, h, '#fffef8', 6) + body
def pencil(x, y, r=60): return B.pencil(x, y, r)
def table(x, y, ws, hs, heads, rows=(), size=25):
    b = ''; yy = y
    for j, hh in enumerate(hs):
        xx = x
        for i, ww in enumerate(ws):
            b += rect(xx, yy, ww, hh, '#f9e0a2' if j == 0 else '#fffef8', 0)
            s = heads[i] if j == 0 else (rows[j - 1][i] if j - 1 < len(rows) and i < len(rows[j - 1]) else '')
            ls = s.split('|')
            for n, l in enumerate(ls): b += t(xx + ww / 2, yy + hh / 2 + 9 + (n - (len(ls) - 1) / 2) * 29, l, size) if l else ''
            xx += ww
        yy += hh
    return b
def beetle(x, y, s=.6): return A.beetle(x, y, s)
def person(x, y, s=1, top='#3a78b8', legs='#4a4f66', bun=True):
    b = A.girl(0, 0).replace('#3a78b8', top).replace('#4a4f66', legs)
    return g(b if bun else b.replace(circ(-40, -28, 16, '#2a2733'), ''), x, y, s)
def phone(x, y, s=.6): return g(rect(-40, -70, 80, 140, '#2a2f45', 12) + rect(-32, -56, 64, 104, '#e6f3fb', 3) + t(0, 2, '0.0', 30), x, y, s)
def frame(x, y0, y1): return rect(x, y0, 40, y1 - y0, '#b98a5a', 2)
def rooted(x, y, s=1): return g(path('M30,50 C60,90 40,130 70,170', 'none', 24, INK) + path('M30,50 C60,90 40,130 70,170', 'none', 16, '#fff') + el(0, 0, 110, 78, '#7ba23c', 15) + el(-40, -20, 20, 9, '#fff', 15), x, y, s)
def moongs(x, y, r=12, n=10): return ''.join(el(x + (k % 5 - 2) * 34, y + (k // 5) * 30, r, r * .78, '#7ba23c', k * 37 % 90) for k in range(n))
def spot(x, y): return t(x, y, '?', 54)
def tumbler(x, y, lab, w=170, h=230): return path(f'M{x-w/2},{y} L{x-w/2+16},{y+h} L{x+w/2-16},{y+h} L{x+w/2},{y} Z', '#eef7fb') + path(f'M{x-w/2+4},{y+46} L{x-w/2+16},{y+h} L{x+w/2-16},{y+h} L{x+w/2-4},{y+46} Z', SEA) + rect(x - 58, y + 90, 116, 48, '#fffef8', 4) + t(x, y + 124, lab, 28)
def sock(x, y, s=1, flip=1): return f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + path('M-50,-150 L46,-150 L46,10 Q120,30 136,76 Q132,112 70,112 L-10,108 Q-62,92 -56,20Z', '#b9a7c9') + rect(-56, -172, 108, 36, '#8f7aa8', 4) + ''.join(path(f'M{-40 + (k % 4) * 24},{-110 + (k // 4) * 36} q6,-14 12,0', 'none', 3, '#7d6a95') for k in range(20)) + '</g>'
def leg(x, y, h=130): return rect(x - 30, y - h, 60, h, '#a9714b', 10)
def grass(x0, x1, y, h=70, n=30):
    random.seed(7); b = ''
    for k in range(n):
        x = x0 + (x1 - x0) * k / n + random.uniform(-4, 4); hh = h * random.uniform(.6, 1); d = random.uniform(-14, 14)
        b += path(f'M{x:.0f},{y} q{d/3:.0f},{-hh*.6:.0f} {d:.0f},{-hh:.0f}', 'none', 4, '#a99a4a') + (el(round(x + d), round(y - hh), 5, 11, '#d6b25e', round(d)) if k % 2 else '')
    return b
def chilli(x, y, r=0, s=1, c=RED): return g(path('M-10,-60 C26,-40 20,30 -6,70 C-26,30 -34,-40 -10,-60Z', c) + path('M-10,-58 q-4,-18 8,-28', 'none', 7, '#4f8f35'), x, y, s, r)
def tomato(x, y, s=1): return g(circ(0, 0, 46, '#d8402f') + poly([(-26, -40), (0, -28), (26, -40), (8, -50), (0, -66), (-8, -50)], LF), x, y, s)
def honne(x, y, s=1, r=0): return g(circ(0, 0, 40, '#c49a5c') + ''.join(thin(18 * math.cos(a), 18 * math.sin(a), 35 * math.cos(a), 35 * math.sin(a), '#7a5230', 2.5) for a in [k * .524 for k in range(12)]) + circ(0, 0, 16, '#7a4c22'), x, y, s, r)
def rice(x, y, drop, s=1):  # a stalk with a bent head of grain
    b = path('M0,0 C0,-120 -6,-220 10,-270 C26,-320 80,-320 104,-250', 'none', 7, '#8fae4a') + path('M0,-60 C-40,-120 -60,-150 -84,-200 C-40,-170 -10,-130 0,-60Z', '#a9c45a')
    pts = [(28, -306), (48, -314), (68, -306), (84, -288), (96, -266), (104, -244), (38, -288), (60, -290), (76, -270), (88, -248), (110, -222), (94, -224)]
    for k, (a, c) in enumerate(pts):
        if drop and k % 3 == 1: continue
        b += el(a, c, 6, 13, '#e0b23a', 20)
    if drop: b += ''.join(el(a, c, 6, 13, '#e0b23a', rr) for a, c, rr in ((100, -170, 50), (70, -120, 10), (120, -70, 80), (92, -10, 85), (130, -6, 95)))
    return g(b, x, y, s)
def pappus(x, y, s=1):
    b = ''
    for a in range(-80, 81, 16):
        r = math.radians(a); x2, y2 = 190 * math.sin(r), -190 * math.cos(r)
        b += thin(0, 0, round(x2), round(y2), '#7f8790', 3)
        for q in (.4, .55, .7, .85): b += ''.join(thin(round(x2 * q), round(y2 * q), round(x2 * q + 22 * math.sin(r + e)), round(y2 * q - 22 * math.cos(r + e)), '#9aa2ab', 2) for e in (-.7, .7))
    return g(b + el(0, 52, 22, 54, '#5a3a22'), x, y, s)
def steps(names, pics, bg=SKY, y=560):
    b = ''; w = 800 / len(names)
    for i, n in enumerate(names):
        b += (thin(i * w, 0, i * w, 600, INK, 4) if i else '')
        for j, l in enumerate(n.split('|')): b += t(i * w + w / 2, y - 14 + j * 28, l, 24)
    return b
def cell(x, y, w, h, l, body='', f='#fffef8'): return rect(x, y, w, h, f, 10) + body + t(x + w / 2, y + h - 16, l, 25)
def castor(x, y, s=1, r=0): return B.castor(x, y, s, r)
def cocohalf(x, y, r): return B.coconut(x, y, r)
def cocowhole(x, y, s=1): return g(path('M-110,10 C-100,-70 60,-92 116,-10 C100,66 -60,92 -110,10Z', '#8aa844') + path('M-90,4 C-40,-30 40,-44 96,-10', 'none', 3, '#5f7a2c') + circ(-108, 8, 12, '#7a5230'), x, y, s)
def tridaxplant(x, y, s=1): return g(path('M0,0 C-4,-90 4,-150 0,-210', 'none', 6, '#5f8f3c') + leaf(-40, -30, 46, 16, 20) + leaf(40, -46, 46, 16, -20) + ''.join(thin(0, -210, round(44 * math.cos(a)), round(-210 + 44 * math.sin(a)), '#fff', 4) for a in [k * .35 for k in range(18)]) + circ(0, -210, 12, '#c9b58a'), x, y, s)

def strips(x, y, s=1): return g(''.join(path('M0,60 C-10,20 -50,0 -70,-40 C-84,-80 -40,-100 -26,-70 C-18,-48 -44,-40 -50,-56', 'none', 13, INK, f'transform="rotate({r} 0 60)"') + path('M0,60 C-10,20 -50,0 -70,-40 C-84,-80 -40,-100 -26,-70 C-18,-48 -44,-40 -50,-56', 'none', 7, '#7bbf4e', f'transform="rotate({r} 0 60)"') for r in (-50, -8, 35, 78, 120)) + circ(0, 60, 9, '#4f8f35'), x, y, s)
# --- opening
put('hook', band(540, '#d9b98a') + hand(330, 120, .9) + g(B.wingseed(0, 0, .8), 330, 128) + dashed([(330, 190), (346, 230), (316, 270), (346, 310), (316, 350), (346, 390), (316, 430), (332, 470)], INK, 4) + B.wingseed(330, 522, .55) + t(400, 60, 'let go', 30, 'start') + t(385, 330, 'spinning all', 30, 'start') + t(385, 368, 'the way down', 30, 'start') + rect(600, 420, 90, 120, '#4a4f66', 4) + path('M590,540 h70 q20,-34 -20,-40 h-50Z', '#8b5a2b') + path('M650,540 h80 q20,-34 -20,-40 h-60Z', '#8b5a2b') + t(330, 584, 'a drumstick seed with three papery wings', 27), SKY)
b = el(290, 320, 250, 200, '#c9d0da') + el(290, 320, 222, 174, STEEL) + el(210, 250, 74, 44, '#fff') + el(240, 290, 74, 44, '#fff') + circ(370, 240, 66, '#c9d0da') + circ(370, 240, 54, '#d98a3a') + t(370, 250, 'sambar', 23) + t(226, 298, 'idli', 25)
b += tomato(170, 390, .8) + chilli(266, 400, 60, .7) + path('M330,400 q20,-34 50,-8 q24,20 40,-4 q14,24 -18,36 q-50,14 -72,-24Z', '#8a5a34') + el(420, 340, 36, 32, '#b0527a') + path('M420,308 q-4,-14 4,-22', 'none', 6, '#b0527a')
for y, a, c, x1, y1 in ((80, 'tomato, chilli', 'the Americas', 0, 0), (250, 'onion', 'Central Asia', 0, 0), (420, 'tamarind', 'Africa', 0, 0)): b += rect(570, y, 214, 100, '#fffef8', 8) + t(677, y + 40, a + ':', 25) + t(677, y + 80, '?', 36, 'middle', DOWN)
b += ar(456, 336, 564, 306) + ar(408, 420, 564, 466) + path('M186,436 C240,560 540,600 540,360 C540,240 530,160 556,136', 'none', 4) + ar(548, 146, 566, 130) + path('M262,426 L262,506', 'none', 4)
put('intro', t(290, 60, 'Where did they first grow?', 31) + b)

# --- cards
b = rect(0, 0, 398, 600, '#b9d2a0', 0) + rect(402, 0, 398, 600, SKY, 0) + band(470, GR, 130) + f'<rect x="0" y="470" width="398" height="130" fill="#7f9f58"/>'
b += tree(200, 470, 1.25, DK) + ''.join(sprout(60 + k * 62 + (30 if k > 1 else 0), 486, .7, '#a9b56a', 60) for k in range(5)) + ''.join(beetle(x, y) for x, y in ((90, 430), (330, 440), (150, 515), (300, 520))) + sprout(600, 478, 1.7, LF, 80) + sun(720, 80, 44) + thin(400, 0, 400, 600, INK, 5) + t(200, 572, 'under the parent', 29) + t(600, 572, 'far from the parent', 29)
put('expl.0.0', b)
b = ''.join(thin(x, 90, x, 600, INK, 4) for x in (267, 533)) + band(470, SOIL, 130) + f'<rect x="0" y="350" width="265" height="120" fill="{SEA}"/>' + thin(0, 350, 265, 350, '#2f6fb5', 5) + el(130, 462, 12, 8, '#5b371b') + path('M280,484 l40,22 l30,-18 l50,26 l40,-22 l70,18 M330,520 l-6,24 M410,534 l6,18', 'none', 4) + el(390, 462, 12, 8, '#5b371b') + sun(400, 190, 40) + sprout(665, 474, 1.7, LF, 70) + sun(700, 190, 30)
put('expl.1', rect(-5, -5, 810, 95, CREAM, 0) + t(400, 58, 'One plant, three seeds, three places', 32) + b + t(133, 572, 'flooded', 29, 'middle', '#fff') + t(400, 588, 'too dry', 29, 'middle', '#fff') + t(665, 572, 'just right', 29, 'middle', '#fff'), SKY)
cs = [('a thin wing:|the wind', mahog(70, 120, .8)), ('an airy husk:|water', f'<rect x="12" y="130" width="226" height="40" fill="{SEA}"/>' + cocowhole(125, 112, .62)), ('sweet flesh:|an animal eats it', tomato(125, 110, 1)), ('hooks:|an animal\'s fur', B.burr(125, 100, 44)), ('an oily bump:|ants', castor(125, 110, 1.2)), ('a pod that curls:|the plant throws', strips(118, 100, .62))]
b = ''
for i, (l, p) in enumerate(cs):
    x, y = 14 + (i % 3) * 260, 14 + (i // 3) * 290; a = l.split('|')
    b += g(rect(0, 0, 250, 280, '#fffef8', 10) + p + t(125, 218, a[0], 27) + t(125, 254, a[1], 25, 'middle', DOWN), x, y)
put('expl.2', b)
b = ''
for i, (h, L) in enumerate((('just let go', 0), ('falling faster', 62), ('steady speed', 120))):
    x = 133 + i * 267; b += (thin(i * 267, 70, i * 267, 600, INK, 3) if i else '') + t(x, 110, h, 29) + el(x, 300, 34, 26, '#7a4c22') + ar(x, 330, x, 455, DOWN, 9) + t(x, 492, 'weight', 27, 'middle', DOWN)
    b += (ar(x, 270, x, 270 - L, UP, 9) + t(x + 20, 240 if i == 2 else 250, 'drag', 27, 'start', UP)) if L else t(x, 240, 'no drag yet', 26, 'middle', UP)
    b += t(x, 560, ('speeds up', 'still speeds up', 'same speed now')[i], 27)
put('expl.3', t(400, 50, 'The pull down and the push up', 33) + b)
b = thin(400, 90, 400, 600, INK, 3)
for x, n, sp, c in ((200, 'no wing', '5 metres each second', 0), (600, 'with a wing', '1 metre each second', 1)):
    b += t(x, 120, n, 30) + (mahog(x - 30, 310, 1, -14) if c else el(x, 306, 30, 25, '#7a4c22')) + ar(x, 340, x, 440, DOWN, 9) + ar(x, 272 - c * 18, x, 172 - c * 18, UP, 9) + t(x + 22, 410, 'weight', 27, 'start', DOWN) + t(x + 22, 210, 'drag', 27, 'start', UP) + t(x, 510, 'steady at about', 27) + t(x, 548, sp, 30)
put('expl.4', t(400, 52, 'Two seeds, the same weight', 33) + b)
put('expl.4.0', band(520, '#d9b98a') + t(400, 48, 'the same paper, let go together', 31) + hand(200, 176, .5) + hand(600, 176, .5) + poly([(110, 270), (270, 256), (296, 282), (134, 298)], '#fff') + dash(200, 186, 200, 256) + dash(600, 186, 600, 450) + B.ball(600, 480, 30) + t(312, 284, 'flat sheet', 27, 'start') + t(560, 486, 'crushed ball', 27, 'end'), SKY)
put('expl.5', t(400, 60, 'A mahogany seed, seen from above', 31) + f'<circle cx="360" cy="330" r="214" fill="none" stroke="{WIND}" stroke-width="4" stroke-dasharray="10 9"/>' + mahog(360, 330, 1.25, -20) + path('M536,452 A214,214 0 0 1 400,540', 'none', 6, WIND) + ar(430, 532, 392, 543, WIND, 6) + t(360, 420, 'heavy seed', 28) + thin(360, 392, 360, 350) + t(600, 200, 'wing', 28, 'start') + thin(594, 206, 530, 250) + t(590, 520, 'spins round', 28, 'start', WIND), SKY)
put('expl.5.0', t(400, 56, 'The wing, cut across', 32) + path('M210,330 C230,296 320,296 590,346 C420,356 260,358 210,330Z', '#c98d4e') + path('M262,262 C250,216 330,196 356,236 C372,268 322,290 302,262 C296,244 316,236 326,248', 'none', 6, WIND) + ar(270, 270, 262, 250, WIND, 6) + ar(50, 330, 180, 330, WIND, 6) + t(110, 300, 'air', 28, 'middle', WIND) + t(420, 190, 'a small whirl of air', 28, 'start', WIND) + thin(414, 194, 364, 226, WIND) + t(150, 430, 'front edge', 28) + thin(190, 404, 214, 344) + ar(400, 500, 400, 372, UP, 11) + t(424, 470, 'lift: the air pushes up', 28, 'start', UP), SKY)
tri = pappus(360, 330, 1.25) + t(400, 54, 'One tridax fruit, drawn very large', 32) + t(600, 430, 'the fruit,', 28, 'start') + t(600, 464, 'with one seed', 28, 'start') + t(600, 498, 'inside', 28, 'start') + thin(592, 430, 390, 400)
put('expl.6', tri + t(620, 150, 'pappus:', 28, 'start') + t(620, 184, 'a ring of', 28, 'start') + t(620, 218, 'fine hairs', 28, 'start') + thin(612, 170, 560, 200), SKY)
put('term.7', tri + t(620, 200, 'pappus', 30, 'start') + thin(612, 200, 560, 210), SKY)
b = ''.join(f'<circle cx="{200 + k * 100}" cy="300" r="66" fill="#8fbcd6" fill-opacity=".55"/>' for k in range(5)) + ''.join(dot(200 + k * 100, 300, 9) for k in range(5)) + ''.join(ar(200 + k * 100, 540, 200 + k * 100, 420, WIND, 6) for k in range(5))
b += path('M150,430 C96,380 92,260 110,180', 'none', 6, WIND) + ar(108, 200, 114, 160, WIND, 6) + path('M650,430 C704,380 708,260 690,180', 'none', 6, WIND) + ar(692, 200, 686, 160, WIND, 6)
put('expl.6.0', t(400, 56, 'Five hairs, cut across', 32) + b + t(400, 150, 'slowed air round each hair', 28) + thin(400, 162, 400, 240) + t(250, 210, 'a hair', 27) + thin(250, 220, 206, 290) + t(400, 582, 'air coming up as the fruit falls', 28))
b = band(500, GR)
for x, w in ((0, 0), (400, 1)):
    b += rect(x + 50, 130, 26, 372, WOOD, 3) + line([(x + 62, 150), (x + 130, 140)], 12, f'stroke="{WOOD}"') + el(x + 56, 110, 70, 46, LF) + mahog(x + 138, 158, .35)
    b += t(x + 220, 50, ('no wind', 'wind')[w], 32)
b += dash(142, 176, 142, 480) + mahog(132, 490, .35) + dash(548, 176, 740, 480) + mahog(720, 490, .35) + wind(610, 130, 3, 120) + thin(400, 0, 400, 600, INK, 5) + t(200, 560, 'straight down', 28) + t(600, 560, 'carried sideways', 28)
put('expl.7', b, SKY)
b = band(470, GR) + tree(130, 470, 1.2) + rect(0, 0, 0, 0, LF) + sprout(560, 470, .9, DK, 20) + el(560, 440, 34, 30, LF) + dash(160, 130, 500, 462) + dash(584, 430, 618, 464) + mahog(150, 124, .35) + wind(330, 110, 2, 130)
b += ar(250, 500, 496, 500) + ar(250, 500, 136, 500) + t(310, 540, '100 metres', 28) + t(604, 506, '10 metres', 27) + t(30, 560, '20 metres high', 25, 'start') + t(560, 380, '2 metres high', 26) + t(400, 50, 'The same seed, the same wind', 32) + t(640, 584, 'not to scale', 24) + t(500, 120, 'wind', 27, 'start', WIND)
put('expl.8', b, SKY)
def shadow():
    random.seed(11); b = f'<rect width="800" height="600" fill="{GR}"/>'
    for k in range(64): r, a = 95 + abs(random.gauss(0, 50)), random.random() * 6.283; b += dot(round(270 + r * math.cos(a)), round(330 + r * .95 * math.sin(a)), 6, '#5b371b')
    for x, y in ((470, 200), (500, 380), (450, 500), (90, 130), (530, 290), (400, 120)): b += dot(x, y, 6, '#5b371b')
    for x, y in ((690, 180), (740, 430), (640, 530)): b += dot(x, y, 7, '#5b371b') + f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="#fff" stroke-width="4"/>'
    return b + ''.join(el(270 + a, 330 + c, 44, 40, DK) for a, c in ((-34, -20), (34, -20), (0, 34), (0, -6)))
put('expl.9', shadow() + t(400, 46, 'A tree seen from above. Each dot is a seed', 31) + t(270, 338, 'tree', 27, 'middle', '#fff') + t(690, 300, 'three seeds', 26) + t(690, 330, 'very far away', 26))
put('term.9', shadow() + t(400, 46, 'seed shadow, seen from above', 32) + t(270, 338, 'tree', 27, 'middle', '#fff') + t(270, 580, 'many near', 28) + t(690, 320, 'a few far', 28))
b = tree(74, 520, .8)
for k, n in enumerate((12, 7, 4, 2, 1, 1)): b += ''.join(el(190 + k * 108, 506 - j * 31, 17, 12, '#7a4c22') for j in range(n)) + t(190 + k * 108, 552, str(k * 50), 26)
put('expl.9.0', t(440, 56, 'How many seeds landed at each distance', 30) + b + thin(20, 522, 780, 522, INK, 4) + t(440, 588, 'metres from the tree', 27), SKY)
acorn = lambda x, y, s=1: g(el(0, 6, 13, 18, '#b9803c') + path('M-16,0 Q0,-22 16,0Z', '#6b4a2a'), x, y, s)
def jay(x, y, s=1): return g(poly([(50, -4), (118, 8), (112, 26), (50, 12)], '#2a2733') + el(0, 0, 60, 26, '#c9958a') + path('M-16,-10 Q20,-90 70,-78 Q46,-24 20,2Z', '#5d6270') + poly([(18, -60), (46, -72), (40, -48)], '#3f8fd0') + circ(-58, -14, 23, '#c9958a') + poly([(-78, -18), (-102, -10), (-78, -6)], '#2a2733') + dot(-64, -20, 4), x, y, s)
b = f'<rect y="290" width="800" height="14" fill="{INK}"/>' + f'<rect y="240" width="800" height="50" fill="{GR}"/><rect y="530" width="800" height="70" fill="{GR}"/>' + tree(90, 242, .7) + dash(128, 130, 128, 226) + acorn(128, 236, .9) + t(190, 130, 'An acorn falls only', 29, 'start') + t(190, 168, 'a few metres away.', 29, 'start')
b += tree(700, 532, .7) + f'<g transform="translate(400 440)">{jay(0, 0, .8)}</g>' + acorn(312, 442, .8) + dashed([(640, 420), (520, 434)], INK, 4) + dashed([(290, 456), (180, 506), (120, 524)], INK, 4) + sprout(96, 534, .9) + t(350, 340, 'A jay carries one for kilometres', 29) + t(360, 578, 'and buries the acorn here', 27)
b += ar(190, 568, 118, 552)
put('expl.10', b, SKY)
b = f'<rect y="330" width="800" height="270" fill="{SEA}"/>' + cocohalf(300, 320, 190)
for x, y, s, a, c in ((560, 90, 'waterproof skin', 410, 142), (560, 180, 'husk: fibres|with air between', 470, 262), (560, 300, 'hard shell', 418, 304), (560, 390, 'white food', 400, 356), (560, 480, 'coconut water', 340, 350)):
    b += thin(552, y - 8, a, c) + ''.join(t(x, y + j * 32, l, 28, 'start') for j, l in enumerate(s.split('|')))
put('expl.11', b + t(300, 580, 'sea', 30, 'middle', '#0f4f80') + t(300, 60, 'A whole coconut, cut in half', 30), SKY)
b = ''
for i in range(4): b += f'<rect x="{i*200}" y="330" width="200" height="270" fill="{SEA if i < 3 else "#8a6a4a"}"/>'
b += rect(600, 330, 200, 60, SEA, 0) + f'<rect x="602" y="390" width="200" height="210" fill="#8a6a4a"/>'
b += ''.join(line([(i * 200 + 10, 90), (i * 200 + 190, 70)], 16, f'stroke="{WOOD}"') + leaf(i * 200 + 50, 60, 34, 14) + leaf(i * 200 + 150, 52, 34, 14) for i in (0, 1)) + A.rod(100, 110, 0, 1.2) + A.rod(300, 200, 0, 1.2) + ar(350, 220, 350, 300) + A.rod(430, 332, -90, 1.2).replace('rotate(-90)', 'rotate(-90)') + A.rod(700, 250, 0, 1.2) + ''.join(path(f'M700,{396+d} q{s*30},20 {s*46},50', 'none', 5, '#e8d9b0') for s, d in ((-1, 0), (1, 0), (-1, 14), (1, 14)))
put('expl.12', b + steps(('1 hangs on|the tree', '2 drops', '3 floats, lying|flat at first', '4 roots in|the mud'), None, y=545).replace(f'fill:{INK}', 'fill:#fff'), SKY)
b = band(470, GR, 130) + line([(10, 250), (180, 240)], 12, f'stroke="{WOOD}"') + leaf(50, 214, 34, 15) + leaf(150, 210, 34, 15) + circ(36, 270, 12, '#d8402f') + bulbul(120, 200, .62) + bulbul(300, 220, .62, True, False) + line([(410, 250), (590, 240)], 12, f'stroke="{WOOD}"') + bulbul(500, 200, .62, False, False) + dash(520, 250, 520, 440) + el(520, 462, 32, 13, '#fff') + dot(512, 460, 6, '#5b371b') + dot(530, 462, 6, '#5b371b') + sprout(700, 476, 1.6, LF, 60)
put('expl.13', b + steps(('1 eats the|berry whole', '2 flies away', '3 leaves the|seeds in a|dropping', '4 a seed|sprouts'), None, y=530), SKY)
mouse = lambda x, y, s=1: g(path('M70,20 q60,10 70,-40', 'none', 6, '#8a8078') + el(0, 10, 74, 44, '#a89c92') + circ(-66, -4, 32, '#a89c92') + circ(-52, -36, 19, '#d9b3ae') + dot(-76, -10, 5) + circ(-98, 2, 6, '#3b3b46') + thin(-94, 8, -124, 2, INK, 2) + thin(-94, 12, -122, 18, INK, 2) + line([(-20, 50), (-26, 62)], 6) + line([(34, 50), (38, 62)], 6), x, y, s)
b = f'<rect x="0" y="470" width="800" height="130" fill="{GR}"/>' + bulbul(230, 200, .9, False, False) + chilli(112, 190, 70, .55) + ''.join(el(150 + k * 50, 470, 24, 9, '#fff') + sprout(150 + k * 50, 470, .8, LF, 40) for k in range(4)) + t(200, 60, 'bird: swallows the seeds', 28) + t(200, 540, 'and the seeds sprout', 28)
b += mouse(610, 200, .95) + chilli(440, 210, 20, .8, '#e9c46a') + ''.join(poly([(470 + k * 62, 450), (486 + k * 62, 440), (494 + k * 62, 456), (478 + k * 62, 462)], '#f0e0b0') for k in range(5)) + t(600, 60, 'mouse: chews the seeds', 28) + t(600, 110, '(a chilli with no heat)', 25) + t(600, 540, 'and none of them sprout', 28) + thin(400, 0, 400, 600, INK, 5)
put('expl.14', b, SKY)
b = ''.join(path(f'M{10 + k*30},600 q{18 if k%2 else -18},-90 {10},-190 q20,-30 30,0', 'none', 8, '#a8713f') for k in range(13)) + B.burr(200, 320, 92, 20) + t(200, 70, 'hooks hold on to fur', 30) + t(200, 180, 'burr', 29) + rect(300, 548, 80, 44, '#fff6e0', 6) + t(340, 580, 'fur', 29)
b += f'<rect x="402" y="460" width="398" height="140" fill="{SOIL}"/>' + B.ant(520, 420, 1.25) + castor(664, 400, 1.3, -90) + t(600, 70, 'an ant carries the seed', 30) + t(690, 290, 'castor seed', 28) + thin(690, 300, 680, 352) + t(560, 210, 'oily bump', 28) + thin(570, 222, 608, 380) + thin(400, 0, 400, 600, INK, 5)
put('expl.15', b, '#fdf0d2')
fl = ''.join(el(600 + 62 * math.cos(a) * d, 270 + 62 * math.sin(a) * d, 9, 7, '#7a4c22') for a, d in ((-2.8, 2.3), (-2.1, 2.6), (-1.3, 2.6), (-.5, 2.5), (.1, 2.6), (2.6, 2.5)))
pod = lambda x, sp: B.pod(x, 290, .95) + ((path(f'M{x-10},176 L{x+4},230 L{x-8},290 L{x+6},350', 'none', 9, '#fff')) if sp else '')
put('expl.16', t(400, 60, 'A balsam pod', 33) + pod(130, 0) + ar(210, 290, 270, 290) + pod(360, 1) + ar(440, 290, 490, 290) + fl + strips(640, 290, .8) + t(130, 490, 'ripe and', 28) + t(130, 524, 'strained', 28) + t(360, 490, 'a joint tears', 28) + t(620, 490, 'five strips curl up,', 28) + t(620, 524, 'the seeds fly out', 28))
random.seed(3)
put('expl.17', t(200, 60, 'very big, very few', 30) + t(600, 60, 'very small, very many', 30) + path('M200,180 C60,120 30,330 100,430 C140,480 180,440 200,390 C220,440 260,480 300,430 C370,330 340,120 200,180Z', '#4a2f1c') + path('M200,186 L200,386', 'none', 4, '#2a1a10') + t(200, 520, 'one coco de mer seed:', 27) + t(200, 556, 'more than 15 kg', 27) + thin(400, 20, 400, 580, INK, 3) + path('M520,130 C560,150 560,270 520,300 C490,260 490,170 520,130Z', '#9fb86a') + path('M520,140 L516,292', 'none', 5) + ''.join(f'<circle cx="{random.uniform(545, 770):.0f}" cy="{random.uniform(140, 440):.0f}" r="1.8" fill="#7a5230"/>' for _ in range(420)) + t(600, 520, 'one orchid pod: more', 27) + t(600, 556, 'than a million seeds', 27))
b = f'<rect width="800" height="600" fill="{SEA}"/>' + path('M0,70 C120,80 170,160 150,260 C200,330 190,460 90,560 L0,580Z', '#d9c38a') + path('M800,70 C690,90 620,160 640,260 C610,330 650,440 700,520 L800,540Z', '#d9c38a')
b += t(76, 300, 'The', 28) + t(76, 334, 'Americas', 28) + t(722, 290, 'India and', 27) + t(722, 322, 'lands', 27) + t(722, 354, 'nearby', 27)
b += ar(190, 270, 615, 270, INK, 7) + chilli(232, 190, 30, .6) + tomato(330, 196, .7) + el(430, 196, 36, 26, '#c99c62') + dot(420, 190, 3) + dot(440, 202, 3) + g(el(0, 0, 20, 46, '#f2c744') + ''.join(thin(-16, k, 16, k, '#b98a1e', 2) for k in range(-32, 36, 12)) + path('M-20,10 Q-34,50 0,60 Q34,50 20,10', LF), 530, 190)
b += ''.join(t(x, 130, n, 25) for x, n in ((232, 'chilli'), (330, 'tomato'), (430, 'potato'), (530, 'maize'))) + ar(615, 370, 195, 370, INK, 7) + ''.join(circ(250 + a, 430 + c, 9, '#2f2a26') for a, c in ((-14, -10), (4, -14), (-4, 4), (16, 2), (-18, 12), (8, 20))) + A.mango(410, 430, 1.7) + ''.join(rect(534 + k * 16, 396, 14, 80, '#b9c46a', 2) + thin(534 + k * 16, 424, 548 + k * 16, 424) + thin(534 + k * 16, 452, 548 + k * 16, 452) for k in range(3))
put('expl.18', b + ''.join(t(x, 512, n, 25) for x, n in ((250, 'black pepper'), (410, 'mango'), (560, 'sugarcane'))) + t(400, 50, 'Seeds on ships, after 1492 and 1498', 31) + t(400, 580, 'a sketch, not a real map', 24))
sd = lambda pts: ''.join(el(x, y, 9, 6, '#3b2b1b', (x * 7) % 90) for x, y in pts)
b = cell(14, 80, 380, 245, 'in a sack of wheat', path('M120,272 C100,200 130,150 150,130 L260,130 C280,150 310,200 290,272Z', '#d8b98a') + el(205, 132, 54, 14, '#eac766') + sd([(180, 130), (222, 134), (200, 138)])).replace('</text>', '</text>') + cell(406, 80, 380, 245, 'on a tyre', circ(596, 180, 86, '#3b3b46') + circ(596, 180, 52, '#fffef8') + sd([(520, 210), (534, 236), (660, 228), (670, 190)]).replace('#3b2b1b', '#e9cf8a'))
b += cell(14, 340, 380, 245, 'under your shoe', path('M80,470 C90,410 190,430 230,420 C320,400 350,470 320,500 C270,530 110,540 80,470Z', '#8b5a2b') + ''.join(thin(120 + k * 34, 440, 116 + k * 34, 510, '#5b371b', 6) for k in range(6)) + sd([(136, 474), (204, 480), (272, 470)]).replace('#3b2b1b', '#e9cf8a')) + cell(406, 340, 380, 245, 'in a pot of soil', path('M510,400 L684,400 L660,536 L534,536Z', '#e9734f') + el(597, 400, 87, 18, '#5b371b') + sd([(560, 398), (606, 404), (640, 398)]).replace('#3b2b1b', '#e9cf8a'))
put('expl.19', t(400, 52, 'Where seeds hide when we travel', 32) + b)
put('expl.20', thin(400, 90, 400, 520, INK, 3) + band(510, SOIL, 90) + rice(140, 512, 1, 1.15) + rice(560, 512, 0, 1.15) + t(200, 60, 'wild rice', 32) + t(600, 60, 'farmed paddy', 32) + t(200, 570, 'grains drop one by one', 28, 'middle', '#fff') + t(600, 570, 'every grain holds on', 28, 'middle', '#fff'), SKY)
b = ''
for i, (l, p) in enumerate((('Some plants|hold on to|their grain.', rice(70, 300, 0, .72)), ('People gather|what is still|held.', path('M50,200 L214,200 L190,290 L74,290Z', '#c99c62') + ''.join(el(70 + k * 22, 190 - (k % 2) * 12, 7, 14, '#e0b23a', 80) for k in range(7))), ('They sow some|of that grain|next year.', f'<rect x="12" y="230" width="226" height="70" fill="{SOIL}"/>' + ''.join(el(50 + k * 38, 262, 7, 13, '#e0b23a', 80) for k in range(5)) + g(hand(0, 0, .5), 125, 190) + dash(125, 196, 125, 226)))):
    b += g(rect(0, 0, 246, 420, '#fffef8', 8) + p + ''.join(t(123, 336 + j * 34, s, 27) for j, s in enumerate(l.split('|'))), 10 + i * 267, 90)
b += ar(256, 240, 276, 240) + ar(523, 240, 543, 240) + path('M660,520 C640,580 160,580 130,526', 'none', 5) + ar(134, 540, 128, 516)
put('expl.20.0', t(400, 54, 'The same thing, every year', 32) + b + t(400, 548, 'again next year', 27))
def crop(x, y, kind, sick):
    c = '#8a6a3a' if sick else ('#4f9a45', '#8fbf4a', '#2f7f6a')[kind]
    return g(path('M0,0 L0,-60', 'none', 7, c) + leaf(-22, -50, 26, (9, 14, 7)[kind], 35 if not sick else -30, c) + leaf(22, -50, 26, (9, 14, 7)[kind], -35 if not sick else 30, c) + (el(0, -74, 10, 18, c) if not sick else ''), x, y)
b = rect(20, 110, 365, 400, '#a9794a', 6) + rect(415, 110, 365, 400, '#a9794a', 6)
for k in range(9): b += crop(85 + (k % 3) * 118, 215 + (k // 3) * 130, 0, True) + crop(480 + (k % 3) * 118, 215 + (k // 3) * 130, (k % 3 + k // 3) % 3, (k % 3 + k // 3) % 3 == 0)
put('expl.21', t(400, 58, 'The same disease in two fields', 33) + b + t(202, 552, 'one variety:', 28) + t(202, 586, 'all nine are dead', 27) + t(598, 552, 'three varieties:', 28) + t(598, 586, 'six are still alive', 27))
b = rect(0, 0, 398, 600, '#dcebf5', 0) + ''.join(thin(30, y, 290, y, '#6b7280', 8) + ''.join(rect(44 + k * 62, y - 74, 50, 68, '#fffef8', 3) + dot(60 + k * 62, y - 30, 5, '#b98a3c') + dot(74 + k * 62, y - 24, 5, '#b98a3c') + dot(80 + k * 62, y - 38, 5, '#b98a3c') for k in range(4)) for y in (220, 330, 440)) + rect(330, 150, 26, 250, '#fff', 13) + rect(338, 310, 10, 74, '#d8402f', 4) + circ(343, 400, 22, '#d8402f') + t(338, 130, '−18 °C', 26)
b += rect(402, 0, 398, 600, SKY, 0) + f'<rect x="402" y="440" width="398" height="160" fill="{SOIL}"/>' + ''.join(rice(464 + k * 72, 446, 0, .62) for k in range(3)) + path('M690,350 C640,390 650,460 690,470 L740,470 C780,460 790,390 740,350Z', '#c9693f') + rect(684, 332, 62, 20, '#c9693f', 4)
put('expl.22.0', b + thin(400, 0, 400, 600, INK, 5) + t(200, 50, 'a cold seed bank', 31) + t(600, 50, 'a farmer\'s field', 31) + t(200, 510, 'the seeds stay', 28) + t(200, 544, 'just the same', 28) + t(600, 510, 'the plants change', 28, 'middle', '#fff') + t(600, 544, 'a little every year', 28, 'middle', '#fff'))
def dand(x, y, opn):
    b = path('M0,0 L0,240', 'none', 10, '#7a9a4a')
    if opn:
        for k in range(26):
            a = k * 6.283 / 26; b += thin(0, 0, round(70 * math.cos(a)), round(70 * math.sin(a)), '#7f8790', 2.5) + ''.join(thin(round(70 * math.cos(a)), round(70 * math.sin(a)), round(98 * math.cos(a + e)), round(98 * math.sin(a + e)), '#fff', 3) for e in (-.14, 0, .14))
        b += circ(0, 0, 18, '#8a6a4a')
    else: b += path('M-20,0 C-30,-50 -14,-110 0,-120 C14,-110 30,-50 20,0Z', '#fff') + ''.join(thin(d, -6, d * .3, -106, '#7f8790', 2.5) for d in (-14, -7, 0, 7, 14)) + path('M-24,-6 C-20,26 20,26 24,-6Z', '#6b8a3a')
    return g(b, x, y)
put('expl.23', rect(402, 0, 398, 600, '#c3ced8', 0) + band(540, GR, 60) + dand(190, 300, 1) + dand(600, 300, 0) + sun(330, 170, 32) + g(B.tuft(0, 0, .8), 320, 300) + g(B.tuft(0, 0, .8), 350, 390) + el(590, 130, 90, 36, '#8a95a3') + el(650, 120, 60, 34, '#8a95a3') + thin(400, 0, 400, 600, INK, 5) + t(200, 56, 'dry air: open', 32) + t(600, 56, 'damp air: closed', 32), SKY)

# --- flashcards
b = f'<circle cx="0" cy="0" r="0"/>'
put('term.6', ''.join(mahog(x, y, .72, r) for x, y, r in ((210, 120, -10), (330, 235, 200), (230, 350, 20), (330, 470, 170))) + path('M520,250 C620,230 640,320 540,330', 'none', 7, WIND) + ar(560, 330, 520, 330, WIND, 7) + t(600, 390, 'the fall itself', 28) + t(600, 424, 'turns the wing', 28) + ar(60, 130, 60, 480) + t(60, 530, 'falling', 27), SKY)
put('term.8', f'<rect width="800" height="600" fill="{SEA}"/>' + ''.join(f'<path d="M{400+r},300 A{r},{r*.8} 0 1 1 {400+r*.5:.0f},{300-r*.69:.0f}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' + ar(400 + r * .36, 300 - r * .745, 400 + r * .62, 300 - r * .6, '#fff', 7) for r in (90, 150, 215)) + circ(400, 300, 30, '#33415a') + t(400, 575, 'water going round and down a drain', 30) + t(400, 356, 'drain', 25))
put('term.10', f'<rect y="260" width="800" height="340" fill="{SEA}"/>' + path('M0,262 C60,200 180,200 230,262Z', GR) + path('M580,262 C640,190 760,200 800,262Z', GR) + dashed([(170, 290), (280, 400), (330, 420)], '#fff', 5) + dashed([(510, 420), (600, 380), (660, 290)], '#fff', 5) + cocowhole(420, 420, .8) + f'<path d="M290,440 q34,-16 68,0 t68,0 t68,0 t68,0 L562,520 L290,520Z" fill="{SEA}"/>' + t(110, 160, 'one island', 29) + t(690, 150, 'another', 29) + t(400, 570, 'a coconut in the husk, floating', 29), SKY)
put('term.13', fl.replace('<ellipse', '<ellipse') .join(('<g transform="translate(-200 30)">', '</g>')) + g(strips(0, 0, 1.25), 420, 290) + t(400, 560, 'the strips curl and the seeds fly out', 29))

# --- worksheet, roots
b = spinner(330, 250, 1.35) + ar(330, 420, 330, 560, DOWN, 9) + ar(330, 210, 330, 70, UP, 9) + path('M270,330 C276,372 384,372 392,330', 'none', 6, WIND) + ar(386, 350, 394, 318, WIND, 6)
for n, x, y, a, c in ((1, 40, 120, 220, 190), (2, 520, 90, 342, 110), (3, 560, 330, 398, 338), (4, 40, 430, 312, 384), (5, 520, 520, 342, 500)):
    s = x > 300; b += thin(x + (0 if s else 170), y, a, c, INK, 2.5) + rect(x, y - 26, 190, 52, '#fffef8', 4) + t(x + 24, y + 9, f'{n}', 28)
put('ws.ws-core.5', b)
put('roots.0', band(520, '#d9b98a') + person(330, 270, 1.05, '#e0703a') + spinner(480, 130, .6) + dash(480, 200, 480, 500) + t(640, 340, 'open your', 28) + t(640, 376, 'fingers, watch', 28), '#f6ead2')

# --- steps
plate = el(400, 330, 350, 210, '#c9d0da') + el(400, 330, 316, 182, STEEL)
drum = path('M130,300 C240,240 420,220 560,250 L556,276 C420,250 250,270 138,324Z', '#6f9a3f')
gnut = lambda x, y: path(f'M{x-40},{y} C{x-40},{y-30} {x-8},{y-24} {x},{y-12} C{x+10},{y-26} {x+42},{y-26} {x+40},{y+2} C{x+38},{y+28} {x+10},{y+22} {x},{y+10} C{x-10},{y+26} {x-40},{y+26} {x-40},{y}Z', '#d9a863') + thin(x - 26, y - 4, x - 10, y - 2, INK, 2) + thin(x + 12, y - 4, x + 28, y - 2, INK, 2)
put('setup.a1.0', plate + drum + B.huskbit(220, 400, 1.1) + tomato(360, 390, .9) + path('M440,330 q26,-44 66,-10 q30,26 60,-4 q16,34 -24,48 q-66,18 -102,-34Z', '#8a5a34') + gnut(450, 440) + gnut(542, 436) + B.cotton(610, 360, 1) + ''.join(t(x, y, s, 25) for x, y, s in ((330, 210, 'drumstick'), (232, 464, 'husk'), (360, 334, 'tomato'), (520, 292, 'tamarind'), (490, 484, 'groundnuts'), (640, 420, 'cotton'))) + t(400, 60, 'How would each one travel?', 32))
put('setup.a1.1', B.drumopen(270, 190, 1.4) + t(270, 280, 'a drumstick, cut open', 28) + ar(420, 250, 520, 330) + B.wingseed(600, 420, 1.6) + t(600, 120, 'one seed', 28) + t(330, 450, 'seed', 28) + thin(366, 444, 572, 424) + t(330, 530, 'a thin, papery wing', 28) + thin(470, 520, 532, 470))
note_t = lambda title, *a, **k: t(400, 64, title, 32) + table(*a, **k)
put('setup.a1.2', note_t('Your table', 30, 110, (170, 170, 110, 110, 180), (90,) + (78,) * 5, ('fruit', 'first|guess', 'fell?', 'floats?', 'what I|think now'), (('drumstick',), ('coconut',), ('tomato',), ('tamarind',), ('groundnut',))) + pencil(700, 470, 60))
put('setup.a2.0', el(400, 360, 300, 130, '#fffef8') + el(400, 350, 250, 98, SEA) + poly([(290, 338), (510, 322), (516, 352), (296, 368)], '#fff') + hand(520, 322, .9, 16) + t(210, 190, 'strip of paper, 10 cm long', 28) + thin(250, 204, 350, 334) + t(400, 540, 'only the under side gets wet', 29))
b = rect(40, 30, 720, 300, SKY, 4) + thin(400, 30, 400, 330, INK, 8) + sun(200, 140, 40) + rect(0, 330, 800, 270, '#c99c62', 0) + el(400, 450, 330, 110, '#fffef8')
for k in range(8): x, y = 180 + (k % 4) * 146, 420 + (k // 4) * 62; b += path(f'M{x-58},{y} C{x-30},{y-22} {x+30},{y-22} {x+58},{y} C{x+30},{y+20} {x-30},{y+20} {x-58},{y}Z', '#7bbf4e') + path(f'M{x-42},{y} C{x-20},{y-9} {x+20},{y-9} {x+42},{y} C{x+20},{y+9} {x-20},{y+9} {x-42},{y}Z', '#cfe8a8')
put('setup.a2.1', b + t(400, 590, 'eight empty halves, flat and green', 28))
bx = lambda l, r: rect(60, 150, 320, 330, '#fff', 4) + rect(420, 150, 320, 330, '#fff', 4) + t(220, 530, l, 30) + t(580, 530, r, 30)
put('setup.a2.2', note(20, 90, 760, 480) + t(400, 60, 'The same pod half, two pictures', 31) + bx('day 1', 'day 3') + path('M110,320 C160,280 280,280 330,320 C280,356 160,356 110,320Z', '#7bbf4e') + spot(580, 330) + pencil(690, 430, 60))
put('setup.a3.0', band(470, '#c9a46a') + grass(440, 800, 480, 110, 44) + leg(190, 200, 210) + sock(190, 350, 1) + t(530, 180, 'the sock goes over the shoe', 28) + thin(330, 196, 236, 300) + path('M120,466 h220 v14 h-220Z', '#5b371b') + t(620, 540, 'rough, dry grass', 29), SKY)
put('setup.a3.1', band(480, '#c9a46a') + leg(280, 150, 160) + sock(280, 290, .95) + leg(500, 150, 160) + path('M462,140 h76 v240 h90 q34,40 -10,54 h-156Z', '#4a5068') + grass(0, 800, 490, 74, 84) + t(400, 560, '50 steps', 33), SKY)
lens = lambda x, y: line([(x + 40, y + 40), (x + 100, y + 100)], 20, f'stroke="{WOOD}"') + circ(x, y, 58, '#eaf4fa')
put('setup.a3.2', rect(50, 110, 480, 420, '#fffef8', 4) + sock(220, 330, 1) + lens(630, 200) + line([(600, 420), (740, 480)], 7, 'stroke="#68707f"') + line([(600, 420), (732, 502)], 7, 'stroke="#68707f"') + t(290, 80, 'white paper', 28) + t(640, 350, 'hand lens', 27) + t(670, 552, 'tweezers', 27) + ''.join(thin(420 + (k % 2) * 44, 180 + k * 44, 440 + (k % 2) * 44, 196 + k * 44, '#7a5a2a', 5) for k in range(7)))
put('setup.a4.0', note_t('Ten plant foods', 30, 110, (180, 170, 190), (84,) + (64,) * 6, ('food', 'my guess', 'where it|came from')) + pencil(520, 470, 60) + circ(680, 300, 104, '#c9d0da') + ''.join(circ(680 + 58 * math.cos(a), 300 + 58 * math.sin(a), 27, f) for a, f in zip([k * 1.047 for k in range(6)], ('#d9a441', '#b5432e', '#3b2b1b', '#8a5a34', '#c9b458', '#6b4a2a'))) + circ(680, 300, 27, '#e8c76a') + t(680, 450, 'spice box', 27))
globe = circ(230, 290, 170, SEA) + path('M120,220 C160,150 250,160 240,220 C230,270 170,280 180,340 C150,330 110,290 120,220Z', GR) + path('M260,300 C320,260 380,290 370,340 C340,400 290,410 280,360Z', GR) + path('M150,455 Q230,500 310,455', 'none', 10, '#7a5230') + rect(216, 476, 28, 50, '#7a5230', 3) + el(230, 536, 84, 16, '#7a5230')
put('setup.a4.1', globe + g(hand(0, 0, .8, 0), 330, 292, 1, 50) + note(480, 120, 270, 420, ''.join(thin(510, 220 + k * 50, 720, 220 + k * 50, '#b9b9b9', 3) for k in range(6)) + t(615, 172, 'my ten foods', 29)) + t(230, 60, 'a map or a globe', 29))
put('setup.a4.2', ''.join(rect(40, 110 + k * 155, 720, 130, '#fffef8', 12) + t(400, 186 + k * 155, s, 34) for k, s in enumerate(('Who carried the seeds?', 'How did they cross the sea?', 'Why did they want to?'))) + t(400, 64, 'For your three farthest foods', 31))
def heap(x, c, n, rx, ry, sd):
    random.seed(sd); b = ''
    for k in range(n): a, r = random.random() * 6.283, math.sqrt(random.random()); b += el(round(x + 82 * r * math.cos(a)), round(300 + 62 * r * math.sin(a)), rx, ry, c, random.randint(0, 170))
    return b
put('setup.a5.0', el(400, 310, 380, 190, '#c9d0da') + el(400, 310, 350, 164, STEEL) + heap(180, '#fffef8', 46, 17, 5, 1) + heap(400, '#fffef8', 54, 10, 8, 2) + heap(620, '#b5543a', 50, 12, 6, 3) + t(180, 545, 'long and thin', 28) + t(400, 545, 'short and round', 28) + t(620, 545, 'red', 28) + t(400, 64, 'Three kinds of rice', 32))
put('setup.a5.1', note(40, 40, 540, 520, t(310, 96, 'Ask an older person', 31) + ''.join(t(70, 166 + k * 96, f'{k+1}  {s}', 27, 'start') + thin(104, 200 + k * 96, 540, 200 + k * 96, '#b9b9b9', 3) for k, s in enumerate(('Which kinds did you eat?', 'Which are hard to find now?', 'Who kept the seeds?', 'How did they store them?')))) + phone(690, 250, 1.1).replace('0.0', '') + pencil(680, 480, 60))
put('setup.a5.2', rect(60, 90, 480, 440, '#fffef8', 16) + t(90, 150, 'Name:', 29, 'start') + rect(90, 176, 420, 170, '#fff', 4) + t(300, 270, 'draw it here', 28, 'middle', '#8a8f9c') + t(90, 400, 'Where it grows:', 28, 'start') + t(90, 464, 'What is special:', 28, 'start') + ''.join(g(pencil(0, 0, 90).replace('#f4c542', c), 610 + k * 60, 300) for k, c in enumerate((RED, LF, UP))) + t(400, 60, 'A card for one variety', 32))
def board():
    b = ''; s = 104
    for k in range(21):
        r, c = divmod(k, 7); f = '#c3c3c3' if k < 3 else ('#a3cc74' if k < 9 else (SEA if k < 12 else '#c98a66'))
        b += rect(36 + c * s, 130 + r * s, s, s, f, 0) + t(36 + c * s + 52, 130 + r * s + 62, str(k), 30)
    return b
put('setup.g1.0', t(400, 48, 'Your hillside: squares 0 to 20', 32) + t(400, 84, '(make one long row; here the row is cut in three to fit)', 23) + board() + tree(122, 226, .15) + ''.join(rect(x, y - 24, 30, 30, c, 3) + t(x + 44, y, l, 27, 'start') for x, y, c, l in ((60, 490, '#c3c3c3', 'under the tree'), (430, 490, '#a3cc74', 'open ground'), (60, 536, SEA, 'the stream'), (430, 536, '#c98a66', 'the bare hill'))))
die = lambda x, y, n: rect(x - 34, y - 34, 68, 68, '#fff', 12) + ''.join(dot(x + a * 17, y + c * 17, 6) for a, c in {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n])
b = t(400, 54, 'What the die means', 33)
for k, (ns, s) in enumerate((((1, 2), 'calm: stay where you are'), ((3, 4), 'breeze: move 1 square'), ((5,), 'wind: move 2 squares'), ((6,), 'gust: move 3 squares'))): b += ''.join(die(90 + j * 84, 126 + k * 88, n) for j, n in enumerate(ns)) + t(250, 136 + k * 88, s, 30, 'start')
put('setup.g1.1', b + rect(30, 462, 360, 110, '#fffef8', 10) + circ(80, 516, 24, '#e0b878') + t(120, 526, 'chana: 2 rolls', 30, 'start') + rect(410, 462, 360, 110, '#fffef8', 10) + el(460, 516, 20, 15, '#7ba23c') + t(500, 526, 'moong: 6 rolls', 30, 'start'))
score = lambda n, r: table(30, 120, (170,) + (72,) * n + (130,), (80,) + (110,) * r, ('',) + tuple(str(k + 1) for k in range(n)) + ('total',), (('player 1',), ('player 2',)), 27)
put('setup.g1.2', t(400, 70, 'Points for each seed', 32) + score(6, 2) + pencil(640, 500, 20))
put('setup.g2.0', ''.join(rect(60 + k * 8, 210 - k * 8, 230, 300, '#8fb0e8', 12) for k in range(5)) + t(210, 340, 'clues', 30) + t(210, 376, 'down', 30) + rect(400, 130, 350, 380, '#fffef8', 14) + ''.join(t(430, 220 + k * 110, f'clue {k+1}', 31, 'start') + t(720, 220 + k * 110, p, 29, 'end', DOWN) for k, p in enumerate(('3 points', '2 points', '1 point'))) + t(400, 64, 'Guess early and get more points', 31))
bub = lambda x, y, w, h, s, tx: rect(x, y, w, h, '#fffef8', 30) + poly([(tx, y + h - 2), (tx + 40, y + h - 2), (tx + 10, y + h + 40)], '#fffef8') + t(x + w / 2, y + h / 2 + 10, s, 30)
face = lambda x, y, c: path(f'M{x-90},600 C{x-90},{y+70} {x+90},{y+70} {x+90},600Z', c) + circ(x, y, 62, '#a9714b') + path(f'M{x-64},{y+4} C{x-74},{y-90} {x+74},{y-90} {x+64},{y+4} C{x+40},{y-34} {x-30},{y-40} {x-64},{y+4}Z', '#2a2733') + dot(x - 20, y + 6, 5) + dot(x + 22, y + 6, 5) + path(f'M{x-16},{y+30} q16,12 34,0', 'none', 4)
put('setup.g2.1', face(190, 400, '#e0703a') + face(610, 400, '#3a78b8') + bub(40, 90, 330, 130, 'Clue 1: My skin…', 170) + bub(430, 90, 330, 130, 'Is it the wind?', 590) + rect(150, 490, 90, 110, '#fffef8', 6) + t(190, 50, 'the reader', 28) + t(600, 50, 'the guesser', 28))
put('setup.g2.2', t(400, 70, 'Points for each card', 32) + score(6, 2).replace('>6<', '>…<') + pencil(640, 500, 20))
put('setup.e1.0', spinner(200, 250, 1.3) + shorty(480, 250, 1.3) + packet(680, 290, 1.3) + ar(190, 150, 46, 150, INK, 3) + ar(56, 150, 198, 150, INK, 3) + t(124, 132, '9 cm', 27) + t(200, 440, 'long wings', 29) + t(480, 440, 'short wings', 29) + t(680, 440, 'packet', 29) + t(480, 476, '(folded in half)', 25) + t(400, 64, 'The same size of strip, one clip each', 31) + t(400, 560, 'one wing towards you, one wing away', 28))
put('setup.e1.1', t(150, 110, '?', 60) + t(400, 110, '?', 60) + t(650, 110, '?', 60) + spinner(150, 220, .95) + shorty(400, 220, .95) + packet(650, 240, 1) + note(120, 380, 560, 180, t(150, 440, 'slowest to fall:', 30, 'start') + thin(400, 446, 650, 446, '#8a8f9c', 3) + t(150, 510, 'farthest from the fan:', 30, 'start') + thin(480, 516, 650, 516, '#8a8f9c', 3)))
door = lambda b='': band(560, '#d9b98a', 40) + frame(60, 60, 560) + thin(50, 130, 126, 130, DOWN, 6)
fall2 = lambda m: door() + person(250, 262, 1.13, '#6a9a5a', '#4a4f66', False) + m(320, 138) + person(600, 362, .75, '#e0703a', '#4a4f66').replace('M34,56 L62,-46', 'M34,56 L-20,96').replace(circ(62, -56, 15, '#a9714b'), circ(-26, 100, 14, '#a9714b')) + phone(576, 408, .5) + ar(420, 170, 420, 552, INK, 4) + ar(420, 552, 420, 136, INK, 4) + t(434, 250, '2 metres', 28, 'start')
put('setup.e1.2', fall2(lambda x, y: spinner(x + 30, y + 10, .42)) + t(420, 46, 'all fans off, windows shut', 30), '#f6ead2')
lane = lambda on, extra='': band(520, '#d9b98a', 80) + rect(20, 400, 150, 22, WOOD, 3) + rect(34, 420, 18, 102, WOOD, 2) + rect(138, 420, 18, 102, WOOD, 2) + fan(90, 230, on, .95, 60) + hand(400, 200, .8) + spinner(400, 222, .6) + rect(360, 516, 80, 14, '#f2c744', 2) + dash(400, 300, 400, 510) + extra
put('setup.e1.3', lane(True) + ar(110, 360, 396, 360, INK, 4) + ar(396, 360, 106, 360, INK, 4) + t(270, 396, '50 cm', 28) + t(400, 566, 'start mark', 28) + t(610, 300, 'open your fingers,', 28) + t(610, 334, 'don\'t push', 28), '#f6ead2')
put('setup.e1.4', note_t('Work out the means', 40, 110, (230, 230, 240), (96, 100, 100, 100), ('flier', 'mean time|(seconds)', 'mean distance|(cm)'), (('long wings',), ('short wings',), ('packet',)), 28) + pencil(650, 480, 30) + t(300, 560, 'then put them in order', 28))
put('setup.e1.5', lane(False, spot(610, 490)) + t(90, 90, 'fan off', 29) + t(400, 566, 'start mark', 28) + t(610, 300, 'Where will it', 28) + t(610, 334, 'land now?', 28), '#f6ead2')
b = f'<rect width="800" height="600" fill="#e3c89c"/>' + rect(20, 220, 90, 160, '#68707f', 20) + el(112, 300, 20, 92, '#eaf4fa') + wind(146, 230, 3, 60, 44) + rect(232, 268, 14, 64, '#f2c744', 2)
for k in range(5): x = 340 + k * 100; b += thin(x, 130, x, 470, '#fff', 8) + t(x, 510, str(50 * (k + 1)), 28)
put('setup.e2.0', b + t(239, 376, 'start', 27) + t(239, 406, 'mark', 27) + t(66, 190, 'fan', 28) + t(440, 60, 'The floor, seen from above', 32) + t(540, 552, 'centimetres from the start mark', 28))
tally = ''.join(t(520, 110 + k * 68, s, 26, 'start') + thin(660, 118 + k * 68, 770, 118 + k * 68, '#b9b9b9', 3) for k, s in enumerate(('0–50', '50–100', '100–150', '150–200', '200–250', 'over 250')))
put('setup.e2.1', band(540, '#d9b98a', 60) + fan(80, 220, True, .9, 130) + hand(350, 190, .8) + spinner(350, 212, .58) + rect(312, 534, 76, 14, '#f2c744', 2) + dash(350, 290, 350, 528) + note(500, 40, 284, 470, tally) + pencil(700, 540, 20) + t(150, 60, 'the same', 28) + t(150, 94, 'spinner, 30 times', 27), '#f6ead2')
put('setup.e2.2', t(400, 64, 'One coin for every landing', 32) + thin(20, 470, 780, 470, INK, 5) + ''.join(t(80 + k * 128, 506, x, 25) for k, x in enumerate(('0–50', '50–100', '100–150', '150–200', '200–250', '250+'))) + ''.join(rect(48 + k * 128, 400, 64, 64, '#fffef8', 32, 'stroke-dasharray="8 7"') for k in range(6)) + hand(336, 400, .95) + circ(336, 424, 26, '#c9ced8') + ''.join(circ(640 + (k % 6 - 2.5) * 40, 124 + (k // 6) * 38, 22, '#c9ced8') for k in range(30)) + t(640, 332, 'your pile of 30 coins', 26) + t(400, 560, 'centimetres from the start mark', 27))
two = lambda a, c: note(60, 70, 680, 460, t(100, 150, a, 32, 'start') + ''.join(thin(100, y, 700, y, '#b9b9b9', 3) for y in (210, 260, 390, 440, 490)) + t(100, 340, c, 32, 'start')) + pencil(690, 500, 50)
put('setup.e2.3', two('I expected…', 'My bars show…'))
spoonf = lambda x, y, half=False: rect(x + 20, y - 7, 120, 14, '#c9ced8', 6) + el(x, y, 38, 24, '#dfe3ea') + (path(f'M{x-30},{y} A30,18 0 0 0 {x},{y+18} L{x},{y-18} A30,18 0 0 0 {x-30},{y}Z', '#fff', 2) if half else el(x, y, 30, 18, '#fff'))
put('setup.e3.0', tumbler(210, 70, 'SALT') + tumbler(590, 70, 'PLAIN') + spoonf(110, 360) + spoonf(110, 420, True) + t(330, 400, '1½ level', 27) + t(330, 432, 'teaspoons', 27) + t(330, 464, 'of salt', 27) + moongs(180, 510) + moongs(590, 400) + t(180, 582, '10 moong seeds', 27) + t(590, 480, '10 moong seeds', 27) + t(400, 46, '200 ml of water in each', 29))
pl = lambda x, l: el(x, 290, 180, 150, '#c9d0da') + el(x, 290, 156, 128, STEEL) + rect(x - 104, 220, 208, 140, '#fffef8', 6) + moongs(x, 276, 14) + rect(x - 66, 462, 132, 52, '#fffef8', 4) + t(x, 498, l, 30)
put('setup.e3.1', pl(205, 'SALT') + pl(595, 'PLAIN') + t(400, 70, 'ten seeds on a damp cloth, on each plate', 30))
put('setup.e3.2', rooted(330, 230, 1.35) + t(330, 60, 'a moong seed, drawn very large', 30) + t(560, 440, 'the root', 32, 'start') + thin(552, 432, 440, 420) + t(330, 560, 'Can you see a root? Then count that seed.', 29))
put('setup.e3.3', note_t('How many have sprouted?', 50, 130, (210, 210, 210), (90, 120, 120), ('out of 10', 'day 3', 'day 4'), (('SALT',), ('PLAIN',)), 30) + pencil(700, 480, 50))
put('setup.p1.0', rect(300, 0, 60, 90, '#9aa3b2', 4) + rect(300, 60, 130, 40, '#9aa3b2', 6) + rect(394, 90, 40, 40, '#9aa3b2', 4) + rect(404, 130, 20, 190, '#9fd3ee', 8) + path('M290,300 C300,420 530,420 540,300Z', '#eef2f6') + ''.join(thin(300 + k * 22, 306, 330 + k * 16, 384, '#9aa3b2', 2) for k in range(11)) + el(415, 300, 126, 22, '#dfe5ee') + line([(540, 300), (720, 280)], 16, 'stroke="#68707f"') + ''.join(el(360 + k * 15, 300 + (k % 3) * 7 - 6, 8, 5, '#ecd29a', k * 40) for k in range(9)) + t(200, 440, 'tomato seeds', 28) + thin(230, 412, 352, 308) + t(415, 540, 'rub till the jelly is gone', 31))
b = el(280, 330, 250, 190, '#c9d0da') + el(280, 330, 224, 166, STEEL) + rect(100, 220, 360, 210, '#fffef8', 6)
for k, (l, c, r1, r2) in enumerate((('tomato', '#ecd29a', 9, 6), ('chilli', '#e8b94a', 9, 8), ('methi', '#a9783a', 9, 6))): b += ''.join(el(135 + k * 115 + (j % 3) * 24, 260 + (j // 3) * 26, r1, r2, c, j * 30) for j in range(10)) + t(160 + k * 115, 400, l, 25) + (thin(220 + (k - 1) * 120, 226, 220 + (k - 1) * 120, 424, '#9aa3b2', 3) if k else '')
b += rect(580, 190, 180, 310, '#eaf4fa', 20) + rect(590, 150, 160, 44, '#c0392b', 6) + f'<rect x="584" y="440" width="172" height="52" rx="12" fill="#fff"/>' + ''.join(rect(606 + (k % 2) * 66 + (30 if k == 2 else 0), 350 - (k // 2) * 84, 60, 74, '#e9d8b0', 3) for k in range(3)) + t(670, 476, 'dry rice', 26)
put('setup.p1.1', b + t(280, 70, '10 of each kind on a damp cloth', 29) + t(670, 120, 'the rest', 28) + t(670, 548, 'a dry jar', 28))
put('setup.p1.2', rooted(330, 230, 1.35).replace('#7ba23c', '#c99a52') + t(330, 60, 'a methi seed, drawn very large', 30) + t(560, 440, 'the root', 32, 'start') + thin(552, 432, 440, 420) + t(330, 560, 'Count every seed with a root.', 30))
put('setup.p1.3', note_t('How many are alive?', 40, 120, (180, 160, 160, 210), (90, 100, 100, 100), ('out of 10', 'day 7', 'day 12', 'percent|alive'), (('tomato',), ('chilli',), ('methi',)), 29) + pencil(680, 520, 20) + t(300, 570, 'count × 10 = percent', 29))
put('setup.c1.0', rect(60, 130, 330, 220, '#fff', 2) + t(225, 250, 'paper', 29) + t(225, 110, '15 cm', 28) + t(74, 390, '10 cm high', 27, 'start') + clip(480, 230, 1.8) + t(480, 330, 'one clip', 27) + B.tape(640, 210).replace(B.TABLE, CREAM) + t(640, 330, 'tape, 20 cm', 27) + ''.join(path(f'M90,{440 + k * 28} q60,-16 120,0 t120,0', 'none', 4, '#c0392b') for k in range(4)) + t(210, 570, 'four threads, 15 cm each', 26) + B.scissors(580, 450, .95).replace(B.TABLE, CREAM) + t(700, 470, 'scissors', 27) + t(400, 54, 'What will you build?', 32))
put('setup.c1.1', note_t('Change one thing each time', 40, 110, (130, 290, 300), (80, 120, 120, 120), ('try', 'what it did', 'what I\'ll change'), (('1',), ('2',), ('3',)), 29) + pencil(690, 490, 60))
put('setup.c1.2', fall2(lambda x, y: rect(x - 4, y + 8, 62, 62, '#fff', 4) + t(x + 27, y + 52, '?', 40)) + t(420, 46, 'your design, three times', 30), '#f6ead2')
put('setup.c2.0', A.rajma(210, 200, 4.4) + t(210, 320, 'one rajma bean', 28) + ''.join(rect(370 + k * 34, 130, 22, 150, '#fff', 2) for k in range(4)) + t(430, 320, 'paper strips', 27) + B.tape(640, 200).replace(B.TABLE, CREAM) + t(650, 320, 'tape', 27) + ''.join(line([(110 + k * 30, 380), (120 + k * 30, 510)], 6, 'stroke="#8a6a3a"') for k in range(5)) + t(180, 560, 'broom bristles', 27) + B.thread(400, 445) + t(400, 560, 'thread', 27) + B.scissors(630, 440, .9).replace(B.TABLE, CREAM) + t(640, 560, 'scissors', 27) + t(400, 60, 'How could it hold on?', 32))
put('setup.c2.1', band(480, '#d9b98a', 120) + leg(230, 190, 200) + sock(230, 330, 1) + ar(390, 380, 500, 380) + el(600, 452, 40, 28, '#c9a06a') + t(600, 464, '?', 38) + t(600, 540, 'your seed', 29) + t(560, 200, 'brush past once', 30), '#f6ead2')
put('setup.c2.2', t(400, 70, 'Did your seed do all three?', 33) + ''.join(rect(90, 130 + k * 140, 84, 84, '#fffef8', 6) + t(210, 184 + k * 140, s, 32, 'start') for k, s in enumerate(('caught on the sock by itself', 'stayed on for 20 steps', 'came off with one firm rub'))))
things = rect(30, 30, 740, 540, '#e8d0a4', 20)
put('flow.e2', things + spinner(190, 170, .95) + t(190, 320, 'long-wing spinner', 26) + fan(430, 160, False, .8, 20) + t(430, 320, 'fan', 27) + B.tape(620, 170).replace(B.TABLE, '#e8d0a4') + t(630, 320, 'tape', 27) + rect(110, 400, 170, 50, '#f2c744', 4) + ''.join(thin(126 + k * 18, 400, 126 + k * 18, 420) for k in range(9)) + t(195, 510, 'measuring tape', 26) + note(440, 380, 100, 100, t(490, 440, 'notes', 23)) + pencil(630, 430, -30) + t(540, 530, 'notebook and pencil', 26))

# --- story
hill = lambda: path('M380,600 C420,300 520,130 640,110 C720,100 800,170 820,240 L820,600Z', '#b5563a')
stones = ''.join(el(x, y, 15, 9, '#8f8a86') for x, y in ((520, 400), (640, 300), (700, 430), (590, 500), (740, 250), (660, 520)))
stumps = ''.join(rect(x, y, 15, 34, '#2a2733', 2) for x, y in ((560, 300), (650, 190), (720, 330), (620, 420)))
stream = path('M330,600 C360,500 350,420 400,390 L440,410 C400,450 420,520 410,600Z', SEA)
house = lambda x, y, s=1: g(rect(-60, -70, 120, 70, '#f0d9a8', 2) + poly([(-78, -70), (0, -120), (78, -70)], '#c0583a') + rect(-14, -44, 28, 44, '#7a4c22', 2), x, y, s)
put('story.0', f'<rect y="470" width="800" height="130" fill="{GR}"/>' + hill() + stones + stumps + stream + house(250, 480) + rect(96, 190, 28, 300, WOOD, 3) + el(110, 170, 90, 70, DK) + el(60, 210, 56, 44, DK) + el(165, 210, 56, 44, DK), '#f8e3cf')
put('story.2', band(480, GR, 120) + rect(160, 190, 40, 300, WOOD, 3) + el(180, 140, 140, 84, DK) + el(90, 200, 76, 54, DK) + el(270, 200, 76, 54, DK) + rect(470, 380, 150, 104, '#e6cfa0', 2) + poly([(446, 380), (545, 310), (644, 380)], '#8a5a36') + t(545, 444, 'cowshed', 25) + dashed([(300, 90), (420, 150), (560, 250), (700, 440)], INK, 4) + honne(330, 104, .55) + honne(560, 244, .55, 30) + honne(706, 462, .55) + g(path('M-40,110 C-40,40 40,40 40,110Z', '#3a78b8') + path('M-20,100 L60,104', 'none', 24, INK) + path('M-20,100 L60,104', 'none', 17, '#4a4f66') + circ(0, 10, 34, '#a9714b') + path('M-36,8 C-40,-50 40,-50 36,8 C20,-14 -20,-14 -36,8Z', '#2a2733') + circ(-34, -16, 13, '#2a2733') + dot(8, 2, 4) + dot(24, 2, 4), 320, 390) + path('M380,484 q40,-6 80,0 l-10,26 h-60Z', '#c99c62') + ''.join(honne(150 + k * 26, 500 + (k % 2) * 14, .35) for k in range(5)) + wind(560, 90, 2, 120) + t(710, 530, 'the lane', 27), SKY)
far = lambda: path('M360,600 C420,400 560,300 680,300 C760,300 800,330 820,350 L820,600Z', '#b5563a')
ledge = lambda: path('M0,300 L300,300 L330,340 L250,370 L210,600 L0,600Z', '#3b3b46')
put('story.3', far() + ledge() + person(190, 145, .62, '#3a78b8') + honne(232, 96, .32) + dashed([(250, 90), (380, 110), (500, 170)], INK, 4) + wind(330, 40, 1, 130) + t(110, 420, 'the Black Rock', 26, 'middle', '#fff'), SKY)
put('story.4', far() + ledge() + person(130, 145, .62, '#3a78b8') + g(person(0, 0, .46, '#e0a030', '#4a4f66', False), 236, 182) + ''.join(honne(x, y, s, r) for x, y, s, r in ((300, 130, .4, 0), (380, 90, .36, 20), (440, 190, .32, 50), (530, 150, .28, 10), (600, 240, .24, 70), (690, 200, .2, 30), (360, 250, .36, 0))) + path('M300,600 C330,540 330,500 370,480 L410,500 C370,530 390,570 380,600Z', SEA), SKY)
lf = lambda x, y, r: g(path('M0,0 C-34,-20 -40,-84 -12,-104 L0,-94 L12,-104 C40,-84 34,-20 0,0Z', '#5fae4a') + thin(0, -4, 0, -90, '#2f6f2a', 3), x, y, 1, r)
put('story.5', f'<rect width="800" height="600" fill="#b98a5a"/>' + note(420, 60, 340, 480, ''.join(thin(450, 130 + k * 50, 730, 130 + k * 50, '#c9d3dd', 3) for k in range(8))) + path('M220,520 C230,420 220,300 226,190', 'none', 8, '#4f8f35') + lf(226, 196, 0) + ''.join(lf(222, y, r) for y, r in ((270, 62), (290, -62), (360, 66), (380, -66), (450, 70), (470, -70))) + t(226, 570, 'a honne leaf', 29, 'middle', '#fff'))

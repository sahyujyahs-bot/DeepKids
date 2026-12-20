"""Card-front pictures for science L5 animals, body and bones units (card_h366 list).
python3 app/build/drawings_py/card_h366.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK, ant
from card_h357 import P, R, L, Q, table, flame, drop, steam, bowl, glass, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DGREEN, DBROWN, GOLD, TAN, MILK, WATER

D = {}
def put(key, body): D[key] = wrap(body)
def bg(c, y=0, h=600): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{c}"/>'
def tube(d, w, col): return Q(d, w + 8, INK) + Q(d, w, col)
def eye(x, y, r=11): return circ(x, y, r, WHITE) + dot(x + 2, y, r * .5)
def water_bg(): return bg('#9fd3ee') + ''.join(Q(f'M{x},{y} q30,-14 60,0 t60,0', 4, '#ffffffaa') for x, y in ((40, 90), (500, 120), (120, 520), (560, 500)))
def ground(c='#8fc26a', y=470): return bg(SKY, 0, y) + bg(c, y, 600 - y) + L(0, y, 800, y, 4)

# ---------- fish and sea ----------
def fish(col, fin, stripes=None):
    b = P('M-190,0 L-270,-70 Q-245,0 -270,70Z', fin) + P('M-60,-80 Q10,-150 90,-80Z', fin) + P('M-20,70 L-70,125 L50,82Z', fin)
    b += el(0, 0, 200, 90, col)
    for x in (stripes or []): b += Q(f'M{x},-80 Q{x+14},0 {x},80', 9, INK + '88')
    return b + Q('M105,-55 Q130,0 105,55', 5) + eye(150, -20) + Q('M195,15 Q180,25 165,18', 4)
def eel_fish(col, fin, ey=True):
    d = 'M-250,20 Q-150,-50 -50,10 T150,0 T240,0'
    b = tube(d, 70, col) + Q('M-200,-30 Q-100,-80 0,-40 T170,-40', 14, fin)
    return b + eye(215, -12) + Q('M250,18 q-12,8 -26,4', 4)
def shark(col, belly='#e8eef2', spots=False):
    b = P('M-200,30 L-300,-70 L-262,25 L-310,105Z', col) + P('M-10,-50 L15,-140 L90,-38Z', col) + P('M60,50 L10,125 L120,62Z', col)
    b += P('M-200,30 Q-60,-70 140,-25 Q220,-5 275,28 Q180,38 140,58 Q-20,90 -200,30Z', col)
    b += P('M-60,52 Q60,70 140,58 Q180,40 262,32 Q180,45 140,62 Q20,92 -60,52Z', belly)
    if spots:
        for x, y in ((-90, -10), (-30, -32), (30, -20), (90, -12), (-60, 20), (10, 10), (80, 18), (-130, 8), (140, 2)): b += dot(x, y, 6, WHITE)
    for x in (95, 112, 129): b += Q(f'M{x},-5 Q{x+8},15 {x},35', 4)
    return b + eye(190, 8, 9) + Q('M268,32 Q235,38 205,34', 4)
def whale(col='#3a4558'):
    b = P('M-250,30 L-320,-50 L-285,25 L-330,80Z', col) + P('M-250,30 Q-100,-130 100,-95 Q220,-65 262,40 Q200,115 60,110 Q-100,120 -250,30Z', col)
    b += P('M120,60 Q210,70 255,48 Q200,100 100,100Z', WHITE) + P('M20,70 L-30,130 L90,85Z', col) + eye(190, 15, 8)
    return b + ''.join(Q(f'M{x},-100 q{dx},-50 {dx*2},-70', 5, '#ffffffcc') for x, dx in ((60, -14), (60, 14), (60, 0)))
def dolphin(col='#7b8da6'):
    b = P('M-200,30 L-275,-30 L-250,35 L-285,95Z', col) + P('M-200,30 Q-100,-110 70,-70 Q170,-50 215,5 L280,10 L278,32 L205,42 Q120,72 20,62 Q-90,72 -200,30Z', col)
    b += P('M-10,-85 L-45,-155 L45,-72Z', col) + P('M20,60 L-20,125 L80,65Z', col) + P('M-60,50 Q60,75 205,42 Q120,80 20,70Q-40,72 -60,50Z', '#e8eef2')
    return b + eye(170, -8, 8) + Q('M278,25 Q235,36 205,36', 4)
def seahorse(col='#f2a23b'):
    d = 'M0,-200 Q60,-210 68,-165 L125,-152 L122,-135 L66,-130 Q75,-60 40,0 Q62,80 20,130 Q-10,172 -52,140 Q-72,108 -40,100 Q-20,112 -22,122 Q12,100 -10,40 Q-52,-30 -44,-110 Q-44,-190 0,-200Z'
    b = P(d, col) + P('M-40,-60 Q-90,-30 -50,10Z', '#f6c744')
    for y in (-60, -20, 20, 60): b += Q(f'M{-30+(y>0)*5},{y} Q10,{y+12} 36,{y-2}', 4)
    return b + P('M-30,-190 L-10,-230 L10,-200Z', col) + eye(40, -170, 9)
def jellyfish():
    b = ''.join(Q(f'M{x},40 q-20,40 0,80 t0,80 t0,70', 7, '#f4a6b8') for x in (-80, -40, 0, 40, 80))
    return P('M-130,40 Q-130,-130 0,-130 Q130,-130 130,40 Q90,20 65,40 Q30,20 0,40 Q-30,20 -65,40 Q-90,20 -130,40Z', '#e8b8f4') + b + circ(-40, -60, 14, '#ffffffaa') + L(-20, -20, 40, -30, 3, '#c78ad8')
def octopus():
    b = ''
    for k in range(8):
        x = -105 + k * 30
        b += tube(f'M{x},70 q{-30+k*8},60 {-10+k*3},100 t{20-k*4},70', 24, '#d8503a')
    return b + el(0, -20, 120, 110, '#d8503a') + eye(-40, -10, 15) + eye(40, -10, 15) + Q('M-20,50 q20,12 40,0', 4)
def starfish(col='#f28c28'):
    pts = []
    for k in range(10):
        r = 190 if k % 2 == 0 else 80
        a = math.radians(-90 + k * 36)
        pts.append((round(r * math.cos(a)), round(r * math.sin(a))))
    b = poly(pts, col)
    for k in range(5):
        a = math.radians(-90 + k * 72)
        for r in (60, 110, 150): b += dot(round(r * math.cos(a)), round(r * math.sin(a)), 7, '#ffd9a0')
    return b
def crab():
    b = ''
    for sg in (-1, 1):
        for k in range(3): b += tube(f'M{sg*90},{20+k*25} q{sg*60},{-10+k*5} {sg*100},{50+k*18}', 12, '#d8503a')
        b += tube(f'M{sg*120},-30 Q{sg*190},-60 {sg*200},-120', 24, '#d8503a')
        b += P(f'M{sg*170},-100 Q{sg*240},-190 {sg*260},-130 Q{sg*230},-120 {sg*210},-80Z', '#e8593b')
        b += L(sg * 40, -80, sg * 50, -120, 6) + circ(sg * 50, -128, 12, WHITE) + dot(sg * 50, -128, 5)
    return b + el(0, 10, 150, 90, '#e8593b') + Q('M-50,50 q50,25 100,0', 4)
def shark_tooth():
    b = P('M-110,120 L-70,-10 L0,-140 L70,-10 L110,120 Q0,90 -110,120Z', '#f4efe2')
    for k in range(5):
        y = -10 + k * 25
        b += L(-70 + k * 4, y, -86 + k * 4, y + 10, 4) + L(70 - k * 4, y, 86 - k * 4, y + 10, 4)
    return b + P('M-110,120 Q0,90 110,120 L130,190 Q0,160 -130,190Z', '#e8cf9c') + L(0, -90, 0, 70, 4, '#d8cbb0')
def zebrafish(): return fish('#c9d6e4', '#9fb4c9', []) + ''.join(Q(f'M-180,{y} Q0,{y-10} 190,{y}', 6, '#3a5ba5') for y in (-30, -5, 20))
def axolotl():
    b = ''
    for sg in (-1, 1):
        for k in range(3): b += Q(f'M{140},{-20+sg*15} l{60},{sg*(30+k*34)-10}', 12, '#d8503a')
        b += tube(f'M-20,{sg*40} Q-40,{sg*100} -80,{sg*105}', 24, '#f4b8c4') + tube(f'M80,{sg*40} Q100,{sg*100} 140,{sg*105}', 24, '#f4b8c4')
    b += tube('M-120,0 Q-220,-40 -300,10 Q-240,40 -120,20', 40, '#f4b8c4') + el(0, 0, 150, 52, '#f4b8c4') + el(150, 0, 70, 52, '#f4b8c4')
    return b + eye(175, -22, 8) + eye(175, 22, 8) + Q('M200,0 q12,6 24,0', 4)
def frog(col='#6fb94a'):
    b = P('M-120,40 Q-250,20 -230,120 L-150,130Z', col) + P('M-60,60 Q-250,130 -190,170 L-60,130Z', col)
    b += el(0, 20, 150, 90, col) + el(110, -20, 70, 52, col) + circ(120, -74, 24, col) + circ(75, -66, 24, col)
    b += eye(120, -76, 11) + eye(75, -68, 11) + Q('M110,-5 q40,14 80,-4', 4) + el(10, 70, 100, 30, '#d8f0b8')
    return b + P('M70,90 L160,130 L180,150 L80,150Z', col)
def caecilian(): return tube('M-260,60 Q-170,-60 -70,20 T130,0 T260,-40', 56, '#a46a8a') + ''.join(Q(f'M{x},{y-28} l-8,56', 3, INK + '88') for x, y in ((-150, -5), (-100, 12), (-20, 22), (30, 12), (80, -8), (150, -10), (200, -28))) + eye(255, -50, 6)
def earthworm(): return tube('M-260,40 Q-170,-50 -70,20 T130,10 T250,-20', 44, '#d98a86') + tube('M-20,22 Q30,35 70,20', 50, '#c46a68') + ''.join(Q(f'M{x},{y-22} l-6,44', 3, INK + '66') for x, y in ((-200, 0), (-140, -15), (-40, 5), (110, 20), (170, 5), (210, -10)))

# ---------- land animals ----------
def bird(col, belly=None, beak=ORG, wing=None, tail=None):
    b = L(-25, 80, -25, 150, 7, ORG) + L(25, 80, 25, 150, 7, ORG) + L(-60, 150, 0, 150, 7, ORG) + L(-10, 150, 50, 150, 7, ORG)
    b += P('M-80,0 L-220,-30 L-200,30 L-220,60 L-70,40Z', tail or col) + el(0, 20, 110, 75, col) + circ(95, -55, 48, col)
    if belly: b += el(30, 45, 70, 40, belly)
    b += P('M135,-62 L200,-42 L135,-30Z', beak) + eye(108, -64, 10) + el(-20, 15, 70, 36, wing or col, 12)
    return b
def crow(): return bird('#2a2d3a', None, '#4a4d57', '#3a3d4a')
def sparrow(): return bird('#a9794a', '#e8dcc6', '#6b6258', '#7a4a2a')
def penguin():
    b = P('M-70,150 L-30,130 L-30,160Z', ORG) + P('M70,150 L30,130 L30,160Z', ORG)
    b += P('M-90,-30 L-170,60 L-100,80Z', '#2a2d3a') + P('M90,-30 L170,60 L100,80Z', '#2a2d3a') + el(0, 20, 105, 160, '#2a2d3a') + el(10, 40, 70, 125, WHITE) + circ(0, -150, 62, '#2a2d3a')
    return b + eye(-22, -160, 11) + eye(30, -160, 11) + P('M-14,-140 L40,-138 L12,-110Z', ORG) + el(50, -135, 30, 12, '#f6c744', -10)
def platypus():
    b = P('M-150,10 Q-280,20 -300,70 Q-220,60 -150,50Z', '#7a4a2a') + el(0, 0, 170, 75, '#8a5a3a')
    b += ''.join(P(f'M{x},60 l30,60 l-10,18 l-20,-14 l-18,14 l-8,-18Z', '#e8a0a8') for x in (-100, 60))
    return b + el(170, -5, 52, 45, '#8a5a3a') + el(240, 8, 62, 22, '#4a3a4a') + eye(165, -22, 9) + dot(268, 0, 4, '#c9c2b5')
def echidna():
    b = el(0, 40, 210, 130, '#6b4226') + P('M-210,60 Q-120,-160 0,-160 Q150,-150 215,60Z', '#7a4a2a')
    for k in range(34):
        a = math.radians(188 + k * 5)
        b += L(round(190 * math.cos(a)), round(40 + 190 * math.sin(a) * .8), round(250 * math.cos(a)), round(40 + 250 * math.sin(a) * .8), 6, '#e8cf9c')
    b += P('M200,40 L330,70 L330,86 L200,100Z', '#6b4226') + eye(215, 50, 7)
    return b + ''.join(L(x, 150, x - 10, 195, 8, '#4a3a2a') for x in (-120, -60, 90, 150))
def kangaroo():
    b = P('M-100,110 Q-300,170 -330,230 Q-160,200 -60,160Z', '#c4824a') + el(-20, 20, 85, 140, '#c4824a', -12)
    b += P('M-60,110 Q40,100 70,140 L110,200 L-20,206 L-30,170Z', '#b5733c') + el(40, -110, 36, 30, '#c4824a', 15) + el(78, -96, 38, 20, '#c4824a', 15)
    b += P('M20,-130 L10,-190 L48,-135Z', '#c4824a') + eye(46, -112, 7) + dot(112, -98, 5) + el(-20, 140, 40, 24, '#e8c8a0')
    return b + tube('M40,-20 q30,20 55,10', 18, '#c4824a')
def fruit_bat():
    wing = '#5a3a2a'
    b = ''
    for sg in (-1, 1):
        b += P(f'M{sg*30},-40 L{sg*270},-110 L{sg*200},-20 L{sg*250},50 L{sg*140},30 L{sg*110},100 L{sg*30},60Z', wing)
        for tx, ty in ((270, -110), (250, 50), (110, 100)): b += L(sg * 30, -30, sg * tx, ty, 4)
    b += el(0, 10, 45, 80, '#8a5a3a') + circ(0, -85, 36, '#8a5a3a') + P('M-30,-105 L-40,-150 L-14,-118Z', '#8a5a3a') + P('M30,-105 L40,-150 L14,-118Z', '#8a5a3a')
    return b + eye(-14, -90, 8) + eye(14, -90, 8) + el(0, -68, 14, 10, '#c4824a')
def mouse():
    b = Q('M-130,40 Q-250,20 -250,-60 Q-240,-110 -200,-100', 8) + el(-20, 30, 120, 75, '#b0a090') + el(110, 30, 60, 42, '#b0a090', 15) + circ(75, -25, 30, '#f4a6b8') + circ(90, -10, 24, '#b0a090')
    b += eye(125, 20, 8) + circ(170, 40, 8, '#f4a6b8') + L(165, 50, 220, 70, 3) + L(165, 56, 215, 95, 3) + L(165, 44, 220, 38, 3)
    return b + L(-60, 100, -60, 130, 8, '#e8a0a8') + L(40, 100, 40, 130, 8, '#e8a0a8')
def quad(col, leg=None):
    leg = leg or col
    return ''.join(R(x, 40, 34, 150, leg, 10) for x in (-170, -110, 80, 140)) + R(-190, -70, 380, 140, col, 50)
def cow():
    b = quad('#f4efe2') + ''.join(el(x, y, 40, 30, '#2a2d3a', r) for x, y, r in ((-110, -20, 20), (30, 20, -10), (110, -30, 15))) + Q('M-190,-30 Q-230,0 -225,80', 7)
    return b + el(220, -60, 60, 50, '#f4efe2', 20) + el(250, -30, 38, 30, '#f4a6b8', 20) + P('M200,-100 L215,-140 L235,-100Z', '#e8dcc6') + el(175, -90, 22, 12, '#2a2d3a', -20) + eye(215, -70, 8) + el(120, 80, 36, 18, '#f4a6b8')
def dog():
    b = Q('M-190,-30 Q-250,-80 -240,-130', 14, INK) + Q('M-190,-30 Q-250,-80 -240,-130', 8, '#c4824a') + quad('#c4824a', '#b5733c')
    return b + el(220, -75, 62, 52, '#c4824a') + el(285, -55, 38, 28, '#e8c8a0') + circ(318, -62, 11, '#2a2d3a') + eye(235, -90, 9) + P('M180,-110 L170,-45 L205,-85Z', '#8a5a3a')
def elephant():
    b = ''.join(R(x, 40, 56, 160, '#8f93a0', 18) for x in (-160, -90, 60, 130))
    b += el(0, -20, 200, 130, '#9a9eab') + el(205, -60, 90, 95, '#9a9eab') + el(160, -50, 60, 80, '#8a8e9b') + tube('M260,-30 Q320,20 300,120 q-10,40 -40,30', 40, '#9a9eab')
    return b + eye(235, -85, 9) + P('M255,5 Q320,40 300,90 Q285,50 250,20Z', WHITE) + Q('M-200,-60 q-30,60 -10,120', 8)
def mole_rat():
    b = ''.join(L(x, 55, x - 6, 85, 7, '#e8a0a8') for x in (-120, -60, 80, 140)) + el(0, 0, 210, 72, '#e8b8a0') + el(220, 5, 62, 55, '#e8b8a0')
    b += R(262, 8, 20, 40, WHITE, 4) + L(272, 10, 272, 46, 3) + dot(235, -18, 6) + Q('M-205,20 q-60,20 -90,-6', 7)
    return b + Q('M-120,-30 q40,-20 80,0', 3, '#c4908a') + Q('M10,-40 q40,-20 80,0', 3, '#c4908a')
def tortoise():
    b = ''.join(R(x, 70, 50, 90, '#8a8a50', 18) for x in (-150, 100)) + el(0, 0, 220, 130, '#6b6a3a') + P('M-190,50 Q-190,-150 0,-150 Q190,-150 190,50Z', '#8a8250')
    for x, y in ((-80, -60), (0, -90), (80, -60), (-130, 0), (-45, -10), (45, -10), (130, 0)): b += circ(x, y, 34, '#a39a60')
    return b + tube('M200,0 q50,-10 70,-50', 44, '#8a8a50') + circ(278, -62, 30, '#8a8a50') + eye(288, -70, 8)
def deer():
    b = ''.join(L(x, 60, x - 3, 190, 12, '#8a5a3a') for x in (-150, -105, 95, 140)) + el(0, 0, 190, 80, '#b5733c') + el(0, 40, 150, 34, '#f0dcc0')
    b += P('M130,-20 Q180,-100 205,-150 L260,-130 Q230,-70 200,-5Z', '#b5733c') + el(250, -140, 44, 28, '#b5733c', 20) + eye(250, -150, 7) + dot(288, -135, 6)
    b += P('M-185,-20 L-215,-50 L-190,10Z', '#f0dcc0') + el(215, -168, 12, 24, '#b5733c', -20)
    for x0 in (225, 240):
        b += Q(f'M{x0},-170 L{x0-20},-250 L{x0-60},-300', 12) + Q(f'M{x0-20},-250 L{x0+20},-300', 12) + Q(f'M{x0-15},-215 L{x0-70},-225', 12)
    return b + ''.join(dot(x, y, 5, '#f0dcc0') for x, y in ((-60, -20), (0, -40), (60, -20), (-30, 10), (30, 5)))
def gecko():
    b = tube('M-120,0 Q-250,10 -280,-70 Q-290,-120 -250,-130', 40, '#d8b87a')
    for x, y, sx, sy in ((-60, 30, -50, 80), (60, 30, 50, 80), (-60, -30, -50, -80), (60, -30, 50, -80)): b += tube(f'M{x},{y} L{x+sx},{y+sy}', 22, '#d8b87a') + dot(x + sx, y + sy + (10 if sy > 0 else -10), 12, '#c4a060')
    return b + el(0, 0, 150, 52, '#d8b87a') + el(170, 0, 70, 40, '#d8b87a') + eye(185, -18, 9) + ''.join(dot(x, y, 6, '#b5935a') for x, y in ((-60, -10), (0, 15), (50, -12), (-100, 10)))
def cobra():
    b = el(0, 160, 230, 60, '#8a7a3a') + el(0, 110, 180, 48, '#a39250') + el(0, 70, 130, 40, '#8a7a3a')
    b += tube('M0,70 Q-30,-40 20,-110', 70, '#a39250') + P('M0,-250 Q-110,-150 -70,-80 Q0,-40 70,-80 Q110,-150 0,-250Z', '#a39250') + el(0, -130, 56, 70, '#a39250')
    b += P('M-30,-170 Q0,-215 30,-170 Q0,-140 -30,-170Z', '#8a7a3a') + eye(-15, -175, 8) + eye(15, -175, 8) + Q('M0,-150 l0,18 m0,0 l-8,10 m8,-10 l8,10', 3, '#e8593b')
    return b
def crocodile():
    b = P('M-170,10 L-340,70 L-170,60Z', '#5a8a3a') + ''.join(R(x, 40, 40, 70, '#4a7a30', 14) for x in (-120, 70))
    b += el(0, 10, 200, 56, '#5a8a3a') + P('M150,-20 L330,-14 L340,30 L330,48 L150,60Z', '#5a8a3a') + circ(150, -30, 24, '#5a8a3a') + eye(150, -34, 9)
    b += Q('M160,40 L335,32', 4)
    for x in range(180, 330, 24): b += P(f'M{x},34 l7,13 l7,-13Z', WHITE)
    return b + ''.join(dot(x, -42, 7, '#4a7a30') for x in range(-120, 100, 40))
def spider():
    b = ''
    for sg in (-1, 1):
        for k, (dx, dy) in enumerate(((60, -80), (90, -35), (90, 25), (60, 85))):
            b += Q(f'M{sg*20},{-20+k*14} L{sg*(20+dx)},{-20+k*14+dy*.1-60+k*10} L{sg*(30+dx*1.7)},{dy+k*14}', 7)
    return b + el(0, 50, 55, 70, '#6b3a22') + circ(0, -40, 36, '#6b3a22') + eye(-12, -48, 7) + eye(12, -48, 7) + P('M-10,60 L10,60 L0,95Z', RED)
def scorpion():
    b = ''.join(Q(f'M{x},10 l{dx},40 l{dx//2},50', 8) for x, dx in ((-50, -30), (-10, -20), (30, 20), (70, 30)))
    b += tube('M-60,0 Q-200,0 -220,-110 Q-215,-190 -140,-185', 34, '#a9794a') + P('M-140,-185 L-90,-170 L-130,-215Z', '#4a3a2a')
    for sg in (-1, 1): b += tube(f'M110,{sg*10} Q170,{sg*50} 210,{sg*40}', 20, '#a9794a') + P(f'M210,{sg*40} Q280,{sg*80} 290,{sg*20} Q250,{sg*30} 230,{sg*18}Z', '#b5733c')
    return b + el(0, 0, 130, 50, '#a9794a') + ''.join(Q(f'M{x},-45 l0,90', 3) for x in (-70, -30, 10, 50)) + el(120, 0, 28, 28, '#a9794a')
def snail():
    b = tube('M-230,90 Q0,110 190,90 Q230,40 200,-50', 60, '#e8c8a0') + circ(205, -60, 34, '#e8c8a0') + L(195, -85, 175, -150, 6) + L(222, -88, 245, -150, 6) + dot(175, -150, 9) + dot(245, -150, 9)
    b += circ(-20, -20, 140, '#c4824a') + circ(-20, -20, 100, '#d9955a') + circ(-20, -20, 60, '#c4824a') + circ(-20, -20, 22, '#d9955a')
    return b + eye(212, -62, 8)
def sun(): return ''.join(L(400 + 140 * math.cos(a * .5236), 300 + 140 * math.sin(a * .5236), 400 + 210 * math.cos(a * .5236), 300 + 210 * math.sin(a * .5236), 12, ORG) for a in range(12)) + circ(400, 300, 120, YEL) + Q('M360,320 q40,30 80,0', 6) + dot(365, 275, 9) + dot(435, 275, 9)

# ---------- insects, birds, plants ----------
def mayfly():
    b = ''.join(Q(f'M-150,0 Q{-250},{y} -330,{y*1.4}', 5) for y in (-40, 0, 40))
    b += ''.join(L(x, 25, x - 10, 85, 5) for x in (20, 50, 80))
    b += el(20, -90, 130, 45, '#e8f4ff', -35) + el(-30, -30, 70, 28, '#e8f4ff', -15) + tube('M-170,0 L-30,0', 24, '#c9b88a') + el(40, 0, 50, 34, '#c9b88a') + circ(105, -8, 26, '#c9b88a')
    return b + eye(115, -14, 8) + Q('M120,-30 q30,-40 60,-45', 4)
def fruit_fly():
    b = ''.join(L(x, 30, x + dx, 100, 5) for x, dx in ((-20, -30), (10, 0), (40, 30)))
    b += el(-30, -50, 110, 36, '#e8f4ffcc', -25) + el(-110, 10, 90, 55, '#c4a05a') + ''.join(Q(f'M{x},-45 q10,50 -6,90', 4, '#7a5a2a') for x in (-140, -110, -80)) + el(-10, 5, 55, 48, '#c4a05a') + circ(60, -5, 42, '#d8503a') + dot(75, -10, 9, '#8a1f1a')
    return b
def rice_plant():
    b = bg(SKY, 0, 470) + bg('#a9794a', 470, 130) + bg('#7fc4d8', 440, 40) + L(0, 470, 800, 470)
    for x in (-60, 0, 60): b += Q(f'M{400+x},470 Q{400+x*1.5},300 {400+x*3},140', 10, DGREEN)
    for x, y, r in ((340, 330, -50), (470, 300, 40), (300, 400, -60), (510, 390, 55), (400, 250, -20)): b += el(x, y, 80, 14, '#6fb94a', r)
    for k in range(10): b += el(580 - k * 3, 140 + k * 22, 14, 24, '#e8c46a', 15 - k) + el(570, 120, 8, 8, '#e8c46a')
    return b + Q('M580,120 Q580,200 540,300', 6, DGREEN)
def tree_crown(cx, cy, col, cols):
    return ''.join(circ(cx + dx, cy + dy, r, c) for (dx, dy, r), c in zip(((-120, 20, 90), (110, 20, 90), (0, -60, 110), (-60, 70, 80), (70, 70, 80)), cols))
def teak():
    return ground() + P('M360,480 Q380,330 375,230 L430,230 Q420,330 450,480Z', '#a9794a') + tree_crown(400, 200, GREEN, ['#4a9a3a', '#5aae44', '#6fbf4a', '#4a9a3a', '#5aae44']) + L(385, 300, 395, 440, 4, '#8a5a3a')
def heart(x, y, s, col, rot=0): return g(P('M0,40 L-50,-5 Q-70,-50 -30,-60 Q0,-60 0,-30 Q0,-60 30,-60 Q70,-50 50,-5Z', col) + L(0, 40, 0, -20, 2.5), x, y, s, rot)
def bodhi():
    b = ground() + P('M350,490 Q370,340 330,240 L350,230 Q400,300 400,250 L440,230 Q420,340 460,490Z', '#8a6a4a') + Q('M330,240 Q250,200 200,230', 18, '#8a6a4a') + Q('M440,230 Q540,190 600,210', 18, '#8a6a4a')
    b += ''.join(circ(x, y, r, '#5aae44') for x, y, r in ((400, 130, 110), (250, 180, 80), (550, 170, 80), (330, 100, 70), (480, 90, 70)))
    for k in range(22):
        a = k * 2.4
        b += heart(round(400 + (30 + k * 5) * math.cos(a) * 2.2), round(140 + (20 + k * 3) * math.sin(a) * 1.4), .45, '#3f8a35' if k % 2 else '#6fbf4a', round(math.degrees(a)) % 40 - 20)
    return b
def bristlecone():
    b = bg(SKY, 0, 480) + bg('#c9b8a0', 480, 120) + L(0, 480, 800, 480)
    b += P('M330,500 Q300,400 340,330 Q380,260 330,190 Q310,130 350,60 L400,80 Q380,150 410,200 Q460,260 420,340 Q400,410 460,500Z', '#a98a6a') + Q('M350,300 Q300,250 230,260', 22, '#a98a6a') + Q('M410,220 Q500,200 560,150', 20, '#a98a6a')
    for x, y in ((225, 258), (560, 150), (370, 55), (310, 200), (480, 220)): b += circ(x, y, 42, '#3f7d35') + ''.join(L(x, y, x + dx, y + dy, 3, '#2f6a28') for dx, dy in ((-30, -20), (30, -20), (-20, 25), (25, 25), (0, -35)))
    return b + L(350, 220, 360, 400, 4, '#8a6a4a') + L(400, 250, 395, 380, 4, '#8a6a4a')
def albatross():
    b = P('M0,-10 Q-180,-130 -350,-40 Q-200,-70 0,20Z', '#f4efe2') + P('M0,-10 Q180,-130 350,-40 Q200,-70 0,20Z', '#f4efe2') + P('M-350,-40 Q-200,-70 -100,-10 Q-250,-30 -350,-40Z', '#3a3d4a') + P('M350,-40 Q200,-70 100,-10 Q250,-30 350,-40Z', '#3a3d4a')
    return b + el(0, 20, 120, 40, WHITE) + circ(130, 5, 36, WHITE) + P('M160,-5 L240,10 L228,26 L160,25Z', '#f4a6b8') + eye(140, 0, 9) + P('M-110,20 L-190,40 L-110,45Z', WHITE)
def sprout():
    b = bg('#a9794a', 340, 260) + L(0, 340, 800, 340) + bg(SKY, 0, 340) + el(400, 420, 90, 60, '#6b8a3a')
    b += Q('M400,400 Q380,470 330,540', 10, '#f4efe2') + Q('M400,400 Q420,480 470,520', 10, '#f4efe2') + Q('M400,400 Q400,480 400,570', 10, '#f4efe2')
    return b + Q('M400,360 Q410,300 390,240', 10, '#6fbf4a') + el(350, 235, 55, 20, '#6fbf4a', 20) + el(440, 225, 55, 20, '#6fbf4a', -20)

# ---------- objects and body ----------
def door():
    b = bg('#e8dcc6') + R(250, 40, 300, 520, '#8a5a3a', 8) + R(280, 70, 110, 190, '#a9794a', 6) + R(410, 70, 110, 190, '#a9794a', 6) + R(280, 290, 110, 230, '#a9794a', 6) + R(410, 290, 110, 230, '#a9794a', 6)
    for y in (90, 290, 480): b += R(236, y, 36, 70, '#8f8f98', 8) + dot(254, y + 14, 5) + dot(254, y + 56, 5)
    return b + circ(520, 310, 20, GOLD)
def gate():
    b = bg('#8fc26a', 480, 120) + bg(SKY, 0, 480) + L(0, 480, 800, 480) + R(110, 100, 60, 400, '#9a8a7a', 4) + R(630, 100, 60, 400, '#9a8a7a', 4)
    b += R(170, 150, 460, 22, '#3a3d4a', 6) + R(170, 400, 460, 22, '#3a3d4a', 6) + L(170, 150, 630, 400, 8, '#3a3d4a')
    return b + ''.join(R(x, 150, 16, 270, '#3a3d4a', 4) for x in range(200, 620, 56)) + ''.join(circ(170, y, 16, GREY) for y in (160, 410))
def clam():
    b = ''
    for sg, y in ((-1, -20), (1, 40)):
        b += P(f'M-230,{y} Q-200,{y+sg*-190} 0,{y+sg*-200} Q200,{y+sg*-190} 230,{y} Q0,{y+sg*30} -230,{y}Z', '#e8c8a0' if sg < 0 else '#d9b088')
        b += ''.join(Q(f'M{k*40},{y+sg*10} Q{k*50},{y+sg*-100} {k*65},{y+sg*-190}', 4) for k in range(-4, 5))
    return b + el(-200, 10, 50, 18, '#6b4226')
def laptop():
    return P('M-230,170 L230,170 L270,230 L-270,230Z', '#8f93a0') + R(-210, -160, 420, 300, '#3a3d4a', 14) + R(-185, -135, 370, 250, SKY, 6) + circ(0, -150, 4, '#fff') + R(-40, 195, 80, 12, '#6b6f7a', 4) + P('M-160,-90 L-60,-110 L-20,-60Z', '#6fbf4a') + circ(100, -60, 36, YEL)
def doorknob():
    return R(-200, -270, 400, 540, '#8a5a3a', 8) + circ(130, 20, 70, GOLD) + circ(130, 20, 46, '#f6d86a') + R(95, -150, 70, 60, GOLD, 8) + R(95, 90, 70, 60, GOLD, 8) + Q('M80,-10 q20,-18 45,-18', 6, '#fff')
def key():
    return g(circ(-170, 0, 70, GOLD) + circ(-170, 0, 32, CREAM) + R(-100, -16, 280, 32, GOLD, 8) + R(120, 16, 24, 50, GOLD, 4) + R(158, 16, 24, 70, GOLD, 4) + L(-100, -6, 160, -6, 4, '#fff3b0'), 0, 0, 1, -20)
def guava():
    b = circ(-80, 0, 150, '#b5d46a') + P('M-80,-150 q40,-60 80,-30 q-40,0 -50,36Z', '#4a9a3a') + ''.join(dot(x, y, 4, '#8aa84a') for x, y in ((-130, -40), (-60, 40), (-100, 90), (-20, -30), (-140, 50)))
    b += circ(190, 20, 130, '#f4efe2') + circ(190, 20, 100, '#f4a6b8') + circ(190, 20, 40, '#fbd4dc') + ''.join(dot(190 + 70 * math.cos(a), 20 + 70 * math.sin(a), 6, '#f6e8a0') for a in (0, 1, 2, 3, 4, 5))
    return b
def jar():
    return R(-150, -190, 300, 80, '#e8593b', 14) + R(-130, -120, 260, 40, '#d8dce4', 8) + R(-160, -80, 320, 290, '#d8eef5', 40) + L(-120, -50, -118, 160, 8, '#fff') + Q('M-170,-175 q-20,40 0,80', 6) + ''.join(L(-150, y, 150, y, 3, '#9fb4c9') for y in (-150, -140))
def skull_top():
    b = el(0, 0, 200, 240, '#f1ead8')
    b += Q('M-190,-40 Q0,-110 190,-40', 7) + Q('M0,-240 Q-18,-150 0,-60 Q15,20 0,90', 7) + Q('M-190,40 Q-100,90 0,90 Q100,90 190,40', 7)
    for y in (-200, -150, -100): b += Q(f'M{-20 if y%2 else 0},{y} l8,12 l-8,12', 4)
    return b + ''.join(Q(f'M{x},{y} l-8,10 l8,10', 4) for x, y in ((-5, -30), (3, 20), (-5, 70)))
def fridge():
    b = bg('#e8dcc6') + R(250, 40, 300, 520, '#e8eef2', 24) + L(250, 230, 550, 230, 5) + R(270, 100, 14, 90, STEEL, 6) + R(270, 270, 14, 140, STEEL, 6) + el(400, 420, 60, 8, '#fff', 0)
    return b + g(R(-45, -90, 90, 150, '#bfe3f5', 10) + R(-20, -40, 40, 100, '#6bb5e8', 4) + L(-45, -50, -20, -50, 3) + L(-45, -10, -20, -10, 3) + circ(0, 80, 22, '#6bb5e8'), 640, 380, .9)
def tank_float():
    b = bg('#e8dcc6') + R(160, 120, 480, 280, WHITE, 24) + R(180, 220, 440, 160, '#9fd3ee', 8) + L(180, 220, 620, 220, 4) + Q('M200,220 q20,-10 40,0 t40,0 t40,0 t40,0 t40,0 t40,0', 4, '#fff')
    b += R(260, 200, 40, 40, ORG, 20) + Q('M280,200 L420,160 L460,160', 10, '#8f8f98') + R(460, 130, 90, 40, '#c9ced8', 8) + R(350, 400, 100, 60, WHITE, 8)
    return b + el(280, 220, 46, 22, ORG) + Q('M280,198 L400,150', 8, '#8f8f98')
def iron():
    return (P('M-260,140 L270,140 Q305,140 262,88 L-262,88Z', '#c9ced8') + P('M-240,88 Q-232,-10 -100,-10 L110,-10 Q220,0 252,88Z', RED)
            + P('M-180,-10 Q-170,-140 0,-140 Q130,-140 135,-10 L95,-10 Q90,-95 0,-95 Q-120,-95 -140,-10Z', '#3a3d4a') + circ(110, 40, 22, YEL) + L(110, 40, 125, 28, 5))
def curry_bowl(liq, items, shape='bean', steam_on=False):
    b = bowl(400, 330, 520, 190, '#e8e0cc') + el(400, 330, 260, 62, liq) + el(400, 326, 220, 46, liq, 0, 'opacity=".9"')
    for x, y, r in items: b += (el(x, y, 46, 18, '#e8cf9c', r) + dot(x - 20, y - 4, 4)) if shape == 'fish' else (el(x, y, 20, 12, '#8a3a2a', r) if shape == 'bean' else el(x, y, 20, 8, '#a9794a', r))
    return table(500) + b + (steam(350, 300, 3, 50) if steam_on else '')
def pickle_jar():
    b = jar() + el(0, 20, 130, 36, '#f6c744') + ''.join(el(x, y, 36, 22, c, r) for x, y, c, r in ((-60, 60, '#d8503a', 20), (40, 90, '#6fbf4a', -20), (-30, 140, '#f28c28', 10), (70, 30, '#d8503a', 30), (0, 190, '#6fbf4a', 0)))
    return b
def dosa():
    return table(500) + el(400, 380, 330, 100, WHITE) + el(400, 360, 290, 80, '#eef0f4') + P('M120,360 Q160,330 400,310 Q640,330 680,360 L650,390 Q400,350 150,390Z', '#e8b25a') + P('M120,360 Q400,440 680,360 Q400,300 120,360Z', '#e8b25a', 'opacity="0"') + el(400, 340, 270, 40, '#d99a40') + bowl(250, 400, 90, 40, '#fff') + el(250, 400, 36, 8, '#f4efe2') + circ(560, 410, 36, '#f4efe2')
def tumbler(n=1):
    one = lambda x: P(f'M{x-100},120 L{x+100},120 L{x+78},430 L{x-78},430Z', STEEL) + el(x, 120, 100, 18, '#e4e8ef') + el(x, 126, 86, 12, WATER) + L(x - 70, 170, x - 55, 380, 7, '#ffffff99')
    return table(470) + (one(400) if n == 1 else one(250) + one(550))
def bus():
    b = bg(SKY) + bg('#9aa0ad', 480, 120) + L(0, 480, 800, 480) + R(70, 170, 660, 290, '#f6c744', 24) + R(70, 380, 660, 28, '#e8593b', 0)
    b += ''.join(R(x, 210, 100, 90, SKY, 10) for x in range(110, 640, 120)) + R(620, 210, 90, 160, SKY, 10) + ''.join(circ(x, 470, 54, '#2a2d3a') + circ(x, 470, 22, STEEL) for x in (210, 560))
    return b + circ(715, 340, 12, '#fff3b0')
def yeast_jar():
    b = jar() + el(0, 150, 120, 70, '#f0d89a') + ''.join(circ(x, y, r, '#ffffffaa') for x, y, r in ((-50, 130, 18), (20, 150, 24), (60, 120, 14), (-20, 100, 12), (50, 170, 12), (-70, 170, 12)))
    return b
def web_spider():
    b = bg('#3a3d4a')
    for k in range(10):
        a = k * .6283
        b += L(400, 300, round(400 + 340 * math.cos(a)), round(300 + 340 * math.sin(a)), 3, '#e8eef2')
    for r in (60, 120, 190, 260):
        b += '<polygon points="' + ' '.join(f'{round(400 + r * math.cos(k * .6283))},{round(300 + r * math.sin(k * .6283))}' for k in range(10)) + '" fill="none" stroke="#e8eef2" stroke-width="3"/>'
    return b
# organs (front-on, no faces)
def lungs():
    b = tube('M400,50 L400,220', 36, '#e8a0a8') + Q('M400,200 Q340,230 290,280', 22, '#e8a0a8') + Q('M400,200 Q460,230 510,280', 22, '#e8a0a8')
    b += P('M370,200 Q250,160 190,300 Q150,440 220,520 Q330,560 360,470 Q380,350 370,200Z', '#f4a6b8') + P('M430,200 Q550,160 610,300 Q650,440 580,520 Q470,560 440,470 Q420,350 430,200Z', '#f4a6b8')
    return b + ''.join(Q(f'M{x},{y} l{dx},40', 5, '#d8708a') for x, y, dx in ((300, 300, -30), (300, 360, 20), (500, 300, 30), (500, 360, -20), (270, 420, 10), (530, 420, -10)))
def stomach():
    return tube('M300,60 L300,200', 40, '#e8a0a8') + P('M300,180 Q180,200 170,340 Q180,500 340,500 Q520,500 580,380 Q600,300 520,290 Q450,300 400,270 Q360,200 300,180Z', '#f0b8a0') + tube('M560,310 Q640,300 660,360', 40, '#e8a0a8') + Q('M240,300 Q300,400 400,380', 6, '#d88a78') + Q('M260,400 Q350,450 470,420', 6, '#d88a78')
def brain():
    b = P('M180,330 Q120,200 220,140 Q300,60 400,100 Q520,60 600,150 Q690,230 620,340 Q560,420 440,400 Q340,430 240,400Z', '#f4a6b8')
    b += ''.join(Q(d, 7, '#d8708a') for d in ('M250,200 Q300,150 360,200 T470,170', 'M220,290 Q300,240 380,300 T540,260', 'M330,120 Q350,200 330,260', 'M470,110 Q500,190 470,250', 'M560,200 Q590,280 540,330'))
    return b + P('M440,400 Q500,460 470,540 Q420,560 420,470Z', '#d8708a') + P('M260,400 Q300,470 380,430 Q330,400 260,400Z', '#e08a98')
def eyeball():
    return circ(400, 300, 190, WHITE) + circ(400, 300, 110, '#5a8ad8') + circ(400, 300, 52, '#1f2440') + circ(430, 270, 20, WHITE) + ''.join(Q(f'M{x},{y} q30,20 70,10', 3, '#e8593b') for x, y in ((230, 300), (240, 230), (560, 330), (545, 390)))
def femur():
    return g(P('M-250,-20 Q-290,-50 -270,-90 Q-240,-130 -200,-100 Q-170,-60 -110,-45 L110,-45 Q170,-60 200,-100 Q240,-130 270,-90 Q290,-50 250,-20 Q235,0 250,20 Q290,50 270,90 Q240,130 200,100 Q170,60 110,45 L-110,45 Q-170,60 -200,100 Q-240,130 -270,90 Q-290,50 -250,20 Q-235,0 -250,-20Z', '#f1ead8') + Q('M-80,0 L80,0', 4, '#d8cbb0'), 400, 300, 1, -20)
def spine():
    b = tube('M400,40 L400,560', 24, '#f6c744')
    for k in range(9):
        y = 50 + k * 56
        w = 90 + k * 8
        b += R(400 - w / 2, y, w, 44, '#f1ead8', 16) + R(400 + w / 2 - 6, y + 10, 44, 16, '#f1ead8', 7)
    return b
def skull_front():
    b = P('M240,300 Q240,90 400,90 Q560,90 560,300 Q560,360 510,390 L510,470 L290,470 L290,390 Q240,360 240,300Z', '#f1ead8')
    return b + el(335, 280, 48, 56, '#2a2d3a') + el(465, 280, 48, 56, '#2a2d3a') + P('M400,320 L372,380 L428,380Z', '#2a2d3a') + R(320, 410, 160, 50, WHITE, 6) + ''.join(L(x, 410, x, 460, 3) for x in (350, 380, 400, 420, 450))

def A(body, x=400, y=300, s=.9, back=None): return (back or '') + g(body, x, y, s)
def trio(*bodies): return ''.join(g(b, x, 300, s) for b, (x, s) in zip(bodies, ((135, .4), (400, .4), (665, .4)))) + ''.join(L(x, 120, x, 480, 3, '#d8cbb0') for x in (268, 532))

# triples (body-plans)
put('t_dolphin_shark_cow', trio(dolphin(), shark('#8f93a0'), cow()))
put('t_bat_sparrow_mouse', trio(fruit_bat(), sparrow(), mouse()))
put('t_spider_ant_scorpion', trio(spider(), ant(), scorpion()))
put('t_octopus_snail_jelly', trio(octopus(), snail(), jellyfish()))
put('t_caecilian_worm_frog', trio(caecilian(), earthworm(), frog()))
# vertebrate groups
put('whale_shark', A(shark('#6b7a95', '#e8eef2', True), s=.85, back=water_bg()))
put('rohu', A(fish('#c9a050', '#e8b830', [-120]), s=.95, back=water_bg()))
put('seahorse', A(seahorse(), 400, 330, .95, water_bg()))
put('murrel', A(eel_fish('#5a6a3a', '#7a8a4a'), s=1, back=water_bg()))
put('lungfish', A(eel_fish('#8a7a5a', '#6a5a3a'), s=1, back=water_bg()))
put('caecilian', A(caecilian(), 400, 300, 1, bg('#a9794a')))
put('bullfrog', A(frog(), 400, 300, 1, ground('#8fc26a', 420)))
put('gecko', A(gecko(), 400, 300, 1, bg('#e8dcc6') + R(0, 0, 800, 40, '#c9b88a', 0)))
put('cobra', A(cobra(), 400, 400, .95, ground('#d9c48a', 500)))
put('croc', A(crocodile(), 400, 310, .95, bg('#9fd3ee', 0, 300) + bg('#7fc4d8', 300, 300) + L(0, 300, 800, 300)))
put('crow', A(crow(), 400, 330, 1, ground()))
put('penguin', A(penguin(), 400, 330, 1, bg('#dff2fa', 0, 470) + bg(WHITE, 470, 130) + L(0, 470, 800, 470)))
put('platypus', A(platypus(), 400, 330, 1, bg('#9fd3ee', 0, 440) + bg('#a9794a', 440, 160) + L(0, 440, 800, 440)))
put('echidna', A(echidna(), 400, 330, 1, ground('#d9c48a', 480)))
put('fruit_bat', A(fruit_bat(), 400, 300, 1, bg('#2a3a5a')))
put('dolphin', A(dolphin(), 400, 320, .95, water_bg()))
# bones, digestion, energy
put('door', door())
put('gate', gate())
put('laptop', A(laptop(), 400, 280, 1.05))
put('doorknob', A(doorknob(), 400, 300, 1, bg('#e8dcc6')))
put('skull_sutures', A(skull_top(), 400, 300, 1))
put('curry_fish', curry_bowl('#d8503a', ((330, 320, 15), (420, 330, -10), (480, 320, 20)), 'fish', True))
put('rajma', curry_bowl('#a24a30', ((320, 320, 20), (370, 335, -20), (430, 322, 10), (480, 335, 30), (400, 318, 0), (350, 305, 50)), 'bean', True))
put('bran', curry_bowl('#c4944a', tuple((300 + (k * 53) % 200, 315 + (k * 17) % 25, (k * 41) % 90) for k in range(14)), 'bran'))
put('rasam', curry_bowl('#e8742b', ((340, 320, 0),), 'none', True) + ''.join(dot(x, y, 6, '#6fbf4a') for x, y in ((340, 322), (440, 330), (400, 316))))
put('pickle', A(pickle_jar(), 400, 300, 1.05))
put('yeast', A(yeast_jar(), 400, 300, 1.05))
put('sprout', sprout())
put('spider_silk', web_spider() + g(spider(), 400, 300, .45))
# growing old
put('mayfly', A(mayfly(), 400, 300, 1, bg('#cfeaf5') + bg('#9fd3ee', 480, 120)))
put('fruit_fly', A(fruit_fly(), 430, 300, 1.2, bg('#fff6e0')))
put('rice_plant', rice_plant())
put('mouse', A(mouse(), 400, 330, 1.1, ground('#d9c48a', 480)))
put('dog', A(dog(), 400, 340, .95, ground()))
put('mole_rat', A(mole_rat(), 400, 300, 1, bg('#a9794a')))
put('elephant', A(elephant(), 360, 300, .85, ground('#d9c48a', 500)))
put('albatross', A(albatross(), 400, 300, 1.05, bg(SKY, 0, 460) + bg('#4aa3df', 460, 140)))
put('teak', teak())
put('tortoise', A(tortoise(), 400, 340, 1.05, ground('#d9c48a', 480)))
put('bowhead', A(whale(), 400, 330, .95, bg('#9fd3ee')))
put('greenland_shark', A(shark('#6b6a68', '#8f8e8a'), 400, 330, .95, bg('#4a7aa0')))
put('bodhi', bodhi())
put('bristlecone', bristlecone())
# regrowing
put('axolotl', A(axolotl(), 400, 300, .95, water_bg()))
put('stag', A(deer(), 400, 400, .95, ground('#8fc26a', 540)))
put('starfish', A(starfish(), 400, 310, 1.05, bg('#e8cf8a')))
put('zebrafish', A(zebrafish(), 400, 300, .9, water_bg()))
put('shark_tooth', A(shark_tooth(), 400, 300, 1.2))
put('crab', A(crab(), 400, 360, .95, bg('#e8cf8a')))
put('frog_grown', A(frog('#6b9a3a'), 400, 300, 1, ground('#8fc26a', 420)))
# balance, organs
put('fridge', fridge())
put('tank_float', tank_float())
put('iron', A(iron(), 400, 300, .95, table(470)))
put('skull_front', bg('#d9b27c', 480, 120) + L(0, 480, 800, 480) + skull_front())
put('femur', femur())
put('lungs', lungs())
put('stomach', stomach())
put('brain', brain())
put('spine', spine())
put('eyeball', eyeball())
put('dosa', dosa())
put('tumbler', tumbler(1))
put('tumblers2', tumbler(2))
put('sun_hot', bg(SKY) + sun())
put('bus', bus())
put('key', A(key(), 400, 300, 1.1))
put('guava', A(guava(), 400, 320, 1.0, table(520)))
put('jar_lid', A(jar(), 400, 300, 1.05))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')

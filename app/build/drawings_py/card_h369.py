"""Card-front pictures for science L5 food, frontiers, genetics, gravity, habitats, health units (card_h369 list).
python3 app/build/drawings_py/card_h369.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py (LOCS)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK, ant
from card_h357 import P, R, L, Q, flame, drop, steam, bowl, glass, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DGREEN, DBROWN, GOLD, TAN, MILK, WATER

D = {}
LOCS = {}
def put(key, uid, locs, body, bg=None):
    D[key] = wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + body)
    LOCS[key] = (uid, locs.split(';'))
def table(y=470, f='#e3c99a'): return R(0, y, 800, 600 - y, f, 0) + L(0, y, 800, y, 4)
def shadow(cx, cy, rx): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*.12}" fill="#1f244022"/>'
def pile(x, y, w, h, f, dots=None, dc=WHITE, n=40):
    b = P(f'M{x-w/2},{y} Q{x-w/4},{y-h*1.6} {x},{y-h*1.4} Q{x+w/4},{y-h*1.6} {x+w/2},{y} Z', f)
    for i in range(n):
        px = x - w * .38 + (i * 37 % 100) / 100 * w * .76; py = y - 8 - ((i * 53) % 100) / 100 * h * 1.0 * (1 - abs(px - x) / (w * .5)) * .9
        b += dot(px, py, 4, dc) if dots else ''
    return b
def plate(x, y, rx=300, ry=90, f='#f4efe0'): return el(x, y, rx, ry, f) + el(x, y - 4, rx - 40, ry - 24, '#ffffff', 0, 'style="stroke-width:2"')
def cubes(pts, s=44, f='#ffffff'):
    b = ''
    for x, y in pts:
        b += P(f'M{x},{y} l{s},0 l0,{s} l-{s},0Z', f) + P(f'M{x},{y} l{s*.4},-{s*.4} l{s},0 l-{s*.4},{s*.4}Z', '#e6e0d0') + P(f'M{x+s},{y} l{s*.4},-{s*.4} l0,{s} l-{s*.4},{s*.4}Z', '#d6cfbd')
    return b
def spoon(x, y, rot=0, f=STEEL, s=1): return g(el(0, 0, 38, 26, f) + R(34, -8, 150, 16, f, 8), x, y, s, rot)
def cup(x, y, s=1, liq='#b9783c'):
    return g(P('M-80,-70 L80,-70 L65,50 Q0,80 -65,50Z', WHITE) + el(0, -70, 80, 16, liq) + Q('M80,-50 q55,0 40,45 q-10,25 -50,25', 12, INK) + Q('M80,-50 q55,0 40,45 q-10,25 -50,25', 5, WHITE) + el(0, 62, 110, 18, '#e8e0cc', 0, 'style="opacity:.0"'), x, y, s)
def egg(x, y, s=1, cut=False):
    if cut: return g(el(0, 0, 60, 80, WHITE) + el(0, 8, 30, 36, '#f6c744'), x, y, s)
    return g(el(0, 0, 60, 80, '#f4e1c2'), x, y, s)
def leafs(x, y, n=3, f=DGREEN):
    return ''.join(el(x + i * 30, y - i * 8, 26, 10, f, -30 + i * 30) for i in range(n))
def mango(x, y, s=1, f='#f4a83a', rot=0):
    return g(P('M-80,10 C-80,-70 20,-90 70,-40 C110,0 90,70 20,80 C-50,85 -80,60 -80,10Z', f) + P('M-30,-80 C-10,-110 30,-110 40,-75 C10,-65 -15,-70 -30,-80Z', DGREEN) + Q('M-60,10 Q-50,-40 0,-55', 6, '#fff3'), x, y, s, rot)

# ---------- food: is my food pure ----------
U = 'sci.food.is-my-food-pure.L5'
chalk = lambda x, y, r: g(R(-70, -12, 140, 24, WHITE, 6) + R(-70, -12, 30, 24, '#e6e0d0', 6) + L(-30, -4, 50, -4, 3, '#cfc8b4'), x, y, 1, r)
put('sugar_chalk', U, 'g1/0/0', table(430) + shadow(400, 455, 270) + plate(400, 420, 280, 70) + pile(350, 410, 300, 110, '#fffaf0', True, '#e3dccb') + chalk(560, 440, -12) + chalk(590, 410, 20))
put('coffee_chicory', U, 'g1/0/6', table(430) + shadow(400, 455, 270) + plate(400, 425, 280, 70) + pile(400, 420, 280, 120, '#5a3a22', True, '#7a5232', 36)
    + ''.join(g(el(0, 0, 18, 12, '#3a2414', 20) + Q('M-14,-2 Q0,2 14,-2', 3, '#7a5232'), x, y, 1.3, r) for x, y, r in ((190, 470, 10), (240, 500, -20), (620, 480, 30)))
    + g(P('M-70,0 Q0,-26 90,-6 Q50,14 -70,0Z', '#d2a874') + L(80, -6, 100, -14, 4), 610, 400, 1, -15))
put('paneer', U, 'g1/0/10', table(430) + shadow(400, 455, 280) + plate(400, 420, 290, 80) + cubes([(250, 370), (330, 360), (410, 372), (290, 400), (370, 408)], 52, '#fffdf3') + cubes([(480, 392)], 52, '#fffdf3'))
put('honey', U, 'g1/0/14', table(480) + shadow(400, 500, 200) + R(240, 190, 220, 290, '#f2b01e', 40) + R(260, 215, 30, 220, '#ffd870', 12) + R(260, 160, 180, 50, '#8a5a2b', 10)
    + R(240, 270, 220, 120, '#fff6d8', 10) + P('M330,330 l22,-22 l22,22 l-22,22Z', '#f2b01e')
    + g(L(0, 0, 0, 150, 12, '#c8a15a') + el(0, 150, 30, 18, '#c8a15a') + L(-22, 150, 22, 150, 5) + P('M-18,150 q-4,40 18,40 q22,0 18,-40Z', '#f2b01e'), 620, 150, 1, 25)
    + P('M590,296 q8,50 -4,70 q-14,-20 4,-70Z', '#f2b01e'))
turm = lambda: pile(390, 420, 290, 110, '#e8a317', True, '#f2c34a', 38)
put('turmeric', U, 'g1/0/17', table(430) + shadow(400, 455, 270) + plate(390, 425, 290, 70) + turm()
    + g(P('M-80,0 Q-20,-30 60,-10 Q95,0 80,26 Q0,30 -80,0Z', '#d98a14') + Q('M-30,-8 Q-28,6 -24,14 M10,-12 Q12,6 14,18', 3, '#a5650a'), 590, 480, 1, -10)
    + g(P('M-80,0 Q-20,-30 60,-10 Q95,0 80,26 Q0,30 -80,0Z', '#d98a14') + Q('M-30,-8 Q-28,6 -24,14', 3, '#a5650a'), 190, 500, .9, 10))
put('sugar_plain', U, 'g1/0/18', table(430) + shadow(400, 455, 270) + plate(400, 420, 280, 70) + pile(400, 410, 280, 120, '#fffaf0', True, '#e3dccb') + spoon(580, 380, -20, STEEL, .8))
put('milk_glass', U, 'g1/0/19', table(470) + shadow(400, 490, 160) + glass(400, 150, 190, 320, MILK, .78) + el(400, 215, 80, 14, '#ffffff', 0, 'style="stroke-width:2"'))

# ---------- food: junk food ----------
U = 'sci.food.junk-food.L5'
sambar = el(0, 0, 120, 60, '#e8e0cc') + el(0, -6, 100, 40, '#d2742a') + ''.join(circ(x, y, 12, f) for x, y, f in ((-40, -10, '#8a4a22'), (10, 0, '#c8452b'), (40, -14, '#8a4a22'), (-10, -20, DGREEN)))
put('idli_sambar', U, 'g1/0/0', table(420) + plate(400, 440, 330, 100) + ''.join(g(el(0, 0, 75, 48, '#fffdf3') + Q('M-40,-18 Q-10,-30 20,-24', 5, WHITE) + Q('M-60,20 Q0,50 60,20', 3, '#e6dfcc'), x, y) for x, y in ((250, 430), (400, 400), (330, 470))) + g(sambar, 540, 440, .8))
put('roasted_chana', U, 'g1/0/4', table(430) + shadow(400, 470, 230) + bowl(400, 330, 340, 150, '#c97a3a') + ''.join(g(el(0, 0, 20, 15, '#d9a45a') + Q('M-12,-6 Q0,-12 12,-6', 3, '#a8742e'), 270 + (i * 47) % 270, 320 - (i * 29) % 40 + (0 if i % 2 else 8)) for i in range(18))
    + ''.join(g(el(0, 0, 20, 15, '#d9a45a'), x, y, 1, r) for x, y, r in ((200, 470, 20), (600, 480, -10), (570, 450, 40))))
def spiral(cx, cy, turns, step, w, col, rot=0):
    pts = ''; ang = 0; r = 6
    pts = f'M{cx},{cy}'
    for i in range(1, int(turns * 24)):
        a = i * math.pi / 12; r = 6 + step * a / (2 * math.pi)
        pts += f' L{cx + r * math.cos(a + rot):.1f},{cy + r * math.sin(a + rot):.1f}'
    return Q(pts, w + 8, INK) + Q(pts, w, col)
put('jalebi', U, 'g1/0/6', table(420) + plate(400, 410, 320, 100) + spiral(330, 400, 2.4, 22, 20, '#f08a1c') + spiral(480, 390, 2.2, 22, 20, '#f6a01e', 1) + spiral(405, 440, 1.8, 20, 18, '#f28c28', 2), '#fff6e0')
put('coconut_water', U, 'g1/0/7', f'<rect y="0" width="800" height="470" fill="{SKY}"/>' + table(470, '#f0d79c') + shadow(400, 490, 190)
    + P('M240,340 C240,210 330,160 400,160 C470,160 560,210 560,340 C560,440 480,490 400,490 C320,490 240,440 240,340Z', '#8fc26a') + P('M320,185 Q400,150 480,185 Q480,215 400,225 Q320,215 320,185Z', '#f3ead0')
    + el(400, 195, 70, 22, '#ffffff', 0, 'style="stroke-width:3"') + g(R(-8, -170, 16, 190, '#e8593b', 6) + ''.join(L(-8, y, 8, y - 10, 4, WHITE) for y in range(-150, 10, 28)), 420, 215, 1, 14)
    + Q('M280,330 q-6,60 20,100', 8, '#ffffff66'))
put('murukku', U, 'g1/0/8', table(430) + plate(400, 430, 320, 100) + spiral(310, 410, 3.2, 14, 16, '#e0a23c') + spiral(490, 410, 3.2, 14, 16, '#e8b04c', 1) + spiral(400, 380, 2.8, 14, 14, '#d99a30', 2) + ''.join(dot(x, y, 3.5, '#a8742e') for x, y in ((300, 400), (330, 420), (480, 400), (510, 420), (400, 390))))
biscuit = lambda x, y, r=0: g(circ(0, 0, 60, '#d9a441') + circ(0, 0, 45, '#c8892a') + ''.join(dot(dx, dy, 4, '#7a4a1a') for dx, dy in ((-20, -15), (15, -25), (25, 10), (-10, 22), (0, 0), (-30, 10))), x, y, 1, r)
put('biscuit_tea', U, 'g1/0/10', table(430) + plate(300, 450, 250, 70) + el(250, 440, 70, 28, '#d9a441') + el(250, 425, 70, 28, '#f6ecd2') + el(250, 410, 70, 28, '#d9a441') + el(260, 360, 66, 26, '#d9a441') + el(260, 345, 66, 26, '#f6ecd2') + el(260, 330, 66, 26, '#d9a441')
    + shadow(580, 485, 130) + cup(580, 400, 1, '#c8803c') + steam(560, 290, 3, 28))
sundal = lambda: bowl(0, 0, 330, 160, '#7a9ec2') + ''.join(g(el(0, 0, 16, 12, '#e0b24f') + Q('M-9,-4 Q0,-8 9,-4', 2.5, '#b8862f'), -110 + (i * 53) % 220, -8 - (i * 17) % 30) for i in range(22))
put('sundal', U, 'g1/0/11', table(440) + shadow(400, 480, 220) + g(sundal(), 400, 320) + ''.join(el(300 + i * 40, 308 + (i % 2) * 8, 14, 5, '#ffffff', 10 * i) for i in range(5)) + ''.join(el(330 + i * 50, 300, 20, 8, DGREEN, -20 + 30 * i) for i in range(3)))
put('mango_milkshake', U, 'g1/0/12', table(470) + shadow(400, 490, 220) + glass(360, 150, 190, 320, '#f6b83a', .85) + g(R(-8, -140, 16, 200, '#e8593b', 6) + ''.join(L(-8, y, 8, y - 10, 4, WHITE) for y in range(-120, 50, 26)), 400, 220, 1, 12)
    + mango(580, 410, .55))
put('ripe_mango', U, 'g1/0/13', table(480) + shadow(400, 500, 240) + mango(400, 300, 2.1, '#f4b83a', -20))
put('malt_powder', U, 'g1/0/14', table(480) + shadow(300, 500, 180) + R(160, 230, 280, 250, '#c8452b', 14) + R(150, 200, 300, 40, '#8f8f98', 10) + R(190, 300, 220, 110, '#f6e8b8', 10) + el(300, 355, 50, 36, '#a86b32')
    + spoon(580, 400, 0, STEEL, .7) + g(spoon(0, 0, 0, STEEL, 1), 0, 0, 0) + glass(560, 290, 130, 190, '#c9915a', .8) + el(560, 350, 50, 8, '#e8d2b0'))
put('banana_chips', U, 'g1/0/15', table(480) + shadow(400, 505, 260) + P('M230,150 L570,150 L590,490 L210,490Z', '#f6c744') + P('M225,150 l15,-22 l15,22 l15,-22 l15,22 l15,-22 l15,22 l15,-22 l15,22 l15,-22 l15,22 l15,-22 l15,22 l15,-22 l15,22 l15,-22 l15,22 l15,-22 l15,22Z', '#e8b030')
    + circ(400, 320, 90, '#fff6d8') + ''.join(circ(400 + 38 * math.cos(a), 320 + 38 * math.sin(a), 20, '#f6c744') for a in (0, 2.1, 4.2)) + circ(400, 320, 16, '#d9a441')
    + ''.join(g(circ(0, 0, 36, '#f2d06a') + circ(0, 0, 24, '#f8e49a'), x, y) for x, y in ((130, 520), (690, 520), (640, 450))))
put('chikki', U, 'g1/0/16', table(430) + shadow(400, 465, 270) + ''.join(g(P('M-110,-30 L110,-30 L110,30 L-110,30Z', '#b8782e') + ''.join(g(el(0, 0, 14, 9, '#e4b878'), -90 + (i * 47) % 190, -14 + (i * 23) % 34, 1, i * 40) for i in range(9)), 400, y, 1, r) for y, r in ((420, 0), (360, 3))) + g(P('M-110,-30 L110,-30 L110,30 L-110,30Z', '#b8782e') + ''.join(g(el(0, 0, 14, 9, '#e4b878'), -90 + (i * 47) % 190, -14 + (i * 23) % 34, 1, i * 40) for i in range(9)), 400, 300, 1, -3)
    + ''.join(g(el(0, 0, 16, 11, '#d8a868') + Q('M-10,0 L10,0', 2, '#a8742e'), x, y, 1, r) for x, y, r in ((200, 500, 20), (610, 490, -30), (570, 520, 10))))
put('boiled_egg', U, 'g1/0/17', table(450) + shadow(400, 480, 260) + egg(300, 330, 1.6, True) + egg(520, 380, 1.3, False) + ''.join(dot(x, y, 5, '#8a6a2a') for x, y in ((250, 460), (270, 470), (300, 475))))
put('gulab_jamun', U, 'g1/0/18', table(440) + shadow(400, 480, 250) + bowl(400, 310, 400, 180, '#f4efe0') + el(400, 312, 195, 36, '#f2b64a') + ''.join(g(circ(0, 0, 50, '#6b3a1e') + el(-14, -14, 14, 8, '#a06a3a', -30), x, y) for x, y in ((320, 290), (410, 280), (490, 296))) + ''.join(el(300 + i * 40, 262, 8, 4, '#ffffff', 10) for i in range(5)))
put('carton_juice', U, 'g1/0/19', table(480) + shadow(400, 505, 260) + P('M260,200 L440,200 L440,480 L260,480Z', '#f4a83a') + P('M260,200 L330,140 L510,140 L440,200Z', '#fbd08a') + P('M440,200 L510,140 L510,420 L440,480Z', '#d98618') + P('M300,140 L330,140 L260,200 L240,200Z', '#fff', 'style="opacity:0"')
    + circ(350, 340, 70, ORG) + circ(350, 340, 52, '#ffd88a') + ''.join(L(350, 340, 350 + 52 * math.cos(a), 340 + 52 * math.sin(a), 3, ORG) for a in [i * math.pi / 4 for i in range(8)])
    + g(R(-7, -110, 14, 140, '#e8593b', 5), 410, 140, 1, 22) + glass(610, 330, 120, 150, '#f4a83a', .85))
put('samosa', U, 'g1/0/20', table(450) + plate(400, 440, 340, 100) + g(P('M-130,60 Q-130,50 -100,-10 Q-20,-110 0,-120 Q20,-110 100,-10 Q130,50 130,60 Q0,90 -130,60Z', '#e0a23c') + Q('M-100,-10 Q-20,40 100,-10', 4, '#a8742e') + ''.join(circ(x, y, 7, '#f0c060') for x, y in ((-30, 10), (20, -20), (60, 30), (-70, 40), (0, 50))), 330, 350, 1.15, -4)
    + g(P('M-130,60 Q-130,50 -100,-10 Q-20,-110 0,-120 Q20,-110 100,-10 Q130,50 130,60 Q0,90 -130,60Z', '#d8962c') + Q('M-100,-10 Q-20,40 100,-10', 4, '#a8742e'), 520, 370, .8, 12) + g(circ(0, 0, 26, '#4a9a3a'), 560, 440, 1))
put('curd_rice', U, 'g1/0/21', table(430) + shadow(400, 470, 240) + bowl(400, 300, 380, 190, '#c97a3a') + el(400, 302, 190, 50, '#fffdf5') + P('M240,300 Q300,200 400,190 Q500,200 560,300 Q400,340 240,300Z', '#fffdf5') + ''.join(dot(x, y, 5, c) for x, y, c in ((350, 260, '#e8593b'), (420, 240, '#e8593b'), (460, 270, DGREEN), (380, 280, DGREEN), (330, 290, '#1f2440'))) + ''.join(el(400 + dx, 236, 16, 7, DGREEN, r) for dx, r in ((-30, -30), (24, 20))))
put('chocolate_bar', U, 'g1/0/22', table(480) + shadow(400, 505, 260) + P('M180,160 L500,120 L560,460 L240,500Z', '#e8593b') + g(R(0, 0, 340, 300, '#6b3a1e', 12) + ''.join(R(12 + c * 80, 12 + r * 70, 70, 60, '#8a4e2a', 8) for c in range(4) for r in range(4)), 220, 150, 1, 4)
    + P('M420,100 L620,150 L600,300 L400,260Z', '#e8593b') + Q('M440,130 L580,170', 5, '#fff'))

# ---------- frontiers: human enhancement ----------
U = 'sci.frontiers.human-enhancement.L5'
put('glasses', U, 'g1/0/0', ''.join(circ(x, 300, 110, '#d9f0fb') + circ(x, 300, 110, 'none') for x in (250, 550))
    + ''.join(Q(f'M{x-70},260 Q{x-40},230 {x},232', 8, '#ffffffcc') for x in (250, 550)) + Q('M360,290 Q400,255 440,290', 12) + L(140, 290, 70, 270, 12) + L(660, 290, 730, 270, 12)
    + ''.join(circ(x, 300, 110, 'none').replace('stroke-width', 'x') for x in (250, 550)) + shadow(400, 480, 300), '#fff6e0')
put('epo_syringe', U, 'g1/0/1', g(R(-170, -40, 300, 80, '#e8f4fa', 12) + R(-170, -40, 170, 80, '#e8593b', 12) + ''.join(L(x, -40, x, -22, 3) for x in range(-30, 120, 30)) + R(-200, -50, 30, 100, STEEL, 6) + L(-215, 0, -250, 0, 10) + R(130, -12, 80, 24, STEEL, 6) + R(210, -40, 20, 80, STEEL, 6) + L(-250, 0, -300, 0, 5), 440, 220, 1, -12)
    + g(R(-50, -80, 100, 140, '#e8f4fa', 14) + R(-50, -80, 100, 80, '#e8593b', 8) + R(-40, -110, 80, 34, STEEL, 8) + R(-34, -30, 68, 50, WHITE, 6), 300, 440, 1, 0) + drop(520, 400, 1.2, RED) + drop(560, 440, .8, RED), bg=None)
put('coffee_cup', U, 'g1/0/4', table(470) + shadow(400, 490, 230) + cup(400, 405, 1.3, '#6b3a1e') + steam(360, 250, 3, 40) + ''.join(g(el(0, 0, 20, 14, '#5a3a22') + Q('M-14,0 Q0,4 14,0', 3, '#8a6a42'), x, y, 1, r) for x, y, r in ((190, 490, 20), (230, 520, -10), (600, 500, 30))))
blade = g(P('M-60,-120 L60,-120 Q70,-40 40,10 L-40,10 Q-70,-40 -60,-120Z', '#8f8f98') + R(-45, -140, 90, 30, '#c9ced8', 10) + Q('M0,10 L0,60 Q0,140 -120,170 Q-190,190 -230,170', 36, INK) + Q('M0,10 L0,60 Q0,140 -120,170 Q-190,190 -230,170', 22, '#3a3f55') + Q('M0,20 L0,70', 6, '#8a90a8'), 450, 300, 1.05)
put('running_blade', U, 'g1/0/6;g1/0/7', '<rect y="480" width="800" height="120" fill="#c8704a"/>' + L(0, 480, 800, 480, 4) + L(0, 540, 800, 540, 5, WHITE) + shadow(300, 500, 150) + blade)
put('swimsuit', U, 'g1/0/8', f'<rect width="800" height="600" fill="#9fd3ee"/>' + ''.join(Q(f'M{x},{y} q30,-14 60,0 t60,0', 4, '#ffffffaa') for x, y in ((40, 90), (560, 110), (80, 540), (580, 520)))
    + P('M300,60 Q340,40 360,80 Q400,110 440,80 Q460,40 500,60 L520,150 Q520,230 500,300 L520,520 L430,520 L400,350 L370,520 L280,520 L300,300 Q280,230 280,150Z', '#1f2440') + P('M300,60 Q340,40 360,80 Q400,110 440,80 Q460,40 500,60 L510,100 Q400,140 290,100Z', '#4aa3df') + Q('M290,280 L510,280', 6, '#4aa3df') + Q('M284,330 L516,330', 6, '#fff', ) )
def wheel(x, y): return circ(x, y, 100, 'none') + circ(x, y, 100, 'none') + Q(f'M{x},{y-100} L{x},{y+100} M{x-100},{y} L{x+100},{y}', 2, '#8f8f98') + circ(x, y, 10, STEEL)
put('hidden_motor_bike', U, 'g1/0/13', ''.join(circ(x, 400, 105, 'none') + circ(x, 400, 90, 'none').replace('stroke-width', 'x') for x in (190, 610)) + ''.join(Q(f'M{x},400 m-90,0 a90,90 0 1,0 180,0 a90,90 0 1,0 -180,0', 3, '#8f8f98') for x in (190, 610))
    + Q('M190,400 L330,400 L400,250 L560,250 L610,400 M330,400 L400,250 M330,400 L470,400 L560,250', 14) + Q('M190,400 L330,400 L400,250 L560,250 L610,400 M330,400 L400,250 M330,400 L470,400 L560,250', 8, '#4aa3df')
    + L(400, 250, 385, 215, 8) + R(340, 200, 90, 22, '#1f2440', 10) + Q('M560,250 L545,190 L600,180', 10) + circ(470, 400, 14, STEEL)
    + circ(400, 330, 48, '#f6c744') + P('M408,300 L392,334 L406,334 L396,362 L418,324 L404,324Z', '#e8593b'), '#fff6e0')
put('pill_target', U, 'g1/0/9', circ(300, 300, 190, WHITE) + circ(300, 300, 150, '#1f2440') + circ(300, 300, 110, '#4aa3df') + circ(300, 300, 70, '#e8593b') + circ(300, 300, 30, '#f6c744')
    + g(L(-180, 0, 160, 0, 8) + poly([(160, 0), (130, -12), (130, 12)], STEEL) + poly([(-180, 0), (-205, -22), (-165, -3)], '#e8593b') + poly([(-180, 0), (-205, 22), (-165, 3)], '#e8593b'), 520, 290, 1, 0)
    + g(R(-70, -30, 70, 60, '#e8593b', 30) + R(0, -30, 70, 60, WHITE, 30) + L(0, -30, 0, 30, 4), 560, 460, 1, -30))
put('eye_golf', U, 'g1/0/10', g(P('M120,300 Q400,100 680,300 Q400,500 120,300Z', WHITE) + circ(400, 300, 105, '#4aa3df') + circ(400, 300, 62, '#1f2440') + circ(370, 268, 20, WHITE), 0, -60) + R(0, 500, 800, 100, '#8fc26a', 0) + L(0, 500, 800, 500, 4)
    + L(640, 500, 640, 480, 10, '#e8593b') + circ(640, 450, 36, WHITE) + ''.join(dot(640 + dx, 450 + dy, 3.5, '#c9ced8') for dx, dy in ((-12, -10), (10, -14), (14, 8), (-8, 12), (0, 0))))
put('dna_cell_2010', 'sci.frontiers.synthetic-life.L5', 'g1/0/1', f'<rect width="800" height="600" fill="#fff6e0"/>' + el(400, 320, 300, 200, '#cfeaa8') + el(400, 320, 275, 175, '#e8f6cc', 0, 'style="stroke-width:2"') + Q('M300,320 a100,80 0 1,0 200,0 a100,80 0 1,0 -200,0', 20, INK) + Q('M300,320 a100,80 0 1,0 200,0 a100,80 0 1,0 -200,0', 10, '#e8593b') + ''.join(dot(400 + 100 * math.cos(a), 320 + 80 * math.sin(a), 4, '#fff') for a in [i * .5 for i in range(13)]))
put('dna_cell_473', 'sci.frontiers.synthetic-life.L5', 'g1/0/2', el(400, 320, 220, 150, '#cfeaa8') + el(400, 320, 198, 128, '#e8f6cc', 0, 'style="stroke-width:2"') + Q('M340,320 a60,48 0 1,0 120,0 a60,48 0 1,0 -120,0', 16, INK) + Q('M340,320 a60,48 0 1,0 120,0 a60,48 0 1,0 -120,0', 8, '#4aa3df') + ''.join(dot(400 + 60 * math.cos(a), 320 + 48 * math.sin(a), 3, '#fff') for a in [i * .6 for i in range(10)]))
put('glow_mouse', 'sci.frontiers.synthetic-life.L5', 'g1/0/6', circ(380, 320, 230, '#9be86a66').replace('class="o"', 'class="o" style="stroke:none"') + circ(380, 320, 180, '#9be86a88').replace('class="o"', 'class="o" style="stroke:none"')
    + Q('M240,380 Q150,420 120,360 Q100,310 140,290', 12, INK) + Q('M240,380 Q150,420 120,360 Q100,310 140,290', 6, '#c8f58a') + el(380, 370, 150, 100, '#d6ff9a') + el(520, 340, 85, 62, '#d6ff9a', -10) + circ(560, 285, 36, '#d6ff9a') + circ(595, 275, 28, '#f4a6b8') + circ(515, 300, 8, INK).replace('<circle class="o"', '<circle')
    + dot(582, 345, 9) + L(590, 345, 650, 335, 4) + L(590, 352, 650, 365, 4) + L(300, 450, 290, 485, 8) + L(450, 460, 460, 490, 8), '#fff6e0')

# ---------- genetics: rice ----------
U = 'sci.genetics.mutations.L5'
def panicle(col):
    b = Q('M250,520 Q300,330 450,210 Q520,160 560,150', 14) + Q('M250,520 Q300,330 450,210 Q520,160 560,150', 8, '#c8b24a')
    for i in range(14):
        t = .12 + i * .06; x = 250 * (1 - t) ** 2 + 2 * t * (1 - t) * 300 + 450 * t * t + 130 * t * t * 0; y = 520 * (1 - t) ** 2 + 2 * t * (1 - t) * 330 + 210 * t * t
        t2 = .3 + i * .05
        px = 300 + 280 * (i / 14) ** .8; py = 330 - 170 * (i / 14)
        b += g(el(0, 0, 26, 11, col) + Q('M-24,0 L-40,-6', 3), px + (14 if i % 2 else -4), py + (24 if i % 2 else -18) + 20, 1, 90 + (30 if i % 2 else -30))
    return b
def rice_sheaf(col, bowl_col):
    return panicle(col) + bowl(580, 440, 260, 110, bowl_col) + ''.join(dot(480 + (i * 37) % 200, 440 + (i * 11) % 30, 6, col) for i in range(24))
put('red_rice', U, 'g1/0/0', rice_sheaf('#b8452b', '#e6dfcc'), '#fff6e0')
put('black_rice', U, 'g1/0/1', rice_sheaf('#2a2338', '#e6dfcc'), '#fff6e0')
put('purple_rice', U, 'g1/0/4', rice_sheaf('#6a3a9a', '#e6dfcc'), '#fff6e0')

# ---------- gravity ----------
U = 'sci.gravity.weight-and-mass.L5'
def space(body): return '<rect width="800" height="600" fill="#1f2440"/>' + ''.join(dot((k * 173) % 800, (k * 97) % 600, 1.5 + k % 3, '#ffffff') for k in range(40)) + body
def sphere(r, f, inner='', ring=None):
    return f'<clipPath id="pc"><circle cx="400" cy="300" r="{r}"/></clipPath><circle cx="400" cy="300" r="{r}" fill="{f}"/><g clip-path="url(#pc)">{inner}</g><circle class="o" cx="400" cy="300" r="{r}" fill="none" style="stroke:#fff6e0"/>'
pluto = sphere(180, '#c9a47a', P('M360,250 C330,200 380,180 410,210 C440,190 480,220 450,260 C470,300 430,340 410,380 C380,330 380,290 360,250Z', '#f2e6d0', 'style="stroke:none"') + ''.join(circ(x, y, r, '#a8805a').replace('class="o"', 'class="o" style="stroke:none"') for x, y, r in ((300, 380, 30), (500, 400, 24), (520, 270, 20))))
put('pluto', U, 'g2/0/0', space(pluto))
put('titan', U, 'g2/0/1', space(circ(400, 300, 215, '#f2a83a44').replace('class="o"', 'class="o" style="stroke:none"') + sphere(180, '#e8932b', ''.join(el(400, 230 + k * 55, 200, 22, '#f4b860', 0).replace('class="o"', 'class="o" style="stroke:none"') for k in range(3)) + circ(330, 340, 30, '#c97a22').replace('class="o"', 'class="o" style="stroke:none"'))))
moon = sphere(180, '#c9ccd2', ''.join(circ(x, y, r, '#9a9ea8') for x, y, r in ((330, 230, 40), (450, 330, 55), (360, 400, 28), (480, 220, 22), (300, 320, 18), (420, 150, 20))))
put('moon', U, 'g2/0/2', space(moon))
put('io', U, 'g2/0/3', space(sphere(180, '#f6dc4a', ''.join(circ(x, y, r, f).replace('class="o"', 'class="o" style="stroke-width:3"') for x, y, r, f in ((320, 250, 26, '#3a2a22'), (450, 340, 34, '#e8743b'), (380, 420, 20, '#3a2a22'), (490, 230, 18, '#e8743b'), (300, 360, 16, '#f2f2f2'))))))
put('mars', U, 'g2/0/4', space(sphere(180, '#d96a3a', P('M300,150 Q400,120 500,150 Q460,185 400,185 Q340,185 300,150Z', '#fff', 'style="stroke:none"') + P('M320,290 Q380,250 450,300 Q430,350 370,340Z', '#a8452a', 'style="stroke:none"') + circ(470, 400, 28, '#b8502a').replace('class="o"', 'class="o" style="stroke:none"'))))
put('venus', U, 'g2/0/5', space(sphere(180, '#f2d98a', ''.join(Q(f'M{x},{y} q50,-30 100,0 t100,0 t100,0', 16, '#dcb85c') for x, y in ((230, 220), (230, 290), (230, 360), (230, 430))))))
earth = sphere(180, '#3a8fd6', P('M330,200 Q380,170 420,210 Q440,260 400,300 Q370,360 340,310 Q300,250 330,200Z', '#5fae4a', 'style="stroke:none"') + P('M450,360 Q500,330 520,380 Q510,440 470,430Z', '#5fae4a', 'style="stroke:none"') + ''.join(el(x, y, 55, 12, WHITE, r).replace('class="o"', 'class="o" style="stroke:none"') for x, y, r in ((300, 330, 10), (480, 220, 5), (420, 440, -8))))
put('earth', U, 'g2/0/6', space(earth))

# ---------- habitats: where life lives ----------
U = 'sci.habitats.where-life-lives.L5'
def eye(x, y, r=11): return circ(x, y, r, WHITE) + dot(x + 2, y, r * .5)
def sea_bg(): return f'<rect width="800" height="600" fill="#9fd3ee"/>' + ''.join(Q(f'M{x},{y} q30,-14 60,0 t60,0', 4, '#ffffffaa') for x, y in ((40, 90), (500, 120), (120, 520), (560, 500)))
put('coconut_float', U, 'g1/0/0', circ(400, 290, 165, '#a9794a') + ''.join(Q(f'M{400+dx},{125+abs(dx)*.15} Q{400+dx*1.3},290 {400+dx*.9},{440-abs(dx)*.3}', 4, '#7a5230') for dx in (-110, -55, 0, 55, 110))
    + circ(350, 330, 16, '#4a3a2a') + circ(400, 310, 16, '#4a3a2a') + circ(450, 330, 16, '#4a3a2a') + '<rect x="0" y="360" width="800" height="240" fill="#4aa3dfdd"/>' + L(0, 360, 800, 360, 4) + ''.join(Q(f'M{x},{y} q30,-14 60,0 t60,0', 4, '#ffffffaa') for x, y in ((60, 430), (480, 410), (200, 520), (580, 510))), SKY)
frog = g(P('M-150,70 Q-200,10 -110,-40 Q-30,-90 60,-60 Q130,-30 140,40 Q90,90 -30,90Z', '#6fb94a') + P('M-130,70 Q-210,100 -230,60 Q-170,60 -150,10Z', '#5ea23c') + P('M40,-50 Q140,-90 190,-30 Q210,10 150,40 Q80,30 40,-50Z', '#6fb94a') + circ(120, -70, 30, '#6fb94a') + eye(120, -72, 15) + circ(70, -66, 24, '#6fb94a') + eye(70, -68, 12)
    + Q('M205,5 Q170,25 140,18', 4) + P('M60,40 Q120,70 140,110 L100,112 Q80,80 40,70Z', '#5ea23c') + ''.join(dot(x, y, 6, '#3f7d35') for x, y in ((-60, -10), (-20, -40), (-90, 20), (10, 10))), 400, 310)
put('frog', U, 'g1/0/2', R(0, 440, 800, 160, '#9fd3ee', 0) + L(0, 440, 800, 440, 4) + el(250, 450, 150, 30, '#5fae4a') + frog.replace('translate(400 310)', 'translate(420 340)'), SKY)
def spider(x, y, s=1, col='#4a3a2a'):
    b = ''
    for sg in (-1, 1):
        for k, (dx, dy) in enumerate(((-70, -70), (-85, -25), (-85, 25), (-65, 70))):
            b += Q(f'M{sg*14},{(k-1.5)*7} Q{sg*dx*.9},{dy-30} {sg*dx*1.3},{dy+10}', 5)
    return g(b + el(0, 22, 36, 42, col) + circ(0, -30, 22, col) + dot(-8, -36, 4, WHITE) + dot(8, -36, 4, WHITE), x, y, s)
put('young_spider', U, 'g1/0/3', Q('M400,-10 Q410,150 400,245', 3) + Q('M400,60 Q460,110 420,170', 3) + Q('M400,40 Q340,90 380,150', 3, '#8f8f98') + spider(400, 340, 1.4) + ''.join(Q(f'M{x},{y} q40,-10 80,0', 4, '#d7e8f2') for x, y in ((70, 150), (620, 120), (80, 480), (600, 460))), SKY)
put('rohu', U, 'g1/0/4', sea_bg().replace('#9fd3ee', '#b8dcc0') + P('M-250,0 L-340,-85 Q-300,0 -340,85Z', '#6a8a5a') .replace('d="M', 'transform="translate(400 300)" d="M') + g(P('M-250,0 L-340,-85 Q-300,0 -340,85Z', '#6a8a5a') + P('M-50,-86 Q10,-150 90,-80Z', '#6a8a5a') + P('M-10,80 L-60,125 L60,90Z', '#6a8a5a') + el(0, 0, 250, 92, '#b9c9a6') + P('M-240,10 Q0,110 240,10 Q0,90 -240,10Z', '#e8eadc')
    + ''.join(Q(f'M{x},{y} q12,14 24,0', 2.5, '#7a8a6a') for x in range(-150, 120, 36) for y in (-40, -10, 20)) + Q('M130,-70 Q155,0 130,70', 5) + eye(190, -20, 12) + Q('M245,12 Q225,20 205,14', 4), 400, 300))
put('gecko', U, 'g1/0/5', R(0, 0, 800, 600, '#f0e2c4', 0) + ''.join(L(0, y, 800, y, 2, '#e0cfa8') for y in range(80, 600, 80)) + g(
    Q('M-240,10 Q-330,60 -300,130 Q-280,170 -230,150', 22, INK) + Q('M-240,10 Q-330,60 -300,130 Q-280,170 -230,150', 12, '#c9b08a') + el(0, 0, 230, 60, '#c9b08a') + el(240, -10, 70, 48, '#c9b08a', -10)
    + ''.join(Q(f'M{x},{y} L{x+sg*50},{y+sg*30}', 18, INK) + Q(f'M{x},{y} L{x+sg*50},{y+sg*30}', 8, '#c9b08a') + circ(x + sg * 60, y + sg * 36, 14, '#b09a72') for x, y, sg in ((-110, 40, 1), (100, 40, 1), (-110, -40, -1), (100, -40, -1)))
    + eye(268, -26, 12) + ''.join(el(x, y, 20, 12, '#a8906a') for x, y in ((-120, -15), (-30, 5), (60, -10), (140, 5), (-180, 8))), 400, 300))
def frond(x, y, ln, rot, n=9, f='#5fae4a'):
    b = Q(f'M0,0 Q{ln*.1},{-ln*.5} 0,{-ln}', 10) + Q(f'M0,0 Q{ln*.1},{-ln*.5} 0,{-ln}', 5, f)
    for i in range(1, n):
        t = i / n; yy = -ln * t; w = 70 * (1 - t * .75)
        b += el(-w * .5, yy, w * .5, 9, f, -20) + el(w * .5, yy, w * .5, 9, f, 20)
    return g(b, x, y, 1, rot)
put('fern', U, 'g1/0/7', R(0, 500, 800, 100, '#8a6a42', 0) + L(0, 500, 800, 500, 4) + frond(400, 520, 420, 0) + frond(400, 520, 380, -35) + frond(400, 520, 380, 35) + frond(400, 520, 300, -65, 7) + frond(400, 520, 300, 65, 7)
    + ''.join(dot(180 + (i * 61) % 440, 60 + (i * 43) % 120, 3, '#c9b08a') for i in range(24)), SKY)
put('mangrove', U, 'g1/0/9', R(0, 360, 800, 240, '#b9d8c0', 0) + R(0, 460, 800, 140, '#8a6a42', 0) + L(0, 360, 800, 360, 4) + ''.join(Q(f'M{400+dx},330 Q{400+dx*1.6},400 {400+dx*1.8},500', 14, INK) + Q(f'M{400+dx},330 Q{400+dx*1.6},400 {400+dx*1.8},500', 7, '#7a5230') for dx in (-120, -70, 70, 120))
    + R(380, 200, 40, 150, '#7a5230', 8) + circ(400, 150, 110, '#3f9a4a') + circ(320, 190, 70, '#3f9a4a') + circ(480, 190, 70, '#3f9a4a')
    + ''.join(L(x, y, x, y + 70, 12, INK) + L(x, y, x, y + 70, 6, '#7fb84a') + circ(x, y + 74, 5, '#7a5230') for x, y in ((340, 230), (400, 250), (460, 230), (520, 220))), SKY)
rat = g(Q('M-130,20 Q-260,60 -250,-60 Q-240,-130 -300,-110', 10, INK) + Q('M-130,20 Q-260,60 -250,-60 Q-240,-130 -300,-110', 5, '#e8b8b0') + el(0, 0, 140, 80, '#8a7a6a') + el(130, 20, 70, 45, '#8a7a6a', 15) + poly([(190, 30), (240, 55), (188, 62)], '#8a7a6a') + circ(175, -22, 22, '#f4a6b8') + dot(170, 5, 7) + dot(236, 53, 6, '#e8593b')
    + ''.join(L(x, 58, x, 100, 12) + L(x, 58, x, 100, 6, '#e8b8b0') for x in (-70, 60)) + Q('M225,60 L290,48 M225,66 L290,80', 3), 400, 330)
put('rat', U, 'g1/0/10', R(0, 420, 800, 180, '#8a6a42', 0) + L(0, 420, 800, 420, 4) + rat, '#fff6e0')
put('queen_ant', U, 'g1/0/12', R(0, 440, 800, 160, '#9fd3ee', 0) + L(0, 440, 800, 440, 4) + R(120, 400, 560, 100, '#7a5230', 40) + el(120, 450, 20, 50, '#a8845a') + ''.join(Q(f'M{x},{y} q40,-6 80,0', 2.5, '#5a3a22') for x, y in ((220, 430), (360, 470), (470, 425), (560, 465)))
    + g(el(-60, -45, 100, 26, '#dbeaf4', -25) + el(-30, -50, 90, 22, '#c8dcea', -20) + ant('#a8452a', '#a8452a', '#a8452a'), 400, 320, 1.25) + ''.join(el(250 + i * 36, 400 - (i % 2) * 10, 16, 10, '#fff1c9') for i in range(6)), SKY)
def dragonfly(cx, cy, s=1, rot=0, col='#d9452b'):
    wing = lambda rx, ry, rr: el(0, 0, rx, ry, '#dbeaf4cc', rr)
    b = ''.join(g(wing(110, 24, 12 * sg) , 6 * 0 + 0, 0, 1) for sg in ()) 
    wings = ''.join(g(el(0, 0, 130, 26, '#dbeaf4', 0, 'style="opacity:.9"'), dx, dy, 1, r) for dx, dy, r in ((-10, -70, 12), (-10, 70, -12), (-25, -60, 22), (-25, 60, -22)))
    wings = ''.join(g(el(0, 0, 36, 140, '#dbeaf4', 0, 'style="opacity:.92"'), 20 + dx, dy, 1, r) for dx, dy, r in ((0, -120, 24), (0, 120, -24), (-60, -120, 8), (-60, 120, -8)))
    return g(wings + ''.join(el(x, 0, 28, 14, col) for x in range(-150, 20, 34)) + el(40, 0, 36, 22, col) + circ(95, 0, 26, '#4a3a2a') + circ(100, -12, 12, '#2a6a4a') + circ(100, 12, 12, '#2a6a4a'), cx, cy, s, rot)
put('dragonfly', U, 'g1/0/15', dragonfly(400, 310, 1.45, -90), '#fff6e0')

# ---------- habitats: native and introduced ----------
def leafpair(x, y, rx, ry, rot, f=DGREEN, serr=False):
    return el(x, y, rx, ry, f, rot) + Q(f'M{x-rx*.8*math.cos(math.radians(rot))},{y-rx*.8*math.sin(math.radians(rot))} L{x+rx*.8*math.cos(math.radians(rot))},{y+rx*.8*math.sin(math.radians(rot))}', 2, '#ffffff66')
def compound(ln, n, f=DGREEN, rx=44, ry=16):
    b = Q(f'M0,0 Q{ln*.2},{-ln*.5} {ln*.1},{-ln}', 10) + Q(f'M0,0 Q{ln*.2},{-ln*.5} {ln*.1},{-ln}', 5, '#6a8a3a')
    for i in range(1, n + 1):
        t = i / (n + 1); yy = -ln * t; xx = ln * .17 * math.sin(t * math.pi * .9)
        b += el(xx - rx * .8, yy, rx, ry, f, -25) + el(xx + rx * .8, yy, rx, ry, f, 25)
    return b + el(ln * .1, -ln - 10, rx, ry, f, 90)
put('neem', U, 'g2/0/0', g(compound(420, 7, '#4a9a3a', 50, 17), 380, 540, 1, -10) + ''.join(g(el(0, 0, 14, 20, '#d9d060') + dot(-4, -6, 3, '#f4f090'), x, y) for x, y in ((520, 360), (560, 390), (500, 410), (545, 440))) + ''.join(Q(f'M{x},{y} l8,16', 3, '#6a8a3a') for x, y in ((520, 340), (560, 370), (500, 390), (545, 420)))
    + ''.join(g(circ(0, 0, 8, WHITE) + dot(0, 0, 3, YEL), x, y) for x, y in ((250, 180), (280, 230), (610, 250))), '#fff6e0')
def chilli(x, y, rot, s=1, f='#d7372b'):
    return g(P('M-110,10 Q-60,-26 20,-24 Q90,-20 120,-6 Q60,8 10,26 Q-70,40 -110,10Z', f) + P('M118,-8 Q150,-30 168,-14 Q150,-4 118,-8Z', '#3f7d35') + Q('M-60,-10 Q-20,-20 20,-14', 5, '#ffffff77'), x, y, s, rot)
put('chilli', U, 'g2/0/1', chilli(380, 290, -15, 1.3) + chilli(450, 400, 10, 1.1, '#e8593b') + chilli(320, 190, -35, 1, '#b82a22') + ''.join(g(el(0, 0, 52, 24, DGREEN) + L(-40, 0, 40, 0, 2, '#ffffff66'), x, y, 1, r) for x, y, r in ((560, 190, 30), (170, 380, -30), (600, 470, -20))), '#fff6e0')
put('potato', U, 'g2/0/4', R(0, 440, 800, 160, '#7a5a3a', 0) + L(0, 440, 800, 440, 4) + ''.join(g(P('M-100,10 C-110,-50 -30,-80 40,-70 C110,-60 125,0 100,40 C60,75 -60,75 -100,10Z', '#c9a468') + ''.join(circ(dx, dy, 4, '#7a5a3a') for dx, dy in ((-40, -10), (30, -30), (50, 20), (-10, 30), (-70, 20))), x, y, s_, r) for x, y, s_, r in ((290, 360, 1.2, -10), (500, 380, 1, 12), (410, 270, .9, 30)))
    + g(Q('M0,0 Q10,-60 -10,-100', 8) + Q('M0,0 Q10,-60 -10,-100', 4, '#5fae4a') + leafpair(-40, -90, 32, 14, -30, '#5fae4a') + leafpair(25, -120, 32, 14, 40, '#5fae4a'), 380, 235), '#fff6e0')
put('pepper_vine', U, 'g2/0/6', Q('M120,560 Q130,380 200,300 Q300,200 330,60', 16, '#7a5230') + ''.join(g(P('M0,0 Q40,-30 90,0 Q40,40 0,0Z', DGREEN) + L(5, 0, 80, 0, 2, '#ffffff66'), x, y, 1, r) for x, y, r in ((170, 420, -20), (230, 330, 30), (260, 260, -40), (300, 190, 20), (320, 110, -30), (130, 330, 160)))
    + ''.join(Q(f'M{x},{y} L{x+10},{y+110}', 4) + ''.join(circ(x + 10 * (k / 5) + (k % 2) * 7 - 3, y + 14 + k * 19, 10, '#4a9a3a' if k < 4 else '#e8593b') for k in range(5)) for x, y in ((420, 250), (500, 230), (560, 270))), '#fff6e0')
def cassava():
    return P('M-190,10 Q-120,-50 0,-30 Q130,-10 200,30 Q120,60 0,50 Q-120,50 -190,10Z', '#8a5a32') + P('M80,-4 Q150,10 200,30 Q150,50 100,48Z', '#fffdf3') + Q('M-120,-14 Q-110,30 -100,50 M-40,-26 Q-30,20 -20,50', 3, '#5a3a1a')
put('tapioca', U, 'g2/0/7', g(cassava(), 400, 440, 1.1, -8) + g(cassava(), 380, 360, .9, 8)
    + g(''.join(g(el(0, -80, 24, 70, '#4a9a3a'), 0, 0, 1, a) for a in (-70, -35, 0, 35, 70)) + Q('M0,0 L0,150', 8) + circ(0, 0, 14, '#8a5a32'), 400, 200, .9), '#fff6e0')
put('banyan', U, 'g2/0/9', R(0, 470, 800, 130, '#8fc26a', 0) + L(0, 470, 800, 470, 4) + circ(400, 220, 190, '#4a9a3a') + circ(220, 270, 120, '#3f8a3a') + circ(580, 270, 120, '#3f8a3a')
    + ''.join(R(x, 300, w_, 170, '#8a6a42', 6) for x, w_ in ((380, 44), (190, 16), (260, 12), (330, 12), (480, 12), (560, 16), (640, 12))) + shadow(400, 480, 260), SKY)
put('cashew', U, 'g2/0/10', P('M300,110 C230,130 220,250 270,330 C320,410 450,410 490,330 C520,250 480,120 400,100 C360,95 330,100 300,110Z', '#f6a83a') + P('M260,200 C300,180 330,250 300,330 C270,300 250,250 260,200Z', '#e8593b', 'style="opacity:.8"') + Q('M390,100 Q400,70 420,50', 10) + leafpair(450, 60, 60, 24, -20, DGREEN)
    + g(P('M-60,-10 C-60,-60 20,-70 60,-30 C70,0 40,30 -10,28 C-40,25 -60,10 -60,-10Z', '#7a6a4a') + Q('M-40,-10 Q0,-40 40,-20', 4, '#a8946a'), 390, 440, 1.2, 15), '#fff6e0')
def marigold(cx, cy, r, f1='#f28c28', f2='#f6c744'):
    b = ''
    for ring, (rr, ff, n) in enumerate(((r, f1, 14), (r * .72, f2, 12), (r * .45, f1, 9))):
        for k in range(n): a = math.radians(360 * k / n + ring * 12); b += el(cx + rr * .72 * math.cos(a), cy + rr * .72 * math.sin(a), rr * .34, rr * .2, ff, math.degrees(a))
    return b + circ(cx, cy, r * .2, '#c8661a')
put('marigold', U, 'g2/0/13', Q('M400,330 Q420,450 380,560', 14) + Q('M400,330 Q420,450 380,560', 7, '#5fae4a') + leafpair(450, 470, 60, 22, -30, '#5fae4a') + leafpair(340, 500, 60, 22, 30, '#5fae4a') + marigold(400, 250, 160), '#fff6e0')
put('salvinia', U, 'g2/0/14', R(0, 0, 800, 600, '#7fb8d8', 0) + ''.join(g(el(-24, 0, 26, 18, '#5fae4a', -20) + el(24, 0, 26, 18, '#4a9a3a', 20) + Q('M-6,6 Q0,36 -10,54', 3, '#8a6a42'), 90 + (i * 131) % 640, 80 + (i * 97) % 440, 1.2, (i * 40) % 40 - 20) for i in range(30)), '#7fb8d8')

# ---------- health: diseases of modern living ----------
U = 'sci.health.diseases-of-modern-living.L5'
def petals(n, cy, rx, ry, f, f2=None): return ''.join(g(el(0, cy, rx, ry, f2 if (f2 and k % 2) else f), 0, 0, 1, 360 * k / n) for k in range(n))
def shaker(x, y, s=1): return g(P('M-50,60 L-50,-30 Q-50,-70 0,-70 Q50,-70 50,-30 L50,60Z', '#e8f4fa') + R(-52, -100, 104, 40, STEEL, 12) + ''.join(dot(dx, -80, 4, INK) for dx in (-24, 0, 24)) + ''.join(dot(dx, dy, 4, WHITE) for dx, dy in ((-20, 0), (10, 20), (20, -10), (-10, 35))), x, y, s)
put('salt_pile', U, 'g1/0/1', table(430) + shadow(400, 455, 280) + shaker(260, 430, 2.0) + pile(560, 435, 250, 80, '#fffdf8', True, '#d8d2c2', 30), '#fff6e0')
put('strong_tea', U, 'g1/0/2', table(470) + shadow(400, 490, 240) + cup(380, 400, 1.4, '#6b2a12') + steam(340, 260, 3, 40) + ''.join(g(el(0, 0, 22, 9, '#4a7a2a') + L(-16, 0, 16, 0, 2, '#a0c870'), x, y, 1, r) for x, y, r in ((610, 500, 20), (650, 520, -30), (580, 530, 60))), '#fff6e0')
put('iron_kadai', U, 'g1/0/6', table(500) + shadow(400, 520, 300) + g(P('M-210,-30 Q-210,100 0,120 Q210,100 210,-30Z', '#3a3f4a') + el(0, -30, 210, 38, '#2a2e38') + el(0, -26, 190, 30, '#d2452b') + ''.join(circ(x, y, r, c) for x, y, r, c in ((-60, -30, 14, '#8a2a18'), (40, -22, 18, '#f6c744'), (90, -30, 12, DGREEN), (-110, -22, 16, '#f6c744'))) + R(-256, -50, 46, 22, '#2a2e38', 10) + R(210, -50, 46, 22, '#2a2e38', 10) + Q('M-140,40 Q-100,90 -30,100', 8, '#ffffff33'), 400, 330) + steam(330, 190, 3, 50), '#fff6e0')
put('thali_plate', U, 'g1/0/7', circ(400, 300, 260, '#c9ced8') + circ(400, 300, 235, '#f4efe0') + g(bowl(0, 0, 120, 70, '#d9a45a') + el(0, 0, 60, 10, '#e8b830'), 330, 170, 1) + g(pile(0, 0, 150, 40, '#4a9a3a', False), 480, 200)
    + ''.join(g(el(0, 0, 50, 24, '#f28c28') + L(-44, 0, 44, 0, 2, '#ffffff'), 300 + k * 40, 380 - k * 6, 1, -20 + k * 15) for k in range(3)) + g(P('M-60,0 Q-20,-50 60,-20 Q40,30 -60,0Z', '#f6c744'), 520, 380, 1, 10) + circ(400, 300, 30, '#e8d8a8') + ''.join(circ(x, y, 22, '#d7372b') for x, y in ((420, 320), (445, 345))), '#fff6e0')
put('sprouts', U, 'g1/0/12', table(450) + shadow(400, 480, 250) + bowl(400, 320, 380, 160, '#7a9ec2') + ''.join(g(el(0, 0, 18, 12, '#9ac85a') + Q('M14,4 Q34,14 40,36', 4, '#fffdf3'), 280 + (i * 53) % 240, 310 - (i * 19) % 24, 1, (i * 47) % 90 - 45) for i in range(16)), '#fff6e0')
put('smoggy_city', U, 'g1/0/15', R(0, 0, 800, 600, '#c8bba0', 0) + circ(620, 130, 55, '#e8d9a8') + ''.join(R(x, 600 - h_, w_, h_, c, 4) for x, w_, h_, c in ((40, 100, 300, '#6a6a78'), (160, 80, 380, '#585866'), (260, 110, 250, '#76768a'), (390, 90, 330, '#5a5a6a'), (500, 70, 420, '#6a6a78'), (590, 120, 280, '#585866'), (720, 80, 340, '#76768a')))
    + R(460, 160, 26, 250, '#8a6a58', 4) + ''.join(el(473 + k * 20, 130 - k * 38, 50 + k * 16, 26 + k * 6, '#8a8078', k * 5).replace('<ellipse class="o"', '<ellipse style="stroke:none"') for k in range(4)) + ''.join(R(x, y, 14, 18, '#e8d9a8', 2) for x in range(60, 700, 62) for y in (420, 480, 540)) + '<rect width="800" height="600" fill="#b8a888" opacity=".35"/>', '#c8bba0')
put('less_salt', U, 'g1/0/18', table(480) + shadow(400, 505, 260) + g(P('M-170,-20 Q-170,110 0,120 Q170,110 170,-20Z', '#c97a3a') + el(0, -20, 170, 30, '#f2b64a') + R(-196, -34, 30, 20, '#7a4a2a', 8) + R(166, -34, 30, 20, '#7a4a2a', 8), 400, 360) + steam(350, 270, 3, 50)
    + g(spoon(0, 0, 0, STEEL, 1.1), 300, 140, 1, -20) + ''.join(dot(x, y, 5, WHITE) for x, y in ((250, 160), (275, 168), (262, 148))) + ''.join(dot(x, y, 4, '#d8d2c2') for x, y in ((290, 215), (300, 250))), '#fff6e0')
put('white_rice', U, 'g1/0/21', table(450) + shadow(400, 480, 250) + bowl(400, 310, 400, 190, '#e8b84a') + el(400, 312, 200, 44, WHITE) + P('M220,312 Q290,190 400,175 Q510,190 580,312 Q400,350 220,312Z', '#fffdf5') + ''.join(g(el(0, 0, 14, 5, '#e6dfcc'), 280 + (i * 61) % 240, 250 + (i * 31) % 50, 1, (i * 53) % 180) for i in range(26)), '#fff6e0')
put('night_phone', U, 'g1/0/10', R(0, 0, 800, 600, '#1f2440', 0) + ''.join(dot((k * 173) % 800, (k * 97) % 330, 1.5 + k % 2, '#fff') for k in range(30)) + P('M650,60 a60,60 0 1,0 40,100 a45,45 0 1,1 -40,-100Z', '#f6e8a8')
    + R(250, 60, 300, 500, '#2a2f4a', 40) + R(270, 100, 260, 420, '#6fb8f0', 14) + circ(400, 540, 12, '#1f2440') + ''.join(R(300, 130 + k * 70, 200, 44, '#ffffff88', 10) for k in range(5)) + ''.join(L(x, y1, x, y2, 5, '#8ac8ff55') for x, y1, y2 in ((330, 70, 20), (400, 70, 10), (470, 70, 20))), '#1f2440')


U = 'sci.health.sleep.L5'
put('hibiscus', U, 'g1/0/0', g(petals(5, -100, 62, 100, '#e8293b', '#d81e32') + circ(0, 0, 26, '#8a1020') + Q('M0,0 Q50,-60 90,-150', 18, INK) + Q('M0,0 Q50,-60 90,-150', 9, '#f4a6b8') + ''.join(circ(90 + dx, -150 + dy, 9, '#f6c744') for dx, dy in ((0, 0), (14, 6), (-12, 10), (4, -14))), 400, 330, 1.25) + leafpair(160, 530, 80, 34, -20, '#3f8a3a') + leafpair(660, 520, 80, 34, 20, '#3f8a3a'), '#fff6e0')
put('parijat', U, 'g1/0/1', R(0, 0, 800, 600, '#1f2440', 0) + ''.join(dot((k * 173) % 800, (k * 97) % 600, 1.5 + k % 2, '#fff') for k in range(30)) + P('M90,60 a50,50 0 1,0 35,85 a38,38 0 1,1 -35,-85Z', '#f6e8a8')
    + g(petals(6, -105, 36, 90, WHITE) + circ(0, 0, 38, '#f28c28'), 400, 320, 1.2) + g(petals(6, -50, 20, 50, WHITE) + circ(0, 0, 20, '#f28c28'), 640, 450, 1) + leafpair(200, 480, 80, 30, -20, '#2f6a3a'), '#1f2440')
put('touch_me_not', U, 'g1/0/2', Q('M400,560 Q380,400 400,260', 12, '#7a5a3a') + ''.join(g(Q('M0,0 L0,-180', 6, '#6a8a3a') + ''.join(el(dx, -28 * k, 26, 9, '#5fae4a', 0) for k in range(1, 7) for dx in (-26, 26)), 400, 270, 1, a) for a in (-60, -25, 25, 60))
    + g(Q('M0,0 L0,-120', 6, '#6a8a3a') + ''.join(el(dx * .3, -22 * k, 6, 20, '#5fae4a', 0) for k in range(1, 6) for dx in (-26, 26)), 400, 500, 1, 150) + g(circ(0, 0, 40, '#e86aa8') + ''.join(Q(f'M0,0 L{44*math.cos(a):.0f},{44*math.sin(a):.0f}', 3, '#f4a6d0') for a in [i * .5 for i in range(13)]), 560, 150), '#fff6e0')
put('tamarind', U, 'g1/0/3', g(compound(500, 14, '#6aae3a', 24, 9), 330, 570, 1, 0) + g(compound(420, 12, '#5fa23a', 22, 8), 560, 560, 1, 20)
    + ''.join(g(P('M0,0 Q40,-10 60,40 Q70,90 40,130 Q50,70 20,30Q10,10 0,0Z', '#a8744a'), x, y, 1, r) for x, y, r in ((270, 90, 10), (330, 110, -10), (610, 130, 15))), '#fff6e0')
def mosq(aedes=True, rot=0, x=400, y=300, s=1.5):
    body = '#2a2a38' if aedes else '#8a6a4a'
    b = ''
    for k in range(3):
        b += Q(f'M{-10+k*18},20 L{-60+k*40},{90+k*6} L{-90+k*52},{150}', 6)
        if aedes: b += Q(f'M{-60+k*40-6},{90+k*6-2} l12,4 M{-90+k*52-8},{150-6} l16,6', 7, WHITE)
    b += el(-90, 0, 110, 30, '#dbeaf4', -12, 'style="opacity:.9"') + el(-70, -10, 100, 24, '#c8dcea', -25, 'style="opacity:.9"')
    b += el(-40, 6, 70, 22, body) + circ(40, 0, 18, body) + circ(30, 8, 18, body) + el(-8, 0, 28, 24, body) + L(52, 6, 120, 30, 5, INK)
    if aedes: b += ''.join(L(-70 + k * 28, -16, -70 + k * 28, 28, 6, WHITE) for k in range(3)) + Q('M0,-20 Q14,-6 14,18', 4, WHITE)
    return g(b, x, y, s, rot)
put('mosquito_dengue', U, 'g1/0/7', mosq(True), '#fff6e0')
put('mosquito_malaria', U, 'g1/0/8', R(0, 450, 800, 150, '#e8b890', 0) + L(0, 450, 800, 450, 4) + mosq(False, -32, 380, 330, 1.5), '#fff6e0')
put('plankton', U, 'g1/0/9', R(0, 0, 800, 600, '#2a6ab0', 0) + ''.join(Q(f'M{x},{y} q30,-12 60,0 t60,0', 4, '#ffffff44') for x, y in ((60, 80), (460, 110))) + g(el(0, 0, 36, 70, '#f4b8a0') + Q('M-14,-60 L-50,-110 M14,-60 L50,-110', 4) + Q('M-20,70 L-30,130 M20,70 L30,130', 4) + dot(-8, -30, 4) + dot(8, -30, 4), 220, 340, 1.2, 25)
    + g(circ(0, 0, 70, '#9ae8a0') + ''.join(circ(70 * .6 * math.cos(a), 70 * .6 * math.sin(a), 8, '#4aae6a') for a in [i * 1.05 for i in range(6)]) + circ(0, 0, 22, '#4aae6a'), 520, 380) + g(circ(0, 0, 50, '#f6c744') + Q('M0,50 Q-30,110 10,150', 6) + L(-50, 0, 50, 0, 3), 400, 160, 1, 20) + g(circ(0, 0, 30, '#f2a6c0') + ''.join(Q(f'M{30*math.cos(a):.0f},{30*math.sin(a):.0f} l{26*math.cos(a):.0f},{26*math.sin(a):.0f}', 4) for a in [i * .8 for i in range(8)]), 640, 190), '#2a6ab0')
def mothw(cx, cy, s, c='#e8dcc0', ac='#b8a07a'):
    b = el(cx - 60 * s, cy - 15 * s, 70 * s, 42 * s, c, -20) + el(cx + 60 * s, cy - 15 * s, 70 * s, 42 * s, c, 20) + el(cx - 40 * s, cy + 38 * s, 46 * s, 30 * s, c, 25) + el(cx + 40 * s, cy + 38 * s, 46 * s, 30 * s, c, -25)
    b += el(cx, cy + 8 * s, 16 * s, 58 * s, ac) + circ(cx, cy - 52 * s, 14 * s, ac)
    return b + ''.join(line([(cx + sg * 6 * s, cy - 62 * s), (cx + sg * 36 * s, cy - 112 * s)], 4) for sg in (-1, 1))
put('moth_lamp', U, 'g1/0/13', R(0, 0, 800, 600, '#1f2440', 0) + R(570, 150, 28, 450, '#4a4d57', 6) + R(380, 150, 220, 22, '#4a4d57', 8) + P('M300,172 L460,172 L440,230 L320,230Z', '#8f8f98') + circ(380, 262, 46, '#fff3b0') + circ(380, 262, 80, '#fff3b044').replace('class="o"', 'class="o" style="stroke:none"')
    + mothw(230, 330, 1.2) + g(mothw(0, 0, .6), 480, 420, 1, 30), '#1f2440')


# ---------- habitats: adaptations ----------
U = 'sci.habitats.adaptations.L5'
def conifer(x, y, s=1):
    b = R(-14, 0, 28, 120, '#7a5230', 4)
    for k, (w_, yy) in enumerate(((150, 90), (125, 40), (100, -10), (72, -55), (45, -95))):
        b += P(f'M0,{yy-50} Q{w_*.5},{yy} {w_},{yy+75} Q0,{yy+50} {-w_},{yy+75} Q{-w_*.5},{yy} 0,{yy-50}Z', '#2f6a3a')
        b += P(f'M0,{yy-50} Q{w_*.3},{yy-15} {w_*.6},{yy+8} Q{w_*.3},{yy} 0,{yy-6} Q{-w_*.3},{yy} {-w_*.6},{yy+8} Q{-w_*.3},{yy-15} 0,{yy-50}Z', WHITE)
    return g(b, x, y, s)
put('deodar_snow', U, 'g1/0/6', R(0, 0, 800, 600, '#bfe3f5', 0) + P('M0,420 L180,230 L300,340 L470,150 L640,330 L800,240 L800,600 L0,600Z', '#e8eef2') + P('M0,500 Q200,440 400,480 Q600,440 800,490 L800,600 L0,600Z', WHITE) + conifer(250, 260, 1.5) + conifer(560, 330, 1.1)
    + ''.join(circ(x, y, r, WHITE) for x, y, r in ((130, 400, 12), (155, 430, 9), (380, 440, 10), (700, 470, 11))), '#bfe3f5')
put('lotus', U, 'g1/0/9', R(0, 0, 800, 600, '#cfe8f2', 0) + R(0, 330, 800, 270, '#6fb8d8', 0) + R(0, 500, 800, 100, '#8a6a42', 0) + L(0, 330, 800, 330, 4) + Q('M330,330 Q320,420 330,520', 22, INK) + Q('M330,330 Q320,420 330,520', 12, '#6fae4a') + el(330, 330, 190, 40, '#5fae4a') + el(330, 326, 170, 30, '#6fc24a', 0, 'style="stroke-width:2"')
    + Q('M520,300 Q530,230 520,170', 22, INK) + Q('M520,300 Q530,230 520,170', 12, '#6fae4a') + g(petals(7, -50, 24, 52, '#f4a6c8', '#f8bcd8'), 520, 170, 1) + circ(520, 170, 16, '#f6c744')
    + circ(700, 160, 90, '#c9ced8') + circ(700, 160, 82, '#6fae4a') + circ(700, 160, 48, '#e8f0c8') + ''.join(circ(700 + 28 * math.cos(a), 160 + 28 * math.sin(a), 8, '#cfe8f2') for a in [i * 1.047 for i in range(6)]) + circ(700, 160, 7, '#cfe8f2'), '#cfe8f2')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')

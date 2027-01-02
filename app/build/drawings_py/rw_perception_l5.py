"""Drawings for sci.senses.perception.L5: python3 rw_perception_l5.py <out folder>"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, arrow, g
from l45_h4 import rect, path, thin, dashed, sc, brain, sun, mango, coin, tube
from l5_two_strands import big, TEAL
out = {}
SKIN, SKIN2, WOOD, BLUE, RED, GRN, YEL = '#a9714b', '#8d5a3b', '#d9b27c', '#4aa3df', '#d9482b', '#5fae4a', '#f2c14e'
TABLE = rect(-10, 470, 820, 140, '#e6cfa3', 0)
def put(k, b): out[k] = wrap(b)
def L(x, y, s, size=25, col=INK, a='middle'):
    return ''.join(big(x, y + i * (size + 6), t, size, col, a) for i, t in enumerate(s.split('|')))
def card(x, y, w, h, f='#fffdf5'): return rect(x, y, w, h, f, 10)
def bubble(x, y, rx, ry, tail=()): return el(x, y, rx, ry, '#fffdf5') + ''.join(circ(a, b, r, '#fffdf5') for a, b, r in tail)
def eye(x, y, s=1): return sc(path('M-70,0 Q0,-62 70,0 Q0,62 -70,0Z', '#fffdf5') + circ(0, 0, 27, '#6b4a2f') + dot(0, 0, 12) + dot(7, -8, 5, '#fff'), x, y, s)
def eyeside(x, y, r=60):  # looks to the right, retina on the left
    return circ(x, y, r, '#fffdf5') + path(f'M{x-r*.55},{y-r*.72} A{r*.92},{r*.92} 0 0 0 {x-r*.55},{y+r*.72}', 'none', 8, '#e0705a') + el(x + r * .78, y, r * .16, r * .4, '#bfe3f2')
def pulses(x0, x1, y, n=3):
    b = tube(f'M{x0},{y} L{x1},{y}', 16, '#f2dd9a'); st = (x1 - x0) / (n + 1)
    for i in range(1, n + 1):
        x = x0 + st * i; b += path(f'M{x-14},{y} L{x-5},{y} L{x},{y-20} L{x+6},{y+14} L{x+9},{y} L{x+16},{y}', 'none', 4, RED)
    return b
def person(x, y, s=1, shirt='#d98032', shut=False, hair='short', mouth='flat', look=0, skin=SKIN):
    b = ''
    if hair == 'long': b += path('M-62,-10 Q-70,70 -48,92 L48,92 Q70,70 62,-10Z', '#2a2030')
    b += path('M-95,190 Q-95,100 -30,92 L30,92 Q95,100 95,190Z', shirt) + rect(-18, 62, 36, 40, skin, 8)
    b += circ(-58, 8, 11, skin) + circ(58, 8, 11, skin) + el(0, 0, 56, 66, skin)
    b += path('M-60,-4 Q-66,-78 0,-80 Q66,-78 60,-4 Q44,-40 0,-44 Q-44,-40 -60,-4Z', '#2a2030')
    for e in (-22, 22): b += path(f'M{e-11},2 Q{e},12 {e+11},2', 'none', 4) if shut else el(e, 2, 9, 7, '#fff') + dot(e + look, 3, 5)
    b += path('M-3,10 Q6,24 -4,26', 'none', 3) + (path('M-14,42 Q0,50 14,42', 'none', 4) if mouth == 'flat' else el(0, 44, 11, 9, '#7a2a2a'))
    return sc(b, x, y, s)
def arm(d, skin=SKIN, w=26): 
    p = d.replace(',', ' ').replace('L', ' ').split(); return tube(d, w, skin) + circ(float(p[-2]), float(p[-1]), w * .72, skin)
def sbox(x, y, w=80, h=70): return rect(x, y, w, h, '#c9ccd6', 8) + rect(x - 5, y - 12, w + 10, 20, '#aeb3c2', 6)
def bbox(x, y, w=200, h=150): return rect(x, y, w, h, '#bfe0f2', 10) + rect(x - 7, y - 16, w + 14, 26, '#6fb3d9', 8)
def scale(x, y, t, w=200): return rect(x - w / 2, y, w, 18, '#dfe3ea', 6) + path(f'M{x-w*.36},{y+18} L{x+w*.36},{y+18} L{x+w*.45},{y+86} L{x-w*.45},{y+86}Z', '#5b6078') + rect(x - 58, y + 30, 116, 42, '#d8f0d0', 6) + L(x, y + 61, t, 28)
def pencil(x1, y1, x2, y2, w=16):
    dx, dy = x2 - x1, y2 - y1; l = math.hypot(dx, dy); ux, uy = dx / l, dy / l; nx, ny = -uy * w / 2, ux * w / 2; tx, ty = x2 - ux * 26, y2 - uy * 26
    return poly([(x1 + nx, y1 + ny), (tx + nx, ty + ny), (tx - nx, ty - ny), (x1 - nx, y1 - ny)], '#f2c14e') + poly([(tx + nx, ty + ny), (x2, y2), (tx - nx, ty - ny)], '#f3dfc0') + dot(x2 - ux * 3, y2 - uy * 3, 4)
def ruler(x, y, w, h=44): return rect(x, y, w, h, '#f6e08a', 4) + ''.join(thin(x + 12 + i * 12, y, x + 12 + i * 12, y + (18 if i % 5 == 0 else 10), INK, 2) for i in range(int((w - 20) / 12) + 1))
def glass(x, y, w=150, h=230, lev=.75):
    wy = y + h * (1 - lev); k = 14 * (1 - lev)
    return f'<polygon points="{x+k},{wy} {x+w-k},{wy} {x+w-14},{y+h} {x+14},{y+h}" fill="#a9d8ee" opacity=".7"/>' + thin(x + k, wy, x + w - k, wy, '#3d7fa6', 4) + path(f'M{x},{y} L{x+14},{y+h} L{x+w-14},{y+h} L{x+w},{y}', 'none', 5)
def hand(x, y, s=1, f=SKIN, flip=1):
    b = rect(-30, -10, 60, 66, f, 18) + ''.join(rect(-30 + i * 15.5, -62 + [8, 0, 3, 14][i], 14, 62, f, 7) for i in range(4)) + f'<g transform="rotate(-48 30 30)">{rect(26, 12, 46, 16, f, 8)}</g>' + rect(-22, 50, 44, 40, f, 6)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'
def ear(x, y, s=1): return sc(path('M-10,62 Q-44,40 -46,-10 Q-44,-66 6,-66 Q52,-62 48,-14 Q44,14 22,24 Q16,58 -10,62Z', SKIN) + path('M-22,-10 Q-20,-42 6,-42 Q30,-40 26,-14 Q20,4 4,8 Q-4,16 2,28', 'none', 4), x, y, s)
def grad(i, top): a, b = ('#3a3d52', '#fdfcf6') if top else ('#fdfcf6', '#3a3d52'); return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
DEF = f'<defs>{grad("gt", 1)}{grad("gb", 0)}</defs>'
def sh(x, y, r, k): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{k})" stroke="#8c8fa0" stroke-width="1.5"/>'
def sheet(x, y, w=300, h=360, shade=True, label=True):
    b = card(x, y, w, h); r = w * .125
    if label: b += L(x + w / 2, y + 36, 'TOP', 25)
    for i in range(3):
        for j, k in enumerate(('gt', 'gb')):
            cx, cy = x + w * (.2 + .3 * i), y + h * (.38 + .36 * j)
            b += sh(cx, cy, r, k) if shade else f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8c8fa0" stroke-width="2.5" stroke-dasharray="5 6"/>'
    return b
def bag(x, y, w=170, h=210, open_=False, box=None):
    t = 34 if open_ else 0; b = path(f'M{x+w*.3},{y} Q{x+w*.32},{y-90} {x+w*.5},{y-90} Q{x+w*.68},{y-90} {x+w*.7},{y}', 'none', 9, '#9a6a35')
    if open_: b += el(x + w / 2, y, w / 2, t / 1.3, '#7d5a30')
    if box: b += box
    return b + path(f'M{x},{y} ' + (f'Q{x+w/2},{y+t*1.5} {x+w},{y}' if open_ else f'L{x+w},{y}') + f' L{x+w-8},{y+h} L{x+8},{y+h}Z', '#e0ad5c') + ('' if open_ else rect(x - 3, y, w + 6, 30, '#c98f3e', 6))
def table(x, y, cw, rh, heads, rows, rw=150):
    b = card(x, y, rw + cw * len(heads), rh * (len(rows) + 1))
    for i, t in enumerate(heads): b += thin(x + rw + cw * i, y, x + rw + cw * i, y + rh * (len(rows) + 1)) + L(x + rw + cw * (i + .5), y + rh / 2 + (8 if '|' not in t else -6), t, 23)
    for j, t in enumerate(rows): b += thin(x, y + rh * (j + 1), x + rw + cw * len(heads), y + rh * (j + 1)) + L(x + 14, y + rh * (j + 1.5) + 8, t, 23, a='start')
    return b
def cap(s, y=572): return L(400, y, s, 26)
def head(s): return L(400, 50, s, 29)
# ---------------- cards
b = head('Three senses, the same kind of pulses') + sc(brain('#f2dd9a'), 640, 290, .85)
for y, d, t in ((150, eye(90, 150, .95), 'eye: light'), (305, ear(90, 305, .8), 'ear: sound'), (460, hand(90, 452, .75), 'finger: touch')):
    b += pulses(180, 500, y) + d + L(340, y + 52, t, 25)
put('expl.0', b + L(735, 430, 'brain') + cap('Not to scale. The red zigzags are the pulses.'))
b = head('From pulses to a mango') + mango(80, 250, 1.1) + L(80, 360, 'a mango') + line([(135, 250), (175, 250)]) + arrow(135, 250, 178, 250) + eye(245, 250, .85) + L(245, 330, 'eye') + pulses(310, 430, 250, 2) + L(370, 305, 'pulses') + sc(brain('#f2dd9a'), 560, 290, .7) + L(640, 425, 'brain')
put('expl.1', b + bubble(680, 130, 100, 62, ((632, 195, 10), (616, 212, 6))) + mango(680, 138, .7) + L(480, 140, 'best guess:', 27, RED) + cap('Only pulses go in. The mango is worked out.'))
b = ''
for x, t, c in ((30, 'Sensing', '#dff0f7'), (410, 'Perceiving', '#fdeccb')): b += rect(x, 70, 360, 430, c, 16) + L(x + 180, 118, t, 31)
b += path('M70,300 Q90,250 130,240 L150,170 L215,170 L215,250 Q290,290 330,300 Q345,335 310,340 L90,340 Q62,332 70,300Z', SKIN) + rect(50, 345, 320, 22, '#9fc6dd', 2) + ''.join(dot(110 + i * 45, 328, 7, YEL) for i in range(5)) + L(210, 410, 'Cells in the sole|react to cold.|Pulses go off.')
b += person(510, 315, .68, '#4a8f8a') + bubble(655, 205, 108, 58, ((590, 262, 10), (572, 282, 6))) + L(655, 198, 'The floor|is cold!', 26) + L(590, 484, 'You feel a cold floor.')
put('expl.1.0', b + cap('The yellow dots are the sensors.'))
b = head('Two plates, one picture on the retina')
for y, d, t in ((180, f'<g transform="rotate(0 130 180)">{el(130, 180, 95, 42, "#8fc4dd")}{el(130, 180, 62, 26, "#cfe7f0")}</g>', 'a round plate,|tilted'), (400, el(130, 400, 95, 42, '#e9a56b') + el(130, 400, 62, 26, '#f6d6b5'), 'an oval plate,|seen straight on')):
    b += d + L(130, y + 74, t) + arrow(245, y, 430, 285 + (-22 if y < 300 else 22))
b += rect(450, 190, 300, 200, '#f7d3c9', 20) + el(600, 290, 95, 42, '#7a7f92') + L(600, 430, 'the picture on|the retina: an oval')
put('expl.2.0', b + cap('From the picture alone you can\'t tell which plate it is.', 560))
b = DEF
for x, k, t, t2, c in ((25, 'gt', 'As drawn', 'hollows', BLUE), (415, 'gb', 'Turned upside down', 'domes?', RED)):
    b += L(x + 180, 55, t, 29) + sun(x + 180, 115, 20) + rect(x, 175, 360, 260, '#c3c7d6', 18) + ''.join(sh(x + 70 + i * 110, 240 + j * 130, 44, k) for i in range(3) for j in range(2)) + L(x + 180, 485, t2, 32, c)
put('expl.3', b + cap('The same drawing both times. The Sun is above.', 550))
b = head('Light from above') + DEF
for x, k, t, gr in ((60, 'hollow', 'a hollow', 'gt'), (430, 'bump', 'a bump', 'gb')):
    b += sun(x + 155, 110, 22)
    for i in (55, 155, 255): b += arrow(x + i, 150, x + i, 200)
    if k == 'hollow': b += path(f'M{x},240 L{x+60},240 A95,80 0 0 0 {x+250},240 L{x+310},240 L{x+310},350 L{x},350Z', '#c9b08a')
    else: b += path(f'M{x},300 L{x+60},300 A95,80 0 0 1 {x+250},300 L{x+310},300 L{x+310},350 L{x},350Z', '#c9b08a')
    b += L(x + 155, 384, t + ', cut open') + sh(x + 90, 465, 55, gr) + L(x + 160, 448, 'dark at|the top' if k == 'hollow' else 'dark at|the bottom', 25, a='start')
put('expl.3.0', b + cap('Below: how each looks on a wall, lit from above.'))
b = head('The scale says: the same') + TABLE + sbox(165, 280, 90, 80) + scale(210, 360, '400 g', 220) + bbox(460, 200, 240, 160) + scale(580, 360, '400 g', 260)
put('expl.4', b + L(210, 500, 'small box') + L(580, 500, 'big box') + cap('What do your hands say?'))
b = head('Expected weight and real weight') + thin(90, 470, 740, 470, INK, 4)
for x, e, t, r in ((140, 250, 'small box', 'heavier than|expected'), (470, 400, 'big box', 'lighter than|expected')):
    hh = e * .68; b += f'<rect x="{x}" y="{470-hh}" width="90" height="{hh}" fill="#fff" stroke="{INK}" stroke-width="4" stroke-dasharray="9 7"/>' if False else ''
for x, e, t, r in ((140, 280, 'small box', 'heavier than|expected'), (480, 520, 'big box', 'lighter than|expected')):
    h1, h2 = e * .5, 200
    b += f'<rect x="{x}" y="{470-h1}" width="85" height="{h1}" fill="#fffdf5" stroke="{INK}" stroke-width="4" stroke-dasharray="9 7"/>' + rect(x + 100, 270, 85, 200, '#e88a4a', 2) + L(x + 42, 440, f'{e} g', 23) + L(x + 142, 440, '400 g', 23) + L(x + 92, 505, t, 27) + L(x + 92, 130, r, 27, RED)
b += f'<rect x="130" y="545" width="34" height="26" fill="#fffdf5" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' + L(178, 568, 'expected', 25, a='start') + rect(400, 545, 34, 26, '#e88a4a', 2) + L(448, 568, 'real weight', 25, a='start')
put('expl.4.0', b)
b = head('A cough in place of one sound') + rect(40, 90, 720, 150, '#dff0f7', 14) + L(64, 124, 'What the loudspeaker plays:', 25, a='start') + L(95, 196, 'The cow eats the', 34, a='start') + poly([(430 + 46 * math.cos(a * math.pi / 8) * (1 if a % 2 else .72), 186 + 42 * math.sin(a * math.pi / 8) * (1 if a % 2 else .72)) for a in range(16)], YEL) + L(430, 194, 'cough', 23) + L(485, 196, 'rass.', 34, a='start')
b += arrow(400, 250, 400, 300) + rect(40, 310, 720, 180, '#fdeccb', 14) + L(64, 344, 'What the listener hears:', 25, a='start') + L(95, 420, 'The cow eats the grass.', 34, a='start') + L(95, 468, '(and a cough, somewhere)', 25, a='start')
put('expl.5', b + cap('The missing g is filled in by the brain.', 548))
def coil(x, y, c): return ''.join(el(x, y - i * 13, 78 - i * 10, 30 - i * 4, 'none').replace('fill="none"', f'fill="none" style="stroke:{INK};stroke-width:17"') + el(x, y - i * 13, 78 - i * 10, 30 - i * 4, 'none').replace('fill="none"', f'fill="none" style="stroke:{c};stroke-width:11"') for i in range(4)) + tube(f'M{x+74},{y+8} Q{x+110},{y+28} {x+132},{y+4}', 11, c)
def snake(x, y, c='#fff6e0'): return f'<path d="M{x+132},{y+4} Q{x+150},{y-60} {x+112},{y-88} Q{x+86},{y-108} {x+62},{y-90}" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="4 9" stroke-linecap="round"/><ellipse cx="{x+46}" cy="{y-82}" rx="24" ry="14" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="4 8"/>'
b = rect(20, 80, 370, 400, '#4a4668', 14) + path('M100,478 L170,240 L250,240 L330,478Z', '#6a6080') + coil(185, 400, '#8a7c80') + snake(185, 400) + rect(410, 80, 370, 400, '#e8d3a0', 14) + path('M490,478 L560,240 L640,240 L720,478Z', '#d2b177') + coil(575, 400, '#d9a14a')
b += path('M700,150 L740,150 L752,200 L688,200Z', YEL) + path('M704,150 Q720,112 736,150', 'none', 4) + rect(684, 200, 72, 12, '#8a5a2b', 3) + L(205, 130, 'dusk', 30, '#fff6e0') + L(560, 130, 'with a lamp', 30)
put('expl.5.0', b + L(205, 520, 'weak signal:|the guess wins') + L(595, 520, 'strong signal:|a coil of rope') + head('One thing on the path'))
b = head('Signals go up, predictions come down') + path('M150,330 Q140,120 380,100 Q640,90 680,270 Q690,380 590,400 L470,410 Q440,470 400,470 Q350,470 350,410 Q180,430 150,330Z', '#f4b6c6') + eye(95, 480, .75) + L(95, 560, 'eye')
b += circ(390, 330, 34, TEAL) + L(262, 318, 'relay|station', 24) + el(590, 230, 62, 78, '#f6d98a') + L(590, 226, 'area for|seeing', 23)
b += arrow(150, 455, 345, 348) + L(292, 455, 'signal', 24, RED) + path('M425,345 Q500,345 540,300', 'none', 4) + arrow(532, 307, 545, 294) + L(520, 370, 'error', 24, RED) + path('M535,190 Q440,170 404,262', 'none', 15, '#3b5fa8') + poly([(378, 252), (424, 262), (394, 302)], '#3b5fa8') + L(390, 180, 'prediction', 25, '#3b5fa8')
put('expl.6', b + L(500, 515, 'The thick arrow stands for many|more nerve fibres. Not to scale.', 24))
b = head('The hum of a fan')
for y, t, c in ((170, 'predicted', '#3b5fa8'), (300, 'what comes', GRN), (430, 'error', RED)):
    b += L(30, y + 8, t, 25, c, 'start') + thin(190, y, 760, y, '#c9bfa6', 2)
def hum(x0, x1, y, c): return f'<polyline points="{" ".join(f"{x},{y+22*math.sin((x-x0)/7):.1f}" for x in range(x0, x1+1, 2))}" fill="none" stroke="{c}" stroke-width="4"/>'
b += hum(190, 640, 170, '#3b5fa8') + hum(190, 560, 300, GRN) + thin(560, 300, 760, 300, GRN, 5) + thin(190, 430, 560, 430, RED, 5) + path('M560,430 L580,370 L640,370 L665,430 L760,430', 'none', 6, RED) + dashed([(560, 100), (560, 480)]) + L(560, 92, 'the fan stops here', 25) + L(640, 352, 'big', 25, RED) + L(340, 470, 'no error, you don\'t notice', 25) + L(660, 470, 'you notice!', 25) + arrow(200, 515, 740, 515)
put('expl.6.0', b + L(470, 550, 'seconds going by', 25))
b = head('What do you hear?') + rect(40, 110, 260, 250, '#2f3350', 14) + person(170, 220, .78, '#7b9e57', mouth='open') + L(170, 400, 'In the film the|mouth says "ga"') + rect(355, 170, 100, 150, '#5b6078', 10) + circ(405, 265, 34, '#2f3350') + circ(405, 205, 15, '#2f3350') + L(405, 400, 'The sound|is "ba"') + person(600, 330, .85, '#d98032') + bubble(690, 165, 85, 52, ((640, 225, 10), (628, 246, 6))) + L(690, 176, '"da"', 36, RED) + arrow(470, 250, 540, 290)
put('expl.7', b + cap('Nobody said "da".', 555))
b = head('The rubber hand, seen from above') + rect(40, 90, 720, 400, '#e6cfa3', 14) + hand(200, 270, 1.15) + hand(480, 270, 1.15, '#f0c9a4') + rect(330, 110, 22, 340, '#5b6078', 4)
for x in (200, 480): b += pencil(x + 118, 130, x + 40, 205, 14).replace('#f3dfc0', '#5a4632')
put('expl.8', b + L(200, 415, 'own hand, hidden|behind the screen', 24) + L(520, 415, 'rubber hand,|in view', 24) + L(341, 520, 'screen') + L(660, 130, 'brush', 24) + L(372, 138, 'brush', 23, a='start') + cap('Both brushes stroke at the same moment.', 568))
b = head('The mirror box') + rect(80, 130, 640, 330, '#e6cfa3', 10) + poly([(385, 90), (415, 90), (415, 470), (385, 470)], '#9ec9dd') + hand(560, 290, 1.2, SKIN) + f'<g opacity=".55">{hand(240, 290, 1.2, SKIN, -1)}</g>'
put('expl.8.0', b + L(560, 440, 'the real hand') + L(240, 440, 'seen in the mirror') + L(400, 502, 'mirror') + cap('To the eyes there are two hands.', 555))
b = head('Two papers, the same grey')
for x, pc, bg, t, t2 in ((30, '#fdfcf6', '#55597a', 'white paper', 'in the shade'), (410, '#33353f', '#fbe7a0', 'black paper', 'in strong light')):
    b += rect(x, 80, 360, 250, bg, 14) + rect(x + 105, 120, 150, 170, '#8d8f99', 4)
    b += L(x + 180, 215, 'grey', 27, '#fff' if x > 99 else '#fff') + rect(x + 30, 350, 44, 44, pc, 4) + L(x + 90, 382, t, 26, a='start') + L(x + 180, 432, t2, 26) + arrow(x + 180, 448, 400 + (-40 if x < 99 else 40), 498)
b += sun(735, 120, 16)
put('expl.10.0', b + L(400, 530, 'The eye gets the same|amount of light from both.', 26))
b = head('Colour sensors differ')
for x, n, t in ((140, ['#4f8fe0', '#58b04a'], 'two kinds'), (400, ['#4f8fe0', '#58b04a', '#d9482b'], 'three kinds'), (660, ['#4f8fe0', '#58b04a', '#d9482b', '#e89a2c'], 'four kinds')):
    b += circ(x, 240, 105, '#fffdf5')
    for i in range(19):
        rr = 0 if i == 0 else 42 if i < 7 else 80; a = (i - 1) * 60 if i < 7 else (i - 7) * 30
        b += circ(x + rr * math.cos(math.radians(a)), 240 + rr * math.sin(math.radians(a)), 13, n[i % len(n)])
    b += L(x, 390, t, 28)
put('expl.11', b + L(140, 425, 'some people', 25) + L(400, 425, 'most people', 25) + L(660, 425, 'a few women', 25) + cap('Each dot is one cone. Each colour is one kind of cone.|(Real cones are not coloured and are far smaller.)', 500))
b = head('Where does the tongue touch?')
for x, back, t, t2 in ((30, 0, 'त', 'upper teeth'), (410, 1, 'ट', 'roof of the mouth')):
    b += path(f'M{x+330},90 L{x+120},90 Q{x+70},100 {x+70},170 L{x+30},225 L{x+62},240 L{x+58},275 L{x+92},285 L{x+92},330 L{x+60},340 L{x+75},380 Q{x+80},430 {x+150},430 L{x+330},430Z', SKIN)
    b += path(f'M{x+94},290 Q{x+150},226 {x+240},240 Q{x+290},260 {x+290},400 L{x+190},400 Q{x+120},395 {x+94},340Z', '#5a2530')
    tip = (x + 104, 306) if not back else (x + 150, 256)
    b += (path(f'M{x+270},400 Q{x+280},300 {x+210},312 Q{x+150},322 {tip[0]},{tip[1]} Q{x+120},362 {x+200},388Z', '#e8808a') if not back else path(f'M{x+270},400 Q{x+285},300 {x+220},322 Q{x+178},320 {tip[0]},{tip[1]} Q{x+128},340 {x+200},388Z', '#e8808a'))
    b += poly([(x + 94, 284), (x + 110, 276), (x + 104, 306)], '#fff') + poly([(x + 94, 344), (x + 112, 352), (x + 102, 326)], '#fff') + circ(tip[0], tip[1], 11, YEL) + L(x + 250, 195, t, 62, '#fff6e0') + L(x + 180, 474, t2, 26)
    b += L(x + 215, 362, 'tongue', 23)
put('expl.13', b + cap('The yellow dot shows where the tongue touches.|Heads cut open from the side.', 530))
b = head('Why two people can differ')
for x, t, c in ((20, 'bodies', '#dff0f7'), (280, 'past', '#e3f0d6'), (540, 'guess', '#fdeccb')): b += rect(x, 90, 240, 400, c, 14) + L(x + 120, 134, t, 31)
b += circ(140, 250, 70, '#fffdf5') + ''.join(circ(140 + 38 * math.cos(i * 1.047), 250 + 38 * math.sin(i * 1.047), 13, ['#4f8fe0', '#58b04a', RED][i % 3]) for i in range(6)) + L(140, 385, 'other sensors,|for example|other cones') + L(345, 265, 'त', 66) + L(455, 265, 'ट', 66) + L(400, 385, 'other things|met before') + path('M615,310 L640,180 L680,180 L705,310Z', '#9a9db0') + L(660, 262, '?', 44, '#fff') + L(660, 385, 'another guess|about the light')
put('expl.13.0', b)
b = head('Which line is longer?')
for y, s in ((130, 1), (205, -1)): b += thin(250, y, 550, y, INK, 6) + ''.join(thin(x, y, x + d * s * 30, y + e, INK, 6) for x, d in ((250, 1), (550, -1)) for e in (-26, 26))
b += dashed([(250, 92), (250, 240)], RED) + dashed([(550, 92), (550, 240)], RED)
b += path('M60,470 L60,400 Q70,290 190,285 Q310,290 320,400 L320,470Z', '#c79a55') + ''.join(path(f'M{80+i*12},{400-i*16} Q190,{285-60+i*40} {300-i*12},{400-i*16}', 'none', 2) for i in range(0)) + rect(100, 385, 180, 85, '#a87c48', 4) + rect(172, 420, 36, 50, '#3c2a20', 4) + L(190, 510, 'a Toda house,|curved') + rect(450, 285, 290, 185, '#efe6d2', 0) + rect(525, 325, 140, 95, '#fffdf5', 0) + ''.join(thin(*p) for p in ((450, 285, 525, 325), (740, 285, 665, 325), (450, 470, 525, 420), (740, 470, 665, 420))) + L(595, 510, 'a city room,|full of corners')
put('expl.14', b)
b = head('Can you see a square?') + rect(40, 80, 720, 430, '#efe2c6', 10)
for x, y, a in ((230, 160, 0), (570, 160, 90), (570, 430, 180), (230, 430, 270)):
    b += f'<g transform="translate({x} {y}) rotate({a})"><path d="M0,0 L62,0 A62,62 0 1 0 0,62Z" fill="{INK}"/></g>'
cat = el(0, 20, 78, 62, '#d98a3d') + tube('M60,58 Q118,70 100,10', 20, '#d98a3d') + poly([(-46, -52), (-40, -98), (-12, -70)], '#d98a3d') + poly([(46, -52), (40, -98), (12, -70)], '#d98a3d') + el(0, -42, 52, 42, '#e39a52') + dot(-18, -46, 6) + dot(18, -46, 6) + poly([(-6, -32), (6, -32), (0, -25)], '#7a2a2a') + ''.join(thin(s * 14, -27 + k * 7, s * 62, -34 + k * 14, INK, 2) for s in (-1, 1) for k in (0, 1)) + el(-26, 76, 20, 12, '#e39a52') + el(26, 76, 20, 12, '#e39a52')
put('expl.15', b + sc(cat, 400, 300, .95) + cap('Only four black shapes are on the floor.', 560))
b = head('Your hand goes where the ball will be') + rect(-10, 500, 820, 110, '#b9d58e', 0) + path('M90,330 Q330,20 590,290', 'none', 3, '#a59a80', 'stroke-dasharray="8 9"')
for t, f in ((0, .35), (.25, .5), (.5, 1)):
    x, y = (1 - t) ** 2 * 90 + 2 * t * (1 - t) * 330 + t * t * 590, (1 - t) ** 2 * 330 + 2 * t * (1 - t) * 20 + t * t * 290
    b += f'<g opacity="{f}">{circ(x, y, 24, RED)}</g>'
b += person(690, 330, .9, '#4a8f8a', look=-4) + arm('M625,440 Q585,400 604,322') + L(330, 128, 'the ball now') + L(500, 395, 'the hand is|already here') 
put('expl.16', b + cap('The dotted line is the way your brain expects.', 560))
b = head('Yellow without yellow light') + circ(230, 290, 190, '#15171f')
for i in range(5):
    for j in range(4):
        x, y = 105 + i * 64, 175 + j * 76
        if math.hypot(x + 18 - 230, y - 290) < 165: b += rect(x - 6, y - 26, 13, 52, '#ff4b3a', 4) + rect(x + 11, y - 26, 13, 52, '#4fd65a', 4) + rect(x + 28, y - 26, 13, 52, '#26305c', 4)
b += arrow(440, 290, 520, 290) + rect(545, 195, 190, 190, '#f5dd3c', 8) + L(230, 518, 'very close:|red and green lights are on', 25) + L(640, 430, 'from further|away: yellow', 25)
put('expl.17', b)
def gpen(x, y): return glass(x, y, 110, 150) + pencil(x + 90, y - 50, x + 65, y + 37, 13).replace('#f3dfc0', '#f2c14e').replace(f'<circle cx="', '<circle opacity="0" cx="') + poly([(x + 48, y + 39), (x + 61, y + 39), (x + 42, y + 138), (x + 29, y + 138)], '#dcae45')
b = head('Is the pencil bent?') + gpen(345, 125) + L(400, 305, 'It looks bent.', 26)
for x, t in ((20, 'another sense'), (280, 'another person'), (540, 'an instrument')): b += rect(x, 325, 240, 225, '#fffdf5', 14) + L(x + 120, 532, t, 26)
b += pencil(50, 455, 240, 455) + arm('M200,360 L150,436', SKIN, 20) + person(400, 395, .5, '#7b9e57', hair='long') + rect(310, 482, 180, 10, '#fffdf5', 0).replace('class="o"', '') + ruler(560, 440, 200, 42) + pencil(575, 425, 745, 425)
put('expl.18', b)
b = rect(0, 0, 800, 600, '#f0dcae', 0) + head('Someone said: "Silver!"') + sc(path('M-70,40 Q-80,-50 0,-62 Q80,-50 70,40 Q0,70 -70,40Z', '#e9eef2') + ''.join(path(f'M0,48 Q{k*16},0 {k*22},-52', 'none', 3) for k in (-2, -1, 0, 1, 2)), 400, 300, .95) + L(400, 392, 'It is a shell.', 26)
for x, y, t, q in ((25, 85, 'Nyaya', 'Go closer and|check. Then|you know.'), (515, 85, 'Mimamsa', 'Trust it until|something shows|it was wrong.'), (25, 400, 'Dignaga', 'You added the|word "silver"|from memory.'), (515, 400, 'Charvaka', 'Trust only what|you perceive|yourself.')): b += card(x, y, 260, 170) + L(x + 130, y + 36, t, 27, RED) + L(x + 130, y + 72, q, 24)
put('expl.19', b)
b = rect(0, 0, 800, 600, '#5a5580', 0) + rect(-10, 210, 820, 400, '#3f4a4a', 0) + path('M150,605 L330,210 L470,210 L650,605Z', '#77708c') + sc(coil(0, 0, '#a08c74') + snake(0, 0), 370, 440, 1.35)
put('expl.20', b + L(400, 90, 'A path at dusk', 31, '#fff6e0') + L(400, 560, 'Solid: the rope. Dotted: the snake that was seen.', 25, '#fff6e0'))
b = head('What you see, and what is behind it')
for x in (90, 470): b += rect(x, 85, 240, 390, '#2f3350', 26) + rect(x + 18, 115, 204, 320, '#eaf3f7', 6)
for i, c in enumerate((GRN, BLUE, '#e88a4a', '#9a6ac0', YEL, '#d9607a')): b += rect(128 + (i % 2) * 92, 140 + (i // 2) * 94, 70, 70, c, 16)
b += path('M140,160 L186,160 L186,186 L160,186 L150,196 L150,186 L140,186Z', '#fff', 3)
for x, y, w, h in ((500, 130, 80, 60), (602, 130, 70, 90), (500, 220, 60, 80), (590, 250, 86, 60), (510, 340, 150, 64)): b += rect(x, y, w, h, '#4b6a52', 3)
b += path('M580,160 L602,160 M540,190 L540,220 M560,260 L590,270 M635,220 L635,250 M630,310 L630,340 M530,300 L530,340', 'none', 4, '#d9a14a')
put('expl.21', b + L(210, 515, 'icons on the screen') + L(590, 515, 'chips and wires inside') + cap('Is the world like that too? Scientists disagree.', 568))
def tomato(x, y, c=RED, s=1): return sc(circ(0, 0, 36, c) + poly([(-16, -30), (0, -38), (16, -30), (4, -24), (0, -12), (-4, -24)], GRN), x, y, s)
b = head('Both can sort tomatoes') + rect(40, 110, 110, 70, '#5b6078', 8) + circ(95, 205, 24, '#2f3350') + L(95, 92, 'camera', 25) + rect(30, 330, 330, 24, '#5b6078', 10) + ''.join(tomato(80 + i * 78, 292, (RED, '#8fbf4a', RED, '#8fbf4a')[i]) for i in range(4)) + L(195, 400, 'red: left|green: right') + dashed([(395, 90), (395, 480)])
b += person(560, 350, .85, '#4a8f8a', hair='long', look=-4) + tomato(450, 420) + bubble(660, 160, 118, 72, ((618, 240, 11), (604, 262, 7))) + L(660, 150, 'the look|of red', 28, RED)
put('expl.22', b + cap('Why is there a look of red at all? Nobody knows yet.', 560))
# ---------------- intro
b = head('What do they tell you?') + hand(150, 290, 1.5) + eye(400, 270, 1.35) + ear(650, 270, 1.5) + L(150, 460, 'hand', 28) + L(400, 460, 'eye', 28) + L(650, 460, 'ear', 28)
put('intro', b + cap('And what does your brain add?', 545))
# ---------------- steps
def hanger(x, y, w=240): return path(f'M{x},{y-46} Q{x+22},{y-66} {x+4},{y-80} Q{x-16},{y-84} {x-18},{y-66}', 'none', 7, '#6a6f86') + path(f'M{x},{y-46} L{x-w/2},{y+20} L{x+w/2},{y+20}Z', 'none', 8, '#6a6f86')
b = sbox(65, 180, 70, 64) + scale(100, 244, '400 g', 170) + bbox(235, 130, 170, 114) + scale(320, 244, '400 g', 200) + L(210, 385, 'Weigh one box|at a time.') + dashed([(455, 90), (455, 520)]) + L(625, 50, 'No scale?', 28) + hanger(610, 190, 230) + thin(495, 210, 495, 300) + thin(725, 210, 725, 276) + sbox(465, 312, 60, 56) + bbox(664, 292, 122, 92) + L(625, 440, 'Add rice until|it hangs level.')
put('setup.e1.0', b + L(210, 50, 'Same number for both', 28))
TB = lambda y=120, rh=70: table(55, y, 130, rh, ['eyes open|1', 'eyes open|2', 'eyes shut|1', 'eyes shut|2'], ['person 1', 'person 2', 'person 3'], 170)
put('setup.e1.1', L(60, 62, 'My guess: ......................................', 28, a='start') + TB(110, 84) + pencil(640, 560, 520, 480) + L(300, 520, 'small, big or same?', 27))
def lifter(shut, op):
    b = rect(300, 430, 200, 24, '#a87c48', 4) + rect(310, 454, 18, 90, '#a87c48', 2) + rect(472, 454, 18, 90, '#a87c48', 2) + person(400, 190, 1.05, '#4a8f8a', shut=shut) + rect(330, 385, 140, 60, '#4a5d8a', 18)
    return b + arm('M320,330 Q250,330 190,262') + arm('M480,330 Q550,330 610,262')
bx1, bx2 = sbox(165, 318, 60, 60), bbox(532, 322, 156, 80)
put('setup.e1.2', head('Look at both boxes, then lift') + lifter(False, 1) + bag(100, 350, 180, 190, True, bx1) + bag(520, 350, 180, 190, True, bx2) + cap('The bags are open, so you can see the sizes.', 588))
put('setup.e1.3', head('Eyes shut, bags closed') + lifter(True, 0) + bag(100, 350, 180, 190) + bag(520, 350, 180, 190) + cap('The bags hang away from the legs.', 588))
put('setup.e1.4', TB(40, 84) + rect(70, 420, 310, 130, '#dff0f7', 12) + rect(420, 420, 310, 130, '#fdeccb', 12) + L(225, 460, 'eyes open|"small": .....', 27) + L(575, 460, 'eyes shut|"small": .....', 27))
put('setup.e2.0', DEF + sheet(60, 60, 380, 460) + coin(560, 140, 36) + L(560, 215, 'draw round a coin') + pencil(720, 420, 560, 330) + L(620, 470, 'shade from dark|to white') )
put('setup.e2.1', DEF + head('Dent, bump or flat?') + person(150, 250, .95, '#d98032') + sheet(500, 130, 240, 300) + TABLE.replace('470', '500') + arm('M830,560 Q790,470 728,418', SKIN2, 32) + cap('Hold the paper upright, across the table.', 575) + dashed([(215, 250), (480, 270)]))
put('setup.e2.2', DEF + head('TOP goes to the bottom') + sheet(50, 120, 270, 350, False) + path('M335,200 Q400,110 465,200', 'none', 7) + poly([(448, 190), (482, 190), (468, 222)], INK) + f'<g transform="rotate(180 615 295)">{sheet(480, 120, 270, 350, False)}</g>' + cap('The same paper, turned upside down.', 545))
put('setup.e2.3', DEF + head('TOP is at the side') + f'<g transform="rotate(90 400 300)">{sheet(260, 130, 280, 340, False)}</g>' + cap('What do the circles look like now?', 545))
b = head('Five cards, two lines on each')
for i, (p, q) in enumerate((('I saw a crow on the', 'the wall.'), ('My bag is under', 'the big table.'), ('She put salt in', 'in the dal.'), ('We went to a', 'a shop by bus.'), ('The dog sleeps', 'near the door.'))):
    x, y = (30 + (i % 2) * 380, 85 + (i // 2) * 150); b += card(x, y, 360, 130) + L(x + 180, y + 55, p + '|' + q, 28)
put('setup.a1.0', b + pencil(740, 420, 560, 480) + cap('On three of them a word is there twice.', 565))
b = person(180, 250, .95, '#d98032', hair='long', look=-4) + rect(285, 330, 56, 100, '#2f3350', 8) + rect(291, 340, 44, 78, '#9fd0e8', 4) + ''.join(path(f'M{350+i*18},{350-i*8} Q{366+i*18},380 {350+i*18},{410+i*8}', 'none', 4, BLUE) for i in range(3)) + person(660, 250, .95, '#7b9e57', mouth='open') + card(700, 380, 80, 60) + TABLE.replace('470', '440') + arrow(420, 500, 190, 500) + arrow(420, 500, 650, 500)
put('setup.a1.1', b + L(420, 545, 'about 3 metres', 28) + L(180, 90, 'listener', 28) + L(660, 90, 'speaker', 28) + L(390, 300, 'noise', 26, BLUE))
b = TABLE + glass(330, 200, 170, 270) + pencil(560, 60, 450, 190) + L(620, 110, 'pencil') + eye(130, 268, .9) + dashed([(205, 268), (325, 268)]) + L(130, 350, 'your eye, as high|as the water') + L(415, 515, 'three quarters full')
put('setup.a2.0', head('Look from the side') + b)
put('setup.a2.1', table(50, 70, 260, 90, ['what it showed', 'fooled too?'], ['touch', 'person', 'ruler'], 150) + pencil(70, 490, 290, 490) + ruler(330, 468, 260) + glass(640, 440, 80, 120))
b = head('Which check would you use?')
for x, t, d in ((30, 'How tall is|the far hill?', path('M50,290 L130,170 L180,230 L210,200 L255,290Z', '#8fae7a')), (285, 'Was there a knock|at the door?', rect(355, 150, 90, 145, '#a87c48', 4) + dot(430, 226, 7, YEL)), (540, 'Is the steel spoon|colder?', el(610, 180, 24, 34, '#cfd4de') + rect(604, 212, 12, 86, '#cfd4de', 4) + el(700, 180, 24, 34, WOOD) + rect(694, 212, 12, 86, WOOD, 4))): b += card(x, 95, 235, 300) + d + L(x + 118, 335, t, 24)
put('setup.a2.2', b + hand(120, 480, .7) + L(120, 575, 'sense', 24) + person(400, 460, .45, '#7b9e57') + L(400, 575, 'person', 24) + ruler(560, 480, 200) + L(660, 575, 'instrument', 24))
put('setup.a3.0', card(200, 60, 400, 430) + rect(290, 160, 220, 220, '#ff4f9a', 0) + dot(400, 270, 8) + thin(290, 410, 510, 410) + thin(290, 400, 290, 420) + thin(510, 400, 510, 420) + L(400, 448, '5 centimetres', 27) + cap('A bright square with a dot in the middle', 550))
b = L(200, 60, 'First', 30) + L(600, 60, 'Then', 30) + person(110, 260, .8, '#d98032', look=4) + card(240, 180, 130, 130) + rect(270, 210, 70, 70, '#ff4f9a', 0) + dot(305, 245, 5) + L(200, 470, 'Look at the dot|for 30 seconds.') + dashed([(400, 80), (400, 520)]) + person(500, 260, .8, '#d98032', look=4) + rect(615, 120, 165, 260, '#fff', 0) + L(697, 270, '?', 60) + L(600, 470, 'Look at a white wall|and blink.')
put('setup.a3.1', b)
b = person(360, 240, 1.25, '#d98032', shut=True, mouth='open') + arm('M270,470 Q215,380 342,282', SKIN, 30) + arm('M800,360 L640,300', SKIN2, 32) + tube('M640,300 L500,298', 8, '#cfd4de') + el(470, 298, 34, 14, '#cfd4de') + rect(456, 272, 26, 24, '#f6ecc0', 3) + L(160, 110, 'eyes shut,|nose pinched', 27) + L(640, 215, 'one small cube|on a spoon', 27)
put('setup.a4.1', b + cap('Sit down, and chew slowly.'))
def slip(x, y, t, w=220): return card(x, y, w, 70, '#fdeccb') + L(x + w / 2, y + 43, t, 25)
b = head('12 cards and three slips') + ''.join(card(140 + i * 5, 130 + i * 5, 210, 270) for i in range(6)) + L(270, 320, '?', 90) + L(270, 460, 'questions up')
put('setup.g1.0', b + slip(480, 130, 'another sense') + slip(480, 230, 'another person') + slip(480, 330, 'an instrument'))
b = person(150, 200, .9, '#7b9e57', hair='long', look=4) + person(650, 200, .9, '#d98032', look=-4) + TABLE.replace('470', '370') + card(215, 250, 110, 130) + L(270, 335, '?', 60) + arm('M140,370 Q170,390 212,350') + L(150, 60, 'Reader', 28) + L(650, 60, 'Answerer', 28) + slip(40, 470, 'another sense') + slip(290, 470, 'another person') + slip(540, 470, 'an instrument')
put('setup.g1.1', b + arm('M690,370 Q720,410 690,455'))
put('setup.g1.2', head('Count the points') + table(130, 100, 180, 76, ['name:', 'name:', 'name:'], ['', '', '', 'all'], 0 + 90) + pencil(660, 560, 540, 510))
def book(t, x=90, y=70, w=420, h=450): return rect(x, y, w, h, '#4a7fb5', 12) + card(x + 22, y + 12, w - 36, h - 24) + ''.join(circ(x + 12, y + 50 + i * 58, 7, '#fff') for i in range(int((h - 60) / 58))) + L(x + w / 2 + 6, y + 56, t, 29)
lines = lambda x, y, w, n, d=50: ''.join(thin(x, y + i * d, x + w, y + i * d, '#b9b2a0', 2) for i in range(n))
put('setup.p1.0', book('Day 1') + L(140, 190, 'printed:', 26, a='start') + lines(250, 195, 220, 1) + L(140, 290, 'I read:', 26, a='start') + lines(250, 295, 220, 1) + card(540, 130, 220, 290, '#eceae2') + L(650, 175, 'NEWS', 32) + lines(560, 215, 180, 6, 32) + pencil(740, 540, 590, 480))
b = rect(-10, 470, 820, 140, '#b9b4a8', 0) + thin(600, 130, 600, 470, '#5b6078', 12) + poly([(600, 110), (540, 80), (540, 170), (600, 140)], '#5b6078') + ''.join(path(f'M{520-i*22},{96-i*10} Q{500-i*22},125 {520-i*22},{154+i*10}', 'none', 4) for i in range(3)) + person(250, 330, .9, '#d98032', hair='long') + bubble(210, 130, 130, 62, ((228, 212, 10), (238, 236, 6)))
put('setup.p1.1', b + L(210, 142, '. . . ?', 36) + cap('What did you think you heard? What was it really?', 555))
b = head('One cloth, three lights'); cl = lambda x: path(f'M{x-85},410 Q{x-60},330 {x},340 Q{x+60},325 {x+85},410Z', '#2f6f8f')
for x, t in ((20, 'daylight'), (280, 'room light'), (540, 'phone torch')): b += rect(x, 90, 240, 390, '#fffdf5' if x != 540 else '#cfcbd8', 12) + rect(x + 10, 410, 220, 16, '#a87c48', 3) + cl(x + 120) + L(x + 120, 462, t, 27)
b += rect(70, 120, 140, 160, '#bfe3f5', 2) + thin(140, 120, 140, 280) + thin(70, 200, 210, 200) + thin(400, 90, 400, 150) + path('M360,195 L376,150 L424,150 L440,195Z', '#8a90a8') + circ(400, 202, 16, YEL) + rect(700, 130, 46, 84, '#2f3350', 6) + f'<polygon points="700,160 620,330 720,330 712,200" fill="#fff3b0" opacity=".8"/>' 
put('setup.p1.2', b + cap('Write its colour each time.', 545))
b = head('"Think of a hibiscus. What do you see?"')
for x, c, hh in ((140, '#d98032', 'short'), (400, '#7b9e57', 'long'), (660, '#4a7fb5', 'short')): b += bubble(x, 160, 105, 66, ((x, 245, 10), (x, 268, 6))) + person(x, 360, .8, c, shut=True, hair=hh) 
put('setup.p1.3', b + cap('Ask one after another, and write their words.'))
put('setup.p1.4', book('Day 5', 90, 50, 620, 490) + L(150, 190, 'another sense:', 26, a='start') + L(150, 300, 'another person:', 26, a='start') + L(150, 410, 'an instrument:', 26, a='start') + lines(370, 195, 290, 3, 110))
b = card(60, 60, 680, 460) + L(400, 110, 'My brain\'s guess', 32)
for x, t in ((85, 'what I see|or feel'), (300, 'what is|really there'), (515, 'the rule my|brain used')): b += rect(x, 145, 200, 250, '#fff', 6) + L(x + 100, 440, t, 25)
put('setup.p1.5', b + pencil(740, 580, 620, 540))
put('setup.p1.6', book('Day 7', 190) + L(405, 360, '?', 190, TEAL) + L(405, 460, 'my question', 28) + cap('Share it, and write one question.'))
b = head('Which one is heavier?') + TABLE + sbox(160, 385, 90, 82) + bbox(420, 310, 240, 158) + L(205, 510, 'small: 350 g') + L(540, 510, 'big: 400 g') + L(330, 300, '?', 90)
put('setup.ch1.0', b + cap('Keep the weights a secret from the testers.'))
b = bag(60, 210, 150, 180) + bag(230, 210, 150, 180) + L(220, 435, '1. matching bags,|eyes shut') + hanger(590, 190, 260) + thin(470, 210, 470, 260) + thin(710, 210, 710, 260) + L(590, 300, '2. coat hanger|with strings') + ''.join(f'<ellipse cx="{480+i*16}" cy="{440}" rx="13" ry="46" fill="none" stroke="#c9763a" stroke-width="7"/>' for i in range(3)) + ruler(560, 420, 210) + L(620, 530, '3. three rubber bands|and a ruler')
put('setup.ch1.1', head('Three ways to try') + b)
b = card(90, 40, 620, 500) + L(400, 95, 'My way', 34) + rect(130, 120, 540, 270, '#fff', 6) + L(400, 265, 'draw it here', 27, '#8a8676') + ''.join(rect(270 + i * 130, 440, 60, 60, '#fff', 6) + L(300 + i * 130, 428, f'test {i+1}', 24) for i in range(3))
put('setup.ch1.2', b + L(185, 480, 'right?', 27))
# covers with a changed list
def tile(items, y0=150):
    b = rect(20, 20, 760, 560, '#f7ecd0', 16)
    for i, (d, t) in enumerate(items):
        x, y = 120 + (i % 4) * 187, y0 + (i // 4) * 260; b += sc(d, x, y) + L(x, y + 95, t, 24)
    return b
rice = path('M-65,50 Q0,-60 65,50Z', '#fbf4dc') + ''.join(el(-30 + (i % 5) * 15, 38 - (i // 5) * 16, 5, 2.5, '#fffdf5', i * 40) for i in range(12))
put('flow.ch1', tile([(sbox(-32, -10, 64, 56), 'small box'), (bbox(-70, -40, 140, 92), 'big box'), (rice, 'rice or dal'), (sc(bag(-60, -10, 90, 90) + bag(20, -10, 90, 90), -12, -10, .8), '2 cloth bags'), (hanger(0, 10, 130), 'coat hanger'), (path('M-60,10 Q-30,-40 0,10 Q30,50 60,0', 'none', 5, '#b5532e'), 'string'), (''.join(f'<ellipse cx="{i*26}" cy="0" rx="18" ry="42" fill="none" stroke="#c9763a" stroke-width="7"/>' for i in (-1, 0, 1)), '3 rubber bands'), (ruler(-80, -20, 160), 'ruler')]))
fan = circ(0, 0, 56, '#dfe3ea') + ''.join(f'<g transform="rotate({a})">{el(0, -28, 14, 26, "#8fb6cf")}</g>' for a in (0, 120, 240)) + circ(0, 0, 9, INK) + rect(-7, 56, 14, 16, '#5b6078', 2)
put('flow.a1', tile([(card(-60, -50, 90, 60) + card(-40, -30, 90, 60) + card(-20, -10, 90, 60), '5 paper cards'), (pencil(-60, 40, 50, -40), 'pencil'), (rect(-30, -60, 60, 110, '#2f3350', 8) + rect(-23, -50, 46, 86, '#9fd0e8', 4), 'phone'), (fan, 'or a loud fan')]).replace('translate(', 'translate(') + person(400, 400, .7, '#7b9e57') + L(400, 560, 'someone at home', 24))
put('flow.a3', tile([(card(-50, -60, 100, 120), 'white paper'), (rect(-60, -14, 100, 28, '#ff4f9a', 6) + poly([(40, -12), (68, 0), (40, 12)], '#ff4f9a'), 'bright crayon'), (pencil(-60, 40, 50, -40), 'pencil'), (rect(-60, -60, 120, 120, '#fff', 0), 'white wall')], 270))
# ---------------- flashcards
b = person(560, 330, 1, '#d98032', hair='long') + bubble(640, 110, 145, 62, ((600, 190, 10), (592, 212, 6))) + L(640, 102, 'My friend is|calling me!', 27) + ''.join(path(f'M{150+i*62},{300-i*8} Q{185+i*62},360 {150+i*62},{420+i*8}', 'none', 6, BLUE) for i in range(5)) + L(250, 500, 'the air shakes', 28)
put('term.5', b)
b = bbox(430, 260, 260, 180) + TABLE.replace('470', '440') + arm('M-20,400 Q120,400 270,340', SKIN, 46) + ''.join(tube(f'M{285},{322+i*17} L{345-abs(i-1.2)*8},{318+i*17}', 13, SKIN) for i in range(4)) + bubble(230, 130, 130, 62, ((200, 215, 10), (190, 240, 6))) + L(230, 142, 'heavy', 34)
put('term.7', b + cap('The guess comes before the lift.', 540))
b = path('M60,540 L60,240 L200,240 L200,340 L340,340 L340,440 L480,440 L480,540Z', '#c9b08a') + rect(40, 540, 740, 30, '#a87c48', 0) + dashed([(480, 490), (610, 490), (610, 540)], RED, 5) + L(700, 420, 'the step that|was expected', 26, RED) + thin(690, 456, 614, 492, RED, 3) + tube('M545,180 L560,350 L556,500', 40, '#4a5d8a') + path('M532,505 L580,505 Q622,512 622,538 L532,538Z', '#5a3a26')
put('term.8', head('"One more step..."') + b + L(300, 210, 'The floor came sooner.', 27))
put('term.9', out['expl.6'])
b = person(260, 285, 1.15, '#a04a6a', shut=True, hair='long') + bubble(560, 170, 170, 95, ((400, 210, 13), (372, 232, 8))) + L(590, 360, '"Five red petals,|a long yellow tip."', 27)
put('term.19', b + cap('No picture in the mind, and still knowing the flower', 560))
put('term.23', head('The blind spot') + circ(400, 300, 190, '#fffdf5') + el(228, 300, 26, 72, '#bfe3f2') + path('M500,148 A182,182 0 0 1 579,262', 'none', 14, '#e0705a') + path('M579,338 A182,182 0 0 1 500,452', 'none', 14, '#e0705a') + tube('M590,300 L740,300', 34, YEL) + L(668, 352, 'the nerve|leaves here', 25) + L(430, 308, 'no sensors', 26) + arrow(500, 300, 566, 300) + L(415, 210, 'retina', 26) + arrow(460, 200, 520, 184) + cap('An eye cut open from the side', 560))
put('term.24', L(200, 90, 'Stare at this...', 28) + rect(100, 170, 210, 210, '#ff4f9a', 0) + dot(205, 275, 8) + arrow(345, 275, 425, 275) + L(600, 90, '...then look at|a white wall', 28) + rect(460, 150, 280, 250, '#fff', 0) + f'<rect x="530" y="205" width="140" height="140" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>' + L(600, 295, '?', 56) + cap('What colour will you see?', 500))
b = TABLE + glass(140, 220, 150, 250) + pencil(265, 130, 232, 282, 15).replace('#f3dfc0', '#f2c14e').replace('<circle cx="', '<circle opacity="0" cx="') + poly([(205, 284), (221, 284), (196, 455), (180, 455)], '#dcae45') + pencil(440, 400, 740, 400, 20) + arm('M640,180 L590,372', SKIN, 30)
put('term.27', b + L(215, 90, 'look at it') + L(590, 90, 'run a finger along it') )
def beetle(x, y, c): return sc(''.join(thin(s * 14, k * 12, s * 34, k * 16 + 2, INK, 4) for s in (-1, 1) for k in (-1, 0, 1)) + el(0, 2, 22, 28, c) + thin(0, -18, 0, 28) + circ(0, -30, 11, INK), x, y, .95)
b = head('Beetles on brown soil'); pats = ['ygygbyg', 'bygbbyb', 'bbbgbbb']
for j, p in enumerate(pats):
    b += rect(190, 90 + j * 150, 590, 130, '#a9794a', 10) + L(18, 150 + j * 150, ['first', 'later', 'much later'][j], 26, a='start')
    for i, ch in enumerate(p): b += beetle(240 + i * 82, 158 + j * 150, {'y': '#f2c14e', 'g': '#8fd05a', 'b': '#7a5230'}[ch])
put('term.32', b + cap('Birds find the bright ones first.', 572))
b = rect(0, 0, 800, 600, '#f2e6cc', 0) + TABLE + person(250, 300, 1.15, '#4a7fb5') + rect(180, 268, 140, 62, '#2f3350', 18) + bubble(580, 190, 180, 120, ((380, 250, 13), (355, 268, 8))) + path('M440,250 L520,130 L580,210 L640,120 L720,250 Q580,310 440,250Z', '#8fb6cf')
put('term.33', b + L(250, 255, '') + L(580, 360, 'what the headset shows') + cap('The headset covers both eyes.', 575))
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, v in out.items(): open(f'{o}/{k}.svg', 'w').write(v)
    print(len(out))

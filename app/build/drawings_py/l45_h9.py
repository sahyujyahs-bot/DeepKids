"""Code-drawn diagrams for Science L4/L5 units (circuits, medicines and poisons, maps and directions, light wave or packet).
python3 app/build/drawings_py/l45_h9.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
CREAM = '#fff6e0'
RED, BLUE, GREEN, YEL, GREY, ORG, PUR = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#c9ced8', '#f28c28', '#9b6bd1'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def cap(s, y=570): return T(400, y, s, 's')
def sky(f='#cfe9f7'): return f'<rect width="800" height="600" fill="{f}"/>'
def ground(y, f='#8bbf5a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def cloud(x, y, s=1, f='#ffffff'): return g(circ(-30, 6, 24, f) + circ(0, -8, 32, f) + circ(32, 6, 25, f), x, y, s)
def cross(x, y, r=14, col=RED): return thin(x - r, y - r, x + r, y + r, col, 7) + thin(x - r, y + r, x + r, y - r, col, 7)
def tick(x, y, col=GREEN): return f'<polyline points="{x-16},{y} {x-4},{y+14} {x+18},{y-16}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
def qmark(x, y, s=64): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 {s}px sans-serif;fill:{PUR};paint-order:stroke;stroke:#fff6e0;stroke-width:6px">?</text>'
def scatter(x0, y0, x1, y1, n, cols, r=7, seed=1):
    rnd = random.Random(seed); b = ''
    for i in range(n): b += f'<circle cx="{rnd.uniform(x0, x1):.0f}" cy="{rnd.uniform(y0, y1):.0f}" r="{r}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="1.5"/>'
    return b
def wire(pts, w=5, col=INK): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

# ---- circuit symbols (drawn at the origin, horizontal, 76 wide) ----
PATCH = f'<rect x="-39" y="-34" width="78" height="68" fill="{CREAM}"/>'
def s_cell(): return PATCH + wire([(-39, 0), (-6, 0)]) + wire([(6, 0), (39, 0)]) + wire([(-6, -26), (-6, 26)], 5) + wire([(6, -14), (6, 14)], 10)
def s_lamp(glow=False): return PATCH + wire([(-39, 0), (-24, 0)]) + wire([(24, 0), (39, 0)]) + circ(0, 0, 24, '#ffe680' if glow else CREAM) + wire([(-17, -17), (17, 17)], 4) + wire([(-17, 17), (17, -17)], 4)
def s_sw(closed=False): return PATCH + wire([(-39, 0), (-28, 0)]) + wire([(28, 0), (39, 0)]) + dot(-28, 0, 5) + dot(28, 0, 5) + (wire([(-28, 0), (28, 0)], 5) if closed else wire([(-28, 0), (22, -24)], 5))
def s_res(): return PATCH + wire([(-39, 0), (-24, 0)]) + wire([(24, 0), (39, 0)]) + rect(-24, -11, 48, 22, CREAM, 2)
def s_amm(v='A'): return PATCH + wire([(-39, 0), (-24, 0)]) + wire([(24, 0), (39, 0)]) + circ(0, 0, 24, '#fff') + T(0, 8, v, 's')
def s_fuse(): return PATCH + wire([(-39, 0), (-24, 0)]) + wire([(24, 0), (39, 0)]) + rect(-24, -9, 48, 18, CREAM, 2) + wire([(-24, 0), (24, 0)], 3)
def at(sym, x, y, rot=0): return g(sym, x, y, 1, rot)
def box(x0, y0, x1, y1, comps, w=5):
    """square loop with components: (side, pos, symbol) side T/B/L/R, pos = x or y coordinate"""
    b = wire([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w)
    for side, p, s in comps:
        if side == 'T': b += at(s, p, y0)
        elif side == 'B': b += at(s, p, y1)
        elif side == 'L': b += at(s, x0, p, 90)
        else: b += at(s, x1, p, 90)
    return b

def aa(x, y, w=64, h=170, plus=True):
    b = rect(x + w / 2 - 12, y - 14, 24, 18, '#9aa0ab', 3) + rect(x, y, w, h, '#e9b13a', 10) + rect(x, y + 34, w, h - 68, '#3a6ea5', 0)
    return b + T(x + w / 2, y + 26, '+', 't') + T(x + w / 2, y + h - 10, '−', 't').replace('class="t"', 'class="t" style="fill:#fff"') if False else b + T(x + w / 2, y + 26, '+', 't') + T(x + w / 2, y + h - 8, '−', 't')
def lamp_pic(x, y, s=1, glow=True):
    b = circ(0, -20, 52, '#fff3b0' if glow else '#eef6fb') + rect(-28, 28, 56, 40, '#aeb4bf', 4) + rect(-22, 68, 44, 18, '#8f8f98', 3)
    b += wire([(-14, 28), (-10, -10)], 4) + wire([(14, 28), (10, -10)], 4) + path('M-10,-10 q5,-22 10,0 q5,-22 10,0', 'none', 4, '#d9461f')
    return g(b, x, y, s)

E = 'sci.electricity.circuits.L5'
# term.0 torch opened
b = rect(110, 190, 580, 170, '#f2a516', 40) + rect(130, 205, 540, 140, '#fff3d0', 30)
b += rect(190, 245, 190, 60, '#e9b13a', 10) + rect(380, 262, 14, 26, '#9aa0ab', 2) + T(285, 285, 'cell', 's')
b += rect(600, 235, 100, 80, '#fff3b0', 40) + rect(560, 255, 50, 40, '#aeb4bf', 4) + f'<path d="M620,275 q6,-22 12,0 q6,-22 12,0" fill="none" stroke="#d9461f" stroke-width="4"/>'
b += wire([(190, 275), (170, 275), (170, 230), (430, 230)], 8, '#9aa0ab') + wire([(430, 230), (430, 215)], 8, '#9aa0ab')
b += wire([(394, 275), (440, 275), (440, 325), (560, 325), (560, 275)], 8, '#9aa0ab') + wire([(430, 230), (560, 230), (560, 255)], 8, '#9aa0ab')
b += circ(430, 230, 8, '#8f8f98') + T(430, 172, 'switch', 's') + T(500, 400, 'metal strip', 's') + T(650, 345, 'lamp', 's')
put(E, 'term.0', title('A torch opened up') + b + cap('Cell, switch and lamp joined in one loop', 520))
# term.1 copper wire
b = ''
for k in range(5): b += path(f'M{150 + k * 70},300 q35,-120 70,0', 'none', 26, '#e8593b') + path(f'M{150 + k * 70},300 q35,-120 70,0', 'none', 8, '#f08a73')
b += path('M150,300 q-60,70 -30,120', 'none', 26, '#e8593b') + path('M150,300 q-60,70 -30,120', 'none', 8, '#f08a73')
b += rect(80, 410, 80, 14, '#e8593b', 4) + rect(160, 413, 90, 8, '#d9893a', 3) + wire([(110, 420), (250, 420)], 8, '#d9893a')
b += T(210, 480, 'bare copper end', 's') + T(560, 220, 'plastic coating', 's') + arrow(540, 232, 490, 292)
put(E, 'term.1', title('Copper wire') + b + cap('Copper inside, plastic outside', 560))
# term.2 square diagram
put(E, 'term.2', title('A circuit diagram') + box(180, 170, 620, 440, [('T', 400, s_sw()), ('L', 305, s_cell()), ('R', 305, s_lamp(True))]) + T(400, 150, 'switch', 's') + T(130, 310, 'cell', 's', 'end') + T(670, 360, 'lamp', 's', 'start') + cap('Symbols and straight wires'))
# term.3 four symbols
b = ''
for i, (sy, nm) in enumerate(((s_cell(), 'cell'), (s_lamp(), 'lamp'), (s_sw(), 'switch'), (f'{PATCH}{wire([(-39, 0), (39, 0)])}', 'wire'))):
    b += rect(40 + i * 180, 230, 160, 140, '#fff', 14) + at(sy.replace(CREAM, '#fff'), 120 + i * 180, 300) + T(120 + i * 180, 410, nm, 't')
put(E, 'term.3', title('Circuit symbols') + b)
# term.4 AA cell + symbol
b = aa(200, 170) + T(330, 130, 'plus end (bump)', 's', 'start') + arrow(325, 135, 235, 160) + T(330, 385, 'flat minus end', 's', 'start') + arrow(325, 375, 275, 345)
b += at(s_cell(), 620, 280, 90) + T(620, 400, 'long line = plus', 's') + T(620, 430, 'short line = minus', 's')
put(E, 'term.4', title('One AA cell') + b)
# term.5
b = aa(300, 180, 90, 230) + T(110, 130, 'plus: the bump', 's', 'start') + arrow(250, 140, 335, 172) + T(110, 500, 'minus: flat end', 's', 'start') + arrow(300, 490, 335, 415)
put(E, 'term.5', title('The two ends of a cell') + b)
# term.6 two cells in holder joined plus to minus
b = rect(130, 190, 420, 120, '#4a4f66', 14) + ''.join(rect(150 + i * 200, 205, 190, 90, '#e9b13a', 10) + rect(150 + i * 200 + (190 if i == 0 else -0), 235, 0, 0, '#000') for i in range(2))
b = rect(110, 190, 460, 130, '#4a4f66', 14) + rect(130, 210, 200, 90, '#e9b13a', 10) + rect(350, 210, 200, 90, '#e9b13a', 10) + rect(330, 245, 20, 20, '#9aa0ab', 2) + rect(550, 245, 20, 20, '#9aa0ab', 2) + rect(110, 245, 20, 20, '#9aa0ab', 2)
b += T(145, 250, '−', 't', 'start') + T(310, 250, '+', 't', 'end') + T(365, 250, '−', 't', 'start') + T(530, 250, '+', 't', 'end') + T(340, 350, 'plus of one touches minus of next', 's')
b += at(s_cell(), 200, 470) + at(s_cell(), 300, 470) + wire([(239, 470), (261, 470)]) + T(250, 540, 'two cells in a row', 's')
put(E, 'term.6', title('Two cells in a holder') + b)
# term.7 / term.8 lamp
put(E, 'term.7', title('A torch lamp') + lamp_pic(400, 300, 2.3) + T(160, 220, 'thin wire inside', 's') + arrow(230, 230, 355, 285).replace('x2="355" y2="285"', 'x2="365" y2="270"') + T(640, 440, 'metal base', 's') + arrow(580, 430, 440, 420))
b = circ(400, 290, 200, '#fff3b0') + f'<path d="M270,380 q20,-120 40,0 q20,-120 40,0 q20,-120 40,0 q20,-120 40,0 q20,-120 40,0" fill="none" stroke="#e8593b" stroke-width="14" stroke-linecap="round"/>' + wire([(270, 380), (260, 470)], 10) + wire([(530, 380), (540, 470)], 10)
put(E, 'term.8', title('Inside the bulb: a tiny coil') + b + T(400, 200, 'glowing coil of thin wire', 's') + cap('The thin coil gets very hot and glows'))
# term.9 paper clip switch
def clipsw(closed):
    b = rect(40, 120, 330, 330, '#eef6fb', 14) if False else ''
    b = rect(0, 0, 320, 40, '#ffe8c0', 6, 'opacity="0"')
    b += rect(20, 90, 100, 30, '#d8dde4', 3) + rect(200, 90, 100, 30, '#d8dde4', 3) + circ(60, 105, 9, '#8f8f98') + circ(250, 105, 9, '#8f8f98')
    b += wire([(60, 105), (250, 105)] if closed else [(60, 105), (190, 20)], 7, '#8f8f98')
    return b
b = g(clipsw(False), 20, 190) + g(clipsw(True), 450, 190) + T(180, 140, 'open: no loop', 't') + T(610, 140, 'closed: loop made', 't') + T(180, 390, 'foil strips, drawing pins', 's') + T(610, 390, 'clip touches both strips', 's')
put(E, 'term.9', title('A paper-clip switch') + b)
# term.10 LED
b = path('M300,330 L300,230 q0,-110 100,-110 q100,0 100,110 L500,330 Z', '#ff7a7a') + rect(280, 330, 240, 16, '#e05a5a', 4) + wire([(350, 346), (350, 520)], 8, '#8f8f98') + wire([(450, 346), (450, 460)], 8, '#8f8f98')
b += T(300, 560, 'long leg: plus', 's') + T(520, 520, 'short leg: minus', 's', 'start') + T(400, 100, 'LED', 't')
put(E, 'term.10', b + thin(380, 346, 380, 200, '#c33', 3))
# term.11 toy car vs real car
def car2(x, y, s, f):
    return g(rect(-90, -40, 180, 50, f, 12) + rect(-50, -80, 100, 44, '#cfe9f7', 10) + circ(-52, 14, 22, '#2a2f45') + circ(52, 14, 22, '#2a2f45'), x, y, s)
put(E, 'term.11', sky() + ground(430, '#c9b17a') + car2(190, 410, .6, YEL) + car2(560, 400, 1.5, RED) + T(190, 500, 'toy model', 't') + T(560, 540, 'real car', 't') + title('A model copies the real thing'))
# term.12 curvy railway vs metro
stops = [(80, 200), (240, 150), (400, 230), (560, 140), (720, 200)]
b = path('M80,200 C140,100 190,230 240,150 C300,80 340,300 400,230 C460,150 500,60 560,140 C620,220 670,110 720,200', 'none', 8, '#8f6b3a') + ''.join(circ(x, y, 12, '#fff') for x, y in stops)
m = wire([(80, 440), (720, 440)], 10, BLUE) + ''.join(circ(80 + i * 160, 440, 12, '#fff') for i in range(5))
put(E, 'term.12', title('Same stops, two drawings') + b + T(400, 330, 'a real winding railway', 's') + m + T(400, 520, 'a straight metro-style diagram', 's'))
# term.13 finger tracing loop
b = box(220, 160, 580, 420, [('T', 400, s_sw(True)), ('L', 290, s_cell()), ('R', 290, s_lamp(True))])
b += path('M600,380 L600,180 L430,138', 'none', 8, '#e8593b', 'stroke-dasharray="3 14" marker-end="url(#a)"').replace('class="o"', 'class="o n"') + rect(590, 400, 34, 90, '#f2c9a0', 17) + T(400, 530, 'An unbroken loop: trace it all the way round', 's')
put(E, 'term.13', title('Trace the loop') + b)
# term.14 two lamps and a cell
put(E, 'term.14', title('Two lamps, one loop') + box(180, 170, 620, 440, [('T', 300, s_lamp(True)), ('T', 500, s_lamp(True)), ('B', 400, s_cell())]) + cap('One path only: a series circuit'))
# term.15 splits into two paths
b = wire([(150, 300), (150, 160), (300, 160)]) + wire([(150, 300), (150, 440), (300, 440)]) + wire([(300, 160), (500, 160)]) + wire([(300, 440), (500, 440)]) + wire([(300, 160), (300, 440)], 5) + wire([(500, 160), (500, 440)], 5)
b = box(120, 160, 680, 440, []) + wire([(400, 160), (400, 440)])
b = wire([(150, 160), (650, 160), (650, 440), (150, 440), (150, 160)]) + wire([(400, 160), (400, 440)]) + at(s_cell(), 150, 300, 90) + at(s_lamp(True), 400, 235, 90) + at(s_lamp(True), 400, 365, 90).replace('', '')
b = wire([(150, 160), (450, 160), (450, 440), (150, 440), (150, 160)]) + wire([(450, 160), (650, 160), (650, 440), (450, 440)]) + at(s_cell(), 150, 300, 90) + at(s_lamp(True), 450, 300, 90)
b = wire([(150, 160), (650, 160), (650, 440), (150, 440), (150, 160)]) + wire([(400, 160), (400, 440)]) + at(s_cell(), 150, 300, 90) + at(s_lamp(True), 400, 300, 90) + at(s_lamp(True), 650, 300, 90)
put(E, 'term.15', title('The line splits in two') + b + T(275, 220, 'path 1', 's') + T(525, 220, 'path 2', 's') + cap('Each lamp has its own path'))
# term.16 atoms and dots
rnd = random.Random(3)
b = rect(60, 140, 680, 320, '#fbe6c0', 40) + ''.join(circ(110 + c * 70, 190 + r * 70, 26, '#e8a46a') for r in range(4) for c in range(9))
b += ''.join(dot(rnd.uniform(110, 690), rnd.uniform(160, 430), 8, BLUE) for _ in range(22)) + circ(670, 120, 0, '#fff')
put(E, 'term.16', title('Inside a metal wire, zoomed') + b + T(250, 500, 'big: atoms', 's') + T(560, 500, 'small blue dots: free electrons', 's') + cap('A wire is full of tiny movable dots', 575))
# term.17 comb and paper bits
b = rect(150, 200, 360, 60, '#4aa3df', 8) + ''.join(thin(170 + i * 22, 260, 170 + i * 22, 300, '#3a86ba', 8) for i in range(15)) + ground(480, '#d9c9a5')
rnd = random.Random(5)
b += ''.join(g(rect(0, 0, 18, 12, '#fff', 2), 180 + i * 38 + rnd.uniform(-8, 8), 400 - (i % 3) * 38, 1, rnd.uniform(0, 90)) for i in range(9))
b += ''.join(g(rect(0, 0, 18, 12, '#fff', 2), 200 + i * 60, 470, 1, 15 * i) for i in range(2)) + ''.join(thin(190 + i * 38, 315, 190 + i * 38 + 6, 365 - (i % 3) * 5, '#8f8f98', 2) for i in range(8) if False)
put(E, 'term.17', title('A rubbed comb pulls paper') + b + T(560, 260, 'rubbed comb', 's', 'start') + cap('Paper bits jump up to the comb'))
# term.18 electrons drifting
b = rect(60, 220, 680, 140, '#fbe6c0', 70) + ''.join(circ(90 + c * 60, 290, 18, '#e8a46a') for c in range(11))
b += ''.join(dot(110 + i * 56, 255 + (i * 37) % 70, 8, BLUE) + '' for i in range(11)) + ''.join(arrow(120 + i * 150, 410, 200 + i * 150, 410) for i in range(4)) + dashed([(400, 190), (400, 390)], RED, 5)
put(E, 'term.18', title('Electrons drifting along a wire') + b + T(400, 170, 'a point where they pass', 's') + cap('All the dots drift together, all along the wire', 520))
# term.19 ammeter
b = rect(180, 130, 440, 360, '#fff', 30) + f'<path d="M240,400 A160,160 0 0 1 560,400" fill="none" stroke="{INK}" stroke-width="5"/>'
for i in range(11):
    a = math.radians(180 + i * 18); b += thin(400 + 160 * math.cos(a), 400 + 160 * math.sin(a), 400 + 140 * math.cos(a), 400 + 140 * math.sin(a), INK, 4)
for v, i in (('0', 0), ('0.25', 5), ('0.5', 10)):
    a = math.radians(180 + i * 18); b += T(400 + 188 * math.cos(a), 400 + 188 * math.sin(a) + 8, v, 's')
a = math.radians(270)
b += wire([(400, 400), (400 + 130 * math.cos(a), 400 + 130 * math.sin(a))], 6, RED) + circ(400, 400, 14, INK) + T(400, 450, 'A (amperes)', 's')
put(E, 'term.19', title('An ammeter reads 0.25') + b)
# term.20 push around loop
b = box(200, 170, 600, 430, [('L', 300, s_cell())]) + ''.join(arrow(*p) for p in ((260, 150, 380, 150), (420, 150, 520, 150)))
b += T(400, 270, 'the cell pushes charge round', 's') + arrow(620, 220, 620, 330) + arrow(560, 450, 440, 450) + arrow(160, 340, 160, 240)
put(E, 'term.20', title('The cell is the push') + b)
# term.21 two cells 3V
b = ''.join(aa(190 + i * 220, 190, 64, 200).replace('+', '+') for i in range(2)) + T(330, 330, '+', 't') if False else ''
b = rect(170, 220, 460, 120, '#e9b13a', 14) if False else ''
b = rect(190, 220, 200, 90, '#e9b13a', 12) + rect(410, 220, 200, 90, '#e9b13a', 12) + rect(390, 252, 20, 26, '#9aa0ab', 2) + rect(610, 252, 20, 26, '#9aa0ab', 2) + T(290, 275, '1.5 V', 't') + T(510, 275, '1.5 V', 't')
b += f'<path d="M190,350 q0,40 40,40 L570,390 q40,0 40,-40" fill="none" stroke="{INK}" stroke-width="5" marker-end=""/>' + T(400, 440, '3 V', 'fxx' if False else 't')
put(E, 'term.21', title('Two cells in a row') + b + cap('1.5 V + 1.5 V = 3 V', 520))
# term.22 thick wire vs thin
b = rect(60, 160, 680, 90, '#d9893a', 40) + rect(60, 330, 680, 14, '#d9893a', 7) + circ(400, 337, 40, '#ffe680') + wire([(60, 337), (740, 337)], 4, '#ff7b2e')
put(E, 'term.22', title('Thick wire, thin wire') + b + T(400, 282, 'thick: stays cool', 's') + T(400, 410, 'thin: gets hot and glows', 's') + cap('Same current, a thin place resists more', 520))
# term.23, 24 resistor
def bands(x, y, w, h):
    return rect(x, y, w, h, '#e8c89a', 20) + ''.join(f'<rect x="{x + w * f}" y="{y}" width="{w * .09}" height="{h}" fill="{c}"/>' for f, c in ((.2, '#7b3f1d'), (.35, '#111'), (.5, '#e8593b'), (.75, '#d4af37')))
put(E, 'term.23', title('A resistor') + at(s_res(), 400, 160).replace('translate(400 160)', 'translate(400 160) scale(1.5)') + bands(200, 260, 400, 100) + wire([(100, 310), (200, 310)], 8, '#8f8f98') + wire([(600, 310), (700, 310)], 8, '#8f8f98') + T(400, 450, 'Ω  ohm', 't') + cap('Its unit is the ohm: how hard it is for charge to flow', 520))
put(E, 'term.24', title('A small resistor') + wire([(80, 300), (260, 300)], 8, '#8f8f98') + wire([(540, 300), (720, 300)], 8, '#8f8f98') + bands(260, 255, 280, 90) + T(400, 400, 'coloured bands tell its size', 's') + cap('Resistor: a part that holds back the flow', 520))
# term.25 fuse
b = rect(180, 230, 440, 120, '#e6f4fb', 30) + rect(150, 240, 60, 100, '#aeb4bf', 8) + rect(590, 240, 60, 100, '#aeb4bf', 8) + wire([(200, 290), (600, 290)], 3, '#d9461f')
put(E, 'term.25', title('A fuse') + b + T(400, 200, 'glass tube', 's') + T(400, 400, 'thin wire inside: melts if too much flows', 's') + cap('It breaks the loop to keep wires safe', 520))
# term.26 conventional vs electrons
b = box(200, 170, 600, 430, [('T', 400, s_sw(True)), ('L', 300, s_cell()), ('R', 300, s_lamp(True))])
b += arrow(260, 128, 360, 128) + T(310, 108, 'current arrow', 's') + ''.join(dot(540 - i * 70, 470, 9, BLUE) for i in range(3)) + arrow(440, 500, 340, 500) + T(400, 550, 'electrons drift the other way', 's')
put(E, 'term.26', b + title('Arrow one way, electrons the other'))
# term.27 salty drop
b = path('M400,100 C330,230 270,290 270,380 A130,130 0 0 0 530,380 C530,290 470,230 400,100 Z', '#cfe9f7') + ''.join(circ(340 + (i % 3) * 60, 330 + (i // 3) * 55, 17, '#f08a73') + T(340 + (i % 3) * 60, 337 + (i // 3) * 55, '+', 's') for i in (0, 2, 4)) + ''.join(circ(340 + (i % 3) * 60, 330 + (i // 3) * 55, 17, '#8ec5e8') + T(340 + (i % 3) * 60, 337 + (i // 3) * 55, '−', 's') for i in (1, 3, 5))
put(E, 'term.27', title('Salty water carries charge') + b + T(120, 440, 'red dots: plus', 's') + T(680, 440, 'blue dots: minus', 's') + cap('Charged dots in water can move too', 570))
# term.28 snail and wire
b = ground(440, '#c9b17a') + rect(80, 150, 640, 36, '#fbe6c0', 18) + ''.join(dot(110 + i * 150, 168, 8, BLUE) for i in range(5)) + T(400, 125, 'a wire, with a few slow dots', 's')
b += el(300, 440, 80, 26, '#d9c16a') + circ(285, 395, 50, '#c9843a') + path('M285,395 m-26,0 a26,26 0 1 1 26,26', 'none', 4) + line([(365, 425), (390, 385)]) + line([(352, 420), (372, 385)]) + dot(392, 382, 5) + dot(374, 382, 5)
put(E, 'term.28', title('As slow as a snail') + b + T(400, 530, 'The dots creep along far slower than a walking snail', 's') + T(400, 570, 'yet the lamp lights at once', 's'))
# term.29 iron filings
b = rect(300, 270, 100, 60, RED, 4) + rect(400, 270, 100, 60, BLUE, 4) + T(350, 308, 'N', 't') + T(450, 308, 'S', 't')
for d in (40, 80, 120, 160):
    for sg in (-1, 1):
        b += f'<path d="M300,{300 + sg * 12} C{300 - d * .9},{300 + sg * d * 1.5} {500 + d * .9},{300 + sg * d * 1.5} 500,{300 + sg * 12}" fill="none" stroke="#6b6b78" stroke-width="3" stroke-dasharray="3 6" stroke-linecap="round"/>'
put(E, 'term.29', title('Iron filings show a magnet’s field') + b + cap('Curved lines from one end of the magnet to the other', 570))
# term.30 cell lamp light and heat
b = box(180, 200, 560, 440, [('L', 320, s_cell()), ('T', 370, s_lamp(True))]) + ''.join(thin(370 + 60 * math.cos(a), 190 + 60 * math.sin(a), 370 + 100 * math.cos(a), 190 + 100 * math.sin(a), '#f2a516', 5) for a in [k * math.pi / 6 - math.pi for k in range(1, 6)])
b += ''.join(path(f'M{610 + i * 36},330 q-14,-20 0,-40 q14,-20 0,-40', 'none', 5, RED) for i in range(3)) + T(660, 360, 'warmth', 's') + T(370, 100, 'light', 's')
put(E, 'term.30', b + title('The lamp turns the cell’s push into light and warmth') .replace('The lamp turns the cell’s push into light and warmth', 'Light and warmth'))
# term.32 eel
b = sky('#9fd6ea') + path('M60,270 C160,200 260,340 380,280 C500,220 600,340 740,290 C640,380 520,330 400,360 C280,400 160,320 60,270 Z', '#6b7a5a') + circ(95, 270, 4, '#fff6e0')
b += ''.join(rect(120 + i * 38, 440, 30, 70, '#ffe680', 4) + T(135 + i * 38, 485, '±', 's').replace('±', '+') for i in range(15)) + rect(100, 430, 590, 90, 'none', 8)
put(E, 'term.32', title('An electric eel') + b + T(400, 410, 'a stack of flat cells along the body', 's') + cap('Each small cell adds a little push', 570))
# term.33 chip beside fingertip
b = rect(150, 200, 130, 130, '#2a2f45', 10) + ''.join(thin(150 + i * 26, 200, 150 + i * 26, 180, '#c9ced8', 6) + thin(150 + i * 26, 330, 150 + i * 26, 350, '#c9ced8', 6) for i in range(1, 5)) + rect(180, 230, 70, 70, '#4a4f66', 4)
b += path('M400,420 L400,230 A60,60 0 0 1 520,230 L520,420 Z', '#f2c9a0') + path('M540,330 C580,300 640,300 640,420 L520,420', '#f2c9a0') if False else path('M400,500 L400,240 A55,55 0 0 1 510,240 L510,500 Z', '#f2c9a0')
put(E, 'term.33', title('A chip is smaller than a fingertip') + b + T(215, 400, 'computer chip', 's') + T(455, 540, 'fingertip', 's') + cap('Millions of tiny circuits fit inside it', 580))
# term.34 atom
b = ''.join(f'<ellipse cx="400" cy="300" rx="{r}" ry="{r * .55}" fill="none" stroke="{INK}" stroke-width="3" transform="rotate({a} 400 300)"/>' for r, a in ((190, 0), (190, 60), (190, 120)))
b += ''.join(circ(400 + 190 * math.cos(math.radians(t)) * math.cos(math.radians(a)) - 190 * .55 * math.sin(math.radians(t)) * math.sin(math.radians(a)), 300 + 190 * math.cos(math.radians(t)) * math.sin(math.radians(a)) + 190 * .55 * math.sin(math.radians(t)) * math.cos(math.radians(a)), 10, BLUE) for t, a in ((20, 0), (200, 0), (80, 60), (250, 120)))
b += ''.join(circ(400 + dx, 300 + dy, 17, RED if k % 2 == 0 else '#c9ced8') for k, (dx, dy) in enumerate(((-14, -12), (14, -10), (0, 14), (-18, 12), (16, 12))))
put(E, 'term.34', title('An atom') + b + T(400, 565, 'tiny centre (nucleus) with electrons around it', 's'))

# ---- circuits expl ----
def cellpic(x, y, w=150, h=60):  # horizontal AA cell, plus at the right
    return rect(x, y, w, h, '#e9b13a', 10) + rect(x + w, y + h / 2 - 11, 14, 22, '#9aa0ab', 2) + T(x + w - 18, y + h / 2 + 8, '+', 's') + T(x + 16, y + h / 2 + 8, '−', 's')
def sq(x0, y0, x1, y1, comps): return box(x0, y0, x1, y1, comps)
# expl.0 messy vs square
b = ''.join(path(f'M{70 + k * 5},{250 + k * 30} c60,-90 90,100 150,10 s90,-90 120,20', 'none', 5, '#d9461f' if k % 2 else '#2a6fb0') for k in range(5))
b += rect(60, 340, 120, 50, '#e9b13a', 8) + circ(270, 380, 36, '#fff3b0') + rect(130, 200, 60, 30, '#aeb4bf', 4) + T(210, 480, 'a messy picture', 's')
b += arrow(340, 300, 440, 300) + T(385, 335, 'what is joined', 's') + T(375, 360, 'to what', 's') + sq(500, 200, 750, 400, [('T', 625, s_sw(True)), ('L', 300, s_cell()), ('R', 300, s_lamp(True))]) + T(625, 480, 'a clear diagram', 's')
put(E, 'expl.0', title('The same circuit, two ways') + b)
# expl.2 metro vs real
mp = wire([(60, 210), (200, 210), (260, 270), (400, 270), (460, 210), (560, 210)], 12, '#d9461f') + wire([(80, 330), (400, 330), (500, 400), (560, 400)], 12, BLUE) + wire([(250, 150), (250, 330)], 12, GREEN)
mp += ''.join(circ(x, y, 11, '#fff') for x, y in ((60, 210), (200, 210), (400, 270), (560, 210), (250, 330), (500, 400)))
b = rect(40, 100, 330, 400, '#fff', 14) + g(mp.replace('', ''), -20, 10, 1) if False else ''
b = rect(30, 100, 360, 400, '#fff', 14) + g(wire([(40, 230), (160, 230), (200, 280), (300, 280), (340, 230), (370, 230)], 12, '#d9461f') + wire([(60, 350), (260, 350), (340, 420), (370, 420)], 12, BLUE) + wire([(170, 170), (170, 350)], 12, GREEN) + ''.join(circ(x, y, 10, '#fff') for x, y in ((50, 230), (170, 230), (300, 280), (360, 230), (170, 350), (340, 420))), 0, 0)
b += rect(420, 100, 350, 400, '#e6efd6', 14) + path('M440,200 C500,140 560,300 620,230 C670,170 700,260 750,210', 'none', 8, '#d9461f') + path('M450,400 C520,330 600,470 660,410 C700,370 730,430 755,420', 'none', 8, BLUE) + path('M560,150 C540,250 600,300 560,340 C530,370 600,420 590,470', 'none', 8, GREEN)
b += ''.join(circ(x, y, 9, '#fff') for x, y in ((445, 195), (620, 230), (750, 210), (590, 300), (660, 410), (560, 340)))
put(E, 'expl.2', title('A diagram keeps the joins, not the shape') + b + T(210, 540, 'metro map: straight lines', 's') + T(595, 540, 'real route: it winds', 's'))
# expl.3 four drawings
def mini(x, y, kind):
    if kind == 0: return wire([(x, y), (x + 150, y), (x + 150, y + 100), (x, y + 100), (x, y)]) + circ(x + 75, y, 18, '#ffe680') + at(s_cell(), x, y + 50, 90)
    if kind == 1: return path(f'M{x},{y + 20} C{x + 60},{y - 40} {x + 120},{y + 80} {x + 150},{y + 20} L{x + 150},{y + 100} C{x + 100},{y + 130} {x + 40},{y + 70} {x},{y + 100} Z', 'none', 4) + circ(x + 75, y + 55, 18, '#ffe680') + at(s_cell(), x + 5, y + 60, 90).replace(PATCH, '')
    if kind == 2: return wire([(x, y), (x + 150, y), (x + 150, y + 100), (x + 60, y + 100)]) + wire([(x, y), (x, y + 100)]) + at(s_cell(), x, y + 50, 90) + circ(x + 150, y + 50, 18, '#ffe680')
    return wire([(x, y), (x + 150, y), (x + 150, y + 100), (x + 60, y + 100)]) + wire([(x, y), (x, y + 30)]) + circ(x + 150, y + 50, 18, '#ffe680') + at(s_cell(), x, y + 80, 90)
b = ''
for i, (x, y) in enumerate(((60, 120), (480, 120), (60, 360), (480, 360))):
    b += rect(x - 30, y - 40, 290, 200, '#fff', 14) + mini(x, y, i if i != 1 else 1)
b = rect(30, 80, 340, 210, '#fff', 14) + sq(90, 130, 300, 240, [('T', 195, s_sw(True)), ('L', 185, s_cell()), ('R', 185, s_lamp(True))]) + tick(340, 110)
b += rect(430, 80, 340, 210, '#fff', 14) + wire([(470, 130), (730, 130), (730, 250), (470, 250), (470, 130)]) + at(s_lamp(True), 730, 190, 90) + at(s_cell(), 470, 190, 90) + wire([(520, 130), (520, 150)]) + tick(740, 110)
b += rect(30, 320, 340, 230, '#fff', 14) + path('M80,380 C130,350 200,430 300,380 L300,500 C220,530 140,470 80,500 Z', 'none', 5) + circ(300, 440, 20, '#ffe680') + at(s_cell(), 80, 440, 90) + tick(340, 350)
b += rect(430, 320, 340, 230, '#fff', 14) + wire([(470, 380), (730, 380), (730, 500), (600, 500)]) + wire([(470, 380), (470, 410)]) + wire([(470, 470), (470, 500), (520, 500)]) + at(s_cell(), 470, 440, 90) + at(s_lamp(True), 730, 440, 90) + cross(745, 355)
put(E, 'expl.3', b.replace(CREAM, '#fff') + T(400, 40, 'Any shape works if the loop is unbroken', 't'))
# expl.5 battery of two cells, switch, 2 lamps + ring of beads
b = sq(60, 180, 440, 420, [('T', 160, s_sw(True)), ('T', 320, s_lamp(True)), ('L', 300, s_cell() + at(s_cell(), 0, 50)), ('B', 250, s_lamp(True))])
b = sq(60, 180, 440, 420, [('T', 150, s_sw(True)), ('T', 330, s_lamp(True)), ('B', 160, s_lamp(True)), ('L', 270, s_cell()), ('L', 340, s_cell())])
b += T(250, 490, 'a series loop: one path', 's') + ''.join(circ(610 + 90 * math.cos(math.radians(t)), 300 + 90 * math.sin(math.radians(t)), 14, [RED, YEL, BLUE, GREEN][i % 4]) for i, t in enumerate(range(0, 360, 30))) + f'<circle cx="610" cy="300" r="90" fill="none" stroke="{INK}" stroke-width="2.5"/>' + T(610, 440, 'a ring of beads on a string', 's')
put(E, 'expl.5', title('A loop is like a ring of beads') + b + cap('Push one bead and every bead moves', 540))
# expl.6 three ammeters
b = sq(130, 170, 670, 420, [('T', 400, s_lamp(True)), ('T', 250, s_lamp(True)), ('T', 540, s_amm('0.25')), ('B', 250, s_cell()), ('B', 400, s_amm('0.25'))])
b = sq(130, 200, 670, 430, [('T', 240, s_amm()), ('T', 400, s_lamp(True)), ('T', 560, s_lamp(True)), ('B', 400, s_cell())])
b = wire([(130, 200), (670, 200), (670, 430), (130, 430), (130, 200)]) + at(s_amm(), 190, 200) + at(s_lamp(True), 300, 200) + at(s_amm(), 400, 200) + at(s_lamp(True), 500, 200) + at(s_amm(), 600, 200) + at(s_cell(), 400, 430)
b += ''.join(T(x, 150, '0.25 A', 's') for x in (190, 400, 600)) + T(400, 500, 'before, between and after: the same reading', 's')
put(E, 'expl.6', title('The same current all round') + b)
# expl.8 electrons bumping in lamp wire
rnd = random.Random(8)
b = rect(60, 180, 680, 230, '#ffe9c0', 60) + ''.join(circ(110 + c * 75, 230 + r * 80, 24, '#e8a46a') for r in range(3) for c in range(9))
b += ''.join(dot(130 + i * 62, 270 + (i * 47) % 70, 9, BLUE) for i in range(10)) + ''.join(arrow(150 + i * 62, 275 + (i * 47) % 70, 190 + i * 62, 255 + (i * 47) % 70).replace('class="o"', 'class="o" style="stroke-width:3"') for i in range(0)) 
b += ''.join(thin(80 + i * 140, 160, 80 + i * 140 - 12, 130, '#f2a516', 5) for i in range(6)) + T(400, 470, 'electrons bump the atoms: the wire heats and glows', 's')
put(E, 'expl.8', title('Inside a lamp’s thin wire') + b + cap('big: atoms    small blue: electrons', 540))
# expl.9 five lamps, third broken
b = wire([(70, 250), (730, 250), (730, 440), (70, 440), (70, 250)]) 
for i in range(5):
    x = 140 + i * 130
    b += at(s_lamp(False), x, 250) if i != 2 else at(PATCH + wire([(-39, 0), (-24, 0)]) + wire([(24, 0), (39, 0)]) + circ(0, 0, 24, CREAM) + wire([(-17, -17), (-3, -3)], 4) + wire([(3, 3), (17, 17)], 4) + wire([(-17, 17), (17, -17)], 4), x, 250)
b += at(s_cell(), 400, 440) + at(s_fuse(), 160, 440) + T(160, 490, 'fuse', 's') + T(400 - 0, 200, 'broken wire here', 's') .replace('x="400"', 'x="400"') + T(400, 540, 'one break and the whole string goes dark', 's')
put(E, 'expl.9', title('One break stops the whole loop') + b.replace(f'<circle class="o" cx="0" cy="0" r="24" fill="{CREAM}"', f'<circle class="o" cx="0" cy="0" r="24" fill="#d8dde4"'))
# expl.10 switch before/after
def swpair(x, sw_top):
    b = sq(x, 190, x + 300, 400, [('T', x + 150, s_sw(False) if sw_top else s_lamp(False)), ('L', 295, s_cell()), ('B', x + 150, s_lamp(False) if sw_top else s_sw(False))])
    return b
b = swpair(60, True) + swpair(440, False) + T(210, 450, 'switch before the lamp', 's') + T(590, 450, 'switch after the lamp', 's') + T(210, 160, 'switch here', 's') + T(590, 470 + 40, 'switch here', 's')
put(E, 'expl.10', title('Where the switch sits does not matter') + b + cap('Open either one and the lamp is dark', 570))
# expl.11 three cells
b = ''.join(cellpic(60 + i * 220, 160, 150, 70) for i in range(3)) + ''.join(T(135 + i * 220, 205, '1.5 V', 's') for i in range(3)) + ''.join(T(60 + i * 220 + 164 + 28, 205, '', 's') for i in range(2))
b = ''.join(rect(40 + i * 245, 160, 190, 80, '#e9b13a', 10) + rect(230 + i * 245, 188, 18, 24, '#9aa0ab', 2) + T(135 + i * 245, 210, '1.5 V', 't') + T(60 + i * 245, 188, '−', 's') + T(212 + i * 245, 188, '+', 's') for i in range(3))
b += at(s_cell(), 200, 360) + at(s_cell(), 300, 360) + at(s_cell(), 400, 360) + wire([(239, 360), (261, 360)]) + wire([(339, 360), (361, 360)]) + wire([(439, 360), (480, 360)]) + wire([(160, 360), (161, 360)])
b += T(300, 460, 'battery symbol', 's') + T(400, 530, '1.5 + 1.5 + 1.5 = 4.5 volts', 't')
put(E, 'expl.11', title('Cells in a row add up') + b)
# expl.12 conventional current vs electrons
b = sq(190, 170, 610, 440, [('T', 400, s_lamp(True)), ('B', 400, s_cell())])
b += path('M230,215 L570,215', 'none', 9, RED).replace('class="o"', 'class="o"') + arrow(380, 130, 480, 130) + T(430, 105, 'conventional current', 's') + ''.join(dot(560 - i * 90, 480, 10, BLUE) for i in range(4)) + arrow(430, 520, 330, 520).replace('<line', '<line') + T(400, 565, 'electrons drift the other way', 's')
b = sq(190, 170, 610, 440, [('T', 400, s_lamp(True)), ('B', 400, s_cell())]) + arrow(260, 128, 360, 128) + T(310, 105, 'conventional current', 's') + ''.join(dot(250 + i * 90, 480, 10, BLUE) for i in range(5)) + arrow(520, 520, 400, 520) + T(400, 565, 'electrons drift the other way', 's')
put(E, 'expl.12', title('Two arrows, one wire') + b)
# expl.13 wire tube dots, snail, push
b = rect(50, 230, 700, 100, '#fbe6c0', 50) + ''.join(dot(80 + i * 34, 250 + (i * 29) % 60, 8, BLUE) for i in range(20)) + ground(440, '#c9b17a')
b += el(150, 420, 60, 20, '#d9c16a') + circ(140, 390, 36, '#c9843a') + path('M140,390 m-18,0 a18,18 0 1 1 18,18', 'none', 3) + line([(195, 410), (215, 380)]) + T(150, 480, 'snail', 's')
b += path('M80,160 q40,-40 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', 'none', 6, ORG) + T(400, 120, 'the push races round', 's') + T(560, 400, 'the dots move slowly', 's') + wire([(80, 430), (130, 430)], 2, '#fff6e0')
put(E, 'expl.13', title('A fast push, slow dots') + b + cap('The dots are always there, so the lamp lights at once', 560))
# expl.15 faint arrows beside wires
b = sq(220, 200, 580, 420, [('L', 310, s_cell()), ('R', 310, s_lamp(True))])
b += ''.join(f'<line x1="{250 + i * 50}" y1="{y}" x2="{290 + i * 50}" y2="{y}" stroke="{PUR}" stroke-width="4" stroke-dasharray="2 8" opacity=".7" marker-end="url(#a)"/>' for y in (260, 300, 340) for i in range(6) if False)
for y in (240, 310, 380):
    b += f'<path d="M225,{y} C300,{y - 20} 460,{y - 20} 560,{y}" fill="none" stroke="{PUR}" stroke-width="4" stroke-dasharray="10 8" marker-end="url(#a)" opacity=".75"/>'
b += T(400, 510, 'energy may flow through the space beside the wires', 's')
put(E, 'expl.15', title('Where does the energy travel?') + b)
# expl.16 two minus spheres
b = ''.join(circ(250 + k * 300, 300, 80, '#8ec5e8') + T(250 + k * 300, 335, '−', 't').replace('class="t"', 'class="t" style="font-size:90px"') for k in range(2)) + arrow(150, 300, 100, 300) + arrow(650, 300, 700, 300) + qmark(400, 330, 100)
put(E, 'expl.16', title('Two minus charges push apart') + b + cap('Like charges push each other away', 480) + cap('What carries the push between them?', 530))
# expl.17 eel side and strip
b = sky('#9fd6ea') + path('M40,160 C140,100 260,230 380,170 C500,110 600,230 760,180 C650,270 520,230 400,260 C280,290 150,230 40,160 Z', '#6b7a5a') + circ(75, 160, 4, CREAM)
b += circ(400, 220, 70, '#9fd6ea', ) if False else ''
b += dashed([(300, 200), (180, 340)], INK, 3) + dashed([(440, 215), (620, 340)], INK, 3) + rect(110, 330, 580, 130, '#fff', 20) + ''.join(rect(135 + i * 62, 350, 50, 90, '#ffe680', 5) + T(160 + i * 62, 400, '0.15', 's').replace('class="s"', 'class="s" style="font-size:15px"') for i in range(9))
put(E, 'expl.17', title('An eel is a pile of tiny cells') + b + T(400, 490, 'flat cells stacked like coins, 0.15 volt each', 's') + cap('Hundreds in a row add up to a big push', 545))
# expl.18 chip and tiny circuits
b = rect(50, 200, 140, 140, '#2a2f45', 10) + rect(80, 230, 80, 80, '#4a4f66', 4) + ''.join(thin(50 + i * 28, 200, 50 + i * 28, 180, '#c9ced8', 6) + thin(50 + i * 28, 340, 50 + i * 28, 360, '#c9ced8', 6) for i in range(1, 5)) + T(120, 400, 'phone chip', 's')
b += rect(250, 120, 500, 340, '#fff', 12) + ''.join(rect(262 + (i % 4) * 122, 132 + (i // 4) * 108, 114, 100, '#f3f7fb', 4) + g(wire([(-40, 0), (40, 0), (40, 25), (-40, 25), (-40, 0)], 3) + wire([(-6, -10), (-6, 10)], 3), 319 + (i % 4) * 122, 172 + (i // 4) * 108, 1) for i in range(12) if i != 6)
b += rect(262 + 2 * 122, 132 + 108, 114, 100, '#ffe9c0', 4) + dashed([(190, 230), (506, 240)], INK, 3) + dashed([(190, 310), (506, 340)], INK, 3)
b += g(wire([(-30, 0), (-12, 0)], 3) + circ(0, 0, 12, CREAM) + wire([(12, 0), (30, 0)], 3) + wire([(-8, -8), (8, 8)], 2) + wire([(-8, 8), (8, -8)], 2), 520, 290, 1.4)
put(E, 'expl.18', title('A chip is a wall of tiny circuits') + b + T(500, 500, 'zoomed in: the same symbols, billions of times', 's') + cap('', 560))

# ======================= medicines and poisons L4 =======================
M = 'sci.health.medicines-and-poisons.L4'
def bottle(x, y, w=90, h=140, col='#7fb8d9', lab=None, cap='#e8593b'):
    b = rect(x + w * .3, y - 26, w * .4, 30, cap, 4) + rect(x + w * .25, y, w * .5, 30, col, 4) + rect(x, y + 24, w, h - 24, col, 14)
    if lab: b += rect(x + 8, y + h * .42, w - 16, h * .36, '#fff', 3)
    return b
def jar(x, y, w, h, fill, lab=None):
    b = rect(x, y, w, h, '#e6f4fb', 14) + rect(x + 6, y + h * .35, w - 12, h * .65 - 6, fill, 10) + rect(x - 4, y - 14, w + 8, 18, '#aeb4bf', 4)
    return b + (T(x + w / 2, y + h + 34, lab, 's') if lab else '')
def warn(x, y, s=1): return g(poly([(0, -34), (34, 26), (-34, 26)], YEL) + T(0, 20, '!', 't'), x, y, s)
def paperclip(x, y, s=1, rot=0): return g(f'<path d="M-40,-14 L30,-14 A14,14 0 0 1 30,14 L-30,14 A8,8 0 0 1 -30,-2 L20,-2" fill="none" stroke="#8f8f98" stroke-width="5" stroke-linecap="round"/>', x, y, s, rot)
def pillstrip(x, y, n=4, f='#fff'): return rect(x, y, n * 56 + 14, 80, '#d8dde4', 8) + ''.join(circ(x + 42 + i * 56, y + 40, 20, f) for i in range(n))
def virus(x, y, r=34, f='#9b6bd1'): return ''.join(thin(x + r * math.cos(a), y + r * math.sin(a), x + (r + 16) * math.cos(a), y + (r + 16) * math.sin(a), INK, 4) + dot(x + (r + 18) * math.cos(a), y + (r + 18) * math.sin(a), 5, '#e8593b') for a in [k * math.pi / 6 for k in range(12)]) + circ(x, y, r, f)
def bact(x, y, s=1, rot=0, f='#7ab648'): return g(rect(-40, -16, 80, 32, f, 16), x, y, s, rot)
def mortar(x, y, s=1): return g(path('M-70,-30 L70,-30 L50,50 Q0,70 -50,50 Z', '#c9ced8') + ''.join(leaf(-30 + i * 30, -38, 20, 8, -30 + i * 40) for i in range(3)) + line([(20, -36), (70, -100)], 14, 'stroke="#8f8f98"'), x, y, s)

put(M, 'roots.0', title('One salt, three results') + jar(340, 120, 120, 120, '#fff') + T(400, 290, 'salt', 's') +
    ''.join(arrow(*a) for a in ((350, 250, 190, 340), (400, 250, 400, 340), (450, 250, 610, 340))) +
    ellipse if False else title('One salt, three results') + jar(340, 100, 120, 110, '#fff') + T(400, 262, 'salt', 's') +
    ''.join(arrow(*a) for a in ((340, 240, 190, 350), (400, 280, 400, 350), (460, 240, 610, 350))) +
    el(150, 430, 90, 28, '#fff') + circ(120, 415, 16, YEL) + circ(165, 410, 18, '#e8743b') + circ(185, 428, 12, GREEN) + T(150, 500, 'in food', 's') +
    rect(330, 390, 140, 80, '#e6f4fb', 12) + wire([(400, 470), (400, 520)], 4) + wire([(400, 390), (400, 365)], 4) + T(400, 560, 'in a hospital drip', 's') +
    f'<path d="M660,520 L660,430" stroke="#6b8f3a" stroke-width="6" fill="none"/>' + path('M660,440 q-60,-10 -70,40 q40,10 70,-40', '#9bb06a') + path('M660,430 q50,-20 70,30 q-40,20 -70,-30', '#9bb06a') + rect(610, 520, 100, 22, '#8b5a2b', 4) + T(660, 575, 'too much: wilts', 's'))
put(M, 'term.1', title('Keep out: danger') + bottle(130, 190, 150, 230, '#8f6bd1', True) + warn(205, 335, 1.2) + g(poly([(-30, -72), (30, -72), (72, -30), (72, 30), (30, 72), (-30, 72), (-72, 30), (-72, -30)], RED) + rect(-24, -8, 48, 46, '#fff', 14) + ''.join(rect(-24 + k * 12, -48 + (k % 2) * 4, 10, 48, '#fff', 5) for k in range(4)), 560, 290, 1.6) + T(560, 500, 'STOP: do not touch', 's') + T(205, 470, 'keep it closed', 's'))
put(M, 'term.2', title('Salt, sugar, water') + jar(70, 230, 150, 180, '#fff', 'salt') + jar(325, 230, 150, 180, '#f6efe0', 'sugar') + jar(580, 230, 150, 180, '#8ec5e8', 'water') + cap('Everyday things; amount matters', 540).replace('"s"', '"s"'))
put(M, 'term.3', title('Read it at eye level') + path('M300,210 L500,210 L470,480 L330,480 Z', '#e6f4fb') + ''.join(thin(330 + k * 3, 250 + k * 45, 400, 250 + k * 45, INK, 3) for k in range(5)) + path('M312,330 L488,330 L470,480 L330,480 Z', '#8ec5e8') + ''.join(T(440, 262 + k * 45, str(v), 's', 'start') for k, v in enumerate((20, 15, 10, 5))) + g(path('M-70,0 Q0,-60 70,0 Q0,60 -70,0 Z', '#fff') + circ(0, 0, 24, '#4a6fa5') + dot(0, 0, 10), 130, 330) + dashed([(210, 330), (330, 330)], RED, 4) + T(130, 420, 'eye level', 's') + cap('Look straight at the mark, not down at it', 560))
b = f'<rect x="200" y="360" width="400" height="90" rx="14" fill="#c9ced8" class="o"/>' + rect(300, 375, 200, 50, '#e6f4fb', 6) + T(400, 412, '1 g', 't') + paperclip(400, 335, 1.4)
put(M, 'term.4', title('A paper clip is about 1 gram') + b + g(el(0, 0, 30, 12, '#fff') + circ(0, -10, 5, '#fff'), 690, 330) + T(690, 380, 'one tiny pinch', 's') + T(690, 410, 'of powder', 's') + cap('1 milligram is 1000 times lighter than a gram', 540))
put(M, 'term.5', title('Dose with the cup') + bottle(160, 190, 150, 250, '#e8a46a', True) + T(235, 345, 'syrup', 's') + path('M470,260 L620,260 L600,460 L490,460 Z', '#e6f4fb') + path('M485,360 L605,360 L600,460 L490,460 Z', '#e8a46a') + ''.join(thin(490 + k * 2, 300 + k * 40, 545, 300 + k * 40, INK, 3) + T(630, 308 + k * 40, str(v), 's', 'start') for k, v in enumerate((15, 10, 5))) + cap('Use the cup that comes with it, not a kitchen spoon', 560))
atoms = [(400, 300, '#6b6b78'), (460, 265, '#6b6b78'), (460, 195 + 70, '#6b6b78')]
hexa = [(400 + 80 * math.cos(math.radians(60 * k - 30)), 300 + 80 * math.sin(math.radians(60 * k - 30))) for k in range(6)]
b = ''.join(thin(*hexa[k], *hexa[(k + 1) % 6], INK, 6) for k in range(6)) + thin(*hexa[0], hexa[0][0] + 70, hexa[0][1] + 40, INK, 6) + thin(*hexa[3], hexa[3][0] - 70, hexa[3][1] - 40, INK, 6) + thin(*hexa[1], hexa[1][0], hexa[1][1] + 70, INK, 6)
b += ''.join(circ(x, y, 22, '#6b6b78') for x, y in hexa) + circ(hexa[0][0] + 70, hexa[0][1] + 40, 22, RED) + circ(hexa[3][0] - 70, hexa[3][1] - 40, 22, RED) + circ(hexa[1][0], hexa[1][1] + 70, 16, '#fff')
put(M, 'term.6', title('A molecule, drawn huge') + b + T(400, 470, 'grey: carbon   red: oxygen   white: hydrogen', 's') + cap('In real life far too small to see', 540))
b = ''.join(f'<rect x="{x}" y="260" width="{w}" height="70" fill="{c}" stroke="{INK}" stroke-width="4"/>' for x, w, c in ((80, 200, '#d8dde4'), (280, 220, '#a8d98a'), (500, 220, '#e8593b')))
put(M, 'term.8', title('How much? The dose decides') + b + T(180, 305, 'nothing', 's') + T(390, 305, 'helps', 's') + T(610, 305, 'harms', 's') + arrow(80, 400, 720, 400) + T(80, 445, 'small dose', 's', 'start') + T(720, 445, 'large dose', 's', 'end'))
put(M, 'term.9', title('Read the label') + bottle(280, 120, 240, 330, '#e8a46a', True) + T(400, 295, 'name', 's') + T(400, 325, 'dose', 's') + T(400, 355, 'date', 's') + cap('Name, how much, and the last date to use it', 560))
put(M, 'term.10', title('A date on the packet') + rect(150, 180, 500, 250, '#e6f4fb', 12) + pillstrip(190, 230, 5) + rect(150, 380, 500, 50, '#d8dde4', 6) + T(400, 415, 'USE BEFORE  06 / 2027', 's') + cap('Check the date printed on the edge', 520))
kid = lambda x, rot: g(el(0, 0, 48, 90, '#c45a4a') + el(-26 * (1 if rot < 0 else -1), 0, 14, 26, CREAM) , x, 250, 1, rot)
put(M, 'term.15', title('Kidneys filter the blood') + kid(300, 15) + kid(500, -15) + wire([(300, 330), (380, 440)], 6, '#d9b04a') + wire([(500, 330), (420, 440)], 6, '#d9b04a') + path('M375,440 L425,440 Q440,530 400,530 Q360,530 375,440 Z', '#f0c36a') + T(150, 260, 'two kidneys', 's') + T(560, 500, 'bladder', 's') + cap('Waste and extra medicine leave as urine', 580))
b = ''
for i, (w, lab) in enumerate(((400, '0 h'), (200, '1 h'), (100, '2 h'), (50, '3 h'))):
    b += rect(150, 140 + i * 105, w, 60, '#8ec5e8', 6) + circ(90, 170 + i * 105, 26, '#fff') + wire([(90, 170 + i * 105), (90, 154 + i * 105)], 3) + wire([(90, 170 + i * 105), (102 + (i * 5), 170 + i * 105)], 3) + T(150 + w + 20, 182 + i * 105, lab, 's', 'start')
put(M, 'term.16', title('Half is gone every hour') + b + cap('An example: the amount in the body halves each time', 575))
b = ''.join(rect(60 + (i % 7) * 40, 120 + (i // 7) * 40, 36, 36, '#fff', 3) + T(78 + (i % 7) * 40, 146 + (i // 7) * 40, str(i + 1), 's').replace('class="s"', 'class="s" style="font-size:14px"') for i in range(21))
b += rect(60, 100, 276, 22, RED, 3) + path('M500,260 L640,260 L620,480 L520,480 Z', '#e6f4fb') + path('M512,400 L628,400 L620,480 L520,480 Z', '#8ec5e8') + ''.join(g(path('M0,-14 C-10,0 -10,10 0,12 C10,10 10,0 0,-14 Z', '#8ec5e8'), 570, 190 + k * 24) for k in range(2)) + T(570, 540, 'glass', 's')
put(M, 'term.17', title('Drop by drop, day by day') + b + T(200, 340, 'a drop each day', 's') + arrow(340, 220, 480, 220) + cap('Small amounts can add up in the body', 580))
b = ground(400, '#c9b17a') + f'<rect x="0" y="400" width="800" height="200" fill="#c9b17a"/>' + rect(0, 460, 800, 140, '#9a9aa5', 0) + ''.join(dot(40 + (k * 83) % 760, 480 + (k * 37) % 100, 5, '#6b6b78') for k in range(20))
b += rect(380, 250, 40, 160, '#4a6fa5', 4) + rect(340, 230, 120, 30, '#4a6fa5', 6) + wire([(340, 245), (300, 290)], 12, '#4a6fa5') + wire([(400, 410), (400, 540)], 10, '#4a6fa5') + path('M280,310 q10,20 0,30 q-10,-10 0,-30 Z', '#8ec5e8') + T(580, 540, 'rock layer', 's') + T(580, 190, 'hand pump', 's')
put(M, 'term.18', sky() + b + title('Water from below, through rock') + rect(150, 552, 500, 40, CREAM, 8) + cap('Some rock gives natural poisons to deep water', 580))
b = rect(160, 130, 480, 330, '#e8e1d0', 6) + ''.join(path(f'M{200 + i * 90},{150 + (i % 2) * 50} q30,20 10,60 q-20,-20 -10,-60 Z', '#c8d2a0') for i in range(5)) + ''.join(el(230 + i * 85, 390 + (i % 3) * 20, 32, 16, '#cdbfa3') for i in range(5)) + warn(560, 200, 1.2) + T(400, 520, 'old paint peels off in flakes', 's')
put(M, 'term.19', title('Flaking paint') + b + cap('Dust from old paint can hold poisons', 570))
b = rect(120, 190, 300, 200, '#e6f4fb', 12) + rect(140, 220, 260, 40, '#4aa3df', 4) + T(270, 330, 'medicine', 't') + rect(470, 150, 220, 330, '#fff', 4) + ''.join(thin(490, 190 + k * 26, 670, 190 + k * 26, '#8f8f98', 4) for k in range(10)) + T(580, 135, 'leaflet: effects', 's')
put(M, 'term.20', title('Read the leaflet') + b + cap('It lists what the medicine does and what can go wrong', 560))
b = rect(100, 180, 600, 18, '#8b5a2b', 3) + rect(100, 360, 600, 18, '#8b5a2b', 3) + ''.join(bottle(130 + i * 90, 100 + (0), 50, 80, [BLUE, GREEN, YEL, ORG, '#9b6bd1', '#e8a4c0'][i], True) .replace('y=', 'y=') for i in range(6) if False)
b = rect(80, 190, 640, 16, '#8b5a2b', 3) + rect(80, 380, 640, 16, '#8b5a2b', 3) + ''.join(g(rect(-15, 0, 30, 14, '#aeb4bf', 3) + rect(-22, 14, 44, 60, [BLUE, GREEN, YEL, ORG, PUR, '#e8a4c0'][i % 6], 8) + rect(-16, 32, 32, 22, '#fff', 2), 140 + i * 100, 120) for i in range(7)) + ''.join(g(rect(-15, 0, 30, 14, '#aeb4bf', 3) + rect(-22, 14, 44, 60, [PUR, '#e8a4c0', BLUE, GREEN, YEL, ORG][i % 6], 8) + rect(-16, 32, 32, 22, '#fff', 2), 140 + i * 100, 310) for i in range(7))
put(M, 'term.22', title('A hospital medicine shelf') + b + cap('Every vial carries a label', 570))
b = circ(400, 300, 210, '#e6f4fb') + ''.join(bact(400 + dx, 300 + dy, 1, r, '#7ab648') for dx, dy, r in ((-80, -70, 20), (70, -40, -30), (-30, 40, 70), (90, 80, 10), (-110, 60, -20), (20, -110, 80)))
put(M, 'term.23', title('Under a microscope: rod-shaped cells') + b + T(400, 565, 'bacteria in a magnified drop', 's'))
b = path('M0,400 Q400,320 800,400 L800,600 L0,600 Z', '#f2c9a0') + virus(400, 200, 40) + arrow(400, 260, 400, 340) + ''.join(circ(150 + k * 100, 380, 0, '#fff') for k in range(0)) + T(400, 520, 'a cell', 't') + T(580, 195, 'virus with spikes', 's', 'start') + arrow(575, 190, 460, 200)
put(M, 'term.24', title('A virus enters a cell') + b + T(400, 575, 'It gets in and uses the cell to make more of itself', 's'))
put(M, 'term.25', title('Antibiotics: for bacteria only') + pillstrip(60, 130, 3) + bact(540, 200, 1.2, 20) + tick(640, 200) + virus(540, 400, 34) + cross(640, 400) + T(540, 280, 'bacterium', 's') + T(540, 480, 'virus', 's') + T(200, 260, 'antibiotic tablets', 's') + cap('They can stop bacteria; they do not work on viruses', 570))
b = circ(400, 300, 190, '#e6f4fb') + virus(310, 250, 30) + bact(470, 340, 1.1, -25) + T(310, 330, 'virus', 's') + T(480, 395, 'bacterium', 's')
put(M, 'term.28', title('Two different germs') + b + cap('Much smaller; viruses are smaller than bacteria', 570))
put(M, 'term.29', title('Old knowledge, written on palm leaf') + ''.join(g(rect(-190, -30, 380, 60, '#d9c27a', 6) + ''.join(thin(-170, -12 + k * 12, 170, -12 + k * 12, '#6b4a1a', 2) for k in range(3)), 250, 220 + i * 80, 1, -4 + i * 3) for i in range(3)) + path('M500,380 Q580,330 660,380 L650,460 Q580,500 510,460 Z', '#c9ced8') + ''.join(leaf(530 + i * 40, 372, 22, 9, -20 + i * 25) for i in range(4)) + T(580, 530, 'bowl of herbs', 's') + T(250, 500, 'palm leaf text', 's'))
put(M, 'term.30', title('A palm-leaf book and a grinding stone') + g(''.join(rect(-170, -20 + i * 16, 340, 12, '#d9c27a', 3) for i in range(5)) + wire([(-120, -30), (-120, 70)], 5, '#8b2a2a'), 250, 260) + g(path('M-100,0 L100,0 L80,60 Q0,90 -80,60 Z', '#8f8f98') + el(0, 0, 100, 18, '#b4b8c2') + ''.join(circ(-30 + i * 30, 0, 9, '#6b8f3a') for i in range(3)) + rect(40, -60, 70, 28, '#6b6b78', 14), 560, 360) + T(250, 400, 'palm-leaf book', 's') + T(560, 480, 'stone grinding bowl', 's'))
put(M, 'term.31', title('A scroll and a mortar') + g(rect(-120, -120, 240, 240, '#f3e2b8', 6) + ''.join(thin(-90, -80 + k * 30, 90, -80 + k * 30, '#8b6a3a', 3) for k in range(6)) + el(0, -120, 126, 14, '#d9b86a') + el(0, 120, 126, 14, '#d9b86a'), 230, 300) + mortar(570, 360, 1.3) + T(230, 500, 'scroll', 's') + T(570, 500, 'mortar and pestle', 's'))
put(M, 'term.32', title('Tiny bottles, tiny drops') + ''.join(bottle(90 + i * 80, 280, 50, 100, [BLUE, GREEN, YEL, ORG, PUR][i], True) for i in range(5)) + g(rect(-12, -40, 24, 80, '#e6f4fb', 8) + path('M-8,-40 Q0,-90 8,-40 Z', '#e8593b') + path('M0,45 C-8,58 -8,68 0,70 C8,68 8,58 0,45 Z', '#8ec5e8'), 640, 300, 1.4) + T(640, 440, 'dropper', 's') + cap('Very small amounts of liquid', 560))
put(M, 'term.34', title('Look the same, are they?') + ''.join(circ(260 + k * 280, 300, 90, '#fff') + thin(180 + k * 280, 300, 340 + k * 280, 300, '#c9ced8', 4) for k in range(2)) + qmark(400, 330, 110) + cap('Two tablets can look exactly alike', 530))
b = rect(40, 230, 720, 18, '#8b5a2b', 4) + ''.join(bottle(90 + i * 110, 120, 60, 90, [BLUE, GREEN, YEL, ORG][i % 4], True) for i in range(5)) + warn(660, 140, 1.3) + T(770, 225, 'keep up high', 's', 'end')
put(M, 'term.35', title('Up high and shut') + b + rect(40, 440, 720, 18, '#8b5a2b', 4) + T(400, 500, 'low shelf: keep it empty', 's') + T(400, 320, 'high shelf: medicines and cleaners', 's') + cap('Medicines and cleaners: closed, high, away', 575))
b = rect(300, 340, 200, 190, '#8f8f98', 10) + el(400, 340, 100, 18, '#5a5a66') + ''.join(circ(400 + dx, 250 + dy, r, '#b8bcc6') for dx, dy, r in ((0, 0, 70), (-60, -40, 55), (70, -30, 60), (10, -110, 55), (-50, -110, 40)))
put(M, 'term.36', title('Fumes from a bucket') + b + T(400, 580, 'Mixing cleaners can make a harmful gas', 's') + T(620, 200, 'do not breathe it', 's'))
b = rect(260, 80, 280, 440, '#2a2f45', 40) + rect(290, 140, 220, 320, '#d6f0ff', 10) + T(400, 250, '112', 't').replace('class="t"', 'class="t" style="font-size:80px"') + circ(400, 380, 30, GREEN) + rect(380, 372, 40, 16, '#fff', 4) + T(400, 330, 'emergency', 's')
put(M, 'term.37', title('In an emergency call') + b + cap('112 works across India', 570))
b = wire([(80, 440), (720, 440)], 4) + ''.join(thin(80 + k * 64, 430, 80 + k * 64, 450, INK, 3) for k in range(11)) + path('M80,380 L400,380 L400,250 L720,250', 'none', 8, ORG) + dashed([(400, 250), (400, 440)], RED, 4) + T(400, 480, 'harm begins here', 's') + T(240, 345, 'no harm seen', 's') + T(560, 215, 'harm', 's') + T(80, 520, 'less', 's', 'start') + T(720, 520, 'more', 's', 'end')
put(M, 'term.38', title('A step where harm begins') + b + cap('Amount of the substance', 575))
b = arrow(100, 500, 100, 100).replace('class="o"', 'class="o"') + arrow(100, 500, 700, 500) + path('M130,470 Q300,460 400,300 T620,470', 'none', 7, BLUE) + qmark(400, 250, 70) + T(400, 550, 'dose', 's') + T(60, 300, 'effect', 's', 'end')
put(M, 'term.39', title('Up, then down?') + b)
put(M, 'term.40', title('A warm ginger drink') + path('M300,260 L500,260 L480,450 Q400,480 320,450 Z', '#e8a46a') + path('M500,300 q50,0 50,50 q0,50 -40,50', 'none', 8) + ''.join(path(f'M{360 + k * 40},230 q-14,-20 0,-40 q14,-20 0,-40', 'none', 5, '#b4b8c2') for k in range(3)) + g(el(0, 0, 40, 28, '#e9c46a') + el(0, 0, 18, 12, '#f4dc8e'), 200, 430) + g(el(0, 0, 40, 28, '#e9c46a') + el(0, 0, 18, 12, '#f4dc8e'), 260, 480) + T(230, 530, 'ginger', 's') + qmark(650, 360, 130) + cap('Does it work as a medicine? Test it fairly.', 575))
# ---- medicines expl ----
def shelf(x, y, w, items, lab):
    return rect(x, y + 80, w, 16, '#8b5a2b', 3) + ''.join(bottle(x + 30 + i * 70, y, 50, 80, c, True) for i, c in enumerate(items)) + T(x + w / 2, y + 140, lab, 's')
put(M, 'expl.0', title('One bottle, two shelves') + shelf(40, 200, 330, [BLUE, GREEN, YEL, ORG], 'medicines') + shelf(430, 200, 330, [RED, PUR, '#e8a4c0', '#6b6b78'], 'poisons') + dashed([(180, 190), (300, 150), (560, 150), (610, 190)], PUR, 4) + T(400, 120, 'the same thing can move', 's') + cap('A medicine becomes a poison if the dose is too big', 540))
put(M, 'expl.1', title('Tiny amounts matter') + rect(40, 330, 260, 80, '#c9ced8', 14) + rect(70, 345, 130, 50, '#e6f4fb', 6) + T(135, 380, '1 g', 't') + paperclip(170, 310, 1.2) + T(170, 450, 'a paper clip', 's') + g(el(0, 0, 40, 14, '#fff') + circ(0, -12, 6, '#fff'), 400, 390) + T(400, 450, 'a few milligrams', 's') + T(400, 480, '(1000 times lighter)', 's') + path('M520,260 L700,260 L680,440 L540,440 Z', '#e6f4fb') + path('M532,390 L688,390 L680,440 L540,440 Z', '#8ec5e8') + ''.join(thin(545 + k * 2, 300 + k * 45, 600, 300 + k * 45, INK, 3) for k in range(3)) + T(610, 480, 'dosing cup', 's') + cap('Doses are measured carefully, in small units', 560))
b = ''
for i, (r, f, lab) in enumerate(((14, '#4aa3df', 'smile'), (40, '#f6c744', 'neutral'), (80, '#e8593b', 'warning'))):
    cx = 160 + i * 240; b += path(f'M{cx - r * 1.6},430 Q{cx},{430 - r * 2.3} {cx + r * 1.6},430 Z', '#fff') + T(cx, 480, ['a pinch', 'a spoon', 'a full bowl'][i], 's')
b += g(circ(0, 0, 36, '#a8d98a') + dot(-12, -8, 4) + dot(12, -8, 4) + path('M-16,10 Q0,26 16,10', 'none', 4), 160, 250) + g(circ(0, 0, 36, '#f6e08a') + dot(-12, -8, 4) + dot(12, -8, 4) + wire([(-14, 14), (14, 14)], 4), 400, 250) + warn(640, 250, 1.6)
put(M, 'expl.2', title('The same salt, more and more') + b + cap('A pinch: fine. A bowl: dangerous.', 555))
bars = lambda y, a, b_, c, lab: rect(80, y, a, 70, '#d8dde4', 0) + rect(80 + a, y, b_, 70, '#a8d98a', 0) + rect(80 + a + b_, y, c, 70, '#e8593b', 0) + T(80, y - 12, lab, 's', 'start')
put(M, 'expl.3', title('A safe zone can be wide or narrow') + bars(160, 120, 340, 260, 'Medicine A: wide helpful zone') + bars(330, 280, 70, 370, 'Medicine B: narrow helpful zone') + T(400, 460, 'grey: does nothing    green: helps    red: harms', 's') + arrow(80, 520, 720, 520) + T(400, 565, 'bigger dose', 's'))
b = arrow(80, 520, 80, 100) + arrow(80, 520, 740, 520) + f'<rect x="80" y="260" width="660" height="120" fill="#a8d98a" opacity=".6"/><rect x="80" y="100" width="660" height="80" fill="#e8593b" opacity=".5"/>'
b += path('M90,500 L170,300 L230,420 L310,290 L370,400 L450,280 L510,380 L590,270 L650,360', 'none', 5, BLUE) + path('M90,510 L130,420 L170,430 L230,320 L270,330 L340,220 L380,230 L440,140 L480,150 L540,110', 'none', 5, RED)
put(M, 'expl.6', title('Spacing doses') + b + T(430, 335, 'helpful band', 's') + T(430, 150, 'too much', 's') + T(420, 560, 'time', 's') + T(40, 300, 'in body', 's', 'start') + cap('Blue: doses spaced out.  Red: too close together.', 585))
put(M, 'expl.9', title('From poison arrow to hospital') + poly([(80, 300), (150, 270), (150, 330)], '#6b6b78') + wire([(150, 300), (240, 300)], 6) + g(wire([(0, 70), (0, -50)], 6) + wire([(-90, -50), (90, -50)], 6) + wire([(-90, -50), (-110, 10), (-70, 10), (-90, -50)], 3) + wire([(90, -50), (70, 10), (110, 10), (90, -50)], 3) + path('M-120,10 Q-90,34 -60,10 Z', '#e6f4fb') + path('M60,10 Q90,34 120,10 Z', '#e6f4fb') + path('M-30,70 L30,70', 'none', 6), 330, 300) + wire([(420, 300), (480, 300)], 6) + circ(520, 300, 36, '#e6f4fb') + wire([(546, 326), (586, 366)], 8) + wire([(556, 300), (600, 300)], 6) + g(rect(-60, -14, 120, 28, '#e6f4fb', 6) + rect(60, -3, 60, 6, '#8f8f98', 2) + rect(-76, -22, 16, 44, '#8f8f98', 4) + rect(-92, -4, 16, 8, '#8f8f98', 2), 680, 300) + T(150, 390, 'dark tip', 's') + T(330, 390, 'measure it', 's') + T(520, 430, 'look closely', 's') + T(680, 390, 'syringe', 's') + cap('Studying a poison can lead to a useful medicine', 540))
def petalflower(x, y, s=1): return g(''.join(el(0, -26, 14, 26, '#e8a4c0', k * 72) for k in range(5)) + circ(0, 0, 10, YEL) + path('M0,10 L0,90', 'none', 5, '#6b8f3a'), x, y, s)
b = petalflower(130, 180, 1.2) + g(path('M-50,60 Q0,0 60,-60', 'none', 5, '#8b5a2b') + ''.join(leaf(-30 + i * 22, 38 - i * 24, 24, 6, -50) for i in range(4)) + ''.join(leaf(-22 + i * 22, 30 - i * 24, 24, 6, 30) for i in range(4)), 400, 190, 1.2) + g(''.join(path(f'M0,{40 - k * 30} l-30,-14 M0,{40 - k * 30} l30,-14', 'none', 4, '#7a9a8a') for k in range(4)) + path('M0,60 L0,-70', 'none', 5, '#7a9a8a'), 660, 190, 1.2)
b += ''.join(arrow(x, 300, x, 380) for x in (130, 400, 660)) + ''.join(bottle(x - 35, 400, 70, 80, c, True) for x, c in ((130, BLUE), (400, '#f2a516'), (660, GREEN))) + T(130, 295, 'pink periwinkle', 's').replace('y="295"', 'y="305"') + T(400, 305, 'willow twig', 's') + T(660, 305, 'wormwood sprig', 's') + T(130, 520, 'for cancer', 's') + T(400, 520, 'for pain', 's') + T(660, 520, 'for malaria', 's')
put(M, 'expl.10', title('Plants that gave us medicines') + b)
steps = [('a dish of cells', 130), ('a mouse', 230), ('one adult volunteer', 330), ('a group of patients', 430)]
b = ''.join(rect(60 + i * 170, 480 - i * 90, 170, 90 + i * 90, ['#e8f4ea', '#d6ecd0', '#c4e4bb', '#aedba0'][i], 4) + T(145 + i * 170, 470 - i * 90, str(i + 1), 't') for i in range(4))
ic = circ(145, 410, 26, '#e6f4fb') + ''.join(dot(135 + k * 10, 405 + (k % 2) * 8, 4, GREEN) for k in range(3))
ic += g(el(0, 0, 34, 22, '#c9c2b8') + circ(34, -8, 12, '#c9c2b8') + wire([(-34, 0), (-62, 14)], 3), 315, 320) + qmark(315, 285, 56)
ic += g(circ(0, 0, 18, '#f2c9a0'), 485, 210) if False else dot(485, 230, 16, '#f2a516')
ic += ''.join(dot(650 + (k % 3) * 28, 140 + (k // 3) * 28, 11, '#f2a516') for k in range(9))
put(M, 'expl.11', title('Testing a new medicine, step by step') + b + ic + T(145, 450, 'dish of cells', 's').replace('y="450"', 'y="548"') + T(315, 548, 'mouse', 's') + T(485, 548, 'one adult', 's') + T(655, 548, 'a group', 's'))
b = bact(190, 280, 2.4, 0, '#c8e0a0') + rect(60, 190, 260, 20, '#8b5a2b', 4) if False else ''
b = el(200, 300, 130, 70, '#c8e0a0') + el(200, 300, 110, 52, '#e8f4d8') + ''.join(dot(160 + k * 26, 300 + (k % 2) * 14, 7, '#7ab648') for k in range(4)) + g(rect(-30, -14, 60, 28, '#fff', 14) + thin(0, -14, 0, 14, '#c9ced8', 3), 60, 210, 1.3, 30) + arrow(100, 235, 150, 262) + T(200, 420, 'bacterium: the wall is broken', 's')
b += rect(520, 190, 240, 230, '#f2c9a0', 40) + virus(640, 305, 28) + g(rect(-30, -14, 60, 28, '#fff', 14), 460, 210, 1.3, -30) + arrow(500, 235, 545, 262) + cross(610, 240, 10) + T(640, 450, 'virus inside a human cell', 's') + T(640, 480, 'the tablet bounces off', 's')
put(M, 'expl.12', title('A tablet that works on one, not the other') + b + cap('Antibiotics work on bacteria. Viruses need other medicines.', 560))
b = g(circ(0, 0, 60, '#f2a4a4') + dot(-18, -10, 6) + dot(18, -10, 6) + path('M-18,20 Q0,34 18,20', 'none', 4), 180, 300) + rect(300, 160, 150, 190, '#fff', 4) + T(375, 200, 'WANTED', 's') + circ(375, 275, 24, PUR) + ''.join(thin(375 + 24 * math.cos(a), 275 + 24 * math.sin(a), 375 + 38 * math.cos(a), 275 + 38 * math.sin(a), INK, 3) for a in [k * math.pi / 4 for k in range(8)]) + dashed([(240, 300), (300, 270)], INK, 3)
b += virus(620, 330, 26) + g(circ(0, 0, 60, '#f2a4a4') + dot(-18, -10, 6) + dot(18, -10, 6) + path('M-18,25 Q0,10 18,25', 'none', 4), 620, 190, .6) if False else ''
b += g(circ(0, 0, 60, '#f2a4a4') + dot(-18, -10, 6) + dot(18, -10, 6) + path('M-18,20 Q0,34 18,20', 'none', 4), 640, 440) + circ(520, 450, 24, PUR) + ''.join(thin(520 + 24 * math.cos(a), 450 + 24 * math.sin(a), 520 + 38 * math.cos(a), 450 + 38 * math.sin(a), INK, 3) for a in [k * math.pi / 4 for k in range(8)]) + arrow(540, 450, 580, 450) + T(520, 520, 'the germ arrives later', 's') + T(640, 380, 'I know you!', 's') + T(180, 400, 'defender cell studies', 's') + T(180, 430, 'the picture', 's')
put(M, 'expl.13', title('The body remembers a germ') + b + cap('Next time it is recognised at once', 570))
b = rect(40, 380, 720, 20, '#8b5a2b', 4) + mortar(130, 330, 1) + jar(250, 260, 90, 110, '#e8a46a') + pillstrip(390, 320, 2) + g(rect(-22, 0, 44, 60, '#e6f4fb', 8) + rect(-14, -14, 28, 16, '#aeb4bf', 3) + ''.join(circ(-8 + (k % 2) * 16, 30 + (k // 2) * 14, 4, '#fff') for k in range(4)), 660, 320)
put(M, 'expl.14', T(400, 150, 'How do we know?', 't') .replace('class="t"', 'class="t" style="font-size:44px"') + b + T(130, 440, 'herbs', 's') + T(295, 440, 'mineral powders', 's') + T(450, 440, 'tablets', 's') + T(660, 440, 'sugar pills', 's') + cap('Fair tests tell what really works', 540))
b = rect(40, 140, 320, 14, '#8b5a2b', 3) + rect(40, 300, 320, 14, '#8b5a2b', 3) + ''.join(bottle(70 + i * 80, 60, 50, 80, c, True) for i, c in enumerate((BLUE, GREEN, YEL))) + g(rect(-24, 0, 48, 60, '#e6f4fb', 8), 100, 230) + T(200, 370, 'cleaners: high, shut, in own bottle', 's')
b += rect(440, 140, 320, 14, '#8b5a2b', 3) + bottle(520, 180, 60, 120, '#4aa3df', True) + bottle(620, 180, 60, 120, '#4aa3df', True) if False else ''
b = g(rect(50, 120, 330, 16, '#8b5a2b', 3) + ''.join(bottle(80 + i * 90, 40, 56, 80, c, True) for i, c in enumerate((BLUE, GREEN, YEL))) + T(215, 175, 'cleaners: high, shut,', 's') + T(215, 205, 'in their own bottles', 's') + rect(50, 240, 330, 220, '#e6efd6', 10) + T(215, 360, 'kitchen / bathroom', 's'), 0, 60) 
b += bottle(500, 220, 90, 170, '#5aa8f0', False) + cross(545, 305, 70) + T(545, 440, 'never pour cleaner', 's') + T(545, 470, 'into a drink bottle', 's')
put(M, 'expl.16', title('Store cleaners safely') + b + cap('A drink bottle can fool a child', 560))
def mini_graph(x, kind):
    b = arrow(x, 470, x, 170) + arrow(x, 470, x + 200, 470)
    if kind == 0: b += path(f'M{x + 5},440 L{x + 80},440 Q{x + 120},430 {x + 190},200', 'none', 6, BLUE)
    if kind == 1: b += path(f'M{x + 5},465 L{x + 190},200', 'none', 6, BLUE)
    if kind == 2: b += path(f'M{x + 5},400 Q{x + 40},500 {x + 80},440 Q{x + 150},350 {x + 195},180', 'none', 6, BLUE)
    return b + qmark(x + 100, 250, 56)
put(M, 'expl.21', title('Three ways effect can follow dose') + mini_graph(40, 0) + mini_graph(300, 1) + mini_graph(560, 2) + T(140, 520, 'flat, then up', 's') + T(400, 520, 'steady rise', 's') + T(660, 520, 'dips first, then up', 's') + cap('Which one fits? We must test.', 570))

# ======================= maps and directions L4 =======================
P = 'sci.planet-earth.maps-and-directions.L4'
def streetmap(x, y, w, h):
    b = rect(x, y, w, h, '#eef3e0', 6)
    for k in range(1, 4): b += rect(x, y + h * k / 4 - 7, w, 14, '#fff', 0) + rect(x + w * k / 4 - 7, y, 14, h, '#fff', 0)
    b += ''.join(rect(x + 14 + i * w / 4, y + 14 + j * h / 4, w / 4 - 36, h / 4 - 36, ['#e8c9a8', '#c9d8e8', '#e8d8a8'][(i + j) % 3], 3) for i in range(4) for j in range(4) if (i + j) % 2 == 0)
    return b
def ruler(x, y, w, ticks=10):
    return rect(x, y, w, 46, '#f2d27a', 4) + ''.join(thin(x + k * w / ticks, y, x + k * w / ticks, y + (26 if k % 5 == 0 else 16), INK, 3) for k in range(ticks + 1))
def scalebar(x, y, w, labs):
    b = ''.join(f'<rect x="{x + i * w / 2}" y="{y}" width="{w / 2}" height="16" fill="{"#fff" if i % 2 else INK}" stroke="{INK}" stroke-width="3"/>' for i in range(2))
    return b + ''.join(T(x + i * w / 2, y + 44, l, 's') for i, l in enumerate(labs))
put(P, 'term.0', title('Map distance and real distance') + streetmap(110, 100, 580, 300) + ruler(110, 410, 300) + arrow(110, 475, 190, 475) + T(150, 520, '1 cm on the map', 's') + T(560, 475, '= 50 m on the street', 's') + wire([(110, 175), (140, 175)], 8, RED) + wire([(110, 410), (140, 410)], 8, RED))
put(P, 'term.1', title('The scale bar') + streetmap(60, 90, 680, 340) + rect(480, 340, 250, 80, '#fff', 6) + scalebar(500, 355, 200, ['0', '50', '100 m']) + cap('Measure the bar, then measure the map', 540))
def gridmap(x, y, cw, ch, cols, rows, hl=None):
    b = streetmap(x, y, cw * cols, ch * rows) + ''.join(thin(x + i * cw, y, x + i * cw, y + ch * rows, '#6b6b78', 2) for i in range(cols + 1)) + ''.join(thin(x, y + j * ch, x + cw * cols, y + j * ch, '#6b6b78', 2) for j in range(rows + 1))
    b += ''.join(T(x + cw * (i + .5), y - 10, 'ABCDEFGH'[i], 's') for i in range(cols)) + ''.join(T(x - 22, y + ch * (j + .6), str(j + 1), 's') for j in range(rows))
    return b
put(P, 'term.2', title('A map with a grid') + gridmap(130, 110, 90, 70, 6, 6) + cap('Letters across the top, numbers down the side', 580).replace('580', '580'))
b = gridmap(130, 110, 90, 70, 6, 6) + f'<rect x="{130 + 180}" y="{110 + 210}" width="90" height="70" fill="{RED}" opacity=".55" stroke="{INK}" stroke-width="4"/>' + T(130 + 225, 110 + 258, 'C4', 't') + arrow(130 + 225, 80, 130 + 225, 105) if False else ''
b = gridmap(130, 110, 90, 70, 6, 6) + f'<rect x="310" y="320" width="90" height="70" fill="{RED}" opacity=".6" stroke="{INK}" stroke-width="4"/>' + T(355, 367, 'C4', 't') + path('M355,100 L355,120', 'none', 5, RED) + wire([(130, 355), (310, 355)], 6, PUR) + wire([(355, 110), (355, 320)], 6, PUR)
put(P, 'term.3', title('Find square C4') + b + cap('Go along to C, then down to 4', 580))
b = ''.join(f'<path d="M{400 + dx * r},{300 + dy * r} " />' for dx, dy, r in ()) 
rings = ''
for k, (rx, ry, h) in enumerate(((50, 38, 300), (100, 76, 200), (170, 128, 100), (260, 190, 0))):
    rings = path(f'M{400 - rx},{300} C{400 - rx},{300 - ry * 1.3} {400 + rx},{300 - ry * 1.3} {400 + rx},{300} C{400 + rx},{300 + ry * 1.3} {400 - rx},{300 + ry * 1.3} {400 - rx},{300} Z', ['#b8d49a', '#cfe0a8', '#e2ecb8', '#eef3d0'][3 - k] if False else ['#c9a66b', '#d8bb83', '#e2d29c', '#eef3d0'][k], 4) + rings
rings = rings
put(P, 'term.4', title('A hill from above') + rings + T(400, 305, '300', 's') + T(400 + 100 - 4, 305, '200', 's').replace('x="496"', 'x="480"') + T(400 + 170, 305, '100', 's').replace('x="570"', 'x="555"') + T(400, 592, 'Close rings: a steep hill. Wide rings: a gentle slope.', 's').replace('592', '582'))
b = rect(0, 400, 800, 200, '#8ec5e8', 0) + path('M0,400 L120,400 L200,300 L330,320 L450,180 L600,300 L800,300 L800,420 L0,420 Z', '#b7c98a') if False else ''
b = rect(0, 420, 800, 180, '#8ec5e8', 0) + path('M0,420 L60,380 L160,380 L260,260 L340,260 L430,160 L560,300 L800,300 L800,420 Z', '#b7c98a') + dashed([(0, 420), (800, 420)], BLUE, 4) + arrow(430, 420, 430, 175) + T(445, 370, 'height above sea level', 's', 'start') + arrow(120, 420, 120, 385) + T(70, 350, 'coast', 's') + T(300, 245, 'hillside', 's') + T(680, 275, 'plateau', 's') + T(100, 460, 'sea level', 's')
put(P, 'term.5', title('Heights above the sea') + b)
put(P, 'term.6', sky() + path('M0,520 L0,430 L120,430 L240,250 L340,430 L420,520 L520,520 L600,430 L800,430 L800,520 Z', '#b7c98a') + rect(0, 520, 800, 80, '#8bbf5a', 0) + T(240, 225, 'hill', 's') + T(440, 505, 'valley', 's') + T(680, 410, 'plain', 's') + title('Relief: the ups and downs of land') + cap('Relief = how high and low the land is', 575))
b = rect(0, 220, 800, 380, '#8ec5e8', 0) + ''.join(path(f'M{k * 200},225 q50,-14 100,0 t100,0', 'none', 4, '#fff') for k in range(4)) + g(path('M-70,0 L70,0 L50,40 L-50,40 Z', '#8b5a2b') + wire([(0, 0), (0, -90)], 5) + poly([(0, -90), (50, -20), (0, -20)], '#fff'), 220, 215) + wire([(190, 255), (190, 520)], 4) + ''.join(circ(190, 300 + k * 50, 8, RED) for k in range(4)) + path('M165,520 L215,520 L205,560 L175,560 Z', '#6b6b78') + T(300, 420, 'knots on the rope', 's', 'start') + T(300, 470, 'a weight at the end', 's', 'start')
put(P, 'term.7', b + title('Measuring how deep the water is'))
bld = lambda x, y, w, h, f: rect(x, y, w, h, f, 4)
b = rect(0, 0, 800, 600, '#cfe3b0', 0) + rect(0, 290, 800, 30, '#e8e8e8', 0) + rect(380, 0, 30, 600, '#e8e8e8', 0) + bld(80, 80, 200, 140, '#e8743b') + T(180, 160, 'school', 's') + bld(460, 70, 120, 90, '#f6c744') + T(520, 123, 'shop', 's') + g(poly([(0, -40), (36, 0), (-36, 0)], '#d9b86a') + rect(-30, 0, 60, 50, '#f2e2b0', 2), 640, 120) + T(640, 200, 'temple', 's') + circ(340, 340, 0, '#fff') + rect(330, 330, 10, 10, '#fff') + ''.join(bld(60 + i * 90, 400 + (i % 2) * 40, 70, 60, '#c9a66b') for i in range(4)) + ''.join(bld(470 + i * 90, 400 + (i % 2) * 40, 70, 60, '#c9a66b') for i in range(3)) + T(420, 560, 'houses', 's') + rect(300, 330, 60, 30, '#4aa3df', 6) + T(330, 385, 'bus stop', 's')
put(P, 'term.9', b + title('A bird’s-eye view'))
b = circ(400, 310, 200, '#fff') + ''.join(thin(400 + 190 * math.cos(math.radians(a)), 310 + 190 * math.sin(math.radians(a)), 400 + 170 * math.cos(math.radians(a)), 310 + 170 * math.sin(math.radians(a)), INK, 4) for a in range(0, 360, 30)) + T(400, 150, 'N', 't') + T(400, 490, 'S', 't') + T(590, 320, 'E', 't') + T(215, 320, 'W', 't') + poly([(400, 220), (385, 310), (415, 310)], RED) + poly([(400, 400), (385, 310), (415, 310)], '#c9ced8') + dot(400, 310, 8) + f'<path d="M400,190 A120,120 0 0 1 520,310" fill="none" stroke="{BLUE}" stroke-width="6" stroke-dasharray="10 8" marker-end="url(#a)"/>' + T(470, 265, '90°', 't')
put(P, 'term.11', b.replace('x="400" y="150"', 'x="400" y="140"') + title('A compass: turn clockwise') .replace('title', 'title'))
def globe(cx, cy, r, lines):
    b = circ(cx, cy, r, '#8ec5e8') + path(f'M{cx - r * .6},{cy - r * .5} q{r * .2},-{r * .3} {r * .5},-{r * .1} q{r * .3},{r * .1} {r * .1},{r * .5} q-{r * .3},{r * .3} -{r * .6},-{r * .4} Z', '#a8d98a') + path(f'M{cx + r * .2},{cy + r * .1} q{r * .4},-{r * .1} {r * .5},{r * .3} q-{r * .1},{r * .4} -{r * .4},{r * .4} q-{r * .3},-{r * .3} -{r * .1},-{r * .7} Z', '#a8d98a')
    return b + lines
lat = ''.join(f'<ellipse cx="400" cy="{300 + k * 70}" rx="{math.sqrt(max(0, 200 ** 2 - (k * 70) ** 2))}" ry="{18 if k else 40}" fill="none" stroke="{RED if k == 0 else INK}" stroke-width="{6 if k == 0 else 3}"/>' for k in range(-2, 3))
put(P, 'term.12', title('Lines of latitude') + globe(400, 300, 200, lat) + T(640, 340, 'equator', 's', 'start') + arrow(630, 330, 590, 305) + cap('Level circles round the Earth', 575))
lon = ''.join(f'<ellipse cx="400" cy="300" rx="{rx}" ry="200" fill="none" stroke="{RED if rx == 0 else INK}" stroke-width="{6 if rx == 0 else 3}"/>' for rx in (0, 70, 140, 200)).replace('rx="0"', 'rx="1"')
put(P, 'term.13', title('Lines of longitude') + globe(400, 300, 200, lon) + cap('Lines from pole to pole; the red one passes Greenwich', 575))
put(P, 'term.14', sky('#1f2440') + circ(400, 640, 300, '#4a9fd8') + path('M300,420 q40,-30 80,-10 q30,20 -10,40 q-50,0 -70,-30 Z', '#7ab648') + g(rect(-24, -14, 48, 28, '#c9ced8', 4) + rect(-70, -8, 40, 16, '#4aa3df', 2) + rect(30, -8, 40, 16, '#4aa3df', 2), 400, 140) + ''.join(f'<path d="M{400 + dx * .6},160 Q{400 + dx},300 {400 + dx * 1.6},350" fill="none" stroke="{YEL}" stroke-width="4" stroke-dasharray="8 8"/>' for dx in (-90, 0, 90)) + T(400, 580, 'a satellite sends signals down', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
sat = lambda x, y: g(rect(-18, -10, 36, 20, '#c9ced8', 3) + rect(-54, -6, 30, 12, '#4aa3df', 2) + rect(24, -6, 30, 12, '#4aa3df', 2), x, y)
put(P, 'term.15', sky('#1f2440') + sat(150, 110) + sat(400, 80) + sat(650, 120) + rect(340, 330, 120, 220, '#2a2f45', 20).replace('#2a2f45', '#e6f4fb') + rect(350, 350, 100, 160, '#d6f0ff', 6) + ''.join(f'<line x1="{x}" y1="140" x2="400" y2="335" stroke="{YEL}" stroke-width="4" stroke-dasharray="8 8"/>' for x in (150, 400, 650)) + dot(400, 420, 10, RED) + T(400, 590, 'A phone listens to three satellites', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
b = ''.join(circ(x, y, r, 'none').replace('fill="none"', 'fill="none"') for x, y, r in ((290, 230, 149), (510, 230, 149), (400, 450, 120)))
put(P, 'term.16', title('Three distances, one place') + b + circ(400, 330, 22, YEL) + T(400, 340, '₹', 's') + ''.join(dot(x, y, 9, RED) for x, y in ((290, 230), (510, 230), (400, 450))) + T(150, 560, 'the coin lies where all three circles meet', 's', 'start'))
def peel(x, y, s=1): return g(''.join(path(f'M0,0 L{math.cos(a) * 110},{math.sin(a) * 110} Q{math.cos(a + .3) * 70},{math.sin(a + .3) * 70} 0,0 Z', '#f28c28') for a in [k * math.pi / 3 + .2 for k in range(6)]) + circ(0, 0, 14, '#f6c744'), x, y, s)
b = peel(190, 290, 1.1) + rect(430, 150, 330, 300, '#8ec5e8', 8) + path('M450,190 L560,170 L740,200 L720,250 L620,240 L450,250 Z', '#a8d98a') + path('M520,330 L610,300 L690,380 L610,430 Z', '#a8d98a') + path('M460,380 L500,350 L520,420 L470,430 Z', '#a8d98a')
put(P, 'term.17', title('Flattening a round Earth') + b + T(190, 440, 'peel torn to flatten it', 's') + T(595, 485, 'a flat map stretches shapes', 's') + cap('You cannot flatten a ball without stretching or tearing', 570))
b = dot(200, 400, 12, RED) + dot(600, 220, 12, RED) + T(200, 440, '120 m', 's') + T(600, 190, '180 m', 's') + dashed([(200, 400), (600, 220)], INK, 4) + qmark(400, 330, 80) + rect(80, 90, 640, 400, 'none', 8, 'stroke-dasharray="6 6"')
put(P, 'term.18', title('Between two heights') + b + cap('What height is halfway between them?', 560))
# ---- maps expl
def panel(x, y, w, h, kind, lab, scl):
    b = rect(x, y, w, h, '#fff', 8)
    if kind == 0: b += rect(x + 20, y + 20, w - 40, h - 90, '#e8d8a8', 4) + rect(x + 40, y + 40, 40, 30, '#8b5a2b', 3) + rect(x + w - 90, y + 50, 40, 40, '#4aa3df', 3)
    if kind == 1: b += streetmap(x + 14, y + 14, w - 28, h - 84)
    if kind == 2: b += rect(x + 14, y + 14, w - 28, h - 84, '#eef3e0', 4) + ''.join(rect(x + 24 + (i % 6) * 36, y + 26 + (i // 6) * 36, 10, 10, '#c9a66b', 1) for i in range(24)) + path(f'M{x + 14},{y + h * .55} q60,-30 120,0 t120,0', 'none', 5, BLUE)
    return b + T(x + w / 2, y + h - 40, lab, 's').replace('class="s"', 'class="s" style="font-size:17px"') + rect(x + 24, y + h - 24, w - 48, 8, '#f2d27a', 2) + T(x + w / 2, y + h - 2, scl, 's').replace('class="s"', 'class="s" style="font-size:15px"') if False else b + T(x + w / 2, y + h + 30, lab, 's') + scalebar(x + 30, y + h + 50, w - 60, ['0', scl, '']).replace('<text class="s" x="' , '<text class="s" x="') if False else b + T(x + w / 2, y + h + 30, lab, 's') + f'<rect x="{x + 30}" y="{y + h + 50}" width="{w - 60}" height="12" fill="#f2d27a" stroke="{INK}" stroke-width="3"/>' + T(x + w / 2, y + h + 92, scl, 's')
put(P, 'expl.0', title('Same place, three scales') + panel(30, 100, 230, 300, 0, 'a room', '1 cm = 1 m') + panel(285, 100, 230, 300, 1, 'a street', '1 cm = 50 m') + panel(540, 100, 230, 300, 2, 'a town', '1 cm = 1 km'))
put(P, 'expl.1', title('A model room at a smaller size') + rect(40, 200, 340, 240, '#e8d8a8', 8) + rect(70, 340, 120, 60, '#8b5a2b', 4) + rect(260, 230, 90, 60, '#8ec5e8', 4) + ruler(40, 470, 340) + T(210, 180, 'the real room', 's') + rect(500, 330, 170, 110, '#d9c9a5', 4) + rect(515, 395, 50, 28, '#8b5a2b', 2) + rect(600, 345, 40, 26, '#8ec5e8', 2) + ruler(480, 470, 210, 8) + T(585, 300, 'the model', 's') + T(585, 560, '1 cm for 20 cm', 't'))
b = gridmap(100, 130, 100, 65, 6, 6) + f'<rect x="400" y="260" width="100" height="65" fill="{RED}" opacity=".6" stroke="{INK}" stroke-width="4"/>' + wire([(450, 125), (450, 260)], 6, PUR) + wire([(85, 292), (400, 292)], 6, PUR) + g(rect(-18, -14, 36, 28, '#fff', 3) + poly([(-22, -14), (0, -30), (22, -14)], '#e8593b'), 450, 292) + T(680, 292, 'post office', 's') + T(680, 322, 'at D3', 's')
put(P, 'expl.2', title('Use a letter and a number') + b + cap('Column D and row 3 meet at the post office', 580))
b = path('M100,420 Q150,250 300,230 Q450,250 500,420 Z', '#b7c98a') + ''.join(path(f'M{100 + k * 24},{420 - k * 50} L{500 - k * 24},{420 - k * 50}', 'none', 3, '#6b8f3a') for k in range(1, 4)) + T(300, 470, 'side view: slices', 's')
b += ''.join(f'<ellipse cx="640" cy="300" rx="{rx}" ry="{ry}" fill="{c}" stroke="{INK}" stroke-width="3"/>' for rx, ry, c in ((130, 110, '#d9e8b8'), (90, 76, '#c8dba0'), (45, 38, '#b7cf88'))) + T(640, 308, '300', 's') + T(640, 235, '200', 's').replace('y="235"', 'y="237"') + T(640, 182, '100', 's') + T(640, 470, 'from above: rings', 's') + arrow(480, 330, 520, 330)
put(P, 'expl.4', title('From slices to rings') + b)
put(P, 'expl.5', title('Mapping the sea floor') + rect(0, 190, 800, 410, '#8ec5e8', 0) + ''.join(path(f'M{k * 200},195 q50,-14 100,0 t100,0', 'none', 4, '#fff') for k in range(4)) + g(path('M-80,0 L80,0 L60,40 L-60,40 Z', '#8b5a2b') + wire([(0, 0), (0, -70)], 5) + rect(-30, -50, 60, 40, '#fff', 4), 400, 175) + path('M0,540 L200,520 L300,500 L330,440 L360,440 L400,500 L600,520 L800,540 L800,600 L0,600 Z', '#c9b17a') + ''.join(thin(x, 215, x, y, '#fff', 3) + dot(x, y, 6, RED) for x, y in ((60, 535), (150, 525), (240, 510), (320, 470), (400, 500), (500, 515), (640, 525), (740, 535))) + qmark(345, 400, 70) + T(560, 400, 'one dot for each sounding', 's').replace('x="560"', 'x="590"') + T(400, 580, 'a narrow ridge between lines', 's') .replace('y="580"', 'y="590"'))
b = sky('#1f2440') + ''.join(sat(x, 100) for x in (150, 400, 650)) + rect(0, 460, 800, 140, '#8bbf5a', 0) + ''.join(f'<line x1="{x}" y1="130" x2="400" y2="470" stroke="{YEL}" stroke-width="4" stroke-dasharray="8 8"/>' for x in (150, 400, 650)) + ''.join(f'<circle cx="{x}" cy="100" r="{r}" fill="none" stroke="{YEL}" stroke-width="2" opacity=".6"/>' for x, r in ((150, 400), (650, 400))) if False else ''
b = sky('#1f2440') + rect(0, 470, 800, 130, '#8bbf5a', 0) + ''.join(sat(x, 100) for x in (150, 400, 650)) + ''.join(f'<circle cx="{x}" cy="100" r="{math.hypot(400 - x, 470 - 100)}" fill="none" stroke="{YEL}" stroke-width="3" stroke-dasharray="8 8"/>' for x in (150, 650)) + f'<circle cx="400" cy="100" r="370" fill="none" stroke="{YEL}" stroke-width="3" stroke-dasharray="8 8"/>' + circ(400, 470, 10, RED) + T(400, 530, 'phone listening here', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 40, 'Where the three dotted circles meet', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(P, 'expl.6', b)
lat = f'<ellipse cx="400" cy="300" rx="200" ry="40" fill="none" stroke="{RED}" stroke-width="5"/><ellipse cx="400" cy="250" rx="{math.sqrt(200 ** 2 - 50 ** 2):.0f}" ry="14" fill="none" stroke="{INK}" stroke-width="3" opacity=".5"/><ellipse cx="400" cy="300" rx="1" ry="200" fill="none" stroke="{INK}" stroke-width="5"/>'
put(P, 'expl.7', title('Where is Chennai?') + globe(400, 300, 200, lat + f'<ellipse cx="400" cy="300" rx="70" ry="200" fill="none" stroke="{INK}" stroke-width="3" opacity=".5"/>') + circ(470, 262, 10, RED) + T(500, 255, 'Chennai', 's', 'start') + T(400, 535, 'about 13° north of the equator and 80° east of Greenwich', 's') + T(210, 345, 'equator', 's', 'end') + cap('Two numbers in degrees fix the place', 585))
b = path('M0,400 L800,400 L800,600 L0,600 Z', '#b7c98a') + poly([(480, 400), (620, 170), (760, 400)], '#8f8f98') + poly([(600, 220), (620, 170), (640, 220)], '#fff') + wire([(120, 500), (320, 500)], 8, RED) + dashed([(120, 500), (620, 170)], BLUE, 4) + dashed([(320, 500), (620, 170)], BLUE, 4) + dot(120, 500, 10, RED) + dot(320, 500, 10, RED) + f'<path d="M160,500 A40,40 0 0 0 148,468" fill="none" stroke="{INK}" stroke-width="4"/>' + f'<path d="M285,500 A35,35 0 0 1 300,470" fill="none" stroke="{INK}" stroke-width="4"/>' + T(210, 545, 'baseline: measured', 's') + T(130, 440, 'angle 1', 's') .replace('x="130"', 'x="215"').replace('y="440"', 'y="448"') + T(350, 450, 'angle 2', 's') + T(560, 120, 'far mountain', 's')
put(P, 'expl.8', title('Measuring a far place with a triangle') + b)
b = peel(210, 300, 1.2) + rect(440, 170, 320, 260, '#8ec5e8', 8) + path('M455,200 L580,185 L748,210 L730,270 L620,255 L455,270 Z', '#a8d98a') + path('M520,330 L610,300 L690,380 L610,420 Z', '#a8d98a')
put(P, 'expl.9', title('Peel, press flat, compare') + b + T(210, 460, 'a peel torn and pressed flat', 's') + T(590, 470, 'a world map: shapes', 's') + T(590, 497, 'near the top stretch', 's') + cap('Every flat map bends the truth a little', 570))
mm = wire([(60, 200), (200, 200), (260, 260), (360, 260)], 10, '#d9461f') + wire([(130, 140), (130, 340)], 10, BLUE) + ''.join(circ(x, y, 9, '#fff') for x, y in ((60, 200), (130, 200), (200, 200), (360, 260), (130, 300)))
stick = ''.join(wire([(440 + k * 30, 160), (580 + k * 30, 380)], 6, '#8b5a2b') for k in range(0, 3)) + ''.join(wire([(560, 130 + k * 55), (770, 200 + k * 50)], 6, '#8b5a2b') for k in range(0, 4)) + ''.join(el(x, y, 11, 8, '#fff') for x, y in ((520, 230), (610, 270), (680, 310), (650, 200), (730, 260)))
put(P, 'expl.10', title('Two kinds of route maps') + rect(40, 110, 340, 300, '#fff', 8) + mm + rect(420, 110, 340, 300, '#fff', 8) + '<clipPath id="cp"><rect x="424" y="114" width="332" height="292"/></clipPath><g clip-path="url(#cp)">' + stick + '</g>' + T(210, 450, 'metro line map', 's') + T(590, 450, 'a stick chart', 's') + T(590, 485, 'sticks show ocean swells,', 's') + T(590, 515, 'shells show islands', 's'))
def bee(x, y, s=1): return g(el(0, 0, 34, 22, YEL) + ''.join(thin(-14 + k * 14, -20, -14 + k * 14, 20, INK, 6) for k in range(3)) + el(-10, -26, 22, 12, '#dff1ff', -20) + el(12, -28, 22, 12, '#dff1ff', 20) + circ(38, -2, 12, '#6b4a3a') + dot(42, -5, 3, '#fff'), x, y, s)
b = sky() + ground(430) + g(path('M-50,0 L50,0 L38,-60 L-38,-60 Z', '#d9a24a') + path('M-30,-60 Q0,-110 30,-60 Z', '#e8b95a') + circ(0, -20, 12, '#5a3a1a'), 150, 450) + g(rect(-12, -70, 24, 80, '#8b5a2b', 3) + circ(0, -90, 55, '#4f9a3a') + circ(-34, -60, 36, '#4f9a3a') + circ(36, -60, 36, '#4f9a3a'), 440, 440) + path('M560,430 Q640,470 780,450 L800,500 L560,500 Z', '#6bb4e8') + path('M700,430 Q650,470 740,520', 'none', 0) + bee(560, 190, 1.4)
b += path('M230,420 C260,300 400,330 470,260 C520,215 530,205 540,200', 'none', 5, RED, 'stroke-dasharray="3 12"') + g(path('M0,0 L140,0 Q170,0 170,30 L170,100 Q170,130 140,130 L40,130 L10,160 L12,130 Q0,128 0,100 Z', '#fff'), 590, 40, 1) + qmark(675, 130, 70)
put(P, 'expl.11', b + T(150, 560, 'hive', 's') + T(440, 560, 'tree', 's').replace('y="560"', 'y="560"') + T(680, 560, 'river', 's') + title('How does a bee find its way home?').replace('x="400"', 'x="330"'))
b = sky('#cfe9f7') + rect(0, 200, 800, 400, '#4a9fd8', 0) + ''.join(path(f'M{k * 200},205 q50,-14 100,0 t100,0', 'none', 4, '#fff') for k in range(4)) + g(path('M-100,0 L100,0 L70,50 L-70,50 Z', '#8b5a2b') + rect(-60, -50, 100, 50, '#fff', 4) + rect(30, -80, 20, 30, '#c9ced8', 3) + wire([(-20, 50), (-20, 70)], 8, '#8f8f98'), 220, 190)
b += ''.join(path(f'M{220 - 30 + k * 12},262 L{220 - 180 + k * 85},{430 + (k % 2) * 30} L{220 + 100 + k * 85 - 190},{430 + (k % 2) * 30} Z', YEL).replace('class="o"', 'class="o" opacity=".35" style="stroke-width:2"') for k in range(0)) + poly([(220, 262), (60, 440), (380, 440)], YEL).replace('class="o"', 'class="o" opacity=".35" style="stroke-width:2"')
b += path('M0,540 L120,520 L240,500 L360,520 L480,540 L800,520 L800,600 L0,600 Z', '#c9b17a') + rect(480, 440, 300, 150, '#e6f4fb', 8).replace('fill="#e6f4fb"', 'fill="#fff"') + ''.join(rect(490 + (i % 6) * 48, 450 + (i // 6) * 44, 44, 40, '#9fc8ea' if i % 3 else '#fff', 2) for i in range(18) if i not in (7, 13)) + qmark(574, 545, 40) + qmark(766, 495, 40) + T(630, 425, 'half-drawn map', 's')
put(P, 'expl.12', title('A research ship maps the sea floor') + b + T(220, 570, 'sonar looks down', 's').replace('y="570"', 'y="480"').replace('x="220"', 'x="260"') + T(230, 580, 'Blank patches: not yet measured', 's'))

# ======================= light: wave or packet L4 =======================
L = 'sci.the-very-small.light-wave-or-packet.L4'
DARK = '#1f2440'
def night(): return f'<rect width="800" height="600" fill="{DARK}"/>'
def lt(x, y, s, c='s', a='middle'): return T(x, y, s, c, a).replace(f'class="{c}"', f'class="{c}" style="fill:#fff6e0;stroke:none"')
def torch(x, y, rot=0, s=1): return g(rect(-60, -20, 90, 40, '#8f8f98', 6) + rect(30, -30, 30, 60, '#c9ced8', 6) + rect(-30, -12, 30, 24, '#e8593b', 3), x, y, s, rot)
def sinewave(x0, x1, y, amp, n, col=BLUE, w=6):
    pts = ' '.join(f'{x0 + (x1 - x0) * k / 120:.1f},{y - amp * math.sin(2 * math.pi * n * k / 120):.1f}' for k in range(121))
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def photon(x, y, col='#ffe680', s=1, rot=0): return g(f'<path d="M-24,0 q6,-12 12,0 t12,0 t12,0 t12,0" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>', x, y, s, rot)
put(L, 'intro', night() + torch(110, 220, 8, 1.2) + torch(110, 420, -8, 1.2) + rect(690, 60, 20, 480, '#3a3f5c', 0) + wire([(165, 230), (690, 480)], 7, '#ffe680') + wire([(165, 410), (690, 150)], 7, '#ffe680') + circ(690, 150, 32, '#fff3b0') + circ(690, 480, 32, '#fff3b0') + lt(400, 40, 'Two beams, two spots', 't') + lt(400, 565, 'Beams cross without bending each other', 's'))
b = night() + lt(400, 40, 'One beam, two surprises', 't')
b += torch(60, 150, 0, .8) + f'<polygon points="105,140 330,110 330,200 105,160" fill="#ffe680" opacity=".3"/>' + rect(320, 80, 8, 150, '#d9c9a5', 0) + lt(324, 70, 'cloth', 's') + ''.join(dot(560 + dx, 155 + dy, 9, '#ffe680') for dx, dy in ((0, 0), (-55, 0), (55, 0), (0, -45), (0, 45))) + lt(560, 235, 'a cross of spots', 's') + dashed([(330, 155), (500, 155)], '#ffe680', 3)
b += torch(60, 420, 0, .8) + f'<polygon points="105,410 330,380 330,470 105,430" fill="#ffe680" opacity=".3"/>' + rect(330, 380, 70, 90, '#2a6f4a', 6) + rect(345, 395, 40, 60, '#4a4f66', 3) + lt(365, 500, 'light chip', 's') + ''.join(dot(560 + (k * 37) % 120 - 60, 420 + (k * 53) % 90 - 40, 7, '#ffe680') for k in range(9)) + lt(560, 520, 'single dots', 's')
put(L, 'roots.0', b)
put(L, 'term.0', night() + g(circ(0, 0, 34, '#ffe680') + rect(-18, 30, 36, 26, '#8f8f98', 3), 120, 300) + ''.join(wire([(160, 300 + k * 18), (640, 300 + k * 18)], 3, '#fff6e0') if False else wire([(165, 300 + (k - 2) * 40), (640, 300 + (k - 2) * 40)], 2, '#8f8fb0') + ''.join(circ(200 + j * 120 + k * 15, 300 + (k - 2) * 40, 8, '#ffe680') for j in range(4)) for k in range(5)) + rect(650, 100, 20, 400, '#3a3f5c', 0) + lt(400, 560, 'Particle picture: tiny balls in straight lines', 's') + lt(400, 40, 'Light as tiny balls', 't'))
put(L, 'term.1', sky('#9fd6ea') + rect(60, 90, 680, 420, '#bfe3f5', 40) + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#fff" stroke-width="6"/>' for r in (30, 70, 110, 150, 190)) + g(path('M-14,-70 L14,-70 L14,10 A14,14 0 0 1 -14,10 Z', '#f2c9a0'), 400, 300, 1) + title('Ripples in a tray of water') + cap('Rings spread out from where the finger touched', 560))
def wavefig(title_s, mark, lab):
    b = wire([(60, 300), (740, 300)], 2, '#8f8f98') + sinewave(60, 740, 300, 90, 2.5) + title(title_s)
    return b + mark + lab
put(L, 'term.2', wavefig('A wave: the crest', dot(400, 210, 12, RED), T(400, 170, 'crest', 't') + T(400, 470, 'the highest point', 's')))
put(L, 'term.3', wavefig('A wave: the trough', dot(264, 390, 12, RED), T(264, 440, 'trough', 't') + T(400, 520, 'the lowest point', 's')))
xs = [60 + 680 * (0.1 + 0.4 * k) / 2.5 for k in range(2)]
put(L, 'term.4', wavefig('Wavelength', dot(128, 210, 12, RED) + dot(400, 210, 12, RED) + wire([(128, 170), (400, 170)], 4, RED) + T(264, 150, 'wavelength', 't'), T(400, 480, 'the gap from one crest to the next', 's')))
b = rect(0, 0, 800, 600, '#eef3e0', 0) + rect(380, 80, 40, 140, '#8f6b3a', 0) + rect(380, 380, 40, 140, '#8f6b3a', 0) + ''.join(f'<path d="M{400 + r * math.cos(a1)},{300 + r * math.sin(a1)} A{r},{r} 0 0 1 {400 + r * math.cos(a2)},{300 + r * math.sin(a2)}" fill="none" stroke="{BLUE}" stroke-width="5"/>' for r in (50, 110, 170, 230) for a1, a2 in ((-math.pi / 2 + .05, math.pi / 2 - .05),))
put(L, 'term.5', b + title('Sound spreads out from a doorway') + T(200, 310, 'wall', 's') + cap('Sound bends round the edges of a gap', 575) if False else b.replace('M400', 'M420') + title('Sound spreads from a doorway').replace('x="400"', 'x="400"') + T(320, 150, 'wall', 's') + T(320, 460, 'wall', 's') + cap('Sound rings spread out past the gap', 575))
put(L, 'term.6', rect(220, 80, 360, 440, '#d9c9a5', 8) + rect(310, 150, 8, 300, INK, 4) + rect(480, 150, 8, 300, INK, 4) + T(400, 560, 'two thin slits', 't') + title('A card with two slits'))
b = sinewave(60, 400, 260, 70, 1.5, BLUE) + sinewave(60, 400, 420, 70, 1.5, GREEN) 
b = sinewave(40, 330, 190, 60, 1.5, BLUE) + sinewave(40, 330, 330, 60, 1.5, GREEN).replace('sin', 'sin') + T(185, 120, 'crest meets trough', 's') + sinewave(40, 330, 190, 0, 1, 'none')
# crest and trough: draw a wave and its mirror, sum flat
pts_b = lambda sgn, y, x0=40, x1=330: sinewave(x0, x1, y, sgn * 60, 1.5)
put(L, 'term.7', title('Crest + trough = flat') + pts_b(1, 160) + pts_b(-1, 300) + wire([(440, 230), (760, 230)], 7, PUR) + T(185, 100, 'a crest meets', 's') + T(185, 400, 'a trough', 's') + T(185, 430, '(they arrive together)', 's') + T(600, 280, 'flat: nothing left', 's') + T(400, 235, '→', 't') + cap('They cancel each other out', 570))
b = ''.join(f'<circle cx="260" cy="300" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/><circle cx="540" cy="300" r="{r}" fill="none" stroke="{GREEN}" stroke-width="4"/>' for r in range(30, 330, 40)) + dot(260, 300, 10, INK) + dot(540, 300, 10, INK)
b = f'<rect width="800" height="600" fill="#bfe3f5"/>' + b + ''.join(f'<line x1="400" y1="{y}" x2="400" y2="{y + 1}" stroke="#fff"/>' for y in range(0, 1)) + T(400, 560, 'calm lines where waves cancel', 's').replace('class="s"', 'class="s"') 
put(L, 'term.8', b + title('Two sets of rings overlap') + cap('Busy where waves add, calm where they cancel', 580).replace('580', '595') if False else b + title('Two sets of rings overlap'))
bands = ['#8b00ff', '#4b0082', '#0000ff', '#00a000', '#ffd400', '#ff8c00', '#ff0000']
b = ''.join(f'<path d="M{150 + k * 20},480 A{250 - k * 20},{250 - k * 20} 0 0 1 {650 - k * 20},480" fill="none" stroke="{c}" stroke-width="20"/>' for k, c in enumerate(reversed(bands))) + f'<path d="M290,480 A110,110 0 0 1 510,480" fill="none" stroke="#3a3f5c" stroke-width="20" stroke-dasharray="8 8"/>'
put(L, 'term.9', b.replace('M130', 'M130') + title('Beyond violet: light we cannot see') + T(400, 540, 'dark band beyond violet: ultraviolet', 's') + T(400, 430, 'violet', 's').replace('y="430"', 'y="430"') + cap('Our eyes miss it, but it is still light', 585))
put(L, 'term.10', title('An electromagnetic wave') + sinewave(60, 740, 300, 100, 2, BLUE) + ''.join(arrow(60 + 680 * (.125 + .5 * k), 300, 60 + 680 * (.125 + .5 * k), 195) for k in range(2)) + ''.join(arrow(60 + 680 * (.375 + .5 * k), 300, 60 + 680 * (.375 + .5 * k), 405) for k in range(2)) + wire([(60, 300), (740, 300)], 2, '#8f8f98') + T(190, 160, 'electric', 's') + T(600, 460, 'magnetic', 's') + cap('Electric and magnetic pushes wave together', 560))
put(L, 'term.11', sky('#9fd6ea') + rect(60, 280, 680, 260, '#4a9fd8', 40) + ''.join(path(f'M{100 + k * 130},330 q30,-14 65,0 t65,0', 'none', 4, '#fff') for k in range(5)) + T(400, 420, 'ether', 't').replace('class="t"', 'class="t" style="font-style:italic"') + qmark(400, 250, 90) + title('Was light a wave in an “ether”?') + cap('An old idea; experiments found no such pond', 575))
b = circ(400, 300, 150, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="8 8"') + circ(400, 300, 70, '#e6f4fb').replace('#e6f4fb', 'none') + dot(400, 300, 12, '#e8593b') + circ(400, 300, 70, 'none')
put(L, 'term.12', title('An electron in an atom') + circ(400, 300, 200, '#e6f4fb') + circ(400, 300, 100, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:8 8"') + circ(400, 300, 24, '#e8593b') + T(400, 308, '+', 's') + dot(500, 300, 12, BLUE) + T(540, 300, 'electron', 's', 'start') + T(400, 365, 'nucleus', 's') + cap('A tiny dot, and the ring it moves in', 570))
put(L, 'term.13', title('A tiny ball of dots') + g(path('M-60,-20 Q-30,-70 30,-50 Q80,-20 60,30 Q20,70 -40,50 Q-80,20 -60,-20 Z', '#d9c9a5'), 200, 330, 1.6) + T(200, 480, 'a grain of sand', 's') + circ(560, 320, 90, '#e6f4fb') + ''.join(dot(560 + 36 * math.cos(a) * r, 320 + 36 * math.sin(a) * r, 6, '#9b6bd1') for r in (.4, 1) for a in [k * math.pi / 3 for k in range(6)]) + T(560, 450, 'zoomed in: a ball made of dots', 's') + cap('Far smaller than a grain of sand', 560))
put(L, 'term.14', title('Three joined circles') + wire([(400, 260), (260, 400)], 10) + wire([(400, 260), (540, 400)], 10) + circ(400, 260, 50, RED) + circ(260, 400, 34, '#fff') + circ(540, 400, 34, '#fff') + T(400, 275, 'O', 't') + T(260, 412, 'H', 's') + T(540, 412, 'H', 's') + cap('A water molecule: one oxygen, two hydrogen', 540))
put(L, 'term.15', sky() + sun(130, 110, 50) + ''.join(thin(190 + k * 40, 130 + k * 10, 470 + k * 10, 330 + k * 8, '#f2a516', 12) for k in range(4)) + leaf(540, 380, 220, 90, -10) + title('Sunlight on a leaf'))
put(L, 'term.16', night() + leaf(400, 400, 260, 100, -5) + ''.join(photon(150 + k * 90, 90 + (k * 53) % 120, '#ffe680', 1, 70) for k in range(5)) + ''.join(arrow(150 + k * 90, 150 + (k * 53) % 120, 150 + k * 90 + 20, 250 + (k * 53) % 120 - 20).replace('stroke', 'stroke').replace('class="o"', 'class="o" opacity="0"') for k in range(0)) + lt(400, 40, 'A few tiny packets of light', 't') + lt(400, 565, 'In dim light they come one by one', 's'))
_r = random.Random(4)
_star = [(400 + (180 if k % 2 == 0 else 80) * math.cos(math.radians(-90 + 36 * k)), 300 + (180 if k % 2 == 0 else 80) * math.sin(math.radians(-90 + 36 * k))) for k in range(11)]
_pts = [(_star[k][0] + (_star[k + 1][0] - _star[k][0]) * t, _star[k][1] + (_star[k + 1][1] - _star[k][1]) * t) for k in range(10) for t in (0, .35, .7)]
b = night() + ''.join(dot(x + _r.uniform(-14, 14), y + _r.uniform(-14, 14), 5, '#fff6e0') for x, y in _pts) + ''.join(dot(_r.uniform(80, 720), _r.uniform(100, 500), 4, '#8f8fb0') for _ in range(14)) + lt(400, 565, 'Few packets: a faint, speckled picture', 's') + lt(400, 40, 'A star picture from a few dots', 't')
put(L, 'term.17', b)
put(L, 'term.18', title('A thin square of silicon') + rect(250, 210, 240, 190, '#6b7a8f', 6) + ''.join(thin(250 + k * 30, 210, 250 + k * 30, 400, '#8f9db0', 2) for k in range(1, 8)) + path('M430,500 L430,380 A55,55 0 0 1 540,380 L540,500 Z', '#f2c9a0') + T(370, 190, 'silicon', 's') + T(485, 560, 'fingertip', 's'))
put(L, 'term.19', sky() + sun(130, 110, 50) + rect(330, 260, 300, 220, '#4a4f66', 14) + rect(350, 280, 260, 60, '#cfe9d0', 6) + T(480, 325, '8 8 8', 't').replace('class="t"', 'class="t" style="font-family:monospace"') + rect(372, 355, 216, 40, '#1b3a8a', 4) + ''.join(rect(355 + (k % 4) * 62, 410 + (k // 4) * 0, 54, 50, '#8f8f98', 6) for k in range(4)) + title('A solar calculator in sunlight') + ''.join(thin(190 + k * 30, 140 + k * 12, 360, 280, '#f2a516', 8) for k in range(2)))
b = rect(260, 160, 280, 280, '#2a2f45', 20) + ''.join(rect(290 + (i % 8) * 27, 190 + (i // 8) * 27, 22, 22, ['#e8593b', '#7ab648', '#4aa3df', '#7ab648'][(i + i // 8) % 4], 2) for i in range(64))
put(L, 'term.20', title('A camera chip: a grid of tiny squares') + b + T(400, 500, 'each square counts the light that lands', 's'))
b = sinewave(40, 400, 300, 0, 1, '#7ab648') + wire([(60, 300), (360, 300)], 8, '#7ab648') + circ(480, 300, 40, PUR) + circ(520, 330, 24, PUR) + wire([(520, 270), (640, 130)], 8, RED) + T(60, 260, 'green light in', 's', 'start') + T(560, 120, 'a little less energy:', 's', 'start').replace('x="560"', 'x="470"') + T(470, 150, 'a different colour', 's', 'start') + T(480, 420, 'molecule', 's')
put(L, 'term.21', title('One bit comes out a different colour') + b)
put(L, 'term.22', title('Packets landing on a leaf') + sky('#eaf6e0') + leaf(400, 380, 270, 110, -5) + ''.join(photon(140 + k * 100, 120 + (k % 2) * 40, '#f2a516', 1, 65) + thin(140 + k * 100 + 6, 150 + (k % 2) * 40, 160 + k * 100 + 30, 290 + (k % 2) * 40, '#f2a516', 3) for k in range(6)))
put(L, 'term.23', title('A rod cell at the back of the eye') + rect(330, 130, 140, 330, '#f6e6d0', 70) + rect(350, 170, 100, 240, '#d9a8a8', 50) + rect(380, 120, 40, 90, '#a8a8e8', 14) + T(540, 170, 'rod cell', 's', 'start') + arrow(535, 165, 425, 160) + wire([(400, 210), (400, 450)], 6, '#a85a5a') + T(400, 500, 'it can react to a single packet of light', 's') if False else title('A rod cell at the back of the eye') + path('M200,430 Q400,520 600,430 L600,500 Q400,590 200,500 Z', '#d9a8a8') + rect(375, 150, 50, 160, '#a8a8e8', 25) + rect(380, 310, 40, 100, '#c8c8f0', 8) + wire([(400, 410), (400, 470)], 8, '#a85a5a') + photon(400, 90, '#f2a516', 1, 90) + arrow(400, 100, 400, 140) + T(540, 230, 'rod cell', 's', 'start') + T(400, 560, 'sensitive to even one packet of light', 's'))
b = rect(250, 360, 300, 70, RED, 6) + rect(250, 360, 150, 70, BLUE, 6) if False else ''
b = path('M240,240 L240,380 A70,70 0 0 0 380,380 L380,240 L330,240 L330,380 L290,380 L290,240 Z', RED) + rect(240, 230, 50, 20, '#e6f4fb', 2) + rect(330, 230, 50, 20, '#e6f4fb', 2) + ''.join(f'<path d="M{300 + k * 12},230 C{300 + k * 40},120 {520 - k * 10},120 {540 + k * 4},300" fill="none" stroke="#6b6b78" stroke-width="3" stroke-dasharray="4 6"/>' for k in range(-2, 3)) + g(path('M0,0 L20,-30 L30,-8 L12,-8 Z', '#c9ced8'), 560, 330, 1.6) + T(300, 440, 'magnet', 's') + T(580, 400, 'pin', 's')
put(L, 'term.24', title('A magnet pulls a pin') + b + cap('Magnetic lines reach out through the air', 560))
put(L, 'term.25', title('Wave and packet') + circ(320, 300, 160, 'none').replace('fill="none"', f'fill="{BLUE}" opacity=".45"') + circ(480, 300, 160, 'none').replace('fill="none"', f'fill="{YEL}" opacity=".5"') + T(240, 305, 'wave', 't') + T(560, 305, 'packet', 't') + T(400, 305, 'both', 's') + cap('Light shows both faces', 560))
b = f'<polygon points="400,210 300,380 500,380" fill="#e6f4fb" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + wire([(60, 330), (350, 300)], 12, '#fff') + ''.join(wire([(450, 310 + k * 10), (740, 260 + k * 40)], 7, c) for k, c in enumerate(('#ff0000', '#ff8c00', '#ffd400', '#00a000', '#0000ff', '#8b00ff')))
put(L, 'term.26', title('A prism splits white light') + b + T(150, 280, 'white beam', 's') + cap('White light is a mix of colours', 560))
put(L, 'term.28', title('An LED') + path('M300,330 L300,230 q0,-110 100,-110 q100,0 100,110 L500,330 Z', '#ff7a7a') + rect(280, 330, 240, 16, '#e05a5a', 4) + wire([(350, 346), (350, 520)], 8, '#8f8f98') + wire([(450, 346), (450, 460)], 8, '#8f8f98') + T(300, 560, 'long leg: plus', 's') + T(520, 520, 'short leg: minus', 's', 'start') + ''.join(photon(620 + k * 0, 150 + k * 60, '#ffe680', 1, -20) for k in range(0)))
put(L, 'term.29', title('Turmeric and a blue feather') + path('M120,470 Q260,250 400,470 Z', '#f2a516') + ''.join(dot(160 + (k * 29) % 200, 430 + (k * 13) % 30, 4, '#d98a00') for k in range(10)) + T(260, 520, 'turmeric', 's') + g(path('M0,0 Q40,-120 100,-200 Q140,-120 120,0 Z', '#2f6fd9') + path('M60,-100 L100,-190 L110,-100 Z', '#2fb8a0') + wire([(60, 0), (50, 60)], 6, '#8b5a2b'), 540, 400) + T(580, 520, 'blue feather', 's'))
b = ''.join(f'<ellipse cx="400" cy="300" rx="{rx}" ry="{ry}" fill="{c}" transform="rotate(-20 400 300)"/>' for rx, ry, c in ((260, 70, '#f6e08a'), (200, 52, '#fff6c0'))) + ''.join(path(f'M400,300 C{400 + 80 * math.cos(a)},{300 + 80 * math.sin(a)} {400 + 180 * math.cos(a + 1)},{300 + 180 * math.sin(a + 1)} {400 + 250 * math.cos(a + 1.6)},{300 + 250 * math.sin(a + 1.6)}', 'none', 8, '#f6e08a') for a in [0, math.pi / 2, math.pi, 3 * math.pi / 2])
arms = ''.join(f'<path d="M400,300 C{400 + 60 * math.cos(a):.0f},{300 + 60 * math.sin(a) * .6:.0f} {400 + 160 * math.cos(a + 1):.0f},{300 + 160 * math.sin(a + 1) * .6:.0f} {400 + 270 * math.cos(a + 1.8):.0f},{300 + 270 * math.sin(a + 1.8) * .6:.0f}" fill="none" stroke="#f6e08a" stroke-width="16" stroke-linecap="round" opacity=".8"/>' for a in [0, math.pi / 2, math.pi, 3 * math.pi / 2])
b = night() + arms + ''.join(dot(400 + ((k * 83) % 700 - 350) * .8, 300 + ((k * 47) % 300 - 150) * .8, 3, '#fff6e0') for k in range(30)) + circ(400, 300, 30, '#fff3b0') + circ(560, 230, 8, '#ffd84a') + lt(600, 190, 'Sun', 's', 'start') + arrow(595, 195, 570, 222)
put(L, 'term.30', b + lt(400, 40, 'Our Milky Way galaxy', 't') + lt(400, 565, 'The Sun is one star out in a spiral arm', 's'))
b = path('M250,250 L550,250 L520,500 L280,500 Z', '#c9ced8') + rect(240, 230, 320, 30, '#aeb4bf', 6) + rect(380, 190, 40, 40, '#4a4f66', 4) + ''.join(circ(400 + k * 26, 150 - k * 30, 24 + k * 6, '#fff').replace('class="o"', 'class="o" opacity=".9"') for k in range(3)) + rect(250, 330, 300, 14, '#8f8f98', 0)
put(L, 'term.31', title('Steam from a cooker’s whistle') + b + T(400, 540, 'steam leaves the whistle at the top', 's'))
put(L, 'term.32', title('A pinhole in foil and a pin') + rect(180, 180, 240, 240, '#c9ced8', 6) + circ(300, 300, 5, DARK) + T(300, 450, 'foil with a tiny hole', 's') + g(circ(0, -60, 16, '#e8593b') + wire([(0, -44), (0, 70)], 6, '#8f8f98') + poly([(-4, 70), (4, 70), (0, 90)], '#8f8f98'), 600, 320) + T(600, 450, 'pin', 's'))
put(L, 'term.34', title('One dot of light on a chip') + rect(200, 160, 400, 280, '#2a2f45', 16) + ''.join(rect(220 + (i % 9) * 40, 180 + (i // 9) * 40, 34, 34, '#4a4f66', 2) for i in range(54)) + circ(420, 300, 12, '#fff3b0') + circ(420, 300, 24, 'none').replace('class="o"', 'class="o" style="stroke:#ffe680;stroke-width:3"') + cap('A tiny spot of light lands on one square', 520))

# ---- light expl
hand = lambda x, y, s=1: g(path('M-40,60 L-40,-10 Q-40,-30 -26,-30 L-26,-70 Q-26,-84 -14,-84 Q-2,-84 -2,-70 L-2,-90 Q-2,-104 10,-104 Q22,-104 22,-90 L22,-80 Q22,-94 34,-94 Q46,-94 46,-80 L46,-60 Q46,-70 58,-68 Q70,-66 66,-50 L60,20 Q50,70 10,80 L-10,80 Z', '#6b6b78'), x, y, s)
b = night() + rect(780, 60, 16, 480, '#d9c9a5', 0) + torch(90, 300, 0, 1.1) + f'<polygon points="150,285 780,150 780,450 150,315" fill="#ffe680" opacity=".2"/>' + hand(400, 300, 1.2) + g(path('M-40,60 L-40,-10 Q-40,-30 -26,-30 L-26,-70 Q-26,-84 -14,-84 Q-2,-84 -2,-70 L-2,-90 Q-2,-104 10,-104 Q22,-104 22,-90 L22,-80 Q22,-94 34,-94 Q46,-94 46,-80 L46,-60 Q46,-70 58,-68 Q70,-66 66,-50 L60,20 Q50,70 10,80 L-10,80 Z', '#1a1d33'), 690, 300, 1.3) + dashed([(150, 290), (400, 215), (690, 195)], '#ffe680', 3) + dashed([(150, 310), (400, 395), (690, 405)], '#ffe680', 3)
put(L, 'expl.0', b + lt(400, 40, 'A hand makes a sharp shadow', 't') + lt(400, 575, 'Light travels in straight lines past the fingers', 's'))
b = f'<rect width="800" height="600" fill="#bfe3f5"/>' + ''.join(f'<circle cx="{x}" cy="300" r="{r}" fill="none" stroke="{c}" stroke-width="4"/>' for x, c in ((130, BLUE), (270, GREEN)) for r in range(30, 140, 30)) + dot(130, 300, 7) + dot(270, 300, 7) + T(200, 480, 'ripples pass through each other', 's')
b += ''.join(circ(470 + k * 38, 260, 14, RED) for k in range(3)) + ''.join(circ(470 + k * 38, 340, 14, BLUE) for k in range(3)) + arrow(450, 260, 560, 300).replace('class="o"', 'class="o" opacity="0"') + ''.join(circ(680 + k * 0, 300 - 40 + k * 40, 14, c) for k, c in enumerate((RED, BLUE))) + ''.join(arrow(*a) for a in ((640, 240, 700, 290), (640, 360, 700, 310))) + T(620, 480, 'marbles collide and scatter', 's')
put(L, 'expl.2', title('Two waves cross; two marble streams crash') + rect(20, 120, 360, 330, '#bfe3f5', 14) + '<clipPath id="cq"><rect x="24" y="124" width="352" height="322"/></clipPath><g clip-path="url(#cq)">' + ''.join(f'<circle cx="{x}" cy="285" r="{r}" fill="none" stroke="{c}" stroke-width="4"/>' for x, c in ((120, BLUE), (260, GREEN)) for r in range(30, 120, 28)) + '</g>' + dot(120, 285, 7) + dot(260, 285, 7) + T(200, 490, 'ripples pass right through', 's') + T(200, 520, 'each other', 's') + rect(420, 120, 360, 330, '#fff', 14) + ''.join(circ(450 + k * 40, 230, 14, RED) for k in range(3)) + ''.join(circ(450 + k * 40, 340, 14, BLUE) for k in range(3)) + ''.join(arrow(*a) for a in ((560, 240, 640, 285), (560, 330, 640, 295))) + circ(670, 290, 16, RED) + circ(700, 270, 14, BLUE) + circ(700, 320, 14, RED) + T(600, 490, 'marbles bounce off each other', 's'))
b = night() + rect(60, 250, 480, 100, '#3a3f5c', 0) if False else ''
b = rect(0, 0, 800, 600, '#fff3d0', 0) + rect(40, 200, 300, 200, '#2a2f45', 0) + rect(40, 200, 300, 200, '#8f8f98', 0) + ''.join(rect(340 + k * 60, 200, 30 + (k % 2) * 10, 200, ['#fff3b0', '#6b6b78'][k % 2], 0) for k in range(7)) + T(190, 310, 'rod', 't') + wire([(340, 200), (340, 400)], 4) 
b = night() + rect(60, 190, 330, 220, '#8f8f98', 0) + T(225, 310, 'thin rod', 's') + ''.join(rect(390 + k * 36, 190, 30 + 6 * (k % 2) * (0 if k > 4 else 1), 220, ['#fff3b0', '#3a3f5c'][k % 2], 0) for k in range(8)) + wire([(390, 190), (390, 410)], 3, '#ffe680') + lt(560, 450, 'narrow light and dark bands', 's') + lt(560, 150, 'light beyond the edge', 's')
put(L, 'expl.3', b + lt(400, 40, 'A shadow edge has faint bands', 't'))
b = night() + circ(400, 300, 22, '#fff3b0') + circ(400, 300, 48, 'none').replace('class="o"', 'class="o" style="stroke:#ffe680;stroke-width:2"') + ''.join(circ(400 + dx, 300 + dy, 11, c) for dx, dy, c in ((-140, 0, RED), (140, 0, RED), (0, -140, BLUE), (0, 140, BLUE), (-280, 0, YEL), (280, 0, YEL), (0, -230, GREEN), (0, 230, GREEN))) + lt(400, 40, 'Through a thin cloth: one lamp, a cross of spots', 't').replace('t', 't') + lt(400, 580, 'a small bright lamp in the middle', 's')
put(L, 'expl.4', b)
b = rect(0, 0, 800, 600, '#10142b', 0) + ''.join(f'<circle cx="150" cy="{300 + (k - 1.5) * 0}" r="0"/>' for k in range(0)) 
sl = rect(200, 60, 18, 170, '#d9c9a5', 0) + rect(200, 250, 18, 100, '#d9c9a5', 0) + rect(200, 370, 18, 170, '#d9c9a5', 0)
b = night() + sl + ''.join(f'<path d="M218,{y} A{r},{r} 0 0 1 218,{y + 1 if False else y}" />' for y, r in ()) + ''.join(f'<path d="M{218},{y} Q{400},{y + (y - 300) * .4} {600},{y + (y - 300) * 1.2}" fill="none" stroke="#ffe680" stroke-width="2" opacity=".6"/>' for y in (240, 360) for _ in [0]) + ''.join(f'<path d="M218,{y} C300,{y} 400,{300 + (k - 5) * 22} 600,{300 + (k - 5) * 22}" fill="none" stroke="#ffe680" stroke-width="1.6" opacity=".35"/>' for y in (240, 360) for k in range(11)) + ''.join(rect(600, 130 + k * 50, 40, 34, '#fff3b0' if k % 2 == 0 else '#1b1f3a', 0) for k in range(8)) + lt(120, 280, 'light in', 's') + arrow(60, 300, 190, 300) + lt(700, 150, 'bright', 's', 'start') + lt(700, 200, 'dark', 's', 'start')
b += lt(400, 40, 'Two slits, a striped screen', 't') + lt(400, 575, 'bright: crest meets crest    dark: crest meets trough', 's')
put(L, 'expl.5', b.replace("lt(", "lt("))
b = night() + rect(120, 240, 560, 120, '#3a3f5c', 0) + lt(400, 305, 'thin soap film', 's') + ''.join(wire([(150, 150 + 0), (250, 240)], 5, '#fff6e0') if False else '' for _ in range(1))
b += wire([(200, 90), (300, 240)], 5, '#ffe680') + wire([(300, 240), (340, 90)], 4, RED) + wire([(300, 360), (360, 240)], 4, RED).replace('stroke="#e8593b"', 'stroke="#e8593b"') + wire([(300, 240), (330, 360), (400, 450)], 4, '#6bb0ff') if False else ''
b = night() + rect(100, 250, 600, 100, '#6b8fb0', 0) + lt(400, 307, 'thin soap film', 's') + wire([(160, 80), (300, 250)], 5, '#ffe680') + wire([(300, 250), (360, 80)], 4, RED) + wire([(300, 250), (350, 350), (430, 80)], 4, '#ff9a9a') + wire([(520, 80), (560, 250)], 4, '#6bb0ff') + wire([(560, 250), (590, 350), (640, 80)], 4, '#6bb0ff') + lt(210, 470, 'red: the two reflections', 's') + lt(210, 500, 'cancel', 's') + lt(600, 470, 'blue: the two reflections', 's') + lt(600, 500, 'add: bright blue', 's') + lt(400, 40, 'Colours in a soap bubble', 't')
put(L, 'expl.6', b)
b = night() + torch(80, 300, 0, 1) + f'<polygon points="140,290 400,270 640,170 640,430 400,330 140,310" fill="#ffe680" opacity=".15"/>' + rect(400, 270, 14, 60, '#c9ced8', 6) + lt(407, 365, 'round disc', 's') + rect(640, 100, 14, 400, '#d9c9a5', 0) + circ(710, 300, 62, '#1a1d33') + circ(710, 300, 8, '#fff3b0') + lt(710, 400, 'tiny bright', 's') + lt(710, 425, 'dot', 's') + lt(400, 40, 'A round shadow with a bright centre', 't')
put(L, 'expl.7', b.replace('circ(745', 'circ(745'))
b = night() + circ(110, 300, 14, '#fff3b0') + ''.join(thin(110 + 22 * math.cos(a), 300 + 22 * math.sin(a), 110 + 40 * math.cos(a), 300 + 40 * math.sin(a), '#ffe680', 4) for a in [k * math.pi / 4 for k in range(8)]) + sinewave(170, 600, 300, 60, 2.5, '#6bb0ff') + ''.join(arrow(170 + 430 * f, 300, 170 + 430 * f, 245).replace('class="o"', 'class="o" style="stroke-width:3"') for f in (.1, .5, .9)) + ''.join(arrow(170 + 430 * f, 300, 170 + 430 * f, 355) for f in (.3, .7)) + f'<ellipse cx="700" cy="300" rx="40" ry="70" fill="none" stroke="#ffe680" stroke-width="6"/>' + ''.join(circ(170 + 430 * f, 400, 14, '#fff6e0') + dot(170 + 430 * f, 400, 4) for f in (.1, .5, .9)) + ''.join(circ(170 + 430 * f, 400, 14, '#fff6e0') + thin(170 + 430 * f - 8, 392, 170 + 430 * f + 8, 408, INK, 3) + thin(170 + 430 * f - 8, 408, 170 + 430 * f + 8, 392, INK, 3) for f in (.3, .7))
put(L, 'expl.8', b + lt(110, 370, 'spark', 's') + lt(700, 400, 'wire loop', 's') + lt(385, 470, 'arrows: electric    dots and crosses: magnetic', 's') + lt(400, 40, 'A wave of electric and magnetic pushes', 't') + lt(400, 570, 'It crosses the room and shakes the electrons in the loop', 's'))
plate = lambda x: rect(x, 330, 280, 40, '#c9ced8', 6)
b = sky('#fff6e0') + plate(40) + plate(480) + ''.join(g(path('M-14,0 q5,-9 10,0 t10,0 t10,0', 'none', 6, '#8b00ff'), 120 + k * 60, 220, 1, 75) for k in range(3)) + ''.join(dot(110 + k * 60, 300 - k * 10, 10, BLUE) + '' for k in range(0)) + dot(110, 300, 10, BLUE) + dot(235, 290, 10, BLUE) + arrow(110, 320, 110, 250).replace('stroke', 'stroke') if False else ''
b = sky('#fff6e0') + plate(40) + plate(480) + ''.join(photon(110 + k * 70, 190 + (k % 2) * 25, '#8b00ff', 1.1, 90) for k in range(3)) + dot(130, 290, 10, BLUE) + arrow(130, 285, 130, 235).replace('class="o"', 'class="o" opacity="0"') + dot(250, 270, 10, BLUE) + ''.join(photon(510 + k * 45, 120 + (k % 3) * 30, '#ff3b3b', 1.4, 90) for k in range(6)) + T(180, 420, 'dim violet light', 's') + T(180, 450, 'a few electrons escape', 's') + T(620, 420, 'very bright red light', 's') + T(620, 450, 'no electrons escape', 's') + title('Colour matters more than brightness') + cross(620, 500, 14)
put(L, 'expl.9', b)
b = sky('#fff6e0') + rect(60, 330, 680, 40, '#c9ced8', 6) + path('M250,110 q15,-24 30,0 t30,0 t30,0', 'none', 12, '#8b00ff') + arrow(330, 140, 360, 235).replace('class="o"', 'class="o" style="stroke:#8b00ff"') + dot(380, 310, 12, BLUE) + arrow(380, 300, 450, 230) + T(520, 230, 'electron freed', 's', 'start') + ''.join(path(f'M{80 + k * 90},110 q8,-14 16,0 t16,0', 'none', 5, '#ff3b3b') + arrow(95 + k * 90, 140, 105 + k * 90, 280) for k in range(0) ) + ''.join(g(path('M0,0 q6,-12 12,0 t12,0', 'none', 4, '#ff3b3b'), 80 + k * 70, 90 + (k % 2) * 40, 1, 80) + arrow(92 + k * 70, 140 + (k % 2) * 40, 96 + k * 70, 300) .replace('marker-end="url(#a)"', '') for k in range(3)) + T(400, 430, 'one violet packet frees an electron', 's') + T(400, 465, 'red packets are too weak, however many arrive', 's') + title('One packet, one electron')
put(L, 'expl.10', b)
b = sky('#fff6e0') + path('M110,170 L110,300 Q110,360 170,360 L240,360 Q300,360 300,300 L300,170 Z', '#c9ced8') + path('M120,310 L120,350 Q150,350 230,350 L290,350 L290,310 Z', '#8ec5e8') + path('M160,110 q4,24 -6,36 q-10,-12 6,-36 Z', '#8ec5e8') + T(200, 420, 'a trickle fills it', 's') + T(200, 450, 'slowly', 's') + circ(530, 260, 55, '#fff3b0').replace('#fff3b0', '#3a3f5c') + circ(660, 260, 55, '#fff3b0') + T(530, 345, 'bright red: dark', 's') + T(660, 345, 'dim blue: glows', 's') + ''.join(photon(500 + k * 36, 150, '#ff3b3b', .9, 90) for k in range(2)) + ''.join(photon(660 + k * 24, 150 + k * 10, '#3b6bff', .7, 90) for k in range(0)) + photon(660, 150, '#3b6bff', .9, 90) + title('Not a bucket filling up') + T(530, 395, 'A glow star needs the right colour,', 's') + T(530, 425, 'not a slow build-up', 's')
put(L, 'expl.11', b)
b = sky('#2a2f45') + ''.join(rect(260 + (i % 4) * 70, 210 + (i // 4) * 70, 60, 60, '#4a4f66', 4) for i in range(16)) + ''.join(photon(290 + c * 70, 130 + (r % 2) * 20, '#ffe680', .8, 90) for c, r in ((0, 0), (2, 1)) ) + ''.join(dot(290 + c * 70, 240 + r * 70, 9, BLUE) for c, r in ((0, 0), (2, 1), (1, 2), (3, 3))) + rect(600, 250, 150, 100, '#fff', 8) + T(675, 330, '4', 't').replace('class="t"', 'class="t" style="font-size:70px;font-family:monospace"') + lt(400, 40, 'Each packet frees one electron', 't') + lt(680, 230, 'counter', 's') + lt(400, 580, 'Count the electrons to count the packets', 's')
put(L, 'expl.12', b)
b = night() + rect(300, 170, 200, 300, '#e6f4fb', 20) + rect(300, 330, 200, 140, '#8ec5e8', 20) + wire([(60, 300), (300, 300)], 10, '#7ab648') + wire([(500, 300), (620, 300)], 10, '#7ab648') + wire([(500, 310), (620, 380)], 4, '#c8e060') + circ(400, 380, 50, 'none').replace('fill="none"', 'fill="#fff6e0" opacity=".25"') + ''.join(dot(380 + k * 20, 380 + (k % 2) * 14, 7, PUR) for k in range(3)) + lt(180, 270, 'green in', 's') + lt(560, 270, 'mostly green', 's') + lt(600, 420, 'a few a different colour', 's').replace('x="600"', 'x="620"') + lt(400, 150, 'bottle of clear liquid', 's') + lt(400, 520, 'molecule in the liquid, shaking', 's') + lt(400, 40, 'Light gives a molecule a little energy', 't')
put(L, 'expl.13', b)
def dotpanel(x, n, seed, stripes=False):
    r = random.Random(seed); b = rect(x, 150, 220, 300, '#1b1f3a', 6)
    if stripes:
        for k in range(1, 4): pass
        for _ in range(n):
            col = r.choice([0, 1, 2, 3, 4]); xx = x + 30 + col * 40 + r.uniform(-10, 10); b += dot(xx, r.uniform(160, 440), 5, '#ffe680')
    else:
        for _ in range(n): b += dot(x + r.uniform(10, 210), r.uniform(160, 440), 5, '#ffe680')
    return b
b = night() + dotpanel(30, 10, 1) + dotpanel(290, 120, 2) + dotpanel(550, 400, 3, True) + lt(140, 490, 'a few dots', 's') + lt(400, 490, 'many dots', 's') + lt(660, 490, 'stripes appear', 's') + lt(400, 40, 'Single dots build up stripes', 't') + lt(400, 570, 'Every dot is one packet; together they make waves’ stripes', 's')
put(L, 'expl.14', b.replace('waves’ stripes', 'the stripes'))
b = sky('#fff6e0') + rect(30, 100, 350, 450, '#fff', 10) + rect(420, 100, 350, 450, '#fff', 10) + sinewave(70, 340, 160, 36, 3, BLUE) + dot(595, 160, 16, YEL) + T(205, 245, 'WAVE', 't') + T(595, 245, 'PACKET', 't') + ''.join(rect(70 + k * 30, 300, 16, 60, '#222' if k % 2 else '#ffe680', 0) for k in range(9)) + T(205, 395, 'stripes', 's') + circ(150, 450, 22, '#e6f4fb').replace('#e6f4fb', '#cfe9f7') + T(150, 500, 'bubble', 's') + circ(260, 450, 22, '#222') + circ(260, 450, 6, '#fff3b0') + T(260, 500, 'shadow spot', 's') + rect(470, 300, 90, 40, '#c9ced8', 4) + T(515, 375, 'metal plate', 's') + g(poly([(0, -22), (6, -6), (22, -6), (9, 4), (14, 20), (0, 10), (-14, 20), (-9, 4), (-22, -6), (-6, -6)], '#fff3b0'), 640, 330) + T(640, 375, 'glow star', 's') + rect(540, 430, 60, 50, '#2a2f45', 6) + T(570, 510, 'camera chip', 's') + title('Two pictures of light')
put(L, 'expl.15', b)
b = rect(60, 160, 270, 260, '#2a2f45', 24) + circ(195, 290, 80, '#4a4f66') + circ(195, 290, 56, '#8ec5e8') + circ(195, 290, 18, '#fff3b0') + rect(90, 360, 210, 120, '#e6f4fb', 8) if False else ''
b = sky('#cfe9f7') + path('M150,100 L150,500', 'none', 0) + rect(80, 200, 240, 200, '#2a2f45', 20) + circ(200, 300, 70, '#c9ced8') + circ(200, 300, 46, '#8ec5e8') + ''.join(wire([(110 + k * 30, 80), (150 + k * 22, 230)], 4, '#ffe680') for k in range(3)) + path('M350,320 L430,320', 'none', 0) + rect(430, 250, 300, 160, '#2a2f45', 14) + ''.join(rect(445 + (i % 8) * 34, 265 + (i // 8) * 36, 28, 30, '#4a4f66', 2) for i in range(32)) + ''.join(photon(480 + k * 90, 180 + (k % 2) * 10, '#f2a516', .9, 90) for k in range(3)) + ''.join(arrow(480 + k * 90, 210, 480 + k * 90, 255) for k in range(3)) + T(200, 440, 'coated lens', 's') + T(580, 440, 'grid chip', 's') + T(200, 70, 'light waves', 's') + T(580, 150, 'single packets', 's') + title('Inside a phone camera') + wire([(320, 300), (430, 330)], 4, '#ffe680')
put(L, 'expl.18', b)
b = night() + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="600" stroke="#6b6b8f" stroke-width="2" opacity=".6"/>' for x in range(40, 800, 28)) + ''.join(f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="#6b6b8f" stroke-width="2" opacity=".6"/>' for y in range(40, 600, 28)) + circ(400, 300, 22, '#fff3b0') + ''.join(circ(400 + dx, 300 + dy, 11, c) for dx, dy, c in ((-140, 0, RED), (140, 0, RED), (0, -140, BLUE), (0, 140, BLUE), (-280, 0, YEL), (280, 0, YEL))) + lt(400, 40, 'A fine net makes one lamp into many', 't') + lt(400, 580, 'one far boat lamp, a cross of small coloured lamps', 's')
put(L, 'story.2', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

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
b = rect(40, 230, 720, 18, '#8b5a2b', 4) + ''.join(bottle(90 + i * 110, 120, 60, 90, [BLUE, GREEN, YEL, ORG][i % 4], True) for i in range(5)) + warn(660, 140, 1.3) + T(660, 200, 'keep up high', 's').replace('x="660"', 'x="640"')
put(M, 'term.35', title('Up high and shut') + b + rect(280, 330, 240, 180, '#d9c9a5', 8) + T(400, 430, 'a step the child can’t use', 's').replace('a step the child can’t use', 'out of reach') + cap('Medicines and cleaners: closed, high, away', 575))
b = rect(300, 340, 200, 190, '#8f8f98', 10) + el(400, 340, 100, 18, '#5a5a66') + ''.join(circ(400 + dx, 250 + dy, r, '#b8bcc6') for dx, dy, r in ((0, 0, 70), (-60, -40, 55), (70, -30, 60), (10, -110, 55), (-50, -110, 40)))
put(M, 'term.36', title('Fumes from a bucket') + b + T(400, 580, 'Mixing cleaners can make a harmful gas', 's') + T(620, 200, 'do not breathe it', 's'))
b = rect(260, 80, 280, 440, '#2a2f45', 40) + rect(290, 140, 220, 320, '#d6f0ff', 10) + T(400, 250, '112', 't').replace('class="t"', 'class="t" style="font-size:80px"') + circ(400, 380, 30, GREEN) + rect(380, 372, 40, 16, '#fff', 4) + T(400, 330, 'emergency', 's')
put(M, 'term.37', title('In an emergency call') + b + cap('112 works across India', 570))
b = wire([(80, 440), (720, 440)], 4) + ''.join(thin(80 + k * 64, 430, 80 + k * 64, 450, INK, 3) for k in range(11)) + path('M80,380 L400,380 L400,250 L720,250', 'none', 8, ORG) + dashed([(400, 250), (400, 440)], RED, 4) + T(400, 480, 'harm begins here', 's') + T(240, 345, 'no harm seen', 's') + T(560, 215, 'harm', 's') + T(80, 520, 'less', 's', 'start') + T(720, 520, 'more', 's', 'end')
put(M, 'term.38', title('A step where harm begins') + b + cap('Amount of the substance', 575))
b = arrow(100, 500, 100, 100).replace('class="o"', 'class="o"') + arrow(100, 500, 700, 500) + path('M130,470 Q300,460 400,300 T620,470', 'none', 7, BLUE) + qmark(400, 250, 70) + T(400, 550, 'dose', 's') + T(60, 300, 'effect', 's', 'end')
put(M, 'term.39', title('Up, then down?') + b)
put(M, 'term.40', title('A warm ginger drink') + path('M300,260 L500,260 L480,450 Q400,480 320,450 Z', '#e8a46a') + path('M500,300 q50,0 50,50 q0,50 -40,50', 'none', 8) + ''.join(path(f'M{360 + k * 40},230 q-14,-20 0,-40 q14,-20 0,-40', 'none', 5, '#b4b8c2') for k in range(3)) + g(el(0, 0, 40, 28, '#e9c46a') + el(0, 0, 18, 12, '#f4dc8e'), 200, 430) + g(el(0, 0, 40, 28, '#e9c46a') + el(0, 0, 18, 12, '#f4dc8e'), 260, 480) + T(230, 530, 'ginger', 's') + qmark(650, 360, 130) + cap('Does it work as a medicine? Test it fairly.', 575))

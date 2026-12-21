"""Code-drawn diagrams for Science units: populations L5, current and resistance L5, microcontrollers L5, static and charge L5,
energy around us L5, engines and fridges L5.
python3 app/build/drawings_py/l45_h106.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, INK
from l45_h104 import (rect, path, thin, T, title, ar, drop, sun, flame, clock, pot, plate, thermo, table, ball, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, CU)

out = {}
PO, CR, MC, ST, EN, EF = ('sci.ecology.populations.L5', 'sci.electricity.current-and-resistance.L5', 'sci.electricity.microcontrollers.L5',
                          'sci.electricity.static-and-charge.L5', 'sci.energy.energy-around-us.L5', 'sci.energy.engines-and-fridges.L5')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def dash(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="4" stroke-dasharray="4 10" stroke-linecap="round"/>'
def pline(pts, col=RED, w=7):
    return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def curvef(fn, x0=110, x1=730, y0=480, y1=120, col=RED):
    return pline([(x0 + (x1 - x0) * t / 80, y0 - (y0 - y1) * fn(t / 80)) for t in range(81)], col)
def axes(x0=100, y0=490, x1=740, y1=100, xl='time', yl='number'):
    return (ar(x0, y0, x1, y0) + ar(x0, y0, x0, y1) + T(x1 - 20, y0 + 38, xl) + T(x0 + 10, y1 - 12, yl))
def sq(x, y, w, f='#fff', r=4): return rect(x, y, w, w, f, r)
def bean(x, y, rot=20): return el(x, y, 9, 6, '#a0522d', rot)
def mark(x, y): return thin(x - 70, y - 70, x + 70, y + 70, RED, 12) + thin(x - 70, y + 70, x + 70, y - 70, RED, 12)

# ---------- populations ----------
def crow(x, y, s=1, rot=0):
    return g(el(0, 0, 30, 18, '#2b2b36') + circ(30, -14, 12, '#2b2b36') + poly([(40, -16), (56, -11), (40, -8)], '#8a8a95') + dot(33, -17, 3, '#fff') + poly([(-26, 4), (-56, 14), (-28, 14)], '#2b2b36')
             + thin(-5, 16, -5, 34) + thin(8, 16, 8, 34), x, y, s, rot)
put(PO, 'term.0', thin(30, 270, 770, 250, INK, 5) + thin(30, 330, 770, 310, INK, 5) + ''.join(crow(130 + k * 105, 250 - k * 3 + (k % 2) * 60, .9) for k in range(6))
    + f'<ellipse cx="400" cy="300" rx="350" ry="115" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="4 10" stroke-linecap="round"/>' + T(400, 480, 'one flock = one population', 's') + title('A population'))
def grains(x, y, n, k=1):
    pts = [(-20, 0), (0, 0), (20, 0), (-30, -12), (-10, -12), (10, -12), (30, -12), (-20, -24), (0, -24), (20, -24), (-10, -36), (10, -36), (0, -48)]
    return ''.join(el(x + dx * k, y + dy * k, 9 * k, 6 * k, '#fffbe8', 20 * dx) for dx, dy in pts[:n])
put(PO, 'term.3', table(400, '#c9a06a') + ''.join(grains(110 + k * 190, 400, n, 1.5) + T(110 + k * 190, 470, str(n), 't') for k, n in enumerate((1, 2, 4, 8))) + ar(100, 570, 700, 570) + title('Each heap is double the one before'))
def rod(x, y, w=90, h=36, f='#9bd36b'): return rect(x - w / 2, y - h / 2, w, h, f, h / 2) + dot(x - 12, y, 4) + dot(x + 12, y + 3, 4)
put(PO, 'term.4', rod(120, 300) + ar(190, 300, 250, 300) + ''.join(rod(330, 250 + k * 100) for k in range(2)) + ar(400, 300, 460, 300) + ''.join(rod(540 + (k % 2) * 110, 240 + (k // 2) * 120, 90) for k in range(4))
    + clock(250, 440, 34) + T(250, 510, '20 min', 's') + T(120, 360, '1', 't') + T(330, 400, '2', 't') + T(595, 530, '4', 't') + title('Bacteria splitting'))
def mosq(x, y, s=1):
    return g(el(0, 0, 14, 6, '#4a4a55') + circ(16, 0, 5, '#4a4a55') + thin(20, 3, 32, 8) + el(-2, -10, 12, 5, '#dff0ff', -30) + ''.join(thin(k * 6 - 6, 4, k * 8 - 12, 16, INK, 2) for k in range(3)), x, y, s)
put(PO, 'term.5', rect(-10, 400, 820, 210, '#d9b87a', 0) + ''.join(thin(40 + k * 90, 470 + (k % 3) * 40, 70 + k * 90, 455 + (k % 3) * 40, '#b8975a', 3) for k in range(8))
    + path('M300,430 Q310,520 400,520 Q490,520 500,430Z', '#c9a870') + el(400, 432, 100, 16, '#8a6a3a') + el(400, 436, 80, 10, '#7cc4ee') + ''.join(mosq(300 + k * 60, 370 - (k % 2) * 45, 1.6) for k in range(4))
    + T(400, 585, 'A small place can hold only a few', 's') + title('One puddle, a few mosquitoes'))
LIM = lambda y: dash(100, y, 740, y)
put(PO, 'term.7', axes() + LIM(200) + curvef(lambda t: 1 / (1 + math.exp(-12 * (t - .4))) * .87 + .02) + T(640, 185, 'limit', 's') + title('S-shaped growth'))
put(PO, 'term.8', axes() + curvef(lambda t: .01 + .98 * (math.exp(4.2 * t) - 1) / (math.exp(4.2) - 1)) + title('J-shaped growth'))
put(PO, 'term.9', axes() + LIM(260) + curvef(lambda t: min(.95, .05 + .9 * t ** 1.2 * 1.05)) + rect(600, 478, 130, 12, '#a9794a', 4) + T(665, 530, 'bare ground', 's') + T(160, 245, 'limit', 's') + title('Over the limit'))
put(PO, 'term.10', axes() + curvef(lambda t: .9 * math.exp(-5 * t) + .03) + title('A steep fall'))
put(PO, 'term.14', axes() + curvef(lambda t: .5 + .3 * math.sin(t * 2 * math.pi * 3.5 - 1.5)) + ''.join(thin(176 + k * 177, 480, 176 + k * 177, 200, GREY, 2) for k in range(4)) + title('Regular waves'))
put(PO, 'term.15', axes() + curvef(lambda t: .55 + .28 * math.sin(t * 2 * math.pi * 3), col=BLUE) + curvef(lambda t: .55 + .28 * math.sin(t * 2 * math.pi * 3 - 1.1), col=RED)
    + thin(162, 150, 198, 150, INK, 4) + poly([(162, 150), (172, 143), (172, 157)], INK) + poly([(198, 150), (188, 143), (188, 157)], INK) + circ(300, 560, 10, BLUE) + T(320, 568, 'prey', 's', 'start') + circ(430, 560, 10, RED) + T(450, 568, 'predator', 's', 'start') + title('Second wave follows the first'))
put(PO, 'expl.1', ''.join(sq(30 + k * 125, 280, 110) + grains(85 + k * 125, 380, (1, 2, 4, 7, 10, 13)[k]) + T(85 + k * 125, 450, str(2 ** k), 's') for k in range(6)) + ''.join(el(790 + dx, 395 + dy, 9, 6, '#fffbe8', 30 * dx) for dx, dy in ((-8, 8), (-14, -4))) + ar(100, 200, 700, 200) + T(400, 150, 'Each square: double the grains', 't') + title('Doubling'))
put(PO, 'expl.2', rect(-10, 470, 820, 140, '#c9a06a', 0) + pot(220, 450, 1.3) + thin(220, 400, 220, 290, '#5a8a2a', 8) + ''.join(el(220 + dx, 290 + dy, 24, 10, '#cfe8a8', r) for dx, dy, r in ((-30, 30, -30), (30, 0, 30), (-26, 90, -20))) + sun(120, 120, 40)
    + rect(500, 330, 100, 130, '#fffbe8', 8) + T(550, 395, 'nitrogen', 's') + T(550, 425, 'empty', 's') + path('M640,380 L700,380 L720,460 L630,460Z', SKY) + T(660, 500, 'water', 's') + T(220, 540, 'pale, small leaves', 's') + title('Missing one thing'))
def grid(x, y, n, w, beans=()):
    return ''.join(sq(x + c * w, y + r * w, w, '#fff', 2) for r in range(n) for c in range(n)) + ''.join(bean(x + (c + .5) * w, y + (r + .5) * w, 20 + 40 * (c + r)) for r, c in beans)
FULL = [(r, c) for r in range(6) for c in range(6)]
put(PO, 'expl.3', axes(60, 480, 400, 110, 'time', 'number') + LIM(190) + curvef(lambda t: 1 / (1 + math.exp(-12 * (t - .4))) * .87 + .02, 70, 390, 480, 120) + T(75, 180, 'K', 't') + grid(470, 170, 6, 46, FULL) + T(610, 500, '36 squares, 36 beans = K', 's') + title('Full up'))
def hen(x, y, s=1, col='#c97a3a'):
    return g(el(0, 0, 32, 24, col) + circ(30, -22, 13, col) + poly([(41, -24), (56, -19), (41, -15)], YEL) + poly([(26, -36), (32, -44), (38, -36)], RED) + dot(34, -26, 3) + poly([(-28, -8), (-50, -22), (-34, 6)], col) + thin(-4, 22, -4, 38) + thin(10, 22, 10, 38), x, y, s)
def pen(x, n):
    return rect(x, 190, 330, 290, '#f1dcae', 10) + ''.join(hen(x + 50 + (k % 4) * 70, 270 + (k // 4) * 80, .9 if n > 5 else 1.1) for k in range(n))
put(PO, 'expl.5', pen(40, 12) + pen(430, 3) + ''.join(f'<path d="M{70 + k * 85},215 q10,-14 20,0 t20,0" fill="none" stroke="{GREEN}" stroke-width="4"/>' for k in range(3)) + T(205, 530, 'crowded: illness spreads fast', 's') + T(595, 530, 'room: spreads slowly', 's') + title('Crowding and illness'))
def reindeer(x, y, s=1):
    return g(el(0, 0, 30, 17, '#8a6a4a') + circ(34, -16, 11, '#8a6a4a') + thin(34, -26, 26, -48, INK, 3) + thin(30, -38, 42, -46, INK, 3) + thin(38, -26, 48, -46, INK, 3) + ''.join(thin(dx, 12, dx, 38) for dx in (-20, -8, 12, 24)), x, y, s)
put(PO, 'expl.6', axes(60, 330, 740, 70, 'years', 'reindeer') + curvef(lambda t: min(.95, .05 + 1.4 * t ** 1.5) if t < .62 else max(.03, .95 * math.exp(-9 * (t - .62))), 70, 730, 330, 90) + dash(70, 150, 740, 150) + T(130, 135, 'limit', 's')
    + el(400, 500, 290, 70, '#d9e8c8') + ''.join(reindeer(300 + k * 90, 480 + (k % 2) * 20, .9) for k in range(3)) + T(400, 590, 'bare island, a few left', 's'))
def orange(x, y, mites=0):
    return circ(x, y, 40, '#f28c28') + ''.join(dot(x + dx, y + dy, 3.5, '#4a2a1a') for dx, dy in ((-14, -10), (10, -18), (16, 8), (-8, 16), (0, -2))[:mites])
put(PO, 'expl.10', rect(60, 200, 680, 280, '#e8d8b8', 18) + ''.join(orange(150 + c * 125, 280 + r * 115, (5, 0, 3, 0, 4, 2)[r * 5 + c] if r * 5 + c < 6 else 0) for r in range(2) for c in range(5))
    + ''.join(thin(210 + c * 125, 215, 210 + c * 125, 465, '#fff6a0', 9) for c in range(4)) + thin(100, 337, 700, 337, '#fff6a0', 9) + T(400, 530, 'yellow lines: petroleum jelly', 's') + T(400, 575, 'tiny dots: mites', 's') + title('Mites cannot cross'))
def flask(x, y, f, n, glow=False):
    b = path(f'M{x-30},{y} L{x-30},{y+60} L{x-110},{y+200} Q{x-120},{y+230} {x-90},{y+230} L{x+90},{y+230} Q{x+120},{y+230} {x+110},{y+200} L{x+30},{y+60} L{x+30},{y}Z', f)
    return b + ''.join(circ(x - 60 + (k * 37) % 120, y + 190 - (k * 23) % 30, 5 if not glow else 7, '#e8fff8' if glow else '#2a4a5a') for k in range(n))
put(PO, 'expl.14', flask(210, 180, '#2a5a8a', 4) + flask(590, 180, '#3adbb8', 20, True) + T(210, 460, 'few bacteria: dark', 's') + T(590, 460, 'crowded: glow', 's') + title('Sea bacteria count their neighbours'))
put(PO, 'story.6', rect(160, 90, 480, 420, '#fffbe8', 12) + ''.join(thin(190, 160 + k * 38, 610, 160 + k * 38, '#cfd8e8', 2) for k in range(9)) + T(400, 150, 'TAHR', 't') + thin(330, 142, 470, 142, RED, 6) + T(400, 250, 'WHAT THE HILL', 't') + T(400, 290, 'CAN FEED', 't') + title('A better question'))
put(PO, 'setup.e1.0', rect(150, 110, 500, 450, '#fffbe8', 8) + ''.join(T(246 + k * 52, 188, str(k + 1), 's') + T(195, 233 + k * 52, str(k + 1), 's') for k in range(6)) + grid(220, 200, 6, 52, [(1, 2), (4, 4)]) + title('Draw 36 squares'))

# ---------- current and resistance ----------
def wire(pts, col=CU, w=8): return pline(pts, col, w)
def minus(x, y, r=13, f='#bfe3f5'): return circ(x, y, r, f) + thin(x - 6, y, x + 6, y, INK, 4)
def plus(x, y, r=13, f='#f9c6c0'): return circ(x, y, r, f) + thin(x - 6, y, x + 6, y, INK, 4) + thin(x, y - 6, x, y + 6, INK, 4)
def aa(x, y, w=110, h=44):
    return rect(x - w / 2, y - h / 2, w - 6, h, '#e8a838', 8) + rect(x + w / 2 - 8, y - 11, 14, 22, STEEL, 3) + rect(x - w / 2, y - h / 2, 22, h, '#6b6b78', 6) + plus(x + 18, y, 11) + minus(x - w / 2 + 11, y, 9)
def bulb(x, y, lit=False, s=1):
    gl = ''.join(thin(x + math.cos(a) * 52 * s, y - 36 * s + math.sin(a) * 52 * s, x + math.cos(a) * 72 * s, y - 36 * s + math.sin(a) * 72 * s, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)]) if lit else ''
    return gl + circ(x, y - 36 * s, 34 * s, '#ffe96a' if lit else '#eaf6ff') + rect(x - 18 * s, y - 6 * s, 36 * s, 22 * s, STEEL, 4) + pline([(x - 10 * s, y - 6 * s), (x - 10 * s, y - 34 * s)] + [(x - 10 * s + k * 5 * s, y - (40 if k % 2 else 28) * s) for k in range(1, 4)] + [(x + 10 * s, y - 34 * s), (x + 10 * s, y - 6 * s)], INK, 3)
def loop(x0, y0, x1, y1, col=CU): return pline([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], col, 8)
def resistor(x, y, w=120): return pline([(x - w / 2, y), (x - w / 2 + 14, y)] + [(x - w / 2 + 14 + k * (w - 28) / 6 + (w - 28) / 12, y + (-22 if k % 2 == 0 else 22)) for k in range(6)] + [(x + w / 2 - 14, y), (x + w / 2, y)], INK, 5)
def pipe(x, y, w, h, flow=3): return rect(x, y, w, h, '#dfeef5', 10) + ''.join(ar(x + 20, y + h * (k + 1) / (flow + 1), x + w - 20, y + h * (k + 1) / (flow + 1)) for k in range(flow))
def wirebox(x, y, w, h, n=4):
    return rect(x, y, w, h, '#e0a46a', h / 3) + ''.join(minus(x + w * (k + .5) / n, y + h / 2, min(13, h / 2 - 3)) for k in range(n))
put(CR, 'term.0', wirebox(60, 250, 680, 80, 8) + dash(400, 200, 400, 380, RED) + T(400, 420, 'count here', 's') + ar(250, 470, 560, 470) + T(400, 510, 'dots drift along', 's') + title('Counting the flow'))
put(CR, 'term.1', wirebox(60, 250, 680, 80, 8) + T(400, 400, 'each dot: a minus charge', 's') + title('Charges in a wire'))
put(CR, 'term.2', rect(60, 230, 680, 140, '#e0a46a', 40) + minus(400, 300, 50) + T(400, 440, 'one tiny charge', 's') + title('One electron'))
put(CR, 'term.3', wirebox(60, 250, 680, 80, 6) + dash(420, 190, 420, 390, RED) + T(420, 430, 'count here', 's') + T(560, 220, '1', 't') + T(420, 170, '', 's') + title('Charge past a spot'))
put(CR, 'term.4', aa(400, 330, 340, 110) + ar(260, 220, 540, 220) + T(400, 190, 'push', 't') + title('A cell pushes charge'))
put(CR, 'term.5', aa(260, 300, 220, 80) + aa(500, 300, 220, 80) + T(380, 430, '1.5 V + 1.5 V = 3 V', 't') + title('Cells in a row add up'))
put(CR, 'term.6', aa(400, 300, 420, 150) + T(200, 400, 'minus end', 's') + T(620, 400, 'plus end', 's') + title('An AA cell'))
put(CR, 'term.7', rect(200, 170, 400, 260, '#4a4a55', 12) + ''.join(rect(220 + (k % 3) * 120, 200 + (k // 3) * 110, 100, 90, '#e8a838', 8) for k in range(6)) + rect(250, 140, 40, 30, STEEL, 4) + rect(310, 140, 40, 30, STEEL, 4) + T(400, 490, 'six small cells inside', 's') + title('A 9 V battery'))
put(CR, 'term.8', pipe(60, 200, 320, 40, 2) + pipe(60, 330, 320, 110, 4) + T(220, 280, 'thin: little flows', 's') + T(220, 480, 'wide: much flows', 's') + title('Thin and wide pipes') + ''.join(drop(500 + k * 50, 240 + (k % 2) * 90, .8) for k in range(3)))
put(CR, 'term.9', resistor(400, 290, 520) + wire([(60, 290), (140, 290)]) + wire([(660, 290), (740, 290)]) + T(400, 400, '100 ohms', 't') + title('Resistance'))
put(CR, 'term.10', loop(150, 200, 650, 420) + aa(400, 420, 180, 70) + bulb(400, 200, True) + T(250, 160, 'copper wire', 's') + title('Copper wire joins the parts'))
put(CR, 'term.11', g(rect(-250, -30, 440, 60, '#f6c744', 4) + poly([(190, -30), (250, 0), (190, 30)], '#e9c79a') + rect(-250, -9, 440, 18, '#3a3a45', 3) + rect(-290, -30, 40, 60, '#e8593b', 6), 400, 290) + T(400, 400, 'graphite core in the middle', 's') + title('A pencil carries current'))
put(CR, 'term.12', bulb(400, 360, False, 3.4) + T(400, 520, 'a tiny coil of thin wire', 's') + title('Inside a bulb'))
put(CR, 'term.13', ''.join(circ(130 + k * 135, 300 + (k % 2) * 30, 34, '#c9ced8') + ''.join(thin(130 + k * 135 + dx, 300 + (k % 2) * 30 + dy, 130 + k * 135 + dx * 1.5, 300 + (k % 2) * 30 + dy * 1.5, GREY, 3) for dx, dy in ((-44, 0), (44, 0), (0, -44), (0, 44))) for k in range(5)) + pline([(40, 190), (130, 220), (200, 380), (300, 300), (400, 370), (500, 300), (580, 390), (700, 330)], BLUE, 4) + minus(40, 190, 15) + T(400, 520, 'the electron knocks the shaking atoms', 's') + title('Why a wire resists'))
put(CR, 'term.14', poly([(400, 130), (190, 490), (610, 490)], '#fff') + thin(190, 340, 610, 340) + thin(400, 340, 400, 490) + T(400, 280, 'V', 't') + T(295, 430, 'I', 't') + T(505, 430, 'R', 't') + title('The V I R triangle'))
put(CR, 'term.15', axes(110, 480, 700, 100, 'voltage', 'current') + wire([(110, 480), (660, 170)], RED, 7) + title('Straight line'))
put(CR, 'term.16', g(path('M-50,60 L-50,-20 A50,50 0 0 1 50,-20 L50,60Z', '#e8593b') + rect(-60, 60, 120, 14, '#e8593b', 4) + thin(-25, 74, -25, 200, STEEL, 6) + thin(25, 74, 25, 150, STEEL, 6), 400, 200, 1.5) + T(320, 545, 'long leg', 's') + T(500, 470, 'short leg', 's') + title('An LED'))
put(CR, 'term.17', wire([(60, 300), (260, 300)]) + wire([(540, 300), (740, 300)]) + rect(260, 260, 280, 80, '#e9c79a', 30) + ''.join(rect(290 + k * 60, 260, 22, 80, c, 0) for k, c in enumerate(('#a9532a', INK, '#e8593b', '#f6c744'))) + T(400, 400, 'a resistor', 's') + title('Striped resistor'))
put(CR, 'term.18', loop(150, 180, 650, 460) + aa(400, 460, 180, 70) + bulb(400, 180) + title('A circuit is a ring'))
put(CR, 'term.19', loop(150, 200, 650, 460) + aa(400, 460, 180, 70) + bulb(560, 200, True) + ar(220, 250, 220, 330) + ar(660, 350, 660, 270) + title('Current lights the bulb'))
put(CR, 'term.20', wire([(60, 300), (300, 300)]) + wire([(300, 300), (450, 180), (740, 180)]) + wire([(300, 300), (450, 420), (740, 420)]) + dot(300, 300, 14, RED) + T(300, 350, 'fork', 's') + title('A wire splits'))
put(CR, 'term.21', wire([(60, 300), (300, 300)]) + wire([(300, 300), (450, 180), (740, 180)]) + wire([(300, 300), (450, 420), (740, 420)]) + T(560, 150, 'branch', 's') + T(560, 465, 'branch', 's') + title('Two branches'))
put(CR, 'term.22', wire([(80, 300), (200, 300)]) + wire([(600, 300), (720, 300)]) + wire([(200, 300), (200, 190), (600, 190), (600, 300)]) + wire([(200, 300), (200, 420), (600, 420), (600, 300)]) + dot(200, 300, 10, RED) + dot(600, 300, 10, RED) + bulb(400, 190, True, .8) + bulb(400, 420, True, .8) + title('Two bulbs, two paths'))
put(CR, 'term.23', loop(150, 190, 650, 450) + bulb(290, 190, True, .8) + bulb(510, 190, True, .8) + aa(400, 450, 180, 70) + title('Two bulbs in a row'))
put(CR, 'term.24', loop(220, 180, 580, 400) + aa(400, 180, 160, 60) + mark(400, 290) + T(400, 500, 'wire straight across the cell', 's') + title('A short circuit'))
put(CR, 'term.25', wire([(60, 300), (230, 300)]) + wire([(570, 300), (740, 300)]) + rect(230, 240, 340, 120, '#eaf6ff', 40) + rect(210, 250, 30, 100, STEEL, 4) + rect(560, 250, 30, 100, STEEL, 4) + pline([(240, 300), (330, 290), (400, 310), (470, 290), (560, 300)], INK, 3) + T(400, 420, 'thin wire inside: a fuse', 's') + title('A fuse'))
def pylon(x, y, s=1): return g(pline([(-30, 0), (0, -150), (30, 0)], INK, 6) + thin(-18, -60, 18, -60, INK, 5) + thin(-40, -120, 40, -120, INK, 5) + thin(-30, 0, 30, -60, INK, 3) + thin(30, 0, -30, -60, INK, 3), x, y, s)
put(CR, 'term.26', rect(-10, 440, 820, 170, '#a8d060', 0) + ''.join(pylon(110 + k * 190, 470, 1.3) for k in range(4)) + ''.join(f'<path d="M{110 + k * 190 - 50},{275 + j * 20} Q{110 + k * 190 + 45},{325 + j * 20} {110 + (k + 1) * 190 + 50},{275 + j * 20}" fill="none" stroke="{INK}" stroke-width="3"/>' for k in range(3) for j in range(2)) + title('Pylons carry power'))
def meter(x, y, r, ang, lab):
    return circ(x, y, r, '#fff') + ''.join(thin(x + math.cos(a) * r * .72, y + math.sin(a) * r * .72, x + math.cos(a) * r * .88, y + math.sin(a) * r * .88) for a in [math.pi + k * math.pi / 6 for k in range(7)]) + thin(x, y + r * .4, x + math.cos(ang) * r * .8, y + r * .4 + math.sin(ang) * r * .8, RED, 6) + dot(x, y + r * .4, 8) + T(x, y - r * .2, lab, 't')
put(CR, 'term.28', meter(400, 300, 190, math.pi * 1.35, 'A') + T(400, 540, 'reads current in amperes', 's') + title('Ammeter'))
put(CR, 'term.29', aa(400, 440, 220, 80) + wire([(300, 420), (300, 280)], RED, 5) + wire([(500, 420), (500, 280)], RED, 5) + meter(400, 190, 110, math.pi * 1.4, 'V') + T(400, 540, 'probes touch the two ends', 's') + title('Voltmeter'))
put(CR, 'term.31', rect(-10, 480, 820, 130, '#a8d060', 0) + rect(-10, 0, 820, 480, '#3a3f6a', 0).replace('class="o"', 'class="o" style="stroke:none"') + circ(120, 120, 40, '#fff6e0') + rect(396, 170, 14, 320, INK, 4) + pline([(403, 175), (500, 175), (520, 200)], INK, 8) + path('M480,200 L560,200 L540,235 L500,235Z', '#f6c744') + circ(402, 160, 22, '#e8593b') + T(500, 150, 'sensor', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + title('').replace('', '') + T(400, 550, 'dusk: the sensor tells the lamp', 's'))
put(CR, 'term.34', circ(220, 300, 70, '#f4f1ea') + T(220, 308, 'NaCl', 't') + ar(310, 300, 400, 300) + rect(400, 170, 340, 260, '#c8e0f0', 20) + ''.join(plus(450 + (k % 3) * 100, 230 + (k // 3) * 100, 17) if k % 2 == 0 else minus(450 + (k % 3) * 100, 230 + (k // 3) * 100, 17) for k in range(6)) + T(220, 420, 'salt grain', 's') + T(570, 470, 'in water: plus and minus', 's') + title('Salt in water'))
put(CR, 'term.39', rect(60, 170, 680, 80, '#dfeef5', 40) + ''.join(ar(130 + k * 200, 210, 230 + k * 200, 210) for k in range(3)) + wirebox(60, 340, 680, 80, 8) + ''.join(ar(130 + k * 200, 380, 230 + k * 200, 380) for k in range(0)) + T(400, 300, 'water pipe', 's') + T(400, 465, 'wire', 's') + title('Pipe and wire'))

# current and resistance: explanations, story and set-up
put(CR, 'expl.0', rect(60, 190, 680, 150, '#f0c898', 30) + ''.join(minus(110 + (k % 7) * 95, 235 + (k // 7) * 55, 14) for k in range(14)) + rect(400, 160, 14, 210, RED, 3) + ar(120, 400, 300, 400) + T(210, 440, 'dots drift one way', 's') + rect(470, 410, 250, 100, '#fff', 12) + T(595, 450, 'charge', 's') + T(595, 485, 'each second', 's') + T(407, 140, 'gate', 's') + title('Counting charge'))
def pw(x, y, ln, wd, lab):
    return pipe(x, y, ln, wd, 2 if wd > 40 else 1) + wirebox(x, y + wd + 24, ln, wd * .8, int(ln / 70)) + T(x + 150, y + wd * 1.8 + 70, lab, 's')
put(CR, 'expl.2', pw(40, 90, 150, 100, 'short, wide: most') + pw(420, 90, 320, 100, 'long, wide') + pw(40, 390, 150, 28, 'short, thin') + pw(420, 390, 320, 28, 'long, thin: least') + title('Pipe and wire: same story'))
def atom(x, y, r=30, sh=True):
    return circ(x, y, r, '#c9ced8') + (''.join(thin(x + math.cos(a) * (r + 6), y + math.sin(a) * (r + 6), x + math.cos(a) * (r + 18), y + math.sin(a) * (r + 18), GREY, 3) for a in [k * math.pi / 3 + .3 for k in range(6)]) if sh else '')
put(CR, 'expl.3', ''.join(atom(110 + k * 115, 180 + r * 150, 30) for r in range(3) for k in range(6)) + pline([(40, 250), (100, 250), (150, 345), (215, 255), (270, 345), (330, 250), (390, 345), (445, 255), (510, 345), (565, 250), (640, 250), (720, 270)], BLUE, 4) + minus(40, 250, 15) + ''.join(thin(x, y, x + 14, y - 14, ORG, 4) + thin(x + 4, y + 2, x + 18, y - 6, YEL, 4) for x, y in ((165, 330), (285, 330), (405, 330), (525, 330))) + T(400, 560, 'each knock shakes the atoms: heat', 's') + title('An electron and the atoms'))
def mini(x, y, fn, lab, w=220, h=240):
    return axes(x, y + h, x + w, y - 10, '', '').replace('time', '') + pline([(x + 10 + (w - 40) * t / 40, y + h - (h - 30) * fn(t / 40)) for t in range(41)], RED, 6) + T(x + w / 2, y + h + 60, lab, 's')
put(CR, 'expl.6', mini(40, 150, lambda t: t, 'copper wire') + mini(290, 150, lambda t: math.sqrt(t) * .95, 'bulb') + mini(540, 150, lambda t: .03 * t if t < .65 else .02 + ((t - .65) / .35) ** 1.6 * .95, 'LED') + T(400, 560, 'x: voltage   y: current', 's') + title('Three kinds of line'))
put(CR, 'expl.7', pline([(60, 470), (130, 470), (220, 130), (390, 243), (620, 470), (740, 470)], CU, 9) + T(135, 300, '+9', 't') + T(340, 170, '-3', 't') + T(550, 310, '-6', 't') + T(220, 100, 'cell', 's') + T(400, 540, 'climb at the cell, then slide down: back to the start', 's') + title('The loop as a hill'))
def block(x1, x2, y, h, lab):
    d = 1 if x2 > x1 else -1
    return poly([(x1, y - h / 2), (x2 - d * 30, y - h / 2), (x2 - d * 30, y - h / 2 - 12), (x2, y), (x2 - d * 30, y + h / 2 + 12), (x2 - d * 30, y + h / 2), (x1, y + h / 2)], '#ffd84a') + T((x1 + x2) / 2 - d * 10, y + 8, lab, 's')
put(CR, 'expl.8', wire([(60, 300), (260, 300), (330, 180), (470, 180), (540, 300), (740, 300)]) + wire([(260, 300), (330, 420), (470, 420), (540, 300)]) + block(70, 230, 300, 50, '0.3') + block(340, 460, 180, 26, '0.15') + block(340, 460, 420, 26, '0.15') + block(570, 730, 300, 50, '0.3') + T(400, 520, 'current in amperes: what goes in comes out', 's') + title('Current splits and rejoins'))
def heat(x, y): return ''.join(f'<path d="M{x + k * 22},{y} q-10,-18 0,-36 t0,-36" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>' for k in range(-1, 2))
put(CR, 'expl.11', loop(40, 230, 330, 440) + aa(185, 440, 150, 60) + heat(185, 400) + mark(185, 335) + loop(470, 230, 760, 440) + aa(615, 440, 150, 60) + bulb(615, 230, True, .9) + thin(690, 130, 710, 150, GREEN, 8) + thin(710, 150, 750, 100, GREEN, 8) + T(185, 520, 'wire across the cell: hot', 's') + T(615, 520, 'a bulb in the loop: safe', 's') + title('Never join the two ends'))
def dmeter(x, y, r, lab): return circ(x, y, r, '#fff') + T(x, y + 9, lab, 't')
put(CR, 'expl.13', loop(40, 250, 350, 440) + bulb(150, 250, True, .8) + aa(195, 440, 150, 60) + dmeter(350, 345, 30, 'A') + T(195, 530, 'meter cut into the loop', 's') + loop(450, 250, 760, 440) + bulb(605, 250, True, .8) + aa(605, 440, 150, 60) + wire([(575, 250), (575, 150), (570, 120)], RED, 4) + wire([(635, 250), (635, 150), (640, 120)], RED, 4) + dmeter(605, 100, 36, 'V') + T(605, 530, 'meter across the bulb', 's') + title('Where to put the meter'))
put(CR, 'expl.16', axes(60, 480, 420, 110, 'temperature', 'resistance') + pline([(70, 150), (250, 210), (330, 250), (330, 480)], RED, 7) + T(250, 440, 'drops to zero', 's') + el(580, 480, 150, 40, '#2a2a35') + ''.join(thin(500 + k * 40, 470, 510 + k * 40, 462, '#fff', 4) for k in range(4)) + rect(540, 360, 40, 28, RED, 4) + rect(580, 360, 40, 28, BLUE, 4) + ''.join(f'<line x1="{x}" y1="405" x2="{x}" y2="428" stroke="{INK}" stroke-width="3" stroke-dasharray="3 6"/>' for x in (550, 580, 610)) + T(580, 540, 'a magnet floats', 's') + title('Cold enough: no resistance'))
put(CR, 'expl.17', axes(60, 480, 460, 110, 'rising field', 'resistance') + pline([(80, 150), (170, 150), (170, 260), (270, 260), (270, 360), (370, 360), (370, 440), (440, 440)], RED, 7) + T(120, 130, '25,813', 's') + T(220, 245, '12,906', 's') + T(320, 345, '8,604', 's') + path('M580,200 L580,240 L560,270 L560,470 Q560,500 590,500 L690,500 Q720,500 720,470 L720,270 L700,240 L700,200Z', '#dff0f8') + rect(610, 410, 60, 60, '#2a8a5a', 4) + ''.join(thin(605 + k * 14, 470, 605 + k * 14, 484, STEEL, 4) for k in range(5)) + T(640, 545, 'chip in a cold flask', 's') + title('Steps, not a slope'))
put(CR, 'expl.18', rect(60, 330, 130, 50, '#dfeef5', 6) + rect(250, 330, 130, 50, '#dfeef5', 6) + ''.join(drop(212 + k * 14, 400 + k * 32, .7) for k in range(3)) + T(220, 540, 'water spills out', 's') + wire([(430, 350), (500, 350)]) + wire([(600, 350), (740, 350)]) + T(550, 540, 'nothing comes out', 's') + T(400, 180, '?', 't').replace('class="t"', 'class="t" style="font-size:110px"') + T(400, 250, 'energy: where does it go?', 's') + title('A cut pipe and a cut wire'))
def jet(x, y, reach, drop_h, w=7): return f'<path d="M{x},{y} Q{x + reach * .6},{y - 8} {x + reach},{y + drop_h}" fill="none" stroke="#4aa3df" stroke-width="{w}" stroke-linecap="round"/>'
put(CR, 'story.0', rect(-10, 0, 820, 600, '#ffe2b8', 0) + circ(680, 140, 50, '#ffb347') + rect(-10, 500, 820, 110, '#a8d060', 0) + rect(40, 250, 330, 250, '#5aa0d8', 10) + path('M370,200 L370,500 L560,500 L420,200Z', '#a9794a') + rect(360, 420, 60, 40, '#9b9488', 4) + rect(360, 300, 60, 40, '#9b9488', 4) + jet(420, 440, 260, 60, 12) + jet(420, 320, 50, 170, 4) + T(150, 330, 'full tank', 't') + T(430, 560, 'low sluice: strong jet', 's') + T(560, 280, 'high: a trickle', 's') + title('Deep water pushes harder'))
def kit(cells, bulbs, lit=True, labs=''):
    b = loop(150, 180, 650, 450)
    b += ''.join(aa(400 + (k - (cells - 1) / 2) * 140, 450, 120, 56) for k in range(cells))
    b += ''.join(bulb(400 + (k - (bulbs - 1) / 2) * 220, 180, lit, .9) for k in range(bulbs))
    return b + T(400, 540, labs, 's')
put(CR, 'setup.e1.0', kit(2, 1, True, 'two cells, one bulb: look for a glow') + title('Test the parts'))
put(CR, 'setup.e2.0', kit(1, 1, True, 'a: one cell, one bulb') + title('Set-up a'))
put(CR, 'setup.e2.1', kit(2, 1, True, 'b: two cells, one bulb') + title('Set-up b'))
put(CR, 'setup.e2.2', kit(1, 2, True, 'c: one cell, two bulbs in a row') + title('Set-up c'))
put(CR, 'setup.e2.3', kit(2, 2, True, 'd: two cells, two bulbs in a row') + title('Set-up d'))
def forked(cut):
    b = wire([(130, 150), (670, 150), (670, 450), (130, 450), (130, 150)]) + wire([(360, 150), (360, 300), (640, 300), (640, 150)]) + aa(400, 450, 150, 56)
    b += bulb(230, 150, True, .75) + bulb(500, 150, True, .75)
    b += (rect(482, 294, 36, 22, STEEL, 4) if cut else bulb(500, 300, True, .75))
    return b + T(230, 205, 'A', 't') + T(500, 205, 'B', 't') + T(560, 345, 'C', 't')
put(CR, 'setup.e1.1', rect(90, 80, 620, 450, '#fffbe8', 10) + forked(False) + title('Plan the fork') + T(400, 565, 'A, then B and C side by side', 's'))
put(CR, 'setup.e1.3', rect(90, 80, 620, 450, '#fffbe8', 10) + forked(True) + title('Bulb C unscrewed') + T(400, 565, 'empty holder; A and B still glow', 's'))

# ---------- microcontrollers ----------
DARK, GBOARD = '#2f3340', '#3f9a5a'
def chip(x, y, w=140, h=100, n=4, lab='', nums=False):
    legs = ''.join(rect(x - w / 2 - 22, y - h / 2 + (k + .5) * h / n - 6, 26, 12, STEEL, 3) + rect(x + w / 2 - 4, y - h / 2 + (k + .5) * h / n - 6, 26, 12, STEEL, 3) for k in range(n))
    nm = ''.join(T(x - w / 2 - 36, y - h / 2 + (k + .5) * h / n + 7, str(k + 1), 's', 'end') for k in range(n)) if nums else ''
    return legs + rect(x - w / 2, y - h / 2, w, h, DARK, 10) + circ(x - w / 2 + 18, y - h / 2 + 18, 6, '#6b6f80') + (W(x, y + 7, lab) if lab else '') + nm
def W(x, y, s): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:600 21px sans-serif;fill:#fff6e0">{s}</text>'
def board(x, y, w, h):
    return rect(x, y, w, h, GBOARD, 6) + ''.join(thin(x + 14, y + 16 + k * (h - 32) / 3, x + w - 30, y + 16 + k * (h - 32) / 3, '#bfe8c8', 3) for k in range(4)) + rect(x + w / 2 - 22, y + h / 2 - 16, 44, 32, DARK, 4)
def washer(x, y, s=1, water=False, cut=False):
    b = rect(-110, -130, 220, 260, '#e8ecf2', 14) + circ(0, 10, 78, '#c9ced8') + circ(0, 10, 60, '#7cc4ee' if water else '#a9c2d4') + rect(-92, -118, 184, 26, '#bfc6d4', 6) + circ(70, -105, 7, RED)
    if cut: b = rect(-110, -130, 220, 260, '#f3f5f9', 14) + circ(0, 40, 70, '#a9c2d4') + (rect(-100, -122, 90, 56, GBOARD, 6) + rect(-72, -106, 34, 24, DARK, 3))
    return g(b, x, y, s)
def btn(x, y, f=RED): return rect(x - 30, y + 4, 60, 22, '#c9ced8', 6) + ell(x, y, 22, f)
def ell(x, y, r, f): return circ(x, y, r, f)
def buzzer(x, y): return circ(x, y, 34, '#f6c744') + circ(x, y, 12, INK) + thin(x + 40, y - 20, x + 56, y - 30, INK, 4) + thin(x + 44, y, x + 62, y, INK, 4)
def lamp(x, y, on=True): return bulb(x, y + 30, on, .8)
def labbox(x, y, w, h, lab, f='#fff'): return rect(x - w / 2, y - h / 2, w, h, f, 10) + T(x, y + 7, lab, 's')
put(MC, 'summary', rect(60, 90, 340, 440, '#f3f5f9', 14) + pline([(400, 250), (300, 250), (240, 300)], '#8fc3e8', 12) + circ(230, 380, 95, '#7cc4ee') + rect(190, 480, 80, 40, '#8f8f98', 6) + board(80, 110, 130, 80)
    + rect(340, 110, 40, 30, STEEL, 4) + wire([(210, 140), (340, 125)], INK, 4) + wire([(150, 190), (150, 250), (290, 250)], INK, 4) + wire([(110, 190), (110, 500), (190, 500)], INK, 4)
    + thin(210, 170, 425, 170, INK, 3) + T(435, 177, 'small board', 's', 'start') + T(435, 120, 'door switch', 's', 'start') + T(435, 255, 'water tube', 's', 'start') + T(290, 505, 'motor', 's', 'start') + title('A washing machine, cut open'))
def cycle3(cx, cy, labs, r=170):
    pts = [(cx + r * math.cos(a), cy + r * .85 * math.sin(a)) for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6)]
    b = ''.join(ar(*(p[0] + (q[0] - p[0]) * .35, p[1] + (q[1] - p[1]) * .35), p[0] + (q[0] - p[0]) * .65, p[1] + (q[1] - p[1]) * .65) for p, q in zip(pts, pts[1:] + pts[:1]))
    return b + ''.join(labbox(p[0], p[1], 150, 56, l, c) for p, l, c in zip(pts, labs, ('#bfe3f5', '#fff1c9', '#f4cfd8')))
put(MC, 'term.0', washer(280, 330, 1.7) + chip(560, 320, 150, 110, 4) + title('A chip runs the machine'))
put(MC, 'term.2', labbox(400, 300, 270, 120, 'follows instructions', '#fff1c9') + labbox(150, 150, 150, 60, 'memory', '#bfe3f5') + labbox(650, 150, 150, 60, 'pins', '#d9f0c8') + ar(330, 250, 220, 190) + ar(470, 250, 580, 190) + T(400, 480, 'the brain of a chip', 's') + title('Inside the chip'))
put(MC, 'term.3', rect(60, 240, 680, 14, '#a9794a', 4) + ''.join(rect(90 + k * 110, 160, 90, 80, '#fff1c9', 6) + T(135 + k * 110, 210, 'go', 's') for k in range(3)) + ''.join(rect(440 + k * 100, 160, 80, 80, '#bfe3f5', 6) + T(480 + k * 100, 210, str(k * 7 + 3), 's') for k in range(3)) + T(240, 285, 'instructions', 's') + T(540, 285, 'numbers', 's') + title('A shelf of boxes'))
put(MC, 'term.7', chip(220, 300, 170, 120, 4, 'chip') + ar(330, 260, 520, 200) + buzzer(580, 190) + ar(330, 340, 520, 400) + lamp(580, 380) + T(580, 270, 'buzzer', 's') + T(580, 530, 'lamp', 's') + title('A chip drives things'))
put(MC, 'term.8', chip(400, 300, 190, 220, 6, '', True) + btn(130, 145) + wire([(190, 160), (360, 160), (360, 220)], INK, 4) + buzzer(650, 420) + wire([(500, 390), (600, 420)], INK, 4) + T(130, 215, 'button', 's') + T(650, 480, 'buzzer', 's') + title('Numbered legs'))
put(MC, 'term.10', axes(100, 480, 700, 130, 'time', 'signal') + pline([(110, 440), (350, 440), (350, 190), (680, 190)], RED, 7) + T(350, 530, 'thumb presses', 's') + T(220, 410, 'low', 's') + T(520, 170, 'high', 's') + title('A button changes the line'))
put(MC, 'term.11', cycle3(400, 330, ('sense', 'decide', 'act')) + title('Sense, decide, act'))
put(MC, 'term.12', poly([(400, 130), (570, 260), (400, 390), (230, 260)], '#fff1c9') + T(400, 268, 'is it wet?', 's') + ar(570, 260, 700, 260) + T(650, 235, 'yes', 's') + ar(400, 390, 400, 500) + T(430, 450, 'no', 's') + title('A decision'))
put(MC, 'term.14', circ(230, 320, 110, '#fff') + thin(230, 320, 230, 235, RED, 6) + thin(230, 320, 290, 340, INK, 4) + dot(230, 320, 8) + rect(210, 190, 40, 26, STEEL, 4) + chip(560, 320, 140, 100, 4) + T(230, 480, 'very, very fast', 's') + title('A chip is quick'))
put(MC, 'term.15', rect(130, 70, 540, 480, '#fffbe8', 8) + rect(310, 100, 180, 60, '#d9f0c8', 30) + T(400, 140, 'start', 's') + ar(400, 160, 400, 210) + labbox(400, 245, 200, 60, 'read button', '#fff') + ar(400, 275, 400, 320) + poly([(400, 320), (500, 390), (400, 460), (300, 390)], '#fff1c9') + T(400, 397, 'pressed?', 's') + ar(500, 390, 600, 390) + T(560, 370, 'yes', 's') + T(400, 520, 'a flow chart on paper', 's').replace('y="520"', 'y="530"'))
put(MC, 'term.16', path('M250,200 Q400,40 550,200Z', '#c9ced8') + rect(240, 200, 320, 300, '#f3f5f9', 30) + rect(280, 380, 240, 110, '#d9dde6', 10) + board(300, 395, 200, 80) + T(400, 560, 'a small board in the base', 's') + title('A rice cooker, cut open'))
put(MC, 'term.17', chip(400, 300, 190, 150, 4, 'big chip') + ''.join(rect(150, 190 + k * 100, 120, 60, DARK, 6) + W(210, 228 + k * 100, 'memory') + thin(270, 220 + k * 100, 305, 250 + k * 30, INK, 3) for k in range(2)) + T(400, 490, 'chips side by side', 's') + title('Parts as separate blocks'))
put(MC, 'term.22', axes(100, 480, 700, 130, 'time', 'light') + pline([(110, 160), (300, 190), (450, 330), (560, 420), (680, 440)], RED, 7) + dash(100, 380, 700, 380) + dash(500, 380, 500, 480, RED) + T(280, 370, 'switch on here', 's') + title('Light falls at dusk'))
put(MC, 'term.25', rect(120, 120, 80, 380, '#8a8a95', 6) + rect(600, 120, 80, 380, '#8a8a95', 6) + rect(200, 160, 400, 300, '#e5e8ef', 4) + ''.join(thin(200 + k * 80, 160, 200 + k * 80, 460, GREY, 3) for k in range(1, 5)) + dash(200, 300, 600, 300, RED) + circ(160, 300, 20, '#f6c744') + circ(640, 300, 20, '#fff') + circ(640, 300, 8, INK) + T(400, 540, 'beam across the lift door', 's') + title('The lift door beam'))
put(MC, 'term.29', ''.join(rect(60 + k * 85, 250, 75, 90, '#f6c744' if k % 2 == 0 else '#bfe3f5', 8) + T(97 + k * 85, 307, ('on', 'off')[k % 2], 's') for k in range(8)) + T(400, 400, 'eight boxes: each on or off', 's') + title('Eight on-or-off boxes'))
put(MC, 'expl.0', washer(250, 320, 1.7, False, True) + circ(560, 300, 130, '#fff') + board(450, 260, 220, 80) + T(560, 470, 'zoom: a black chip', 's') + thin(310, 260, 450, 200, INK, 3) + title('A small board inside'))
put(MC, 'expl.1', labbox(240, 300, 140, 90, 'processor', '#fff1c9') + labbox(240, 160, 140, 60, 'memory', '#bfe3f5') + labbox(240, 440, 140, 60, 'pins', '#d9f0c8') + '<rect x="150" y="100" width="180" height="400" rx="14" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="6 8"/>' + ar(330, 440, 480, 440) + btn(560, 400) + ar(330, 440, 480, 300) + buzzer(580, 280) + ar(330, 440, 480, 150) + lamp(580, 130) + title('Chip: three blocks'))
put(MC, 'expl.3', rect(100, 120, 600, 340, '#fffbe8', 8) + ''.join(T(150, 190 + k * 60, str(k + 1), 't', 'start') + T(210, 190 + k * 60, ('wait', 'turn on', 'read button', 'blink', 'repeat')[k], 's', 'start') for k in range(5)) + g(rect(-60, -8, 120, 16, '#f6c744', 3) + poly([(60, -8), (86, 0), (60, 8)], '#e9c79a'), 500, 310, 1, 180) + title('Five instructions in order'))
put(MC, 'expl.5', circ(260, 330, 130, '#fff') + ''.join(thin(260, 330, 260 + 130 * math.cos(a), 330 + 130 * math.sin(a), GREY, 3) for a in [k * math.pi / 6 for k in range(12)]) + rect(262, 200, 50, 26, RED, 4) + rect(205, 255, 30, 80, BLUE, 4) + circ(260, 330, 14, INK) + rect(237, 150, 50, 34, DARK, 6) + axes(480, 500, 760, 250, 'time', '') + pline([(490, 430), (520, 430), (520, 350), (545, 350), (545, 430), (620, 430), (620, 350), (645, 350), (645, 430), (720, 430), (720, 350), (745, 350)], RED, 5) + T(260, 520, 'magnet passes the box', 's') + title('Counting wheel turns'))
put(MC, 'expl.6', chip(130, 300, 140, 100, 4) + wire([(240, 290), (380, 290)], INK, 4) + rect(370, 260, 90, 60, '#c9ced8', 8) + T(415, 296, 'switch', 's') + wire([(460, 290), (570, 290)], CU, 12) + circ(650, 290, 60, '#e8a838') + T(650, 296, 'motor', 's') + T(310, 250, 'thin wire', 's') + T(510, 350, 'thick wire', 's') + title('A small signal runs a big motor'))
put(MC, 'expl.7', washer(260, 330, 1.7, True) + rect(500, 160, 190, 70, DARK, 8) + W(595, 205, 'water level low') + wire([(330, 330), (470, 300), (595, 230)], INK, 4) + circ(470, 300, 26, '#9a8f7a') + T(600, 350, 'lint blocks the tube', 's') + title('A blocked tube'))
put(MC, 'expl.12', rect(-10, 450, 820, 160, '#c9a06a', 0) + path('M90,450 L110,350 L170,300 L230,350 L250,450Z', '#8a8f99') + path('M170,300 L230,350 L250,450 L190,450Z', '#6b707a') + T(170, 510, 'galena crystal', 's') + chip(620, 380, 150, 100, 4) + T(620, 510, 'a modern chip', 's') + dash(270, 390, 440, 390) + title('From crystal to chip'))
put(MC, 'setup.e1.0', ''.join(rect(90 + k * 120, 120, 100, 100, c, 10) for k, c in enumerate((RED, YEL, GREEN))) + rect(500, 120, 180, 100, '#fffbe8', 8) + T(590, 180, 'PRESSED', 's') + rect(180, 320, 440, 200, '#fffbe8', 8) + ''.join(thin(210, 370 + k * 40, 590, 370 + k * 40, '#cfd8e8', 2) for k in range(4)) + T(400, 350, 'the list', 's') + title('Lay out the squares'))
put(MC, 'setup.e1.3', rect(60, 120, 320, 340, '#fffbe8', 8) + T(220, 170, 'one long wait', 's') + rect(90, 200, 260, 50, '#bfe3f5', 8) + rect(420, 120, 320, 340, '#fffbe8', 8) + T(580, 170, 'five short waits', 's') + ''.join(rect(445 + k * 58, 200, 46, 40, '#bfe3f5', 6) + thin(468 + k * 58, 245, 468 + k * 58, 280, GREEN, 6) for k in range(5)) + T(580, 320, 'check after each', 's') + title('Split the wait'))

# ---------- static and charge ----------
def balloon(x, y, r=60, f='#e8593b'): return el(x, y, r, r * 1.2, f) + poly([(x - 8, y + r * 1.2 - 2), (x + 8, y + r * 1.2 - 2), (x, y + r * 1.2 + 12)], f) + thin(x, y + r * 1.2 + 12, x + 6, y + r * 1.2 + 50, INK, 3)
def comb(x, y, w=200, f='#2a8a9a'): return rect(x - w / 2, y - 18, w, 36, f, 6) + ''.join(rect(x - w / 2 + 6 + k * (w - 12) / 12 * 1.0, y + 14, 6, 26, f, 2) for k in range(12))
def strip(x, y, ln=170, rot=0, f='#f6c744'): return g(rect(-9, 0, 18, ln, f, 3), x, y, 1, rot)
def tumbler2(x, y, w=110, h=150, f='#eaf6ff'): return f'<path class="o" d="M{x - w / 2},{y} L{x - w / 2 + 12},{y + h} L{x + w / 2 - 12},{y + h} L{x + w / 2},{y}Z" fill="{f}"/>'
def scrap(x, y, rot=0): return g(rect(-12, -9, 24, 18, '#fff', 2), x, y, 1, rot)
def earth(x, y, r): return circ(x, y, r, '#4aa3df') + path(f'M{x - r * .6},{y - r * .2} q{r * .3},{-r * .5} {r * .6},{-r * .1} q{r * .3},{r * .3} {r * .1},{r * .5} q{-r * .5},{r * .1} {-r * .7},{-r * .2}Z', GREEN)
put(ST, 'term.0', rect(-10, 450, 820, 160, '#c9a06a', 0) + ''.join(scrap(250 + k * 100, 440 - (k % 2) * 90 - (k % 3) * 20, 20 * k) for k in range(5)) + comb(400, 200, 300) + T(400, 560, 'a rubbed comb lifts paper scraps', 's') + title('Static pull'))
put(ST, 'term.1', balloon(250, 260, 80) + rect(420, 200, 280, 220, '#c9663a', 30) + ''.join(thin(430, 215 + k * 25, 690, 215 + k * 25, '#a8512a', 4) for k in range(8)) + ar(340, 290, 420, 290) + T(560, 460, 'woollen cloth', 's') + T(250, 520, 'rub, rub, rub', 's') + title('Rubbing a balloon'))
put(ST, 'term.2', g(rect(-60, -8, 120, 16, '#f6c744', 3) + poly([(-60, -8), (-86, 0), (-60, 8)], '#e9c79a'), 400, 150, 1, 90) + ar(400, 210, 400, 300) + earth(400, 640, 260) + T(560, 180, 'gravity pulls down', 's') + title('A pencil falls'))
put(ST, 'term.3', g(el(0, 0, 40, 70, '#c9ced8') + rect(-9, 60, 18, 200, '#c9ced8', 6), 200, 280, 1, 40) + circ(560, 300, 150, '#fff') + ''.join(circ(490 + (k % 3) * 70, 240 + (k // 3) * 70, 26, '#e9c79a') for k in range(9)) + thin(250, 230, 430, 200, INK, 3) + T(560, 510, 'atoms packed close', 's') + title('A spoon, zoomed in'))
put(ST, 'term.4', circ(400, 300, 200, '#dff0f8') + circ(400, 300, 8, RED) + T(400, 380, 'tiny centre', 's') + T(400, 560, 'mostly empty space', 's') + title('An atom'))
put(ST, 'term.5', circ(400, 300, 120, '#f9c6c0') + ''.join(plus(330 + (k % 3) * 70, 250 + (k // 3) * 90, 20) for k in range(6)) + T(400, 480, 'nucleus: plus charges', 's') + title('The nucleus'))
put(ST, 'term.6', circ(400, 300, 60, '#f9c6c0') + plus(400, 300, 20) + f'<ellipse cx="400" cy="300" rx="200" ry="120" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 10"/>' + minus(600, 300, 22) + T(600, 350, 'electron', 's') + title('An electron circles'))
put(ST, 'term.7', tumbler2(400, 180, 300, 300, '#dff0f8') + ''.join(plus(310 + (k % 3) * 90, 260 + (k // 3) * 90, 18) if (k + k // 3) % 2 == 0 else minus(310 + (k % 3) * 90, 260 + (k // 3) * 90, 18) for k in range(6)) + T(400, 540, 'equal plus and minus: no net charge', 's') + title('Neutral'))
put(ST, 'term.8', rect(100, 250, 600, 90, '#c9ced8', 45) + ''.join(plus(150 + k * 58, 295, 17) for k in range(10)) + T(400, 400, 'a rod with extra plus', 's') + title('A charged rod'))
put(ST, 'term.9', comb(400, 280, 520) + ''.join(minus(160 + k * 48, 340, 14) for k in range(11)) + T(400, 440, 'extra minus on the teeth', 's') + title('A charged comb'))
put(ST, 'term.10', balloon(130, 290, 70) + strip(540, 190, 220, 0) + ar(240, 290, 360, 290) + ar(470, 290, 380, 290) + T(300, 240, 'pull', 't') + title('They pull together'))
put(ST, 'term.11', thin(150, 130, 650, 130, INK, 8) + strip(330, 130, 220, 14) + strip(470, 130, 220, -14) + ar(400, 480, 300, 480) + ar(400, 480, 500, 480) + T(400, 540, 'same charge: they push apart', 's') + title('Hanging strips'))
put(ST, 'term.14', circ(400, 300, 50, '#f9c6c0') + plus(400, 300, 20) + ''.join(thin(400 + 60 * math.cos(a), 300 + 60 * math.sin(a), 400 + 150 * math.cos(a), 300 + 150 * math.sin(a), INK, 4) for a in [k * math.pi / 6 for k in range(12)]) + ''.join(thin(400 + 190 * math.cos(a), 300 + 190 * math.sin(a), 400 + 250 * math.cos(a), 300 + 250 * math.sin(a), INK, 4) for a in [k * math.pi / 3 for k in range(6)]) + T(400, 570, 'crowded near, spread far away', 's') + title('A field'))
put(ST, 'term.17', comb(150, 280, 160) + circ(500, 330, 70, '#e5e8ef') + plus(450, 330, 14) + plus(450, 360, 14) + minus(555, 320, 14) + minus(555, 350, 14) + ''.join(minus(120 + k * 30, 280, 10) for k in range(4)) + T(500, 450, 'foil ball', 's') + T(400, 520, 'near side plus, far side minus', 's') + title('Comb near foil'))
put(ST, 'term.18', tumbler2(250, 200, 250, 250, '#c9ced8') + strip(250, 230, 100) + balloon(600, 280, 60) + T(250, 500, 'tape inside steel tumbler', 's') + T(600, 500, 'balloon outside', 's') + title('Tape in a tumbler'))
put(ST, 'term.19', aa(200, 330, 200, 90) + T(200, 400, '1.5 V', 't') + rect(450, 230, 200, 200, '#e8ecf2', 20) + circ(520, 330, 18, DARK) + circ(580, 330, 18, DARK) + T(550, 470, '230 V', 't') + T(550, 190, 'wall socket', 's') + title('Cell and socket'))
put(ST, 'term.20', path('M0,560 Q300,520 400,320 Q500,160 800,150 L800,600 L0,600Z', '#a8d060') + circ(560, 150, 40, '#e8593b') + ar(520, 190, 450, 260) + T(250, 300, 'a push down the hill', 's') + title('A push'))
put(ST, 'term.22', rect(220, 150, 40, 300, STEEL, 4) + rect(540, 150, 40, 300, STEEL, 4) + ''.join(plus(285, 190 + k * 60, 14) + minus(515, 190 + k * 60, 14) for k in range(5)) + T(400, 520, 'plus and minus face each other', 's') + title('Two plates'))
put(ST, 'term.23', rect(520, 0, 280, 600, '#e8d8b8', 0) + thin(520, 0, 520, 600, INK, 5) + balloon(430, 300, 80) + ''.join(plus(500, 250 + k * 40, 11) for k in range(4)) + ''.join(minus(540, 250 + k * 40, 11) for k in range(4)) + T(260, 540, 'a rubbed balloon sticks', 's') + title('Balloon on a wall'))
put(ST, 'term.24', wirebox(60, 250, 480, 80, 6) + ar(200, 400, 460, 400) + bulb(640, 300, True) + wire([(540, 290), (610, 290)]) + T(300, 450, 'charges move along the wire', 's') + title('Current into a bulb'))
put(ST, 'term.29', aa(120, 300, 160, 70) + wire([(200, 300), (700, 300)]) + ar(230, 250, 650, 250) + T(450, 360, 'a straight push along the wire', 's') + title('Current from a cell'))
put(ST, 'term.30', rect(-10, 500, 820, 110, '#a8d060', 0) + rect(380, 100, 24, 400, '#8a5a3a', 4) + rect(320, 210, 140, 130, '#9b9488', 8) + thin(300, 120, 500, 120, INK, 5) + thin(340, 210, 340, 130, INK, 4) + thin(440, 210, 440, 130, INK, 4) + thin(360, 340, 360, 420, INK, 4) + thin(420, 340, 420, 420, INK, 4) + T(540, 280, 'transformer', 's', 'start') + title('A grey box on a pole'))
put(ST, 'term.36', thin(400, 190, 290, 330, INK, 8) + thin(400, 190, 510, 330, INK, 8) + ball(400, 190, 56, RED, 'O') + ball(290, 330, 38, '#fff', 'H') + ball(510, 330, 38, '#fff', 'H') + T(400, 470, 'one oxygen, two hydrogens', 's') + title('A water molecule'))
put(ST, 'term.38', plus(260, 300, 60) + minus(540, 300, 35) + T(260, 400, 'proton', 's') + T(540, 400, 'electron', 's') + T(400, 520, 'opposite charges', 's') + title('Proton and electron'))
put(ST, 'expl.0', comb(130, 150, 200) + circ(520, 320, 190, '#fff') + circ(520, 320, 14, '#f9c6c0') + plus(520, 320, 12) + ''.join(minus(520 + 110 * math.cos(a), 320 + 110 * math.sin(a), 13) for a in [k * 2 * math.pi / 5 + .5 for k in range(5)]) + thin(170, 190, 390, 240, INK, 3) + T(520, 560, 'a centre of plus, minus all around', 's') + title('From comb to atom'))
put(ST, 'expl.2', thin(150, 90, 650, 90, INK, 8) + strip(300, 90, 220, -14) + strip(500, 90, 220, 14) + ar(300, 480, 380, 480) + ar(500, 480, 420, 480) + T(400, 540, 'equal pulls on each tape', 's') + title('Each pulls the other'))
put(ST, 'expl.5', circ(300, 300, 50, '#f9c6c0') + plus(300, 300, 20) + ''.join(ar(300 + 60 * math.cos(a), 300 + 60 * math.sin(a), 300 + (110 if k % 2 else 150) * math.cos(a), 300 + (110 if k % 2 else 150) * math.sin(a)) for k, a in enumerate([k * math.pi / 4 for k in range(8)])) + strip(600, 150, 200, -16) + T(450, 520, 'strong near, weak far', 's') + title('A field around a charge'))
put(ST, 'expl.6', rect(60, 420, 680, 40, '#d9d3c4', 8) + el(400, 380, 190, 18, STEEL) + comb(160, 250, 160) + ''.join(minus(100 + k * 30, 250, 9) for k in range(4)) + ''.join(plus(250 + k * 26, 365, 10) for k in range(3)) + ''.join(minus(470 + k * 26, 365, 10) for k in range(3)) + T(400, 520, 'spoon on a plastic plate', 's') + title('Charge on a spoon'))
put(ST, 'expl.8', rect(40, 160, 330, 300, '#fffbe8', 14) + rect(180, 300, 40, 30, STEEL, 4) + thin(230, 250, 260, 290, YEL, 6) + thin(260, 290, 235, 295, YEL, 6) + T(205, 200, 'tiny spark', 't') + T(205, 380, 'thousands of volts,', 's') + T(205, 410, 'very little charge', 's') + rect(430, 160, 330, 300, '#fffbe8', 14) + rect(520, 240, 150, 130, '#e8ecf2', 14) + circ(570, 305, 14, DARK) + circ(620, 305, 14, DARK) + T(595, 200, '230 V', 't') + T(595, 420, 'charge keeps coming', 's') + mark(595, 305) + title('Spark and socket'))
put(ST, 'expl.11', thin(150, 460, 150, 160, INK, 8) + plus(150, 220, 16) + minus(150, 300, 16) + ''.join(f'<path d="M{190 + k * 45},{240} q35,-30 0,-60" fill="none" stroke="{BLUE}" stroke-width="4"/><path d="M{190 + k * 45},{240} q35,30 0,60" fill="none" stroke="{BLUE}" stroke-width="4"/>' for k in range(1, 8)) + thin(650, 460, 650, 160, INK, 8) + plus(650, 300, 16) + minus(650, 220, 16) + ar(690, 330, 690, 190) + T(400, 520, 'charge shaking sends ripples out', 's') + title('A radio wave'))

def two_tumblers(xa, xb): return tumbler2(xa, 290, 110, 180) + tumbler2(xb, 290, 110, 180) + rect(xa - 40, 270, xb - xa + 80, 18, '#e8c890', 4) + ''.join(thin(xa - 20 + k * 40, 270, xa - 20 + k * 40, 282, INK, 3) for k in range((xb - xa) // 40 + 1))
put(ST, 'setup.e1.0', rect(-10, 470, 820, 140, '#c9a06a', 0) + rect(300, 110, 200, 150, '#fffbe8', 6) + two_tumblers(240, 560) + ar(240, 520, 560, 520) + T(400, 560, '20 cm apart', 's') + title('Tumblers and a ruler'))
put(ST, 'setup.e1.3', rect(-10, 470, 820, 140, '#c9a06a', 0) + two_tumblers(160, 640) + strip(300, 288, 170, 0) + strip(400, 288, 170, -14) + comb(530, 440, 100) + T(400, 570, 'rubbed comb 3 cm away', 's') + title('Two tapes and a comb'))
put(ST, 'setup.e2.1', balloon(250, 280, 80) + rect(430, 200, 280, 220, '#c9663a', 30) + ''.join(thin(440, 215 + k * 25, 700, 215 + k * 25, '#a8512a', 4) for k in range(8)) + ar(340, 300, 430, 300) + T(400, 520, '20 rubs before every try', 's') + title('Rub the balloon'))
put(ST, 'setup.e2.2', ''.join(thin(x0, 120, x0 + 90, 120, INK, 8) + strip(x0 + 30, 120, 170, -a) + el(x0 + 30 + d * 6 + 30, 300, 22, 27, RED) + T(x0 + 60, 400, f'{d} cm', 's') for x0, d, a in ((20, 16, 2), (210, 8, 4), (400, 4, 6), (590, 2, 8))) + T(400, 480, 'closer: the tape leans more', 's') + title('Balloon distances'))

# ---------- energy around us ----------
def sunshape(x, y, r=40): return sun(x, y, r)
def idli(x, y): return plate(x, y + 20, 130) + ''.join(el(x - 30 + k * 30, y, 24, 14, '#fff') for k in range(3))
def gascyl(x, y): return rect(x - 34, y - 50, 68, 100, '#e8593b', 22) + rect(x - 12, y - 66, 24, 18, STEEL, 4)
def socket(x, y): return rect(x - 36, y - 36, 72, 72, '#e8ecf2', 12) + circ(x - 12, y, 7, DARK) + circ(x + 12, y, 7, DARK)
def pinwheel(x, y): return thin(x, y, x, y + 70, INK, 5) + ''.join(poly([(x, y), (x + 40 * math.cos(a), y + 40 * math.sin(a)), (x + 40 * math.cos(a + .9), y + 40 * math.sin(a + .9))], c) for a, c in ((0, RED), (math.pi / 2, YEL), (math.pi, BLUE), (3 * math.pi / 2, GREEN)))
def stream(x, y): return path(f'M{x - 60},{y - 30} q30,-20 60,0 t60,0 L{x + 60},{y + 40} L{x - 60},{y + 40}Z', '#7cc4ee')
def cap(x, y, s): return T(x, y, s, 's')
def ellip(x, y): return el(x, y, 50, 12, '#e5e8ef')
put(EN, 'term.4', ''.join(rect(30 + (k % 3) * 250, 110 + (k // 3) * 230, 220, 200, '#fffbe8', 12) for k in range(6)) + sunshape(140, 210, 36) + idli(390, 210) + gascyl(640, 210) + socket(140, 440) + pinwheel(390, 410) + stream(640, 430)
    + ''.join(cap(140 + (k % 3) * 250, 290 + (k // 3) * 230, l) for k, l in enumerate(('Sun', 'idli', 'gas', 'socket', 'wind', 'stream'))) + title('Where energy comes from'))
def rice(x, y): return plate(x, y + 30, 130) + el(x, y + 10, 40, 22, '#fff') + ''.join(dot(x - 20 + k * 10, y + 4 + (k % 2) * 8, 3, '#d9d2c0') for k in range(5))
def paddy(x, y): return thin(x, y + 70, x, y - 20, GREEN, 6) + ''.join(el(x + dx, y + dy, 30, 8, GREEN, r) for dx, dy, r in ((-24, 30, -35), (24, 10, 35), (-22, -5, -30))) + ''.join(el(x + 14, y - 30 + k * 12, 6, 10, YEL) for k in range(3))
def muscle(x, y): return el(x, y, 66, 34, '#e8806a') + ''.join(thin(x - 40 + k * 20, y - 24, x - 30 + k * 20, y + 24, '#c0604a', 3) for k in range(5))
def pedal(x, y): return circ(x, y, 12, INK) + rect(x - 8, y, 16, 80, GREY, 3) + rect(x - 34, y + 72, 68, 14, INK, 4)
put(EN, 'term.8', ''.join(rect(20 + k * 156, 190, 120, 220, '#fffbe8', 12) for k in range(5)) + sunshape(80, 300, 30) + paddy(236, 300) + rice(386, 300) + muscle(546, 300) + pedal(716, 280) + ''.join(poly([(146 + k * 156, 288), (166 + k * 156, 300), (146 + k * 156, 312)], INK) for k in range(4))
    + ''.join(cap(80 + k * 156, 440, l) for k, l in enumerate(('Sun', 'paddy', 'rice', 'muscle', 'pedal'))) + title('Energy passed along'))
put(EN, 'term.20', rect(-10, 480, 820, 130, '#a8d060', 0) + path('M360,480 Q560,260 800,320 L800,480Z', '#7ab648') + ''.join(g(rect(-60, -30, 120, 60, '#2a4a8a', 4) + ''.join(thin(-60 + k * 30, -30, -60 + k * 30, 30, '#8fb4e8', 3) for k in range(1, 4)), 120 + k * 150, 400 - k * 6, 1, -12) for k in range(2)) + rect(560, 330, 12, 120, INK, 3) + ''.join(g(thin(0, 0, 0, -90, INK, 8), 566, 330, 1, a) for a in (0, 120, 240)) + circ(566, 330, 10, INK) + T(240, 540, 'solar panels', 's') + T(600, 500, 'wind turbine', 's') + title('Sun and wind'))
put(EN, 'term.21', sunshape(150, 240, 34) + rect(380, 300, 14, 170, INK, 4) + ''.join(g(thin(0, 0, 0, -90, INK, 8), 387, 300, 1, a) for a in (0, 120, 240)) + path('M490,330 L545,330 L545,480 L490,480Z', '#9b9488') + path('M545,380 Q620,430 700,410 L700,480 L545,480Z', '#7cc4ee') + f'<path d="M62,251 A360,230 0 1 1 62,409" fill="none" stroke="{GREEN}" stroke-width="8" marker-end="url(#a)"/>' + T(400, 590, 'renewing: used, and made again', 's') + title('Energy that keeps coming'))
put(EN, 'term.22', rect(-10, 480, 820, 130, '#a8d060', 0) + ''.join(rect(90 + k * 150, 400, 110, 90, c, 4) + poly([(80 + k * 150, 400), (145 + k * 150, 340), (210 + k * 150, 400)], '#a8512a') for k, c in enumerate(('#f4e4c0', '#f0c8a0', '#d8e4c0', '#f4e4c0'))) + rect(410, 300, 30, 60, '#8a5a3a', 3) + ''.join(circ(425 + k * 20, 270 - k * 50, 26 + k * 8, '#9a9aa5') for k in range(4)) + title('Smoke from a chimney'))
put(EN, 'story.6', rect(-10, 470, 820, 140, '#c9a06a', 0) + ''.join(rect(40 + k * 125, 340, 100, 130, STEEL, 10) + ellip(90 + k * 125, 340) + ('' if k == 5 else ''.join(drop(70 + k * 125 + (j % 2) * 40, 390 + (j // 2) * 28, .5, '#bfe3f5') for j in range(4))) for k in range(6)) + T(400, 540, 'five cold cans sweat, one stays dry', 's') + title('Six cans on the veranda'))


# ---------- engines and fridges ----------
def cyl(x, y, w, h, py, gas='#fde0b8'):
    return rect(x - w / 2 + 6, py, w - 12, y + h - py - 4, gas, 4) + f'<path class="o n" d="M{x - w / 2},{y} L{x - w / 2},{y + h} L{x + w / 2},{y + h} L{x + w / 2},{y}"/>' + rect(x - w / 2 + 4, py - 16, w - 8, 18, GREY, 3) + thin(x, py - 16, x, py - 70, INK, 8)
def hot(x1, y1, x2, y2, lab=''):
    return g(block(0, math.hypot(x2 - x1, y2 - y1), 0, 30, '').replace('#ffd84a', '#ff9a8a'), x1, y1, 1, math.degrees(math.atan2(y2 - y1, x2 - x1))) + (T((x1 + x2) / 2, (y1 + y2) / 2 - 30, lab, 's') if lab else '')
def car(x, y, s=1): return g(path('M-120,0 L-110,-40 L-60,-70 L40,-70 L90,-40 L120,-10 L120,20 L-120,20Z', '#4aa3df') + circ(-70, 24, 26, INK) + circ(70, 24, 26, INK) + path('M-50,-60 L-30,-60 L-30,-30 L-90,-30Z', '#dff0f8') + path('M-20,-60 L30,-60 L60,-30 L-20,-30Z', '#dff0f8'), x, y, s)
put(EF, 'summary', rect(-10, 470, 820, 140, '#c9a06a', 0) + el(250, 480, 190, 40, '#7cc4ee') + path('M190,380 L190,470 L310,470 L310,380 L290,340 L290,300 L210,300 L210,340Z', '#eaf6ff') + el(250, 290, 36, 44, '#e8593b') + ''.join(circ(150 + k * 40, 500 + (k % 2) * 8, 18, '#fff') for k in range(5)) + rect(560, 250, 18, 230, '#f2d48a', 2) + ''.join(thin(560, 260 + k * 22, 576, 260 + k * 22, INK, 2) for k in range(10)) + rect(480, 200, 70, 50, '#fff', 4) + circ(515, 185, 18, '#e8a838') + T(250, 560, 'bottle in ice water', 's') + T(560, 560, 'ruler, coin', 's') + title('A bottle and a balloon'))
put(EF, 'term.0', rect(-10, 480, 820, 130, '#c9a06a', 0) + rect(60, 340, 260, 120, '#c9663a', 40) + rect(100, 300, 40, 50, STEEL, 4) + flame(140, 500, .9) + cyl(480, 220, 100, 200, 340, '#e5e8ef') + pline([(480, 270), (480, 180)], INK, 8) + circ(660, 280, 80, '#fff') + thin(480, 180, 660, 280, INK, 10) + pline([(320, 330), (440, 300), (480, 380)], GREY, 12) + T(190, 420, 'boiler', 's') + T(660, 400, 'wheel', 's') + title('Steam pushes a piston'))
put(EF, 'term.1', labbox(220, 160, 160, 50, 'heated', '#f9c6c0') + labbox(580, 160, 160, 50, 'expands', '#fff1c9') + labbox(580, 440, 160, 50, 'cooled', '#bfe3f5') + labbox(220, 440, 160, 50, 'squeezed', '#d9f0c8') + ar(300, 160, 500, 160) + ar(580, 210, 580, 390) + ar(500, 440, 300, 440) + ar(220, 390, 220, 210) + T(400, 300, 'round and round', 't') + title('One cycle'))
put(EF, 'term.3', rect(180, 300, 340, 70, '#eaf6ff', 8) + rect(100, 325, 90, 20, STEEL, 3) + rect(60, 300, 14, 70, STEEL, 4) + rect(520, 322, 90, 26, '#eaf6ff', 6) + ''.join(thin(220 + k * 40, 300, 220 + k * 40, 316, INK, 3) for k in range(7)) + ar(90, 440, 190, 440) + T(400, 440, 'barrel: a small cylinder', 's') + title('A syringe'))
put(EF, 'term.4', cyl(280, 260, 130, 200, 330, '#fde0b8') + thin(280, 260, 280, 210, INK, 8) + rect(240, 150, 80, 70, '#8a6a4a', 4) + ar(280, 130, 280, 90) + T(500, 330, 'the piston lifts a load', 's') + T(500, 370, 'that is work', 's') + title('Work'))
put(EF, 'term.5', path('M230,300 L250,420 L350,420 L370,300Z', '#fff') + el(300, 300, 70, 14, '#c9863a') + path('M370,330 Q430,330 430,370 Q430,410 365,400', 'none', 8) + ''.join(f'<path d="M{270 + k * 30},270 q-14,-22 0,-44 t0,-44" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>' for k in range(3)) + hot(450, 330, 700, 330) + T(580, 300, 'heat flows out', 's') + T(300, 480, 'hot tea', 's') + title('Heat flows to cooler air'))
def barx(x, y, w, h, f, lab, col=INK): return rect(x, y, w, h, f, 4) + T(x + w / 2, y + h / 2 + 7, lab, 's')
put(EF, 'term.7', balloon(220, 300, 40) + balloon(560, 280, 110) + ar(300, 300, 400, 300) + T(220, 450, 'a little air', 's') + T(560, 500, 'more air, more volume', 's') + title('A balloon fills out'))
put(EF, 'term.8', circ(300, 330, 170, INK) + circ(300, 330, 110, '#bfc6d4') + meter(620, 330, 120, math.pi * 1.55, 'kPa') + T(300, 330, 'tyre', 's') + T(620, 500, '300 kPa', 't') + title('Pressure in a tyre'))
put(EF, 'term.10', thermo(400, 120, 300, .55) + thin(430, 200, 500, 200, INK, 3) + T(510, 207, '27 degrees C', 's', 'start') + thin(370, 200, 300, 200, INK, 3) + T(290, 207, '300 kelvin', 's', 'end') + T(400, 540, 'the same warmth, two scales', 's') + title('A room'))
put(EF, 'term.11', rect(80, 150, 640, 70, '#ff9a8a', 6) + T(400, 195, 'fuel heat: 100 units', 't') + ar(220, 230, 220, 290) + ar(560, 230, 560, 290) + rect(80, 300, 173, 70, '#7ab648', 6) + T(166, 345, 'work: 27', 's') + rect(253, 300, 467, 70, '#bfc6d4', 6) + T(486, 345, 'out as heat: 73', 's') + car(300, 480, .8) + title('A petrol car'))
put(EF, 'term.15', rect(60, 300, 180, 130, '#c9663a', 30) + flame(150, 470, .7) + rect(310, 280, 140, 90, '#c9ced8', 10) + path('M310,300 L450,330 L310,350Z', '#8a8f99') + rect(520, 290, 120, 70, '#f6c744', 10) + wire([(240, 330), (310, 330)], '#bfc6d4', 14) + thin(450, 325, 520, 325, INK, 8) + wire([(640, 325), (730, 325)], CU, 6) + T(150, 520, 'boiler', 's') + T(380, 410, 'turbine', 's') + T(580, 390, 'generator', 's') + T(400, 210, 'hot steam', 's') + title('Steam turns a turbine'))
put(EF, 'term.16', rect(160, 120, 180, 380, '#e8ecf2', 16) + thin(160, 260, 340, 260, INK, 5) + rect(320, 160, 8, 50, GREY, 3) + hot(350, 200, 560, 200) + hot(350, 350, 560, 350) + T(630, 207, 'warm', 's') + T(630, 357, 'warm', 's') + T(250, 540, 'cold inside, warm outside the back', 's').replace('x="250"', 'x="400"') + title('A fridge warms the kitchen'))
put(EF, 'term.17', barx(60, 250, 100, 60, '#f6c744', '1') + T(110, 240, 'from the wire', 's') + barx(60, 350, 200, 60, '#bfe3f5', '2') + T(160, 440, 'from outside', 's') + ar(300, 340, 400, 340) + barx(420, 280, 300, 100, '#ff9a8a', '3 units of heat') + T(570, 270, 'into the room', 's') + title('A heat pump'))
put(EF, 'term.19', barx(80, 230, 100, 60, '#f6c744', '100 J') + T(130, 215, 'electricity in', 's') + barx(80, 360, 300, 60, '#bfe3f5', '300 J moved') + T(230, 345, 'heat moved', 's') + T(560, 330, '300 / 100 = 3', 't') + T(560, 380, 'score 3', 's') + title('The score of a fridge'))
put(EF, 'term.20', rect(-10, 500, 820, 110, '#a8d060', 0) + rect(80, 140, 360, 330, '#e8ecf2', 8) + rect(440, 300, 280, 200, '#c9ced8', 10) + circ(580, 400, 70, '#8a8f99') + ''.join(g(el(0, -30, 14, 34, STEEL), 580, 400, 1, a) for a in (0, 90, 180, 270)) + hot(700, 400, 790, 400).replace('#ff9a8a', '#ff9a8a') + T(580, 280, 'outdoor unit', 's') + T(260, 300, 'room', 't') + title('An air conditioner'))
put(EF, 'term.29', rect(200, 230, 300, 180, '#c9663a', 50) + circ(350, 320, 50, '#7cc4ee') + flame(280, 470, .9) + flame(420, 470, .9) + T(350, 190, 'boiler: the hot place', 's') + title('The hot place'))
put(EF, 'term.30', rect(240, 140, 160, 300, STEEL, 10) + ''.join(thin(250, 160 + k * 25, 390, 160 + k * 25, INK, 4) for k in range(11)) + ''.join(ar(100, 190 + k * 80, 230, 190 + k * 80) for k in range(3)) + hot(410, 290, 640, 290) + T(160, 520, 'cool air in', 's') + T(620, 340, 'warm air out', 's') + T(320, 110, 'radiator: the cold place', 's') + title('The cold place'))
put(EF, 'term.31', thermo(200, 130, 280, .95) + T(200, 480, '540 C', 't') + T(200, 520, 'steam', 's') + thermo(340, 270, 140, .15, ) + T(340, 480, '40 C', 't') + T(340, 520, 'water', 's') + rect(500, 130, 100, 360, '#fff', 6) + rect(500, 130, 100, 140, '#bfc6d4', 6) + rect(500, 270, 100, 220, '#7ab648', 6) + T(550, 205, '39', 't') + T(550, 390, '61', 't') + T(550, 530, 'best share', 's') + title('Hot to cold'))
put(EF, 'term.32', barx(80, 160, 360, 60, '#7ab648', 'push out: 150 J') + barx(80, 270, 120, 60, '#f4cfd8', 'return: 50 J') + barx(80, 430, 240, 60, '#fff1c9', 'net: 100 J') + title('Net work'))
put(EF, 'term.33', hot(60, 280, 300, 280, '') + T(180, 250, '3,000 N', 't') + rect(430, 200, 200, 160, STEEL, 10) + T(530, 290, '300 kg', 't') + ar(530, 370, 530, 460) + T(400, 530, 'the same pull as 300 kg weighs', 's') + title('A push compared with a weight'))
put(EF, 'term.37', rect(-10, 500, 820, 110, '#c9a06a', 0) + rect(240, 220, 320, 170, '#c9663a', 60) + circ(300, 300, 30, '#f6c744') + ''.join(el(300 + k * 60, 440 + (k % 2) * 8, 30, 20, '#2a2a35') for k in range(4)) + ''.join(flame(300 + k * 60, 440, .5) for k in range(4)) + T(400, 190, 'boiler', 's') + T(400, 560, 'burning coal', 's') + title('Coal under the boiler'))
def loopxy(x0, y0, w, h, f='#fff1c9', collapsed=False):
    top = [(x0, y0 + h * .2), (x0 + w * .3, y0 + h * .02), (x0 + w, y0 + h * .35)]
    low = top[::-1] if collapsed else [(x0 + w, y0 + h * .35), (x0 + w * .6, y0 + h * .8), (x0, y0 + h * .55)]
    return axes(x0 - 20, y0 + h + 30, x0 + w + 40, y0 - 30, 'volume', 'pressure').replace('time', 'volume') + (f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in top + low)}" fill="{f}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' if not collapsed else pline(top, RED, 7))
put(EF, 'expl.1', cyl(250, 230, 150, 260, 330, '#fde0b8') + ar(250, 240, 250, 150) + T(250, 130, '3,000 N pushes out: 150 J', 's') + ar(550, 150, 550, 240) + T(550, 130, '1,000 N pushes back: 50 J', 's') + cyl(550, 230, 150, 260, 270, '#fde0b8') + T(400, 540, 'work kept: 150 - 50 = 100 J', 't') + title('Out and back'))
put(EF, 'expl.3', loopxy(90, 160, 220, 260) + loopxy(500, 160, 220, 260, collapsed=True) + T(220, 560, 'cooled first: area inside', 's') + T(610, 560, 'kept hot: no area', 's') + title('The loop twice'))
put(EF, 'expl.4', rect(40, 260, 200, 130, '#c9663a', 40) + flame(140, 440, .8) + T(140, 230, 'boiler: hot place', 's') + cyl(400, 210, 110, 200, 300, '#e5e8ef') + T(400, 460, 'cylinder', 's') + rect(560, 280, 200, 140, '#7cc4ee', 10) + pline([(580, 330), (660, 310), (740, 340)], INK, 5) + T(660, 250, 'condenser:', 's') + T(660, 275, 'cold place', 's') + wire([(240, 320), (350, 320)], '#bfc6d4', 14) + wire([(450, 360), (560, 360)], '#bfc6d4', 14) + title('A steam engine in three parts'))
put(EF, 'expl.5', rect(100, 110, 130, 360, '#ff9a8a', 6) + T(165, 90, '100 J at 813 K', 's') + ar(240, 200, 340, 200) + rect(350, 110, 130, 220, '#7ab648', 6) + T(415, 230, '61', 't') + T(500, 150, 'to work, at most', 's', 'start') + ar(240, 400, 340, 400) + rect(350, 340, 130, 130, '#bfe3f5', 6) + T(415, 415, '39', 't') + T(500, 400, 'to the cold place', 's', 'start') + T(500, 430, 'at 313 K', 's', 'start') + title('Where the heat goes'))
def mini_cyl(x, label, blk, piston_y):
    return cyl(x, 230, 120, 200, piston_y, '#fde0b8') + (rect(x - 50, 450, 100, 40, blk, 6) if blk else '') + T(x, 530, label[0], 's') + T(x, 560, label[1], 's')
put(EF, 'expl.6', mini_cyl(110, ('hot block', 'expands'), '#ff9a8a', 300) + mini_cyl(310, ('alone', 'expands'), None, 330) + mini_cyl(510, ('cold block', 'squeezed'), '#bfe3f5', 320) + mini_cyl(700, ('alone', 'squeezed'), None, 280) + title('Four steps of a cylinder'))
put(EF, 'expl.8', rect(240, 200, 260, 160, '#c9ced8', 20) + T(370, 290, 'engine', 't') + hot(500, 230, 740, 230, 'exhaust pipe') + hot(500, 330, 740, 330, 'radiator') + g(block(0, 160, 0, 20, '').replace('#ffd84a', '#7ab648'), 370, 360, 1, 90) + T(370, 560, 'wheels: the smaller share', 's') + title('Where the fuel energy goes'))
put(EF, 'expl.9', axes(100, 480, 720, 110, 'engine speed', '') + pline([(110 + 600 * t / 40, 480 - 330 * math.sin(math.pi * (t / 40) ** .8)) for t in range(41)], RED, 7) + pline([(110 + 600 * t / 40, 170 + 270 * t / 40) for t in range(41)], BLUE, 7) + circ(300, 560, 10, RED) + T(320, 568, 'power', 's', 'start') + circ(500, 560, 10, BLUE) + T(520, 568, 'share of heat used', 's', 'start') + title('Power or share'))
put(EF, 'expl.14', ''.join(rect(70 + k * 250, 150, 130, 300, '#fff', 6) + rect(70 + k * 250, 450 - h, 130, h, '#7ab648', 6) + T(135 + k * 250, 130, lab, 's') + T(135 + k * 250, 490, w, 's') for k, (h, lab, w) in enumerate(((150, '600 K', '50 J'), (75, '400 K', '25 J'), (27, '330 K', '9 J')))) + T(400, 560, 'each starts with 100 J: green is the work it can give', 's') + title('Hotter gives more work'))
put(EF, 'setup.e1.1', rect(-10, 470, 820, 140, '#c9a06a', 0) + rect(280, 300, 150, 170, '#eaf6ff', 14) + rect(335, 250, 40, 55, '#eaf6ff', 6) + el(355, 235, 42, 38, '#e8593b') + rect(318, 185, 74, 20, '#fff', 4) + circ(355, 170, 16, '#e8a838') + rect(520, 140, 20, 330, '#f2d48a', 3) + ''.join(thin(520, 150 + k * 22, 540, 150 + k * 22, INK, 2) for k in range(14)) + T(355, 520, 'card and coin on top', 's') + title('Read the rise'))
put(EF, 'setup.e2.1', rect(-10, 470, 820, 140, '#c9a06a', 0) + rect(280, 300, 150, 170, '#eaf6ff', 14) + rect(335, 250, 40, 55, '#eaf6ff', 6) + el(355, 235, 42, 38, '#e8593b') + rect(318, 185, 74, 20, '#fff', 4) + circ(355, 170, 16, '#e8a838') + rect(520, 140, 20, 330, '#f2d48a', 3) + ''.join(thin(520, 150 + k * 22, 540, 150 + k * 22, INK, 2) for k in range(14)) + thin(500, 170, 560, 170, RED, 4) + T(580, 175, 'rise', 's', 'start') + title('Read the rise after each bath'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

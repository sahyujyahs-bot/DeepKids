"""Code-drawn set-up and 'spot it' pictures (batch h621): single objects, simple tools and set-ups.
python3 app/build/drawings_py/map_h621.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK

W, CREAM = '#ffffff', '#fff6e0'
RED, ORG, YEL, GRN, BLU, PUR, BRN, GRY = '#e8593b', '#f2a516', '#ffd84a', '#5fae4a', '#4aa3df', '#8a63c9', '#a0693a', '#b9b4a6'
STEEL, PAPER, WOOD = '#c9d6df', '#fffdf5', '#d9a96a'
out = {}
def _write():
    if __name__ == '__main__' and len(sys.argv) > 1:
        os.makedirs(sys.argv[1], exist_ok=True)
        for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
        print(len(out), 'drawings')
import atexit; atexit.register(_write)
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def sk(sw=4): return f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
def rect(x, y, w, h, f, rx=0, sw=4, ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {sk(sw)} {ex}/>'
def circ(x, y, r, f, sw=4, ex=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {sk(sw)} {ex}/>'
def ell(x, y, rx, ry, f, sw=4, ex=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {sk(sw)} {ex}/>'
def poly(ps, f, sw=4, ex=''): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" {sk(sw)} {ex}/>'
def path(d, f='none', sw=4, ex=''):
    base = ('stroke-linejoin="round"' + ('' if 'linecap' in ex else ' stroke-linecap="round"')) if 'stroke=' in ex else sk(sw)
    return f'<path d="{d}" fill="{f}" {base} {ex}/>'
def line(x1, y1, x2, y2, sw=4, col=INK, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arrow(x1, y1, x2, y2, col=INK, sw=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 16
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return line(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), sw, col) + poly(h, col, 2)
def title(s): return T(400, 44, s, 't')
def ttl(s): return T(400, 585, s, 's')
def floor(y, col='#e8d6a8'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{col}"/>' + line(0, y, 800, y, 4)
def cl(i, x, y, w, h, body): return f'<defs><clipPath id="c{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#c{i})">{body}</g>'

# ---------- water arcs at two angles ----------
def arcs():
    b = floor(470, '#d9ecf4')
    b += rect(60, 410, 150, 60, '#bfe4f5', 14) + rect(205, 428, 30, 24, BLU, 4)
    x0, y0, k = 235, 440, 520.0
    for ang, col in ((30, BLU), (60, '#2f7fc0')):
        a = math.radians(ang); ps = []
        for i in range(0, 500):
            x = i * 1.0
            y = x * math.tan(a) - x * x / (2 * k * math.cos(a) ** 2)
            if y < -30 and i > 5: break
            ps.append((x0 + x, y0 - y))
            if y0 - y > 470: break
        pl = " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)
        b += f'<polyline points="{pl}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 14"/>'
        b += f'<polyline points="{pl}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".5"/>'
    b += T(580, 200, 'high angle', 's') + T(715, 385, 'low angle', 's')
    return b
put('sci.motion.physics-of-sport.L5', 'spot.0', arcs() + title('A water stream at two angles') + ttl('Same bottle, same squeeze: one angle low, one high'))

# ---------- pendulum at a door frame ----------
def door(a2=True):
    b = rect(150, 60, 500, 500, '#f3e3c4', 0, 4) + rect(190, 100, 420, 460, '#e9d7b0', 0, 4)
    b += rect(150, 60, 500, 40, '#c9a36a', 0, 4) + rect(150, 60, 40, 500, '#c9a36a', 0, 4) + rect(610, 60, 40, 500, '#c9a36a', 0, 4)
    return b
b = door() + line(400, 100, 400, 380, 3) + rect(380, 88, 40, 20, '#f6e27a', 3, ex='transform="rotate(-4 400 98)"') + circ(400, 410, 30, '#8c93a6') + circ(392, 400, 8, '#c9d6df', 0)
b += T(418, 250, 'thread', 's', 'start') + T(440, 90, 'tape', 's', 'start') + T(400, 478, 'bob', 's')
b += rect(190, 540, 420, 20, '#c9a36a', 0, 4)
put('sci.motion.swings-and-pendulums.L5', 'setup.a2.0', b + title('The pendulum in the doorway'))

# ---------- timer: thread hanging with a paper flag, phone stopwatch ----------
b = rect(0, 0, 800, 600, '#e9d7b0', 0, 0) + rect(60, 90, 680, 36, '#c9a36a', 0, 4)
b += line(300, 126, 300, 380, 3) + poly([(300, 330), (370, 345), (300, 360)], RED, 3)
b += circ(300, 400, 28, '#8c93a6') + circ(293, 391, 7, STEEL, 0)
b += T(330, 270, 'thread', 's', 'start') + T(380, 350, 'paper flag', 's', 'start')
b += rect(510, 180, 190, 350, '#2b3050', 26, 5) + rect(526, 212, 158, 286, '#f2f7fa', 8, 3)
b += circ(605, 340, 62, W, 4) + circ(605, 340, 52, '#e8f3f8', 2)
b += T(605, 345, '30', 't').replace('class="t"', 'class="t" style="font-size:46px"') + T(605, 385, 'seconds', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += T(605, 245, 'Stopwatch', 's').replace('class="s"', 'class="s" style="font-size:19px"') + circ(605, 520, 5, '#2b3050', 0)
b += rect(570, 440, 70, 36, GRN, 18, 3) + T(605, 466, 'Start', 's').replace('class="s"', 'class="s" style="font-size:17px"')
put('sci.motion.swings-and-pendulums.L5', 'setup.ch1.2', b + title('The timer, ready for 30 seconds'))

# ---------- Ludo board with die ----------
def ludo():
    b = rect(0, 0, 800, 600, '#c9a36a', 0, 0) + rect(150, 90, 500, 20, '#b88a52', 0, 0)
    for i in range(0, 800, 40): b += rect(i, 0, 40, 600, ['#c9a36a', '#cfab72'][i // 40 % 2], 0, 0)
    X0, Y0, S = 200, 70, 400; u = S / 15; c = 6 * u
    cols = {'r': RED, 'g': GRN, 'y': YEL, 'b': BLU}
    b += rect(X0, Y0, S, S, '#fff6e0', 4, 5)
    for (qx, qy), k in (((0, 0), 'r'), ((9, 0), 'g'), ((9, 9), 'y'), ((0, 9), 'b')):
        qx0, qy0 = X0 + qx * u, Y0 + qy * u
        b += rect(qx0, qy0, c, c, cols[k], 0, 4) + rect(qx0 + c * .15, qy0 + c * .15, c * .7, c * .7, '#fff6e0', 12, 3)
        for dx, dy in ((.32, .32), (.68, .32), (.32, .68), (.68, .68)): b += circ(qx0 + c * dx, qy0 + c * dy, 12, cols[k], 3)
    def cells(x0, y0, nx, ny):
        return ''.join(rect(x0 + i * u, y0 + j * u, u, u, '#fff6e0', 0, 2) for i in range(nx) for j in range(ny))
    b += cells(X0 + 6 * u, Y0, 3, 6) + cells(X0 + 6 * u, Y0 + 9 * u, 3, 6) + cells(X0, Y0 + 6 * u, 6, 3) + cells(X0 + 9 * u, Y0 + 6 * u, 6, 3)
    for j in range(1, 6):
        b += rect(X0 + 7 * u, Y0 + j * u, u, u, GRN, 0, 2) + rect(X0 + 7 * u, Y0 + (14 - j) * u, u, u, BLU, 0, 2)
        b += rect(X0 + j * u, Y0 + 7 * u, u, u, RED, 0, 2) + rect(X0 + (14 - j) * u, Y0 + 7 * u, u, u, YEL, 0, 2)
    cx, cy = X0 + 7.5 * u, Y0 + 7.5 * u; x1, y1, x2, y2 = X0 + 6 * u, Y0 + 6 * u, X0 + 9 * u, Y0 + 9 * u
    for tri, k in (([(x1, y1), (cx, cy), (x1, y2)], 'r'), ([(x1, y1), (cx, cy), (x2, y1)], 'g'), ([(x2, y1), (cx, cy), (x2, y2)], 'y'), ([(x1, y2), (cx, cy), (x2, y2)], 'b')):
        b += poly(tri, cols[k], 3)
    # counters on the track
    for (x, y, col) in ((X0 + 3.5 * u, Y0 + 6.5 * u, RED), (X0 + 7.5 * u, Y0 + 3.5 * u, GRN), (X0 + 11.5 * u, Y0 + 8.5 * u, YEL), (X0 + 6.5 * u, Y0 + 11.5 * u, BLU)):
        b += circ(x, y, 11, col, 3.5) + circ(x - 3, y - 3, 3, W, 0)
    # die mid-roll, tilted, beside the board
    b += f'<g transform="translate(120 440) rotate(24)">' + rect(-38, -38, 76, 76, W, 12, 4)
    for dx, dy in ((-18, -18), (0, 0), (18, 18), (-18, 18), (18, -18)): b += circ(dx, dy, 6, INK, 0)
    b += '</g>'
    return b
put('sci.order-chaos.chance.L2', 'spot.1', ludo() + title('Ludo on the floor mat'))

def Tz(x, y, s, size, c='s', a='middle'): return T(x, y, s, c, a).replace(f'class="{c}"', f'class="{c}" style="font-size:{size}px"')
def cloud(cx, cy, k=1.0, col='#e6edf2'):
    return f'<g transform="translate({cx} {cy}) scale({k})">' + path('M-70,30 C-100,30 -100,-8 -66,-8 C-66,-44 -14,-56 6,-30 C28,-56 82,-44 74,-6 C106,-6 108,30 76,30Z', col, 4) + '</g>'
def drop(x, y, k=1.0, col=BLU): return f'<g transform="translate({x} {y}) scale({k})">' + path('M0,-14 C10,0 12,6 12,10 A12,12 0 0 1 -12,10 C-12,6 -10,0 0,-14Z', col, 3) + '</g>'
def bars(x, y, w, n, gap=22, col='#cfc8b4'):
    return ''.join(rect(x, y + i * gap, w if i % 3 != 2 else w * .7, 9, col, 3, 0) for i in range(n))

# ---------- newspaper weather box ----------
b = rect(0, 0, 800, 600, '#b9a27a', 0, 0) + rect(110, 50, 580, 510, '#f4efe0', 0, 4)
b += rect(140, 70, 520, 50, '#d9d2bd', 0, 0) + bars(140, 140, 300, 4) + rect(460, 140, 200, 120, '#d9d2bd', 0, 0)
b += bars(140, 290, 220, 5) + bars(140, 420, 230, 4)
b += rect(400, 290, 260, 230, W, 8, 5) + Tz(530, 322, 'Weather today', 20) + cloud(530, 385, .8) + drop(490, 440, .8) + drop(530, 448, .8) + drop(570, 440, .8)
b += Tz(530, 490, 'Rain likely', 26, 't')
put('sci.order-chaos.chance.L2', 'spot.2', b + title('The weather box in the newspaper'))

# ---------- cardboard valley, marble, cup ----------
b = floor(470, '#c9a36a')
b += poly([(70, 250), (70, 268), (340, 440), (560, 440), (730, 300), (730, 282), (560, 422), (340, 422)], '#d9a96a', 4)
b += rect(0, 0, 0, 0, 'none', 0, 0)
b += circ(140, 268, 20, '#4aa3df', 4) + circ(133, 261, 6, W, 0) + arrow(175, 290, 265, 348, RED, 5)
# cup lying on its side on the valley floor, mouth towards the marble
b += poly([(470, 360), (550, 372), (550, 420), (470, 432)], '#f2d27a', 4) + ell(470, 396, 12, 36, '#fff6e0', 4)
b += T(140, 215, 'marble', 's') + T(510, 335, 'cup', 's') + T(650, 250, 'cardboard', 's')
put('sci.order-chaos.order-and-chaos.L4', 'setup.ch1.1', b + title('A cardboard valley and a cup'))

# ---------- lift call button with notice ----------
b = rect(0, 0, 800, 600, '#e7e0cf', 0, 0) + rect(250, 70, 300, 470, '#c9d0d8', 10, 5) + line(400, 70, 400, 540, 3)
b += rect(570, 220, 90, 190, '#8c93a6', 12, 5) + circ(615, 280, 24, '#f2f7fa', 4) + poly([(615, 268), (603, 290), (627, 290)], INK, 2) + circ(615, 350, 24, '#f2f7fa', 4) + poly([(615, 362), (603, 340), (627, 340)], INK, 2)
b += rect(440, 150, 100, 140, PAPER, 4, 3) + Tz(490, 190, 'Earthquake?', 15, 's') + Tz(490, 222, 'Do not use', 15) + Tz(490, 244, 'the lift.', 15) + Tz(490, 270, 'Use stairs.', 15)
put('sci.planet-earth.volcanoes-and-earthquakes.L4', 'spot.4', b + title('The notice by the lift button') + Tz(400, 585, 'Lift doors, call buttons and a small printed notice', 21))

# ---------- orange pith and banana strings ----------
b = floor(430, '#e8d6a8') + rect(0, 0, 800, 430, '#f6eed8', 0, 0) + line(0, 430, 800, 430, 4)
b += circ(220, 300, 110, '#f2a516', 5)
for a in range(0, 360, 36):
    r = math.radians(a); b += path(f'M{220 + 10 * math.cos(r):.0f},{300 + 10 * math.sin(r):.0f} Q{220 + 70 * math.cos(r + .5):.0f},{300 + 70 * math.sin(r + .5):.0f} {220 + 105 * math.cos(r + .2):.0f},{300 + 105 * math.sin(r + .2):.0f}', 'none', 0, 'stroke="#fffdf5" stroke-width="5"')
b += circ(220, 300, 12, '#fffdf5', 2) + T(220, 470, 'Orange: white threads', 's')
# banana: peeled, flesh with a few long strings lying beside it
b += path('M450,340 C480,400 600,420 700,330 C690,320 680,318 670,322 C600,390 500,380 470,320Z', '#fff0b0', 4)
b += path('M470,320 C440,300 400,330 380,390 C410,380 440,370 455,345Z', '#f2c744', 4) + path('M475,325 C470,280 430,260 395,285 C420,290 445,305 458,335Z', '#f2c744', 4)
for k, y in enumerate((395, 415, 435)):
    b += path(f'M{560 + k * 20},{y - 40 + k * 4} C{600},{y} {650},{y + 6} {730 - k * 10},{y - 4}', 'none', 0, 'stroke="#b7a468" stroke-width="3"')
b += T(600, 470, 'Banana: thin strings', 's')
put('sci.plants.inside-plants.L5', 'setup.a1.2', b + title('Look for threads'))

# ---------- pile of food cards ----------
b = rect(0, 0, 800, 600, '#e9c46a', 0, 0)
for i in range(0, 800, 80): b += rect(i, 0, 40, 600, '#e7bd58', 0, 0)
for k, (x, y, rot, col) in enumerate(((300, 340, -14, '#9ad07a'), (460, 360, 10, '#f0c27b'), (380, 380, -4, '#9fd4f0'), (330, 300, 8, '#e8a07a'), (430, 320, -9, '#c9b6e8'))):
    b += f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-95, -65, 190, 130, col, 10, 4) + '</g>'
b += f'<g transform="translate(380 330) rotate(-3)">' + rect(-110, -75, 220, 150, '#fffdf5', 12, 5)
b += path('M-50,-20 C-50,30 50,30 50,-20Z', '#f6e6c8', 4) + ell(0, -20, 50, 12, W, 3) + ell(0, -20, 36, 7, '#f6eed0', 2) + '</g>'
b += Tz(380, 400, 'Curd', 44, 't')
put('sci.plants.photosynthesis.L5', 'setup.g1.0', b + title('The food cards, face up on top'))

# ---------- moong seeds soaking ----------
b = rect(0, 0, 800, 600, '#e8dcc4', 0, 0) + rect(480, 70, 220, 190, '#2d3a6a', 6, 5) + line(590, 70, 590, 260, 4) + line(480, 165, 700, 165, 4)
b += circ(650, 120, 22, '#f7e9a0', 3) + circ(662, 114, 20, '#2d3a6a', 0) + Tz(590, 300, 'evening', 20)
b += rect(0, 400, 800, 200, '#c9a36a', 0, 0) + line(0, 400, 800, 400, 5)
bowl = 'M200,370 L520,370 C510,450 450,490 360,490 C270,490 210,450 200,370Z'
b += path(bowl, STEEL, 5) + f'<defs><clipPath id="bw"><path d="{bowl}"/></clipPath></defs><g clip-path="url(#bw)"><rect x="190" y="388" width="340" height="110" fill="#8fd0ee" opacity=".75"/></g>' + line(205, 388, 515, 388, 3, '#4aa3df')
rn = random.Random(4)
for i in range(34):
    x, y = 300 + rn.random() * 120, 455 + rn.random() * 22
    b += ell(f'{x:.0f}', f'{y:.0f}', 11, 7, '#7ab84a', 2.5, f'transform="rotate({rn.randint(-30, 30)} {x:.0f} {y:.0f})"')
b += ell(360, 370, 160, 22, 'none', 5)
b += T(360, 540, 'moong seeds, covered with water', 's')
put('sci.seeds-and-life-cycles.seed-dispersal.L4', 'setup.p1.0', b + title('Seeds left to soak'))

# ---------- jar on day 3: every seed with a root curving down ----------
b = rect(0, 0, 800, 600, '#e9d7b0', 0, 0) + rect(0, 520, 800, 80, '#c9a36a', 0, 0) + line(0, 520, 800, 520, 5)
b += rect(250, 90, 300, 430, '#e3f3f8', 26, 5, 'fill-opacity=".8"') + rect(270, 70, 260, 34, STEEL, 8, 5)
b += rect(300, 150, 200, 360, '#f1e4c4', 8, 3)
seeds = [(340, 200), (400, 230), (460, 200), (350, 300), (450, 310), (400, 380)]
for (x, y) in seeds:
    rd = f'M{x + 8},{y + 6} C{x + 36},{y + 8} {x + 34},{y + 42} {x + 28},{y + 74}'
    b += path(rd, 'none', 0, 'stroke="#1f2440" stroke-width="12"') + path(rd, 'none', 0, 'stroke="#fffdf5" stroke-width="7"')
    b += ell(x, y, 16, 11, '#7ab84a', 3.5) + circ(x + 4, y - 3, 3, '#cfe8a8', 0)
b += Tz(565, 292, 'every root curves down', 19, 's', 'start')
b += Tz(565, 190, 'Day 3', 30, 't', 'start') + Tz(565, 262, 'every seed has a root', 19, 's', 'start')
put('sci.seeds-and-life-cycles.seeds-and-germination.L3', 'setup.a4.1', b + title('The jar on day 3'))

# ---------- cards in a grid, pencil and paper ----------
b = rect(0, 0, 800, 600, WOOD, 0, 0)
for i in range(0, 800, 100): b += line(i, 0, i, 600, 2, '#c8955a')
for r in range(3):
    for c in range(4):
        x, y = 90 + c * 112, 120 + r * 150
        b += rect(x, y, 96, 130, '#4a63b8', 10, 4) + rect(x + 10, y + 10, 76, 110, 'none', 6, 3, 'stroke-dasharray="6 5"') + Tz(x + 48, y + 80, '?', 40, 't')
b += rect(560, 130, 190, 270, PAPER, 4, 4)
for i in range(7): b += line(575, 175 + i * 32, 735, 175 + i * 32, 2, '#9fb8d8')
b += f'<g transform="translate(590 520) rotate(-18)">' + rect(0, -9, 150, 18, YEL, 3, 4) + poly([(0, -9), (-26, 0), (0, 9)], '#f0c27b', 3) + poly([(-26, 0), (-17, -3), (-17, 3)], INK, 1) + rect(150, -9, 18, 18, '#f08a8a', 4, 4) + '</g>'
b += Tz(655, 160, 'Scores', 22, 's')
put('sci.senses.more-senses.L5', 'setup.g1.2', b + title('Cards, a pencil and paper'))

# ---------- tape measure with string and Moon flag ----------
b = rect(0, 0, 800, 600, '#f4e9d0', 0, 0) + rect(40, 300, 720, 80, '#f2d85a', 6, 4)
for i in range(0, 16):
    x = 80 + i * 44
    b += line(x, 300, x, 326, 3) + (Tz(x, 358, str(i), 20, 's') if i % 5 == 0 or i in (10,) else '')
    if i < 15: b += line(x + 22, 300, x + 22, 314, 2)
b += Tz(400, 405, 'centimetres', 20) 
b += line(80, 270, 520, 270, 4, '#8a4a2a') + line(520, 270, 520, 175, 5) + poly([(520, 175), (610, 195), (520, 220)], RED, 4)
b += Tz(570, 160, 'Moon', 28, 't') + line(520, 270, 520, 300, 3, INK, '3 4')
b += circ(80, 270, 6, '#8a4a2a', 3)
put('sci.sky.birth-of-solar-system.L4', 'setup.a1.1', b + title('A flag at 10 centimetres'))

# ---------- counter moved on a grid, pencil trace ----------
b = rect(0, 0, 800, 600, WOOD, 0, 0) + rect(140, 80, 520, 460, PAPER, 4, 4)
for i in range(6):
    b += line(200 + i * 80, 120, 200 + i * 80, 500, 2, '#9fb8d8') + line(200, 120 + i * 76, 600, 120 + i * 76, 2, '#9fb8d8')
pts_ = [(200, 424), (200, 272), (360, 272), (360, 196), (520, 196)]
b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts_)}" fill="none" stroke="#6a6f80" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 0"/>'
b += circ(520, 196, 24, RED, 4) + circ(200, 424, 8, INK, 0)
b += f'<g transform="translate(556 170) rotate(-35)">' + rect(0, -9, 150, 18, YEL, 3, 4) + poly([(0, -9), (-26, 0), (0, 9)], '#f0c27b', 3) + poly([(-26, 0), (-17, -3), (-17, 3)], INK, 1) + rect(150, -9, 18, 18, '#f08a8a', 4, 4) + '</g>'
b += Tz(200, 456, 'start', 20, 's')
put('sci.sky.exploring-space.L5', 'setup.ch1.2', b + title('The counter and the pencil trace'))

# ---------- moon cards ----------
def moon(cx, cy, r, p):
    wax = p <= .5; q = p if wax else 1 - p; k = math.cos(2 * math.pi * q) * r
    sw = 0 if k > 0 else 1
    d = f'M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} A{abs(k):.1f},{r} 0 0 {sw} {cx},{cy - r}Z'
    m = '' if wax else f' transform="translate({2 * cx} 0) scale(-1 1)"'
    return circ(cx, cy, r, '#2d3a6a', 3) + (f'<path d="{d}" fill="#fff3b0"{m}/>' if q > 0 else '') + circ(cx, cy, r, 'none', 3)
b = rect(0, 0, 800, 600, '#f4e9d0', 0, 0)
XS = [80 + i * 92 for i in range(8)]
for i, p in enumerate((0, .125, .25, .375, .5, .625, .75, .875)):
    x = XS[i]
    b += rect(x - 42, 200, 84, 170, '#2b3050', 10, 4) + moon(x, 285, 32, p) + f'<text x="{x}" y="352" text-anchor="middle" style="font:700 24px sans-serif;fill:#fff">{i + 1}</text>'
b += Tz(XS[0] - 40, 140, 'no Moon', 22, 's', 'start') + Tz(XS[4], 140, 'full Moon', 22, 's')
b += arrow(XS[0], 175, XS[4] - 6, 175, INK, 3) + arrow(XS[4] + 6, 175, XS[7], 175, INK, 3)
b += Tz(400, 450, 'then no Moon again, and round it goes', 22)
put('sci.sky.sun-moon-stars.L2', 'setup.a1.1', b + title('Eight Moon cards in a row'))

# ---------- paper with line and dots A to E ----------
b = rect(0, 0, 800, 600, WOOD, 0, 0) + rect(60, 100, 680, 400, PAPER, 4, 4)
b += line(110, 300, 690, 300, 4)
for i, ch in enumerate('ABCDE'):
    x = 150 + i * 125; b += circ(x, 300, 9, INK, 0) + Tz(x, 270, ch, 32, 't')
b += line(150, 350, 275, 350, 3) + line(150, 340, 150, 360, 3) + line(275, 340, 275, 360, 3) + Tz(212, 390, '1 cm', 22)
b += Tz(400, 450, 'each dot 1 centimetre from the next', 22)
put('sci.sound.doppler-and-shock.L5', 'setup.a1.0', b + title('The line and five dots'))

# ---------- kal uppu jar ----------
b = rect(0, 0, 800, 600, '#f1e4c4', 0, 0) + rect(0, 470, 800, 130, '#c9a36a', 0, 0) + line(0, 470, 800, 470, 5)
b += path('M230,200 C150,260 160,430 260,470 L540,470 C640,430 650,260 570,200Z', '#fdfbf2', 5) + path('M200,300 C320,330 480,330 600,300', 'none', 0, 'stroke="#4a63b8" stroke-width="10"') + path('M215,395 C330,420 470,420 585,395', 'none', 0, 'stroke="#4a63b8" stroke-width="10"')
b += ell(400, 200, 170, 34, '#d6cdb6', 5)
rn = random.Random(9)
for i in range(48):
    x, y = 260 + rn.random() * 280, 192 + rn.random() * 30
    r = 9 + rn.random() * 9; a0 = rn.random() * 6
    b += poly([(x + r * math.cos(a0 + k * 1.1), y + r * .8 * math.sin(a0 + k * 1.1)) for k in range(6)], '#fffefa' if i % 3 else '#e8f2fa', 2)
for i in range(7):
    x, y = 280 + rn.random() * 240, 190 + rn.random() * 18
    b += line(x - 6, y, x + 6, y, 3, W) + line(x, y - 6, x, y + 6, 3, W)
b += f'<g transform="translate(610 330) rotate(25)">' + rect(-16, -150, 32, 220, '#d9a96a', 14, 4) + ell(0, -150, 36, 26, '#d9a96a', 4) + '</g>'
b += T(400, 530, 'a ceramic jar of kal uppu, with a wooden spoon', 's')
put('sci.states.crystals.L3', 'spot.0', b + title('Big grains of rock salt'))

# ---------- funnel filter ----------
b = rect(0, 0, 800, 600, '#f4e9d0', 0, 0) + rect(0, 520, 800, 80, '#c9a36a', 0, 0) + line(0, 520, 800, 520, 5)
b += rect(310, 380, 180, 140, '#e3f3f8', 12, 5, 'fill-opacity=".7"') + rect(318, 470, 164, 42, '#bfe4f5', 8, 0)
b += rect(390, 285, 20, 120, '#d9e6ee', 3, 4)
b += poly([(180, 110), (620, 110), (432, 290), (368, 290)], '#e3f3f8', 5, 'fill-opacity=".85"')
b += poly([(214, 140), (586, 140), (500, 205), (300, 205)], '#cfe0f5', 3) + line(300, 205, 500, 205, 3)
b += poly([(300, 205), (500, 205), (448, 250), (352, 250)], '#fffefa', 3)
b += poly([(352, 250), (448, 250), (432, 280), (368, 280)], '#f2e4c8', 3)
b += Tz(660, 160, 'cloth', 22, 's', 'start') + line(580, 160, 650, 158, 3) + Tz(660, 232, 'cotton', 22, 's', 'start') + line(490, 228, 650, 230, 3) + Tz(660, 285, 'paper', 22, 's', 'start') + line(440, 268, 650, 282, 3)
b += Tz(400, 560, 'clean water collects in the tumbler', 22)
put('sci.states.dissolving.L5', 'setup.ch1.1', b + title('A filter with three layers'))

# ---------- MIST card and a steel glass with drops ----------
b = rect(0, 0, 800, 600, '#e8dcc4', 0, 0) + rect(0, 440, 800, 160, '#c9a36a', 0, 0) + line(0, 440, 800, 440, 5)
b += f'<g transform="translate(180 330) rotate(-6)">' + rect(-110, -150, 220, 300, PAPER, 14, 5) + Tz(0, 15, 'MIST', 56, 't') + '</g>'
b += poly([(450, 150), (620, 150), (600, 440), (470, 440)], STEEL, 5) + ell(535, 150, 85, 14, '#e5edf2', 5) + path('M458,200 L612,200', 'none', 0, 'stroke="#fff" stroke-width="5" opacity=".5"')
rn = random.Random(3)
for i in range(46):
    y = 190 + rn.random() * 235; w = 450 + (y - 150) / 290 * (-20) * 0
    xl = 450 + (y - 150) / 290 * 20; xr = 620 - (y - 150) / 290 * 20
    x = xl + 10 + rn.random() * (xr - xl - 20)
    b += circ(f'{x:.0f}', f'{y:.0f}', 4 + rn.random() * 3, '#e8f6fc', 1.5)
b += T(535, 490, 'steel glass', 's')
put('sci.states.evaporation-and-condensation.L4', 'setup.g1.2', b + title('The MIST card and a cold steel glass'))

# ---------- rooftop tank with float ----------
b = rect(0, 0, 800, 600, '#cfe6f2', 0, 0) + rect(0, 520, 800, 80, '#c9a36a', 0, 0) + line(0, 520, 800, 520, 5)
b += rect(180, 110, 440, 410, '#dfe5ea', 14, 6) + rect(194, 124, 412, 382, '#f4f7f9', 8, 3)
b += rect(194, 300, 412, 206, '#8fd0ee', 6, 0, 'opacity=".85"') + line(194, 300, 606, 300, 4, '#4aa3df')
# inlet pipe from outside, valve, arm and float
b += rect(110, 150, 140, 22, '#8c93a6', 4, 4) + rect(236, 150, 70, 22, '#8c93a6', 4, 4) + circ(306, 161, 9, INK, 0)
b += line(306, 161, 420, 290, 8, INK) + circ(306, 161, 8, '#c9d6df', 3) + circ(436, 306, 34, '#f08a5a', 5) + circ(424, 294, 9, W, 0)
# tap outlet near bottom
b += rect(600, 440, 90, 26, '#8c93a6', 4, 4) + rect(670, 440, 26, 60, '#8c93a6', 4, 4)
b += Tz(150, 135, 'water in', 22, 's', 'end') + Tz(540, 255, 'float', 24, 's') + line(500, 262, 460, 290, 3) + Tz(380, 400, 'water', 24, 's') + Tz(700, 425, 'to the tap', 22, 's', 'end')
b += T(400, 580, 'inside a rooftop water tank, cut open', 's')
put('sci.states.floating-and-sinking.L4', 'spot.1', b + title('The float near the tap'))

# ---------- candles with wax drips on a balcony wall ----------
b = rect(0, 0, 800, 600, '#1f2440', 0, 0) + rect(0, 380, 800, 220, '#d9c6a0', 0, 0) + rect(0, 370, 800, 26, '#c9b48a', 0, 4) + line(0, 396, 800, 396, 4)
for k in range(8):
    x = 80 + k * 90
    b += rect(x - 18, 262, 36, 108, '#f6ecd6', 6, 4)
    b += rect(x - 18, 262, 12, 40 + (k * 17) % 50, W, 6, 3) + rect(x + 4, 262, 14, 30 + (k * 29) % 60, W, 6, 3)
    b += ell(x, 262, 18, 6, W, 3) + line(x, 262, x, 248, 3) + path(f'M{x},204 C{x + 14},226 {x + 12},246 {x},248 C{x - 12},246 {x - 14},226 {x},204Z', '#ffb12a', 3)
b += T(400, 470, 'white wax drips run down the sides', 's') + T(400, 510, 'candles on a balcony wall', 's')
put('sci.states.melting-and-solidifying.L2', 'spot.3', b + title('Candles on the wall'))

def lemon(x, y, rot=0, k=1.0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">' + path('M-34,0 C-30,-26 30,-26 34,0 C30,26 -30,26 -34,0Z', '#ffe45a', 4) + path('M-34,0 L-42,-3 L-34,-8', '#ffe45a', 3) + path('M34,0 L42,3 L34,8', '#ffe45a', 3) + '</g>'
# ---------- juice stall: syrup bottle and jar of lemons ----------
b = rect(0, 0, 800, 600, '#f6d9a0', 0, 0) + rect(0, 400, 800, 200, '#8a5a34', 0, 0) + line(0, 400, 800, 400, 5) + rect(0, 395, 800, 14, '#a8764a', 0, 4)
b += rect(110, 190, 120, 210, '#e9f6fa', 18, 5, 'fill-opacity=".7"') + rect(150, 120, 40, 75, '#e9f6fa', 8, 5, 'fill-opacity=".7"') + rect(146, 100, 48, 28, '#e8593b', 6, 5)
b += rect(120, 250, 100, 140, '#e9f6fa', 10, 0, 'fill-opacity=".9"') + rect(110, 270, 120, 70, W, 6, 3) + Tz(170, 313, 'syrup', 28, 't') + path('M128,206 L128,240', 'none', 0, 'stroke="#fff" stroke-width="6" opacity=".7"')
b += rect(420, 260, 190, 140, '#e3f3f8', 22, 5, 'fill-opacity=".6"') + rect(430, 238, 170, 28, '#c9d6df', 8, 5)
for x, y, r in ((470, 345, 10), (520, 360, -20), (570, 340, 25), (500, 315, -8), (550, 305, 18), (470, 290, 30), (590, 290, -25)): b += lemon(x, y, r, .8)
b += rect(420, 260, 190, 140, 'none', 22, 5)
b += T(170, 440, 'a bottle of clear syrup', 's') + T(515, 440, 'a jar of lemons', 's')
put('sci.states.particles.L3', 'spot.2', b + title('At the juice stall'))

# ---------- rasgullas in syrup ----------
b = rect(0, 0, 800, 600, '#f6d9a0', 0, 0) + rect(0, 400, 800, 200, '#c9a36a', 0, 0) + line(0, 400, 800, 400, 5) + rect(0, 395, 800, 14, '#d9b77e', 0, 4)
bowl = 'M180,300 L620,300 C610,400 520,455 400,455 C280,455 190,400 180,300Z'
b += path(bowl, STEEL, 5) + f'<defs><clipPath id="rb"><path d="{bowl}"/></clipPath></defs><g clip-path="url(#rb)"><rect x="170" y="318" width="460" height="150" fill="#f5e7a8" opacity=".9"/></g>'
for i, (x, y) in enumerate(((260, 345), (330, 365), (400, 345), (470, 365), (540, 345), (295, 415), (365, 420), (435, 420), (505, 415), (345, 320), (455, 322), (400, 375))):
    b += circ(x, y, 32, '#fffdf0', 4)
b += ell(400, 300, 220, 24, 'none', 5) + line(195, 318, 605, 318, 3, '#e0c76a')
b += T(400, 500, 'rasgullas in clear sugar syrup', 's') + T(400, 540, 'a steel bowl on the sweet shop counter', 's')
put('sci.states.particles.L3', 'spot.6', b + title('A bowl of rasgullas'))

# ---------- the grid of 100: 5 yellow, 27 blue, 68 white ----------
b = rect(0, 0, 800, 600, '#14183a', 0, 0)
for i in range(100):
    c = '#ffd84a' if i < 5 else '#4aa3df' if i < 32 else W
    x, y = 60 + (i % 10) * 44, 90 + (i // 10) * 44
    b += rect(x, y, 44, 44, c, 0, 2)
b += f'<text x="540" y="150" style="font:700 26px sans-serif;fill:#fff">100 squares</text>'
for k, (col, n, name) in enumerate(((YEL, 5, 'yellow: 5'), (BLU, 27, 'blue: 27'), (W, 68, 'left white: 68'))):
    y = 220 + k * 80
    b += rect(540, y - 24, 40, 40, col, 0, 3) + f'<text x="596" y="{y + 8}" style="font:700 24px sans-serif;fill:#fff">{name}</text>'
b += f'<text x="400" y="580" text-anchor="middle" style="font:600 20px sans-serif;fill:#fff">out of every 100 parts of the universe</text>'
put('sci.story-of-universe.dark-matter-and-energy.L5', 'setup.a2.1', b + f'<text x="400" y="50" text-anchor="middle" style="font:700 30px sans-serif;fill:#fff">The grid of 100 squares</text>')

# ---------- paper strip in centimetres with button and coin ----------
b = rect(0, 0, 800, 600, WOOD, 0, 0) + rect(60, 240, 680, 140, PAPER, 4, 4)
for i in range(0, 11):
    x = 110 + i * 60
    b += line(x, 240, x, 270 if i % 5 else 285, 3) + Tz(x, 365, str(i), 20, 's')
    if i < 10: b += line(x + 30, 240, x + 30, 256, 2)
b += circ(110, 310, 28, '#4a63b8', 4) + circ(110, 310, 19, 'none', 2) + ''.join(circ(110 + dx, 310 + dy, 3.5, '#1f2440', 0) for dx, dy in ((-6, -6), (6, -6), (-6, 6), (6, 6)))
b += circ(200, 310, 32, '#e8c46a', 4) + circ(200, 310, 25, 'none', 2)
b += Tz(110, 205, 'button', 22) + Tz(215, 205, 'coin', 22) + Tz(400, 440, 'centimetres', 22)
put('sci.the-very-small.molecules.L5', 'setup.a3.0', b + title('A paper strip marked in centimetres'))

# ---------- grainy phone photo with a zoom-in ----------
b = rect(0, 0, 800, 600, '#e8dcc4', 0, 0)
b += rect(60, 90, 320, 440, '#2b3050', 30, 5) + rect(78, 130, 284, 360, '#0b0d1c', 6, 3)
rn = random.Random(11)
for i in range(520):
    x, y = 82 + rn.random() * 276, 134 + rn.random() * 352
    v = rn.choice(('#3a3f5c', '#4a5070', '#2a2f48', '#5a6080'))
    b += f'<rect x="{x:.0f}" y="{y:.0f}" width="3" height="3" fill="{v}"/>'
b += '<rect x="150" y="310" width="140" height="100" fill="none" stroke="#ffd84a" stroke-width="3" stroke-dasharray="8 6"/>'
b += circ(580, 300, 160, '#0b0d1c', 6)
b += f'<defs><clipPath id="zq"><circle cx="580" cy="300" r="156"/></clipPath></defs><g clip-path="url(#zq)">'
for i in range(110):
    x, y = 430 + rn.random() * 300, 150 + rn.random() * 300
    v = rn.choice(('#fff3b0', '#d8dcf5', '#8a92c0', '#c9c0f0', '#5a6080'))
    b += circ(f'{x:.0f}', f'{y:.0f}', 7 + rn.random() * 6, v, 0)
b += '</g>' + line(290, 340, 440, 260, 3, INK, '8 6') + line(290, 410, 440, 350, 3, INK, '8 6')
b += Tz(220, 565, 'a dim room, on a phone', 21) + Tz(580, 500, 'zoomed in: separate speckles', 21)
put('sci.the-very-small.quantum.L5', 'spot.1', b + title('A grainy photo and its speckles'))

# ---------- a clap and a hum drawn as waves ----------
b = rect(0, 0, 800, 600, '#fff6e0', 0, 0)
def wavepath(x0, x1, y, amp, per, env=None):
    ps = []
    x = x0
    while x <= x1:
        e = env(x) if env else 1
        ps.append(f'{x:.1f},{y - amp * e * math.sin((x - x0) / per * 6.2832):.1f}'); x += 2
    return 'M' + ' L'.join(ps)
b += rect(40, 90, 720, 200, W, 10, 4) + rect(40, 330, 720, 200, W, 10, 4)
b += line(60, 190, 740, 190, 2, '#cfc8b4') + line(60, 430, 740, 430, 2, '#cfc8b4')
b += path(wavepath(60, 740, 190, 55, 26, lambda x: math.exp(-((x - 200) / 40) ** 2) if x > 150 else 0), 'none', 0, 'stroke="#e8593b" stroke-width="5"')
b += path(wavepath(60, 740, 430, 50, 40), 'none', 0, 'stroke="#2f7fc0" stroke-width="5"')
b += Tz(70, 275, 'A clap: a short burst', 24, 't', 'start') + Tz(70, 515, 'A hum: a long steady wave', 24, 't', 'start')
put('sci.the-very-small.waves-of-matter.L5', 'spot.1', b + title('A clap and a hum'))

# ---------- pen drive and an electron slipping through a thin wall ----------
b = rect(0, 0, 800, 600, '#fff6e0', 0, 0)
b += rect(60, 200, 150, 90, '#2b3050', 10, 5) + rect(210, 222, 70, 46, '#c9d6df', 4, 5) + rect(222, 234, 14, 8, INK, 1, 0) + rect(248, 234, 14, 8, INK, 1, 0) + rect(222, 250, 14, 8, INK, 1, 0) + rect(248, 250, 14, 8, INK, 1, 0)
b += circ(100, 245, 14, '#e8593b', 3) + Tz(135, 330, 'USB pen drive', 22) 
b += rect(470, 110, 30, 340, '#8c93a6', 4, 5) + Tz(485, 90, 'thin wall', 22)
def waveseg(x0, x1, amp, per, ph=0):
    return ' L'.join(f'{x:.1f},{280 - amp * math.sin((x - x0) / per * 6.2832 + ph):.1f}' for x in range(x0, x1 + 1, 2))
b += path('M' + waveseg(330, 470, 60, 40), 'none', 0, 'stroke="#2f7fc0" stroke-width="5"')
dec = ' L'.join(f'{x:.1f},{280 - 50 * math.exp(-(x - 470) / 14) * math.sin((x - 330) / 40 * 6.2832):.1f}' for x in range(470, 501, 2))
b += path('M' + dec, 'none', 0, 'stroke="#2f7fc0" stroke-width="5"')
b += path('M' + waveseg(500, 700, 7, 40, 0.2), 'none', 0, 'stroke="#2f7fc0" stroke-width="5"')
b += circ(720, 280, 15, BLU, 4) + Tz(720, 286, '−', 22, 't') + Tz(720, 330, 'electron', 22)
b += Tz(400, 520, 'a small part of the wave leaks through the wall', 22)
put('sci.the-very-small.waves-of-matter.L5', 'spot.3', b + title('Slipping through a wall'))

# ---------- plant nursery sacks and cocopeat blocks ----------
b = rect(0, 0, 800, 600, '#cfe6f2', 0, 0) + rect(0, 430, 800, 170, '#b08a5a', 0, 0) + line(0, 430, 800, 430, 5)
def sack(x, y, w, h, word):
    return (path(f'M{x - w / 2},{y} C{x - w / 2 - 14},{y - h * .5} {x - w / 2 + 10},{y - h * .9} {x - 20},{y - h} L{x + 20},{y - h} C{x + w / 2 - 10},{y - h * .9} {x + w / 2 + 14},{y - h * .5} {x + w / 2},{y}Z', '#d9bf8a', 5)
            + path(f'M{x - 22},{y - h} C{x - 10},{y - h - 18} {x + 10},{y - h - 18} {x + 22},{y - h}', 'none', 0, 'stroke="#1f2440" stroke-width="5"') + rect(x - w / 2 + 16, y - h * .55, w - 32, 56, W, 6, 3) + Tz(x, y - h * .55 + 36, word, 16, 't'))
b += sack(200, 430, 190, 210, 'Vermicompost') + sack(420, 430, 160, 170, 'Vermicompost')
for r in range(3):
    for c in range(3 - r):
        x, y = 560 + c * 66 + r * 33, 430 - (r + 1) * 40
        b += rect(x, y, 64, 40, '#7a5a3a', 4, 4) + line(x + 8, y + 12, x + 56, y + 12, 2, '#5a3f26') + line(x + 8, y + 26, x + 50, y + 26, 2, '#5a3f26')
b += Tz(655, 480, 'cocopeat blocks', 22) + Tz(310, 520, 'sacks of vermicompost', 22)
put('sci.waste.compost-and-disposal.L3', 'spot.2', b + title('At the plant nursery'))

# ---------- patch of grass two hours later ----------
b = rect(0, 0, 800, 600, '#cfe6f2', 0, 0) + rect(0, 340, 800, 260, '#7fc060', 0, 0) + line(0, 340, 800, 340, 5)
sx, sy = 640, 110
b += ''.join(line(sx + math.cos(a * math.pi / 6) * 56, sy + math.sin(a * math.pi / 6) * 56, sx + math.cos(a * math.pi / 6) * 74, sy + math.sin(a * math.pi / 6) * 74, 6, ORG) for a in range(12)) + circ(sx, sy, 42, YEL, 4)
b += '<rect x="230" y="420" width="340" height="120" rx="6" fill="#a8d878" stroke="#fffdf5" stroke-width="5" stroke-dasharray="14 10"/>'
for i in range(26):
    x, y = 250 + (i * 37) % 300, 435 + (i * 53) % 95
    b += line(x, y, x - 4, y - 14, 3, '#5fae4a') + line(x, y, x + 5, y - 12, 3, '#5fae4a')
b += Tz(400, 575, 'the marked patch: dry now', 22) + Tz(150, 140, 'two hours later', 24, 't', 'start') + Tz(640, 210, 'Sun is higher', 22)
put('sci.water.water-cycle.L3', 'setup.a2.2', b + title('The same patch, dry'))

# ---------- thermometer in the shade ----------
b = rect(0, 0, 800, 600, '#e8dcc4', 0, 0) + rect(0, 0, 800, 90, '#8a5a34', 0, 0) + line(0, 90, 800, 90, 5) + rect(0, 90, 800, 60, '#cdbfa0', 0, 0)
b += rect(250, 130, 110, 420, PAPER, 14, 5) + rect(290, 170, 30, 290, '#f2f7fa', 15, 3) + rect(298, 260, 14, 200, RED, 7, 0) + circ(305, 485, 28, RED, 4) + rect(298, 400, 14, 70, RED, 0, 0)
for i in range(11): b += line(335, 190 + i * 25, 352 if i % 5 == 0 else 345, 190 + i * 25, 3)
b += rect(480, 240, 230, 150, '#f6e27a', 4, 4, 'transform="rotate(3 595 315)"') + Tz(595, 300, 'usual for', 26, 't').replace('x="595"', 'x="595"') + Tz(595, 338, 'this month', 26, 't') + circ(595, 252, 7, RED, 3)
b += Tz(305, 585, 'thermometer in the shade', 22)
put('sci.weather.climate-change.L4', 'spot.2', b + title('A note by the thermometer'))

# ---------- cold steel tumbler with drops running down ----------
b = rect(0, 0, 800, 600, '#e8dcc4', 0, 0) + rect(0, 440, 800, 160, '#c9a36a', 0, 0) + line(0, 440, 800, 440, 5)
b += poly([(280, 130), (520, 130), (490, 440), (310, 440)], STEEL, 5) + ell(400, 130, 120, 18, '#e5edf2', 5) + ell(400, 134, 108, 12, '#8fd0ee', 3) + path('M296,170 L318,420', 'none', 0, 'stroke="#fff" stroke-width="8" opacity=".6"')
rn = random.Random(8)
for i in range(40):
    y = 175 + rn.random() * 240; t = (y - 130) / 310
    xl, xr = 280 + 30 * t, 520 - 30 * t
    x = xl + 14 + rn.random() * (xr - xl - 28)
    b += circ(f'{x:.0f}', f'{y:.0f}', 4 + rn.random() * 3, '#e8f6fc', 1.5)
for x, y0, y1 in ((350, 200, 330), (450, 240, 400), (410, 180, 260)):
    b += path(f'M{x},{y0} L{x},{y1}', 'none', 0, 'stroke="#8fd0ee" stroke-width="7"') + path(f'M{x},{y0} L{x},{y1}', 'none', 0, 'stroke="#e8f6fc" stroke-width="3"') + drop(x, y1 + 8, .6, '#e8f6fc')
b += ell(400, 452, 100, 12, '#9fd0e8', 3) + T(400, 520, 'water drops gather on the outside of the glass', 's') + T(400, 560, 'a cold steel tumbler of water', 's')
put('sci.weather.clouds-and-rain.L3', 'spot.0', b + title('Drops on a cold tumbler'))

# ---------- spectacles fogged up ----------
b = rect(0, 0, 800, 600, '#e8dcc4', 0, 0)
for cx in (250, 550):
    b += circ(cx, 300, 110, '#d9ecf4', 12) + circ(cx, 300, 102, '#f4fafc', 0, 'opacity=".85"')
rn = random.Random(6)
for i in range(90):
    cx = 250 if i % 2 else 550; a = rn.random() * 6.28; r = rn.random() ** .5 * 95
    b += circ(f'{cx + r * math.cos(a):.0f}', f'{300 + r * math.sin(a):.0f}', 2.5 + rn.random() * 2.5, W, 1)
b += path('M360,280 C390,250 410,250 440,280', 'none', 0, 'stroke="#1f2440" stroke-width="10"') + path('M140,290 L60,250', 'none', 0, 'stroke="#1f2440" stroke-width="10"') + path('M660,290 L740,250', 'none', 0, 'stroke="#1f2440" stroke-width="10"')
b += T(400, 480, 'fog on the lenses: a layer of tiny water drops', 's')
put('sci.weather.clouds-and-rain.L4', 'spot.2', b + title('Spectacles that fogged up'))

# ---------- phone forecast ----------
b = rect(0, 0, 800, 600, '#e8dcc4', 0, 0) + rect(210, 40, 380, 540, '#2b3050', 40, 5) + rect(228, 90, 344, 440, '#eaf4fa', 8, 3)
b += Tz(400, 130, 'Hourly forecast', 24, 't')
for k, (h, p, rain) in enumerate((('3 pm', '10%', 0), ('4 pm', '30%', 0), ('5 pm', '60%', 1), ('6 pm', '80%', 1))):
    x = 240 + k * 82
    b += rect(x, 160, 76, 220, W, 12, 3) + Tz(x + 38, 192, h, 19) + cloud(x + 38, 262, .34) + (drop(x + 26, 318, .55) + drop(x + 50, 318, .55) if rain else '') + Tz(x + 38, 358, p, 22, 't')
b += Tz(400, 430, 'a cloud and a chance of rain', 19) + Tz(400, 458, 'for each hour', 19)
put('sci.weather.forecasting.L3', 'spot.1', b)

# ---------- school gate notice board ----------
b = rect(0, 0, 800, 600, '#cfe6f2', 0, 0) + rect(0, 460, 800, 140, '#b9b4a6', 0, 0) + line(0, 460, 800, 460, 5)
b += rect(70, 160, 110, 300, '#d98c6a', 4, 5) + rect(620, 160, 110, 300, '#d98c6a', 4, 5) + rect(60, 140, 130, 26, '#b86a4a', 4, 5) + rect(610, 140, 130, 26, '#b86a4a', 4, 5)
b += rect(190, 220, 210, 14, '#8c93a6', 3, 4) + rect(190, 300, 210, 14, '#8c93a6', 3, 4) + rect(190, 380, 210, 14, '#8c93a6', 3, 4) + rect(400, 220, 220, 14, '#8c93a6', 3, 4) + rect(400, 300, 220, 14, '#8c93a6', 3, 4) + rect(400, 380, 220, 14, '#8c93a6', 3, 4)
b += rect(250, 90, 300, 150, '#2f5a3a', 10, 5)
b += f'<text x="400" y="145" text-anchor="middle" style="font:700 26px sans-serif;fill:#fffdf5">Holiday today</text><text x="400" y="190" text-anchor="middle" style="font:600 22px sans-serif;fill:#fffdf5">Heavy rain warning</text>'
b += T(400, 520, 'the school gate, with its notice board', 's')
put('sci.weather.forecasting.L3', 'spot.6', b + title('A notice at the school gate'))

# ---------- planks: new a to j, old 1 to 10 ----------
b = rect(0, 0, 800, 600, '#f4e9d0', 0, 0)
for row, (y, labels, col, nm) in enumerate(((120, 'abcdefghij', '#e8b872', 'new planks'), (340, [str(i) for i in range(1, 11)], '#a8794a', 'old planks, rebuilt'))):
    b += Tz(400, y - 14, nm, 26, 't')
    for i, l in enumerate(labels):
        x = 50 + i * 71
        b += rect(x, y, 64, 150, col, 6, 4) + line(x + 14, y + 20, x + 14, y + 60, 2, '#7a5a3a') + f'<text x="{x + 32}" y="{y + 105}" text-anchor="middle" style="font:700 30px sans-serif;fill:#1f2440">{l}</text>'
put('sci.what-is-real.consciousness.L4', 'setup.a1.2', b + title('Two rows of planks'))

# ---------- paper plate spinner, five sections blue to red ----------
b = rect(0, 0, 800, 600, WOOD, 0, 0) + circ(400, 310, 220, '#f4f0e6', 6) + circ(400, 310, 200, 'none', 3)
cols = ['#3a7fd0', '#4cc2b8', '#ffd84a', '#f2a516', '#e8403b']
for k, c in enumerate(cols):
    a0 = -math.pi / 2 + k * 2 * math.pi / 5; a1 = a0 + 2 * math.pi / 5; R = 192
    b += f'<path d="M400,310 L{400 + R * math.cos(a0):.1f},{310 + R * math.sin(a0):.1f} A{R},{R} 0 0 1 {400 + R * math.cos(a1):.1f},{310 + R * math.sin(a1):.1f}Z" fill="{c}" {sk(4)}/>'
b += f'<g transform="translate(400 310) rotate(-28)">' + poly([(-22, -12), (110, -12), (110, -28), (160, 0), (110, 28), (110, 12), (-22, 12)], PAPER, 4) + '</g>' + circ(400, 310, 9, '#8c93a6', 3)
put('sci.what-is-real.consciousness.L4', 'setup.ch1.0', b + title('A paper plate with an arrow'))

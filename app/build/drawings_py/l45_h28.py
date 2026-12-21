"""Code-drawn diagrams for Science units: measuring forces L4, food safety L4, engines and fridges L4, sorting living things L4.
python3 app/build/drawings_py/l45_h28.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WOOD, WHITE, DARK, RUST, PALE, DGREEN, PURP, TAN, SKIN = '#d9a35f', '#fffdf2', '#4a4a55', '#b5532a', '#efe6d0', '#3f7d35', '#8a4fb5', '#e8c88a', '#e8b98a'
U = ''
def put(key, body): out[f'{U}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dash(x1, y1, x2, y2, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def BIG(x, y, s, size=48, col=INK): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle" style="font-size:{size}px;fill:{col}">{s}</text>'
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)
def carrow(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - math.cos(a) * 22, y2 - math.sin(a) * 22
    return thin(x1, y1, hx, hy, col, w) + poly([(x2, y2), (hx - math.sin(a) * 14, hy + math.cos(a) * 14), (hx + math.sin(a) * 14, hy - math.cos(a) * 14)], col)
def ball(x, y, r, f): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" style="stroke-width:3"/>'
def fist(x, y, s=1, flip=False):
    b = el(0, 0, 26, 22, SKIN) + ''.join(thin(-12 + 12 * k, -18, -12 + 12 * k, -4, INK, 2.5) for k in range(3))
    return sc(b, x, y, s)
def bottle(x, y, s=1, f=BLUE):
    return sc(rect(-26, -20, 52, 110, f, 14) + rect(-12, -52, 24, 36, f, 5) + rect(-14, -64, 28, 14, RED, 3) + rect(-26, 20, 52, 30, WHITE, 4, 'style="stroke-width:2.5"'), x, y, s)
def pole(x, y1, y2): return rect(x - 12, y1, 24, y2 - y1, WOOD, 4)
def ground(y=500, f='#c9b78a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="140" fill="{f}"/>'
def table(x, y, w=300, lg=90): return rect(x, y, w, 22, WOOD, 4) + rect(x + 18, y + 22, 20, lg, WOOD, 3) + rect(x + w - 38, y + 22, 20, lg, WOOD, 3)
def tag(x, y, s, w=None, f=WHITE):
    w = w or 14 * len(s) + 24
    return rect(x - w / 2, y - 28, w, 40, f, 10) + T(x, y, s, 's')
def lbl(x, y, s, c='s'): return T(x, y, s, c)

# ============================ MEASURING FORCES ============================
U = 'sci.forces.measuring-forces.L4'

def ruler(x, y, cm, per=50, h=44, start=0):
    b = rect(x, y, cm * per, h, '#f6e08a', 4)
    for k in range(cm * 2 + 1):
        xx = x + k * per / 2
        b += thin(xx, y, xx, y + (22 if k % 2 == 0 else 13), INK, 2.5)
    for k in range(cm + 1): b += T(x + k * per, y + h + 24, str(start + k), 's')
    return b

# roots.0 bottle on a sagging line
def line_y(x, x0=130, x1=400, y0=230, y1=330): return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
b = pole(110, 160, 540) + pole(690, 160, 540)
b += f'<polyline class="o n" points="130,230 400,330 670,230"/>'
b += thin(400, 330, 400, 350, INK, 4) + bottle(400, 410, 0.9)
for (xs, xe) in ((385, 190), (415, 610)):
    ys, ye = line_y(xs if xs < 400 else 800 - xs) - 46, line_y(xe if xe < 400 else 800 - xe) - 46
    b += thin(xs, ys, xe, ye, '#fde58a', 22) + carrow(xs, ys, xe, ye, ORG, 8)
b += T(400, 120, 'the line is pulling hard', 't') + T(400, 580, 'pulls hidden inside the line', 's')
put('roots.0', b)

# term.0 hand pulls bag, 5 cm arrow, ruler
b = ground(470) + rect(160, 290, 130, 140, '#4aa3df', 14) + rect(180, 262, 90, 36, '#2f7fb8', 10) + rect(190, 350, 70, 40, '#f6c744', 6)
b += thin(290, 360, 560, 360, '#b5532a', 8) + fist(590, 360, 1.2)
b += carrow(290, 250, 540, 250, RED, 8) + T(415, 225, 'pull: 5 cm long', 't') + dash(290, 230, 290, 330) + dash(540, 230, 540, 330)
b += ruler(290, 490, 5, 50) + T(570, 513, 'cm', 's', 'start')
put('term.0', b)

# term.1 two hands pull rope
b = thin(130, 320, 670, 320, '#b5532a', 12) + rect(380, 300, 40, 40, RED, 6) + fist(110, 320, 1.4) + fist(690, 320, 1.4)
b += carrow(330, 220, 130, 220, BLUE, 9) + carrow(470, 220, 670, 220, ORG, 9) + T(230, 195, 'pull', 't') + T(570, 195, 'pull', 't')
b += T(400, 420, 'two pulls, opposite ways', 's')
put('term.1', b)

# term.2 cards
b = rect(70, 150, 290, 280, WHITE, 16) + BIG(215, 280, '5 N', 76) + BIG(215, 390, '?', 64, RED) + T(215, 470, 'which way?', 's')
b += rect(440, 150, 290, 280, WHITE, 16) + BIG(585, 270, '5 N', 76) + carrow(660, 370, 490, 370, RED, 10) + T(585, 470, 'size and direction', 's')
put('term.2', b)

# term.3 cart with arrows
def cart(x, y, s=1):
    return sc(rect(-90, -40, 180, 56, '#4aa3df', 8) + ball(-50, 28, 22, DARK) + ball(50, 28, 22, DARK) + dot(-50, 28, 6, GREY) + dot(50, 28, 6, GREY), x, y, s)
b = ground(470, '#d8c8a0') + cart(400, 400, 1.2) + carrow(480, 300, 740, 300, BLUE, 10) + carrow(320, 300, 160, 300, ORG, 10)
b += T(610, 270, 'big pull', 's') + T(240, 270, 'small pull', 's')
b += carrow(400, 520, 500, 520, RED, 10) + T(400, 572, 'what is left: the difference', 's')
put('term.3', b)

# term.4 book on table
b = table(230, 380, 340) + rect(310, 320, 180, 60, '#c0392b', 6) + rect(320, 330, 160, 14, WHITE, 3)
b += carrow(360, 330, 360, 440, ORG, 10) + carrow(440, 380, 440, 270, BLUE, 10)
b += T(250, 330, 'weight', 's', 'end') + T(480, 290, 'push up', 's', 'start') + T(400, 560, 'same length: they balance', 's')
put('term.4', b)

# term.5 taut rope
b = pole(110, 180, 520) + pole(690, 180, 520) + thin(122, 300, 678, 300, '#b5532a', 12)
b += carrow(260, 255, 150, 255, ORG, 8) + carrow(540, 255, 650, 255, ORG, 8) + T(400, 250, 'the rope pulls both poles', 's') + T(400, 560, 'taut rope', 's')
put('term.5', b)

# term.6 washing line between grills
def grill(x, y=130, w=120, h=330):
    b = rect(x, y, w, h, '#a9794a', 6) + rect(x + 12, y + 12, w - 24, h - 24, SKY, 4)
    for k in range(1, 4): b += thin(x + 12 + k * (w - 24) / 4, y + 12, x + 12 + k * (w - 24) / 4, y + h - 12, INK, 5)
    return b
b = grill(40) + grill(640) + '<path class="o n" d="M160,260 Q400,310 640,260"/>'
b += rect(280, 285, 40, 55, '#f4a6b8', 6) + rect(480, 285, 40, 55, '#f6c744', 6)
b += rect(160, 450, 480, 40, '#f6e08a', 6)
for k in range(11): b += thin(160 + k * 48, 450, 160 + k * 48, 450 + (28 if k % 5 == 0 else 16), INK, 2.5)
b += carrow(400, 510, 640, 510, INK, 3).replace('stroke-width="3"', 'stroke-width="3"') if False else ''
b += T(400, 540, '1 metre', 't') + T(400, 580, 'measuring the gap', 's')
put('term.6', b)

# term.7 line between chairs, ruler, 10 cm dip
def chair(x, flip=1):
    m = lambda xx, w: xx if flip > 0 else -xx - w
    return sc(rect(-8, -170, 16, 180, WOOD, 3).replace('x="-8"', f'x="{-8}"') + rect(-70 * flip if flip < 0 else -10, 0, 80, 18, WOOD, 3) if False else
              rect(-40, -10, 80, 20, WOOD, 3) + rect(m(-40, 14), -130, 14, 120, WOOD, 3) + rect(-36, 10, 12, 110, WOOD, 3) + rect(24, 10, 12, 110, WOOD, 3), x, 400)
b = ground(520) + sc(chair(0), 130, 0) + sc(chair(0, -1), 670, 0, 1, 0)
b += thin(104, 270, 696, 270, '#7a5a2a', 9) + '<path class="o n" d="M104,270 Q400,350 696,270" style="stroke:#c0392b"/>'
b += rect(386, 270, 28, 80, '#f6e08a', 3) + ''.join(thin(386, 270 + 8 * k, 386 + (16 if k % 5 == 0 else 9), 270 + 8 * k, INK, 2) for k in range(1, 10))
b += T(470, 330, '10 cm dip', 't', 'start') + T(400, 215, 'straight stick', 's')
put('term.7', b)

# term.8 ruler close-up
b = rect(40, 300, 720, 110, '#f6e08a', 6)
for k in range(0, 17):
    xx = 80 + k * 40; b += thin(xx, 300, xx, 300 + (70 if k % 10 == 0 else (46 if k % 5 == 0 else 32)), INK, 3)
b += T(80, 440, '6', 't') + T(480, 440, '7', 't')
b += carrow(380, 150, 380, 290, RED, 10) + BIG(380, 130, '?', 64, RED) + T(400, 520, 'between two small marks', 's')
put('term.8', b)

def number_line(vals, lo, hi, x0=70, x1=730, y=430, ticks=None):
    f = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = thin(x0 - 20, y, x1 + 20, y, INK, 5)
    for tv in ticks: b += thin(f(tv), y - 12, f(tv), y + 12, INK, 4) + T(f(tv), y + 46, f'{tv:.1f}', 's')
    placed = []
    for v in sorted(vals):
        lvl = 0
        while any(abs(f(v) - px) < 24 and l == lvl for px, l in placed): lvl += 1
        placed.append((f(v), lvl)); b += ball(f(v), y - 20 - lvl * 26, 12, BLUE)
    return b, f
vals = [4.92, 4.97, 5.0, 5.02, 5.04, 5.05, 5.08, 5.1, 5.13, 5.17]
b, f = number_line(vals, 4.7, 5.3, ticks=[4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3])
b += f'<path class="o n" d="M{f(4.92)-12},330 L{f(4.92)-12},310 L{f(5.17)+12},310 L{f(5.17)+12},330"/>' + T((f(4.92) + f(5.17)) / 2, 285, 'spread', 't')
put('term.9', b)

# expl.3 number line + typical value
b, f = number_line(vals, 4.7, 5.3, y=470, ticks=[4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3])
b += f'<path class="o n" d="M{f(4.92)-12},530 L{f(4.92)-12},548 L{f(5.17)+12},548 L{f(5.17)+12},530"/>' + T((f(4.92) + f(5.17)) / 2, 585, 'spread', 't')
b += carrow(f(5.05), 190, f(5.05), 390, RED, 10) + T(f(5.05), 165, 'typical value', 't')
put('expl.3', title('Ten readings of one length') + b)

# term.10 five cards
b = ''
for k in range(5):
    y = 270 if k != 2 else 190
    b += rect(70 + k * 140, y, 110, 150, '#f6c744' if k == 2 else WHITE, 12) + BIG(125 + k * 140, y + 95, str(k + 1), 56)
b += T(400, 470, 'put them in order', 's') + T(400, 520, 'the middle one is the typical value', 's')
put('term.10', b)

# term.11 kitchen scale
b = ground(480, '#d8c8a0') + rect(180, 360, 440, 120, '#c9ced8', 22) + el(400, 345, 150, 24, STEEL) + rect(300, 395, 200, 60, '#233044', 8) + BIG(400, 440, '3 g', 40, '#9be08a')
b += T(400, 240, 'empty tray', 't') + carrow(400, 255, 400, 320, RED, 6) + T(400, 560, 'it should say 0: that is an error', 's')
put('term.11', b)

def target(cx, cy, r, darts=()):
    b = ''.join(circ(cx, cy, r * k, c) for k, c in ((1, WHITE), (.75, BLUE), (.5, '#e8593b'), (.25, YEL)))
    for dx, dy in darts: b += circ(cx + dx, cy + dy, 7, '#2e8b3a') 
    return b
# term.12 middle ring
ring = [(70 * math.cos(a), 70 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]]
put('term.12', target(400, 300, 220, [(round(x), round(y)) for x, y in [(110 * math.cos(a), 110 * math.sin(a)) for a in [k * 2 * math.pi / 5 + .3 for k in range(5)]]]) + T(400, 580, 'darts spread around the middle ring', 's'))
put('term.13', target(400, 300, 220, [(120, 105), (135, 120), (110, 125), (138, 98), (122, 138)]) + T(400, 580, 'darts bunched in the outer ring', 's'))
# expl.4 three targets
b = ''
for cx, ds, lab in ((140, [(35, 5), (-40, 20), (10, -45), (-15, 40), (45, -30)], 'accurate only'), (400, [(60, 55), (70, 60), (55, 68), (68, 48), (62, 62)], 'precise only'), (660, [(4, 3), (-6, 5), (2, -7), (8, 6), (-3, -2)], 'both')):
    b += target(cx, 290, 110, ds) + T(cx, 450, lab, 't')
put('expl.4', title('Accurate or precise?') + b)

# graph
def graph(dotted=False):
    X = lambda n: 110 + n * 58; Y = lambda l: 520 - l * 24
    b = thin(110, 520, 110, 100, INK, 5) + thin(110, 520, 700, 520, INK, 5)
    for n in range(0, 11, 2): b += thin(X(n), 520, X(n), 532, INK, 3) + T(X(n), 560, str(n), 's')
    for l in range(0, 19, 4): b += thin(98, Y(l), 110, Y(l), INK, 3) + T(86, Y(l) + 7, str(l), 's', 'end')
    b += thin(X(0), Y(8), X(10), Y(16), '#e8593b', 5)
    for n in (2, 4, 6, 8): b += ball(X(n), Y(8 + .8 * n), 11, BLUE)
    b += T(405, 592, 'load (N)', 's') + f'<text class="s" transform="translate(30 300) rotate(-90)" text-anchor="middle">band length (cm)</text>'
    if dotted:
        b += dash(110, Y(14), X(7.5), Y(14), 4) + dash(X(7.5), Y(14), X(7.5), 520, 4) + ball(X(7.5), Y(14), 8, YEL)
        b += T(X(7.5) + 12, 505, '7.5 N', 't', 'start') 
    return b
put('term.14', graph())
put('term.15', graph(True))
put('expl.5', title('Reading a load from a length') + graph(True).replace(T(0, 0, ''), ''))

# term.16 needle on water
b = rect(60, 310, 680, 230, '#6fb8e8', 4) + '<path class="o" d="M60,310 L330,310 Q400,330 470,310 L740,310" fill="none"/>'
b += rect(310, 290, 180, 8, DARK, 4) + carrow(320, 312, 190, 306, RED, 6) + carrow(480, 312, 610, 306, RED, 6)
b += T(400, 230, 'a needle floats on the surface', 't') + T(400, 440, 'the surface pulls along itself', 's')
put('term.16', b)

# term.17 strain gauge
b = rect(60, 220, 60, 250, '#6b6b75', 4) + path('M120,300 Q380,300 640,350 L640,410 Q380,365 120,365 Z', STEEL)
b += rect(300, 288, 110, 36, YEL, 4).replace('<rect', '<rect transform="rotate(5 355 306)"') + '<polyline points="310,306 320,296 330,316 340,296 350,316 360,298 370,318 380,298 390,314 400,304" fill="none" stroke="#1f2440" stroke-width="3" transform="rotate(5 355 306)"/>'
b += thin(410, 312, 520, 270, INK, 3) + rect(520, 235, 70, 50, '#2e9a3a', 6) + T(555, 268, 'chip', 's')
b += carrow(630, 400, 630, 500, RED, 9) + T(630, 535, 'load', 's')
b += T(250, 215, 'foil gauge', 't') + T(400, 580, 'the block bends a little: the foil stretches', 's')
put('term.17', b)

# term.18 weighbridge
b = ground(470, '#d8c8a0') + rect(60, 440, 560, 30, '#6b6b75', 4) + rect(70, 470, 540, 30, STEEL, 2)
b += sc(rect(70, -70, 230, 100, '#e8593b', 6) + rect(-10, -30, 80, 60, '#4aa3df', 8) + rect(6, -20, 40, 26, SKY, 4) + rect(-10, 22, 310, 16, DARK, 4) + ball(30, 40, 26, DARK) + ball(190, 40, 26, DARK) + ball(262, 40, 26, DARK) + dot(30, 40, 8, GREY) + dot(190, 40, 8, GREY) + dot(262, 40, 8, GREY), 150, 374)
b += rect(640, 330, 120, 140, '#f6c744', 6) + rect(665, 360, 40, 50, SKY, 4) + poly([(630, 330), (700, 280), (770, 330)], '#b5532a')
b += T(340, 540, 'long steel platform', 's') + T(700, 520, 'office', 's') + T(340, 200, 'weighing a lorry', 't')
put('term.18', b)

# expl.0 school bag arrows
b = rect(330, 300, 140, 150, '#4aa3df', 16) + rect(350, 262, 100, 40, '#2f7fb8', 12) + rect(350, 360, 100, 40, '#f6c744', 6) + thin(400, 262, 400, 200, '#2f7fb8', 8) + fist(400, 180, 1.3)
b += carrow(285, 330, 285, 530, ORG, 10) + carrow(515, 330, 515, 130, BLUE, 10) + T(250, 440, 'weight', 's', 'end') + T(550, 440, 'hand', 's', 'start')
b += rect(600, 520, 50, 14, '#f6e08a', 3) + T(625, 568, '1 cm = 1 N', 's') 
put('expl.0', b)

# expl.1 tug of war
b = thin(120, 240, 680, 240, '#b5532a', 12) + rect(380, 222, 40, 36, RED, 6) + fist(100, 240, 1.4) + fist(700, 240, 1.4)
b += carrow(390, 150, 130, 150, BLUE, 10) + carrow(410, 150, 600, 150, ORG, 10) + T(250, 120, '400 N', 't') + T(510, 120, '350 N', 't')
b += carrow(400, 300, 330, 300, RED, 9) + T(400, 345, 'the difference: 50 N', 's')
b += table(250, 510, 300, 50) + rect(330, 465, 140, 45, '#c0392b', 5) + carrow(370, 440, 370, 505, ORG, 7) + carrow(430, 510, 430, 445, BLUE, 7) + T(570, 500, 'equal: no change', 's', 'start')
put('expl.1', b)

# expl.2 three sags
b = pole(100, 70, 570) + pole(700, 70, 570)
for y0, sag, L, lab in ((130, 90, 60, 'deep curve'), (350, 45, 110, 'less curve'), (520, 12, 190, 'almost flat')):
    b += f'<polyline class="o n" points="112,{y0} 400,{y0 + sag} 688,{y0}"/>' + thin(400, y0 + sag, 400, y0 + sag + 10, INK, 3) + bottle(400, y0 + sag + 29, .3)
    a = math.atan2(sag, 288); b += carrow(112, y0, 112 + L * math.cos(a) , y0 + L * math.sin(a), RED, 7) + carrow(688, y0, 688 - L * math.cos(a), y0 + L * math.sin(a), RED, 7)
    b += T(400, y0 - 14, lab, 's')
put('expl.2', b)

# expl.6 gauge
def gauge(x, y, reading):
    b = rect(x - 22, y, 44, 120, WHITE, 8) + ''.join(thin(x - 22, y + 20 + 16 * k, x - 8, y + 20 + 16 * k, INK, 2.5) for k in range(5)) + rect(x - 6, y + 40, 12, 10, RED, 2)
    return b + thin(x, y - 22, x, y, INK, 5) + tag(x + 110, y + 70, reading)
b = rect(60, 70, 280, 18, '#6b6b75', 4) + gauge(200, 110, '5 N') + thin(200, 230, 200, 260, INK, 3) + bottle(200, 330, 1) + T(200, 520, 'hanging still', 't')
b += ball(580, 80, 12, '#6b6b75') + thin(580, 80, 580, 100, INK, 4) + gauge(580, 110, 'about 10 N') + thin(580, 230, 580, 260, INK, 3) + bottle(580, 330, 1)
b += '<path d="M440,400 Q580,500 720,400" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="9 8"/>' + carrow(640, 470, 700, 435, RED, 7) + T(580, 520, 'swinging past the bottom', 't')
put('expl.6', b.replace('x="700"', 'x="700"'))

# expl.9 solar sail
b = rect(0, 0, 800, 600, '#1f2440', 0)
for (sx, sy) in ((60, 70), (300, 40), (560, 90), (720, 200), (90, 520), (400, 560), (700, 500), (250, 150)): b += dot(sx, sy, 3, '#fff6e0')
b += path('M520,430 Q600,460 770,500 L770,540 Q620,500 520,470 Z', '#cfe8f5') + ball(500, 450, 18, '#cfe8f5')
b += ''.join(thin(40, 300, 40 + 180, 300 + dy, '#f6c744', 4) for dy in (-70, -35, 0, 35, 70)) + ball(40, 300, 50, YEL)
b += poly([(330, 200), (470, 240), (470, 400), (330, 360)], '#d6e4f0') + thin(330, 200, 470, 240, WHITE, 4) + thin(336, 220, 440, 330, WHITE, 3)
b += carrow(540, 320, 700, 320, ORG, 10)
b += T(400, 520, 'sunlight pushes a little', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(620, 290, 'tiny push', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(400, 150, 'thin shiny sail', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put('expl.9', b)

# expl.10 magnet and Earth
b = circ(400, 960, 440, '#4aa3df') + path('M150,640 Q300,600 400,615 Q520,600 660,650 Q560,560 400,530 Q250,545 150,640Z', '#7ab648', None, None)
b += rect(300, 90, 200, 50, '#c0392b', 8) + rect(300, 90, 100, 50, '#4a6fb5', 8) + rect(400, 90, 100, 50, '#c0392b', 8)
b += rect(375, 142, 50, 14, STEEL, 7) + rect(381, 157, 38, 12, STEEL, 6)
b += carrow(560, 250, 560, 150, BLUE, 8) + T(580, 205, 'magnet pulls up', 's', 'start')
b += carrow(240, 150, 240, 250, ORG, 7) + T(215, 190, 'gravity of the', 's', 'end') + T(215, 215, 'whole Earth', 's', 'end')
b += T(400, 400, 'huge Earth, tiny magnet', 't')
put('expl.10', b)

# expl.12 scatter vs fuzzy
b = T(200, 120, 'measuring', 't') + thin(40, 340, 360, 340, INK, 5) + thin(184, 324, 216, 356, RED, 8) + thin(216, 324, 184, 356, RED, 8)
vals2 = [-85, -62, -44, -30, -14, 6, 20, 38, 58, 90]
for k, dx in enumerate(vals2): b += ball(200 + dx, 300 - (k % 2) * 28, 10, BLUE)
b += T(200, 400, 'cross: the true length', 's') + T(200, 430, 'readings scatter around it', 's')
b += T(600, 120, 'tiny particle', 't') + '<defs><radialGradient id="fz"><stop offset="0" stop-color="#4aa3df" stop-opacity=".95"/><stop offset="1" stop-color="#4aa3df" stop-opacity="0"/></radialGradient></defs>' + f'<circle cx="600" cy="320" r="130" fill="url(#fz)"/>' + dot(600, 320, 7, INK)
b += T(600, 500, 'no sharp edge at all', 's')
put('expl.12', b)

# ============================ FOOD SAFETY ============================
U = 'sci.food.food-safety.L4'
MILK, MOULD, SPORE = '#fdfaf0', '#9aa88a', '#7a5a3a'
def glass(x, y, fill=MILK, foam=0, s=1):
    b = path('M-34,-60 L34,-60 L28,60 Q0,70 -28,60 Z', fill) + rect(-30, -60, 60, 10, WHITE, 3, 'style="stroke-width:2.5"')
    if foam:
        for dx, dy, r in ((-30, -72, 18), (-8, -86, 22), (18, -76, 20), (36, -62, 14), (-40, -50, 12)): b += ball(dx, dy, r, WHITE)
    return sc(b, x, y, s)
def warn(x, y, s=1): return sc(poly([(0, -34), (34, 26), (-34, 26)], YEL) + BIG(0, 18, '!', 36), x, y, s)
def skull(x, y, s=1):
    b = thin(-34, 30, 34, 52, WHITE, 9) + thin(34, 30, -34, 52, WHITE, 9) + thin(-34, 30, 34, 52, INK, 2) + thin(34, 30, -34, 52, INK, 2)
    b += circ(0, 0, 30, WHITE) + rect(-16, 22, 32, 20, WHITE, 4) + el(-11, -2, 8, 10, INK) + el(11, -2, 8, 10, INK) + poly([(0, 8), (-4, 16), (4, 16)], INK)
    b += ''.join(thin(-8 + 8 * k, 28, -8 + 8 * k, 40, INK, 2) for k in range(3))
    return sc(b, x, y, s)
def plate(x, y, s=1): return sc(el(0, 0, 130, 40, WHITE) + el(0, -4, 95, 26, '#eceae0'), x, y, s)
def rice_heap(x, y, s=1):
    b = path('M-80,0 Q-60,-70 0,-75 Q60,-70 80,0 Z', '#fffdf0')
    for dx, dy in ((-40, -20), (-10, -45), (20, -25), (45, -12), (-5, -12), (30, -50), (-55, -5)): b += el(dx, dy, 7, 3, '#e6dfc8', 30 * (1 if dx > 0 else -1))
    return sc(b, x, y, s)
def microbe(x, y, rot=0, s=1, col=GREEN): return sc(rect(-16, -6, 32, 12, col, 6, 'style="stroke-width:2.5"') , x, y, s, rot)
def brinjal(x, y, s=1, rot=0): return sc(path('M-60,10 Q-70,-40 -10,-40 Q50,-40 70,30 Q40,50 -10,40 Q-50,36 -60,10Z', PURP) + path('M-62,-10 Q-80,-30 -60,-45 Q-50,-30 -44,-30Z', '#5a9a3a'), x, y, s, rot)
def pot(x, y, s=1, fill='#6b6b75', content='#f2c14a'):
    return sc(rect(-70, -10, 140, 90, fill, 12) + el(0, -10, 70, 14, content) + rect(-90, 10, 24, 12, fill, 4) + rect(66, 10, 24, 12, fill, 4), x, y, s)

# intro four glasses
b = rect(70, 150, 140, 270, '#e5eef5', 10) + thin(70, 280, 210, 280, INK, 3) + rect(190, 200, 8, 40, STEEL, 3)
b += glass(140, 340) + glass(330, 340) + el(535, 410, 78, 24, BLUE) + glass(535, 345) + glass(535, 345, MILK, 1).replace('<g', '<g', 1) if False else ''
b = rect(60, 150, 160, 270, '#e5eef5', 10) + thin(60, 290, 220, 290, INK, 3) + rect(200, 190, 8, 40, STEEL, 3) + glass(140, 350)
b += rect(260, 410, 130, 14, WOOD, 4) + glass(325, 350)
b += el(515, 420, 80, 26, BLUE) + glass(515, 355, MILK, 1)
b += glass(630, 350) + rect(575, 410, 110, 12, '#c9ced8', 4) + rect(700, 384, 70, 26, DARK, 6) + rect(766, 392, 28, 9, DARK, 3) + rect(690, 410, 100, 16, GREY, 4) + sc(path('M0,0 Q14,-18 0,-34 Q-14,-18 0,0Z', '#f28c28'), 718, 460, .9) + sc(path('M0,0 Q14,-18 0,-34 Q-14,-18 0,0Z', '#f28c28'), 752, 460, .9)
b += ''.join(path(f'M{680 + 20 * k},320 q8,-20 0,-40 q-8,-20 0,-40', 'none', 3, '#e0a312').replace('class="o"', 'class="o"') for k in range(0)) 
b += T(140, 470, 'fridge', 's') + T(325, 470, 'counter', 's') + T(515, 470, 'warm water', 's') + T(690, 520, 'beside a pan', 's')
b += T(515, 120, 'foam!', 't')
put('intro', title('Same glass, four places') + b)

# term.0
b = plate(220, 430) + rice_heap(220, 420) + ball(290, 415, 10, GREY) + warn(150, 200) 
b += brinjal(560, 370, 1.2, -10) + ''.join(dot(470 + 24 * k, 250 + 14 * (k % 2), 5, '#7fb8d8') for k in range(6)) + warn(560, 200)
b += pot(400, 470, .0001)
b = plate(160, 440) + rice_heap(160, 430) + ball(240, 420, 9, GREY) + warn(160, 190) + T(160, 520, 'a small stone', 's')
b += brinjal(400, 380, 1.1, -10) + ''.join(dot(310 + 22 * k, 285 + 12 * (k % 2), 5, '#7fb8d8') for k in range(7)) + warn(400, 190) + T(400, 520, 'spray on skin', 's')
b += pot(640, 400, 1.0) + ''.join(dot(600 + 20 * k, 330 + 8 * (k % 2), 7, MOULD) for k in range(3)) + warn(640, 190) + T(640, 520, 'old dal', 's')
put('term.0', b)

# term.1 bacteria zoom
b = circ(400, 300, 220, '#f4f9ee') + circ(400, 300, 205, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:6 8"')
import random
rnd = random.Random(4)
for k in range(11):
    x, y = 400 + 125 * math.cos(k * 2.4), 300 + 125 * math.sin(k * 2.4) * (0.95 if k % 2 else 0.6)
    b += microbe(x, y, rnd.randint(0, 170), 1.6, '#8fc96a')
b += carrow(660, 160, 520, 235, RED, 6) + T(660, 135, 'pathogen', 't') + T(400, 585, 'microbes seen under a microscope', 's')
put('term.1', b)

# term.2 groundnuts with mould and skull
def nut(x, y, rot=0, mouldy=False):
    b = path('M-46,0 Q-48,-26 -20,-26 Q-4,-26 -2,-10 Q0,-6 2,-10 Q4,-26 20,-26 Q48,-26 46,0 Q48,26 20,26 Q4,26 2,10 Q0,6 -2,10 Q-4,26 -20,26 Q-48,26 -46,0Z', '#d9b27a') + thin(-22, -6, -8, -6, '#a9794a', 2) + thin(10, 6, 26, 6, '#a9794a', 2)
    if mouldy: b += ''.join(dot(-28 + 14 * k, -8 + 10 * (k % 2), 7, MOULD) + dot(-22 + 14 * k, 8 - 14 * (k % 2), 5, '#7c8c6a') for k in range(5))
    return sc(b, x, y, 1.2, rot)
b = ''
for k, (x, y, r, m) in enumerate(((130, 330, 10, False), (250, 280, -20, True), (370, 340, 15, False), (190, 430, -5, True), (320, 450, 25, True), (440, 420, 5, False))): b += nut(x, y, r, m)
b += skull(600, 330, 1.7) + T(600, 470, 'mouldy ones are poison', 's') + T(260, 530, 'grey-green dust on some', 's')
put('term.2', b)

# term.7 thermometer
Yt = lambda t: 500 - 3.6 * t
b = rect(380, 90, 44, 430, WHITE, 22) + circ(402, 540, 38, RED) + rect(396, Yt(100), 12, 540 - Yt(100), RED, 6)
b += rect(440, Yt(60), 30, Yt(5) - Yt(60), RED, 4) + T(500, Yt(5) + 8, '5°C', 't', 'start') + T(500, Yt(60) + 8, '60°C', 't', 'start')
b += T(600, (Yt(5) + Yt(60)) / 2 + 8, 'danger zone', 't')
flame = path('M0,-40 Q26,-10 18,14 Q10,30 0,30 Q-18,30 -22,10 Q-22,-8 -8,-20 Q-6,-8 4,-4 Q-2,-24 0,-40Z', '#f28c28') + path('M0,-6 Q12,8 6,20 Q0,26 -8,20 Q-10,8 0,-6Z', YEL)
b += sc(flame, 200, 150, 1.6) + T(200, 240, 'hot: most microbes die', 's')
snow = ''.join(thin(0, 0, 40 * math.cos(a), 40 * math.sin(a), '#2f7fb8', 5) for a in [k * math.pi / 3 for k in range(6)]) + ''.join(thin(26 * math.cos(a), 26 * math.sin(a), 26 * math.cos(a) + 10 * math.cos(a + 2), 26 * math.sin(a) + 10 * math.sin(a + 2), '#2f7fb8', 4) + thin(26 * math.cos(a), 26 * math.sin(a), 26 * math.cos(a) + 10 * math.cos(a - 2), 26 * math.sin(a) + 10 * math.sin(a - 2), '#2f7fb8', 4) for a in [k * math.pi / 3 for k in range(6)])
b += sc(snow, 200, 500, 1.2) + T(200, 575, 'cold: microbes slow down', 's')
put('term.7', b)

# term.8 knife, fish, cucumber
fishb = path('M0,0 C30,-34 90,-34 120,0 C90,34 30,34 0,0Z', '#f4a6b8') + poly([(120, 0), (156, -26), (156, 26)], '#f4a6b8') + dot(28, -5, 4) + thin(48, -22, 52, 22, '#d9778f', 3)
b = rect(40, 380, 720, 70, WOOD, 10) + sc(fishb, 60, 345, 1.0)
for x in (570, 640, 710): b += circ(x, 350, 30, '#7ab648') + circ(x, 350, 21, '#d9efb0') + ''.join(dot(x + dx, 350 + dy, 3, '#9aa86a') for dx, dy in ((0, -8), (8, 5), (-8, 5)))
b += rect(290, 330, 110, 28, DARK, 8) + poly([(400, 330), (540, 352), (400, 358)], STEEL)
b += ''.join(dot(250 + 40 * k, 372, 6, GREEN) for k in range(8)) + carrow(230, 270, 540, 270, GREEN, 5)
b += T(400, 190, 'microbes travel on the knife', 't') + T(140, 510, 'raw fish', 's') + T(640, 510, 'cucumber, ready to eat', 's')
put('term.8', b)
# term.9 membrane
b = rect(130, 160, 540, 300, '#d4ecfa', 12) + rect(400, 160, 270, 300, '#7fb8e0', 12, 'style="stroke:none"') + rect(130, 160, 540, 300, 'none', 12)
b += f'<line x1="400" y1="160" x2="400" y2="460" stroke="#1f2440" stroke-width="5" stroke-dasharray="10 6"/>'
for k, (x, y) in enumerate(((450, 230), (520, 300), (590, 240), (480, 380), (600, 390), (560, 340), (640, 310), (430, 310))): b += ball(x, y, 9, WHITE)
for k, (x, y) in enumerate(((190, 230), (260, 300), (330, 240), (220, 390), (310, 380))): b += ball(x, y, 5, '#2f7fb8')
b += carrow(300, 330, 470, 330, ORG, 8) + carrow(280, 270, 440, 270, ORG, 8)
b += T(265, 495, 'fresh water', 's') + T(535, 495, 'salty water', 's') + T(400, 120, 'water moves towards the salt', 't') + T(400, 545, 'thin skin lets water through, not salt', 's')
put('term.9', b)

# term.10 pickle and jam
def jar(x, y, fill, lid, s=1):
    return sc(rect(-60, -80, 120, 150, fill, 22, 'fill-opacity=".85"') + rect(-66, -104, 132, 30, lid, 8), x, y, s)
spoon = lambda x, y, heap: sc(el(0, 0, 38, 20, STEEL) + thin(30, -8, 110, -50, '#b9bcc6', 10) + path('M-26,-4 Q0,-40 26,-4Z', heap), x, y)
b = ground(500, '#d8c8a0') + jar(190, 380, '#b8d86a', '#c0392b') + ''.join(el(170 + 12 * (k % 2) + 6 * k, 350 + 28 * (k % 3), 36, 12, '#5a9a3a', 12) for k in range(3)) + spoon(180, 175, WHITE) + T(190, 560, 'pickle and salt', 's')
b += jar(610, 380, '#c0392b', '#f6c744') + ''.join(ball(580 + 20 * (k % 3), 360 + 26 * (k // 3), 9, '#8f2a1f') for k in range(6)) + spoon(600, 175, '#fffdf2') + T(610, 560, 'jam and sugar', 's')
put('term.10', b)

# term.11 biscuit packet and soft biscuit
b = ground(480, '#d8c8a0') + rect(100, 120, 260, 350, '#4aa3df', 16) + rect(120, 150, 220, 90, YEL, 10) + BIG(230, 210, 'Biscuits', 34) + circ(230, 330, 50, '#d9a35f') + ''.join(dot(215 + 15 * k, 320 + 14 * (k % 2), 4, '#a9794a') for k in range(3))
b += rect(130, 410, 200, 36, WHITE, 6) + T(230, 436, 'BEST BEFORE 08/27', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += circ(580, 400, 70, '#d9a35f') + circ(580, 400, 55, '#e8c07a') + ''.join(dot(560 + 18 * k, 385 + 14 * (k % 2), 4, '#a9794a') for k in range(3)) + path('M530,430 Q580,470 630,430', 'none', 3, '#a9794a')
b += T(580, 520, 'soft: it took in water', 's') + T(230, 520, 'sealed packet', 's')
put('term.11', b)

# term.12 paneer packet and crossed date
b = ground(490, '#d8c8a0') + rect(80, 150, 270, 320, '#fffdf2', 14) + rect(100, 170, 230, 80, '#9ad06a', 10) + BIG(215, 230, 'Paneer', 38) + rect(110, 300, 210, 90, '#fff1c9', 10) + BIG(215, 340, 'USE BY', 28) + BIG(215, 378, '12 JUN', 34)
b += rect(450, 230, 250, 130, WHITE, 16) + BIG(575, 315, '12 JUN', 52) + thin(470, 245, 680, 345, RED, 12) + thin(680, 245, 470, 345, RED, 12)
b += T(575, 410, 'date has passed', 's') + T(575, 440, 'so do not use it', 's')
put('term.12', b)

# term.13 milk with powder
b = ground(520, '#d8c8a0') + glass(330, 400, MILK, 0, 2.2) + sc(el(0, 0, 38, 20, STEEL) + thin(30, -8, 150, -60, '#b9bcc6', 12) + path('M-26,-4 Q0,-40 26,-4Z', WHITE), 480, 190, 1.4)
b += ''.join(dot(500 + 14 * k, 250 + 22 * k, 4, WHITE) for k in range(3))
b += T(560, 330, 'white powder', 't', 'start') + T(400, 580, 'what is in the milk?', 's')
put('term.13', b)

# term.14 allergen label
b = rect(160, 70, 480, 470, '#f6c744', 18) + rect(190, 100, 420, 90, WHITE, 12) + BIG(400, 165, 'Namkeen mix', 40) + ''.join(el(250 + 60 * k, 250, 22, 14, '#d9b27a') for k in range(6)) + ''.join(el(250 + 60 * k, 300, 22, 14, '#e8c88a', 20) for k in range(6))
b += rect(200, 360, 400, 140, WHITE, 8, 'style="stroke-width:5;stroke:#e8593b"') + BIG(400, 410, 'CONTAINS:', 30, RED) + BIG(400, 450, 'groundnuts', 34) + BIG(400, 487, 'and wheat', 34)
put('term.14', b)

# term.15 potato slice
b = el(400, 300, 230, 180, '#d9a35f') + el(400, 300, 205, 155, '#f4e8bc')
for k, (dx, dy) in enumerate(((-100, -50), (-30, 20), (60, -70), (90, 40), (-120, 60), (10, -20), (-60, -100), (120, -10), (30, 90), (-30, 100))): b += ball(400 + dx, 300 + dy, 11, WHITE)
b += T(400, 540, 'small round spots on a potato slice', 's')
put('term.15', b)

# term.17 small pile vs large pile
def pile(x, y, n, rr=8, spread=40):
    b = ''
    for k in range(n):
        a = k * 2.4; rad = spread * math.sqrt(k / max(n, 1))
        b += ball(x + rad * math.cos(a), y + rad * math.sin(a) * .55, rr, '#8fc96a')
    return b
smile = lambda x, y: circ(x, y, 44, '#f6d65a') + dot(x - 15, y - 8, 4.5) + dot(x + 15, y - 8, 4.5) + f'<path d="M{x-18},{y+10} Q{x},{y+30} {x+18},{y+10}" fill="none" stroke="#1f2440" stroke-width="4" stroke-linecap="round"/>'
sick = lambda x, y: circ(x, y, 44, '#b7d27a') + dot(x - 15, y - 8, 4.5) + dot(x + 15, y - 8, 4.5) + f'<path d="M{x-18},{y+24} Q{x},{y+6} {x+18},{y+24}" fill="none" stroke="#1f2440" stroke-width="4" stroke-linecap="round"/>'
b = ground(470, '#d8c8a0') + pile(200, 420, 10, 7, 44) + smile(200, 190) + pile(580, 410, 150, 7, 150) + sick(580, 190)
b += T(200, 540, 'a few microbes', 's') + T(580, 540, 'a lot of microbes', 's') + T(400, 110, 'the dose matters', 't')
put('term.17', b)

# expl.0 three plates
def plate3(x, y): return sc(el(0, 0, 118, 36, WHITE) + el(0, -3, 86, 22, '#eceae0'), x, y)
b = plate3(135, 420) + rice_heap(135, 412, .85) + ''.join(microbe(90 + 22 * k, 440 - 28 * (k % 3) - 90 * (k % 2), 20 * k, .9) for k in range(5)) + T(135, 510, 'microbes', 's')
b += plate3(400, 420) + sc(el(0, 0, 50, 36, '#9ac86a') + el(-8, -6, 20, 12, '#b9dc8a'), 400, 395) + skull(400, 270, 1.1) + T(400, 510, 'green potato: poison', 's')
b += plate3(665, 420) + sc(rice_heap(0, 0, .85), 665, 412) + ball(700, 405, 13, GREY) + T(665, 510, 'a stone', 's')
put('expl.0', title('Three kinds of unsafe food') + b)

# expl.2 spore in rice
b = pot(280, 330, 1.7, '#6b6b75', '#fffdf0') + sc(el(0, 0, 40, 28, SPORE) + el(0, 0, 28, 18, '#a9794a'), 280, 345, 1.0)
b += T(280, 530, 'spore: tough, sleeping', 's') + circ(280, 345, 58, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:6 6"')
b += rect(560, 120, 44, 330, WHITE, 22) + circ(582, 470, 38, RED) + rect(576, 180, 12, 290, RED, 6) + T(640, 190, '100°C', 't', 'start') + T(600, 530, 'boiling', 's') + T(280, 90, 'rice, boiled', 't')
b += ''.join(path(f'M{230 + 40 * k},250 q10,-20 0,-40 q-10,-20 0,-40', 'none', 3, '#9aa2b0').replace('class="o"', 'class="o n"') for k in range(3))
put('expl.2', b)

# expl.3 thermometer bands
Y2 = lambda t: 470 - (t + 20) * 3.2
b = rect(90, Y2(120), 36, Y2(-20) - Y2(120) + 20, WHITE, 18) + circ(108, 520, 34, RED) + rect(102, Y2(100), 12, 520 - Y2(100), RED, 6)
zones = ((-20, 0, '#4aa3df', 'freezer'), (0, 5, '#9ad0f0', 'fridge 0 to 5°'), (5, 60, '#e8593b', 'danger zone'), (60, 100, '#f28c28', 'hot holding'), (100, 120, '#f6c744', 'boiling'))
for lo, hi, col, name in zones:
    b += rect(170, Y2(hi), 56, Y2(lo) - Y2(hi), col, 4) + T(250, (Y2(hi) + Y2(lo)) / 2 + 8, name, 't', 'start')
for t in (-20, 5, 60, 100): b += thin(150, Y2(t), 170, Y2(t), INK, 3) + T(140, Y2(t) + 7, f'{t}°', 's', 'end')
put('expl.3', b)

# food leftovers
def packet(x, y, w, h, col, name, s=1):
    return sc(rect(-w / 2, -h / 2, w, h, col, 14) + rect(-w / 2 + 14, -h / 2 + 16, w - 28, 56, YEL, 8) + BIG(0, -h / 2 + 56, name, 28), x, y, s)
# expl.5 soap
b = el(220, 310, 85, 60, '#f6e08a') + ''.join(microbe(190 + 30 * k, 300 + 12 * (k % 2), 25 * k, 1.0) for k in range(3))
for k in range(8):
    a = k * math.pi / 4; cx, cy = 220 + 150 * math.cos(a), 310 + 118 * math.sin(a)
    b += thin(220 + 95 * math.cos(a), 310 + 75 * math.sin(a), cx, cy, ORG, 6) + circ(cx, cy, 15, BLUE)
b += T(220, 500, 'oil with microbes, lifted off', 's')
b += circ(610, 190, 45, BLUE) + f'<path class="o n" d="M610,235 q-25,30 0,55 q25,30 0,55 q-25,30 0,55" style="stroke:#f28c28;stroke-width:9"/>'
b += T(610, 120, 'one soap molecule', 's') + T(540, 195, 'loves water', 's', 'end') + T(650, 345, 'loves oil', 's', 'start')
put('expl.5', b)

# expl.6 cell in salt, cucumber
b = rect(40, 140, 360, 330, '#9ccbe8', 14) + ''.join(ball(70 + (k * 67) % 300, 170 + (k * 91) % 270, 7, WHITE) for k in range(14))
b += path('M130,300 Q150,230 220,235 Q300,235 305,305 Q300,380 215,385 Q140,380 130,300Z', '#c9ecb8') + circ(215, 310, 24, '#4aa3df')
b += ''.join(carrow(215 + 55 * math.cos(a), 310 + 50 * math.sin(a), 215 + 110 * math.cos(a), 310 + 100 * math.sin(a), ORG, 5) for a in (-2.6, -1.57, -0.5, 0.5, 1.57, 2.6) if False)
b += carrow(150, 260, 80, 215, ORG, 6) + carrow(280, 255, 360, 210, ORG, 6) + carrow(215, 400, 215, 450, ORG, 6) if False else carrow(165, 250, 100, 205, ORG, 6) + carrow(265, 250, 335, 205, ORG, 6) + carrow(215, 395, 215, 450, ORG, 6)
b += T(220, 110, 'cell in salty water', 't') + T(220, 510, 'water leaves, the cell shrinks', 's')
b += circ(600, 300, 120, '#7ab648') + circ(600, 300, 98, '#d9efb0') + ''.join(dot(600 + 50 * math.cos(k * 1.3), 300 + 50 * math.sin(k * 1.3), 4, '#9aa86a') for k in range(5))
b += ''.join(path(f'M{540 + 40 * k},{330 + 150 + 10 * (k % 2)} q-10,-14 0,-28 q10,14 0,28', '#7fb8e0') for k in range(0))
for k, x in enumerate((540, 600, 660)): b += f'<path class="o" d="M{x},{450+10*(k%2)} q-14,-20 0,-36 q14,16 0,36Z" fill="#7fb8e0"/>'
b += T(600, 110, 'salted cucumber', 't') + T(600, 510, 'drops come out', 's')
put('expl.6', b)

# expl.7 labelled packet
b = rect(250, 100, 300, 400, '#4aa3df', 16) + rect(270, 120, 260, 80, YEL, 10) + BIG(400, 175, 'Biscuits', 34)
b += rect(280, 215, 34, 34, WHITE, 3) + circ(297, 232, 10, '#2e9a3a') + rect(330, 222, 190, 22, WHITE, 4)
b += ''.join(thin(285, 275 + 14 * k, 520 - 30 * (k % 3), 275 + 14 * k, WHITE, 5) for k in range(4))
b += rect(280, 340, 240, 70, WHITE, 4) + ''.join(thin(280, 340 + 17 * k, 520, 340 + 17 * k, INK, 1.5) for k in range(1, 4)) + thin(400, 340, 400, 410, INK, 1.5)
b += rect(280, 425, 100, 24, '#fff1c9', 4) + rect(400, 425, 120, 24, WHITE, 4) + T(340, 443, 'BEST BEFORE', 's').replace('class="s"', 'class="s" style="font-size:12px"') 
for (lx, ly, tx, ty, label, anc) in ((235, 160, 296, 232, 'green dot: veg', 'end'), (235, 290, 300, 290, 'ingredients', 'end'), (235, 437, 285, 437, 'date', 'end'), (610, 380, 520, 375, 'nutrition table', 'start'), (610, 437, 520, 437, 'licence number', 'start')):
    b += thin(lx + (4 if anc == 'end' else -4), ly, tx, ty, INK, 3) + T(lx, ly + 6, label, 's', anc)
put('expl.7', b)

# expl.9 gut garden
b = f'<path class="o" d="M60,340 Q60,180 200,180 L520,180 Q620,180 620,260 Q620,330 520,330 L260,330 Q180,330 180,380 Q180,440 270,440 L560,440" fill="none" style="stroke-width:90;stroke:#f4a6b8"/>'
b = path('M60,340 Q60,200 200,200 L520,200 Q600,200 600,262 Q600,320 520,320 L260,320 Q200,320 200,375 Q200,430 270,430 L520,430', 'none', 80, INK) + path('M60,340 Q60,200 200,200 L520,200 Q600,200 600,262 Q600,320 520,320 L260,320 Q200,320 200,375 Q200,430 270,430 L520,430', 'none', 66, '#f4a6b8')
b = b.replace('class="o"', 'class="o n"') 
cols = ['#7ab648', '#f6c744', '#4aa3df', '#f28c28', '#8a4fb5']
pts = [(100, 250), (150, 215), (250, 205), (330, 215), (410, 205), (490, 215), (560, 240), (540, 290), (450, 315), (340, 312), (250, 320), (210, 380), (280, 425), (360, 430), (440, 425), (110, 300)]
for k, (x, y) in enumerate(pts): b += microbe(x, y, (k * 47) % 180, 1.0, cols[k % 5])
b += circ(690, 470, 70, 'none') if False else ''
b += path('M600,470 Q620,540 700,540 Q780,540 790,470 Z', WHITE) + ''.join(el(640 + 40 * k, 468, 22, 10, '#5a9a3a', 15 * k) for k in range(3))
b += f'<rect x="{700-18}" y="{455}" width="36" height="14" rx="7" fill="#8fc96a" stroke="#e8593b" stroke-width="5" transform="rotate(-20 700 462)"/>'
b += T(330, 140, 'a gut full of friendly bacteria', 't') + T(640, 585, 'one harmful one in a salad', 's') + T(300, 510, 'many kinds, many jobs', 's')
put('expl.9', b)

# expl.11 two packets on a shelf
b = rect(40, 440, 720, 24, WOOD, 6) + packet(230, 280, 220, 290, '#4aa3df', 'Biscuits') + rect(150, 380, 160, 34, WHITE, 5) + T(230, 405, 'BEST BEFORE', 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += circ(340, 150, 34, '#2e9a3a') + thin(324, 150, 336, 163, WHITE, 7) + thin(336, 163, 358, 135, WHITE, 7)
b += packet(580, 280, 220, 290, '#9ad06a', 'Paneer') + rect(500, 380, 160, 34, WHITE, 5) + T(580, 405, 'USE BY', 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += circ(690, 150, 38, WHITE) + thin(690, 150, 690, 126, INK, 5) + thin(690, 150, 708, 160, INK, 5) + T(230, 500, 'dry: keeps for months', 's') + T(580, 500, 'fresh: use soon', 's')
put('expl.11', b)

# ============================ ENGINES AND FRIDGES ============================
U = 'sci.energy.engines-and-fridges.L4'
HOT, COLD = '#e8593b', '#4aa3df'
def cyl(x, y, piston, flame=None, spark=False, dots='sparse', w=90, h=170, burst=False):
    """closed top, piston moves down; piston = 0 (near top, small gas space) .. 1 (near bottom, big gas space)."""
    top, bot = -h / 2, h / 2
    py = top + 14 + piston * (h - 70)
    b = rect(-w / 2, top, w, h, '#e6edf2', 6) + thin(0, py + 22, 0, bot + 34, INK, 8) + rect(-w / 2 + 6, py, w - 12, 22, STEEL, 4)
    gy0, gy1 = top + 12, py - 8
    col = '#e8593b' if flame else '#4aa3df'
    cols = max(2, int((w - 20) // 24)); rows = max(1, int((gy1 - gy0) // 22))
    n = cols * rows if dots == 'dense' else max(4, (cols * rows) // 2)
    for k in range(n):
        r, c = divmod(k, cols)
        gx = -w / 2 + 16 + c * (w - 32) / max(cols - 1, 1) + (7 if r % 2 else 0) * (1 if dots == 'dense' else 0) + (13 * (k % 3) - 13 if dots != 'dense' else 0)
        gy = gy0 + 8 + r * 22 if dots == 'dense' else gy0 + 10 + ((k * 41) % max(int(gy1 - gy0 - 14), 10))
        if gy < gy1 - 3: b += dot(max(-w / 2 + 10, min(w / 2 - 10, gx)), gy, 5, col)
    if spark: b += poly([(-10, top + 4), (4, top + 28), (-2, top + 28), (12, top + 54)], YEL)
    return sc(b, x, y)
def mini_flame(x, y, s=1): return sc(path('M0,-30 Q22,-8 15,12 Q8,26 0,26 Q-15,26 -18,8 Q-18,-8 -6,-18 Q-4,-6 4,-2 Q-2,-20 0,-30Z', '#f28c28') + path('M0,-4 Q10,8 5,18 Q0,22 -7,18 Q-8,8 0,-4Z', YEL), x, y, s)
def snowf(x, y, s=1): return sc(''.join(thin(0, 0, 30 * math.cos(a), 30 * math.sin(a), '#2f7fb8', 5) for a in [k * math.pi / 3 for k in range(6)]), x, y, s)

# piston cylinder with spark (term.7)
b = cyl(400, 280, .45, True, True, 'dense', 150, 280) + T(400, 530, 'tube, piston and a spark', 's')
b += carrow(600, 250, 600, 360, ORG, 8) + T(600, 230, 'push', 't')
put('term.7', b)

def ring4(l1, l2, l3, l4):
    b = ''
    H = 150
    b += cyl(160, 215, .1, True, False, 'dense', 90, H) + mini_flame(160, 112, .8) + T(215, 250, l1, 's', 'start')
    b += cyl(640, 215, .9, True, False, 'sparse', 90, H) + T(585, 250, l2, 's', 'end')
    b += cyl(640, 465, .9, False, False, 'sparse', 90, H) + snowf(640, 358, .7) + T(585, 500, l3, 's', 'end')
    b += cyl(160, 465, .1, False, False, 'dense', 90, H) + T(215, 500, l4, 's', 'start')
    b += carrow(270, 170, 530, 170, INK, 6) + carrow(765, 220, 765, 400, INK, 6) + carrow(530, 430, 270, 430, INK, 6) + carrow(35, 400, 35, 220, INK, 6)
    return b
put('term.8', ring4('', '', '', ''))
put('expl.2', title('One cylinder, going round') + ring4('heat in', 'pushed out', 'cooled', 'pushed back'))

# expl.4 four strokes
def stroke(x, pf, flame, spark, lab, arr, dots='dense'):
    return cyl(x, 280, pf, flame, spark, dots, 110, 220) + T(x, 480, lab, 't') + arr
b = stroke(110, .8, False, False, 'take in', carrow(110, 90, 110, 130, BLUE, 7), 'sparse') + stroke(300, .1, False, False, 'squeeze', '') + stroke(500, .45, True, True, 'push', carrow(590, 260, 590, 340, ORG, 8)) + stroke(690, .1, False, False, 'clear out', carrow(690, 130, 690, 90, GREY, 7))
b += carrow(110, 540, 690, 540, INK, 4) + T(400, 585, 'one after another', 's')
put('expl.4', b)

# locomotive
def loco(x, y, s=1, rot=0):
    b = rect(-120, -50, 190, 70, '#2b2f3a', 30) + rect(-130, -110, 40, 60, '#2b2f3a', 6) + rect(-140, -125, 60, 16, '#2b2f3a', 4)
    b += rect(70, -100, 90, 110, '#e8593b', 6) + rect(82, -85, 56, 40, SKY, 4) + rect(55, -108, 120, 14, DARK, 4)
    b += rect(-100, 10, 250, 18, DARK, 4) + poly([(-125, 28), (-160, 40), (-125, 40)], DARK)
    b += ball(-70, 42, 26, '#c0392b') + ball(0, 42, 26, '#c0392b') + ball(120, 42, 32, '#c0392b') + ''.join(dot(wx, 42, 7, STEEL) for wx in (-70, 0, 120))
    b += thin(-70, 42, 0, 42, INK, 6) + rect(-120, -20, 30, 8, GREY, 3) + dot(-85, -45, 6, YEL)
    return sc(b, x, y, s, rot)
def steam_puffs(x, y): return ''.join(ball(x + 22 * k, y - 28 * k, 14 + 6 * k, '#eef2f5') for k in range(3))
put('term.11', ground(470, '#d8c8a0') + thin(0, 500, 800, 500, INK, 5) + loco(380, 430, 1.4) + steam_puffs(190, 190) + T(400, 575, 'funnel, boiler, wheels', 's'))
b = path('M-10,560 L-10,420 Q250,400 450,300 Q620,215 810,200 L810,560 Z', '#8ab05a') + path('M-10,420 Q250,400 450,300 Q620,215 810,200', 'none', 5)
b += loco(445, 222, 1.0, -22) + steam_puffs(300, 130) + T(400, 545, 'a hill railway', 's')
put('term.10', b)

# term.22 turbine wheel and steam jet
def wheel_blades(x, y, r=110, n=10):
    b = circ(x, y, r, '#c9ced8')
    for k in range(n):
        a = k * 2 * math.pi / n; b += sc(rect(-6, -r - 26, 12, 40, STEEL, 3), x, y, 1, math.degrees(a))
    return b + circ(x, y, r * .18, DARK)
b = wheel_blades(470, 300, 120, 12) + path('M120,230 L240,260 L240,340 L120,370 Z', STEEL)
b += ''.join(f'<path d="M240,{285 + 15 * k} Q300,{285 + 15 * k + (-10 if k % 2 else 10)} 340,{290 + 12 * k}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".95"/>' for k in range(3))
b += carrow(240, 300, 345, 300, '#9aa2b0', 8) + f'<path d="M590,190 A140,140 0 0 1 600,400" fill="none" stroke="#1f2440" stroke-width="5" marker-end="url(#a)"/>'
b += T(180, 215, 'jet of steam', 's') + T(560, 505, 'the wheel spins', 's')
put('term.22', b)

# term.23 jet engine
b = path('M110,230 L560,200 Q660,230 700,300 Q660,370 560,400 L110,370 Z', '#c9ced8') + path('M80,235 Q70,300 80,365 L110,370 L110,230 Z', STEEL)
for k in range(7): b += thin(95, 240 + k * 18, 140, 240 + k * 18, DARK, 4)
b += rect(220, 255, 130, 90, '#e8e0d0', 8) + path('M350,262 L470,250 L470,350 L350,338 Z', '#f6c744') + ''.join(thin(400, 280 + 10 * k, 460, 280 + 10 * k, '#e8593b', 5) for k in range(4))
b += carrow(150, 300, 215, 300, BLUE, 8) + T(150, 175, 'air in', 't') + T(650, 175, 'hot gas out', 't')
b += ''.join(carrow(705, 255 + 45 * k, 790, 240 + 60 * k, ORG, 8) for k in range(3))
b += T(400, 520, 'the hot gas pushes the engine forward', 's') + T(285, 440, 'fan and burner', 's')
put('term.23', b)

# term.25 sea breeze
b = rect(0, 330, 360, 270, '#5fb0e0', 0) + rect(360, 330, 440, 270, '#d9b06a', 0) + thin(0, 330, 360, 330, INK, 4) + thin(360, 330, 800, 330, INK, 4)
for k in range(4): b += f'<path d="M{20 + k * 80},375 q20,-14 40,0 t40,0" fill="none" stroke="#fff" stroke-width="5"/>'
b += carrow(120, 295, 560, 295, BLUE, 9) + T(300, 262, 'cool air from the sea', 's')
b += carrow(640, 290, 640, 150, RED, 9) + T(620, 200, 'warm air rises', 's', 'end') + ball(730, 70, 34, YEL)
b += rect(713, 262, 14, 68, '#7a5a2a', 3) + ball(720, 255, 28, '#4f9a3a')
put('term.25', b)

# term.26 spiral storm
b = rect(0, 0, 800, 600, '#4aa3df', 0) + path('M0,0 L260,0 Q300,120 230,230 Q200,330 260,420 Q300,500 250,600 L0,600 Z', '#d9b06a')
b += path('M260,0 Q300,120 230,230 Q200,330 260,420 Q300,500 250,600', 'none', 5)
for arm in range(4):
    pts = []
    for k in range(60):
        t = k / 59; a = arm * math.pi / 2 + t * 5.0; r = 20 + t * 170
        pts.append(f'{530 + r * math.cos(a):.1f},{300 + r * math.sin(a) * 0.95:.1f}')
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" opacity=".92"/>'
b += ball(530, 300, 26, '#4aa3df') + T(530, 560, 'storm over the Bay of Bengal', 't') + T(110, 300, 'land', 's')
put('term.26', b)

# term.28 / term.43 heat uphill
b = rect(60, 380, 240, 150, '#9ad0f0', 14) + T(180, 460, 'cold box', 't') + rect(500, 70, 240, 150, '#f4a68a', 14) + T(620, 150, 'warm room', 't')
b += circ(400, 300, 52, '#c9ced8') + T(400, 308, 'pump', 's')
b += carrow(300, 440, 360, 345, RED, 9) + carrow(440, 255, 510, 195, RED, 9) + T(250, 340, 'heat lifted uphill', 's')
put('term.28', b)
b = path('M60,520 L740,520 L740,130 Z', '#ece3c8') + path('M740,130 L60,520', 'none', 6) + carrow(640, 190, 220, 430, ORG, 10) + T(230, 300, 'heat runs downhill by itself', 's')
b += rect(300, 450, 150, 90, '#c9ced8', 10) + T(375, 505, 'machine', 't') + carrow(350, 450, 560, 330, RED, 10) + T(650, 420, 'pushed back up', 's')
put('term.43', b)

# term.36 pump with arrows
b = circ(400, 300, 60, '#c9ced8') + T(400, 308, 'pump', 't') + carrow(110, 300, 335, 300, YEL, 6) + T(190, 270, '1 small', 's') + carrow(465, 250, 700, 170, RED, 14) + carrow(465, 350, 700, 430, RED, 14)
b += T(580, 120, '2 big', 's')
put('term.36', b)

# expl.15 staircase
b = rect(80, 400, 280, 200, '#9ad0f0', 0) + rect(360, 240, 360, 360, '#f4a68a', 0) + thin(80, 400, 360, 400, INK, 5) + thin(360, 400, 360, 240, INK, 5) + thin(360, 240, 720, 240, INK, 5)
b += T(220, 450, 'lower step: cold', 's') + T(540, 300, 'upper step: warm', 's')
b += ''.join(carrow(110 + 50 * k, 380, 110 + 50 * k, 300, RED, 7) for k in range(3)) + T(185, 280, '3 heat lifted', 's')
b += ''.join(carrow(420 + 50 * k, 225, 420 + 50 * k, 140, RED, 7) for k in range(4)) + T(520, 110, '4 heat out', 's')
b += carrow(240, 580, 240, 520, YEL, 8) + T(300, 575, '1 electricity in', 's', 'start')
b += circ(360, 345, 36, '#c9ced8') + T(360, 353, 'fridge', 's').replace('class="s"', 'class="s" style="font-size:15px"')
put('expl.15', b)

# term.2 / term.44 scooter
def scooter(x, y, s=1, engine=True):
    b = ball(-90, 50, 32, DARK) + ball(110, 50, 32, DARK) + dot(-90, 50, 10, GREY) + dot(110, 50, 10, GREY)
    b += path('M-120,20 Q-120,-30 -60,-30 L0,-30 Q40,-30 50,10 L80,10 L100,-10 L110,-100 L135,-104 L125,-10 L115,40 L-60,40 Q-120,40 -120,20Z', '#e8593b')
    b += rect(-100, -50, 90, 18, DARK, 8) + rect(98, -112, 50, 10, DARK, 5)
    if engine: b += circ(-35, 5, 24, '#f6c744') + circ(-35, 5, 9, DARK) + thin(-35, 5, -62, -10, INK, 5)
    return sc(b, x, y, s)
put('term.2', ground(500, '#d8c8a0') + scooter(400, 400, 1.7) + T(400, 560, 'a small engine inside', 's'))
b = ground(500, '#d8c8a0') + scooter(330, 400, 1.5) + carrow(170, 190, 300, 190, RED, 10) + T(235, 160, 'heat', 't') + carrow(360, 190, 600, 190, BLUE, 10) + T(480, 160, 'movement', 't') + T(400, 565, 'some of the heat becomes movement', 's')
put('term.44', b)

# term.18 bus with diesel engine
b = ground(480, '#d8c8a0') + rect(60, 190, 680, 200, '#f6c744', 22) + ''.join(rect(90 + 85 * k, 220, 68, 70, SKY, 6) for k in range(7)) + rect(80, 400, 640, 30, DARK, 6)
b += ball(200, 440, 46, DARK) + ball(600, 440, 46, DARK) + dot(200, 440, 14, GREY) + dot(600, 440, 14, GREY)
b += rect(300, 395, 190, 55, '#8f8f98', 8) + ''.join(thin(320 + 30 * k, 395, 320 + 30 * k, 450, INK, 3) for k in range(5)) + T(395, 500, 'diesel engine under the floor', 's')
put('term.18', b)

# term.16 hand pushing piston into a pump
b = rect(240, 250, 360, 80, '#c9ced8', 10) + thin(100, 290, 260, 290, INK, 10) + rect(250, 262, 22, 56, DARK, 4) + rect(580, 270, 80, 40, STEEL, 6) + thin(660, 290, 720, 290, INK, 8) + fist(80, 290, 1.5)
b += ''.join(dot(480 + 22 * (k % 4), 270 + 20 * (k // 4), 5, BLUE) for k in range(8)) + carrow(130, 360, 250, 360, ORG, 8) + T(180, 400, 'push', 't')
b += T(420, 430, 'air squeezed small', 's') + T(420, 210, 'cycle pump', 't')
put('term.16', b)

# term.20 fan and fins
b = ''.join(rect(430 + 26 * k, 150, 14, 300, STEEL, 3) for k in range(8)) + rect(410, 450, 230, 20, DARK, 4) + rect(410, 130, 230, 20, DARK, 4)
b += circ(200, 300, 110, '#e6edf2') + ''.join(sc(path('M0,0 Q40,-20 70,-60 Q30,-75 0,0Z', '#4aa3df'), 200, 300, 1, 120 * k) for k in range(3)) + circ(200, 300, 16, DARK)
b += carrow(330, 240, 410, 240, BLUE, 7) + carrow(330, 360, 410, 360, BLUE, 7) + carrow(650, 240, 750, 240, BLUE, 7) + carrow(650, 360, 750, 360, BLUE, 7) + T(530, 520, 'thin fins', 's') + T(200, 460, 'fan', 's')
put('term.20', b)

# term.33 round pump at fridge back
b = rect(180, 40, 440, 520, '#e6edf2', 10)
for k in range(11): b += f'<path d="M230,{80 + 40 * k} L570,{80 + 40 * k}" stroke="#1f2440" stroke-width="5" fill="none"/>'
b += ''.join(thin(230 + 340 * j, 80, 230 + 340 * j, 480, INK, 5) for j in (0, 1)) + sc(circ(0, 0, 48, '#2b2f3a') + circ(0, 0, 18, GREY), 400, 505)
put('term.33', b + T(400, 592, 'pump at the back', 's'))

# term.35 wall, indoor, outdoor
b = rect(340, 40, 120, 520, '#c9a989', 0) + rect(0, 40, 340, 520, '#fdf3dc', 0) + rect(460, 40, 340, 520, '#cfe8f5', 0) + rect(40, 120, 240, 90, '#fffdf2', 14) + ''.join(thin(70 + 24 * k, 190, 80 + 24 * k, 200, INK, 4) for k in range(8))
b += rect(540, 330, 220, 190, STEEL, 14) + circ(650, 425, 62, '#e6edf2') + ''.join(sc(path('M0,0 Q22,-14 40,-44 Q14,-50 0,0Z', GREY), 650, 425, 1, 120 * k) for k in range(3)) + circ(650, 425, 10, DARK)
b += path('M280,170 L340,170 L340,420 L540,420', 'none', 8, '#b5532a') + T(170, 270, 'inside', 't') + T(650, 270, 'outside', 't') + T(170, 90, 'cool air', 's') + T(400, 545, 'a pipe joins the two units', 's')
put('term.35', b)

# term.39 ultraviolet band
cols7 = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#4a4ab5', '#8a4fb5']
b = ''.join(rect(40 + 74 * k, 210, 74, 150, c, 0) for k, c in enumerate(cols7)) + rect(40, 210, 518, 150, 'none', 8)
b += rect(570, 210, 190, 150, 'none', 8, 'style="stroke-dasharray:10 8"') + T(300, 190, 'light you can see', 't') + T(665, 190, 'unseen', 't')
b += T(521, 410, 'violet', 's') + T(665, 410, 'ultraviolet', 's') + ''.join(dot(590 + 30 * k, 285, 5, '#8a4fb5') for k in range(6))
put('term.39', b)

# term.40 old fridge cloud
b = ground(500, '#8a6a42') + rect(240, 120, 280, 380, '#e6edf2', 14) + thin(240, 280, 520, 280, INK, 5) + rect(488, 170, 10, 60, GREY, 4) + rect(488, 320, 10, 80, GREY, 4)
b += poly([(150, 500), (200, 440), (250, 500)], '#6b6b75') + el(560, 485, 70, 20, '#6b6b75')
b += ball(420, 90, 28, '#eef2f5') + ball(450, 60, 24, '#eef2f5') + ball(480, 38, 20, '#eef2f5') + T(600, 70, 'a wisp of gas', 's', 'start') + T(400, 560, 'old fridge on a scrap heap', 's')
put('term.40', b)

# expl.1 pressure cooker
b = rect(200, 220, 400, 280, '#c9ced8', 20) + path('M180,220 Q400,150 620,220 L620,250 L180,250 Z', STEEL) + rect(380, 140, 40, 46, DARK, 6) + rect(368, 120, 64, 24, '#6b6b75', 6)
b += rect(215, 380, 370, 110, '#9ad0f0', 6)
b += ''.join(carrow(250 + 70 * k, 340, 270 + 70 * k, 270, '#9aa2b0', 5) for k in range(5))
b += ''.join(ball(400 + 20 * k, 85 - 22 * k, 14 + 3 * k, '#eef2f5') for k in range(3)) + T(400, 560, 'steam pushes on the lid', 's') + T(400, 440, 'hot water', 't')
put('expl.1', b)

# expl.12 fridge heat out
b = rect(150, 100, 250, 380, '#e6edf2', 14) + thin(400, 100, 400, 480, INK, 5)
b += rect(170, 120, 210, 340, '#bfe3f5', 8) + ''.join(ball(215 + 80 * (k % 2), 190 + 90 * (k // 2), 24, '#f4a68a') for k in range(4))
b += path('M420,150 Q520,150 520,200 Q520,250 420,250 Q520,250 520,300 Q520,350 420,350', 'none', 8, '#6b6b75')
b += ''.join(carrow(260, 190 + 100 * k, 355, 190 + 100 * k, RED, 7) for k in range(3))
b += ''.join(f'<path d="M530,{190 + 50 * k} q20,-18 40,0 t40,0 t40,0 t40,0 t30,0" fill="none" stroke="#e8593b" stroke-width="7" stroke-linecap="round"/>' for k in range(3)) + T(640, 150, 'heat into the kitchen', 's')
b += T(275, 530, 'heat leaves the food', 's')
put('expl.12', b)

# ============================ SORTING LIVING THINGS ============================
U = 'sci.classification.sorting-living-things.L4'
FG = '#6fbf4a'
def tadpole(x, y, s=1): return sc(path('M-10,0 Q-50,-14 -90,0 Q-50,14 -10,0Z', '#5a8a3a') + el(0, 0, 30, 24, '#3f5a3a') + dot(12, -8, 4, WHITE) + dot(12, -8, 2), x, y, s)
def froglet(x, y, s=1):
    b = path('M-20,6 Q-60,0 -85,14 Q-60,18 -20,16Z', '#5a8a3a') + el(0, 0, 38, 26, FG) + circ(26, -8, 14, FG) + dot(30, -12, 3.5)
    b += path('M-20,16 Q-34,38 -14,40 L6,40', 'none', 9, FG) + path('M16,14 Q26,34 40,38', 'none', 9, FG) + el(-18, 40, 14, 5, FG) 
    return sc(b, x, y, s)
def frog(x, y, s=1):
    b = path('M-60,20 Q-86,20 -80,44 Q-50,52 -20,40', FG) + path('M-60,20 Q-86,20 -80,44 Q-50,52 -20,40Z', FG)
    b += el(0, 0, 58, 38, FG) + el(46, -16, 26, 20, FG) + circ(52, -34, 10, '#fffdf2') + dot(54, -34, 4) + circ(36, -34, 10, '#fffdf2') + dot(38, -34, 4)
    b += path('M64,-8 Q80,-6 88,-12', 'none', 3, INK) + el(-48, 40, 28, 8, FG) + el(30, 46, 20, 7, FG) + el(0, 14, 30, 16, '#d6f0b0')
    return sc(b, x, y, s)
def eggs(x, y, s=1):
    b = el(0, 0, 60, 40, '#d9f0f0', 0).replace('class="o"', 'class="o" style="opacity:.8"')
    for dx, dy in ((-30, -8), (-8, -14), (14, -6), (34, -10), (-18, 12), (6, 14), (28, 12)): b += circ(dx, dy, 9, '#2b2f3a') 
    return sc(b, x, y, s)
def arrowr(x1, x2, y): return carrow(x1, y, x2, y, INK, 6)
b = tadpole(130, 300, 1.4) + froglet(400, 300, 1.4) + frog(670, 300, 1.2) + arrowr(215, 300, 300) + arrowr(500, 570, 300)
b += T(130, 400, 'tadpole', 't') + T(400, 400, 'froglet', 't') + T(670, 400, 'frog', 't') + T(400, 100, 'one animal, three bodies', 't') + T(400, 500, 'gills first, lungs later', 's')
put('term.11', b)
# expl.4 five stages
leaf1 = el(0, 0, 70, 22, '#5fae4a')
b = eggs(70, 290, .85) + tadpole(225, 290, .85) + froglet(385, 290, .85) + frog(545, 280, .5) + sc(leaf1, 700, 325, 1) + frog(700, 295, .55)
b += ''.join(carrow(xa, 290, xb, 290, INK, 4) for xa, xb in ((125, 150), (285, 310), (445, 470), (600, 625)))
labs = ((70, 'jelly eggs'), (225, 'tadpole'), (385, 'froglet'), (545, 'young frog'), (700, 'frog on a leaf'))
b += ''.join(T(x, 400, l, 's') for x, l in labs) + T(400, 120, 'a frog grows through five pictures', 't')
put('expl.4', b)

# term.17 tree of five branches
b = thin(400, 470, 400, 330, '#7a5a2a', 14)
for k, (x, lab) in enumerate(((90, 'fish'), (245, 'amphibians'), (400, 'reptiles'), (555, 'birds'), (710, 'mammals'))):
    b += f'<path d="M400,380 Q{(400 + x) / 2},300 {x},180" fill="none" stroke="#7a5a2a" stroke-width="12" stroke-linecap="round"/>' + circ(x, 160, 28, ['#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#e8593b'][k]) + T(x, 110, lab, 's')
b += el(400, 530, 40, 22, '#f4a6b8') + poly([(440, 530), (475, 514), (475, 546)], '#f4a6b8') + dot(384, 524, 4) + T(400, 585, 'a small swimming animal, long ago', 's')
put('term.17', b)

# expl.7 nested rooms
b = rect(40, 80, 720, 480, '#fdf3dc', 12) + T(400, 118, 'backbone', 't')
b += rect(110, 140, 580, 390, '#f6e8c0', 12) + T(400, 178, 'four limbs', 't')
b += rect(180, 200, 440, 300, '#efe0a8', 12) + T(400, 238, 'sealed egg', 't')
b += rect(250, 260, 300, 210, '#e8d08a', 12) + T(400, 320, 'hair and milk', 't')
b += ''.join(dot(300 + 30 * k, 410, 4, '#b5532a') for k in range(0))
put('expl.7', b + T(400, 590, 'each room sits inside the one before', 's'))

# ============================ MORE ENGINES AND FORCES ============================
U = 'sci.energy.engines-and-fridges.L4'
# expl.0 water wheel and heat band
b = path('M20,170 L380,330 L380,560 L20,560Z', '#8ab05a') + path('M20,170 L380,330', 'none', 5)
b += f'<path d="M30,160 L270,268" fill="none" stroke="#4aa3df" stroke-width="16" stroke-linecap="round"/>' + circ(330, 340, 50, '#c9ced8')
for k in range(8): b += sc(rect(-8, -72, 16, 30, WOOD, 3), 330, 340, 1, k * 45)
b += circ(330, 340, 10, DARK) + carrow(120, 250, 220, 295, BLUE, 6) + T(190, 110, 'falling water', 't') + T(190, 530, 'turns a wheel on the way down', 's')
b += rect(430, 240, 110, 130, '#e8593b', 10) + rect(690, 240, 90, 130, '#4aa3df', 10) + rect(540, 290, 150, 30, '#fde58a', 0)
b += circ(615, 305, 34, '#c9ced8') + ''.join(thin(615, 305, 615 + 34 * math.cos(k * math.pi / 3), 305 + 34 * math.sin(k * math.pi / 3), INK, 4) for k in range(6))
b += T(485, 410, 'hot', 't') + T(735, 410, 'cold', 't') + T(610, 110, 'heat running downhill', 't') + T(610, 530, 'turns a wheel on the way', 's')
put('expl.0', b)

# expl.9 sea breeze cross-section
b = rect(0, 330, 330, 270, '#5fb0e0', 0) + rect(330, 330, 470, 270, '#d9b06a', 0) + thin(0, 330, 330, 330, INK, 4) + thin(330, 330, 800, 330, INK, 4)
b += T(165, 400, 'cooler sea', 't') + T(565, 400, 'hot land', 't') + ball(700, 70, 34, YEL)
b += carrow(120, 300, 430, 300, BLUE, 8) + carrow(500, 280, 500, 150, RED, 8) + carrow(500, 140, 150, 140, ORG, 8) + carrow(110, 150, 110, 270, BLUE, 8)
b += T(280, 270, 'cool air in', 's') + T(300, 110, 'warm air out above', 's') + T(400, 560, 'a loop of air: the sea breeze', 's')
put('expl.9', b)

# expl.18 scooter plugged in, coal power station
b = ground(520, '#d8c8a0') + scooter(150, 440, .85) + rect(250, 410, 40, 60, WHITE, 6) + circ(270, 440, 6, DARK) + path('M250,440 Q220,470 190,440', 'none', 5, INK)
for k, x in enumerate((340, 470, 600)):
    b += thin(x, 520, x, 330, '#6b6b75', 8) + thin(x - 40, 350, x + 40, 350, '#6b6b75', 6)
b += f'<path d="M270,410 Q300,330 340,330 L600,330 L700,330" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="9 8"/>'
b += rect(640, 420, 100, 100, '#8f8f98', 4) + path('M670,420 Q660,340 690,300 L750,300 Q780,340 770,420Z', '#c9ced8') + path('M730,420 Q720,360 740,330 L790,330 Q800,370 795,420Z', '#c9ced8')
b += ball(700, 270, 20, '#9aa2b0') + ball(730, 240, 26, '#9aa2b0') + rect(650, 520, 90, 0, '#2b2f3a', 0) + ''.join(rect(655 + 25 * k, 465, 14, 30, '#2b2f3a', 2) for k in range(3))
b += T(400, 575, 'the electricity came from a power station', 's') + T(150, 210, 'electric scooter', 's')
put('expl.18', b)

U = 'sci.forces.measuring-forces.L4'
# expl.7 cut-away kitchen scale
b = rect(110, 330, 580, 200, '#e6edf2', 22) + rect(150, 290, 500, 30, STEEL, 8) + rect(180, 320, 28, 50, '#6b6b75', 3) + rect(592, 320, 28, 50, '#6b6b75', 3)
b += path('M180,420 Q400,430 620,420 L620,380 Q400,390 180,380Z', STEEL).replace('class="o"', 'class="o"')
b += rect(330, 372, 110, 24, YEL, 3) + '<polyline points="340,384 350,376 360,392 370,376 380,392 390,376 400,392 410,380 420,388 430,384" fill="none" stroke="#1f2440" stroke-width="3"/>'
b += thin(440, 388, 520, 450, INK, 3) + rect(520, 430, 70, 40, '#2e9a3a', 6) + T(555, 458, 'chip', 's').replace('class="s"', 'class="s" style="font-size:15px"')
b += thin(590, 450, 640, 480, INK, 3) + rect(560, 490, 100, 30, '#233044', 6) + T(610, 513, '250 g', 's').replace('class="s"', 'class="s" style="font-size:16px;fill:#9be08a;stroke:none"')
b += carrow(400, 170, 400, 275, RED, 8) + T(400, 150, 'load pushes down', 't') + T(250, 580, 'metal block bends a tiny bit; the foil stretches', 's').replace('x="250"', 'x="400"')
put('expl.7', b)

# expl.8 button on water, balance
b = rect(330, 90, 14, 200, '#6b6b75', 4) + thin(110, 120, 560, 120, INK, 10) + circ(337, 120, 12, DARK)
b += thin(140, 120, 140, 220, INK, 3) + thin(540, 120, 540, 200, INK, 3) + el(540, 205, 60, 14, STEEL)
b += ''.join(rect(505 + 28 * k, 170, 22, 28, '#c0a060', 3) for k in range(2))
b += el(140, 340, 120, 40, '#9ad0f0', 0) + rect(20, 340, 240, 110, '#9ad0f0', 14) + thin(140, 220, 140, 296, INK, 3)
b += el(140, 306, 28, 8, '#f6c744') + carrow(110, 312, 60, 312, RED, 5) + carrow(170, 312, 220, 312, RED, 5)
b += T(140, 480, 'button on the water', 's') + T(540, 260, 'weights', 's') + T(400, 560, 'weights balance the pull of the surface', 's')
put('expl.8', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
